"""Multi-bank PCA and a symmetric ridge head on additive growth residuals."""

from functools import lru_cache

import numpy as np
import pandas as pd

from ..common import GrowthPredictor, assets, balanced_sample, bank, memoise

CONFIGS = (50.0, 500.0, 5000.0)
ASSETS = ("genept.npz", "geneformer-104m.npz", "scgpt-human.npz")


@lru_cache(maxsize=1)
def _banks(root):
    return tuple(bank(filename.removesuffix(".npz")) for filename in ASSETS)


def project_bank(genes, matrix, training_genes, dimensions, *, normalize=False):
    """Fit on unique mapped training genes and retain a zero row for unknowns."""
    from sklearn.decomposition import PCA

    if normalize:
        matrix = matrix / np.maximum(np.linalg.norm(matrix, axis=1, keepdims=True), 1e-6)
    present = genes.get_indexer(training_genes)
    present = np.sort(present[present >= 0])
    width = min(dimensions, len(present), matrix.shape[1])
    if not width:
        return np.zeros((len(genes) + 1, 0), dtype=np.float32), 0

    pca = PCA(n_components=width, svd_solver="randomized", random_state=371)
    pca.fit(matrix[present])
    projected = pca.transform(matrix)
    if normalize:
        projected /= np.maximum(np.linalg.norm(projected, axis=1, keepdims=True), 1e-6)
    return np.pad(projected, ((0, 1), (0, 0))), pca.components_.size + pca.mean_.size


def make_method(train, config=CONFIGS[1]):
    training_genes = pd.Index(pd.unique(pd.concat([train.a, train.b])))
    banks = _banks(assets())
    universe = banks[0][0].union(banks[1][0]).union(banks[2][0])
    embeddings = []
    params = 0
    for genes, matrix in banks:
        projected, count = project_bank(genes, matrix, training_genes, 64, normalize=True)
        embeddings.append(projected[genes.get_indexer(universe)])
        params += count
    vectors = np.pad(np.concatenate(embeddings, axis=1), ((0, 1), (0, 0)))

    def features(rows):
        a, b = vectors[universe.get_indexer(rows.a)], vectors[universe.get_indexer(rows.b)]
        return np.column_stack((a + b, np.abs(a - b), a * b))

    sample = balanced_sample(train, per_lab=1200)
    width = 3 * vectors.shape[1]
    gram = config * np.eye(width)
    rhs = np.zeros(width)
    for start in range(0, len(sample), 4096):
        rows = train.iloc[sample[start:start + 4096]]
        x = features(rows).astype(np.float64)
        gram += x.T @ x
        rhs += x.T @ (rows.y - rows.ADD).to_numpy()
    coef = np.linalg.solve(gram, rhs)

    def compute(rows):
        output = np.empty(len(rows))
        for start in range(0, len(rows), 4096):
            batch = slice(start, start + 4096)
            output[batch] = features(rows.iloc[batch]) @ coef
        return output

    residual = memoise(compute)
    return GrowthPredictor(lambda rows: rows.ADD.to_numpy() + residual(rows), params + coef.size)
