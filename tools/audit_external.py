"""Audit split metadata and freeze label digests without evaluating any predictor."""

import argparse
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import subprocess

import numpy as np
import pandas as pd

from opal_bench.data import gene_fold, gene_split_rows
from opal_bench.fewshot import TEST_LABS
from opal_bench.external.score import IST, ROOT, digest, load_json, write_json

RESTRICTED = {"ABBVIE25", "KLINGBEIL24", "SCHEMATIC25", "DU17", "HAN17", "PARPI25"}


def pairs(table):
    return set(zip(np.minimum(table.a, table.b), np.maximum(table.a, table.b)))


def compare(train, holdout):
    genes = set(train.a) | set(train.b)
    heldout_genes = set(holdout.a) | set(holdout.b)
    return {
        "labs_shared": sorted(set(train.lab) & set(holdout.lab)),
        "shared_genes": len(genes & heldout_genes),
        "holdout_genes": len(heldout_genes),
        "shared_pairs": len(pairs(train) & pairs(holdout)),
        "holdout_pairs": len(pairs(holdout)),
        "holdout_rows": len(holdout),
    }


def noise_floor(labels, replicates):
    """Estimate error on a two-replicate mean under independent equal-variance noise."""
    key = ["unit", "lab", "key"]
    merged = labels.merge(replicates, on=key, validate="one_to_one")
    if len(merged) != len(labels):
        raise ValueError("Noise-floor estimation requires matched coverage and the same aggregation")
    first, second = merged["replicate_1"], merged["replicate_2"]
    if not np.isfinite(merged[["replicate_1", "replicate_2"]]).all().all():
        raise ValueError("Replicate scores must be finite")
    if not np.allclose((first + second) / 2, merged.y):
        raise ValueError("Supplied outcomes must equal the two-replicate mean on the same scale")
    merged["floor"] = (first - second).pow(2) / 4
    merged["mid_error"] = ((merged.sa + merged.sb + np.minimum(merged.sa, merged.sb)) / 2 - merged.y).pow(2)
    by_line = merged.groupby(["lab", "unit"])[["floor", "mid_error"]].mean()
    return (by_line.floor / by_line.mid_error).rename("noise_floor_vs_mid").reset_index()


