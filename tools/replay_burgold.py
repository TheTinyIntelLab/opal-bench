"""Replay the registered comparison with corrected BURGOLD25 outcomes."""

import argparse
from datetime import datetime
import hashlib
from importlib import import_module
from importlib.metadata import distribution
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from zipfile import ZipFile

import numpy as np
import pandas as pd
import psutil

from opal_bench import fewshot
from opal_bench import embedding_heads
from opal_bench.external import score
from opal_bench.external.common import linear_embedding


SCIMILARITY = "SCimilarity-ridge"
GRID = ((16, 10), (32, 100), (64, 1000))
FILES = ("bench_pairs.csv.gz", "test_units.csv.gz", "SHEN26.csv.gz")


def registration():
    receipt = score.load_json(score.ROOT / "PREREG_EXTERNAL.sha256.json")["burgold_and_reporting"]
    source = json.dumps(receipt["protocol"], sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()
    if hashlib.sha256(source).hexdigest() != receipt["sha256"]:
        raise ValueError("BURGOLD25 amendment checksum mismatch")
    return receipt


def strata_from_lines(lines):
    grouped = lines.groupby("key", sort=False)[["sa", "sb"]]
    values = grouped.var(ddof=0).mean(axis=1)
    values = values.loc[grouped.size().ge(2)]
    percentile = (values.rank(method="average") - 0.5) / len(values)
    return pd.cut(percentile, (0, 1 / 3, 2 / 3, 1), labels=("low", "mid", "high")).astype(str)


def load_strata_sources(data, local):
    dev_labs = set(pd.read_csv(data / FILES[0], usecols=["lab"]).lab) - set(fewshot.TEST_LABS)
    columns = ["lab", "unit", "key", "sa", "sb"]
    screens, paths = [], []
    for path in sorted((local / "rebuild-sources").glob("*.candidate.csv.gz")):
        screen = pd.read_csv(path, usecols=columns)
        screen = screen.loc[screen.lab.isin(dev_labs)]
        if not screen.empty:
            screens.append(screen)
            paths.append(path)
    if not screens:
        raise ValueError("No independently rebuilt development lines are available")
    lines = pd.concat(screens, ignore_index=True)
    if set(lines.lab) != dev_labs or lines.duplicated(["lab", "unit", "key"]).any():
        raise ValueError("Reference lines must cover every development lab without duplicate pairs within a line")
    return lines, paths


def verify_assets(method, local, frozen):
    if method in score.METHODS:
        module = import_module(f"opal_bench.external.{score.METHODS[method]}")
        paths = [local / "prepared" / name for name in module.ASSETS]
    elif method in embedding_heads.HUB_BANKS:
        folder = local / "hub" / "embeddings" / embedding_heads.HUB_BANKS[method][0]
        paths = [folder / "embeddings.npz", folder / "genes.tsv", local / "hub" / "master_gene_table.csv"]
    elif method in ("GenePT-ridge", "ESM2-ridge"):
        paths = [Path(os.environ["OPAL_BENCH_EMBEDDINGS"]) / f"semantic-{method[:-6]}" / "embedding.npz"]
    elif method == score.OPAL:
        from opal_bench.opal_v1 import K562_TASK

        bundle = local / "opal-k562-only"
        task = bundle / "tasks" / K562_TASK
        paths = [bundle / "manifest.json", task / "checkpoint.npz", task / "schema.npz"]
        wheel = distribution("opal-research")
        if wheel.version != "1.0.0" or hashlib.sha256(wheel.read_text("RECORD").encode()).hexdigest() != frozen["opal-wheel-record"]:
            raise ValueError("The installed Opal wheel differs from the archived evaluation")
    else:
        paths = []
    hashes = {path.name: score.digest(path) for path in paths}
    if any(frozen[name] != digest for name, digest in hashes.items()):
        raise ValueError(f"{method} assets differ from the archived evaluation")
    return hashes


def scimilarity_selection(output, data_hashes, assets):
    metrics = []
    for config in range(len(GRID)):
        trial = output / f"dev.{SCIMILARITY}.select.{config}.json"
        attempt = score.load_json(trial.with_suffix(".attempt.json"))
        if (attempt["registration_sha256"] != assets["registration_sha256"] or attempt["config"] != config
                or attempt["data_sha256"] != data_hashes or attempt["assets"] != assets):
            raise ValueError(f"SCimilarity development inputs changed for config {config}")
        rows = score.load_json(trial)["rows"]
        if not rows or any(row["split"] != "dev" or row["model"] != SCIMILARITY for row in rows):
            raise ValueError(f"Unexpected SCimilarity development scores for config {config}")
        metrics.append(score._selection(rows))
    if not np.isfinite(metrics).all():
        raise ValueError("Non-finite SCimilarity development scores")
    return {"winner": int(np.argmin(metrics)), "grid_log_ratios": metrics}


def worker(args):
    from itertools import chain

    started = time.process_time()
    fit_time = prediction_time = 0.0
    process = psutil.Process()
    strata = {}
    if args.stage == "report":
        lines, _ = load_strata_sources(args.data, args.local)
        strata["all"] = strata_from_lines(lines)
        if args.split == "dev":
            for lab in lines.lab.unique():
                strata[lab] = strata_from_lines(lines.loc[lines.lab.ne(lab)])
    units = fewshot.units(args.split, args.data, fresh_path=args.data / FILES[2])
    if args.split != "dev":
        first = next(units)
        score._lock_worker_io(args.data)
        units = chain((first,), units)
    if args.method == SCIMILARITY:
        factory = lambda train: linear_embedding(train, "scimilarity", GRID[args.config])
    else:
        factory = score._factory(args.method, args.config, args.split, args.stage)
    repeats = 5 if args.stage == "select" else (50 if args.split == "fresh" else 20)
    rows, by_stratum = [], []
    size = params = 0
    predictor = None
    for unit, lab, screen, train, seed in units:
        if predictor is None or args.split == "dev":
            fit_start = time.process_time()
            predictor = factory(fewshot.predictor_inputs(train, labeled=True))
            fit_time += time.process_time() - fit_start
            params = max(params, predictor.params)
        groups = (screen.key.map(strata.get(lab, strata["all"])).fillna("unknown").to_numpy()
                  if strata else None)
        for k, draw, mask in fewshot.draws(screen, args.split, seed, budgets=score.BUDGETS, repeats=repeats):
            cal = fewshot.predictor_inputs(screen.loc[mask], labeled=True)
            ev = fewshot.predictor_inputs(screen.loc[~mask])
            target = screen.loc[~mask, "y"].to_numpy()
            predict_start = time.process_time()
            frozen, adapted = predictor.predict_both(cal, ev)
            prediction_time += time.process_time() - predict_start
            frozen = fewshot.prediction_vector(frozen, len(ev), args.method)
            adapted = fewshot.prediction_vector(adapted, len(ev), args.method)
            errors = np.square(np.column_stack((adapted, frozen, ev.MID.to_numpy())) - target[:, None])
            mse, frozen_mse, mid = errors.mean(axis=0)
            identity = dict(split=args.split, unit=unit, lab=lab, k=k, draw=draw, model=args.method)
            rows.append(dict(**identity, mse=mse, frozen_mse=frozen_mse, mid=mid))
            if groups is not None:
                held = groups[~mask]
                for group in np.unique(held):
                    member = held == group
                    mse, frozen_mse, mid = errors[member].mean(axis=0)
                    by_stratum.append(dict(**identity, stratum=group, pairs=int(member.sum()),
                                          mse=mse, frozen_mse=frozen_mse, mid=mid))
            size += len(ev)
            if time.process_time() - started > score.CAP_CPU or score._peak_ram(process) > score.CAP_RAM:
                raise RuntimeError("Registered worker resource ceiling exceeded")
    profile = dict(peak_ram_mib=score._peak_ram(process) / 2**20, cpu_s=time.process_time() - started,
                   training_cpu_s=fit_time, inference_cpu_s_per_1000=1000 * prediction_time / size,
                   params=params, calibration_params=predictor.calibration_params)
    staging = args.result.with_suffix(".tmp")
    with staging.open("w", encoding="utf-8") as stream:
        json.dump(dict(rows=rows, strata=by_stratum, footprint=profile), stream, separators=(",", ":"), allow_nan=False)
    staging.replace(args.result)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", type=Path, required=True)
    parser.add_argument("--data", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--split", choices=("dev", "test", "fresh"), default="test")
    parser.add_argument("--method")
    parser.add_argument("--worker", action="store_true")
    parser.add_argument("--stage", choices=("select", "report"), default="report")
    parser.add_argument("--config", type=int)
    parser.add_argument("--result", type=Path)
    parser.add_argument("--scimilarity-assets", type=Path, help="Directory containing the SCimilarity bank and receipt")
    parser.add_argument("--retry", action="store_true", help="Preserve a failed attempt and run its frozen configuration again")
    args = parser.parse_args(argv)
    receipt = registration()
    if args.worker:
        return worker(args)
    if args.stage == "select" and (args.method != SCIMILARITY or args.split != "dev" or args.config not in range(len(GRID))):
        parser.error("Selection requires SCimilarity-ridge on dev and a registered --config (0, 1, or 2)")
    if args.stage == "report" and args.config is not None:
        parser.error("Report configurations come from the registered development results")
    archive = score.ROOT / "leaderboard" / "external-receipts.zip"
    with ZipFile(archive) as source:
        registered = json.loads(source.read("registered/test.locked-attempt.json"))["methods"]
        expected = json.loads(source.read("registered/source-review.json"))["files"]
        frozen = {method: json.loads(source.read(f"registered/test.{method}.report.{config}.inputs.json"))["assets"]
                  for method, config in registered.items()}
    original = args.local / "candidate-cohort"
    if {name: score.digest(original / name) for name in FILES} != expected:
        parser.error("Local original cohort does not match the archived input review")
    data_hashes = {name: score.digest(args.data / name) for name in FILES}
    if any(data_hashes[name] != expected[name] for name in (FILES[0], FILES[2])):
        parser.error("Development and SHEN26 must match the archived inputs")
    rebuild = score.load_json(args.local / "burgold-cas9-audit.json")
    if data_hashes[FILES[1]] != rebuild["corrected_test_sha256"]:
        parser.error("The corrected locked cohort does not match the BURGOLD25 rebuild receipt")
    old, new = [pd.read_csv(directory / FILES[1]) for directory in (original, args.data)]
    other = old.lab.ne("BURGOLD25")
    if (not old.loc[other].equals(new.loc[other])
            or not old[["lab", "unit", "key"]].equals(new[["lab", "unit", "key"]])
            or old.loc[~other, "y"].equals(new.loc[~other, "y"])):
        parser.error("The corrected locked dataset must change only BURGOLD25 effects on the existing keys")
    os.environ["OPAL_BENCH_EXTERNAL_ASSETS"] = str(args.local / "prepared")
    os.environ["OPAL_BENCH_GENE_HUB"] = str(args.local / "hub")
    os.environ["OPAL_V1_DIR"] = str(args.local / "opal-k562-only")
    methods = [args.method] if args.method else registered
    if set(methods) - {*registered, SCIMILARITY}:
        parser.error("Unknown registered method")
    args.output.mkdir(parents=True, exist_ok=True)
    failed = []
    for method in methods:
        if method == SCIMILARITY:
            folder = args.scimilarity_assets or args.local / "prepared"
            bank = folder / "scimilarity.npz"
            bank_receipt = bank.with_suffix(".json")
            if not bank.is_file() or not bank_receipt.is_file():
                parser.error("The checksummed SCimilarity bank is missing")
            assets = score.load_json(bank_receipt)
            if assets["bank_sha256"] != score.digest(bank) or assets["registration_sha256"] != receipt["sha256"]:
                parser.error("SCimilarity bank checksum mismatch")
            if args.stage == "select":
                config = args.config
            else:
                choice = scimilarity_selection(args.output, data_hashes, assets)
                selected = args.output / f"{SCIMILARITY}.selection.json"
                if selected.is_file():
                    if score.load_json(selected) != choice:
                        parser.error("The SCimilarity selection receipt differs from the registered development trials")
                else:
                    score.write_json(selected, choice, exclusive=True)
                config = choice["winner"]
        else:
            config = registered[method]
            assets = verify_assets(method, args.local, frozen[method])
        stem = f"{args.split}.{method}.{args.stage}.{config}"
        result = args.output / f"{stem}.json"
        if result.is_file():
            continue
        attempt_path = args.output / f"{stem}.attempt.json"
        failure_path = args.output / f"{stem}.failure.json"
        if attempt_path.exists():
            if not args.retry or not failure_path.is_file():
                parser.error(f"{stem} already has an attempt receipt")
            retry = len(list(args.output.glob(f"{stem}.retry.*.json"))) + 1
            score.write_json(args.output / f"{stem}.retry.{retry}.json",
                             dict(attempt=score.load_json(attempt_path), failure=score.load_json(failure_path),
                                  reason="Restore scoring dependencies and memory availability"), exclusive=True)
        command = [sys.executable, "-m", "tools.replay_burgold", "--worker", "--stage", args.stage,
                   "--local", str(args.local), "--data", str(args.data), "--output", str(args.output),
                   "--split", args.split, "--method", method, "--config", str(config), "--result", str(result)]
        print(f"{datetime.now(score.IST).isoformat(timespec='seconds')} {stem}", flush=True)
        attempt = dict(timestamp_ist=datetime.now(score.IST).isoformat(timespec="seconds"),
                       registration_sha256=receipt["sha256"], config=config,
                       data_sha256=data_hashes,
                       runner_sha256=score.digest(Path(__file__)), assets=assets)
        score.write_json(attempt_path, attempt, exclusive=not args.retry)
        environment = {**os.environ, **score.THREADS}
        if method not in {"GEARS-fitness", score.OPAL}:
            environment.pop("PYTHONPATH", None)
        if method == SCIMILARITY:
            environment["OPAL_BENCH_EXTERNAL_ASSETS"] = str(folder)
        completed = subprocess.run(command, env=environment)
        if completed.returncode or not result.is_file():
            score.write_json(failure_path, dict(exit_code=completed.returncode, result_available=result.is_file()))
            failed.append(stem)
        elif failure_path.exists():
            failure_path.unlink()
    if failed:
        raise SystemExit("Replay failed for " + ", ".join(failed))


if __name__ == "__main__":
    main()
