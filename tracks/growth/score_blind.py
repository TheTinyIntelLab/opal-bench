# Copyright (c) 2026 The Tiny Intelligence Lab
# SPDX-License-Identifier: GPL-3.0-only
"""Confirm-only blind scorer for tracks/growth (named growth-blind through v2.1.0).

Refits all 9 pre-registered entrants from scratch on the 96,978-pair gene-purged
training set (12 open-licence screens) and scores the 4 sealed holdout screens
(184,951 pairs, 0 lab/gene/pair overlap) exactly once per entrant.
"""

from __future__ import annotations

from opal_bench.numerical_env import pin_threads, record as numerical_environment

pin_threads()

import argparse
from datetime import datetime, timedelta, timezone
import gzip
import hashlib
import json
from pathlib import Path
import time
import tracemalloc
import numpy as np
import pandas as pd

from opal_bench.pair_rules import max_abs

TRACK_DIR = Path(__file__).resolve().parent
ROOT = TRACK_DIR.parents[1]
RECEIPT_DIR = TRACK_DIR / "receipts"
SPLITS_PATH = TRACK_DIR / "splits.json"
PREREG_SHA_PATH = TRACK_DIR / "PREREGISTRATION.sha256.json"
LEDGER_PATH = TRACK_DIR / "SPENT_HOLDOUT_LEDGER.json"

IST = timezone(timedelta(hours=5, minutes=30))
CRISPRI_LABS = {"HORLBECK18", "SPIDR25"}
ROBUST_TAU = [0.05, 0.2, 0.6, 2.0, 5.0]
ROBUST_S2 = [2.0 ** p for p in range(-5, 3)]
K0_GAIN_MULT = 0.25
K0_SD_CAP = 0.03
K0_DEPL_MARGIN = 0.40


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def draw_seed(salt: str, lab: str, k: int, r: int) -> int:
    digest = hashlib.sha256(f"{salt}|{lab}|{k}|{r}".encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "little")


