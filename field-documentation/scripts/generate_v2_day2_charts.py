#!/usr/bin/env python3
"""Generate separated analytical PNG charts for Campaign 02 Stage 2 Day-2 (2026-12-07 WITA).

Produces 83 PNG charts total under campaigns/02-revised-v2/charts/stage2-day2/:
- 13 single-topic analytical charts in charts/stage2-day2/
-  9 single-port charts in charts/stage2-day2/per-port/
-  9 single-test-point 2D trilateration maps (U01-U09) in charts/stage2-day2/per-test-point/
- 52 single-model separated charts in charts/stage2-day2/per-model/

Dependencies: Python standard library + numpy + matplotlib (zero pandas).
Run with:
  <external-workspace>/repository/traceability-inference-server/.venv/bin/python \
    <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/scripts/generate_v2_day2_charts.py --verify-stats
"""

from __future__ import annotations

import argparse
import csv
import math
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Iterable

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------------------------
# Paths & Physical Setup v2 Day-2 Constants
# ---------------------------------------------------------------------------
FIELD_ROOT = Path(__file__).resolve().parent.parent
CAMPAIGN_DIR = FIELD_ROOT / "campaigns" / "02-revised-v2"
DATASETS_DIR = CAMPAIGN_DIR / "datasets"
CHARTS_DIR = CAMPAIGN_DIR / "charts" / "stage2-day2"
PER_PORT_DIR = CHARTS_DIR / "per-port"
PER_POINT_DIR = CHARTS_DIR / "per-test-point"
PER_MODEL_DIR = CHARTS_DIR / "per-model"

DAY2_TAG05_CSV = DATASETS_DIR / "raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv"
TAG05_EPC = "E280689400004035E34544F1"

DELTA_H_DAY2 = 1.20  # z_ant = 1.45 m, Day-2 replacement steel part z_tag ~= 0.25 m
ANCHORS_2D = {
    1: (0.70, 3.30),
    2: (0.70, 6.30),
    3: (3.70, 6.30),
}

# Day-1 validated per-anchor parameters (4 Dec 2026, A2-facing, z_tag ~= 0.20 m)
DAY1_A1_ALL11 = (-74.68, 0.823)
DAY1_A2_LOCKED = (-71.9368, 1.0213)

PORT_COLORS = {1: "#1f77b4", 2: "#d62728", 3: "#2ca02c"}
PORT_LABELS = {1: "Port 1 (A1)", 2: "Port 2 (A2)", 3: "Port 3 (A3)"}
PORT_SLUGS = {1: "a1_p1", 2: "a2_p2", 3: "a3_p3"}

MODEL_COLORS = {
    "a2cal": "#1b7f3b",
    "per_anchor_4pt": "#0077b6",
    "1arah_n2": "#ff7f0e",
    "backscatter_g4": "#7b2cbf",
    "a3_4pt": "#1b7f3b",
    "a3_6pt": "#c1121f",
}
MODEL_LABELS_2D = {
    "a2cal": "A2Cal Seragam (n=1,021)",
    "per_anchor_4pt": "Per-Jangkar (A1/A2 H1 + A3 4-pt)",
    "1arah_n2": "Baseline 1-Arah (n=2,0)",
    "backscatter_g4": "Backscatter 2-Arah (γ=4,0)",
}
MODEL_LABELS_1D = {
    "a3_4pt": "A3 4-Titik Inti Dekat (1,00–2,50 m)",
    "a3_6pt": "A3 6-Titik Penuh (1,00–3,50 m)",
    "1arah_n2": "Baseline 1-Arah (n=2,0)",
    "backscatter_g4": "Backscatter 2-Arah (γ=4,0)",
}

COLOR_WARN = "#c1121f"
COLOR_OK = "#1b7f3b"
COLOR_NEUTRAL = "#495057"
COLOR_BLUE = "#0077b6"
DPI = 175
MAP_DPI = 220
MAP_FIGSIZE = (8.8, 4.2)  # exact 1936x924 px (w/h = 2.10) — HiDPI crisp & compact in Markdown preview

# Canonical Day-2 Clean Windows (received_at_wita, UTC+8)
T05_INIT_WIN = ("2026-12-07 13:25:20", "2026-12-07 13:25:55")
T05_RELOC_WIN = ("2026-12-07 13:30:20", "2026-12-07 13:31:59")

A3_CLEAN_WINDOWS = [
    (1.00, "2026-12-07 13:33:30", "2026-12-07 13:34:55"),
    (1.50, "2026-12-07 13:35:30", "2026-12-07 13:36:44"),
    (2.00, "2026-12-07 13:38:00", "2026-12-07 13:39:25"),
    (2.50, "2026-12-07 14:05:15", "2026-12-07 14:06:25"),
    (3.00, "2026-12-07 14:08:50", "2026-12-07 14:10:05"),
    (3.50, "2026-12-07 14:11:15", "2026-12-07 14:12:45"),
]

A3_DIAG_EXTRA = [
    ("2,50 m\n(+Forklift)", "2026-12-07 13:50:00", "2026-12-07 13:51:58"),
    ("3,00 m\n(Run 1)", "2026-12-07 13:53:00", "2026-12-07 13:55:35"),
    ("3,50 m\n(Run 1)", "2026-12-07 14:01:15", "2026-12-07 14:02:00"),
]

A2_CHECK_WINDOWS = [
    (1.00, "2026-12-07 14:16:15", "2026-12-07 14:17:25"),
    (3.00, "2026-12-07 14:24:15", "2026-12-07 14:25:45"),
]

# Execution order: U07 -> U08 -> U09 -> U06 -> U03 -> U02 -> U01 -> U04 -> U05
# Ordered by U01..U09 for tables & grids, with exec_order metadata
U_GRID_POINTS = [
    ("U01", (1.10, 5.90), "2026-12-07 15:15:30", "2026-12-07 15:18:15", "inside", 7, "Tetap (dari U02)"),
    ("U02", (2.20, 5.90), "2026-12-07 15:10:45", "2026-12-07 15:13:25", "inside", 6, "Antara A2-A3 (condong A3)"),
    ("U03", (3.30, 5.90), "2026-12-07 15:02:45", "2026-12-07 15:06:30", "boundary", 5, "A1 +15-20° kiri"),
    ("U04", (1.10, 4.80), "2026-12-07 15:20:15", "2026-12-07 15:23:15", "inside", 8, "Antara A1-A2 (condong A2)"),
    ("U05", (2.20, 4.80), "2026-12-07 15:26:00", "2026-12-07 15:28:45", "boundary", 9, "Tetap (dari U04)"),
    ("U06", (3.30, 4.80), "2026-12-07 14:56:15", "2026-12-07 14:59:10", "outside", 4, "Antara A2-A3 (condong A2)"),
    ("U07", (1.10, 3.70), "2026-12-07 14:33:15", "2026-12-07 14:34:55", "boundary", 1, "Flip 180° (condong A1)"),
    ("U08", (2.20, 3.70), "2026-12-07 14:39:15", "2026-12-07 14:41:50", "outside", 2, "Tetap (dari U07)"),
    ("U09", (3.30, 3.70), "2026-12-07 14:49:00", "2026-12-07 14:51:55", "outside", 3, "Tetap (dari U07)"),
]


# ---------------------------------------------------------------------------
# Helpers & Math Primitives
# ---------------------------------------------------------------------------
def fmt_id(val: float, dec: int = 2) -> str:
    return f"{val:.{dec}f}".replace(".", ",")


def fmt_int_id(val: int) -> str:
    return f"{val:,}".replace(",", ".")


def parse_ts(s: str) -> datetime:
    return datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S")


def truncated_mean_ceil(values: Iterable[float], alpha: float = 0.20) -> float:
    arr = np.sort(np.asarray(list(values), dtype=float))
    n = len(arr)
    if n == 0:
        return float("nan")
    k = math.ceil(alpha * n)
    if 2 * k >= n:
        return float(np.mean(arr))
    return float(np.mean(arr[k : n - k]))


def sample_std(values: Iterable[float]) -> float:
    arr = np.asarray(list(values), dtype=float)
    if len(arr) <= 1:
        return 0.0
    return float(np.std(arr, ddof=1))


@dataclass
class OlsResult:
    rssi0: float
    n_exp: float
    r2: float
    rmse_db: float
    d3d: np.ndarray
    x_log10: np.ndarray
    y_obs: np.ndarray
    y_pred: np.ndarray
    residuals: np.ndarray


def fit_3d_ldpl(d_xy_list: list[float], rssi_list: list[float], delta_h: float = DELTA_H_DAY2) -> OlsResult:
    d_xy = np.asarray(d_xy_list, dtype=float)
    d3d = np.sqrt(d_xy**2 + delta_h**2)
    x = np.log10(d3d)
    y = np.asarray(rssi_list, dtype=float)
    slope, intercept = np.polyfit(x, y, 1)
    y_pred = slope * x + intercept
    resid = y - y_pred
    ss_res = float(np.sum(resid**2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    r2 = 1.0 - (ss_res / ss_tot) if ss_tot > 0 else 0.0
    rmse_db = math.sqrt(ss_res / len(y))
    return OlsResult(
        rssi0=float(intercept),
        n_exp=float(-slope / 10.0),
        r2=float(r2),
        rmse_db=float(rmse_db),
        d3d=d3d,
        x_log10=x,
        y_obs=y,
        y_pred=y_pred,
        residuals=resid,
    )


def invert_3d_ldpl_to_dxy(
    rssi: float, rssi0: float, n_exp: float, delta_h: float = DELTA_H_DAY2
) -> tuple[float, float, bool]:
    d3d = 10.0 ** ((rssi0 - rssi) / (10.0 * n_exp))
    clamped = d3d < delta_h
    d_xy = math.sqrt(max(0.0, d3d * d3d - delta_h * delta_h))
    return d_xy, d3d, clamped


def solve_2d_lls(d_xy_by_port: tuple[float, float, float]) -> tuple[float, float]:
    x1, y1 = ANCHORS_2D[1]
    r1 = d_xy_by_port[0]
    a_rows, b_rows = [], []
    for port_idx, ri in [(2, d_xy_by_port[1]), (3, d_xy_by_port[2])]:
        xi, yi = ANCHORS_2D[port_idx]
        a_rows.append([2.0 * (xi - x1), 2.0 * (yi - y1)])
        b_rows.append(r1**2 - ri**2 + xi**2 - x1**2 + yi**2 - y1**2)
    sol, *_ = np.linalg.lstsq(np.asarray(a_rows, float), np.asarray(b_rows, float), rcond=None)
    return float(sol[0]), float(sol[1])


def geom_residual(xh: float, yh: float, d_xy_by_port: tuple[float, float, float]) -> float:
    return math.sqrt(
        sum((math.hypot(xh - ANCHORS_2D[p][0], yh - ANCHORS_2D[p][1]) - d_xy_by_port[p - 1]) ** 2 for p in (1, 2, 3))
    )


def configure_mpl() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10.2,
            "axes.titlesize": 12.2,
            "axes.titleweight": "bold",
            "axes.labelsize": 10.6,
            "axes.labelweight": "bold",
            "xtick.labelsize": 9.2,
            "ytick.labelsize": 9.2,
            "legend.fontsize": 8.9,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.28,
            "grid.linestyle": "--",
            "figure.facecolor": "white",
            "axes.facecolor": "#fcfcfd",
        }
    )


