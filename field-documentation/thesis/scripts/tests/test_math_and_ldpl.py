"""Unit tests for formatting, signal processing (TM20), and 3D-LDPL math primitives."""

from __future__ import annotations

import math
from datetime import datetime

import numpy as np
import pytest

import generate_thesis_package as gtp


def test_indonesian_number_formatters_and_timestamp_parser() -> None:
    assert gtp.fmt_id(1.3974, 3) == "1,397"
    assert gtp.fmt_id(-73.481, 2) == "-73,48"
    assert gtp.fmt_int_id(2065) == "2.065"
    assert gtp.fmt_int_id(42) == "42"
    assert gtp.parse_ts("2026-12-04 14:10:45+08:00") == datetime(2026, 12, 4, 14, 10, 45)


def test_ldpl_equation_strings_positive_and_negative_slope() -> None:
    assert gtp.ldpl_eq_str(-73.48, 1.113) == "RSSI(d_3D) = -73,48 - 11,13 log10(d_3D)"
    assert gtp.ldpl_eq_str(-73.48, -0.5, var="d_xy") == "RSSI(d_xy) = -73,48 + 5,00 log10(d_xy)"
    assert r"- 11,13\log_{10}(d_{3\mathrm{D}})" in gtp.ldpl_eq_tex(-73.48, 1.113)
    assert r"+ 5,00\log_{10}(d_{3\mathrm{D}})" in gtp.ldpl_eq_tex(-73.48, -0.5)


def test_truncated_mean_edge_cases_and_outlier_rejection() -> None:
    assert math.isnan(gtp.truncated_mean([]))
    # Small sample where 2 * ceil(0.20 * 2) = 2 >= 2 falls back to arithmetic mean
    assert gtp.truncated_mean([10.0, 20.0], alpha=0.20) == pytest.approx(15.0)
    # 5 samples: ceil(0.20 * 5) = 1 trimmed from each tail -> mean([-75, -74, -73]) = -74.0
    samples = [-120.0, -75.0, -74.0, -73.0, -10.0]
    assert gtp.truncated_mean(samples, alpha=0.20) == pytest.approx(-74.0)
    # 10 samples: ceil(0.20 * 10) = 2 trimmed per side -> middle 6 values
    arr = [-99.0, -98.0, -76.0, -75.0, -74.0, -73.0, -72.0, -71.0, -20.0, -10.0]
    assert gtp.truncated_mean(arr, alpha=0.20) == pytest.approx(-73.5)


def test_fit_raw_pooled_and_tm20_ldpl_exact_synthetic_recovery() -> None:
    true_rssi0 = -70.5
    true_n = 1.45
    d_vals = [1.5, 2.0, 2.5, 3.0]
    samples_by_pt = [
        np.full(10, true_rssi0 - 10.0 * true_n * math.log10(d), dtype=float)
        for d in d_vals
    ]

    fit_raw = gtp.fit_raw_pooled_ldpl(d_vals, samples_by_pt)
    assert fit_raw["n_samples"] == 40
    assert fit_raw["rssi0"] == pytest.approx(true_rssi0, abs=1e-9)
    assert fit_raw["n_exp"] == pytest.approx(true_n, abs=1e-9)
    assert fit_raw["r2_sample"] == pytest.approx(1.0, abs=1e-9)
    assert fit_raw["r2_point_mean"] == pytest.approx(1.0, abs=1e-9)
    assert fit_raw["rmse_sample_db"] == pytest.approx(0.0, abs=1e-9)
    assert fit_raw["rmse_point_mean_db"] == pytest.approx(0.0, abs=1e-9)
    assert fit_raw["strictly_monotonic"] is True

    fit_tm = gtp.fit_tm20_point_ldpl(d_vals, samples_by_pt)
    assert fit_tm["n_samples"] == 40
    assert fit_tm["rssi0"] == pytest.approx(true_rssi0, abs=1e-9)
    assert fit_tm["n_exp"] == pytest.approx(true_n, abs=1e-9)
    assert fit_tm["r2_point_tm20"] == pytest.approx(1.0, abs=1e-9)
    assert fit_tm["r2_sample_on_raw"] == pytest.approx(1.0, abs=1e-9)
    assert fit_tm["strictly_monotonic_tm20"] is True


