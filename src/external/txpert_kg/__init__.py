"""Multi-graph spectral diffusion with a scalar ridge head."""

from functools import lru_cache

import numpy as np
from scipy import sparse

from ...fewshot import X6, ridge
from ..common import GrowthPredictor, assets, balanced_sample, graph, memoise, residual_scales
from ..paralogmap_rf import align_graph, align_rows, memberships, overlap

CONFIGS = ((16, 10.0), (32, 100.0), (48, 1000.0))
ASSETS = ("string.tsv.gz", "go.tsv.gz", "corum.tsv.gz")


def symmetric_normalize(matrix):
    degree = np.asarray(matrix.sum(axis=1)).ravel()
    inverse = np.zeros_like(degree)
    np.divide(1, np.sqrt(degree), out=inverse, where=degree > 0)
    scale = sparse.diags(inverse)
    return (scale @ matrix @ scale).tocsr()


@lru_cache(maxsize=1)
def _embeddings(root):
    from sklearn.utils.extmath import randomized_svd

    string_genes, string = graph("string")
    go_genes, go = graph("go")
    corum_genes, corum = memberships(root, "corum.tsv.gz", "complex")
    genes = string_genes.union(go_genes).union(corum_genes)
    corum = align_rows(corum, corum_genes, genes)
    counts = np.diff(corum.indptr)
    co_complex = (corum @ corum.T).tocoo()
    co_complex.setdiag(0)
    co_complex.eliminate_zeros()
    co_complex.data = overlap(co_complex.data, counts[co_complex.row], counts[co_complex.col]).astype(np.float32)
    graphs = (align_graph(string, string_genes, genes), align_graph(go, go_genes, genes), co_complex.tocsr())
    embeddings = []
    for matrix in graphs:
        # SVD returns nonnegative singular values, so the diffusion factors
        # can be square-rooted directly.
        u, singular, _ = randomized_svd(symmetric_normalize(matrix), n_components=min(48, len(genes)),
                                       n_iter=4, random_state=371)
        s = 0.85 * singular
        embeddings.append(np.pad(u * np.sqrt(s + s**2 + s**3), ((0, 1), (0, 0))))
    return genes, embeddings


def make_method(train, config=CONFIGS[1]):
    dimensions, penalty = config
    genes, embeddings = _embeddings(assets())
    embeddings = [matrix[:, :dimensions] for matrix in embeddings]

    def features(rows):
        a, b = genes.get_indexer(rows.a), genes.get_indexer(rows.b)
        columns = []
        for matrix in embeddings:
            left, right = matrix[a], matrix[b]
            columns.extend((left + right, left * right))
        return np.column_stack((*columns, X6(rows)))

    scales, mean_sd = residual_scales(train)
    sample = balanced_sample(train, per_lab=2000)
    rows = train.iloc[sample]
    target = (rows.y.to_numpy() - rows.MID.to_numpy()) / scales[sample]
    coef = ridge(features(rows), target, penalty)

    def compute(rows):
        output = np.empty(len(rows))
        for start in range(0, len(rows), 4096):
            batch = slice(start, start + 4096)
            output[batch] = features(rows.iloc[batch]) @ coef
        return output

    residual = memoise(compute)
    return GrowthPredictor(lambda rows: rows.MID.to_numpy() + mean_sd * residual(rows), coef.size)
