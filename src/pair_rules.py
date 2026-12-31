# SPDX-License-Identifier: Apache-2.0
"""Shared pair-order-independent benchmark rules."""
from .numerical_env import pin_threads

pin_threads()

import numpy as np


def max_abs(a, b):
    """Pick the larger magnitude, averaging exact ties elementwise."""
    abs_a, abs_b = np.abs(a), np.abs(b)
    tied = np.where((a == b) & (np.signbit(a) == np.signbit(b)), a, 0.0)
    return np.where(abs_a == abs_b, tied, np.where(abs_a > abs_b, a, b))
