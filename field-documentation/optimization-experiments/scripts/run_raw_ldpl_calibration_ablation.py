#!/usr/bin/env python3
"""Zero-Leakage Deterministic Ablation: Unfiltered Raw-RSSI vs. Truncated Mean 3D-LDPL Calibration.

Reads immutable Setup v2 URA4 CSVs strictly read-only from:
  ../../campaigns/02-revised-v2/datasets/
    - raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv
    - raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv

Compares three 1D 3D-LDPL calibration methods across all 7 Setup v2 antenna scopes:
  1. RAW_POOLED_OLS : Sample-level OLS directly over ALL raw valid RSSI observations
                      (no trimming, no per-distance aggregation; preserves shadow fading X_sigma).
  2. RAW_MEAN_OLS   : Equal-weight OLS over per-distance arithmetic raw means (zero trimming).
  3. TM20_OLS       : Canonical baseline OLS over per-distance Truncated Mean (alpha = 0.20).

Downstream 2D evaluation on U01-U09 (zero leakage, pre-evaluation calibration only):
  - results/06_raw_vs_tm20_calibration_1d.csv          (21 1D models)
  - results/07_raw_cal_2d_settled_matrix.csv           (48 2D settled combinations)
  - results/08_raw_cal_2d_sliding_window_matrix.csv    (96 2D sliding-window combinations)
  - charts/09_raw_vs_tm20_1d_ldpl_scatter_and_curves.png
  - charts/10_raw_vs_tm20_2d_accuracy_and_window_precision.png

Dependencies: Python stdlib + numpy + scipy + matplotlib (zero pandas).
"""

from __future__ import annotations

import argparse
import csv
import math
from datetime import datetime
from pathlib import Path
from typing import Iterable

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import minimize

# ---------------------------------------------------------------------------
# Paths & Locked Physical Setup v2 Constants (Identical to run_offline_optimization.py)
# ---------------------------------------------------------------------------
OPT_ROOT = Path(__file__).resolve().parent.parent
FIELD_ROOT = OPT_ROOT.parent
V2_DATASETS = FIELD_ROOT / "campaigns" / "02-revised-v2" / "datasets"
RESULTS_DIR = OPT_ROOT / "results"
CHARTS_DIR = OPT_ROOT / "charts"

CSV_DAY1 = V2_DATASETS / "raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv"
CSV_DAY2 = V2_DATASETS / "raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv"
TAG05_EPC = "E280689400004035E34544F1"

ANCHORS_2D = {
    1: (0.70, 3.30),
    2: (0.70, 6.30),
    3: (3.70, 6.30),
}
OBS_BOUNDS = ((0.70, 3.70), (3.30, 6.30))
DH_DAY1 = 1.25
DH_DAY2 = 1.20
EPS_MAX = 2.50
DPI = 190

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
A1_CORE_DXY = {1.00, 1.50, 2.00, 2.50, 3.00, 3.50}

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

T05_DAY2_RELOC = ("2026-12-07 13:30:20", "2026-12-07 13:31:59")

U_GRID = [
    ("U01", (1.10, 5.90), "2026-12-07 15:15:30", "2026-12-07 15:18:15", "inside"),
    ("U02", (2.20, 5.90), "2026-12-07 15:10:45", "2026-12-07 15:13:25", "inside"),
    ("U03", (3.30, 5.90), "2026-12-07 15:02:45", "2026-12-07 15:06:30", "boundary"),
    ("U04", (1.10, 4.80), "2026-12-07 15:20:15", "2026-12-07 15:23:15", "inside"),
    ("U05", (2.20, 4.80), "2026-12-07 15:26:00", "2026-12-07 15:28:45", "boundary"),
    ("U06", (3.30, 4.80), "2026-12-07 14:56:15", "2026-12-07 14:59:10", "outside"),
    ("U07", (1.10, 3.70), "2026-12-07 14:33:15", "2026-12-07 14:34:55", "boundary"),
    ("U08", (2.20, 3.70), "2026-12-07 14:39:15", "2026-12-07 14:41:50", "outside"),
    ("U09", (3.30, 3.70), "2026-12-07 14:49:00", "2026-12-07 14:51:55", "outside"),
]


# ---------------------------------------------------------------------------
# Helpers & Primitives
# ---------------------------------------------------------------------------
def fmt_id(val: float, dec: int = 2) -> str:
    return f"{val:.{dec}f}".replace(".", ",")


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


def load_csv(path: Path, filter_epc: str | None = None) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if filter_epc is not None:
        rows = [r for r in rows if r.get("epc", "").strip() == filter_epc]
    return rows


def write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        for r in rows:
            writer.writerow(r)


def configure_mpl() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 9.5,
            "axes.titlesize": 11.0,
            "axes.titleweight": "bold",
            "axes.labelsize": 9.8,
            "axes.labelweight": "bold",
            "xtick.labelsize": 8.6,
            "ytick.labelsize": 8.6,
            "legend.fontsize": 8.1,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.28,
            "grid.linestyle": "--",
            "figure.facecolor": "white",
            "axes.facecolor": "#fcfcfd",
        }
    )


# ---------------------------------------------------------------------------
# 1D 3D-LDPL Fitting: Pooled Raw, Raw Mean, & Truncated Mean
# ---------------------------------------------------------------------------
def eval_fit_metrics(
    rssi0: float,
    n_exp: float,
    d3d_pts: np.ndarray,
    y_rawmean_pts: np.ndarray,
    y_tm20_pts: np.ndarray,
    x_all: np.ndarray,
    y_all: np.ndarray,
    method: str,
) -> dict[str, float]:
    x_pts = np.log10(d3d_pts)
    yhat_pts = rssi0 - 10.0 * n_exp * x_pts
    yhat_all = rssi0 - 10.0 * n_exp * x_all

    # Point-level against arithmetic raw means (apples-to-apples across all 3 methods)
    ss_res_rm = float(np.sum((y_rawmean_pts - yhat_pts) ** 2))
    ss_tot_rm = float(np.sum((y_rawmean_pts - np.mean(y_rawmean_pts)) ** 2))
    r2_pt_rawmean = 1.0 - ss_res_rm / ss_tot_rm if ss_tot_rm > 0 else 0.0
    rmse_pt_rawmean = math.sqrt(ss_res_rm / len(y_rawmean_pts))

    # Native training target fit
    if method == "TM20_OLS":
        ss_res_nat = float(np.sum((y_tm20_pts - yhat_pts) ** 2))
        ss_tot_nat = float(np.sum((y_tm20_pts - np.mean(y_tm20_pts)) ** 2))
        r2_native = 1.0 - ss_res_nat / ss_tot_nat if ss_tot_nat > 0 else 0.0
        rmse_native = math.sqrt(ss_res_nat / len(y_tm20_pts))
    elif method == "RAW_MEAN_OLS":
        r2_native = r2_pt_rawmean
        rmse_native = rmse_pt_rawmean
    else:  # RAW_POOLED_OLS
        ss_res_nat = float(np.sum((y_all - yhat_all) ** 2))
        ss_tot_nat = float(np.sum((y_all - np.mean(y_all)) ** 2))
        r2_native = 1.0 - ss_res_nat / ss_tot_nat if ss_tot_nat > 0 else 0.0
        rmse_native = math.sqrt(ss_res_nat / len(y_all))

    # Sample-level across ALL raw valid observations (honest shadow fading X_sigma)
    ss_res_all = float(np.sum((y_all - yhat_all) ** 2))
    ss_tot_all = float(np.sum((y_all - np.mean(y_all)) ** 2))
    r2_sample_raw = 1.0 - ss_res_all / ss_tot_all if ss_tot_all > 0 else 0.0
    sigma_sample_db = math.sqrt(ss_res_all / max(1, len(y_all) - 2))

    return {
        "rssi0": float(rssi0),
        "n_exp": float(n_exp),
        "r2_native": float(r2_native),
        "rmse_native_db": float(rmse_native),
        "r2_pt_rawmean": float(r2_pt_rawmean),
        "rmse_pt_rawmean_db": float(rmse_pt_rawmean),
        "r2_sample_raw": float(r2_sample_raw),
        "sigma_sample_db": float(sigma_sample_db),
        "n_raw_samples": int(len(y_all)),
    }


