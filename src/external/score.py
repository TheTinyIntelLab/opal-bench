"""Score one external adapter per CPU process with resumable development checkpoints."""

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import importlib
from importlib.metadata import distribution
from itertools import chain
import json
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
from zipfile import ZipFile

from ..numerical_env import THREADS, pin_threads, record as numerical_environment

# Workers inherit the pin through THREADS. Pin here as well, before opal_v1 loads NumPy.
pin_threads()

from ..opal_v1 import API_METHOD as OPAL  # noqa: E402

IST = timezone(timedelta(hours=5, minutes=30))
ROOT = Path(__file__).resolve().parents[2]
SHIPPED = ROOT / "data" / "redistributable"
BUDGETS = (0, 5, 10, 20, 50)
CAP_CPU = 600
CAP_RAM = 8_000_000_000
AMENDMENTS = tuple(f"PREREG_EXTERNAL_AMENDMENT_{i:02}" for i in range(1, 12))
DEV_EXCLUSIONS = {"ABBVIE25"}
METHODS = {
    "AE-Linear": "ae_linear",
    "GenePert": "genepert",
    "Geneformer-104M-ridge": "geneformer",
    "scGPT-PCA-ridge": "scgpt",
    "GEARS-fitness": "gears",
    "NG-MC": "ng_mc",
    "DeKegel-RF": "dekegel_rf",
    "NetProp": "netprop",
    "scBIG-module-ridge": "scbig",
    "Singles-ridge": "singles_ridge",
}
ADDITIONS = {
    "ParalogMap-RF": "paralogmap_rf",
    "TL-iGeneCombo": "tl_igenecombo",
    "GAIN-MLP": "gain_mlp",
    "AE-MultiFM-Ridge": "ae_multifm_ridge",
    "scLAMBDA-fitness": "sclambda",
    "TxPert-KG": "txpert_kg",
    "PiLSL-GNN": "pilsl",
}
ADAPTERS = {**METHODS, **ADDITIONS}
RULES = ("ADD", "MIN", "MID", "FS_LIN5_lam")
CELLGEMMA = ("CellGemma-A-token", "CellGemma-A-prompt", "CellGemma-B-response")
LEGACY_HEADS = ("GenePT-ridge", "ESM2-ridge", "Geneformer-v2-ridge", "scGPT-human-ridge",
                "scGPT-pancancer-ridge", "GeneCompass-ridge", "UCE-33L-ridge",
                "scFoundation-ridge", "scPRINT-ridge")


def digest(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest() if sys.version_info >= (3, 11) else _digest_stream(stream)


def _digest_stream(stream):
    hasher = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1 << 20), b""):
        hasher.update(chunk)
    return hasher.hexdigest()


def write_json(path, value, *, exclusive=False):
    if exclusive:
        with path.open("x", encoding="utf-8") as stream:
            json.dump(value, stream, indent=2, allow_nan=False)
            stream.write("\n")
        return
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    temp.replace(path)


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def protocol_hash(document="PREREG_EXTERNAL"):
    if document in AMENDMENTS:
        with ZipFile(ROOT / "leaderboard" / "external-receipts.zip") as archive:
            receipt = json.loads(archive.read(f"protocol/{document}.sha256.json"))
            actual = hashlib.sha256(archive.read(f"protocol/{document}.md")).hexdigest()
    else:
        receipt = load_json(ROOT / f"{document}.sha256.json")
        actual = digest(ROOT / f"{document}.md")
    if receipt["sha256"] != actual:
        raise ValueError("Preregistration hash mismatch")
    return actual


def _verify_locked_cohort(data, split):
    import pandas as pd

    archive = pd.read_csv(ROOT / "leaderboard" / "rows.csv.gz", usecols=["split", "lab", "unit"])
    training_labs = pd.read_csv(data / "bench_pairs.csv.gz", usecols=["lab"]).lab
    if set(training_labs) != set(archive.loc[archive.split.eq("dev"), "lab"]) - DEV_EXCLUSIONS:
        raise ValueError("Clean training data must contain exactly the registered development labs")
    filename = "test_units.csv.gz" if split == "test" else "SHEN26.csv.gz"
    holdout = pd.read_csv(data / filename, usecols=["lab", "unit", "key"])
    expected = set(archive.loc[archive.split.eq(split), ["lab", "unit"]].itertuples(index=False, name=None))
    actual = set(holdout[["lab", "unit"]].itertuples(index=False, name=None))
    if actual != expected or holdout.duplicated(["lab", "unit", "key"]).any():
        raise ValueError("Clean holdout data do not match the registered units and unique pair keys")
    sizes = holdout.groupby(["lab", "unit"]).size()
    if sizes.le(max(BUDGETS)).any():
        raise ValueError("Each registered holdout unit must support every calibration budget")
    if split == "fresh" and not sizes.eq(765).all():
        raise ValueError("Each registered SHEN26 unit requires 765 pairs")