def add_header_and_badge(
    fig: plt.Figure, title: str, subtitle: str, badge_text: str, badge_bg: str, badge_fg: str = "white"
) -> None:
    fig.suptitle(title, fontsize=12.6, fontweight="bold", x=0.015, y=0.985, ha="left", va="top")
    fig.text(0.015, 0.935, subtitle, fontsize=9.2, color="#495057", ha="left", va="top")
    fig.text(
        0.985,
        0.975,
        f"  {badge_text}  ",
        fontsize=8.5,
        fontweight="bold",
        color=badge_fg,
        ha="right",
        va="top",
        bbox=dict(boxstyle="round,pad=0.30", facecolor=badge_bg, edgecolor="none"),
    )


def save_fig(fig: plt.Figure, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI, bbox_inches="tight", pad_inches=0.20)
    plt.close(fig)


def add_compact_map_header(
    fig: plt.Figure, title: str, subtitle: str, badge_text: str, badge_bg: str, badge_fg: str = "white"
) -> None:
    title_fs = 10.2 if len(title) <= 62 else (9.2 if len(title) <= 76 else 8.4)
    fig.suptitle(title, fontsize=title_fs, fontweight="bold", x=0.015, y=0.978, ha="left", va="top")
    fig.text(0.015, 0.916, subtitle, fontsize=7.4, color="#495057", ha="left", va="top")
    fig.text(
        0.985,
        0.970,
        f"  {badge_text}  ",
        fontsize=7.2,
        fontweight="bold",
        color=badge_fg,
        ha="right",
        va="top",
        bbox=dict(boxstyle="round,pad=0.25", facecolor=badge_bg, edgecolor="none"),
    )


def save_map_fig(fig: plt.Figure, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=MAP_DPI)
    plt.close(fig)


# ---------------------------------------------------------------------------
# CSV Loading (includes phase_angle & frequency_mhz)
# ---------------------------------------------------------------------------
@dataclass
class RawRow:
    ts_str: str
    dt: datetime
    epoch: float
    port: int
    rssi: float
    phase: float | None
    freq_mhz: float | None


def load_day2_rows(csv_path: Path) -> list[RawRow]:
    rows: list[RawRow] = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["epc"].strip() != TAG05_EPC:
                continue
            ts_str = r["received_at_wita"].strip()[:19]
            dt = parse_ts(ts_str)
            ph = float(r["phase_angle"]) if r["phase_angle"].strip() else None
            fr = float(r["frequency_mhz"]) if r["frequency_mhz"].strip() else None
            rows.append(RawRow(ts_str, dt, dt.timestamp(), int(r["antenna_port"]), float(r["rssi_dbm"]), ph, fr))
    return rows


def filter_rssi(rows: list[RawRow], start_s: str, end_s: str, port: int | None = None) -> list[float]:
    return [r.rssi for r in rows if start_s <= r.ts_str <= end_s and (port is None or r.port == port)]


