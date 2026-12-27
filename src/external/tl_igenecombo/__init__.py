"""Independent multi-source transfer head for scalar growth."""

import hashlib

import numpy as np
import pandas as pd

from ...fewshot import X6
from ..common import GrowthPredictor, assets, balanced_sample, memoise, residual_scales
from ..paralogmap_rf import ASSETS, pair_features

CONFIGS = (5.0, 20.0, 80.0)
_SOURCE_MODELS = {}


def make_method(train, config=CONFIGS[1]):
    from lightgbm import LGBMRegressor

    sources = []
    params = 0
    for lab, table in train.groupby("lab", sort=True):
        sample = balanced_sample(table, per_lab=12000)
        rows = table.iloc[sample]
        sd = float(np.std(table.y.to_numpy() - table.MID.to_numpy()))
        scale = sd if sd > 1e-8 else 1.0
        target = (rows.y.to_numpy() - rows.MID.to_numpy()) / scale
        cache_key = (lab, config, len(table))
        # A worker reuses each source across folds. Check content as well so a
        # separate run in the same process cannot reuse a model for another cohort.
        checksum = hashlib.sha256(pd.util.hash_pandas_object(
            rows[["key", "a", "b", "lo", "hi"]], index=False).to_numpy().tobytes())
        checksum.update(target.tobytes())
        identity = (assets(), checksum.digest())
        previous, model, count = _SOURCE_MODELS.get(cache_key, (None, None, 0))
        if previous != identity:
            model = LGBMRegressor(n_estimators=80, learning_rate=0.05, num_leaves=15,
                                  min_child_samples=40, colsample_bytree=0.5, reg_lambda=10.0,
                                  n_jobs=1, deterministic=True, force_row_wise=True, verbose=-1, random_state=371)
            model.fit(pair_features(rows), target)
            model = model.booster_
            # Each binary tree has one value per leaf and two parameters per split.
            count = sum(3 * tree["num_leaves"] - 2 for tree in model.dump_model()["tree_info"])
            _SOURCE_MODELS[cache_key] = identity, model, count
        sources.append(model)
        params += count

    _, mean_sd = residual_scales(train)

    def compute(rows):
        if rows.empty:
            return np.empty((0, len(sources)))
        x = pair_features(rows)
        return np.column_stack([source.predict(x, num_threads=1) for source in sources])

    stack = memoise(compute)
    penalty = np.diag([0.1] * 6 + [config] * len(sources))

    def adapt(cal, ev, residual):
        x = np.column_stack((X6(cal), stack(cal)))
        coefficients = np.linalg.solve(x.T @ x + penalty, x.T @ (residual / mean_sd))
        return mean_sd * (X6(ev) @ coefficients[:6] + stack(ev) @ coefficients[6:])

    predictor = GrowthPredictor(lambda rows: rows.MID.to_numpy() + mean_sd * stack(rows).mean(axis=1), params, adapt)
    predictor.calibration_params = 6 + len(sources)
    return predictor