def _factory(name, configuration, split, stage):
    from .. import embedding_heads
    from ..fewshot import Prediction
    from .common import GrowthPredictor

    if name in CELLGEMMA:
        from .cellgemma import make_method

        return lambda train: make_method(train, name, configuration)

    if name in ADAPTERS:
        module = importlib.import_module(f"{__package__}.{ADAPTERS[name]}")
        config = module.CONFIGS[configuration]
        if name == "GenePert":
            if split == "dev":
                return module.make_dev_factory(config, reuse_points=stage == "report")
            return lambda train: module.make_report_method(train, config)
        return lambda train: module.make_method(train, config)
    if name == OPAL:
        from .opal_v1 import make_method

        root = Path(os.environ["OPAL_V1_DIR"])
        return lambda train: make_method(train, root)
    if name in LEGACY_HEADS:
        def factory(train):
            legacy = embedding_heads.METHODS[name](train)

            def point(rows):
                estimate = legacy(train.iloc[:0], rows)
                return estimate.point if isinstance(estimate, Prediction) else estimate

            return GrowthPredictor(point, embedding_heads.PARAMS)
        return factory
    if name == "FS_LIN5_lam":
        from ..fewshot import _fewshot_ridge

        def factory(train):
            predictor = GrowthPredictor(lambda rows: rows.MID.to_numpy())
            predictor.adaptation = lambda cal, ev, residual: _fewshot_ridge(cal, ev) - predictor.point(ev)
            return predictor
        return factory
    return lambda train: GrowthPredictor(lambda rows: rows[name].to_numpy())


def _peak_ram(process):
    if sys.platform == "win32":
        return process.memory_info().peak_wset
    import resource

    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return peak if sys.platform == "darwin" else peak * 1024


def _lock_worker_io(data):
    protected = (data, ROOT / "data", ROOT / "leaderboard", data.parent / "rebuild-sources",
                 data.parent / "restricted", data.parent / "burgold-rebuilt.csv.gz", data.parent / "SHEN26.csv.gz")
    protected = tuple(path.resolve() for path in protected)

    def audit(event, arguments):
        if event in {"socket.connect", "socket.getaddrinfo", "socket.gethostbyname", "socket.sendto",
                     "subprocess.Popen", "os.system", "os.exec", "os.spawn", "os.posix_spawn"}:
            raise PermissionError(f"Locked worker cannot perform {event}")
        if event == "open" and isinstance(arguments[0], (str, bytes, os.PathLike)):
            path = Path(os.fsdecode(os.fspath(arguments[0]))).resolve()
            if any(path.is_relative_to(root) for root in protected):
                raise PermissionError("Locked worker cannot reopen cohort or source files")

    sys.addaudithook(audit)