def bin_series(rows: list[RawRow], port: int, start_s: str, end_s: str, bin_sec: int = 10) -> tuple[list[datetime], list[float]]:
    t0 = parse_ts(start_s)
    buckets: dict[int, list[float]] = {}
    for r in rows:
        if r.port != port or r.ts_str < start_s or r.ts_str > end_s:
            continue
        idx = int((r.dt - t0).total_seconds() // bin_sec)
        buckets.setdefault(idx, []).append(r.rssi)
    if not buckets:
        return [], []
    xs: list[datetime] = []
    ys: list[float] = []
    prev_idx: int | None = None
    for idx in sorted(buckets):
        if prev_idx is not None and idx - prev_idx > 2:
            xs.append(datetime.fromtimestamp(t0.timestamp() + (prev_idx + 1) * bin_sec))
            ys.append(float("nan"))
        xs.append(datetime.fromtimestamp(t0.timestamp() + idx * bin_sec + bin_sec / 2.0))
        ys.append(float(np.median(buckets[idx])))
        prev_idx = idx
    return xs, ys


# ---------------------------------------------------------------------------
# Core Day-2 Analytics Computation
# ---------------------------------------------------------------------------
def compute_day2_analytics(rows: list[RawRow]) -> dict:
    # 1. A3 1D Calibration
    a3_d = [w[0] for w in A3_CLEAN_WINDOWS]
    a3_vals = [filter_rssi(rows, s, e, port=3) for _, s, e in A3_CLEAN_WINDOWS]
    a3_tm = [truncated_mean_ceil(v) for v in a3_vals]
    a3_ols_4 = fit_3d_ldpl(a3_d[:4], a3_tm[:4], DELTA_H_DAY2)
    a3_ols_5 = fit_3d_ldpl(a3_d[:5], a3_tm[:5], DELTA_H_DAY2)
    a3_ols_6 = fit_3d_ldpl(a3_d, a3_tm, DELTA_H_DAY2)

    # 2. A2 2-pt diagnostic
    a2_diag = {}
    for d, s, e in A2_CHECK_WINDOWS:
        a2_diag[d] = {p: (len(filter_rssi(rows, s, e, p)), truncated_mean_ceil(filter_rssi(rows, s, e, p)), sample_std(filter_rssi(rows, s, e, p))) for p in (1, 2, 3)}

    # 3. 2D Models
    models_2d = {
        "a2cal": {1: DAY1_A2_LOCKED, 2: DAY1_A2_LOCKED, 3: DAY1_A2_LOCKED},
        "per_anchor_4pt": {1: DAY1_A1_ALL11, 2: DAY1_A2_LOCKED, 3: (a3_ols_4.rssi0, a3_ols_4.n_exp)},
        "per_anchor_6pt": {1: DAY1_A1_ALL11, 2: DAY1_A2_LOCKED, 3: (a3_ols_6.rssi0, a3_ols_6.n_exp)},
        "1arah_n2": {1: (DAY1_A2_LOCKED[0], 2.0), 2: (DAY1_A2_LOCKED[0], 2.0), 3: (DAY1_A2_LOCKED[0], 2.0)},
        "backscatter_g4": {1: (DAY1_A2_LOCKED[0], 4.0), 2: (DAY1_A2_LOCKED[0], 4.0), 3: (DAY1_A2_LOCKED[0], 4.0)},
    }

    # 4. 9-Point U01-U09 Settled & Sliding-Window Evaluation
    grid_results = []
    for name, gt, s, e, zone, order, orient in U_GRID_POINTS:
        by_p = {p: filter_rssi(rows, s, e, p) for p in (1, 2, 3)}
        tm_p = {p: truncated_mean_ceil(by_p[p]) for p in (1, 2, 3)}
        sd_p = {p: sample_std(by_p[p]) for p in (1, 2, 3)}
        n_p = {p: len(by_p[p]) for p in (1, 2, 3)}

        m_res = {}
        for mkey, params in models_2d.items():
            dxy_list, d3d_list, cl_list = [], [], []
            for p in (1, 2, 3):
                dxy, d3d, cl = invert_3d_ldpl_to_dxy(tm_p[p], params[p][0], params[p][1], DELTA_H_DAY2)
                dxy_list.append(dxy)
                d3d_list.append(d3d)
                cl_list.append(cl)
            xh, yh = solve_2d_lls((dxy_list[0], dxy_list[1], dxy_list[2]))
            err = math.hypot(xh - gt[0], yh - gt[1])
            res_g = geom_residual(xh, yh, (dxy_list[0], dxy_list[1], dxy_list[2]))
            m_res[mkey] = {
                "dxy": tuple(dxy_list),
                "d3d": tuple(d3d_list),
                "clamped": tuple(cl_list),
                "est": (xh, yh),
                "err": err,
                "resid": res_g,
            }

        # 2.5s sliding windows (M_min = 5) under A2Cal: Truncated Mean vs Raw-RSSI
        win_rows = [r for r in rows if s <= r.ts_str <= e]
        t_start, t_end = win_rows[0].epoch, win_rows[-1].epoch
        tm_pts, raw_pts, tm_errs, raw_errs = [], [], [], []
        tm_anom, insuff = 0, 0
        t = t_start
        while t + 2.5 <= t_end:
            w = {1: [], 2: [], 3: []}
            for r in win_rows:
                if t <= r.epoch < t + 2.5:
                    w[r.port].append(r.rssi)
            if all(len(w[p]) >= 5 for p in (1, 2, 3)):
                d_tm = tuple(invert_3d_ldpl_to_dxy(truncated_mean_ceil(w[p]), DAY1_A2_LOCKED[0], DAY1_A2_LOCKED[1], DELTA_H_DAY2)[0] for p in (1, 2, 3))
                d_raw = tuple(invert_3d_ldpl_to_dxy(float(np.mean(w[p])), DAY1_A2_LOCKED[0], DAY1_A2_LOCKED[1], DELTA_H_DAY2)[0] for p in (1, 2, 3))
                xt, yt = solve_2d_lls(d_tm)
                xr, yr = solve_2d_lls(d_raw)
                if geom_residual(xt, yt, d_tm) > 2.5:
                    tm_anom += 1
                tm_pts.append((xt, yt))
                raw_pts.append((xr, yr))
                tm_errs.append(math.hypot(xt - gt[0], yt - gt[1]))
                raw_errs.append(math.hypot(xr - gt[0], yr - gt[1]))
            else:
                insuff += 1
            t += 2.5

        def calc_rep(pts: list[tuple[float, float]]) -> tuple[float, float, float]:
            if len(pts) < 2:
                return 0.0, 0.0, 0.0
            sx = sample_std([p[0] for p in pts])
            sy = sample_std([p[1] for p in pts])
            return sx, sy, math.hypot(sx, sy)

        sx_tm, sy_tm, sxy_tm = calc_rep(tm_pts)
        sx_raw, sy_raw, sxy_raw = calc_rep(raw_pts)
        grid_results.append(
            {
                "name": name,
                "gt": gt,
                "start": s,
                "end": e,
                "zone": zone,
                "order": order,
                "orient": orient,
                "n": n_p,
                "tm": tm_p,
                "sd": sd_p,
                "models": m_res,
                "win_valid": len(tm_pts),
                "win_insuff": insuff,
                "win_anom": tm_anom,
                "tm_win_mae": float(np.mean(tm_errs)) if tm_errs else float("nan"),
                "raw_win_mae": float(np.mean(raw_errs)) if raw_errs else float("nan"),
                "tm_sxy": sxy_tm,
                "raw_sxy": sxy_raw,
                "tm_sx": sx_tm,
                "tm_sy": sy_tm,
            }
        )

    return {
        "a3_d": a3_d,
        "a3_tm": a3_tm,
        "a3_vals": a3_vals,
        "a3_ols_4": a3_ols_4,
        "a3_ols_5": a3_ols_5,
        "a3_ols_6": a3_ols_6,
        "a2_diag": a2_diag,
        "grid": grid_results,
    }


def verify_statistics(stats: dict) -> None:
    o4 = stats["a3_ols_4"]
    o6 = stats["a3_ols_6"]
    print("=== STAGE 2 DAY-2 PARITY CHECK (received_at_wita, ceil alpha=0.20, Δh=1.20 m) ===")
    print(f"A3 4-pt (1.00-2.50 m): RSSI0={o4.rssi0:.2f}, n3={o4.n_exp:.3f}, R2={o4.r2:.4f}, RMSE={o4.rmse_db:.3f} dB")
    print(f"A3 6-pt (1.00-3.50 m): RSSI0={o6.rssi0:.2f}, n3={o6.n_exp:.3f}, R2={o6.r2:.4f}, RMSE={o6.rmse_db:.3f} dB")
    assert abs(o4.n_exp - 1.733) < 0.01, f"A3 4-pt n3 mismatch: {o4.n_exp}"
    assert abs(o4.r2 - 0.9674) < 0.005, f"A3 4-pt R2 mismatch: {o4.r2}"
    assert abs(o6.n_exp - 0.386) < 0.01, f"A3 6-pt n3 mismatch: {o6.n_exp}"
    assert abs(o6.r2 - 0.1235) < 0.005, f"A3 6-pt R2 mismatch: {o6.r2}"

    for mkey in ("a2cal", "per_anchor_4pt", "per_anchor_6pt", "1arah_n2", "backscatter_g4"):
        errs = [g["models"][mkey]["err"] for g in stats["grid"]]
        clamps = sum(sum(1 for c in g["models"][mkey]["clamped"] if c) for g in stats["grid"])
        mae = float(np.mean(errs))
        rmse = math.sqrt(float(np.mean(np.square(errs))))
        print(f"2D {mkey:15s}: MAE={mae:.3f} m | RMSE={rmse:.3f} m | clamps={clamps}/27")
    assert abs(np.mean([g["models"]["a2cal"]["err"] for g in stats["grid"]]) - 1.288) < 0.01
    assert abs(np.mean([g["models"]["per_anchor_4pt"]["err"] for g in stats["grid"]]) - 1.455) < 0.01
    assert abs(np.mean([g["models"]["1arah_n2"]["err"] for g in stats["grid"]]) - 1.198) < 0.01
    assert abs(np.mean([g["models"]["backscatter_g4"]["err"] for g in stats["grid"]]) - 1.183) < 0.01


# ---------------------------------------------------------------------------
# Plotting — Root Single-Topic Charts (13 PNGs)
# ---------------------------------------------------------------------------
def plot_full_session_timeline(rows: list[RawRow], out_path: Path, single_port: int | None = None) -> None:
    fig, ax = plt.subplots(figsize=(13.5, 5.2))
    start_s, end_s = "2026-12-07 13:02:00", "2026-12-07 15:34:00"
    phases = [
        ("Bring-up\n& T05", "2026-12-07 13:02:00", "2026-12-07 13:32:30", "#e9ecef"),
        ("A3 1D\n(1,0-2,0 m)", "2026-12-07 13:33:00", "2026-12-07 13:39:30", "#d8f3dc"),
        ("Outage\nForklift", "2026-12-07 13:39:30", "2026-12-07 13:49:30", "#fecaca"),
        ("A3 1D\n(2,5-3,5 m)", "2026-12-07 13:50:00", "2026-12-07 14:13:00", "#fef3c7"),
        ("Cek A2\n1&3 m", "2026-12-07 14:15:30", "2026-12-07 14:26:00", "#ffe5ec"),
        ("Evaluasi Grid 2D U01–U09\n(U07→U08→U09→U06→U03→U02→U01→U04→U05)", "2026-12-07 14:32:00", "2026-12-07 15:30:00", "#dbeafe"),
    ]
    for lbl, s, e, col in phases:
        ax.axvspan(parse_ts(s), parse_ts(e), color=col, alpha=0.45, zorder=0)
        mid = datetime.fromtimestamp((parse_ts(s).timestamp() + parse_ts(e).timestamp()) / 2)
        ax.text(mid, -68.2, lbl, ha="center", va="top", fontsize=7.8, fontweight="bold", color="#343a40")

    ports = [single_port] if single_port else [1, 2, 3]
    for p in ports:
        xs, ys = bin_series(rows, p, start_s, end_s, bin_sec=15)
        ax.plot(xs, ys, color=PORT_COLORS[p], lw=1.6, label=PORT_LABELS[p], alpha=0.92)

    ax.set_ylim(-84.5, -67.5)
    ax.set_xlim(parse_ts(start_s), parse_ts(end_s))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.set_xlabel("Waktu Pengamatan (WITA, 7 Desember 2026)")
    ax.set_ylabel("Median RSSI per 15 Detik (dBm)")
    ax.legend(loc="lower left", ncol=len(ports), frameon=True, facecolor="white")

    if single_port:
        title = f"Timeline Kronologis Sesi Hari-2 — {PORT_LABELS[single_port]} (TAG #05)"
        sub = "13:02–15:33 WITA | Part baja pengganti z_tag ≈ 0,25 m (Δh = 1,20 m) | Skala Y seragam antar-port"
    else:
        title = "Timeline Kronologis Penuh Sesi Tahap 2 Hari-2 (7 Desember 2026 WITA)"
        sub = "119.540 baris TAG #05 (100% frequency_mhz 50 kanal, 99,95% phase_angle) | A3 1D, Cek A2, & Grid U01–U09"
    add_header_and_badge(fig, title, sub, "TAHAP 2 HARI-2", COLOR_BLUE)
    fig.subplots_adjust(top=0.86)
    save_fig(fig, out_path)


def plot_a3_timeline(rows: list[RawRow], out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.2, 5.2))
    start_s, end_s = "2026-12-07 13:29:30", "2026-12-07 14:13:30"
    ax.axvspan(parse_ts(T05_RELOC_WIN[0]), parse_ts(T05_RELOC_WIN[1]), color="#ede9fe", alpha=0.65)
    ax.text(parse_ts("2026-12-07 13:31:10"), -69.2, "T05\nParitas", ha="center", va="top", fontsize=8, fontweight="bold", color="#5b21b6")

    ax.axvspan(parse_ts("2026-12-07 13:39:25"), parse_ts("2026-12-07 13:49:35"), color="#fecaca", alpha=0.55)
    ax.text(parse_ts("2026-12-07 13:44:30"), -69.2, "Outage URA4\n(Forklift + MQTT Timeout)", ha="center", va="top", fontsize=8.2, fontweight="bold", color=COLOR_WARN)

    for lbl, s, e in A3_DIAG_EXTRA:
        ax.axvspan(parse_ts(s), parse_ts(e), color="#fde68a", alpha=0.45)
        mid = datetime.fromtimestamp((parse_ts(s).timestamp() + parse_ts(e).timestamp()) / 2)
        ax.text(mid, -80.2, lbl, ha="center", va="bottom", fontsize=7.5, color="#92400e")

    for d, s, e in A3_CLEAN_WINDOWS:
        ax.axvspan(parse_ts(s), parse_ts(e), color="#bbf7d0", alpha=0.50)
        mid = datetime.fromtimestamp((parse_ts(s).timestamp() + parse_ts(e).timestamp()) / 2)
        ax.text(mid, -69.2, f"{fmt_id(d, 2)} m", ha="center", va="top", fontsize=8, fontweight="bold", color=COLOR_OK)

    xs, ys = bin_series(rows, 3, start_s, end_s, bin_sec=10)
    ax.plot(xs, ys, color=PORT_COLORS[3], lw=1.8, label="Port 3 (A3) Median 10 dtk")
    ax.set_ylim(-81.5, -68.5)
    ax.set_xlim(parse_ts(start_s), parse_ts(end_s))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.set_xlabel("Waktu Pengamatan (WITA)")
    ax.set_ylabel("RSSI Port 3 (dBm)")
    ax.legend(loc="lower left", frameon=True, facecolor="white")
    add_header_and_badge(
        fig,
        "Timeline Kalibrasi Ulang 1D Antena 3 (Port 3) — Hari-2 (7 Desember 2026)",
        "Jendela bersih 1,00–2,50 m turun monoton (-72,19 → -76,76 dBm) vs. pantulan logam 3,00–3,50 m (-74,32 / -73,19 dBm)",
        "A3 HARI-2 (4-PT LULUS / 6-PT GAGAL)",
        COLOR_WARN,
    )
    fig.subplots_adjust(top=0.86)
    save_fig(fig, out_path)


