# SPDX-License-Identifier: GPL-3.0-only
"""Single-threaded Opal-Bench harness for the emeraldbay-chem track.

Enforces:
- Single-thread CPU execution (every BLAS/OpenMP thread variable pinned to 1 before NumPy loads)
- Caps: CAP_CPU=600s, CAP_RAM=8GB
- Tracks A (unseen_context + fewshot k in {0,2,5,10}), B (unseen_combination),
  C (unseen_drug), D (unseen_dose)
- Exact pair-order symmetry check ||f(A,B) - f(B,A)||_inf
- Full A–D CPU accounting and peak fitted/adapted inference footprint
- Frozen receipts with SHA-256 hashes of data, splits, prereg, code, and predictions,
  plus the numerical environment of the run
"""
from __future__ import annotations
import copy
import gzip
import hashlib
import json
import os
import sys
import time
from pathlib import Path
try:
    import resource
except ImportError:  # Windows: peak RAM falls back to psutil when available
    resource = None

from opal_bench.numerical_env import pin_threads, record as numerical_environment

pin_threads()

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eb_data import DatasetPublicView, EmeraldBayDataset, score_predictions, strip_outcome_records, DATA_DIR, SPLITS_JSON

# Paths resolve from this file; derived data stays outside git (see README.md).
BENCH_DIR = Path(__file__).resolve().parent
RECEIPT_DIR = BENCH_DIR / "receipts"
DATA_NPZ = DATA_DIR / "emeraldbay_full_2048.npz"
PREREG_JSON = BENCH_DIR / "PREREGISTRATION_BENCH.json"

CAP_CPU_S = 600.0
CAP_RAM_MB = 8192.0
FEWSHOT_KS = [0, 2, 5, 10]
FEWSHOT_DRAWS = 5
RESOURCE_SCOPE = "full-a-d-process-cpu-v1"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_array(arr: np.ndarray) -> str:
    a = np.ascontiguousarray(arr, dtype=np.float64)
    return hashlib.sha256(a.tobytes()).hexdigest()


def get_peak_ram_mb() -> float:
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


def _swap_record(r: dict) -> dict:
    s = dict(r)
    s["drug_a"], s["drug_b"] = r["drug_b"], r["drug_a"]
    s["dose_a"], s["dose_b"] = r["dose_b"], r["dose_a"]
    if "y_a" in r and "y_b" in r:
        s["y_a"], s["y_b"] = r["y_b"], r["y_a"]
    return s


def _add_anchor_preds(ds: EmeraldBayDataset, records: list[dict], track: str) -> np.ndarray:
    out = []
    for r in records:
        if track == "D":
            ya = ds.estimate_single(r["context"], r["drug_a"], r["dose_a"], mode="nearest")
            yb = ds.estimate_single(r["context"], r["drug_b"], r["dose_b"], mode="nearest")
        else:
            ya, yb = r["y_a"], r["y_b"]
        out.append(ya + yb)
    return np.stack(out, axis=0)


def _deterministic_fewshot_splits(ctx_records: list[dict], k: int, n_draws: int = FEWSHOT_DRAWS, seed: int = 2026):
    """Yield (support, query) pairs for a single context at budget k."""
    n = len(ctx_records)
    if k == 0:
        yield [], ctx_records
        return
    if k >= n:
        return
    ctx_seed = int.from_bytes(hashlib.sha256(ctx_records[0]["context"].encode("utf-8")).digest()[:8], "big")
    rng = np.random.default_rng(seed + 1009 * k + ctx_seed)
    for _ in range(n_draws):
        perm = rng.permutation(n)
        sup = [ctx_records[i] for i in perm[:k]]
        qry = [ctx_records[i] for i in perm[k:]]
        yield sup, qry


