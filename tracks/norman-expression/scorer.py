# SPDX-License-Identifier: GPL-3.0-only
"""Isolated single-thread scorer for the norman-expression benchmark track.

Matches Opal-Bench's contract:
  - Anchor baseline: ADD (s_a + s_b) = 100.000
  - Few-shot budgets: k in {0, 5, 10, 20, 50}, 20 MD5-seeded draws per k > 0, 1 draw at k = 0
  - Metrics: all-gene MSE ratio vs ADD, top-20 DE-gene MSE ratio vs ADD,
             composite Norman_Score = 100 / sqrt(Ratio_all * Ratio_de20),
             Pearson delta (all genes & top-20 DE genes)
  - Regimes: 0-seen, 1-seen, 2-seen, and LOCO (86-fold DEV / 126-fold FULL)
  - Caps: CAP_CPU = 600s, CAP_RAM = 8 GB, single-thread BLAS/OMP in isolated subprocess
    (thread variables pinned before NumPy loads in both the parent and the worker)
  - Receipts: SHA-256 hashed JSON in bench/receipts/; holdout runs logged in SPENT_HOLDOUT_LEDGER.json;
    new receipts record the worker's numerical environment
"""
import argparse
import datetime
import gzip
import hashlib
import importlib
import io
import json
import os
import pickle
import subprocess
import sys
import time
from pathlib import Path

from opal_bench.numerical_env import child_environment, pin_threads, record as numerical_environment

pin_threads()

import numpy as np

try:
    import resource
except ImportError:  # Windows: peak RAM falls back to psutil when available
    resource = None

# Paths resolve from this file; the derived matrix stays outside git (see README.md).
BENCH_DIR = Path(__file__).resolve().parent
DATA_PATH = Path(os.environ.get("OPAL_NORMAN_DATA", BENCH_DIR / "data" / "norman_log2.npz"))
SPLITS_PATH = BENCH_DIR / "splits.json"
RECEIPTS_DIR = BENCH_DIR / "receipts"
LEDGER_PATH = BENCH_DIR / "SPENT_HOLDOUT_LEDGER.json"

CAP_CPU_S = 600.0
CAP_RAM_GB = 8.0


def _peak_ram_mb() -> float:
    if resource is not None:
        raw = float(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        # ru_maxrss is bytes on macOS (darwin) and KiB on Linux
        return raw / (1024.0 * 1024.0) if sys.platform == "darwin" else raw / 1024.0
    try:
        import psutil
        info = psutil.Process().memory_info()
        return float(getattr(info, "peak_wset", info.rss)) / (1024.0 * 1024.0)
    except ImportError:
        return float("nan")


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path) -> str:
    return sha256_bytes(p.read_bytes())


def load_context_and_truth(expected_data_sha256: str | None = None, data_path: Path | None = None):
    path = data_path or DATA_PATH
    observed_sha = sha256_file(path)
    if expected_data_sha256 is not None and observed_sha != expected_data_sha256:
        raise ValueError(f"Norman dataset SHA-256 mismatch for {path}: observed {observed_sha}, expected {expected_data_sha256}")
    d = np.load(path, allow_pickle=True)
    ctx = {
        "singles": d["singles"].astype(np.float64),
        "control": d["control"].astype(np.float64),
        "control_sd": d["control_sd"].astype(np.float64),
        "single_n_cells": d["single_n_cells"].astype(np.int32),
        "targets": [str(t) for t in d["targets"]],
        "genes": [str(g) for g in d["genes"]],
        "gene_symbols": [str(g) for g in d["gene_symbols"]],
    }
    pairs = d["pairs"].astype(np.int64)
    doubles = d["doubles"].astype(np.float64)
    # Evaluation-only top-20 DE gene indices per pair (largest |double| = |log2FC vs control|)
    de20_idx = np.argsort(-np.abs(doubles), axis=1)[:, :20]
    return ctx, pairs, doubles, de20_idx, observed_sha