def _worker(args):
    import numpy as np
    import psutil
    from .. import fewshot as F

    cpu_start = time.process_time()
    repeats = 5 if args.stage == "select" else 20
    if args.split == "fresh" and args.stage != "select":
        repeats = 50
    process = psutil.Process()
    host_platform = platform.platform()
    host_cpu = os.environ.get("PROCESSOR_IDENTIFIER") or platform.processor() or platform.machine()
    rows, fit_time, inference_time, size = [], 0.0, 0.0, 0
    peak_params = 0
    predict = None
    fresh = args.data / "SHEN26.csv.gz" if args.split == "fresh" else None
    units = F.units(args.split, args.data, fresh_path=fresh)
    if args.split != "dev":
        first = next(units, None)  # The scorer loads all cohort files before constructing an adapter.
        if first is None:
            raise ValueError("Scoring produced an empty cohort")
        _lock_worker_io(args.data)
        units = chain((first,), units)
    factory = _factory(args.method, args.config, args.split, args.stage)
    for unit, lab, screen, train, seed in units:
        if args.split == "fresh":
            train = train[~train.lab.isin(F.TEST_LABS)]
        if predict is None or args.split == "dev":
            start = time.process_time()
            train = train[F.PREDICTOR_COLUMNS + ["y"]]
            predict = factory(train)
            fit_time += time.process_time() - start
            peak_params = max(peak_params, predict.params)
        for k, draw, mask in F.draws(screen, args.split, seed, budgets=BUDGETS, repeats=repeats):
            if mask.all():
                continue
            cal = screen.loc[mask, F.PREDICTOR_COLUMNS + ["y"]]
            ev = screen.loc[~mask, F.PREDICTOR_COLUMNS]
            y = screen.loc[~mask, "y"].to_numpy()
            start = time.process_time()
            frozen, adapted = predict.predict_both(cal, ev)
            inference_time += time.process_time() - start
            frozen = F.prediction_vector(frozen, len(ev), args.method)
            adapted = F.prediction_vector(adapted, len(ev), args.method)
            baseline = float(np.mean((ev.MID.to_numpy() - y) ** 2))
            mse = float(np.mean((adapted - y) ** 2))
            frozen_mse = float(np.mean((frozen - y) ** 2))
            if min(baseline, mse, frozen_mse) <= 0:
                raise ValueError("The log-ratio metric requires positive MSE")
            rows.append(dict(split=args.split, unit=unit, lab=lab, k=k, draw=draw, model=args.method,
                             mse=mse, frozen_mse=frozen_mse, mid=baseline))
            size += len(ev)
            if time.process_time() - cpu_start > CAP_CPU or _peak_ram(process) > CAP_RAM:
                raise RuntimeError("Worker exceeded the preregistered resource budget")

    if not rows:
        raise ValueError("Scoring produced an empty cohort")
    write_json(args.output, {
        "rows": rows,
        "footprint": {
            "params": peak_params, "calibration_params": predict.calibration_params,
            "peak_ram_mib": round(_peak_ram(process) / 2**20, 2),
            "training_cpu_s": round(fit_time, 5),
            "inference_cpu_s_per_1000": round(1000 * inference_time / size, 6),
            "cpu": host_cpu,
            "platform": host_platform, "python": platform.python_version(), "threads": 1,
            **({"scoring_cpu_s": round(time.process_time() - cpu_start, 5)} if args.method in CELLGEMMA else {}),
        },
        "numerical_environment": numerical_environment(),
    })


def _selection(rows):
    import numpy as np
    import pandas as pd

    table = pd.DataFrame(rows)
    table["log_ratio"] = np.log(table.mse / table.mid)
    return float(table.groupby(["lab", "k"]).log_ratio.mean().groupby("k").mean().mean())