def evaluate_entrant(
    name: str,
    make_model,
    ds: EmeraldBayDataset,
    split: str = "dev",
    code_path: Path | None = None,
    run_fewshot: bool = True,
    run_tracks_bcd: bool = True,
) -> dict:
    """Evaluate a benchmark entrant on DEV (6-fold CV) or SEALED (confirm-only).

    make_model(ds) must return an object implementing:
      - fit(train_records: list[dict]) -> None
      - adapt(support_records: list[dict]) -> None  (optional; no-op if absent)
      - predict(records: list[dict]) -> np.ndarray  (shape (N, G))
      - footprint() -> current inference state (including adaptation), with keys
        n_params, raw_bytes, gzip_bytes
    """
    assert split in ("dev", "sealed")
    data_sha256 = sha256_file(DATA_NPZ)
    prereg = json.loads(PREREG_JSON.read_bytes())
    if data_sha256 != prereg["data_npz_sha256"] or sha256_file(SPLITS_JSON) != prereg["splits_sha256"]:
        raise ValueError("EmeraldBay dataset or split differs from the preregistration")
    t_all0 = time.perf_counter()
    cpu_start = time.process_time()
    cpu = dict.fromkeys(("construct", "fit", "adapt", "infer"), 0.0)
    peak_state = dict.fromkeys(("n_params", "raw_bytes", "gzip_bytes"), 0)
    infer_count = 0

    def check_caps():
        elapsed_cpu = time.process_time() - cpu_start
        peak_ram = get_peak_ram_mb()
        if not (elapsed_cpu <= CAP_CPU_S and peak_ram <= CAP_RAM_MB):
            raise RuntimeError(f"EmeraldBay compute cap exceeded or unavailable: {elapsed_cpu:.2f}s CPU, {peak_ram:.2f} MiB")
        return elapsed_cpu, peak_ram

    def measure(stage, call, *args):
        start = time.process_time()
        result = call(*args)
        cpu[stage] += time.process_time() - start
        check_caps()
        return result

    def record_footprint(model):
        footprint = model.footprint()
        for key, previous in peak_state.items():
            peak_state[key] = max(previous, footprint[key])

    def fit_model(records):
        model = measure("construct", make_model, ds_view)
        measure("fit", model.fit, records)
        record_footprint(model)
        return model

    def predict(model, unlabeled):
        nonlocal infer_count
        prediction = measure("infer", model.predict, unlabeled)
        infer_count += len(unlabeled)
        return prediction

    dev_matched = [r for r in ds.matched if r["is_dev"]]
    sealed_matched = [r for r in ds.matched if not r["is_dev"]]
    dev_unmatched = [r for r in ds.unmatched_dose if r["is_dev"]]
    sealed_unmatched = [r for r in ds.unmatched_dose if not r["is_dev"]]

    # --- Track A: Unseen Context (k=0) + Few-Shot (k in {2, 5, 10}) ---
    sym_max_diff = 0.0

    k_preds = {k: [] for k in (FEWSHOT_KS if run_fewshot else [0])}
    k_recs = {k: [] for k in (FEWSHOT_KS if run_fewshot else [0])}

    if split == "dev":
        folds = sorted(set(r["fold"] for r in dev_matched))
        fold_splits = [
            ([r for r in dev_matched if r["fold"] != f], [r for r in dev_matched if r["fold"] == f])
            for f in folds
        ]
    else:
        fold_splits = [(dev_matched, sealed_matched)]

    ds_view = DatasetPublicView(ds)
    for fold_idx, (tr_recs, te_recs) in enumerate(fold_splits):
        m = fit_model(tr_recs)

        te_unlabeled = strip_outcome_records(te_recs)

        # Symmetry test on first fold's test records (truth-stripped)
        if fold_idx == 0 and len(te_unlabeled) > 0:
            sample = te_unlabeled[: min(20, len(te_unlabeled))]
            p1 = m.predict(sample)
            p2 = m.predict([_swap_record(r) for r in sample])
            sym_max_diff = float(np.max(np.abs(p1 - p2)))

        # k=0 prediction (truth-stripped)
        p0 = predict(m, te_unlabeled)
        k_preds[0].append(p0)
        k_recs[0].extend(te_recs)

        # k > 0 few-shot target-context adaptation (fresh deepcopy per draw prevents state carryover)
        if run_fewshot:
            by_ctx = {}
            for r in te_recs:
                by_ctx.setdefault(r["context"], []).append(r)
            for k in FEWSHOT_KS:
                if k == 0:
                    continue
                for cl, cl_recs in sorted(by_ctx.items()):
                    for sup, qry in _deterministic_fewshot_splits(cl_recs, k):
                        m_draw = measure("adapt", copy.deepcopy, m)
                        if hasattr(m_draw, "adapt"):
                            measure("adapt", m_draw.adapt, sup)
                            record_footprint(m_draw)
                        pk = predict(m_draw, strip_outcome_records(qry))
                        k_preds[k].append(pk)
                        k_recs[k].extend(qry)

    track_a = {}
    pred_hashes = {}
    for k in (FEWSHOT_KS if run_fewshot else [0]):
        P = np.vstack(k_preds[k])
        recs = k_recs[k]
        A = _add_anchor_preds(ds, recs, "A")
        track_a[f"k={k}"] = score_predictions(recs, P, add_preds=A)
        pred_hashes[f"A_k{k}"] = sha256_array(P)

    # Headline EmeraldBay-Chem Score: 100 / geom_mean(ratios across k)
    ratios_k = [track_a[f"k={k}"]["mse_ratio_vs_ADD"] for k in (FEWSHOT_KS if run_fewshot else [0])]
    geom_ratio = float(np.exp(np.mean(np.log(np.maximum(ratios_k, 1e-12)))))
    emeraldbay_chem_score = float(100.0 / geom_ratio)

    results = {
        "entrant": name,
        "split": split,
        "gene_panel": int(ds.n_genes),
        "emeraldbay_chem_score": emeraldbay_chem_score,
        "track_A_unseen_context": track_a,
        "fewshot_na_note": "k=20 and k=50 are N/A on exact-matched Track A (each EmeraldBay cell line has 15-17 exact-matched pairs and <=41 total pairs).",
    }

    if run_tracks_bcd:
        # --- Track B: Unseen Combination (leave-one-family-out) ---
        families = sorted(set(r["family"] for r in dev_matched))
        tb_preds, tb_recs = [], []
        if split == "dev":
            for fam in families:
                tr = [r for r in dev_matched if r["family"] != fam]
                te = [r for r in dev_matched if r["family"] == fam]
                # To avoid context leakage on DEV, use CV folds per family
                for f in sorted(set(r["fold"] for r in te)):
                    tr_f = [r for r in tr if r["fold"] != f]
                    te_f = [r for r in te if r["fold"] == f]
                    m = fit_model(tr_f)
                    tb_preds.append(predict(m, strip_outcome_records(te_f)))
                    tb_recs.extend(te_f)
        else:
            for fam in families:
                tr = [r for r in dev_matched if r["family"] != fam]
                te = [r for r in sealed_matched if r["family"] == fam]
                if not te:
                    continue
                m = fit_model(tr)
                tb_preds.append(predict(m, strip_outcome_records(te)))
                tb_recs.extend(te)
        PB = np.vstack(tb_preds)
        results["track_B_unseen_combination"] = score_predictions(tb_recs, PB, add_preds=_add_anchor_preds(ds, tb_recs, "B"))
        pred_hashes["B"] = sha256_array(PB)

        # --- Track C: Unseen Drug (leave-one-drug-out) ---
        drugs = sorted(set(r["drug_a"] for r in dev_matched) | set(r["drug_b"] for r in dev_matched))
        tc_preds, tc_recs = [], []
        if split == "dev":
            for dr in drugs:
                tr = [r for r in dev_matched if r["drug_a"] != dr and r["drug_b"] != dr]
                te = [r for r in dev_matched if r["drug_a"] == dr or r["drug_b"] == dr]
                for f in sorted(set(r["fold"] for r in te)):
                    tr_f = [r for r in tr if r["fold"] != f]
                    te_f = [r for r in te if r["fold"] == f]
                    if not te_f:
                        continue
                    m = fit_model(tr_f)
                    tc_preds.append(predict(m, strip_outcome_records(te_f)))
                    tc_recs.extend(te_f)
        else:
            for dr in drugs:
                tr = [r for r in dev_matched if r["drug_a"] != dr and r["drug_b"] != dr]
                te = [r for r in sealed_matched if r["drug_a"] == dr or r["drug_b"] == dr]
                if not te:
                    continue
                m = fit_model(tr)
                tc_preds.append(predict(m, strip_outcome_records(te)))
                tc_recs.extend(te)
        PC = np.vstack(tc_preds)
        results["track_C_unseen_drug"] = score_predictions(tc_recs, PC, add_preds=_add_anchor_preds(ds, tc_recs, "C"))
        pred_hashes["C"] = sha256_array(PC)

        # --- Track D: Unseen Dose (unmatched-dose drug-matched pairs) ---
        td_preds, td_recs = [], []
        if split == "dev":
            for f in sorted(set(r["fold"] for r in dev_matched)):
                tr_f = [r for r in dev_matched if r["fold"] != f]
                te_f = [r for r in dev_unmatched if r["fold"] == f]
                if not te_f:
                    continue
                m = fit_model(tr_f)
                td_preds.append(predict(m, strip_outcome_records(te_f)))
                td_recs.extend(te_f)
        else:
            m = fit_model(dev_matched)
            td_preds.append(predict(m, strip_outcome_records(sealed_unmatched)))
            td_recs.extend(sealed_unmatched)
        PD = np.vstack(td_preds)
        results["track_D_unseen_dose"] = score_predictions(td_recs, PD, add_preds=_add_anchor_preds(ds, td_recs, "D"))
        pred_hashes["D"] = sha256_array(PD)

    total_cpu_s, peak_ram_mb = check_caps()
    results["footprint"] = {
        "measurement_scope": RESOURCE_SCOPE,
        **peak_state,
        **{f"{stage}_cpu_s": round(seconds, 6) for stage, seconds in cpu.items()},
        "infer_pairs": infer_count,
        "infer_ms_per_pair": round(1000.0 * cpu["infer"] / max(infer_count, 1), 6),
        "total_cpu_s": round(total_cpu_s, 6),
        "total_wall_s": round(time.perf_counter() - t_all0, 6),
        "peak_ram_mb": round(peak_ram_mb, 2),
        "symmetry_max_abs_diff": sym_max_diff,
        "within_caps": True,
    }

    # Additive record; receipts frozen before v2.1 have no numerical_environment field.
    results["numerical_environment"] = numerical_environment()

    results["receipt_hashes"] = {
        "data_npz_sha256": data_sha256,
        "scorer_sha256": sha256_file(Path(__file__)),
        "splits_sha256": sha256_file(SPLITS_JSON),
        "prereg_sha256": sha256_file(PREREG_JSON),
        "code_sha256": sha256_file(code_path) if code_path and code_path.exists() else None,
        "predictions_sha256": pred_hashes,
    }
    return results


def save_receipt(res: dict, *, output_dir: Path = RECEIPT_DIR) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    fname = f"{res['entrant']}__{res['split']}.json"
    p = output_dir / fname
    with p.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(res, indent=2, sort_keys=True) + "\n")
    return p


def serialize_footprint(arrays: dict[str, np.ndarray], n_params: int) -> dict:
    """Measure exact raw and gzipped byte size of a model's learned parameter dict."""
    raw = b"".join(np.ascontiguousarray(v).tobytes() for v in arrays.values())
    gz = gzip.compress(raw, compresslevel=9) if raw else b""
    return {"n_params": int(n_params), "raw_bytes": len(raw), "gzip_bytes": len(gz)}
