# GEARS-fitness

Learn per-gene factors on allowed fitness labels. Propagate one step on a human GO Jaccard graph and sum the endpoint factors before a small MLP. Genes unobserved in training inherit only from their graph neighbours. The output is residual over ADD.

## Licence and provenance

Independent MIT implementation from Roohani, Huang and Leskovec's GEARS paper. Upstream code MIT. GO annotations CC BY 4.0. Original expression uncertainty and transcriptome outputs are outside this adaptation. [Paper](https://doi.org/10.1038/s41587-023-01905-6) · [GO terms](https://geneontology.org/docs/go-citation-policy/)

## Scoring

`opal_bench.external.gears:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 1, `(8, 12, 0.02)`. The locked comparison requires selection on the clean development cohort.
