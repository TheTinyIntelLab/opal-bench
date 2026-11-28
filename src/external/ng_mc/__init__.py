"""Symmetric low-rank completion with a STRING Laplacian penalty."""

import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.utils.extmath import randomized_svd

from ..common import GrowthPredictor, graph, row_normalize

CONFIGS = ((8, 0.1), (16, 0.3), (32, 1.0))
ASSETS = ("string.tsv.gz",)


def make_method(train, config=CONFIGS[1]):
    width, smoothness = config
    background_genes, edges = graph("string")
    observed = pd.Index(pd.unique(pd.concat([train.a, train.b])))
    genes = background_genes.append(observed.difference(background_genes))
    extra = len(genes) - len(background_genes)
    transition = sparse.block_diag((row_normalize(edges), sparse.csr_matrix((extra, extra))), format="csr")
    pair = train.assign(residual=train.y - train.ADD).groupby(["a", "b", "lab"]).residual.mean()
    merged = pair.groupby(level=[0, 1]).mean().reset_index()
    a, b = genes.get_indexer(merged.a), genes.get_indexer(merged.b)
    residual = merged.residual.to_numpy(dtype=np.float32)
    size = len(genes)
    ratings = sparse.csr_matrix((residual, (a, b)), shape=(size, size))
    observed_matrix = (ratings + ratings.T) / 2
    u, s, v = randomized_svd(observed_matrix, n_components=min(width, size), random_state=371)
    scale = np.sqrt(s).astype(np.float32)
    left, right = (u * scale).astype(np.float32), (v.T * scale).astype(np.float32)
    incident = np.bincount(np.r_[a, b], minlength=size).astype(np.float32)[:, None]
    degree = np.asarray(edges.sum(axis=1)).ravel()
    degree = np.r_[degree / max(degree.max(), 1), np.zeros(extra)].astype(np.float32)[:, None]
    divisor = np.maximum(incident, 1)
    for _ in range(35):
        error = 0.5 * (np.sum(left[a] * right[b], axis=1) + np.sum(left[b] * right[a], axis=1)) - residual
        dl, dr = np.zeros_like(left), np.zeros_like(right)
        np.add.at(dl, a, error[:, None] * right[b])
        np.add.at(dl, b, error[:, None] * right[a])
        np.add.at(dr, b, error[:, None] * left[a])
        np.add.at(dr, a, error[:, None] * left[b])
        left -= 0.06 * (dl / divisor + 0.1 * left + smoothness * degree * (left - transition @ left))
        right -= 0.06 * (dr / divisor + 0.1 * right + smoothness * degree * (right - transition @ right))

    # Unobserved genes get the harmonic extension from observed STRING neighbours.
    known = incident[:, 0] > 0
    for _ in range(25):
        left[~known] = (transition @ left)[~known]
        right[~known] = (transition @ right)[~known]
    left = np.vstack((left, np.zeros((1, left.shape[1]), dtype=np.float32)))
    right = np.vstack((right, np.zeros((1, right.shape[1]), dtype=np.float32)))

    def point(rows):
        a, b = genes.get_indexer(rows.a), genes.get_indexer(rows.b)
        interaction = 0.5 * (np.sum(left[a] * right[b], axis=1) + np.sum(left[b] * right[a], axis=1))
        return rows.ADD.to_numpy() + interaction

    return GrowthPredictor(point, 2 * int(known.sum()) * left.shape[1])