def fit_three_methods(
    dxy_list: list[float],
    raw_arrays: list[np.ndarray],
    delta_h: float,
) -> dict[str, dict[str, float]]:
    d3d_pts = np.sqrt(np.asarray(dxy_list, dtype=float) ** 2 + delta_h**2)
    x_pts = np.log10(d3d_pts)
    y_rawmean_pts = np.array([float(np.mean(a)) for a in raw_arrays], dtype=float)
    y_tm20_pts = np.array([truncated_mean(a, 0.20) for a in raw_arrays], dtype=float)

    x_all = np.concatenate([np.full(len(a), x_pts[i], dtype=float) for i, a in enumerate(raw_arrays)])
    y_all = np.concatenate(raw_arrays)

    # 1. TM20_OLS (baseline)
    s_tm, b_tm = np.polyfit(x_pts, y_tm20_pts, 1)
    # 2. RAW_MEAN_OLS (unfiltered arithmetic mean per point)
    s_rm, b_rm = np.polyfit(x_pts, y_rawmean_pts, 1)
    # 3. RAW_POOLED_OLS (all raw valid readings pooled directly)
    s_rp, b_rp = np.polyfit(x_all, y_all, 1)

    out = {
        "TM20_OLS": eval_fit_metrics(b_tm, -s_tm / 10.0, d3d_pts, y_rawmean_pts, y_tm20_pts, x_all, y_all, "TM20_OLS"),
        "RAW_MEAN_OLS": eval_fit_metrics(
            b_rm, -s_rm / 10.0, d3d_pts, y_rawmean_pts, y_tm20_pts, x_all, y_all, "RAW_MEAN_OLS"
        ),
        "RAW_POOLED_OLS": eval_fit_metrics(
            b_rp, -s_rp / 10.0, d3d_pts, y_rawmean_pts, y_tm20_pts, x_all, y_all, "RAW_POOLED_OLS"
        ),
    }
    return out


# ---------------------------------------------------------------------------
# Spatial Solvers & Temporal Filters (Identical to run_offline_optimization.py)
# ---------------------------------------------------------------------------
def invert_3d_ldpl(rssi: float, rssi0: float, n_exp: float, delta_h: float = DH_DAY2) -> tuple[float, float, bool]:
    d3d = 10.0 ** ((rssi0 - rssi) / (10.0 * n_exp))
    clamped = d3d < delta_h
    d_xy = math.sqrt(max(0.0, d3d * d3d - delta_h * delta_h))
    return d_xy, d3d, clamped


def solve_2d_lls_canonical(d_xy: list[float]) -> tuple[float, float]:
    x1, y1 = ANCHORS_2D[1]
    r1 = d_xy[0]
    a_rows, b_rows = [], []
    for port, ri in [(2, d_xy[1]), (3, d_xy[2])]:
        xi, yi = ANCHORS_2D[port]
        a_rows.append([2.0 * (xi - x1), 2.0 * (yi - y1)])
        b_rows.append(r1**2 - ri**2 + xi**2 - x1**2 + yi**2 - y1**2)
    sol, *_ = np.linalg.lstsq(np.asarray(a_rows, float), np.asarray(b_rows, float), rcond=None)
    return float(sol[0]), float(sol[1])


def solve_3d_nls_bounded(d3d_hat: list[float], delta_h: float = DH_DAY2) -> tuple[float, float]:
    def loss(xy: np.ndarray) -> float:
        x, y = float(xy[0]), float(xy[1])
        total = 0.0
        for p in (1, 2, 3):
            ax, ay = ANCHORS_2D[p]
            d_pred = math.sqrt((x - ax) ** 2 + (y - ay) ** 2 + delta_h**2)
            total += (d_pred - d3d_hat[p - 1]) ** 2
        return total

    res = minimize(loss, [2.20, 4.80], bounds=OBS_BOUNDS, method="L-BFGS-B")
    return float(res.x[0]), float(res.x[1])


def geom_residual_2d(xh: float, yh: float, d_xy: list[float]) -> float:
    return math.sqrt(
        sum((math.hypot(xh - ANCHORS_2D[p][0], yh - ANCHORS_2D[p][1]) - d_xy[p - 1]) ** 2 for p in (1, 2, 3))
    )


def geom_residual_3d(xh: float, yh: float, d3d: list[float], delta_h: float = DH_DAY2) -> float:
    return math.sqrt(
        sum(
            (math.sqrt((xh - ANCHORS_2D[p][0]) ** 2 + (yh - ANCHORS_2D[p][1]) ** 2 + delta_h**2) - d3d[p - 1]) ** 2
            for p in (1, 2, 3)
        )
    )


def apply_temporal_filter(coords: list[tuple[float, float]], mode: str) -> list[tuple[float, float]]:
    if not coords or mode == "NONE":
        return list(coords)
    if mode == "KALMAN_1D":
        q_var, r_var = 0.005, 0.16
        x_hat, y_hat = coords[0]
        p_x, p_y = 0.5, 0.5
        out = [(x_hat, y_hat)]
        for x_meas, y_meas in coords[1:]:
            p_x += q_var
            k_x = p_x / (p_x + r_var)
            x_hat = x_hat + k_x * (x_meas - x_hat)
            p_x = (1.0 - k_x) * p_x

            p_y += q_var
            k_y = p_y / (p_y + r_var)
            y_hat = y_hat + k_y * (y_meas - y_hat)
            p_y = (1.0 - k_y) * p_y
            out.append((x_hat, y_hat))
        return out
    raise ValueError(f"Unsupported filter mode: {mode}")


