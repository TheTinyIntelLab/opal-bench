<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Opal-Bench specification

Opal-Bench measures pair-perturbation predictions with limited labeled combinations. Preserve the endpoint and evaluation unit when comparing methods. The [benchmark report](tracks/BENCHMARK_REPORT.md) shows the receipt-backed differences between cohorts, budgets and resource measurements.

| Track | Endpoint and holdout | Headline score |
| --- | --- | --- |
| [`growth`](leaderboard/LEADERBOARD.md#leaderboard-views) | Historical CRISPR growth endpoint on the registered locked test and retrospective SHEN26. | Reciprocal geometric MSE ratio to uncalibrated MID across the locked test and SHEN26 and adapted budgets 5, 10, 20, 50, on the 100-point scale. |
| [`growth-blind`](tracks/growth-blind/PREREGISTRATION.md) | Four held-out screens, with no lab, gene or pair overlap after the training purge. | 100 divided by the geometric MSE ratio to uncalibrated MID, with equal screen weights and budgets 5, 10, 20, 50. Zero-shot is a separate safety check. |
| [`norman-expression`](tracks/norman-expression/PREREGISTRATION.md) | K562 CRISPRa expression effects, 86 DEV and 40 sealed pairs, separated into 0-seen, 1-seen and 2-seen target regimes. | Geometric mean of the all-gene and top-20 DE scores against ADD, using budgets 0, 5, 10, 20 and 50. Full LOCO uses all pairs across its folds and is a comparability diagnostic. |
| [`emeraldbay-chem`](tracks/emeraldbay-chem/TRACK_SPEC.md) | Drug-pair expression effects on a 1,024-gene panel, with 12 sealed cell lines. | 100 divided by the geometric Track A MSE ratio to ADD across 0, 2, 5 and 10. B, C and D separately describe unseen combinations, drugs and doses at zero-shot. |

## Combined score and anchor limits

The [hash-locked combined specification](tracks/COMBINED_SCORE_SPEC.md) takes the geometric mean of the three current tracks' sealed scores for entrants eligible on all three. Growth-blind supplies the growth component. Missing track values are unranked and historical post-hoc comparisons are shown separately. Always show the three component scores. The frozen Norman and EmeraldBay preregistrations describe standalone scoring and predate the combined comparison.

Uncalibrated MID anchors both growth views at 100. ADD anchors Norman and EmeraldBay at 100. EmeraldBay's ZERO scores 208.31 because ADD combines noisy single-drug effects. The combined value describes performance on the published anchor scales, so use the track breakdown and compare EmeraldBay with ZERO and the other named baselines before making effect-size claims across tracks.

## Listing floors for future external entrants

These governance floors apply to new comparative listings after source, licence, symmetry and footprint checks. They are prospective policy choices. Frozen ranking and Opal v2 promotion gates remain as recorded. Use the ledger and [version policy](VERSIONING.md) to establish whether a new evaluation can qualify as a blind confirmation.

| Track | Listing floor |
| --- | --- |
| `growth` | Retired. Accept code for reproducibility or a future cohort. A new legacy holdout listing requires a replacement protocol. |
| `growth-blind` | Full registered budget and screen coverage, adapted headline score at least 100, and pooled k=0 MSE/MID at most 1. |
| `norman-expression` | Full budget and regime coverage, Norman score at least 100, and both all-gene and top-20 DE aggregate component scores at least 100. |
| `emeraldbay-chem` | Report all four Track A budgets and B/C/D. Match or beat ZERO's headline score (208.31 displayed; use the exact frozen ZERO score for comparison) and meet the registered Track A k=0 floor of ratio at most 0.900 and upper 95% bound below 1. |

Publish valid below-floor outcomes in the evaluation ledger with the relevant diagnostics. The report describes how to interpret meaningful differences separately from listing eligibility.

## Audit and licensing

New work uses the [submission contract](SUBMISSIONS.md) and records parameter count, raw and gzip bytes, fit and inference CPU seconds, peak RSS, and pair-order discrepancy. The new symmetry tolerance is `1e-10`. The frozen Opal v2 growth-blind receipt records a maximum difference of about 0.0236. Its original score and ranking stay in the frozen series. Legacy measurements use different units and scopes. The report leaves unavailable standardized measurements blank.

The restricted IDs are `ABBVIE25`, `KLINGBEIL24`, `SCHEMATIC25`, `DU17`, `HAN17`, `PARPI25`, `RAS+` and `ChemoGenix`. Exclude these data from active splits, submitted assets, and all training and selection. The historical legacy growth protocol has box-only restricted evaluations and aggregate errors that remain in its immutable record. Check licences and dataset identity from upstream evidence even when a submitted artifact has a matching hash. The static audit verifies public IDs, supported shipped data files and declarations. It cannot infer undeclared training or hidden lineage in arbitrary artifacts.

Run `python -m tools.audit_benchmark` to verify current split overlap checks, available hashes and frozen receipt footprints. Norman's frozen receipts bind the split and data but omit a preregistration digest. The handoff manifest binds those receipts alongside the preregistration lock. EmeraldBay's first two confirmation hashes are preserved in its handoff ledger and their overwritten bytes are unavailable. Its final confirmation and baseline hashes are verifiable. The EmeraldBay preregistration also records the hash of its local derived data. The audit validates that receipt binding without the underlying raw dataset. The [data cards](tracks/DATA_CARDS.md) identify available inputs and unresolved provenance.

The original root growth code and `src/` use Apache-2.0 under the [root licence](LICENSE). New governance files and standalone track code use GPL-3.0-only. Prior bundles and each dataset retain their recorded terms, including distinct data-derived artifact licences. File-level SPDX and source notices identify the scope of a file's terms.

## Review amendments and future release roadmap

- **Combined score status (v2.0.0):** The combined geometric-mean score was registered on 31 Dec 2026 at 13:13 IST after all three standalone track scores were produced. It is a retrospective suite-level index with descriptive point ranks across heterogeneous track protocols; standalone tracks remain primary.
- **Growth zero-shot floor formula:** `growth-blind` evaluates the zero-shot safety check using the geometric mean of screen-level `MSE / MID` ratios (`zeroshot_k0_ratio <= 1.000`). Pooled MSE across screens can diverge materially on unbalanced screens (for example, `MAX_ABS` and `MIN` have pooled ratios below 1.0 despite geometric ratios of 1.3717 and 1.5802).
- **EmeraldBay qualification floor and MAX_ABS tie-breaking (deferred):** Because `ZERO` scores 208.31 against the weak `ADD = 100` anchor, a future release should require prospective entrants to beat `ZERO` (`> 208.31`) with positive Pearson delta correlation, and should standardize `MAX_ABS` opposite-sign tie-breaking across all tracks without altering frozen receipts.
- **Deferred scoring changes:** The stricter EmeraldBay qualification floor, standardized `MAX_ABS` tie-breaking, full EmeraldBay resource remeasurement, and separate external-asset provenance qualification state are not in v2.0.0. They are deferred to a future release because they could change published scores, resource measurements, or eligibility. See [VERSIONING.md](VERSIONING.md#deferred-to-a-future-release).
- **EmeraldBay holdout retirement:** Including the 12 historical pre-seeding-fix baseline evaluations documented in `tracks/emeraldbay-chem/records/RESEARCH_RECORD.md`, EmeraldBay has 27 recorded sealed evaluations and has reached the 20-evaluation retirement threshold (`retired-threshold-reached`).
- **Reproducibility scope:** Leaderboard reconstruction, checksum verification, split verification, and governance audits are self-contained in this repository. End-to-end model training and scoring of external winners require their external model repositories and derived expression datasets.

## Code licence map

- Apache-2.0: the root growth benchmark, `src/`, and the legacy submission template, under the root [LICENSE](LICENSE).
- GPL-3.0-only: `BENCHMARK_SPEC.md`, `SUBMISSIONS.md`, `VERSIONING.md`, `schemas/`, `submissions/validate_submission.py`, `submissions/_smoke_adapter.py`, `submissions/examples/`, `tools/audit_benchmark.py`, `tools/check_checksums.py`, `tests/test_benchmark_governance.py`, `tests/test_combined_leaderboard.py`, `tests/test_scorer_integrity.py`, `tests/test_standalone_tracks.py`, and the standalone track code under `tracks/`.
- The repository ships the Apache-2.0 text only. The GPL-3.0 text is available at https://www.gnu.org/licenses/gpl-3.0.txt; file-level SPDX identifiers record the GPL-3.0-only scope.
- `tracks/norman-expression/DATA_LICENSES.md` says reproduction scripts and fitted weights are shipped. In this repository they are not: the Norman preprocessing scripts, the Opal v1 checkpoint and the Opal v2 weights are external release assets. The EmeraldBay v1 entry is a blind refit, not the original v1 checkpoint.
