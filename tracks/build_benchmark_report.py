# SPDX-License-Identifier: GPL-3.0-only
"""Publish receipt-level diagnostics without running or reranking entrants."""

import argparse
import json
import sys
from pathlib import Path
from statistics import geometric_mean

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tracks.governance import (
    ROOT, SPLITS, TRACKS, check_or_write, frozen_footprint, published_score, read_json,
    receipt_paths, sha256,
)

MEANINGFUL = {
    "growth": "Call a gain screen-robust only if its adapted ratio is lower in every paired "
    "leave-one-screen-out comparison and its aggregate k=0 ratio is at most 1. "
    "These four omissions measure sensitivity. They do not give a population confidence interval.",
    "norman-expression": "Use the registered ADD reference for practical improvement: "
    "Norman Score >103 and both component scores >102, with the k=0 and 0-seen composite ratios at most 1. "
    "Claims between entrants need paired uncertainty. Frozen aggregates cannot support a pair-level bootstrap. "
    "Future receipts need paired per-pair residuals and draw assignments, with dependence accounted for.",
    "emeraldbay-chem": "Against ADD use the registered Track A k=0 rule: ratio at most 0.900 "
    "and upper 95% bound below 1. Against ZERO or another entrant, require a paired cell-line "
    "interval on the MSE difference excluding zero and inspect Tracks B/C/D separately. "
    "Marginal ADD intervals alone cannot test that comparison.",
}
GROWTH_KS = ("0", "5", "10", "20", "50")
CHEM_KS = ("k=0", "k=2", "k=5", "k=10")
CHEM_EXTRA = ("track_B_unseen_combination", "track_C_unseen_drug", "track_D_unseen_dose")


def chem_metrics(block, *, score_interval=False):
    low, high = block["ratio_ci95"]
    return {
        "ratio_vs_add": block["mse_ratio_vs_ADD"], "ratio_ci95": [low, high],
        "budget_score_ci95": [100 / high, 100 / low] if score_interval and low > 0 else None,
        "cell_line_win_rate_vs_add": block["ctx_win_rate_vs_ADD"], "cell_lines": block["n_contexts"],
        "top50_de_mse": block["top50_de_mse"], "pearson_delta": block["pearson_delta"],
    }


def build(root=ROOT):
    tracks = {}
    screens = read_json(root / "tracks/growth/splits.json")["held_labs"]
    for track in SPLITS:
        rows = []
        for path in receipt_paths(root, track):
            rec = read_json(path)
            row = {
                "entrant": rec.get("entrant", rec.get("name")), "score": published_score(track, rec),
                "receipt_path": path.relative_to(root).as_posix(), "receipt_sha256": sha256(path),
                "footprint": frozen_footprint(track, rec),
            }
            if track == "growth":
                per_screen = {}
                for screen in screens:
                    ratios = {k: rec["per_screen"][screen][k]["ratio"] for k in GROWTH_KS}
                    adapted = 100 / geometric_mean(ratios[k] for k in GROWTH_KS[1:])
                    per_screen[screen] = {"ratios": ratios, "adapted_screen_score": round(adapted, 8)}
                # Quantize new diagnostics to suppress platform libm roundoff in generated files.
                # The registered geometric mean weights every screen and adapted budget equally.
                sensitivity = {}
                for excluded in screens:
                    ratios = (item["ratios"][k] for screen, item in per_screen.items()
                              if screen != excluded for k in GROWTH_KS[1:])
                    sensitivity[excluded] = round(100 / geometric_mean(ratios), 8)
                row.update(per_k=rec["per_k_ratio"], per_screen=per_screen,
                           leave_one_screen_out=sensitivity,
                           leave_one_screen_out_range=[min(sensitivity.values()), max(sensitivity.values())])
            elif track == "norman-expression":
                row.update(per_k=rec["holdout_fewshot"]["per_k"],
                           per_regime={**rec["holdout_full_dev"], "Full LOCO": rec.get("full_loco")})
            else:
                row.update(track_a={k: chem_metrics(rec["track_A_unseen_context"][k], score_interval=True) for k in CHEM_KS},
                           tracks_bcd={key: chem_metrics(rec[key]) for key in CHEM_EXTRA})
            rows.append(row)
        tracks[track] = {"meaningful_difference": MEANINGFUL[track], "sealed": rows}
    return {"$comment": "SPDX-License-Identifier: GPL-3.0-only", "schema_version": "1.0.0", "tracks": tracks}


