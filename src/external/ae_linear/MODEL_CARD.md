# AE-Linear

PCA of GenePT-ADA vectors learned on unique mapped training genes, followed by a weighted ridge head. The scalar prediction adds the two gene corrections to the measured additive fitness. The experiment follows the paper's linear/additive comparison on the inputs available here.

## Licence and provenance

Ahlmann-Eltze, Huber and Anders, Nature Methods 2025. The upstream code is MIT. This adapter is an independent MIT implementation. The GenePT data are CC BY 4.0. [Paper](https://doi.org/10.1038/s41592-025-02772-6) · [GenePT deposit](https://doi.org/10.5281/zenodo.10833191)

## Scoring

`opal_bench.external.ae_linear:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 3, `(64, 1000.0)`. The locked comparison requires selection on the clean development cohort.
