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

Uncalibrated MID anchors both growth views at 100. ADD anchors Norman and EmeraldBay at 100. EmeraldBay's ZERO scores 208.31 because ADD combines noisy single-drug effects. The [v2.1 qualification amendment](tracks/V2_1_ERRATA.md#emeraldbay-qualification) applies the EmeraldBay floor to the standalone listing and combined rank, including previously grandfathered baselines. The combined value describes performance on the published anchor scales, so use the track breakdown and compare EmeraldBay with ZERO and the other named baselines before making effect-size claims across tracks.

## Listing floors for future external entrants

These governance floors apply to new comparative listings after source, licence, symmetry and footprint checks. They are prospective policy choices. Frozen ranking and Opal v2 promotion gates remain as recorded. Use the ledger and [version policy](VERSIONING.md) to establish whether a new evaluation can qualify as a blind confirmation.

| Track | Listing floor |
| --- | --- |
| `growth` | Retired. Accept code for reproducibility or a future cohort. A new legacy holdout listing requires a replacement protocol. |
| `growth-blind` | Full registered budget and screen coverage, adapted headline score at least 100, and pooled k=0 MSE/MID at most 1. |
| `norman-expression` | Full budget and regime coverage, Norman score at least 100, and both all-gene and top-20 DE aggregate component scores at least 100. |
| `emeraldbay-chem` | Report all four Track A budgets and B/C/D. Strictly beat the exact sealed ZERO headline score (208.31 displayed) and have positive Track A k=0 Pearson delta correlation. New external listings also require the registered Track A k=0 ratio at most 0.900 and upper 95% bound below 1. |

Publish valid below-floor outcomes in the evaluation ledger with the relevant diagnostics. The report describes how to interpret meaningful differences separately from listing eligibility.

## Audit and licensing

New work uses the [submission contract](SUBMISSIONS.md) and records parameter count, raw and gzip bytes, fit and inference CPU seconds, peak RSS, and pair-order discrepancy. The new symmetry tolerance is `1e-10`. The frozen Opal v2 growth-blind receipt records a maximum difference of about 0.0236. Its original score and ranking stay in the frozen series. Legacy measurements use different units and scopes. The report leaves unavailable standardized measurements blank.

The restricted IDs are `ABBVIE25`, `KLINGBEIL24`, `SCHEMATIC25`, `DU17`, `HAN17`, `PARPI25`, `RAS+` and `ChemoGenix`. Exclude these data from active splits, submitted assets, and all training and selection. The historical legacy growth protocol has box-only restricted evaluations and aggregate errors that remain in its immutable record. Check licences and dataset identity from upstream evidence even when a submitted artifact has a matching hash. The static audit verifies public IDs, supported shipped data files and declarations. Any declared external asset stays pending manual provenance and licence review after mechanical validation passes.

Run `python -m tools.audit_benchmark` to verify current split overlap checks, available hashes and frozen receipt footprints. Norman's frozen receipts bind the split and data but omit a preregistration digest. The handoff manifest binds those receipts alongside the preregistration lock. EmeraldBay's first two confirmation hashes are preserved in its handoff ledger and their overwritten bytes are unavailable. Its final confirmation and baseline hashes are verifiable. The EmeraldBay preregistration also records the hash of its local derived data. The audit validates that receipt binding without the underlying raw dataset. The [data cards](tracks/DATA_CARDS.md) identify available inputs and unresolved provenance.

The original root growth code and `src/` use Apache-2.0 under the [root licence](LICENSE). New governance files and standalone track code use GPL-3.0-only. Prior bundles and each dataset retain their recorded terms, including distinct data-derived artifact licences. File-level SPDX and source notices identify the scope of a file's terms.

## Numerical reproduction

