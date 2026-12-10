#!/usr/bin/env python3
"""Zero-Leakage Deterministic Experiment: Pak Adi Pre-Report Raw-RSSI LDPL & Canonical LLS_2D Verification.

Directly addresses Secondary Advisor Adi Mahmud Jaya Marindra's 9 December 2026 directives (DIR-001, DIR-002)
while respecting DIR-004 (HOLD on alternative trilateration solvers -> strictly canonical LLS_2D only):
  1. 1D Raw-RSSI Logarithmic LDPL vs. Diagnostic Polynomial (Deg 2 & Deg 3) across ALL 6 scopes
     (including zero-drop all-points A1_11PT, A2_6PT, A3_6PT_FULL and uncensored/near-zone subsets),
     evaluated under BOTH canonical d_3D (3D slant) and d_xy (2D horizontal sanity check), plus a
     deterministic 60-second equal-dwell prefix control (RAW_POOLED_EQ60S_LDPL).
  2. Strictly canonical LLS_2D 2D U01-U09 settled evaluation across 5 calibration setups including
     strict zero-drop PERANC_ALL_RAW (A1_11PT + A2_6PT + A3_6PT_FULL), PERANC_MIX, PERANC_UNCENS_T05H2,
     A2CAL_6PT_H1, and A2CAL_5PT_T05H2 (40 evaluations).
  3. Strictly canonical LLS_2D real-time sliding-window evaluation (2.5 s & 3.0 s, M_min = 5, NONE filter;
     64 evaluations).

Outputs:
  - results/09_pak_adi_1d_raw_log_vs_poly_and_dxy.csv        (72 1D models)
  - results/10_pak_adi_2d_lls_settled_matrix.csv             (40 LLS_2D settled evaluations)
  - results/11_pak_adi_2d_lls_sliding_window_matrix.csv      (64 LLS_2D sliding-window evaluations)
  - charts/11_pak_adi_1d_all_points_raw_scatter_log_vs_poly.png
  - charts/12_pak_adi_1d_d3d_vs_dxy_and_equal_dwell_audit.png
  - charts/13_pak_adi_2d_lls_before_after_vector_maps_and_per_point.png
  - charts/14_pak_adi_1d_pure_raw_scatter_ldpl_curve.png

Dependencies: Python stdlib + numpy + matplotlib (zero pandas, zero scipy, zero ML, zero leakage).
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
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, MultipleLocator
import numpy as np

# ---------------------------------------------------------------------------
# Paths & Locked Physical Setup v2 Constants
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
OBS_XMIN, OBS_XMAX = 0.70, 3.70
OBS_YMIN, OBS_YMAX = 3.30, 6.30
DH_DAY1 = 1.25
DH_DAY2 = 1.20
EPS_MAX = 2.50
EQ_DWELL_SEC = 60.0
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
            "font.size": 9.3,
            "axes.titlesize": 10.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 9.5,
            "axes.labelweight": "bold",
            "xtick.labelsize": 8.4,
            "ytick.labelsize": 8.4,
            "legend.fontsize": 7.8,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.26,
            "grid.linestyle": "--",
            "figure.facecolor": "white",
            "axes.facecolor": "#fcfcfd",
        }
    )


# ---------------------------------------------------------------------------
# 1D Model Fitting: LDPL (4 Variants) + Diagnostic Polynomials (Deg 2 & 3)
# ---------------------------------------------------------------------------
def eval_1d_predictions(
    yhat_pts: np.ndarray,
    yhat_all: np.ndarray,
    y_rawmean_pts: np.ndarray,
    y_all: np.ndarray,
    dof_params: int,
) -> dict[str, float]:
    ss_res_pt = float(np.sum((y_rawmean_pts - yhat_pts) ** 2))
    ss_tot_pt = float(np.sum((y_rawmean_pts - np.mean(y_rawmean_pts)) ** 2))
    r2_pt = 1.0 - ss_res_pt / ss_tot_pt if ss_tot_pt > 0 else 0.0
    rmse_pt = math.sqrt(ss_res_pt / len(y_rawmean_pts))

    ss_res_all = float(np.sum((y_all - yhat_all) ** 2))
    ss_tot_all = float(np.sum((y_all - np.mean(y_all)) ** 2))
    r2_all = 1.0 - ss_res_all / ss_tot_all if ss_tot_all > 0 else 0.0
    rmse_all = math.sqrt(ss_res_all / max(1, len(y_all) - dof_params))
    return {
        "r2_pt_rawmean": r2_pt,
        "rmse_pt_rawmean_db": rmse_pt,
        "r2_sample_raw": r2_all,
        "rmse_sample_db": rmse_all,
    }


def fmt_ldpl_eq(rssi0: float, n_exp: float, dist_sym: str) -> str:
    return f"RSSI({dist_sym}) = {rssi0:.2f} - {10.0 * n_exp:.2f}*log10({dist_sym})"


def fmt_poly_eq(coeffs: np.ndarray, dist_sym: str) -> str:
    deg = len(coeffs) - 1
    parts = []
    for i, c in enumerate(coeffs):
        p = deg - i
        if p == 0:
            parts.append(f"{c:+.2f}")
        elif p == 1:
            parts.append(f"{c:+.2f}*{dist_sym}")
        else:
            parts.append(f"{c:+.2f}*{dist_sym}^{p}")
    expr = " ".join(parts).lstrip("+")
    return f"RSSI({dist_sym}) = {expr}"


def fit_1d_suite(
    dxy_list: list[float],
    raw_full: list[np.ndarray],
    raw_eq60: list[np.ndarray],
    delta_h: float,
    dist_mode: str,
) -> dict[str, dict]:
    dxy_arr = np.asarray(dxy_list, dtype=float)
    d_pts = np.sqrt(dxy_arr**2 + delta_h**2) if dist_mode == "d_3D" else dxy_arr.copy()
    dist_sym = "d3D" if dist_mode == "d_3D" else "dxy"

    x_log_pts = np.log10(d_pts)
    y_rawmean_pts = np.array([float(np.mean(a)) for a in raw_full], dtype=float)
    y_tm20_pts = np.array([truncated_mean(a, 0.20) for a in raw_full], dtype=float)

    d_all = np.concatenate([np.full(len(a), d_pts[i], dtype=float) for i, a in enumerate(raw_full)])
    x_log_all = np.log10(d_all)
    y_all = np.concatenate(raw_full)

    d_eq = np.concatenate([np.full(len(a), d_pts[i], dtype=float) for i, a in enumerate(raw_eq60)])
    x_log_eq = np.log10(d_eq)
    y_eq = np.concatenate(raw_eq60)

    d_grid = np.linspace(float(d_pts[0]), float(d_pts[-1]), 250)
    out: dict[str, dict] = {}

    # 1..4 LDPL models
    ldpl_fits = {
        "TM20_LDPL": (np.polyfit(x_log_pts, y_tm20_pts, 1), len(y_all)),
        "RAW_MEAN_LDPL": (np.polyfit(x_log_pts, y_rawmean_pts, 1), len(y_all)),
        "RAW_POOLED_LDPL": (np.polyfit(x_log_all, y_all, 1), len(y_all)),
        "RAW_POOLED_EQ60S_LDPL": (np.polyfit(x_log_eq, y_eq, 1), len(y_eq)),
    }
    for name, ((slope, intercept), n_train) in ldpl_fits.items():
        n_exp = float(-slope / 10.0)
        rssi0 = float(intercept)
        yhat_pts = rssi0 - 10.0 * n_exp * x_log_pts
        yhat_all = rssi0 - 10.0 * n_exp * x_log_all
        # Native R2 for TM20 gate parity
        if name == "TM20_LDPL":
            ss_res_nat = float(np.sum((y_tm20_pts - yhat_pts) ** 2))
            ss_tot_nat = float(np.sum((y_tm20_pts - np.mean(y_tm20_pts)) ** 2))
            r2_gate = 1.0 - ss_res_nat / ss_tot_nat if ss_tot_nat > 0 else 0.0
        else:
            r2_gate = None
        m = eval_1d_predictions(yhat_pts, yhat_all, y_rawmean_pts, y_all, dof_params=2)
        r2_for_gate = r2_gate if r2_gate is not None else m["r2_pt_rawmean"]
        gate = "PASS" if (r2_for_gate >= 0.85 and n_exp >= 1.10) else "FAIL"
        out[name] = {
            "rssi0": rssi0,
            "n_exp": n_exp,
            "coeffs": None,
            "n_train_samples": int(n_train),
            "n_eval_samples": int(len(y_all)),
            "monotonic_decay": "YES" if n_exp > 0 else "NO",
            "gate_pt_pass": gate,
            "equation_str": fmt_ldpl_eq(rssi0, n_exp, dist_sym),
            **m,
        }

    # 5..6 Diagnostic Polynomial models (Deg 2 & Deg 3 on all raw samples)
    for deg, name in [(2, "POLY_DEG2_RAW"), (3, "POLY_DEG3_RAW")]:
        coeffs = np.polyfit(d_all, y_all, deg)
        yhat_pts = np.polyval(coeffs, d_pts)
        yhat_all = np.polyval(coeffs, d_all)
        curve = np.polyval(coeffs, d_grid)
        diffs = np.diff(curve)
        is_mono_dec = bool(np.all(diffs <= 1e-9))
        m = eval_1d_predictions(yhat_pts, yhat_all, y_rawmean_pts, y_all, dof_params=deg + 1)
        out[name] = {
            "rssi0": float("nan"),
            "n_exp": float("nan"),
            "coeffs": coeffs,
            "n_train_samples": int(len(y_all)),
            "n_eval_samples": int(len(y_all)),
            "monotonic_decay": "YES" if is_mono_dec else "NO",
            "gate_pt_pass": "DIAG_ONLY",
            "equation_str": fmt_poly_eq(coeffs, dist_sym),
            **m,
        }

    return out


# ---------------------------------------------------------------------------
# Canonical LLS_2D Trilateration & 3D-LDPL Inversion (Strictly LLS_2D Only)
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


def geom_residual_2d(xh: float, yh: float, d_xy: list[float]) -> float:
    return math.sqrt(
        sum((math.hypot(xh - ANCHORS_2D[p][0], yh - ANCHORS_2D[p][1]) - d_xy[p - 1]) ** 2 for p in (1, 2, 3))
    )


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

    def extract_windows(rows: list[dict[str, str]], windows: list[tuple[float, str, str]], port: int):
        dxy_l: list[float] = []
        full_l: list[np.ndarray] = []
        eq60_l: list[np.ndarray] = []
        for dxy, t0, t1 in windows:
            dt0 = parse_ts(t0)
            vals_full = []
            vals_eq60 = []
            for r in rows:
                ts_s = r["received_at_wita"][:19]
                if t0 <= ts_s <= t1 and int(r["antenna_port"]) == port:
                    v = float(r["rssi_dbm"])
                    vals_full.append(v)
                    if (parse_ts(ts_s) - dt0).total_seconds() <= EQ_DWELL_SEC:
                        vals_eq60.append(v)
            dxy_l.append(dxy)
            full_l.append(np.asarray(vals_full, dtype=float))
            eq60_l.append(np.asarray(vals_eq60, dtype=float))
        return dxy_l, full_l, eq60_l

    a1_d, a1_full, a1_eq60 = extract_windows(rows_d1, A1_DAY1_WINDOWS, 1)
    a2_d, a2_full, a2_eq60 = extract_windows(rows_d1, A2_DAY1_WINDOWS, 2)
    a3_d, a3_full, a3_eq60 = extract_windows(rows_d2, A3_DAY2_WINDOWS, 3)

    scopes = [
        ("A1_11PT", "A1 (Port 1)", "Semua 11 Titik (1,00-3,50 m)", DH_DAY1, a1_d, a1_full, a1_eq60),
        ("A1_10PT_UNCENS", "A1 (Port 1)", "10 Titik Uncens. (1,00-3,25 m)", DH_DAY1, a1_d[:10], a1_full[:10], a1_eq60[:10]),
        ("A2_6PT", "A2 (Port 2)", "Semua 6 Titik (1,00-3,00 m)", DH_DAY1, a2_d, a2_full, a2_eq60),
        ("A2_5PT_UNCENS", "A2 (Port 2)", "5 Titik Uncens. (1,00-2,75 m)", DH_DAY1, a2_d[:5], a2_full[:5], a2_eq60[:5]),
        ("A3_6PT_FULL", "A3 (Port 3)", "Semua 6 Titik (1,00-3,50 m)", DH_DAY2, a3_d, a3_full, a3_eq60),
        ("A3_4PT_NEAR", "A3 (Port 3)", "4 Titik Zona Dekat (1,00-2,50 m)", DH_DAY2, a3_d[:4], a3_full[:4], a3_eq60[:4]),
    ]

    # -----------------------------------------------------------------------
    # 1. 1D Diagnostic Matrix (6 scopes x 2 dist_modes x 6 models = 72 rows)
    # -----------------------------------------------------------------------
    fit_cache: dict[tuple[str, str], dict[str, dict]] = {}
    csv09_rows: list[dict] = []
    model_order = (
        "TM20_LDPL",
        "RAW_MEAN_LDPL",
        "RAW_POOLED_LDPL",
        "RAW_POOLED_EQ60S_LDPL",
        "POLY_DEG2_RAW",
        "POLY_DEG3_RAW",
    )

    for scope_id, ant_label, scope_desc, dh, dxy_s, full_s, eq60_s in scopes:
        for dist_mode in ("d_3D", "d_xy"):
            res_map = fit_1d_suite(dxy_s, full_s, eq60_s, dh, dist_mode)
            fit_cache[(scope_id, dist_mode)] = res_map
            for mf in model_order:
                r = res_map[mf]
                csv09_rows.append(
                    {
                        "scope_id": scope_id,
                        "antenna": ant_label,
                        "scope_desc": scope_desc,
                        "dist_mode": dist_mode,
                        "model_family": mf,
                        "n_points": len(dxy_s),
                        "n_train_samples": r["n_train_samples"],
                        "n_eval_samples": r["n_eval_samples"],
                        "delta_h_m": f"{dh:.2f}",
                        "rssi0_dbm": "" if math.isnan(r["rssi0"]) else f"{r['rssi0']:.4f}",
                        "n_exp": "" if math.isnan(r["n_exp"]) else f"{r['n_exp']:.4f}",
                        "r2_sample_raw": f"{r['r2_sample_raw']:.4f}",
                        "r2_pt_rawmean": f"{r['r2_pt_rawmean']:.4f}",
                        "rmse_sample_db": f"{r['rmse_sample_db']:.4f}",
                        "rmse_pt_rawmean_db": f"{r['rmse_pt_rawmean_db']:.4f}",
                        "monotonic_decay": r["monotonic_decay"],
                        "gate_pt_pass": r["gate_pt_pass"],
                        "equation_str": r["equation_str"],
                    }
                )

    csv09_fields = [
        "scope_id",
        "antenna",
        "scope_desc",
        "dist_mode",
        "model_family",
        "n_points",
        "n_train_samples",
        "n_eval_samples",
        "delta_h_m",
        "rssi0_dbm",
        "n_exp",
        "r2_sample_raw",
        "r2_pt_rawmean",
        "rmse_sample_db",
        "rmse_pt_rawmean_db",
        "monotonic_decay",
        "gate_pt_pass",
        "equation_str",
    ]
    write_csv(RESULTS_DIR / "09_pak_adi_1d_raw_log_vs_poly_and_dxy.csv", csv09_fields, csv09_rows)

    # -----------------------------------------------------------------------
    # 2. Pre-Evaluation Day-2 T05_RELOC & Profile Builder (Strictly d_3D LDPL)
    # -----------------------------------------------------------------------
    sub_t05_d2 = [r for r in rows_d2 if T05_DAY2_RELOC[0] <= r["received_at_wita"][:19] <= T05_DAY2_RELOC[1]]
    t05_d2_raw = {
        p: float(np.mean([float(r["rssi_dbm"]) for r in sub_t05_d2 if int(r["antenna_port"]) == p])) for p in (1, 2, 3)
    }
    t05_d2_tm20 = {
        p: truncated_mean([float(r["rssi_dbm"]) for r in sub_t05_d2 if int(r["antenna_port"]) == p], 0.20)
        for p in (1, 2, 3)
    }
    d3d_t05_d2 = math.hypot(math.hypot(2.20 - 0.70, 4.80 - 3.30), DH_DAY2)

    method_to_mf = {
        "TM20_OLS": "TM20_LDPL",
        "RAW_MEAN_OLS": "RAW_MEAN_LDPL",
        "RAW_POOLED_OLS": "RAW_POOLED_LDPL",
        "RAW_POOLED_EQ60S_OLS": "RAW_POOLED_EQ60S_LDPL",
    }

    def build_profile(setup: str, cal_method: str) -> dict[int, tuple[float, float]]:
        mf = method_to_mf[cal_method]
        t05_ref = t05_d2_tm20 if cal_method == "TM20_OLS" else t05_d2_raw
        if setup == "PERANC_ALL_RAW":
            c1 = fit_cache[("A1_11PT", "d_3D")][mf]
            c2 = fit_cache[("A2_6PT", "d_3D")][mf]
            c3 = fit_cache[("A3_6PT_FULL", "d_3D")][mf]
            return {1: (c1["rssi0"], c1["n_exp"]), 2: (c2["rssi0"], c2["n_exp"]), 3: (c3["rssi0"], c3["n_exp"])}
        if setup == "PERANC_MIX":
            c1 = fit_cache[("A1_11PT", "d_3D")][mf]
            c2 = fit_cache[("A2_6PT", "d_3D")][mf]
            c3 = fit_cache[("A3_4PT_NEAR", "d_3D")][mf]
            return {1: (c1["rssi0"], c1["n_exp"]), 2: (c2["rssi0"], c2["n_exp"]), 3: (c3["rssi0"], c3["n_exp"])}
        if setup == "PERANC_UNCENS_T05H2":
            n_map = {
                1: fit_cache[("A1_10PT_UNCENS", "d_3D")][mf]["n_exp"],
                2: fit_cache[("A2_5PT_UNCENS", "d_3D")][mf]["n_exp"],
                3: fit_cache[("A3_4PT_NEAR", "d_3D")][mf]["n_exp"],
            }
            return {p: (t05_ref[p] + 10.0 * n_map[p] * math.log10(d3d_t05_d2), n_map[p]) for p in (1, 2, 3)}
        if setup == "A2CAL_6PT_H1":
            c = fit_cache[("A2_6PT", "d_3D")][mf]
            return {p: (c["rssi0"], c["n_exp"]) for p in (1, 2, 3)}
        if setup == "A2CAL_5PT_T05H2":
            n2 = fit_cache[("A2_5PT_UNCENS", "d_3D")][mf]["n_exp"]
            return {p: (t05_ref[p] + 10.0 * n2 * math.log10(d3d_t05_d2), n2) for p in (1, 2, 3)}
        raise ValueError(setup)

    # -----------------------------------------------------------------------
    # 3. Pre-Extract U01-U09 Evaluation Data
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
    # 4. 2D Settled Matrix — Strictly Canonical LLS_2D Only (5 x 4 x 2 = 40)
    # -----------------------------------------------------------------------
    setups_2d = ["PERANC_ALL_RAW", "PERANC_MIX", "PERANC_UNCENS_T05H2", "A2CAL_6PT_H1", "A2CAL_5PT_T05H2"]
    cal_methods = ["TM20_OLS", "RAW_MEAN_OLS", "RAW_POOLED_OLS", "RAW_POOLED_EQ60S_OLS"]
    inf_aggs = ["TM20", "RAW_MEAN"]

    csv10_rows: list[dict] = []
    pred_coords_cache: dict[tuple[str, str, str], dict[str, tuple[float, float, float]]] = {}

    for setup in setups_2d:
        for cm in cal_methods:
            params = build_profile(setup, cm)
            for inf_agg in inf_aggs:
                errs_by_pt: dict[str, float] = {}
                coords_by_pt: dict[str, tuple[float, float, float]] = {}
                zone_errs = {"inside": [], "boundary": [], "outside": []}
                clamps = 0
                for name, gt, _, _, zone in U_GRID:
                    rv = [u_data[name]["aggs"][inf_agg][p] for p in (1, 2, 3)]
                    dxy_l = []
                    for p in (1, 2, 3):
                        dxy, _, cl = invert_3d_ldpl(rv[p - 1], params[p][0], params[p][1], DH_DAY2)
                        if cl:
                            clamps += 1
                        dxy_l.append(dxy)
                    xh, yh = solve_2d_lls_canonical(dxy_l)
                    ek = math.hypot(xh - gt[0], yh - gt[1])
                    errs_by_pt[name] = ek
                    coords_by_pt[name] = (xh, yh, ek)
                    zone_errs[zone].append(ek)

                pred_coords_cache[(setup, cm, inf_agg)] = coords_by_pt
                all_e = np.array([errs_by_pt[n] for n, *_ in U_GRID], dtype=float)
                rec = {
                    "cal_setup": setup,
                    "cal_method": cm,
                    "inf_agg": inf_agg,
                    "regime": classify_regime(cm, inf_agg),
                    "solver_id": "LLS_2D",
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
                csv10_rows.append(rec)

    csv10_fields = [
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
    write_csv(RESULTS_DIR / "10_pak_adi_2d_lls_settled_matrix.csv", csv10_fields, csv10_rows)

    # -----------------------------------------------------------------------
    # 5. 2D Sliding-Window Matrix — Strictly Canonical LLS_2D + NONE (4x4x2x2 = 64)
    # -----------------------------------------------------------------------
    win_setups = ["PERANC_ALL_RAW", "PERANC_MIX", "PERANC_UNCENS_T05H2", "A2CAL_6PT_H1"]
    csv11_rows: list[dict] = []
    m_min = 5

    for setup in win_setups:
        for cm in cal_methods:
            params = build_profile(setup, cm)
            for inf_agg in inf_aggs:
                for win_sec in (2.5, 3.0):
                    tot_w, insuf, anom, ok = 0, 0, 0, 0
                    seq_by_pt: dict[str, list[tuple[float, float]]] = {}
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
                            if any(len(b[p]) < m_min for p in (1, 2, 3)):
                                insuf += 1
                                continue
                            if inf_agg == "TM20":
                                rv = [truncated_mean(b[p], 0.20) for p in (1, 2, 3)]
                            else:
                                rv = [float(np.mean(b[p])) for p in (1, 2, 3)]
                            dxy_l = [invert_3d_ldpl(rv[p - 1], params[p][0], params[p][1], DH_DAY2)[0] for p in (1, 2, 3)]
                            xh, yh = solve_2d_lls_canonical(dxy_l)
                            if geom_residual_2d(xh, yh, dxy_l) > EPS_MAX:
                                anom += 1
                                continue
                            ok += 1
                            seq.append((xh, yh))
                        seq_by_pt[name] = seq

                    sx_l, sy_l, sxy_l, pt_mae_l, pt_mse_l = [], [], [], [], []
                    u05_sxy = float("nan")
                    u08_sxy = float("nan")
                    for name, gt, _, _, _ in U_GRID:
                        pts = seq_by_pt[name]
                        if len(pts) >= 2:
                            xs = np.array([c[0] for c in pts], dtype=float)
                            ys = np.array([c[1] for c in pts], dtype=float)
                            sx = float(np.std(xs, ddof=1))
                            sy = float(np.std(ys, ddof=1))
                            sxy = math.hypot(sx, sy)
                            sx_l.append(sx)
                            sy_l.append(sy)
                            sxy_l.append(sxy)
                            if name == "U05":
                                u05_sxy = sxy
                            if name == "U08":
                                u08_sxy = sxy
                        if pts:
                            es = np.array([math.hypot(c[0] - gt[0], c[1] - gt[1]) for c in pts], dtype=float)
                            pt_mae_l.append(float(np.mean(es)))
                            pt_mse_l.append(float(np.mean(es**2)))

                    csv11_rows.append(
                        {
                            "cal_setup": setup,
                            "cal_method": cm,
                            "inf_agg": inf_agg,
                            "regime": classify_regime(cm, inf_agg),
                            "solver_id": "LLS_2D",
                            "win_sec": f"{win_sec:.1f}",
                            "filter_id": "NONE",
                            "total_win": tot_w,
                            "terkini_pct": f"{100.0 * ok / tot_w:.2f}",
                            "anom_pct": f"{100.0 * anom / tot_w:.2f}",
                            "insuf_pct": f"{100.0 * insuf / tot_w:.2f}",
                            "mean_sx_m": f"{float(np.mean(sx_l)):.4f}" if sx_l else "",
                            "mean_sy_m": f"{float(np.mean(sy_l)):.4f}" if sy_l else "",
                            "mean_sxy_m": f"{float(np.mean(sxy_l)):.4f}" if sxy_l else "",
                            "u05_sxy_m": "" if math.isnan(u05_sxy) else f"{u05_sxy:.4f}",
                            "u08_sxy_m": "" if math.isnan(u08_sxy) else f"{u08_sxy:.4f}",
                            "win_mae_m": f"{float(np.mean(pt_mae_l)):.4f}" if pt_mae_l else "",
                            "win_rmse_m": f"{math.sqrt(float(np.mean(pt_mse_l))):.4f}" if pt_mse_l else "",
                        }
                    )

    csv11_fields = [
        "cal_setup",
        "cal_method",
        "inf_agg",
        "regime",
        "solver_id",
        "win_sec",
        "filter_id",
        "total_win",
        "terkini_pct",
        "anom_pct",
        "insuf_pct",
        "mean_sx_m",
        "mean_sy_m",
        "mean_sxy_m",
        "u05_sxy_m",
        "u08_sxy_m",
        "win_mae_m",
        "win_rmse_m",
    ]
    write_csv(RESULTS_DIR / "11_pak_adi_2d_lls_sliding_window_matrix.csv", csv11_fields, csv11_rows)

    # -----------------------------------------------------------------------
    # Print Verification Summary
    # -----------------------------------------------------------------------
    print("=== 1D DIAGNOSTIC SUMMARY (d_3D: RAW_POOLED_LDPL vs TM20 vs POLY_DEG2/3) ===")
    for sid, *_ in scopes:
        rm = fit_cache[(sid, "d_3D")]
        rp = rm["RAW_POOLED_LDPL"]
        eq = rm["RAW_POOLED_EQ60S_LDPL"]
        tm = rm["TM20_LDPL"]
        p2 = rm["POLY_DEG2_RAW"]
        p3 = rm["POLY_DEG3_RAW"]
        dxy_rp = fit_cache[(sid, "d_xy")]["RAW_POOLED_LDPL"]
        print(
            f"  {sid:14s} | TM20 n={tm['n_exp']:.3f} R2pt={tm['r2_pt_rawmean']:.4f} | "
            f"RAW_POOL n={rp['n_exp']:.3f} R2s={rp['r2_sample_raw']:.4f} R2pt={rp['r2_pt_rawmean']:.4f} sig={rp['rmse_sample_db']:.2f} | "
            f"EQ60s n={eq['n_exp']:.3f} ({eq['n_train_samples']} smp) | "
            f"P2 R2s={p2['r2_sample_raw']:.4f} mono={p2['monotonic_decay']} | "
            f"P3 R2s={p3['r2_sample_raw']:.4f} mono={p3['monotonic_decay']} | "
            f"d_xy n={dxy_rp['n_exp']:.3f} R2s={dxy_rp['r2_sample_raw']:.4f}"
        )

    print("\n=== 2D SETTLED LLS_2D SUMMARY (SELECTED KEY ROWS) ===")
    for r in csv10_rows:
        if r["cal_method"] in ("TM20_OLS", "RAW_POOLED_OLS", "RAW_MEAN_OLS", "RAW_POOLED_EQ60S_OLS") and r["inf_agg"] == "TM20":
            print(
                f"  {r['cal_setup']:19s} | {r['cal_method']:20s} | MAE={r['mae_m']} RMSE={r['rmse_m']} "
                f"MAX={r['max_err_m']} <1m={r['sub1m_count']}/9 U05={r['e_U05']} clamps={r['clamps_27']}"
            )
    print("\n=== 2D SETTLED LLS_2D PURE RAW (INF=RAW_MEAN) ===")
    for r in csv10_rows:
        if r["cal_method"] in ("RAW_POOLED_OLS", "RAW_MEAN_OLS") and r["inf_agg"] == "RAW_MEAN":
            print(
                f"  {r['cal_setup']:19s} | {r['cal_method']:20s} | MAE={r['mae_m']} RMSE={r['rmse_m']} "
                f"MAX={r['max_err_m']} <1m={r['sub1m_count']}/9 U05={r['e_U05']} clamps={r['clamps_27']}"
            )

    print("\n=== 2D SLIDING WINDOW LLS_2D (2.5 s, NONE) ===")
    for r in csv11_rows:
        if r["win_sec"] == "2.5" and r["inf_agg"] == "TM20" and r["cal_method"] in ("TM20_OLS", "RAW_POOLED_OLS", "RAW_MEAN_OLS"):
            print(
                f"  {r['cal_setup']:19s} | {r['cal_method']:14s} | TERKINI={r['terkini_pct']}% "
                f"ANOM={r['anom_pct']}% sxy={r['mean_sxy_m']} U05={r['u05_sxy_m']} U08={r['u08_sxy_m']} wMAE={r['win_mae_m']}"
            )

    if not verify_only:
        generate_charts(scopes, fit_cache, csv10_rows, pred_coords_cache)

    if audit_reports:
        audit_markdown_reports(fit_cache, csv09_rows, csv10_rows, csv11_rows)


# ---------------------------------------------------------------------------
# Charts 11, 12, 13 (Publication-Grade, Indonesian Decimal Commas)
# ---------------------------------------------------------------------------
def generate_charts(
    scopes: list,
    fit_cache: dict[tuple[str, str], dict[str, dict]],
    csv10_rows: list[dict],
    pred_coords_cache: dict[tuple[str, str, str], dict[str, tuple[float, float, float]]],
) -> None:
    configure_mpl()
    rng = np.random.default_rng(42)

    def comma_axis(dec: int = 1) -> FuncFormatter:
        return FuncFormatter(lambda x, _pos: f"{x:.{dec}f}".replace(".", ","))

    # -----------------------------------------------------------------------
    # Chart 11: 2x3 All-Points (Row 1) vs Uncensored/Near-Zone (Row 2)
    #           Full Raw Scatter + Mean±SD + Logarithmic LDPL + Diagnostic Poly
    # -----------------------------------------------------------------------
    scope_by_id = {s[0]: s for s in scopes}
    grid_order = [
        ("A1_11PT", "A1 (Port 1) — Semua 11 Titik (Nol Eksklusi)"),
        ("A2_6PT", "A2 (Port 2) — Semua 6 Titik (Nol Eksklusi)"),
        ("A3_6PT_FULL", "A3 (Port 3) — Semua 6 Titik (Pantulan 3,0–3,5 m)"),
        ("A1_10PT_UNCENS", "A1 (Port 1) — 10 Titik Uncensored (1,00–3,25 m)"),
        ("A2_5PT_UNCENS", "A2 (Port 2) — 5 Titik Uncensored (1,00–2,75 m)"),
        ("A3_4PT_NEAR", "A3 (Port 3) — 4 Titik Zona Dekat (1,00–2,50 m)"),
    ]

    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.6), dpi=DPI)
    for ax, (sid, panel_title) in zip(axes.flat, grid_order):
        _, _, _, dh, dxy_s, full_s, _ = scope_by_id[sid]
        d3d_pts = np.sqrt(np.asarray(dxy_s, dtype=float) ** 2 + dh**2)
        rm = fit_cache[(sid, "d_3D")]
        rp = rm["RAW_POOLED_LDPL"]
        tm = rm["TM20_LDPL"]
        p2 = rm["POLY_DEG2_RAW"]
        p3 = rm["POLY_DEG3_RAW"]

        xs_sc, ys_sc = [], []
        means, sds = [], []
        for d3, arr in zip(d3d_pts, full_s):
            jit = rng.uniform(-0.025, 0.025, size=len(arr))
            xs_sc.append(np.full(len(arr), d3) + jit)
            ys_sc.append(arr)
            means.append(float(np.mean(arr)))
            sds.append(float(np.std(arr, ddof=1)))
        ax.scatter(
            np.concatenate(xs_sc),
            np.concatenate(ys_sc),
            s=6,
            alpha=0.14,
            color="#64748b",
            edgecolors="none",
            label="Sampel RSSI mentah valid",
            zorder=1,
        )
        ax.errorbar(
            d3d_pts,
            means,
            yerr=sds,
            fmt="o",
            color="#0f172a",
            ecolor="#334155",
            elinewidth=1.2,
            capsize=3.0,
            markersize=4.6,
            label="Rata-rata mentah ± 1 SD",
            zorder=5,
        )

        dg = np.linspace(float(d3d_pts[0]) - 0.06, float(d3d_pts[-1]) + 0.06, 220)
        y_rp = rp["rssi0"] - 10.0 * rp["n_exp"] * np.log10(dg)
        y_tm = tm["rssi0"] - 10.0 * tm["n_exp"] * np.log10(dg)
        y_p2 = np.polyval(p2["coeffs"], dg)
        y_p3 = np.polyval(p3["coeffs"], dg)

        ax.plot(dg, y_rp, color="#2563eb", lw=2.3, label="LDPL Logaritmik (RAW_POOLED)", zorder=4)
        ax.plot(dg, y_tm, color="#0f766e", lw=1.6, ls="--", label="LDPL Logaritmik (TM20 Baseline)", zorder=3)
        ax.plot(dg, y_p2, color="#d97706", lw=1.5, ls=":", label="Diagnostik Polinomial Deg-2", zorder=3)
        ax.plot(dg, y_p3, color="#dc2626", lw=1.4, ls="-.", label="Diagnostik Polinomial Deg-3", zorder=3)

        gate_id = "LULUS" if rp["gate_pt_pass"] == "PASS" else "GAGAL"
        p2_mono_id = "YA" if p2["monotonic_decay"] == "YES" else "TIDAK"
        p3_mono_id = "YA" if p3["monotonic_decay"] == "YES" else "TIDAK"
        eq_box = (
            f"RAW_POOLED LDPL (N={rp['n_eval_samples']:,}):\n".replace(",", ".")
            + f"RSSI(d) = {fmt_id(rp['rssi0'], 2)} − {fmt_id(10.0 * rp['n_exp'], 2)}·log₁₀(d)\n"
            + f"n = {fmt_id(rp['n_exp'], 3)} | R²(smp) = {fmt_id(rp['r2_sample_raw'], 3)} | R²(titik) = {fmt_id(rp['r2_pt_rawmean'], 3)}\n"
            + f"σ(smp) = {fmt_id(rp['rmse_sample_db'], 2)} dB | Syarat: {gate_id}\n"
            + f"Poly Deg-2 R²(smp) = {fmt_id(p2['r2_sample_raw'], 3)} (Mono: {p2_mono_id})\n"
            + f"Poly Deg-3 R²(smp) = {fmt_id(p3['r2_sample_raw'], 3)} (Mono: {p3_mono_id})"
        )
        ax.text(
            0.03,
            0.035,
            eq_box,
            transform=ax.transAxes,
            fontsize=7.3,
            va="bottom",
            ha="left",
            family="DejaVu Sans",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#ffffff", edgecolor="#cbd5e1", alpha=0.92),
            zorder=6,
        )
        ax.set_title(panel_title, pad=6)
        ax.set_xlabel("Jarak Miring 3D, $d_{3\\mathrm{D}}$ (m)")
        ax.set_ylabel("RSSI (dBm)")
        ax.xaxis.set_major_locator(MultipleLocator(0.5 if (float(d3d_pts[-1]) - float(d3d_pts[0])) >= 1.5 else 0.2))
        ax.xaxis.set_major_formatter(comma_axis(1))
        ax.yaxis.set_major_locator(MultipleLocator(2))
        ax.yaxis.set_major_formatter(comma_axis(0))
        y_lo = min(float(np.min(np.concatenate(ys_sc))) - 3.8, -84.8)
        y_hi = float(np.max(np.concatenate(ys_sc))) + 1.4
        ax.set_ylim(y_lo, y_hi)

    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.962),
        ncol=6,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor="#cbd5e1",
        fontsize=8.2,
    )
    fig.suptitle(
        "Verifikasi 1D Pak Adi (DIR-001 & DIR-002): Kurva Logaritmik LDPL vs. Diagnostik Polinomial pada Awan Sampel RSSI Mentah",
        fontsize=12.3,
        fontweight="bold",
        y=0.992,
    )
    fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.928))
    fig.savefig(CHARTS_DIR / "11_pak_adi_1d_all_points_raw_scatter_log_vs_poly.png", dpi=DPI)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Chart 12: Panel A (d_3D vs d_xy sanity) & Panel B (Equal-60s dwell audit)
    # -----------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16.0, 6.0), dpi=DPI)

    sids_all = ["A1_11PT", "A1_10PT_UNCENS", "A2_6PT", "A2_5PT_UNCENS", "A3_6PT_FULL", "A3_4PT_NEAR"]
    xlabels_all = ["A1\n11-pt", "A1\n10-pt", "A2\n6-pt", "A2\n5-pt", "A3\n6-pt", "A3\n4-pt"]
    x_idx = np.arange(len(sids_all)) * 1.18
    w = 0.40

    n_3d = [fit_cache[(s, "d_3D")]["RAW_POOLED_LDPL"]["n_exp"] for s in sids_all]
    n_xy = [fit_cache[(s, "d_xy")]["RAW_POOLED_LDPL"]["n_exp"] for s in sids_all]
    r2_3d = [fit_cache[(s, "d_3D")]["RAW_POOLED_LDPL"]["r2_sample_raw"] for s in sids_all]
    r2_xy = [fit_cache[(s, "d_xy")]["RAW_POOLED_LDPL"]["r2_sample_raw"] for s in sids_all]

    b1 = ax1.bar(x_idx - w / 2 - 0.02, n_3d, width=w, color="#2563eb", label="Kanonis $d_{3\\mathrm{D}}$ ($\\Delta h$ = 1,25 / 1,20 m)")
    b2 = ax1.bar(x_idx + w / 2 + 0.02, n_xy, width=w, color="#f59e0b", label="Uji Kewarasan 2D $d_{xy}$ (abaikan $\\Delta h$)")
    ax1.axhline(1.10, color="#dc2626", ls="--", lw=1.25, label="Ambang Syarat $n \\geq 1{,}10$", zorder=2)

    lbl_bbox = dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.95)
    for rect, val, r2v in zip(b1, n_3d, r2_3d):
        cx = rect.get_x() + rect.get_width() / 2 - 0.04
        cy = val + 0.04
        ax1.text(
            cx,
            cy,
            f"{fmt_id(val, 2)}\nR²={fmt_id(r2v, 2)}",
            ha="center",
            va="bottom",
            fontsize=6.5,
            color="#1e3a8a",
            fontweight="bold",
            bbox=lbl_bbox,
            zorder=6,
        )
    for rect, val, r2v in zip(b2, n_xy, r2_xy):
        cx = rect.get_x() + rect.get_width() / 2 + 0.06
        cy = 1.18 if (0.95 <= val <= 1.13) else (val + 0.04)
        ax1.text(
            cx,
            cy,
            f"{fmt_id(val, 2)}\nR²={fmt_id(r2v, 2)}",
            ha="center",
            va="bottom",
            fontsize=6.5,
            color="#92400e",
            bbox=lbl_bbox,
            zorder=6,
        )
    ax1.set_xticks(x_idx)
    ax1.set_xticklabels(xlabels_all)
    ax1.set_xlim(x_idx[0] - 0.65, x_idx[-1] + 0.68)
    ax1.set_ylim(0, 2.28)
    ax1.yaxis.set_major_locator(MultipleLocator(0.25))
    ax1.yaxis.set_major_formatter(comma_axis(2))
    ax1.set_ylabel("Eksponen Path Loss Empiris, $n_i$ (RAW_POOLED)")
    ax1.set_title("(A) Sensitivitas Geometri 1D: $d_{3\\mathrm{D}}$ (Kanonis) vs. $d_{xy}$ (2D)", pad=8)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", fontsize=7.9)

    # Panel B: Equal-Dwell 60 s control across 4 methods on key scopes
    sids_eq = ["A1_11PT", "A1_10PT_UNCENS", "A2_6PT", "A2_5PT_UNCENS", "A3_4PT_NEAR"]
    xlabels_eq = ["A1 11-pt\n(70–180 dtk)", "A1 10-pt\n(70–180 dtk)", "A2 6-pt\n(75–90 dtk)", "A2 5-pt\n(75–90 dtk)", "A3 4-pt\n(70–85 dtk)"]
    xe = np.arange(len(sids_eq)) * 1.12
    we = 0.21
    m_specs = [
        ("TM20_LDPL", "TM20_OLS (Baseline)", "#64748b"),
        ("RAW_MEAN_LDPL", "RAW_MEAN_OLS (Bobot Setara)", "#059669"),
        ("RAW_POOLED_LDPL", "RAW_POOLED_OLS (Durasi Penuh)", "#2563eb"),
        ("RAW_POOLED_EQ60S_LDPL", "RAW_POOLED_EQ60S (Seragam 60 dtk)", "#9333ea"),
    ]
    for i, (mf, lbl, col) in enumerate(m_specs):
        vals = [fit_cache[(s, "d_3D")][mf]["n_exp"] for s in sids_eq]
        bars = ax2.bar(xe + (i - 1.5) * we, vals, width=we, color=col, label=lbl, zorder=3)
        for rect, val in zip(bars, vals):
            cy = 1.17 if (0.95 <= val <= 1.12) else (val + 0.04)
            ax2.text(
                rect.get_x() + rect.get_width() / 2,
                cy,
                fmt_id(val, 2),
                ha="center",
                va="bottom",
                fontsize=6.8,
                rotation=90,
                bbox=dict(boxstyle="round,pad=0.08", facecolor="white", edgecolor="none", alpha=0.95),
                zorder=6,
            )
    ax2.axhline(1.10, color="#dc2626", ls="--", lw=1.25, label="Ambang Syarat $n \\geq 1{,}10$", zorder=2)
    ax2.set_xticks(xe)
    ax2.set_xticklabels(xlabels_eq)
    ax2.set_ylim(0, 2.28)
    ax2.yaxis.set_major_locator(MultipleLocator(0.25))
    ax2.yaxis.set_major_formatter(comma_axis(2))
    ax2.set_ylabel("Eksponen Path Loss Empiris, $n_i$ ($d_{3\\mathrm{D}}$)")
    ax2.set_title("(B) Kontrol Durasi Diam Seragam 60 dtk (Audit Bobot Sampel A1)", pad=8)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", fontsize=7.7)

    fig.suptitle(
        "Audit Sensitivitas 1D LDPL: Jarak Miring $d_{3\\mathrm{D}}$ vs. $d_{xy}$ serta Kontrol Durasi Diam Seragam 60 Detik",
        fontsize=12.1,
        fontweight="bold",
        y=0.975,
    )
    fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.925))
    fig.savefig(CHARTS_DIR / "12_pak_adi_1d_d3d_vs_dxy_and_equal_dwell_audit.png", dpi=DPI)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Chart 13: Strictly Canonical LLS_2D Before-vs-After Vector Maps + Per-Point Bars
    # -----------------------------------------------------------------------
    fig = plt.figure(figsize=(16.5, 10.9), dpi=DPI)
    gs = fig.add_gridspec(2, 3, height_ratios=[1.22, 1.00], hspace=0.56, wspace=0.22)

    map_specs = [
        ("PERANC_MIX", "TM20_OLS", "TM20", "(A) Baseline Awal: PERANC_MIX (TM20)\nLLS_2D"),
        ("PERANC_ALL_RAW", "RAW_POOLED_OLS", "TM20", "(B) Nol Eksklusi: PERANC_ALL_RAW (RAW_POOLED)\nA3 6-pt Penuh → LLS_2D"),
        ("A2CAL_6PT_H1", "RAW_POOLED_OLS", "TM20", "(C) Raw LDPL 6-pt A2: A2CAL_6PT_H1\nRAW_POOLED + LLS_2D"),
    ]
    lookup10 = {(r["cal_setup"], r["cal_method"], r["inf_agg"]): r for r in csv10_rows}
    zone_colors = {"inside": "#16a34a", "boundary": "#2563eb", "outside": "#dc2626"}

    # Smart per-point label offsets so labels stay clear of vectors & triangle lines
    pt_offsets = {
        "U01": (-0.28, 0.12),
        "U02": (0.08, 0.13),
        "U03": (0.09, 0.11),
        "U04": (-0.33, 0.08),
        "U05": (-0.36, 0.12),
        "U06": (0.10, 0.09),
        "U07": (-0.34, 0.09),
        "U08": (-0.36, -0.20),
        "U09": (0.10, -0.18),
    }
    pt_halo = dict(boxstyle="round,pad=0.11", facecolor="white", edgecolor="none", alpha=0.84)

    for col_i, (setup, cm, agg, title_base) in enumerate(map_specs):
        ax = fig.add_subplot(gs[0, col_i])
        row_m = lookup10[(setup, cm, agg)]
        coords = pred_coords_cache[(setup, cm, agg)]

        tri_x = [ANCHORS_2D[1][0], ANCHORS_2D[2][0], ANCHORS_2D[3][0], ANCHORS_2D[1][0]]
        tri_y = [ANCHORS_2D[1][1], ANCHORS_2D[2][1], ANCHORS_2D[3][1], ANCHORS_2D[1][1]]
        ax.fill(tri_x, tri_y, color="#dbeafe", alpha=0.24, zorder=0)
        ax.plot(tri_x, tri_y, color="#1d4ed8", lw=1.35, ls="--", zorder=1)
        ax.plot(
            [OBS_XMIN, OBS_XMAX, OBS_XMAX, OBS_XMIN, OBS_XMIN],
            [OBS_YMIN, OBS_YMIN, OBS_YMAX, OBS_YMAX, OBS_YMIN],
            color="#475569",
            lw=1.1,
            ls=":",
            zorder=1,
        )
        for p, (ax_x, ax_y) in ANCHORS_2D.items():
            ax.scatter([ax_x], [ax_y], marker="^", s=95, color="#0f172a", zorder=6)
            if p == 1:
                dx_lbl, dy_lbl = -0.26, -0.22
            elif p == 2:
                dx_lbl, dy_lbl = -0.26, 0.11
            else:
                dx_lbl, dy_lbl = 0.08, 0.11
            ax.text(ax_x + dx_lbl, ax_y + dy_lbl, f"A{p}", fontsize=8.4, fontweight="bold", color="#0f172a", bbox=pt_halo, zorder=7)

        vx_lo, vx_hi = 0.30, 4.20
        vy_lo, vy_hi = 2.65, 6.75
        out_of_view_notes = []

        for name, (gx, gy), _, _, zone in U_GRID:
            xh, yh, ek = coords[name]
            col_z = zone_colors[zone]
            ax.scatter([gx], [gy], marker="o", s=50, facecolor="white", edgecolor=col_z, lw=1.8, zorder=5)
            ox, oy = pt_offsets[name]
            ax.text(gx + ox, gy + oy, name, fontsize=7.6, fontweight="bold", color="#0f172a", bbox=pt_halo, zorder=7)

            in_view = (vx_lo <= xh <= vx_hi) and (vy_lo <= yh <= vy_hi)
            if in_view:
                ax.scatter([xh], [yh], marker="x", s=44, color=col_z, lw=1.7, zorder=5)
                ax.annotate(
                    "",
                    xy=(xh, yh),
                    xytext=(gx, gy),
                    arrowprops=dict(arrowstyle="->", color=col_z, lw=1.2, alpha=0.80),
                    zorder=4,
                )
            else:
                dx, dy = xh - gx, yh - gy
                scale = min(
                    abs((vx_hi - 0.12 - gx) / dx) if dx > 0 else (abs((vx_lo + 0.12 - gx) / dx) if dx < 0 else 1e9),
                    abs((vy_hi - 0.12 - gy) / dy) if dy > 0 else (abs((vy_lo + 0.12 - gy) / dy) if dy < 0 else 1e9),
                    1.0,
                )
                tx, ty = gx + dx * scale, gy + dy * scale
                ax.annotate(
                    "",
                    xy=(tx, ty),
                    xytext=(gx, gy),
                    arrowprops=dict(arrowstyle="->", color=col_z, lw=1.2, ls=":", alpha=0.85),
                    zorder=4,
                )
                out_of_view_notes.append(f"{name}: {fmt_id(ek, 1)} m")

        ax.set_xlim(vx_lo, vx_hi)
        ax.set_ylim(vy_lo, vy_hi)
        ax.set_aspect("equal", adjustable="box")
        ax.xaxis.set_major_formatter(comma_axis(1))
        ax.yaxis.set_major_formatter(comma_axis(1))
        ax.set_xlabel("Koordinat $x$ (m)")
        ax.set_ylabel("Koordinat $y$ (m)")
        mae_s = fmt_id(float(row_m["mae_m"]), 3)
        rmse_s = fmt_id(float(row_m["rmse_m"]), 3)
        u05_s = fmt_id(float(row_m["e_U05"]), 3)
        ax.set_title(f"{title_base}\nMAE={mae_s} m | RMSE={rmse_s} m | U05={u05_s} m", fontsize=9.3, pad=6)
        if out_of_view_notes:
            ax.text(
                0.98,
                0.025,
                "Keluar bidang pandang (divergen A3 6-pt):\n" + ", ".join(out_of_view_notes),
                transform=ax.transAxes,
                fontsize=6.7,
                va="bottom",
                ha="right",
                bbox=dict(boxstyle="round,pad=0.28", facecolor="#fef2f2", edgecolor="#ef4444", alpha=0.94),
                zorder=8,
            )

    # Shared compact legend for top vector maps (A)-(C)
    map_legend_handles = [
        Line2D([0], [0], marker="o", color="w", markerfacecolor="white", markeredgecolor="#16a34a", markeredgewidth=1.8, markersize=7, label="Ground Truth: Inside"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="white", markeredgecolor="#2563eb", markeredgewidth=1.8, markersize=7, label="Ground Truth: Boundary"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor="white", markeredgecolor="#dc2626", markeredgewidth=1.8, markersize=7, label="Ground Truth: Outside"),
        Line2D([0], [0], marker="x", color="#334155", lw=1.2, markersize=6.5, label="Estimasi LLS_2D & Vektor Galat"),
        Line2D([0], [0], marker="^", color="w", markerfacecolor="#0f172a", markersize=7.5, label="Antena A1–A3"),
        Line2D([0], [0], color="#1d4ed8", lw=1.35, ls="--", label="Segitiga Antena"),
        Line2D([0], [0], color="#475569", lw=1.1, ls=":", label="Batas Zona Aman 3×3 m"),
    ]
    fig.legend(
        handles=map_legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.952),
        ncol=7,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor="#cbd5e1",
        fontsize=7.6,
        columnspacing=1.0,
        handletextpad=0.45,
    )

    # Bottom row spanning all 3 columns: Per-Point U01-U09 Euclidean Error Bar Chart (Strictly LLS_2D)
    ax_bar = fig.add_subplot(gs[1, :])
    pts = [u[0] for u in U_GRID]
    zones = [u[4] for u in U_GRID]
    xb = np.arange(len(pts))
    wb = 0.20

    bar_series = [
        ("PERANC_MIX", "TM20_OLS", "TM20", "Baseline PERANC_MIX (TM20) — MAE 1,454 m", "#94a3b8"),
        ("A2CAL_6PT_H1", "TM20_OLS", "TM20", "Baseline A2CAL_6PT_H1 (TM20) — MAE 1,288 m", "#64748b"),
        ("A2CAL_6PT_H1", "RAW_POOLED_OLS", "TM20", "A2CAL_6PT_H1 (RAW_POOLED → TM20) — MAE 1,256 m", "#2563eb"),
        ("PERANC_UNCENS_T05H2", "RAW_POOLED_EQ60S_OLS", "RAW_MEAN", "PERANC_UNCENS_T05H2 (RAW_POOLED_EQ60S 100% Raw) — MAE 1,220 m", "#059669"),
    ]
    bar_bbox = dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.96)
    for i, (setup, cm, agg, lbl, col) in enumerate(bar_series):
        r = lookup10[(setup, cm, agg)]
        vals = [float(r[f"e_{p}"]) for p in pts]
        bars = ax_bar.bar(xb + (i - 1.5) * wb, vals, width=wb, color=col, label=lbl, zorder=3)
        for rect, val in zip(bars, vals):
            if i in (2, 3):
                cy = 1.08 if (0.87 <= val <= 1.02) else (val + 0.045)
                ax_bar.text(
                    rect.get_x() + rect.get_width() / 2,
                    cy,
                    fmt_id(val, 2),
                    ha="center",
                    va="bottom",
                    fontsize=7.0,
                    fontweight="bold" if val < 1.0 else "normal",
                    color="#0f172a",
                    bbox=bar_bbox,
                    zorder=6,
                )

    ax_bar.axhline(1.0, color="#16a34a", ls="--", lw=1.35, label="Batas Sub-Meter ($e_k < 1{,}00$ m)", zorder=2)
    ax_bar.set_xticks(xb)
    ax_bar.set_xticklabels([f"{p}\n({z})" for p, z in zip(pts, zones)])
    ax_bar.set_ylim(0, 2.65)
    ax_bar.yaxis.set_major_formatter(comma_axis(1))
    ax_bar.set_ylabel("Galat Euclidean 2D, $e_k$ (m)")
    ax_bar.set_title("(D) Perbandingan Galat Per-Titik U01–U09 Khusus Trilaterasi Kanonis LLS_2D (Tanpa NLS/Alternatif)", pad=46)
    ax_bar.legend(
        loc="lower center",
        bbox_to_anchor=(0.5, 1.015),
        ncol=3,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor="#cbd5e1",
        fontsize=7.8,
    )

    fig.suptitle(
        "Evaluasi Spasial 2D Kanonis LLS_2D (U01–U09): Dampak Kalibrasi RSSI Mentah & Pembuktian Nol-Eksklusi A3",
        fontsize=12.3,
        fontweight="bold",
        y=0.986,
    )
    fig.subplots_adjust(left=0.055, right=0.985, top=0.862, bottom=0.058)
    fig.savefig(CHARTS_DIR / "13_pak_adi_2d_lls_before_after_vector_maps_and_per_point.png", dpi=DPI)
    plt.close(fig)

    # -----------------------------------------------------------------------
    # Chart 14: Clean Pure Raw Scatter + Single LDPL Curve
    #           (Zero Mean Dots, Zero Error Bars, Zero TM20/Poly Overlays)
    # -----------------------------------------------------------------------
    grid_order_clean = [
        ("A1_11PT", "A1 (Port 1) — Semua 11 Titik (1,00–3,50 m)"),
        ("A2_6PT", "A2 (Port 2) — Semua 6 Titik (1,00–3,00 m)"),
        ("A3_6PT_FULL", "A3 (Port 3) — Semua 6 Titik (1,00–3,50 m)"),
        ("A1_10PT_UNCENS", "A1 (Port 1) — 10 Titik Uncensored (1,00–3,25 m)"),
        ("A2_5PT_UNCENS", "A2 (Port 2) — 5 Titik Uncensored (1,00–2,75 m)"),
        ("A3_4PT_NEAR", "A3 (Port 3) — 4 Titik Zona Dekat (1,00–2,50 m)"),
    ]
    rng_clean = np.random.default_rng(101)
    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.6), dpi=DPI)
    for ax, (sid, panel_title) in zip(axes.flat, grid_order_clean):
        _, _, _, _dh, dxy_s, full_s, _ = scope_by_id[sid]
        dxy_pts = np.asarray(dxy_s, dtype=float)
        rp = fit_cache[(sid, "d_xy")]["RAW_POOLED_LDPL"]

        ax.set_facecolor("#ffffff")
        ax.grid(True, color="#cbd5e1", alpha=0.45, linestyle="--", linewidth=0.7)

        xs_sc, ys_sc = [], []
        for dx_val, arr in zip(dxy_pts, full_s):
            jit = rng_clean.uniform(-0.016, 0.016, size=len(arr))
            xs_sc.append(np.full(len(arr), dx_val) + jit)
            ys_sc.append(arr)
        all_y = np.concatenate(ys_sc)

        ax.scatter(
            np.concatenate(xs_sc),
            all_y,
            s=11,
            alpha=0.22,
            color="#2563eb",
            edgecolors="none",
            label="Sampel RSSI mentah valid (individu, tanpa rata-rata)",
            zorder=2,
        )

        # Unclipped horizontal-distance axis from 0,0 m: dashed extrapolation (< 1,00 m)
        # + solid measured-range curve (1,00 m..d_max) so the logarithmic elbow is clearly visible
        d_extrap_start = 0.15
        dg_extrap = np.linspace(d_extrap_start, float(dxy_pts[0]), 160)
        y_extrap = rp["rssi0"] - 10.0 * rp["n_exp"] * np.log10(dg_extrap)
        ax.plot(
            dg_extrap,
            y_extrap,
            color="#dc2626",
            lw=2.1,
            ls="--",
            alpha=0.88,
            label="Ekstrapolasi Kurva Logaritmik LDPL (< 1,00 m)",
            zorder=3,
        )

        dg_meas = np.linspace(float(dxy_pts[0]), float(dxy_pts[-1]) + 0.06, 180)
        y_meas = rp["rssi0"] - 10.0 * rp["n_exp"] * np.log10(dg_meas)
        ax.plot(
            dg_meas,
            y_meas,
            color="#dc2626",
            lw=2.6,
            label="Kurva Logaritmik LDPL pada Rentang Terukur (OLS mentah)",
            zorder=4,
        )

        # Subtle vertical reference line at d0 = 1,00 m showing RSSI0 anchor
        ax.axvline(1.0, color="#64748b", ls=":", lw=1.0, alpha=0.65, zorder=1)
        ax.scatter(
            [1.0],
            [rp["rssi0"]],
            marker="D",
            s=30,
            facecolor="#ffffff",
            edgecolor="#dc2626",
            linewidth=1.5,
            label="Titik Referensi $d_0 = 1{,}00$ m ($\\mathrm{RSSI}_0$)",
            zorder=5,
        )

        n_smp_id = f"{rp['n_eval_samples']:,}".replace(",", ".")
        eq_box = (
            f"LDPL Logaritmik (N = {n_smp_id} sampel mentah)\n"
            + f"RSSI(d) = {fmt_id(rp['rssi0'], 2)} − {fmt_id(10.0 * rp['n_exp'], 2)}·log₁₀(d)\n"
            + f"n = {fmt_id(rp['n_exp'], 3)}  |  R²(sampel) = {fmt_id(rp['r2_sample_raw'], 3)}  |  σ = {fmt_id(rp['rmse_sample_db'], 2)} dB"
        )
        ax.text(
            0.03,
            0.035,
            eq_box,
            transform=ax.transAxes,
            fontsize=7.4,
            va="bottom",
            ha="left",
            family="DejaVu Sans",
            bbox=dict(boxstyle="round,pad=0.36", facecolor="#ffffff", edgecolor="#94a3b8", alpha=0.95),
            zorder=6,
        )
        ax.set_title(panel_title, pad=6)
        ax.set_xlabel("Jarak dari Dasar Stand Antena, $d_{xy}$ (m)")
        ax.set_ylabel("RSSI (dBm)")
        ax.set_xlim(0.0, float(dxy_pts[-1]) + 0.18)
        ax.xaxis.set_major_locator(MultipleLocator(0.5))
        ax.xaxis.set_major_formatter(comma_axis(1))

        y_lo = float(np.min(all_y)) - 3.3
        y_hi = max(float(np.max(all_y)), float(y_extrap[0])) + 1.4
        y_span = y_hi - y_lo
        ax.set_ylim(y_lo, y_hi)
        ax.yaxis.set_major_locator(MultipleLocator(2 if y_span <= 16.5 else 4))
        ax.yaxis.set_major_formatter(comma_axis(0))

    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.956),
        ncol=2,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor="#cbd5e1",
        fontsize=8.2,
        markerscale=1.25,
    )
    fig.suptitle(
        "Model 1D LDPL Murni dari Seluruh Sampel RSSI Mentah (Tanpa Rata-Rata & Tanpa Pre-Processing)",
        fontsize=12.4,
        fontweight="bold",
        y=0.988,
    )
    fig.text(
        0.5,
        0.008,
        "Catatan: Sumbu-X dimulai dari 0,0 m memakai jarak horizontal dari dasar stand antena ($d_{xy}$); garis merah putus-putus memperpanjang kurva logaritmik hingga $0{,}15$ m untuk memperlihatkan kelengkungan di bawah $d_0 = 1{,}00$ m (jitter ±0,016 m hanya untuk keterbacaan densitas).",
        ha="center",
        va="bottom",
        fontsize=7.6,
        color="#475569",
        style="italic",
    )
    fig.tight_layout(rect=(0.0, 0.025, 1.0, 0.902))
    fig.savefig(CHARTS_DIR / "14_pak_adi_1d_pure_raw_scatter_ldpl_curve.png", dpi=DPI)
    plt.close(fig)
    print("Generated charts 11, 12, 13, 14 cleanly.")


# ---------------------------------------------------------------------------
# Automated CSV-to-Markdown Report Audit
# ---------------------------------------------------------------------------
def audit_markdown_reports(
    fit_cache: dict[tuple[str, str], dict[str, dict]],
    csv09_rows: list[dict],
    csv10_rows: list[dict],
    csv11_rows: list[dict],
) -> None:
    rep06 = OPT_ROOT / "reports" / "06-pak-adi-raw-ldpl-lls-verification.md"
    readme = OPT_ROOT / "README.md"
    mismatches: list[str] = []

    if not rep06.exists():
        raise SystemExit(f"Audit failed: missing {rep06}")

    text06 = rep06.read_text(encoding="utf-8")
    text_rm = readme.read_text(encoding="utf-8")

    def require_token(text: str, doc: str, token: str, label: str) -> None:
        if token not in text:
            mismatches.append(f"[{doc}] missing {label}: expected `{token}`")

    # 1D comprehensive checks in Report 06 (all 6 scopes, d_3D & d_xy)
    for sid in ("A1_11PT", "A2_6PT", "A3_6PT_FULL", "A1_10PT_UNCENS", "A2_5PT_UNCENS", "A3_4PT_NEAR"):
        rp = fit_cache[(sid, "d_3D")]["RAW_POOLED_LDPL"]
        p2 = fit_cache[(sid, "d_3D")]["POLY_DEG2_RAW"]
        p3 = fit_cache[(sid, "d_3D")]["POLY_DEG3_RAW"]
        eq = fit_cache[(sid, "d_3D")]["RAW_POOLED_EQ60S_LDPL"]
        dxy = fit_cache[(sid, "d_xy")]["RAW_POOLED_LDPL"]
        require_token(text06, "reports/06", fmt_id(rp["n_exp"], 3), f"{sid} RAW_POOLED n")
        require_token(text06, "reports/06", fmt_id(eq["n_exp"], 3), f"{sid} EQ60S n")
        require_token(text06, "reports/06", fmt_id(rp["r2_sample_raw"], 4), f"{sid} RAW_POOLED R2_sample")
        require_token(text06, "reports/06", fmt_id(rp["r2_pt_rawmean"], 4), f"{sid} RAW_POOLED R2_pt")
        require_token(text06, "reports/06", fmt_id(rp["rmse_sample_db"], 2), f"{sid} RAW_POOLED sigma")
        require_token(text06, "reports/06", fmt_id(p2["r2_sample_raw"], 4), f"{sid} POLY_DEG2 R2_sample")
        require_token(text06, "reports/06", fmt_id(p3["r2_sample_raw"], 4), f"{sid} POLY_DEG3 R2_sample")
        require_token(text06, "reports/06", fmt_id(dxy["n_exp"], 3), f"{sid} d_xy n")
        require_token(text06, "reports/06", fmt_id(dxy["r2_sample_raw"], 4), f"{sid} d_xy R2_sample")

    # 2D settled & sliding-window LLS_2D checks (all 16 Table 3 rows)
    l10 = {(r["cal_setup"], r["cal_method"], r["inf_agg"]): r for r in csv10_rows}
    l11 = {(r["cal_setup"], r["cal_method"], r["inf_agg"], r["win_sec"]): r for r in csv11_rows}
    table3_keys = [
        ("PERANC_ALL_RAW", "TM20_OLS", "TM20"),
        ("PERANC_ALL_RAW", "RAW_POOLED_OLS", "TM20"),
        ("PERANC_ALL_RAW", "RAW_POOLED_OLS", "RAW_MEAN"),
        ("PERANC_ALL_RAW", "RAW_POOLED_EQ60S_OLS", "TM20"),
        ("PERANC_MIX", "TM20_OLS", "TM20"),
        ("PERANC_MIX", "RAW_POOLED_OLS", "TM20"),
        ("PERANC_MIX", "RAW_POOLED_EQ60S_OLS", "TM20"),
        ("A2CAL_6PT_H1", "TM20_OLS", "TM20"),
        ("A2CAL_6PT_H1", "RAW_POOLED_OLS", "TM20"),
        ("A2CAL_6PT_H1", "RAW_POOLED_EQ60S_OLS", "TM20"),
        ("PERANC_UNCENS_T05H2", "TM20_OLS", "TM20"),
        ("PERANC_UNCENS_T05H2", "RAW_MEAN_OLS", "TM20"),
        ("PERANC_UNCENS_T05H2", "RAW_MEAN_OLS", "RAW_MEAN"),
        ("PERANC_UNCENS_T05H2", "RAW_POOLED_OLS", "TM20"),
        ("PERANC_UNCENS_T05H2", "RAW_POOLED_EQ60S_OLS", "TM20"),
        ("PERANC_UNCENS_T05H2", "RAW_POOLED_EQ60S_OLS", "RAW_MEAN"),
    ]
    for setup, cm, agg in table3_keys:
        r10 = l10[(setup, cm, agg)]
        r11 = l11[(setup, cm, agg, "2.5")]
        require_token(text06, "reports/06", fmt_id(float(r10["mae_m"]), 3), f"{setup}/{cm}/{agg} MAE")
        require_token(text06, "reports/06", fmt_id(float(r10["rmse_m"]), 3), f"{setup}/{cm}/{agg} RMSE")
        require_token(text06, "reports/06", fmt_id(float(r10["max_err_m"]), 3), f"{setup}/{cm}/{agg} MAX")
        require_token(text06, "reports/06", fmt_id(float(r10["e_U05"]), 3), f"{setup}/{cm}/{agg} U05")
        require_token(text06, "reports/06", fmt_id(float(r11["terkini_pct"]), 1) + "%", f"{setup}/{cm}/{agg} TERKINI%")
        require_token(text06, "reports/06", fmt_id(float(r11["anom_pct"]), 1) + "%", f"{setup}/{cm}/{agg} ANOM%")

    # README Subbab 6 check
    require_token(text_rm, "README.md", "06-pak-adi-raw-ldpl-lls-verification.md", "Subbab 6 link")
    require_token(text_rm, "README.md", "09_pak_adi_1d_raw_log_vs_poly_and_dxy.csv", "CSV 09 link")
    require_token(text_rm, "README.md", "10_pak_adi_2d_lls_settled_matrix.csv", "CSV 10 link")
    require_token(text_rm, "README.md", "11_pak_adi_2d_lls_sliding_window_matrix.csv", "CSV 11 link")
    require_token(text_rm, "README.md", "11_pak_adi_1d_all_points_raw_scatter_log_vs_poly.png", "Chart 11 link")
    require_token(text_rm, "README.md", "12_pak_adi_1d_d3d_vs_dxy_and_equal_dwell_audit.png", "Chart 12 link")
    require_token(text_rm, "README.md", "13_pak_adi_2d_lls_before_after_vector_maps_and_per_point.png", "Chart 13 link")
    require_token(text_rm, "README.md", "14_pak_adi_1d_pure_raw_scatter_ldpl_curve.png", "Chart 14 link")
    require_token(text06, "reports/06", "14_pak_adi_1d_pure_raw_scatter_ldpl_curve.png", "Chart 14 embed")

    if mismatches:
        print("PAK-ADI REPORT AUDIT FAILED:")
        for m in mismatches:
            print(" -", m)
        raise SystemExit(1)
    print("PAK-ADI REPORT AUDIT PASSED: 0 numeric mismatches across README.md and reports/06.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Pak Adi pre-report raw-RSSI LDPL & canonical LLS_2D verification.")
    parser.add_argument("--verify-stats", action="store_true", help="Recompute CSVs and stats without regenerating PNGs.")
    parser.add_argument("--audit-reports", action="store_true", help="Audit reports/06 and README.md against CSVs 09-11.")
    args = parser.parse_args()
    run_all(verify_only=args.verify_stats, audit_reports=args.audit_reports)


if __name__ == "__main__":
    main()
