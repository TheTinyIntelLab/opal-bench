"""Scalar module-inductive adaptation of scBIG's gene-cluster idea."""

import numpy as np
from sklearn.cluster import MiniBatchKMeans
from sklearn.utils.extmath import randomized_svd

from ...fewshot import X6, ridge
from ..common import GrowthPredictor, graph, row_normalize, row_weights

CONFIGS = ((16, 1.0), (32, 10.0), (64, 100.0))
ASSETS = ("go.tsv.gz",)


def make_method(train, config=CONFIGS[1]):
    classes, penalty = config
    genes, edges = graph("go")
    u, s, _ = randomized_svd(row_normalize(edges), n_components=min(16, len(genes)), random_state=371)
    modules = MiniBatchKMeans(n_clusters=min(classes, len(genes)), batch_size=512, n_init=3, random_state=371)
    # Clustering uses the fixed external annotation graph and no phenotype table.
    groups = np.r_[modules.fit_predict(u * s), classes]

    def features(rows):
        a, b = groups[genes.get_indexer(rows.a)], groups[genes.get_indexer(rows.b)]
        return a, b, X6(rows).astype(np.float32), np.minimum(a, b) * (classes + 1) + np.maximum(a, b)

    a, b, x, pair = features(train)
    w = row_weights(train)
    residual = (train.y - train.ADD).to_numpy(copy=True)
    coefficients = ridge(x * np.sqrt(w[:, None]), residual * np.sqrt(w), penalty)
    residual -= x @ coefficients
    denom = np.bincount(np.r_[a, b], weights=np.tile(w, 2), minlength=classes + 1) + penalty
    marginal = np.bincount(np.r_[a, b], weights=np.tile(w * residual, 2), minlength=classes + 1) / denom
    residual -= marginal[a] + marginal[b]
    size = (classes + 1) ** 2
    count = np.bincount(pair, weights=w, minlength=size)
    interaction = np.bincount(pair, weights=w * residual, minlength=size) / (count + penalty)

    def point(rows):
        a, b, x, pair = features(rows)
        return rows.ADD.to_numpy() + x @ coefficients + marginal[a] + marginal[b] + interaction[pair]

    return GrowthPredictor(point, coefficients.size + int((denom > penalty).sum()) + int((count > 0).sum()))