def _run_job(args, name, config, stage, fingerprint):
    import psutil

    destination = args.output / f"{args.split}.{name}.{stage}.{config}.json"
    receipt = destination.with_suffix(".inputs.json")
    failure = destination.with_suffix(".failure.json")
    if destination.exists() and receipt.exists():
        if load_json(receipt) != fingerprint:
            raise ValueError(f"Inputs changed since scoring {name}. Use a separately recorded round.")
        return load_json(destination)
    if args.split != "dev":
        # A failed attempt remains visible and cannot silently retry the locked test.
        write_json(receipt, fingerprint, exclusive=True)
    command = [sys.executable, "-m", "opal_bench.external.score", "--worker", "--method", name,
               "--split", args.split, "--config", str(config), "--stage", stage,
               "--data", str(args.data), "--output", str(destination)]
    print(f"{datetime.now(IST).isoformat(timespec='seconds')} {args.split} {name} {stage} {config}", flush=True)
    with subprocess.Popen(command, env={**os.environ, **THREADS}) as child:
        monitor = psutil.Process(child.pid)
        started = time.monotonic()
        while child.poll() is None:
            try:
                usage = monitor.cpu_times()
                resident = monitor.memory_info().rss
            except psutil.NoSuchProcess:
                break
            if usage.user + usage.system > CAP_CPU or resident > CAP_RAM or time.monotonic() - started > 2 * CAP_CPU:
                child.kill()
                write_json(failure, {"model": name, "split": args.split, "config": config, "stage": stage,
                                     "timestamp_ist": datetime.now(IST).isoformat(timespec="seconds"),
                                     "reason": "Exceeded registered resource ceiling", "inputs": fingerprint})
                raise RuntimeError(f"{name} exceeded the preregistered resource budget")
            time.sleep(0.2)
        if child.wait():
            write_json(failure, {"model": name, "split": args.split, "config": config, "stage": stage,
                                 "timestamp_ist": datetime.now(IST).isoformat(timespec="seconds"),
                                 "reason": "Scoring worker failed", "inputs": fingerprint})
            raise RuntimeError(f"{name} did not complete")
    if args.split == "dev":
        write_json(receipt, fingerprint)
    return load_json(destination)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split", choices=("dev", "test", "fresh"), required=True)
    parser.add_argument("--method", action="append", choices=(*RULES, *ADAPTERS, *LEGACY_HEADS, OPAL, *CELLGEMMA),
                        required=True)
    parser.add_argument("--data", type=Path, default=SHIPPED)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--config", type=int, default=0, help=argparse.SUPPRESS)
    parser.add_argument("--stage", choices=("select", "report"), default="report", help=argparse.SUPPRESS)
    parser.add_argument("--lock", type=Path, help="Reviewed clean-cohort and artifact manifest")
    parser.add_argument("--resume-dev-selection", action="store_true",
                        help="Reuse the documented GenePert pilot selection receipts for a report-only retry")
    args = parser.parse_args(argv)
    if args.split != "dev":
        for name in args.method:
            if name in ADDITIONS:
                parser.error(f"{name} needs a preregistration amendment before locked scoring")
    signature = protocol_hash()
    amendment = protocol_hash("PREREG_EXTERNAL_AMENDMENT_01") if OPAL in args.method or args.split != "dev" else None
    scope_amendment = protocol_hash("PREREG_EXTERNAL_AMENDMENT_03") if amendment else None
    report_amendment = protocol_hash(AMENDMENTS[4]) if "GenePert" in args.method else None
    if args.worker:
        if os.environ.get("OPAL_BENCH_EXTERNAL_WORKER") != signature:
            parser.error("Run the external comparison through the public entry point")
        if (report_amendment and args.stage == "report"
                and os.environ.get("OPAL_BENCH_GENEPERT_REPORT") != report_amendment):
            parser.error("Restart the GenePert report with the documented pilot selection receipts")
        return _worker(argparse.Namespace(**{**vars(args), "method": args.method[0]}))
    if any(name in CELLGEMMA for name in args.method):
        parser.error("Run the CellGemma candidates through tools.score_cellgemma")
    args.data = args.data.resolve()
    if args.resume_dev_selection and (args.split != "dev" or args.method != ["GenePert"]
                                      or args.data != SHIPPED.resolve()):
        parser.error("Selection receipt reuse applies only to GenePert on the shipped development pilot")
    args.output = args.output.resolve()
    args.output.mkdir(parents=True, exist_ok=True)
    os.environ["OPAL_BENCH_EXTERNAL_WORKER"] = signature
    if report_amendment:
        os.environ["OPAL_BENCH_GENEPERT_REPORT"] = report_amendment
    files = {"bench_pairs.csv.gz": digest(args.data / "bench_pairs.csv.gz")}
    if args.split == "test":
        files["test_units.csv.gz"] = digest(args.data / "test_units.csv.gz")
    if args.split == "fresh":
        files["SHEN26.csv.gz"] = digest(args.data / "SHEN26.csv.gz")
    if args.split != "dev":
        if args.lock is None:
            parser.error("Locked scoring requires a reviewed clean-cohort manifest")
        manifest = load_json(args.lock)
        review_mode = manifest.get("review_mode", "independent")
        cohort = {*RULES, *METHODS, *LEGACY_HEADS, OPAL}
        if (manifest["protocol"] != signature or manifest["split"] != args.split or manifest["files"] != files
                or manifest["amendments"] != [protocol_hash(document) for document in AMENDMENTS]
                or manifest["normalization"] != "independent-singles-controls" or set(manifest["methods"]) != cohort
                or set(args.method) != cohort or len(args.method) != len(cohort)
                or review_mode not in {"independent", "sole-researcher-retrospective"}
                or (review_mode == "sole-researcher-retrospective" and not manifest.get("review_sha256"))):
            parser.error("Locked scoring inputs differ from the reviewed manifest")
        for file, checksum in files.items():
            historical = ROOT / "data" / ("fresh" if file == "SHEN26.csv.gz" else "redistributable") / file
            if historical.is_file() and digest(historical) == checksum:
                parser.error(f"{file} contains historical normalization")
        _verify_locked_cohort(args.data, args.split)

    code = {str(path.relative_to(ROOT)): digest(path) for path in sorted((ROOT / "src").rglob("*.py"))}
    if args.split != "dev" and manifest.get("code") != code:
        parser.error("Locked scorer code differs from the reviewed manifest")
    entries = {}
    for name in args.method:
        module = importlib.import_module(f"{__package__}.{ADAPTERS[name]}") if name in ADAPTERS else None
        inputs = {asset: digest(Path(os.environ["OPAL_BENCH_EXTERNAL_ASSETS"]) / asset)
                  for asset in module.ASSETS} if module else {}
        embedding_bytes = sum((Path(os.environ["OPAL_BENCH_EXTERNAL_ASSETS"]) / asset).stat().st_size
                              for asset in inputs if asset.endswith(".npz"))
        if name == OPAL:
            from ..opal_v1 import GROWTH_MANIFEST_SHA256, K562_TASK

            bundle = Path(os.environ["OPAL_V1_DIR"])
            task = bundle / "tasks" / K562_TASK
            paths = (bundle / "manifest.json", task / "checkpoint.npz", task / "schema.npz")
            inputs = {path.name: digest(path) for path in paths}
            if inputs["manifest.json"] != GROWTH_MANIFEST_SHA256:
                parser.error("Unexpected Opal v1 growth manifest")
            package = distribution("opal-research")
            if package.version != "1.0.0":
                parser.error("Expected the registered Opal v1 wheel")
            inputs["opal-wheel-record"] = hashlib.sha256(package.read_text("RECORD").encode()).hexdigest()
            inputs["amendment"] = amendment
            inputs["scope-amendment"] = scope_amendment
            embedding_bytes = sum(path.stat().st_size for path in paths[1:])
        if name == "GenePert":
            inputs["ridge-amendment"] = protocol_hash(AMENDMENTS[1])
            inputs["batch-amendment"] = protocol_hash(AMENDMENTS[3])
        if name in LEGACY_HEADS:
            from .. import embedding_heads as E

            if name in E.HUB_BANKS:
                root = Path(os.environ["OPAL_BENCH_GENE_HUB"])
                folder = root / "embeddings" / E.HUB_BANKS[name][0]
                bank = folder / "embeddings.npz"
                paths = (bank, folder / "genes.tsv", root / "master_gene_table.csv")
            else:
                bank = Path(os.environ["OPAL_BENCH_EMBEDDINGS"]) / f"semantic-{name[:-6]}" / "embedding.npz"
                paths = (bank,)
            inputs = {path.name: digest(path) for path in paths}
            embedding_bytes = bank.stat().st_size
        fingerprint = dict(protocol=signature, files=files, assets=inputs, code=code)
        if args.split != "dev" and manifest["methods"][name] != inputs:
            parser.error(f"Locked assets changed for {name}")
        if module and len(module.CONFIGS) != 3:
            parser.error(f"{name} must expose the preregistered three-config search grid")
        configs = range(3) if module else ()
        selected = args.output / f"{name}.selection.json"
        if args.resume_dev_selection:
            choice = load_json(selected)
            original = choice["inputs"]
            if any(original[key] != fingerprint[key] for key in ("protocol", "files", "assets")):
                parser.error("The original GenePert selection used different data, assets or protocol")
            for i in configs:
                result = args.output / f"dev.{name}.select.{i}.json"
                if not result.is_file() or load_json(result.with_suffix(".inputs.json")) != original:
                    parser.error(f"Missing or inconsistent original GenePert selection trial {i}")
            winner = choice["winner"]
            fingerprint["original_selection_sha256"] = digest(selected)
        elif args.split == "dev":
            metrics = [_selection(_run_job(args, name, i, "select", fingerprint)["rows"]) for i in configs]
            winner = min(configs, key=metrics.__getitem__) if metrics else 0
            write_json(selected, {"winner": winner, "grid_log_ratios": metrics, "inputs": fingerprint})
        else:
            choice = load_json(selected)
            if (any(choice["inputs"][key] != fingerprint[key] for key in ("protocol", "assets", "code"))
                    or choice["inputs"]["files"]["bench_pairs.csv.gz"] != files["bench_pairs.csv.gz"]):
                parser.error(f"Dev selection is stale for {name}")
            winner = choice["winner"]
        if name == "GenePert":
            fingerprint["report_amendment"] = report_amendment
        entries[name] = (winner, fingerprint, embedding_bytes)
    if args.split != "dev":
        write_json(args.output / f"{args.split}.locked-attempt.json",
                   {"timestamp_ist": datetime.now(IST).isoformat(timespec="seconds"),
                    "manifest_sha256": digest(args.lock), "review_mode": review_mode,
                    "review_sha256": manifest.get("review_sha256"),
                    "methods": {name: entry[0] for name, entry in entries.items()}},
                   exclusive=True)
    failed = []
    for name, (winner, fingerprint, embedding_bytes) in entries.items():
        try:
            result = _run_job(args, name, winner, "report", fingerprint)
        except RuntimeError:
            if args.split == "dev":
                raise
            failed.append(name)
            continue
        write_json(args.output / f"{args.split}.{name}.footprint.json",
                   {**result["footprint"], "embedding_input_bytes": embedding_bytes})
    if args.split != "dev":
        write_json(args.output / f"{args.split}.locked-complete.json",
                   {"timestamp_ist": datetime.now(IST).isoformat(timespec="seconds"),
                    "completed": [name for name in entries if name not in failed], "failed": failed},
                   exclusive=True)


if __name__ == "__main__":
    main()
