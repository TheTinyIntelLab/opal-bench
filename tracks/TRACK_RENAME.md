<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Growth track rename, 31 December 2026

On 31 December 2026 the two growth tracks were renamed. This is a naming change only. No score,
sealed receipt, split, preregistration or ranking changed, and no evaluation was rerun.

| Published through v2.1.0 | Name from this change | What it is |
| --- | --- | --- |
| `growth-blind` | `growth` | Architecture-exposed, gene-disjoint sealed refit holdout on four held-out open-licence screens. Status `monitoring`. [Leaderboard](growth/leaderboard.md) |
| `growth` | `growth-legacy` | Retired registered, supplemental, corrected and post-hoc growth rounds on the locked test and SHEN26. Status `retired-spent`. [Leaderboard](../leaderboard/LEADERBOARD.md#leaderboard-views) |

The directory `tracks/growth-blind/` moved to `tracks/growth/` with its file bytes unchanged. The
`growth-legacy` board stays at `leaderboard/LEADERBOARD.md`; that path did not change.

## Names kept inside frozen artifacts

Some artifacts are hash-locked: their SHA-256 digests are recorded in a preregistration lock, in a
sealed receipt or in a holdout ledger, and rewriting a name inside them would invalidate those
digests. Their bytes are unchanged, so they still carry the pre-rename names.

| Frozen artifact | Pre-rename name it still carries | Where its digest is recorded |
| --- | --- | --- |
| `tracks/growth/PREREGISTRATION.md` | `growth-blind`, `growth_blind_score` | `PREREGISTRATION.sha256.json`, every sealed receipt |
| `tracks/growth/splits.json` | `"track": "growth-blind"`, salt `opal-growth-blind-v1`, the selection and draw-seed rule strings | `PREREGISTRATION.sha256.json`, every sealed receipt |
| `tracks/growth/DATA_LICENSES.md` | `growth-blind` | `PREREGISTRATION.sha256.json` |
| `tracks/growth/receipts/*_sealed.json` (10 files) | `"track": "growth-blind"`, `growth_blind_score` | `tracks/growth/SPENT_HOLDOUT_LEDGER.json`, `tracks/v2_1_replays.json` |
| `tracks/COMBINED_SCORE_SPEC.md` | `tracks/growth-blind/leaderboard.json`, `growth_blind_score`, "legacy growth" | `COMBINED_SCORE_SPEC.sha256.json` |
| `tracks/norman-expression/PREREGISTRATION.md` | "never averaged with `growth`", meaning today's `growth-legacy` | `PREREGISTRATION.sha256.json` |
| `tracks/emeraldbay-chem/PREREGISTRATION_BENCH.json` | "never averaged with growth", meaning today's `growth-legacy` | `PREREGISTRATION_BENCH.sha256` |
| `PREREG_EXTERNAL.md`, `leaderboard/external-results.json`, `leaderboard/external-receipts.zip`, `leaderboard/supplemental-results.json` | "growth", meaning today's `growth-legacy` | `PREREG_EXTERNAL.sha256.json`, `tracks/build_spent_ledger.py` |

Two derived names stay with their frozen sources on purpose:

- `growth_blind_score` remains the headline field of the `growth` track. It is defined by the frozen
  preregistration and written in every frozen sealed receipt, so the per-track ledger, the generated
  boards and the `score_metric` column keep that field name. The score itself is unchanged.
- `Opal-v2-growth-blind-17builtin` remains the model id written into the Opal v2 weights artifact,
  because the receipt footprint records that artifact's raw and gzip byte counts.

The scorer and split builder therefore keep writing `"track": "growth-blind"` into new receipts and
into a rebuilt `splits.json`, so that both reproduce the frozen bytes exactly.

## Old links and references

`v2.0.0` and `v2.1.0` are published with the old names. Links that point into a published tag or
commit keep the names that tag actually uses, so they stay resolvable:

- [v2.0.0 combined board](https://github.com/TheTinyIntelLab/opal-bench/blob/v2.0.0/tracks/combined_leaderboard.md)
  and the `v2.1.0` tree both show the track as `growth-blind`, under `tracks/growth-blind/`.
- The historical post-hoc growth row cites
  [89583b1](https://github.com/TheTinyIntelLab/opal-bench/blob/89583b1149e4258bdab9894bb2144e1d645e98e6/leaderboard/LEADERBOARD.md#post-hoc-frontier-round)
  and the `archive/growth-receipts` branch. Those refs and that branch name are unchanged.

Anything reading the repository at its current head uses `growth` and `growth-legacy`. A receipt or
submission manifest that declares `growth-blind` is still accepted for the frozen series; the receipt
schema keeps that enum value for exactly that reason. New submissions use `growth` or `growth-legacy`.

[Track index](README.md) · [Benchmark spec](../BENCHMARK_SPEC.md) · [Spent-holdout ledger](SPENT_HOLDOUT_LEDGER.md) · [Release policy](../VERSIONING.md)
