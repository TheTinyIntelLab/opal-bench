# scLAMBDA-fitness

This CPU adaptation to scalar growth residuals uses a GenePT PCA encoder with separate additive, symmetric interaction and single-gene growth branches. It implements a distinct scalar architecture from the upstream single-cell model.

## Licence and provenance

Independent MIT implementation inspired by Wang, Liu, Zhao, Cheng and Zhao (bioRxiv, 2024). The upstream scLAMBDA repository is GPL-3.0. The adapter uses original code and learns its own weights. GenePT data are CC BY 4.0. [Paper](https://doi.org/10.1101/2024.12.04.626878) · [Upstream repository](https://github.com/gefeiwang/scLAMBDA) · [GenePT deposit](https://doi.org/10.5281/zenodo.10833191)

## Scoring

`opal_bench.external.sclambda:make_method` defaults to the middle of the three configurations. Opal-Bench supports development scoring for this adapter. Locked scoring requires a preregistration amendment. [Benchmark protocol](../../../PREREG_EXTERNAL.md)
