# NetProp

Walk on the fixed STRING physical network and weight labelled target-pair residuals by the product of diffused endpoint weights, summed over pair orientations. MID is its frozen prediction and its zero-shot result.

## Licence and provenance

MIT implementation. STRING v12.0 physical network retains CC BY 4.0 attribution. No upstream fitted weights. [STRING licence](https://string-db.org/cgi/access?footer_active_subpage=licensing)

## Scoring

`opal_bench.external.netprop:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 2, `0.5`. The locked comparison requires selection on the clean development cohort.
