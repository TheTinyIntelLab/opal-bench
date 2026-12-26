# GAIN-MLP

A small MLP learns standardized MID residuals from symmetric pair annotations and single-gene growth. Its inputs are standardized on the sampled training rows and clipped at six standard deviations.

## Licence and provenance

This independent MIT implementation follows an Opal Cycle 5–8 reference baseline. GAIN-MLP has no published upstream method. The annotation assets retain their source terms.

## Scoring

`opal_bench.external.gain_mlp:make_method` defaults to the middle of the three configurations. Opal-Bench supports development scoring for this adapter. Locked scoring requires a preregistration amendment. [Benchmark protocol](../../../PREREG_EXTERNAL.md)
