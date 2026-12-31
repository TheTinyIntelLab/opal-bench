# Copyright (c) 2026 The Tiny Intelligence Lab
# SPDX-License-Identifier: GPL-3.0-only
"""Build the deterministic, 3-way disjoint sealed holdout for tracks/growth.

The track was named ``growth-blind`` through v2.1.0. ``splits.json`` is hashed in the
preregistration lock and in every sealed receipt, so the salt, the rule strings and the
recorded ``track`` value keep their original bytes. See ``tracks/TRACK_RENAME.md``.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import pandas as pd

TRACK_DIR = Path(__file__).resolve().parent
ROOT = TRACK_DIR.parents[1]
PAIRS_PATH = ROOT / "data" / "redistributable" / "bench_pairs.csv.gz"
SPLITS_PATH = TRACK_DIR / "splits.json"

# Frozen seeding salt: changing it would change the split and every draw. Never rename.
SPLIT_SALT = "opal-growth-blind-v1"
SPENT_OR_RESTRICTED = frozenset({
    "BURGOLD25", "HAN17", "KLINGBEIL24", "SCHEMATIC25", "SHEN26",
    "ABBVIE25", "DU17", "PARPI25", "RAS+", "ChemoGenix",
})
CRISPRI_POOL = ("HORLBECK18", "SPIDR25")
CAS12_POOL = ("CHYMERA20", "DEDE20", "IN4MER24")
MIN_CAS9_PAIRS = 1000
BUDGETS = (5, 10, 20, 50)
DRAWS = 20


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sha256_hex(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def draw_seed(lab: str, k: int, r: int) -> int:
    digest = hashlib.sha256(f"{SPLIT_SALT}|{lab}|{k}|{r}".encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "little")


def build_splits() -> dict:
    P = pd.read_csv(PAIRS_PATH)
    clean = P[~P["lab"].isin(SPENT_OR_RESTRICTED)].copy()
    all_labs = sorted(clean["lab"].unique().tolist())

    crispri = sorted(CRISPRI_POOL, key=lambda x: sha256_hex(f"{SPLIT_SALT}:{x}"))
    cas12 = sorted(CAS12_POOL, key=lambda x: sha256_hex(f"{SPLIT_SALT}:{x}"))
    cas9_elig = [
        lab for lab in all_labs
        if lab not in CRISPRI_POOL and lab not in CAS12_POOL
        and int((clean["lab"] == lab).sum()) >= MIN_CAS9_PAIRS
    ]
    cas9 = sorted(cas9_elig, key=lambda x: sha256_hex(f"{SPLIT_SALT}:{x}"))

    held_labs = [crispri[0], cas12[0], cas9[0], cas9[1]]
    train_labs = [lab for lab in all_labs if lab not in held_labs]

    H = clean[clean["lab"].isin(held_labs)].copy()
    TR_raw = clean[clean["lab"].isin(train_labs)].copy()

    held_genes = sorted(set(H["a"]).union(set(H["b"])))
    held_genes_set = set(held_genes)
    held_keys_set = set(H["key"])

    TR = TR_raw[(~TR_raw["a"].isin(held_genes_set)) & (~TR_raw["b"].isin(held_genes_set))].copy()
    train_genes = sorted(set(TR["a"]).union(set(TR["b"])))
    train_genes_set = set(train_genes)
    train_keys_set = set(TR["key"])

    # Hard programmatic disjointness assertions
    assert set(train_labs).isdisjoint(set(held_labs)), "Lab overlap detected"
    assert train_genes_set.isdisjoint(held_genes_set), "Gene overlap detected"
    assert train_keys_set.isdisjoint(held_keys_set), "Pair key overlap detected"
    assert (set(train_labs) | set(held_labs)).isdisjoint(SPENT_OR_RESTRICTED), "Spent/restricted lab detected"

    return {
        # Frozen split bytes keep the pre-rename identifier.
        "track": "growth-blind",
        "split_salt": SPLIT_SALT,
        "data_file": "data/redistributable/bench_pairs.csv.gz",
        "data_sha256": sha256_file(PAIRS_PATH),
        "excluded_spent_or_restricted": sorted(SPENT_OR_RESTRICTED),
        "selection_rule": (
            "Stratified deterministic SHA-256 selection from clean16 open-licence screens: "
            "1 CRISPRi (HORLBECK18/SPIDR25), 1 Cas12a-or-hybrid (CHYMERA20/DEDE20/IN4MER24), "
            "and 2 Cas9 screens with >=1000 pairs, sorted by sha256('opal-growth-blind-v1:' + lab). "
            "All training pairs sharing any gene with any held-out screen are purged."
        ),
        "draw_seed_rule": "int.from_bytes(sha256(f'opal-growth-blind-v1|{lab}|{k}|{r}').digest()[:8], 'little')",
        "budgets_headline": list(BUDGETS),
        "budget_zeroshot": 0,
        "draws_per_budget": DRAWS,
        "held_labs": held_labs,
        "train_labs": train_labs,
        "held_pair_counts": {lab: int((H["lab"] == lab).sum()) for lab in held_labs},
        "train_pair_counts_purged": {lab: int((TR["lab"] == lab).sum()) for lab in train_labs},
        "totals": {
            "held_pairs": int(len(H)),
            "held_unique_keys": int(len(held_keys_set)),
            "held_unique_genes": int(len(held_genes_set)),
            "train_pairs_raw": int(len(TR_raw)),
            "train_pairs_purged": int(len(TR)),
            "train_pairs_removed_by_gene_purge": int(len(TR_raw) - len(TR)),
            "train_unique_keys": int(len(train_keys_set)),
            "train_unique_genes": int(len(train_genes_set)),
        },
        "disjointness_verified": {
            "lab_overlap": 0,
            "gene_overlap": 0,
            "pair_key_overlap": 0,
            "spent_or_restricted_overlap": 0,
        },
        "held_genes_sha256": sha256_hex("\n".join(held_genes)),
        "train_genes_sha256": sha256_hex("\n".join(train_genes)),
    }


def main() -> None:
    spec = build_splits()
    SPLITS_PATH.write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(spec["totals"], indent=2))
    print("held_labs:", spec["held_labs"])
    print("disjointness:", spec["disjointness_verified"])


if __name__ == "__main__":
    main()