def plot_a3_boxplot(rows: list[RawRow], out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(12.2, 5.2))
    segs = [
        ("T05\nParitas", T05_RELOC_WIN[0], T05_RELOC_WIN[1], False),
        ("1,00 m\nBersih", A3_CLEAN_WINDOWS[0][1], A3_CLEAN_WINDOWS[0][2], False),
        ("1,50 m\nBersih", A3_CLEAN_WINDOWS[1][1], A3_CLEAN_WINDOWS[1][2], False),
        ("2,00 m\nBersih", A3_CLEAN_WINDOWS[2][1], A3_CLEAN_WINDOWS[2][2], False),
        ("2,50 m\n+Forklift", A3_DIAG_EXTRA[0][1], A3_DIAG_EXTRA[0][2], True),
        ("2,50 m\nBersih", A3_CLEAN_WINDOWS[3][1], A3_CLEAN_WINDOWS[3][2], False),
        ("3,00 m\nRun 1", A3_DIAG_EXTRA[1][1], A3_DIAG_EXTRA[1][2], True),
        ("3,00 m\nRun 2", A3_CLEAN_WINDOWS[4][1], A3_CLEAN_WINDOWS[4][2], False),
        ("3,50 m\nRun 1", A3_DIAG_EXTRA[2][1], A3_DIAG_EXTRA[2][2], True),
        ("3,50 m\nRun 2", A3_CLEAN_WINDOWS[5][1], A3_CLEAN_WINDOWS[5][2], False),
    ]
    data = [filter_rssi(rows, s, e, port=3) for _, s, e, _ in segs]
    bp = ax.boxplot(data, patch_artist=True, showfliers=False, widths=0.55)
    for patch, (_, _, _, is_diag) in zip(bp["boxes"], segs):
        patch.set_facecolor("#fecaca" if is_diag else "#bbf7d0")
        patch.set_edgecolor(COLOR_WARN if is_diag else COLOR_OK)
        patch.set_linewidth(1.3)
    for med in bp["medians"]:
        med.set_color("#111827")
        med.set_linewidth(1.6)

    tms = [truncated_mean_ceil(d) for d in data]
    ax.plot(range(1, len(segs) + 1), tms, "D--", color="#1d4ed8", ms=6, lw=1.2, label="Truncated Mean (α = 0,20)")
    for i, (d, tm) in enumerate(zip(data, tms), 1):
        ax.text(i, max(d) + 0.35 if d else -70, f"{fmt_id(tm, 2)}\n(n={len(d)})", ha="center", va="bottom", fontsize=7.6, fontweight="bold")

    ax.set_xticks(range(1, len(segs) + 1))
    ax.set_xticklabels([s[0] for s in segs], fontsize=8.4)
    ax.set_ylim(-80.0, -69.0)
    ax.set_ylabel("RSSI Port 3 (dBm)")
    ax.legend(loc="lower right", frameon=True, facecolor="white")
    add_header_and_badge(
        fig,
        "Distribusi RSSI & Truncated Mean Kalibrasi 1D Antena 3 (Hari-2)",
        "Pemisahan bersih gangguan forklift di 2,50 m (-73,48 → -76,76 dBm) dan pantulan balik 3,00–3,50 m (Δh = 1,20 m)",
        "TRUNCATED MEAN α = 0,20",
        COLOR_BLUE,
    )
    fig.subplots_adjust(top=0.86)
    save_fig(fig, out_path)


def plot_a3_ldpl_regression(stats: dict, out_path: Path, single_model: str | None = None) -> None:
    fig, ax = plt.subplots(figsize=(11.0, 6.2))
    d_xy = stats["a3_d"]
    tm = stats["a3_tm"]
    d3d = np.sqrt(np.asarray(d_xy) ** 2 + DELTA_H_DAY2**2)
    o4: OlsResult = stats["a3_ols_4"]
    o6: OlsResult = stats["a3_ols_6"]

    d3d_max = float(np.max(d3d)) + 0.18
    d3d_grid = np.linspace(1.00, d3d_max, 240)
    x_grid = np.log10(d3d_grid)

    ax.axvspan(0.88, DELTA_H_DAY2, color="#f1f5f9", alpha=0.85, zorder=1)
    ax.axvline(1.00, color="#64748b", lw=1.0, ls=":", zorder=2)
    ax.axvline(DELTA_H_DAY2, color="#94a3b8", lw=1.1, ls="--", zorder=2)

    # Plot observed points (highlight 1.00-2.50 vs 3.00-3.50)
    ax.scatter(d3d[:4], tm[:4], s=88, color=COLOR_OK, edgecolor="white", lw=1.2, zorder=6, label="Titik Dekat–Menengah (1,00–2,50 m)")
    ax.scatter(d3d[4:], tm[4:], s=88, marker="s", color=COLOR_WARN, edgecolor="white", lw=1.2, zorder=6, label="Titik Pantulan Jauh (3,00–3,50 m)")
    for d, dv, yv in zip(d_xy, d3d, tm):
        if math.isclose(d, 2.50, abs_tol=1e-3):
            dy_pts = -24
        elif math.isclose(d, 1.50, abs_tol=1e-3):
            dy_pts = 22
        else:
            dy_pts = 11
        ax.annotate(
            f"{fmt_id(d, 2)} m\n({fmt_id(yv, 2)})",
            (dv, yv),
            xytext=(0, dy_pts),
            textcoords="offset points",
            ha="center",
            va="bottom" if dy_pts > 0 else "top",
            fontsize=8.0,
            fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.86),
            arrowprops=dict(arrowstyle="-", color="#94a3b8", lw=0.65) if abs(dy_pts) >= 20 else None,
            zorder=8,
        )

    anchor_r0 = o4.rssi0
    curves = {
        "a3_4pt": (o4.rssi0 - 10 * o4.n_exp * x_grid, o4.rssi0, MODEL_COLORS["a3_4pt"], "-", f"Kurva 3D-LDPL 4-Titik (1,00–2,50 m): n₃ = {fmt_id(o4.n_exp, 3)}, R² = {fmt_id(o4.r2, 4)}"),
        "a3_6pt": (o6.rssi0 - 10 * o6.n_exp * x_grid, o6.rssi0, MODEL_COLORS["a3_6pt"], "--", f"Kurva 3D-LDPL 6-Titik (1,00–3,50 m): n₃ = {fmt_id(o6.n_exp, 3)}, R² = {fmt_id(o6.r2, 4)}"),
        "1arah_n2": (anchor_r0 - 20.0 * x_grid, anchor_r0, MODEL_COLORS["1arah_n2"], "-.", f"Baseline 1-Arah (n = 2,0, RSSI₀ = {fmt_id(anchor_r0, 2)})"),
        "backscatter_g4": (anchor_r0 - 40.0 * x_grid, anchor_r0, MODEL_COLORS["backscatter_g4"], ":", f"Backscatter 2-Arah (γ = 4,0, RSSI₀ = {fmt_id(anchor_r0, 2)})"),
    }
    keys = [single_model] if single_model else ["a3_4pt", "a3_6pt", "1arah_n2", "backscatter_g4"]
    for k in keys:
        y_c, r0_k, col, ls, lbl = curves[k]
        ax.plot(d3d_grid, y_c, color=col, linestyle=ls, lw=2.3, label=lbl, zorder=4)
        ax.scatter([1.00], [r0_k], s=54, marker="D", facecolor="white", edgecolor=col, lw=1.7, zorder=6)

    ax_top = ax.secondary_xaxis(
        "top",
        functions=(lambda d: np.log10(np.maximum(d, 1e-6)), lambda x: 10.0**x),
    )
    ax_top.set_xlabel("Domain Linearisasi OLS: log₁₀(d_3D / d₀) dengan d₀ = 1,00 m", fontsize=9.6, labelpad=6)
    top_ticks = [0.00, 0.15, 0.25, 0.35, 0.45, 0.55]
    ax_top.set_xticks(top_ticks)
    ax_top.set_xticklabels([fmt_id(v, 2) for v in top_ticks])

    y_low = -90.0 if ("backscatter_g4" in keys) else (-82.0 if ("1arah_n2" in keys) else -80.5)
    y_high = -67.0
    ax.set_xlim(0.88, d3d_max)
    ax.set_ylim(y_low, y_high)
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: fmt_id(v, 2)))
    ax.text(
        1.015,
        y_low + 0.35,
        "d₀ = 1,00 m",
        fontsize=7.4,
        color="#475569",
        rotation=90,
        ha="left",
        va="bottom",
        zorder=4,
    )
    ax.text(
        DELTA_H_DAY2 + 0.02,
        y_low + 0.35,
        "Δh = 1,20 m (batas clamping)",
        fontsize=7.4,
        color="#64748b",
        rotation=90,
        ha="left",
        va="bottom",
        zorder=4,
    )
    ax.set_xlabel("Jarak Miring 3D Aktual d_3D = √(d_xy² + 1,20²) (meter) — Skala Linier")
    ax.set_ylabel("Truncated Mean RSSI Port 3 (dBm)")
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.14),
        ncol=2,
        frameon=True,
        facecolor="white",
        framealpha=0.95,
        fontsize=8.4,
    )

    if single_model:
        title = f"Kurva Logaritmik 3D-LDPL Antena 3 Hari-2 — {MODEL_LABELS_1D[single_model]}"
        badge = single_model.upper()
        bbg = MODEL_COLORS[single_model]
    else:
        title = "Kurva Logaritmik 3D-LDPL Antena 3 (Hari-2): 4-Titik Lulus vs. 6-Titik Terpantul"
        badge = "4-PT PASS / 6-PT FAIL"
        bbg = COLOR_WARN
    add_header_and_badge(
        fig,
        title,
        "Part baja z_tag ≈ 0,25 m (Δh = 1,20 m) | 4-pt: RMSE = 0,296 dB vs. 6-pt: RMSE = 1,321 dB",
        badge,
        bbg,
    )
    fig.subplots_adjust(top=0.80, bottom=0.25)
    save_fig(fig, out_path)


