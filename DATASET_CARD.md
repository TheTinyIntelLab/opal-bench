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

Predict combinatorial CRISPR pair growth from single-gene scores and a small set of measured pairs in a new screen. Opal-Bench is a benchmark from The Tiny Intelligence Lab. The [GitHub repository](https://github.com/TheTinyIntelLab/opal-bench) contains the scorer, tests and full leaderboard.

The corrected round compares 25 scored methods on 17 rebuilt development labs, four locked-test labs and retrospective SHEN26, with k = 0, 5, 10, 20, 50 on each track. The leaderboard reports Holm-adjusted comparisons. [Registered results](leaderboard/LEADERBOARD.md#leaderboard-views)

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

## Citation

Prakash, A. V. (2026). Opal-Bench: a held-out-lab benchmark for combinatorial CRISPR growth prediction. The Tiny Intelligence Lab.

Please also cite the original sources you use.
