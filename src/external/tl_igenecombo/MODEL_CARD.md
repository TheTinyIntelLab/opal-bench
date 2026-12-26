# TL-iGeneCombo

One LightGBM model per training lab learns standardized MID residuals from the ParalogMap-RF features. The frozen prediction averages the source models. Target calibration uses ridge stacking on source predictions and six single-gene growth features.

## Licence and provenance

Independent MIT implementation inspired by Gokbag et al., Bioinformatics 2026. The upstream TL-iGeneCombo repository is GPL-3.0. This adapter uses independently written code and the same annotation assets as ParalogMap-RF. [Paper](https://doi.org/10.1093/bioinformatics/btag760) · [Upstream repository](https://github.com/BirkanGokbag/TL-iGeneCombo)

## Scoring

`opal_bench.external.tl_igenecombo:make_method` defaults to the middle of the three configurations. Opal-Bench supports development scoring for this adapter. Locked scoring requires a preregistration amendment. [Benchmark protocol](../../../PREREG_EXTERNAL.md)
