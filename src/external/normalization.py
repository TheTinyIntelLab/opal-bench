"""Independent normalization for new count-based screen rebuilds."""

import numpy as np


def independent_log_fold_change(initial, final, reference):
    """Use only single and control constructs to compute per-replicate size factors."""
    initial, final = np.asarray(initial, dtype=float), np.asarray(final, dtype=float)
    reference = np.asarray(reference, dtype=bool)
    if initial.ndim != 2 or final.ndim != 2 or initial.shape[0] != final.shape[0] or reference.shape != (len(initial),):
        raise ValueError("Expected construct-by-replicate counts and a reference mask")
    if any(not np.isfinite(counts).all() or (counts < 0).any() for counts in (initial, final)):
        raise ValueError("Counts must be finite and nonnegative")
    totals_initial = initial[reference].sum(axis=0)
    totals_final = final[reference].sum(axis=0)
    if (totals_initial <= 0).any() or (totals_final <= 0).any():
        raise ValueError("Each replicate needs positive single/control coverage")
    cpm_initial = (initial / totals_initial * 1e6).mean(axis=1)
    cpm_final = (final / totals_final * 1e6).mean(axis=1)
    return np.log2((cpm_final + 1) / (cpm_initial + 1))
