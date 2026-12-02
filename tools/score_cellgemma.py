"""Select CellGemma on rebuilt dev and score both finalists once with the registered worker."""

import argparse
from datetime import datetime
import json
import os
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile

import pandas as pd
import numpy as np
from threadpoolctl import threadpool_limits

from opal_bench.external import cellgemma, score
from tools.external_report import load_runs, summarize
from tools import reproduce_external_report
from tools.precompute_cellgemma import TOKEN_RECEIPT


def variance_strata(data):
    rows = []
    for split, name in (("dev", "bench_pairs.csv.gz"), ("test", "test_units.csv.gz"), ("fresh", "SHEN26.csv.gz")):
        unit = "lab" if split == "dev" else "unit"
        growth = pd.read_csv(data / name, usecols=[unit, "y"])
        variance = growth.groupby(unit).y.var(ddof=0)
        percentile = (variance.rank(method="average") - 0.5) / len(variance)
        levels = pd.cut(percentile, (0, 1 / 3, 2 / 3, 1), labels=("Low", "Middle", "High"))
        rows.extend(dict(split=split, unit=name, variance_stratum=level) for name, level in levels.items())
    return rows


def render_local_leaderboard(directory, finalists, candidates):
    with TemporaryDirectory(dir=directory) as work:
        staging = Path(work)
        archive_path = staging / cellgemma.COHORT_ARCHIVE.name
        copyfile(cellgemma.COHORT_ARCHIVE, archive_path)
        names = {"selection.json", "comparison.json", "variance-strata.json"}
        names.update(f"{method}.selection.json" for method in score.CELLGEMMA)
        for split in ("dev", "test", "fresh"):
            if split != "dev":
                names.update(f"{split}.locked-{suffix}.json" for suffix in ("attempt", "complete"))
            for method in finalists:
                stem = f"{split}.{method}.report.{candidates[method][1]}"
                names.update((f"{stem}.json", f"{stem}.inputs.json", f"{split}.{method}.footprint.json"))
        with ZipFile(archive_path, "a", compression=ZIP_DEFLATED) as archive:
            if any(name.startswith("cellgemma/") for name in archive.namelist()):
                raise ValueError("The leaderboard archive already contains a CellGemma scoring round")
            for name in sorted(names):
                archive.write(directory / name, f"cellgemma/{name}")

        reproduce_external_report.main(["--output", str(staging), "--archive", str(archive_path)])
        leaderboard = cellgemma.COHORT_ARCHIVE.parent
        for name in ("LEADERBOARD.md", "external-results.json", archive_path.name):
            (staging / name).replace(leaderboard / name)
        checksum_file = score.ROOT / "SHA256SUMS.txt"
        entries = [line.split("  ", maxsplit=1)
                   for line in checksum_file.read_text(encoding="utf-8").splitlines()]
        updated = {f"./leaderboard/{name}" for name in ("LEADERBOARD.md", "external-results.json", archive_path.name)}
        checksum_file.write_text("".join(
            f"{score.digest(score.ROOT / path) if path in updated else previous}  {path}\n"
            for previous, path in entries
        ), encoding="utf-8", newline="\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True, help="Locally retained, exact rebuilt cohort")
    parser.add_argument("--cache", type=Path, required=True, help="Checksummed completed GPU precomputation")
    parser.add_argument("--token-dev", action="store_true", help="Run only the completed token head on development")
    args = parser.parse_args(argv)
    args.data = args.data.resolve()
    cache = args.cache.resolve()
    args.output = score.ROOT / "build" / "cellgemma-score"
    registration = cellgemma.registration()
    files, review_hash = cellgemma.verify_cohort(args.data)
    token_head = score.CELLGEMMA[0]
    token_asset = cellgemma.ASSET_FILES[token_head]
    token_path = cache / TOKEN_RECEIPT
    token = score.load_json(token_path) if token_path.is_file() else None
    if token is not None and (
        token["inputs"]["registration_sha256"] != registration["sha256"]
        or token["inputs"]["cohort_files"] != files
        or token["inputs"]["weight_sha256"] not in registration["protocol"]["checkpoint_sha256"].values()
        or token["sha256"] != score.digest(cache / token_asset)
    ):
        parser.error("The token bank differs from the registered model or cohort")
    inference_receipt = cache / "cellgemma-inference.json"
    if args.token_dev:
        if token is None:
            parser.error("The completed GPU token bank receipt is missing")
        methods = (token_head,)
        assets = {token_asset: token["sha256"]}
    else:
        if not inference_receipt.is_file():
            parser.error("The completed GPU inference receipt is missing")
        receipt = score.load_json(inference_receipt)
        required_artifacts = {*cellgemma.ASSET_FILES.values(), "cellgemma-lfc.jsonl.gz"}
        if (receipt["registration_sha256"] != registration["sha256"] or receipt["cohort_files"] != files
                or receipt["model_revision"] != registration["protocol"]["revision"]
                or set(receipt["artifacts"]) != required_artifacts
                or receipt["artifacts"] != {name: score.digest(cache / name) for name in required_artifacts}):
            parser.error("GPU cache and receipt do not match this registration and cohort")
        methods = score.CELLGEMMA
        assets = receipt["artifacts"]
    if any((args.output / f"{split}.locked-attempt.json").exists() for split in ("test", "fresh")):
        parser.error("A holdout attempt already exists in this round")
    args.output.mkdir(parents=True, exist_ok=True)
    signature = score.protocol_hash()
    os.environ["OPAL_BENCH_EXTERNAL_WORKER"] = signature
    os.environ["OPAL_BENCH_EXTERNAL_ASSETS"] = str(cache)
    code = {path.relative_to(score.ROOT).as_posix(): score.digest(path)
            for path in [*sorted((score.ROOT / "src").rglob("*.py")), Path(__file__).resolve()]}
    args.split = "dev"
    candidates = {}
    full_inference_hash = None if args.token_dev else score.digest(inference_receipt)
    token_hash = score.digest(token_path) if token is not None else full_inference_hash
    fingerprints = {
        method: dict(protocol=signature, cellgemma_registration=registration["sha256"], code=code,
                     source_review_sha256=review_hash, assets={cellgemma.ASSET_FILES[method]: assets[cellgemma.ASSET_FILES[method]]},
                     inference_receipt_sha256=token_hash if method == token_head else full_inference_hash,
                     files={"bench_pairs.csv.gz": files["bench_pairs.csv.gz"]})
        for method in methods
    }
    for method in methods:
        trials = [score._selection(score._run_job(args, method, i, "select", fingerprints[method])["rows"])
                  for i in range(len(registration["protocol"]["routes"][method]["grid"]))]
        config = min(range(len(trials)), key=trials.__getitem__)
        candidates[method] = (trials[config], config)
        score.write_json(args.output / f"{method}.selection.json",
                         dict(winner=config, grid_log_ratios=trials, inputs=fingerprints[method]))
    if args.token_dev:
        result = score._run_job(args, token_head, candidates[token_head][1], "report", fingerprints[token_head])
        score.write_json(args.output / f"dev.{token_head}.footprint.json",
                         {**result["footprint"], **token["footprint"], "gpu": token["gpu"], "torch": token["torch"]})
        return
    route_a = min(score.CELLGEMMA[:2], key=lambda method: candidates[method][0])
    finalists = (route_a, score.CELLGEMMA[2])
    winner = min(finalists, key=lambda method: candidates[method][0])
    score.write_json(args.output / "selection.json", dict(route_a=route_a, registered=winner))
    for split, holdout in (("dev", None), ("test", "test_units.csv.gz"), ("fresh", "SHEN26.csv.gz")):
        args.split = split
        if holdout:
            score._verify_locked_cohort(args.data, split)
            score.write_json(args.output / f"{split}.locked-attempt.json",
                             dict(timestamp_ist=datetime.now(score.IST).isoformat(timespec="seconds"),
                                  files={holdout: files[holdout]}, source_review_sha256=review_hash,
                                  registration_sha256=registration["sha256"],
                                  methods={m: candidates[m][1] for m in finalists}), exclusive=True)
        completed, failed = [], []
        for method in finalists:
            fingerprint = fingerprints[method]
            if holdout:
                fingerprint = {**fingerprint, "files": {**fingerprint["files"], holdout: files[holdout]}}
            try:
                result = score._run_job(args, method, candidates[method][1], "report", fingerprint)
            except RuntimeError:
                if holdout is None:
                    raise
                failed.append(method)
                continue
            score.write_json(args.output / f"{split}.{method}.footprint.json",
                             {**result["footprint"], **receipt["footprint"], "decoder_contexts": receipt["decoders"]})
            completed.append(method)
        if holdout:
            score.write_json(args.output / f"{split}.locked-complete.json",
                             dict(completed=completed, failed=failed), exclusive=True)

    new, _, _ = load_runs(args.output, {"dev", "test", "fresh"}, set(finalists))
    # Compare each route against the same frozen archive roster. Only the dev winner belongs on the board.
    reference = []
    with ZipFile(cellgemma.COHORT_ARCHIVE) as archive:
        for entry in archive.namelist():
            if entry.startswith("registered/") and ".report." in entry and not entry.endswith(".inputs.json"):
                reference.append(pd.DataFrame(json.loads(archive.read(entry))["rows"]))
    reference = pd.concat(reference)
    anchor = reference.loc[reference.model.eq("MID"), ["split", "lab", "unit", "k", "draw", "mid"]]
    anchor_keys = ["split", "lab", "unit", "k", "draw"]
    paired = new.merge(anchor, on=anchor_keys, how="left", suffixes=("", "_reference"), validate="many_to_one")
    if not np.allclose(paired.mid, paired.mid_reference, atol=0, rtol=1e-12):
        raise ValueError("CellGemma rows disagree with the archived MID errors")
    reference_adapted = reference.loc[reference.k.gt(0) & reference.model.ne("FS_LIN5_lam")].copy()
    reference_adapted["model"] += " + k-shot"
    frozen = reference.model.ne("FS_LIN5_lam")
    reference.loc[frozen, "mse"] = reference.loc[frozen, "frozen_mse"]
    reference = pd.concat([reference.loc[frozen | reference.k.gt(0)], reference_adapted])
    comparisons = {}
    with threadpool_limits(limits=1):
        for method in finalists:
            rows = new[new.model.isin([method, f"{method} + k-shot"])]
            comparisons[method] = {f"{split}/{k}": summarize(group)
                                   for (split, k), group in pd.concat([reference, rows]).groupby(["split", "k"])}
    score.write_json(args.output / "comparison.json", dict(registered=winner, routes=comparisons))
    score.write_json(args.output / "variance-strata.json", variance_strata(args.data))
    if all(set(score.load_json(args.output / f"{split}.locked-complete.json")["completed"]) == set(finalists)
           for split in ("test", "fresh")):
        render_local_leaderboard(args.output, finalists, candidates)


if __name__ == "__main__":
    main()