def test_fit_tm20_is_robust_to_extreme_tail_outliers() -> None:
    true_rssi0 = -68.0
    true_n = 1.60
    d_vals = [1.5, 2.0, 2.5, 3.0]
    samples_by_pt = []
    for d in d_vals:
        base = true_rssi0 - 10.0 * true_n * math.log10(d)
        # 8 clean samples + 1 low spike + 1 high spike (trimmed by alpha=0.20 -> k=2)
        arr = np.array([base - 15.0, base - 0.1, base, base, base, base, base, base, base + 0.1, base + 25.0])
        samples_by_pt.append(arr)

    fit_tm = gtp.fit_tm20_point_ldpl(d_vals, samples_by_pt)
    fit_raw = gtp.fit_raw_pooled_ldpl(d_vals, samples_by_pt)
    assert fit_tm["n_exp"] == pytest.approx(true_n, abs=1e-6)
    assert fit_tm["rssi0"] == pytest.approx(true_rssi0, abs=1e-6)
    assert fit_tm["r2_point_tm20"] == pytest.approx(1.0, abs=1e-6)
    # Pooled raw mean is shifted upward by (+25 - 15)/10 = +1.0 dB
    assert fit_raw["rssi0"] == pytest.approx(true_rssi0 + 1.0, abs=1e-6)


def test_invert_3d_ldpl_normal_and_clamped_domain() -> None:
    rssi0 = -70.0
    n_exp = 1.5
    delta_h = 1.20
    # Unclamped: true d_xy = 2.0 -> d_3d = sqrt(4 + 1.44)
    d3d_true = math.hypot(2.0, delta_h)
    rssi = rssi0 - 10.0 * n_exp * math.log10(d3d_true)
    d_xy, d_3d, clamped = gtp.invert_3d_ldpl(rssi, rssi0, n_exp, delta_h=delta_h)
    assert clamped is False
    assert d_3d == pytest.approx(d3d_true, abs=1e-9)
    assert d_xy == pytest.approx(2.0, abs=1e-9)

    # Clamped: RSSI higher than RSSI at d_3d = delta_h forces d_3d < delta_h -> d_xy == 0.0
    strong_rssi = rssi0 + 5.0
    d_xy_c, d_3d_c, clamped_c = gtp.invert_3d_ldpl(strong_rssi, rssi0, n_exp, delta_h=delta_h)
    assert clamped_c is True
    assert d_3d_c < delta_h
    assert d_xy_c == 0.0


def test_friis_two_way_backscatter_decays_40_db_per_decade() -> None:
    p_1m = gtp.compute_friis_two_way_backscatter_dbm(1.0, pt_dbm=30.0, gr_dbi=5.0, gt_dbi=0.0, loss_factor=1.0, pol_loss_one_way_db=3.0, cable_loss_one_way_db=0.0)
    p_10m = gtp.compute_friis_two_way_backscatter_dbm(10.0, pt_dbm=30.0, gr_dbi=5.0, gt_dbi=0.0, loss_factor=1.0, pol_loss_one_way_db=3.0, cable_loss_one_way_db=0.0)
    assert (p_1m - p_10m) == pytest.approx(40.0, abs=1e-9)
    # Halving backscattered transmission loss factor L reduces received power by 3.0103 dB
    p_half_l = gtp.compute_friis_two_way_backscatter_dbm(1.0, pt_dbm=30.0, gr_dbi=5.0, gt_dbi=0.0, loss_factor=0.5, pol_loss_one_way_db=3.0, cable_loss_one_way_db=0.0)
    assert (p_1m - p_half_l) == pytest.approx(10.0 * math.log10(2.0), abs=1e-9)
