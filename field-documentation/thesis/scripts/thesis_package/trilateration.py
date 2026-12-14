"""Closed-form 2D Linear Least Squares (LLS) trilateration and geometric residual."""

from __future__ import annotations

import math

import numpy as np

from .config import ANCHORS_2D


def solve_2d_lls(d_xy: list[float]) -> tuple[float, float]:
    """Closed-form 2D LLS trilateration A * p = b referenced to Anchor 1 (Jo & Kim, 2018)."""
    x1, y1 = ANCHORS_2D[1]
    r1 = d_xy[0]
    a_rows, b_rows = [], []
    for port, ri in [(2, d_xy[1]), (3, d_xy[2])]:
        xi, yi = ANCHORS_2D[port]
        a_rows.append([2.0 * (xi - x1), 2.0 * (yi - y1)])
        b_rows.append(r1**2 - ri**2 + xi**2 - x1**2 + yi**2 - y1**2)
    sol, *_ = np.linalg.lstsq(np.asarray(a_rows, float), np.asarray(b_rows, float), rcond=None)
    return float(sol[0]), float(sol[1])


def geom_residual_2d(xh: float, yh: float, d_xy: list[float]) -> float:
    """Nonlinear geometric consistency residual sqrt(f(x, y)) for chi-square fallback gating."""
    return math.sqrt(
        sum((math.hypot(xh - ANCHORS_2D[p][0], yh - ANCHORS_2D[p][1]) - d_xy[p - 1]) ** 2 for p in (1, 2, 3))
    )
