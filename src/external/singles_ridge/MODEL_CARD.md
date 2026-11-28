# Singles ridge

Six order-invariant single-gene terms fit a lab-balanced ridge correction to MID. Each k-shot draw adds a ridge correction to the same six features. This is a learned zero-shot control for the contribution of annotations and embeddings.

## Licence and provenance

MIT. No external assets or weights. [Registered method](../../../PREREG_EXTERNAL.md)

## Scoring

`opal_bench.external.singles_ridge:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 3, `1000.0`. The locked comparison requires selection on the clean development cohort.
