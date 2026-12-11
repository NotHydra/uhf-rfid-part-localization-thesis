#!/usr/bin/env python3
"""Reproducible Thesis Empirical Package Generator (field-documentation/thesis/).

Strictly read-only on immutable Setup v2 datasets (campaigns/02-revised-v2/datasets/):
  - Zero Machine Learning, zero passive reference tags, zero data leakage (U01-U09 held out).
  - Canonical 3D-LDPL (d_3D = sqrt(d_xy^2 + dh^2)) calibrated via both raw pooled samples
    (RAW_POOLED_OLS) and Bab III Subbab 3.3.3 20% truncated-mean per-distance OLS (TM20_POINT_OLS).
  - Exhaustive 1D calibration-point subset combination search across all k >= 3 subsets
    (A1: 1,981; A2: 42; A3: 42; total = 2,065 combinations), strictly ranked on 1D fit metrics
    independently for RAW_POOLED_OLS and TM20_POINT_OLS (Opsi A: n_i > 0, highest R^2_smp,
    lowest sigma_smp on df >= 2, zero U01-U09 data leakage).
  - Strictly canonical closed-form LLS_2D trilateration (Jo & Kim, 2018) with chi-square
    calibrated geometric residual fallback sqrt(f(x,y)) > 2.26 m (sigma_d * sqrt(chi2_{0.999,1})
    with sigma_d = 0.687 m from 23 1D calibration windows, df = 1, alpha = 0.001; Stefanoni et al.,
    2025; Olawoye & Gross, 2026) on the 3x3 grid (U01-U09), evaluating all 4 empirical models (ALL_RAW, BEST_COMB_K4_DIRECT, ALL_TM20, BEST_COMB_K4_TM20)
    plus Free-Space 1-Way (n = 2.0) and 2-Way Backscatter (gamma = 4.0) baselines.

Outputs under field-documentation/thesis/:
  - results/01_calibration_windows_summary.csv
  - results/02_ldpl_combination_search_all.csv
  - results/03_ldpl_selected_models_and_dxy_audit.csv
  - results/04_grid_u01_u09_2d_lls_settled.csv
  - results/05_grid_u01_u09_sliding_window.csv
  - charts/timelines/          (6 PNGs: A1-A3 cal + A1-A3 2D grid)
  - charts/ldpl-1d/            (6 PNGs: A1-A3 curves + combinations + n=2/gamma=4 + RAW vs TM20)
  - charts/grid-2d-summary/    (6 PNGs: 2x3 vector map + per-point error + zone error + 12-var TERKINI + BEST_RAW precision + fallback)

Dependencies: Python stdlib + numpy + matplotlib (zero pandas, zero scipy).
"""

from __future__ import annotations

import argparse
import csv
import itertools
import math
import re
from datetime import datetime
from pathlib import Path
from typing import Iterable

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, MultipleLocator
import numpy as np

# ---------------------------------------------------------------------------
# Paths & Locked Physical Setup v2 Constants
# ---------------------------------------------------------------------------
THESIS_FD_ROOT = Path(__file__).resolve().parent.parent
FIELD_ROOT = THESIS_FD_ROOT.parent
V2_DATASETS = FIELD_ROOT / "campaigns" / "02-revised-v2" / "datasets"
RESULTS_DIR = THESIS_FD_ROOT / "results"
CHARTS_DIR = THESIS_FD_ROOT / "charts"
REPORTS_DIR = THESIS_FD_ROOT / "reports"

CSV_DAY1 = V2_DATASETS / "raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv"
CSV_DAY2 = V2_DATASETS / "raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv"
TAG05_EPC = "E280689400004035E34544F1"

ANCHORS_2D = {
    1: (0.70, 3.30),
    2: (0.70, 6.30),
    3: (3.70, 6.30),
}
BAY_XMIN, BAY_XMAX = 0.00, 13.00
BAY_YMIN, BAY_YMAX = 0.00, 7.00
OBS_XMIN, OBS_XMAX = 0.70, 3.70
OBS_YMIN, OBS_YMAX = 3.30, 6.30
DH_DAY1 = 1.25  # z_ant = 1.45 m, Day-1 steel part z_tag ~= 0.20 m
DH_DAY2 = 1.20  # z_ant = 1.45 m, Day-2 replacement steel part z_tag ~= 0.25 m
EPS_MAX = 2.26  # sigma_d * sqrt(chi^2_{0.999, df=1}) = 0.6872 * 3.2905 = 2.261 m (zero-leakage 1D)
M_MIN = 5
DPI = 200

A1_DAY1_WINDOWS = [
    (1.00, "2026-12-04 14:10:45", "2026-12-04 14:12:00"),
    (1.25, "2026-12-04 14:06:30", "2026-12-04 14:08:30"),
    (1.50, "2026-12-04 14:13:30", "2026-12-04 14:15:20"),
    (1.75, "2026-12-04 14:16:45", "2026-12-04 14:18:15"),
    (2.00, "2026-12-04 14:22:00", "2026-12-04 14:23:10"),
    (2.25, "2026-12-04 14:24:15", "2026-12-04 14:25:30"),
    (2.50, "2026-12-04 14:27:45", "2026-12-04 14:28:55"),
    (2.75, "2026-12-04 14:31:00", "2026-12-04 14:33:15"),
    (3.00, "2026-12-04 14:34:30", "2026-12-04 14:37:30"),
    (3.25, "2026-12-04 14:38:15", "2026-12-04 14:39:40"),
    (3.50, "2026-12-04 14:40:45", "2026-12-04 14:43:00"),
]

A2_DAY1_WINDOWS = [
    (1.00, "2026-12-04 16:19:45", "2026-12-04 16:21:15"),
    (1.50, "2026-12-04 16:23:15", "2026-12-04 16:24:30"),
    (2.00, "2026-12-04 16:26:30", "2026-12-04 16:27:55"),
    (2.50, "2026-12-04 16:33:15", "2026-12-04 16:34:30"),
    (2.75, "2026-12-04 16:40:00", "2026-12-04 16:41:25"),
    (3.00, "2026-12-04 16:36:15", "2026-12-04 16:37:30"),
]

A3_DAY2_WINDOWS = [
    (1.00, "2026-12-07 13:33:30", "2026-12-07 13:34:55"),
    (1.50, "2026-12-07 13:35:30", "2026-12-07 13:36:44"),
    (2.00, "2026-12-07 13:38:00", "2026-12-07 13:39:25"),
    (2.50, "2026-12-07 14:05:15", "2026-12-07 14:06:25"),
    (3.00, "2026-12-07 14:08:50", "2026-12-07 14:10:05"),
    (3.50, "2026-12-07 14:11:15", "2026-12-07 14:12:45"),
]

U_GRID = [
    ("U01", (1.10, 5.90), "2026-12-07 15:15:30", "2026-12-07 15:18:15", "inside", 7, "Tetap (sama dengan U02)"),
    ("U02", (2.20, 5.90), "2026-12-07 15:10:45", "2026-12-07 15:13:25", "inside", 6, "Antara A2-A3 (condong A3)"),
    ("U03", (3.30, 5.90), "2026-12-07 15:02:45", "2026-12-07 15:06:30", "boundary", 5, "Menghadap A1 (+15-20 deg kiri)"),
    ("U04", (1.10, 4.80), "2026-12-07 15:20:15", "2026-12-07 15:23:15", "inside", 8, "Antara A1-A2 (condong A2)"),
    ("U05", (2.20, 4.80), "2026-12-07 15:26:00", "2026-12-07 15:28:45", "boundary", 9, "Tetap (sama dengan U04)"),
    ("U06", (3.30, 4.80), "2026-12-07 14:56:15", "2026-12-07 14:59:10", "outside", 4, "Antara A2-A3 (condong A2)"),
    ("U07", (1.10, 3.70), "2026-12-07 14:33:15", "2026-12-07 14:34:55", "boundary", 1, "Dibalik 180 deg (condong A1)"),
    ("U08", (2.20, 3.70), "2026-12-07 14:39:15", "2026-12-07 14:41:50", "outside", 2, "Tetap (sama dengan U07)"),
    ("U09", (3.30, 3.70), "2026-12-07 14:49:00", "2026-12-07 14:51:55", "outside", 3, "Tetap (sama dengan U07)"),
]

PORT_COLORS = {1: "#0284c7", 2: "#dc2626", 3: "#16a34a"}
PORT_NAMES = {1: "Antena 1", 2: "Antena 2", 3: "Antena 3"}

# Palette for 1D & 2D models
C_NAVY = "#0f172a"
C_SLATE = "#475569"
C_BORDER = "#cbd5e1"
C_BEST = "#059669"      # Emerald: Kalibrasi Terbaik (Tanpa Pre-Proc RAW)
C_TM20_BEST = "#0284c7" # Sky blue: Kalibrasi Terbaik (Pre-Proc TM20)
C_ALL = "#dc2626"       # Crimson: Kalibrasi Penuh (Tanpa Pre-Proc RAW)
C_TM20_ALL = "#db2777"  # Rose/Magenta: Kalibrasi Penuh (Pre-Proc TM20)
C_N2 = "#d97706"        # Amber: Free-space 1-way n = 2.0
C_G4 = "#7c3aed"        # Purple: Free-space 2-way backscatter gamma = 4.0


# ---------------------------------------------------------------------------
# Helpers & Math Primitives
# ---------------------------------------------------------------------------
def fmt_id(val: float, dec: int = 2) -> str:
    return f"{val:.{dec}f}".replace(".", ",")


def fmt_int_id(val: int) -> str:
    return f"{val:,}".replace(",", ".")


def parse_ts(s: str) -> datetime:
    return datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S")


def truncated_mean(values: Iterable[float], alpha: float = 0.20) -> float:
    arr = np.sort(np.asarray(list(values), dtype=float))
    n = len(arr)
    if n == 0:
        return float("nan")
    k = math.ceil(alpha * n)
    if 2 * k >= n:
        return float(np.mean(arr))
    return float(np.mean(arr[k : n - k]))


def load_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return [r for r in csv.DictReader(f) if r.get("epc", "").strip() == TAG05_EPC]


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow(r)


def configure_mpl() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 9.3,
            "axes.titlesize": 10.6,
            "axes.titleweight": "bold",
            "axes.labelsize": 9.6,
            "axes.labelweight": "bold",
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
            "legend.fontsize": 8.0,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.25,
            "grid.linestyle": "--",
            "figure.facecolor": "white",
            "axes.facecolor": "#fcfcfd",
        }
    )


def id_comma_formatter(dec: int = 1) -> FuncFormatter:
    return FuncFormatter(lambda x, _pos: f"{x:.{dec}f}".replace(".", ","))


def fit_raw_pooled_ldpl(
    d_vals: list[float],
    samples_by_pt: list[np.ndarray],
) -> dict[str, float]:
    """Unweighted pooled raw-RSSI OLS fit: RSSI(d) = rssi0 - 10 * n * log10(d)."""
    x_pts = np.log10(np.asarray(d_vals, dtype=float))
    y_means = np.asarray([float(np.mean(arr)) for arr in samples_by_pt], dtype=float)
    x_all = np.concatenate([np.full(len(arr), xp, dtype=float) for xp, arr in zip(x_pts, samples_by_pt)])
    y_all = np.concatenate(samples_by_pt)

    slope, intercept = np.polyfit(x_all, y_all, 1)
    n_exp = float(-slope / 10.0)
    rssi0 = float(intercept)

    yhat_all = rssi0 - 10.0 * n_exp * x_all
    yhat_pts = rssi0 - 10.0 * n_exp * x_pts

    ss_res_all = float(np.sum((y_all - yhat_all) ** 2))
    ss_tot_all = float(np.sum((y_all - np.mean(y_all)) ** 2))
    r2_smp = 1.0 - ss_res_all / ss_tot_all if ss_tot_all > 0 else 0.0
    rmse_smp = math.sqrt(ss_res_all / max(1, len(y_all) - 2))

    ss_res_pt = float(np.sum((y_means - yhat_pts) ** 2))
    ss_tot_pt = float(np.sum((y_means - np.mean(y_means)) ** 2))
    r2_pt = 1.0 - ss_res_pt / ss_tot_pt if ss_tot_pt > 0 else 0.0
    rmse_pt = math.sqrt(ss_res_pt / max(1, len(y_means) - 2))

    strictly_mono = all(y_means[i + 1] <= y_means[i] for i in range(len(y_means) - 1))
    return {
        "n_samples": int(len(y_all)),
        "rssi0": rssi0,
        "n_exp": n_exp,
        "r2_sample": r2_smp,
        "r2_point_mean": r2_pt,
        "rmse_sample_db": rmse_smp,
        "rmse_point_mean_db": rmse_pt,
        "strictly_monotonic": strictly_mono,
    }


def fit_tm20_point_ldpl(
    d_vals: list[float],
    samples_by_pt: list[np.ndarray],
) -> dict[str, float]:
    """Bab III Subbab 3.3.3 preprocessing OLS: 20% truncated mean per distance point, then OLS over k points."""
    x_pts = np.log10(np.asarray(d_vals, dtype=float))
    y_tm = np.asarray([truncated_mean(arr, 0.20) for arr in samples_by_pt], dtype=float)
    x_all = np.concatenate([np.full(len(arr), xp, dtype=float) for xp, arr in zip(x_pts, samples_by_pt)])
    y_all = np.concatenate(samples_by_pt)

    slope, intercept = np.polyfit(x_pts, y_tm, 1)
    n_exp = float(-slope / 10.0)
    rssi0 = float(intercept)

    yhat_pts = rssi0 - 10.0 * n_exp * x_pts
    ss_res_pt = float(np.sum((y_tm - yhat_pts) ** 2))
    ss_tot_pt = float(np.sum((y_tm - np.mean(y_tm)) ** 2))
    r2_pt = 1.0 - ss_res_pt / ss_tot_pt if ss_tot_pt > 0 else 0.0
    rmse_pt = math.sqrt(ss_res_pt / max(1, len(y_tm) - 2))

    yhat_all = rssi0 - 10.0 * n_exp * x_all
    ss_res_all = float(np.sum((y_all - yhat_all) ** 2))
    ss_tot_all = float(np.sum((y_all - np.mean(y_all)) ** 2))
    r2_smp_raw = 1.0 - ss_res_all / ss_tot_all if ss_tot_all > 0 else 0.0
    rmse_smp_raw = math.sqrt(ss_res_all / max(1, len(y_all) - 2))

    strictly_mono_tm = all(y_tm[i + 1] <= y_tm[i] for i in range(len(y_tm) - 1))
    return {
        "n_samples": int(len(y_all)),
        "rssi0": rssi0,
        "n_exp": n_exp,
        "r2_point_tm20": r2_pt,
        "rmse_point_tm20_db": rmse_pt,
        "r2_sample_on_raw": r2_smp_raw,
        "rmse_sample_on_raw_db": rmse_smp_raw,
        "strictly_monotonic_tm20": strictly_mono_tm,
    }


def invert_3d_ldpl(rssi: float, rssi0: float, n_exp: float, delta_h: float = DH_DAY2) -> tuple[float, float, bool]:
    d3d = 10.0 ** ((rssi0 - rssi) / (10.0 * n_exp))
    clamped = d3d < delta_h
    d_xy = math.sqrt(max(0.0, d3d * d3d - delta_h * delta_h))
    return d_xy, d3d, clamped


def solve_2d_lls(d_xy: list[float]) -> tuple[float, float]:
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
    return math.sqrt(
        sum((math.hypot(xh - ANCHORS_2D[p][0], yh - ANCHORS_2D[p][1]) - d_xy[p - 1]) ** 2 for p in (1, 2, 3))
    )


def ldpl_eq_str(rssi0: float, n_exp: float, var: str = "d_3D") -> str:
    coef = 10.0 * n_exp
    if coef >= 0:
        return f"RSSI({var}) = {fmt_id(rssi0, 2)} - {fmt_id(coef, 2)} log10({var})"
    return f"RSSI({var}) = {fmt_id(rssi0, 2)} + {fmt_id(abs(coef), 2)} log10({var})"


def ldpl_eq_tex(rssi0: float, n_exp: float) -> str:
    coef = 10.0 * n_exp
    if coef >= 0:
        return rf"$\mathrm{{RSSI}} = {fmt_id(rssi0, 2)} - {fmt_id(coef, 2)}\log_{{10}}(d_{{3\mathrm{{D}}}})$"
    return rf"$\mathrm{{RSSI}} = {fmt_id(rssi0, 2)} + {fmt_id(abs(coef), 2)}\log_{{10}}(d_{{3\mathrm{{D}}}})$"


