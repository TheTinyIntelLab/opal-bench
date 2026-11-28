# NG-MC

Fit two factors on observed ADD residuals. The prediction averages the two orientations and uses STRING graph regularization for observed genes, then harmonic extension for unseen genes. All fitted labels are from development labs outside the fold.

## Licence and provenance

Independent MIT implementation motivated by Žitnik and Zupan's network-guided matrix completion and Horlbeck's interaction-map work. STRING data retain attribution under CC BY 4.0. No external interaction fitness matrix or weights are used. [Network-guided matrix completion](https://doi.org/10.1093/bioinformatics/btv263) · [STRING licence](https://string-db.org/cgi/access?footer_active_subpage=licensing)

## Scoring

`opal_bench.external.ng_mc:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 3, `(32, 1.0)`. The locked comparison requires selection on the clean development cohort.