def plot_a3_1d_prediction(stats: dict, out_path: Path, single_model: str | None = None) -> None:
    fig, ax = plt.subplots(figsize=(10.8, 5.4))
    d_xy = stats["a3_d"]
    tm = stats["a3_tm"]
    o4: OlsResult = stats["a3_ols_4"]
    o6: OlsResult = stats["a3_ols_6"]

    m_params = {
        "a3_4pt": (o4.rssi0, o4.n_exp),
        "a3_6pt": (o6.rssi0, o6.n_exp),
        "1arah_n2": (o4.rssi0, 2.0),
        "backscatter_g4": (o4.rssi0, 4.0),
    }
    ax.plot([0.8, 4.2], [0.8, 4.2], "k--", lw=1.2, alpha=0.65, label="Garis Ideal (d̂_xy = d_xy)")
    keys = [single_model] if single_model else ["a3_4pt", "a3_6pt", "1arah_n2", "backscatter_g4"]
    markers = {"a3_4pt": "o", "a3_6pt": "s", "1arah_n2": "^", "backscatter_g4": "D"}

    for k in keys:
        r0, n = m_params[k]
        preds = [min(invert_3d_ldpl_to_dxy(y, r0, n, DELTA_H_DAY2)[0], 8.0) for y in tm]
        errs = [abs(p - d) for p, d in zip(preds, d_xy)]
        mae_all = float(np.mean(errs))
        mae_4 = float(np.mean(errs[:4]))
        ax.plot(
            d_xy,
            preds,
            marker=markers[k],
            color=MODEL_COLORS[k],
            lw=1.9,
            ms=7,
            label=f"{MODEL_LABELS_1D[k]} | MAE 4-pt={fmt_id(mae_4)} m, 6-pt={fmt_id(mae_all)} m",
        )
        if single_model:
            for d, p in zip(d_xy, preds):
                ax.annotate(f"{fmt_id(p)} m", (d, p), xytext=(0, 7), textcoords="offset points", ha="center", fontsize=8.0)

    ax.set_xlim(0.8, 3.8)
    ax.set_ylim(0.0, 8.3 if "a3_6pt" in keys else 4.3)
    ax.set_xlabel("Jarak Horizontal Aktual d_xy (m)")
    ax.set_ylabel("Estimasi Jarak Horizontal d̂_xy (m) [cap 8,0 m]")
    ax.legend(loc="upper left", frameon=True, facecolor="white")
    title = (
        f"Prediksi Jarak 1D Antena 3 Hari-2 — {MODEL_LABELS_1D[single_model]}"
        if single_model
        else "Evaluasi Prediksi Jarak 1D Antena 3 (Hari-2): 4-Titik vs. 6-Titik & Dual Baseline"
    )
    add_header_and_badge(
        fig,
        title,
        "Inversi 3D-LDPL ke horizontal d̂_xy (Δh = 1,20 m) | Model 6-titik (n₃ = 0,386) mengalami amplifikasi ekstrem",
        single_model.upper() if single_model else "IN-SAMPLE 1D",
        MODEL_COLORS[single_model] if single_model else COLOR_BLUE,
    )
    fig.subplots_adjust(top=0.86)
    save_fig(fig, out_path)


def plot_a2_day2_diagnostic(rows: list[RawRow], stats: dict, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(10.5, 5.1))
    x = np.arange(2)
    width = 0.24
    for idx, p in enumerate((1, 2, 3)):
        vals = [stats["a2_diag"][1.00][p][1], stats["a2_diag"][3.00][p][1]]
        sds = [stats["a2_diag"][1.00][p][2], stats["a2_diag"][3.00][p][2]]
        bars = ax.bar(x + (idx - 1) * width, vals, width, yerr=sds, capsize=4, color=PORT_COLORS[p], alpha=0.88, label=PORT_LABELS[p])
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v - 0.55, f"{fmt_id(v, 2)}", ha="center", va="top", color="white", fontsize=8.4, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(["1,00 m A2 (14:16–14:17 WITA)\nP2 = -73,85 dBm (vs. H1 -73,56)", "3,00 m A2 (14:24–14:25 WITA)\nUrutan jarak benar: P3 > P1 > P2"])
    ax.set_ylim(-79.0, -71.0)
    ax.set_ylabel("Truncated Mean RSSI ± 1 SD (dBm)")
    ax.legend(loc="upper right", frameon=True, facecolor="white")
    add_header_and_badge(
        fig,
        "Diagnostik 2-Titik Antena 2 pada Part Pengganti z_tag ≈ 0,25 m (Hari-2)",
        "Port 2 turun monoton -2,01 dB (-73,85 → -75,86 dBm) dan 3,00 m A2 menunjukkan urutan jarak fisik P3 > P1 > P2",
        "VERIFIKASI A2",
        COLOR_OK,
    )
    fig.subplots_adjust(top=0.86)
    save_fig(fig, out_path)


def plot_fhss_and_phase_audit(rows: list[RawRow], out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(11.8, 5.0))
    freqs = [r.freq_mhz for r in rows if r.freq_mhz is not None]
    uniq_f, counts = np.unique(freqs, return_counts=True)
    ax.bar(uniq_f, counts, width=0.38, color=COLOR_BLUE, alpha=0.85, edgecolor="#023e8a", lw=0.4)
    ax.axvspan(920.0, 923.0, color="#bbf7d0", alpha=0.35, label="Pita Regulasi KEPMEN KOMINFO 260/2024 (920–923 MHz)")
    ax.set_xlim(902.0, 928.0)
    ax.set_xlabel("Frekuensi Pembawa URA4 frequency_mhz (MHz)")
    ax.set_ylabel("Jumlah Observasi TAG #05")
    ax.legend(loc="upper right", frameon=True, facecolor="white")
    n_ph = sum(1 for r in rows if r.phase is not None)
    add_header_and_badge(
        fig,
        "Audit Spektrum FHSS (frequency_mhz) & Cakupan Fase Sesi Hari-2 (7 Desember 2026)",
        f"50 kanal aktif (902,750–927,250 MHz, 100% terisi = {fmt_int_id(len(freqs))} baris) | phase_angle = {fmt_int_id(n_ph)} ({fmt_id(100*n_ph/len(rows), 2)}%)",
        "MODE 8 / 50 KANAL",
        COLOR_BLUE,
    )
    fig.subplots_adjust(top=0.86)
    save_fig(fig, out_path)


def plot_eval2d_timeline(rows: list[RawRow], out_path: Path, single_port: int | None = None) -> None:
    fig, ax = plt.subplots(figsize=(13.4, 5.2))
    start_s, end_s = "2026-12-07 14:32:00", "2026-12-07 15:29:30"
    ordered = sorted(U_GRID_POINTS, key=lambda x: x[5])
    colors = ["#dbeafe", "#e0f2fe", "#fef3c7", "#fce7f3", "#ede9fe", "#dcfce7", "#ffedd5", "#f3e8ff", "#d1fae5"]
    for idx, (name, _, s, e, _, _, _) in enumerate(ordered):
        ax.axvspan(parse_ts(s), parse_ts(e), color=colors[idx % len(colors)], alpha=0.55)
        mid = datetime.fromtimestamp((parse_ts(s).timestamp() + parse_ts(e).timestamp()) / 2)
        ax.text(mid, -69.5, name, ha="center", va="top", fontsize=8.5, fontweight="bold", color="#1e293b")

    ports = [single_port] if single_port else [1, 2, 3]
    for p in ports:
        xs, ys = bin_series(rows, p, start_s, end_s, bin_sec=10)
        ax.plot(xs, ys, color=PORT_COLORS[p], lw=1.6, label=PORT_LABELS[p])

    ax.set_ylim(-80.0, -69.0)
    ax.set_xlim(parse_ts(start_s), parse_ts(end_s))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.set_xlabel("Waktu Pengamatan Evaluasi 2D (WITA)")
    ax.set_ylabel("Median RSSI per 10 Detik (dBm)")
    ax.legend(loc="lower left", ncol=len(ports), frameon=True, facecolor="white")
    title = (
        f"Timeline Evaluasi Grid 2D U01–U09 — {PORT_LABELS[single_port]}"
        if single_port
        else "Timeline Kronologis Evaluasi Grid 2D 3×3 (U01–U09) — 7 Desember 2026"
    )
    add_header_and_badge(
        fig,
        title,
        "Urutan lapangan: U07 → U08 → U09 → U06 → U03 → U02 → U01 → U04 → U05 (2,5–3 mnt/titik, z_tag ≈ 0,25 m)",
        "TAHAP 2B (9 TITIK)",
        COLOR_BLUE,
    )
    fig.subplots_adjust(top=0.86)
    save_fig(fig, out_path)


