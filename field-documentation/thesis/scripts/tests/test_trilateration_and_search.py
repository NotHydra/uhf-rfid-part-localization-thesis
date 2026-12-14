"""Unit tests for 2D LLS trilateration, geometric residual, and 1D combination search."""

from __future__ import annotations

import math

import numpy as np
import pytest

import generate_thesis_package as gtp


@pytest.mark.parametrize(
    ("true_x", "true_y"),
    [
        (1.50, 5.50),  # inside antenna triangle
        (2.20, 4.80),  # hypotenuse boundary (U05)
        (3.30, 3.70),  # outside triangle (U09)
        (1.10, 5.90),  # near A2 (U01)
    ],
)
def test_solve_2d_lls_and_geom_residual_exact_recovery(true_x: float, true_y: float) -> None:
    d_xy = [
        math.hypot(true_x - gtp.ANCHORS_2D[p][0], true_y - gtp.ANCHORS_2D[p][1])
        for p in (1, 2, 3)
    ]
    xh, yh = gtp.solve_2d_lls(d_xy)
    assert xh == pytest.approx(true_x, abs=1e-9)
    assert yh == pytest.approx(true_y, abs=1e-9)
    assert gtp.geom_residual_2d(xh, yh, d_xy) == pytest.approx(0.0, abs=1e-9)


def test_geom_residual_2d_positive_on_inconsistent_radii() -> None:
    d_xy = [1.0, 1.0, 1.0]  # impossible for L = 3.0 m triangle
    xh, yh = gtp.solve_2d_lls(d_xy)
    res = gtp.geom_residual_2d(xh, yh, d_xy)
    expected = math.sqrt(
        sum(
            (math.hypot(xh - gtp.ANCHORS_2D[p][0], yh - gtp.ANCHORS_2D[p][1]) - 1.0) ** 2
            for p in (1, 2, 3)
        )
    )
    assert res > 0.5
    assert res == pytest.approx(expected, abs=1e-12)


def test_run_combination_search_filters_rebound_and_respects_df_and_positive_decay() -> None:
    # 5 synthetic calibration points: first 4 obey clean LDPL, 5th rebounds upward (constructive reflection)
    delta_h = 1.20
    d_xy_all = [1.0, 1.5, 2.0, 2.5, 3.5]
    rng = np.random.default_rng(123)
    samples_all = []
    for dxy in d_xy_all[:4]:
        d3d = math.hypot(dxy, delta_h)
        mu = -69.0 - 16.0 * math.log10(d3d)
        samples_all.append(mu + rng.normal(0.0, 0.15, size=30))
    # Strong upward rebound at 3.5 m
    samples_all.append(-66.0 + rng.normal(0.0, 0.15, size=30))

    records, selected = gtp.run_combination_search_for_antenna("A3", d_xy_all, samples_all, delta_h)

    # C(5,3) + C(5,4) + C(5,5) = 10 + 5 + 1 = 16
    assert len(records) == 16
    assert set(selected.keys()) == {
        "ALL_RAW",
        "BEST_COMB_K4",
        "BEST_COMB_K3",
        "ALL_TM20",
        "BEST_COMB_K4_TM20",
        "BEST_COMB_K3_TM20",
    }
    # Best df >= 2 (k >= 4) subset must exclude the rebounding 5th point (index 4)
    assert selected["BEST_COMB_K4"]["indices"] == (0, 1, 2, 3)
    assert selected["BEST_COMB_K4_TM20"]["indices"] == (0, 1, 2, 3)
    assert selected["BEST_COMB_K4"]["positive_decay"] is True
    assert selected["BEST_COMB_K4"]["r2_sample"] > selected["ALL_RAW"]["r2_sample"]
    # Ranks must be dense 1..16
    assert sorted(r["rank_1d_all"] for r in records) == list(range(1, 17))
    assert sorted(r["rank_1d_tm20"] for r in records) == list(range(1, 17))
