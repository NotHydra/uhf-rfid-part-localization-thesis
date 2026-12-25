"""1D calibration window extraction, combination-search assembly, d_3D vs d_xy audit, and radial evaluation."""

from __future__ import annotations

import math

import numpy as np

from .combination_search import run_combination_search_for_antenna
from .config import (
    FRIIS_CABLE_LOSS_ONE_WAY_DB,
    FRIIS_FREQ_HZ,
    FRIIS_GR_DBI,
    FRIIS_GT_METAL_DBI,
    FRIIS_LOSS_FACTOR_METAL,
    FRIIS_POL_LOSS_ONE_WAY_DB,
    FRIIS_PT_DBM,
)
from .io_utils import parse_ts
from .ldpl import compute_friis_two_way_backscatter_dbm, fit_raw_pooled_ldpl, invert_3d_ldpl, ldpl_eq_str
from .signal_processing import truncated_mean

ModelRegistry = list[tuple[str, str, dict[int, tuple[float, float]]]]


def extract_calibration_windows(
    rows: list[dict[str, str]],
    windows: list[tuple[float, str, str]],
    port: int,
    dh: float,
    ant: str,
    date_s: str,
) -> tuple[list[float], list[np.ndarray], list[dict]]:
    """Slice raw telemetry into clean per-distance calibration windows and build CSV 01 rows."""
    d_xy_list: list[float] = []
    samples_list: list[np.ndarray] = []
    win_rows: list[dict] = []
    for dxy, t0, t1 in windows:
        vals = [
            float(r["rssi_dbm"])
            for r in rows
            if int(r["antenna_port"]) == port and t0 <= r["received_at_wita"][:19] <= t1
        ]
        arr = np.asarray(vals, dtype=float)
        dur = (parse_ts(t1) - parse_ts(t0)).total_seconds()
        d3d = math.hypot(dxy, dh)
        d_xy_list.append(dxy)
        samples_list.append(arr)
        win_rows.append(
            {
                "antenna": ant,
                "port": port,
                "date": date_s,
                "d_xy_m": f"{dxy:.2f}",
                "delta_h_m": f"{dh:.2f}",
                "d_3d_m": f"{d3d:.4f}",
                "window_start_wita": t0,
                "window_end_wita": t1,
                "dwell_sec": f"{dur:.0f}",
                "n_samples": len(arr),
                "read_rate_hz": f"{len(arr) / dur:.2f}",
                "raw_mean_dbm": f"{float(np.mean(arr)):.4f}",
                "raw_sd_db": f"{float(np.std(arr, ddof=1)):.4f}",
                "raw_min_dbm": f"{float(np.min(arr)):.2f}",
                "raw_max_dbm": f"{float(np.max(arr)):.2f}",
                "tm20_dbm": f"{truncated_mean(arr, 0.20):.4f}",
            }
        )
    return d_xy_list, samples_list, win_rows


def run_all_antenna_combination_searches(
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
) -> tuple[dict[str, list[dict]], dict[str, dict[str, dict]], list[dict]]:
    """Run exhaustive 2,065-combination 3D-LDPL search across A1-A3 (RAW pooled OLS) and build CSV 02 rows."""
    combos_by_ant: dict[str, list[dict]] = {}
    selected_by_ant: dict[str, dict[str, dict]] = {}
    csv02_rows: list[dict] = []
    for ant in ("A1", "A2", "A3"):
        _, d_xy_all, smp_all, dh = ant_data[ant]
        recs, sel = run_combination_search_for_antenna(ant, d_xy_all, smp_all, dh)
        combos_by_ant[ant] = recs
        selected_by_ant[ant] = sel
        for r in recs:
            csv02_rows.append(
                {
                    "antenna": r["antenna"],
                    "rank_1d_all": r["rank_1d_all"],
                    "k_points": r["k_points"],
                    "distances_xy_m": r["distances_xy_str"],
                    "d_xy_span_m": f"{r['d_xy_span_m']:.2f}",
                    "delta_h_m": f"{r['delta_h_m']:.2f}",
                    "is_all_points": "YES" if r["is_all_points"] else "NO",
                    "is_contiguous": "YES" if r["is_contiguous"] else "NO",
                    "is_prefix_from_1m": "YES" if r["is_prefix_from_1m"] else "NO",
                    "n_samples_raw": r["n_samples_raw"],
                    "rssi0_dbm": f"{r['rssi0_dbm']:.4f}",
                    "n_exp": f"{r['n_exp']:.4f}",
                    "r2_sample": f"{r['r2_sample']:.4f}",
                    "r2_point_mean": f"{r['r2_point_mean']:.4f}",
                    "rmse_sample_db": f"{r['rmse_sample_db']:.4f}",
                    "rmse_point_mean_db": f"{r['rmse_point_mean_db']:.4f}",
                    "positive_decay": "YES" if r["positive_decay"] else "NO",
                    "strictly_monotonic_means": "YES" if r["strictly_monotonic_means"] else "NO",
                    "selection_tags": "|".join(r["selection_tags"]),
                }
            )
    return combos_by_ant, selected_by_ant, csv02_rows


