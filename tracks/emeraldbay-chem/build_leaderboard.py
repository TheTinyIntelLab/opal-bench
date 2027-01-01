# SPDX-License-Identifier: GPL-3.0-only
"""Render the standalone emeraldbay-chem leaderboard from the frozen receipts.

Reads receipts/<ENTRANT>__sealed.json and receipts/<ENTRANT>__dev.json and writes
leaderboard.md and leaderboard.json next to this file. It needs no data and fits
no models. Run with --check to fail when the committed files differ from the receipts.

The standalone sealed score also contributes to the combined leaderboard.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

TRACK_DIR = Path(__file__).resolve().parent
RECEIPT_DIR = TRACK_DIR / "receipts"
LEDGER = TRACK_DIR / "records" / "SPENT_HOLDOUT_LEDGER.json"
KS = ("k=0", "k=2", "k=5", "k=10")

HEADER = """# emeraldbay-chem leaderboard

The standalone sealed score is the EmeraldBay component of the [combined leaderboard](../combined_leaderboard.md).

The v2.1 qualification floor requires a sealed score strictly above the unrounded `ZERO` score and positive Track A k = 0 Pearson delta correlation. The table retains descriptive score ranks for all rows. See the [v2.0.0 board](https://github.com/TheTinyIntelLab/opal-bench/blob/v2.0.0/tracks/emeraldbay-chem/leaderboard.md) and [errata](../V2_1_ERRATA.md).

The `Resource scope` column states which measurement scope each row's resource columns carry; the JSON leaderboard repeats it per row as `resource_measurement_scope`. `v2.0.0-track-a` rows carry the frozen v2.0.0 measurements: fit covers Track A, inference covers Track A k = 0, and parameters and gzip bytes describe the first fitted model before adaptation, with the full-scope replay measurements in the [errata](../V2_1_ERRATA.md#emeraldbay-resource-measurements). `full-a-d-process-cpu-v1` rows were scored by the current harness: fit and inference CPU cover Tracks A-D, and parameters and gzip bytes include the adapted state. Compare resources only within one scope.

`CPA_BIOLORD_CPU` and `GEARS_LITE_CPU` each omit 20 learned values from the published parameter count and serialized size below, because one normalization array their `predict` reads was missing from the footprint map. The receipts keep the published figures; the corrected sizes are in the [footprint correction](../V2_1_ERRATA.md#emeraldbay-footprint-undercount).

`EmeraldBay-Chem Score = 100 / geom_mean(Track A MSE / ADD at k = 0, 2, 5, 10)` on the 12 sealed cell lines (1,024 vehicle-selected genes). Higher is better and `ADD` = 100.00.

**ADD is a weak anchor on this track.** Adding two single-drug effects also adds their vehicle noise, so the predict-nothing `ZERO` baseline scores {zero:.2f}. Read every score against `ZERO` ({zero:.2f}) and the strongest frontier baseline `CPA_STYLE` ({cpa:.2f}), not against `ADD` alone.

Track A k = 20 and 50 are N/A: each cell line has only 15–17 exact-dose matched pairs. Tracks B (unseen combination), C (unseen drug) and D (unseen dose) are scored at k = 0 on the sealed cell lines. Ratios are MSE / ADD (lower is better). The k = 0 interval is a 1,000-draw cell-line block bootstrap.

All scores come from the SHA-256-seeded harness (see [the reproducibility fix](records/RESEARCH_RECORD.md#post-confirmation-reproducibility-fix-2026-12-31-ist)). Regenerate this file with `python tracks/emeraldbay-chem/build_leaderboard.py`.

"""

COLUMNS = (
    "| Rank | Entrant | Sealed score ↑ | DEV score ↑ | A k=0 [95% CI] ↓ | A k=2 ↓ | A k=5 ↓ | A k=10 ↓ "
    "| B combo ↓ | C drug ↓ | D dose ↓ | Top-50 DE MSE ↓ | Pearson Δ r ↑ | Cell lines beating ADD (k=0) "
    "| Params | Gzip KB | Fit CPU s | Infer ms/pair | Peak RAM MB | Resource scope | v2.1 floor |\n"
    "| ---: | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- |\n"
)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_rows() -> list[dict]:
    rows = []
    for sealed_path in sorted(RECEIPT_DIR.glob("*__sealed.json")):
        sealed = json.loads(sealed_path.read_text(encoding="utf-8"))
        dev_path = RECEIPT_DIR / sealed_path.name.replace("__sealed.json", "__dev.json")
        dev = json.loads(dev_path.read_text(encoding="utf-8"))
        a = sealed["track_A_unseen_context"]
        a0 = a["k=0"]
        fp = sealed["footprint"]
        rows.append({
            "entrant": sealed["entrant"],
            "sealed_score": sealed["emeraldbay_chem_score"],
            "dev_score": dev["emeraldbay_chem_score"],
            "track_A_ratio": {k: a[k]["mse_ratio_vs_ADD"] for k in KS},
            "track_A_k0_ci95": a0["ratio_ci95"],
            "track_A_k0_top50_de_mse": a0["top50_de_mse"],
            "track_A_k0_pearson_delta": a0["pearson_delta"],
            "track_A_k0_contexts_beating_add": round(a0["ctx_win_rate_vs_ADD"] * a0["n_contexts"]),
            "track_A_k0_contexts": a0["n_contexts"],
            "track_B_ratio": sealed["track_B_unseen_combination"]["mse_ratio_vs_ADD"],
            "track_C_ratio": sealed["track_C_unseen_drug"]["mse_ratio_vs_ADD"],
            "track_D_ratio": sealed["track_D_unseen_dose"]["mse_ratio_vs_ADD"],
            "n_params": fp["n_params"],
            "gzip_bytes": fp["gzip_bytes"],
            "fit_cpu_s": fp["fit_cpu_s_trackA"] if "fit_cpu_s_trackA" in fp else fp["fit_cpu_s"],
            "infer_ms_per_pair": fp["infer_ms_per_pair"],
            "peak_ram_mb": fp["peak_ram_mb"],
            "symmetry_max_abs_diff": fp["symmetry_max_abs_diff"],
            "resource_measurement_scope": fp.get("measurement_scope", "v2.0.0-track-a"),
            "sealed_receipt": f"receipts/{sealed_path.name}",
            "sealed_receipt_sha256": _sha256(sealed_path),
            "dev_receipt": f"receipts/{dev_path.name}",
            "dev_receipt_sha256": _sha256(dev_path),
        })
    zero = next(row["sealed_score"] for row in rows if row["entrant"] == "ZERO")
    for row in rows:
        row["qualification_status"] = (
            "qualified" if row["sealed_score"] > zero and row["track_A_k0_pearson_delta"] > 0
            else "below_emeraldbay_floor"
        )
    rows.sort(key=lambda r: -r["sealed_score"])
    for rank, row in enumerate(rows, 1):
        row["rank"] = rank
    return rows


def render(rows: list[dict]) -> tuple[str, str]:
    by_name = {r["entrant"]: r for r in rows}
    text = HEADER.format(
        zero=by_name["ZERO"]["sealed_score"],
        cpa=by_name["CPA_STYLE"]["sealed_score"],
    ) + COLUMNS
    for r in rows:
        name = r["entrant"]
        lo, hi = r["track_A_k0_ci95"]
        ta = r["track_A_ratio"]
        text += (
            f"| {r['rank']} | {name} | {r['sealed_score']:.2f} | {r['dev_score']:.2f} "
            f"| {ta['k=0']:.4f} [{lo:.4f}, {hi:.4f}] | {ta['k=2']:.4f} | {ta['k=5']:.4f} | {ta['k=10']:.4f} "
            f"| {r['track_B_ratio']:.4f} | {r['track_C_ratio']:.4f} | {r['track_D_ratio']:.4f} "
            f"| {r['track_A_k0_top50_de_mse']:.4f} | {r['track_A_k0_pearson_delta']:.4f} "
            f"| {r['track_A_k0_contexts_beating_add']}/{r['track_A_k0_contexts']} "
            f"| {r['n_params']:,} | {r['gzip_bytes'] / 1024:.1f} | {r['fit_cpu_s']:.4f} | {r['infer_ms_per_pair']:.3f} | {r['peak_ram_mb']:.2f} | {r['resource_measurement_scope']} | {r['qualification_status']} |\n"
        )
    ledger = json.loads(LEDGER.read_text(encoding="utf-8"))
    payload = {
        "track": "emeraldbay-chem",
        "standalone": "The sealed score contributes to the combined Opal-Bench leaderboard (../combined_leaderboard.md).",
        "score": "100 / geom_mean(Track A MSE / ADD at k = 0, 2, 5, 10), sealed cell lines, 1,024 genes",
        "anchor": "ADD = 100.00 (weak anchor; compare with ZERO and CPA_STYLE)",
        "qualification_floor": {
            "sealed_score_strictly_above": by_name["ZERO"]["sealed_score"],
            "track_A_k0_pearson_delta_strictly_above": 0,
        },
        "resource_measurement_scope": (
            "Stated per row. v2.0.0-track-a: Track A fit, Track A k=0 inference, first fit before adaptation. "
            "full-a-d-process-cpu-v1: Tracks A-D fit and inference, adapted state included in parameters and gzip bytes."
        ),
        "splits_sha256": ledger["splits_sha256"],
        "bench_preregistration_sha256": ledger["bench_preregistration_sha256"],
        "sealed": rows,
    }
    return text, json.dumps(payload, indent=2) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="fail if leaderboard files are stale")
    args = ap.parse_args()
    md, js = render(load_rows())
    targets = {TRACK_DIR / "leaderboard.md": md, TRACK_DIR / "leaderboard.json": js}
    if args.check:
        stale = [p.name for p, body in targets.items()
                 if not p.exists() or p.read_text(encoding="utf-8") != body]
        if stale:
            sys.exit(f"Stale: {', '.join(stale)}. Run python tracks/emeraldbay-chem/build_leaderboard.py")
        return
    for path, body in targets.items():
        path.write_text(body, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