# ---------------------------------------------------------------------------
# Subset Combination Search & Zero-Leakage 1D Selection
# ---------------------------------------------------------------------------
def run_combination_search_for_antenna(
    ant_label: str,
    d_xy_all: list[float],
    samples_all: list[np.ndarray],
    delta_h: float,
) -> tuple[list[dict], dict[str, dict]]:
    """Exhaustive 3D-LDPL search over all k >= 3 combinations for both RAW_POOLED_OLS and TM20_POINT_OLS."""
    m = len(d_xy_all)
    d_3d_all = [math.hypot(d, delta_h) for d in d_xy_all]

    records: list[dict] = []
    for k in range(3, m + 1):
        for idxs in itertools.combinations(range(m), k):
            dxy_sub = [d_xy_all[i] for i in idxs]
            d3d_sub = [d_3d_all[i] for i in idxs]
            smp_sub = [samples_all[i] for i in idxs]
            fit = fit_raw_pooled_ldpl(d3d_sub, smp_sub)
            fit_tm = fit_tm20_point_ldpl(d3d_sub, smp_sub)

            is_all = k == m
            is_contig = all(idxs[j + 1] == idxs[j] + 1 for j in range(k - 1))
            is_prefix_1m = is_contig and idxs[0] == 0
            span = dxy_sub[-1] - dxy_sub[0]

            pos_decay = fit["n_exp"] > 0.0
            pos_decay_tm = fit_tm["n_exp"] > 0.0

            records.append(
                {
                    "antenna": ant_label,
                    "indices": idxs,
                    "k_points": k,
                    "distances_xy_str": ";".join(f"{d:.2f}" for d in dxy_sub),
                    "distances_xy_id": ", ".join(fmt_id(d, 2) for d in dxy_sub),
                    "d_xy_min_m": dxy_sub[0],
                    "d_xy_max_m": dxy_sub[-1],
                    "d_xy_span_m": span,
                    "delta_h_m": delta_h,
                    "is_all_points": is_all,
                    "is_contiguous": is_contig,
                    "is_prefix_from_1m": is_prefix_1m,
                    "n_samples_raw": fit["n_samples"],
                    "rssi0_dbm": fit["rssi0"],
                    "n_exp": fit["n_exp"],
                    "r2_sample": fit["r2_sample"],
                    "r2_point_mean": fit["r2_point_mean"],
                    "rmse_sample_db": fit["rmse_sample_db"],
                    "rmse_point_mean_db": fit["rmse_point_mean_db"],
                    "positive_decay": pos_decay,
                    "strictly_monotonic_means": fit["strictly_monotonic"],
                    "rssi0_tm20_dbm": fit_tm["rssi0"],
                    "n_exp_tm20": fit_tm["n_exp"],
                    "r2_point_tm20": fit_tm["r2_point_tm20"],
                    "rmse_point_tm20_db": fit_tm["rmse_point_tm20_db"],
                    "r2_sample_tm20_on_raw": fit_tm["r2_sample_on_raw"],
                    "rmse_sample_tm20_on_raw_db": fit_tm["rmse_sample_on_raw_db"],
                    "positive_decay_tm20": pos_decay_tm,
                    "strictly_monotonic_tm20": fit_tm["strictly_monotonic_tm20"],
                    "selection_tags": [],
                    "selection_tags_tm20": [],
                }
            )

    def rank_key_1d(r: dict) -> tuple:
        # Pure 1D zero-leakage OLS ranking backed by Gold Open Access literature:
        # 1. Physical attenuation monotonicity n_i > 0 (Pereira, 2025)
        # 2. Highest sample-level R^2 (Chicco et al., 2021)
        # 3. Lowest sample-level residual RMSE sigma (secondary OLS goodness-of-fit)
        return (
            1 if r["positive_decay"] else 0,
            round(r["r2_sample"], 6),
            -round(r["rmse_sample_db"], 6),
        )

    def rank_key_tm20(r: dict) -> tuple:
        # Option A: Identical Gold Open Access 1D zero-leakage criterion evaluated on raw sample residuals
        return (
            1 if r["positive_decay_tm20"] else 0,
            round(r["r2_sample_tm20_on_raw"], 6),
            -round(r["rmse_sample_tm20_on_raw_db"], 6),
        )

    # Sort all records by TM20 rank descending first to assign rank_1d_tm20 cleanly
    records_tm_sorted = sorted(records, key=rank_key_tm20, reverse=True)
    for rank_idx, rec in enumerate(records_tm_sorted, 1):
        rec["rank_1d_tm20"] = rank_idx

    # Sort all records by RAW 1D rank descending to assign rank_1d_all
    records.sort(key=rank_key_1d, reverse=True)
    for rank_idx, rec in enumerate(records, 1):
        rec["rank_1d_all"] = rank_idx

    # Select canonical zero-leakage representatives (RAW_POOLED_OLS & TM20_POINT_OLS)
    all_raw = next(r for r in records if r["is_all_points"])

    comb_k4 = [r for r in records if r["k_points"] - 2 >= 2]
    best_comb_k4 = max(comb_k4, key=rank_key_1d)
    best_comb_k3 = records[0]  # #1 overall across k >= 3

    best_comb_k4_tm20 = max(comb_k4, key=rank_key_tm20)
    best_comb_k3_tm20 = records_tm_sorted[0]

    selected_raw_tags = {
        "ALL_RAW": all_raw,
        "BEST_COMB_K4": best_comb_k4,
        "BEST_COMB_K3": best_comb_k3,
    }
    for tag, rec in selected_raw_tags.items():
        rec["selection_tags"].append(tag)

    selected_tm20_tags = {
        "ALL_TM20": all_raw,
        "BEST_COMB_K4_TM20": best_comb_k4_tm20,
        "BEST_COMB_K3_TM20": best_comb_k3_tm20,
    }
    for tag, rec in selected_tm20_tags.items():
        rec["selection_tags_tm20"].append(tag)

    selected = {**selected_raw_tags, **selected_tm20_tags}
    return records, selected


