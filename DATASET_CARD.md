---
license: other
license_name: per-source
license_link: DATA_LICENSES.md
pretty_name: Opal-Bench
language:
- en
tags:
- biology
- genomics
- crispr
- genetic-interactions
- synthetic-lethality
- benchmark
- few-shot
task_categories:
- tabular-regression
size_categories:
- 100K<n<1M
configs:
- config_name: pairs
  data_files:
  - split: train
    path: data/redistributable/bench_pairs.csv.gz
- config_name: priors
  data_files:
  - split: train
    path: data/redistributable/bench_priors.csv.gz
- config_name: test_units
  data_files:
  - split: test
    path: data/redistributable/test_units.csv.gz
- config_name: fresh_shen26
  data_files:
  - split: test
    path: data/fresh/SHEN26.csv.gz
- config_name: leaderboard_rows
  data_files:
  - split: train
    path: leaderboard/rows.csv.gz
---
# Opal-Bench

This dataset card covers the `growth-legacy` track, published as `growth` through v2.1.0, and its data configurations. The standalone expression tracks have separate data provenance and leaderboards. [Track index](tracks/README.md)

Predict combinatorial CRISPR pair growth from single-gene scores and a small set of measured pairs in a new screen. Opal-Bench is a benchmark from The Tiny Intelligence Lab. The [GitHub repository](https://github.com/TheTinyIntelLab/opal-bench) contains the scorer, tests and full leaderboard.

The v1.5.0 registered comparison covers 26 methods on 17 rebuilt development labs, four locked-test labs and retrospective SHEN26, with k = 0, 5, 10, 20, 50 on each track. The leaderboard reports Holm-adjusted comparisons. [Registered results](leaderboard/LEADERBOARD.md#leaderboard-views)

## Install the scorer

Install Opal-Bench v2.1.0 from the [GitHub release](https://github.com/TheTinyIntelLab/opal-bench/releases/tag/v2.1.0). The growth scorer is licensed under [Apache License 2.0](https://github.com/TheTinyIntelLab/opal-bench/blob/v2.1.0/LICENSE). Benchmark data retain their per-source terms.

```bash
python -m pip install https://github.com/TheTinyIntelLab/opal-bench/releases/download/v2.1.0/opal_bench-2.1.0-py3-none-any.whl
opal-bench-score --version
```

## BURGOLD25 erratum, 2 December 2026

The registered locked run on 28 November used Cas9-negative HT-29 parental endpoints CPID2437, CPID2440 and CPID2443. The corrected replay uses Cas9-positive endpoints CPID1020, CPID1023 and CPID1026, preserving all 16,940 pair keys and 444 singles. Corrected pair and single growth values correlate 0.9953 and 0.9980 with the historical table. The BURGOLD25 replicate MSE / MID ratio changed from 0.057 to 0.053, and adapted Overall leader ADD changed from 123.215 to 126.757 points. This updates locked-test scores and both Overall rankings; development and SHEN26 retain their original inputs. [Published correction and v1.5.0 results](https://github.com/TheTinyIntelLab/opal-bench/blob/v1.5.0/README.md#results)

The data files in this dataset, including `test_units` and the BURGOLD25 rows in `pairs` and `by_source/`, still contain the historical fixture. The `leaderboard_rows` configuration also contains historical errors. They do not reproduce the corrected registered rankings. Use the [v1.5.0 report replay](https://github.com/TheTinyIntelLab/opal-bench/tree/v1.5.0#data-and-reproduction) and its archived aggregate errors for those rankings.

## Choose a configuration

| Config | File | Rows | What |
|---|---|---|---|
| pairs | data/redistributable/bench_pairs.csv.gz | 334,669 | 17 labs; lab-level means. Columns: lab, key (geneA\|geneB, alphabetical), a, b, sa, sb (single-gene scores), y (pair score), n_lines |
| priors | data/redistributable/bench_priors.csv.gz | 328,777 | STRING v12 combined score, Ensembl paralog identity (%) |
| test_units | data/redistributable/test_units.csv.gz | 16,940 | historical BURGOLD25 HT-29 cell-line rows used by the default local scorer |
| fresh_shen26 | data/fresh/SHEN26.csv.gz | 1,530 | Shen et al. 2026: 765 paralog pairs × HCT116 and GM12878, plus scale_c and priors |
| leaderboard_rows | leaderboard/rows.csv.gz | 49,038 | historical per-draw MSE on 22 labs |

The `by_source/` directory also has one file for each shipped lab. The dataset loader keeps the existing `fresh_shen26` configuration name for retrospective SHEN26. The benchmark assigns development and locked-test splits by lab, independently of the loader's `train` and `test` names.

## How the scores were made

Screens start with published counts or phenotype tables. For count-based rebuilds, controls and singles set the CPM denominator, and the scorer computes log2 fold changes from those normalized counts. It centers scores on controls or, when there are too few controls, on singles. Each cell line is scaled by the negative fifth percentile of its single-gene log fold changes, floored at 0.1. Lab-level tables average the normalized cell-line scores. [Input audit](leaderboard/external-audit.json)

In these units, the additive prediction is sa + sb. The scorer compares each method's MSE with MID and gives every lab equal weight. See the GitHub README for the metric and calibration seeds.

## Benchmark splits

- Registered development holds out one of 17 rebuilt labs in each fold. Development scores describe performance on the labs used for configuration selection. The locked test and SHEN26 use the frozen configurations and train on the same 17 development labs. [Selection protocol](PREREG_EXTERNAL.md)
- The locked test uses BURGOLD25, HAN17, KLINGBEIL24 and SCHEMATIC25 at cell-line level, covering 31 lines.
- SHEN26 covers two cell lines. It was held out of the original development and is public and retrospective for the external comparison.
- SHEN26 and the four registered locked-test labs are Cas9 knockout screens, including paired Cas9. Development also includes CRISPRi, Cas12a and CHyMErA. The leaderboard records each lab's technology and separates zero-shot from adapted scores.
- The registered leaderboard uses the corrected BURGOLD25 rebuild from Cas9-positive HT-29 endpoints CPID1020, CPID1023 and CPID1026. The original registered rebuild used Cas9-negative parental endpoints. The correction preserves the 16,940 scored pairs. The `test_units` configuration still provides the historical table for reproduction. [Erratum](leaderboard/LEADERBOARD.md)

The locked-test labs appeared in earlier zero-shot pilots, but weren't used to develop or tune a few-shot method. Their held-out status applies to the few-shot task, not to every earlier research experiment.

## Source licenses

Each source keeps its own terms, listed in [DATA_LICENSES.md](DATA_LICENSES.md). Ten SLKB-derived labs use GPL-3.0-or-later terms. The remaining shipped sources use CC BY 4.0, CC0 or GEO public-data terms.

DU17, HAN17, KLINGBEIL24 and SCHEMATIC25 stay in the registered evaluation under restricted licences. Their source tables stay local. The checkout reproduces their scores from checksums, receipts and archived aggregate errors. ABBVIE25 is outside registered development because the original counts could not be verified. PARPI25 awaits source verification. [Source licenses](DATA_LICENSES.md)

## Limits of the data

Lab-level means hide differences between cell lines. Gene symbols are kept as published, and library designs differ substantially across sources, including paralog-focused, random and functional gene sets. A model that does well on one source may fail on another.

The Tiny Intelligence Lab built both Opal-Bench and Opal-v1-API-K562 and had already seen every public track before the external comparison. The study split holds out labs, so a pair, gene or cell line can recur in another lab. Tune only on development. Historical library totals let measured doubles influence the supplied singles. The registered round computes size factors from controls and singles. [Split and input checks](leaderboard/external-audit.json) · [Prospective protocol](PROSPECTIVE.md)

The historical DIEHL21 fixture is shifted positive: 87% of its 200 represented single-gene effects and 91.5% of its 10,720 pair effects are above zero; the median pair effect is 5.119 in normalized units. The legacy preprocessing centers on the median of control constructs when at least 20 pass coverage, otherwise on singles, then scales by the negative fifth percentile of gene-averaged singles. It does not force the median gene or pair effect to zero. These summaries establish the offset, not whether the source controls are biologically appropriate. Treat the absolute growth scale cautiously pending a source-count and control-annotation audit. This observation concerns the shipped historical fixture and does not establish an error in the separately rebuilt registered inputs.

## Citation

Prakash, A. V. (2026). Opal-Bench: a held-out-lab benchmark for combinatorial CRISPR growth prediction. The Tiny Intelligence Lab.

Please also cite the original sources you use.