def classify_regime(cal_method: str, inf_agg: str) -> str:
    if cal_method == "TM20_OLS" and inf_agg == "TM20":
        return "A_BASELINE_TM20"
    if cal_method != "TM20_OLS" and inf_agg == "TM20":
        return "B_RAW_CAL_TM20_INF"
    if cal_method != "TM20_OLS" and inf_agg == "RAW_MEAN":
        return "C_PURE_RAW_E2E"
    return "D_TM20_CAL_RAW_INF"


# ---------------------------------------------------------------------------
# Main Pipeline
# ---------------------------------------------------------------------------
def run_all(verify_only: bool = False, audit_reports: bool = False) -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    rows_d1 = load_csv(CSV_DAY1, filter_epc=TAG05_EPC)
    rows_d2 = load_csv(CSV_DAY2, filter_epc=TAG05_EPC)

    def extract_raw_by_window(rows: list[dict[str, str]], windows: list[tuple[float, str, str]], port: int):
        dxy_l: list[float] = []
        arr_l: list[np.ndarray] = []
        for dxy, t0, t1 in windows:
            vals = [
                float(r["rssi_dbm"])
                for r in rows
                if t0 <= r["received_at_wita"][:19] <= t1 and int(r["antenna_port"]) == port
            ]
            dxy_l.append(dxy)
            arr_l.append(np.asarray(vals, dtype=float))
        return dxy_l, arr_l

    a1_d, a1_arr = extract_raw_by_window(rows_d1, A1_DAY1_WINDOWS, 1)
    a2_d, a2_arr = extract_raw_by_window(rows_d1, A2_DAY1_WINDOWS, 2)
    a3_d, a3_arr = extract_raw_by_window(rows_d2, A3_DAY2_WINDOWS, 3)

    a1_core_idx = [i for i, d in enumerate(a1_d) if d in A1_CORE_DXY]

    scopes = [
        ("A1_11PT", "A1 (Port 1)", "Day 1 (1,00-3,50 m)", DH_DAY1, a1_d, a1_arr),
        ("A1_10PT_UNCENS", "A1 (Port 1)", "Day 1 (1,00-3,25 m)", DH_DAY1, a1_d[:10], a1_arr[:10]),
        (
            "A1_6PT_CORE",
            "A1 (Port 1)",
            "Day 1 Core 6-pt",
            DH_DAY1,
            [a1_d[i] for i in a1_core_idx],
            [a1_arr[i] for i in a1_core_idx],
        ),
        ("A2_6PT", "A2 (Port 2)", "Day 1 (1,00-3,00 m)", DH_DAY1, a2_d, a2_arr),
        ("A2_5PT_UNCENS", "A2 (Port 2)", "Day 1 (1,00-2,75 m)", DH_DAY1, a2_d[:5], a2_arr[:5]),
        ("A3_4PT_NEAR", "A3 (Port 3)", "Day 2 (1,00-2,50 m)", DH_DAY2, a3_d[:4], a3_arr[:4]),
        ("A3_6PT_FULL", "A3 (Port 3)", "Day 2 (1,00-3,50 m)", DH_DAY2, a3_d, a3_arr),
    ]

    # -----------------------------------------------------------------------
    # 1. 1D Calibration Matrix (7 scopes x 3 methods = 21 models)
    # -----------------------------------------------------------------------
    cal_lookup: dict[tuple[str, str], dict[str, float]] = {}
    cal_csv_rows: list[dict] = []
    for scope_id, ant_label, scope_desc, dh, dxy_s, arr_s in scopes:
        res_by_m = fit_three_methods(dxy_s, arr_s, dh)
        tm_ref = res_by_m["TM20_OLS"]
        for method in ("TM20_OLS", "RAW_MEAN_OLS", "RAW_POOLED_OLS"):
            res = res_by_m[method]
            cal_lookup[(scope_id, method)] = res
            r2_gate_val = res["r2_native"] if method == "TM20_OLS" else res["r2_pt_rawmean"]
            gate_pt = "PASS" if (r2_gate_val >= 0.85 and res["n_exp"] >= 1.10) else "FAIL"
            cal_csv_rows.append(
                {
                    "scope_id": scope_id,
                    "antenna": ant_label,
                    "scope_desc": scope_desc,
                    "cal_method": method,
                    "n_points": len(dxy_s),
                    "n_raw_samples": res["n_raw_samples"],
                    "delta_h_m": f"{dh:.2f}",
                    "rssi0_dbm": f"{res['rssi0']:.4f}",
                    "n_exp": f"{res['n_exp']:.4f}",
                    "delta_rssi0_vs_tm20_db": f"{res['rssi0'] - tm_ref['rssi0']:+.4f}",
                    "delta_n_vs_tm20": f"{res['n_exp'] - tm_ref['n_exp']:+.4f}",
                    "r2_native": f"{res['r2_native']:.4f}",
                    "rmse_native_db": f"{res['rmse_native_db']:.4f}",
                    "r2_pt_rawmean": f"{res['r2_pt_rawmean']:.4f}",
                    "rmse_pt_rawmean_db": f"{res['rmse_pt_rawmean_db']:.4f}",
                    "r2_sample_raw": f"{res['r2_sample_raw']:.4f}",
                    "sigma_sample_db": f"{res['sigma_sample_db']:.4f}",
                    "gate_pt_pass": gate_pt,
                }
            )

    cal_fields = [
        "scope_id",
        "antenna",
        "scope_desc",
        "cal_method",
        "n_points",
        "n_raw_samples",
        "delta_h_m",
        "rssi0_dbm",
        "n_exp",
        "delta_rssi0_vs_tm20_db",
        "delta_n_vs_tm20",
        "r2_native",
        "rmse_native_db",
        "r2_pt_rawmean",
        "rmse_pt_rawmean_db",
        "r2_sample_raw",
        "sigma_sample_db",
        "gate_pt_pass",
    ]
    write_csv(RESULTS_DIR / "06_raw_vs_tm20_calibration_1d.csv", cal_fields, cal_csv_rows)

    # Pre-evaluation Day-2 T05_RELOC re-anchoring (ZERO U01-U09 leakage!)
    sub_t05_d2 = [r for r in rows_d2 if T05_DAY2_RELOC[0] <= r["received_at_wita"][:19] <= T05_DAY2_RELOC[1]]
    t05_d2_by_port_raw = {
        p: float(np.mean([float(r["rssi_dbm"]) for r in sub_t05_d2 if int(r["antenna_port"]) == p])) for p in (1, 2, 3)
    }
    t05_d2_by_port_tm20 = {
        p: truncated_mean([float(r["rssi_dbm"]) for r in sub_t05_d2 if int(r["antenna_port"]) == p], 0.20)
        for p in (1, 2, 3)
    }
    d3d_t05_d2 = math.hypot(math.hypot(2.20 - 0.70, 4.80 - 3.30), DH_DAY2)

    def build_profile(setup: str, method: str) -> dict[int, tuple[float, float]]:
        t05_ref = t05_d2_by_port_tm20 if method == "TM20_OLS" else t05_d2_by_port_raw
        if setup == "A2CAL_6PT_H1":
            c = cal_lookup[("A2_6PT", method)]
            return {p: (c["rssi0"], c["n_exp"]) for p in (1, 2, 3)}
        if setup == "A2CAL_5PT_T05H2":
            n2 = cal_lookup[("A2_5PT_UNCENS", method)]["n_exp"]
            return {p: (t05_ref[p] + 10.0 * n2 * math.log10(d3d_t05_d2), n2) for p in (1, 2, 3)}
        if setup == "PERANC_MIX":
            c1 = cal_lookup[("A1_11PT", method)]
            c2 = cal_lookup[("A2_6PT", method)]
            c3 = cal_lookup[("A3_4PT_NEAR", method)]
            return {
                1: (c1["rssi0"], c1["n_exp"]),
                2: (c2["rssi0"], c2["n_exp"]),
                3: (c3["rssi0"], c3["n_exp"]),
            }
        if setup == "PERANC_UNCENS_T05H2":
            n_map = {
                1: cal_lookup[("A1_10PT_UNCENS", method)]["n_exp"],
                2: cal_lookup[("A2_5PT_UNCENS", method)]["n_exp"],
                3: cal_lookup[("A3_4PT_NEAR", method)]["n_exp"],
            }
            return {p: (t05_ref[p] + 10.0 * n_map[p] * math.log10(d3d_t05_d2), n_map[p]) for p in (1, 2, 3)}
        raise ValueError(setup)

    # -----------------------------------------------------------------------
    # 2. Pre-Extract U01-U09 Evaluation Data
    # -----------------------------------------------------------------------
    u_data = {}
    u_ts_rows = {}
    for name, gt, t0, t1, zone in U_GRID:
        sub_all = [r for r in rows_d2 if t0 <= r["received_at_wita"][:19] <= t1]
        by_p_rows = {p: [r for r in sub_all if int(r["antenna_port"]) == p] for p in (1, 2, 3)}
        by_p_rssi = {p: [float(r["rssi_dbm"]) for r in by_p_rows[p]] for p in (1, 2, 3)}
        u_data[name] = {
            "gt": gt,
            "zone": zone,
            "aggs": {
                "RAW_MEAN": {p: float(np.mean(by_p_rssi[p])) for p in (1, 2, 3)},
                "TM20": {p: truncated_mean(by_p_rssi[p], 0.20) for p in (1, 2, 3)},
            },
        }
        dt0, dt1 = parse_ts(t0), parse_ts(t1)
        dur = (dt1 - dt0).total_seconds()
        per_p = {
            p: [((parse_ts(r["received_at_wita"]) - dt0).total_seconds(), float(r["rssi_dbm"])) for r in by_p_rows[p]]
            for p in (1, 2, 3)
        }
        u_ts_rows[name] = (dur, per_p)

    # -----------------------------------------------------------------------
    # 3. 2D Settled Evaluation Matrix (4 setups x 3 methods x 2 aggs x 2 solvers = 48)
    # -----------------------------------------------------------------------
    setups_2d = ["A2CAL_6PT_H1", "A2CAL_5PT_T05H2", "PERANC_MIX", "PERANC_UNCENS_T05H2"]
    cal_methods = ["TM20_OLS", "RAW_MEAN_OLS", "RAW_POOLED_OLS"]
    inf_aggs = ["TM20", "RAW_MEAN"]
    solvers = ["LLS_2D", "NLS_3D_BOUNDED"]

    settled_rows: list[dict] = []
    for setup in setups_2d:
        for cm in cal_methods:
            params = build_profile(setup, cm)
            for inf_agg in inf_aggs:
                for slv in solvers:
                    errs_by_pt = {}
                    zone_errs = {"inside": [], "boundary": [], "outside": []}
                    clamps = 0
                    for name, gt, _, _, zone in U_GRID:
                        rv = [u_data[name]["aggs"][inf_agg][p] for p in (1, 2, 3)]
                        dxy_l, d3d_l = [], []
                        for p in (1, 2, 3):
                            dxy, d3d, cl = invert_3d_ldpl(rv[p - 1], params[p][0], params[p][1], DH_DAY2)
                            if cl and slv == "LLS_2D":
                                clamps += 1
                            dxy_l.append(dxy)
                            d3d_l.append(d3d)
                        if slv == "LLS_2D":
                            xh, yh = solve_2d_lls_canonical(dxy_l)
                        else:
                            xh, yh = solve_3d_nls_bounded(d3d_l, delta_h=DH_DAY2)
                        ek = math.hypot(xh - gt[0], yh - gt[1])
                        errs_by_pt[name] = ek
                        zone_errs[zone].append(ek)

                    all_e = np.array([errs_by_pt[n] for n, *_ in U_GRID], dtype=float)
                    rec = {
                        "cal_setup": setup,
                        "cal_method": cm,
                        "inf_agg": inf_agg,
                        "regime": classify_regime(cm, inf_agg),
                        "solver_id": slv,
                        "mae_m": f"{float(np.mean(all_e)):.4f}",
                        "rmse_m": f"{float(np.sqrt(np.mean(all_e**2))):.4f}",
                        "max_err_m": f"{float(np.max(all_e)):.4f}",
                        "inside_mae_m": f"{float(np.mean(zone_errs['inside'])):.4f}",
                        "boundary_mae_m": f"{float(np.mean(zone_errs['boundary'])):.4f}",
                        "outside_mae_m": f"{float(np.mean(zone_errs['outside'])):.4f}",
                        "sub1m_count": int(np.sum(all_e < 1.0)),
                        "clamps_27": clamps,
                        "clamps_pct": f"{100.0 * clamps / 27.0:.1f}",
                    }
                    for n, *_ in U_GRID:
                        rec[f"e_{n}"] = f"{errs_by_pt[n]:.3f}"
                    settled_rows.append(rec)

    settled_fields = [
        "cal_setup",
        "cal_method",
        "inf_agg",
        "regime",
        "solver_id",
        "mae_m",
        "rmse_m",
        "max_err_m",
        "inside_mae_m",
        "boundary_mae_m",
        "outside_mae_m",
        "sub1m_count",
        "clamps_27",
        "clamps_pct",
    ] + [f"e_{n}" for n, *_ in U_GRID]
    write_csv(RESULTS_DIR / "07_raw_cal_2d_settled_matrix.csv", settled_fields, settled_rows)

    # -----------------------------------------------------------------------
    # 4. 2D Sliding-Window Matrix (2 setups x 3 methods x 2 aggs x 2 solvers x 2 win x 2 filt = 96)
    # -----------------------------------------------------------------------
    win_setups = ["A2CAL_6PT_H1", "PERANC_UNCENS_T05H2"]
    win_rows: list[dict] = []
    m_min = 5

    for setup in win_setups:
        for cm in cal_methods:
            params = build_profile(setup, cm)
            for inf_agg in inf_aggs:
                for slv in solvers:
                    for win_sec in (2.5, 3.0):
                        tot_w, insuf, anom, ok = 0, 0, 0, 0
                        u09_tot, u09_ok = 0, 0
                        raw_seq_by_pt: dict[str, list[tuple[float, float]]] = {}
                        for name, gt, _, _, _ in U_GRID:
                            dur, per_p = u_ts_rows[name]
                            n_win = int(dur // win_sec)
                            buckets = [{1: [], 2: [], 3: []} for _ in range(n_win)]
                            for p in (1, 2, 3):
                                for sec, rs in per_p[p]:
                                    idx = int(sec // win_sec)
                                    if 0 <= idx < n_win:
                                        buckets[idx][p].append(rs)
                            seq = []
                            for b in buckets:
                                tot_w += 1
                                if name == "U09":
                                    u09_tot += 1
                                if any(len(b[p]) < m_min for p in (1, 2, 3)):
                                    insuf += 1
                                    continue
                                if inf_agg == "TM20":
                                    rv = [truncated_mean(b[p], 0.20) for p in (1, 2, 3)]
                                else:
                                    rv = [float(np.mean(b[p])) for p in (1, 2, 3)]
                                dxy_l, d3d_l = [], []
                                for p in (1, 2, 3):
                                    dxy, d3d, _ = invert_3d_ldpl(rv[p - 1], params[p][0], params[p][1], DH_DAY2)
                                    dxy_l.append(dxy)
                                    d3d_l.append(d3d)
                                if slv == "LLS_2D":
                                    xh, yh = solve_2d_lls_canonical(dxy_l)
                                    res_g = geom_residual_2d(xh, yh, dxy_l)
                                else:
                                    xh, yh = solve_3d_nls_bounded(d3d_l, delta_h=DH_DAY2)
                                    res_g = geom_residual_3d(xh, yh, d3d_l, delta_h=DH_DAY2)
                                if res_g > EPS_MAX:
                                    anom += 1
                                    continue
                                ok += 1
                                if name == "U09":
                                    u09_ok += 1
                                seq.append((xh, yh))
                            raw_seq_by_pt[name] = seq

                        for tf in ("NONE", "KALMAN_1D"):
                            sx_l, sy_l, sxy_l, mae_l, pt_mse_l = [], [], [], [], []
                            sxy_by_pt = {}
                            for name, gt, _, _, _ in U_GRID:
                                filt = apply_temporal_filter(raw_seq_by_pt[name], tf)
                                if len(filt) >= 2:
                                    xs = np.array([c[0] for c in filt])
                                    ys = np.array([c[1] for c in filt])
                                    sx = float(np.std(xs, ddof=1))
                                    sy = float(np.std(ys, ddof=1))
                                    sxy = math.hypot(sx, sy)
                                    sx_l.append(sx)
                                    sy_l.append(sy)
                                    sxy_l.append(sxy)
                                    sxy_by_pt[name] = sxy
                                    es = np.hypot(xs - gt[0], ys - gt[1])
                                    mae_l.append(float(np.mean(es)))
                                    pt_mse_l.append(float(np.mean(es**2)))
                                else:
                                    sxy_by_pt[name] = float("nan")
                            win_rows.append(
                                {
                                    "cal_setup": setup,
                                    "cal_method": cm,
                                    "inf_agg": inf_agg,
                                    "regime": classify_regime(cm, inf_agg),
                                    "solver_id": slv,
                                    "win_sec": f"{win_sec:.1f}",
                                    "m_min": m_min,
                                    "temporal_filter": tf,
                                    "total_win": tot_w,
                                    "valid_ok": ok,
                                    "ok_pct": f"{100.0 * ok / tot_w:.1f}",
                                    "insuf_pct": f"{100.0 * insuf / tot_w:.1f}",
                                    "anom_pct": f"{100.0 * anom / tot_w:.1f}",
                                    "u09_ok_pct": f"{100.0 * u09_ok / max(1, u09_tot):.1f}",
                                    "mean_sx_m": f"{float(np.mean(sx_l)):.4f}",
                                    "mean_sy_m": f"{float(np.mean(sy_l)):.4f}",
                                    "mean_sxy_m": f"{float(np.mean(sxy_l)):.4f}",
                                    "u05_sxy_m": f"{sxy_by_pt['U05']:.4f}",
                                    "u08_sxy_m": f"{sxy_by_pt['U08']:.4f}",
                                    "mean_win_mae_m": f"{float(np.mean(mae_l)):.4f}",
                                    "win_rmse_m": f"{math.sqrt(float(np.mean(pt_mse_l))):.4f}",
                                }
                            )

    win_fields = [
        "cal_setup",
        "cal_method",
        "inf_agg",
        "regime",
        "solver_id",
        "win_sec",
        "m_min",
        "temporal_filter",
        "total_win",
        "valid_ok",
        "ok_pct",
        "insuf_pct",
        "anom_pct",
        "u09_ok_pct",
        "mean_sx_m",
        "mean_sy_m",
        "mean_sxy_m",
        "u05_sxy_m",
        "u08_sxy_m",
        "mean_win_mae_m",
        "win_rmse_m",
    ]
    write_csv(RESULTS_DIR / "08_raw_cal_2d_sliding_window_matrix.csv", win_fields, win_rows)

    # Print comprehensive verification table
    print("=== RAW-RSSI VS TRUNCATED MEAN 3D-LDPL CALIBRATION ABLATION ===")
    print(
        f"T05_RELOC Day-2 (Raw Mean vs TM20): "
        f"P1 {t05_d2_by_port_raw[1]:.2f} vs {t05_d2_by_port_tm20[1]:.2f} | "
        f"P2 {t05_d2_by_port_raw[2]:.2f} vs {t05_d2_by_port_tm20[2]:.2f} | "
        f"P3 {t05_d2_by_port_raw[3]:.2f} vs {t05_d2_by_port_tm20[3]:.2f} dBm"
    )
    print("\n--- 1D Calibration Summary (21 models) ---")
    for r in cal_csv_rows:
        print(
            f"  {r['scope_id']:14s} | {r['cal_method']:14s} | N={int(r['n_raw_samples']):4d} | "
            f"RSSI0={r['rssi0_dbm']:8s} ({r['delta_rssi0_vs_tm20_db']:>7s}) | "
            f"n={r['n_exp']:6s} ({r['delta_n_vs_tm20']:>7s}) | "
            f"R2_pt={r['r2_pt_rawmean']} | R2_nat={r['r2_native']} | "
            f"R2_smp={r['r2_sample_raw']} | sig_smp={r['sigma_sample_db']} dB | {r['gate_pt_pass']}"
        )

    print("\n--- 2D Settled Key Comparisons (48 combos total) ---")
    for setup in setups_2d:
        for slv in solvers:
            sub = [r for r in settled_rows if r["cal_setup"] == setup and r["solver_id"] == slv]
            print(f"  [{setup} | {slv}]")
            for r in sub:
                print(
                    f"    {r['cal_method']:14s} + {r['inf_agg']:8s} ({r['regime']:18s}) -> "
                    f"MAE={r['mae_m']} m | RMSE={r['rmse_m']} m | max={r['max_err_m']} m | "
                    f"<1m={r['sub1m_count']}/9 | clamps={r['clamps_27']}/27"
                )

    print("\n--- 2D Sliding-Window Key Comparisons (96 combos total, NONE filter) ---")
    for setup in win_setups:
        for slv in solvers:
            for ws in ("2.5", "3.0"):
                sub = [
                    r
                    for r in win_rows
                    if r["cal_setup"] == setup
                    and r["solver_id"] == slv
                    and r["win_sec"] == ws
                    and r["temporal_filter"] == "NONE"
                ]
                print(f"  [{setup} | {slv} | {ws}s | NONE]")
                for r in sub:
                    print(
                        f"    {r['cal_method']:14s} + {r['inf_agg']:8s} -> "
                        f"OK={r['ok_pct']}% ANOM={r['anom_pct']}% | s_xy={r['mean_sxy_m']} m "
                        f"(U05={r['u05_sxy_m']}, U08={r['u08_sxy_m']}) | MAE={r['mean_win_mae_m']} / RMSE={r['win_rmse_m']} m"
                    )

    if audit_reports:
        run_report_audit(cal_csv_rows, settled_rows, win_rows, t05_d2_by_port_raw, t05_d2_by_port_tm20)

    if verify_only:
        return

    # -----------------------------------------------------------------------
    # 5. Render 2 Publication-Grade Comparison Charts
    # -----------------------------------------------------------------------
    configure_mpl()
    plot_chart_09(a1_d, a1_arr, a2_d, a2_arr, a3_d, a3_arr, cal_lookup)
    plot_chart_10(settled_rows, win_rows)
    print(f"Saved charts:\n  - {CHARTS_DIR / '09_raw_vs_tm20_1d_ldpl_scatter_and_curves.png'}")
    print(f"  - {CHARTS_DIR / '10_raw_vs_tm20_2d_accuracy_and_window_precision.png'}")


def plot_chart_09(
    a1_d: list[float],
    a1_arr: list[np.ndarray],
    a2_d: list[float],
    a2_arr: list[np.ndarray],
    a3_d: list[float],
    a3_arr: list[np.ndarray],
    cal_lookup: dict[tuple[str, str], dict[str, float]],
) -> None:
    """Chart 09: 3-panel raw RSSI scatter cloud + logarithmic 3D-LDPL curves vs linear d_3D."""
    rng = np.random.default_rng(42)
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.1), sharey=False)

    panels = [
        (
            axes[0],
            "A. Antena 1 (10-pt Uncensored, Hari-1)",
            a1_d,
            a1_arr,
            10,
            DH_DAY1,
            "A1_10PT_UNCENS",
            "3,50 m (-80,7% bacaan)",
            (-83.8, -69.5),
        ),
        (
            axes[1],
            "B. Antena 2 (5-pt Uncensored, Hari-1)",
            a2_d,
            a2_arr,
            5,
            DH_DAY1,
            "A2_5PT_UNCENS",
            "3,00 m (-86,4% bacaan)",
            (-83.5, -69.5),
        ),
        (
            axes[2],
            "C. Antena 3 (4-pt Near, Hari-2)",
            a3_d,
            a3_arr,
            4,
            DH_DAY2,
            "A3_4PT_NEAR",
            "3,00–3,50 m (pantulan logam)",
            (-83.5, -68.5),
        ),
    ]

    for ax, title, d_list, arr_list, n_fit, dh, scope_id, excl_lbl, ylim in panels:
        d3d_all = np.sqrt(np.asarray(d_list, dtype=float) ** 2 + dh**2)
        # Raw sample scatter cloud (slight horizontal jitter for visual density clarity)
        for idx, (d3, arr) in enumerate(zip(d3d_all, arr_list)):
            jitter = rng.uniform(-0.028, 0.028, size=len(arr))
            col = "#94a3b8" if idx < n_fit else "#fca5a5"
            ax.scatter(
                np.full(len(arr), d3) + jitter,
                arr,
                s=6,
                alpha=0.22,
                color=col,
                edgecolors="none",
                zorder=1,
                label="Sampel RSSI mentah valid" if idx == 0 else None,
            )

        # Per-point means & TM20 markers
        rm_pts = [float(np.mean(a)) for a in arr_list]
        tm_pts = [truncated_mean(a, 0.20) for a in arr_list]
        ax.scatter(
            d3d_all[:n_fit],
            rm_pts[:n_fit],
            s=46,
            marker="o",
            facecolor="white",
            edgecolor="#0f172a",
            linewidth=1.5,
            zorder=5,
            label="Raw Mean per titik",
        )
        ax.scatter(
            d3d_all[:n_fit],
            tm_pts[:n_fit],
            s=36,
            marker="D",
            color="#0284c7",
            zorder=6,
            label="TM20 per titik",
        )
        if n_fit < len(d_list):
            ax.scatter(
                d3d_all[n_fit:],
                rm_pts[n_fit:],
                s=64,
                marker="X",
                color="#dc2626",
                zorder=6,
                label=f"Dieksklusi: {excl_lbl}",
            )

        # Smooth logarithmic 3D-LDPL curves vs linear d_3D
        d_grid = np.linspace(float(min(d3d_all)) - 0.08, float(max(d3d_all[:n_fit])) + 0.12, 160)
        styles = [
            ("TM20_OLS", "#0284c7", "-", 2.3, "TM20 OLS"),
            ("RAW_MEAN_OLS", "#16a34a", "--", 2.2, "Raw-Mean OLS"),
            ("RAW_POOLED_OLS", "#d97706", ":", 2.6, "Raw-Pooled OLS"),
        ]
        for method, color, ls, lw, lbl_prefix in styles:
            c = cal_lookup[(scope_id, method)]
            y_curve = c["rssi0"] - 10.0 * c["n_exp"] * np.log10(d_grid)
            ax.plot(
                d_grid,
                y_curve,
                linestyle=ls,
                linewidth=lw,
                color=color,
                zorder=4,
                label=(
                    f"{lbl_prefix}: n={fmt_id(c['n_exp'], 3)}, "
                    f"R²pt={fmt_id(c['r2_pt_rawmean'], 3)}, σ={fmt_id(c['sigma_sample_db'], 2)} dB"
                ),
            )

        ax.set_title(title, pad=8)
        ax.set_xlabel(r"Jarak Miring 3D $d_{\mathrm{3D}}$ (m)")
        if ax is axes[0]:
            ax.set_ylabel("RSSI (dBm)")
        ax.set_ylim(*ylim)
        ax.legend(loc="lower left", fontsize=7.2, frameon=True, framealpha=0.92)

    fig.suptitle(
        "Perbandingan Kalibrasi 3D-LDPL: Sampel RSSI Mentah Valid (Raw-Pooled & Raw-Mean) vs. Truncated Mean (α = 0,20)",
        fontsize=12.0,
        fontweight="bold",
        y=0.99,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(CHARTS_DIR / "09_raw_vs_tm20_1d_ldpl_scatter_and_curves.png", dpi=DPI)
    plt.close(fig)


def plot_chart_10(settled_rows: list[dict], win_rows: list[dict]) -> None:
    """Chart 10: 2D settled MAE/RMSE & real-time sliding-window s_xy across regimes A/B/C."""
    lut_s = {(r["cal_setup"], r["cal_method"], r["inf_agg"], r["solver_id"]): r for r in settled_rows}
    lut_w = {
        (r["cal_setup"], r["cal_method"], r["inf_agg"], r["solver_id"], r["win_sec"], r["temporal_filter"]): r
        for r in win_rows
    }

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14.4, 5.0))

    # Panel A: 2D Settled MAE (PERANC_UNCENS_T05H2 and A2CAL_6PT_H1, LLS_2D & NLS_3D_BOUNDED)
    groups = [
        ("Per-Jangkar\nT05 + LLS", "PERANC_UNCENS_T05H2", "LLS_2D"),
        ("Per-Jangkar\nT05 + 3D-NLS", "PERANC_UNCENS_T05H2", "NLS_3D_BOUNDED"),
        ("A2Cal 6-pt\nH1 + LLS", "A2CAL_6PT_H1", "LLS_2D"),
        ("A2Cal 6-pt\nH1 + 3D-NLS", "A2CAL_6PT_H1", "NLS_3D_BOUNDED"),
    ]
    bars_spec = [
        ("TM20_OLS", "TM20", "#0284c7", "Rezim A: Cal TM20 + Inf TM20 (Baseline)"),
        ("RAW_MEAN_OLS", "TM20", "#16a34a", "Rezim B1: Cal Raw-Mean + Inf TM20"),
        ("RAW_POOLED_OLS", "TM20", "#d97706", "Rezim B2: Cal Raw-Pooled + Inf TM20"),
        ("RAW_POOLED_OLS", "RAW_MEAN", "#dc2626", "Rezim C: Cal Raw-Pooled + Inf Raw (100% Raw)"),
    ]
    x = np.arange(len(groups))
    w = 0.19
    for idx_b, (cm, ia, color, lbl) in enumerate(bars_spec):
        vals = [float(lut_s[(setup, cm, ia, slv)]["mae_m"]) for _, setup, slv in groups]
        offset = (idx_b - 1.5) * w
        rects = ax1.bar(x + offset, vals, w, color=color, label=lbl, edgecolor="white", linewidth=0.6)
        for rect, v in zip(rects, vals):
            ax1.text(
                rect.get_x() + rect.get_width() / 2.0,
                v + 0.025,
                fmt_id(v, 3),
                ha="center",
                va="bottom",
                fontsize=7.0,
                rotation=90,
                fontweight="bold",
                color="#1e293b",
            )
    ax1.set_xticks(x)
    ax1.set_xticklabels([g[0] for g in groups])
    ax1.set_ylabel("MAE 2D Settled U01–U09 (m)")
    ax1.set_ylim(0.0, 1.85)
    ax1.set_title("A. Akurasi 2D Settled (U01–U09): Dampak Kalibrasi Raw vs. TM20")
    ax1.legend(loc="upper right", fontsize=7.4, frameon=True)

    # Panel B: Real-time 2.5 s sliding-window repeatability s_xy (Agg, U05, U08) on A2CAL_6PT_H1 + LLS_2D & PERANC_UNCENS_T05H2 + NLS_3D_BOUNDED
    win_specs = [
        ("A2Cal + LLS\n(2,5 s, Agg)", "A2CAL_6PT_H1", "LLS_2D", "2.5", "mean_sxy_m"),
        ("A2Cal + LLS\n(2,5 s, U05)", "A2CAL_6PT_H1", "LLS_2D", "2.5", "u05_sxy_m"),
        ("A2Cal + LLS\n(2,5 s, U08)", "A2CAL_6PT_H1", "LLS_2D", "2.5", "u08_sxy_m"),
        ("PerAnc + 3D-NLS\n(3,0 s, Agg)", "PERANC_UNCENS_T05H2", "NLS_3D_BOUNDED", "3.0", "mean_sxy_m"),
        ("PerAnc + 3D-NLS\n(3,0 s, U05)", "PERANC_UNCENS_T05H2", "NLS_3D_BOUNDED", "3.0", "u05_sxy_m"),
    ]
    x2 = np.arange(len(win_specs))
    w2 = 0.25
    regimes_w = [
        ("TM20_OLS", "TM20", "#0284c7", "Rezim A: Cal TM20 + Win TM20"),
        ("RAW_POOLED_OLS", "TM20", "#d97706", "Rezim B: Cal Raw-Pooled + Win TM20"),
        ("RAW_POOLED_OLS", "RAW_MEAN", "#dc2626", "Rezim C: Cal Raw-Pooled + Win Raw"),
    ]
    for idx_r, (cm, ia, color, lbl) in enumerate(regimes_w):
        vals = [float(lut_w[(setup, cm, ia, slv, ws, "NONE")][metric]) for _, setup, slv, ws, metric in win_specs]
        offset = (idx_r - 1.0) * w2
        rects = ax2.bar(x2 + offset, vals, w2, color=color, label=lbl, edgecolor="white", linewidth=0.6)
        for rect, v in zip(rects, vals):
            ax2.text(
                rect.get_x() + rect.get_width() / 2.0,
                v + 0.008,
                fmt_id(v, 3),
                ha="center",
                va="bottom",
                fontsize=7.1,
                rotation=90,
                fontweight="bold",
                color="#1e293b",
            )
    ax2.set_xticks(x2)
    ax2.set_xticklabels([s[0] for s in win_specs], fontsize=8.0)
    ax2.set_ylabel(r"Dispersi Presisi Pengulangan $s_{xy}$ (m) — Lebih Kecil Lebih Baik")
    ax2.set_ylim(0.0, 0.44)
    ax2.set_title("B. Presisi Jendela Waktu Nyata (M≥5, Tanpa Kalman): Peran Filter TM20")
    ax2.legend(loc="upper left", fontsize=7.5, frameon=True)

    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "10_raw_vs_tm20_2d_accuracy_and_window_precision.png", dpi=DPI)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Zero-Drift Markdown Audit
