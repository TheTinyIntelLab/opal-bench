<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Submit an Opal-Bench adapter

Freeze the adapter, environment and assets before requesting evaluation. The [release policy](VERSIONING.md) governs access to blind cohorts and the [benchmark spec](BENCHMARK_SPEC.md) defines listing eligibility. The historical growth template remains at [submissions/template](submissions/template/).

## Build the submission

Use a code-only directory with a UTF-8 `submission.json` matching the [manifest schema](schemas/submission.schema.json). Set `schema_version` to `1.0.0` and give the entrant a name, Semantic Version, track, Python adapter path, callable entrypoint and SPDX code licence. Set `restricted_data_included` to `false`. List the lowercase SHA-256 of every file except `submission.json` under `files`. The allowed files are Python source, `README.md`, `LICENSE`, `requirements.txt` and the declared JSON receipt. Keep weights, raw data and caches outside the submission.

Declare each pretraining, fitting, selection and calibration source in `training_data`, including sources used to construct reused weights. Each declaration gives `name`, `source`, an SPDX `license`, `scope` (`whole-dataset` or `enumerated`), and the `labs`, `genes`, `pairs`, `cell_lines` and `pair_indices` it covers. Use empty arrays for inapplicable dimensions. Report coverage in benchmark naming conventions and give pairs as two-element arrays. Use locked Norman pair indices for sources containing the original double perturbations and Cellosaurus IDs for EmeraldBay cell lines. Declare aliases and the mapping to benchmark IDs in the README. Supply an empty training list only if the entrant uses no external training or selection data. Scorer-provided inputs and calibration labels belong to the evaluation protocol.

List every external asset with a local filename in `name`, upstream `source`, SPDX `license` and `sha256`. Keep an immutable revision in the source reference where one exists. The validator checks local files against those digests with `--assets`. Source review checks upstream lineage, licence compatibility, coverage, and any parts of the split that cannot be matched using public identifiers. A submitter's declaration is necessary to audit training overlap and cannot by itself establish complete provenance.

## Adapter contracts

| Track | Entrypoint and model interface | Prediction contract |
| --- | --- | --- |
| `growth` | Factory `make_method(train)` returns `predict(cal, ev)`. The scorer gives pandas frames from `opal_bench.fewshot.predictor_inputs`, with `y` present only in train and calibration frames. | One finite scalar per row, or a legacy `Prediction` with point, lower and upper vectors. Evaluate `k=0,5,10,20,50`. The retired holdout is available for historical replay under its original protocol. |
| `growth-blind` | Same scalar interface, with the registered gene-purged training frame and only the assigned labeled target-screen calibration rows. | One finite scalar per row, with distinct fits and calibration states for each run. Evaluate `k=0,5,10,20,50`. |
| `norman-expression` | Factory `make_model(context)` receives singles, control, control SD, cell counts, target IDs, genes and gene symbols. The model implements `fit(pairs, y)` and `predict(pairs)`. Return artifact counts from `footprint()` when available to the frozen harness. | Pair input is an integer array of shape `(N, 2)`. Return an `(N, G)` array of log2 expression effects including at `k=0`. Use the registered gene order and train only on the given pairs. |
| `emeraldbay-chem` | Factory `make_model(ds)` receives scorer-approved context, single-drug information and a nearest-dose accessor. The model implements `fit(train_records)`, `predict(records)` and `footprint()` returning `n_params`, `raw_bytes` and `gzip_bytes`. It may implement `adapt(support_records)`. | Records give context, drugs, doses and, when exactly matched, `y_a` and `y_b`. Return finite `(N, G)` effects for Tracks A–D. Track D includes unmatched doses. Only fit and support records carry pair outcomes in the submission contract. |

In every interface, swapping the two perturbations and their associated features must preserve the predictions to an absolute tolerance of `1e-10`. Keep row order, include a zero-shot path and avoid state that carries between folds, draws, screens or entrants. The frozen EmeraldBay replay harness exposes the full dataset object and outcome-bearing records. New external sealed evaluation requires a scorer-owned boundary that removes those labels and restricts the factory's view. The synthetic test checks the label-free contract on small fixtures.

## Receipts and local validation

Use the [receipt schema](schemas/receipt.schema.json) for new runs. The receipt binds the entrant, version, track and adapter hash to the registered split and preregistration SHA-256. Legacy growth receipts use `leaderboard/external-audit.json` as the frozen split audit and `PREREG_EXTERNAL.md` as preregistration. The footprint must include learned parameter count, raw artifact bytes, gzip bytes, fit CPU seconds, inference/score CPU seconds, peak process RSS in MiB (`peak_ram_mb`) and maximum absolute pair-order difference. Measure fit and inference separately. Use one CPU thread, at most 600 total CPU seconds and 8,192 MiB peak process RSS per new run. New receipts use schema `1.1.0` and include the `numerical_environment` record from `opal_bench.numerical_env.record()`, taken after scoring in the scoring process. Pin threads with `opal_bench.numerical_env.pin_threads()` before importing NumPy. Receipts at schema `1.0.0` remain valid. [Numerical reproduction](BENCHMARK_SPEC.md#numerical-reproduction) gives the exact-hash requirement in the reference environment and the provisional cross-platform tolerance. A benchmark-issued sealed receipt additionally needs a reviewed freeze and a scorer-owned evaluation record. A file marked `sealed` by an entrant provides no such attestation.

```sh
python -m submissions.validate_submission submissions/examples/norman_additive_example
python -m submissions.validate_submission path/to/submission --assets path/to/local-assets --static-only
```

The full check runs reviewed Python in a timed subprocess on synthetic inputs. Treat that subprocess as trusted execution. Keep unreviewed submissions in static mode, then smoke-test reviewed code in a disposable offline environment without credentials or holdout files. The [worked example](submissions/examples/norman_additive_example/README.md) has no external assets and its receipt records a synthetic run.

## Scorer isolation and provenance clearance

- Both `tracks/growth-blind/score_blind.py` and `tracks/emeraldbay-chem/harness.py` strip ground-truth outcomes (`y`) from evaluation inputs before calling entrant prediction functions, and EmeraldBay deep-copies the fitted model before each few-shot draw to prevent calibration state carryover.
- `submissions/validate_submission.py` reports `mechanical_status` separately from `external_asset_provenance`. A mechanical failure exits nonzero. A pass covers the schema, SPDX syntax, the restricted-lab denylist, the registered identifier universe, local asset digests and, unless `--static-only` is used, the synthetic smoke checks.
- External-asset provenance is `not_applicable` when no external assets are declared and `pending_review` when any are declared, including readable files that pass content checks. Opaque files are hash checked and remain pending. The benchmark audit reports the same states and accepts `--assets` for the local files.
- An external-asset entrant needs a separate maintainer decision before qualification. Record `cleared` or `rejected` in the review record against the exact submission manifest and its asset digests, with the evidence for source lineage, usage rights and split coverage. These are manual decisions. The validator and audit never award either state. Changes to the manifest or asset digests require a fresh decision.