def pearson_rows(a: np.ndarray, b: np.ndarray) -> float:
    a0 = a - a.mean(axis=1, keepdims=True)
    b0 = b - b.mean(axis=1, keepdims=True)
    num = np.sum(a0 * b0, axis=1)
    den = np.sqrt(np.sum(a0 * a0, axis=1) * np.sum(b0 * b0, axis=1))
    r = np.where(den > 1e-12, num / np.maximum(den, 1e-12), 0.0)
    return float(np.mean(r))


def eval_metrics(y_pred: np.ndarray, y_true: np.ndarray, y_add: np.ndarray, de20_idx: np.ndarray) -> dict:
    if y_pred.shape != y_true.shape:
        raise ValueError(f"shape mismatch {y_pred.shape} vs {y_true.shape}")
    if not np.all(np.isfinite(y_pred)):
        raise ValueError("non-finite predictions")
    row_idx = np.arange(len(y_true))[:, None]

    mse_all = float(np.mean((y_pred - y_true) ** 2))
    mse_all_add = float(np.mean((y_add - y_true) ** 2))

    yp_de = y_pred[row_idx, de20_idx]
    yt_de = y_true[row_idx, de20_idx]
    ya_de = y_add[row_idx, de20_idx]
    mse_de20 = float(np.mean((yp_de - yt_de) ** 2))
    mse_de20_add = float(np.mean((ya_de - yt_de) ** 2))

    return {
        "mse_all": mse_all,
        "mse_all_add": mse_all_add,
        "ratio_all": mse_all / mse_all_add,
        "mse_de20": mse_de20,
        "mse_de20_add": mse_de20_add,
        "ratio_de20": mse_de20 / mse_de20_add,
        "pearson_delta_all": pearson_rows(y_pred, y_true),
        "pearson_delta_de20": pearson_rows(yp_de, yt_de),
    }


def summarize_fewshot(draws_map: dict, ks: list) -> dict:
    per_k = {}
    log_all_k = []
    log_de20_k = []
    for k in ks:
        ds = draws_map[str(k)]
        r_all = float(np.exp(np.mean([np.log(max(x["ratio_all"], 1e-12)) for x in ds])))
        r_de20 = float(np.exp(np.mean([np.log(max(x["ratio_de20"], 1e-12)) for x in ds])))
        p_all = float(np.mean([x["pearson_delta_all"] for x in ds]))
        p_de20 = float(np.mean([x["pearson_delta_de20"] for x in ds]))
        mse_all = float(np.mean([x["mse_all"] for x in ds]))
        mse_de20 = float(np.mean([x["mse_de20"] for x in ds]))
        per_k[str(k)] = {
            "ratio_all": r_all,
            "ratio_de20": r_de20,
            "score_all": 100.0 / r_all,
            "score_de20": 100.0 / r_de20,
            "norman_score": 100.0 / float(np.sqrt(r_all * r_de20)),
            "mse_all": mse_all,
            "mse_de20": mse_de20,
            "pearson_delta_all": p_all,
            "pearson_delta_de20": p_de20,
        }
        log_all_k.append(np.log(r_all))
        log_de20_k.append(np.log(r_de20))
    ratio_all = float(np.exp(np.mean(log_all_k)))
    ratio_de20 = float(np.exp(np.mean(log_de20_k)))
    score_all = 100.0 / ratio_all
    score_de20 = 100.0 / ratio_de20
    norman_score = 100.0 / float(np.sqrt(ratio_all * ratio_de20))
    return {
        "ratio_all": ratio_all,
        "ratio_de20": ratio_de20,
        "score_all": score_all,
        "score_de20": score_de20,
        "norman_score": norman_score,
        "pearson_delta_all": float(np.mean([per_k[str(k)]["pearson_delta_all"] for k in ks])),
        "pearson_delta_de20": float(np.mean([per_k[str(k)]["pearson_delta_de20"] for k in ks])),
        "per_k": per_k,
    }


