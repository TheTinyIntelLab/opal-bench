<div align="center">
  <img src="images/logo.png" width="160" alt="Opal logo" />
  <h1>Opal-Bench</h1>
  <p>Standalone benchmarks for predicting growth and gene expression under paired perturbations.</p>
</div>

<div align="center">
  <a href="https://thetinyintelligencelab.vercel.app/"><img src="images/lab_badge.svg" alt="The Tiny Intelligence Lab" /></a>
  <a href="https://github.com/TheTinyIntelLab/opal-bench/releases/tag/v2.2.0"><img src="https://img.shields.io/badge/release-v2.2.0-blue" alt="Release v2.2.0" /></a>
  <a href="LICENSE"><img src="images/license_badge.svg" alt="Growth benchmark code license: Apache-2.0" /></a>
  <a href="DATA_LICENSES.md"><img src="images/data_badge.svg" alt="Data: per-source licenses" /></a>
</div>

<p align="center">
  <a href="#main-opal-bench-score">Leaderboard</a> &middot;
  <a href="tracks/README.md">Tracks</a> &middot;
  <a href="#install">Install</a> &middot;
  <a href="#submit-a-method">Submit a method</a> &middot;
  <a href="#data">Data</a> &middot;
  <a href="GROWTH_LEGACY.md">Growth-legacy</a> &middot;
  <a href="https://huggingface.co/datasets/TheTinyIntelLab/opal-bench">Hugging Face</a> &middot;
  <a href="#citation">Citation</a>
</p>

[Benchmark spec](BENCHMARK_SPEC.md) · [Submissions](SUBMISSIONS.md) · [Release policy](VERSIONING.md) · [Data cards](tracks/DATA_CARDS.md) · [Spent-holdout ledger](tracks/SPENT_HOLDOUT_LEDGER.md) · [Benchmark report](tracks/BENCHMARK_REPORT.md) · [External adapter model cards](src/external/MODEL_CARDS.md)

## Main Opal-Bench score

[Full combined leaderboard](tracks/combined_leaderboard.md) · [Combined score specification (retrospective)](tracks/COMBINED_SCORE_SPEC.md)

**Formula:** `Combined Score = (growth * norman-expression * emeraldbay-chem) ** (1 / 3)` — the equally weighted geometric mean of the three sealed blind track scores. Higher is better.

**Read the three per-track scores first; they are the primary result.** This suite-level index was registered retrospectively, at 13:13 IST on 31 Dec 2026, after all three tracks had been scored. Each track was preregistered on its own. Ranks here are descriptive, because the track protocols differ.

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

Growth scores come from `tracks/growth`: a gene-disjoint refit with no lab, gene or pair-key overlap, refitting every weight from scratch on 96,978 gene-purged pairs. It stays architecture-exposed, because the four held-out screens came from the `clean16` pool the architecture was designed on. Opal v1 refits blind on all three tracks.

`Qualification` is each entrant's v2.1 status. v2.1 asks the EmeraldBay score to beat ZERO with a positive Track A k = 0 Pearson delta, and prospective entrants to beat zero-shot MID on growth and ADD on every Norman sub-score.

**Cross-track completions are monitoring runs, not fresh blind confirmations.** They were scored on 1 January 2027, after the original sealed scores were public and after every sealed holdout had already been spent. On growth the expression-track models are scalar adaptations of their source method: the latent-space models collapse to rank-1 features of the two single-gene growth values, and GEARS_LITE_CPU loses its coexpression graph because the held-out genes are disjoint from training. Each receipt records its adaptation in the spec field. Every score here is the measured sealed result, weak ones included.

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

The growth benchmark, scorer and release retain their Apache-2.0 licence. The expression-track scoring harnesses are GPL-3.0-only. See the [track index](tracks/README.md) for each track's data licences and reproduction instructions.

## Install

Download the wheel, source distribution and SHA-256 checksums from the [Opal-Bench v2.2.0 release](https://github.com/TheTinyIntelLab/opal-bench/releases/tag/v2.2.0). To build the published environment from source, create a Python 3.14.0 virtual environment, then run:

```bash
git clone https://github.com/TheTinyIntelLab/opal-bench.git
cd opal-bench
python -m pip install -r requirements.lock
python -m pip install --no-build-isolation --no-deps -e .
python -X utf8 -m pytest -q
```

For local scoring in the published Windows environment, install `requirements-scoring.lock` and verify the registered Opal wheel before installing it with `--no-deps`. The Windows footprint measurements also depend on the original host and its BLAS runtime.

## Submit a method

Read [SUBMISSIONS.md](SUBMISSIONS.md) and start from [the submission template](submissions/template/submission.json). Supply code and licence declarations, SHA-256 checksums for every bundled file and external asset, and the source of each asset. Keep data and weights outside the submission directory. Check it with:

```bash
python -m submissions.check submissions/your-method
```

## Data

The [data cards](tracks/DATA_CARDS.md) identify each track's inputs, licences and what can be audited in this checkout. Shipped inputs live in `data/redistributable/` and `data/fresh/`; the [dataset card](DATASET_CARD.md) covers them. Some labs are under restricted licences and are receipts-only here. [Source licences](DATA_LICENSES.md)

## Scope

The benchmark measures prediction error under a fixed data-access protocol. Treat the scores as evidence about these screens. Claims about causal interactions or transfer to other screens need separate evidence. Each track's leaderboard records its own caveats.

## Growth-legacy

The retired post-hoc growth track, its registered external comparison, the foundation-model adapters and the Opal v1 API are documented in [GROWTH_LEGACY.md](GROWTH_LEGACY.md).

### Supplemental tracks

Unseen genes, top-5% hits, uncertainty and the rolling prospective track: [GROWTH_LEGACY.md](GROWTH_LEGACY.md#supplemental-tracks).

### Foundation-model adapters

The nine embedding heads, their pinned banks and the Opal v1 API: [GROWTH_LEGACY.md](GROWTH_LEGACY.md#foundation-model-adapters).

## Roadmap

Planned extensions cover CRISPRa/i by intervention direction, drug–gene pairs with dose and matched controls, and triples with splits that account for observed constituent pairs.

## License

The growth scorer is licensed under [Apache License 2.0](LICENSE). Growth benchmark data retain their [per-source terms](DATA_LICENSES.md), including GPL-3.0-or-later terms for SLKB-derived labs.

## Citation

Cite Opal-Bench using [CITATION.cff](CITATION.cff) and credit the original data sources you use.
