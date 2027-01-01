# SPDX-License-Identifier: GPL-3.0-only
"""Shared identifiers and frozen receipt readers for the governance tools."""

import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRACKS = ROOT / "tracks"
V21_REPLAYS = "tracks/v2_1_replays.json"
FOOTPRINT_CORRECTIONS = "tracks/emeraldbay_footprint_corrections.json"
RESTRICTED = re.compile(
    r"(?<![A-Z0-9])(?:ABBVIE25|KLINGBEIL24|SCHEMATIC25|DU17|HAN17|PARPI25|RAS\+|CHEMOGENIX)(?![A-Z0-9])",
    re.IGNORECASE | re.ASCII,
)
# The growth-legacy track (published as "growth" through v2.1.0) used restricted screens on the
# scorer's machine. Its split is retired. See tracks/TRACK_RENAME.md.
LEGACY_HOLDOUT_LABS = {"BURGOLD25", "SHEN26", "HAN17", "KLINGBEIL24", "SCHEMATIC25", "ABBVIE25"}
SPLITS = {
    "growth": "splits.json",
    "norman-expression": "splits.json",
    "emeraldbay-chem": "data/splits_locked.json",
}
PREREG = {
    "growth": "PREREGISTRATION.md",
    "norman-expression": "PREREGISTRATION.md",
    "emeraldbay-chem": "PREREGISTRATION_BENCH.json",
}
RECEIPT_GLOBS = {
    "growth": "*_sealed.json",
    "norman-expression": "*_holdout.json",
    "emeraldbay-chem": "*__sealed.json",
}
STATUSES = {
    "growth": "monitoring",
    "growth-legacy": "retired-spent",
    "norman-expression": "monitoring",
    "emeraldbay-chem": "retired-threshold-reached",
}
FOOTPRINT_FIELDS = (
    "n_params", "raw_bytes", "gzip_bytes", "fit_cpu_s", "infer_cpu_s",
    "peak_ram_mb", "symmetry_max_abs_diff",
)
# EmeraldBay receipts written before the v2.1 replay carry no scope field. Their fit and
# inference measurements cover Track A only, under the field name fit_cpu_s_trackA.
LEGACY_CHEM_SCOPE = "v2.0.0-track-a"


def read_json(path):
    def unique_object(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError(f"{path}: duplicate JSON key {key}")
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValueError(f"{path}: invalid JSON constant {value}")

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object,
                      parse_constant=invalid_constant)


def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def receipt_paths(root, track):
    return sorted((root / "tracks" / track / "receipts").glob(RECEIPT_GLOBS[track]))


def verify_measurements(values):
    for key, value in values.items():
        require(type(value) in (int, float) and math.isfinite(value) and value >= 0,
                f"Invalid footprint field: {key}")
        if key in FOOTPRINT_FIELDS[:3]:
            require(type(value) is int, f"Expected an integer footprint field: {key}")


def frozen_footprint(track, receipt):
    fp = receipt["footprint"]
    result = {k: fp[k] for k in FOOTPRINT_FIELDS[:3]}
    if track == "growth":
        result.update(fit_cpu_s=fp["train_cpu_s"], infer_cpu_s=fp["score_cpu_s"],
                      peak_traced_mib=fp["peak_traced_mib"],
                      symmetry_max_abs_diff=receipt["symmetry_max_diff"])
    elif track == "norman-expression":
        runtime = receipt["runtime"]
        result.update(combined_cpu_s=runtime["cpu_time_s"], peak_ram_mb=runtime["peak_ram_mb"],
                      symmetry_max_abs_diff=receipt["symmetry_max_diff"])
    else:
        result.update(fit_cpu_s=fp["fit_cpu_s_trackA"] if "fit_cpu_s_trackA" in fp else fp["fit_cpu_s"], infer_ms_per_pair=fp["infer_ms_per_pair"],
                      peak_ram_mb=fp["peak_ram_mb"], symmetry_max_abs_diff=fp["symmetry_max_abs_diff"])
    verify_measurements(result)
    if track == "emeraldbay-chem":
        # Keep the scope with the numbers: the two scopes measure different workloads.
        result["measurement_scope"] = fp.get("measurement_scope", LEGACY_CHEM_SCOPE)
    return {**dict.fromkeys(FOOTPRINT_FIELDS), **result}


def verified_replay_score(replay):
    score = replay.get("score_after")
    require(type(score) in (float, int) and 0 < score and math.isfinite(score),
            f"Invalid replay score: {replay['frozen_receipt']}")
    if replay["track"] == "emeraldbay-chem":
        before = replay["score_before"]
        reported = [change for change in replay["metric_changes"] if change[0] == "/emeraldbay_chem_score"]
        expected = [] if score == before else [["/emeraldbay_chem_score", before, score]]
        require(reported == expected, f"Replay headline delta mismatch: {replay['frozen_receipt']}")
    return score


def published_score(track, receipt):
    if track == "growth":
        # Frozen sealed receipts keep the pre-rename field name. See tracks/TRACK_RENAME.md.
        return receipt["growth_blind_score"]
    if track == "norman-expression":
        return receipt["holdout_fewshot"]["norman_score"]
    return receipt["emeraldbay_chem_score"]


def check_or_write(outputs, check):
    for path, body in outputs.items():
        data = body.encode("utf-8")
        if check:
            require(path.is_file() and path.read_bytes() == data, f"Stale generated file: {path}")
        else:
            path.write_bytes(data)
