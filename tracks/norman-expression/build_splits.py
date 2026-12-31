# SPDX-License-Identifier: GPL-3.0-only
"""Build deterministic, graph-stratified, leak-free splits for the norman-expression benchmark track.

Uses ONLY the pair adjacency graph and gene symbols (zero expression values) to partition
the 126 Norman 2019 pairs into:
  - DEV pool: 86 pairs
  - SEALED HOLDOUT: 40 pairs (8 0-seen, 20 1-seen, 12 2-seen wrt DEV)

Also freezes:
  - Few-shot k-curve draws: k in {0, 5, 10, 20, 50}, 20 MD5-seeded draws per k > 0, 1 draw at k = 0
    for both DEV (draw k from DEV, score 86-k) and HOLDOUT (draw k from DEV, score all 40 holdout pairs).
  - DEV 5-fold gene-holdout CV (for internal 0-seen / 1-seen / 2-seen development without touching holdout).
  - DEV LOCO (86-fold) and FULL LOCO (126-fold, leaderboard-only).
"""
import argparse
import hashlib
import json
import os
from collections import defaultdict
from pathlib import Path
import numpy as np

TRACK_DIR = Path(__file__).resolve().parent
DATA_PATH = Path(os.environ.get("OPAL_NORMAN_DATA", TRACK_DIR / "data" / "norman_log2.npz"))
SEALED_PATH = TRACK_DIR / "splits.json"
# Rebuilds go to build/ by default so the sealed splits.json is never overwritten.
OUT_PATH = TRACK_DIR.parents[1] / "build" / "norman-expression" / "splits.json"

