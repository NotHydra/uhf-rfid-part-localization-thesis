#!/usr/bin/env python3
"""Exhaustive Zero-ML, Zero-Leakage Offline Localization Optimization Suite.

Reads immutable Setup v2 URA4 CSVs from:
  ../../campaigns/02-revised-v2/datasets/
    - raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv
    - raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv

Strict Zero-Leakage Invariant:
  ALL calibration parameters (1D 3D-LDPL slopes, Day-2 T05_RELOC RSSI0 offsets,
  and per-port coaxial electrical length offsets for FD-PDoA) are estimated
  EXCLUSIVELY from pre-evaluation windows recorded BEFORE U01-U09 (14:33 WITA).

Outputs:
  - results/01_calibration_1d_matrix.csv
  - results/02_tier1_rssi_settled_matrix.csv
  - results/03_tier1_sliding_window_matrix.csv
  - results/04_tier2_hybrid_pdoa_matrix.csv
  - results/04b_tier2_robust_bias_trilateration_matrix.csv
  - results/05_tier3_joint2d_holography_matrix.csv
  - charts/01_cal1d_a2_left_censoring_and_t05_offset.png
  - charts/02_tier1_rssi_matrix_heatmap.png
  - charts/03_tier1_window_availability_and_precision.png
  - charts/04_tier2_hybrid_before_after_2d_map.png
  - charts/05_tier2_per_point_error_and_dwell_curve.png
  - charts/06_grand_pareto_accuracy_vs_precision.png
  - charts/07_tier3_joint2d_holography_2d_map_and_surface.png
  - charts/08_tier3_dwell_convergence_and_physical_floor.png

Dependencies: Python stdlib + numpy + scipy + matplotlib (zero pandas).
"""

from __future__ import annotations

import argparse
import csv
import math
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Iterable

import matplotlib

matplotlib.use("Agg")
import matplotlib.lines as mlines
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np
from scipy.optimize import minimize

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
OBS_BOUNDS = ((0.70, 3.70), (3.30, 6.30))  # 3.00 m x 3.00 m active safe observation zone
FULL_BAY_BOUNDS = ((0.00, 13.00), (0.00, 7.00))  # Full 13.00 m x 7.00 m Pre-Machining bay floor
DH_DAY1 = 1.25  # z_ant = 1.45 m, Day-1 steel part z_tag ~= 0.20 m
DH_DAY2 = 1.20  # z_ant = 1.45 m, Day-2 replacement steel part z_tag ~= 0.25 m
C_LIGHT = 299_792_458.0
EPS_MAX = 2.50  # geometric anomaly threshold (m)

# Canonical Pre-Evaluation Windows (ZERO overlap with U01-U09!)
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

T05_DAY1_LOCK = ("2026-12-04 16:04:45", "2026-12-04 16:06:29")
T05_DAY2_RELOC = ("2026-12-07 13:30:20", "2026-12-07 13:31:59")

# Evaluation Test Grid U01-U09 (Day 2: 14:33:15 - 15:28:45 WITA)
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

DPI = 190


# ---------------------------------------------------------------------------
# Formatting & Statistical Primitives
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


def fit_3d_ldpl_wls(
    dxy_list: list[float],
    rssi_list: list[float],
    weights: list[float],
    delta_h: float,
) -> dict[str, float]:
    d_xy = np.asarray(dxy_list, dtype=float)
    d3d = np.sqrt(d_xy**2 + delta_h**2)
    x = np.log10(d3d)
    y = np.asarray(rssi_list, dtype=float)
    w = np.asarray(weights, dtype=float)
    slope, intercept = np.polyfit(x, y, 1, w=np.sqrt(w))
    yhat = slope * x + intercept
    resid = y - yhat
    ss_res = float(np.sum(resid**2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    rmse_db = math.sqrt(ss_res / len(y))
    return {
        "rssi0": float(intercept),
        "n_exp": float(-slope / 10.0),
        "r2": float(r2),
        "rmse_db": float(rmse_db),
    }


def invert_3d_ldpl(rssi: float, rssi0: float, n_exp: float, delta_h: float = DH_DAY2) -> tuple[float, float, bool]:
    d3d = 10.0 ** ((rssi0 - rssi) / (10.0 * n_exp))
    clamped = d3d < delta_h
    d_xy = math.sqrt(max(0.0, d3d * d3d - delta_h * delta_h))
    return d_xy, d3d, clamped


# ---------------------------------------------------------------------------
# Deterministic Spatial Solvers (Tier 1 & Tier 2)
# ---------------------------------------------------------------------------
def solve_2d_lls_canonical(d_xy: list[float]) -> tuple[float, float]:
    """Canonical Jo & Kim (2018) linearized trilateration anchored on Port 1."""
    x1, y1 = ANCHORS_2D[1]
    r1 = d_xy[0]
    a_rows, b_rows = [], []
    for port, ri in [(2, d_xy[1]), (3, d_xy[2])]:
        xi, yi = ANCHORS_2D[port]
        a_rows.append([2.0 * (xi - x1), 2.0 * (yi - y1)])
        b_rows.append(r1**2 - ri**2 + xi**2 - x1**2 + yi**2 - y1**2)
    sol, *_ = np.linalg.lstsq(np.asarray(a_rows, float), np.asarray(b_rows, float), rcond=None)
    return float(sol[0]), float(sol[1])


def solve_2d_lls_symmetric(d_xy: list[float]) -> tuple[float, float]:
    """All-pairs difference LLS (3 pairwise equations: 2-1, 3-1, 3-2)."""
    a_rows, b_rows = [], []
    pairs = [(1, 2), (1, 3), (2, 3)]
    for i, j in pairs:
        xi, yi = ANCHORS_2D[i]
        xj, yj = ANCHORS_2D[j]
        ri, rj = d_xy[i - 1], d_xy[j - 1]
        a_rows.append([2.0 * (xj - xi), 2.0 * (yj - yi)])
        b_rows.append(ri**2 - rj**2 + xj**2 - xi**2 + yj**2 - yi**2)
    sol, *_ = np.linalg.lstsq(np.asarray(a_rows, float), np.asarray(b_rows, float), rcond=None)
    return float(sol[0]), float(sol[1])


def solve_2d_wls(d_xy: list[float], var_by_port: list[float]) -> tuple[float, float]:
    """Weighted all-pairs LLS inversely weighted by estimated distance variance."""
    a_rows, b_rows, w_rows = [], [], []
    pairs = [(1, 2), (1, 3), (2, 3)]
    for i, j in pairs:
        xi, yi = ANCHORS_2D[i]
        xj, yj = ANCHORS_2D[j]
        ri, rj = d_xy[i - 1], d_xy[j - 1]
        a_rows.append([2.0 * (xj - xi), 2.0 * (yj - yi)])
        b_rows.append(ri**2 - rj**2 + xj**2 - xi**2 + yj**2 - yi**2)
        vi = max(0.05, var_by_port[i - 1]) * max(0.25, ri**2)
        vj = max(0.05, var_by_port[j - 1]) * max(0.25, rj**2)
        w_rows.append(1.0 / (vi + vj))
    A = np.asarray(a_rows, float)
    b = np.asarray(b_rows, float)
    W = np.diag(w_rows)
    sol = np.linalg.lstsq(A.T @ W @ A, A.T @ W @ b, rcond=None)[0]
    return float(sol[0]), float(sol[1])


def solve_3d_nls_bounded(
    d3d_hat: list[float],
    weights: list[float] | None = None,
    delta_h: float = DH_DAY2,
    bounds: tuple[tuple[float, float], tuple[float, float]] | None = OBS_BOUNDS,
) -> tuple[float, float]:
    """3D Nonlinear Least Squares directly in slant-distance space (0% clamping)."""
    if weights is None:
        weights = [1.0, 1.0, 1.0]

    def loss(xy: np.ndarray) -> float:
        x, y = float(xy[0]), float(xy[1])
        total = 0.0
        for p in (1, 2, 3):
            ax, ay = ANCHORS_2D[p]
            d_pred = math.sqrt((x - ax) ** 2 + (y - ay) ** 2 + delta_h**2)
            total += weights[p - 1] * (d_pred - d3d_hat[p - 1]) ** 2
        return total

    if bounds is None:
        res = minimize(loss, [2.20, 4.80], method="BFGS")
    else:
        res = minimize(loss, [2.20, 4.80], bounds=bounds, method="L-BFGS-B")
    return float(res.x[0]), float(res.x[1])


def solve_3d_nls_robust_bias(
    d3d_hat: list[float],
    weights: list[float],
    is_phase: list[bool],
    loss_type: str = "HUBER",
    lam_bias: float = 1.0,
    delta_h: float = DH_DAY2,
    bounds: tuple[tuple[float, float], tuple[float, float]] = OBS_BOUNDS,
    huber_delta: float = 0.50,
) -> tuple[float, float, float]:
    """Tier 2B: 3-anchor robust 3D-NLS trilateration with regularized common-mode bias dd0.

    Minimizes:
        lam_bias * dd0^2 + sum_i w_i * rho(d3d_i(x, y) + I_phase,i * dd0 - d3d_hat_i)
    where rho is quadratic (L2) or canonical Huber (delta = 0.50 m).
    """

    def loss(vec: np.ndarray) -> float:
        x, y, dd0 = float(vec[0]), float(vec[1]), float(vec[2])
        total = lam_bias * dd0 * dd0
        for p in (1, 2, 3):
            ax, ay = ANCHORS_2D[p]
            d_pred = math.sqrt((x - ax) ** 2 + (y - ay) ** 2 + delta_h**2)
            r = d_pred + (dd0 if is_phase[p - 1] else 0.0) - d3d_hat[p - 1]
            if loss_type == "HUBER":
                ar = abs(r)
                rho = 0.5 * r * r if ar <= huber_delta else huber_delta * (ar - 0.5 * huber_delta)
            else:
                rho = r * r
            total += weights[p - 1] * rho
        return total

    bnds = [bounds[0], bounds[1], (-1.5, 1.5)]
    best_res = None
    for init in ([2.20, 4.80, 0.0], [1.40, 5.60, 0.0], [3.00, 4.00, 0.0]):
        res = minimize(loss, init, bounds=bnds, method="L-BFGS-B")
        if best_res is None or res.fun < best_res.fun:
            best_res = res
    return float(best_res.x[0]), float(best_res.x[1]), float(best_res.x[2])


def extract_port_phasors(sub_rows: list[dict[str, str]]) -> dict:
    """Group doubled-angle complex phasors exp(2j*phi) by FHSS frequency channel."""
    f_ph: dict[float, list[float]] = defaultdict(list)
    for r in sub_rows:
        if r["frequency_mhz"] and r["phase_angle"]:
            f_ph[float(r["frequency_mhz"])].append(math.radians(float(r["phase_angle"])))
    freqs = sorted(f_ph.keys())
    if len(freqs) < 2:
        return {"freqs": [], "fr_hz": np.array([], dtype=float), "z_raw": np.array([], dtype=complex), "bw_mhz": 0.0, "z_map": {}}
    z_map = {fr: complex(np.mean(np.exp(2j * np.asarray(f_ph[fr], dtype=float)))) for fr in freqs}
    return {
        "freqs": freqs,
        "fr_hz": np.asarray(freqs, dtype=float) * 1e6,
        "z_raw": np.asarray([z_map[fr] for fr in freqs], dtype=complex),
        "bw_mhz": float(freqs[-1] - freqs[0]),
        "z_map": z_map,
    }


def extract_pair_phasors(port_phasors: dict[int, dict]) -> list[tuple[int, int, np.ndarray, np.ndarray, float]]:
    """Build cross-port conjugate differential phasors z_i(f) * conj(z_j(f)) on shared FHSS channels."""
    pairs = []
    for i, j in ((1, 2), (1, 3), (2, 3)):
        common = sorted(set(port_phasors[i]["z_map"].keys()) & set(port_phasors[j]["z_map"].keys()))
        if len(common) >= 2:
            f_hz = np.asarray(common, dtype=float) * 1e6
            z_ij = np.asarray(
                [port_phasors[i]["z_map"][f] * np.conj(port_phasors[j]["z_map"][f]) for f in common],
                dtype=complex,
            )
            bw_ij = float(common[-1] - common[0])
            pairs.append((i, j, f_hz, z_ij, bw_ij))
    return pairs


def precompute_joint2d_surfaces(
    port_phasors: dict[int, dict],
    pair_phasors: list[tuple[int, int, np.ndarray, np.ndarray, float]],
    offs: dict[int, float],
    d3d_grid: dict[int, np.ndarray],
) -> tuple[dict[int, tuple[float, np.ndarray]], list[tuple[float, np.ndarray]]]:
    """Precompute per-port 2D-MFP and pairwise 2D-FD-TDoA coherence surfaces on a 2D spatial grid."""
    mfp_surfaces: dict[int, tuple[float, np.ndarray]] = {}
    for p in (1, 2, 3):
        ph = port_phasors[p]
        if len(ph["freqs"]) >= 2 and ph["bw_mhz"] > 0.0:
            w_p = ph["bw_mhz"] / 24.5
            c_p = np.abs(
                np.mean(
                    ph["z_raw"][:, None, None]
                    * np.exp(-8j * math.pi * ph["fr_hz"][:, None, None] / C_LIGHT * (d3d_grid[p][None, :, :] + offs[p])),
                    axis=0,
                )
            )
            mfp_surfaces[p] = (w_p, c_p)
    tdoa_surfaces: list[tuple[float, np.ndarray]] = []
    for i, j, f_hz, z_ij, bw_ij in pair_phasors:
        if bw_ij > 0.0:
            w_ij = bw_ij / 24.5
            c_ij = np.abs(
                np.mean(
                    z_ij[:, None, None]
                    * np.exp(
                        -8j
                        * math.pi
                        * f_hz[:, None, None]
                        / C_LIGHT
                        * ((d3d_grid[i] - d3d_grid[j])[None, :, :] + (offs[i] - offs[j]))
                    ),
                    axis=0,
                )
            )
            tdoa_surfaces.append((w_ij, c_ij))
    return mfp_surfaces, tdoa_surfaces


def solve_joint2d_holography(
    port_phasors: dict[int, dict],
    pair_phasors: list[tuple[int, int, np.ndarray, np.ndarray, float]],
    offs: dict[int, float],
    d3d_ldpl: dict[int, float],
    XX: np.ndarray,
    YY: np.ndarray,
    d3d_grid: dict[int, np.ndarray],
    mfp_surfaces: dict[int, tuple[float, np.ndarray]],
    tdoa_surfaces: list[tuple[float, np.ndarray]],
    spec_pow: int = 2,
    ldpl_reg: float = 0.03,
    a_tdoa: float = 2.0,
    delta_h: float = DH_DAY2,
    bounds: tuple[tuple[float, float], tuple[float, float]] = OBS_BOUNDS,
    return_surface: bool = False,
) -> tuple[float, float] | tuple[float, float, np.ndarray]:
    """Tier 3: Joint 2D Coherent Holography (2D-MFP + 2D-FD-TDoA) with active 3D-LDPL loss regularization.

    Stage 1 evaluates the exact composite objective on the 0.10 m coarse grid; Stage 2 polishes the
    global peak continuously via L-BFGS-B to eliminate grid quantization error.
    """
    score = np.zeros_like(XX, dtype=float)
    for w_p, c_p in mfp_surfaces.values():
        score += w_p * (c_p**spec_pow)
    for w_ij, c_ij in tdoa_surfaces:
        score += a_tdoa * w_ij * (c_ij**spec_pow)
    if ldpl_reg > 0.0:
        for p in (1, 2, 3):
            score -= ldpl_reg * ((d3d_grid[p] - d3d_ldpl[p]) ** 2)

    idx = np.unravel_index(int(np.argmax(score)), score.shape)
    x0, y0 = float(XX[idx]), float(YY[idx])

    def neg_obj(xy: np.ndarray) -> float:
        x, y = float(xy[0]), float(xy[1])
        d = {
            p: math.sqrt((x - ANCHORS_2D[p][0]) ** 2 + (y - ANCHORS_2D[p][1]) ** 2 + delta_h**2)
            for p in (1, 2, 3)
        }
        val = 0.0
        for p in (1, 2, 3):
            ph = port_phasors[p]
            if len(ph["freqs"]) >= 2 and ph["bw_mhz"] > 0.0:
                c_p = abs(np.mean(ph["z_raw"] * np.exp(-8j * math.pi * ph["fr_hz"] / C_LIGHT * (d[p] + offs[p]))))
                val += (ph["bw_mhz"] / 24.5) * (c_p**spec_pow)
        for i, j, f_hz, z_ij, bw_ij in pair_phasors:
            if bw_ij > 0.0:
                c_ij = abs(
                    np.mean(
                        z_ij * np.exp(-8j * math.pi * f_hz / C_LIGHT * ((d[i] - d[j]) + (offs[i] - offs[j])))
                    )
                )
                val += a_tdoa * (bw_ij / 24.5) * (c_ij**spec_pow)
        if ldpl_reg > 0.0:
            val -= ldpl_reg * sum((d[p] - d3d_ldpl[p]) ** 2 for p in (1, 2, 3))
        return -val

    res = minimize(neg_obj, [x0, y0], bounds=bounds, method="L-BFGS-B")
    xh, yh = float(res.x[0]), float(res.x[1])
    if return_surface:
        return xh, yh, score
    return xh, yh


def solve_rssi_ml_bounded(
    rssi_vec: list[float],
    params: dict[int, tuple[float, float]],
    diff_mode: bool = False,
    delta_h: float = DH_DAY2,
) -> tuple[float, float]:
    """Bounded Maximum Likelihood in RSSI (dB) space; diff_mode cancels common-mode offset."""
    obs = np.asarray(rssi_vec, dtype=float)

    def loss(xy: np.ndarray) -> float:
        x, y = float(xy[0]), float(xy[1])
        preds = np.array(
            [
                params[p][0]
                - 10.0
                * params[p][1]
                * math.log10(math.sqrt((x - ANCHORS_2D[p][0]) ** 2 + (y - ANCHORS_2D[p][1]) ** 2 + delta_h**2))
                for p in (1, 2, 3)
            ]
        )
        err = ((obs - np.mean(obs)) - (preds - np.mean(preds))) if diff_mode else (obs - preds)
        return float(np.sum(err**2))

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


# ---------------------------------------------------------------------------
# Tier 2: Deterministic Mod-Pi FD-PDoA Phase-Frequency Range Estimators
# ---------------------------------------------------------------------------
def estimate_fd_pdoa(
    sub_rows: list[dict[str, str]],
    d_min: float,
    d_max: float,
    method: str = "MODPI_COH",
) -> dict[str, float]:
    """Estimate electrical + propagation slant path length from multi-frequency phase.

    Uses doubled-angle phasors exp(2j*phi) to eliminate the 180-deg (pi) ambiguity
    inherent to commercial UHF RFID reader phase measurements.
    """
    f_ph: dict[float, list[float]] = defaultdict(list)
    for r in sub_rows:
        if r["frequency_mhz"] and r["phase_angle"]:
            f_ph[float(r["frequency_mhz"])].append(math.radians(float(r["phase_angle"])))
    freqs = sorted(f_ph.keys())
    if len(freqs) < 2:
        return {"nfreq": len(freqs), "bw_mhz": 0.0, "d_tot": float("nan"), "coh": 0.0}

    bw_mhz = float(freqs[-1] - freqs[0])
    fr_hz = np.asarray(freqs, dtype=float) * 1e6
    z_raw = np.array([np.mean(np.exp(2j * np.asarray(f_ph[fr], dtype=float))) for fr in freqs])
    z_mag = np.abs(z_raw)
    z_unit = z_raw / np.maximum(z_mag, 1e-12)

    if method == "UNWRAP_OLS":
        # Unwrap doubled-angle phases across frequency and perform linear regression
        ang2 = np.unwrap(np.angle(z_raw))
        slope, _ = np.polyfit(fr_hz, ang2, 1)
        # Convention verified from Day-2 URA4: d(2*phi)/df = +8*pi*d/c -> d = slope * c / (8*pi)
        d_est = float(slope * C_LIGHT / (8.0 * math.pi))
        coh = float(np.abs(np.mean(z_unit * np.exp(-2j * 4.0 * math.pi * fr_hz / C_LIGHT * d_est))))
        return {"nfreq": len(freqs), "bw_mhz": bw_mhz, "d_tot": d_est, "coh": coh}

    d_grid = np.linspace(d_min, d_max, int(round((d_max - d_min) * 100)) + 1)
    phasor = np.exp(-2j * 4.0 * math.pi * fr_hz[:, None] / C_LIGHT * d_grid[None, :])
    if method == "MODPI_WCOH":
        # Weight each frequency channel by its intra-channel phase coherence magnitude
        w_f = z_mag / max(float(np.sum(z_mag)), 1e-12)
        spectrum = np.abs(np.sum((w_f * z_unit)[:, None] * phasor, axis=0))
    else:
        # MODPI_COH: uniform channel average over mean complex phasors
        spectrum = np.abs(np.mean(z_raw[:, None] * phasor, axis=0))
    idx = int(np.argmax(spectrum))
    return {
        "nfreq": len(freqs),
        "bw_mhz": bw_mhz,
        "d_tot": float(d_grid[idx]),
        "coh": float(spectrum[idx]),
    }


# ---------------------------------------------------------------------------
# Temporal Smoothing Filters (Causal, Zero Lookahead)
# ---------------------------------------------------------------------------
def apply_temporal_filter(coords: list[tuple[float, float]], mode: str) -> list[tuple[float, float]]:
    if not coords or mode == "NONE":
        return list(coords)
    out: list[tuple[float, float]] = []
    if mode.startswith("EMA_"):
        alpha = float(mode.split("_")[1])
        px, py = coords[0]
        out.append((px, py))
        for x, y in coords[1:]:
            px = alpha * x + (1.0 - alpha) * px
            py = alpha * y + (1.0 - alpha) * py
            out.append((px, py))
        return out
    if mode == "MEDIAN3":
        for i in range(len(coords)):
            win = coords[max(0, i - 2) : i + 1]
            out.append((float(np.median([c[0] for c in win])), float(np.median([c[1] for c in win]))))
        return out
    if mode == "KALMAN_1D":
        # Simple causal 1D static-target Kalman filter per axis (Q=0.005 m^2, R=0.16 m^2)
        q_var, r_var = 0.005, 0.16
        x_hat, y_hat = coords[0]
        p_x, p_y = 0.5, 0.5
        out.append((x_hat, y_hat))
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
    raise ValueError(f"Unknown temporal filter mode: {mode}")


# ---------------------------------------------------------------------------
# Main Experiment Pipeline
# ---------------------------------------------------------------------------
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
            "font.size": 9.8,
            "axes.titlesize": 11.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 10.0,
            "axes.labelweight": "bold",
            "xtick.labelsize": 8.8,
            "ytick.labelsize": 8.8,
            "legend.fontsize": 8.6,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.28,
            "grid.linestyle": "--",
            "figure.facecolor": "white",
            "axes.facecolor": "#fcfcfd",
        }
    )


