# Copyright (c) 2026 The Tiny Intelligence Lab
# SPDX-License-Identifier: GPL-3.0-only
"""Render tracks/growth leaderboard.json and leaderboard.md from frozen receipts.

Frozen sealed receipts keep the pre-rename ``growth_blind_score`` field and ``"track":
"growth-blind"``, because their bytes are hashed in SPENT_HOLDOUT_LEDGER.json. See
``tracks/TRACK_RENAME.md``.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from statistics import geometric_mean
import sys
from pathlib import Path

TRACK_DIR = Path(__file__).resolve().parent
RECEIPT_DIR = TRACK_DIR / "receipts"
SPLITS_PATH = TRACK_DIR / "splits.json"
PREREG_SHA_PATH = TRACK_DIR / "PREREGISTRATION.sha256.json"
LEDGER_PATH = TRACK_DIR / "SPENT_HOLDOUT_LEDGER.json"


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def build_board() -> tuple[dict, str]:
    splits = json.loads(SPLITS_PATH.read_text(encoding="utf-8"))
    prereg = json.loads(PREREG_SHA_PATH.read_text(encoding="utf-8"))
    ledger = {e["name"]: e for e in json.loads(LEDGER_PATH.read_text(encoding="utf-8"))}

    rows = []
    for p in sorted(RECEIPT_DIR.glob("*_sealed.json")):
        rec = json.loads(p.read_text(encoding="utf-8"))
        name = rec["name"]
        if not (name in ledger): raise ValueError(f"Missing ledger entry for {name}")
        if not (sha256_file(p) == ledger[name]["receipt_sha256"]): raise ValueError(f"Receipt SHA mismatch for {name}")
        if not (rec["splits_sha256"] == prereg["files"]["splits.json"]): raise ValueError('Validation failed: rec["splits_sha256"] == prereg["files"]["splits.json"]')
        if not (rec["preregistration_sha256"] == prereg["preregistration_sha256"]): raise ValueError('Validation failed: rec["preregistration_sha256"] == prereg["preregistration_sha256"]')
        rows.append(rec)

    rows.sort(key=lambda r: (-r["growth_blind_score"], r["name"]))
    ranked = []
    prev_score = None
    prev_rank = 0
    for idx, r in enumerate(rows, start=1):
        disp = f"{r['growth_blind_score']:.3f}"
        rank = prev_rank if disp == prev_score else idx
        prev_score, prev_rank = disp, rank
        entry = dict(r)
        entry["rank"] = rank
        ranked.append(entry)

    board = {
        "track": "growth",
        "anchor": "MID_uncalibrated = 100.00",
        "score_formula": "100 / geometric_mean(MSE / MSE_MID_uncalibrated across k = 5, 10, 20, 50; equal weight per screen)",
        "preregistration_sha256": prereg["preregistration_sha256"],
        "preregistration_timestamp_ist": prereg["timestamp_ist"],
        "splits_sha256": prereg["files"]["splits.json"],
        "data_sha256": prereg["files"]["bench_pairs.csv.gz"],
        "held_labs": splits["held_labs"],
        "train_labs": splits["train_labs"],
        "totals": splits["totals"],
        "disjointness_verified": splits["disjointness_verified"],
        "sealed": ranked,
    }

    bt = "`"
    lines = [
        "# growth sealed holdout leaderboard",
        "",
        "Architecture-exposed, gene-disjoint sealed refit holdout for the Opal-Bench growth track, named `growth-blind` through v2.1.0 (0 lab overlap, 0 gene overlap, 0 pair-key overlap, 0 spent/restricted lab overlap). The four held-out screens belonged to the historical clean16 pool used during architecture design, so the fitted weights are blind but the architecture choice was not. All 10 entrants are refitted from scratch on the 96,978-pair gene-purged training set (12 open-licence screens) and scored once on the 184,951-pair sealed holdout (" + ", ".join(f"{bt}{l}{bt}" for l in splits["held_labs"]) + "; 2,135 held-out genes).",
        "",
        f"{bt}Growth Score = 100 / geometric_mean(MSE / MSE_MID_uncalibrated at k = 5, 10, 20, 50){bt} (equal weight per screen, 20 SHA-256-seeded draws per budget). Higher is better; uncalibrated {bt}MID{bt} = 100.00. {bt}k = 0{bt} is reported separately as a zero-shot safety check.",
        "",
        f"- **Pre-registration SHA-256:** {bt}{prereg['preregistration_sha256']}{bt} ({bt}{prereg['timestamp_ist']}{bt})",
        f"- **Splits SHA-256:** {bt}{prereg['files']['splits.json']}{bt}",
        "",
        "| Rank | Entrant | Growth Score ↑ | Adapted GM ↓ | k=0 ↓ | k=5 ↓ | k=10 ↓ | k=20 ↓ | k=50 ↓ | Params | Gzip KB | Train CPU s | Score CPU s | Peak RAM (MiB) |",
        "| ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in ranked:
        pk = r["per_k_ratio"]
        fp = r["footprint"]
        gz_kb = fp.get("gzip_bytes", 0) / 1024.0
        lines.append(
            f"| {r['rank']} | {r['name']} | {r['growth_blind_score']:.3f} | {r['adapted_geom_mean_ratio']:.4f} "
            f"| {pk['0']:.4f} | {pk['5']:.4f} | {pk['10']:.4f} | {pk['20']:.4f} | {pk['50']:.4f} "
            f"| {fp.get('n_params', 0):,} | {gz_kb:.1f} | {fp.get('train_cpu_s', 0.0):.2f} | {fp.get('score_cpu_s', 0.0):.2f} | {fp['peak_traced_mib']:.1f} |"
        )

    lines.extend([
        "",
        "Peak RAM here is Python allocation tracing (tracemalloc), with narrower coverage than process RSS.",
        "",
        "## Per-screen breakdown",
        "",
        "Ratios are against uncalibrated MID. The per-screen adapted score is 100 divided by the geometric mean of the four recorded adapted ratios.",
        "",
        "| Entrant | Screen | Adapted screen score | k=0 | k=5 | k=10 | k=20 | k=50 |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ])
    for r in ranked:
        for screen in splits["held_labs"]:
            ratios = r["per_screen"][screen]
            adapted = 100 / geometric_mean(ratios[k]["ratio"] for k in ("5", "10", "20", "50"))
            cells = " | ".join(f"{ratios[k]['ratio']:.4f}" for k in ("0", "5", "10", "20", "50"))
            lines.append(f"| {r['name']} | {screen} | {adapted:.3f} | {cells} |")

    lines.extend([
        "",
        "## Honest provenance notes",
        "",
        f"- {bt}OPAL_V2_GROWTH{bt} scores **146.752** on this blind 3-way disjoint holdout, **-10.694 points** below the historical post-hoc growth figure ({bt}157.446{bt}, commit {bt}89583b1{bt}), while ranking **#1 of 10** (+10.71 over calibrated {bt}MID{bt}, +14.04 over calibrated {bt}ADD{bt}, +18.95 over {bt}OPAL_V1_GROWTH{bt}, +19.16 over {bt}SINGLES_RIDGE{bt}) and preserving {bt}k = 0{bt} safety ({bt}0.9987{bt}).",
        f"- {bt}OPAL_V2_GROWTH{bt} is trained from scratch here using only its **17 bundled open-licence built-in features** (DepMap 24Q4 + STRING v12 / Ensembl Compara bundled priors + target {bt}lo{bt}/{bt}hi{bt}; 67 optional external features zero-filled) for 100% self-contained reproducibility.",
        f"- The 4 held-out screens were part of the historical {bt}clean16{bt} pool during Opal v2's architecture design, so while every weight, tree, and prior is 100% blind and 3-way disjoint, the architecture family {bt}C8_HYB15_CANON10_B5X8_SAFEK0_CLEAN16{bt} was fixed prior to this split.",
        f"- On {bt}TANG22{bt}, {bt}OPAL_V2_GROWTH{bt} slightly trails uncalibrated {bt}MID{bt} at {bt}k = 0{bt} ({bt}1.0176{bt}) and {bt}k = 5{bt} ({bt}1.0364{bt}) before beating it at {bt}k = 10, 20, 50{bt}.",
        f"- Regenerate and verify with {bt}python tracks/growth/build_leaderboard.py --check{bt}.",
        "",
    ])
    return board, "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    board, md = build_board()
    j_bytes = (json.dumps(board, indent=2) + "\n").encode("utf-8")
    m_bytes = md.encode("utf-8")
    j_path = TRACK_DIR / "leaderboard.json"
    m_path = TRACK_DIR / "leaderboard.md"

    if args.check:
        if not j_path.is_file() or j_path.read_bytes() != j_bytes:
            print("leaderboard.json is out of date", file=sys.stderr)
            return 1
        if not m_path.is_file() or m_path.read_bytes() != m_bytes:
            print("leaderboard.md is out of date", file=sys.stderr)
            return 1
        print("growth leaderboard check passed.")
        return 0

    j_path.write_bytes(j_bytes)
    m_path.write_bytes(m_bytes)
    print(f"Wrote {j_path.name} and {m_path.name} ({len(board['sealed'])} entrants).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