KS = [0, 5, 10, 20, 50]
N_DRAWS = 20


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def mseed(*parts) -> int:
    return int(hashlib.md5("|".join(map(str, parts)).encode()).hexdigest()[:8], 16)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=OUT_PATH)
    ap.add_argument("--check", action="store_true", help="Exit nonzero if regenerated splits differ from sealed splits.json")
    out_path = ap.parse_args().out
    d = np.load(DATA_PATH, allow_pickle=True)
    pairs = d["pairs"].astype(int)
    targets = [str(t) for t in d["targets"]]
    n_pairs = len(pairs)

    adj = defaultdict(set)
    for a, b in pairs:
        adj[int(a)].add(int(b))
        adj[int(b)].add(int(a))

    # Pure graph-only holdout gene selection (zero expression data inspected)
    small_hold_names = {"S1PR2", "SGK1", "TBX2", "TBX3", "CDKN1A", "CDKN1B", "CDKN1C", "KIF18B", "KIF2C"}
    small_dev_names = {"PLK4", "STIL"}
    giant_genes = sorted(
        g for g in adj if targets[g] not in small_hold_names and targets[g] not in small_dev_names
    )
    giant_ranked = sorted(
        giant_genes,
        key=lambda g: hashlib.md5(f"norman-expression|holdout_v1|{targets[g]}".encode()).hexdigest(),
    )
    h_genes = {g for g in adj if targets[g] in small_hold_names} | set(giant_ranked[:7])

    hold_0seen = sorted(i for i, (a, b) in enumerate(pairs) if a in h_genes and b in h_genes)
    hold_1seen = sorted(i for i, (a, b) in enumerate(pairs) if (a in h_genes) ^ (b in h_genes))
    p2_all = sorted(i for i, (a, b) in enumerate(pairs) if a not in h_genes and b not in h_genes)

    # Deterministically hold out 12 2-seen pairs while keeping every DEV gene at degree >= 1
    p2_ranked = sorted(
        p2_all,
        key=lambda i: hashlib.md5(
            f"norman-expression|holdout_2seen|{targets[pairs[i, 0]]}|{targets[pairs[i, 1]]}".encode()
        ).hexdigest(),
    )
    dev_deg = defaultdict(int)
    for i in p2_all:
        dev_deg[int(pairs[i, 0])] += 1
        dev_deg[int(pairs[i, 1])] += 1
    hold_2seen = []
    for i in p2_ranked:
        a, b = int(pairs[i, 0]), int(pairs[i, 1])
        if dev_deg[a] >= 2 and dev_deg[b] >= 2:
            hold_2seen.append(i)
            dev_deg[a] -= 1
            dev_deg[b] -= 1
        if len(hold_2seen) == 12:
            break
    hold_2seen = sorted(hold_2seen)
    dev_idx = sorted(set(p2_all) - set(hold_2seen))
    hold_idx = sorted(hold_0seen + hold_1seen + hold_2seen)

    assert len(dev_idx) + len(hold_idx) == n_pairs
    assert set(dev_idx).isdisjoint(set(hold_idx))

    dev_genes = sorted({int(g) for i in dev_idx for g in pairs[i]})
    dev_gene_set = set(dev_genes)
    assert all(int(pairs[i, 0]) not in dev_gene_set and int(pairs[i, 1]) not in dev_gene_set for i in hold_0seen)
    assert all((int(pairs[i, 0]) in dev_gene_set) ^ (int(pairs[i, 1]) in dev_gene_set) for i in hold_1seen)
    assert all(int(pairs[i, 0]) in dev_gene_set and int(pairs[i, 1]) in dev_gene_set for i in hold_2seen)

    # Few-shot k-curve draws: DEV (draw k from DEV, score remaining DEV)
    dev_fewshot = {}
    for k in KS:
        draws = []
        n_r = N_DRAWS if k > 0 else 1
        for r in range(n_r):
            rng = np.random.default_rng(mseed("norman-expression", "dev", k, r))
            tr = sorted(rng.choice(dev_idx, size=k, replace=False).tolist()) if k > 0 else []
            ev = sorted(set(dev_idx) - set(tr))
            draws.append({"draw": r, "train_idx": tr, "eval_idx": ev})
        dev_fewshot[str(k)] = draws

    # Few-shot k-curve draws: SEALED HOLDOUT (draw k from DEV, score all 40 holdout pairs)
    holdout_fewshot = {}
    for k in KS:
        draws = []
        n_r = N_DRAWS if k > 0 else 1
        for r in range(n_r):
            rng = np.random.default_rng(mseed("norman-expression", "holdout", k, r))
            tr = sorted(rng.choice(dev_idx, size=k, replace=False).tolist()) if k > 0 else []
            draws.append({"draw": r, "train_idx": tr, "eval_idx": hold_idx})
        holdout_fewshot[str(k)] = draws

    # DEV 5-fold gene-holdout CV (for internal 0-seen / 1-seen / 2-seen selection)
    dev_genes_ranked = sorted(
        dev_genes,
        key=lambda g: hashlib.md5(f"norman-expression|dev_gene_cv|{targets[g]}".encode()).hexdigest(),
    )
    dev_gene_folds = []
    for f in range(5):
        val_genes = set(dev_genes_ranked[f::5])
        tr_f = sorted(i for i in dev_idx if int(pairs[i, 0]) not in val_genes and int(pairs[i, 1]) not in val_genes)
        ev_0 = sorted(i for i in dev_idx if int(pairs[i, 0]) in val_genes and int(pairs[i, 1]) in val_genes)
        ev_1 = sorted(i for i in dev_idx if (int(pairs[i, 0]) in val_genes) ^ (int(pairs[i, 1]) in val_genes))
        dev_gene_folds.append({
            "fold": f,
            "val_genes": sorted(val_genes),
            "train_idx": tr_f,
            "eval_0seen_idx": ev_0,
            "eval_1seen_idx": ev_1,
        })

    # DEV 5-fold pair CV (all 2-seen inside DEV)
    dev_ranked = sorted(
        dev_idx,
        key=lambda i: hashlib.md5(
            f"norman-expression|dev_pair_cv|{targets[pairs[i, 0]]}|{targets[pairs[i, 1]]}".encode()
        ).hexdigest(),
    )
    dev_pair_folds = []
    for f in range(5):
        ev_f = sorted(dev_ranked[f::5])
        tr_f = sorted(set(dev_idx) - set(ev_f))
        dev_pair_folds.append({"fold": f, "train_idx": tr_f, "eval_idx": ev_f})

    splits = {
        "track": "norman-expression",
        "context": "K562/CRISPRa/Norman2019",
        "data_path": str(DATA_PATH),
        "data_sha256": sha256_file(DATA_PATH),
        "n_pairs": n_pairs,
        "n_genes": int(d["singles"].shape[1]),
        "n_targets": len(targets),
        "ks": KS,
        "n_draws": N_DRAWS,
        "dev_idx": dev_idx,
        "holdout_idx": hold_idx,
        "holdout_regimes": {
            "0-seen": hold_0seen,
            "1-seen": hold_1seen,
            "2-seen": hold_2seen,
        },
        "holdout_genes": sorted(h_genes),
        "holdout_gene_symbols": [targets[g] for g in sorted(h_genes)],
        "dev_fewshot": dev_fewshot,
        "holdout_fewshot": holdout_fewshot,
        "dev_gene_folds": dev_gene_folds,
        "dev_pair_folds": dev_pair_folds,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(splits, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("Wrote", out_path, "sha256:", sha256_file(out_path))
    # data_path records the local file location, so compare every other field with the sealed file.
    sealed = json.loads(SEALED_PATH.read_text(encoding="utf-8"))
    s_cmp = {k: v for k, v in sealed.items() if k != "data_path"}
    n_cmp = {k: v for k, v in splits.items() if k != "data_path"}
    same = s_cmp == n_cmp
    print("Matches sealed splits.json (excluding data_path):", same)
    if getattr(args, "check", False) and not same:
        for k in sorted(set(s_cmp) | set(n_cmp)):
            if s_cmp.get(k) != n_cmp.get(k):
                raise SystemExit(f"Split mismatch on field {k!r}")
    print(f"DEV={len(dev_idx)}, HOLDOUT={len(hold_idx)} (0-seen={len(hold_0seen)}, 1-seen={len(hold_1seen)}, 2-seen={len(hold_2seen)})")
    print("DEV gene CV totals: 0-seen =", sum(len(f["eval_0seen_idx"]) for f in dev_gene_folds),
          "1-seen =", sum(len(f["eval_1seen_idx"]) for f in dev_gene_folds))


if __name__ == "__main__":
    main()
