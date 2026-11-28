# scGPT whole-human PCA ridge

Use the pinned Gene Embedding Hub export of the official whole-human input gene encoder. Fit PCA only on training genes. Use the same ridge as Geneformer. The checkpoint's contextual encoder is unused.

## Licence and provenance

scGPT source MIT. Adapter MIT. The corpus-level provenance does not establish sample-level independence from the benchmark. [scGPT](https://github.com/bowang-lab/scGPT) · [Pinned source bank](https://huggingface.co/datasets/BoevaLab/Gene-Embedding-Hub-dataset/tree/be4ceda18f562560c3f2253f054e2c3e5b97d31f/data/embeddings/scgpt_whole_human)

## Scoring

`opal_bench.external.scgpt:make_method` implements the benchmark interface. The adapter declares its candidate configurations in `CONFIGS`. The scoring runner freezes the development choice in the method's selection receipt before locked evaluation. The function's default is the middle grid point for standalone use. See the [registration](../../../PREREG_EXTERNAL.md) for the k-shot rule and resource budget.

The shipped development pilot selected grid entry 1, `(16, 10.0)`. The locked comparison requires selection on the clean development cohort.
