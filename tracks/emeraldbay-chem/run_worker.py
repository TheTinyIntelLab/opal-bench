# SPDX-License-Identifier: GPL-3.0-only
"""Single-threaded isolated subprocess worker for scoring one emeraldbay-chem entrant."""
import argparse
import os
import sys
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

BENCH_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCH_DIR))

from eb_data import EmeraldBayDataset
from harness import evaluate_entrant, save_receipt
from baselines import REGISTRY

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=REGISTRY)
    parser.add_argument("split", choices=("dev", "sealed"))
    parser.add_argument("--output-dir", required=True, type=Path)
    args = parser.parse_args()
    name, split = args.name, args.split
    ds = EmeraldBayDataset(use_2048=False)
    cls = REGISTRY[name]
    res = evaluate_entrant(
        name=name,
        make_model=cls,
        ds=ds,
        split=split,
        code_path=BENCH_DIR / "baselines.py",
        run_fewshot=True,
        run_tracks_bcd=True,
    )
    save_receipt(res, output_dir=args.output_dir)
    ta0 = res["track_A_unseen_context"]["k=0"]
    ta10 = res["track_A_unseen_context"]["k=10"]
    tb = res["track_B_unseen_combination"]
    tc = res["track_C_unseen_drug"]
    td = res["track_D_unseen_dose"]
    fp = res["footprint"]
    print(
        f"{name:22s} | {split:6s} | Score={res['emeraldbay_chem_score']:7.2f} | "
        f"A(k0)={ta0['mse_ratio_vs_ADD']:.4f} A(k10)={ta10['mse_ratio_vs_ADD']:.4f} | "
        f"B={tb['mse_ratio_vs_ADD']:.4f} C={tc['mse_ratio_vs_ADD']:.4f} D={td['mse_ratio_vs_ADD']:.4f} | "
        f"top50={ta0['top50_de_mse']:.4f} r={ta0['pearson_delta']:.4f} | "
        f"params={fp['n_params']:7d} gz={fp['gzip_bytes']/1024:6.1f}KB ram={fp['peak_ram_mb']:5.1f}MB "
        f"sym={fp['symmetry_max_abs_diff']:.1e}"
    )

if __name__ == "__main__":
    main()