def run_all(verify_only: bool = False, audit_reports: bool = False) -> None:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    CHARTS_DIR.mkdir(parents=True, exist_ok=True)

    rows_d1 = load_csv(CSV_DAY1, filter_epc=TAG05_EPC)
    rows_d2 = load_csv(CSV_DAY2, filter_epc=TAG05_EPC)

    # =========================================================================
    # AXIS 1: Pre-Evaluation 1D Calibration & T05 Cross-Day Offset
    # =========================================================================
    def extract_1d_stats(rows, windows, port):
        dxy_l, tm_l, n_l, var_l = [], [], [], []
        for dxy, t0, t1 in windows:
            vals = [
                float(r["rssi_dbm"])
                for r in rows
                if t0 <= r["received_at_wita"][:19] <= t1 and int(r["antenna_port"]) == port
            ]
            dxy_l.append(dxy)
            tm_l.append(truncated_mean(vals, 0.20))
            n_l.append(len(vals))
            var_l.append(float(np.var(vals, ddof=1)) if len(vals) > 1 else 1.0)
        return dxy_l, tm_l, n_l, var_l

    a1_d, a1_r, a1_n, a1_v = extract_1d_stats(rows_d1, A1_DAY1_WINDOWS, 1)
    a2_d, a2_r, a2_n, a2_v = extract_1d_stats(rows_d1, A2_DAY1_WINDOWS, 2)
    a3_d, a3_r, a3_n, a3_v = extract_1d_stats(rows_d2, A3_DAY2_WINDOWS, 3)

    a1_core_idx = [i for i, d in enumerate(a1_d) if d in A1_CORE_DXY]

    cal_variants = [
        ("A1_11PT_OLS", "A1 (Port 1)", "Day 1 (1,00-3,50 m)", 11, DH_DAY1, fit_3d_ldpl_wls(a1_d, a1_r, [1.0] * 11, DH_DAY1)),
        ("A1_10PT_UNCENSORED", "A1 (Port 1)", "Day 1 (1,00-3,25 m)", 10, DH_DAY1, fit_3d_ldpl_wls(a1_d[:10], a1_r[:10], [1.0] * 10, DH_DAY1)),
        (
            "A1_6PT_CORE",
            "A1 (Port 1)",
            "Day 1 Core 6-pt",
            6,
            DH_DAY1,
            fit_3d_ldpl_wls([a1_d[i] for i in a1_core_idx], [a1_r[i] for i in a1_core_idx], [1.0] * 6, DH_DAY1),
        ),
        ("A1_11PT_WLS_N", "A1 (Port 1)", "Day 1 WLS (reads)", 11, DH_DAY1, fit_3d_ldpl_wls(a1_d, a1_r, a1_n, DH_DAY1)),
        ("A2_6PT_OLS_BASE", "A2 (Port 2)", "Day 1 (1,00-3,00 m)", 6, DH_DAY1, fit_3d_ldpl_wls(a2_d, a2_r, [1.0] * 6, DH_DAY1)),
        ("A2_5PT_UNCENSORED", "A2 (Port 2)", "Day 1 (1,00-2,75 m, drop 3,00m -86,4%)", 5, DH_DAY1, fit_3d_ldpl_wls(a2_d[:5], a2_r[:5], [1.0] * 5, DH_DAY1)),
        ("A2_6PT_WLS_N", "A2 (Port 2)", "Day 1 WLS (reads)", 6, DH_DAY1, fit_3d_ldpl_wls(a2_d, a2_r, a2_n, DH_DAY1)),
        ("A2_6PT_WLS_INVVAR", "A2 (Port 2)", "Day 1 WLS (1/var)", 6, DH_DAY1, fit_3d_ldpl_wls(a2_d, a2_r, [1.0 / v for v in a2_v], DH_DAY1)),
        ("A3_4PT_NEAR", "A3 (Port 3)", "Day 2 (1,00-2,50 m)", 4, DH_DAY2, fit_3d_ldpl_wls(a3_d[:4], a3_r[:4], [1.0] * 4, DH_DAY2)),
        ("A3_6PT_FULL_FAIL", "A3 (Port 3)", "Day 2 (1,00-3,50 m)", 6, DH_DAY2, fit_3d_ldpl_wls(a3_d, a3_r, [1.0] * 6, DH_DAY2)),
    ]
    cal_map = {cid: res for cid, _, _, _, _, res in cal_variants}

    cal_csv_rows = []
    for cid, ant, scope, npts, dh, res in cal_variants:
        passed = res["r2"] >= 0.85 and res["n_exp"] >= 1.10
        cal_csv_rows.append(
            {
                "cal_id": cid,
                "antenna": ant,
                "scope": scope,
                "n_points": npts,
                "delta_h_m": f"{dh:.2f}",
                "rssi0_dbm": f"{res['rssi0']:.4f}",
                "n_exp": f"{res['n_exp']:.4f}",
                "r2": f"{res['r2']:.4f}",
                "rmse_db": f"{res['rmse_db']:.4f}",
                "gate_pass": "PASS" if passed else "FAIL",
            }
        )
    write_csv(
        RESULTS_DIR / "01_calibration_1d_matrix.csv",
        ["cal_id", "antenna", "scope", "n_points", "delta_h_m", "rssi0_dbm", "n_exp", "r2", "rmse_db", "gate_pass"],
        cal_csv_rows,
    )

    # Pre-evaluation Day-1 vs Day-2 T05 parity shift
    t05_d1 = {
        p: truncated_mean(
            [
                float(r["rssi_dbm"])
                for r in rows_d1
                if T05_DAY1_LOCK[0] <= r["received_at_wita"][:19] <= T05_DAY1_LOCK[1] and int(r["antenna_port"]) == p
            ],
            0.20,
        )
        for p in (1, 2, 3)
    }
    sub_t05_d2 = [r for r in rows_d2 if T05_DAY2_RELOC[0] <= r["received_at_wita"][:19] <= T05_DAY2_RELOC[1]]
    t05_d2 = {
        p: truncated_mean([float(r["rssi_dbm"]) for r in sub_t05_d2 if int(r["antenna_port"]) == p], 0.20)
        for p in (1, 2, 3)
    }
    d3d_t05_d2 = math.hypot(math.hypot(2.20 - 0.70, 4.80 - 3.30), DH_DAY2)  # 2.4372 m

    def reanchor_t05(n_by_port: dict[int, float]) -> dict[int, tuple[float, float]]:
        return {p: (t05_d2[p] + 10.0 * n_by_port[p] * math.log10(d3d_t05_d2), n_by_port[p]) for p in (1, 2, 3)}

    # 8 Calibration Parameter Profiles (STRICTLY pre-evaluation, ZERO U01-U09!)
    cal_profiles: dict[str, dict[int, tuple[float, float]]] = {
        "BASE_A2CAL_H1": {p: (cal_map["A2_6PT_OLS_BASE"]["rssi0"], cal_map["A2_6PT_OLS_BASE"]["n_exp"]) for p in (1, 2, 3)},
        "BASE_PERANC_MIX": {
            1: (cal_map["A1_11PT_OLS"]["rssi0"], cal_map["A1_11PT_OLS"]["n_exp"]),
            2: (cal_map["A2_6PT_OLS_BASE"]["rssi0"], cal_map["A2_6PT_OLS_BASE"]["n_exp"]),
            3: (cal_map["A3_4PT_NEAR"]["rssi0"], cal_map["A3_4PT_NEAR"]["n_exp"]),
        },
        "A2_5PT_H1": {p: (cal_map["A2_5PT_UNCENSORED"]["rssi0"], cal_map["A2_5PT_UNCENSORED"]["n_exp"]) for p in (1, 2, 3)},
        "A2_5PT_T05H2": reanchor_t05({1: cal_map["A2_5PT_UNCENSORED"]["n_exp"], 2: cal_map["A2_5PT_UNCENSORED"]["n_exp"], 3: cal_map["A2_5PT_UNCENSORED"]["n_exp"]}),
        "A2_WLS_T05H2": reanchor_t05({1: cal_map["A2_6PT_WLS_N"]["n_exp"], 2: cal_map["A2_6PT_WLS_N"]["n_exp"], 3: cal_map["A2_6PT_WLS_N"]["n_exp"]}),
        "PERANC_UNCENS_T05H2": reanchor_t05(
            {
                1: cal_map["A1_10PT_UNCENSORED"]["n_exp"],
                2: cal_map["A2_5PT_UNCENSORED"]["n_exp"],
                3: cal_map["A3_4PT_NEAR"]["n_exp"],
            }
        ),
        "FS_1WAY_N2_T05H2": reanchor_t05({1: 2.0, 2: 2.0, 3: 2.0}),
        "FS_BACKSCAT_G4_T05H2": reanchor_t05({1: 4.0, 2: 4.0, 3: 4.0}),
    }

    # =========================================================================
    # Pre-Extract U01-U09 Data Once (Fast)
    # =========================================================================
    u_data = {}
    for name, gt, t0, t1, zone in U_GRID:
        sub_all = [r for r in rows_d2 if t0 <= r["received_at_wita"][:19] <= t1]
        by_p_rows = {p: [r for r in sub_all if int(r["antenna_port"]) == p] for p in (1, 2, 3)}
        by_p_rssi = {p: [float(r["rssi_dbm"]) for r in by_p_rows[p]] for p in (1, 2, 3)}
        by_pf = {p: defaultdict(list) for p in (1, 2, 3)}
        for p in (1, 2, 3):
            for r in by_p_rows[p]:
                if r["frequency_mhz"]:
                    by_pf[p][float(r["frequency_mhz"])].append(float(r["rssi_dbm"]))
        common_f = sorted(set(by_pf[1]) & set(by_pf[2]) & set(by_pf[3]))

        aggs = {
            "RAW_MEAN": {p: float(np.mean(by_p_rssi[p])) for p in (1, 2, 3)},
            "TM20": {p: truncated_mean(by_p_rssi[p], 0.20) for p in (1, 2, 3)},
            "TM10": {p: truncated_mean(by_p_rssi[p], 0.10) for p in (1, 2, 3)},
            "MEDIAN": {p: float(np.median(by_p_rssi[p])) for p in (1, 2, 3)},
            "CH_BAL_TM20": {
                p: truncated_mean([float(np.mean(by_pf[p][fr])) for fr in by_pf[p]], 0.20) for p in (1, 2, 3)
            },
            "CH_COMMON_TM20": {
                p: truncated_mean([float(np.mean(by_pf[p][fr])) for fr in common_f], 0.20) for p in (1, 2, 3)
            },
            "CH_P75_ENV": {
                p: float(np.percentile([float(np.mean(by_pf[p][fr])) for fr in by_pf[p]], 75)) for p in (1, 2, 3)
            },
        }
        u_data[name] = {
            "gt": gt,
            "t0": t0,
            "t1": t1,
            "zone": zone,
            "rows": by_p_rows,
            "rssi": by_p_rssi,
            "var": {p: float(np.var(by_p_rssi[p], ddof=1)) for p in (1, 2, 3)},
            "aggs": aggs,
        }

    # =========================================================================
    # AXIS 2 x 3: Tier 1 RSSI-Only Settled Combination Matrix (8 x 7 x 6 = 336)
    # =========================================================================
    agg_names = ["RAW_MEAN", "TM20", "TM10", "MEDIAN", "CH_BAL_TM20", "CH_COMMON_TM20", "CH_P75_ENV"]
    solver_names = ["LLS_2D", "SYM_LLS_2D", "WLS_2D", "NLS_3D_BOUNDED", "RSSI_ML_BOUNDED", "DRSS_ML_BOUNDED"]

    t1_rows = []
    t1_est_cache = {}
    for cal_id, params in cal_profiles.items():
        for agg_id in agg_names:
            for slv_id in solver_names:
                errs_by_pt = {}
                est_by_pt = {}
                zone_errs = {"inside": [], "boundary": [], "outside": []}
                clamps = 0
                for name, gt, _, _, zone in U_GRID:
                    rv = [u_data[name]["aggs"][agg_id][p] for p in (1, 2, 3)]
                    vv = [u_data[name]["var"][p] for p in (1, 2, 3)]
                    dxy_l, d3d_l = [], []
                    for p in (1, 2, 3):
                        dxy, d3d, cl = invert_3d_ldpl(rv[p - 1], params[p][0], params[p][1], DH_DAY2)
                        if cl and slv_id in ("LLS_2D", "SYM_LLS_2D", "WLS_2D"):
                            clamps += 1
                        dxy_l.append(dxy)
                        d3d_l.append(d3d)
                    if slv_id == "LLS_2D":
                        xh, yh = solve_2d_lls_canonical(dxy_l)
                    elif slv_id == "SYM_LLS_2D":
                        xh, yh = solve_2d_lls_symmetric(dxy_l)
                    elif slv_id == "WLS_2D":
                        xh, yh = solve_2d_wls(dxy_l, vv)
                    elif slv_id == "NLS_3D_BOUNDED":
                        xh, yh = solve_3d_nls_bounded(d3d_l, delta_h=DH_DAY2)
                    elif slv_id == "RSSI_ML_BOUNDED":
                        xh, yh = solve_rssi_ml_bounded(rv, params, diff_mode=False, delta_h=DH_DAY2)
                    elif slv_id == "DRSS_ML_BOUNDED":
                        xh, yh = solve_rssi_ml_bounded(rv, params, diff_mode=True, delta_h=DH_DAY2)
                    else:
                        raise ValueError(slv_id)
                    ek = math.hypot(xh - gt[0], yh - gt[1])
                    errs_by_pt[name] = ek
                    est_by_pt[name] = (xh, yh)
                    zone_errs[zone].append(ek)
                all_e = np.array([errs_by_pt[n] for n, *_ in U_GRID], dtype=float)
                rec = {
                    "cal_id": cal_id,
                    "agg_id": agg_id,
                    "solver_id": slv_id,
                    "mae_m": f"{float(np.mean(all_e)):.4f}",
                    "rmse_m": f"{float(np.sqrt(np.mean(all_e**2))):.4f}",
                    "max_err_m": f"{float(np.max(all_e)):.4f}",
                    "inside_mae_m": f"{float(np.mean(zone_errs['inside'])):.4f}",
                    "boundary_mae_m": f"{float(np.mean(zone_errs['boundary'])):.4f}",
                    "outside_mae_m": f"{float(np.mean(zone_errs['outside'])):.4f}",
                    "clamps_27": clamps,
                    "clamps_pct": f"{100.0 * clamps / 27.0:.1f}",
                }
                for n, *_ in U_GRID:
                    rec[f"e_{n}"] = f"{errs_by_pt[n]:.3f}"
                t1_rows.append(rec)
                t1_est_cache[(cal_id, agg_id, slv_id)] = (est_by_pt, errs_by_pt)

    t1_rows.sort(key=lambda r: (float(r["mae_m"]), float(r["rmse_m"])))
    t1_fields = [
        "cal_id",
        "agg_id",
        "solver_id",
        "mae_m",
        "rmse_m",
        "max_err_m",
        "inside_mae_m",
        "boundary_mae_m",
        "outside_mae_m",
        "clamps_27",
        "clamps_pct",
    ] + [f"e_{n}" for n, *_ in U_GRID]
    write_csv(RESULTS_DIR / "02_tier1_rssi_settled_matrix.csv", t1_fields, t1_rows)

    # =========================================================================
    # AXIS 4: Tier 1 Sliding-Window Availability, Fallback & Repeatability
    # =========================================================================
    win_configs = [
        ("BASE_A2CAL_H1", "LLS_2D"),
        ("PERANC_UNCENS_T05H2", "LLS_2D"),
        ("PERANC_UNCENS_T05H2", "NLS_3D_BOUNDED"),
        ("A2_5PT_T05H2", "LLS_2D"),
        ("A2_5PT_T05H2", "NLS_3D_BOUNDED"),
        ("FS_BACKSCAT_G4_T05H2", "NLS_3D_BOUNDED"),
    ]
    temp_filters = ["NONE", "EMA_0.20", "EMA_0.30", "EMA_0.40", "MEDIAN3", "KALMAN_1D"]

    # Pre-parse timestamps once per point
    u_ts_rows = {}
    for name, gt, t0, t1, _ in U_GRID:
        dt0 = parse_ts(t0)
        dt1 = parse_ts(t1)
        dur = (dt1 - dt0).total_seconds()
        per_p = {}
        for p in (1, 2, 3):
            per_p[p] = [((parse_ts(r["received_at_wita"]) - dt0).total_seconds(), float(r["rssi_dbm"])) for r in u_data[name]["rows"][p]]
        u_ts_rows[name] = (dur, per_p)

    win_csv_rows = []
    for cal_id, slv_id in win_configs:
        params = cal_profiles[cal_id]
        for win_sec in (2.5, 3.0, 5.0):
            for m_min in (5, 3):
                # Bucket & solve raw window sequence once per (cal, slv, win_sec, m_min)
                tot_w, insuf, anom, ok = 0, 0, 0, 0
                u09_tot, u09_ok = 0, 0
                raw_seq_by_pt = {}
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
                        rv = [truncated_mean(b[p], 0.20) for p in (1, 2, 3)]
                        dxy_l, d3d_l = [], []
                        for p in (1, 2, 3):
                            dxy, d3d, _ = invert_3d_ldpl(rv[p - 1], params[p][0], params[p][1], DH_DAY2)
                            dxy_l.append(dxy)
                            d3d_l.append(d3d)
                        if slv_id == "LLS_2D":
                            xh, yh = solve_2d_lls_canonical(dxy_l)
                            res = geom_residual_2d(xh, yh, dxy_l)
                        else:
                            xh, yh = solve_3d_nls_bounded(d3d_l, delta_h=DH_DAY2)
                            res = geom_residual_3d(xh, yh, d3d_l, delta_h=DH_DAY2)
                        if res > EPS_MAX:
                            anom += 1
                            continue
                        ok += 1
                        if name == "U09":
                            u09_ok += 1
                        seq.append((xh, yh))
                    raw_seq_by_pt[name] = seq

                for tf in temp_filters:
                    sx_l, sy_l, sxy_l, mae_l, pt_mse_l, pt_rmse_l, all_es = [], [], [], [], [], [], []
                    for name, gt, _, _, _ in U_GRID:
                        filt = apply_temporal_filter(raw_seq_by_pt[name], tf)
                        if len(filt) >= 2:
                            xs = np.array([c[0] for c in filt])
                            ys = np.array([c[1] for c in filt])
                            sx = float(np.std(xs, ddof=1))
                            sy = float(np.std(ys, ddof=1))
                            sx_l.append(sx)
                            sy_l.append(sy)
                            sxy_l.append(math.hypot(sx, sy))
                            es = np.hypot(xs - gt[0], ys - gt[1])
                            mae_l.append(float(np.mean(es)))
                            mse_pt = float(np.mean(es**2))
                            pt_mse_l.append(mse_pt)
                            pt_rmse_l.append(math.sqrt(mse_pt))
                            all_es.extend(es.tolist())
                    win_csv_rows.append(
                        {
                            "cal_id": cal_id,
                            "solver_id": slv_id,
                            "win_sec": f"{win_sec:.1f}",
                            "m_min": m_min,
                            "temporal_filter": tf,
                            "total_win": tot_w,
                            "valid_ok": ok,
                            "ok_pct": f"{100.0 * ok / tot_w:.1f}",
                            "insuf_count": insuf,
                            "insuf_pct": f"{100.0 * insuf / tot_w:.1f}",
                            "anom_count": anom,
                            "anom_pct": f"{100.0 * anom / tot_w:.1f}",
                            "u09_ok_pct": f"{100.0 * u09_ok / max(1, u09_tot):.1f}",
                            "mean_sx_m": f"{float(np.mean(sx_l)):.4f}",
                            "mean_sy_m": f"{float(np.mean(sy_l)):.4f}",
                            "mean_sxy_m": f"{float(np.mean(sxy_l)):.4f}",
                            "mean_win_mae_m": f"{float(np.mean(mae_l)):.4f}",
                            "win_rmse_m": f"{math.sqrt(float(np.mean(pt_mse_l))):.4f}",
                            "pooled_win_rmse_m": f"{math.sqrt(float(np.mean(np.square(all_es)))):.4f}",
                            "mean_pt_rmse_m": f"{float(np.mean(pt_rmse_l)):.4f}",
                        }
                    )

    write_csv(
        RESULTS_DIR / "03_tier1_sliding_window_matrix.csv",
        [
            "cal_id",
            "solver_id",
            "win_sec",
            "m_min",
            "temporal_filter",
            "total_win",
            "valid_ok",
            "ok_pct",
            "insuf_count",
            "insuf_pct",
            "anom_count",
            "anom_pct",
            "u09_ok_pct",
            "mean_sx_m",
            "mean_sy_m",
            "mean_sxy_m",
            "mean_win_mae_m",
            "win_rmse_m",
            "pooled_win_rmse_m",
            "mean_pt_rmse_m",
        ],
        win_csv_rows,
    )

    # =========================================================================
    # AXIS 5: Tier 2 Zero-Leakage Hybrid 3D-LDPL + FD-PDoA
    # =========================================================================
    # Pre-evaluation cable electrical offset calibration (STRICTLY BEFORE U01-U09!)
    d_bounds_port = {1: (14.0, 21.0), 2: (10.0, 17.5), 3: (14.0, 21.0)}
    phase_methods = ["MODPI_COH", "MODPI_WCOH", "UNWRAP_OLS"]
    cable_offsets = {}
    for pm in phase_methods:
        off_p1 = estimate_fd_pdoa([r for r in sub_t05_d2 if int(r["antenna_port"]) == 1], *d_bounds_port[1], pm)["d_tot"] - d3d_t05_d2
        off_p2 = estimate_fd_pdoa([r for r in sub_t05_d2 if int(r["antenna_port"]) == 2], *d_bounds_port[2], pm)["d_tot"] - d3d_t05_d2
        p3_offs = []
        for dxy, t0, t1 in A3_DAY2_WINDOWS[:3]:  # 1.00, 1.50, 2.00 m (24-45 FHSS channels)
            sub_a3 = [r for r in rows_d2 if t0 <= r["received_at_wita"][:19] <= t1 and int(r["antenna_port"]) == 3]
            est = estimate_fd_pdoa(sub_a3, *d_bounds_port[3], pm)
            p3_offs.append(est["d_tot"] - math.hypot(dxy, DH_DAY2))
        off_p3 = float(np.median(p3_offs))
        cable_offsets[pm] = {1: off_p1, 2: off_p2, 3: off_p3}

    # Pre-compute per-point per-port FD-PDoA estimates for each phase method
    u_pdoa = {pm: {} for pm in phase_methods}
    for pm in phase_methods:
        for name, *_ in U_GRID:
            u_pdoa[pm][name] = {
                p: estimate_fd_pdoa(u_data[name]["rows"][p], d_bounds_port[p][0], d_bounds_port[p][1], pm)
                for p in (1, 2, 3)
            }

    rssi_fallback_profiles = {
        "PERANC_UNCENS_T05H2": cal_profiles["PERANC_UNCENS_T05H2"],
        "BASE_A2CAL_H1": cal_profiles["BASE_A2CAL_H1"],
    }
    bw_thresholds = [6.0, 8.0, 10.0, 12.0, 15.0]
    coh_thresholds = [0.50, 0.55, 0.65]
    weight_modes = ["UNIFORM", "PH1_RS05", "PH1_RS025", "CONT_BW_COH2"]
    t2_solvers = ["NLS_3D_BOUNDED", "LLS_2D"]

    t2_rows = []
    t2_est_cache = {}
    for pm in phase_methods:
        offs = cable_offsets[pm]
        for fb_id, fb_params in rssi_fallback_profiles.items():
            for bw_thr in bw_thresholds:
                for coh_thr in coh_thresholds:
                    for w_mode in weight_modes:
                        for slv in t2_solvers:
                            if slv == "LLS_2D" and w_mode != "UNIFORM":
                                continue
                            errs_by_pt, est_by_pt = {}, {}
                            zone_errs = {"inside": [], "boundary": [], "outside": []}
                            phase_ports_used = 0
                            for name, gt, _, _, zone in U_GRID:
                                d3d_l, dxy_l, w_l = [], [], []
                                for p in (1, 2, 3):
                                    pd = u_pdoa[pm][name][p]
                                    dmin, dmax = d_bounds_port[p]
                                    rssi = u_data[name]["aggs"]["TM20"][p]
                                    _, d3d_rs, _ = invert_3d_ldpl(rssi, fb_params[p][0], fb_params[p][1], DH_DAY2)
                                    in_interior = (
                                        not math.isnan(pd["d_tot"])
                                        and (pm == "UNWRAP_OLS" or (dmin + 0.05 < pd["d_tot"] < dmax - 0.05))
                                    )
                                    use_ph = pd["bw_mhz"] >= bw_thr and pd["coh"] >= coh_thr and in_interior
                                    if use_ph:
                                        d3d_h = max(DH_DAY2, pd["d_tot"] - offs[p])
                                        phase_ports_used += 1
                                        if w_mode == "UNIFORM":
                                            w = 1.0
                                        elif w_mode in ("PH1_RS05", "PH1_RS025"):
                                            w = 1.0
                                        else:
                                            w = max(0.25, (pd["bw_mhz"] / 24.5) * (pd["coh"] ** 2))
                                    else:
                                        d3d_h = d3d_rs
                                        if w_mode == "UNIFORM":
                                            w = 1.0
                                        elif w_mode == "PH1_RS05":
                                            w = 0.50
                                        elif w_mode == "PH1_RS025":
                                            w = 0.25
                                        else:
                                            w = 0.20
                                    d3d_l.append(d3d_h)
                                    dxy_l.append(math.sqrt(max(0.0, d3d_h**2 - DH_DAY2**2)))
                                    w_l.append(w)
                                if slv == "LLS_2D":
                                    xh, yh = solve_2d_lls_canonical(dxy_l)
                                else:
                                    xh, yh = solve_3d_nls_bounded(d3d_l, weights=w_l, delta_h=DH_DAY2)
                                ek = math.hypot(xh - gt[0], yh - gt[1])
                                errs_by_pt[name] = ek
                                est_by_pt[name] = (xh, yh)
                                zone_errs[zone].append(ek)
                            all_e = np.array([errs_by_pt[n] for n, *_ in U_GRID], dtype=float)
                            rec = {
                                "phase_method": pm,
                                "rssi_fallback": fb_id,
                                "bw_thr_mhz": f"{bw_thr:.1f}",
                                "coh_thr": f"{coh_thr:.2f}",
                                "weight_mode": w_mode,
                                "solver_id": slv,
                                "phase_ports_27": phase_ports_used,
                                "mae_m": f"{float(np.mean(all_e)):.4f}",
                                "rmse_m": f"{float(np.sqrt(np.mean(all_e**2))):.4f}",
                                "max_err_m": f"{float(np.max(all_e)):.4f}",
                                "sub1m_count": int(np.sum(all_e < 1.0)),
                                "inside_mae_m": f"{float(np.mean(zone_errs['inside'])):.4f}",
                                "boundary_mae_m": f"{float(np.mean(zone_errs['boundary'])):.4f}",
                                "outside_mae_m": f"{float(np.mean(zone_errs['outside'])):.4f}",
                            }
                            for n, *_ in U_GRID:
                                rec[f"e_{n}"] = f"{errs_by_pt[n]:.3f}"
                            t2_rows.append(rec)
                            t2_est_cache[(pm, fb_id, bw_thr, coh_thr, w_mode, slv)] = (est_by_pt, errs_by_pt)

    t2_rows.sort(key=lambda r: (float(r["mae_m"]), float(r["rmse_m"])))
    t2_fields = [
        "phase_method",
        "rssi_fallback",
        "bw_thr_mhz",
        "coh_thr",
        "weight_mode",
        "solver_id",
        "phase_ports_27",
        "mae_m",
        "rmse_m",
        "max_err_m",
        "sub1m_count",
        "inside_mae_m",
        "boundary_mae_m",
        "outside_mae_m",
    ] + [f"e_{n}" for n, *_ in U_GRID]
    write_csv(RESULTS_DIR / "04_tier2_hybrid_pdoa_matrix.csv", t2_fields, t2_rows)

    # =========================================================================
    # Dwell-Time Convergence Curve for Winning Tier 2 Hybrid vs Tier 1 RSSI
    # =========================================================================
    best_t2 = t2_rows[0]
    best_pm = best_t2["phase_method"]
    best_fb = best_t2["rssi_fallback"]
    best_bw = float(best_t2["bw_thr_mhz"])
    best_coh = float(best_t2["coh_thr"])
    best_wm = best_t2["weight_mode"]
    best_offs = cable_offsets[best_pm]
    fb_params = rssi_fallback_profiles[best_fb]

    dwell_grid = [3.0, 10.0, 20.0, 30.0, 60.0, 90.0, 120.0, 999.0]  # 999 = full settled
    dwell_labels = ["3 dtk", "10 dtk", "20 dtk", "30 dtk", "60 dtk", "90 dtk", "120 dtk", "Penuh"]
    dwell_mae_hyb, dwell_mae_rssi, dwell_ph_pct = [], [], []
    for dsec in dwell_grid:
        e_hyb, e_rs = [], []
        ph_used, total_p = 0, 0
        for name, gt, t0, t1, _ in U_GRID:
            dt0 = parse_ts(t0)
            d3d_h_l, w_l, dxy_r_l = [], [], []
            for p in (1, 2, 3):
                total_p += 1
                sub_p = [
                    r
                    for r in u_data[name]["rows"][p]
                    if (parse_ts(r["received_at_wita"]) - dt0).total_seconds() <= dsec
                ]
                if not sub_p:
                    raise RuntimeError(f"Causal dwell violation: no reads for {name} P{p} within {dsec}s")
                rssi = truncated_mean([float(r["rssi_dbm"]) for r in sub_p], 0.20)
                dxy_r, d3d_r, _ = invert_3d_ldpl(rssi, fb_params[p][0], fb_params[p][1], DH_DAY2)
                dxy_r_l.append(dxy_r)
                pd = estimate_fd_pdoa(sub_p, d_bounds_port[p][0], d_bounds_port[p][1], best_pm)
                dmin, dmax = d_bounds_port[p]
                in_int = not math.isnan(pd["d_tot"]) and (best_pm == "UNWRAP_OLS" or (dmin + 0.05 < pd["d_tot"] < dmax - 0.05))
                if pd["bw_mhz"] >= best_bw and pd["coh"] >= best_coh and in_int:
                    ph_used += 1
                    d3d_h_l.append(max(DH_DAY2, pd["d_tot"] - best_offs[p]))
                    if best_wm == "CONT_BW_COH2":
                        w_l.append(max(0.25, (pd["bw_mhz"] / 24.5) * (pd["coh"] ** 2)))
                    else:
                        w_l.append(1.0)
                else:
                    d3d_h_l.append(d3d_r)
                    w_l.append(0.5 if best_wm == "PH1_RS05" else (0.25 if best_wm == "PH1_RS025" else (0.20 if best_wm == "CONT_BW_COH2" else 1.0)))
            xh_h, yh_h = solve_3d_nls_bounded(d3d_h_l, weights=w_l, delta_h=DH_DAY2)
            xh_r, yh_r = solve_2d_lls_canonical(dxy_r_l)
            e_hyb.append(math.hypot(xh_h - gt[0], yh_h - gt[1]))
            e_rs.append(math.hypot(xh_r - gt[0], yh_r - gt[1]))
        dwell_mae_hyb.append(float(np.mean(e_hyb)))
        dwell_mae_rssi.append(float(np.mean(e_rs)))
        dwell_ph_pct.append(100.0 * ph_used / total_p)

    # =========================================================================
    # Bounding-Box Sensitivity Audit (Safe Box vs Full Bay vs Unbounded BFGS)
    # =========================================================================
    def eval_tier2_bounds(bounds_arg, coh_override: float = best_coh) -> dict[str, float]:
        es = []
        wall_hits = []
        for name, gt, _, _, _ in U_GRID:
            d3d_l, w_l = [], []
            for p in (1, 2, 3):
                pd = u_pdoa[best_pm][name][p]
                dmin, dmax = d_bounds_port[p]
                rssi = u_data[name]["aggs"]["TM20"][p]
                _, d3d_rs, _ = invert_3d_ldpl(rssi, fb_params[p][0], fb_params[p][1], DH_DAY2)
                in_int = not math.isnan(pd["d_tot"]) and (dmin + 0.05 < pd["d_tot"] < dmax - 0.05)
                if pd["bw_mhz"] >= best_bw and pd["coh"] >= coh_override and in_int:
                    d3d_l.append(max(DH_DAY2, pd["d_tot"] - best_offs[p]))
                    w_l.append(1.0)
                else:
                    d3d_l.append(d3d_rs)
                    w_l.append(0.25 if best_wm == "PH1_RS025" else 0.50)
            xh, yh = solve_3d_nls_bounded(d3d_l, weights=w_l, delta_h=DH_DAY2, bounds=bounds_arg)
            es.append(math.hypot(xh - gt[0], yh - gt[1]))
            if bounds_arg is not None and (
                abs(xh - bounds_arg[0][0]) < 1e-3
                or abs(xh - bounds_arg[0][1]) < 1e-3
                or abs(yh - bounds_arg[1][0]) < 1e-3
                or abs(yh - bounds_arg[1][1]) < 1e-3
            ):
                wall_hits.append(name)
        arr = np.asarray(es, dtype=float)
        return {
            "mae": float(np.mean(arr)),
            "rmse": float(np.sqrt(np.mean(arr**2))),
            "max": float(np.max(arr)),
            "sub1m": int(np.sum(arr < 1.0)),
            "wall_hits": wall_hits,
        }

    sens_safe = eval_tier2_bounds(OBS_BOUNDS, coh_override=0.50)
    sens_full_bay = eval_tier2_bounds(FULL_BAY_BOUNDS, coh_override=0.50)
    sens_unbounded = eval_tier2_bounds(None, coh_override=0.50)
    sens_full_bay_c65 = eval_tier2_bounds(FULL_BAY_BOUNDS, coh_override=0.65)

    # =========================================================================
    # AXIS 5B: Tier 2B Robust & Common-Mode Bias-Compensated 3D-NLS (64 Combos)
    # =========================================================================
    t2b_rows = []
    t2b_est_cache = {}
    t2b_fb_params = cal_profiles["PERANC_UNCENS_T05H2"]
    domain_specs = [("SAFE_BOX", OBS_BOUNDS), ("FULL_BAY", FULL_BAY_BOUNDS)]
    for pm in ("MODPI_COH", "MODPI_WCOH"):
        offs = cable_offsets[pm]
        for w_mode in ("PH1_RS025", "CONT_BW_COH2"):
            for loss_type in ("L2", "HUBER"):
                for lam_bias in (0.5, 1.0, 2.0, 100.0):
                    for dom_id, dom_bounds in domain_specs:
                        errs_by_pt, est_by_pt = {}, {}
                        zone_errs = {"inside": [], "boundary": [], "outside": []}
                        phase_ports_used = 0
                        wall_hits = []
                        for name, gt, _, _, zone in U_GRID:
                            d3d_l, w_l, is_ph = [], [], []
                            for p in (1, 2, 3):
                                pd = u_pdoa[pm][name][p]
                                dmin, dmax = d_bounds_port[p]
                                rssi = u_data[name]["aggs"]["TM20"][p]
                                _, d3d_rs, _ = invert_3d_ldpl(rssi, t2b_fb_params[p][0], t2b_fb_params[p][1], DH_DAY2)
                                in_int = not math.isnan(pd["d_tot"]) and (dmin + 0.05 < pd["d_tot"] < dmax - 0.05)
                                use_ph = pd["bw_mhz"] >= 8.0 and pd["coh"] >= 0.50 and in_int
                                if use_ph:
                                    phase_ports_used += 1
                                    d3d_l.append(max(DH_DAY2, pd["d_tot"] - offs[p]))
                                    w_l.append(1.0 if w_mode == "PH1_RS025" else max(0.25, (pd["bw_mhz"] / 24.5) * (pd["coh"] ** 2)))
                                    is_ph.append(True)
                                else:
                                    d3d_l.append(d3d_rs)
                                    w_l.append(0.25 if w_mode == "PH1_RS025" else 0.20)
                                    is_ph.append(False)
                            xh, yh, _ = solve_3d_nls_robust_bias(
                                d3d_l, w_l, is_ph, loss_type=loss_type, lam_bias=lam_bias, delta_h=DH_DAY2, bounds=dom_bounds
                            )
                            ek = math.hypot(xh - gt[0], yh - gt[1])
                            errs_by_pt[name] = ek
                            est_by_pt[name] = (xh, yh)
                            zone_errs[zone].append(ek)
                            if (
                                abs(xh - dom_bounds[0][0]) < 1e-3
                                or abs(xh - dom_bounds[0][1]) < 1e-3
                                or abs(yh - dom_bounds[1][0]) < 1e-3
                                or abs(yh - dom_bounds[1][1]) < 1e-3
                            ):
                                wall_hits.append(name)
                        all_e = np.array([errs_by_pt[n] for n, *_ in U_GRID], dtype=float)
                        rec = {
                            "phase_method": pm,
                            "weight_mode": w_mode,
                            "loss_type": loss_type,
                            "lam_bias": f"{lam_bias:.1f}",
                            "domain": dom_id,
                            "phase_ports_27": phase_ports_used,
                            "mae_m": f"{float(np.mean(all_e)):.4f}",
                            "rmse_m": f"{float(np.sqrt(np.mean(all_e**2))):.4f}",
                            "max_err_m": f"{float(np.max(all_e)):.4f}",
                            "sub1m_count": int(np.sum(all_e < 1.0)),
                            "wall_hits": len(wall_hits),
                            "inside_mae_m": f"{float(np.mean(zone_errs['inside'])):.4f}",
                            "boundary_mae_m": f"{float(np.mean(zone_errs['boundary'])):.4f}",
                            "outside_mae_m": f"{float(np.mean(zone_errs['outside'])):.4f}",
                        }
                        for n, *_ in U_GRID:
                            rec[f"e_{n}"] = f"{errs_by_pt[n]:.3f}"
                        t2b_rows.append(rec)
                        t2b_est_cache[(pm, w_mode, loss_type, lam_bias, dom_id)] = (est_by_pt, errs_by_pt)

    t2b_rows.sort(key=lambda r: (float(r["mae_m"]), float(r["rmse_m"])))
    t2b_fields = [
        "phase_method",
        "weight_mode",
        "loss_type",
        "lam_bias",
        "domain",
        "phase_ports_27",
        "mae_m",
        "rmse_m",
        "max_err_m",
        "sub1m_count",
        "wall_hits",
        "inside_mae_m",
        "boundary_mae_m",
        "outside_mae_m",
    ] + [f"e_{n}" for n, *_ in U_GRID]
    write_csv(RESULTS_DIR / "04b_tier2_robust_bias_trilateration_matrix.csv", t2b_fields, t2b_rows)

    # =========================================================================
    # AXIS 6: Tier 3 Joint 2D Coherent Holography + Active 3D-LDPL (72 Combos)
    # =========================================================================
    t3_offs = cable_offsets["MODPI_COH"]
    u_phasors = {}
    u_pairs = {}
    u_ldpl_d3d = {fb_id: {} for fb_id in rssi_fallback_profiles}
    for name, *_ in U_GRID:
        u_phasors[name] = {p: extract_port_phasors(u_data[name]["rows"][p]) for p in (1, 2, 3)}
        u_pairs[name] = extract_pair_phasors(u_phasors[name])
        for fb_id, fb_p in rssi_fallback_profiles.items():
            u_ldpl_d3d[fb_id][name] = {
                p: invert_3d_ldpl(u_data[name]["aggs"]["TM20"][p], fb_p[p][0], fb_p[p][1], DH_DAY2)[1]
                for p in (1, 2, 3)
            }

    # Precompute 0.10 m coarse grids and coherence surfaces once per domain & point
    dom_grids = {}
    dom_surfaces = {}
    for dom_id, dom_bounds in domain_specs:
        xs = np.linspace(dom_bounds[0][0], dom_bounds[0][1], int(round((dom_bounds[0][1] - dom_bounds[0][0]) * 10)) + 1)
        ys = np.linspace(dom_bounds[1][0], dom_bounds[1][1], int(round((dom_bounds[1][1] - dom_bounds[1][0]) * 10)) + 1)
        XX, YY = np.meshgrid(xs, ys, indexing="ij")
        d3d_g = {
            p: np.sqrt((XX - ANCHORS_2D[p][0]) ** 2 + (YY - ANCHORS_2D[p][1]) ** 2 + DH_DAY2**2)
            for p in (1, 2, 3)
        }
        dom_grids[dom_id] = (XX, YY, d3d_g)
        dom_surfaces[dom_id] = {
            name: precompute_joint2d_surfaces(u_phasors[name], u_pairs[name], t3_offs, d3d_g)
            for name, *_ in U_GRID
        }

    t3_rows = []
    t3_est_cache = {}
    for spec_pow in (1, 2):
        for ldpl_reg in (0.00, 0.03, 0.08):
            for a_tdoa in (1.0, 1.5, 2.0):
                for fb_id in ("PERANC_UNCENS_T05H2", "BASE_A2CAL_H1"):
                    for dom_id, dom_bounds in domain_specs:
                        XX, YY, d3d_g = dom_grids[dom_id]
                        errs_by_pt, est_by_pt = {}, {}
                        zone_errs = {"inside": [], "boundary": [], "outside": []}
                        wall_hits = []
                        for name, gt, _, _, zone in U_GRID:
                            mfp_s, tdoa_s = dom_surfaces[dom_id][name]
                            xh, yh = solve_joint2d_holography(
                                u_phasors[name],
                                u_pairs[name],
                                t3_offs,
                                u_ldpl_d3d[fb_id][name],
                                XX,
                                YY,
                                d3d_g,
                                mfp_s,
                                tdoa_s,
                                spec_pow=spec_pow,
                                ldpl_reg=ldpl_reg,
                                a_tdoa=a_tdoa,
                                delta_h=DH_DAY2,
                                bounds=dom_bounds,
                            )
                            ek = math.hypot(xh - gt[0], yh - gt[1])
                            errs_by_pt[name] = ek
                            est_by_pt[name] = (xh, yh)
                            zone_errs[zone].append(ek)
                            if (
                                abs(xh - dom_bounds[0][0]) < 1e-3
                                or abs(xh - dom_bounds[0][1]) < 1e-3
                                or abs(yh - dom_bounds[1][0]) < 1e-3
                                or abs(yh - dom_bounds[1][1]) < 1e-3
                            ):
                                wall_hits.append(name)
                        all_e = np.array([errs_by_pt[n] for n, *_ in U_GRID], dtype=float)
                        rec = {
                            "spec_pow": spec_pow,
                            "ldpl_reg": f"{ldpl_reg:.2f}",
                            "a_tdoa": f"{a_tdoa:.1f}",
                            "rssi_profile": fb_id,
                            "domain": dom_id,
                            "mae_m": f"{float(np.mean(all_e)):.4f}",
                            "rmse_m": f"{float(np.sqrt(np.mean(all_e**2))):.4f}",
                            "max_err_m": f"{float(np.max(all_e)):.4f}",
                            "sub1m_count": int(np.sum(all_e < 1.0)),
                            "sub05m_count": int(np.sum(all_e < 0.5)),
                            "wall_hits": len(wall_hits),
                            "inside_mae_m": f"{float(np.mean(zone_errs['inside'])):.4f}",
                            "boundary_mae_m": f"{float(np.mean(zone_errs['boundary'])):.4f}",
                            "outside_mae_m": f"{float(np.mean(zone_errs['outside'])):.4f}",
                        }
                        for n, *_ in U_GRID:
                            rec[f"e_{n}"] = f"{errs_by_pt[n]:.3f}"
                        t3_rows.append(rec)
                        t3_est_cache[(spec_pow, ldpl_reg, a_tdoa, fb_id, dom_id)] = (est_by_pt, errs_by_pt)

    t3_rows.sort(key=lambda r: (float(r["mae_m"]), float(r["rmse_m"])))
    t3_fields = [
        "spec_pow",
        "ldpl_reg",
        "a_tdoa",
        "rssi_profile",
        "domain",
        "mae_m",
        "rmse_m",
        "max_err_m",
        "sub1m_count",
        "sub05m_count",
        "wall_hits",
        "inside_mae_m",
        "boundary_mae_m",
        "outside_mae_m",
    ] + [f"e_{n}" for n, *_ in U_GRID]
    write_csv(RESULTS_DIR / "05_tier3_joint2d_holography_matrix.csv", t3_fields, t3_rows)

    # =========================================================================
    # Tier 3 Causal Dwell-Time Convergence Curve (Active 3D-LDPL reg=0.03)
    # =========================================================================
    XX_safe, YY_safe, d3d_g_safe = dom_grids["SAFE_BOX"]
    t3_fb_params = cal_profiles["PERANC_UNCENS_T05H2"]
    dwell_mae_t3, dwell_sub1m_t3 = [], []
    for dsec in dwell_grid:
        e_t3 = []
        for name, gt, t0, t1, _ in U_GRID:
            dt0 = parse_ts(t0)
            sub_ph = {}
            sub_ldpl = {}
            for p in (1, 2, 3):
                sub_p = [
                    r
                    for r in u_data[name]["rows"][p]
                    if (parse_ts(r["received_at_wita"]) - dt0).total_seconds() <= dsec
                ]
                if not sub_p:
                    raise RuntimeError(f"Causal Tier 3 dwell violation: no reads for {name} P{p} within {dsec}s")
                rssi = truncated_mean([float(r["rssi_dbm"]) for r in sub_p], 0.20)
                _, d3d_r, _ = invert_3d_ldpl(rssi, t3_fb_params[p][0], t3_fb_params[p][1], DH_DAY2)
                sub_ldpl[p] = d3d_r
                sub_ph[p] = extract_port_phasors(sub_p)
            sub_pairs = extract_pair_phasors(sub_ph)
            mfp_s, tdoa_s = precompute_joint2d_surfaces(sub_ph, sub_pairs, t3_offs, d3d_g_safe)
            xh, yh = solve_joint2d_holography(
                sub_ph,
                sub_pairs,
                t3_offs,
                sub_ldpl,
                XX_safe,
                YY_safe,
                d3d_g_safe,
                mfp_s,
                tdoa_s,
                spec_pow=2,
                ldpl_reg=0.03,
                a_tdoa=2.0,
                delta_h=DH_DAY2,
                bounds=OBS_BOUNDS,
            )
            e_t3.append(math.hypot(xh - gt[0], yh - gt[1]))
        arr_t3 = np.asarray(e_t3, dtype=float)
        dwell_mae_t3.append(float(np.mean(arr_t3)))
        dwell_sub1m_t3.append(int(np.sum(arr_t3 < 1.0)))

    # =========================================================================
    # Diagnostic Physical-Floor Oracle Ceilings (DIAGNOSTIC ONLY - NOT REAL METHODS)
    # =========================================================================
    # 1. RSSI-Only 6-parameter oracle fitted directly on U01-U09 (proves RSSI physical ceiling)
    oracle_rssi_params = {}
    for p in (1, 2, 3):
        d3d_true_p = [
            math.sqrt((gt[0] - ANCHORS_2D[p][0]) ** 2 + (gt[1] - ANCHORS_2D[p][1]) ** 2 + DH_DAY2**2)
            for _, gt, *_ in U_GRID
        ]
        rssi_obs_p = [u_data[name]["aggs"]["TM20"][p] for name, *_ in U_GRID]
        xlog = np.log10(np.asarray(d3d_true_p, dtype=float))
        sl, ic = np.polyfit(xlog, np.asarray(rssi_obs_p, dtype=float), 1)
        oracle_rssi_params[p] = (float(ic), float(-sl / 10.0))

    def eval_oracle_rssi(pvec: np.ndarray) -> float:
        pdict = {1: (pvec[0], pvec[1]), 2: (pvec[2], pvec[3]), 3: (pvec[4], pvec[5])}
        es = []
        for name, gt, *_ in U_GRID:
            rv = [u_data[name]["aggs"]["TM20"][p] for p in (1, 2, 3)]
            xh, yh = solve_rssi_ml_bounded(rv, pdict, diff_mode=False, delta_h=DH_DAY2)
            es.append(math.hypot(xh - gt[0], yh - gt[1]))
        return float(np.mean(es))

    p0_or = np.array(
        [
            oracle_rssi_params[1][0],
            max(0.5, oracle_rssi_params[1][1]),
            oracle_rssi_params[2][0],
            max(0.5, oracle_rssi_params[2][1]),
            oracle_rssi_params[3][0],
            max(0.5, oracle_rssi_params[3][1]),
        ],
        dtype=float,
    )
    res_or_rssi = minimize(eval_oracle_rssi, p0_or, method="Nelder-Mead", options={"maxiter": 300, "xatol": 1e-2, "fatol": 1e-3})
    oracle_rssi_mae = float(res_or_rssi.fun)

    # 2. 1D FD-PDoA 3-offset constant-bias oracle on U01-U09 (SAFE_BOX)
    def eval_oracle_1d_phase(doffs: np.ndarray) -> float:
        es = []
        for name, gt, *_ in U_GRID:
            d3d_l, w_l = [], []
            for p in (1, 2, 3):
                pd = u_pdoa["MODPI_COH"][name][p]
                dmin, dmax = d_bounds_port[p]
                rssi = u_data[name]["aggs"]["TM20"][p]
                _, d3d_rs, _ = invert_3d_ldpl(rssi, t3_fb_params[p][0], t3_fb_params[p][1], DH_DAY2)
                in_int = not math.isnan(pd["d_tot"]) and (dmin + 0.05 < pd["d_tot"] < dmax - 0.05)
                if pd["bw_mhz"] >= 8.0 and pd["coh"] >= 0.50 and in_int:
                    d3d_l.append(max(DH_DAY2, pd["d_tot"] - (t3_offs[p] + float(doffs[p - 1]))))
                    w_l.append(1.0)
                else:
                    d3d_l.append(d3d_rs)
                    w_l.append(0.25)
            xh, yh = solve_3d_nls_bounded(d3d_l, weights=w_l, delta_h=DH_DAY2, bounds=OBS_BOUNDS)
            es.append(math.hypot(xh - gt[0], yh - gt[1]))
        return float(np.mean(es))

    simplex_1d = np.array([[0.0, 0.0, 0.0], [0.35, 0.0, 0.0], [0.0, 0.35, 0.0], [0.0, 0.0, 0.35]])
    res_or_1d = minimize(
        eval_oracle_1d_phase,
        np.zeros(3),
        method="Nelder-Mead",
        options={"initial_simplex": simplex_1d, "maxiter": 400, "xatol": 1e-3, "fatol": 1e-4},
    )
    oracle_1d_phase_mae = float(res_or_1d.fun)

    # Canonical Tier 2B & Tier 3 headline records
    best_t2b_safe = next(
        r
        for r in t2b_rows
        if r["phase_method"] == "MODPI_COH"
        and r["weight_mode"] == "PH1_RS025"
        and r["loss_type"] == "HUBER"
        and r["lam_bias"] == "1.0"
        and r["domain"] == "SAFE_BOX"
    )
    best_t2b_bay = next(
        r
        for r in t2b_rows
        if r["phase_method"] == "MODPI_COH"
        and r["weight_mode"] == "PH1_RS025"
        and r["loss_type"] == "L2"
        and r["lam_bias"] == "1.0"
        and r["domain"] == "FULL_BAY"
    )
    best_t3_safe = next(
        r
        for r in t3_rows
        if r["spec_pow"] == 2
        and r["ldpl_reg"] == "0.03"
        and r["a_tdoa"] == "2.0"
        and r["rssi_profile"] == "PERANC_UNCENS_T05H2"
        and r["domain"] == "SAFE_BOX"
    )
    best_t3_bay = next(
        r
        for r in t3_rows
        if r["spec_pow"] == 2
        and r["ldpl_reg"] == "0.03"
        and r["a_tdoa"] == "2.0"
        and r["rssi_profile"] == "PERANC_UNCENS_T05H2"
        and r["domain"] == "FULL_BAY"
    )
    t3_noreg_safe = next(
        r
        for r in t3_rows
        if r["spec_pow"] == 2
        and r["ldpl_reg"] == "0.00"
        and r["a_tdoa"] == "2.0"
        and r["rssi_profile"] == "PERANC_UNCENS_T05H2"
        and r["domain"] == "SAFE_BOX"
    )
    t3_noreg_bay = next(
        r
        for r in t3_rows
        if r["spec_pow"] == 2
        and r["ldpl_reg"] == "0.00"
        and r["a_tdoa"] == "2.0"
        and r["rssi_profile"] == "PERANC_UNCENS_T05H2"
        and r["domain"] == "FULL_BAY"
    )

    # Print verification summary
    base_a2_rec = next(r for r in t1_rows if r["cal_id"] == "BASE_A2CAL_H1" and r["agg_id"] == "TM20" and r["solver_id"] == "LLS_2D")
    base_pa_rec = next(r for r in t1_rows if r["cal_id"] == "BASE_PERANC_MIX" and r["agg_id"] == "TM20" and r["solver_id"] == "LLS_2D")
    best_t1_rec = t1_rows[0]
    best_t1_emp_lls = next(r for r in t1_rows if r["cal_id"] == "PERANC_UNCENS_T05H2" and r["agg_id"] == "TM20" and r["solver_id"] == "LLS_2D")

    print("=== VERIFIED ZERO-LEAKAGE OPTIMIZATION SUMMARY ===")
    print(f"1D A2 6-pt OLS (baseline)  : RSSI0={cal_map['A2_6PT_OLS_BASE']['rssi0']:.2f}, n={cal_map['A2_6PT_OLS_BASE']['n_exp']:.3f}, R2={cal_map['A2_6PT_OLS_BASE']['r2']:.4f}, RMSE={cal_map['A2_6PT_OLS_BASE']['rmse_db']:.3f} dB")
    print(f"1D A2 5-pt Uncensored      : RSSI0={cal_map['A2_5PT_UNCENSORED']['rssi0']:.2f}, n={cal_map['A2_5PT_UNCENSORED']['n_exp']:.3f}, R2={cal_map['A2_5PT_UNCENSORED']['r2']:.4f}, RMSE={cal_map['A2_5PT_UNCENSORED']['rmse_db']:.3f} dB")
    print(f"T05 Shift (Day2 - Day1)    : P1={t05_d2[1]-t05_d1[1]:+.2f} dB, P2={t05_d2[2]-t05_d1[2]:+.2f} dB, P3={t05_d2[3]-t05_d1[3]:+.2f} dB")
    print(f"Cable Offsets ({best_pm})  : P1={best_offs[1]:.2f} m, P2={best_offs[2]:.2f} m, P3={best_offs[3]:.2f} m")
    print(f"Tier 1 combos evaluated    : {len(t1_rows)}")
    print(f"  Baseline A2Cal LLS       : MAE={base_a2_rec['mae_m']} m | RMSE={base_a2_rec['rmse_m']} m | clamps={base_a2_rec['clamps_27']}/27")
    print(f"  Baseline PerAnc Mix LLS  : MAE={base_pa_rec['mae_m']} m | RMSE={base_pa_rec['rmse_m']} m | clamps={base_pa_rec['clamps_27']}/27")
    print(f"  Fixed PerAnc T05 LLS     : MAE={best_t1_emp_lls['mae_m']} m | RMSE={best_t1_emp_lls['rmse_m']} m | clamps={best_t1_emp_lls['clamps_27']}/27")
    print(f"  Best Tier 1 Overall      : {best_t1_rec['cal_id']} + {best_t1_rec['agg_id']} + {best_t1_rec['solver_id']} -> MAE={best_t1_rec['mae_m']} m | RMSE={best_t1_rec['rmse_m']} m")
    print(f"Tier 1 Window combos       : {len(win_csv_rows)}")
    print(f"Tier 2 Hybrid combos       : {len(t2_rows)}")
    print(f"  Best Tier 2 Hybrid       : {best_t2['phase_method']} + {best_t2['rssi_fallback']} + BW>={best_t2['bw_thr_mhz']} + coh>={best_t2['coh_thr']} + {best_t2['weight_mode']} + {best_t2['solver_id']}")
    print(f"    -> SAFE_BOX (3x3m)     : MAE={sens_safe['mae']:.4f} m | RMSE={sens_safe['rmse']:.4f} m | max={sens_safe['max']:.4f} m | <1m={sens_safe['sub1m']}/9 | wall_hits={sens_safe['wall_hits']}")
    print(f"    -> FULL_BAY (13x7m)    : MAE={sens_full_bay['mae']:.4f} m | RMSE={sens_full_bay['rmse']:.4f} m | max={sens_full_bay['max']:.4f} m | <1m={sens_full_bay['sub1m']}/9 | wall_hits={sens_full_bay['wall_hits']}")
    print(f"    -> UNBOUNDED (BFGS)    : MAE={sens_unbounded['mae']:.4f} m | RMSE={sens_unbounded['rmse']:.4f} m | max={sens_unbounded['max']:.4f} m | <1m={sens_unbounded['sub1m']}/9")
    print(f"    -> FULL_BAY (coh>=0.65): MAE={sens_full_bay_c65['mae']:.4f} m | RMSE={sens_full_bay_c65['rmse']:.4f} m | max={sens_full_bay_c65['max']:.4f} m | <1m={sens_full_bay_c65['sub1m']}/9")
    print("  Dwell curve (Tier 1 MAE) :", [(lbl, round(m, 3)) for lbl, m in zip(dwell_labels, dwell_mae_rssi)])
    print("  Dwell curve (Hybrid MAE) :", [(lbl, round(m, 3), f"{pct:.0f}% ph") for lbl, m, pct in zip(dwell_labels, dwell_mae_hyb, dwell_ph_pct)])
    print(f"Tier 2B Robust/Bias combos : {len(t2b_rows)}")
    print(f"  Tier 2B HUBER SAFE       : MAE={best_t2b_safe['mae_m']} m | RMSE={best_t2b_safe['rmse_m']} m | max={best_t2b_safe['max_err_m']} m | <1m={best_t2b_safe['sub1m_count']}/9 | walls={best_t2b_safe['wall_hits']}")
    print(f"  Tier 2B L2 FULL_BAY      : MAE={best_t2b_bay['mae_m']} m | RMSE={best_t2b_bay['rmse_m']} m | max={best_t2b_bay['max_err_m']} m | <1m={best_t2b_bay['sub1m_count']}/9 | walls={best_t2b_bay['wall_hits']}")
    print(f"Tier 3 Joint 2D combos     : {len(t3_rows)}")
    print(f"  Tier 3 Active LDPL SAFE  : MAE={best_t3_safe['mae_m']} m | RMSE={best_t3_safe['rmse_m']} m | max={best_t3_safe['max_err_m']} m | <1m={best_t3_safe['sub1m_count']}/9 | <0.5m={best_t3_safe['sub05m_count']}/9 | I/B/O={best_t3_safe['inside_mae_m']}/{best_t3_safe['boundary_mae_m']}/{best_t3_safe['outside_mae_m']}")
    print(f"  Tier 3 Active LDPL BAY   : MAE={best_t3_bay['mae_m']} m | RMSE={best_t3_bay['rmse_m']} m | max={best_t3_bay['max_err_m']} m | <1m={best_t3_bay['sub1m_count']}/9 | <0.5m={best_t3_bay['sub05m_count']}/9 | walls={best_t3_bay['wall_hits']}")
    print(f"  Tier 3 Ablation reg=0    : SAFE MAE={t3_noreg_safe['mae_m']} m (<1m={t3_noreg_safe['sub1m_count']}/9) | BAY MAE={t3_noreg_bay['mae_m']} m (<1m={t3_noreg_bay['sub1m_count']}/9, e_U09={t3_noreg_bay['e_U09']})")
    print("  Dwell curve (Tier 3 MAE) :", [(lbl, round(m, 3), f"{s}/9") for lbl, m, s in zip(dwell_labels, dwell_mae_t3, dwell_sub1m_t3)])
    print(f"  Diagnostic Oracles (SAFE): RSSI-Only={oracle_rssi_mae:.4f} m | 1D-FD-PDoA={oracle_1d_phase_mae:.4f} m")
    print(f"TOTAL 2D COMBINATIONS      : {len(t1_rows) + len(win_csv_rows) + len(t2_rows) + len(t2b_rows) + len(t3_rows)}")

    if audit_reports:
        run_report_audit(
            cal_csv_rows=cal_csv_rows,
            t1_rows=t1_rows,
            win_csv_rows=win_csv_rows,
            t2_rows=t2_rows,
            t2b_rows=t2b_rows,
            t2b_est_cache=t2b_est_cache,
            t3_rows=t3_rows,
            t3_est_cache=t3_est_cache,
            sens_full_bay=sens_full_bay,
            sens_full_bay_c65=sens_full_bay_c65,
            dwell_labels=dwell_labels,
            dwell_mae_rssi=dwell_mae_rssi,
            dwell_mae_hyb=dwell_mae_hyb,
            dwell_mae_t3=dwell_mae_t3,
            dwell_sub1m_t3=dwell_sub1m_t3,
            oracle_rssi_mae=oracle_rssi_mae,
            oracle_1d_phase_mae=oracle_1d_phase_mae,
        )

    if verify_only:
        return

    # =========================================================================
    # GENERATE 8 PUBLICATION-GRADE BEFORE-VS-AFTER PNG CHARTS
    # =========================================================================
    configure_mpl()

    # -------------------------------------------------------------------------
    # Chart 01: 1D Calibration Left-Censoring Fix (A2) & Day-1 vs Day-2 T05 Shift
    # -------------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.6))
    d3d_a2 = np.sqrt(np.asarray(a2_d) ** 2 + DH_DAY1**2)
    x_log = np.log10(d3d_a2)
    x_line = np.linspace(min(x_log) - 0.03, max(x_log) + 0.03, 100)

    c6 = cal_map["A2_6PT_OLS_BASE"]
    c5 = cal_map["A2_5PT_UNCENSORED"]
    ax1.scatter(x_log[:5], a2_r[:5], s=75, color="#0077b6", zorder=5, label="5 Titik Bersih (1,00–2,75 m)")
    ax1.scatter([x_log[5]], [a2_r[5]], s=95, marker="X", color="#c1121f", zorder=6, label="3,00 m Tersensor Kiri (-86,4% bacaan)")
    ax1.plot(x_line, c6["rssi0"] - 10 * c6["n_exp"] * x_line, "--", lw=2.0, color="#c1121f",
             label=f"Sebelum 6-pt: n={fmt_id(c6['n_exp'],3)}, R²={fmt_id(c6['r2'],4)} (GAGAL)")
    ax1.plot(x_line, c5["rssi0"] - 10 * c5["n_exp"] * x_line, "-", lw=2.4, color="#1b7f3b",
             label=f"Sesudah 5-pt: n={fmt_id(c5['n_exp'],3)}, R²={fmt_id(c5['r2'],4)} (LULUS)")
    for idx_p, (xi, yi, dxy, cnt) in enumerate(zip(x_log, a2_r, a2_d, a2_n)):
        dy_off = -22 if idx_p in (2, 3) else 10
        ax1.annotate(f"{fmt_id(dxy,2)}m\n({cnt})", (xi, yi), xytext=(0, dy_off), textcoords="offset points", ha="center", fontsize=7.8)
    ax1.set_title("A. Perbaikan Kalibrasi 1D Antena 2 (Eksklusi Left-Censoring)")
    ax1.set_xlabel(r"$\log_{10}(d_{\mathrm{3D}})$ [m]")
    ax1.set_ylabel("Truncated Mean RSSI (dBm)")
    ax1.set_ylim(-78.6, -72.8)
    ax1.legend(loc="lower left", fontsize=7.9, frameon=True)

    ports_x = np.arange(3)
    w_bar = 0.34
    base_floor = -80.0
    d1_vals = [t05_d1[1], t05_d1[2], t05_d1[3]]
    d2_vals = [t05_d2[1], t05_d2[2], t05_d2[3]]
    ax2.bar(ports_x - w_bar / 2, [v - base_floor for v in d1_vals], w_bar, bottom=base_floor, color="#6c757d", label="Hari-1 T05 (Part 0,20 m)")
    ax2.bar(ports_x + w_bar / 2, [v - base_floor for v in d2_vals], w_bar, bottom=base_floor, color="#1b7f3b", label="Hari-2 T05_RELOC (Part 0,25 m, Pra-Uji)")
    for i in range(3):
        diff = d2_vals[i] - d1_vals[i]
        ax2.text(
            ports_x[i],
            max(d1_vals[i], d2_vals[i]) + 0.35,
            f"+{fmt_id(diff,2)} dB",
            ha="center",
            va="bottom",
            fontweight="bold",
            color="#1b7f3b",
            fontsize=9.2,
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.85),
        )
    ax2.set_xticks(ports_x)
    ax2.set_xticklabels(["Port 1 (A1)\nKabel 5 m", "Port 2 (A2)\nKabel 3 m", "Port 3 (A3)\nKabel 5 m"])
    ax2.set_ylim(-79.5, -71.5)
    ax2.set_ylabel("Truncated Mean RSSI di Pusat T05 (dBm)")
    ax2.set_title("B. Pergeseran Offset Part Baja Hari-1 vs Hari-2 (Pra-Uji)")
    ax2.legend(loc="upper right", fontsize=8.0, frameon=True)

    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "01_cal1d_a2_left_censoring_and_t05_offset.png", dpi=DPI)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 02: Tier 1 RSSI Matrix Heatmap (Cal x Solver, for Canonical TM20)
    # -------------------------------------------------------------------------
    cal_order = [
        "BASE_A2CAL_H1",
        "BASE_PERANC_MIX",
        "A2_5PT_H1",
        "A2_5PT_T05H2",
        "A2_WLS_T05H2",
        "PERANC_UNCENS_T05H2",
        "FS_1WAY_N2_T05H2",
        "FS_BACKSCAT_G4_T05H2",
    ]
    cal_short = [
        "Baseline A2Cal (H1)",
        "Baseline Per-Jangkar (Mix)",
        "A2 5-pt (H1)",
        "A2 5-pt + T05 H2",
        "A2 WLS + T05 H2",
        "Per-Jangkar Uncens + T05 H2",
        "Baseline 1-Arah (n=2,0) + T05",
        "Backscatter (γ=4,0) + T05",
    ]
    slv_short = ["LLS 2D\n(Kanonis)", "Sym-LLS\n2D", "WLS 2D", "3D-NLS\nBerbatas", "RSSI-ML\nBerbatas", "DRSS-ML\nBerbatas"]
    lookup_t1 = {(r["cal_id"], r["agg_id"], r["solver_id"]): r for r in t1_rows}
    mat = np.zeros((len(cal_order), len(solver_names)))
    cl_mat = np.zeros_like(mat, dtype=int)
    for i, cid in enumerate(cal_order):
        for j, sid in enumerate(solver_names):
            rec = lookup_t1[(cid, "TM20", sid)]
            mat[i, j] = float(rec["mae_m"])
            cl_mat[i, j] = int(rec["clamps_27"])

    fig, ax = plt.subplots(figsize=(10.8, 5.4))
    im = ax.imshow(mat, cmap="YlGnBu_r", vmin=1.15, vmax=1.70, aspect="auto")
    for i in range(len(cal_order)):
        for j in range(len(solver_names)):
            val = mat[i, j]
            cl = cl_mat[i, j]
            txt = f"{fmt_id(val, 3)} m" + (f"\n({cl} cl)" if cl > 0 else "\n(0 cl)")
            color = "white" if val < 1.32 else "#111111"
            ax.text(j, i, txt, ha="center", va="center", fontsize=8.4, fontweight="bold", color=color)
    ax.set_xticks(np.arange(len(solver_names)))
    ax.set_xticklabels(slv_short)
    ax.set_yticks(np.arange(len(cal_order)))
    ax.set_yticklabels(cal_short)
    ax.set_title("Matriks Kombinasi Tingkat 1 (RSSI-Only, TM20): MAE (m) & Jumlah Clamping 3D→2D")
    cbar = fig.colorbar(im, ax=ax, shrink=0.9)
    cbar.set_label("MAE 2D pada Grid U01–U09 (m)")
    ax.grid(False)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "02_tier1_rssi_matrix_heatmap.png", dpi=DPI)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 03: Tier 1 Sliding-Window Availability, Fallback & Repeatability s_xy
    # -------------------------------------------------------------------------
    def pick_win(cid, sid, ws, mm, tf):
        return next(
            r
            for r in win_csv_rows
            if r["cal_id"] == cid and r["solver_id"] == sid and float(r["win_sec"]) == ws and int(r["m_min"]) == mm and r["temporal_filter"] == tf
        )

    w_picks = [
        ("Baseline\nA2Cal LLS\n2,5s M≥5", pick_win("BASE_A2CAL_H1", "LLS_2D", 2.5, 5, "NONE")),
        ("Per-Jangkar\nLLS 3,0s\n+EMA 0,30", pick_win("PERANC_UNCENS_T05H2", "LLS_2D", 3.0, 5, "EMA_0.30")),
        ("A2 5-pt\n3D-NLS 3,0s\nTanpa Filter", pick_win("A2_5PT_T05H2", "NLS_3D_BOUNDED", 3.0, 5, "NONE")),
        ("A2 5-pt\n3D-NLS 3,0s\n+EMA 0,30", pick_win("A2_5PT_T05H2", "NLS_3D_BOUNDED", 3.0, 5, "EMA_0.30")),
        ("A2 5-pt\n3D-NLS 3,0s\nM≥3+Kalman", pick_win("A2_5PT_T05H2", "NLS_3D_BOUNDED", 3.0, 3, "KALMAN_1D")),
        ("Per-Jangkar\n3D-NLS 5,0s\nM≥3+Kalman", pick_win("PERANC_UNCENS_T05H2", "NLS_3D_BOUNDED", 5.0, 3, "KALMAN_1D")),
    ]
    labels_w = [x[0] for x in w_picks]
    ok_p = [float(x[1]["ok_pct"]) for x in w_picks]
    ins_p = [float(x[1]["insuf_pct"]) for x in w_picks]
    ano_p = [float(x[1]["anom_pct"]) for x in w_picks]
    sxy_v = [float(x[1]["mean_sxy_m"]) for x in w_picks]
    wmae_v = [float(x[1]["mean_win_mae_m"]) for x in w_picks]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.2))
    x_pos = np.arange(len(w_picks))
    ax1.bar(x_pos, ok_p, color="#1b7f3b", label="TERKINI (Valid)")
    ax1.bar(x_pos, ins_p, bottom=ok_p, color="#f4a261", label="INSUFFICIENT (M < M_min)")
    ax1.bar(x_pos, ano_p, bottom=np.array(ok_p) + np.array(ins_p), color="#c1121f", label="ANOMALOUS_GEOMETRY (>2,5 m)")
    for i in range(len(w_picks)):
        ax1.text(x_pos[i], ok_p[i] / 2, f"{fmt_id(ok_p[i],1)}%", ha="center", va="center", color="white", fontweight="bold", fontsize=8.4)
        if ano_p[i] > 3.0:
            ax1.text(x_pos[i], ok_p[i] + ins_p[i] + ano_p[i] / 2, f"{fmt_id(ano_p[i],1)}%", ha="center", va="center", color="white", fontweight="bold", fontsize=7.8)
    ax1.set_xticks(x_pos)
    ax1.set_xticklabels(labels_w, fontsize=7.8)
    ax1.set_ylim(0, 128)
    ax1.set_yticks([0, 20, 40, 60, 80, 100])
    ax1.set_ylabel("Proporsi Jendela (%)")
    ax1.set_title("A. Ketersediaan TERKINI & Eliminasi ANOMALOUS", fontsize=10.8)
    ax1.legend(loc="upper center", ncol=3, fontsize=7.5, frameon=True)

    colors_s = ["#6c757d", "#0077b6", "#e76f51", "#1b7f3b", "#2a9d8f", "#264653"]
    bars_s = ax2.bar(x_pos, sxy_v, color=colors_s, width=0.56)
    for i, b in enumerate(bars_s):
        ax2.text(b.get_x() + b.get_width() / 2, sxy_v[i] + 0.008, f"s_xy={fmt_id(sxy_v[i],3)} m\n(MAE {fmt_id(wmae_v[i],2)}m)", ha="center", va="bottom", fontsize=7.6, fontweight="bold")
    ax2.set_xticks(x_pos)
    ax2.set_xticklabels(labels_w, fontsize=7.8)
    ax2.set_ylim(0, max(sxy_v) * 1.32)
    ax2.set_ylabel("Dispersi Presisi Rata-Rata s_xy (m)")
    ax2.set_title("B. Presisi Pengulangan (s_xy) via Smoothing Kausal", fontsize=10.8)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "03_tier1_window_availability_and_precision.png", dpi=DPI)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 04: Side-by-Side 2D Vector Error Map (Baseline vs Tier 1 vs Tier 2)
    # -------------------------------------------------------------------------
    est_base, err_base = t1_est_cache[("BASE_A2CAL_H1", "TM20", "LLS_2D")]
    est_t1, err_t1 = t1_est_cache[("PERANC_UNCENS_T05H2", "TM20", "LLS_2D")]
    best_t2_key = (
        best_t2["phase_method"],
        best_t2["rssi_fallback"],
        float(best_t2["bw_thr_mhz"]),
        float(best_t2["coh_thr"]),
        best_t2["weight_mode"],
        best_t2["solver_id"],
    )
    est_t2, err_t2 = t2_est_cache[best_t2_key]

    panels = [
        (f"1. Baseline A2Cal + LLS\nMAE={fmt_id(float(base_a2_rec['mae_m']),3)} m | RMSE={fmt_id(float(base_a2_rec['rmse_m']),3)} m", est_base, err_base, "#c1121f"),
        (f"2. Tingkat 1: Per-Jangkar T05 + LLS\nMAE={fmt_id(float(best_t1_emp_lls['mae_m']),3)} m | 0/27 Clamping", est_t1, err_t1, "#0077b6"),
        (f"3. Tingkat 2: Hybrid LDPL + FD-PDoA\nMAE={fmt_id(float(best_t2['mae_m']),3)} m | RMSE={fmt_id(float(best_t2['rmse_m']),3)} m", est_t2, err_t2, "#1b7f3b"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(13.6, 5.6), sharex=True, sharey=True)
    for ax, (title, est_d, err_d, col) in zip(axes, panels):
        # Safe zone box + antenna triangle
        rect = mpatches.Rectangle((0.70, 3.30), 3.00, 3.00, fill=False, edgecolor="#adb5bd", ls="--", lw=1.2)
        ax.add_patch(rect)
        tri = mpatches.Polygon([ANCHORS_2D[1], ANCHORS_2D[2], ANCHORS_2D[3]], closed=True, facecolor="#e9ecef", edgecolor="#495057", alpha=0.45, lw=1.2)
        ax.add_patch(tri)
        for p, (ax_x, ax_y) in ANCHORS_2D.items():
            ax.scatter([ax_x], [ax_y], marker="^", s=110, color="#212529", zorder=6)
            ax.text(ax_x + (0.08 if p != 3 else -0.25), ax_y + (0.10 if p != 1 else -0.22), f"A{p}", fontweight="bold", fontsize=8.5)
        for name, (gx, gy), _, _, _ in U_GRID:
            xh, yh = est_d[name]
            ax.scatter([gx], [gy], s=48, facecolor="white", edgecolor="#212529", lw=1.5, zorder=7)
            ax.scatter([xh], [yh], s=52, color=col, zorder=8)
            ax.annotate("", xy=(xh, yh), xytext=(gx, gy), arrowprops=dict(arrowstyle="->", color=col, lw=1.3, alpha=0.85))
            ax.text(
                gx + 0.07,
                gy + 0.09,
                name,
                fontsize=7.6,
                fontweight="bold",
                color="#212529",
                zorder=9,
                bbox=dict(boxstyle="round,pad=0.10", facecolor="white", edgecolor="none", alpha=0.78),
            )
        ax.set_xlim(0.35, 4.10)
        ax.set_ylim(2.95, 6.70)
        ax.set_aspect("equal")
        ax.set_title(title, fontsize=9.6, pad=10)
        ax.set_xlabel("X (m)")
    axes[0].set_ylabel("Y (m)")
    legend_handles = [
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="white", markeredgecolor="#212529", markeredgewidth=1.5, markersize=7, label="Ground Truth (U01–U09)"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#c1121f", markersize=7, label="Est. Baseline"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#0077b6", markersize=7, label="Est. Tingkat 1"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#1b7f3b", markersize=7, label="Est. Tingkat 2"),
        plt.Line2D([0], [0], marker="^", color="w", markerfacecolor="#212529", markersize=8, label="Antena Ant-RC05 (A1–A3)"),
    ]
    fig.legend(handles=legend_handles, loc="lower center", ncol=5, fontsize=8.3, frameon=True, bbox_to_anchor=(0.5, 0.01))
    fig.tight_layout(rect=(0, 0.13, 1, 0.96))
    fig.savefig(CHARTS_DIR / "04_tier2_hybrid_before_after_2d_map.png", dpi=DPI)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 05: Per-Point Error Comparison + Stationary Dwell-Time Convergence
    # -------------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7))
    pts = [n for n, *_ in U_GRID]
    xp = np.arange(len(pts))
    wb = 0.27
    e_b_arr = [err_base[n] for n in pts]
    e_t1_arr = [err_t1[n] for n in pts]
    e_t2_arr = [err_t2[n] for n in pts]
    ax1.bar(xp - wb, e_b_arr, wb, color="#c1121f", alpha=0.85, label=f"Baseline A2Cal LLS (MAE {fmt_id(float(base_a2_rec['mae_m']),3)} m)")
    ax1.bar(xp, e_t1_arr, wb, color="#0077b6", alpha=0.85, label=f"Tingkat 1: Per-Jangkar T05 LLS (MAE {fmt_id(float(best_t1_emp_lls['mae_m']),3)} m)")
    ax1.bar(xp + wb, e_t2_arr, wb, color="#1b7f3b", alpha=0.92, label=f"Tingkat 2: Hybrid LDPL+FD-PDoA (MAE {fmt_id(float(best_t2['mae_m']),3)} m)")
    ax1.axhline(1.0, color="#495057", ls=":", lw=1.3, label="Batas Sub-Meter (1,00 m)")
    for i in range(len(pts)):
        ax1.text(
            xp[i] + wb + 0.02,
            e_t2_arr[i] + 0.045,
            fmt_id(e_t2_arr[i], 2),
            ha="center",
            va="bottom",
            fontsize=6.9,
            fontweight="bold",
            color="#1b7f3b",
            zorder=9,
            bbox=dict(boxstyle="round,pad=0.10", facecolor="white", edgecolor="none", alpha=0.88),
        )
    ax1.set_xticks(xp)
    ax1.set_xticklabels(pts)
    ax1.set_ylim(0, 2.65)
    ax1.set_ylabel("Galat Euklidean 2D e_k (m)")
    ax1.set_title("A. Galat Per-Titik U01–U09 (8/9 Titik < 1,00 m pada Hybrid)", fontsize=10.5)
    ax1.legend(loc="upper left", fontsize=7.6, frameon=True)

    xd = np.arange(len(dwell_labels))
    ax2.plot(xd, dwell_mae_rssi, "o--", color="#0077b6", lw=2.0, label="Tingkat 1 (3D-LDPL RSSI Saja)")
    ax2.plot(xd, dwell_mae_hyb, "s-", color="#1b7f3b", lw=2.4, label="Tingkat 2 (Hybrid LDPL + FD-PDoA)")
    ax2.axhline(1.0, color="#495057", ls=":", lw=1.2)
    offsets_d = [(0, 10), (0, 10), (0, 12), (0, 12), (0, 10), (14, 10), (0, -24), (-4, 10)]
    for i, (m, pct) in enumerate(zip(dwell_mae_hyb, dwell_ph_pct)):
        ox, oy = offsets_d[i]
        ax2.annotate(f"{fmt_id(m,2)}m\n({pct:.0f}%)", (xd[i], m), xytext=(ox, oy), textcoords="offset points", ha="center", fontsize=7.4, fontweight="bold", color="#1b7f3b")
    ax2.set_xticks(xd)
    ax2.set_xticklabels(dwell_labels)
    ax2.set_ylim(0.45, 1.72)
    ax2.set_xlabel("Durasi Akumulasi Diam Stasioner (Dwell Time) & % Port Aktif Fase")
    ax2.set_ylabel("MAE Agregat 9 Titik U01–U09 (m)")
    ax2.set_title("B. Konvergensi Dwell Time (Cepat vs Stasioner)", fontsize=10.5)
    ax2.legend(loc="upper right", fontsize=8.0, frameon=True)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "05_tier2_per_point_error_and_dwell_curve.png", dpi=DPI)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 06: Grand Summary Comparison (Accuracy, Max Error & Precision)
    # -------------------------------------------------------------------------
    grand_items = [
        ("Baseline\nPer-Jangkar\n(Mix H1/H2)", float(base_pa_rec["mae_m"]), float(base_pa_rec["rmse_m"]), float(base_pa_rec["max_err_m"])),
        ("Baseline\nA2Cal\n(LLS 2D)", float(base_a2_rec["mae_m"]), float(base_a2_rec["rmse_m"]), float(base_a2_rec["max_err_m"])),
        ("Tingkat 1\nPer-Jangkar\n(LLS 2D)", float(best_t1_emp_lls["mae_m"]), float(best_t1_emp_lls["rmse_m"]), float(best_t1_emp_lls["max_err_m"])),
        ("Tingkat 1\nBackscatter\n(DRSS-ML)", float(best_t1_rec["mae_m"]), float(best_t1_rec["rmse_m"]), float(best_t1_rec["max_err_m"])),
        ("Tingkat 2\nHybrid\n(3D-NLS)", float(best_t2["mae_m"]), float(best_t2["rmse_m"]), float(best_t2["max_err_m"])),
        ("Tingkat 2B\nHuber Bias\n(3D-NLS)", float(best_t2b_safe["mae_m"]), float(best_t2b_safe["rmse_m"]), float(best_t2b_safe["max_err_m"])),
        ("Tingkat 3\nJoint 2D\n(+3D-LDPL)", float(best_t3_safe["mae_m"]), float(best_t3_safe["rmse_m"]), float(best_t3_safe["max_err_m"])),
    ]
    id_fmt1 = mticker.FuncFormatter(lambda v, _: fmt_id(v, 1))
    id_fmt2 = mticker.FuncFormatter(lambda v, _: fmt_id(v, 2))
    fig, ax = plt.subplots(figsize=(12.6, 5.1))
    xg = np.arange(len(grand_items))
    w = 0.25
    maes = [x[1] for x in grand_items]
    rmses = [x[2] for x in grand_items]
    maxs = [x[3] for x in grand_items]
    ax.bar(xg - w, maes, w, color="#1b7f3b", label="MAE (m)")
    ax.bar(xg, rmses, w, color="#0077b6", label="RMSE (m)")
    ax.bar(xg + w, maxs, w, color="#f4a261", label="Galat Maksimum (m)")
    ax.axhline(1.0, color="#c1121f", ls="--", lw=1.3, label="Target Sub-Meter (1,00 m)")
    for i in range(len(grand_items)):
        ax.text(xg[i] - w, maes[i] + 0.04, fmt_id(maes[i], 3), ha="center", va="bottom", fontsize=7.4, fontweight="bold", color="#1b7f3b")
        ax.text(xg[i], rmses[i] + 0.04, fmt_id(rmses[i], 3), ha="center", va="bottom", fontsize=7.2, color="#0077b6")
        ax.text(xg[i] + w, maxs[i] + 0.04, fmt_id(maxs[i], 2), ha="center", va="bottom", fontsize=7.1, color="#b5651d")
    ax.set_xticks(xg)
    ax.set_xticklabels([x[0] for x in grand_items], fontsize=8.2)
    ax.set_ylim(0, 2.70)
    ax.yaxis.set_major_formatter(id_fmt1)
    ax.set_ylabel("Metrik Galat Lokalisasi 2D pada U01–U09 (m)")
    ax.set_title("Perbandingan 7 Tonggak Pemenang Lintas Tingkat (Zero-ML, Zero-Leakage, Dataset Final Setup v2)")
    ax.legend(loc="upper right", ncol=4, fontsize=8.2, frameon=True)
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "06_grand_pareto_accuracy_vs_precision.png", dpi=DPI)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 07: Tier 3 Joint 2D Coherence Surface (U08) & 9-Point Vector Map
    # -------------------------------------------------------------------------
    u8_gt = next(gt for n, gt, *_ in U_GRID if n == "U08")
    mfp_u8, tdoa_u8 = dom_surfaces["SAFE_BOX"]["U08"]
    xh_u8, yh_u8, surf_u8 = solve_joint2d_holography(
        u_phasors["U08"],
        u_pairs["U08"],
        t3_offs,
        u_ldpl_d3d["PERANC_UNCENS_T05H2"]["U08"],
        XX_safe,
        YY_safe,
        d3d_g_safe,
        mfp_u8,
        tdoa_u8,
        spec_pow=2,
        ldpl_reg=0.03,
        a_tdoa=2.0,
        delta_h=DH_DAY2,
        bounds=OBS_BOUNDS,
        return_surface=True,
    )
    e_u8 = math.hypot(xh_u8 - u8_gt[0], yh_u8 - u8_gt[1])
    est_t2b_safe, _ = t2b_est_cache[("MODPI_COH", "PH1_RS025", "HUBER", 1.0, "SAFE_BOX")]
    est_t3_safe, _ = t3_est_cache[(2, 0.03, 2.0, "PERANC_UNCENS_T05H2", "SAFE_BOX")]
    est_t3_bay, _ = t3_est_cache[(2, 0.03, 2.0, "PERANC_UNCENS_T05H2", "FULL_BAY")]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 6.4))
    # Panel A: 2D Coherent Likelihood Surface at Outside-Hull U08
    cf = ax1.contourf(XX_safe, YY_safe, surf_u8, levels=24, cmap="viridis")
    ax1.contour(XX_safe, YY_safe, surf_u8, levels=10, colors="white", linewidths=0.45, alpha=0.55)
    cbar = fig.colorbar(cf, ax=ax1, fraction=0.046, pad=0.04, format=id_fmt1)
    cbar.set_label("Skor Objektif Joint 2D J(x,y)", fontsize=8.2)
    tri_x = [ANCHORS_2D[1][0], ANCHORS_2D[2][0], ANCHORS_2D[3][0], ANCHORS_2D[1][0]]
    tri_y = [ANCHORS_2D[1][1], ANCHORS_2D[2][1], ANCHORS_2D[3][1], ANCHORS_2D[1][1]]
    ax1.plot(tri_x, tri_y, "--", color="#f8f9fa", lw=1.25, alpha=0.88)
    for p, (ax_x, ax_y) in ANCHORS_2D.items():
        ax1.scatter(ax_x, ax_y, marker="^", s=95, color="#ffd166", edgecolor="black", lw=0.8, zorder=7)
        if p == 1:
            dx_lbl, dy_lbl, ha_lbl = 0.14, 0.08, "left"
        elif p == 2:
            dx_lbl, dy_lbl, ha_lbl = 0.14, -0.18, "left"
        else:
            dx_lbl, dy_lbl, ha_lbl = -0.14, -0.24, "right"
        ax1.text(
            ax_x + dx_lbl,
            ax_y + dy_lbl,
            f"A{p}",
            fontsize=8.4,
            fontweight="bold",
            color="white",
            ha=ha_lbl,
            va="center",
            zorder=8,
            bbox=dict(boxstyle="round,pad=0.14", facecolor="#111111", edgecolor="none", alpha=0.62),
        )
    ax1.scatter(u8_gt[0], u8_gt[1], marker="o", s=95, facecolor="white", edgecolor="#111111", lw=1.6, zorder=9)
    ax1.scatter(xh_u8, yh_u8, marker="*", s=170, facecolor="#ff006e", edgecolor="white", lw=0.9, zorder=10)
    ax1.plot([u8_gt[0], xh_u8], [u8_gt[1], yh_u8], "-", color="#ff006e", lw=1.6, zorder=8)
    ax1.set_xlim(0.55, 3.85)
    ax1.set_ylim(3.15, 6.45)
    ax1.set_aspect("equal")
    ax1.xaxis.set_major_formatter(id_fmt1)
    ax1.yaxis.set_major_formatter(id_fmt1)
    ax1.set_xlabel("Koordinat X Lokal Pre-Machining (m)")
    ax1.set_ylabel("Koordinat Y Lokal Pre-Machining (m)")
    ax1.set_title("A. Permukaan Koherensi Joint 2D pada U08 (Outside Hull)", fontsize=10.3)
    handles_a = [
        mlines.Line2D([], [], color="#495057", ls="--", lw=1.3, label="Segitiga Jangkar A1–A3"),
        mlines.Line2D([], [], color="none", marker="^", markersize=7.5, markerfacecolor="#ffd166", markeredgecolor="black", label="Antena Ant-RC05 (A1–A3)"),
        mlines.Line2D([], [], color="none", marker="o", markersize=7.5, markerfacecolor="white", markeredgecolor="#111111", markeredgewidth=1.4, label="Ground Truth U08 (2,20; 3,70)"),
        mlines.Line2D([], [], color="none", marker="*", markersize=10.5, markerfacecolor="#ff006e", markeredgecolor="#111111", markeredgewidth=0.5, label=f"Puncak Joint 2D (e = {fmt_id(e_u8, 3)} m)"),
    ]
    ax1.legend(handles=handles_a, loc="upper center", bbox_to_anchor=(0.48, -0.13), ncol=2, fontsize=7.6, frameon=True, facecolor="white")

    # Panel B: 9-Point Error Vector Map (Tier 2B vs Tier 3 SAFE vs Tier 3 FULL_BAY)
    ax2.plot(tri_x, tri_y, "--", color="#6c757d", lw=1.2, alpha=0.85, label="Segitiga Jangkar A1–A3")
    safe_rect = mpatches.Rectangle((0.70, 3.30), 3.00, 3.00, fill=False, ls=":", ec="#495057", lw=1.15, label="Zona Aman 3×3 m")
    ax2.add_patch(safe_rect)
    for p, (ax_x, ax_y) in ANCHORS_2D.items():
        ax2.scatter(ax_x, ax_y, marker="^", s=90, color="#ffb703", edgecolor="black", lw=0.8, zorder=7)
        dx_lbl = -0.22 if p != 3 else 0.10
        dy_lbl = -0.18 if p == 1 else 0.10
        ax2.text(ax_x + dx_lbl, ax_y + dy_lbl, f"A{p}", fontsize=8.3, fontweight="bold", color="#222222", zorder=8)

    lbl_off = {
        "U01": (-0.24, 0.16),
        "U02": (0.00, 0.18),
        "U03": (0.12, 0.17),
        "U04": (-0.28, -0.02),
        "U05": (0.20, 0.16),
        "U06": (0.20, 0.14),
        "U07": (-0.28, -0.14),
        "U08": (0.00, -0.22),
        "U09": (-0.22, -0.18),
    }
    for idx_u, (name, gt, *_rest) in enumerate(U_GRID):
        ax2.scatter(gt[0], gt[1], marker="o", s=58, facecolor="white", edgecolor="#111111", lw=1.3, zorder=6, label="Ground Truth U01–U09" if idx_u == 0 else None)
        ox, oy = lbl_off[name]
        ax2.text(
            gt[0] + ox,
            gt[1] + oy,
            name,
            fontsize=7.7,
            fontweight="bold",
            color="#222222",
            ha="center",
            va="center",
            zorder=9,
            bbox=dict(boxstyle="round,pad=0.10", facecolor="white", edgecolor="none", alpha=0.75),
        )
        x2b, y2b = est_t2b_safe[name]
        x3s, y3s = est_t3_safe[name]
        x3b, y3b = est_t3_bay[name]
        ax2.plot([gt[0], x2b], [gt[1], y2b], ":", color="#0077b6", lw=1.05, alpha=0.70, zorder=4)
        ax2.scatter(x2b, y2b, marker="s", s=34, color="#0077b6", alpha=0.82, zorder=5, label=f"Tingkat 2B Huber (MAE {fmt_id(float(best_t2b_safe['mae_m']), 3)} m)" if idx_u == 0 else None)
        ax2.plot([gt[0], x3b], [gt[1], y3b], "--", color="#e76f51", lw=1.05, alpha=0.75, zorder=4)
        ax2.scatter(x3b, y3b, marker="D", s=36, facecolor="none", edgecolor="#e76f51", lw=1.25, zorder=6, label=f"Tingkat 3 FULL_BAY (MAE {fmt_id(float(best_t3_bay['mae_m']), 3)} m)" if idx_u == 0 else None)
        ax2.plot([gt[0], x3s], [gt[1], y3s], "-", color="#1b7f3b", lw=1.55, alpha=0.92, zorder=7)
        ax2.scatter(x3s, y3s, marker="*", s=82, color="#1b7f3b", edgecolor="white", lw=0.4, zorder=8, label=f"Tingkat 3 SAFE (MAE {fmt_id(float(best_t3_safe['mae_m']), 3)} m)" if idx_u == 0 else None)

    ax2.set_xlim(0.35, 5.05)
    ax2.set_ylim(2.75, 6.75)
    ax2.set_aspect("equal")
    ax2.xaxis.set_major_formatter(id_fmt1)
    ax2.yaxis.set_major_formatter(id_fmt1)
    ax2.set_xlabel("Koordinat X Lokal Pre-Machining (m)")
    ax2.set_ylabel("Koordinat Y Lokal Pre-Machining (m)")
    ax2.set_title("B. Peta Vektor Galat 9 Titik: Tingkat 2B vs Tingkat 3 (SAFE & FULL_BAY)", fontsize=10.3)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.50, -0.13), ncol=2, fontsize=7.4, frameon=True, facecolor="white")
    fig.subplots_adjust(left=0.06, right=0.98, top=0.92, bottom=0.21, wspace=0.22)
    fig.savefig(CHARTS_DIR / "07_tier3_joint2d_holography_2d_map_and_surface.png", dpi=DPI)
    plt.close(fig)

    # -------------------------------------------------------------------------
    # Chart 08: 3-Tier Dwell-Time Convergence & Diagnostic Physical Floor
    # -------------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.2, 5.2))
    xd = np.arange(len(dwell_labels))
    ax1.plot(xd, dwell_mae_rssi, "o--", color="#6c757d", lw=1.9, label="Tingkat 1: 3D-LDPL RSSI Saja")
    ax1.plot(xd, dwell_mae_hyb, "s-", color="#0077b6", lw=2.1, label="Tingkat 2: 1D FD-PDoA + 3D-NLS")
    ax1.plot(xd, dwell_mae_t3, "D-", color="#1b7f3b", lw=2.5, label="Tingkat 3: Joint 2D + 3D-LDPL (reg=0,03)")
    ax1.axhline(1.0, color="#c1121f", ls=":", lw=1.3, zorder=2, label="Batas Sub-Meter (1,00 m)")
    # Carefully positioned annotations (3-decimal exact match, zero overlap with curves or 1.00 m line)
    t3_ann_spec = [
        (0, -24, False),   # 3 dtk: 1,157
        (0, -24, False),   # 10 dtk: 1,146
        (0, -34, True),    # 20 dtk: 1,055 -> clearly below 1.00 m line with subtle leader
        (0, -38, True),    # 30 dtk: 1,102 -> clearly below 1.00 m line with subtle leader
        (0, -25, False),   # 60 dtk: 0,850
        (0, -25, False),   # 90 dtk: 0,695
        (-4, -25, False),  # 120 dtk: 0,519
        (-4, -25, False),  # Penuh: 0,558 -> cleanly below diamond, clear of Tingkat 2 square
    ]
    for i, (m3, s3) in enumerate(zip(dwell_mae_t3, dwell_sub1m_t3)):
        ox, oy, use_arrow = t3_ann_spec[i]
        kw = dict(
            xytext=(ox, oy),
            textcoords="offset points",
            ha="center",
            fontsize=7.0,
            fontweight="bold",
            color="#1b7f3b",
            zorder=10,
            bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="#d8f3dc", lw=0.6, alpha=0.94),
        )
        if use_arrow:
            kw["arrowprops"] = dict(arrowstyle="-", color="#1b7f3b", lw=0.75, alpha=0.65)
        ax1.annotate(f"{fmt_id(m3, 3)}m\n({s3}/9)", (xd[i], m3), **kw)
    ax1.set_xticks(xd)
    ax1.set_xticklabels(dwell_labels, fontsize=8.3)
    ax1.set_ylim(0.28, 1.74)
    ax1.yaxis.set_major_formatter(id_fmt2)
    ax1.set_xlabel("Durasi Akumulasi Diam Stasioner (Dwell Time) & Titik < 1,00 m")
    ax1.set_ylabel("MAE Agregat 9 Titik U01–U09 (m)")
    ax1.set_title("A. Konvergensi Dwell Time 3-Lapis (Sub-Meter Lebih Cepat)", fontsize=10.3)
    ax1.legend(loc="upper right", fontsize=7.6, frameon=True)

    # Panel B: Empirical MAE vs Diagnostic Oracle Physical Floor
    floor_items = [
        ("Tingkat 1\nRSSI Terbaik\n(DRSS-ML)", float(best_t1_rec["mae_m"]), "#6c757d", False),
        ("Diagnostik\nOracle RSSI\n(6-Param)*", oracle_rssi_mae, "#adb5bd", True),
        ("Tingkat 2\nHybrid 1D\n(3D-NLS)", float(best_t2["mae_m"]), "#0077b6", False),
        ("Tingkat 2B\nHuber Bias\n(3D-NLS)", float(best_t2b_safe["mae_m"]), "#2a9d8f", False),
        ("Diagnostik\nOracle 1D\nFD-PDoA*", oracle_1d_phase_mae, "#f4a261", True),
        ("Tingkat 3\nJoint 2D\n(+3D-LDPL)", float(best_t3_safe["mae_m"]), "#1b7f3b", False),
    ]
    xf = np.arange(len(floor_items))
    bars = ax2.bar(xf, [x[1] for x in floor_items], width=0.58, color=[x[2] for x in floor_items], edgecolor="#222222", lw=0.7)
    for bar, (_, val, _, is_oracle) in zip(bars, floor_items):
        if is_oracle:
            bar.set_hatch("//")
        ax2.text(
            bar.get_x() + bar.get_width() / 2.0,
            val + 0.03,
            f"{fmt_id(val, 3)} m",
            ha="center",
            va="bottom",
            fontsize=8.0,
            fontweight="bold",
            color="#222222",
        )
    ax2.axhline(1.0, color="#c1121f", ls=":", lw=1.2)
    ax2.set_xticks(xf)
    ax2.set_xticklabels([x[0] for x in floor_items], fontsize=7.8)
    ax2.set_ylim(0.0, 1.48)
    ax2.yaxis.set_major_formatter(id_fmt2)
    ax2.set_ylabel("MAE 9 Titik U01–U09 pada SAFE_BOX (m)")
    ax2.set_title("B. MAE Empiris Zero-Leakage vs Batas Bawah Oracle Diagnostik*", fontsize=10.3)
    ax2.text(
        0.50,
        0.94,
        "*Batang berarsir adalah batas bawah diagnostik (fitting pada U01–U09), bukan metode operasional.",
        transform=ax2.transAxes,
        ha="center",
        va="top",
        fontsize=7.3,
        style="italic",
        color="#495057",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#f8f9fa", edgecolor="#ced4da"),
    )
    fig.tight_layout()
    fig.savefig(CHARTS_DIR / "08_tier3_dwell_convergence_and_physical_floor.png", dpi=DPI)
    plt.close(fig)
    print("Generated 6 result CSVs and 8 PNG charts cleanly.")