def plot_eval2d_boxplot(rows: list[RawRow], out_path: Path, single_port: int | None = None) -> None:
    fig, ax = plt.subplots(figsize=(13.0, 5.2))
    names = [g[0] for g in U_GRID_POINTS]
    if single_port:
        data = [filter_rssi(rows, s, e, single_port) for _, _, s, e, _, _, _ in U_GRID_POINTS]
        bp = ax.boxplot(data, patch_artist=True, showfliers=False, widths=0.52)
        for patch in bp["boxes"]:
            patch.set_facecolor(PORT_COLORS[single_port])
            patch.set_alpha(0.35)
            patch.set_edgecolor(PORT_COLORS[single_port])
            patch.set_linewidth(1.4)
        tms = [truncated_mean_ceil(d) for d in data]
        ax.plot(range(1, 10), tms, "o-", color=PORT_COLORS[single_port], lw=1.6, label=f"tmean20 {PORT_LABELS[single_port]}")
        for i, (d, tm) in enumerate(zip(data, tms), 1):
            ax.text(i, tm + 0.55, f"{fmt_id(tm, 2)}\n(n={len(d)})", ha="center", va="bottom", fontsize=7.6, fontweight="bold")
        ax.set_xticks(range(1, 10))
        ax.set_xticklabels(names)
        title = f"Boxplot Distribusi RSSI Grid 2D U01–U09 — {PORT_LABELS[single_port]}"
    else:
        pos_offsets = {1: -0.26, 2: 0.0, 3: 0.26}
        for p in (1, 2, 3):
            data = [filter_rssi(rows, s, e, p) for _, _, s, e, _, _, _ in U_GRID_POINTS]
            positions = [i + pos_offsets[p] for i in range(1, 10)]
            bp = ax.boxplot(data, positions=positions, widths=0.22, patch_artist=True, showfliers=False)
            for patch in bp["boxes"]:
                patch.set_facecolor(PORT_COLORS[p])
                patch.set_alpha(0.45)
                patch.set_edgecolor(PORT_COLORS[p])
            tms = [truncated_mean_ceil(d) for d in data]
            ax.scatter(positions, tms, color=PORT_COLORS[p], s=26, zorder=5, label=PORT_LABELS[p])
        ax.set_xticks(range(1, 10))
        ax.set_xticklabels(names)
        title = "Distribusi RSSI 3-Port Seluruh Grid 2D U01–U09 (Kompresi Antar-Port < 0,7 dB)"

    ax.set_ylim(-80.0, -69.5)
    ax.set_ylabel("RSSI TAG #05 (dBm)")
    ax.legend(loc="lower left", ncol=3, frameon=True, facecolor="white")
    add_header_and_badge(
        fig,
        title,
        "Penyesuaian yaw per-titik pada part 0,25 m menyamakan RSSI ketiga port di hampir seluruh titik grid",
        "EVALUASI 2D U01–U09",
        COLOR_BLUE,
    )
    fig.subplots_adjust(top=0.86)
    save_fig(fig, out_path)


def draw_bay_base(ax: plt.Axes) -> None:
    tri = [ANCHORS_2D[1], ANCHORS_2D[2], ANCHORS_2D[3], ANCHORS_2D[1]]
    ax.fill([p[0] for p in tri], [p[1] for p in tri], color="#dbeafe", alpha=0.22, zorder=1)
    ax.plot([p[0] for p in tri], [p[1] for p in tri], "k--", lw=1.0, alpha=0.55, label="Segitiga Antena (L = 3,000 m)")
    box = [(1.10, 3.70), (3.30, 3.70), (3.30, 5.90), (1.10, 5.90), (1.10, 3.70)]
    ax.plot([p[0] for p in box], [p[1] for p in box], color="#94a3b8", ls=":", lw=1.0)
    for p, (ax_x, ax_y) in ANCHORS_2D.items():
        ax.scatter([ax_x], [ax_y], s=85, marker="^", color=PORT_COLORS[p], edgecolor="black", lw=0.85, zorder=8)
        dy = -0.22 if p == 1 else 0.19
        tx, ha = (0.34, "left") if p in (1, 2) else (4.06, "right")
        ax.text(tx, ax_y + dy, f"A{p} ({fmt_id(ax_x)}; {fmt_id(ax_y)})", ha=ha, va="center", fontsize=6.6, fontweight="bold", color=PORT_COLORS[p])
    ax.set_xlim(0.20, 4.20)
    ax.set_ylim(2.85, 6.85)
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel("Koordinat Lokal X (m)", fontsize=8.4)
    ax.set_ylabel("Koordinat Lokal Y (m)", fontsize=8.4)
    ax.tick_params(labelsize=7.6)


def plot_eval2d_vector_map(stats: dict, out_path: Path, single_model: str | None = None) -> None:
    fig = plt.figure(figsize=MAP_FIGSIZE)
    ax = fig.add_axes([0.072, 0.135, 0.365, 0.720])
    ax_side = fig.add_axes([0.460, 0.055, 0.522, 0.805])
    ax_side.axis("off")

    draw_bay_base(ax)
    keys = [single_model] if single_model else ["a2cal", "per_anchor_4pt", "1arah_n2", "backscatter_g4"]
    markers = {"a2cal": "o", "per_anchor_4pt": "s", "1arah_n2": "^", "backscatter_g4": "D"}

    label_offsets = {
        "U05": (0.15, 0.13, "left", "bottom"),
        "U08": (0.00, -0.15, "center", "top"),
    }
    for idx_g, g in enumerate(stats["grid"]):
        gx, gy = g["gt"]
        ax.scatter([gx], [gy], s=48, color="#111827", zorder=6, label="Ground Truth U01–U09" if idx_g == 0 else None)
        dx, dy, ha_lbl, va_lbl = label_offsets.get(g["name"], (0.08, 0.08, "left", "bottom"))
        ax.text(
            gx + dx, gy + dy, g["name"],
            ha=ha_lbl, va=va_lbl, fontsize=6.8, fontweight="bold", color="#111827",
            bbox=dict(boxstyle="round,pad=0.08", facecolor="white", edgecolor="none", alpha=0.85),
            zorder=11,
        )

    summary_lines = ["RINGKASAN GALAT 9 TITIK (U01–U09, Δh = 1,20 m)"]
    for k in keys:
        errs = [g["models"][k]["err"] for g in stats["grid"]]
        mae = float(np.mean(errs))
        rmse = math.sqrt(float(np.mean(np.square(errs))))
        cl = sum(sum(1 for c in g["models"][k]["clamped"] if c) for g in stats["grid"])
        summary_lines.append(f"• {MODEL_LABELS_2D[k]}")
        summary_lines.append(f"  MAE={fmt_id(mae, 3)} m | RMSE={fmt_id(rmse, 3)} m | clamp={cl}/27")
        for idx, g in enumerate(stats["grid"]):
            gx, gy = g["gt"]
            ex, ey = g["models"][k]["est"]
            ax.annotate(
                "",
                xy=(ex, ey),
                xytext=(gx, gy),
                arrowprops=dict(arrowstyle="->", color=MODEL_COLORS[k], lw=1.15, alpha=0.78),
                zorder=4,
            )
            ax.scatter(
                [ex],
                [ey],
                s=34,
                marker=markers[k],
                color=MODEL_COLORS[k],
                edgecolor="white",
                lw=0.6,
                zorder=7,
                label=f"{MODEL_LABELS_2D[k]} (MAE {fmt_id(mae, 2)} m)" if idx == 0 else None,
            )

    card_bg = mpatches.FancyBboxPatch(
        (0.01, 0.01), 0.98, 0.98,
        boxstyle="round,pad=0.018,rounding_size=0.025",
        facecolor="#f8fafc", edgecolor="#cbd5e1", lw=1.0,
        transform=ax_side.transAxes,
    )
    ax_side.add_patch(card_bg)
    handles, labels = ax.get_legend_handles_labels()
    ax_side.legend(
        handles, labels,
        loc="upper left", bbox_to_anchor=(0.03, 0.97),
        frameon=True, facecolor="white", edgecolor="#e2e8f0",
        fontsize=6.9, handlelength=1.8, labelspacing=0.35,
    )
    ax_side.text(
        0.04, 0.50, summary_lines[0],
        transform=ax_side.transAxes, ha="left", va="top",
        fontsize=7.2, fontweight="bold", color="#1e3a8a",
    )
    ax_side.text(
        0.04, 0.44, "\n".join(summary_lines[1:]),
        transform=ax_side.transAxes, ha="left", va="top",
        fontsize=6.4, fontfamily="DejaVu Sans Mono", color="#0f172a", linespacing=1.24,
    )
    ax_side.text(
        0.04, 0.04,
        "Catatan: Estimasi seluruh model mengumpul di pusat (2,20; 4,80) akibat\nkompresi ΔRSSI antar-port < 0,7 dB pasca-penyesuaian yaw part 0,25 m.",
        transform=ax_side.transAxes, ha="left", va="bottom",
        fontsize=6.3, color="#334155",
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#fffbeb", edgecolor="#d97706", lw=0.8),
    )

    title = (
        f"Peta Vektor Galat 2D U01–U09 — {MODEL_LABELS_2D[single_model]}"
        if single_model
        else "Peta Vektor Galat 2D Agregat U01–U09 (Fenomena Kolaps Sentroid)"
    )
    add_compact_map_header(
        fig,
        title,
        "Evaluasi offline 9 titik grid (7 Des 2026, Δh = 1,20 m) | Bidang pandang seragam 4,00 × 4,00 m",
        single_model.upper() if single_model else "MULTI-MODEL 2D",
        MODEL_COLORS[single_model] if single_model else COLOR_BLUE,
    )
    save_map_fig(fig, out_path)