Every scorer pins `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, `MKL_NUM_THREADS`, `BLIS_NUM_THREADS`, `VECLIB_MAXIMUM_THREADS` and `NUMEXPR_NUM_THREADS` to 1 before NumPy, SciPy or pandas load. The pin applies to the growth, growth-blind, Norman and EmeraldBay entry points and to every worker process they launch. New receipts add a `numerical_environment` record, defined in the [receipt schema](schemas/receipt.schema.json). It records the requested thread variables and the effective thread counts observed after scoring, Python and dependency versions and builds, the BLAS/LAPACK backend, CPU dispatch and the platform. The record is optional in schema `1.0.0` and required from schema `1.1.0`. Receipts frozen before v2.1 have no record and keep their exact bytes.

- **Reference environment: exact hashes required.** A replay in a receipt's reference environment must reproduce every recorded prediction hash and score metric exactly. The reference environment is the one in the receipt's numerical-environment record: the same platform, Python build, dependency versions and builds, BLAS/LAPACK backend, CPU dispatch and thread counts.
- **Cross-platform reproduction tolerance: 1e-5 absolute on the headline score. This tolerance is not yet validated across platforms.** A replay in a different numerical environment reproduces a receipt when its headline track score is within 1e-5 of the recorded headline score. Its prediction hashes and other metrics may differ. The tolerance is provisional and may be revised after cross-platform replays have been measured. It never replaces exact hash matching in the reference environment, and it changes no published score.

Frozen receipts that predate the record have no recorded reference environment, so their replays can be compared only under the cross-platform tolerance. The v2.1 EmeraldBay replays of `DEEPCE_MULTIDCP_STYLE` and `OPAL_V1_EMERALDBAY` exceed it on both splits. The other v2.1 replay headline differences are within it. The [drift findings](tracks/V2_1_ERRATA.md#numerical-drift-findings) explain the known mechanisms and the fixes pending a future re-scored release.

## Review amendments

- **Combined score status (v2.0.0):** The combined geometric-mean score was registered on 31 Dec 2026 at 13:13 IST after all three standalone track scores were produced. It is a retrospective suite-level index with descriptive point ranks across heterogeneous track protocols; standalone tracks remain primary.
- **Growth zero-shot floor formula:** `growth-blind` evaluates the zero-shot safety check using the geometric mean of screen-level `MSE / MID` ratios (`zeroshot_k0_ratio <= 1.000`). Pooled MSE across screens can diverge materially on unbalanced screens (for example, `MAX_ABS` and `MIN` have pooled ratios below 1.0 despite geometric ratios of 1.3717 and 1.5802).
- **MAX_ABS tie-breaking.** Use the single with larger absolute magnitude. Average exact ties elementwise, so opposite-signed equal magnitudes produce zero and same-signed ties retain the shared value.
- **EmeraldBay resource scope.** Separate construction, fit, adaptation and inference process CPU totals across A–D, count peak serialized fitted and adapted state, and enforce the total process CPU and peak RSS caps. The [errata](tracks/V2_1_ERRATA.md) links the original and replay measurements.
- **EmeraldBay holdout retirement:** Including the 12 historical pre-seeding-fix baseline evaluations documented in `tracks/emeraldbay-chem/records/RESEARCH_RECORD.md`, the 27 original EmeraldBay sealed evaluations exceeded the 20-evaluation retirement threshold (`retired-threshold-reached`). The 13 v2.1 sealed replays are monitoring attempts.
- **Reproducibility scope:** Leaderboard reconstruction, checksum verification, split verification, and governance audits are self-contained in this repository. End-to-end model training and scoring of external winners require their external model repositories and derived expression datasets.

## Code licence map

- Apache-2.0: the root growth benchmark, `src/`, and the legacy submission template, under the root [LICENSE](LICENSE).
- GPL-3.0-only: `BENCHMARK_SPEC.md`, `SUBMISSIONS.md`, `VERSIONING.md`, `schemas/`, `submissions/validate_submission.py`, `submissions/_smoke_adapter.py`, `submissions/examples/`, `tools/audit_benchmark.py`, `tools/check_checksums.py`, `tests/test_benchmark_governance.py`, `tests/test_combined_leaderboard.py`, `tests/test_numerical_environment.py`, `tests/test_scorer_integrity.py`, `tests/test_standalone_tracks.py`, and the standalone track code under `tracks/`.
- The repository ships the Apache-2.0 text only. The GPL-3.0 text is available at https://www.gnu.org/licenses/gpl-3.0.txt; file-level SPDX identifiers record the GPL-3.0-only scope.
- `tracks/norman-expression/DATA_LICENSES.md` says reproduction scripts and fitted weights are shipped. In this repository they are not: the Norman preprocessing scripts, the Opal v1 checkpoint and the Opal v2 weights are external release assets. The EmeraldBay v1 entry is a blind refit, not the original v1 checkpoint.