# ---------------------------------------------------------------------------
# Chart Generators
# ---------------------------------------------------------------------------
def plot_calibration_timeline(
    out_path: Path,
    ant_port: int,
    session_title: str,
    rows: list[dict[str, str]],
    windows: list[tuple[float, str, str]],
    t_min_str: str,
    t_max_str: str,
    extra_annotation: tuple[str, str, str] | None = None,
) -> None:
    """Plot full chronological raw RSSI timeline for an antenna's calibration session."""
    fig, ax = plt.subplots(figsize=(13.4, 5.6))
    color = PORT_COLORS[ant_port]

    ts_list: list[datetime] = []
    rssi_list: list[float] = []
    for r in rows:
        ts_s = r["received_at_wita"][:19]
        if int(r["antenna_port"]) == ant_port and t_min_str <= ts_s <= t_max_str:
            ts_list.append(parse_ts(ts_s))
            rssi_list.append(float(r["rssi_dbm"]))

    ax.scatter(
        ts_list,
        rssi_list,
        s=9,
        alpha=0.35,
        color=color,
        edgecolors="none",
        rasterized=True,
        label=f"Sampel RSSI Mentah {PORT_NAMES[ant_port]} (N = {fmt_int_id(len(rssi_list))})",
        zorder=2,
    )

    data_min, data_max = min(rssi_list), max(rssi_list)
    span = max(8.0, data_max - data_min)
    head = max(5.4, 0.48 * span)
    tier_gap = 0.48 * head
    y_min = data_min - 2.6
    y_max = data_max + head

    # Sort windows chronologically so shading & stat boxes alternate cleanly across 2 tiers
    win_sorted = sorted(windows, key=lambda w: w[1])
    for idx, (dxy, t0_s, t1_s) in enumerate(win_sorted):
        dt0, dt1 = parse_ts(t0_s), parse_ts(t1_s)
        ax.axvspan(dt0, dt1, facecolor="#dbeafe", edgecolor=C_BORDER, linewidth=0.5, alpha=0.52, zorder=1)
        win_vals = [v for dt, v in zip(ts_list, rssi_list) if dt0 <= dt <= dt1]
        if win_vals:
            arr_w = np.asarray(win_vals, dtype=float)
            mu = float(np.mean(arr_w))
            sd = float(np.std(arr_w, ddof=1)) if len(arr_w) > 1 else 0.0
            vmin, vmax = float(np.min(arr_w)), float(np.max(arr_w))
            ax.hlines(mu, dt0, dt1, colors=C_NAVY, linewidths=2.0, zorder=4)
            mid_dt = dt0 + (dt1 - dt0) / 2
            y_lbl = y_max - (0.25 if idx % 2 == 0 else (0.25 + tier_gap))
            box_txt = (
                f"{fmt_id(dxy, 2)} m (n = {fmt_int_id(len(arr_w))})\n"
                f"x̄ = {fmt_id(mu, 2)} ± {fmt_id(sd, 2)}\n"
                f"[{fmt_id(vmin, 1)}; {fmt_id(vmax, 1)}]"
            )
            ax.text(
                mid_dt,
                y_lbl,
                box_txt,
                ha="center",
                va="top",
                fontsize=6.3,
                fontweight="bold",
                color=C_NAVY,
                bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor=C_BORDER, alpha=0.94),
                zorder=5,
            )

    if extra_annotation is not None:
        g0_s, g1_s, g_txt = extra_annotation
        dt_g0, dt_g1 = parse_ts(g0_s), parse_ts(g1_s)
        ax.axvspan(dt_g0, dt_g1, color="#fee2e2", alpha=0.55, zorder=1)
        mid_g = dt_g0 + (dt_g1 - dt_g0) / 2
        ax.text(
            mid_g,
            y_max - 0.30,
            g_txt,
            ha="center",
            va="top",
            fontsize=7.6,
            fontweight="bold",
            color="#991b1b",
            bbox=dict(boxstyle="round,pad=0.28", facecolor="#fef2f2", edgecolor="#fca5a5", alpha=0.95),
            zorder=5,
        )

    ax.set_ylim(y_min, y_max + 0.35)
    ax.yaxis.set_major_locator(MultipleLocator(2.0))
    ax.yaxis.set_major_formatter(id_comma_formatter(0))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.set_xlabel("Waktu Pengukuran (WITA)")
    ax.set_ylabel("RSSI Mentah (dBm)")
    ax.set_title(session_title, pad=10)

    handles, labels = ax.get_legend_handles_labels()
    handles.append(Line2D([0], [0], color=C_NAVY, lw=2.0, label="Rata-Rata per Window (x̄ ± SD, [Min; Maks] dBm)"))
    handles.append(mpatches.Patch(facecolor="#dbeafe", edgecolor=C_BORDER, alpha=0.65, label="Window Kalibrasi Bersih Valid"))
    ax.legend(handles=handles, loc="lower left", frameon=True, facecolor="white", framealpha=0.94, ncol=3, fontsize=7.8)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_grid2d_timeline(
    out_path: Path,
    ant_port: int,
    rows_d2: list[dict[str, str]],
) -> None:
    """Plot full chronological raw RSSI timeline for an antenna during Day-2 U01-U09 2D grid."""
    fig, ax = plt.subplots(figsize=(13.4, 5.6))
    color = PORT_COLORS[ant_port]
    t_min_str = "2026-12-07 14:32:00"
    t_max_str = "2026-12-07 15:30:00"

    ts_list: list[datetime] = []
    rssi_list: list[float] = []
    for r in rows_d2:
        ts_s = r["received_at_wita"][:19]
        if int(r["antenna_port"]) == ant_port and t_min_str <= ts_s <= t_max_str:
            ts_list.append(parse_ts(ts_s))
            rssi_list.append(float(r["rssi_dbm"]))

    ax.scatter(
        ts_list,
        rssi_list,
        s=9,
        alpha=0.35,
        color=color,
        edgecolors="none",
        rasterized=True,
        label=f"Sampel RSSI Mentah {PORT_NAMES[ant_port]} (N = {fmt_int_id(len(rssi_list))})",
        zorder=2,
    )

    data_min, data_max = min(rssi_list), max(rssi_list)
    span = max(8.0, data_max - data_min)
    head = max(5.6, 0.48 * span)
    tier_gap = 0.48 * head
    y_min = data_min - 3.8
    y_max = data_max + head

    # Chronological execution order U07 -> U08 -> U09 -> U06 -> U03 -> U02 -> U01 -> U04 -> U05
    grid_chrono = sorted(U_GRID, key=lambda g: g[2])
    for idx, (name, _gt, t0_s, t1_s, _zone, _ord, _ori) in enumerate(grid_chrono):
        dt0, dt1 = parse_ts(t0_s), parse_ts(t1_s)
        ax.axvspan(dt0, dt1, facecolor="#dbeafe", edgecolor=C_BORDER, linewidth=0.5, alpha=0.52, zorder=1)
        win_vals = [v for dt, v in zip(ts_list, rssi_list) if dt0 <= dt <= dt1]
        if win_vals:
            arr_w = np.asarray(win_vals, dtype=float)
            mu = float(np.mean(arr_w))
            sd = float(np.std(arr_w, ddof=1)) if len(arr_w) > 1 else 0.0
            vmin, vmax = float(np.min(arr_w)), float(np.max(arr_w))
            ax.hlines(mu, dt0, dt1, colors=C_NAVY, linewidths=2.0, zorder=4)
            mid_dt = dt0 + (dt1 - dt0) / 2
            y_lbl = y_max - (0.25 if idx % 2 == 0 else (0.25 + tier_gap))
            box_txt = (
                f"{name} (n = {fmt_int_id(len(arr_w))})\n"
                f"x̄ = {fmt_id(mu, 2)} ± {fmt_id(sd, 2)}\n"
                f"[{fmt_id(vmin, 1)}; {fmt_id(vmax, 1)}]"
            )
            ax.text(
                mid_dt,
                y_lbl,
                box_txt,
                ha="center",
                va="top",
                fontsize=6.5,
                fontweight="bold",
                color=C_NAVY,
                bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor=C_BORDER, alpha=0.94),
                zorder=5,
            )

    ax.set_ylim(y_min, y_max + 0.35)
    ax.yaxis.set_major_locator(MultipleLocator(2.0))
    ax.yaxis.set_major_formatter(id_comma_formatter(0))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.set_xlabel("Waktu Pengukuran (WITA)")
    ax.set_ylabel("RSSI Mentah (dBm)")
    ax.set_title(
        f"Timeline RSSI Evaluasi Grid {PORT_NAMES[ant_port]}",
        pad=10,
    )

    handles, _ = ax.get_legend_handles_labels()
    handles.extend(
        [
            Line2D([0], [0], color=C_NAVY, lw=2.0, label="Rata-Rata per Titik (x̄ ± SD, [Min; Maks] dBm)"),
            mpatches.Patch(facecolor="#dbeafe", edgecolor=C_BORDER, alpha=0.65, label="Window Pengujian Bersih Valid"),
        ]
    )
    ax.legend(handles=handles, loc="lower left", frameon=True, facecolor="white", framealpha=0.94, ncol=3, fontsize=7.8)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_ldpl_single_antenna(
    out_path: Path,
    ant_label: str,
    ant_port: int,
    d_xy_all: list[float],
    samples_all: list[np.ndarray],
    delta_h: float,
    selected: dict[str, dict],
) -> None:
    """Plot single-panel canonical 3D-LDPL combining Kalibrasi Penuh & Terbaik (RAW & TM20) on d_3D."""
    d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]
    d_extrap_start = 0.05
    d_axis_max = 3.88

    fit_all_raw = fit_raw_pooled_ldpl(d3d_all, samples_all)
    fit_all_tm = fit_tm20_point_ldpl(d3d_all, samples_all)

    idx_best_raw = selected["BEST_COMB_K4"]["indices"]
    d3d_best_raw = [d3d_all[i] for i in idx_best_raw]
    fit_best_raw = fit_raw_pooled_ldpl(d3d_best_raw, [samples_all[i] for i in idx_best_raw])

    idx_best_tm = selected["BEST_COMB_K4_TM20"]["indices"]
    d3d_best_tm = [d3d_all[i] for i in idx_best_tm]
    fit_best_tm = fit_tm20_point_ldpl(d3d_best_tm, [samples_all[i] for i in idx_best_tm])

    fig, ax = plt.subplots(figsize=(9.8, 5.8))
    rng = np.random.default_rng(42 + ant_port)

    all_x = np.concatenate(
        [np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)]
    )
    all_y = np.concatenate(samples_all)
    ax.scatter(
        all_x,
        all_y,
        s=10,
        alpha=0.18,
        color="#2563eb",
        edgecolors="none",
        rasterized=True,
        label="Sampel RSSI Mentah",
        zorder=2,
    )

    tm_pts = [truncated_mean(arr, 0.20) for arr in samples_all]
    ax.scatter(
        d3d_all,
        tm_pts,
        s=42,
        facecolor="#ffffff",
        edgecolor=C_NAVY,
        linewidth=1.35,
        marker="o",
        label="Titik TM20 (α = 0,20)",
        zorder=7,
    )

    curves = [
        (fit_all_raw, d3d_all[0], d3d_all[-1], C_ALL, "-", 1.9, "Kalibrasi Penuh (RAW)", 4),
        (fit_all_tm, d3d_all[0], d3d_all[-1], C_TM20_ALL, "--", 2.0, "Kalibrasi Penuh (TM20)", 5),
        (fit_best_raw, d3d_best_raw[0], d3d_best_raw[-1], C_BEST, "-", 2.4, "Kalibrasi Terbaik (RAW, 4 Titik)", 6),
        (fit_best_tm, d3d_best_tm[0], d3d_best_tm[-1], C_TM20_BEST, "--", 2.4, "Kalibrasi Terbaik (TM20, 4 Titik)", 6),
    ]

    y_c_min, y_c_max = float("inf"), float("-inf")
    for fobj, d_min_m, d_max_m, col, ls, lw, clbl, zord in curves:
        x_left = np.linspace(d_extrap_start, float(d_min_m), 120)
        y_left = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_left)
        ax.plot(x_left, y_left, color=col, ls=":", lw=1.6, alpha=0.75, zorder=3)

        x_meas = np.linspace(float(d_min_m), float(d_max_m), 180)
        y_meas = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_meas)
        ax.plot(x_meas, y_meas, color=col, ls=ls, lw=lw, label=clbl, zorder=zord)

        y_c_min = min(y_c_min, float(np.min(y_meas)))
        y_c_max = max(y_c_max, float(fobj["rssi0"] - 10.0 * fobj["n_exp"] * math.log10(0.25)), float(np.max(y_meas)))

        if float(d_max_m) < d_axis_max - 1e-6:
            x_right = np.linspace(float(d_max_m), d_axis_max, 100)
            y_right = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_right)
            ax.plot(x_right, y_right, color=col, ls=":", lw=1.6, alpha=0.75, zorder=3)
            y_c_min = min(y_c_min, float(np.min(y_right)))
            y_c_max = max(y_c_max, float(np.max(y_right)))

    ax.axvline(1.0, color="#64748b", ls=":", lw=1.0, alpha=0.65, zorder=1)
    ax.scatter(
        [1.0],
        [fit_best_raw["rssi0"]],
        marker="D",
        s=66,
        facecolor="none",
        edgecolor=C_BEST,
        linewidth=1.7,
        label=r"Titik Referensi $d_0 = 1{,}00$ m",
        zorder=8,
    )

    def _fmt_row(lbl: str, r0: float, n_val: float, r2_val: float, sig_val: float) -> str:
        return (
            f"{lbl}: "
            rf"$\mathrm{{RSSI}}_0 = {fmt_id(r0, 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, "
            rf"$n = {fmt_id(n_val, 3).replace(',', '{,}')}$, "
            rf"$R^2_{{\mathrm{{smp}}}} = {fmt_id(r2_val, 3).replace(',', '{,}')}$, "
            rf"$\sigma = {fmt_id(sig_val, 2).replace(',', '{,}')}\ \mathrm{{dB}}$"
        )

    eq_box = "\n".join(
        [
            _fmt_row("Penuh (RAW)", fit_all_raw["rssi0"], fit_all_raw["n_exp"], fit_all_raw["r2_sample"], fit_all_raw["rmse_sample_db"]),
            _fmt_row("Penuh (TM20)", fit_all_tm["rssi0"], fit_all_tm["n_exp"], fit_all_tm["r2_sample_on_raw"], fit_all_tm["rmse_sample_on_raw_db"]),
            _fmt_row("Terbaik (RAW)", fit_best_raw["rssi0"], fit_best_raw["n_exp"], fit_best_raw["r2_sample"], fit_best_raw["rmse_sample_db"]),
            _fmt_row("Terbaik (TM20)", fit_best_tm["rssi0"], fit_best_tm["n_exp"], fit_best_tm["r2_sample_on_raw"], fit_best_tm["rmse_sample_on_raw_db"]),
        ]
    )
    ax.text(
        0.022,
        0.030,
        eq_box,
        transform=ax.transAxes,
        fontsize=7.3,
        linespacing=1.42,
        color=C_NAVY,
        va="bottom",
        ha="left",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
        zorder=9,
    )

    ax.set_xlim(0.0, 3.88)
    ax.xaxis.set_major_locator(MultipleLocator(0.5))
    ax.xaxis.set_major_formatter(id_comma_formatter(1))
    y_lo = min(float(np.min(all_y)), y_c_min) - 5.2
    y_hi = max(float(np.max(all_y)), y_c_max) + 1.4
    y_span = y_hi - y_lo
    ax.set_ylim(y_lo, y_hi)
    ax.yaxis.set_major_locator(MultipleLocator(2 if y_span <= 17.5 else 4))
    ax.yaxis.set_major_formatter(id_comma_formatter(0))
    ax.set_xlabel(r"Jarak Miring 3D dari Antena, $d_{3\mathrm{D}}$ (m)")
    ax.set_ylabel("RSSI (dBm)")

    handles, labels = ax.get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.935),
        ncol=3,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=7.6,
        markerscale=1.0,
    )
    fig.suptitle(f"Kurva Kalibrasi 3D-LDPL {PORT_NAMES[ant_port]}", fontsize=11.6, fontweight="bold", y=0.982)

    fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.805))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_combination_landscape(
    out_path: Path,
    combos_by_ant: dict[str, list[dict]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """2x3 exhaustive combination search landscape (RAW top, TM20 bottom)."""
    fig, axes = plt.subplots(2, 3, figsize=(14.4, 8.4))
    ant_list = [("A1", "Antena 1"), ("A2", "Antena 2"), ("A3", "Antena 3")]

    row_specs = [
        ("RAW", "n_exp", "r2_sample", "ALL_RAW", C_ALL, "BEST_COMB_K4", C_BEST),
        ("TM20", "n_exp_tm20", "r2_sample_tm20_on_raw", "ALL_TM20", C_TM20_ALL, "BEST_COMB_K4_TM20", C_TM20_BEST),
    ]

    for r_idx, (mode, x_key, y_key, all_tag, c_all, best_tag, c_best) in enumerate(row_specs):
        for c_idx, (ant, title) in enumerate(ant_list):
            ax = axes[r_idx, c_idx]
            recs = combos_by_ant[ant]
            sel = selected_by_ant[ant]
            xs = np.asarray([r[x_key] for r in recs])
            ys = np.asarray([r[y_key] for r in recs])
            ks = np.asarray([r["k_points"] for r in recs])

            sc = ax.scatter(
                xs,
                ys,
                c=ks,
                cmap="viridis",
                s=14 if ant == "A1" else 34,
                alpha=0.45 if ant == "A1" else 0.72,
                edgecolors="none",
                rasterized=(ant == "A1"),
                zorder=2,
            )
            cbar = fig.colorbar(sc, ax=ax, pad=0.02, aspect=24)
            cbar.set_label("Jumlah Titik (k)", fontsize=8.0)
            cbar.set_ticks(list(range(3, 12, 2)) if ant == "A1" else [3, 4, 5, 6])
            cbar.ax.tick_params(labelsize=7.5)

            highlights = [
                (sel[all_tag], c_all, "s", 74),
                (sel[best_tag], c_best, "*", 165),
            ]
            for rec, col, mk, sz in highlights:
                ax.scatter([rec[x_key]], [rec[y_key]], color=col, marker=mk, s=sz, edgecolor=C_NAVY, linewidth=0.9, zorder=6)

            ax.set_title(f"{title} ({mode})", fontsize=9.8, pad=7)
            if r_idx == 1:
                ax.set_xlabel(r"Eksponen Path Loss Empiris 3D-LDPL, $n_i$")
            if c_idx == 0:
                ax.set_ylabel(r"Koefisien Determinasi Sampel Mentah, $R^2_{\mathrm{smp}}$")
            ax.set_ylim(-0.08, 1.04)
            ax.xaxis.set_major_formatter(id_comma_formatter(1))
            ax.yaxis.set_major_formatter(id_comma_formatter(2))

    shared_handles = [
        Line2D([0], [0], marker="s", color="w", markerfacecolor=C_ALL, markeredgecolor=C_NAVY, ms=7.5, label="Kalibrasi Penuh (RAW)"),
        Line2D([0], [0], marker="*", color="w", markerfacecolor=C_BEST, markeredgecolor=C_NAVY, ms=11.0, label="Kalibrasi Terbaik (RAW)"),
        Line2D([0], [0], marker="s", color="w", markerfacecolor=C_TM20_ALL, markeredgecolor=C_NAVY, ms=7.5, label="Kalibrasi Penuh (TM20)"),
        Line2D([0], [0], marker="*", color="w", markerfacecolor=C_TM20_BEST, markeredgecolor=C_NAVY, ms=11.0, label="Kalibrasi Terbaik (TM20)"),
    ]
    fig.legend(handles=shared_handles, loc="upper center", bbox_to_anchor=(0.5, 0.955), ncol=4, frameon=True, facecolor="white", fontsize=8.2)
    fig.suptitle("Sebaran Kombinasi Titik Kalibrasi 3D-LDPL", fontsize=11.6, fontweight="bold", y=0.992)
    fig.tight_layout(rect=[0, 0, 1, 0.915])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_vs_freespace(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """1x3 canonical 3D-LDPL (RAW & TM20 combined) vs Free-Space 1-Way (n=2.0) & Backscatter 2-Way (gamma=4.0) on d_3D."""
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.55))
    rng = np.random.default_rng(77)

    for ax, ant in zip(axes, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]
        sel = selected_by_ant[ant]

        fit_all_raw = fit_raw_pooled_ldpl(d3d_all, samples_all)
        fit_all_tm = fit_tm20_point_ldpl(d3d_all, samples_all)

        idx_br = sel["BEST_COMB_K4"]["indices"]
        d3d_br = [d3d_all[i] for i in idx_br]
        fit_best_raw = fit_raw_pooled_ldpl(d3d_br, [samples_all[i] for i in idx_br])

        idx_bt = sel["BEST_COMB_K4_TM20"]["indices"]
        d3d_bt = [d3d_all[i] for i in idx_bt]
        fit_best_tm = fit_tm20_point_ldpl(d3d_bt, [samples_all[i] for i in idx_bt])

        all_x = np.concatenate(
            [np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)]
        )
        all_y = np.concatenate(samples_all)
        ax.scatter(
            all_x,
            all_y,
            s=9,
            alpha=0.14,
            color="#2563eb",
            edgecolors="none",
            rasterized=True,
            zorder=2,
        )

        tm_pts = [truncated_mean(arr, 0.20) for arr in samples_all]
        ax.scatter(
            d3d_all,
            tm_pts,
            s=32,
            facecolor="#ffffff",
            edgecolor=C_NAVY,
            linewidth=1.25,
            marker="o",
            label="Titik TM20 (α = 0,20)",
            zorder=7,
        )

        x_full = np.linspace(0.05, 3.88, 400)
        emp_curves = [
            (fit_all_raw, d3d_all[0], d3d_all[-1], C_ALL, "-", 1.9, "Kalibrasi Penuh (RAW)", 4),
            (fit_all_tm, d3d_all[0], d3d_all[-1], C_TM20_ALL, "--", 2.0, "Kalibrasi Penuh (TM20)", 5),
            (fit_best_raw, d3d_br[0], d3d_br[-1], C_BEST, "-", 2.3, "Kalibrasi Terbaik (RAW)", 6),
            (fit_best_tm, d3d_bt[0], d3d_bt[-1], C_TM20_BEST, "--", 2.3, "Kalibrasi Terbaik (TM20)", 6),
        ]
        for fobj, d_min_m, d_max_m, col, ls, lw, clbl, zord in emp_curves:
            x_lo = np.linspace(0.05, float(d_min_m), 150)
            x_hi = np.linspace(float(d_min_m), float(d_max_m), 180)
            ax.plot(x_hi, fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_hi), color=col, ls=ls, lw=lw, label=clbl, zorder=zord)
            ax.plot(x_lo, fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_lo), color=col, ls=":", lw=1.5, alpha=0.75, zorder=3)
            if float(d_max_m) < 3.87:
                x_rt = np.linspace(float(d_max_m), 3.88, 90)
                ax.plot(x_rt, fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_rt), color=col, ls=":", lw=1.5, alpha=0.75, zorder=3)

        # Free-space baselines anchored at (d0 = 1.00 m, RSSI0 of Kalibrasi Terbaik RAW)
        r0_anchor = fit_best_raw["rssi0"]
        ax.plot(x_full, r0_anchor - 20.0 * np.log10(x_full), color=C_N2, lw=1.9, ls="-.", label="Ruang Bebas 1-Arah (n = 2,0)", zorder=5)
        ax.plot(x_full, r0_anchor - 40.0 * np.log10(x_full), color=C_G4, lw=1.9, ls=":", label="Backscatter 2-Arah (γ = 4,0)", zorder=5)

        ax.axvline(1.0, color="#64748b", lw=0.9, ls=":", alpha=0.7)
        ax.scatter(
            [1.0],
            [r0_anchor],
            marker="D",
            s=54,
            facecolor="white",
            edgecolor=C_BEST,
            linewidth=1.5,
            label=r"Titik Referensi $d_0 = 1{,}00$ m",
            zorder=8,
        )

        info_txt = (
            rf"Penuh: RAW $n = {fmt_id(fit_all_raw['n_exp'], 2).replace(',', '{,}')}$  |  TM20 $n = {fmt_id(fit_all_tm['n_exp'], 2).replace(',', '{,}')}$"
            "\n"
            rf"Terbaik: RAW $n = {fmt_id(fit_best_raw['n_exp'], 2).replace(',', '{,}')}$  |  TM20 $n = {fmt_id(fit_best_tm['n_exp'], 2).replace(',', '{,}')}$"
        )
        ax.text(
            0.03,
            0.032,
            info_txt,
            transform=ax.transAxes,
            fontsize=6.8,
            linespacing=1.38,
            va="bottom",
            ha="left",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.40", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
            zorder=8,
        )

        ax.set_xlim(0.0, 3.88)
        ax.xaxis.set_major_locator(MultipleLocator(0.5))
        ax.xaxis.set_major_formatter(id_comma_formatter(1))
        ax.set_title(f"{PORT_NAMES[port]}", fontsize=9.8, pad=6)
        ax.set_xlabel(r"Jarak Miring 3D dari Antena, $d_{3\mathrm{D}}$ (m)")
        ax.set_ylabel("RSSI (dBm)")
        ax.set_ylim(-96.0, -56.0)
        ax.yaxis.set_major_locator(MultipleLocator(4.0))
        ax.yaxis.set_major_formatter(id_comma_formatter(0))

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.945),
        ncol=4,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=7.6,
        markerscale=1.05,
    )
    fig.suptitle("Kurva 3D-LDPL Empiris dan Model Ruang Bebas", fontsize=11.8, fontweight="bold", y=0.990)
    fig.tight_layout(rect=[0, 0, 1, 0.855])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_raw_vs_tm20_comparison(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """3-panel 3D-LDPL best-subset curve comparison: RAW_POOLED_OLS vs TM20_POINT_OLS on d_3D."""
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.45))
    rng = np.random.default_rng(108)

    for ax, ant in zip(axes, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]
        sel = selected_by_ant[ant]

        idx_best_raw = sel["BEST_COMB_K4"]["indices"]
        d3d_best_raw = [d3d_all[i] for i in idx_best_raw]
        fit_best_raw = fit_raw_pooled_ldpl(d3d_best_raw, [samples_all[i] for i in idx_best_raw])

        idx_best_tm = sel["BEST_COMB_K4_TM20"]["indices"]
        d3d_best_tm = [d3d_all[i] for i in idx_best_tm]
        fit_best_tm = fit_tm20_point_ldpl(d3d_best_tm, [samples_all[i] for i in idx_best_tm])

        all_x = np.concatenate([np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)])
        all_y = np.concatenate(samples_all)
        ax.scatter(all_x, all_y, s=8, alpha=0.14, color="#2563eb", edgecolors="none", rasterized=True, label="Sampel Mentah", zorder=2)

        tm_pts = [truncated_mean(arr, 0.20) for arr in samples_all]
        ax.scatter(d3d_all, tm_pts, s=38, facecolor="#ffffff", edgecolor=C_NAVY, linewidth=1.3, marker="o", label="Titik TM20 (α = 0,20)", zorder=7)

        ax.scatter(
            d3d_best_raw,
            [truncated_mean(samples_all[i], 0.20) for i in idx_best_raw],
            s=58,
            facecolor=C_BEST,
            edgecolor=C_NAVY,
            linewidth=1.2,
            marker="s",
            label=f"Titik Kalibrasi Terpilih (k = {len(idx_best_raw)})",
            zorder=8,
        )

        curves = [
            (fit_best_raw, d3d_best_raw[0], d3d_best_raw[-1], C_BEST, "-", 2.3, "Kalibrasi Terbaik (RAW)", 6),
            (fit_best_tm, d3d_best_tm[0], d3d_best_tm[-1], C_TM20_BEST, "--", 2.3, "Kalibrasi Terbaik (TM20)", 6),
        ]
        y_c_min, y_c_max = float("inf"), float("-inf")
        for fobj, d_min_m, d_max_m, col, ls, lw, clbl, zord in curves:
            x_lo = np.linspace(0.05, float(d_min_m), 130)
            ax.plot(x_lo, fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_lo), color=col, ls=":", lw=1.5, alpha=0.75, zorder=3)

            x_meas = np.linspace(float(d_min_m), float(d_max_m), 200)
            y_meas = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_meas)
            ax.plot(x_meas, y_meas, color=col, ls=ls, lw=lw, label=clbl, zorder=zord)
            y_c_min = min(y_c_min, float(np.min(y_meas)))
            y_c_max = max(y_c_max, float(np.max(y_meas)), float(fobj["rssi0"] - 10.0 * fobj["n_exp"] * math.log10(0.25)))

            if float(d_max_m) < 3.87:
                x_rt = np.linspace(float(d_max_m), 3.88, 90)
                y_rt = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_rt)
                ax.plot(x_rt, y_rt, color=col, ls=":", lw=1.5, alpha=0.75, zorder=3)
                y_c_min = min(y_c_min, float(np.min(y_rt)))
                y_c_max = max(y_c_max, float(np.max(y_rt)))

        ax.axvline(1.0, color="#64748b", ls=":", lw=0.9, alpha=0.7, zorder=1)
        ax.scatter(
            [1.0],
            [fit_best_raw["rssi0"]],
            marker="D",
            s=48,
            facecolor="none",
            edgecolor=C_BEST,
            linewidth=1.5,
            zorder=8,
        )

        n_br = fmt_id(fit_best_raw["n_exp"], 3).replace(",", "{,}")
        n_bt = fmt_id(fit_best_tm["n_exp"], 3).replace(",", "{,}")
        r2_br = fmt_id(fit_best_raw["r2_sample"], 3).replace(",", "{,}")
        r2_bt = fmt_id(fit_best_tm["r2_sample_on_raw"], 3).replace(",", "{,}")
        info_txt = (
            rf"Terbaik (RAW): $n = {n_br}$, $R^2_{{\mathrm{{smp}}}} = {r2_br}$"
            "\n"
            rf"Terbaik (TM20): $n = {n_bt}$, $R^2_{{\mathrm{{smp}}}} = {r2_bt}$"
        )
        ax.text(
            0.03,
            0.032,
            info_txt,
            transform=ax.transAxes,
            fontsize=6.55,
            linespacing=1.40,
            va="bottom",
            ha="left",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.45", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
            zorder=8,
        )

        ax.set_xlim(0.0, 3.88)
        ax.xaxis.set_major_locator(MultipleLocator(0.5))
        ax.xaxis.set_major_formatter(id_comma_formatter(1))
        y_lo = min(float(np.min(all_y)), y_c_min) - 4.0
        y_hi = max(float(np.max(all_y)), y_c_max) + 1.2
        ax.set_ylim(y_lo, y_hi)
        ax.yaxis.set_major_locator(MultipleLocator(2 if (y_hi - y_lo) <= 16.5 else 4))
        ax.yaxis.set_major_formatter(id_comma_formatter(0))
        ax.set_title(f"{PORT_NAMES[port]}", fontsize=9.8, pad=6)
        ax.set_xlabel(r"Jarak Miring 3D dari Antena, $d_{3\mathrm{D}}$ (m)")
        ax.set_ylabel("RSSI (dBm)")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.945),
        ncol=3,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=7.9,
        markerscale=1.15,
    )
    fig.suptitle("Perbandingan Kurva Kalibrasi Terbaik 3D-LDPL Tanpa dan Dengan Prapemrosesan TM20", fontsize=11.6, fontweight="bold", y=0.990)
    fig.tight_layout(rect=[0, 0, 1, 0.855])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_full_calibration_curves(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
) -> None:
    """1x3 3D-LDPL full-point calibration curves only: ALL_RAW vs ALL_TM20 on d_3D."""
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.55))
    rng = np.random.default_rng(211)

    for ax, ant in zip(axes, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]

        fit_all_raw = fit_raw_pooled_ldpl(d3d_all, samples_all)
        fit_all_tm = fit_tm20_point_ldpl(d3d_all, samples_all)

        all_x = np.concatenate([np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)])
        all_y = np.concatenate(samples_all)
        ax.scatter(all_x, all_y, s=8, alpha=0.14, color="#2563eb", edgecolors="none", rasterized=True, label="Sampel RSSI Mentah", zorder=2)

        tm_pts = [truncated_mean(arr, 0.20) for arr in samples_all]
        ax.scatter(d3d_all, tm_pts, s=38, facecolor="#ffffff", edgecolor=C_NAVY, linewidth=1.3, marker="o", label="Titik TM20 (α = 0,20)", zorder=7)

        curves = [
            (fit_all_raw, C_ALL, "-", 2.15, "Kalibrasi Penuh (RAW)", 4),
            (fit_all_tm, C_TM20_ALL, "--", 2.15, "Kalibrasi Penuh (TM20)", 5),
        ]
        y_c_min, y_c_max = float("inf"), float("-inf")
        for fobj, col, ls, lw, clbl, zord in curves:
            x_left = np.linspace(0.05, d3d_all[0], 120)
            ax.plot(x_left, fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_left), color=col, ls=":", lw=1.6, alpha=0.75, zorder=3)

            x_meas = np.linspace(d3d_all[0], d3d_all[-1], 220)
            y_meas = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_meas)
            ax.plot(x_meas, y_meas, color=col, ls=ls, lw=lw, label=clbl, zorder=zord)
            y_c_min = min(y_c_min, float(np.min(y_meas)))
            y_c_max = max(y_c_max, float(np.max(y_meas)), float(fobj["rssi0"] - 10.0 * fobj["n_exp"] * math.log10(0.25)))

            if d3d_all[-1] < 3.88 - 1e-6:
                x_right = np.linspace(d3d_all[-1], 3.88, 120)
                y_right = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_right)
                ax.plot(x_right, y_right, color=col, ls=":", lw=1.6, alpha=0.75, zorder=3)
                y_c_min = min(y_c_min, float(np.min(y_right)))
                y_c_max = max(y_c_max, float(np.max(y_right)))

        ax.axvline(1.0, color="#64748b", ls=":", lw=0.9, alpha=0.7, zorder=1)

        def _row(lbl: str, fobj: dict, r2_key: str, sig_key: str) -> str:
            return (
                f"{lbl}: "
                rf"$\mathrm{{RSSI}}_0 = {fmt_id(fobj['rssi0'], 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, "
                rf"$n = {fmt_id(fobj['n_exp'], 3).replace(',', '{,}')}$, "
                rf"$R^2_{{\mathrm{{smp}}}} = {fmt_id(fobj[r2_key], 3).replace(',', '{,}')}$, "
                rf"$\sigma = {fmt_id(fobj[sig_key], 2).replace(',', '{,}')}\ \mathrm{{dB}}$"
            )

        info_txt = "\n".join(
            [
                _row("Penuh (RAW)", fit_all_raw, "r2_sample", "rmse_sample_db"),
                _row("Penuh (TM20)", fit_all_tm, "r2_sample_on_raw", "rmse_sample_on_raw_db"),
            ]
        )
        ax.text(
            0.03,
            0.032,
            info_txt,
            transform=ax.transAxes,
            fontsize=6.8,
            linespacing=1.42,
            va="bottom",
            ha="left",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.45", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
            zorder=8,
        )

        ax.set_xlim(0.0, 3.88)
        ax.xaxis.set_major_locator(MultipleLocator(0.5))
        ax.xaxis.set_major_formatter(id_comma_formatter(1))
        y_lo = min(float(np.min(all_y)), y_c_min) - 4.0
        y_hi = max(float(np.max(all_y)), y_c_max) + 1.2
        ax.set_ylim(y_lo, y_hi)
        ax.yaxis.set_major_locator(MultipleLocator(2 if (y_hi - y_lo) <= 16.5 else 4))
        ax.yaxis.set_major_formatter(id_comma_formatter(0))
        ax.set_title(f"{PORT_NAMES[port]} (k = {len(d3d_all)} titik)", fontsize=9.8, pad=6)
        ax.set_xlabel(r"Jarak Miring 3D dari Antena, $d_{3\mathrm{D}}$ (m)")
        ax.set_ylabel("RSSI (dBm)")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.945),
        ncol=4,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=8.0,
        markerscale=1.15,
    )
    fig.suptitle("Kurva Kalibrasi Penuh 3D-LDPL per Antena pada Kedua Jalur Kalibrasi", fontsize=11.6, fontweight="bold", y=0.990)
    fig.tight_layout(rect=[0, 0, 1, 0.855])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def draw_active_zone_base(ax: plt.Axes) -> None:
    """Draw the 3.00 m x 3.00 m active Pre-Machining observation zone and antenna triangle."""
    ax.add_patch(
        mpatches.Rectangle(
            (OBS_XMIN, OBS_YMIN),
            OBS_XMAX - OBS_XMIN,
            OBS_YMAX - OBS_YMIN,
            facecolor="#f8fafc",
            edgecolor="#94a3b8",
            linewidth=1.1,
            linestyle="-",
            zorder=0,
        )
    )
    tri_x = [ANCHORS_2D[1][0], ANCHORS_2D[2][0], ANCHORS_2D[3][0], ANCHORS_2D[1][0]]
    tri_y = [ANCHORS_2D[1][1], ANCHORS_2D[2][1], ANCHORS_2D[3][1], ANCHORS_2D[1][1]]
    ax.fill(tri_x, tri_y, facecolor="#e0f2fe", alpha=0.32, zorder=1)
    ax.plot(tri_x, tri_y, color="#0284c7", lw=1.2, ls="--", alpha=0.75, zorder=2)

    ant_offsets = {1: (-0.06, -0.18), 2: (-0.06, 0.14), 3: (0.04, 0.14)}
    for p, (ax_x, ax_y) in ANCHORS_2D.items():
        ax.scatter([ax_x], [ax_y], marker="^", s=95, color=PORT_COLORS[p], edgecolor=C_NAVY, linewidth=0.9, zorder=7)
        dx, dy = ant_offsets[p]
        ax.text(
            ax_x + dx,
            ax_y + dy,
            f"A{p} ({fmt_id(ax_x,2)}; {fmt_id(ax_y,2)})",
            fontsize=7.3,
            fontweight="bold",
            color=PORT_COLORS[p],
            ha="left" if p != 3 else "right",
            va="center",
            zorder=8,
        )

    ax.set_xlim(0.25, 4.15)
    ax.set_ylim(2.52, 6.75)
    ax.set_aspect("equal", adjustable="box")
    ax.xaxis.set_major_locator(MultipleLocator(0.5))
    ax.yaxis.set_major_locator(MultipleLocator(0.5))
    ax.xaxis.set_major_formatter(id_comma_formatter(1))
    ax.yaxis.set_major_formatter(id_comma_formatter(1))
    ax.set_xlabel("Koordinat X (m)")
    ax.set_ylabel("Koordinat Y (m)")