def measure_artifact(model) -> dict:
    if hasattr(model, "footprint"):
        fp = model.footprint()
        return {
            "n_params": int(fp["n_params"]),
            "raw_bytes": int(fp["raw_bytes"]),
            "gzip_bytes": int(fp["gzip_bytes"]),
        }
    raw = pickle.dumps(model, protocol=pickle.HIGHEST_PROTOCOL)
    gz = gzip.compress(raw, compresslevel=6)
    n_params = int(getattr(model, "n_params", 0))
    return {"n_params": n_params, "raw_bytes": len(raw), "gzip_bytes": len(gz)}


def _worker_main(spec: str, mode: str, name: str, run_loco: bool):
    mod_name, _, fn_name = spec.partition(":")
    mod = importlib.import_module(mod_name)
    make_model = getattr(mod, fn_name)

    splits = json.loads(SPLITS_PATH.read_text(encoding="utf-8"))
    ctx, pairs, doubles, de20_idx, observed_data_sha = load_context_and_truth(expected_data_sha256=splits["data_sha256"])
    singles = ctx["singles"]
    add_all = singles[pairs[:, 0]] + singles[pairs[:, 1]]
    ks = splits["ks"]

    t_wall0 = time.perf_counter()
    t_cpu0 = time.process_time()

    # Check exact symmetry and footprint on a full-DEV fit (k=86)
    dev_idx = np.array(splits["dev_idx"], dtype=int)
    m_full = make_model(ctx)
    m_full.fit(pairs[dev_idx], doubles[dev_idx])
    fp = measure_artifact(m_full)

    # Symmetry check on first 10 DEV pairs (and reverse order)
    sym_pairs = pairs[dev_idx[:10]]
    p_fwd = m_full.predict(sym_pairs)
    p_rev = m_full.predict(sym_pairs[:, ::-1])
    sym_max_diff = float(np.max(np.abs(p_fwd - p_rev)))

    out = {
        "name": name,
        "spec": spec,
        "mode": mode,
        "track": "norman-expression",
        "timestamp_ist": datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30))).isoformat(timespec="seconds"),
        "data_sha256": observed_data_sha,
        "splits_sha256": sha256_file(SPLITS_PATH),
        "symmetry_max_diff": sym_max_diff,
        "footprint": fp,
    }

    if mode == "dev":
        # 1. DEV few-shot k-curve
        fs_draws = {}
        for k in ks:
            res_k = []
            for drec in splits["dev_fewshot"][str(k)]:
                tr = np.array(drec["train_idx"], dtype=int)
                ev = np.array(drec["eval_idx"], dtype=int)
                m = make_model(ctx)
                m.fit(pairs[tr], doubles[tr])
                yp = m.predict(pairs[ev])
                res_k.append(eval_metrics(yp, doubles[ev], add_all[ev], de20_idx[ev]))
            fs_draws[str(k)] = res_k
        out["dev_fewshot"] = summarize_fewshot(fs_draws, ks)

        # 2. DEV 5-fold gene-holdout CV (0-seen & 1-seen)
        preds_0, trues_0, adds_0, de_0 = [], [], [], []
        preds_1, trues_1, adds_1, de_1 = [], [], [], []
        for f in splits["dev_gene_folds"]:
            tr = np.array(f["train_idx"], dtype=int)
            m = make_model(ctx)
            m.fit(pairs[tr], doubles[tr])
            if f["eval_0seen_idx"]:
                ev0 = np.array(f["eval_0seen_idx"], dtype=int)
                preds_0.append(m.predict(pairs[ev0]))
                trues_0.append(doubles[ev0]); adds_0.append(add_all[ev0]); de_0.append(de20_idx[ev0])
            if f["eval_1seen_idx"]:
                ev1 = np.array(f["eval_1seen_idx"], dtype=int)
                preds_1.append(m.predict(pairs[ev1]))
                trues_1.append(doubles[ev1]); adds_1.append(add_all[ev1]); de_1.append(de20_idx[ev1])
        out["dev_0seen"] = eval_metrics(np.vstack(preds_0), np.vstack(trues_0), np.vstack(adds_0), np.vstack(de_0))
        out["dev_1seen"] = eval_metrics(np.vstack(preds_1), np.vstack(trues_1), np.vstack(adds_1), np.vstack(de_1))

        # 3. DEV 5-fold pair CV (2-seen)
        preds_2, trues_2, adds_2, de_2 = [], [], [], []
        for f in splits["dev_pair_folds"]:
            tr = np.array(f["train_idx"], dtype=int)
            ev = np.array(f["eval_idx"], dtype=int)
            m = make_model(ctx)
            m.fit(pairs[tr], doubles[tr])
            preds_2.append(m.predict(pairs[ev]))
            trues_2.append(doubles[ev]); adds_2.append(add_all[ev]); de_2.append(de20_idx[ev])
        out["dev_2seen"] = eval_metrics(np.vstack(preds_2), np.vstack(trues_2), np.vstack(adds_2), np.vstack(de_2))

        if run_loco:
            yp_loco = np.zeros((len(dev_idx), doubles.shape[1]), dtype=np.float64)
            for pos, idx in enumerate(dev_idx):
                tr = np.delete(dev_idx, pos)
                m = make_model(ctx)
                m.fit(pairs[tr], doubles[tr])
                yp_loco[pos] = m.predict(pairs[[idx]])[0]
            out["dev_loco"] = eval_metrics(yp_loco, doubles[dev_idx], add_all[dev_idx], de20_idx[dev_idx])

    elif mode == "holdout":
        # 1. Holdout few-shot k-curve (k in {0,5,10,20,50} drawn from DEV, scored on all 40 holdout pairs)
        fs_draws = {}
        for k in ks:
            res_k = []
            for drec in splits["holdout_fewshot"][str(k)]:
                tr = np.array(drec["train_idx"], dtype=int)
                ev = np.array(drec["eval_idx"], dtype=int)
                m = make_model(ctx)
                m.fit(pairs[tr], doubles[tr])
                yp = m.predict(pairs[ev])
                res_k.append(eval_metrics(yp, doubles[ev], add_all[ev], de20_idx[ev]))
            fs_draws[str(k)] = res_k
        out["holdout_fewshot"] = summarize_fewshot(fs_draws, ks)

        # 2. Full-DEV train (k=86) evaluated on sealed holdout regimes (0-seen, 1-seen, 2-seen, all)
        hold_idx = np.array(splits["holdout_idx"], dtype=int)
        yp_hold_all = m_full.predict(pairs[hold_idx])
        out["holdout_full_dev"] = {
            "all": eval_metrics(yp_hold_all, doubles[hold_idx], add_all[hold_idx], de20_idx[hold_idx])
        }
        for reg_name in ["0-seen", "1-seen", "2-seen"]:
            r_idx = np.array(splits["holdout_regimes"][reg_name], dtype=int)
            yp_r = m_full.predict(pairs[r_idx])
            out["holdout_full_dev"][reg_name] = eval_metrics(yp_r, doubles[r_idx], add_all[r_idx], de20_idx[r_idx])

        # 3. Full-dataset LOCO (126-fold, leaderboard comparability only)
        if run_loco:
            all_idx = np.arange(len(pairs))
            yp_loco = np.zeros_like(doubles)
            for idx in all_idx:
                tr = np.delete(all_idx, idx)
                m = make_model(ctx)
                m.fit(pairs[tr], doubles[tr])
                yp_loco[idx] = m.predict(pairs[[idx]])[0]
            out["full_loco"] = eval_metrics(yp_loco, doubles, add_all, de20_idx)
    else:
        raise ValueError(f"unknown mode {mode}")

    t_cpu1 = time.process_time()
    t_wall1 = time.perf_counter()
    peak_ram_mb = _peak_ram_mb()
    out["runtime"] = {
        "cpu_time_s": float(t_cpu1 - t_cpu0),
        "wall_time_s": float(t_wall1 - t_wall0),
        "peak_ram_mb": float(peak_ram_mb),
        "cap_cpu_s": CAP_CPU_S,
        "cap_ram_gb": CAP_RAM_GB,
        "within_caps": bool((t_cpu1 - t_cpu0) <= CAP_CPU_S and (peak_ram_mb / 1024.0) <= CAP_RAM_GB),
    }
    # Additive record; receipts frozen before v2.1 have no numerical_environment field.
    out["numerical_environment"] = numerical_environment()
    print("__RESULT_JSON__" + json.dumps(out))