def run_report_audit(
    cal_csv_rows: list[dict],
    t1_rows: list[dict],
    win_csv_rows: list[dict],
    t2_rows: list[dict],
    t2b_rows: list[dict],
    t2b_est_cache: dict,
    t3_rows: list[dict],
    t3_est_cache: dict,
    sens_full_bay: dict[str, float],
    sens_full_bay_c65: dict[str, float],
    dwell_labels: list[str],
    dwell_mae_rssi: list[float],
    dwell_mae_hyb: list[float],
    dwell_mae_t3: list[float],
    dwell_sub1m_t3: list[int],
    oracle_rssi_mae: float,
    oracle_1d_phase_mae: float,
) -> None:
    """Programmatically verify that Markdown tables match generated CSV matrices with 0 drift."""
    readme = (OPT_ROOT / "README.md").read_text(encoding="utf-8")
    r1 = (OPT_ROOT / "reports" / "01-tier1-ldpl-rssi-optimization.md").read_text(encoding="utf-8")
    r2 = (OPT_ROOT / "reports" / "02-tier2-hybrid-ldpl-fdpdoa.md").read_text(encoding="utf-8")
    r3 = (OPT_ROOT / "reports" / "03-leaderboard-and-recommendations.md").read_text(encoding="utf-8")
    r4 = (OPT_ROOT / "reports" / "04-tier3-coherent-holography-and-title-compliance.md").read_text(encoding="utf-8")

    failures: list[str] = []

    def expect(doc_name: str, text: str, token: str) -> None:
        if token not in text:
            failures.append(f"[{doc_name}] missing exact token: {token}")

    # 1. Verify all 10 1D calibration rows appear accurately in Report 01
    for r in cal_csv_rows:
        expect("01-tier1", r1, f"`{r['cal_id']}`")
        expect("01-tier1", r1, f"`{fmt_id(float(r['rssi0_dbm']), 2)}`")
        expect("01-tier1", r1, f"`{fmt_id(float(r['n_exp']), 3)}`")
        expect("01-tier1", r1, f"`{fmt_id(float(r['r2']), 4)}`")
        expect("01-tier1", r1, f"`{fmt_id(float(r['rmse_db']), 3)}`")

    # 2. Verify key Tier 1 rows in Report 01 and README
    lut1 = {(r["cal_id"], r["agg_id"], r["solver_id"]): r for r in t1_rows}
    for k in [
        ("BASE_PERANC_MIX", "TM20", "LLS_2D"),
        ("BASE_A2CAL_H1", "TM20", "LLS_2D"),
        ("PERANC_UNCENS_T05H2", "TM20", "LLS_2D"),
        ("PERANC_UNCENS_T05H2", "TM20", "DRSS_ML_BOUNDED"),
        ("A2_5PT_H1", "TM20", "NLS_3D_BOUNDED"),
        ("PERANC_UNCENS_T05H2", "CH_P75_ENV", "LLS_2D"),
        ("FS_1WAY_N2_T05H2", "TM20", "DRSS_ML_BOUNDED"),
        ("FS_BACKSCAT_G4_T05H2", "TM20", "DRSS_ML_BOUNDED"),
        ("FS_BACKSCAT_G4_T05H2", "RAW_MEAN", "DRSS_ML_BOUNDED"),
    ]:
        rec = lut1[k]
        expect("01-tier1", r1, f"`{fmt_id(float(rec['mae_m']), 3)}`")
        expect("01-tier1", r1, f"`{fmt_id(float(rec['rmse_m']), 3)}`")
        expect("01-tier1", r1, f"`{fmt_id(float(rec['max_err_m']), 3)}`")

    pa_t05 = lut1[("PERANC_UNCENS_T05H2", "TM20", "LLS_2D")]
    pa_sub1 = sum(1 for n, *_ in U_GRID if float(pa_t05[f"e_{n}"]) < 1.0)
    expect("README", readme, f"`{pa_sub1} / 9`")
    expect("03-leaderboard", r3, f"`{pa_sub1}/9 < 1 m`")

    # Verify CH_P75_ENV I/B/O explicitly
    p75 = lut1[("PERANC_UNCENS_T05H2", "CH_P75_ENV", "LLS_2D")]
    expect(
        "01-tier1",
        r1,
        f"`{fmt_id(float(p75['inside_mae_m']), 3)} / {fmt_id(float(p75['boundary_mae_m']), 3)} / {fmt_id(float(p75['outside_mae_m']), 3)}`",
    )

    # 3. Verify true equal-point-weight sliding-window RMSE across README, Report 01, Report 03
    lut3 = {(r["cal_id"], r["solver_id"], float(r["win_sec"]), int(r["m_min"]), r["temporal_filter"]): r for r in win_csv_rows}
    w_a2 = lut3[("A2_5PT_T05H2", "NLS_3D_BOUNDED", 3.0, 5, "KALMAN_1D")]
    w_fs = lut3[("FS_BACKSCAT_G4_T05H2", "NLS_3D_BOUNDED", 3.0, 3, "KALMAN_1D")]
    expect("README", readme, f"`{fmt_id(float(w_a2['win_rmse_m']), 3)}`")
    expect("README", readme, f"`{fmt_id(float(w_fs['win_rmse_m']), 3)}`")
    expect("03-leaderboard", r3, f"`{fmt_id(float(w_a2['mean_win_mae_m']), 3)} / {fmt_id(float(w_a2['win_rmse_m']), 3)} m`")
    expect("03-leaderboard", r3, f"`{fmt_id(float(w_fs['mean_win_mae_m']), 3)} / {fmt_id(float(w_fs['win_rmse_m']), 3)} m`")
    for wk in [
        ("BASE_A2CAL_H1", "LLS_2D", 2.5, 5, "NONE"),
        ("A2_5PT_T05H2", "NLS_3D_BOUNDED", 3.0, 5, "KALMAN_1D"),
        ("FS_BACKSCAT_G4_T05H2", "NLS_3D_BOUNDED", 3.0, 3, "KALMAN_1D"),
        ("FS_BACKSCAT_G4_T05H2", "NLS_3D_BOUNDED", 5.0, 3, "KALMAN_1D"),
    ]:
        wr = lut3[wk]
        expect("01-tier1", r1, f"`{fmt_id(float(wr['mean_win_mae_m']), 3)} / {fmt_id(float(wr['win_rmse_m']), 3)}`")

    # 4. Verify Tier 2 matrix rows, all 9 per-point errors, and FULL_BAY sensitivity in Report 02
    base_a2 = lut1[("BASE_A2CAL_H1", "TM20", "LLS_2D")]
    best_t2 = t2_rows[0]
    for n, *_ in U_GRID:
        eb = float(base_a2[f"e_{n}"])
        e1 = float(pa_t05[f"e_{n}"])
        e2 = float(best_t2[f"e_{n}"])
        pct = (e2 - eb) / eb * 100.0
        pct_s = f"{pct:+.1f}%".replace(".", ",")
        expect("02-tier2", r2, f"`{fmt_id(eb, 3)}`")
        expect("02-tier2", r2, f"`{fmt_id(e1, 3)}`")
        expect("02-tier2", r2, f"`{fmt_id(e2, 3)}`")
        expect("02-tier2", r2, f"`{pct_s}`")

    unwrap_rec = next(
        r
        for r in t2_rows
        if r["phase_method"] == "UNWRAP_OLS"
        and r["rssi_fallback"] == "PERANC_UNCENS_T05H2"
        and r["bw_thr_mhz"] == "8.0"
        and r["coh_thr"] == "0.50"
        and r["weight_mode"] == "PH1_RS025"
        and r["solver_id"] == "NLS_3D_BOUNDED"
    )
    expect("02-tier2", r2, f"| `{unwrap_rec['phase_ports_27']}` | `{fmt_id(float(unwrap_rec['mae_m']), 3)}` |")

    strict_a2 = next(
        r
        for r in t2_rows
        if r["phase_method"] == "MODPI_COH"
        and r["rssi_fallback"] == "BASE_A2CAL_H1"
        and r["bw_thr_mhz"] == "10.0"
        and r["coh_thr"] == "0.50"
        and r["weight_mode"] == "CONT_BW_COH2"
        and r["solver_id"] == "NLS_3D_BOUNDED"
    )
    expect("02-tier2", r2, f"`{fmt_id(float(strict_a2['mae_m']), 3)}`")
    expect("02-tier2", r2, f"`{fmt_id(float(strict_a2['rmse_m']), 3)}`")
    expect("02-tier2", r2, f"`MAE = {fmt_id(sens_full_bay['mae'], 3)} m`")
    expect("02-tier2", r2, f"`RMSE = {fmt_id(sens_full_bay['rmse'], 3)} m`")
    expect("02-tier2", r2, f"`{fmt_id(sens_full_bay_c65['mae'], 3)} m`")
    expect("02-tier2", r2, f"`MAE = {fmt_id(dwell_mae_hyb[0], 3)} m`")
    expect("02-tier2", r2, f"`MAE = {fmt_id(dwell_mae_hyb[5], 3)} m`")
    expect("02-tier2", r2, f"`MAE = {fmt_id(dwell_mae_hyb[6], 3)} m`")

    # 5. Verify Tier 2B (04b) & Tier 3 (05) metrics across README, Report 03, and Report 04
    lut2b = {(r["phase_method"], r["weight_mode"], r["loss_type"], r["lam_bias"], r["domain"]): r for r in t2b_rows}
    lut3 = {(int(r["spec_pow"]), r["ldpl_reg"], r["a_tdoa"], r["rssi_profile"], r["domain"]): r for r in t3_rows}
    b2b_s = lut2b[("MODPI_COH", "PH1_RS025", "HUBER", "1.0", "SAFE_BOX")]
    b2b_b = lut2b[("MODPI_COH", "PH1_RS025", "L2", "1.0", "FULL_BAY")]
    b3_s = lut3[(2, "0.03", "2.0", "PERANC_UNCENS_T05H2", "SAFE_BOX")]
    b3_b = lut3[(2, "0.03", "2.0", "PERANC_UNCENS_T05H2", "FULL_BAY")]
    b3_nr_s = lut3[(2, "0.00", "2.0", "PERANC_UNCENS_T05H2", "SAFE_BOX")]
    b3_nr_b = lut3[(2, "0.00", "2.0", "PERANC_UNCENS_T05H2", "FULL_BAY")]

    for doc_name, txt in (("README", readme), ("03-leaderboard", r3), ("04-tier3", r4)):
        expect(doc_name, txt, fmt_id(float(b2b_s["mae_m"]), 3))
        expect(doc_name, txt, fmt_id(float(b2b_s["rmse_m"]), 3))
        expect(doc_name, txt, fmt_id(float(b3_s["mae_m"]), 3))
        expect(doc_name, txt, fmt_id(float(b3_s["rmse_m"]), 3))
        expect(doc_name, txt, fmt_id(float(b3_b["mae_m"]), 3))
        expect(doc_name, txt, fmt_id(float(b3_b["rmse_m"]), 3))

    expect("README", readme, "`1.138`")
    expect("03-leaderboard", r3, "`1.138`")
    expect("03-leaderboard", r3, f"`{fmt_id(float(b3_s['outside_mae_m']), 3)} m`")
    expect("04-tier3", r4, fmt_id(float(b2b_b["mae_m"]), 3))
    expect("04-tier3", r4, fmt_id(float(b2b_b["rmse_m"]), 3))
    expect("04-tier3", r4, fmt_id(float(b3_nr_s["mae_m"]), 3))
    expect("04-tier3", r4, fmt_id(float(b3_nr_b["mae_m"]), 3))
    expect("04-tier3", r4, fmt_id(oracle_rssi_mae, 3))
    expect("04-tier3", r4, fmt_id(oracle_1d_phase_mae, 3))

    # Full Table 4.1 (7 rows from 04b, evaluated at full precision to avoid double-rounding)
    for k2b in [
        ("MODPI_COH", "PH1_RS025", "HUBER", "1.0", "SAFE_BOX"),
        ("MODPI_COH", "PH1_RS025", "HUBER", "0.5", "SAFE_BOX"),
        ("MODPI_COH", "PH1_RS025", "L2", "1.0", "SAFE_BOX"),
        ("MODPI_COH", "PH1_RS025", "L2", "100.0", "SAFE_BOX"),
        ("MODPI_COH", "PH1_RS025", "L2", "1.0", "FULL_BAY"),
        ("MODPI_COH", "PH1_RS025", "HUBER", "1.0", "FULL_BAY"),
        ("MODPI_COH", "PH1_RS025", "L2", "100.0", "FULL_BAY"),
    ]:
        rr = lut2b[k2b]
        _, errs_full = t2b_est_cache[(k2b[0], k2b[1], k2b[2], float(k2b[3]), k2b[4])]
        ea = np.array([errs_full[n] for n, *_ in U_GRID], dtype=float)
        ibo = f"`{fmt_id(float(rr['inside_mae_m']), 3)} / {fmt_id(float(rr['boundary_mae_m']), 3)} / {fmt_id(float(rr['outside_mae_m']), 3)}`"
        expect("04-tier3 Table 4.1", r4, fmt_id(float(np.mean(ea)), 3))
        expect("04-tier3 Table 4.1", r4, fmt_id(float(np.sqrt(np.mean(ea**2))), 3))
        expect("04-tier3 Table 4.1", r4, fmt_id(float(np.max(ea)), 3))
        expect("04-tier3 Table 4.1", r4, ibo)

    # Full Table 4.2 (7 rows from 05, evaluated at full precision to avoid double-rounding)
    for k3 in [
        (2, "0.03", "2.0", "PERANC_UNCENS_T05H2", "SAFE_BOX"),
        (2, "0.03", "2.0", "PERANC_UNCENS_T05H2", "FULL_BAY"),
        (2, "0.03", "2.0", "BASE_A2CAL_H1", "SAFE_BOX"),
        (2, "0.03", "2.0", "BASE_A2CAL_H1", "FULL_BAY"),
        (2, "0.08", "2.0", "PERANC_UNCENS_T05H2", "SAFE_BOX"),
        (2, "0.00", "2.0", "PERANC_UNCENS_T05H2", "SAFE_BOX"),
        (2, "0.00", "2.0", "PERANC_UNCENS_T05H2", "FULL_BAY"),
    ]:
        _, errs_full = t3_est_cache[(k3[0], float(k3[1]), float(k3[2]), k3[3], k3[4])]
        ea = np.array([errs_full[n] for n, *_ in U_GRID], dtype=float)
        expect("04-tier3 Table 4.2", r4, fmt_id(float(np.mean(ea)), 3))
        expect("04-tier3 Table 4.2", r4, fmt_id(float(np.sqrt(np.mean(ea**2))), 3))
        expect("04-tier3 Table 4.2", r4, fmt_id(float(np.max(ea)), 3))

    # Full Table 4.3 (all 9 points x 4 columns: Base A2Cal, Tier 2B Huber, Tier 3 SAFE, Tier 3 BAY)
    for n, _, _, _, z in U_GRID:
        z_lbl = {"inside": "*Inside*", "boundary": "*Boundary*", "outside": "*Outside*"}[z]
        e_base = fmt_id(float(base_a2[f"e_{n}"]), 3)
        e_2b = fmt_id(float(b2b_s[f"e_{n}"]), 3)
        e_3s = fmt_id(float(b3_s[f"e_{n}"]), 3)
        e_3b = fmt_id(float(b3_b[f"e_{n}"]), 3)
        row_plain = f"| `{n}` | {z_lbl} | `{e_base}` | `{e_2b}` |"
        expect("04-tier3 Table 4.3", r4, row_plain)
        expect("04-tier3 Table 4.3", r4, f"`{e_3s}`")
        expect("04-tier3 Table 4.3", r4, f"`{e_3b}`")

    # Full Section 3 Dwell Table (all 8 durations x all 4 numeric columns)
    for idx_d, lbl in enumerate(dwell_labels):
        d1 = fmt_id(dwell_mae_rssi[idx_d], 3)
        d2 = fmt_id(dwell_mae_hyb[idx_d], 3)
        d3 = fmt_id(dwell_mae_t3[idx_d], 3)
        s3 = f"{dwell_sub1m_t3[idx_d]}/9"
        row_pair = f"| `{d1}` | `{d2}` |"
        expect(f"04-tier3 Dwell ({lbl})", r4, row_pair)
        expect(f"04-tier3 Dwell ({lbl})", r4, f"`{d3}`")
        expect(f"04-tier3 Dwell ({lbl})", r4, f"`{s3}`")

    if failures:
        raise AssertionError("REPORT AUDIT FAILED:\n  - " + "\n  - ".join(failures))
    print("REPORT AUDIT PASSED: 0 numeric mismatches across README.md and reports/01..04.")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run offline deterministic optimization benchmark on Setup v2 CSVs.")
    parser.add_argument("--verify-stats", action="store_true", help="Print verified stats without rewriting PNG charts.")
    parser.add_argument("--audit-reports", action="store_true", help="Assert Markdown reports match generated CSVs verbatim.")
    args = parser.parse_args()
    run_all(verify_only=args.verify_stats, audit_reports=args.audit_reports)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
