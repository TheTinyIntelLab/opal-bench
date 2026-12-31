# SPDX-License-Identifier: GPL-3.0-only
"""Exercise adapter contracts in a separate interpreter with synthetic data."""

from copy import deepcopy
import importlib.util
from pathlib import Path
import sys
from types import SimpleNamespace

from opal_bench.numerical_env import pin_threads

pin_threads()

import numpy as np
import pandas as pd

from opal_bench.fewshot import Prediction, predictor_inputs


def symmetric(predict, forward, reverse, shape):
    first = predict(deepcopy(forward))
    second = predict(deepcopy(reverse))
    if isinstance(first, Prediction) and isinstance(second, Prediction):
        for result in (first, second):
            if np.any(np.asarray(result.lower) > result.point) or np.any(np.asarray(result.upper) < result.point):
                raise ValueError("Prediction intervals must contain their point estimates")
        outputs = zip((first.point, first.lower, first.upper), (second.point, second.lower, second.upper))
    else:
        outputs = [(first, second)]
    for left, right in outputs:
        a, b = np.asarray(left, dtype=float), np.asarray(right, dtype=float)
        if a.shape != shape or b.shape != shape or not (np.isfinite(a).all() and np.isfinite(b).all()):
            raise ValueError(f"Expected finite predictions of shape {shape}")
        if np.max(np.abs(a - b)) > 1e-10:
            raise ValueError("Asymmetric adapter predictions")


def main(path, entrypoint, track):
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("submission_adapter", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    factory = getattr(module, entrypoint)
    if track in ("growth", "growth-legacy"):
        screen = pd.DataFrame([
            {"lab": "SYNTHETIC", "unit": "SYNTHETIC", "key": f"A|B{i:03d}", "a": "A", "b": f"B{i:03d}",
             "sa": -i / 10, "sb": -1.7, "lo": min(-i / 10, -1.7), "hi": max(-i / 10, -1.7),
             "ADD": -i / 10 - 1.7, "MIN": min(-i / 10, -1.7),
             "MID": min(-i / 10, -1.7) + 0.5 * max(-i / 10, -1.7), "y": -2.6}
            for i in range(54)
        ])
        predict = factory(predictor_inputs(screen.assign(lab="TRAIN", unit="TRAIN"), labeled=True))
        for k in (0, 5, 10, 20, 50):
            cal = predictor_inputs(screen.iloc[:k], labeled=True)
            query = predictor_inputs(screen.iloc[k:])
            swapped = query.assign(a=query.b, b=query.a, sa=query.sb, sb=query.sa)
            symmetric(lambda rows: predict(cal.copy(), rows), query, swapped, (len(query),))
    elif track == "norman-expression":
        singles = np.arange(12, dtype=float).reshape(4, 3) / 7
        ctx = {"singles": singles, "control": np.zeros(3), "control_sd": np.ones(3),
               "single_n_cells": np.full(4, 20), "targets": list("ABCD"),
               "genes": ["ENSG1", "ENSG2", "ENSG3"], "gene_symbols": ["X", "Y", "Z"]}
        query = np.array([[0, 3], [1, 2]], dtype=np.int64)
        for k in (0, 5, 10, 20, 50):
            model = factory(deepcopy(ctx))
            pairs = np.tile([[0, 1]], (k, 1))
            model.fit(pairs, singles[pairs].sum(axis=1))
            symmetric(model.predict, query, query[:, ::-1], (2, 3))
    else:
        records = [
            {"context": "SYNTHETIC", "drug_a": "A", "dose_a": 0.2 + i,
             "drug_b": "B", "dose_b": 0.8, "family": ("A", "B"),
             "y_a": np.array([1., -2., i]), "y_b": np.array([2., 3., -1.])}
            for i in range(12)
        ]
        train = [{**row, "context": "TRAIN", "y": row["y_a"] + row["y_b"]} for row in records]
        ds = SimpleNamespace(
            n_genes=3, genes=["G0", "G1", "G2"],
            dev_contexts=["TRAIN"], sealed_contexts=["SYNTHETIC"],
            all_contexts=["TRAIN", "SYNTHETIC"], controls={"SYNTHETIC": np.zeros(3), "TRAIN": np.zeros(3)},
            singles={"SYNTHETIC": {("A", 0.2): np.array([1., -2., 0.]), ("B", 0.8): np.array([2., 3., -1.])},
                     "TRAIN": {("A", 0.2): np.array([1., -2., 0.]), ("B", 0.8): np.array([2., 3., -1.])}},
            singles_by_drug={"SYNTHETIC": {"A": [(0.2, np.array([1., -2., 0.]))], "B": [(0.8, np.array([2., 3., -1.]))]},
                             "TRAIN": {"A": [(0.2, np.array([1., -2., 0.]))], "B": [(0.8, np.array([2., 3., -1.]))]}},
            estimate_single=lambda cl, drug, dose, **kwargs: records[0][f"y_{drug.lower()}"],
        )
        query = records[-2:]
        swapped = [dict(row, drug_a=row["drug_b"], drug_b=row["drug_a"], dose_a=row["dose_b"],
                        dose_b=row["dose_a"], y_a=row["y_b"], y_b=row["y_a"]) for row in query]
        for k in (0, 2, 5, 10):
            model = factory(deepcopy(ds))
            model.fit(deepcopy(train))
            if k and hasattr(model, "adapt"):
                model.adapt([{**row, "y": row["y_a"] + row["y_b"]} for row in deepcopy(records[:k])])
            footprint = model.footprint()
            if any(type(footprint[key]) is not int or footprint[key] < 0
                   for key in ("n_params", "raw_bytes", "gzip_bytes")):
                raise ValueError("Expected nonnegative integer artifact footprint")
            symmetric(model.predict, query, swapped, (2, 3))
        unmatched = [{key: value for key, value in row.items() if key not in ("y_a", "y_b")} for row in query]
        unmatched_swapped = [
            {key: value for key, value in row.items() if key not in ("y_a", "y_b")} for row in swapped
        ]
        model = factory(deepcopy(ds))
        model.fit(deepcopy(train))
        symmetric(model.predict, unmatched, unmatched_swapped, (2, 3))


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2], sys.argv[3])
