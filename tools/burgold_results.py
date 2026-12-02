"""Summarize and archive the corrected replay without retaining restricted pair data."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np
import pandas as pd

from opal_bench.external import score
from tools.replay_burgold import FILES, SCIMILARITY, load_strata_sources, registration


def variants(rows):
    adapted = rows.loc[rows.k.gt(0) & rows.model.ne("FS_LIN5_lam")].copy()
    adapted["model"] += " + k-shot"
    native = rows.model.eq("FS_LIN5_lam")
    rows = rows.loc[~native | rows.k.gt(0)].copy()
    rows.loc[~native, "mse"] = rows.loc[~native, "frozen_mse"]
    return pd.concat([rows, adapted], ignore_index=True)


def summarize_breakdowns(rows, strata, technologies):
    from tools.external_report import summarize

    tagged = rows.assign(technology=rows.lab.map(technologies))
    if tagged.technology.isna().any():
        raise ValueError("A scored lab has no registered technology tag")
    tagged["comparison"] = tagged.technology.replace(
        {name: "Knockout" for name in ("Cas9", "paired Cas9", "Cas12a", "CHyMErA")}
    )
    tables = {}
    for field, data in (("technology", tagged), ("comparison", tagged), ("stratum", strata)):
        tables[field] = []
        if data.empty:
            continue
        for (split, k, group), block in data.groupby(["split", "k", field]):
            if not block.model.eq("MID").any():
                continue
            if k > 0:
                block = block.loc[block.model.str.endswith(" + k-shot") | block.model.eq("FS_LIN5_lam")]
            anchor = "MID + k-shot" if k > 0 else "MID"
            tables[field].append(dict(track=split, k=int(k), group=group, **summarize(block, anchor=anchor)))
    return tables


def read_overlay(path):
    overlay = score.load_json(path)
    claim = overlay.pop("sha256")
    canonical = json.dumps(overlay, sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(canonical).hexdigest() != claim or overlay["registration"] != registration()["sha256"]:
        raise ValueError("Corrected replay archive does not match its receipt")
    return overlay


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--local", type=Path, required=True)
    parser.add_argument("--archive", type=Path, required=True, help="A staged copy of external-receipts.zip")
    args = parser.parse_args()
    with ZipFile(args.archive) as archive:
        existing = json.loads(archive.read("registered/test.locked-attempt.json"))["methods"]
        expected_files = json.loads(archive.read("registered/source-review.json"))["files"]
        pristine = {split: json.loads(archive.read(f"registered/{split}.MID.report.0.json"))["rows"]
                    for split in ("dev", "test", "fresh")}
    rebuild = score.load_json(args.local / "burgold-cas9-audit.json")
    expected_files[FILES[1]] = rebuild["corrected_test_sha256"]
    unchanged = pd.DataFrame(pristine["test"])
    unchanged = unchanged.loc[unchanged.lab.ne("BURGOLD25")].set_index(["unit", "k", "draw"]).mid.sort_index()
    original_configs = {**existing, SCIMILARITY: None}
    required = ["split", "unit", "lab", "k", "draw", "model", "mse", "frozen_mse", "mid"]
    overlay = dict(registration=registration()["sha256"], rows=[], strata=[], footprints={}, attempts={}, failures={})
    for method, config in original_configs.items():
        if method == SCIMILARITY:
            selection = args.runs / f"{method}.selection.json"
            if not selection.is_file():
                overlay["failures"][method] = "Official SCimilarity bank or dev selection unavailable"
                continue
            overlay["scimilarity_selection"] = score.load_json(selection)
            config = overlay["scimilarity_selection"]["winner"]
        for split in ("dev", "test", "fresh"):
            stem = f"{split}.{method}.report.{config}"
            result_file = args.runs / f"{stem}.json"
            attempt_file = args.runs / f"{stem}.attempt.json"
            if not result_file.is_file():
                overlay["failures"][f"{split}/{method}"] = "Replay unavailable"
                continue
            result = score.load_json(result_file)
            attempt = score.load_json(attempt_file)
            if attempt["registration_sha256"] != overlay["registration"]:
                raise ValueError(f"Wrong preregistration for {stem}")
            if attempt["config"] != config or attempt["data_sha256"] != expected_files:
                raise ValueError(f"Unexpected configuration or cohort in {stem}")
            values = pd.DataFrame(result["rows"])
            if list(values.columns) != required or not values.model.eq(method).all() or not values.split.eq(split).all():
                raise ValueError(f"Unexpected aggregate rows in {stem}")
            observed = values.loc[values.lab.ne("BURGOLD25")].set_index(["unit", "k", "draw"]).mid.sort_index()
            anchor = (unchanged if split == "test" else
                      pd.DataFrame(pristine[split]).set_index(["unit", "k", "draw"]).mid.sort_index())
            if not observed.index.equals(anchor.index) or not np.allclose(observed, anchor, rtol=1e-12, atol=0):
                raise ValueError(f"Replay changed the archived draws or unchanged MID values in {stem}")
            if method in existing:
                with ZipFile(args.archive) as archive:
                    archived = json.loads(archive.read(f"registered/{stem}.json"))["rows"]
                keys = ["unit", "k", "draw"]
                metrics = ["mse", "frozen_mse", "mid"]
                archived_values = pd.DataFrame(archived).set_index(keys)
                unaffected = values.loc[values.lab.ne("BURGOLD25")].set_index(keys)
                if not np.allclose(unaffected[metrics], archived_values.loc[unaffected.index, metrics],
                                   atol=1e-11, rtol=1e-9):
                    raise ValueError(f"An unchanged lab did not reproduce for {stem}")
            overlay["attempts"][f"{split}/{method}"] = {**attempt, "result_sha256": score.digest(result_file)}
            overlay["footprints"][f"{split}/{method}"] = result["footprint"]
            if split == "test" or method == SCIMILARITY:
                overlay["rows"].extend(result["rows"])
            for row in result["strata"]:
                if set(row) != {*required, "stratum", "pairs"} or row["stratum"] not in {"low", "mid", "high", "unknown"}:
                    raise ValueError(f"Unexpected variance fields in {stem}")
                overlay["strata"].append(row)
    if not any(row["split"] == "test" and row["model"] == "MID" for row in overlay["rows"]):
        raise ValueError("The corrected replay lacks the MID anchor")
    overlay["burgold"] = rebuild
    overlay["failures"]["CellGemma"] = "GPU precomputation stopped with a CUDA error before the full cache was available"
    overlay["failures"]["PARPI25"] = "Source and licence unverified"
    overlay["retries"] = {path.name: score.load_json(path) for path in sorted(args.runs.glob("*.retry.*.json"))}
    _, sources = load_strata_sources(args.local / "candidate-cohort", args.local)
    overlay["strata_source_sha256"] = {path.name: score.digest(path) for path in sources}
    canonical = json.dumps(overlay, sort_keys=True, separators=(",", ":")).encode()
    overlay["sha256"] = hashlib.sha256(canonical).hexdigest()
    with ZipFile(args.archive, "a", compression=ZIP_DEFLATED) as archive:
        name = "burgold/replay.json"
        if name in archive.namelist():
            raise ValueError("The staged receipt archive already contains the corrected replay")
        archive.writestr(name, json.dumps(overlay, separators=(",", ":")))


if __name__ == "__main__":
    main()
