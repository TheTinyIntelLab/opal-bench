# GAIN-MLP

A small MLP learns standardized MID residuals from symmetric pair annotations and single-gene growth. Its inputs are standardized on the sampled training rows and clipped at six standard deviations.

## Licence and provenance

This independent MIT implementation follows an Opal Cycle 5–8 reference baseline. GAIN-MLP has no published upstream method. The annotation assets retain their source terms.

## Scoring

`opal_bench.external.gain_mlp:make_method` defaults to the middle of the three configurations. The scorer runs this adapter on the development split only, and `--split test` and `--split fresh` reject it. Opal-Bench scored it on the locked test and SHEN26 in a post-hoc round after the locked round. That round is not preregistered. [Registration and SHA-256](../../../PREREG_EXTERNAL.sha256.json) · [Post-hoc frontier round](../../../leaderboard/LEADERBOARD.md#post-hoc-frontier-round)