def build_selected_models_dxy_audit(
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> list[dict]:
    """Audit selected 1D empirical models on d_3D vs d_xy sensitivity (CSV 03: 2 empirical models x 3 antennas)."""
    csv03_rows: list[dict] = []
    spec_csv03 = [
        ("RAW_POOLED_OLS", "ALL_RAW"),
        ("RAW_POOLED_OLS", "BEST_COMB_K4"),
    ]
    for ant in ("A1", "A2", "A3"):
        _, d_xy_all, smp_all, dh = ant_data[ant]
        sel = selected_by_ant[ant]
        for cal_method, tag in spec_csv03:
            rec = sel[tag]
            idxs = rec["indices"]
            dxy_sub = [d_xy_all[i] for i in idxs]
            smp_sub = [smp_all[i] for i in idxs]
            fit_2d = fit_raw_pooled_ldpl(dxy_sub, smp_sub)
            r0_d3d, n_d3d = rec["rssi0_dbm"], rec["n_exp"]
            r2_smp_d3d, r2_pt_d3d, rmse_smp_d3d = rec["r2_sample"], rec["r2_point_mean"], rec["rmse_sample_db"]
            r2_smp_dxy = fit_2d["r2_sample"]
            n_shift_pct = (fit_2d["n_exp"] - n_d3d) / n_d3d * 100.0 if abs(n_d3d) > 1e-9 else float("nan")
            csv03_rows.append(
                {
                    "antenna": ant,
                    "calibration_method": cal_method,
                    "selection_category": tag,
                    "k_points": rec["k_points"],
                    "distances_xy_m": rec["distances_xy_str"],
                    "n_samples_raw": rec["n_samples_raw"],
                    "delta_h_m": f"{dh:.2f}",
                    "rssi0_d3d_dbm": f"{r0_d3d:.4f}",
                    "n_d3d": f"{n_d3d:.4f}",
                    "r2_smp_d3d": f"{r2_smp_d3d:.4f}",
                    "r2_pt_d3d": f"{r2_pt_d3d:.4f}",
                    "rmse_smp_d3d_db": f"{rmse_smp_d3d:.4f}",
                    "rssi0_dxy_dbm": f"{fit_2d['rssi0']:.4f}",
                    "n_dxy": f"{fit_2d['n_exp']:.4f}",
                    "r2_smp_dxy": f"{r2_smp_dxy:.4f}",
                    "n_shift_dxy_vs_d3d_pct": f"{n_shift_pct:.2f}",
                    "equation_d3d": ldpl_eq_str(r0_d3d, n_d3d),
                }
            )
    return csv03_rows


def build_model_registry(selected_by_ant: dict[str, dict[str, dict]]) -> ModelRegistry:
    """Assemble the 3 core models in progression order: Friis 2-Way Metal Tag, Kalibrasi Penuh, Kalibrasi Terbaik."""
    p1_all, p2_all, p3_all = (
        selected_by_ant["A1"]["ALL_RAW"],
        selected_by_ant["A2"]["ALL_RAW"],
        selected_by_ant["A3"]["ALL_RAW"],
    )
    p1_cb4, p2_cb4, p3_cb4 = (
        selected_by_ant["A1"]["BEST_COMB_K4"],
        selected_by_ant["A2"]["BEST_COMB_K4"],
        selected_by_ant["A3"]["BEST_COMB_K4"],
    )
    friis_params = {
        port: (
            float(
                compute_friis_two_way_backscatter_dbm(
                    1.0,
                    pt_dbm=FRIIS_PT_DBM,
                    gr_dbi=FRIIS_GR_DBI,
                    gt_dbi=FRIIS_GT_METAL_DBI,
                    freq_hz=FRIIS_FREQ_HZ,
                    loss_factor=FRIIS_LOSS_FACTOR_METAL,
                    pol_loss_one_way_db=FRIIS_POL_LOSS_ONE_WAY_DB,
                    cable_loss_one_way_db=FRIIS_CABLE_LOSS_ONE_WAY_DB[port],
                )
            ),
            4.0,
        )
        for port in (1, 2, 3)
    }

    return [
        (
            "FRIIS_METAL_2WAY",
            "Friis Backscatter 2-Arah (Tag Logam, 1/d^4)",
            friis_params,
        ),
        (
            "ALL_RAW",
            "Kalibrasi Penuh (Seluruh Titik)",
            {1: (p1_all["rssi0_dbm"], p1_all["n_exp"]), 2: (p2_all["rssi0_dbm"], p2_all["n_exp"]), 3: (p3_all["rssi0_dbm"], p3_all["n_exp"])},
        ),
        (
            "BEST_COMB_K4_DIRECT",
            "Kalibrasi Terbaik (4 Titik)",
            {1: (p1_cb4["rssi0_dbm"], p1_cb4["n_exp"]), 2: (p2_cb4["rssi0_dbm"], p2_cb4["n_exp"]), 3: (p3_cb4["rssi0_dbm"], p3_cb4["n_exp"])},
        ),
    ]


def evaluate_1d_radial_accuracy(
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    model_registry: ModelRegistry,
) -> list[dict]:
    """Evaluate 1D radial distance inversion accuracy across all 23 calibration windows (TM20 RSSI)."""
    radial_1d_eval: list[dict] = []
    for m_key, m_label, m_params in model_registry:
        errs_xy_all: list[float] = []
        errs_3d_all: list[float] = []
        by_ant_xy: dict[str, list[float]] = {"A1": [], "A2": [], "A3": []}
        clamps_1d = 0
        for ant_name in ("A1", "A2", "A3"):
            port_idx, d_xy_all_ant, smp_all_ant, dh_ant = ant_data[ant_name]
            r0_m, n_m = m_params[port_idx]
            for d_xy_act, smp_pts in zip(d_xy_all_ant, smp_all_ant):
                d_3d_act = math.sqrt(d_xy_act * d_xy_act + dh_ant * dh_ant)
                tm_rssi = truncated_mean(smp_pts, 0.20)
                d_xy_hat, d_3d_hat, is_clamped = invert_3d_ldpl(tm_rssi, r0_m, n_m, dh_ant)
                if is_clamped:
                    clamps_1d += 1
                err_xy = abs(d_xy_hat - d_xy_act)
                err_3d = abs(d_3d_hat - d_3d_act)
                errs_xy_all.append(err_xy)
                errs_3d_all.append(err_3d)
                by_ant_xy[ant_name].append(err_xy)
        radial_1d_eval.append(
            {
                "model_key": m_key,
                "model_label": m_label,
                "mae_xy_a1": float(np.mean(by_ant_xy["A1"])),
                "mae_xy_a2": float(np.mean(by_ant_xy["A2"])),
                "mae_xy_a3": float(np.mean(by_ant_xy["A3"])),
                "mae_xy_all": float(np.mean(errs_xy_all)),
                "rmse_xy_all": float(math.sqrt(np.mean([e * e for e in errs_xy_all]))),
                "mae_3d_all": float(np.mean(errs_3d_all)),
                "clamps": clamps_1d,
                "total_windows": len(errs_xy_all),
            }
        )
    return radial_1d_eval
