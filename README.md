<div align="center">
  <img src="images/logo.png" width="160" alt="Opal logo" />
  <h1>Opal-Bench</h1>
  <p>Standalone benchmarks for predicting growth and gene expression under paired perturbations.</p>
</div>

<div align="center">
  <a href="https://thetinyintelligencelab.vercel.app/"><img src="images/lab_badge.svg" alt="The Tiny Intelligence Lab" /></a>
  <a href="https://github.com/TheTinyIntelLab/opal-bench/releases/tag/v2.1.0"><img src="https://img.shields.io/badge/release-v2.1.0-blue" alt="Release v2.1.0" /></a>
  <a href="LICENSE"><img src="images/license_badge.svg" alt="Growth benchmark code license: Apache-2.0" /></a>
  <a href="DATA_LICENSES.md"><img src="images/data_badge.svg" alt="Data: per-source licenses" /></a>
</div>

<p align="center">
  <a href="tracks/README.md">Tracks and leaderboards</a> &middot;
  <a href="#how-it-works">Growth benchmark</a> &middot;
  <a href="#install">Quick start</a> &middot;
  <a href="#results">Results</a> &middot;
  <a href="#submit-a-method">Submit a method</a> &middot;
  <a href="#data-and-reproduction">Data</a> &middot;
  <a href="https://huggingface.co/datasets/TheTinyIntelLab/opal-bench">Hugging Face</a> &middot;
  <a href="#citation">Citation</a>
</p>

[Benchmark spec](BENCHMARK_SPEC.md) · [Submissions](SUBMISSIONS.md) · [Release policy](VERSIONING.md) · [Data cards](tracks/DATA_CARDS.md) · [Spent-holdout ledger](tracks/SPENT_HOLDOUT_LEDGER.md) · [Benchmark report](tracks/BENCHMARK_REPORT.md) · [External adapter model cards](src/external/MODEL_CARDS.md)

## Main Opal-Bench score

[Full combined leaderboard](tracks/combined_leaderboard.md) · [Combined score specification (retrospective)](tracks/COMBINED_SCORE_SPEC.md)

**Formula:** `Combined Score = (growth * norman-expression * emeraldbay-chem) ** (1 / 3)` (equally weighted geometric mean of the three sealed blind track indices; higher is better).

Retrospective suite-level index: registered at 13:13 IST on 31 Dec 2026 after all three standalone tracks were scored (standalone tracks were individually preregistered). Point ranks are descriptive across heterogeneous track protocols; the three per-track scores remain the primary result.

**Main Opal-Bench combined leaderboard (all 3-track entrants; descriptive point ranks)**

| Rank | Entrant | growth | norman-expression | emeraldbay-chem | Combined | Growth protocol | Qualification |
| ---: | --- | ---: | ---: | ---: | ---: | --- | --- |
| 1 | Singles-ridge | 127.593 | 112.943 | 251.036 | **153.511** | sealed blind | grandfathered_baseline |
| 2 | Opal v1 | 127.803 | 116.434 | 231.138 | **150.949** | sealed blind | grandfathered_baseline |
| 3 | LOEWE_EXPR | 139.567 | 104.875 | 232.985 | **150.520** | sealed blind | below_prospective_floor |
| 4 | CPA_STYLE | 135.078 | 63.274 | 361.877 | **145.699** | sealed blind | below_prospective_floor |
| 5 | PCA_LINEAR_RIDGE | 126.283 | 98.539 | 216.489 | **139.143** | sealed blind | below_prospective_floor |
| 6 | CPA_BIOLORD_CPU | 125.627 | 105.415 | 199.617 | **138.270** | sealed blind | below_emeraldbay_floor |
| 7 | COMBOSC_STYLE | 127.598 | 86.487 | 236.577 | **137.697** | sealed blind | below_prospective_floor |
| 8 | GEARS_LITE_CPU | 124.633 | 108.338 | 185.362 | **135.772** | sealed blind | below_emeraldbay_floor |
| 9 | SCLAMBDA_LATENT_CPU | 127.604 | 88.112 | 206.122 | **132.335** | sealed blind | below_emeraldbay_floor |
| 10 | FS_LIN5_LAM | 113.822 | 72.214 | 267.930 | **130.104** | sealed blind | below_prospective_floor |
| 11 | MID | 136.040 | 67.039 | 200.141 | **122.211** | sealed blind | below_emeraldbay_floor |
| 12 | MAX_ABS | 111.128 | 98.558 | 124.399 | **110.861** | sealed blind | below_emeraldbay_floor |
| 13 | ADD | 132.716 | 100.000 | 100.000 | **109.894** | sealed blind | below_emeraldbay_floor |
| 14 | BLISS_EXPR | 115.330 | 93.400 | 101.132 | **102.895** | sealed blind | below_emeraldbay_floor |
| 15 | MIN | 124.416 | 36.757 | 163.902 | **90.838** | sealed blind | below_emeraldbay_floor |
| 16 | TRAIN_MEAN | 13.586 | 29.199 | 230.172 | **45.030** | sealed blind | below_prospective_floor |
| 17 | ZERO | 7.288 | 21.613 | 208.307 | **32.014** | sealed blind | below_emeraldbay_floor |

