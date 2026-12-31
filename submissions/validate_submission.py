# SPDX-License-Identifier: GPL-3.0-only
"""Validate a reviewed code-only entrant and smoke-test it on synthetic inputs."""

import argparse
import ast
import gzip
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
from tempfile import TemporaryDirectory
from typing import Literal, TypedDict

from jsonschema import Draft202012Validator
import pandas as pd
from packaging.licenses import InvalidLicenseExpression, canonicalize_license_expression

from tracks.governance import (
    FOOTPRINT_FIELDS, LEGACY_HOLDOUT_LABS, PREREG, RESTRICTED, ROOT, SPLITS,
    read_json, require, sha256, verify_measurements,
)

SYMMETRY_TOL = 1e-10
TRACK_ASSETS = {
    "growth-legacy": ("leaderboard/external-audit.json", "PREREG_EXTERNAL.md"),
    **{track: (f"tracks/{track}/{split}", f"tracks/{track}/{PREREG[track]}")
       for track, split in SPLITS.items()},
}
RESTRICTIVE_LICENCE = {"CC-BY-NC", "CC-BY-ND", "LicenseRef-", "PolyForm-Noncommercial"}


class ValidationResult(TypedDict):
    mechanical_status: Literal["passed"]
    external_asset_provenance: Literal["not_applicable", "pending_review"]


def validate_schema(name, instance, root=ROOT):
    validator = Draft202012Validator(read_json(root / "schemas" / f"{name}.schema.json"))
    error = next(validator.iter_errors(instance), None)
    if error:
        raise ValueError(f"{name} {error.json_path}: {error.message}")


def validate_numerical_environment(record, root=ROOT):
    """Check a receipt's numerical-environment record against the receipt schema definition."""
    definitions = read_json(root / "schemas" / "receipt.schema.json")["$defs"]
    validator = Draft202012Validator({"$defs": definitions, "$ref": "#/$defs/numerical_environment"})
    error = next(validator.iter_errors(record), None)
    if error:
        raise ValueError(f"numerical_environment {error.json_path}: {error.message}")


def spdx(expression, *, data=False):
    try:
        canonical = canonicalize_license_expression(expression)
    except InvalidLicenseExpression as exc:
        raise ValueError(f"Invalid SPDX licence: {expression}") from exc
    forbidden = RESTRICTIVE_LICENCE if data else {"LicenseRef-"}
    require(not any(term.casefold() in canonical.casefold() for term in forbidden),
            f"Restricted or unreviewable SPDX licence: {expression}")


def check_restricted(text, where):
    match = RESTRICTED.search(text)
    require(match is None, f"Restricted dataset in {where}: {match.group() if match else ''}")


def sealed_identifiers(track, root):
    result = {key: set() for key in ("labs", "genes", "pairs", "cell_lines", "pair_indices")}
    if track in ("growth", "growth-legacy"):
        pairs_path = root / "data/redistributable/bench_pairs.csv.gz"
        if track == "growth-legacy":
            result["labs"] = LEGACY_HOLDOUT_LABS
            held = pd.concat(pd.read_csv(root / path, usecols=["a", "b"])
                             for path in ("data/redistributable/test_units.csv.gz", "data/fresh/SHEN26.csv.gz"))
        else:
            split = read_json(root / "tracks" / track / SPLITS[track])
            result["labs"] = set(split["held_labs"])
            pairs = pd.read_csv(pairs_path, usecols=["lab", "a", "b"])
            held = pairs.loc[pairs.lab.isin(result["labs"])]
        result["genes"] = set(held.a) | set(held.b)
        result["pairs"] = {tuple(sorted(pair)) for pair in zip(held.a.str.upper(), held.b.str.upper())}
    elif track == "norman-expression":
        split = read_json(root / "tracks" / track / SPLITS[track])
        result.update(genes=set(split["holdout_gene_symbols"]), cell_lines={"K562"},
                      pair_indices=set(split["holdout_idx"]))
    else:
        split = read_json(root / "tracks" / track / SPLITS[track])
        result["cell_lines"] = set(split["sealed_contexts"])
    return result