def plot_2d_summary_vector_maps(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """2x3 aggregate vector map comparing all 12 variations (6 models x TM20 & RAW_MEAN)."""
    panels = [
        ("ALL_RAW", "Kalibrasi Penuh (RAW)", C_ALL),
        (featured_key, "Kalibrasi Terbaik (RAW)", C_BEST),
        ("FS_N2_PER_ANT", "Ruang Bebas 1-Arah (n = 2,0)", C_N2),
        ("ALL_TM20", "Kalibrasi Penuh (TM20)", C_TM20_ALL),
        ("BEST_COMB_K4_TM20", "Kalibrasi Terbaik (TM20)", C_TM20_BEST),
        ("FS_G4_PER_ANT", "Backscatter 2-Arah (γ = 4,0)", C_G4),
    ]
    xlo, xhi = 0.25, 4.15
    ylo, yhi = 2.52, 6.75
    fig, axes = plt.subplots(2, 3, figsize=(16.0, 10.6))
    for ax, (mkey, mtitle, col) in zip(axes.flat, panels):
        draw_active_zone_base(ax)
        res_tm = eval_settled[(mkey, "TM20")]
        res_rw = eval_settled[(mkey, "RAW_MEAN")]
        n_offmap_tm = 0
        n_offmap_rw = 0
        for name, gt, *_ in U_GRID:
            gx, gy = gt
            ax.scatter([gx], [gy], marker="*", s=110, color="#f59e0b", edgecolor=C_NAVY, linewidth=0.7, zorder=6)

            for agg_tag, res_a, is_tm in (("RAW_MEAN", res_rw, False), ("TM20", res_tm, True)):
                ex, ey = res_a["points"][name]["est_x"], res_a["points"][name]["est_y"]
                in_bounds = (xlo + 0.08 <= ex <= xhi - 0.08) and (ylo + 0.08 <= ey <= yhi - 0.08)
                if in_bounds:
                    if is_tm:
                        ax.scatter([ex], [ey], marker="o", s=48, color=col, edgecolor=C_NAVY, linewidth=0.7, zorder=6)
                        ax.annotate(
                            "",
                            xy=(ex, ey),
                            xytext=(gx, gy),
                            arrowprops=dict(arrowstyle="->", color=col, lw=1.25, alpha=0.82),
                            zorder=5,
                        )
                    else:
                        ax.scatter([ex], [ey], marker="D", s=22, facecolor="white", edgecolor=C_NAVY, linewidth=0.75, zorder=7)
                        ax.annotate(
                            "",
                            xy=(ex, ey),
                            xytext=(gx, gy),
                            arrowprops=dict(arrowstyle="->", color="#64748b", lw=0.85, ls=":", alpha=0.68),
                            zorder=4,
                        )
                else:
                    if is_tm:
                        n_offmap_tm += 1
                    else:
                        n_offmap_rw += 1
                    dx, dy = ex - gx, ey - gy
                    t_candidates = []
                    if dx > 1e-9:
                        t_candidates.append((xhi - 0.14 - gx) / dx)
                    elif dx < -1e-9:
                        t_candidates.append((xlo + 0.14 - gx) / dx)
                    if dy > 1e-9:
                        t_candidates.append((yhi - 0.14 - gy) / dy)
                    elif dy < -1e-9:
                        t_candidates.append((ylo + 0.14 - gy) / dy)
                    t_edge = min([t for t in t_candidates if t > 0] + [1.0])
                    bx, by = gx + t_edge * dx, gy + t_edge * dy
                    ax.annotate(
                        "",
                        xy=(bx, by),
                        xytext=(gx, gy),
                        arrowprops=dict(
                            arrowstyle="-|>",
                            color=col if is_tm else "#64748b",
                            lw=1.45 if is_tm else 0.95,
                            ls="--" if is_tm else ":",
                            alpha=0.90 if is_tm else 0.70,
                        ),
                        zorder=6 if is_tm else 4,
                    )

            dx_u, dy_u = (0.11, 0.14) if name == "U05" else (0.06, 0.07)
            ax.text(
                gx + dx_u,
                gy + dy_u,
                name,
                fontsize=7.5,
                fontweight="bold",
                color=C_NAVY,
                bbox=dict(boxstyle="round,pad=0.08", facecolor="white", edgecolor="none", alpha=0.78),
                zorder=8,
            )

        offmap_line = ""
        if n_offmap_tm > 0 or n_offmap_rw > 0:
            offmap_line = f"\nPanah putus: {n_offmap_tm}/9 (TM20) dan {n_offmap_rw}/9 (Rata-Rata Mentah) di luar peta"
        badge = (
            f"TM20: MAE {fmt_id(res_tm['mae_m'], 3)} m | RMSE {fmt_id(res_tm['rmse_m'], 3)} m | Clamp {res_tm['clamp_count']}/27\n"
            f"Rata-Rata Mentah: MAE {fmt_id(res_rw['mae_m'], 3)} m | RMSE {fmt_id(res_rw['rmse_m'], 3)} m | Clamp {res_rw['clamp_count']}/27"
            f"{offmap_line}"
        )
        ax.text(
            0.985,
            0.018,
            badge,
            transform=ax.transAxes,
            ha="right",
            va="bottom",
            fontsize=5.85,
            linespacing=1.32,
            fontweight="bold",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.34", facecolor="#f8fafc", edgecolor=col, linewidth=1.1, alpha=0.96),
            zorder=9,
        )
        ax.set_title(mtitle, fontsize=10.0, pad=8)

    handles = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor="#f59e0b", markeredgecolor=C_NAVY, ms=10, label="Koordinat Aktual (U01–U09)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=C_SLATE, markeredgecolor=C_NAVY, ms=7, label="Estimasi TM20"),
        Line2D([0], [0], marker="D", color="w", markerfacecolor="white", markeredgecolor=C_NAVY, ms=5.5, label="Estimasi Rata-Rata Mentah"),
        Line2D([0], [0], color=C_SLATE, lw=1.5, ls="--", label="Batas Segitiga Antena"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.962), ncol=4, frameon=True, facecolor="white")
    fig.suptitle("Peta Vektor Galat Lokalisasi 2D: 12 Variasi Model Kalibrasi dan Ruang Bebas", fontsize=12.2, fontweight="bold", y=0.992)
    fig.tight_layout(rect=[0, 0, 1, 0.932])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_error_per_point(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """Standalone per-point 12-variation Euclidean error chart (U01-U09, TM20 vs RAW_MEAN)."""
    fig, ax1 = plt.subplots(figsize=(13.6, 5.2))
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    models = [
        (featured_key, "Terbaik (RAW)", C_BEST),
        ("BEST_COMB_K4_TM20", "Terbaik (TM20)", C_TM20_BEST),
        ("ALL_RAW", "Penuh (RAW)", C_ALL),
        ("ALL_TM20", "Penuh (TM20)", C_TM20_ALL),
        ("FS_N2_PER_ANT", "1-Arah (n = 2,0)", C_N2),
        ("FS_G4_PER_ANT", "Backscatter (γ = 4,0)", C_G4),
    ]
    pair_step = 0.144
    w_half = 0.065
    y_cap = 3.2
    for idx, (mkey, mlbl, col) in enumerate(models):
        errs_tm = [eval_settled[(mkey, "TM20")]["points"][n]["err_m"] for n in names]
        errs_rw = [eval_settled[(mkey, "RAW_MEAN")]["points"][n]["err_m"] for n in names]
        center_off = (idx - (len(models) - 1) / 2.0) * pair_step
        x_tm = x + center_off - w_half / 2.0
        x_rw = x + center_off + w_half / 2.0

        ax1.bar(
            x_tm,
            [min(e, y_cap) for e in errs_tm],
            width=w_half,
            color=col,
            alpha=0.90,
            edgecolor=C_NAVY,
            linewidth=0.35,
            label=mlbl,
            zorder=3,
        )
        ax1.bar(
            x_rw,
            [min(e, y_cap) for e in errs_rw],
            width=w_half,
            color=col,
            alpha=0.38,
            hatch="///",
            edgecolor=C_NAVY,
            linewidth=0.35,
            zorder=3,
        )
        for bx_t, bx_r, et, er in zip(x_tm, x_rw, errs_tm, errs_rw):
            if et > y_cap:
                ax1.text(bx_t, y_cap + 0.08, fmt_id(et, 1), ha="center", va="bottom", fontsize=5.6, fontweight="bold", color=col, rotation=90)
            if er > y_cap:
                ax1.text(bx_r, y_cap + 0.08, fmt_id(er, 1), ha="center", va="bottom", fontsize=5.6, color=col, rotation=90)

    ax1.axhline(1.0, color="#0f172a", lw=1.1, ls="--", zorder=4)
    legend_handles = [
        mpatches.Patch(facecolor=col, edgecolor=C_NAVY, alpha=0.90, label=mlbl)
        for _mk, mlbl, col in models
    ] + [
        mpatches.Patch(facecolor=C_SLATE, edgecolor=C_NAVY, alpha=0.90, label="Solid: TM20 (α = 0,20)"),
        mpatches.Patch(facecolor=C_SLATE, edgecolor=C_NAVY, alpha=0.38, hatch="///", label="Arsir: Rata-Rata Mentah"),
        Line2D([0], [0], color="#0f172a", lw=1.1, ls="--", label="Target 1,00 m"),
    ]
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontweight="bold")
    ax1.set_ylim(0.0, 4.75)
    ax1.yaxis.set_major_formatter(id_comma_formatter(1))
    ax1.set_ylabel(r"Galat Euclidean 2D, $e_k$ (m) [dipotong di 3,2 m]")
    ax1.set_title("Galat Euclidean per Titik Uji (12 Variasi: TM20 vs. Rata-Rata Mentah)", fontsize=11.4, fontweight="bold", pad=10)
    ax1.legend(handles=legend_handles, loc="upper left", frameon=True, facecolor="white", framealpha=0.95, fontsize=7.5, ncol=5)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_zone_comparison(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """Standalone zone MAE comparison chart across inside/boundary/outside triangle zones."""
    fig, ax2 = plt.subplots(figsize=(8.6, 5.0))
    zones = ["inside", "boundary", "outside"]
    zone_x = np.arange(len(zones))
    zone_lbls = ["Dalam Segitiga\n(U01, U02, U04)", "Tepi Segitiga\n(U03, U05, U07)", "Luar Segitiga\n(U06, U08, U09)"]
    stable_models = [
        (featured_key, "Terbaik (RAW)", C_BEST),
        ("BEST_COMB_K4_TM20", "Terbaik (TM20)", C_TM20_BEST),
        ("FS_N2_PER_ANT", "1-Arah (n = 2,0)", C_N2),
        ("FS_G4_PER_ANT", "Backscatter (γ = 4,0)", C_G4),
    ]
    w2 = 0.18
    step2 = 0.20
    for idx, (mkey, mlbl, col) in enumerate(stable_models):
        res = eval_settled[(mkey, "TM20")]
        zvals = [res["zone_mae"][z] for z in zones]
        offset = (idx - (len(stable_models) - 1) / 2.0) * step2
        bars = ax2.bar(zone_x + offset, zvals, width=w2, color=col, alpha=0.88, edgecolor=C_NAVY, linewidth=0.45, label=f"{mlbl} (Clamp {res['clamp_count']}/27)", zorder=3)
        for bar, v in zip(bars, zvals):
            ax2.text(
                bar.get_x() + bar.get_width() / 2.0,
                v + 0.03,
                fmt_id(v, 2),
                ha="center",
                va="bottom",
                fontsize=7.6,
                fontweight="bold",
                color=C_NAVY,
            )

    ax2.axhline(1.0, color="#0f172a", lw=1.1, ls="--", label="Target 1,00 m", zorder=4)
    ax2.set_xticks(zone_x)
    ax2.set_xticklabels(zone_lbls, fontsize=8.8, fontweight="bold")
    ax2.set_ylim(0.0, 2.15)
    ax2.yaxis.set_major_locator(MultipleLocator(0.5))
    ax2.yaxis.set_major_formatter(id_comma_formatter(1))
    ax2.set_ylabel("Rata-Rata Galat Zona, MAE (m)")
    ax2.set_title("Rata-Rata Galat per Zona Segitiga (TM20)", fontsize=11.4, fontweight="bold", pad=10)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.94, fontsize=7.6, ncol=2)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_terkini_12_variations(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
) -> None:
    """Standalone 12-variation TERKINI (%) comparison on 2.5 s sliding windows."""
    fig, ax_terk = plt.subplots(figsize=(8.8, 4.9))
    model_order = [
        ("ALL_RAW", "Penuh\n(RAW)", C_ALL),
        ("ALL_TM20", "Penuh\n(TM20)", C_TM20_ALL),
        (featured_key, "Terbaik\n(RAW)", C_BEST),
        ("BEST_COMB_K4_TM20", "Terbaik\n(TM20)", C_TM20_BEST),
        ("FS_N2_PER_ANT", "1-Arah\n(n = 2,0)", C_N2),
        ("FS_G4_PER_ANT", "Backscatter\n(γ = 4,0)", C_G4),
    ]
    x6 = np.arange(len(model_order))
    w6 = 0.34
    for idx, (mkey, _mlbl, col) in enumerate(model_order):
        sw_tm = sw_rows_by_key[(mkey, "TM20", 2.5)]
        sw_rw = sw_rows_by_key[(mkey, "RAW_MEAN", 2.5)]
        bx_tm = x6[idx] - w6 / 2.0 - 0.015
        bx_rw = x6[idx] + w6 / 2.0 + 0.015

        t_tm, t_rw = sw_tm["terkini_pct"], sw_rw["terkini_pct"]
        ax_terk.bar([bx_tm], [t_tm], width=w6, color=col, alpha=0.90, edgecolor=C_NAVY, linewidth=0.5, zorder=3)
        ax_terk.bar([bx_rw], [t_rw], width=w6, color=col, alpha=0.38, hatch="///", edgecolor=C_NAVY, linewidth=0.5, zorder=3)
        ax_terk.text(bx_tm, t_tm + 1.2, f"{fmt_id(t_tm, 1)}%", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color=C_NAVY, rotation=35)
        ax_terk.text(bx_rw, t_rw + 1.2, f"{fmt_id(t_rw, 1)}%", ha="center", va="bottom", fontsize=7.2, color=C_SLATE, rotation=35)

    inf_handles = [
        mpatches.Patch(facecolor=C_SLATE, edgecolor=C_NAVY, alpha=0.90, label="Inferensi TM20 (α = 0,20)"),
        mpatches.Patch(facecolor=C_SLATE, edgecolor=C_NAVY, alpha=0.38, hatch="///", label="Inferensi Rata-Rata Mentah (tanpa filter)"),
    ]
    ax_terk.set_xticks(x6)
    ax_terk.set_xticklabels([m[1] for m in model_order], fontsize=8.6, fontweight="bold")
    ax_terk.set_ylim(0.0, 78.0)
    ax_terk.yaxis.set_major_locator(MultipleLocator(15.0))
    ax_terk.yaxis.set_major_formatter(id_comma_formatter(0))
    ax_terk.set_ylabel("Ketersediaan Status TERKINI (%)")
    ax_terk.set_title("Status TERKINI 12 Variasi (Jendela 2,5 s)", fontsize=11.4, fontweight="bold", pad=10)
    ax_terk.legend(handles=inf_handles, loc="upper right", frameon=True, facecolor="white", framealpha=0.94, fontsize=8.0)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_precision_per_point_best(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
) -> None:
    """Standalone per-point 2.5 s repeatability s_xy chart for BEST_RAW (TM20 vs RAW_MEAN)."""
    fig, ax1 = plt.subplots(figsize=(9.2, 4.9))
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    tm = sw_rows_by_key[(featured_key, "TM20", 2.5)]
    rw = sw_rows_by_key[(featured_key, "RAW_MEAN", 2.5)]

    sxy_tm = [tm["points"][n]["sxy_m"] for n in names]
    sxy_rw = [rw["points"][n]["sxy_m"] for n in names]

    w = 0.34
    b1 = ax1.bar(x - w / 2 - 0.015, sxy_tm, width=w, color=C_BEST, edgecolor=C_NAVY, linewidth=0.5, label=f"TM20 (α = 0,20; rata-rata {fmt_id(tm['mean_sxy_m'],3)} m)", zorder=3)
    b2 = ax1.bar(x + w / 2 + 0.015, sxy_rw, width=w, color="#94a3b8", edgecolor=C_NAVY, linewidth=0.5, label=f"Rata-Rata Mentah (tanpa filter; rata-rata {fmt_id(rw['mean_sxy_m'],3)} m)", zorder=3)
    for bar, v in zip(b1, sxy_tm):
        if not math.isnan(v):
            ax1.text(bar.get_x() + bar.get_width() / 2 - 0.02, v + 0.009, fmt_id(v, 2), ha="center", va="bottom", fontsize=7.4, fontweight="bold", color=C_BEST)
    for bar, v in zip(b2, sxy_rw):
        if not math.isnan(v):
            ax1.text(bar.get_x() + bar.get_width() / 2 + 0.02, v + 0.009, fmt_id(v, 2), ha="center", va="bottom", fontsize=7.4, color=C_SLATE)

    ymax_s = max([v for v in sxy_tm + sxy_rw if not math.isnan(v)] + [0.4]) * 1.24
    ax1.set_ylim(0.0, ymax_s)
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontsize=9.2, fontweight="bold")
    ax1.yaxis.set_major_formatter(id_comma_formatter(2))
    ax1.set_ylabel(r"Simpangan Baku Presisi 2D, $s_{xy}$ (m)")
    ax1.set_title("Presisi Pengulangan per Titik Uji (Kalibrasi Terbaik RAW)", fontsize=11.4, fontweight="bold", pad=10)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.94, fontsize=8.2)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_status_distribution_best(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
) -> None:
    """Standalone per-point 2.5 s localization status stacked bar chart for BEST_RAW TM20."""
    fig, ax2 = plt.subplots(figsize=(9.2, 4.9))
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    tm = sw_rows_by_key[(featured_key, "TM20", 2.5)]
    p_terkini = [tm["points"][n]["terkini_pct"] for n in names]
    p_anom = [tm["points"][n]["anomalous_pct"] for n in names]
    p_insuff = [tm["points"][n]["insufficient_pct"] for n in names]

    ax2.bar(x, p_terkini, width=0.58, color=C_BEST, edgecolor=C_NAVY, linewidth=0.5, label=f"TERKINI ({fmt_id(tm['terkini_pct'],1)}%)", zorder=3)
    ax2.bar(x, p_anom, bottom=p_terkini, width=0.58, color="#f59e0b", edgecolor=C_NAVY, linewidth=0.5, label=f"TERTAHAN: Anomali ({fmt_id(tm['anomalous_pct'],1)}%)", zorder=3)
    b_ins = [a + b for a, b in zip(p_terkini, p_anom)]
    ax2.bar(x, p_insuff, bottom=b_ins, width=0.58, color=C_ALL, edgecolor=C_NAVY, linewidth=0.5, label=f"TERTAHAN: Kurang Sampel ({fmt_id(tm['insufficient_pct'],1)}%)", zorder=3)

    for xi, pt, pa, pi in zip(x, p_terkini, p_anom, p_insuff):
        if pt >= 12.0:
            ax2.text(xi, pt / 2.0, f"{fmt_id(pt,0)}%", ha="center", va="center", fontsize=8.0, fontweight="bold", color="white", zorder=5)
        elif pt >= 1.0:
            ax2.text(
                xi,
                pt + 2.6,
                f"{fmt_id(pt,0)}%",
                ha="center",
                va="bottom",
                fontsize=7.2,
                fontweight="bold",
                color=C_NAVY,
                bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor=C_BEST, linewidth=0.8),
                zorder=6,
            )
        if pa >= 15.0:
            ax2.text(xi, pt + pa / 2.0, f"{fmt_id(pa,0)}%", ha="center", va="center", fontsize=7.6, fontweight="bold", color=C_NAVY, zorder=5)
        if pi >= 15.0:
            ax2.text(xi, pt + pa + pi / 2.0, f"{fmt_id(pi,0)}%", ha="center", va="center", fontsize=7.6, fontweight="bold", color="white", zorder=5)

    ax2.set_ylim(0.0, 114.0)
    ax2.set_xticks(x)
    ax2.set_xticklabels(names, fontsize=9.2, fontweight="bold")
    ax2.yaxis.set_major_locator(MultipleLocator(20.0))
    ax2.yaxis.set_major_formatter(id_comma_formatter(0))
    ax2.set_ylabel("Proporsi Jendela Pengamatan (%)")
    ax2.set_title("Distribusi Status Lokalisasi per Titik (Kalibrasi Terbaik RAW + TM20)", fontsize=11.4, fontweight="bold", pad=10)
    ax2.legend(loc="upper center", frameon=True, facecolor="white", framealpha=0.95, fontsize=7.6, ncol=3)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main Computation & Audit Pipeline
