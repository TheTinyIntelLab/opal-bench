<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Opal-Bench versioning and release policy

Opal-Bench versions denote the benchmark protocol and publication. An entrant's model version is separate. The current multi-track benchmark release is v2.0.0. The legacy growth-only benchmark remains available at v1.6.0. Opal v2 is a separate model, also numbered 2.0.0.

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
| `growth` | retired-spent | Published historical registered, supplemental, corrected and post-hoc evaluation rounds have reused its holdouts. |
| `growth-blind` | monitoring | Four open-licence screens and outcomes are public. The stage preserves the original one-pass receipts and records prior architecture exposure. |
| `norman-expression` | monitoring | The GEO outcome source and the locked split are public. Its one-context transfer breakdown remains useful for replication. |
| `emeraldbay-chem` | retired-threshold-reached | 27 recorded sealed evaluations, including the 12 historical baseline evaluations overwritten after the seeding correction, exceed the 20-evaluation threshold. Frozen results remain available for historical replay. |

The [public ledger](tracks/SPENT_HOLDOUT_LEDGER.md) records known attempts, missing original receipt bytes and available hash links. Historical tables stay at their released tag or recorded Git object. Reproduce public tables from the archived receipts. Replaying model inference also requires the exact dependency set and any separately supplied data and weights. Keep box-only historical inputs local.

## Deferred to a future release

None of the following changes is included in Opal-Bench v2.0.0. They remain deferred to a future release because applying them could change published scores, resource measurements, or eligibility. Published results and frozen receipts remain unchanged.

- **EmeraldBay qualification floor:** `ZERO` scores 208.31 against the weak `ADD = 100` anchor, so a model with no predictive signal can pass the numerical floor. Future entrants should have to beat `ZERO` (`> 208.31`) with positive Pearson delta correlation. Changing the anchor or the floor now would alter the published EmeraldBay scoring basis.
- **EmeraldBay resource measurements:** Inference timing covers only Track A zero-shot predictions, the overall CPU cap uses elapsed wall time, and the footprint is measured on the first fitted model before adaptation. A future release should record separate CPU times for construction, fitting, adaptation, and inference, include adaptation-specific state in the footprint, and enforce CPU caps using process CPU accounting. The limited scope of existing measurements is documented; recomputing them would require new evaluation runs and could change published resource comparisons.
- **External-asset provenance:** Automated validation is mechanical. Unsupported external asset formats and unrecognized licence terms still require manual provenance and licence review. A future release should represent unresolved provenance as a separate qualification state and prevent a static validation pass from being treated as licence approval. Applying a new qualification rule could change the eligibility of published entries.
- **MAX_ABS tie-breaking:** Growth and Norman choose the first input when opposite-signed values have equal magnitude, while EmeraldBay breaks these ties symmetrically. A single symmetric rule is deferred because applying it now could change published `MAX_ABS` scores.

## Proposed future protocol work

Reserve new cohorts selected after entrant freeze. Use source-aware, stable IDs with sealed outcome manifests and a scorer-owned label boundary. Require append-only receipts with split, preregistration, sanitized scorer, dependency and prediction hashes plus separately measured CPU and RSS. Record all baseline confirmations across reruns. Store paired residuals or sufficient statistics for clustered comparisons, including joint multi-budget draws. Preregister shared reference methods and aggregation sensitivity before considering a new combined-score anchor. Revisit the EmeraldBay ADD denominator against stronger references and set a uniform pair-order gate. Existing scores and protocol records remain historical evidence.
