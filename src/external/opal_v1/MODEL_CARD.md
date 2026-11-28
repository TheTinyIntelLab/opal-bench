# Opal-v1-API-K562

This entry uses the official growth API and the exported HORLBECK18 K562 checkpoint. It calls the same adapter as the historical public benchmark. The Opal model predicts where its source checkpoint supports a pair and the benchmark falls back to MID elsewhere. A development fold holding out HORLBECK18 uses MID throughout. The k-shot variant fits the same six-coefficient residual correction as the other external heads on the assigned target pairs.

The source code is MIT. The growth bundle carries separate terms and contains upstream measured reference values. Keep it outside the benchmark repository. The exact wheel, manifest, checkpoint and schema digests are in amendment 01 in the [receipt archive](../../../leaderboard/external-receipts.zip). The Tiny Intelligence Lab built both Opal and Opal-Bench and had already seen every public benchmark track.
