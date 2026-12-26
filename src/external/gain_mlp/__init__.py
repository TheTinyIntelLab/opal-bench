"""Symmetric pair features with a standardized growth-residual MLP."""

import warnings

import numpy as np

from ..common import GrowthPredictor, balanced_sample, memoise, residual_scales
from ..paralogmap_rf import ASSETS, pair_features

CONFIGS = ((64, 32, 1e-1), (128, 64, 1e-2), (256, 128, 1e-3))


def fit_mlp(train, config, features):
    """Fit the same lightweight scalar head to either pair representation."""
    from sklearn.exceptions import ConvergenceWarning
    from sklearn.neural_network import MLPRegressor

    first, second, alpha = config
    sample = balanced_sample(train, per_lab=1200)
    scales, mean_sd = residual_scales(train)
    rows = train.iloc[sample]
    x = features(rows)
    mean, scale = x.mean(axis=0), np.maximum(x.std(axis=0), 1e-6)
    target = (rows.y.to_numpy() - rows.MID.to_numpy()) / scales[sample]
    early_stopping = len(rows) >= 11
    fit_size = len(rows) - int(np.ceil(len(rows) * 0.1)) if early_stopping else len(rows)
    model = MLPRegressor(hidden_layer_sizes=(first, second), activation="relu", alpha=alpha,
                         batch_size=min(256, fit_size), learning_rate_init=1e-3, max_iter=35,
                         early_stopping=early_stopping, validation_fraction=0.1, n_iter_no_change=6,
                         random_state=371)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        model.fit(np.clip((x - mean) / scale, -6, 6), target)

    def compute(rows):
        if rows.empty:
            return np.empty(0)
        return model.predict(np.clip((features(rows) - mean) / scale, -6, 6))

    residual = memoise(compute)
    params = sum(p.size for p in (*model.coefs_, *model.intercepts_)) + mean.size + scale.size
    return GrowthPredictor(lambda rows: rows.MID.to_numpy() + mean_sd * residual(rows), params)


def make_method(train, config=CONFIGS[1]):
    return fit_mlp(train, config, pair_features)
