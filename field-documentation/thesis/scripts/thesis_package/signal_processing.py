"""RSSI signal preprocessing primitives (Truncated Mean Filtering / TM20)."""

from __future__ import annotations

import math
from typing import Iterable

import numpy as np


def truncated_mean(values: Iterable[float], alpha: float = 0.20) -> float:
    """Symmetric alpha-trimmed mean (Bab III Subbab 3.3.3; Iannizzotto et al., 2022).

    Sorts the window samples and discards k = ceil(alpha * n) observations from
    each tail. Falls back to the arithmetic mean when 2 * k >= n.
    """
    arr = np.sort(np.asarray(list(values), dtype=float))
    n = len(arr)
    if n == 0:
        return float("nan")
    k = math.ceil(alpha * n)
    if 2 * k >= n:
        return float(np.mean(arr))
    return float(np.mean(arr[k : n - k]))