def plot_eval2d_error_bars(stats: dict, out_path: Path, single_model: str | None = None) -> None:
    fig, ax = plt.subplots(figsize=(12.4, 5.4))
    names = [g["name"] for g in stats["grid"]]
    x = np.arange(len(names))
    keys = [single_model] if single_model else ["a2cal", "per_anchor_4pt", "1arah_n2", "backscatter_g4"]
    width = 0.55 if single_model else 0.19

    for idx, k in enumerate(keys):
        errs = [g["models"][k]["err"] for g in stats["grid"]]
        mae = float(np.mean(errs))
        rmse = math.sqrt(float(np.mean(np.square(errs))))
        offset = 0.0 if single_model else (idx - 1.5) * width
        bars = ax.bar(
            x + offset,
            errs,
            width,
            color=MODEL_COLORS[k],
            alpha=0.88,
            label=f"{MODEL_LABELS_2D[k]} | MAE={fmt_id(mae, 3)} m, RMSE={fmt_id(rmse, 3)} m",
        )
        if single_model:
            for b, v in zip(bars, errs):
                ax.text(b.get_x() + b.get_width() / 2, v + 0.04, f"{fmt_id(v, 2)} m", ha="center", va="bottom", fontsize=8.4, fontweight="bold")
            ax.axhline(mae, color=MODEL_COLORS[k], ls="--", lw=1.4, label=f"MAE = {fmt_id(mae, 3)} m")

    ax.set_xticks(x)
    ax.set_xticklabels([f"{g['name']}\n({g['zone']})" for g in stats["grid"]])
    ax.set_ylim(0.0, 2.65)
    ax.set_ylabel("Galat Euklidean 2D e_k (m)")
    ax.legend(loc="upper right", frameon=True, facecolor="white", fontsize=8.3)
    note = "Catatan: Per-Jangkar A3 6-pt (n₃ = 0,386) mengalami divergensi ekstrem MAE = 8,077 m (maks 22,97 m di U09) sehingga dipisah."
    fig.text(0.015, 0.01, note, fontsize=8.2, color=COLOR_WARN, style="italic")
    title = (
        f"Galat Euklidean 2D Per-Titik U01–U09 — {MODEL_LABELS_2D[single_model]}"
        if single_model
        else "Perbandingan Galat Euklidean 2D U01–U09 Across Model Propagasi (Hari-2)"
    )
    add_header_and_badge(
        fig,
        title,
        "Evaluasi 9 titik grid U01–U09 (Δh = 1,20 m, Truncated Mean α = 0,20) | Model 4-pt vs. A2Cal vs. Dual Baseline",
        single_model.upper() if single_model else "AKURASI 2D",
        MODEL_COLORS[single_model] if single_model else COLOR_BLUE,
    )
    fig.subplots_adjust(top=0.86, bottom=0.14)
    save_fig(fig, out_path)


def plot_repeatability_and_fallback(stats: dict, out_path: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.6, 5.2))
    names = [g["name"] for g in stats["grid"]]
    x = np.arange(len(names))

    # Left: Repeatability s_xy (Truncated Mean vs Raw-RSSI)
    w = 0.36
    ax1.bar(x - w / 2, [g["tm_sxy"] for g in stats["grid"]], w, color=COLOR_OK, alpha=0.88, label="Truncated Mean (α = 0,20)")
    ax1.bar(x + w / 2, [g["raw_sxy"] for g in stats["grid"]], w, color="#6c757d", alpha=0.82, label="Raw-RSSI LLS (Tanpa Filter)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(names)
    ax1.set_ylabel("Presisi Pengulangan 2D s_xy (m)")
    ax1.set_title("Presisi Pengulangan Jendela 2,5 dtk (A2Cal)")
    ax1.legend(loc="upper left", frameon=True, facecolor="white")

    # Right: Fallback governance rates
    insuff_pct = [100.0 * g["win_insuff"] / max(1, g["win_valid"] + g["win_insuff"]) for g in stats["grid"]]
    anom_pct = [100.0 * g["win_anom"] / max(1, g["win_valid"]) for g in stats["grid"]]
    ax2.bar(x - w / 2, insuff_pct, w, color="#f59e0b", alpha=0.9, label="INSUFFICIENT_OBSERVATION (M < 5)")
    ax2.bar(x + w / 2, anom_pct, w, color=COLOR_WARN, alpha=0.88, label="ANOMALOUS_GEOMETRY (√f > 2,5 m)")
    ax2.set_xticks(x)
    ax2.set_xticklabels(names)
    ax2.set_ylim(0, 105)
    ax2.set_ylabel("Persentase Jendela 2,5 dtk (%)")
    ax2.set_title("Laju Pemicuan Fallback Status TERTAHAN")
    ax2.legend(loc="upper right", frameon=True, facecolor="white")

    add_header_and_badge(
        fig,
        "Presisi Pengulangan (s_xy) & Tata Kelola Fallback TERTAHAN Grid U01–U09",
        "Jendela geser 2,5 dtk (M_min = 5, ε_max = 2,5 m) | U09 mengalami 81,4% insufficient; U04/U07/U08 memicu anomali geometri",
        "PRESISI & FALLBACK",
        COLOR_BLUE,
    )
    fig.subplots_adjust(top=0.83)
    save_fig(fig, out_path)


def plot_convex_hull_and_clamping(stats: dict, out_path: Path) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 5.1))
    zones = ["inside", "boundary", "outside"]
    zone_lbls = ["Inside Hull\n(U01, U02, U04)", "Boundary\n(U03, U05, U07)", "Outside Hull\n(U06, U08, U09)"]
    mkeys = ["a2cal", "per_anchor_4pt", "1arah_n2", "backscatter_g4"]
    x = np.arange(len(zones))
    w = 0.19

    for idx, k in enumerate(mkeys):
        vals = [float(np.mean([g["models"][k]["err"] for g in stats["grid"] if g["zone"] == z])) for z in zones]
        ax1.bar(x + (idx - 1.5) * w, vals, w, color=MODEL_COLORS[k], alpha=0.88, label=MODEL_LABELS_2D[k])
    ax1.set_xticks(x)
    ax1.set_xticklabels(zone_lbls)
    ax1.set_ylim(0, 2.0)
    ax1.set_ylabel("MAE 2D per Zona (m)")
    ax1.set_title("Segmentasi Galat Inside vs. Boundary vs. Outside Hull")
    ax1.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="white")

    # Right: Clamping rate across all 5 models (out of 27 port-point evaluations)
    all_m = ["a2cal", "per_anchor_4pt", "per_anchor_6pt", "1arah_n2", "backscatter_g4"]
    all_lbls = ["A2Cal\n(n=1,021)", "Per-Jangkar\n(A3 4-pt)", "Per-Jangkar\n(A3 6-pt)", "1-Arah\n(n=2,0)", "Backscatter\n(γ=4,0)"]
    all_cols = [MODEL_COLORS["a2cal"], MODEL_COLORS["per_anchor_4pt"], COLOR_WARN, MODEL_COLORS["1arah_n2"], MODEL_COLORS["backscatter_g4"]]
    cl_counts = [sum(sum(1 for c in g["models"][k]["clamped"] if c) for g in stats["grid"]) for k in all_m]
    cl_pct = [100.0 * c / 27.0 for c in cl_counts]
    bars = ax2.bar(range(len(all_m)), cl_pct, color=all_cols, alpha=0.88, width=0.56)
    for b, c, p in zip(bars, cl_counts, cl_pct):
        ax2.text(b.get_x() + b.get_width() / 2, p + 1.5, f"{c}/27\n({fmt_id(p, 1)}%)", ha="center", va="bottom", fontsize=8.2, fontweight="bold")
    ax2.set_xticks(range(len(all_m)))
    ax2.set_xticklabels(all_lbls, fontsize=8.3)
    ax2.set_ylim(0, 75)
    ax2.set_ylabel("Laju Clamping 3D → 2D (%)")
    ax2.set_title("Laju Clamping Proyeksi 3D (d̂₃D < Δh = 1,20 m)")

    add_header_and_badge(
        fig,
        "Segmentasi Convex Hull & Laju Clamping Proyeksi 3D-ke-2D (U01–U09)",
        "Backscatter γ = 4,0 memicu clamping 16/27 (59,3%) sehingga memaksa estimasi jatuh tepat ke pusat (2,20; 4,80)",
        "HULL & CLAMPING",
        COLOR_BLUE,
    )
    fig.subplots_adjust(top=0.83)
    save_fig(fig, out_path)


