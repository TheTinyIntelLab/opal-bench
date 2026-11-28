# DeKegel-RF

Regress residual growth with a random forest, replacing the source binary target with growth residual over ADD. Features use paralog sequence identity, direct paralog counts, physical STRING score and shared neighbours, GO Jaccard and shared CORUM complexes. This runs only with complete independently sourced annotation assets.

## Licence and provenance

Independent MIT implementation. Ensembl, STRING, GO and CORUM materials retain source terms. The required normalized tables are listed in the asset notes. [De Kegel et al. random-forest paper](https://doi.org/10.1016/j.cels.2021.08.006) · [CORUM](https://mips.helmholtz-muenchen.de/corum/)

## Scoring

`opal_bench.external.dekegel_rf:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 1, `(32, 8, 8)`. The locked comparison requires selection on the clean development cohort.