# ---------------------------------------------------------------------------
def run_report_audit(
    cal_csv_rows: list[dict],
    settled_rows: list[dict],
    win_rows: list[dict],
    t05_raw: dict[int, float],
    t05_tm20: dict[int, float],
) -> None:
    report_path = OPT_ROOT / "reports" / "05-raw-rssi-ldpl-calibration-ablation.md"
    readme_path = OPT_ROOT / "README.md"
    r5 = report_path.read_text(encoding="utf-8")
    readme = readme_path.read_text(encoding="utf-8")
    failures: list[str] = []

    def expect(doc: str, txt: str, token: str) -> None:
        if token not in txt:
            failures.append(f"[{doc}] missing exact token: {token}")

    # Verify T05 raw vs TM20 numbers in Report 05
    for p in (1, 2, 3):
        expect("05-raw-cal", r5, f"`{fmt_id(t05_raw[p], 2)}`")
        expect("05-raw-cal", r5, f"`{fmt_id(t05_tm20[p], 2)}`")

    # Verify key 1D calibration rows in Report 05
    lut_c = {(r["scope_id"], r["cal_method"]): r for r in cal_csv_rows}
    for scope_id in ("A1_11PT", "A1_10PT_UNCENS", "A2_6PT", "A2_5PT_UNCENS", "A3_4PT_NEAR", "A3_6PT_FULL"):
        for cm in ("TM20_OLS", "RAW_MEAN_OLS", "RAW_POOLED_OLS"):
            rec = lut_c[(scope_id, cm)]
            expect("05-raw-cal", r5, f"`{fmt_id(float(rec['rssi0_dbm']), 2)}`")
            expect("05-raw-cal", r5, f"`{fmt_id(float(rec['n_exp']), 3)}`")
            expect("05-raw-cal", r5, f"`{fmt_id(float(rec['sigma_sample_db']), 2)}`")

    # Verify key 2D settled rows in Report 05 and README
    lut_s = {(r["cal_setup"], r["cal_method"], r["inf_agg"], r["solver_id"]): r for r in settled_rows}
    for key in [
        ("PERANC_UNCENS_T05H2", "TM20_OLS", "TM20", "LLS_2D"),
        ("PERANC_UNCENS_T05H2", "RAW_MEAN_OLS", "TM20", "LLS_2D"),
        ("PERANC_UNCENS_T05H2", "RAW_POOLED_OLS", "TM20", "LLS_2D"),
        ("PERANC_UNCENS_T05H2", "RAW_POOLED_OLS", "RAW_MEAN", "LLS_2D"),
        ("A2CAL_6PT_H1", "TM20_OLS", "TM20", "LLS_2D"),
        ("A2CAL_6PT_H1", "RAW_POOLED_OLS", "TM20", "LLS_2D"),
        ("A2CAL_6PT_H1", "RAW_POOLED_OLS", "RAW_MEAN", "LLS_2D"),
        ("A2CAL_5PT_T05H2", "RAW_POOLED_OLS", "TM20", "NLS_3D_BOUNDED"),
    ]:
        rec = lut_s[key]
        expect("05-raw-cal", r5, f"`{fmt_id(float(rec['mae_m']), 3)}`")
        expect("05-raw-cal", r5, f"`{fmt_id(float(rec['rmse_m']), 3)}`")

    # Verify key sliding-window rows in Report 05
    lut_w = {
        (r["cal_setup"], r["cal_method"], r["inf_agg"], r["solver_id"], r["win_sec"], r["temporal_filter"]): r
        for r in win_rows
    }
    for wk in [
        ("A2CAL_6PT_H1", "TM20_OLS", "TM20", "LLS_2D", "2.5", "NONE"),
        ("A2CAL_6PT_H1", "RAW_POOLED_OLS", "TM20", "LLS_2D", "2.5", "NONE"),
        ("A2CAL_6PT_H1", "RAW_POOLED_OLS", "RAW_MEAN", "LLS_2D", "2.5", "NONE"),
        ("PERANC_UNCENS_T05H2", "TM20_OLS", "TM20", "NLS_3D_BOUNDED", "3.0", "NONE"),
        ("PERANC_UNCENS_T05H2", "RAW_POOLED_OLS", "TM20", "NLS_3D_BOUNDED", "3.0", "NONE"),
        ("PERANC_UNCENS_T05H2", "RAW_POOLED_OLS", "RAW_MEAN", "NLS_3D_BOUNDED", "3.0", "NONE"),
        ("PERANC_UNCENS_T05H2", "RAW_POOLED_OLS", "TM20", "NLS_3D_BOUNDED", "3.0", "KALMAN_1D"),
    ]:
        wr = lut_w[wk]
        expect("05-raw-cal", r5, f"`{fmt_id(float(wr['mean_sxy_m']), 3)}`")
        expect("05-raw-cal", r5, f"`{fmt_id(float(wr['u05_sxy_m']), 3)}`")

    # Verify README catalogs all 3 new CSVs, 2 PNGs, and Report 05
    for asset in [
        "05-raw-rssi-ldpl-calibration-ablation.md",
        "06_raw_vs_tm20_calibration_1d.csv",
        "07_raw_cal_2d_settled_matrix.csv",
        "08_raw_cal_2d_sliding_window_matrix.csv",
        "09_raw_vs_tm20_1d_ldpl_scatter_and_curves.png",
        "10_raw_vs_tm20_2d_accuracy_and_window_precision.png",
    ]:
        expect("README", readme, asset)

    if failures:
        raise AssertionError("RAW-CAL REPORT AUDIT FAILED:\n  - " + "\n  - ".join(failures))
    print("RAW-CAL REPORT AUDIT PASSED: 0 numeric mismatches across README.md and reports/05.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run Raw-RSSI vs. Truncated Mean 3D-LDPL Calibration Ablation.")
    parser.add_argument("--verify-stats", action="store_true", help="Print stats without rewriting PNG charts.")
    parser.add_argument("--audit-reports", action="store_true", help="Assert Markdown reports match CSVs verbatim.")
    args = parser.parse_args()
    run_all(verify_only=args.verify_stats, audit_reports=args.audit_reports)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
