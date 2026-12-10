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
  - Strictly canonical closed-form LLS_2D trilateration (Jo & Kim, 2018) with geometric residual
    fallback sqrt(f(x,y)) > 2.50 m (Stefanoni et al., 2025) on the 3x3 grid (U01-U09),
    evaluating all 4 empirical models (ALL_RAW, BEST_COMB_K4_DIRECT, ALL_TM20, BEST_COMB_K4_TM20)
    plus Free-Space 1-Way (n = 2.0) and 2-Way Backscatter (gamma = 4.0) baselines.

Outputs under field-documentation/thesis/:
  - results/01_calibration_windows_summary.csv
  - results/02_ldpl_combination_search_all.csv
  - results/03_ldpl_selected_models_and_dxy_audit.csv
  - results/04_grid_u01_u09_2d_lls_settled.csv
  - results/05_grid_u01_u09_sliding_window.csv
  - charts/timelines/          (6 PNGs: A1-A3 cal + A1-A3 2D grid)
  - charts/ldpl-1d/            (6 PNGs: A1-A3 curves + combinations + n=2/gamma=4 + RAW vs TM20)
  - charts/grid-2d-summary/    (3 PNGs: 2x3 vector map + error/zone + repeatability/fallback)
  - charts/grid-2d-per-point/  (9 PNGs: U01-U09 unified per-point 2D maps)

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
import matplotlib.gridspec as gridspec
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
OBS_XMIN, OBS_XMAX = 0.70, 3.70
OBS_YMIN, OBS_YMAX = 3.30, 6.30
DH_DAY1 = 1.25  # z_ant = 1.45 m, Day-1 steel part z_tag ~= 0.20 m
DH_DAY2 = 1.20  # z_ant = 1.45 m, Day-2 replacement steel part z_tag ~= 0.25 m
EPS_MAX = 2.50
M_MIN = 5
DPI = 200
MAP_DPI = 210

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

