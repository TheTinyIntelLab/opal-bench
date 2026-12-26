"""CPU STRING propagation and pair features for scalar growth."""

from functools import lru_cache

import numpy as np
from scipy import sparse

from ..common import assets, graph
from ..gain_mlp import fit_mlp
from ..paralogmap_rf import CHUNK, NetworkFeatures, align_graph, align_rows, memberships, pair_indices
from ..txpert_kg import symmetric_normalize

CONFIGS = ((32, 16, 1e-1), (64, 32, 1e-2), (128, 64, 1e-3))
ASSETS = ("string.tsv.gz", "go-terms.tsv.gz")


@lru_cache(maxsize=1)
def _node_features(root):
    from sklearn.decomposition import TruncatedSVD

    string_genes, string = graph("string")
    go_genes, incidence = memberships(root, "go-terms.tsv.gz", "term")
    genes = string_genes.union(go_genes)
    incidence = align_rows(incidence, go_genes, genes)
    width = min(32, *incidence.shape)
    if incidence.shape[1] == 1:
        encoded = incidence.toarray()
    else:
        encoded = TruncatedSVD(n_components=width, random_state=371).fit_transform(incidence)
    adjacency = align_graph(string, string_genes, genes)
    binary = adjacency.copy()
    binary.data.fill(1)
    transition = symmetric_normalize(binary + sparse.eye(len(genes), dtype=np.float32, format="csr"))
    propagated = transition @ (transition @ encoded)
    network = NetworkFeatures(sparse.block_diag((adjacency, sparse.csr_matrix((1, 1))), format="csr"))
    return genes, np.pad(propagated, ((0, 1), (0, 0))), network


def make_method(train, config=CONFIGS[1]):
    genes, embeddings, network = _node_features(assets())

    def features(rows):
        result = np.empty((len(rows), 2 * embeddings.shape[1] + 13), dtype=np.float32)
        for start in range(0, len(rows), CHUNK):
            batch = rows.iloc[start:start + CHUNK]
            a, b = pair_indices(genes, batch)
            ea, eb = embeddings[a], embeddings[b]
            weight, shared, jaccard, adamic, low, high, common = network.pair_stats(a, b)
            direct = weight > 0
            two_hop = ~direct & (shared > 0)
            result[start:start + len(batch)] = np.column_stack((
                ea * eb, np.abs(ea - eb), weight, direct, two_hop, ~(direct | two_hop),
                shared, jaccard, adamic, common @ network.resource, low, high,
                batch.lo, batch.hi, batch.hi - batch.lo,
            ))
        return result

    return fit_mlp(train, config, features)
