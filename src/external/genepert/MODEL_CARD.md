# GenePert

The ridge head predicts residual over ADD from the sum and elementwise product of the two unprojected GenePT-ADA embeddings. Missing genes map to zero. The Ada vectors come from the pinned Hub's symbol-mapped export of the Chen et al. release.

## Licence and provenance

Opal-Bench adapter MIT. GenePT data CC BY 4.0. NCBI textual summaries and language-model pretraining do not support a verifiable assertion of screen non-exposure. [GenePT deposit](https://doi.org/10.5281/zenodo.10833191) · [Pinned source bank](https://huggingface.co/datasets/BoevaLab/Gene-Embedding-Hub-dataset/tree/be4ceda18f562560c3f2253f054e2c3e5b97d31f/data/embeddings/genept_ada)

## Scoring

`opal_bench.external.genepert:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 3, `(0, 100.0)`. The locked comparison requires selection on the clean development cohort.