Growth uses `tracks/growth`, an architecture-exposed, gene-disjoint refit evaluation (0 lab overlap, 0 gene overlap, 0 pair-key overlap; all weights refitted from scratch on 96,978 gene-purged pairs, while the four held-out screens belonged to the `clean16` architecture-design pool). Opal v1 uses blind sealed-split refits on all three tracks. The `Qualification` column records each entrant's v2.1 status (v2.1 requires the EmeraldBay component to beat ZERO with positive Track A k = 0 Pearson delta correlation, and prospective entrants to beat zero-shot MID on growth and ADD on all Norman sub-scores).

Cross-track completions were scored on 1 January 2027, after the original sealed scores were public. All three sealed holdouts had already been spent by the original entrants, so these added evaluations are monitoring runs on spent holdouts, not fresh blind confirmations. On growth, the expression-track models are scalar adaptations of the source method: the latent-space models collapse to rank-1 features of the two single-gene growth values, and GEARS_LITE_CPU loses its coexpression graph because the held-out genes are disjoint from training. Each receipt records its adaptation in the spec field. Every score on this board is the measured sealed result, including weak ones.

**Entrants genuinely ineligible for a combined score**

An em dash marks a missing track. These entrants require chemical-structure or multi-cell-line inputs that do not exist on the CRISPR gene-perturbation tracks and are never imputed.

| Rank | Entrant | growth | norman-expression | emeraldbay-chem | Combined | Reason |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| — | CHEMCPA_STYLE | — | — | 244.089 | — | Modality-ineligible (chem-only): requires RDKit small-molecule chemical fingerprints (SMILES) and Hill drug doses, which do not exist on CRISPR gene-perturbation tracks (growth, norman-expression). Zeroing those inputs would collapse it into PCA_LINEAR_RIDGE. |
| — | DEEPCE_MULTIDCP_STYLE | — | — | 247.082 | — | Modality-ineligible (chem-only): requires RDKit small-molecule chemical fingerprints (SMILES) gated against multi-cell-line basal context expression, which do not exist on growth or single-context K562 norman-expression. |

## Standalone track leaderboards

The three current standalone tracks have their own protocols and leaderboards. The legacy growth benchmark remains available for historical comparison.

`growth-blind` was renamed `growth`, and the retired post-hoc growth track was renamed `growth-legacy`, on 31 December 2026. Scores are unchanged. [Rename note](tracks/TRACK_RENAME.md)