def run_isolated(spec: str, mode: str, name: str, run_loco: bool = True, save_receipt: bool = True) -> dict:
    env = child_environment()
    # Entrant modules outside this directory (for example opal_v2_norman) come from the caller's PYTHONPATH.
    env["PYTHONPATH"] = os.pathsep.join(p for p in (str(BENCH_DIR), env.get("PYTHONPATH", "")) if p)

    cmd = [
        sys.executable,
        str(Path(__file__).resolve()),
        "--worker",
        "--spec", spec,
        "--mode", mode,
        "--name", name,
    ]
    if run_loco:
        cmd.append("--loco")

    proc = subprocess.run(cmd, env=env, capture_output=True, text=True, timeout=int(CAP_CPU_S + 120))
    if proc.returncode != 0:
        raise RuntimeError(f"Worker failed for {name} ({mode}):\nSTDOUT: {proc.stdout}\nSTDERR: {proc.stderr}")

    marker = "__RESULT_JSON__"
    line = [l for l in proc.stdout.splitlines() if l.startswith(marker)][-1]
    res = json.loads(line[len(marker):])

    if mode == "holdout" and not save_receipt:
        raise ValueError("--no-receipt is forbidden for sealed holdout evaluations")
    if save_receipt:
        RECEIPTS_DIR.mkdir(parents=True, exist_ok=True)
        rpath = RECEIPTS_DIR / f"{name}_{mode}.json"
        if mode == "holdout" and rpath.exists() and not os.environ.get("OPAL_NORMAN_OVERWRITE_REPLAY"):
            raise FileExistsError(f"Refusing to overwrite existing holdout receipt {rpath}; set OPAL_NORMAN_OVERWRITE_REPLAY=1 for an audited replay")
        payload = json.dumps(res, indent=2) + "\n"
        rpath.write_text(payload, encoding="utf-8", newline="\n")
        res["receipt_path"] = str(rpath)
        res["receipt_sha256"] = sha256_bytes(payload.encode())
        # Re-save with self-hash? No, store hash in companion or ledger so file hash matches receipt_sha256!

        if mode == "holdout":
            ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8")) if LEDGER_PATH.exists() else []
            ledger.append({
                "timestamp_ist": res["timestamp_ist"],
                "name": name,
                "spec": spec,
                "norman_score": res["holdout_fewshot"]["norman_score"],
                "score_all": res["holdout_fewshot"]["score_all"],
                "score_de20": res["holdout_fewshot"]["score_de20"],
                "receipt_path": str(rpath),
                "receipt_sha256": res["receipt_sha256"],
            })
            LEDGER_PATH.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8", newline="\n")

    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--worker", action="store_true")
    ap.add_argument("--spec", required=True)
    ap.add_argument("--mode", choices=["dev", "holdout"], required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--loco", action="store_true")
    ap.add_argument("--no-receipt", action="store_true")
    args = ap.parse_args()
    if args.worker:
        _worker_main(args.spec, args.mode, args.name, args.loco)
    else:
        res = run_isolated(args.spec, args.mode, args.name, run_loco=args.loco, save_receipt=not args.no_receipt)
        key = "dev_fewshot" if args.mode == "dev" else "holdout_fewshot"
        fs = res[key]
        print(
            f"[{args.mode.upper()}] {args.name:<22} | Norman={fs['norman_score']:7.3f} "
            f"(All={fs['score_all']:7.3f}, DE20={fs['score_de20']:7.3f}) | "
            f"r_all={fs['pearson_delta_all']:.4f} r_de20={fs['pearson_delta_de20']:.4f} | "
            f"params={res['footprint']['n_params']:>8} gz={res['footprint']['gzip_bytes']/1024:6.1f}KB "
            f"cpu={res['runtime']['cpu_time_s']:5.2f}s ram={res['runtime']['peak_ram_mb']:5.1f}MB"
        )


if __name__ == "__main__":
    main()
