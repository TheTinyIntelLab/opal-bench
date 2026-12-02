"""Shared inputs and target-line calibration for external adapters."""

from functools import lru_cache
from pathlib import Path
import os

import numpy as np
import pandas as pd
from scipy import sparse

from ..fewshot import X6, ridge


def assets():
    return Path(os.environ["OPAL_BENCH_EXTERNAL_ASSETS"])


@lru_cache(maxsize=2)
def bank(name):
    with np.load(assets() / f"{name}.npz", allow_pickle=False) as source:
        genes = pd.Index(source["genes"])
        matrix = source["embedding"].astype(np.float32, copy=False)
    if not genes.is_unique or matrix.ndim != 2 or len(genes) != len(matrix) or not np.isfinite(matrix).all():
        raise ValueError(f"Invalid embedding bank: {name}")
    return genes, matrix


@lru_cache(maxsize=2)
def graph(name):
    edges = pd.read_csv(assets() / f"{name}.tsv.gz", sep="\t")
    if edges[["a", "b"]].isna().any().any() or not np.isfinite(edges.weight).all() or (edges.weight <= 0).any():
        raise ValueError(f"Invalid graph: {name}")
    genes = pd.Index(sorted(set(edges.a) | set(edges.b)))
    a, b = genes.get_indexer(edges.a), genes.get_indexer(edges.b)
    mat = sparse.csr_matrix((edges.weight.astype(np.float32), (a, b)), shape=(len(genes), len(genes)))
    mat = mat.maximum(mat.T)
    mat.setdiag(0)
    mat.eliminate_zeros()
    return genes, mat


def row_normalize(mat):
    degree = np.asarray(mat.sum(axis=1)).ravel()
    return sparse.diags(1 / np.where(degree > 0, degree, 1)) @ mat


def row_weights(train):
    counts = train.groupby("lab").key.transform("size").to_numpy()
    return len(train) / (train.lab.nunique() * counts)


class GrowthPredictor:
    """Keep a frozen prediction and adapt its residual with the same six-feature ridge."""

    def __init__(self, point, params=0, adaptation=None):
        self.point = point
        self.params = params
        self.adaptation = adaptation
        self.calibration_params = 6

    def predict_both(self, cal, ev):
        frozen = self.point(ev)
        if cal.empty:
            return frozen, frozen
        target_residual = cal.y.to_numpy() - self.point(cal)
        if self.adaptation is not None:
            return frozen, frozen + self.adaptation(cal, ev, target_residual)
        return frozen, frozen + X6(ev) @ ridge(X6(cal), target_residual, 0.1)

    def __call__(self, cal, ev):
        return self.predict_both(cal, ev)[1]


def linear_embedding(train, name, config, *, additive=False, project=True, lab_moments=None, reuse_points=False,
                     include_singles=False):
    from sklearn.decomposition import PCA

    dimensions, penalty = config
    genes, matrix = bank(name)
    training_genes = pd.Index(pd.unique(pd.concat([train.a, train.b])))
    present = genes.get_indexer(training_genes)
    present = np.sort(present[present >= 0])
    if not len(present):
        raise ValueError(f"No training genes in {name}")
    if project:
        pca = PCA(n_components=min(dimensions, len(present), matrix.shape[1]),
                  svd_solver="randomized", random_state=371)
        pca.fit(matrix[present])
        matrix = pca.transform(matrix)
    pca_params = pca.components_.size + pca.mean_.size if project else 0
    matrix = np.vstack((matrix, np.zeros((1, matrix.shape[1]), dtype=np.float32)))

    def features(rows):
        a, b = matrix[genes.get_indexer(rows.a)], matrix[genes.get_indexer(rows.b)]
        if include_singles:
            return np.column_stack((a + b, a * b, rows.lo, rows.hi))
        return a + b if additive else np.column_stack((a + b, a * b))

    # Accumulate the normal equations in bounded blocks for full-dimensional banks.
    width = matrix.shape[1] * (1 if additive else 2) + (2 if include_singles else 0)
    gram = np.zeros((width, width))
    rhs = np.zeros(width)
    if lab_moments is None:
        weights = row_weights(train)
        for start in range(0, len(train), 2048):
            rows = train.iloc[start:start + 2048]
            x = features(rows).astype(np.float64)
            xtw = x.T * weights[start:start + len(rows)]
            gram += xtw @ x
            rhs += xtw @ (rows.y - rows.ADD).to_numpy()
    else:
        # The unprojected features depend only on the fixed bank. Within one
        # leave-one-lab-out run the same lab can supply its moments to each fold.
        labs = train.groupby("lab", sort=False)
        for lab, table in labs:
            if lab not in lab_moments:
                matrix_sum = np.zeros((width, width))
                target_sum = np.zeros(width)
                for start in range(0, len(table), 2048):
                    rows = table.iloc[start:start + 2048]
                    x = features(rows).astype(np.float64)
                    matrix_sum += x.T @ x
                    target_sum += x.T @ (rows.y - rows.ADD).to_numpy()
                matrix_sum /= len(table)
                target_sum /= len(table)
                lab_moments[lab] = matrix_sum, target_sum
            matrix_mean, target_mean = lab_moments[lab]
            gram += matrix_mean
            rhs += target_mean
        # Moving the constant weight to the ridge term preserves the solution.
        penalty *= labs.ngroups / len(train)
    gram.flat[::width + 1] += penalty
    coefficients = np.linalg.solve(gram, rhs)

    def residual(rows):
        # Avoid materializing a full screen of 3,072 features per query.
        prediction = np.empty(len(rows))
        for start in range(0, len(rows), 1024):
            batch = slice(start, start + 1024)
            prediction[batch] = features(rows.iloc[batch]) @ coefficients
        return prediction

    cache = {}

    def point(rows):
        if project:
            return rows.ADD.to_numpy() + features(rows) @ coefficients
        if not reuse_points:
            return rows.ADD.to_numpy() + residual(rows)
        keys = rows.key.to_numpy()
        missing = np.fromiter((key not in cache for key in keys), dtype=bool, count=len(keys))
        unseen = rows.loc[missing].drop_duplicates("key")
        cache.update(zip(unseen.key, residual(unseen), strict=True))
        return rows.ADD.to_numpy() + np.fromiter((cache[key] for key in keys), dtype=float, count=len(keys))

    return GrowthPredictor(point, coefficients.size + pca_params)