def add_basic(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d["lo"] = np.minimum(d["sa"].to_numpy(dtype=np.float64), d["sb"].to_numpy(dtype=np.float64))
    d["hi"] = np.maximum(d["sa"].to_numpy(dtype=np.float64), d["sb"].to_numpy(dtype=np.float64))
    d["ADD"] = d["sa"].to_numpy(dtype=np.float64) + d["sb"].to_numpy(dtype=np.float64)
    d["MIN"] = d["lo"].to_numpy(dtype=np.float64)
    d["MID"] = d["lo"].to_numpy(dtype=np.float64) + 0.5 * d["hi"].to_numpy(dtype=np.float64)
    return d


def x6(df: pd.DataFrame) -> np.ndarray:
    lo = df["lo"].to_numpy(dtype=np.float64)
    hi = df["hi"].to_numpy(dtype=np.float64)
    return np.c_[np.ones(len(df), dtype=np.float64), lo, hi, lo + hi, lo * hi, np.abs(hi - lo)]


def ridge_solve(X: np.ndarray, y: np.ndarray, lam: float) -> np.ndarray:
    A = X.T @ X + lam * np.eye(X.shape[1], dtype=np.float64)
    return np.linalg.solve(A, X.T @ y)


def row_weights(train: pd.DataFrame) -> np.ndarray:
    counts = train.groupby("lab")["key"].transform("size").to_numpy(dtype=np.float64)
    return len(train) / (train["lab"].nunique() * counts)


def adapt_kshot(point_fn, cal: pd.DataFrame, ev: pd.DataFrame) -> np.ndarray:
    frozen = np.asarray(point_fn(ev), dtype=np.float64)
    if len(cal) == 0:
        return frozen
    resid = cal["y"].to_numpy(dtype=np.float64) - np.asarray(point_fn(cal), dtype=np.float64)
    coef = ridge_solve(x6(cal), resid, 0.1)
    return frozen + x6(ev) @ coef


def fit_opal_v1_growth(train_df: pd.DataFrame):
    """Refit Opal v1 GrowthReference (opal/models/fitness.py, alpha=100) on gene-purged training."""
    sa = train_df["sa"].to_numpy(dtype=np.float64)
    sb = train_df["sb"].to_numpy(dtype=np.float64)
    X = np.c_[sa + sb, np.abs(sa - sb), sa * sb]
    w = row_weights(train_df)
    w_norm = w / np.sum(w)
    center = (X * w_norm[:, None]).sum(axis=0)
    scale = np.maximum(np.sqrt(((X - center) ** 2 * w_norm[:, None]).sum(axis=0)), 1e-8)
    Z = (X - center) / scale
    resid = train_df["y"].to_numpy(dtype=np.float64) - (sa + sb)
    mean = float((resid * w_norm).sum())
    sw = np.sqrt(w)
    Zw = Z * sw[:, None]
    coef = np.linalg.solve(Zw.T @ Zw + 100.0 * np.eye(3, dtype=np.float64), Zw.T @ ((resid - mean) * sw))

    def point(df: pd.DataFrame) -> np.ndarray:
        a = df["sa"].to_numpy(dtype=np.float64)
        b = df["sb"].to_numpy(dtype=np.float64)
        Xd = np.c_[a + b, np.abs(a - b), a * b]
        return (a + b) + mean + ((Xd - center) / scale) @ coef

    payload = json.dumps(dict(center=center.tolist(), scale=scale.tolist(), coef=coef.tolist(), mean=mean)).encode()
    return point, dict(
        n_params=16,  # 10 fitted (center, scale, coef, mean) + 6 k-shot calibration
        raw_bytes=len(payload),
        gzip_bytes=len(gzip.compress(payload, compresslevel=9)),
    )


def fit_singles_ridge(train_df: pd.DataFrame):
    X = x6(train_df)
    sw = np.sqrt(row_weights(train_df))
    y = (train_df["y"] - train_df["MID"]).to_numpy(dtype=np.float64)
    coef = ridge_solve(X * sw[:, None], y * sw, 10.0)

    def point(df: pd.DataFrame) -> np.ndarray:
        return df["MID"].to_numpy(dtype=np.float64) + x6(df) @ coef

    payload = json.dumps(dict(coef=coef.tolist())).encode()
    return point, dict(
        n_params=12,  # 6 fitted + 6 k-shot calibration
        raw_bytes=len(payload),
        gzip_bytes=len(gzip.compress(payload, compresslevel=9)),
    )


def _strip_outcomes(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of df without the ground-truth outcome column y."""
    return df.drop(columns=["y"], errors="ignore").copy()


def check_symmetry(predict_fn, cal: pd.DataFrame, ev: pd.DataFrame) -> float:
    sub = _strip_outcomes(ev.iloc[:min(200, len(ev))])
    swapped = sub.copy()
    swapped["a"], swapped["b"] = sub["b"].values, sub["a"].values
    swapped["sa"], swapped["sb"] = sub["sb"].values, sub["sa"].values
    swapped = add_basic(swapped)
    p1 = np.asarray(predict_fn(cal, sub), dtype=np.float64)
    p2 = np.asarray(predict_fn(cal, swapped), dtype=np.float64)
    return float(np.max(np.abs(p1 - p2)))


def score_entrant(name: str, spec: str, predict_for_screen, screens: dict[str, pd.DataFrame],
                  splits: dict, prereg_sha: dict, footprint: dict, train_cpu_s: float,
                  observed_data_sha256: str | None = None) -> dict:
    salt = splits["split_salt"]
    budgets = list(splits["budgets_headline"])
    draws = int(splits["draws_per_budget"])
    held_labs = list(splits["held_labs"])

    tracemalloc.start()
    t0 = time.process_time()

    per_screen = {}
    sym_max = 0.0
    for lab in held_labs:
        D = screens[lab]
        D_unlabeled = _strip_outcomes(D)
        fn = predict_for_screen(lab, D_unlabeled)
        lab_res = {}
        # k = 0 zero-shot safety check (evaluation frame has no outcome column y)
        p0 = np.asarray(fn(D.iloc[:0], D_unlabeled), dtype=np.float64)
        if p0.shape != (len(D),) or not np.isfinite(p0).all():
            raise ValueError(f"{name} produced invalid zero-shot predictions on {lab}")
        mse0 = float(np.mean((p0 - D["y"].to_numpy(dtype=np.float64)) ** 2))
        mid0 = float(np.mean((D["MID"].to_numpy(dtype=np.float64) - D["y"].to_numpy(dtype=np.float64)) ** 2))
        lab_res["0"] = {"ratio": float(mse0 / mid0), "mse": mse0, "mid_mse": mid0}

        for k in budgets:
            log_ratios = []
            mses = []
            for r in range(draws):
                rng = np.random.default_rng(draw_seed(salt, lab, k, r))
                ci = rng.choice(len(D), min(k, len(D)), replace=False)
                m = np.zeros(len(D), dtype=bool)
                m[ci] = True
                cal, ev = D.iloc[m].copy(), D.iloc[~m]
                ev_unlabeled = _strip_outcomes(ev)
                pred = np.asarray(fn(cal, ev_unlabeled), dtype=np.float64)
                if pred.shape != (len(ev),) or not np.isfinite(pred).all():
                    raise ValueError(f"{name} produced invalid predictions on {lab} k={k} r={r}")
                yv = ev["y"].to_numpy(dtype=np.float64)
                mv = ev["MID"].to_numpy(dtype=np.float64)
                mse = float(np.mean((pred - yv) ** 2))
                mid_mse = float(np.mean((mv - yv) ** 2))
                log_ratios.append(float(np.log(mse / mid_mse)))
                mses.append(mse)
                if k == 20 and r == 0:
                    sym_max = max(sym_max, check_symmetry(fn, cal, ev_unlabeled))
            lab_res[str(k)] = {
                "ratio": float(np.exp(np.mean(log_ratios))),
                "mean_mse": float(np.mean(mses)),
            }
        per_screen[lab] = lab_res

    score_cpu_s = time.process_time() - t0
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    per_k_ratio = {}
    for k in [0] + budgets:
        ks = str(k)
        per_k_ratio[ks] = float(np.exp(np.mean([np.log(per_screen[lab][ks]["ratio"]) for lab in held_labs])))

    gm_ratio = float(np.exp(np.mean([np.log(per_k_ratio[str(k)]) for k in budgets])))
    headline_score = float(100.0 / gm_ratio)

    fp = dict(footprint)
    fp["train_cpu_s"] = round(float(train_cpu_s), 4)
    fp["score_cpu_s"] = round(float(score_cpu_s), 4)
    fp["peak_traced_mib"] = round(float(peak_bytes / (1024 * 1024)), 3)

    return {
        "name": name,
        "spec": spec,
        # Frozen receipt bytes keep the pre-rename identifier and score field.
        "track": "growth-blind",
        "mode": "sealed",
        "timestamp_ist": datetime.now(IST).isoformat(timespec="seconds"),
        "preregistration_sha256": prereg_sha["preregistration_sha256"],
        "splits_sha256": prereg_sha["files"]["splits.json"],
        "data_sha256": observed_data_sha256 or prereg_sha["files"]["bench_pairs.csv.gz"],
        "anchor": "MID_uncalibrated = 100.00",
        "symmetry_max_diff": sym_max,
        "footprint": fp,
        "growth_blind_score": headline_score,
        "adapted_geom_mean_ratio": gm_ratio,
        "zeroshot_k0_ratio": per_k_ratio["0"],
        "per_k_ratio": per_k_ratio,
        "per_screen": per_screen,
        # Additive record; receipts frozen before v2.1 have no numerical_environment field.
        "numerical_environment": numerical_environment(),
    }


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def verify_and_load_data(splits: dict, prereg_sha: dict, data_path: Path | None = None) -> tuple[pd.DataFrame, str]:
    path = data_path or (ROOT / splits["data_file"])
    observed_sha = sha256_file(path)
    expected_sha = prereg_sha["files"]["bench_pairs.csv.gz"]
    _require(observed_sha == expected_sha, f"Dataset SHA-256 mismatch for {path}: observed {observed_sha}, expected {expected_sha}")
    return add_basic(pd.read_csv(path)), observed_sha


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work-dir", type=Path, help="Accepted for compatibility with earlier scorer invocations")
    ap.add_argument("--overwrite-replay", action="store_true", help="Allow overwriting existing receipts during an audited replay")
    args = ap.parse_args()

    splits = json.loads(SPLITS_PATH.read_text(encoding="utf-8"))
    prereg_sha = json.loads(PREREG_SHA_PATH.read_text(encoding="utf-8"))
    _require(sha256_file(TRACK_DIR / "PREREGISTRATION.md") == prereg_sha["preregistration_sha256"], "PREREGISTRATION.md SHA-256 mismatch")
    _require(sha256_file(SPLITS_PATH) == prereg_sha["files"]["splits.json"], "splits.json SHA-256 mismatch")

    P, observed_data_sha = verify_and_load_data(splits, prereg_sha)
    held_labs = splits["held_labs"]
    train_labs = splits["train_labs"]

    H_all = P[P["lab"].isin(held_labs)].copy()
    held_genes = set(H_all["a"]).union(set(H_all["b"]))
    TR = P[P["lab"].isin(train_labs) & (~P["a"].isin(held_genes)) & (~P["b"].isin(held_genes))].reset_index(drop=True)

    # Re-verify hard disjointness right before training (never stripped under python -O)
    tr_genes = set(TR["a"]).union(set(TR["b"]))
    _require(tr_genes.isdisjoint(held_genes), "Training and held-out genes overlap")
    _require(set(TR["key"]).isdisjoint(set(H_all["key"])), "Training and held-out pair keys overlap")
    _require(len(TR) == splits["totals"]["train_pairs_purged"], f"Unexpected purged train row count: {len(TR)}")
    _require(len(H_all) == splits["totals"]["held_pairs"], f"Unexpected held-out row count: {len(H_all)}")

    screens = {lab: H_all[H_all["lab"] == lab].reset_index(drop=True) for lab in held_labs}
    RECEIPT_DIR.mkdir(parents=True, exist_ok=True)
    ledger = json.loads(LEDGER_PATH.read_text(encoding="utf-8")) if LEDGER_PATH.exists() else []

    def save_receipt(rec: dict) -> None:
        rec["data_sha256"] = observed_data_sha
        path = RECEIPT_DIR / f"{rec['name']}_sealed.json"
        if path.exists() and not args.overwrite_replay:
            raise FileExistsError(f"Refusing to overwrite existing receipt {path}; pass --overwrite-replay for an audited replay")
        raw = (json.dumps(rec, indent=2) + "\n").encode("utf-8")
        path.write_bytes(raw)
        ledger.append({
            "name": rec["name"],
            "timestamp_ist": rec["timestamp_ist"],
            "growth_blind_score": rec["growth_blind_score"],
            "zeroshot_k0_ratio": rec["zeroshot_k0_ratio"],
            "receipt_file": f"receipts/{path.name}",
            "receipt_sha256": sha256_bytes(raw),
        })
        LEDGER_PATH.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(f"SCORED {rec['name']:16s} score={rec['growth_blind_score']:8.3f} k0={rec['zeroshot_k0_ratio']:.4f} sym={rec['symmetry_max_diff']:.2e}", flush=True)

    # 1. OPAL_V1_GROWTH
    t0 = time.process_time()
    v1_point, v1_fp = fit_opal_v1_growth(TR)
    v1_train_s = time.process_time() - t0
    save_receipt(score_entrant(
        "OPAL_V1_GROWTH", "opal_v1.models.fitness:GrowthReference (alpha=100, blind refit + k-shot)",
        lambda lab, D: (lambda cal, ev: adapt_kshot(v1_point, cal, ev)),
        screens, splits, prereg_sha, v1_fp, v1_train_s
    ))

    # 2. SINGLES_RIDGE
    t0 = time.process_time()
    sr_point, sr_fp = fit_singles_ridge(TR)
    sr_train_s = time.process_time() - t0
    save_receipt(score_entrant(
        "SINGLES_RIDGE", "opal_bench.external.singles_ridge (lam=10.0, blind refit + k-shot)",
        lambda lab, D: (lambda cal, ev: adapt_kshot(sr_point, cal, ev)),
        screens, splits, prereg_sha, sr_fp, sr_train_s
    ))

    # 3. FS_LIN5_LAM
    def fs_lin5_fn(cal: pd.DataFrame, ev: pd.DataFrame) -> np.ndarray:
        if len(cal) == 0:
            return ev["MID"].to_numpy(dtype=np.float64)
        return x6(ev) @ ridge_solve(x6(cal), cal["y"].to_numpy(dtype=np.float64), 0.1)

    save_receipt(score_entrant(
        "FS_LIN5_LAM", "opal_bench.fewshot:FS_LIN5_lam (lam=0.1)",
        lambda lab, D: fs_lin5_fn,
        screens, splits, prereg_sha, dict(n_params=6, raw_bytes=0, gzip_bytes=0), 0.0
    ))

    # 4-7. Calibrated rules: ADD, MID, MIN, MAX_ABS
    rule_specs = [
        ("ADD", "sa + sb (+ k-shot ridge)", lambda d: d["ADD"].to_numpy(dtype=np.float64)),
        ("MID", "lo + 0.5*hi (+ k-shot ridge)", lambda d: d["MID"].to_numpy(dtype=np.float64)),
        ("MIN", "min(sa, sb) (+ k-shot ridge)", lambda d: d["MIN"].to_numpy(dtype=np.float64)),
        ("MAX_ABS", "larger absolute single, average exact ties (+ k-shot ridge)",
         lambda d: max_abs(d["sa"].to_numpy(dtype=np.float64), d["sb"].to_numpy(dtype=np.float64))),
    ]
    for rname, rspec, rfn in rule_specs:
        save_receipt(score_entrant(
            rname, rspec,
            lambda lab, D, _rfn=rfn: (lambda cal, ev: adapt_kshot(_rfn, cal, ev)),
            screens, splits, prereg_sha, dict(n_params=6, raw_bytes=0, gzip_bytes=0), 0.0
        ))

    # 8. ZERO (uncalibrated constant 0)
    save_receipt(score_entrant(
        "ZERO", "constant 0.0 (uncalibrated)",
        lambda lab, D: (lambda cal, ev: np.zeros(len(ev), dtype=np.float64)),
        screens, splits, prereg_sha, dict(n_params=0, raw_bytes=0, gzip_bytes=0), 0.0
    ))

    # 9. TRAIN_MEAN (uncalibrated constant mean)
    w_tr = row_weights(TR)
    tr_mean = float(np.sum(TR["y"].to_numpy(dtype=np.float64) * w_tr) / np.sum(w_tr))
    save_receipt(score_entrant(
        "TRAIN_MEAN", "lab-balanced train mean at k=0; cal mean at k>0 (uncalibrated)",
        lambda lab, D: (lambda cal, ev: np.full(len(ev), float(np.mean(cal["y"])) if len(cal) else tr_mean, dtype=np.float64)),
        screens, splits, prereg_sha, dict(n_params=1, raw_bytes=0, gzip_bytes=0), 0.0
    ))

    LEDGER_PATH.write_text(json.dumps(ledger, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("Wrote SPENT_HOLDOUT_LEDGER.json with", len(ledger), "entries.")


if __name__ == "__main__":
    main()
