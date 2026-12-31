# SPDX-License-Identifier: GPL-3.0-only
"""Run all 11 registered baselines on DEV and SEALED HOLDOUT to seal the norman-expression track."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from scorer import run_isolated, BENCH_DIR

BASELINES = [
    ("ADD", "baselines:make_add"),
    ("MID", "baselines:make_mid"),
    ("ZERO", "baselines:make_zero"),
    ("TRAIN_MEAN", "baselines:make_train_mean"),
    ("MAX_ABS", "baselines:make_max_abs"),
    ("SINGLES_RIDGE", "baselines:make_singles_ridge"),
    ("PCA_LINEAR_RIDGE", "baselines:make_pca_linear_ridge"),
    ("OPAL_V1_KERNEL", "baselines:make_opal_v1_kernel"),
    ("SCLAMBDA_LATENT_CPU", "baselines:make_sclambda_latent"),
    ("GEARS_LITE_CPU", "baselines:make_gears_lite"),
    ("CPA_BIOLORD_CPU", "baselines:make_cpa_biolord"),
]

def main():
    dev_rows = []
    hold_rows = []
    for name, spec in BASELINES:
        rd = run_isolated(spec, "dev", name, run_loco=True, save_receipt=True)
        dev_rows.append(rd)
        fsd = rd["dev_fewshot"]
        print(
            f"[DEV ] {name:<21} | Norman={fsd['norman_score']:7.3f} (All={fsd['score_all']:7.3f} DE20={fsd['score_de20']:7.3f}) "
            f"| 0s={rd['dev_0seen']['ratio_all']:.3f}/{rd['dev_0seen']['ratio_de20']:.3f} "
            f"1s={rd['dev_1seen']['ratio_all']:.3f}/{rd['dev_1seen']['ratio_de20']:.3f} "
            f"2s={rd['dev_2seen']['ratio_all']:.3f}/{rd['dev_2seen']['ratio_de20']:.3f} "
            f"| cpu={rd['runtime']['cpu_time_s']:5.2f}s",
            flush=True,
        )
        rh = run_isolated(spec, "holdout", name, run_loco=True, save_receipt=True)
        hold_rows.append(rh)
        fsh = rh["holdout_fewshot"]
        h0 = rh["holdout_full_dev"]["0-seen"]
        h1 = rh["holdout_full_dev"]["1-seen"]
        h2 = rh["holdout_full_dev"]["2-seen"]
        print(
            f"[HOLD] {name:<21} | Norman={fsh['norman_score']:7.3f} (All={fsh['score_all']:7.3f} DE20={fsh['score_de20']:7.3f}) "
            f"| 0s={h0['ratio_all']:.3f}/{h0['ratio_de20']:.3f} "
            f"1s={h1['ratio_all']:.3f}/{h1['ratio_de20']:.3f} "
            f"2s={h2['ratio_all']:.3f}/{h2['ratio_de20']:.3f} "
            f"| params={rh['footprint']['n_params']:>7} gz={rh['footprint']['gzip_bytes']/1024:6.1f}KB cpu={rh['runtime']['cpu_time_s']:5.2f}s",
            flush=True,
        )

    hold_rows.sort(key=lambda r: -r["holdout_fewshot"]["norman_score"])
    lines = [
        "# norman-expression Benchmark Track — Baseline Leaderboard (Sealed)",
        "",
        "Anchor: ADD (s_a + s_b) = 100.000. Higher is better. Norman_Score = 100 / sqrt(Ratio_all * Ratio_de20) over k in {0, 5, 10, 20, 50}.",
        "",
        "| Rank | Entrant | Sealed Norman | Score All | Score DE20 | r_all | r_de20 | 0-seen (all/de20) | 1-seen (all/de20) | 2-seen (all/de20) | LOCO (all/de20) | Params | Gzip (KB) | CPU (s) | RAM (MB) |",
        "|---:|---|---:|---:|---:|---:|---:|---|---|---|---|---|---:|---:|---:|---:|",
    ]
    for rank, r in enumerate(hold_rows, 1):
        fs = r["holdout_fewshot"]
        h0 = r["holdout_full_dev"]["0-seen"]
        h1 = r["holdout_full_dev"]["1-seen"]
        h2 = r["holdout_full_dev"]["2-seen"]
        lo = r["full_loco"]
        fp = r["footprint"]
        rt = r["runtime"]
        lines.append(
            f"| {rank} | {r['name']} | **{fs['norman_score']:.3f}** | {fs['score_all']:.3f} | {fs['score_de20']:.3f} | "
            f"{fs['pearson_delta_all']:.4f} | {fs['pearson_delta_de20']:.4f} | "
            f"{h0['ratio_all']:.3f}/{h0['ratio_de20']:.3f} | {h1['ratio_all']:.3f}/{h1['ratio_de20']:.3f} | "
            f"{h2['ratio_all']:.3f}/{h2['ratio_de20']:.3f} | {lo['ratio_all']:.3f}/{lo['ratio_de20']:.3f} | "
            f"{fp['n_params']:,} | {fp['gzip_bytes']/1024:.1f} | {rt['cpu_time_s']:.2f} | {rt['peak_ram_mb']:.1f} |"
        )
    (BENCH_DIR / "leaderboard_baselines.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    (BENCH_DIR / "leaderboard_baselines.json").write_text(json.dumps({"dev": dev_rows, "holdout": hold_rows}, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("\nWrote leaderboard_baselines.md and leaderboard_baselines.json")

if __name__ == "__main__":
    main()
