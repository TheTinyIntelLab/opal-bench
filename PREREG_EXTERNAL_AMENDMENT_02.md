# External comparison amendment 02

Recorded 2026-11-28 at 13:00 IST. The registered locked attempt count is zero. This note records development execution fixes and the data preparation choices they leave in place.

- GenePert's first full-dimensional solver exceeded the 600 CPU-second limit on selection configuration 0. Its retry uses per-lab means of the same weighted normal-equation terms. A development fold sums the terms for its training labs and adjusts the ridge penalty by the matching constant weight. A synthetic regression test compares the cached and direct fits. The features, three ridge penalties and compute limits are the same.
- GEARS-fitness's first selection job stopped before fitting because PyTorch rejected mixed adjacency and latent dtypes. The adjacency is now loaded as float32, matching the registered learner's input and latent dtype. The graph, architecture, grid and compute limits are the same.
- DeKegel-RF uses the complete human protein-homology Compara release 116 file, the pinned Hub gene-symbol mapping and the human CORUM export. The asset tool keeps within-species and other human paralogs, averages the identity percentages for the two directions and keeps the largest identity for duplicate unordered symbol keys. It records source hashes. No fitted predictions informed these choices.
- The locked runner checks the signed-off code hashes, amendment hashes, exact lab and unit roster, and unique pair keys. It records an exclusive timestamped attempt before running the roster. A failed worker has its own receipt. The attempt cannot silently restart in the same output directory.

The original protocol, roster amendment and their receipts remain the reference for the experiment design. The diagnostics use the shipped development data. No test score informed these changes.