def check_training(manifest, root):
    declarations = manifest["training_data"]
    if not declarations:
        return
    track = manifest["track"]
    sealed = sealed_identifiers(track, root)
    own_source = {
        "growth-legacy": ("bench_pairs", "test_units", "opal-bench", "SHEN26"),
        "growth": ("bench_pairs", "opal-bench", *sealed["labs"]),
        "norman-expression": ("GSE133344", "Norman", "7278143", "K562"),
        "emeraldbay-chem": ("EmeraldBay",),
    }[track]
    for dataset in declarations:
        spdx(dataset["license"], data=True)
        source = f"{dataset['name']} {dataset['source']}".casefold()
        benchmark_source = any(name.casefold() in source for name in own_source)
        require(not (dataset["scope"] == "whole-dataset" and benchmark_source),
                f"Whole-dataset declaration overlaps sealed benchmark source: {dataset['name']}")
        if dataset["scope"] == "enumerated":
            require(any(dataset[key] for key in sealed), "Enumerated training scope needs identifiers")
        if track == "norman-expression" and benchmark_source:
            require(dataset["pair_indices"], "Norman-source training requires frozen pair indices")
            norman_split = read_json(root / "tracks/norman-expression" / SPLITS["norman-expression"])
            valid_norman_idx = set(norman_split["dev_idx"]) | set(norman_split["holdout_idx"])
            unknown_idx = set(dataset["pair_indices"]) - valid_norman_idx
            require(not unknown_idx, f"Unknown Norman pair_indices outside registered universe: {sorted(unknown_idx)[:5]}")
        if track == "emeraldbay-chem" and benchmark_source:
            require(dataset["cell_lines"], "EmeraldBay-source training requires Cellosaurus IDs")
            eb_split = read_json(root / "tracks/emeraldbay-chem" / SPLITS["emeraldbay-chem"])
            valid_eb_ctx = {c.upper() for c in eb_split.get("dev_contexts", [])} | {c.upper() for c in eb_split["sealed_contexts"]}
            unknown_ctx = {c.strip().upper() for c in dataset["cell_lines"]} - valid_eb_ctx
            require(not unknown_ctx, f"Unknown EmeraldBay cell_lines outside registered universe: {sorted(unknown_ctx)[:5]}")
        normalized = {key: {item.strip().upper() for item in dataset[key]}
                      for key in ("labs", "genes", "cell_lines")}
        normalized["pairs"] = {tuple(sorted(item.strip().upper() for item in pair))
                               for pair in dataset["pairs"]}
        normalized["pair_indices"] = set(dataset["pair_indices"])
        if track != "emeraldbay-chem":
            normalized["genes"].update(gene for pair in normalized["pairs"] for gene in pair)
        for key, values in normalized.items():
            blocked = sealed[key] if key in ("pairs", "pair_indices") else {s.upper() for s in sealed[key]}
            overlap = blocked & values
            require(not overlap, f"Sealed-split overlap ({key}): {sorted(overlap)[:5]}")


def is_link(path):
    return path.is_symlink() or getattr(path, "is_junction", lambda: False)()