def fmt(value, places=4):
    return f"{value:.{places}f}" if value is not None else "—"


def interval(bounds):
    return "–".join(fmt(value) for value in bounds) if bounds else "—"


def render(payload):
    lines = [
        "<!-- SPDX-License-Identifier: GPL-3.0-only -->", "# Benchmark report", "",
        "Headline scores are copied from the frozen receipts. The diagnostics describe sensitivity and "
        "coverage within the frozen cohorts. [Machine-readable summary](benchmark_summary.json) · "
        "[Benchmark specification](../BENCHMARK_SPEC.md)", "",
        "Raw and gzip KB are bytes divided by 1,024. The RAM heading retains the standard receipt "
        "field name; the frozen Norman and EmeraldBay worker measurements use binary MiB. "
        "A dash means the standardized measurement was unavailable.", "",
    ]
    for track, block in payload["tracks"].items():
        lines.extend([f"## {track}", "", block["meaningful_difference"], ""])
        if track == "growth":
            lines.extend([
                "The growth track uses Python `tracemalloc` and reports peak traced MiB in its own column.",
                "",
            ])
        elif track == "norman-expression":
            lines.extend(["Norman's worker records combined CPU time, including fit and inference, in one field.", ""])
        else:
            lines.extend(["The resource scope column states what each row's resources measure. "
                          "`v2.0.0-track-a` rows report frozen v2.0.0 resources: Track A fit, Track A k=0 inference, "
                          "and the first fitted state before adaptation; see [v2.1 errata](V2_1_ERRATA.md#emeraldbay-resource-measurements) "
                          "for their full-scope replay measurements. `full-a-d-process-cpu-v1` rows report Tracks A-D fit and "
                          "inference, with the adapted state counted in parameters and gzip bytes. Compare resources only "
                          "within one scope.", "",
                          "`CPA_BIOLORD_CPU` and `GEARS_LITE_CPU` each omit 20 learned values from the published parameter count and serialized size below, because one normalization array their `predict` reads was missing from the footprint map. The receipts keep the published figures; the corrected sizes are in the [footprint correction](V2_1_ERRATA.md#emeraldbay-footprint-undercount).", ""])
        if track == "emeraldbay-chem":
            lines.extend([
                "| Entrant | Published score | Params | Raw KB | Gzip KB | Fit CPU s | Infer/Score CPU s | Peak RAM MB | Symmetry max abs Δ | Combined CPU s | Peak traced MiB | Infer ms/pair | Resource scope |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
            ])
        else:
            lines.extend([
                "| Entrant | Published score | Params | Raw KB | Gzip KB | Fit CPU s | Infer/Score CPU s | Peak RAM MB | Symmetry max abs Δ | Combined CPU s | Peak traced MiB | Infer ms/pair |",
                "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
            ])
        for row in block["sealed"]:
            fp = row["footprint"]
            lines.append(
                f"| {row['entrant']} | {row['score']:.6g} | {fp['n_params']:,} | "
                f"{fp['raw_bytes'] / 1024:.3f} | {fp['gzip_bytes'] / 1024:.3f} | "
                f"{fmt(fp['fit_cpu_s'])} | {fmt(fp['infer_cpu_s'])} | {fmt(fp['peak_ram_mb'], 2)} | "
                f"{fp['symmetry_max_abs_diff']:.4g} | {fmt(fp.get('combined_cpu_s'))} | "
                f"{fmt(fp.get('peak_traced_mib'), 2)} | {fmt(fp.get('infer_ms_per_pair'))} |"
                + (f" {fp['measurement_scope']} |" if track == "emeraldbay-chem" else "")
            )
        lines.append("")
        if track == "growth":
            lines.extend([
                "### Screen and leave-one-screen-out sensitivity", "",
                "Each screen value uses the adapted budgets 5, 10, 20 and 50. LOSO columns "
                "show the adapted score over the remaining three screens.", "",
                "| Entrant | Screen | Adapted screen score | k=0 ratio | k=5 ratio | k=10 ratio | k=20 ratio | k=50 ratio | LOSO without this screen | LOSO range |",
                "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
            ])
            for row in block["sealed"]:
                for screen, item in row["per_screen"].items():
                    ratios = " | ".join(fmt(item["ratios"][k]) for k in GROWTH_KS)
                    lines.append(f"| {row['entrant']} | {screen} | {fmt(item['adapted_screen_score'])} | {ratios} | "
                                 f"{fmt(row['leave_one_screen_out'][screen])} | {interval(row['leave_one_screen_out_range'])} |")
        elif track == "norman-expression":
            lines.extend([
                "### Few-shot budgets", "",
                "| Entrant | k | All-gene ratio | Top-20 DE ratio | Norman score |",
                "| --- | ---: | ---: | ---: | ---: |",
            ])
            for row in block["sealed"]:
                for k, item in row["per_k"].items():
                    lines.append(f"| {row['entrant']} | {k} | {fmt(item['ratio_all'])} | "
                                 f"{fmt(item['ratio_de20'])} | {fmt(item['norman_score'])} |")
            lines.extend([
                "", "### Transfer regimes", "",
                "The seen-gene regimes use the full DEV fit. Full LOCO is the separate leave-one-combination-out diagnostic.",
                "",
                "| Entrant | Regime | All-gene ratio | Top-20 DE ratio |",
                "| --- | --- | ---: | ---: |",
            ])
            for row in block["sealed"]:
                for regime, item in row["per_regime"].items():
                    metrics = item or {}
                    lines.append(f"| {row['entrant']} | {regime} | {fmt(metrics.get('ratio_all'))} | "
                                 f"{fmt(metrics.get('ratio_de20'))} |")
        else:
            lines.extend([
                "### Cell-line block-bootstrap intervals and transfer", "",
                "The receipt stores marginal 95% intervals from 1,000 cell-line block draws. "
                "The Track A per-budget score interval reverses the bounds under 100 / ratio. "
                "The headline geometric mean needs joint bootstrap draws across budgets for an interval.",
                "",
                "| Entrant | Track / budget | MSE/ADD | 95% ratio interval | 95% budget score interval | Cell lines beating ADD | Top-50 DE MSE | Pearson Δ r |",
                "| --- | --- | ---: | --- | --- | ---: | ---: | ---: |",
            ])
            for row in block["sealed"]:
                diagnostics = {**{f"A {k}": v for k, v in row["track_a"].items()},
                               **dict(zip(("B combo", "C drug", "D dose"), row["tracks_bcd"].values()))}
                for label, item in diagnostics.items():
                    score_ci = interval(item["budget_score_ci95"]) if label.startswith("A ") else "—"
                    wins = item["cell_line_win_rate_vs_add"]
                    lines.append(f"| {row['entrant']} | {label} | {fmt(item['ratio_vs_add'])} | "
                                 f"{interval(item['ratio_ci95'])} | {score_ci} | "
                                 f"{wins:.0%} of {item['cell_lines']} | {fmt(item['top50_de_mse'])} | "
                                 f"{fmt(item['pearson_delta'])} |")
        lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        payload = build()
        check_or_write({
            TRACKS / "benchmark_summary.json": json.dumps(payload, indent=2, allow_nan=False) + "\n",
            TRACKS / "BENCHMARK_REPORT.md": render(payload),
        }, args.check)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