ZONE_LABELS_ID = {
    "inside": "Dalam Segitiga",
    "boundary": "Tepi Segitiga",
    "outside": "Luar Segitiga",
}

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
C_PREFIX = "#0d9488"    # Teal: Physically contiguous prefix LDPL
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
    rmse_pt = math.sqrt(ss_res_pt / len(y_means))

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

    prefix_k4 = [r for r in records if r["is_prefix_from_1m"] and r["k_points"] >= 4]
    prefix_k3 = [r for r in records if r["is_prefix_from_1m"] and r["k_points"] >= 3]
    best_prefix_k4 = max(prefix_k4, key=rank_key_1d)
    best_prefix_k3 = max(prefix_k3, key=rank_key_1d)

    contig_k4 = [r for r in records if r["is_contiguous"] and r["k_points"] - 2 >= 2]
    best_contig_k4 = max(contig_k4, key=rank_key_1d)

    comb_k4 = [r for r in records if r["k_points"] - 2 >= 2]
    best_comb_k4 = max(comb_k4, key=rank_key_1d)
    best_comb_k3 = records[0]  # #1 overall across k >= 3

    best_comb_k4_tm20 = max(comb_k4, key=rank_key_tm20)
    best_comb_k3_tm20 = records_tm_sorted[0]

    selected_raw_tags = {
        "ALL_RAW": all_raw,
        "BEST_PREFIX_1M_K4": best_prefix_k4,
        "BEST_PREFIX_1M_K3": best_prefix_k3,
        "BEST_CONTIG_ANY_K4": best_contig_k4,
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
                f"{fmt_id(dxy, 2)} m (n={fmt_int_id(len(arr_w))})\n"
                f"x̄={fmt_id(mu, 2)} ± {fmt_id(sd, 2)}\n"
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
    ax.set_xlabel("Waktu Pengukuran")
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
    y_min = data_min - 2.8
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
                f"{name} (n={fmt_int_id(len(arr_w))})\n"
                f"x̄={fmt_id(mu, 2)} ± {fmt_id(sd, 2)}\n"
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
    ax.set_xlabel("Waktu Pengukuran")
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
    """Plot 2x2 per-antenna 1D logarithmic LDPL (Kalibrasi Penuh & Terbaik for RAW & TM20)."""
    panel_grid = [
        [
            ("RAW", selected["ALL_RAW"], "Kalibrasi Penuh (RAW)"),
            ("RAW", selected["BEST_COMB_K4"], "Kalibrasi Terbaik (RAW, 4 Titik)"),
        ],
        [
            ("TM20", selected["ALL_TM20"], "Kalibrasi Penuh (TM20)"),
            ("TM20", selected["BEST_COMB_K4_TM20"], "Kalibrasi Terbaik (TM20, 4 Titik)"),
        ],
    ]

    fig, axes = plt.subplots(2, 2, figsize=(12.2, 8.9))
    rng = np.random.default_rng(42 + ant_port)

    for r_idx in range(2):
        for c_idx in range(2):
            ax = axes[r_idx, c_idx]
            mode, rec, panel_title = panel_grid[r_idx][c_idx]
            idxs = rec["indices"]
            dxy_sub = [d_xy_all[i] for i in idxs]
            smp_sub = [samples_all[i] for i in idxs]

            all_x = np.concatenate(
                [np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(dxy_sub, smp_sub)]
            )
            all_y = np.concatenate(smp_sub)

            ax.scatter(
                all_x,
                all_y,
                s=9,
                alpha=0.22 if mode == "RAW" else 0.14,
                color="#2563eb",
                edgecolors="none",
                rasterized=True,
                label="Sampel RSSI Mentah",
                zorder=2,
            )

            if mode == "TM20":
                fit2d = fit_tm20_point_ldpl(dxy_sub, smp_sub)
                tm_pts = [truncated_mean(arr, 0.20) for arr in smp_sub]
                ax.scatter(
                    dxy_sub,
                    tm_pts,
                    s=34,
                    facecolor="#ffffff",
                    edgecolor=C_NAVY,
                    linewidth=1.35,
                    marker="o",
                    label="Titik TM20 (α = 0,20)",
                    zorder=7,
                )
                r2_show = fit2d["r2_sample_on_raw"]
                rmse_show = fit2d["rmse_sample_on_raw_db"]
            else:
                fit2d = fit_raw_pooled_ldpl(dxy_sub, smp_sub)
                r2_show = fit2d["r2_sample"]
                rmse_show = fit2d["rmse_sample_db"]

            # Unclipped uniform horizontal-distance axis (0,0–3,5 m): dashed extrapolation (< d_min & > d_max up to 3,50 m)
            d_extrap_start = 0.15
            d_axis_max = 3.50
            dg_extrap = np.linspace(d_extrap_start, float(dxy_sub[0]), 160)
            y_extrap = fit2d["rssi0"] - 10.0 * fit2d["n_exp"] * np.log10(dg_extrap)
            ax.plot(
                dg_extrap,
                y_extrap,
                color="#dc2626",
                lw=2.1,
                ls="--",
                alpha=0.88,
                label="Ekstrapolasi Kurva LDPL",
                zorder=3,
            )

            dg_meas = np.linspace(float(dxy_sub[0]), float(dxy_sub[-1]), 180)
            y_meas = fit2d["rssi0"] - 10.0 * fit2d["n_exp"] * np.log10(dg_meas)
            ax.plot(
                dg_meas,
                y_meas,
                color="#dc2626",
                lw=2.6,
                label="Kurva LDPL (Terukur)",
                zorder=4,
            )

            y_right_min = float(np.min(y_meas))
            if float(dxy_sub[-1]) < d_axis_max - 1e-6:
                dg_right = np.linspace(float(dxy_sub[-1]), d_axis_max, 140)
                y_right = fit2d["rssi0"] - 10.0 * fit2d["n_exp"] * np.log10(dg_right)
                y_right_min = min(y_right_min, float(np.min(y_right)))
                ax.plot(
                    dg_right,
                    y_right,
                    color="#dc2626",
                    lw=2.1,
                    ls="--",
                    alpha=0.88,
                    zorder=3,
                )

            ax.axvline(1.0, color="#64748b", ls=":", lw=1.0, alpha=0.65, zorder=1)
            ax.scatter(
                [1.0],
                [fit2d["rssi0"]],
                marker="D",
                s=68,
                facecolor="none",
                edgecolor="#dc2626",
                linewidth=1.6,
                label="Titik Referensi $d_0 = 1{,}00$ m",
                zorder=8,
            )

            coef = 10.0 * fit2d["n_exp"]
            sgn_str = f"- {fmt_id(abs(coef), 2)}" if coef >= 0 else f"+ {fmt_id(abs(coef), 2)}"
            r0_tex = fmt_id(fit2d["rssi0"], 2).replace(",", "{,}")
            sgn_tex = sgn_str.replace(",", "{,}")
            n_tex = fmt_id(fit2d["n_exp"], 3).replace(",", "{,}")
            r2_tex = fmt_id(r2_show, 3).replace(",", "{,}")
            sig_tex = fmt_id(rmse_show, 2).replace(",", "{,}")
            if mode == "TM20":
                hdr_line = f"Titik TM20 ($k = {len(dxy_sub)}$)  |  $N = {fmt_int_id(fit2d['n_samples'])}$ sampel"
            else:
                hdr_line = f"Sampel mentah: $N = {fmt_int_id(fit2d['n_samples'])}$"

            eq_box = (
                f"{hdr_line}\n"
                rf"$\mathrm{{RSSI}}(d_{{xy}}) = {r0_tex} {sgn_tex}\,\log_{{10}}(d_{{xy}})$"
                "\n"
                rf"$n = {n_tex}$  |  $R^2_{{\mathrm{{smp}}}} = {r2_tex}$  |  $\sigma = {sig_tex}\ \mathrm{{dB}}$"
            )
            ax.text(
                0.032,
                0.038,
                eq_box,
                transform=ax.transAxes,
                fontsize=7.4,
                linespacing=1.42,
                color=C_NAVY,
                va="bottom",
                ha="left",
                bbox=dict(boxstyle="round,pad=0.50", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
                zorder=9,
            )
            ax.set_title(panel_title, fontsize=9.8, pad=6)
            if r_idx == 1:
                ax.set_xlabel("Jarak dari Dasar Stand Antena, $d_{xy}$ (m)")
            if c_idx == 0:
                ax.set_ylabel("RSSI (dBm)")
            ax.set_xlim(0.0, 3.68)
            ax.xaxis.set_major_locator(MultipleLocator(0.5))
            ax.xaxis.set_major_formatter(id_comma_formatter(1))

            y_lo = min(float(np.min(all_y)), y_right_min) - 4.1
            y_hi = max(float(np.max(all_y)), float(y_extrap[0])) + 1.4
            y_span = y_hi - y_lo
            ax.set_ylim(y_lo, y_hi)
            ax.yaxis.set_major_locator(MultipleLocator(2 if y_span <= 16.5 else 4))
            ax.yaxis.set_major_formatter(id_comma_formatter(0))

    handles, labels = axes[1, 0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.953),
        ncol=3,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor="#cbd5e1",
        fontsize=8.0,
        markerscale=1.05,
    )
    fig.suptitle(
        f"Kurva Kalibrasi LDPL {PORT_NAMES[ant_port]}",
        fontsize=11.8,
        fontweight="bold",
        y=0.988,
    )
    fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.878))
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
                ax.set_xlabel("Eksponen Path Loss Empiris, nᵢ")
            if c_idx == 0:
                ax.set_ylabel(r"Koefisien Determinasi Sampel Mentah, $R^2_{\mathrm{smp}}$")
            ax.set_ylim(-0.05, 1.04)
            ax.xaxis.set_major_formatter(id_comma_formatter(1))
            ax.yaxis.set_major_formatter(id_comma_formatter(2))

    shared_handles = [
        Line2D([0], [0], marker="s", color="w", markerfacecolor=C_ALL, markeredgecolor=C_NAVY, ms=7.5, label="Kalibrasi Penuh (RAW)"),
        Line2D([0], [0], marker="*", color="w", markerfacecolor=C_BEST, markeredgecolor=C_NAVY, ms=11.0, label="Kalibrasi Terbaik (RAW)"),
        Line2D([0], [0], marker="s", color="w", markerfacecolor=C_TM20_ALL, markeredgecolor=C_NAVY, ms=7.5, label="Kalibrasi Penuh (TM20)"),
        Line2D([0], [0], marker="*", color="w", markerfacecolor=C_TM20_BEST, markeredgecolor=C_NAVY, ms=11.0, label="Kalibrasi Terbaik (TM20)"),
    ]
    fig.legend(handles=shared_handles, loc="upper center", bbox_to_anchor=(0.5, 0.955), ncol=4, frameon=True, facecolor="white", fontsize=8.2)
    fig.suptitle("Sebaran Kombinasi Titik Kalibrasi LDPL", fontsize=11.6, fontweight="bold", y=0.992)
    fig.tight_layout(rect=[0, 0, 1, 0.915])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_vs_freespace(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """2x3 1D LDPL (RAW top, TM20 bottom) vs Free-Space 1-Way (n=2.0) & Backscatter 2-Way (gamma=4.0) on d_xy."""
    fig, axes = plt.subplots(2, 3, figsize=(15.2, 8.8))
    rng = np.random.default_rng(77)

    row_specs = [
        ("RAW", "ALL_RAW", "BEST_COMB_K4", C_ALL, C_BEST),
        ("TM20", "ALL_TM20", "BEST_COMB_K4_TM20", C_TM20_ALL, C_TM20_BEST),
    ]

    for r_idx, (mode, all_tag, best_tag, c_all, c_best) in enumerate(row_specs):
        for c_idx, ant in enumerate(("A1", "A2", "A3")):
            ax = axes[r_idx, c_idx]
            port, d_xy_all, samples_all, _dh = ant_data[ant]
            sel = selected_by_ant[ant]
            idxs_b = sel[best_tag]["indices"]
            dxy_b = [d_xy_all[i] for i in idxs_b]
            smp_b = [samples_all[i] for i in idxs_b]

            if mode == "TM20":
                fit_all = fit_tm20_point_ldpl(d_xy_all, samples_all)
                fit_best = fit_tm20_point_ldpl(dxy_b, smp_b)
            else:
                fit_all = fit_raw_pooled_ldpl(d_xy_all, samples_all)
                fit_best = fit_raw_pooled_ldpl(dxy_b, smp_b)

            all_x = np.concatenate(
                [np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d_xy_all, samples_all)]
            )
            all_y = np.concatenate(samples_all)
            ax.scatter(
                all_x,
                all_y,
                s=9,
                alpha=0.20 if mode == "RAW" else 0.13,
                color="#2563eb",
                edgecolors="none",
                rasterized=True,
                zorder=2,
            )

            if mode == "TM20":
                tm_pts = [truncated_mean(arr, 0.20) for arr in samples_all]
                ax.scatter(
                    d_xy_all,
                    tm_pts,
                    s=30,
                    facecolor="#ffffff",
                    edgecolor=C_NAVY,
                    linewidth=1.25,
                    marker="o",
                    label="Titik TM20 (α = 0,20)",
                    zorder=7,
                )

            x_lo = np.linspace(0.15, float(d_xy_all[0]), 180)
            x_hi = np.linspace(float(d_xy_all[0]), max(d_xy_all), 200)
            x_right = np.linspace(max(d_xy_all), 3.50, 80) if max(d_xy_all) < 3.49 else None
            x_full = np.linspace(0.15, 3.50, 360)

            ax.plot(
                x_hi,
                fit_all["rssi0"] - 10.0 * fit_all["n_exp"] * np.log10(x_hi),
                color=c_all,
                lw=2.1,
                label=f"Kalibrasi Penuh ({mode}, n={fmt_id(fit_all['n_exp'],2)})",
                zorder=5,
            )
            ax.plot(x_lo, fit_all["rssi0"] - 10.0 * fit_all["n_exp"] * np.log10(x_lo), color=c_all, lw=1.5, ls="--", alpha=0.72, zorder=4)
            if x_right is not None:
                ax.plot(x_right, fit_all["rssi0"] - 10.0 * fit_all["n_exp"] * np.log10(x_right), color=c_all, lw=1.5, ls="--", alpha=0.72, zorder=4)

            d_best_min, d_best_max = d_xy_all[idxs_b[0]], d_xy_all[idxs_b[-1]]
            x_lo_b = np.linspace(0.15, d_best_min, 180)
            x_hi_b = np.linspace(d_best_min, d_best_max, 180)
            ax.plot(
                x_hi_b,
                fit_best["rssi0"] - 10.0 * fit_best["n_exp"] * np.log10(x_hi_b),
                color=c_best,
                lw=2.3,
                label=f"Kalibrasi Terbaik ({mode}, n={fmt_id(fit_best['n_exp'],2)})",
                zorder=6,
            )
            ax.plot(x_lo_b, fit_best["rssi0"] - 10.0 * fit_best["n_exp"] * np.log10(x_lo_b), color=c_best, lw=1.6, ls="--", alpha=0.78, zorder=4)
            if d_best_max < 3.49:
                x_rb = np.linspace(d_best_max, 3.50, 120)
                ax.plot(x_rb, fit_best["rssi0"] - 10.0 * fit_best["n_exp"] * np.log10(x_rb), color=c_best, lw=1.6, ls="--", alpha=0.78, zorder=4)

            # Free-space baselines anchored at (d0 = 1.00 m, RSSI0 of Kalibrasi Terbaik)
            r0_anchor = fit_best["rssi0"]
            ax.plot(x_full, r0_anchor - 20.0 * np.log10(x_full), color=C_N2, lw=1.9, ls="-.", label="Ruang Bebas 1-Arah (n = 2,0)", zorder=5)
            ax.plot(x_full, r0_anchor - 40.0 * np.log10(x_full), color=C_G4, lw=1.9, ls=":", label="Backscatter 2-Arah (γ = 4,0)", zorder=5)

            ax.axvline(1.0, color="#64748b", lw=0.9, ls=":", alpha=0.7)
            if mode == "TM20":
                ax.scatter([1.0], [r0_anchor], marker="D", s=64, facecolor="none", edgecolor=c_best, linewidth=1.6, zorder=8)
            else:
                ax.scatter([1.0], [r0_anchor], marker="D", s=32, facecolor="white", edgecolor=c_best, linewidth=1.4, zorder=8)

            ax.set_xlim(0.0, 3.68)
            ax.xaxis.set_major_locator(MultipleLocator(0.5))
            ax.xaxis.set_major_formatter(id_comma_formatter(1))
            ax.set_title(f"{PORT_NAMES[port]} ({mode})", fontsize=9.8, pad=6)
            if r_idx == 1:
                ax.set_xlabel("Jarak dari Dasar Stand Antena, $d_{xy}$ (m)")
            if c_idx == 0:
                ax.set_ylabel("RSSI (dBm)")
            ax.set_ylim(-96.0, -56.0)
            ax.yaxis.set_major_locator(MultipleLocator(4.0))
            ax.yaxis.set_major_formatter(id_comma_formatter(0))
            ax.legend(loc="lower left", frameon=True, facecolor="white", framealpha=0.94, fontsize=6.95)

    fig.suptitle("Kurva LDPL Empiris dan Model Ruang Bebas", fontsize=11.8, fontweight="bold", y=0.986)
    fig.tight_layout(rect=[0, 0, 1, 0.955])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_raw_vs_tm20_comparison(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """3-panel 1D LDPL curve comparison: RAW_POOLED_OLS vs TM20_POINT_OLS (Kalibrasi Penuh & Terbaik)."""
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.45))
    rng = np.random.default_rng(108)

    for ax, ant in zip(axes, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, _dh = ant_data[ant]
        sel = selected_by_ant[ant]

        fit_all_raw = fit_raw_pooled_ldpl(d_xy_all, samples_all)
        fit_all_tm = fit_tm20_point_ldpl(d_xy_all, samples_all)

        idx_best_raw = sel["BEST_COMB_K4"]["indices"]
        fit_best_raw = fit_raw_pooled_ldpl([d_xy_all[i] for i in idx_best_raw], [samples_all[i] for i in idx_best_raw])

        idx_best_tm = sel["BEST_COMB_K4_TM20"]["indices"]
        fit_best_tm = fit_tm20_point_ldpl([d_xy_all[i] for i in idx_best_tm], [samples_all[i] for i in idx_best_tm])

        # Raw scatter cloud + per-distance TM20 markers
        all_x = np.concatenate([np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d_xy_all, samples_all)])
        all_y = np.concatenate(samples_all)
        ax.scatter(all_x, all_y, s=8, alpha=0.14, color="#2563eb", edgecolors="none", rasterized=True, label="Sampel Mentah", zorder=2)

        tm_pts = [truncated_mean(arr, 0.20) for arr in samples_all]
        ax.scatter(d_xy_all, tm_pts, s=38, facecolor="#ffffff", edgecolor=C_NAVY, linewidth=1.3, marker="o", label="Titik TM20 (α = 0,20)", zorder=7)

        x_full = np.linspace(0.15, 3.50, 360)
        curves = [
            (fit_all_raw, C_ALL, "-", 1.85, "Kalibrasi Penuh (RAW)", 4),
            (fit_all_tm, C_TM20_ALL, "--", 2.00, "Kalibrasi Penuh (TM20)", 5),
            (fit_best_raw, C_BEST, "-", 2.25, "Kalibrasi Terbaik (RAW)", 6),
            (fit_best_tm, C_TM20_BEST, "--", 2.25, "Kalibrasi Terbaik (TM20)", 6),
        ]
        y_c_min, y_c_max = float("inf"), float("-inf")
        for fobj, col, ls, lw, clbl, zord in curves:
            yc = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_full)
            y_c_min = min(y_c_min, float(np.min(yc)))
            y_c_max = max(y_c_max, float(np.max(yc)))
            ax.plot(x_full, yc, color=col, ls=ls, lw=lw, label=clbl, zorder=zord)

        ax.axvline(1.0, color="#64748b", ls=":", lw=0.9, alpha=0.7, zorder=1)

        rec_ar = sel["ALL_RAW"]
        rec_at = sel["ALL_TM20"]
        rec_br = sel["BEST_COMB_K4"]
        rec_bt = sel["BEST_COMB_K4_TM20"]
        n_ar = fmt_id(rec_ar["n_exp"], 3).replace(",", "{,}")
        n_at = fmt_id(rec_at["n_exp_tm20"], 3).replace(",", "{,}")
        n_br = fmt_id(rec_br["n_exp"], 3).replace(",", "{,}")
        n_bt = fmt_id(rec_bt["n_exp_tm20"], 3).replace(",", "{,}")
        r2_br = fmt_id(rec_br["r2_sample"], 3).replace(",", "{,}")
        r2_bt = fmt_id(rec_bt["r2_sample_tm20_on_raw"], 3).replace(",", "{,}")
        info_txt = (
            rf"Penuh ($d_{{3\mathrm{{D}}}}$): RAW $n = {n_ar}$  |  TM20 $n = {n_at}$"
            "\n"
            rf"Terbaik ($d_{{3\mathrm{{D}}}}$): RAW $n = {n_br}$ ($R^2 = {r2_br}$)  |  TM20 $n = {n_bt}$ ($R^2 = {r2_bt}$)"
        )
        ax.text(
            0.03,
            0.032,
            info_txt,
            transform=ax.transAxes,
            fontsize=6.7,
            linespacing=1.40,
            va="bottom",
            ha="left",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.45", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
            zorder=8,
        )

        ax.set_xlim(0.0, 3.68)
        ax.xaxis.set_major_locator(MultipleLocator(0.5))
        ax.xaxis.set_major_formatter(id_comma_formatter(1))
        y_lo = min(float(np.min(all_y)), y_c_min) - 4.0
        y_hi = max(float(np.max(all_y)), y_c_max) + 1.2
        ax.set_ylim(y_lo, y_hi)
        ax.yaxis.set_major_locator(MultipleLocator(2 if (y_hi - y_lo) <= 16.5 else 4))
        ax.yaxis.set_major_formatter(id_comma_formatter(0))
        ax.set_title(f"{PORT_NAMES[port]}", fontsize=9.8, pad=6)
        ax.set_xlabel("Jarak dari Dasar Stand Antena, $d_{xy}$ (m)")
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
    fig.suptitle("Perbandingan Kalibrasi LDPL Tanpa dan Dengan Pre-Processing TM20", fontsize=11.6, fontweight="bold", y=0.990)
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
    """2x3 aggregate vector map comparing all 4 empirical models (RAW & TM20) plus 2 free-space baselines."""
    panels = [
        ("ALL_RAW", "Kalibrasi Penuh (Tanpa Pre-Proc RAW)", C_ALL),
        (featured_key, "Kalibrasi Terbaik (Tanpa Pre-Proc RAW)", C_BEST),
        ("FS_N2_PER_ANT", "Ruang Bebas 1-Arah (n = 2,0)", C_N2),
        ("ALL_TM20", "Kalibrasi Penuh (Pre-Proc TM20)", C_TM20_ALL),
        ("BEST_COMB_K4_TM20", "Kalibrasi Terbaik (Pre-Proc TM20)", C_TM20_BEST),
        ("FS_G4_PER_ANT", "Backscatter 2-Arah (γ = 4,0)", C_G4),
    ]
    xlo, xhi = 0.25, 4.15
    ylo, yhi = 2.52, 6.75
    fig, axes = plt.subplots(2, 3, figsize=(16.0, 10.6))
    for ax, (mkey, mtitle, col) in zip(axes.flat, panels):
        draw_active_zone_base(ax)
        res = eval_settled[(mkey, "TM20")]
        n_offmap = 0
        for name, gt, *_ in U_GRID:
            gx, gy = gt
            ex, ey, ek = res["points"][name]["est_x"], res["points"][name]["est_y"], res["points"][name]["err_m"]
            ax.scatter([gx], [gy], marker="*", s=110, color="#f59e0b", edgecolor=C_NAVY, linewidth=0.7, zorder=6)
            in_bounds = (xlo + 0.08 <= ex <= xhi - 0.08) and (ylo + 0.08 <= ey <= yhi - 0.08)
            if in_bounds:
                ax.scatter([ex], [ey], marker="o", s=46, color=col, edgecolor=C_NAVY, linewidth=0.7, zorder=6)
                ax.annotate(
                    "",
                    xy=(ex, ey),
                    xytext=(gx, gy),
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.25, alpha=0.80),
                    zorder=5,
                )
            else:
                n_offmap += 1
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
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.45, ls="--", alpha=0.90),
                    zorder=6,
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

        offmap_line = f"\nPanah putus: {n_offmap}/9 titik divergen di luar peta" if n_offmap > 0 else ""
        badge = (
            f"MAE = {fmt_id(res['mae_m'], 3)} m | RMSE = {fmt_id(res['rmse_m'], 3)} m\n"
            f"Maks = {fmt_id(res['max_err_m'], 3)} m | < 1,0 m: {res['submeter_count']}/9 | Clamp: {res['clamp_count']}/27"
            f"{offmap_line}"
        )
        ax.text(
            0.985,
            0.018,
            badge,
            transform=ax.transAxes,
            ha="right",
            va="bottom",
            fontsize=7.2,
            linespacing=1.35,
            fontweight="bold",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.38", facecolor="#f8fafc", edgecolor=col, linewidth=1.1, alpha=0.96),
            zorder=9,
        )
        ax.set_title(mtitle, fontsize=10.0, pad=8)

    handles = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor="#f59e0b", markeredgecolor=C_NAVY, ms=10, label="Koordinat Aktual (U01–U09)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=C_SLATE, markeredgecolor=C_NAVY, ms=7, label="Estimasi LLS_2D"),
        Line2D([0], [0], color=C_SLATE, lw=1.5, ls="--", label="Batas Segitiga Antena"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.962), ncol=3, frameon=True, facecolor="white")
    fig.suptitle("Peta Vektor Galat Lokalisasi 2D: 4 Model Kalibrasi vs. Model Ruang Bebas", fontsize=12.2, fontweight="bold", y=0.992)
    fig.tight_layout(rect=[0, 0, 1, 0.932])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_error_and_zone_comparison(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """2-panel figure: per-point Euclidean error comparison (all 4 empirical + 2 theoretical) + zone MAE."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.2, 5.25), gridspec_kw={"width_ratios": [1.62, 1.0]})
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    models = [
        (featured_key, "Terbaik (RAW)", C_BEST),
        ("BEST_COMB_K4_TM20", "Terbaik (TM20)", C_TM20_BEST),
        ("ALL_RAW", "Penuh (RAW)", C_ALL),
        ("ALL_TM20", "Penuh (TM20)", C_TM20_ALL),
        ("FS_N2_PER_ANT", "1-Arah (n=2,0)", C_N2),
        ("FS_G4_PER_ANT", "Backscatter (γ=4,0)", C_G4),
    ]
    w = 0.132
    y_cap = 3.2
    for idx, (mkey, mlbl, col) in enumerate(models):
        errs = [eval_settled[(mkey, "TM20")]["points"][n]["err_m"] for n in names]
        errs_plot = [min(e, y_cap) for e in errs]
        offset = (idx - (len(models) - 1) / 2.0) * w
        bars = ax1.bar(x + offset, errs_plot, width=w, color=col, alpha=0.88, edgecolor=C_NAVY, linewidth=0.35, label=mlbl, zorder=3)
        for bi, (bar, e_raw) in enumerate(zip(bars, errs)):
            if e_raw > y_cap:
                ax1.text(
                    bar.get_x() + bar.get_width() / 2.0,
                    y_cap + 0.06,
                    f"{fmt_id(e_raw, 1)} m",
                    ha="center",
                    va="bottom",
                    fontsize=6.1,
                    fontweight="bold",
                    color=col,
                    rotation=90,
                )

    ax1.axhline(1.0, color="#0f172a", lw=1.1, ls="--", label="Target 1,00 m", zorder=4)
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontweight="bold")
    ax1.set_ylim(0.0, 4.75)
    ax1.yaxis.set_major_formatter(id_comma_formatter(1))
    ax1.set_ylabel("Galat Euklidean 2D, eₖ (m) [dipotong di 3,2 m]")
    ax1.set_title("Galat Euklidean per Titik Uji", pad=8)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.95, fontsize=7.0, ncol=3)

    # Right panel: Zone MAE for the 4 stable models + clamping count text
    zones = ["inside", "boundary", "outside"]
    zone_x = np.arange(len(zones))
    zone_lbls = ["Dalam Segitiga\n(U01, U02, U04)", "Tepi Segitiga\n(U03, U05, U07)", "Luar Segitiga\n(U06, U08, U09)"]
    stable_models = [models[0], models[1], models[4], models[5]]
    w2 = 0.19
    for idx, (mkey, mlbl, col) in enumerate(stable_models):
        res = eval_settled[(mkey, "TM20")]
        zvals = [res["zone_mae"][z] for z in zones]
        offset = (idx - (len(stable_models) - 1) / 2.0) * w2
        bars = ax2.bar(zone_x + offset, zvals, width=w2, color=col, alpha=0.88, edgecolor=C_NAVY, linewidth=0.4, label=f"{mlbl} (Clamp {res['clamp_count']}/27)", zorder=3)
        for bar, v in zip(bars, zvals):
            ax2.text(
                bar.get_x() + bar.get_width() / 2.0,
                v + 0.03,
                fmt_id(v, 2),
                ha="center",
                va="bottom",
                fontsize=6.8,
                fontweight="bold",
                color=C_NAVY,
            )

    ax2.axhline(1.0, color="#0f172a", lw=1.1, ls="--", zorder=4)
    ax2.set_xticks(zone_x)
    ax2.set_xticklabels(zone_lbls, fontsize=8.3, fontweight="bold")
    ax2.set_ylim(0.0, 2.05)
    ax2.yaxis.set_major_formatter(id_comma_formatter(1))
    ax2.set_ylabel("Rata-Rata Galat Zona, MAE (m)")
    ax2.set_title("Rata-Rata Galat per Zona Segitiga", pad=8)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92, fontsize=7.3)

    fig.suptitle("Perbandingan Galat Lokalisasi 2D", fontsize=11.5, fontweight="bold", y=0.99)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_repeatability_and_fallback(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """2-panel sliding-window (2.5 s) repeatability s_xy (TM20 vs Raw) and fallback status rates."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 4.9))
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    tm = sw_rows_by_key[(featured_key, "TM20", 2.5)]
    rw = sw_rows_by_key[(featured_key, "RAW_MEAN", 2.5)]

    sxy_tm = [tm["points"][n]["sxy_m"] for n in names]
    sxy_rw = [rw["points"][n]["sxy_m"] for n in names]

    w = 0.34
    b1 = ax1.bar(x - w / 2 - 0.015, sxy_tm, width=w, color=C_BEST, edgecolor=C_NAVY, linewidth=0.5, label=f"TM20 (α=0,20; rata-rata {fmt_id(tm['mean_sxy_m'],3)} m)", zorder=3)
    b2 = ax1.bar(x + w / 2 + 0.015, sxy_rw, width=w, color="#94a3b8", edgecolor=C_NAVY, linewidth=0.5, label=f"Raw Mean (tanpa filter; rata-rata {fmt_id(rw['mean_sxy_m'],3)} m)", zorder=3)
    for bar, v in zip(b1, sxy_tm):
        if not math.isnan(v):
            ax1.text(bar.get_x() + bar.get_width() / 2 - 0.03, v + 0.008, fmt_id(v, 2), ha="center", va="bottom", fontsize=6.2, fontweight="bold", color=C_BEST)
    for bar, v in zip(b2, sxy_rw):
        if not math.isnan(v):
            ax1.text(bar.get_x() + bar.get_width() / 2 + 0.03, v + 0.008, fmt_id(v, 2), ha="center", va="bottom", fontsize=6.2, color=C_SLATE)

    ymax_s = max([v for v in sxy_tm + sxy_rw if not math.isnan(v)] + [0.4]) * 1.24
    ax1.set_ylim(0.0, ymax_s)
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontweight="bold")
    ax1.yaxis.set_major_formatter(id_comma_formatter(2))
    ax1.set_ylabel("Simpangan Baku Presisi 2D, s_xy (m)")
    ax1.set_title("Presisi Pengulangan per Titik Uji", fontsize=9.8, pad=8)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.92, fontsize=7.6)

    # Right panel: stacked fallback breakdown for TM20 2.5 s
    p_terkini = [tm["points"][n]["terkini_pct"] for n in names]
    p_anom = [tm["points"][n]["anomalous_pct"] for n in names]
    p_insuff = [tm["points"][n]["insufficient_pct"] for n in names]

    ax2.bar(x, p_terkini, width=0.60, color=C_BEST, edgecolor=C_NAVY, linewidth=0.5, label=f"TERKINI ({fmt_id(tm['terkini_pct'],1)}%)", zorder=3)
    ax2.bar(x, p_anom, bottom=p_terkini, width=0.60, color="#f59e0b", edgecolor=C_NAVY, linewidth=0.5, label=f"TERTAHAN (ANOMALOUS: {fmt_id(tm['anomalous_pct'],1)}%)", zorder=3)
    b_ins = [a + b for a, b in zip(p_terkini, p_anom)]
    ax2.bar(x, p_insuff, bottom=b_ins, width=0.60, color=C_ALL, edgecolor=C_NAVY, linewidth=0.5, label=f"TERTAHAN (INSUFFICIENT: {fmt_id(tm['insufficient_pct'],1)}%)", zorder=3)

    for xi, pt in zip(x, p_terkini):
        if pt >= 12.0:
            ax2.text(xi, pt / 2.0, f"{fmt_id(pt,0)}%", ha="center", va="center", fontsize=7.2, fontweight="bold", color="white", zorder=5)

    ax2.set_ylim(0.0, 114.0)
    ax2.set_xticks(x)
    ax2.set_xticklabels(names, fontweight="bold")
    ax2.yaxis.set_major_locator(MultipleLocator(20.0))
    ax2.yaxis.set_major_formatter(id_comma_formatter(0))
    ax2.set_ylabel("Proporsi Window Pengamatan (%)")
    ax2.set_title("Distribusi Status Lokalisasi", fontsize=9.8, pad=8)
    ax2.legend(loc="upper center", frameon=True, facecolor="white", framealpha=0.94, fontsize=7.2, ncol=3)

    fig.suptitle("Presisi Pengulangan dan Status Lokalisasi", fontsize=11.4, fontweight="bold", y=0.99)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_single_point_2d_map(
    out_path: Path,
    pt_tuple: tuple,
    u_raw_stats: dict,
    eval_settled: dict[tuple[str, str], dict],
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """Plot dedicated unified 2D trilateration map + structured metrics panel for one U01-U09 point."""
    name, (gx, gy), t0_s, t1_s, zone, exec_ord, ori_txt = pt_tuple

    fig = plt.figure(figsize=(12.4, 6.85))
    gs = gridspec.GridSpec(1, 2, width_ratios=[1.22, 1.0], wspace=0.14)
    ax = fig.add_subplot(gs[0])
    ax_info = fig.add_subplot(gs[1])
    ax_info.axis("off")

    draw_active_zone_base(ax)

    # 1. Subtle trilateration distance circles for featured LDPL model
    res_feat = eval_settled[(featured_key, "TM20")]["points"][name]
    for p in (1, 2, 3):
        r_xy = res_feat["d_xy"][p - 1]
        if r_xy > 0.05:
            circ = mpatches.Circle(
                ANCHORS_2D[p],
                radius=r_xy,
                fill=False,
                edgecolor=PORT_COLORS[p],
                linewidth=0.95,
                linestyle=":",
                alpha=0.55,
                zorder=3,
            )
            ax.add_patch(circ)

    # 2. Ground Truth star with collision-free per-point label offsets
    ax.scatter([gx], [gy], marker="*", s=220, color="#f59e0b", edgecolor=C_NAVY, linewidth=1.0, zorder=9, label="Koordinat Aktual (Ground Truth)")
    gt_offset_map = {
        "U01": (0.10, 0.14, "left", "bottom"),
        "U02": (0.10, 0.14, "left", "bottom"),
        "U03": (-0.10, 0.14, "right", "bottom"),
        "U04": (0.10, -0.18, "left", "top"),
        "U05": (0.14, -0.22, "left", "top"),
        "U06": (0.10, 0.12, "left", "bottom"),
        "U07": (0.10, -0.16, "left", "top"),
        "U08": (0.10, -0.16, "left", "top"),
        "U09": (0.10, -0.16, "left", "top"),
    }
    dx_g, dy_g, ha_g, va_g = gt_offset_map.get(name, (0.09, 0.09, "left", "bottom"))
    ax.text(
        gx + dx_g,
        gy + dy_g,
        f"{name} Aktual\n({fmt_id(gx,2)}; {fmt_id(gy,2)})",
        fontsize=7.4,
        fontweight="bold",
        color=C_NAVY,
        ha=ha_g,
        va=va_g,
        bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.82),
        zorder=10,
    )

    # 3. Six plotted models (4 empirical RAW & TM20 models + 2 free-space baselines)
    plotted_specs = [
        (featured_key, "Terbaik (RAW)", C_BEST, "o", 74),
        ("BEST_COMB_K4_TM20", "Terbaik (TM20)", C_TM20_BEST, "P", 70),
        ("ALL_RAW", "Penuh (RAW)", C_ALL, "s", 64),
        ("ALL_TM20", "Penuh (TM20)", C_TM20_ALL, "v", 64),
        ("FS_N2_PER_ANT", "Ruang Bebas (n = 2,0)", C_N2, "^", 72),
        ("FS_G4_PER_ANT", "Backscatter (γ = 4,0)", C_G4, "D", 60),
    ]
    xlo, xhi = 0.25, 4.15
    ylo, yhi = 2.52, 6.75

    offmap_notes: list[str] = []
    for mkey, mlbl, col, mk, sz in plotted_specs:
        pt_m = eval_settled[(mkey, "TM20")]["points"][name]
        ex, ey, ek = pt_m["est_x"], pt_m["est_y"], pt_m["err_m"]
        in_bounds = (xlo + 0.08 <= ex <= xhi - 0.08) and (ylo + 0.08 <= ey <= yhi - 0.08)
        if in_bounds:
            ax.scatter([ex], [ey], marker=mk, s=sz, color=col, edgecolor=C_NAVY, linewidth=0.85, zorder=8, label=mlbl)
            ax.annotate(
                "",
                xy=(ex, ey),
                xytext=(gx, gy),
                arrowprops=dict(arrowstyle="->", color=col, lw=1.45, alpha=0.82),
                zorder=6,
            )
        else:
            # Project directional edge arrow onto map interior boundary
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
                arrowprops=dict(arrowstyle="-|>", color=col, lw=1.75, ls="--", alpha=0.90),
                zorder=7,
            )
            ax.scatter([], [], marker=mk, s=sz, color=col, edgecolor=C_NAVY, label=f"{mlbl} (di luar peta)")
            offmap_notes.append(f"{mlbl}: ({fmt_id(ex,2)}; {fmt_id(ey,2)}) m, eₖ = {fmt_id(ek,2)} m")

    if offmap_notes:
        ax.text(
            0.985,
            0.015,
            "Divergensi Di Luar Peta:\n" + "\n".join(offmap_notes),
            transform=ax.transAxes,
            ha="right",
            va="bottom",
            fontsize=6.7,
            fontweight="bold",
            color="#991b1b",
            bbox=dict(boxstyle="round,pad=0.25", facecolor="#fef2f2", edgecolor="#f87171", alpha=0.96),
            zorder=10,
        )

    ax.set_title(f"Peta Trilaterasi 2D Titik {name}", fontsize=10.3, pad=74)
    ax.legend(
        loc="lower center",
        bbox_to_anchor=(0.50, 1.015),
        ncol=2,
        frameon=True,
        facecolor="white",
        framealpha=0.96,
        fontsize=6.75,
        columnspacing=0.9,
        handletextpad=0.4,
    )

    # Right panel: clean structured metrics card
    sw_tm = sw_rows_by_key[(featured_key, "TM20", 2.5)]["points"][name]
    sw_rw = sw_rows_by_key[(featured_key, "RAW_MEAN", 2.5)]["points"][name]

    y_cur = 0.99
    ax_info.text(0.0, y_cur, f"Ringkasan Titik Uji {name}", fontsize=10.8, fontweight="bold", color=C_NAVY, va="top")
    y_cur -= 0.060

    meta_box = (
        f"Koordinat Aktual   : ({fmt_id(gx,2)} m; {fmt_id(gy,2)} m)  |  Zona: {ZONE_LABELS_ID[zone]}\n"
        f"Window Bersih      : {t0_s[11:]}–{t1_s[11:]} WITA (Urutan uji ke-{exec_ord})\n"
        f"Orientasi Tag      : {ori_txt}\n"
        f"Sampel (P1/P2/P3)  : {fmt_int_id(u_raw_stats['counts'][1])} / {fmt_int_id(u_raw_stats['counts'][2])} / {fmt_int_id(u_raw_stats['counts'][3])} bacaan\n"
        f"RSSI Mentah (dBm)  : P1 {fmt_id(u_raw_stats['raw_mean'][1],2)} | P2 {fmt_id(u_raw_stats['raw_mean'][2],2)} | P3 {fmt_id(u_raw_stats['raw_mean'][3],2)}\n"
        f"RSSI TM20 (dBm)    : P1 {fmt_id(u_raw_stats['tm20'][1],2)} | P2 {fmt_id(u_raw_stats['tm20'][2],2)} | P3 {fmt_id(u_raw_stats['tm20'][3],2)}"
    )
    ax_info.text(
        0.0,
        y_cur,
        meta_box,
        fontsize=7.75,
        family="DejaVu Sans Mono",
        color=C_NAVY,
        va="top",
        bbox=dict(boxstyle="round,pad=0.42", facecolor="#f8fafc", edgecolor=C_BORDER),
    )
    y_cur -= 0.285

    ax_info.text(0.0, y_cur, "Perbandingan Model LLS_2D (4 Empiris + 2 Teoretis)", fontsize=9.0, fontweight="bold", color=C_NAVY, va="top")
    y_cur -= 0.042

    table_models = [
        (featured_key, "Terbaik (RAW)"),
        ("BEST_COMB_K4_TM20", "Terbaik (TM20)"),
        ("ALL_RAW", "Penuh (RAW)"),
        ("ALL_TM20", "Penuh (TM20)"),
        ("FS_N2_PER_ANT", "Ruang Bebas n = 2,0"),
        ("FS_G4_PER_ANT", "Backscatter γ = 4,0"),
    ]
    rows_txt = [f"{'Model':<22} {'Estimasi (x̂; ŷ)':<16} {'eₖ (m)':>7} {'Clp':>4}"]
    rows_txt.append("-" * 52)
    for mk, ml in table_models:
        pm = eval_settled[(mk, "TM20")]["points"][name]
        est_s = f"({fmt_id(pm['est_x'],2)}; {fmt_id(pm['est_y'],2)})"
        rows_txt.append(f"{ml[:22]:<22} {est_s:<16} {fmt_id(pm['err_m'],3):>7} {pm['clamped_ports']:>2}/3")

    ax_info.text(
        0.0,
        y_cur,
        "\n".join(rows_txt),
        fontsize=7.45,
        family="DejaVu Sans Mono",
        color=C_NAVY,
        va="top",
        bbox=dict(boxstyle="round,pad=0.42", facecolor="white", edgecolor=C_BORDER),
    )
    y_cur -= 0.305

    ax_info.text(0.0, y_cur, "Presisi Window 2,5 dtk (Terbaik RAW vs. RAW_MEAN)", fontsize=9.0, fontweight="bold", color=C_NAVY, va="top")
    y_cur -= 0.042

    sxy_tm_s = fmt_id(sw_tm["sxy_m"], 3) + " m" if not math.isnan(sw_tm["sxy_m"]) else "-"
    sxy_rw_s = fmt_id(sw_rw["sxy_m"], 3) + " m" if not math.isnan(sw_rw["sxy_m"]) else "-"
    sx_s = fmt_id(sw_tm["sx_m"], 3) + " m" if not math.isnan(sw_tm["sx_m"]) else "-"
    sy_s = fmt_id(sw_tm["sy_m"], 3) + " m" if not math.isnan(sw_tm["sy_m"]) else "-"
    sw_tm20_cal = sw_rows_by_key[("BEST_COMB_K4_TM20", "TM20", 2.5)]["points"][name]
    sxy_cal_tm = fmt_id(sw_tm20_cal["sxy_m"], 3) + " m" if not math.isnan(sw_tm20_cal["sxy_m"]) else "-"
    sw_box = (
        f"Window Total       : {sw_tm['n_windows']} window (Δt = 2,5 dtk, M_min = 5)\n"
        f"Status TERKINI     : {sw_tm['n_terkini']}/{sw_tm['n_windows']} ({fmt_id(sw_tm['terkini_pct'],1)}%) | Terbaik TM20: {fmt_id(sw_tm20_cal['terkini_pct'],1)}%\n"
        f"TERTAHAN (INSUFF)  : {sw_tm['n_insuff']}/{sw_tm['n_windows']} ({fmt_id(sw_tm['insufficient_pct'],1)}%)\n"
        f"TERTAHAN (ANOM)    : {sw_tm['n_anom']}/{sw_tm['n_windows']} ({fmt_id(sw_tm['anomalous_pct'],1)}%)\n"
        f"Presisi Terbaik RAW: s_x={sx_s} | s_y={sy_s} | s_xy={sxy_tm_s}\n"
        f"Presisi Pembanding : RawMean={sxy_rw_s} | Terbaik TM20={sxy_cal_tm}"
    )
    ax_info.text(
        0.0,
        y_cur,
        sw_box,
        fontsize=7.45,
        family="DejaVu Sans Mono",
        color=C_NAVY,
        va="top",
        bbox=dict(boxstyle="round,pad=0.40", facecolor="#f0fdf4", edgecolor="#86efac"),
    )

    fig.subplots_adjust(left=0.055, right=0.985, top=0.785, bottom=0.065, wspace=0.14)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=MAP_DPI)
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

    # Uncensored clean physical subsets (A1 1.00-3.25 10-pt, A2 1.00-2.75 5-pt, A3 1.00-2.50 4-pt)
    def find_by_dstr(ant: str, dstr: str) -> dict:
        return next(r for r in combos_by_ant[ant] if r["distances_xy_str"] == dstr)

    a1_10_unc = find_by_dstr("A1", "1.00;1.25;1.50;1.75;2.00;2.25;2.50;2.75;3.00;3.25")
    a2_5_unc = find_by_dstr("A2", "1.00;1.50;2.00;2.50;2.75")
    a3_4_near = find_by_dstr("A3", "1.00;1.50;2.00;2.50")

    p1_all, p2_all, p3_all = selected_by_ant["A1"]["ALL_RAW"], selected_by_ant["A2"]["ALL_RAW"], selected_by_ant["A3"]["ALL_RAW"]
    p1_pf4, p2_pf4, p3_pf4 = selected_by_ant["A1"]["BEST_PREFIX_1M_K4"], selected_by_ant["A2"]["BEST_PREFIX_1M_K4"], selected_by_ant["A3"]["BEST_PREFIX_1M_K4"]
    p1_pf3, p2_pf3, p3_pf3 = selected_by_ant["A1"]["BEST_PREFIX_1M_K3"], selected_by_ant["A2"]["BEST_PREFIX_1M_K3"], selected_by_ant["A3"]["BEST_PREFIX_1M_K3"]
    p1_cb4, p2_cb4, p3_cb4 = selected_by_ant["A1"]["BEST_COMB_K4"], selected_by_ant["A2"]["BEST_COMB_K4"], selected_by_ant["A3"]["BEST_COMB_K4"]
    p1_cb3, p2_cb3, p3_cb3 = selected_by_ant["A1"]["BEST_COMB_K3"], selected_by_ant["A2"]["BEST_COMB_K3"], selected_by_ant["A3"]["BEST_COMB_K3"]
    p1_tm_all, p2_tm_all, p3_tm_all = selected_by_ant["A1"]["ALL_TM20"], selected_by_ant["A2"]["ALL_TM20"], selected_by_ant["A3"]["ALL_TM20"]
    p1_tm_cb4, p2_tm_cb4, p3_tm_cb4 = selected_by_ant["A1"]["BEST_COMB_K4_TM20"], selected_by_ant["A2"]["BEST_COMB_K4_TM20"], selected_by_ant["A3"]["BEST_COMB_K4_TM20"]

    # Build 2D LLS_2D evaluation model registry (4 core empirical RAW+TM20 + diagnostic & theoretical baselines)
    model_registry: list[tuple[str, str, dict[int, tuple[float, float]]]] = [
        ("ALL_RAW", "Kalibrasi Penuh Tanpa Pre-Processing (RAW)", {1: (p1_all["rssi0_dbm"], p1_all["n_exp"]), 2: (p2_all["rssi0_dbm"], p2_all["n_exp"]), 3: (p3_all["rssi0_dbm"], p3_all["n_exp"])}),
        ("ALL_TM20", "Kalibrasi Penuh Dengan Pre-Processing (TM20)", {1: (p1_tm_all["rssi0_tm20_dbm"], p1_tm_all["n_exp_tm20"]), 2: (p2_tm_all["rssi0_tm20_dbm"], p2_tm_all["n_exp_tm20"]), 3: (p3_tm_all["rssi0_tm20_dbm"], p3_tm_all["n_exp_tm20"])}),
        ("BEST_COMB_K4_DIRECT", "Kalibrasi Terbaik Tanpa Pre-Processing (RAW, 4 Titik)", {1: (p1_cb4["rssi0_dbm"], p1_cb4["n_exp"]), 2: (p2_cb4["rssi0_dbm"], p2_cb4["n_exp"]), 3: (p3_cb4["rssi0_dbm"], p3_cb4["n_exp"])}),
        ("BEST_COMB_K4_TM20", "Kalibrasi Terbaik Dengan Pre-Processing (TM20, 4 Titik)", {1: (p1_tm_cb4["rssi0_tm20_dbm"], p1_tm_cb4["n_exp_tm20"]), 2: (p2_tm_cb4["rssi0_tm20_dbm"], p2_tm_cb4["n_exp_tm20"]), 3: (p3_tm_cb4["rssi0_tm20_dbm"], p3_tm_cb4["n_exp_tm20"])}),
        ("BEST_PREFIX_K4_DIRECT", "LDPL Fisik Berurutan df≥2 (Langsung)", {1: (p1_pf4["rssi0_dbm"], p1_pf4["n_exp"]), 2: (p2_pf4["rssi0_dbm"], p2_pf4["n_exp"]), 3: (p3_pf4["rssi0_dbm"], p3_pf4["n_exp"])}),
        ("BEST_PREFIX_K3_DIRECT", "LDPL Fisik Berurutan k≥3 (Langsung)", {1: (p1_pf3["rssi0_dbm"], p1_pf3["n_exp"]), 2: (p2_pf3["rssi0_dbm"], p2_pf3["n_exp"]), 3: (p3_pf3["rssi0_dbm"], p3_pf3["n_exp"])}),
        ("BEST_COMB_K3_DIRECT", "LDPL Kombinatorial 1D k≥3 (Langsung)", {1: (p1_cb3["rssi0_dbm"], p1_cb3["n_exp"]), 2: (p2_cb3["rssi0_dbm"], p2_cb3["n_exp"]), 3: (p3_cb3["rssi0_dbm"], p3_cb3["n_exp"])}),
        ("UNCENS_CLEAN_DIRECT", "LDPL Zona Bersih (A1 10-pt + A2 5-pt + A3 4-pt, Langsung)", {1: (a1_10_unc["rssi0_dbm"], a1_10_unc["n_exp"]), 2: (a2_5_unc["rssi0_dbm"], a2_5_unc["n_exp"]), 3: (a3_4_near["rssi0_dbm"], a3_4_near["n_exp"])}),
        ("FS_N2_PER_ANT", "Ruang Bebas 1-Arah (n = 2,0, RSSI₀ Per-Antena)", {1: (p1_cb4["rssi0_dbm"], 2.0), 2: (p2_cb4["rssi0_dbm"], 2.0), 3: (p3_cb4["rssi0_dbm"], 2.0)}),
        ("FS_G4_PER_ANT", "Backscatter 2-Arah (γ = 4,0, RSSI₀ Per-Antena)", {1: (p1_cb4["rssi0_dbm"], 4.0), 2: (p2_cb4["rssi0_dbm"], 4.0), 3: (p3_cb4["rssi0_dbm"], 4.0)}),
    ]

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
        "BEST_PREFIX_K4_DIRECT",
        "BEST_PREFIX_K3_DIRECT",
        "BEST_COMB_K3_DIRECT",
        "UNCENS_CLEAN_DIRECT",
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
                tot_w = tot_ok = tot_ins = tot_ano = 0
                sxy_valid: list[float] = []
                w_errs_all: list[float] = []

                for name, (gx, gy), *_ in U_GRID:
                    dur, per_p = u_ts_series[name]
                    n_wins = int(dur // win_s)
                    xs_ok: list[float] = []
                    ys_ok: list[float] = []
                    es_ok: list[float] = []
                    n_ins = n_ano = 0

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
                        "terkini_pct": 100.0 * n_ok / n_wins if n_wins else 0.0,
                        "insufficient_pct": 100.0 * n_ins / n_wins if n_wins else 0.0,
                        "anomalous_pct": 100.0 * n_ano / n_wins if n_wins else 0.0,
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
    p_dir = CHARTS_DIR / "grid-2d-per-point"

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
        extra_annotation=("2026-12-07 13:39:30", "2026-12-07 14:04:45", "Gangguan Forklift & Jeda Daya\n(Dieksklusi)"),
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

    # 3. Three 2D aggregate summary charts
    fk, fl = ctx["featured_key"], ctx["featured_label"]
    p = s_dir / "01_grid_2d_peta_vektor_ringkasan.png"
    plot_2d_summary_vector_maps(p, ctx["eval_settled"], fk, fl)
    created.append(p)

    p = s_dir / "02_grid_2d_perbandingan_galat_dan_zona.png"
    plot_2d_error_and_zone_comparison(p, ctx["eval_settled"], fk, fl)
    created.append(p)

    p = s_dir / "03_grid_2d_presisi_dan_fallback_jendela.png"
    plot_2d_repeatability_and_fallback(p, ctx["sw_summary"], fk, fl)
    created.append(p)

    # 4. Nine dedicated per-point unified 2D trilateration maps (U01-U09)
    for pt_tuple in U_GRID:
        name = pt_tuple[0]
        p = p_dir / f"{name.lower()}_peta_trilaterasi_2d.png"
        plot_single_point_2d_map(p, pt_tuple, ctx["u_raw_stats"][name], ctx["eval_settled"], ctx["sw_summary"], fk, fl)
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


def audit_markdown_reports(ctx: dict) -> None:
    """Verify key numeric figures in README.md and reports/01..05 match CSVs verbatim."""
    mismatches: list[str] = []

    def expect_substr(md_path: Path, token: str, desc: str) -> None:
        if not md_path.exists():
            mismatches.append(f"Missing report: {md_path.name}")
            return
        text = md_path.read_text(encoding="utf-8")
        if token not in text:
            mismatches.append(f"{md_path.name} missing {desc}: expected `{token}`")

    r01 = REPORTS_DIR / "01-calibration-rssi-timelines.md"
    for ant in ("A1", "A2", "A3"):
        n_tot = ctx["selected_by_ant"][ant]["ALL_RAW"]["n_samples_raw"]
        expect_substr(r01, fmt_int_id(n_tot), f"{ant} clean calibration sample total")

    r02 = REPORTS_DIR / "02-ldpl-calibration-and-subset-search.md"
    for ant in ("A1", "A2", "A3"):
        for tag in ("ALL_RAW", "BEST_COMB_K4"):
            rec = ctx["selected_by_ant"][ant][tag]
            expect_substr(r02, fmt_id(rec["n_exp"], 3), f"{ant} {tag} n_exp")
            expect_substr(r02, fmt_id(rec["r2_sample"], 4), f"{ant} {tag} r2_sample")
        for tag in ("ALL_TM20", "BEST_COMB_K4_TM20"):
            rec = ctx["selected_by_ant"][ant][tag]
            expect_substr(r02, fmt_id(rec["n_exp_tm20"], 3), f"{ant} {tag} n_exp_tm20")
            expect_substr(r02, fmt_id(rec["r2_sample_tm20_on_raw"], 4), f"{ant} {tag} r2_sample_tm20")

    r03 = REPORTS_DIR / "03-grid-3x3-rssi-timelines.md"
    for name, *_ in U_GRID:
        c1 = ctx["u_raw_stats"][name]["counts"][1]
        expect_substr(r03, fmt_int_id(c1), f"{name} Port 1 count")

    r04 = REPORTS_DIR / "04-grid-3x3-evaluation-summary.md"
    for mkey in ("ALL_RAW", "ALL_TM20", ctx["featured_key"], "BEST_COMB_K4_TM20", "BEST_PREFIX_K4_DIRECT", "FS_N2_PER_ANT", "FS_G4_PER_ANT"):
        res = ctx["eval_settled"][(mkey, "TM20")]
        expect_substr(r04, fmt_id(res["mae_m"], 3), f"{mkey} TM20 MAE")
        expect_substr(r04, fmt_id(res["rmse_m"], 3), f"{mkey} TM20 RMSE")

    r05 = REPORTS_DIR / "05-grid-3x3-per-point-catalog.md"
    fk = ctx["featured_key"]
    for name, *_ in U_GRID:
        for mk in (fk, "BEST_COMB_K4_TM20", "ALL_RAW", "ALL_TM20"):
            ek = ctx["eval_settled"][(mk, "TM20")]["points"][name]["err_m"]
            expect_substr(r05, fmt_id(ek, 3), f"{name} {mk} e_k")

    readme = THESIS_FD_ROOT / "README.md"
    expect_substr(readme, fmt_id(ctx["eval_settled"][(fk, "TM20")]["mae_m"], 3), "README featured MAE")
    expect_substr(readme, fmt_id(ctx["eval_settled"][("BEST_COMB_K4_TM20", "TM20")]["mae_m"], 3), "README BEST_TM20 MAE")
    expect_substr(readme, fmt_id(ctx["eval_settled"][("ALL_RAW", "TM20")]["mae_m"], 3), "README ALL_RAW MAE")
    expect_substr(readme, fmt_id(ctx["eval_settled"][("ALL_TM20", "TM20")]["mae_m"], 3), "README ALL_TM20 MAE")
    expect_substr(readme, fmt_id(ctx["eval_settled"][("FS_N2_PER_ANT", "TM20")]["mae_m"], 3), "README n=2.0 MAE")
    expect_substr(readme, fmt_id(ctx["eval_settled"][("FS_G4_PER_ANT", "TM20")]["mae_m"], 3), "README gamma=4.0 MAE")

    if mismatches:
        raise AssertionError("THESIS REPORT AUDIT FAILED:\n  - " + "\n  - ".join(mismatches))
    print("THESIS REPORT AUDIT PASSED: 0 numeric mismatches across README.md and reports/01..05.")


def print_summary(ctx: dict) -> None:
    print("\n=== 1D EXHAUSTIVE COMBINATION SEARCH SUMMARY (2,065 SUBSETS, RAW & TM20 3D-LDPL) ===")
    for ant in ("A1", "A2", "A3"):
        print(f"\n[{ant}] total combinations = {len(ctx['combos_by_ant'][ant])}")
        for tag in ("ALL_RAW", "BEST_PREFIX_1M_K4", "BEST_PREFIX_1M_K3", "BEST_CONTIG_ANY_K4", "BEST_COMB_K4", "BEST_COMB_K3"):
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

    print(f"\n=== FEATURED PHYSICALLY CONTIGUOUS MODEL: {ctx['featured_key']} ({ctx['featured_label']}) ===")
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
    ap.add_argument("--audit-reports", action="store_true", help="Audit numeric parity in README.md and reports/01..05.")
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