| Track | Endpoint | Entrants | Leaderboard |
| --- | --- | ---: | --- |
| [`growth`](tracks/growth/README.md) | Pair growth in lab-, gene-, and pair-disjoint CRISPR screens | 17 | [Growth](tracks/growth/leaderboard.md) |
| [`norman-expression`](tracks/norman-expression/README.md) | Gene expression after paired perturbations | 17 | [Norman expression](tracks/norman-expression/leaderboard.md) |
| [`emeraldbay-chem`](tracks/emeraldbay-chem/README.md) | Gene expression under drug combinations in held-out cell lines | 19 | [EmeraldBay chemistry](tracks/emeraldbay-chem/leaderboard.md) |
| `growth-legacy` | Pair growth in held-out CRISPR screens (retired) | — | [Growth legacy](leaderboard/LEADERBOARD.md#leaderboard-views) |

The growth benchmark, scorer and release below retain their Apache-2.0 licence. The expression-track scoring harnesses are GPL-3.0-only. See the [track index](tracks/README.md) for each track's data licences and reproduction instructions.

## How it works

The rest of this README covers `growth-legacy`. The corrected comparison covers 17 rebuilt development labs, a four-lab locked test and retrospective SHEN26. All three growth evaluations use k = 0, 5, 10, 20, 50.

<img src="images/benchmark_overview.svg" width="100%" alt="Train on allowed labs, calibrate on k measured target pairs, and score the remaining pairs against MID." />

| Growth evaluation | Evaluation units | Allowed training | k | Draws |
| --- | --- | --- | --- | --- |
| Development | 17 rebuilt labs | Other rebuilt development labs | 0, 5, 10, 20, 50 | 20 |
| Locked test | 4 labs, 31 cell lines | 17 rebuilt development labs | 0, 5, 10, 20, 50 | 20 |
| Retrospective SHEN26 | 2 cell lines | 17 rebuilt development labs | 0, 5, 10, 20, 50 | 50 |

Methods share calibration draws, and scores exclude the calibration pairs. At k = 0 the scorer uses one draw and receives no measured target pairs. The registered comparison averages log MSE / MID across draws, then cell lines within a lab, then labs, and converts back to a ratio. MID is the mean of ADD and MIN. The reported 95% score intervals come from 2,000 paired bootstrap replicates that resample labs and, where applicable, cell lines within each lab. Point ranks use scores displayed to three decimal places.

For count-based rebuilds, compute sample CPM denominators from controls and singles, then center log2 fold changes on controls or singles and divide by the negative fifth percentile of single-gene log fold changes, floored at 0.1. ADD sums the two singles. MIN takes the smaller single.

The [leaderboard](leaderboard/LEADERBOARD.md) also covers held-out genes (`b`) and strong-negative interaction AUROC (`c`).

### Supplemental tracks

- **Unseen genes.** Report MSE when one, two or either gene is absent from training and the current calibration draw. The K562 API roster includes checkpoint training genes and excludes the source lab from scoring.
- **Top-5% hits.** Rank pair growth minus additive growth and report precision and recall for the two tails, synergy and buffering. Round the tail sizes up and break ties by pair key.
- **Uncertainty.** Return `opal_bench.fewshot.Prediction(point, lower, upper)` for 90% intervals. The scorer reports coverage and mean width. `--baseline-intervals` estimates residual bands from target calibration pairs, holding out half for fitted baselines. `--training-intervals` uses an eligible training screen when the target has too few pairs and labels those results `training_screen`.
  The residual radius is the absolute error at rank `ceil(0.90 * (m + 1))` among `m` held-out residuals. A finite target-screen band requires at least nine residuals. The training-screen fallback selects the largest eligible source, excluding the frozen checkpoint's source screen. Fixed baselines use the entire source screen for residuals. Adaptive baselines fit on k source pairs and use the rest for residuals. The fallback leaves point predictions unchanged. Its observed coverage measures transfer to the target screen.
- **Rolling prospective.** Freeze the submission before pair outcomes become public. See the [eligibility and scoring protocol](PROSPECTIVE.md).

Supplemental metrics average draws within cell lines, then cell lines within labs, then labs. Empty unseen-gene cohorts are omitted from their cohort mean. Predicted and measured hit sets have the same size, so precision and recall coincide within each tail.

## Install

Download the wheel, source distribution, and SHA-256 checksums from the [Opal-Bench v2.1.0 release](https://github.com/TheTinyIntelLab/opal-bench/releases/tag/v2.1.0). To reproduce the published environment from source, create and activate a virtual environment with Python 3.14.0, then run:

```bash
git clone https://github.com/TheTinyIntelLab/opal-bench.git  # or --branch v1.6.0 for legacy growth-only replay
cd opal-bench
python -m pip install -r requirements.lock
python -m pip install --no-build-isolation --no-deps -e .
python -X utf8 -m pytest -q
python -m tools.reproduce_external_report --output /path/to/replayed-report
```

The report command rebuilds the registered leaderboard from archived error summaries and receipts. For local scoring in the published Windows environment, install `requirements-scoring.lock` and verify the registered Opal wheel before installing it with `--no-deps`. The Windows footprint measurements also depend on the original host and its BLAS runtime.

## Results

Open the leaderboard views for separate zero-shot and adapted rankings. The adapted Overall score combines k = 5, 10, 20 and 50 across the locked test and SHEN26. SHEN26 and all four locked-test labs use Cas9 knockouts, including paired Cas9, so these holdouts do not establish performance on CRISPRi, Cas12a or CHyMErA. [Leaderboard views](leaderboard/LEADERBOARD.md#leaderboard-views)

**BURGOLD25 erratum, 2 December 2026 IST.** The registered locked run on 28 November used Cas9-negative HT-29 parental endpoints CPID2437, CPID2440 and CPID2443. The rebuild now uses the Cas9-positive endpoints CPID1020, CPID1023 and CPID1026. Across 16,940 shared pairs and 444 shared singles, the corrected growth values correlate 0.9953 and 0.9980, respectively, with historical BURGOLD25. The correction changes BURGOLD25 errors and noise, locked-test scores, and both holdout rankings. The BURGOLD25 noise-to-MID ratio changed from 0.057 to 0.053, and the adapted Overall leader ADD changed from 123.215 to 126.757 points. Development, SHEN26, and explicitly historical scores retain their original inputs. [Preregistration](PREREG_EXTERNAL.sha256.json) · [Source archive](https://doi.org/10.5281/zenodo.17191951)

SCimilarity-ridge uses the released encoder's first linear layer to represent each gene, with the same train-only PCA and ridge head as the registered Geneformer-104M and scGPT-PCA adaptations. Genentech released the model weights under CC BY-SA 4.0 and the source code under Apache 2.0. [Model archive](https://zenodo.org/records/10685499) · [Code licence](https://github.com/Genentech/scimilarity/blob/main/LICENSE)

CellGemma-A-token (embedding baseline) uses frozen CellGemma gene-token embeddings and a fitted growth head. The token head was selected on development before it was scored on the holdouts. The CellGemma predicted-response route was withdrawn before holdout scoring. [Registration and SHA-256](PREREG_EXTERNAL.sha256.json) · [CellGemma evaluation](leaderboard/LEADERBOARD.md#cellgemma-evaluation)

**Post-hoc frontier round.** Seven CPU adapters (ParalogMap-RF, TL-iGeneCombo, GAIN-MLP, AE-MultiFM-Ridge, scLAMBDA-fitness, TxPert-KG and PiLSL-GNN) were scored after the locked round. This round is **not preregistered**: all scoring finished before it was registered, and the authors had already seen the locked results. The 26 registered rows and their scores are unchanged. The leaderboard adds a separate joint ranking that marks every post-hoc row. scELMo-ridge (no declared upstream licence) and State-SE-ridge (non-commercial licence) were not scored. [Registration and SHA-256](PREREG_EXTERNAL.sha256.json) · [Post-hoc frontier round](leaderboard/LEADERBOARD.md#post-hoc-frontier-round)

### Audit

<!-- begin generated audit -->

- Locked test shares 1,589 of 2,170 genes, 5,663 of 50,304 pairs and 0 labs with rebuilt development. Its noise ceiling (replicate MSE / MID) is 0.132 over 9 of 31 units at k = 0. The audit records 2 locked attempts.
- SHEN26 shares 1,092 of 1,364 genes, 496 of 765 pairs and 0 labs with rebuilt development. Its noise ceiling (replicate MSE / MID) is 0.258 over 2 of 2 units at k = 0. The audit records 1 locked attempt.

The audit found 0 restricted-lab hits in tracked input tables. For count-based rebuilds, controls and singles set the normalization factors. Query outcomes stay with the scorer, and the registered adapters receive labels only in training and calibration. Gene and pair overlap is allowed across labs, and some embedding pretraining overlap is unknown.

The Tiny Intelligence Lab built Opal-Bench and the Opal-v1-API-K562 entry. The team had seen every public track before the retrospective round. The same researcher reviewed and ran both holdouts.

[External audit record](leaderboard/external-audit.json)

The supplemental evaluation completed 24 methods across 34 attempts, including 10 interrupted or failed attempts before a retry. [Supplemental receipts](leaderboard/supplemental-results.json)

<!-- end generated audit -->

The registered roster excludes NET_MLP, NET_ATT, LIN5x, GBM, MLP, GRAPH, the historical EMB_* learners and their FS_* variants because their training code is unavailable in this checkout. It includes Opal-v1-API-K562 as its sole Opal entry. The first registration named Opal 2.0.0 and the first pre-scoring amendment replaced it with the released v1 checkpoint. The earlier Opal variants remain outside the registered comparison, which uses the fixed released adapter and shared target calibration. [Registration](PREREG_EXTERNAL.md) · [Archived amendments](leaderboard/external-receipts.zip)

### Historical (not the official ranking)

The archived NET_MLP and NET_ATT locked-test scores at k = 20 were 0.424 and 0.425 MSE / MID on a different cohort with historical normalization. Their training code is unavailable in the checkout. The shipped pilot used the same development labs for selection and reporting. [Historical and shipped-pilot tables](leaderboard/LEADERBOARD.md#historical-not-the-official-ranking) · [Earlier experiments](NEGATIVE_RESULTS.md)

| Historical locked test, k = 20 | MSE / MID | Rank [95% CI] |
| --- | ---: | ---: |
| NET_MLP | 0.424 | 1 [1–3] |
| NET_ATT | 0.425 | 2 [1–4] |
| Cross-lab ridge (FS_LIN5x) | 0.456 | 4 [3–4] |
| Six-coefficient ridge (FS_LIN5_lam) | 0.460 | 5 [4–5] |
| MID | 1.000 | 12 [12–13] |

<img src="images/label_budget.svg" width="100%" alt="Ridge and Opal-v1-API-K562 scores across historical calibration budgets." />

<img src="images/locked_test.svg" width="100%" alt="Historical locked-test MSE and rank intervals." />

## Submit a method

Expose `make_method(train)` returning a predictor `predict(cal, ev)`. Both inputs include singles and pair IDs. Only calibration pairs carry target outcomes. Return one finite estimate per evaluation row, a `Prediction` for uncertainty, or `None` to skip a budget.

```bash
opal-bench-score fewshot --method mypackage.mymodule:make_method --name MYMODEL --rows my_rows.csv.gz
```

Use the two supplied singles, the assigned k measured target pairs, the authorized training labs and disclosed public gene annotations, embeddings or networks. Keep the split, seeds, draws and metric fixed. Tune only by leave-one-lab-out on the development labs and record all three candidate configurations under the same 600 CPU-second per-config cap, one thread and 8 GB RAM. Fixed rules or fixed comparators may use fewer choices. Freeze the adapter, weights and dependencies before the one-time locked evaluation. Disclose all prior screen exposure and any known or unknown pretraining overlap. An uncertainty entry must return finite, ordered bounds for every evaluation pair at a budget it enters.

Start with [the submission template](submissions/template/submission.json). Supply code and licence declarations, SHA-256 checksums for every bundled file and external asset, and the source of each asset. Keep data and weights outside the submission directory. Run `python -m submissions.check submissions/your-method` on reviewed code to check the manifest and try the adapter at every registered budget on synthetic pairs. A maintainer can run **Score a reviewed submission** on the shipped screens.

For the registered external comparison, submit reproducible adapter code, asset and dependency checksums, seeds, all dev trials, code and asset licences, and footprint measurements. Keep restricted data local and run frozen adapters offline. The retrospective round uses 17 rebuilt development labs because ABBVIE25's original counts could not be verified. Attempt receipts disclose who reviewed the inputs. The prospective track uses an independent custodian. Results include joint-cohort CIs, indistinguishable methods, zero-shot and positive-k runs, and any failed entries. [Registration](PREREG_EXTERNAL.md) · [Archived amendments](leaderboard/external-receipts.zip)

## Data and reproduction

<img src="images/data_coverage.svg" width="100%" alt="Pair counts for the 17 shipped labs, including the locked-test lab BURGOLD25." />

The [dataset card](DATASET_CARD.md) covers the shipped inputs in `data/redistributable/` and `data/fresh/`. The default local scorer uses the historical BURGOLD25 HT-29 table with 16,940 rows. SHEN26 adds 1,530 rows across HCT116 and GM12878. The registered leaderboard uses the corrected BURGOLD25 rebuild and the full four-lab locked cohort. To regenerate those rankings from the archived aggregate errors, run `python -m tools.reproduce_external_report --output build/registered-report` with the external dependencies installed.

DU17, HAN17, KLINGBEIL24 and SCHEMATIC25 are in the registered round under restricted licences. Reproduction in this checkout is receipts-only for those labs. The 24 original methods also completed the separate exploratory ABBVIE25 holdout on published abundances and both supplemental tracks at k = 20. Princeton's GSE284018 is a plausible source for PARPI25. The repository history does not identify it as the benchmark lab, so PARPI25 remains unscored. [Source licences](DATA_LICENSES.md) · [Restricted-licence scores](leaderboard/LEADERBOARD.md#restricted-licence-labs) · [Candidate source](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE284018)

### Rerun the supplemental evaluation locally

Use the frozen rebuilt development inputs and the recorded ABBVIE25 input in the guarded `rebuild-sources` directory next to the development directory. Prepare an empty output directory outside the checkout before starting any method. The prepare step writes a SHA-256 and IST timestamp for the full roster. Set the registered asset paths for the methods you run.

```bash
python -m tools.score_supplemental --data /path/to/candidate-cohort --abbvie /path/to/rebuild-sources/ABBVIE25.csv.gz --output /path/to/rerun --prepare
python -m tools.score_supplemental --data /path/to/candidate-cohort --abbvie /path/to/rebuild-sources/ABBVIE25.csv.gz --output /path/to/rerun --method ADD
python -m tools.collect_supplemental --rerun /path/to/rerun --output /path/to/rerun/summary.json
```

Run one worker per method and use the roster in `rerun-plan.json`. The collector checks exact draw IDs, gene-fold counts and lab coverage. It records missing methods and keeps rerun summaries outside the published leaderboard.

## Limitations

The locked-test labs appeared in earlier zero-shot pilots. SHEN26 is a public retrospective holdout. Median agreement between labs is 0.21. The benchmark measures growth prediction under a fixed data-access protocol. Treat the scores as evidence about prediction error on these screens. Claims about causal interactions or transfer to other screens require separate evidence.

## Foundation-model adapters

Nine heads fit the same 39-coefficient ridge to residuals against MID using 16-dimensional gene embeddings. Each head adds a ridge adjustment from the assigned target pairs at positive k and reserves an eligible training lab for uncertainty calibration. The CPU footprints include bank loading, projection and intervals. Embedding generation happens upstream.

Set `OPAL_BENCH_EMBEDDINGS` to the directory containing the archived `semantic-GenePT/embedding.npz` and `semantic-ESM2/embedding.npz` projections from [PRESAGE resources](https://doi.org/10.5281/zenodo.15587986). For the other seven heads, set `OPAL_BENCH_GENE_HUB` to the downloaded `data/` directory of the [pinned Gene Embedding Hub snapshot](https://huggingface.co/datasets/BoevaLab/Gene-Embedding-Hub-dataset/tree/be4ceda18f562560c3f2253f054e2c3e5b97d31f/data). It must contain `master_gene_table.csv` and `genes.tsv` and `embeddings.npz` for each bank under `embeddings/`.

| Head | Hub folder |
| --- | --- |
| Geneformer-v2-ridge | `geneformer_v2_316m` |
| scGPT-human-ridge | `scgpt_whole_human` |
| scGPT-pancancer-ridge | `scgpt_pancancer` |
| GeneCompass-ridge | `genecompass_base_gene_token` |
| UCE-33L-ridge | `uce_33l` |
| scFoundation-ridge | `scfoundation_gene_pos` |
| scPRINT-ridge | `scprint_medium_v1_5_gene` |

The scorer verifies each bank and mapping hash, uses a fixed projection seed and maps Ensembl IDs to unique current gene symbols. It represents missing genes with zero vectors and includes the number of mapped genes as a feature.

Pass method names after `--embedding-heads` to run a subset. These commands regenerate the shipped reports with the embeddings and Opal API:

```bash
opal-bench-score fewshot --data data/redistributable --embedding-heads --opal-v1 DIR --json leaderboard/shipped-fewshot.json
opal-bench-score tracks --data data/redistributable --embedding-heads --opal-v1 DIR --baseline-intervals --training-intervals --historical-rows leaderboard/rows.csv.gz --json leaderboard/track-scores.json
```

### Official Opal v1 API

Install the [v1.0.0 wheel](https://github.com/TheTinyIntelLab/opal/releases/tag/v1.0.0), download the [pinned growth bundle](https://huggingface.co/TheTinyIntelLab/opal-growth/tree/e8660c075632d50cb0b4ba4b59dd881eaf91ca78) and pass its directory as `--opal-v1 DIR`. The scorer divides outputs by the negative fifth percentile of the checkpoint's stored singles, floored at 0.1. It uses MID on the source screen, HORLBECK18, and when the API abstains. The shipped coverage check recorded 849 API estimates on 213,776 non-source development rows and 57 on 16,940 shipped locked-test rows. The API abstained on every SHEN26 pair.

## Roadmap

Planned extensions cover CRISPRa/i by intervention direction, drug–gene pairs with dose and matched controls, and triples with splits that account for observed constituent pairs.

## License

The growth scorer is licensed under [Apache License 2.0](LICENSE). Growth benchmark data retain their [per-source terms](DATA_LICENSES.md), including GPL-3.0-or-later terms for SLKB-derived labs.

## Citation

Cite Opal-Bench using [CITATION.cff](CITATION.cff) and credit the original data sources you use.
