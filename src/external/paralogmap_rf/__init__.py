"""Sparse pair annotations and a forest for standardized growth residuals."""

from functools import lru_cache

import numpy as np
import pandas as pd
from scipy import sparse

from ..common import GrowthPredictor, assets, balanced_sample, graph, memoise, residual_scales

CONFIGS = ((60, 7, 60), (60, 9, 30), (60, 11, 15))
ASSETS = ("string.tsv.gz", "paralogs.tsv.gz", "go-terms.tsv.gz", "corum.tsv.gz")
CHUNK = 1024
PAIR_WIDTH = 21


@lru_cache(maxsize=4)
def memberships(root, name, column):
    table = pd.read_csv(root / name, sep="\t", dtype=str).drop_duplicates()
    genes = pd.Index(sorted(table.gene.unique()))
    term, terms = pd.factorize(table[column], sort=True)
    matrix = sparse.csr_matrix(
        (np.ones(len(table), dtype=np.float32), (genes.get_indexer(table.gene), term)),
        shape=(len(genes), len(terms)),
    )
    return genes, matrix


def align_rows(matrix, genes, universe):
    """Reindex sparse rows, filling missing genes with a zero row."""
    padded = sparse.vstack((matrix, sparse.csr_matrix((1, matrix.shape[1]), dtype=matrix.dtype)), format="csr")
    return padded[genes.get_indexer(universe)]


def align_graph(matrix, genes, universe):
    return align_rows(align_rows(matrix, genes, universe).T, genes, universe).T.tocsr()


def pair_indices(genes, rows):
    a, b = genes.get_indexer(rows.a), genes.get_indexer(rows.b)
    return np.where(a >= 0, a, len(genes)), np.where(b >= 0, b, len(genes))


def overlap(shared, left_count, right_count):
    union = left_count + right_count - shared
    return shared / np.maximum(union, 1)


class NetworkFeatures:
    def __init__(self, matrix):
        self.matrix = matrix
        self.degree = np.diff(matrix.indptr)
        self.binary = matrix.copy()
        self.binary.data.fill(1)
        self.log_degree = np.log1p(self.degree)
        self.adamic = 1 / np.log(np.maximum(self.degree, 2))
        self.resource = 1 / np.maximum(self.degree, 1)

    def pair_stats(self, a, b):
        weight = np.asarray(self.matrix[a, b]).ravel()
        common = self.binary[a].multiply(self.binary[b])
        shared = np.asarray(common.sum(axis=1)).ravel()
        jaccard = overlap(shared, self.degree[a], self.degree[b])
        adamic = common @ self.adamic
        low = np.minimum(self.log_degree[a], self.log_degree[b])
        high = np.maximum(self.log_degree[a], self.log_degree[b])
        return weight, shared, jaccard, adamic, low, high, common


@lru_cache(maxsize=1)
def _pair_store(root):
    string_genes, string = graph("string")
    go_genes, go = memberships(root, "go-terms.tsv.gz", "term")
    corum_genes, corum = memberships(root, "corum.tsv.gz", "complex")
    table = pd.read_csv(root / "paralogs.tsv.gz", sep="\t")
    paralog_genes = pd.Index(pd.unique(pd.concat([table.a, table.b])))
    genes = string_genes.union(go_genes).union(corum_genes).union(paralog_genes)
    universe = genes.insert(len(genes), None)
    network = NetworkFeatures(align_graph(string, string_genes, universe))
    go = align_rows(go, go_genes, universe)
    corum = align_rows(corum, corum_genes, universe)

    paralogs = sparse.csr_matrix(
        (table.identity.to_numpy(dtype=np.float32), (genes.get_indexer(table.a), genes.get_indexer(table.b))),
        shape=(len(universe), len(universe)),
    )
    related = paralogs.copy()
    related.data.fill(1)
    related = related.maximum(related.T)
    related.setdiag(0)
    related.eliminate_zeros()
    paralogs = paralogs.maximum(paralogs.T)
    paralogs.setdiag(0)
    paralogs.eliminate_zeros()
    counts = np.log1p(np.diff(related.indptr))
    best = paralogs.max(axis=1).toarray().ravel()
    go_counts, corum_counts = np.diff(go.indptr), np.diff(corum.indptr)
    index = {}

    def compute(rows):
        a, b = pair_indices(genes, rows)
        identity = np.asarray(paralogs[a, b]).ravel()
        flag = np.asarray(related[a, b]).ravel().astype(bool)
        closest = flag & (identity == best[a]) & (identity == best[b])
        network_stats = network.pair_stats(a, b)[:-1]
        columns = [identity, flag, np.minimum(counts[a], counts[b]), np.maximum(counts[a], counts[b]),
                   np.minimum(best[a], best[b]), np.maximum(best[a], best[b]), closest, *network_stats]
        for matrix, sizes in ((go, go_counts), (corum, corum_counts)):
            shared = np.asarray(matrix[a].multiply(matrix[b]).sum(axis=1)).ravel()
            low, high = np.minimum(sizes[a], sizes[b]), np.maximum(sizes[a], sizes[b])
            columns.extend((shared, overlap(shared, sizes[a], sizes[b]), np.log1p(low), np.log1p(high)))
        return np.column_stack(columns).astype(np.float32)

    def lookup(rows):
        keys = rows.key.to_numpy()
        missing = np.fromiter((key not in index for key in keys), dtype=bool, count=len(keys))
        unseen = rows.loc[missing].drop_duplicates("key")
        for start in range(0, len(unseen), CHUNK):
            batch = unseen.iloc[start:start + CHUNK]
            values = compute(batch)
            index.update(zip(batch.key, values, strict=True))
        result = np.empty((len(rows), PAIR_WIDTH), dtype=np.float32)
        for i, key in enumerate(keys):
            result[i] = index[key]
        return result

    return lookup


def pair_features(rows):
    """Return fixed annotations followed by the three unit-specific singles features."""
    fixed = _pair_store(assets())(rows)
    return np.column_stack((fixed, rows.lo, rows.hi, rows.hi - rows.lo)).astype(np.float32)


def make_method(train, config=CONFIGS[1]):
    from sklearn.ensemble import RandomForestRegressor

    trees, depth, leaf = config
    sample = balanced_sample(train, per_lab=1200)
    scales, mean_sd = residual_scales(train)
    target = (train.y.to_numpy() - train.MID.to_numpy()) / scales
    model = RandomForestRegressor(n_estimators=trees, max_depth=depth, min_samples_leaf=leaf,
                                  max_features=0.4, n_jobs=1, random_state=371)
    model.fit(pair_features(train.iloc[sample]), target[sample])
    params = int(sum(2 * tree.tree_.node_count - tree.tree_.n_leaves for tree in model.estimators_))
    residual = memoise(lambda rows: model.predict(pair_features(rows)) if len(rows) else np.empty(0))
    return GrowthPredictor(lambda rows: rows.MID.to_numpy() + mean_sd * residual(rows), params)
