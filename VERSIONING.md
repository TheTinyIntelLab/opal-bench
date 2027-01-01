<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Opal-Bench versioning and release policy

Opal-Bench versions denote the benchmark protocol and publication. An entrant's model version is separate. The current multi-track benchmark release is v2.2.0. The legacy growth-only benchmark remains available at v1.6.0. The `growth-blind` track was renamed `growth` and the retired `growth` track renamed `growth-legacy` on 31 December 2026, after v2.1.0; see the [rename note](tracks/TRACK_RENAME.md). An entrant's model version never tracks the benchmark version.

| Release | Changes allowed |
| --- | --- |
| MAJOR | A new comparability regime, including a change to an existing endpoint, anchor, split family, calibration schedule, scoring formula, combined eligibility or previously published ranking rules. A replacement blind cohort that supersedes a current track gets a new protocol revision and a new immutable result series. |
| MINOR | A parallel track, receipt-schema feature, or separately labeled cohort with its own protocol and outputs, or a published accession of a prequalified entrant under an existing protocol. Historical results stay available by their original tag and receipt hashes. |
| PATCH | Docs, audit coverage, reproducibility metadata and display-only corrections that leave released scores, ordered rows, and registered protocol bytes intact. Reports may add diagnostics identified as derived from the original receipts. |

Published splits, preregistrations, data hashes, released scores and receipt bytes are immutable. Publish corrections as new records with reason, date, prior hash and successor hash. Keep each prior record accessible. During release, verify the benchmark audit, receipt-backed generators and full checkout checksums. Archive immutable dependency and asset hashes alongside the tag. Third-party data stay subject to their source terms.

## Holdout lifecycle

1. **Active-blind.** Before first public results, the scorer holds outcomes and evaluation access. Freeze a protocol and candidate hashes before evaluating. Allow one sealed evaluation per entrant family per cohort. Count architectures and revisions that share selection history as one family.
2. **Monitoring.** Move at the first public score, or earlier when outcomes can be reconstructed from a public source and the split IDs. A fresh run can support a labeled replication or monitoring result. Use reviewed isolation, publish every attempt, and retain the frozen board. A new blind qualification requires a separate active-blind cohort.
3. **Retired-spent.** Retire immediately upon a confirmed label exposure to an entrant during development, any holdout-driven tuning, or a second distinct candidate revision evaluated from the same family. Also retire after 20 completed entrant evaluations on a cohort, including baselines, or 12 months after the first monitoring result, whichever comes first. Count audited reruns for the total and record their relationship to the original run. Historical replay is still available under the original protocol.

| Track | Current status | Reason |
| --- | --- | --- |
| `growth-legacy` | retired-spent | Published historical registered, supplemental, corrected and post-hoc evaluation rounds have reused its holdouts. |
| `growth` | monitoring | Four open-licence screens and outcomes are public. The stage preserves the original one-pass receipts and records prior architecture exposure. |
| `norman-expression` | monitoring | The GEO outcome source and the locked split are public. Its one-context transfer breakdown remains useful for replication. |
| `emeraldbay-chem` | retired-threshold-reached | The 27 original sealed evaluations, including 12 baseline evaluations overwritten after the seeding correction, exceeded the 20-evaluation threshold. v2.1 adds 13 sealed monitoring replays. |

The [public ledger](tracks/SPENT_HOLDOUT_LEDGER.md) records known attempts, missing original receipt bytes and available hash links. Historical tables stay at their released tag or recorded Git object. Reproduce public tables from the archived receipts. Replaying model inference also requires the exact dependency set and any separately supplied data and weights. Keep box-only historical inputs local.

## v2.1 protocol amendments

The [v2.1 errata](tracks/V2_1_ERRATA.md) records the EmeraldBay listing floor, shared MAX_ABS tie rule, EmeraldBay resource measurement changes, separate external-asset provenance status, numerical-thread pinning, additive receipt environment records, the EmeraldBay replay-drift findings, and the EmeraldBay footprint undercount corrected for CPA_BIOLORD_CPU and GEARS_LITE_CPU. Two score-moving EmeraldBay corrections remain pending a future release with a full re-score. The published version and all frozen scores and receipts remain accessible at [v2.0.0](https://github.com/TheTinyIntelLab/opal-bench/tree/v2.0.0). Replays are recorded in the public ledger under their own phases.

## v2.2 accessions

v2.2.0 publishes the sealed accessions that complete the combined board. Every entrant holding a sealed receipt on all three of `growth`, `norman-expression` and `emeraldbay-chem` now appears there, and those below the v2.1 floor are listed as unranked comparisons with their reason. Each accession ran under the protocol its track had already registered, so no split, preregistration, anchor, scoring formula or eligibility rule moved, and no score published before this release changed. This is also the first release carrying the `growth` and `growth-legacy` names.

The normalized footprint gained a `measurement_scope` field, so each EmeraldBay row states whether its resources cover the frozen v2.0.0 Track A scope or the full A-D process-CPU harness. The field is additive and frozen receipts keep their bytes.

The EmeraldBay footprint undercount for `CPA_BIOLORD_CPU` and `GEARS_LITE_CPU` is fixed for future runs and recorded in [`tracks/emeraldbay_footprint_corrections.json`](tracks/emeraldbay_footprint_corrections.json), which carries the prior receipt hashes, the replayed footprints and the evidence that scores and prediction hashes are unchanged. The sealed receipts keep their published bytes and the boards state the undercount where the affected numbers are read. The two score-moving EmeraldBay corrections named in the v2.1 errata remain deferred: v2.2.0 carries no re-score.

## Proposed future protocol work

Reserve new cohorts selected after entrant freeze. Use source-aware, stable IDs with sealed outcome manifests and a scorer-owned label boundary. Require append-only receipts with split, preregistration, sanitized scorer, dependency and prediction hashes plus separately measured CPU and RSS. Record all baseline confirmations across reruns. Store paired residuals or sufficient statistics for clustered comparisons, including joint multi-budget draws. Preregister shared reference methods and aggregation sensitivity before considering a new combined-score anchor. Revisit the EmeraldBay ADD denominator against stronger references and set a uniform pair-order gate. Existing scores and protocol records remain historical evidence.
