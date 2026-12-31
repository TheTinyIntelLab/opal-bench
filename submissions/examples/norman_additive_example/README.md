<!-- SPDX-License-Identifier: GPL-3.0-only -->
# Norman additive submission example

Run `python -m submissions.validate_submission submissions/examples/norman_additive_example` from the repository root. The adapter sums the two synthetic single-perturbation vectors and learns no parameters. `receipt_example.json` records a local synthetic measurement. The footprint uses process CPU time over the five tiny fit and prediction calls and the local process's peak working set. Both operations completed below the process timer's resolution on the measurement host. It contains no sealed outcome and carries no leaderboard eligibility.
