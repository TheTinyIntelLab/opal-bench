# scBIG module ridge

Use an independently implemented analogue of scBIG's gene-relation clustering. Cluster the GO graph into modules, then estimate singles, gene-module and module-pair effects with shrinkage on allowed growth outcomes. This measures the module representation under scalar supervision. The original conditional flow, transcriptome inputs and model weights are outside the available task.

## Licence and provenance

MIT adapter. Official scBIG source MIT. The only external model input is the GO graph under CC BY 4.0. [Ruan et al., ICML 2026](https://arxiv.org/abs/2602.04901) · [Source](https://github.com/ttruan2426-dot/scBIG)

## Scoring

`opal_bench.external.scbig:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 1, `(16, 1.0)`. The locked comparison requires selection on the clean development cohort.
