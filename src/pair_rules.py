# SPDX-License-Identifier: Apache-2.0
"""Shared pair-order-independent benchmark rules."""
import numpy as np


def max_abs(a, b):
    """Pick the larger magnitude, averaging exact ties elementwise."""
    abs_a, abs_b = np.abs(a), np.abs(b)
    return np.where(abs_a == abs_b, 0.5 * a + 0.5 * b, np.where(abs_a > abs_b, a, b))