# ---------------------------------------------------------------------------
def compute_all() -> dict:
    rows_d1 = load_csv_rows(CSV_DAY1)
    rows_d2 = load_csv_rows(CSV_DAY2)

    def extract_cal_windows(rows: list[dict[str, str]], windows: list[tuple[float, str, str]], port: int, dh: float, ant: str, date_s: str):
        d_xy_list: list[float] = []
        samples_list: list[np.ndarray] = []
        win_rows: list[dict] = []
        for dxy, t0, t1 in windows:
            vals = [float(r["rssi_dbm"]) for r in rows if int(r["antenna_port"]) == port and t0 <= r["received_at_wita"][:19] <= t1]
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

    a1_d, a1_s, w_a1 = extract_cal_windows(rows_d1, A1_DAY1_WINDOWS, 1, DH_DAY1, "A1", "2026-12-04")
    a2_d, a2_s, w_a2 = extract_cal_windows(rows_d1, A2_DAY1_WINDOWS, 2, DH_DAY1, "A2", "2026-12-04")
    a3_d, a3_s, w_a3 = extract_cal_windows(rows_d2, A3_DAY2_WINDOWS, 3, DH_DAY2, "A3", "2026-12-07")
    csv01_rows = w_a1 + w_a2 + w_a3

    ant_data = {
        "A1": (1, a1_d, a1_s, DH_DAY1),
        "A2": (2, a2_d, a2_s, DH_DAY1),
        "A3": (3, a3_d, a3_s, DH_DAY2),
    }

    # Exhaustive 2,065-combination search (zero leakage, strictly 1D)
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
                    "rank_1d_tm20": r["rank_1d_tm20"],
                    "rssi0_tm20_dbm": f"{r['rssi0_tm20_dbm']:.4f}",
                    "n_exp_tm20": f"{r['n_exp_tm20']:.4f}",
                    "r2_point_tm20": f"{r['r2_point_tm20']:.4f}",
                    "rmse_point_tm20_db": f"{r['rmse_point_tm20_db']:.4f}",
                    "r2_sample_tm20_on_raw": f"{r['r2_sample_tm20_on_raw']:.4f}",
                    "rmse_sample_tm20_on_raw_db": f"{r['rmse_sample_tm20_on_raw_db']:.4f}",
                    "positive_decay_tm20": "YES" if r["positive_decay_tm20"] else "NO",
                    "strictly_monotonic_tm20": "YES" if r["strictly_monotonic_tm20"] else "NO",
                    "selection_tags_tm20": "|".join(r["selection_tags_tm20"]),
                }
            )

    # Selected 1D models + d_3D vs d_xy sensitivity audit (CSV 03: 4 empirical versions per antenna = 12 rows)
    csv03_rows: list[dict] = []
    for ant in ("A1", "A2", "A3"):
        _, d_xy_all, smp_all, dh = ant_data[ant]
        sel = selected_by_ant[ant]
        spec_csv03 = [
            ("RAW_POOLED_OLS", "ALL_RAW"),
            ("RAW_POOLED_OLS", "BEST_COMB_K4"),
            ("TM20_POINT_OLS", "ALL_TM20"),
            ("TM20_POINT_OLS", "BEST_COMB_K4_TM20"),
        ]
        for cal_method, tag in spec_csv03:
            rec = sel[tag]
            idxs = rec["indices"]
            dxy_sub = [d_xy_all[i] for i in idxs]
            smp_sub = [smp_all[i] for i in idxs]
            if cal_method == "RAW_POOLED_OLS":
                fit_2d = fit_raw_pooled_ldpl(dxy_sub, smp_sub)
                r0_d3d, n_d3d = rec["rssi0_dbm"], rec["n_exp"]
                r2_smp_d3d, r2_pt_d3d, rmse_smp_d3d = rec["r2_sample"], rec["r2_point_mean"], rec["rmse_sample_db"]
                r2_smp_dxy = fit_2d["r2_sample"]
            else:
                fit_2d = fit_tm20_point_ldpl(dxy_sub, smp_sub)
                r0_d3d, n_d3d = rec["rssi0_tm20_dbm"], rec["n_exp_tm20"]
                r2_smp_d3d, r2_pt_d3d, rmse_smp_d3d = rec["r2_sample_tm20_on_raw"], rec["r2_point_tm20"], rec["rmse_sample_tm20_on_raw_db"]
                r2_smp_dxy = fit_2d["r2_sample_on_raw"]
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

    p1_all, p2_all, p3_all = selected_by_ant["A1"]["ALL_RAW"], selected_by_ant["A2"]["ALL_RAW"], selected_by_ant["A3"]["ALL_RAW"]
    p1_cb4, p2_cb4, p3_cb4 = selected_by_ant["A1"]["BEST_COMB_K4"], selected_by_ant["A2"]["BEST_COMB_K4"], selected_by_ant["A3"]["BEST_COMB_K4"]
    p1_tm_all, p2_tm_all, p3_tm_all = selected_by_ant["A1"]["ALL_TM20"], selected_by_ant["A2"]["ALL_TM20"], selected_by_ant["A3"]["ALL_TM20"]
    p1_tm_cb4, p2_tm_cb4, p3_tm_cb4 = selected_by_ant["A1"]["BEST_COMB_K4_TM20"], selected_by_ant["A2"]["BEST_COMB_K4_TM20"], selected_by_ant["A3"]["BEST_COMB_K4_TM20"]

    # Build 2D LLS_2D evaluation model registry (4 core empirical RAW+TM20 + 2 theoretical baselines)
    model_registry: list[tuple[str, str, dict[int, tuple[float, float]]]] = [
        ("ALL_RAW", "Kalibrasi Penuh Tanpa Pre-Processing (RAW)", {1: (p1_all["rssi0_dbm"], p1_all["n_exp"]), 2: (p2_all["rssi0_dbm"], p2_all["n_exp"]), 3: (p3_all["rssi0_dbm"], p3_all["n_exp"])}),
        ("ALL_TM20", "Kalibrasi Penuh Dengan Pre-Processing (TM20)", {1: (p1_tm_all["rssi0_tm20_dbm"], p1_tm_all["n_exp_tm20"]), 2: (p2_tm_all["rssi0_tm20_dbm"], p2_tm_all["n_exp_tm20"]), 3: (p3_tm_all["rssi0_tm20_dbm"], p3_tm_all["n_exp_tm20"])}),
        ("BEST_COMB_K4_DIRECT", "Kalibrasi Terbaik Tanpa Pre-Processing (RAW, 4 Titik)", {1: (p1_cb4["rssi0_dbm"], p1_cb4["n_exp"]), 2: (p2_cb4["rssi0_dbm"], p2_cb4["n_exp"]), 3: (p3_cb4["rssi0_dbm"], p3_cb4["n_exp"])}),
        ("BEST_COMB_K4_TM20", "Kalibrasi Terbaik Dengan Pre-Processing (TM20, 4 Titik)", {1: (p1_tm_cb4["rssi0_tm20_dbm"], p1_tm_cb4["n_exp_tm20"]), 2: (p2_tm_cb4["rssi0_tm20_dbm"], p2_tm_cb4["n_exp_tm20"]), 3: (p3_tm_cb4["rssi0_tm20_dbm"], p3_tm_cb4["n_exp_tm20"])}),
        ("FS_N2_PER_ANT", "Ruang Bebas 1-Arah (n = 2,0, RSSI₀ Per-Antena)", {1: (p1_cb4["rssi0_dbm"], 2.0), 2: (p2_cb4["rssi0_dbm"], 2.0), 3: (p3_cb4["rssi0_dbm"], 2.0)}),
        ("FS_G4_PER_ANT", "Backscatter 2-Arah (γ = 4,0, RSSI₀ Per-Antena)", {1: (p1_cb4["rssi0_dbm"], 4.0), 2: (p2_cb4["rssi0_dbm"], 4.0), 3: (p3_cb4["rssi0_dbm"], 4.0)}),
    ]

    # 1D radial distance accuracy across all 23 actual calibration windows (TM20 RSSI per window)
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

    # Pre-extract U01-U09 observations
    u_raw_stats: dict[str, dict] = {}
    u_ts_series: dict[str, tuple[float, dict[int, list[tuple[float, float]]]]] = {}
    for name, gt, t0, t1, zone, _ord, _ori in U_GRID:
        sub = [r for r in rows_d2 if t0 <= r["received_at_wita"][:19] <= t1]
        by_p = {p: [r for r in sub if int(r["antenna_port"]) == p] for p in (1, 2, 3)}
        rssi_p = {p: [float(r["rssi_dbm"]) for r in by_p[p]] for p in (1, 2, 3)}
        u_raw_stats[name] = {
            "gt": gt,
            "zone": zone,
            "counts": {p: len(rssi_p[p]) for p in (1, 2, 3)},
            "raw_mean": {p: float(np.mean(rssi_p[p])) for p in (1, 2, 3)},
            "tm20": {p: truncated_mean(rssi_p[p], 0.20) for p in (1, 2, 3)},
            "raw_sd": {p: float(np.std(rssi_p[p], ddof=1)) if len(rssi_p[p]) > 1 else 0.0 for p in (1, 2, 3)},
        }
        dt0, dt1 = parse_ts(t0), parse_ts(t1)
        dur = (dt1 - dt0).total_seconds()
        u_ts_series[name] = (
            dur,
            {p: [((parse_ts(r["received_at_wita"]) - dt0).total_seconds(), float(r["rssi_dbm"])) for r in by_p[p]] for p in (1, 2, 3)},
        )

    # Settled 2D LLS_2D Evaluation (CSV 04)
    eval_settled: dict[tuple[str, str], dict] = {}
    csv04_rows: list[dict] = []
    for mkey, mlabel, params in model_registry:
        for inf_agg in ("TM20", "RAW_MEAN"):
            pts_out: dict[str, dict] = {}
            zone_errs: dict[str, list[float]] = {"inside": [], "boundary": [], "outside": []}
            all_errs: list[float] = []
            clamp_total = 0

            for name, (gx, gy), _t0, _t1, zone, _ord, _ori in U_GRID:
                rvals = [u_raw_stats[name]["tm20" if inf_agg == "TM20" else "raw_mean"][p] for p in (1, 2, 3)]
                dxy_l = []
                d3d_l = []
                cl_cnt = 0
                for p in (1, 2, 3):
                    r0, ne = params[p]
                    dxy_p, d3d_p, cl = invert_3d_ldpl(rvals[p - 1], r0, ne, DH_DAY2)
                    dxy_l.append(dxy_p)
                    d3d_l.append(d3d_p)
                    if cl:
                        cl_cnt += 1
                xh, yh = solve_2d_lls(dxy_l)
                ek = math.hypot(xh - gx, yh - gy)
                gres = geom_residual_2d(xh, yh, dxy_l)
                clamp_total += cl_cnt
                all_errs.append(ek)
                zone_errs[zone].append(ek)
                pts_out[name] = {
                    "est_x": xh,
                    "est_y": yh,
                    "err_m": ek,
                    "geom_res_m": gres,
                    "d_xy": dxy_l,
                    "d_3d": d3d_l,
                    "clamped_ports": cl_cnt,
                }

            mae = float(np.mean(all_errs))
            rmse = math.sqrt(float(np.mean([e * e for e in all_errs])))
            max_e = max(all_errs)
            subm = sum(1 for e in all_errs if e < 1.0)
            z_mae = {z: float(np.mean(vs)) for z, vs in zone_errs.items()}

            eval_settled[(mkey, inf_agg)] = {
                "label": mlabel,
                "params": params,
                "points": pts_out,
                "mae_m": mae,
                "rmse_m": rmse,
                "max_err_m": max_e,
                "submeter_count": subm,
                "clamp_count": clamp_total,
                "zone_mae": z_mae,
            }
            row_d = {
                "model_key": mkey,
                "model_label": mlabel,
                "inference_agg": inf_agg,
                "mae_m": f"{mae:.4f}",
                "rmse_m": f"{rmse:.4f}",
                "max_err_m": f"{max_e:.4f}",
                "submeter_count": subm,
                "clamp_count_of_27": clamp_total,
                "mae_inside_m": f"{z_mae['inside']:.4f}",
                "mae_boundary_m": f"{z_mae['boundary']:.4f}",
                "mae_outside_m": f"{z_mae['outside']:.4f}",
            }
            for name, *_ in U_GRID:
                pm = pts_out[name]
                row_d[f"{name}_est_x"] = f"{pm['est_x']:.4f}"
                row_d[f"{name}_est_y"] = f"{pm['est_y']:.4f}"
                row_d[f"{name}_err_m"] = f"{pm['err_m']:.4f}"
            csv04_rows.append(row_d)

    # Sliding-window evaluation (2.5 s & 3.0 s) on key direct models (CSV 05)
    sw_keys = [
        "ALL_RAW",
        "ALL_TM20",
        "BEST_COMB_K4_DIRECT",
        "BEST_COMB_K4_TM20",
        "FS_N2_PER_ANT",
        "FS_G4_PER_ANT",
    ]
    params_map = {k: p for k, _, p in model_registry}
    label_map = {k: l for k, l, _ in model_registry}

    sw_summary: dict[tuple[str, str, float], dict] = {}
    csv05_rows: list[dict] = []
    for mkey in sw_keys:
        params = params_map[mkey]
        for inf_agg in ("TM20", "RAW_MEAN"):
            for win_s in (2.5, 3.0):
                pts_sw: dict[str, dict] = {}
                tot_w = tot_ok = tot_ins = tot_ano = tot_oob = 0
                sxy_valid: list[float] = []
                w_errs_all: list[float] = []

                for name, (gx, gy), *_ in U_GRID:
                    dur, per_p = u_ts_series[name]
                    n_wins = int(dur // win_s)
                    xs_ok: list[float] = []
                    ys_ok: list[float] = []
                    es_ok: list[float] = []
                    n_ins = n_ano = n_oob = 0

                    for wi in range(n_wins):
                        t_lo = wi * win_s
                        t_hi = t_lo + win_s
                        p_vals = {}
                        insuff = False
                        for p in (1, 2, 3):
                            vs = [v for t, v in per_p[p] if t_lo <= t < t_hi]
                            if len(vs) < M_MIN:
                                insuff = True
                                break
                            p_vals[p] = truncated_mean(vs, 0.20) if inf_agg == "TM20" else float(np.mean(vs))
                        if insuff:
                            n_ins += 1
                            continue
                        dxy_l = [invert_3d_ldpl(p_vals[p], params[p][0], params[p][1], DH_DAY2)[0] for p in (1, 2, 3)]
                        xh, yh = solve_2d_lls(dxy_l)
                        if not (BAY_XMIN <= xh <= BAY_XMAX and BAY_YMIN <= yh <= BAY_YMAX):
                            n_oob += 1
                            continue
                        if geom_residual_2d(xh, yh, dxy_l) > EPS_MAX:
                            n_ano += 1
                            continue
                        xs_ok.append(xh)
                        ys_ok.append(yh)
                        es_ok.append(math.hypot(xh - gx, yh - gy))

                    n_ok = len(xs_ok)
                    tot_w += n_wins
                    tot_ok += n_ok
                    tot_ins += n_ins
                    tot_ano += n_ano
                    tot_oob += n_oob

                    if n_ok >= 2:
                        sx = float(np.std(xs_ok, ddof=1))
                        sy = float(np.std(ys_ok, ddof=1))
                        sxy = math.hypot(sx, sy)
                        sxy_valid.append(sxy)
                    else:
                        sx = sy = sxy = float("nan")

                    mae_pt = float(np.mean(es_ok)) if es_ok else float("nan")
                    w_errs_all.extend(es_ok)

                    pts_sw[name] = {
                        "n_windows": n_wins,
                        "n_terkini": n_ok,
                        "n_insuff": n_ins,
                        "n_anom": n_ano,
                        "n_oob": n_oob,
                        "terkini_pct": 100.0 * n_ok / n_wins if n_wins else 0.0,
                        "insufficient_pct": 100.0 * n_ins / n_wins if n_wins else 0.0,
                        "anomalous_pct": 100.0 * n_ano / n_wins if n_wins else 0.0,
                        "out_of_bounds_pct": 100.0 * n_oob / n_wins if n_wins else 0.0,
                        "anom_or_oob_pct": 100.0 * (n_ano + n_oob) / n_wins if n_wins else 0.0,
                        "sx_m": sx,
                        "sy_m": sy,
                        "sxy_m": sxy,
                        "mae_win_m": mae_pt,
                    }

                mean_sxy = float(np.mean(sxy_valid)) if sxy_valid else float("nan")
                mean_mae_w = float(np.mean(w_errs_all)) if w_errs_all else float("nan")
                agg_d = {
                    "points": pts_sw,
                    "n_windows": tot_w,
                    "terkini_pct": 100.0 * tot_ok / tot_w if tot_w else 0.0,
                    "insufficient_pct": 100.0 * tot_ins / tot_w if tot_w else 0.0,
                    "anomalous_pct": 100.0 * tot_ano / tot_w if tot_w else 0.0,
                    "out_of_bounds_pct": 100.0 * tot_oob / tot_w if tot_w else 0.0,
                    "anom_or_oob_pct": 100.0 * (tot_ano + tot_oob) / tot_w if tot_w else 0.0,
                    "valid_sxy_points": len(sxy_valid),
                    "mean_sxy_m": mean_sxy,
                    "win_mae_m": mean_mae_w,
                }
                sw_summary[(mkey, inf_agg, win_s)] = agg_d

                row_sw = {
                    "model_key": mkey,
                    "model_label": label_map[mkey],
                    "inference_agg": inf_agg,
                    "window_sec": f"{win_s:.1f}",
                    "n_windows_total": tot_w,
                    "terkini_pct": f"{agg_d['terkini_pct']:.2f}",
                    "insufficient_pct": f"{agg_d['insufficient_pct']:.2f}",
                    "anomalous_pct": f"{agg_d['anomalous_pct']:.2f}",
                    "out_of_bounds_pct": f"{agg_d['out_of_bounds_pct']:.2f}",
                    "valid_sxy_points": f"{len(sxy_valid)}/9",
                    "mean_sxy_m": "" if math.isnan(mean_sxy) else f"{mean_sxy:.4f}",
                    "win_mae_m": "" if math.isnan(mean_mae_w) else f"{mean_mae_w:.4f}",
                }
                for name, *_ in U_GRID:
                    ps = pts_sw[name]
                    row_sw[f"{name}_sxy_m"] = "" if math.isnan(ps["sxy_m"]) else f"{ps['sxy_m']:.4f}"
                    row_sw[f"{name}_terkini_pct"] = f"{ps['terkini_pct']:.2f}"
                csv05_rows.append(row_sw)

    # Featured Kalibrasi Terbaik model: zero-leakage 1D-optimal df >= 2 combinatorial bundle (direct 1D parameters)
    # selected strictly by n_i > 0 (Pereira, 2025) and highest R^2_smp / lowest RMSE_smp (Chicco et al., 2021).
    featured_key = "BEST_COMB_K4_DIRECT"
    featured_label = "Kalibrasi Terbaik (4 Titik)"

    return {
        "rows_d1": rows_d1,
        "rows_d2": rows_d2,
        "ant_data": ant_data,
        "combos_by_ant": combos_by_ant,
        "selected_by_ant": selected_by_ant,
        "u_raw_stats": u_raw_stats,
        "radial_1d_eval": radial_1d_eval,
        "eval_settled": eval_settled,
        "sw_summary": sw_summary,
        "featured_key": featured_key,
        "featured_label": featured_label,
        "csv01_rows": csv01_rows,
        "csv02_rows": csv02_rows,
        "csv03_rows": csv03_rows,
        "csv04_rows": csv04_rows,
        "csv05_rows": csv05_rows,
    }


def write_all_csvs(ctx: dict) -> None:
    write_csv(
        RESULTS_DIR / "01_calibration_windows_summary.csv",
        list(ctx["csv01_rows"][0].keys()),
        ctx["csv01_rows"],
    )
    write_csv(
        RESULTS_DIR / "02_ldpl_combination_search_all.csv",
        list(ctx["csv02_rows"][0].keys()),
        ctx["csv02_rows"],
    )
    write_csv(
        RESULTS_DIR / "03_ldpl_selected_models_and_dxy_audit.csv",
        list(ctx["csv03_rows"][0].keys()),
        ctx["csv03_rows"],
    )
    write_csv(
        RESULTS_DIR / "04_grid_u01_u09_2d_lls_settled.csv",
        list(ctx["csv04_rows"][0].keys()),
        ctx["csv04_rows"],
    )
    write_csv(
        RESULTS_DIR / "05_grid_u01_u09_sliding_window.csv",
        list(ctx["csv05_rows"][0].keys()),
        ctx["csv05_rows"],
    )


def generate_all_charts(ctx: dict) -> list[Path]:
    configure_mpl()
    created: list[Path] = []
    t_dir = CHARTS_DIR / "timelines"
    l_dir = CHARTS_DIR / "ldpl-1d"
    s_dir = CHARTS_DIR / "grid-2d-summary"

    # 1. Six per-antenna chronological raw RSSI timelines
    p = t_dir / "01_timeline_kalibrasi_a1_hari1.png"
    plot_calibration_timeline(
        p,
        1,
        "Timeline RSSI Kalibrasi Antena 1",
        ctx["rows_d1"],
        A1_DAY1_WINDOWS,
        "2026-12-04 14:04:00",
        "2026-12-04 14:44:00",
    )
    created.append(p)

    p = t_dir / "02_timeline_kalibrasi_a2_hari1.png"
    plot_calibration_timeline(
        p,
        2,
        "Timeline RSSI Kalibrasi Antena 2",
        ctx["rows_d1"],
        A2_DAY1_WINDOWS,
        "2026-12-04 16:18:30",
        "2026-12-04 16:42:30",
    )
    created.append(p)

    p = t_dir / "03_timeline_kalibrasi_a3_hari2.png"
    plot_calibration_timeline(
        p,
        3,
        "Timeline RSSI Kalibrasi Antena 3",
        ctx["rows_d2"],
        A3_DAY2_WINDOWS,
        "2026-12-07 13:32:30",
        "2026-12-07 14:13:30",
        extra_annotation=("2026-12-07 13:39:30", "2026-12-07 14:04:45", "Gangguan Forklift dan Jeda Daya\n(Dieksklusi)"),
    )
    created.append(p)

    for idx, port in enumerate((1, 2, 3), 4):
        p = t_dir / f"0{idx}_timeline_grid_2d_a{port}_hari2.png"
        plot_grid2d_timeline(p, port, ctx["rows_d2"])
        created.append(p)

    # 2. Six 1D 3D-LDPL charts
    for idx, ant in enumerate(("A1", "A2", "A3"), 1):
        port, d_xy_all, smp_all, dh = ctx["ant_data"][ant]
        p = l_dir / f"0{idx}_ldpl_3d_antena{port}_kurva_kalibrasi.png"
        plot_1d_ldpl_single_antenna(p, ant, port, d_xy_all, smp_all, dh, ctx["selected_by_ant"][ant])
        created.append(p)

    p = l_dir / "04_ldpl_3d_perbandingan_kombinasi_titik.png"
    plot_combination_landscape(p, ctx["combos_by_ant"], ctx["selected_by_ant"])
    created.append(p)

    p = l_dir / "05_ldpl_3d_vs_ruang_bebas_n2_gamma4.png"
    plot_1d_vs_freespace(p, ctx["ant_data"], ctx["selected_by_ant"])
    created.append(p)

    p = l_dir / "06_ldpl_3d_perbandingan_raw_vs_tm20.png"
    plot_1d_raw_vs_tm20_comparison(p, ctx["ant_data"], ctx["selected_by_ant"])
    created.append(p)

    p = l_dir / "07_ldpl_3d_kalibrasi_penuh_per_antena.png"
    plot_1d_full_calibration_curves(p, ctx["ant_data"])
    created.append(p)

    # 3. Six 2D summary charts
    fk, fl = ctx["featured_key"], ctx["featured_label"]
    p = s_dir / "01_grid_2d_peta_vektor_ringkasan.png"
    plot_2d_summary_vector_maps(p, ctx["eval_settled"], fk, fl)
    created.append(p)

    p = s_dir / "02_grid_2d_galat_per_titik.png"
    plot_2d_error_per_point(p, ctx["eval_settled"], fk, fl)
    created.append(p)

    p = s_dir / "03_grid_2d_galat_per_zona.png"
    plot_2d_zone_comparison(p, ctx["eval_settled"], fk, fl)
    created.append(p)

    p = s_dir / "04_grid_2d_status_terkini_12_variasi.png"
    plot_2d_terkini_12_variations(p, ctx["sw_summary"], fk)
    created.append(p)

    p = s_dir / "05_grid_2d_presisi_per_titik_best_raw.png"
    plot_2d_precision_per_point_best(p, ctx["sw_summary"], fk)
    created.append(p)

    p = s_dir / "06_grid_2d_distribusi_status_best_raw.png"
    plot_2d_status_distribution_best(p, ctx["sw_summary"], fk)
    created.append(p)

    return created


def verify_persisted_csvs(ctx: dict) -> None:
    checks = [
        ("01_calibration_windows_summary.csv", ctx["csv01_rows"]),
        ("02_ldpl_combination_search_all.csv", ctx["csv02_rows"]),
        ("03_ldpl_selected_models_and_dxy_audit.csv", ctx["csv03_rows"]),
        ("04_grid_u01_u09_2d_lls_settled.csv", ctx["csv04_rows"]),
        ("05_grid_u01_u09_sliding_window.csv", ctx["csv05_rows"]),
    ]
    for fname, expected in checks:
        path = RESULTS_DIR / fname
        if not path.exists():
            raise AssertionError(f"Missing CSV: {path}")
        with path.open("r", encoding="utf-8", newline="") as f:
            actual = list(csv.DictReader(f))
        if len(actual) != len(expected):
            raise AssertionError(f"Row count mismatch in {fname}: {len(actual)} vs {len(expected)}")
        for idx, (a, e) in enumerate(zip(actual, expected)):
            for k, v in e.items():
                if str(a.get(k, "")) != str(v):
                    raise AssertionError(f"Value mismatch in {fname} row {idx} col {k}: {a.get(k)} != {v}")
    print(f"CSV VERIFICATION PASSED: 5 CSVs verified ({len(ctx['csv02_rows'])} 1D combinations, {len(ctx['csv04_rows'])} 2D settled rows).")


def _parse_md_tables(md_path: Path) -> list[list[list[str]]]:
    tables: list[list[list[str]]] = []
    cur: list[list[str]] = []
    for line in md_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cur.append([c.strip() for c in stripped.strip("|").split("|")])
        elif cur:
            tables.append(cur)
            cur = []
    if cur:
        tables.append(cur)
    cleaned: list[list[list[str]]] = []
    for tbl in tables:
        cleaned.append([r for r in tbl if not all(re.fullmatch(r":?-+:?", c) for c in r)])
    return cleaned


def _clean_md_cell(s: str) -> str:
    return s.replace("**", "").replace("*", "").replace("`", "").strip()


def audit_markdown_reports(ctx: dict) -> None:
    """Full cell-by-cell & prose-hygiene audit across README.md, AGENTS.md, and reports/01..04."""
    mismatches: list[str] = []

    def expect_substr(md_path: Path, token: str, desc: str) -> None:
        if not md_path.exists():
            mismatches.append(f"Missing report: {md_path.name}")
            return
        if token not in md_path.read_text(encoding="utf-8"):
            mismatches.append(f"{md_path.name} missing {desc}: expected `{token}`")

    # 1. Hygiene scan across every Markdown file in field-documentation/thesis/
    md_files = [THESIS_FD_ROOT / "AGENTS.md", THESIS_FD_ROOT / "README.md"] + sorted(REPORTS_DIR.glob("*.md"))
    banned_tokens = [
        ("—", "em-dash"),
        ("pandu gelombang", "banned calque"),
        ("selubung cembung", "banned calque"),
        ("melandaikan", "banned verb"),
        ("peluruhan", "banned noun"),
        ("di mana", "banned relative conjunction"),
        ("dimana", "banned relative conjunction"),
        ("bengkel", "banned term (use area kerja / area Pre-Machining)"),
        ("LDPL Terbaik", "banned label (use Kalibrasi Terbaik)"),
        ("Euklidean", "banned spelling (use Euclidean)"),
        ("et al.", "non-ITK citation style (use dkk.)"),
        ("06-pak-adi-raw-ldpl-lls-verification.md", "unlinked internal filename"),
    ]
    nested_italic_re = re.compile(r"(?<!\*)\*\([^*\n]*\*(?!\*)[^*\n]*\*(?!\*)")
    for mdp in md_files:
        if not mdp.exists():
            mismatches.append(f"Missing markdown file: {mdp.name}")
            continue
        txt = mdp.read_text(encoding="utf-8")
        for tok, reason in banned_tokens:
            if tok in txt:
                mismatches.append(f"{mdp.name} contains `{tok}` ({reason})")
        if nested_italic_re.search(txt):
            mismatches.append(f"{mdp.name} contains broken nested italics `*(...*...*`")

    # 2. Report 01 cell-by-cell audit (23 calibration windows) & narrative totals
    r01 = REPORTS_DIR / "01-calibration-rssi-timelines.md"
    for lbl, rows_src, port, t0_s, t1_s in [
        ("Cal A1 total", ctx["rows_d1"], 1, "2026-12-04 14:04:00", "2026-12-04 14:44:00"),
        ("Cal A2 total", ctx["rows_d1"], 2, "2026-12-04 16:18:30", "2026-12-04 16:42:30"),
        ("Cal A3 total", ctx["rows_d2"], 3, "2026-12-07 13:32:30", "2026-12-07 14:13:30"),
    ]:
        cnt_tot = sum(1 for r in rows_src if int(r["antenna_port"]) == port and t0_s <= r["received_at_wita"][:19] <= t1_s)
        expect_substr(r01, fmt_int_id(cnt_tot), lbl)
    for ant in ("A1", "A2", "A3"):
        expect_substr(r01, fmt_int_id(ctx["selected_by_ant"][ant]["ALL_RAW"]["n_samples_raw"]), f"{ant} clean sum")

    t01 = _parse_md_tables(r01)
    r01_rows = t01[0][1:] + t01[1][1:] + t01[2][1:]
    if len(r01_rows) != len(ctx["csv01_rows"]):
        mismatches.append(f"{r01.name} row count {len(r01_rows)} != {len(ctx['csv01_rows'])}")
    else:
        for idx, (mdr, csvr) in enumerate(zip(r01_rows, ctx["csv01_rows"])):
            _p, d_list, s_list, _dh = ctx["ant_data"][csvr["antenna"]]
            s_arr = s_list[d_list.index(float(csvr["d_xy_m"]))]
            got = [_clean_md_cell(x) for x in mdr]
            exp = [
                fmt_id(float(csvr["d_xy_m"]), 2),
                fmt_id(float(csvr["d_3d_m"]), 4),
                f"{csvr['window_start_wita'][11:]}–{csvr['window_end_wita'][11:]}",
                csvr["dwell_sec"],
                fmt_int_id(int(csvr["n_samples"])),
                fmt_id(len(s_arr) / float(csvr["dwell_sec"]), 2),
                fmt_id(float(np.mean(s_arr)), 2),
                fmt_id(float(np.std(s_arr, ddof=1)), 2),
                f"[{fmt_id(float(np.min(s_arr)), 2)}; {fmt_id(float(np.max(s_arr)), 2)}]",
                fmt_id(truncated_mean(s_arr, 0.20), 2),
            ]
            if got != exp:
                mismatches.append(f"{r01.name} row {idx} mismatch: got {got} != exp {exp}")

    # 3. Report 02 cell-by-cell audit (Table 1: 6 full rows; Table 2: 6 best rows; Table 3: 6 audit rows; Table 4: 6 radial rows) & narrative values
    r02 = REPORTS_DIR / "02-ldpl-calibration-and-subset-search.md"
    t02 = _parse_md_tables(r02)

    def _audit_r02_model_table(table_rows, spec, label):
        if len(table_rows) != len(spec):
            mismatches.append(f"{r02.name} {label} row count {len(table_rows)} != {len(spec)}")
            return
        for idx, (mdr, (ant, mode, tag)) in enumerate(zip(table_rows, spec)):
            rec = ctx["selected_by_ant"][ant][tag]
            got = [_clean_md_cell(x) for x in mdr]
            if mode == "RAW":
                exp_vals = [
                    str(rec["k_points"]),
                    fmt_id(rec["rssi0_dbm"], 2),
                    fmt_id(rec["n_exp"], 3),
                    fmt_id(rec["r2_sample"], 4),
                    fmt_id(rec["r2_point_mean"], 4),
                    fmt_id(rec["rmse_sample_db"], 2),
                ]
            else:
                exp_vals = [
                    str(rec["k_points"]),
                    fmt_id(rec["rssi0_tm20_dbm"], 2),
                    fmt_id(rec["n_exp_tm20"], 3),
                    fmt_id(rec["r2_sample_tm20_on_raw"], 4),
                    fmt_id(rec["r2_point_tm20"], 4),
                    fmt_id(rec["rmse_sample_tm20_on_raw_db"], 2),
                ]
            if got[2:3] + got[4:] != exp_vals:
                mismatches.append(f"{r02.name} {label} row {idx} ({ant} {tag}) mismatch: got {got[2:3]+got[4:]} != {exp_vals}")

    spec_full = [
        ("A1", "RAW", "ALL_RAW"),
        ("A1", "TM20", "ALL_TM20"),
        ("A2", "RAW", "ALL_RAW"),
        ("A2", "TM20", "ALL_TM20"),
        ("A3", "RAW", "ALL_RAW"),
        ("A3", "TM20", "ALL_TM20"),
    ]
    spec_best = [
        ("A1", "RAW", "BEST_COMB_K4"),
        ("A1", "TM20", "BEST_COMB_K4_TM20"),
        ("A2", "RAW", "BEST_COMB_K4"),
        ("A2", "TM20", "BEST_COMB_K4_TM20"),
        ("A3", "RAW", "BEST_COMB_K4"),
        ("A3", "TM20", "BEST_COMB_K4_TM20"),
    ]
    if len(t02) != 4:
        mismatches.append(f"{r02.name} table count {len(t02)} != 4")
    else:
        _audit_r02_model_table(t02[0][1:], spec_full, "Table 1 (full)")
        _audit_r02_model_table(t02[1][1:], spec_best, "Table 2 (best)")

        pair_csv03 = [(0, 2), (1, 3), (4, 6), (5, 7), (8, 10), (9, 11)]
        if len(t02[2][1:]) != len(pair_csv03):
            mismatches.append(f"{r02.name} Table 3 row count {len(t02[2][1:])} != 6")
        else:
            for r_idx, (ir, it) in enumerate(pair_csv03):
                rr, rt = ctx["csv03_rows"][ir], ctx["csv03_rows"][it]
                got = [_clean_md_cell(x) for x in t02[2][1 + r_idx]]
                exp = [
                    f"{fmt_id(float(rr['n_d3d']), 3)} / {fmt_id(float(rt['n_d3d']), 3)}",
                    f"{fmt_id(float(rr['r2_smp_d3d']), 4)} / {fmt_id(float(rt['r2_smp_d3d']), 4)}",
                    f"{fmt_id(float(rr['n_dxy']), 3)} / {fmt_id(float(rt['n_dxy']), 3)}",
                    f"{fmt_id(float(rr['r2_smp_dxy']), 4)} / {fmt_id(float(rt['r2_smp_dxy']), 4)}",
                    f"{fmt_id(float(rr['n_shift_dxy_vs_d3d_pct']), 2)}% / {fmt_id(float(rt['n_shift_dxy_vs_d3d_pct']), 2)}%",
                ]
                if got[1:] != exp:
                    mismatches.append(f"{r02.name} Table 3 row {r_idx} mismatch: got {got[1:]} != {exp}")

        if len(t02[3][1:]) != len(ctx["radial_1d_eval"]):
            mismatches.append(f"{r02.name} Table 4 row count {len(t02[3][1:])} != {len(ctx['radial_1d_eval'])}")
        else:
            for r_idx, (mdr, rev) in enumerate(zip(t02[3][1:], ctx["radial_1d_eval"])):
                got = [_clean_md_cell(x) for x in mdr]
                exp = [
                    fmt_id(rev["mae_xy_a1"], 3),
                    fmt_id(rev["mae_xy_a2"], 3),
                    fmt_id(rev["mae_xy_a3"], 3),
                    fmt_id(rev["mae_xy_all"], 3),
                    fmt_id(rev["rmse_xy_all"], 3),
                    fmt_id(rev["mae_3d_all"], 3),
                    f"{rev['clamps']}/{rev['total_windows']}",
                ]
                if got[1:] != exp:
                    mismatches.append(f"{r02.name} Table 4 row {r_idx} ({rev['model_key']}) mismatch: got {got[1:]} != {exp}")

    expect_substr(r02, "-76,78", "A2 3.00m raw mean in prose")
    expect_substr(r02, "-76,32", "A2 3.00m TM20 in prose")

    # 4. Report 03 cell-by-cell audit (9 grid points) & session totals
    r03 = REPORTS_DIR / "03-grid-3x3-rssi-timelines.md"
    for port, lbl in [(1, "Grid A1 total"), (2, "Grid A2 total"), (3, "Grid A3 total")]:
        cnt_tot = sum(1 for r in ctx["rows_d2"] if int(r["antenna_port"]) == port and "2026-12-07 14:32:00" <= r["received_at_wita"][:19] <= "2026-12-07 15:30:00")
        expect_substr(r03, fmt_int_id(cnt_tot), lbl)
    t03 = _parse_md_tables(r03)
    for idx, (mdr, ug) in enumerate(zip(t03[0][1:], sorted(U_GRID, key=lambda x: x[5]))):
        name, _gt, t0_s, t1_s, _z, ord_idx, _ori = ug
        st = ctx["u_raw_stats"][name]
        got = [_clean_md_cell(x) for x in mdr]
        exp = [
            str(ord_idx),
            f"{t0_s[11:]}–{t1_s[11:]}",
            f"{fmt_int_id(st['counts'][1])} / {fmt_int_id(st['counts'][2])} / {fmt_int_id(st['counts'][3])}",
            f"{fmt_id(st['raw_mean'][1], 2)} / {fmt_id(st['raw_mean'][2], 2)} / {fmt_id(st['raw_mean'][3], 2)}",
            f"{fmt_id(st['tm20'][1], 2)} / {fmt_id(st['tm20'][2], 2)} / {fmt_id(st['tm20'][3], 2)}",
        ]
        if [got[0]] + got[2:] != exp:
            mismatches.append(f"{r03.name} row {name} mismatch: got {[got[0]]+got[2:]} != {exp}")

    # 5. Report 04 & README cell-by-cell audit (all 12 variations)
    r04 = REPORTS_DIR / "04-grid-3x3-evaluation-summary.md"
    readme = THESIS_FD_ROOT / "README.md"
    t04 = _parse_md_tables(r04)
    trd = _parse_md_tables(readme)

    sw_keys = ["ALL_RAW", "ALL_TM20", ctx["featured_key"], "BEST_COMB_K4_TM20", "FS_N2_PER_ANT", "FS_G4_PER_ANT"]
    ordered_12 = [(mkey, agg) for mkey in sw_keys for agg in ("TM20", "RAW_MEAN")]

    for idx, (mdr, (mkey, inf_agg)) in enumerate(zip(t04[0][1:], ordered_12)):
        res = ctx["eval_settled"][(mkey, inf_agg)]
        got = [_clean_md_cell(x) for x in mdr]
        exp = [
            inf_agg,
            fmt_id(res["mae_m"], 3),
            fmt_id(res["rmse_m"], 3),
            fmt_id(res["max_err_m"], 3),
            f"{res['submeter_count']}/9",
            f"{res['clamp_count']}/27",
            f"{fmt_id(res['zone_mae']['inside'], 3)} / {fmt_id(res['zone_mae']['boundary'], 3)} / {fmt_id(res['zone_mae']['outside'], 3)}",
        ]
        if got[1:] != exp:
            mismatches.append(f"{r04.name} Table 1 row {idx} ({mkey} {inf_agg}) mismatch: got {got[1:]} != {exp}")

    for idx, (mdr, (mkey, inf_agg)) in enumerate(zip(t04[1][1:], ordered_12)):
        sw25 = ctx["sw_summary"][(mkey, inf_agg, 2.5)]
        sw30 = ctx["sw_summary"][(mkey, inf_agg, 3.0)]
        got = [_clean_md_cell(x) for x in mdr]
        s25 = "-" if math.isnan(sw25["mean_sxy_m"]) else fmt_id(sw25["mean_sxy_m"], 3)
        s30 = "-" if math.isnan(sw30["mean_sxy_m"]) else f"{fmt_id(sw30['mean_sxy_m'], 3)} m"
        exp = [
            inf_agg,
            f"{fmt_id(sw25['terkini_pct'], 2)}%",
            f"{fmt_id(sw25['insufficient_pct'], 2)}%",
            f"{fmt_id(sw25['anom_or_oob_pct'], 2)}%",
            s25,
            fmt_id(sw25["win_mae_m"], 3),
            f"{fmt_id(sw30['terkini_pct'], 2)}% / {s30}",
        ]
        if got[1:] != exp:
            mismatches.append(f"{r04.name} Table 2 row {idx} ({mkey} {inf_agg}) mismatch: got {got[1:]} != {exp}")

    for r_idx, (ir, it) in enumerate(pair_csv03):
        rr, rt = ctx["csv03_rows"][ir], ctx["csv03_rows"][it]
        got = [_clean_md_cell(x) for x in trd[0][1 + r_idx]]
        exp = [
            f"{fmt_id(float(rr['rssi0_d3d_dbm']), 2)} / {fmt_id(float(rt['rssi0_d3d_dbm']), 2)}",
            f"{fmt_id(float(rr['n_d3d']), 3)} / {fmt_id(float(rt['n_d3d']), 3)}",
            f"{fmt_id(float(rr['r2_smp_d3d']), 4)} / {fmt_id(float(rt['r2_smp_d3d']), 4)}",
            f"{fmt_id(float(rr['r2_pt_d3d']), 4)} / {fmt_id(float(rt['r2_pt_d3d']), 4)}",
            f"{fmt_id(float(rr['rmse_smp_d3d_db']), 2)} / {fmt_id(float(rt['rmse_smp_d3d_db']), 2)}",
        ]
        if got[3:] != exp:
            mismatches.append(f"{readme.name} Table 1.1 row {r_idx} mismatch: got {got[3:]} != {exp}")

    for idx, (mdr, (mkey, inf_agg)) in enumerate(zip(trd[1][1:], ordered_12)):
        res = ctx["eval_settled"][(mkey, inf_agg)]
        sw25 = ctx["sw_summary"][(mkey, inf_agg, 2.5)]
        got = [_clean_md_cell(x) for x in mdr]
        s25 = "-" if math.isnan(sw25["mean_sxy_m"]) else fmt_id(sw25["mean_sxy_m"], 3)
        exp = [
            inf_agg,
            fmt_id(res["mae_m"], 3),
            fmt_id(res["rmse_m"], 3),
            fmt_id(res["max_err_m"], 3),
            f"{res['submeter_count']}/9",
            f"{res['clamp_count']}/27",
            f"{fmt_id(sw25['terkini_pct'], 1)}%",
            f"{fmt_id(sw25['anom_or_oob_pct'], 1)}%",
            s25,
        ]
        if got[1:] != exp:
            mismatches.append(f"{readme.name} Table 1.2 row {idx} ({mkey} {inf_agg}) mismatch: got {got[1:]} != {exp}")

    eps_tok = fmt_id(EPS_MAX, 2)
    eps_tex = eps_tok.replace(",", "{,}")
    r04_text = r04.read_text(encoding="utf-8")
    if eps_tok not in r04_text and eps_tex not in r04_text:
        mismatches.append(f"{r04.name} missing EPS_MAX: expected `{eps_tok}` or `{eps_tex}`")
    if "0,6872" not in r04_text and "0{,}6872" not in r04_text:
        mismatches.append(f"{r04.name} missing exact sigma_d: expected `0,6872` or `0{{,}}6872`")
    expect_substr(r04, "745", "calibration sub-window count N=745")

    if mismatches:
        raise AssertionError("THESIS REPORT AUDIT FAILED:\n  - " + "\n  - ".join(mismatches))
    print("THESIS REPORT AUDIT PASSED: 0 numeric, cell, or prose-hygiene mismatches across README.md, AGENTS.md, and reports/01..04.")


def print_summary(ctx: dict) -> None:
    print("\n=== 1D EXHAUSTIVE COMBINATION SEARCH SUMMARY (2,065 SUBSETS, RAW & TM20 3D-LDPL) ===")
    for ant in ("A1", "A2", "A3"):
        print(f"\n[{ant}] total combinations = {len(ctx['combos_by_ant'][ant])}")
        for tag in ("ALL_RAW", "BEST_COMB_K4", "BEST_COMB_K3"):
            r = ctx["selected_by_ant"][ant][tag]
            print(
                f"  RAW  {tag:<18} k={r['k_points']:<2} pts=[{r['distances_xy_str']:<42}] "
                f"RSSI0={r['rssi0_dbm']:7.2f} n={r['n_exp']:6.3f} R2_smp={r['r2_sample']:.4f} "
                f"R2_pt={r['r2_point_mean']:.4f} RMSE_smp={r['rmse_sample_db']:.2f}"
            )
        for tag in ("ALL_TM20", "BEST_COMB_K4_TM20", "BEST_COMB_K3_TM20"):
            r = ctx["selected_by_ant"][ant][tag]
            print(
                f"  TM20 {tag:<18} k={r['k_points']:<2} pts=[{r['distances_xy_str']:<42}] "
                f"RSSI0={r['rssi0_tm20_dbm']:7.2f} n={r['n_exp_tm20']:6.3f} R2_smp={r['r2_sample_tm20_on_raw']:.4f} "
                f"R2_pt_tm={r['r2_point_tm20']:.4f} RMSE_smp={r['rmse_sample_tm20_on_raw_db']:.2f}"
            )

    print(f"\n=== FEATURED 1D-OPTIMAL MODEL (df >= 2): {ctx['featured_key']} ({ctx['featured_label']}) ===")
    print("\n=== 2D LLS_2D SETTLED EVALUATION (U01-U09, TM20 INFERENCE) ===")
    for r in ctx["csv04_rows"]:
        if r["inference_agg"] == "TM20":
            print(
                f"  {r['model_key']:<24} MAE={r['mae_m']} RMSE={r['rmse_m']} Max={r['max_err_m']} "
                f"<1m={r['submeter_count']}/9 Clamp={r['clamp_count_of_27']}/27 "
                f"Zone(I/B/O)={r['mae_inside_m']}/{r['mae_boundary_m']}/{r['mae_outside_m']}"
            )
    print("\n=== 2D LLS_2D SLIDING WINDOW (2.5 s, TM20 vs RAW_MEAN) ===")
    for r in ctx["csv05_rows"]:
        if r["window_sec"] == "2.5":
            print(
                f"  {r['model_key']:<24} {r['inference_agg']:<8} TERKINI={r['terkini_pct']:>6}% "
                f"INSUFF={r['insufficient_pct']:>5}% ANOM={r['anomalous_pct']:>5}% "
                f"s_xy={r['mean_sxy_m']:>6} win_MAE={r['win_mae_m']:>6}"
            )


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate field-documentation/thesis/ empirical package.")
    ap.add_argument("--verify-stats", action="store_true", help="Verify persisted CSVs without regenerating charts.")
    ap.add_argument("--audit-reports", action="store_true", help="Audit numeric parity in README.md and reports/01..04.")
    ap.add_argument("--csv-only", action="store_true", help="Write CSVs and print summary without generating PNGs.")
    args = ap.parse_args()

    ctx = compute_all()

    if args.verify_stats:
        verify_persisted_csvs(ctx)
        if args.audit_reports:
            audit_markdown_reports(ctx)
        return 0

    write_all_csvs(ctx)
    print_summary(ctx)

    if not args.csv_only:
        created = generate_all_charts(ctx)
        print(f"\nGenerated {len(created)} publication-grade PNG charts under {CHARTS_DIR}.")

    if args.audit_reports:
        audit_markdown_reports(ctx)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
