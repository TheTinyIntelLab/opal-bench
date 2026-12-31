# SPDX-License-Identifier: GPL-3.0-only
"""Audit the frozen shipped HF opal-norman v1 checkpoint on its 38 benchmark_pairs and our sealed holdout."""
import importlib.util
import json
import os
from pathlib import Path

from opal_bench.numerical_env import pin_threads

pin_threads()

import numpy as np

TRACK_DIR = Path(__file__).resolve().parent
V1_DIR = Path(os.environ.get("OPAL_V1_NORMAN_CHECKPOINT", TRACK_DIR / "external" / "opal-norman"))
V1_SRC = Path(os.environ.get("OPAL_V1_SRC", TRACK_DIR / "external" / "opal_v1_src"))
DATA_PATH = Path(os.environ.get("OPAL_NORMAN_DATA", TRACK_DIR / "data" / "norman_log2.npz"))
SPLITS_PATH = TRACK_DIR / "splits.json"

_spec = importlib.util.spec_from_file_location("v1k", V1_SRC / "src" / "models" / "kernel.py")
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
KernelResidual = _mod.KernelResidual

d = np.load(DATA_PATH, allow_pickle=True)
singles = d["singles"].astype(np.float64)
doubles = d["doubles"].astype(np.float64)
pairs = d["pairs"].astype(np.int64)
targets = [str(t) for t in d["targets"]]
t_idx = {t: i for i, t in enumerate(targets)}
pair_map = {tuple(sorted((int(a), int(b)))): idx for idx, (a, b) in enumerate(pairs)}
de20_idx = np.argsort(-np.abs(doubles), axis=1)[:, :20]

man = json.loads((V1_DIR / "manifest.json").read_text(encoding="utf-8"))
m0 = np.load(V1_DIR / "member_0.npz")
kr = KernelResidual(singles, man["members"][0]["config"]).restore({k: m0[k] for k in m0.files})

v1_train_idx = [pair_map[tuple(sorted((t_idx[a], t_idx[b])))] for a, b in man["training_pairs"]]
v1_bench_idx = [pair_map[tuple(sorted((t_idx[a], t_idx[b])))] for a, b in man["benchmark_pairs"]]

splits = json.loads(SPLITS_PATH.read_text(encoding="utf-8"))
hold_idx = splits["holdout_idx"]
overlap = sorted(set(v1_train_idx) & set(hold_idx))

def score_subset(idxs, label):
    idxs = np.array(idxs, dtype=int)
    yp = kr.predict(pairs[idxs].tolist())
    yt = doubles[idxs]
    ya = singles[pairs[idxs, 0]] + singles[pairs[idxs, 1]]
    row = np.arange(len(idxs))[:, None]
    mse_all = float(np.mean((yp - yt) ** 2))
    mse_all_add = float(np.mean((ya - yt) ** 2))
    mse_de20 = float(np.mean((yp[row, de20_idx[idxs]] - yt[row, de20_idx[idxs]]) ** 2))
    mse_de20_add = float(np.mean((ya[row, de20_idx[idxs]] - yt[row, de20_idx[idxs]]) ** 2))
    r_all = mse_all / mse_all_add
    r_de20 = mse_de20 / mse_de20_add
    score = 100.0 / float(np.sqrt(r_all * r_de20))
    print(f"{label:<36} n={len(idxs):2d} | r_all={r_all:.4f} (S_all={100/r_all:6.2f}) | r_de20={r_de20:.4f} (S_de20={100/r_de20:6.2f}) | Composite={score:6.2f}")

print("Frozen HF opal-norman v1 checkpoint audit:")
print(f"  v1 member_0.npz size: {(V1_DIR / 'member_0.npz').stat().st_size:,} bytes")
print(f"  v1 references.npz size: {(V1_DIR / 'references.npz').stat().st_size:,} bytes")
print(f"  overlap between v1 88 training_pairs and our 40 sealed holdout pairs: {len(overlap)}/40 (cannot treat frozen v1 as blind on those {len(overlap)} pairs; refitted OPAL_V1_KERNEL IS blind!)")
score_subset(v1_bench_idx, "v1 own 38 benchmark_pairs (34 2-seen)")
score_subset(sorted(set(hold_idx) - set(v1_train_idx)), "sealed holdout NOT in v1 train")
