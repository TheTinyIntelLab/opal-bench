# growth-blind track

Fresh, blind, 3-way disjoint sealed holdout for the Opal-Bench double-CRISPR growth track.

- **Pre-registration:** [`PREREGISTRATION.md`](PREREGISTRATION.md) · [`PREREGISTRATION.sha256.json`](PREREGISTRATION.sha256.json)
- **Sealed split & disjointness proof:** [`splits.json`](splits.json) (built by [`build_splits.py`](build_splits.py))
- **Leaderboard:** [`leaderboard.md`](leaderboard.md) · [`leaderboard.json`](leaderboard.json)
- **Spent holdout ledger:** [`SPENT_HOLDOUT_LEDGER.json`](SPENT_HOLDOUT_LEDGER.json)
- **Data licences:** [`DATA_LICENSES.md`](DATA_LICENSES.md)

Verify the frozen leaderboard against receipts:

    python tracks/growth-blind/build_leaderboard.py --check