def registered_noise_summary(runs, rebuilds):
    estimates = {unit: source["noise_mse"] for receipt in rebuilds.values()
                 for unit, source in receipt.get("units", {}).items() if source.get("noise_mse") is not None}
    if "burgold-noise" in rebuilds:
        estimates["BURGOLD25"] = rebuilds["burgold-noise"]["noise_mse"]
    summary = {}
    for split in ("test", "fresh"):
        completion = runs / f"{split}.locked-complete.json"
        if not completion.is_file() or "MID" not in load_json(completion)["completed"]:
            continue
        report = load_json(runs / f"{split}.MID.report.0.json")
        baseline = pd.DataFrame(report["rows"]).query("k == 0").set_index(["lab", "unit"]).mid
        ratios = pd.Series({(lab, unit): estimates[unit] / error for (lab, unit), error in baseline.items()
                            if unit in estimates}, dtype=float)
        covered_ratio = None
        if not ratios.empty:
            covered_ratio = 0.0 if ratios.eq(0).any() else float(np.exp(np.log(ratios).groupby(level=0).mean().mean()))
        summary[split] = {"units": len(baseline), "covered_units": len(ratios),
                          "covered_ratio_vs_mid": covered_ratio,
                          "by_unit": {unit: ratio for (_, unit), ratio in ratios.items()}}
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--runs", type=Path, help="Registered score output directory")
    parser.add_argument("--replicates", type=Path, action="append", default=[])
    parser.add_argument("--candidate-cohort", type=Path, help="Local rebuilt cohort inputs")
    args = parser.parse_args()
    public = ROOT / "data" / "redistributable"
    benchmark, test, fresh = public / "bench_pairs.csv.gz", public / "test_units.csv.gz", ROOT / "data/fresh/SHEN26.csv.gz"
    base, locked, shen = map(pd.read_csv, (benchmark, test, fresh))
    dev = base.loc[~base.lab.isin(TEST_LABS)]
    folds = {lab: compare(dev[dev.lab.ne(lab)], held) for lab, held in dev.groupby("lab")}
    tracks = {"test": compare(dev, locked), "fresh": compare(dev, shen), "test_to_fresh": compare(locked, shen)}
    overlaps = pd.DataFrame(folds).T
    tracked = subprocess.check_output(["git", "ls-files", "-z", "--", "data"], cwd=ROOT).decode().split("\0")
    hits = []
    for path in filter(None, tracked):
        if any(tag in path.upper() for tag in RESTRICTED):
            hits.append(path)
        if path.endswith(".csv.gz"):
            columns = pd.read_csv(ROOT / path, nrows=0).columns
            if "lab" in columns:
                labs = set(pd.read_csv(ROOT / path, usecols=["lab"]).lab)
                hits.extend(f"{path}: {lab}" for lab in sorted(labs & RESTRICTED))
    history = pd.read_csv(ROOT / "leaderboard/rows.csv.gz", usecols=["split", "unit", "lab", "model", "k", "draw"])
    result = {
        "timestamp_ist": datetime.now(IST).isoformat(timespec="seconds"),
        "label_artifact_sha256": {path.relative_to(ROOT).as_posix(): digest(path) for path in (benchmark, test, fresh)},
        "tracked_restricted_lab_hits": hits,
        "public_split_overlap": {"dev_folds": folds, **tracks},
        "dev_overlap_ranges": {column: [float(overlaps[column].min()), float(overlaps[column].max())]
                               for column in ("shared_genes", "shared_pairs")},
        "archived_scoring": {
            key: {"distinct_labs": sorted(set(group.lab)), "units": group.unit.nunique(),
                  "budgets": sorted(set(group.k)), "per_draw_rows": len(group)}
            for key, group in history.groupby("split")
        },
        "external_locked_attempts": {path.name: load_json(path)
                                     for path in sorted(args.runs.glob("*.locked-attempt.json"))} if args.runs else None,
        "replicate_rebuilds": {path.stem: load_json(path) for path in args.replicates},
        "disclosures": {
            "leakage_checks": (
                "For count-based rebuilds, controls and singles set the normalization factors. Query outcomes stay "
                "with the scorer, and the registered adapters receive labels only in training and calibration. "
                "Gene and pair overlap is allowed across labs, and some embedding pretraining overlap is unknown."
            ),
            "conflict_of_interest": (
                "The Tiny Intelligence Lab built Opal-Bench and the Opal-v1-API-K562 entry. The team had seen every "
                "public track before the retrospective round. The same researcher reviewed and ran both holdouts."
            ),
        },
    }
    if args.candidate_cohort:
        candidates = {}
        for split, filename in (("test", "test_units.csv.gz"), ("fresh", "SHEN26.csv.gz")):
            path = args.candidate_cohort / filename
            table = pd.read_csv(path, usecols=["lab", "unit", "key", "y"], float_precision="round_trip")
            labels = table[["unit", "key", "y"]].sort_values(["unit", "key"]).to_csv(index=False, lineterminator="\n")
            candidates[split] = {"input_sha256": digest(path), "labels_sha256": sha256(labels.encode()).hexdigest(),
                                 "labs": table.lab.nunique(), "units": table.unit.nunique(), "pairs": len(table)}
        result["unapproved_candidate_cohorts"] = candidates
        dev_path = args.candidate_cohort / "bench_pairs.csv.gz"
        if dev_path.is_file():
            train = pd.read_csv(dev_path, usecols=["lab", "key", "a", "b"])
            result["rebuilt_development"] = {"input_sha256": digest(dev_path), "labs": sorted(set(train.lab)),
                                             "lab_pair_rows": len(train)}
            held = gene_split_rows(train.assign(fa=train.a.map(gene_fold), fb=train.b.map(gene_fold)))
            result["supplemental_gene_folds"] = {
                lab: {str(fold): int(n) for fold, n in rows.groupby("fold").size().items()}
                for lab, rows in held.groupby("lab")
            }
            result["rebuilt_split_overlap"] = {
                split: compare(train, pd.read_csv(args.candidate_cohort / filename, usecols=["lab", "a", "b"]))
                for split, filename in (("test", "test_units.csv.gz"), ("fresh", "SHEN26.csv.gz"))
            }
    if args.runs:
        result["registered_noise_vs_mid"] = registered_noise_summary(args.runs, result["replicate_rebuilds"])
    supplemental = ROOT / "leaderboard/supplemental-results.json"
    if supplemental.is_file():
        receipts = load_json(supplemental)
        completed = len(receipts["completed"])
        earlier = len(receipts["previous_attempts"])
        failed = sum(item["attempt"] is not None for item in receipts["failed"])
        result["supplemental_attempts"] = {"completed": completed, "attempted": completed + earlier + failed,
                                           "earlier_attempts": earlier}
    write_json(args.out, result)
    print(json.dumps({key: value for key, value in result.items() if key != "public_split_overlap"}, indent=2))


if __name__ == "__main__":
    main()
