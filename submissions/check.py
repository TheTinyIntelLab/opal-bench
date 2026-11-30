"""Check a code-only submission before running its reviewed adapter offline."""

import argparse
import ast
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from packaging.licenses import InvalidLicenseExpression, canonicalize_license_expression

from opal_bench.fewshot import Prediction, prediction_vector, predictor_inputs
from tools.audit_external import RESTRICTED
from opal_bench.external.score import BUDGETS


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Submission directory containing submission.json")
    parser.add_argument("--assets", type=Path, help="Verify external asset hashes in this local directory")
    args = parser.parse_args()
    directory = args.directory.resolve(strict=True)
    manifest = json.loads((directory / "submission.json").read_text(encoding="utf-8"))
    if manifest.get("restricted_data_included") is not False:
        parser.error("Declare that the submission contains no restricted data")
    assets = manifest.get("external_assets")
    if not isinstance(assets, list):
        parser.error("List all external assets, including training data and weights")
    asset_root = args.assets.resolve(strict=True) if args.assets else None
    if asset_root and asset_root.is_relative_to(directory):
        parser.error("Keep external assets outside the submission directory")
    for asset in assets:
        if (not isinstance(asset, dict) or not all(isinstance(asset.get(key), str) and asset[key].strip()
                for key in ("name", "source", "license", "sha256"))
                or len(asset["sha256"]) != 64 or any(c not in "0123456789abcdef" for c in asset["sha256"])):
            parser.error("Each external asset needs a name, source, licence and lowercase SHA-256")
        if asset_root:
            path = (asset_root / asset["name"]).resolve()
            if not path.is_relative_to(asset_root) or not path.is_file():
                parser.error(f"Missing local asset: {asset['name']}")
            with path.open("rb") as stream:
                if hashlib.file_digest(stream, "sha256").hexdigest() != asset["sha256"]:
                    parser.error(f"Incorrect SHA-256 for external asset: {asset['name']}")
    licence = manifest.get("code_license")
    if not isinstance(licence, str) or not licence.strip():
        parser.error("Declare the code licence")
    try:
        canonicalize_license_expression(licence)
    except InvalidLicenseExpression as exc:
        parser.error(f"Use an SPDX expression for the code licence: {exc}")
    entries = manifest.get("files")
    if not isinstance(entries, dict) or not entries:
        parser.error("List the SHA-256 of every submitted file other than submission.json")

    found = set()
    for path in directory.rglob("*"):
        if path.is_symlink() or path.is_junction():
            parser.error(f"Links are forbidden in submissions: {path.name}")
        if path.is_dir():
            continue
        name = path.relative_to(directory).as_posix()
        if name == "submission.json":
            continue
        if (any(lab in name.upper() for lab in RESTRICTED)
                or (path.suffix != ".py" and name not in {"LICENSE", "requirements.txt"})):
            parser.error(f"Submit code and dependency declarations only: {name}")
        found.add(name)
        with path.open("rb") as stream:
            actual = hashlib.file_digest(stream, "sha256").hexdigest()
        if entries.get(name) != actual:
            parser.error(f"Missing or incorrect SHA-256 for {name}")
        if path.suffix == ".py":
            ast.parse(path.read_bytes(), filename=name)
    if found != set(entries):
        parser.error("Manifest lists missing files")
    adapter = manifest.get("adapter")
    if not isinstance(adapter, str) or adapter not in found or Path(adapter).suffix != ".py":
        parser.error("Point adapter at a checked Python file exposing make_method")

    # Smoke-test in memory without generating bytecode under the submission directory.
    sys.dont_write_bytecode = True
    path = directory / adapter
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("submission_adapter", path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    screen = pd.DataFrame([
        {"lab": "SYNTHETIC", "unit": "SYNTHETIC", "key": f"A|B{i:03d}", "a": "A", "b": f"B{i:03d}",
         "sa": -1.0, "sb": -2.0, "lo": -2.0, "hi": -1.0, "ADD": -3.0,
         "MIN": -2.0, "MID": -2.5, "y": -2.6}
        for i in range(max(BUDGETS) + 2)
    ])
    train = predictor_inputs(screen.assign(lab="TRAIN", unit="TRAIN"), labeled=True)
    predictor = module.make_method(train)
    scored = False
    for k in BUDGETS:
        ev = predictor_inputs(screen.iloc[k:])
        result = predictor(predictor_inputs(screen.iloc[:k], labeled=True), ev)
        if result is None:
            continue
        scored = True
        if isinstance(result, Prediction):
            point = prediction_vector(result.point, len(ev), "point")
            lower = prediction_vector(result.lower, len(ev), "lower")
            upper = prediction_vector(result.upper, len(ev), "upper")
            if np.any(lower > point) or np.any(point > upper):
                parser.error("Prediction intervals must contain the point estimates")
        else:
            prediction_vector(result, len(ev), "point")
    if not scored:
        parser.error("Adapter skipped all registered calibration budgets")
    print("Submission manifest, bundled files and synthetic adapter check passed.")


if __name__ == "__main__":
    main()
