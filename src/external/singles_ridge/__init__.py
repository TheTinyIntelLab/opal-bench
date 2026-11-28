from ...fewshot import X6, ridge
from ..common import GrowthPredictor, row_weights
import numpy as np

CONFIGS = (0.1, 10.0, 1000.0)
ASSETS = ()


def make_method(train, config=CONFIGS[1]):
    x = X6(train)
    w = np.sqrt(row_weights(train))
    coefficients = ridge(x * w[:, None], (train.y - train.MID).to_numpy() * w, config)
    return GrowthPredictor(lambda rows: rows.MID.to_numpy() + X6(rows) @ coefficients, coefficients.size)