def validate(directory, *, root=ROOT, assets=None, smoke=True) -> ValidationResult:
    directory = directory.absolute()
    require(directory.is_dir() and not is_link(directory), f"Invalid submission directory: {directory}")
    manifest_path = directory / "submission.json"
    require(manifest_path.is_file() and not is_link(manifest_path), "Missing or linked submission.json")
    manifest = read_json(manifest_path)
    validate_schema("submission", manifest, root)
    check_restricted(json.dumps(manifest, ensure_ascii=False), manifest_path)
    spdx(manifest["code_license"])
    check_training(manifest, root)

    entries = manifest["files"]
    adapter = manifest["adapter"]
    receipt_name = manifest.get("receipt")
    found = set()
    for path in sorted(directory.rglob("*")):
        name = path.relative_to(directory).as_posix()
        require(not is_link(path), f"Links are forbidden: {name}")
        if path.is_dir() or name == "submission.json":
            continue
        require(path.is_file() and (path.suffix == ".py" or name in
                {"LICENSE", "README.md", "requirements.txt", receipt_name}),
                f"Only code, documentation and the declared JSON receipt may be bundled: {name}")
        check_restricted(name, name)
        body = path.read_text(encoding="utf-8")
        require(all(ch.isprintable() or ch in "\n\r\t" for ch in body), f"Binary content: {name}")
        check_restricted(body, name)
        require(entries.get(name) == sha256(path), f"Missing or incorrect SHA-256 for {name}")
        found.add(name)
        if path.suffix == ".py":
            tree = ast.parse(body, filename=name)
            for node in ast.walk(tree):
                if isinstance(node, ast.Constant) and isinstance(node.value, str):
                    check_restricted(node.value, name)
    require(found == entries.keys(), "Manifest lists missing files")
    require(adapter in found and adapter.endswith(".py"), "Adapter must be a listed Python file")
    if receipt_name is not None:
        require(receipt_name in found and receipt_name.endswith(".json"), "Receipt must be a listed JSON file")
        receipt = read_json(directory / receipt_name)
        validate_schema("receipt", receipt, root)
        for key in ("track", "entrant_name", "version"):
            require(receipt[key] == manifest[key], f"Receipt {key} differs from manifest")
        splits, prereg = TRACK_ASSETS[manifest["track"]]
        for key, expected in (("adapter_sha256", entries[adapter]),
                              ("splits_sha256", sha256(root / splits)),
                              ("preregistration_sha256", sha256(root / prereg))):
            require(receipt[key] == expected, f"Incorrect receipt {key}")
        fp = {key: receipt["footprint"][key] for key in FOOTPRINT_FIELDS}
        verify_measurements(fp)
        require(fp["symmetry_max_abs_diff"] <= SYMMETRY_TOL, "Receipt exceeds pair-order symmetry tolerance")
        require(fp["fit_cpu_s"] + fp["infer_cpu_s"] <= 600 and fp["peak_ram_mb"] <= 8192,
                "Receipt exceeds the submission compute caps")

    restricted_hashes = set()
    if manifest["external_assets"]:
        historical = read_json(root / "leaderboard/external-results.json")["burgold_correction"]
        restricted_hashes = {value for name, value in historical["strata_source_sha256"].items()
                             if RESTRICTED.search(name)}
    asset_names = set()
    for asset in manifest["external_assets"]:
        spdx(asset["license"], data=True)
        name = asset["name"]
        require(PurePosixPath(name).name == name and not any(c in name for c in "\\:") and name not in (".", ".."),
                f"Asset must use a local filename: {name}")
        require(name.casefold() not in asset_names, f"Duplicate external asset filename: {name}")
        asset_names.add(name.casefold())
        require(asset["sha256"] not in restricted_hashes, f"Restricted dataset hash: {name}")
        require(assets is not None, "Provide --assets to verify declared external assets")
        path = assets / name
        require(not is_link(assets) and path.is_file() and not is_link(path)
                and not path.resolve().is_relative_to(directory.resolve()), f"Missing or invalid external asset: {name}")
        require(sha256(path) == asset["sha256"], f"Incorrect SHA-256 for external asset: {name}")
        if path.suffix.lower() in (".csv", ".tsv", ".json", ".txt", ".jsonl"):
            check_restricted(path.read_text(encoding="utf-8"), name)
        elif name.lower().endswith((".csv.gz", ".tsv.gz", ".json.gz", ".jsonl.gz")):
            with gzip.open(path, "rt", encoding="utf-8") as stream:
                check_restricted(stream.read(), name)

    if smoke:
        # Separate interpreter and disposable working directory. Reviewed code is still trusted code.
        environment_keys = ("SYSTEMROOT", "WINDIR", "PATH", "APPDATA", "LOCALAPPDATA", "USERPROFILE", "HOME")
        env = {key: os.environ[key] for key in environment_keys if key in os.environ}
        env.update({key: "1" for key in (
            "OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
            "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS",
        )})
        with TemporaryDirectory() as sandbox:
            env.update(TEMP=sandbox, TMP=sandbox, TMPDIR=sandbox)
            worker = Path(__file__).with_name("_smoke_adapter.py")
            result = subprocess.run(
                [sys.executable, "-E", "-P", "-B", str(worker), str(directory / adapter),
                 manifest["entrypoint"], manifest["track"]],
                cwd=sandbox, env=env, capture_output=True, text=True, timeout=30,
            )
        require(result.returncode == 0, f"Synthetic adapter failed: {result.stderr.strip()}")

    return {
        "mechanical_status": "passed",
        "external_asset_provenance": "pending_review" if asset_names else "not_applicable",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--assets", type=Path, help="local directory containing external assets")
    parser.add_argument("--static-only", action="store_true", help="validate without loading adapter code")
    args = parser.parse_args()
    try:
        result = validate(args.directory, assets=args.assets, smoke=not args.static_only)
    except (ValueError, OSError, SyntaxError, subprocess.TimeoutExpired) as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps(result))


if __name__ == "__main__":
    main()
