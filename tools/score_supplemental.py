"""Score the preregistered retrospective extensions with the frozen adapter configurations."""

import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import time

import numpy as np
import pandas as pd
import psutil
from threadpoolctl import threadpool_limits

from opal_bench import data, embedding_heads, fewshot as F, metrics
from opal_bench.external import score
from opal_bench.external.common import GrowthPredictor

REGISTRATION = score.ROOT / "leaderboard" / "supplemental-registration.json"
RECEIPTS = score.ROOT / "leaderboard" / "external-results.json"


def plan_hash(plan):
    canonical = json.dumps(plan, sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()
    return hashlib.sha256(canonical).hexdigest()


def load_registration():
    receipt = score.load_json(REGISTRATION)
    previous = None
    for entry in (receipt, receipt["amendment"], receipt["embedding_head_retry"]):
        plan = entry["plan"]
        if (plan_hash(plan) != entry["sha256"]
                or (previous is not None and plan["original_sha256"] != previous)):
            raise ValueError("Supplemental registration chain does not match its checksums")
        previous = entry["sha256"]
    return receipt


def load_rerun(directory, registration):
    receipt = score.load_json(directory / "rerun-plan.json")
    plan = receipt["plan"]
    if (plan_hash(plan) != receipt["sha256"]
            or plan["original_sha256"] != registration["embedding_head_retry"]["sha256"]
            or plan["methods"] != registration["plan"]["methods"]):
        raise ValueError("Rerun registration differs from the frozen roster")
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, required=True, help="Local rebuilt development cohort")
    parser.add_argument("--abbvie", type=Path, required=True, help="Local published-abundance candidate")
    parser.add_argument("--output", type=Path, required=True, help="New, local output directory")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--prepare", action="store_true", help="Hash-stamp a new full-roster rerun before scoring")
    mode.add_argument("--method", help="Score a registered method in a prepared rerun directory")
    args = parser.parse_args()
    receipt = load_registration()
    plan = receipt["plan"]
    retry = receipt["embedding_head_retry"]
    if args.output.resolve().is_relative_to(score.ROOT):
        parser.error("Keep rerun receipts outside the checkout")
    if args.method is not None and args.method not in plan["methods"]:
        parser.error("Choose one of the 24 registered methods")
    results = score.load_json(RECEIPTS)
    selections = results["registered_selections"]
    scored_inputs = results["registered_report_inputs"]["test"]
    frozen_payload = json.dumps([selections, scored_inputs], sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(frozen_payload).hexdigest() != plan["frozen_receipts_sha256"]:
        parser.error("Frozen selection or locked scoring receipts differ from the registration")
    if (score.digest(args.data / "bench_pairs.csv.gz") != plan["input_sha256"]["dev"]
            or score.digest(args.abbvie) != plan["input_sha256"]["abbvie"]):
        parser.error("Local inputs differ from the registration")
    if not args.abbvie.resolve().is_relative_to(args.data.resolve().parent / "rebuild-sources"):
        parser.error("Keep restricted inputs under the guarded local rebuild-sources directory")
    if args.prepare:
        args.output.mkdir(parents=True, exist_ok=True)
        if any(args.output.iterdir()):
            parser.error("Prepare a new, empty rerun directory")
        rerun_plan = {"timestamp_ist": datetime.now(score.IST).isoformat(timespec="seconds"),
                      "original_sha256": retry["sha256"], "methods": plan["methods"],
                      "runner_sha256": score.digest(Path(__file__))}
        score.write_json(args.output / "rerun-plan.json",
                         {"plan": rerun_plan, "sha256": plan_hash(rerun_plan)}, exclusive=True)
        return
    rerun = load_rerun(args.output, receipt)
    if rerun["plan"]["runner_sha256"] != score.digest(Path(__file__)):
        parser.error("The rerun was prepared with different scorer code")
    frozen = scored_inputs[args.method]
    code = frozen["code"] | plan["release_code_overrides"] | retry["plan"]["code_overrides"]
    for name, checksum in code.items():
        if score.digest(score.ROOT / Path(name.replace("\\", "/"))) != checksum:
            parser.error(f"Adapter source differs from the frozen selection: {name}")
    method = args.method
    assets = frozen["assets"]
    paths = []
    if method in score.METHODS:
        from importlib import import_module

        module = import_module(f"opal_bench.external.{score.METHODS[method]}")
        paths = [Path(os.environ["OPAL_BENCH_EXTERNAL_ASSETS"]) / name for name in module.ASSETS]
    if method in embedding_heads.HUB_BANKS:
        root = Path(os.environ["OPAL_BENCH_GENE_HUB"])
        folder = root / "embeddings" / embedding_heads.HUB_BANKS[method][0]
        paths = [folder / "embeddings.npz", folder / "genes.tsv", root / "master_gene_table.csv"]
    if method in ("GenePT-ridge", "ESM2-ridge"):
        paths = [Path(os.environ["OPAL_BENCH_EMBEDDINGS"]) / f"semantic-{method[:-6]}" / "embedding.npz"]
    if method == score.OPAL:
        from importlib.metadata import distribution
        from opal_bench.opal_v1 import K562_TASK

        root = Path(os.environ["OPAL_V1_DIR"])
        task = root / "tasks" / K562_TASK
        paths = [root / "manifest.json", task / "checkpoint.npz", task / "schema.npz"]
        wheel = distribution("opal-research")
        record = hashlib.sha256(wheel.read_text("RECORD").encode()).hexdigest()
        if wheel.version != "1.0.0" or record != assets["opal-wheel-record"]:
            parser.error("Use the registered Opal wheel")
    for path in paths:
        if score.digest(path) != assets[path.name]:
            parser.error(f"Asset differs from the frozen selection: {path.name}")

    destination = args.output / f"{method}.json"
    score.write_json(args.output / f"{method}.attempt.json",
                     {"timestamp_ist": datetime.now(score.IST).isoformat(timespec="seconds"),
                      "registration_sha256": rerun["sha256"]}, exclusive=True)
    start = time.process_time()
    process = psutil.Process()
    dev = data.load_pairs(args.data)
    dev["unit"] = dev.lab
    abbvie = F._basic(pd.read_csv(args.abbvie))
    # All rows are loaded before the adapter can run.
    score._lock_worker_io(args.data)
    config = selections[method]["winner"]
    factory = score._factory(method, config, "test", "report")
    cross_lab_factory = score._factory(method, config, "dev", "report") if method == "GenePert" else factory
    records = {"abbvie": [], "b": [], "c": []}
    with threadpool_limits(limits=1):
        train = dev[F.PREDICTOR_COLUMNS + ["y"]]
        predictor = cross_lab_factory(train)
        for unit, screen in abbvie.groupby("unit", sort=True):
            seed = lambda k, draw: F.mseed("abbvie-supplement", unit, k, draw)
            for k, draw, mask in F.draws(screen, "test", seed, budgets=score.BUDGETS):
                if k == 0 and method == "FS_LIN5_lam":
                    continue
                cal = screen.loc[mask, F.PREDICTOR_COLUMNS + ["y"]]
                ev = screen.loc[~mask, F.PREDICTOR_COLUMNS]
                y = screen.loc[~mask, "y"].to_numpy()
                frozen_point, adapted = predictor.predict_both(cal, ev)
                baseline = float(np.mean((ev.MID.to_numpy() - y) ** 2))
                for variant, values in (("frozen", frozen_point), ("k-shot", adapted)):
                    if (variant == "k-shot" and k == 0) or (variant == "frozen" and method == "FS_LIN5_lam"):
                        continue
                    prediction = F.prediction_vector(values, len(ev), method)
                    records["abbvie"].append({"unit": unit, "k": k, "draw": draw, "variant": variant,
                                              "mse": float(np.mean((prediction - y) ** 2)), "mid": baseline})
                if time.process_time() - start > score.CAP_CPU or score._peak_ram(process) > score.CAP_RAM:
                    raise RuntimeError("Worker exceeded the supplemental resource ceiling")

        # Task b follows the historical within-lab gene split. Use measured training-fold pairs
        # for target calibration, so neither endpoint of a held-out pair is visible in calibration.
        for (lab, fold), held in data.gene_split_rows(dev).groupby(["lab", "fold"]):
            allowed = dev[data.gene_split_train_mask(dev, lab, fold)]
            if len(allowed) < 20:
                raise ValueError(f"Fewer than 20 eligible calibration pairs in {lab} fold {fold}")
            ev = held[F.PREDICTOR_COLUMNS]
            train = allowed[F.PREDICTOR_COLUMNS + ["y"]]
            # The fixed K562 checkpoint's training genes lack a verified fold-specific roster.
            if method == score.OPAL:
                predictor = GrowthPredictor(lambda rows: rows.MID.to_numpy())
            elif method in score.LEGACY_HEADS:
                head = embedding_heads.METHODS[method](train, intervals=False)
                empty = train.iloc[:0]
                predictor = GrowthPredictor(lambda rows: head(empty, rows))
            else:
                predictor = factory(train)
            cal = train.loc[data.calibration_mask(train)]
            point = F.prediction_vector(predictor(cal, ev), len(ev), method)
            y = held.y.to_numpy()
            records["b"].append({"lab": lab, "fold": int(fold), "n": len(ev),
                                 "sse": float(np.sum((point - y) ** 2)),
                                 "mid_sse": float(np.sum((ev.MID.to_numpy() - y) ** 2))})
            if time.process_time() - start > score.CAP_CPU or score._peak_ram(process) > score.CAP_RAM:
                raise RuntimeError("Worker exceeded the supplemental resource ceiling")

        # Task c uses the historical strong-negative label and ADD minus predicted growth.
        for lab, screen in dev.groupby("lab"):
            train = dev.loc[dev.lab.ne(lab), F.PREDICTOR_COLUMNS + ["y"]]
            predictor = cross_lab_factory(train)
            mask = data.calibration_mask(screen)
            cal = screen.loc[mask, F.PREDICTOR_COLUMNS + ["y"]]
            ev = screen.loc[~mask, F.PREDICTOR_COLUMNS]
            point = F.prediction_vector(predictor(cal, ev), len(ev), method)
            labels = screen.loc[~mask, "strong_neg"]
            records["c"].append({"lab": lab, "auroc": metrics.auroc(labels, ev.ADD - point)})
            if time.process_time() - start > score.CAP_CPU or score._peak_ram(process) > score.CAP_RAM:
                raise RuntimeError("Worker exceeded the supplemental resource ceiling")
    score.write_json(destination, {"registration_sha256": rerun["sha256"], "model": method,
                                   "completed_ist": datetime.now(score.IST).isoformat(timespec="seconds"),
                                   "scores": records}, exclusive=True)


if __name__ == "__main__":
    main()
