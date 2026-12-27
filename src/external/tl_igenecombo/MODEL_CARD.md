# TL-iGeneCombo

One LightGBM model per training lab learns standardized MID residuals from the ParalogMap-RF features. The frozen prediction averages the source models. Target calibration uses ridge stacking on source predictions and six single-gene growth features.

## Licence and provenance

Independent MIT implementation inspired by Gokbag et al., Bioinformatics 2026. The upstream TL-iGeneCombo repository is GPL-3.0. This adapter uses independently written code and the same annotation assets as ParalogMap-RF. [Paper](https://doi.org/10.1093/bioinformatics/btag760) · [Upstream repository](https://github.com/BirkanGokbag/TL-iGeneCombo)

## Scoring

`opal_bench.external.tl_igenecombo:make_method` defaults to the middle of the three configurations. The scorer runs this adapter on the development split only, and `--split test` and `--split fresh` reject it. Opal-Bench scored it on the locked test and SHEN26 in a post-hoc round after the locked round. That round is not preregistered. [Registration and SHA-256](../../../PREREG_EXTERNAL.sha256.json) · [Post-hoc frontier round](../../../leaderboard/LEADERBOARD.md#post-hoc-frontier-round)
