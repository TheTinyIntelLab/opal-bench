# growth track

Published as `growth-blind` through v2.1.0. [Rename note](../TRACK_RENAME.md)

Architecture-exposed, gene-disjoint sealed refit holdout for the Opal-Bench double-CRISPR growth track. See the caveats below.

- **Pre-registration:** [`PREREGISTRATION.md`](PREREGISTRATION.md) · [`PREREGISTRATION.sha256.json`](PREREGISTRATION.sha256.json)
- **Sealed split & disjointness proof:** [`splits.json`](splits.json) (built by [`build_splits.py`](build_splits.py))
- **Leaderboard:** [`leaderboard.md`](leaderboard.md) · [`leaderboard.json`](leaderboard.json)
- **Spent holdout ledger:** [`SPENT_HOLDOUT_LEDGER.json`](SPENT_HOLDOUT_LEDGER.json)
- **Data licences:** [`DATA_LICENSES.md`](DATA_LICENSES.md)

Verify the frozen leaderboard against receipts:

    python tracks/growth/build_leaderboard.py --check

## Scientific caveats and errata

- **Architecture exposure:** While all weights are refitted from scratch on the 96,978 gene-purged training pairs with zero lab, gene, or pair-key overlap, the four held-out screens belonged to the historical `clean16` pool used during architecture design. Treat this track as an architecture-exposed, gene-disjoint refit evaluation.
- **Preregistration erratum (training-gene count):** The frozen `PREREGISTRATION.md` (preserved byte-identical for hash integrity) cites 6,462 training genes; the verified count in `splits.json` and independent rebuilds is **6,250** training genes.
- **Reproduction scope:** Leaderboard verification and split rebuilding from `data/redistributable/bench_pairs.csv.gz` are self-contained here; refitting external model entrants requires their external source repositories.