# ---------------------------------------------------------------------------
# Plotting — Per-Test-Point 2D Trilateration Maps (9 combined + 36 per-model)
# ---------------------------------------------------------------------------
def plot_single_point_map(g: dict, out_path: Path, single_model: str | None = None) -> None:
    fig = plt.figure(figsize=MAP_FIGSIZE)
    ax = fig.add_axes([0.072, 0.135, 0.365, 0.720])
    ax_side = fig.add_axes([0.460, 0.055, 0.522, 0.805])
    ax_side.axis("off")

    draw_bay_base(ax)

    gx, gy = g["gt"]
    ax.scatter([gx], [gy], s=85, marker="*", color="#111827", zorder=9, label=f"Ground Truth {g['name']} ({fmt_id(gx)}; {fmt_id(gy)})")

    circle_model = single_model if single_model else "a2cal"
    m_c = g["models"][circle_model]
    for p in (1, 2, 3):
        ax_x, ax_y = ANCHORS_2D[p]
        rad = m_c["dxy"][p - 1]
        is_cl = m_c["clamped"][p - 1]
        if rad > 0.02:
            circ = mpatches.Circle((ax_x, ax_y), rad, fill=False, edgecolor=PORT_COLORS[p], ls="--" if not is_cl else ":", lw=1.2, alpha=0.70, clip_on=True)
            ax.add_patch(circ)
        else:
            ax.scatter([ax_x], [ax_y], s=160, facecolors="none", edgecolors=PORT_COLORS[p], lw=1.6, ls=":", zorder=7)

    keys = [single_model] if single_model else ["a2cal", "per_anchor_4pt", "1arah_n2", "backscatter_g4"]
    markers = {"a2cal": "o", "per_anchor_4pt": "s", "1arah_n2": "^", "backscatter_g4": "D"}
    for k in keys:
        ex, ey = g["models"][k]["est"]
        err = g["models"][k]["err"]
        ax.annotate("", xy=(ex, ey), xytext=(gx, gy), arrowprops=dict(arrowstyle="->", color=MODEL_COLORS[k], lw=1.4), zorder=8)
        ax.scatter(
            [ex],
            [ey],
            s=58,
            marker=markers[k],
            color=MODEL_COLORS[k],
            edgecolor="white",
            lw=0.7,
            zorder=10,
            label=f"{MODEL_LABELS_2D[k]}: e = {fmt_id(err)} m",
        )

    card_bg = mpatches.FancyBboxPatch(
        (0.01, 0.01), 0.98, 0.98,
        boxstyle="round,pad=0.018,rounding_size=0.025",
        facecolor="#f8fafc", edgecolor="#cbd5e1", lw=1.0,
        transform=ax_side.transAxes,
    )
    ax_side.add_patch(card_bg)
    handles, labels = ax.get_legend_handles_labels()
    ax_side.legend(
        handles, labels,
        loc="upper left", bbox_to_anchor=(0.03, 0.97),
        frameon=True, facecolor="white", edgecolor="#e2e8f0",
        fontsize=6.7, handlelength=1.7, labelspacing=0.30,
    )

    sec1 = [
        f"1. TELEMETRI & KONDISI TITIK {g['name']}",
        f"• Zona / Urutan : {g['zone']} (#{g['order']}) | {g['start'][11:]}–{g['end'][11:]} WITA",
        f"• Orientasi Tag : {g['orient']}",
        f"• Reads P1/2/3  : {g['n'][1]} / {g['n'][2]} / {g['n'][3]}",
        f"• tmean20 (dBm) : {fmt_id(g['tm'][1])} / {fmt_id(g['tm'][2])} / {fmt_id(g['tm'][3])}",
        f"• Presisi s_xy  : {fmt_id(g['tm_sxy'], 3)} m (2,5 dtk A2Cal; anom {g['win_anom']}/{g['win_valid']})",
    ]
    sec2 = [f"2. INVERSI d̂_xy ({MODEL_LABELS_2D[circle_model]}) & ESTIMASI"]
    for p in (1, 2, 3):
        st = "CLAMP 0,00" if m_c["clamped"][p - 1] else f"{fmt_id(m_c['dxy'][p - 1])} m"
        sec2.append(f"• P{p}: d̂_3D={fmt_id(m_c['d3d'][p - 1])} m → d̂_xy={st}")
    for k in keys:
        ex, ey = g["models"][k]["est"]
        sec2.append(f"• {k:14s}: ({fmt_id(ex)}; {fmt_id(ey)}) | e={fmt_id(g['models'][k]['err'])} m")

    ax_side.text(0.04, 0.56, sec1[0], transform=ax_side.transAxes, ha="left", va="top", fontsize=7.0, fontweight="bold", color="#1e3a8a")
    ax_side.text(0.04, 0.505, "\n".join(sec1[1:]), transform=ax_side.transAxes, ha="left", va="top", fontsize=6.2, fontfamily="DejaVu Sans Mono", color="#0f172a", linespacing=1.22)
    ax_side.text(0.04, 0.28, sec2[0], transform=ax_side.transAxes, ha="left", va="top", fontsize=7.0, fontweight="bold", color="#1e3a8a")
    ax_side.text(0.04, 0.225, "\n".join(sec2[1:]), transform=ax_side.transAxes, ha="left", va="top", fontsize=6.1, fontfamily="DejaVu Sans Mono", color="#0f172a", linespacing=1.18)

    title = (
        f"Peta Trilaterasi 2D {g['name']} — {MODEL_LABELS_2D[single_model]}"
        if single_model
        else f"Peta Trilaterasi 2D Titik Uji {g['name']} ({fmt_id(gx)}; {fmt_id(gy)})"
    )
    add_compact_map_header(
        fig,
        title,
        f"Lingkaran jarak d̂_xy model {MODEL_LABELS_2D[circle_model]} | Δh = 1,20 m (z_tag ≈ 0,25 m)",
        f"{g['name']} ({g['zone'].upper()})",
        MODEL_COLORS[single_model] if single_model else COLOR_BLUE,
    )
    save_map_fig(fig, out_path)


# ---------------------------------------------------------------------------
# Orchestrators
# ---------------------------------------------------------------------------
def generate_per_port(rows: list[RawRow]) -> list[Path]:
    out: list[Path] = []
    for p in (1, 2, 3):
        slug = PORT_SLUGS[p]
        p1 = PER_PORT_DIR / f"tahap2_hari2_20261207_full_timeline_rssi_{slug}.png"
        plot_full_session_timeline(rows, p1, single_port=p)
        out.append(p1)

        p2 = PER_PORT_DIR / f"eval2d_grid_timeline_rssi_{slug}.png"
        plot_eval2d_timeline(rows, p2, single_port=p)
        out.append(p2)

        p3 = PER_PORT_DIR / f"eval2d_grid_rssi_boxplot_{slug}.png"
        plot_eval2d_boxplot(rows, p3, single_port=p)
        out.append(p3)
    return out


def generate_per_test_point(stats: dict) -> list[Path]:
    out: list[Path] = []
    for g in stats["grid"]:
        p = PER_POINT_DIR / f"eval2d_{g['name'].lower()}_2d_trilateration_map.png"
        plot_single_point_map(g, p, single_model=None)
        out.append(p)
    return out


def generate_per_model(stats: dict) -> list[Path]:
    out: list[Path] = []
    m2d = ["a2cal", "per_anchor_4pt", "1arah_n2", "backscatter_g4"]
    for g in stats["grid"]:
        for m in m2d:
            p = PER_MODEL_DIR / f"eval2d_{g['name'].lower()}_2d_trilateration_map_{m}.png"
            plot_single_point_map(g, p, single_model=m)
            out.append(p)
    for m in m2d:
        p_vec = PER_MODEL_DIR / f"eval2d_grid_2d_vector_map_{m}.png"
        plot_eval2d_vector_map(stats, p_vec, single_model=m)
        out.append(p_vec)

        p_err = PER_MODEL_DIR / f"eval2d_grid_error_comparison_{m}.png"
        plot_eval2d_error_bars(stats, p_err, single_model=m)
        out.append(p_err)

    m1d = ["a3_4pt", "a3_6pt", "1arah_n2", "backscatter_g4"]
    for m in m1d:
        p_reg = PER_MODEL_DIR / f"a3_day2_ldpl_3d_regression_{m}.png"
        plot_a3_ldpl_regression(stats, p_reg, single_model=m)
        out.append(p_reg)

        p_prd = PER_MODEL_DIR / f"a3_day2_1d_distance_prediction_test_{m}.png"
        plot_a3_1d_prediction(stats, p_prd, single_model=m)
        out.append(p_prd)
    return out


def generate_root_charts(rows: list[RawRow], stats: dict) -> list[Path]:
    out: list[Path] = []
    tasks = [
        (CHARTS_DIR / "tahap2_hari2_20261207_full_timeline_rssi.png", lambda p: plot_full_session_timeline(rows, p)),
        (CHARTS_DIR / "a3_day2_full_timeline_rssi.png", lambda p: plot_a3_timeline(rows, p)),
        (CHARTS_DIR / "a3_day2_rssi_boxplot_and_trimming.png", lambda p: plot_a3_boxplot(rows, p)),
        (CHARTS_DIR / "a3_day2_ldpl_3d_regression.png", lambda p: plot_a3_ldpl_regression(stats, p)),
        (CHARTS_DIR / "a3_day2_1d_distance_prediction_test.png", lambda p: plot_a3_1d_prediction(stats, p)),
        (CHARTS_DIR / "a2_day2_diagnostic_timeline_and_boxplot.png", lambda p: plot_a2_day2_diagnostic(rows, stats, p)),
        (CHARTS_DIR / "a3_day2_fhss_frequency_and_phase_audit.png", lambda p: plot_fhss_and_phase_audit(rows, p)),
        (CHARTS_DIR / "eval2d_grid_timeline_rssi.png", lambda p: plot_eval2d_timeline(rows, p)),
        (CHARTS_DIR / "eval2d_grid_rssi_boxplot.png", lambda p: plot_eval2d_boxplot(rows, p)),
        (CHARTS_DIR / "eval2d_grid_2d_vector_map.png", lambda p: plot_eval2d_vector_map(stats, p)),
        (CHARTS_DIR / "eval2d_grid_error_comparison.png", lambda p: plot_eval2d_error_bars(stats, p)),
        (CHARTS_DIR / "eval2d_grid_repeatability_and_fallback.png", lambda p: plot_repeatability_and_fallback(stats, p)),
        (CHARTS_DIR / "eval2d_grid_convex_hull_and_clamping.png", lambda p: plot_convex_hull_and_clamping(stats, p)),
    ]
    for path, fn in tasks:
        fn(path)
        out.append(path)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate 83 full-parity Day-2 (2026-12-07) separated PNG charts.")
    parser.add_argument("--verify-stats", action="store_true", help="Print and assert numerical parity against reports.")
    parser.add_argument("--per-port-only", action="store_true", help="Generate only the 9 per-port PNGs.")
    parser.add_argument("--per-test-point-only", action="store_true", help="Generate only the 9 per-test-point PNGs.")
    parser.add_argument("--per-model-only", action="store_true", help="Generate only the 52 per-model PNGs.")
    args = parser.parse_args()

    configure_mpl()
    rows = load_day2_rows(DAY2_TAG05_CSV)
    stats = compute_day2_analytics(rows)
    if args.verify_stats:
        verify_statistics(stats)

    outputs: list[Path] = []
    if args.per_port_only:
        outputs.extend(generate_per_port(rows))
    elif args.per_test_point_only:
        outputs.extend(generate_per_test_point(stats))
    elif args.per_model_only:
        outputs.extend(generate_per_model(stats))
    else:
        outputs.extend(generate_root_charts(rows, stats))
        outputs.extend(generate_per_port(rows))
        outputs.extend(generate_per_test_point(stats))
        outputs.extend(generate_per_model(stats))

    print(f"Generated {len(outputs)} Day-2 separated PNG charts under {CHARTS_DIR.relative_to(CAMPAIGN_DIR)}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
