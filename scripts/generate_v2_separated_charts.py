#!/usr/bin/env python3
"""Generate separated (1 chart = 1 topic & 1 chart = 1 antenna/port) analytical PNG charts for Campaign 02 (Revised Setup v2).

Produces 50 PNG charts total:
- 17 single-axes topic charts under campaigns/02-revised-v2/charts/stage2-day1/
-  9 single-port charts under campaigns/02-revised-v2/charts/stage2-day1/per-port/
-  6 single-axes topic charts under campaigns/02-revised-v2/charts/stage1-analytics/
- 18 single-port charts under campaigns/02-revised-v2/charts/stage1-analytics/per-port/

Preserves all existing immutable CSVs and legacy multi-panel PNGs untouched.
Dependencies: Python standard library + numpy + matplotlib (zero pandas).
Run with:
  <external-workspace>/repository/traceability-inference-server/.venv/bin/python \
    <external-workspace>/field-documentation/scripts/generate_v2_separated_charts.py --verify-stats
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
# Paths & Physical Setup v2 Constants
# ---------------------------------------------------------------------------
FIELD_ROOT = Path(__file__).resolve().parent.parent
CAMPAIGN_DIR = FIELD_ROOT / "campaigns" / "02-revised-v2"
DATASETS_DIR = CAMPAIGN_DIR / "datasets"
CHARTS_STAGE1_DIR = CAMPAIGN_DIR / "charts" / "stage1-analytics"
CHARTS_STAGE1_PER_PORT_DIR = CHARTS_STAGE1_DIR / "per-port"
CHARTS_STAGE2_DIR = CAMPAIGN_DIR / "charts" / "stage2-day1"
CHARTS_STAGE2_PER_PORT_DIR = CHARTS_STAGE2_DIR / "per-port"

TAG05_EPC = "E280689400004035E34544F1"
DELTA_H_STAGE2 = 1.25  # z_ant = 1.45 m, z_tag = 0.20 m
DELTA_H_STAGE1 = 1.15  # z_ant = 1.45 m, z_tag = 0.30 m
ANCHORS_2D = {
    1: (0.70, 3.30),
    2: (0.70, 6.30),
    3: (3.70, 6.30),
}

PORT_COLORS = {
    1: "#1f77b4",  # Blue (A1 / Port 1)
    2: "#d62728",  # Red  (A2 / Port 2)
    3: "#2ca02c",  # Green (A3 / Port 3)
}
PORT_LABELS = {
    1: "Port 1 (A1)",
    2: "Port 2 (A2)",
    3: "Port 3 (A3)",
}
COLOR_BASELINE_1WAY = "#ff7f0e"  # Orange
COLOR_BASELINE_2WAY = "#7b2cbf"  # Purple
COLOR_WARN = "#c1121f"
COLOR_OK = "#1b7f3b"
COLOR_NEUTRAL = "#495057"

DPI = 180


def fmt_id(val: float, dec: int = 2) -> str:
    """Format float using Indonesian decimal comma."""
    return f"{val:.{dec}f}".replace(".", ",")


def fmt_int_id(val: int) -> str:
    """Format integer with Indonesian thousand dot."""
    return f"{val:,}".replace(",", ".")


def parse_ts(s: str) -> datetime:
    return datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S")


def truncated_mean_ceil(values: Iterable[float], alpha: float = 0.20) -> float:
    """Canonical Stage-2 Truncated Mean using k = ceil(alpha * n) per tail."""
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


def fit_3d_ldpl(d_xy_list: list[float], rssi_list: list[float], delta_h: float = DELTA_H_STAGE2) -> OlsResult:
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
    rssi: float, rssi0: float, n_exp: float, delta_h: float = DELTA_H_STAGE2
) -> tuple[float, float, bool]:
    """Return (d_xy_est, d_3d_est, clamped)."""
    d3d = 10.0 ** ((rssi0 - rssi) / (10.0 * n_exp))
    clamped = d3d < delta_h
    d_xy = math.sqrt(max(0.0, d3d * d3d - delta_h * delta_h))
    return d_xy, d3d, clamped


def solve_2d_lls(d_xy_by_port: tuple[float, float, float]) -> tuple[float, float]:
    """Linear Least Squares trilateration (Jo & Kim, 2018) with anchor 1 as reference."""
    x1, y1 = ANCHORS_2D[1]
    r1 = d_xy_by_port[0]
    a_rows = []
    b_rows = []
    for port_idx, ri in [(2, d_xy_by_port[1]), (3, d_xy_by_port[2])]:
        xi, yi = ANCHORS_2D[port_idx]
        a_rows.append([2.0 * (xi - x1), 2.0 * (yi - y1)])
        b_rows.append(r1**2 - ri**2 + xi**2 - x1**2 + yi**2 - y1**2)
    sol, *_ = np.linalg.lstsq(np.asarray(a_rows, float), np.asarray(b_rows, float), rcond=None)
    return float(sol[0]), float(sol[1])


def configure_mpl() -> None:
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10.5,
            "axes.titlesize": 12.5,
            "axes.titleweight": "bold",
            "axes.labelsize": 11,
            "axes.labelweight": "bold",
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
            "legend.fontsize": 9.2,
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
    fig: plt.Figure,
    title: str,
    subtitle: str,
    badge_text: str,
    badge_bg: str,
    badge_fg: str = "white",
) -> None:
    fig.suptitle(title, fontsize=13, fontweight="bold", x=0.015, y=0.985, ha="left", va="top")
    fig.text(0.015, 0.935, subtitle, fontsize=9.5, color="#495057", ha="left", va="top")
    fig.text(
        0.985,
        0.975,
        f"  {badge_text}  ",
        fontsize=8.8,
        fontweight="bold",
        color=badge_fg,
        ha="right",
        va="top",
        bbox=dict(boxstyle="round,pad=0.32", facecolor=badge_bg, edgecolor="none"),
    )


def save_fig(fig: plt.Figure, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI, bbox_inches="tight", pad_inches=0.22)
    plt.close(fig)


# ---------------------------------------------------------------------------
# CSV Loading & Binning Helpers
# ---------------------------------------------------------------------------
def load_csv_rows(csv_path: Path, ts_col: str, epc_filter: str | None = None) -> list[tuple[str, datetime, int, float, str]]:
    """Return list of (ts_str, dt, port, rssi, epc)."""
    rows: list[tuple[str, datetime, int, float, str]] = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            epc = r["epc"].strip()
            if epc_filter is not None and epc != epc_filter:
                continue
            ts_str = r[ts_col].strip()[:19]
            rows.append((ts_str, parse_ts(ts_str), int(r["antenna_port"]), float(r["rssi_dbm"]), epc))
    return rows


def filter_window(
    rows: list[tuple[str, datetime, int, float, str]],
    start_s: str,
    end_s: str,
    port: int | None = None,
) -> list[float]:
    return [r[3] for r in rows if start_s <= r[0] <= end_s and (port is None or r[2] == port)]


def bin_series(
    rows: list[tuple[str, datetime, int, float, str]],
    port: int,
    start_s: str,
    end_s: str,
    bin_sec: int = 5,
) -> tuple[list[datetime], list[float]]:
    """Aggregate raw RSSI into time bins (median per bin) with NaN gaps for discontinuities."""
    t0 = parse_ts(start_s)
    buckets: dict[int, list[float]] = {}
    for ts_s, dt, p, rssi, _ in rows:
        if p != port or not (start_s <= ts_s <= end_s):
            continue
        idx = int((dt - t0).total_seconds() // bin_sec)
        buckets.setdefault(idx, []).append(rssi)
    if not buckets:
        return [], []
    keys = sorted(buckets.keys())
    xs: list[datetime] = []
    ys: list[float] = []
    prev_k: int | None = None
    for k in keys:
        dt_bin = datetime.fromtimestamp(t0.timestamp() + (k + 0.5) * bin_sec)
        if prev_k is not None and (k - prev_k) > max(2, int(20 / bin_sec)):
            xs.append(datetime.fromtimestamp(t0.timestamp() + (prev_k + 1) * bin_sec))
            ys.append(float("nan"))
        xs.append(dt_bin)
        ys.append(float(np.median(buckets[k])))
        prev_k = k
    return xs, ys


# ---------------------------------------------------------------------------
# Stage 2 Day-1 Definitions (4 Dec 2026)
# ---------------------------------------------------------------------------
A1_CLEAN_WINDOWS = [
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
A1_MOVER_EXCLUDED = [
    ("1,00 m\n+Mover", "2026-12-04 13:55:00", "2026-12-04 13:55:30"),
    ("1,00 m\nBersih Awal", "2026-12-04 13:56:15", "2026-12-04 13:57:15"),
    ("1,25 m\n+Mover", "2026-12-04 14:04:00", "2026-12-04 14:04:30"),
    ("2,00 m\n+Mover", "2026-12-04 14:19:45", "2026-12-04 14:21:00"),
]

A3_DIAG_WINDOWS = [
    (1.00, "2026-12-04 14:50:00", "2026-12-04 14:51:30"),
    (1.25, "2026-12-04 14:53:15", "2026-12-04 14:56:30"),
    (1.50, "2026-12-04 14:57:30", "2026-12-04 14:59:45"),
    (1.75, "2026-12-04 15:02:15", "2026-12-04 15:03:30"),
    (2.00, "2026-12-04 15:04:30", "2026-12-04 15:06:15"),
    (2.25, "2026-12-04 15:08:00", "2026-12-04 15:09:30"),
    (2.50, "2026-12-04 15:11:45", "2026-12-04 15:12:30"),
    (2.75, "2026-12-04 15:13:15", "2026-12-04 15:14:45"),
    (3.00, "2026-12-04 15:17:00", "2026-12-04 15:18:45"),
    (3.25, "2026-12-04 15:20:45", "2026-12-04 15:22:00"),
    (3.50, "2026-12-04 15:23:45", "2026-12-04 15:25:10"),
]
A3_YAW_STAGES = [
    ("1. Tahan Diam 3,50 m\n(15:29:00–15:31:20)", "2026-12-04 15:29:00", "2026-12-04 15:31:20"),
    ("2. Putar Yaw TAG #05\n(15:35:00–15:36:00)", "2026-12-04 15:35:00", "2026-12-04 15:36:00"),
    ("3. Stabilisasi Akhir\n(15:43:30–15:46:00)", "2026-12-04 15:43:30", "2026-12-04 15:46:00"),
]

A2_CLEAN_WINDOWS = [
    (1.00, "2026-12-04 16:19:45", "2026-12-04 16:21:15"),
    (1.50, "2026-12-04 16:23:15", "2026-12-04 16:24:30"),
    (2.00, "2026-12-04 16:26:30", "2026-12-04 16:27:55"),
    (2.50, "2026-12-04 16:33:15", "2026-12-04 16:34:30"),
    (2.75, "2026-12-04 16:40:00", "2026-12-04 16:41:25"),
    (3.00, "2026-12-04 16:36:15", "2026-12-04 16:37:30"),
]
A2_MOVER_WINDOW = ("1,00 m\n+Mover\n(Eksklusi)", "2026-12-04 16:10:00", "2026-12-04 16:18:30")
T05_LOCK_WINDOW = ("Kunci T05", "2026-12-04 16:04:45", "2026-12-04 16:06:29")

EVAL2D_WINDOWS = [
    ("T05\n(2,20; 4,80)", "T05", (2.20, 4.80), "2026-12-04 16:44:30", "2026-12-04 16:46:35"),
    ("T01 nominal\n(1,10; 5,90)", "T01 nom", (1.10, 5.90), "2026-12-04 16:49:00", "2026-12-04 16:49:30"),
    ("T01 geser\n20–25 cm", "T01 ~20–25cm", (1.26, 5.74), "2026-12-04 16:50:32", "2026-12-04 16:50:57"),
    ("T01 geser\n10–15 cm", "T01 ~10–15cm", (1.35, 5.65), "2026-12-04 16:52:34", "2026-12-04 16:52:54"),
    ("T01' = 1,50 m A2\n(1,761; 5,239)", "T01'", (1.761, 5.239), "2026-12-04 16:52:45", "2026-12-04 16:56:26"),
]


# ---------------------------------------------------------------------------
# Stage 2 Day-1 Chart Generators (17 Charts)
# ---------------------------------------------------------------------------
def plot_stage2_full_session_timeline(rows: list, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.2, 6.0))
    start_s, end_s = "2026-12-04 13:45:00", "2026-12-04 16:57:00"

    phases = [
        ("2026-12-04 13:45:48", "2026-12-04 14:02:00", "Bring-up &\nMover", "#e9ecef"),
        ("2026-12-04 14:03:30", "2026-12-04 14:43:30", "A1: 11 Titik\n(Yaw 0° Pra-Kunci)", "#dbeafe"),
        ("2026-12-04 14:48:00", "2026-12-04 15:25:30", "A3: 11 Titik\n(Yaw Ad-hoc / Negatif)", "#dcfce7"),
        ("2026-12-04 15:29:00", "2026-12-04 15:46:30", "Uji Yaw\n3,50 m A3", "#fef3c7"),
        ("2026-12-04 16:04:00", "2026-12-04 16:07:00", "Kunci\nT05", "#ede9fe"),
        ("2026-12-04 16:10:00", "2026-12-04 16:42:00", "A2: 6 Titik Terkunci\n(A2-Facing VALID)", "#fee2e2"),
        ("2026-12-04 16:44:00", "2026-12-04 16:56:30", "Uji 2D\nProvisional", "#e0f2fe"),
    ]
    for s, e, label, color in phases:
        ds, de = parse_ts(s), parse_ts(e)
        ax.axvspan(ds, de, color=color, alpha=0.55, zorder=0)
        mid = ds + (de - ds) / 2
        ax.text(
            mid,
            -64.1,
            label,
            ha="center",
            va="top",
            fontsize=8.2,
            fontweight="bold",
            color="#212529",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#adb5bd", alpha=0.88),
        )

    for port in (1, 2, 3):
        xs, ys = bin_series(rows, port, start_s, end_s, bin_sec=10)
        ax.plot(xs, ys, color=PORT_COLORS[port], lw=1.45, alpha=0.92, label=f"{PORT_LABELS[port]} (median 10 dtk)", zorder=3)

    ax.axhline(-79.0, color="#6c757d", ls=":", lw=1.1, label="Batas praktis sensitivitas (-79,0 dBm)")
    ax.set_ylim(-85.0, -63.2)
    ax.set_xlim(parse_ts("2026-12-04 13:44:00"), parse_ts("2026-12-04 16:59:00"))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.xaxis.set_major_locator(mdates.MinuteLocator(interval=15))
    ax.set_xlabel("Waktu Lokal Bengkel (WITA, 4 Desember 2026)")
    ax.set_ylabel("RSSI Terukur (dBm)")
    ax.legend(loc="lower left", ncol=2, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Full Timeline Kronologis RSSI Seluruh Sesi Tahap 2 Hari-1 (TAG #05, 3 Port)",
        "Setup v2: L = 3,000 m, z_ant = 1,45 m, downtilt 30°, Δh = 1,25 m | 128.989 baris settled (received_at_wita)",
        "TAHAP 2A HARI-1 ARCHIVE",
        "#1d3557",
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def plot_antenna_timeline(
    rows: list,
    port: int,
    antenna_name: str,
    start_s: str,
    end_s: str,
    clean_windows: list[tuple[float, str, str]],
    extra_bands: list[tuple[str, str, str, str]],
    subtitle: str,
    badge_text: str,
    badge_bg: str,
    out_path: Path,
    ymin: float = -84.5,
    ymax: float = -67.5,
) -> None:
    fig, ax = plt.subplots(figsize=(13.0, 5.8))
    p_rows = [(dt, rssi) for ts_s, dt, p, rssi, _ in rows if p == port and start_s <= ts_s <= end_s]
    raw_x = [r[0] for r in p_rows]
    raw_y = [r[1] for r in p_rows]

    # Raw scatter (subsampled lightly only if massive, keeping all extrema clear)
    step = max(1, len(raw_x) // 6000)
    ax.scatter(
        raw_x[::step],
        raw_y[::step],
        s=7,
        alpha=0.22,
        color=PORT_COLORS[port],
        edgecolors="none",
        label=f"Sampel mentah {PORT_LABELS[port]} (N = {fmt_int_id(len(raw_x))})",
        zorder=2,
    )
    bx, by = bin_series(rows, port, start_s, end_s, bin_sec=4)
    ax.plot(bx, by, color="#111827", lw=1.35, alpha=0.88, label="Median bergulir 4 dtk", zorder=4)

    # Extra context/excluded bands on dedicated top banner tier
    for label, s, e, col in extra_bands:
        ds, de = parse_ts(s), parse_ts(e)
        ax.axvspan(ds, de, color=col, alpha=0.35, zorder=1)
        mid = ds + (de - ds) / 2
        ax.text(
            mid,
            ymax - 0.35,
            label,
            ha="center",
            va="top",
            fontsize=7.5,
            fontweight="bold",
            color="#7f1d1d" if col == "#fecaca" else "#374151",
            bbox=dict(boxstyle="round,pad=0.16", facecolor="white", edgecolor="#cbd5e1", alpha=0.92),
            zorder=6,
        )

    # Clean calibration windows ordered chronologically on 2 lower staggered tiers
    chron = sorted(clean_windows, key=lambda x: x[1])
    for idx, (dxy, s, e) in enumerate(chron):
        ds, de = parse_ts(s), parse_ts(e)
        vals = filter_window(rows, s, e, port=port)
        tm = truncated_mean_ceil(vals)
        ax.axvspan(ds, de, color="#bbf7d0" if port == 2 else "#bfdbfe" if port == 1 else "#d1fae5", alpha=0.45, zorder=1)
        ax.hlines(tm, ds, de, colors="#b91c1c" if port != 2 else "#111827", lw=2.2, zorder=5)
        mid = ds + (de - ds) / 2
        y_lbl = ymax - 2.35 if idx % 2 == 0 else ymax - 4.15
        ax.text(
            mid,
            y_lbl,
            f"{fmt_id(dxy, 2)} m\n({len(vals)})",
            ha="center",
            va="top",
            fontsize=7.6,
            fontweight="bold",
            color="#0f172a",
            bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor=PORT_COLORS[port], lw=0.7, alpha=0.92),
            zorder=6,
        )

    ax.axhline(-79.0, color="#6c757d", ls=":", lw=1.0, label="Ambang praktis (-79,0 dBm)")
    ax.set_ylim(ymin, ymax)
    ax.set_xlim(parse_ts(start_s), parse_ts(end_s))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.set_xlabel("Waktu Lokal Bengkel (WITA, 4 Desember 2026)")
    ax.set_ylabel(f"RSSI {PORT_LABELS[port]} (dBm)")
    ax.legend(loc="lower left", ncol=3, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        f"Timeline Kronologis RSSI {antenna_name} ({PORT_LABELS[port]}) — Tahap 2 Hari-1",
        subtitle,
        badge_text,
        badge_bg,
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def plot_antenna_boxplot(
    rows: list,
    port: int,
    antenna_name: str,
    segments: list[tuple[str, str, str, bool]],
    subtitle: str,
    badge_text: str,
    badge_bg: str,
    out_path: Path,
    censor_label: str | None = None,
) -> None:
    """segments: list of (label, start_s, end_s, is_control_or_excluded)."""
    fig, ax = plt.subplots(figsize=(12.8, 6.0))
    data_list = []
    labels = []
    is_ctrl = []
    means = []
    tmeans = []
    sds = []
    counts = []
    for lbl, s, e, ctrl in segments:
        vals = filter_window(rows, s, e, port=port)
        data_list.append(vals)
        labels.append(lbl)
        is_ctrl.append(ctrl)
        means.append(float(np.mean(vals)))
        tmeans.append(truncated_mean_ceil(vals))
        sds.append(sample_std(vals))
        counts.append(len(vals))

    positions = np.arange(1, len(segments) + 1)
    bp = ax.boxplot(
        data_list,
        positions=positions,
        widths=0.52,
        patch_artist=True,
        showfliers=True,
        flierprops=dict(marker="o", markersize=2.5, alpha=0.35, markerfacecolor="#6c757d", markeredgecolor="none"),
        medianprops=dict(color="#111827", lw=1.8),
        whiskerprops=dict(color="#495057", lw=1.1),
        capprops=dict(color="#495057", lw=1.1),
    )

    for idx, patch in enumerate(bp["boxes"]):
        if is_ctrl[idx]:
            patch.set_facecolor("#fecaca")
            patch.set_edgecolor("#b91c1c")
            patch.set_alpha(0.75)
        elif censor_label and censor_label in labels[idx]:
            patch.set_facecolor("#fde68a")
            patch.set_edgecolor("#b45309")
            patch.set_alpha(0.85)
        else:
            patch.set_facecolor(PORT_COLORS[port])
            patch.set_edgecolor("#1e293b")
            patch.set_alpha(0.45)

    ax.plot(
        positions,
        means,
        marker="s",
        markersize=5.2,
        ls="none",
        color="#f59e0b",
        markeredgecolor="#78350f",
        label="Mean mentah",
        zorder=5,
    )
    ax.plot(
        positions,
        tmeans,
        marker="D",
        markersize=6.2,
        ls="-",
        lw=1.6,
        color="#111827",
        markerfacecolor="#ef4444" if port != 2 else "#1d4ed8",
        label="Truncated Mean (α = 0,20; ceil)",
        zorder=6,
    )

    all_vals = [v for sub in data_list for v in sub]
    y_min = min(all_vals) - 2.6
    y_max = max(all_vals) + 2.3
    ax.set_ylim(y_min, y_max)

    for idx, pos in enumerate(positions):
        local_max = max(data_list[idx])
        local_min = min(data_list[idx])
        ax.text(
            pos,
            local_max + 0.35,
            f"tm {fmt_id(tmeans[idx], 2)}",
            ha="center",
            va="bottom",
            fontsize=7.6,
            fontweight="bold",
            color="#0f172a",
        )
        ax.text(
            pos,
            local_min - 0.38,
            f"n={counts[idx]}\nSD={fmt_id(sds[idx], 2)}",
            ha="center",
            va="top",
            fontsize=7.3,
            color="#475569",
        )

    if censor_label:
        for idx, lbl in enumerate(labels):
            if censor_label in lbl:
                ax.annotate(
                    "Left-censoring\n(drop -86,4%, n=84)",
                    xy=(positions[idx], tmeans[idx]),
                    xytext=(positions[idx] - 1.15, y_max - 1.1),
                    fontsize=8.3,
                    fontweight="bold",
                    color="#92400e",
                    bbox=dict(boxstyle="round,pad=0.25", facecolor="#fef3c7", edgecolor="#d97706"),
                    arrowprops=dict(arrowstyle="->", color="#d97706", lw=1.2),
                )

    ax.set_xticks(positions)
    ax.set_xticklabels(labels, fontsize=8.8)
    ax.set_xlabel("Jarak Horizontal d_xy / Kondisi Uji")
    ax.set_ylabel(f"Distribusi RSSI {PORT_LABELS[port]} (dBm)")

    handles, leg_labels = ax.get_legend_handles_labels()
    if any(is_ctrl):
        handles.append(mpatches.Patch(facecolor="#fecaca", edgecolor="#b91c1c", label="Kontrol +Pallet Mover (Eksklusi)"))
    if censor_label:
        handles.append(mpatches.Patch(facecolor="#fde68a", edgecolor="#b45309", label="Titik tersensor kiri (>50% drop)"))
    ax.legend(
        handles=handles,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.14),
        ncol=min(4, len(handles)),
        frameon=True,
        facecolor="white",
        framealpha=0.95,
    )

    add_header_and_badge(
        fig,
        f"Distribusi Boxplot RSSI & Truncated Mean {antenna_name} ({PORT_LABELS[port]})",
        subtitle,
        badge_text,
        badge_bg,
    )
    fig.subplots_adjust(top=0.85, bottom=0.22)
    save_fig(fig, out_path)


def plot_antenna_ldpl_regression(
    antenna_name: str,
    port: int,
    d_xy_all: list[float],
    tm_all: list[float],
    ols_all: OlsResult,
    ols_core: OlsResult | None,
    core_distances: set[float] | None,
    subtitle: str,
    badge_text: str,
    badge_bg: str,
    out_path: Path,
    censor_dxy: float | None = None,
) -> None:
    fig, ax = plt.subplots(figsize=(11.0, 6.4))
    d3d_all = np.sqrt(np.asarray(d_xy_all) ** 2 + DELTA_H_STAGE2**2)
    x_all = np.log10(d3d_all)
    y_all = np.asarray(tm_all)

    x_grid = np.linspace(min(x_all) - 0.03, max(x_all) + 0.03, 120)
    d3d_grid = 10.0**x_grid

    # Anchor baselines at measured 1.00 m point (d3d = 1.601 m) so slopes are cleanly comparable
    x_ref = x_all[0]
    y_ref = y_all[0]
    y_1way = y_ref - 10.0 * 2.0 * (x_grid - x_ref)
    y_2way = y_ref - 10.0 * 4.0 * (x_grid - x_ref)

    # Observed scatter
    for idx, (xv, yv, dxy) in enumerate(zip(x_all, y_all, d_xy_all)):
        is_censor = censor_dxy is not None and math.isclose(dxy, censor_dxy, abs_tol=1e-3)
        is_core = core_distances is None or any(math.isclose(dxy, cd, abs_tol=1e-3) for cd in core_distances)
        if is_censor:
            ax.scatter(
                [xv],
                [yv],
                s=110,
                marker="o",
                facecolor="#fde68a",
                edgecolor="#b45309",
                lw=2.0,
                zorder=7,
                label="Titik tersensor kiri (3,00 m; n=84)" if idx == len(x_all) - 1 else None,
            )
        elif is_core:
            ax.scatter(
                [xv],
                [yv],
                s=85,
                marker="o",
                color=PORT_COLORS[port],
                edgecolor="#0f172a",
                lw=1.1,
                zorder=6,
                label="Truncated Mean titik inti" if idx == 0 else None,
            )
        else:
            ax.scatter(
                [xv],
                [yv],
                s=72,
                marker="^",
                facecolor="white",
                edgecolor=PORT_COLORS[port],
                lw=1.6,
                zorder=5,
                label="Truncated Mean titik sela (0,25 m)" if idx == 1 else None,
            )

        # Residual vertical segment
        ax.vlines(xv, ols_all.y_pred[idx], yv, color="#94a3b8", lw=1.0, ls=":", zorder=3)
        # Place labels cleanly ABOVE markers (away from steep downward baseline curves), staggered for dense 11-pt plots
        dy_pts = (14 if idx % 2 == 0 else 30) if len(d_xy_all) > 7 else 13
        if ols_all.n_exp < 0 and dxy in (1.25, 1.50):
            dy_pts = -24
        ax.annotate(
            f"{fmt_id(dxy, 2)} m\n({ols_all.residuals[idx]:+.2f})".replace(".", ","),
            xy=(xv, yv),
            xytext=(0, dy_pts),
            textcoords="offset points",
            ha="center",
            va="bottom" if dy_pts > 0 else "top",
            fontsize=7.3,
            color="#1e293b",
            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.84),
            arrowprops=dict(arrowstyle="-", color="#94a3b8", lw=0.65) if abs(dy_pts) >= 22 else None,
            zorder=8,
        )

    # Main OLS line
    y_fit_all = ols_all.rssi0 - 10.0 * ols_all.n_exp * x_grid
    ols_lbl = (
        f"OLS 3D-LDPL ({len(d_xy_all)} titik): "
        f"RSSI₀={fmt_id(ols_all.rssi0, 2)} dBm, n={fmt_id(ols_all.n_exp, 3)}, "
        f"R²={fmt_id(ols_all.r2, 4)}, RMSE={fmt_id(ols_all.rmse_db, 3)} dB"
    )
    ax.plot(x_grid, y_fit_all, color=PORT_COLORS[port], lw=2.5, label=ols_lbl, zorder=4)

    if ols_core is not None:
        y_fit_core = ols_core.rssi0 - 10.0 * ols_core.n_exp * x_grid
        ax.plot(
            x_grid,
            y_fit_core,
            color="#0f172a",
            lw=1.8,
            ls="--",
            label=(
                f"OLS CORE_6 (0,50 m): RSSI₀={fmt_id(ols_core.rssi0, 2)} dBm, "
                f"n={fmt_id(ols_core.n_exp, 3)}, R²={fmt_id(ols_core.r2, 4)}"
            ),
            zorder=4,
        )

    ax.plot(
        x_grid,
        y_1way,
        color=COLOR_BASELINE_1WAY,
        lw=1.7,
        ls="--",
        label="Baseline 1-Arah (n = 2,0; 20 dB/dekade, jangkar 1,00 m)",
        zorder=3,
    )
    ax.plot(
        x_grid,
        y_2way,
        color=COLOR_BASELINE_2WAY,
        lw=1.7,
        ls="-.",
        label="Ruang Bebas Backscatter 2-Arah (γ = 4,0; 40 dB/dekade)",
        zorder=3,
    )

    # Top secondary x-axis showing d_3D (m)
    ax_top = ax.secondary_xaxis("top", functions=(lambda x: 10.0**x, lambda d: np.log10(np.maximum(d, 1e-6))))
    ax_top.set_xlabel("Jarak Miring 3D Aktual d_3D = √(d_xy² + 1,25²) (meter)", fontsize=9.8, labelpad=6)
    ax_top.set_xticks([1.60, 2.00, 2.40, 2.80, 3.25, 3.72])
    ax_top.set_xticklabels([fmt_id(v, 2) for v in [1.60, 2.00, 2.40, 2.80, 3.25, 3.72]])

    y_low = min(float(np.min(y_all)) - 2.6, float(np.min(y_1way)) - 1.0)
    y_low = max(y_low, -88.0)
    y_high = max(float(np.max(y_all)) + 4.2, -68.5)
    ax.set_ylim(y_low, y_high)
    ax.set_xlabel("log₁₀(d_3D / d₀) dengan d₀ = 1,00 m dan Δh = 1,25 m")
    ax.set_ylabel(f"Truncated Mean RSSI {PORT_LABELS[port]} (dBm)")
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.14),
        ncol=2,
        frameon=True,
        facecolor="white",
        framealpha=0.95,
        fontsize=8.4,
    )

    if ols_all.n_exp < 0:
        ax.text(
            0.02,
            0.96,
            "PERINGATAN FISIKA:\nKemiringan negatif (n₃ = -0,859) akibat yaw ad-hoc\n→ NON-INVERTIBEL. Wajib ulang menghadap A2 (Hari-2).",
            transform=ax.transAxes,
            ha="left",
            va="top",
            fontsize=8.4,
            fontweight="bold",
            color="#991b1b",
            bbox=dict(boxstyle="round,pad=0.32", facecolor="#fee2e2", edgecolor="#dc2626"),
            zorder=9,
        )

    add_header_and_badge(
        fig,
        f"Regresi OLS 3D-LDPL vs. Dual Baseline — {antenna_name} ({PORT_LABELS[port]})",
        subtitle,
        badge_text,
        badge_bg,
    )
    fig.subplots_adjust(top=0.80, bottom=0.25)
    save_fig(fig, out_path)


def plot_antenna_1d_prediction_test(
    antenna_name: str,
    port: int,
    d_xy_all: list[float],
    tm_all: list[float],
    ols_all: OlsResult,
    subtitle: str,
    badge_text: str,
    badge_bg: str,
    out_path: Path,
) -> None:
    fig, ax = plt.subplots(figsize=(10.8, 6.2))
    d_act = np.asarray(d_xy_all, dtype=float)

    # Model 1: Calibrated 3D-LDPL
    est_ols = np.array([invert_3d_ldpl_to_dxy(r, ols_all.rssi0, ols_all.n_exp)[0] for r in tm_all])
    # Baselines anchored at measured 1.00 m point (d3d = 1.601 m -> effective RSSI0_1m = tm[0] + 10*n*log10(1.601))
    d3d_0 = math.hypot(d_xy_all[0], DELTA_H_STAGE2)
    rssi0_1way = tm_all[0] + 10.0 * 2.0 * math.log10(d3d_0)
    rssi0_2way = tm_all[0] + 10.0 * 4.0 * math.log10(d3d_0)
    est_1way = np.array([invert_3d_ldpl_to_dxy(r, rssi0_1way, 2.0)[0] for r in tm_all])
    est_2way = np.array([invert_3d_ldpl_to_dxy(r, rssi0_2way, 4.0)[0] for r in tm_all])

    def metrics(est: np.ndarray) -> tuple[float, float]:
        err = np.abs(est - d_act)
        return float(np.mean(err)), float(np.sqrt(np.mean(err**2)))

    mae_ols, rmse_ols = metrics(est_ols)
    mae_1w, rmse_1w = metrics(est_1way)
    mae_2w, rmse_2w = metrics(est_2way)

    max_lim = max(float(np.max(d_act)), float(np.max(est_ols))) + 0.65
    ax.plot([0.2, max_lim], [0.2, max_lim], color="#111827", ls=":", lw=1.5, label="Garis ideal y = x (galat 0,00 m)")
    ax.fill_between([0.2, max_lim], [-0.3, max_lim - 0.5], [0.7, max_lim + 0.5], color="#e2e8f0", alpha=0.35, label="Pita toleransi ±0,50 m")

    ax.plot(
        d_act,
        est_ols,
        marker="o",
        markersize=8,
        lw=2.2,
        color=PORT_COLORS[port],
        markeredgecolor="#0f172a",
        label=f"3D-LDPL Terkalibrasi (MAE={fmt_id(mae_ols, 2)} m, RMSE={fmt_id(rmse_ols, 2)} m)",
        zorder=6,
    )
    ax.plot(
        d_act,
        est_1way,
        marker="s",
        markersize=6.5,
        lw=1.7,
        ls="--",
        color=COLOR_BASELINE_1WAY,
        label=f"Baseline 1-Arah n=2,0 (MAE={fmt_id(mae_1w, 2)} m, RMSE={fmt_id(rmse_1w, 2)} m)",
        zorder=5,
    )
    ax.plot(
        d_act,
        est_2way,
        marker="^",
        markersize=6.5,
        lw=1.7,
        ls="-.",
        color=COLOR_BASELINE_2WAY,
        label=f"Backscatter 2-Arah γ=4,0 (MAE={fmt_id(mae_2w, 2)} m, RMSE={fmt_id(rmse_2w, 2)} m)",
        zorder=4,
    )

    for idx, (xv, yv) in enumerate(zip(d_act, est_ols)):
        err = abs(yv - xv)
        # Choose collision-free offsets with leader lines & clean white pill
        if port == 2:
            offsets_map = {
                1.00: (6, -26),
                1.50: (-18, 22),
                2.00: (-12, 20),
                2.50: (-18, 22),
                2.75: (0, 20),
                3.00: (8, -28),
            }
            dx_pt, dy_pt = offsets_map.get(round(float(xv), 2), (0, 16))
        else:
            # 11-point A1: keep above curve for points near/above y=x, cleanly offset right/below away from orange line
            offsets_map_a1 = {
                1.00: (24, -22),
                1.25: (18, -22),
                1.50: (-16, 22),
                1.75: (-12, 24),
                2.00: (6, 22),
                2.25: (22, -26),
                2.50: (-6, 22),
                2.75: (16, -24),
                3.00: (18, -22),
                3.25: (-14, 22),
                3.50: (0, 20),
            }
            dx_pt, dy_pt = offsets_map_a1.get(round(float(xv), 2), (0, 18))

        ax.annotate(
            f"{fmt_id(yv, 2)} m\n(|e|={fmt_id(err, 2)})",
            xy=(xv, yv),
            xytext=(dx_pt, dy_pt),
            textcoords="offset points",
            ha="center",
            va="center",
            fontsize=7.3,
            fontweight="bold",
            color="#0f172a",
            bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="#cbd5e1", lw=0.6, alpha=0.92),
            arrowprops=dict(arrowstyle="-", color="#64748b", lw=0.75, shrinkA=2, shrinkB=4),
            zorder=8,
        )

    clamp_rssi = ols_all.rssi0 - 10.0 * ols_all.n_exp * math.log10(DELTA_H_STAGE2)
    amp_pct = (10.0 ** (1.0 / (10.0 * ols_all.n_exp)) - 1.0) * 100.0
    ax.text(
        0.98,
        0.04,
        (
            f"Sensitivitas inversi (n = {fmt_id(ols_all.n_exp, 3)}):\n"
            f"• Deviasi +1,0 dB → +{fmt_id(amp_pct, 1)}% pada d̂_3D\n"
            f"• Ambang clamping 3D→2D: RSSI > {fmt_id(clamp_rssi, 2)} dBm"
        ),
        transform=ax.transAxes,
        ha="right",
        va="bottom",
        fontsize=8.3,
        color="#1e293b",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8fafc", edgecolor="#94a3b8"),
        zorder=9,
    )

    ax.set_xlim(0.75, max(d_act) + 0.42)
    ax.set_ylim(0.15, max_lim)
    ax.set_xlabel("Jarak Horizontal Aktual d_xy (meter)")
    ax.set_ylabel("Jarak Horizontal Terestimasi d̂_xy dari 3D-LDPL (meter)")
    ax.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.95, fontsize=8.5)
    add_header_and_badge(
        fig,
        f"Pengujian Titik 1D: Estimasi Jarak vs. Aktual — {antenna_name} ({PORT_LABELS[port]})",
        subtitle,
        badge_text,
        badge_bg,
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def plot_a3_yaw_rotation_test(rows: list, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(11.2, 6.0))
    stage_labels = [s[0] for s in A3_YAW_STAGES]
    x = np.arange(len(stage_labels))
    width = 0.25

    for idx, port in enumerate((1, 2, 3)):
        vals_tm = []
        vals_n = []
        for _, s, e in A3_YAW_STAGES:
            v = filter_window(rows, s, e, port=port)
            vals_n.append(len(v))
            vals_tm.append(truncated_mean_ceil(v) if len(v) > 0 else float("nan"))

        offset = (idx - 1) * width
        # Plot bars measured upward from floor -84 dBm so taller bar = stronger RSSI
        floor_dbm = -84.0
        heights = [0.0 if math.isnan(v) else (v - floor_dbm) for v in vals_tm]
        bars = ax.bar(
            x + offset,
            heights,
            bottom=floor_dbm,
            width=width * 0.92,
            color=PORT_COLORS[port],
            alpha=0.85,
            edgecolor="#0f172a",
            lw=0.8,
            label=PORT_LABELS[port],
            zorder=3,
        )
        for b, tm, cnt in zip(bars, vals_tm, vals_n):
            cx = b.get_x() + b.get_width() / 2.0
            if cnt == 0 or math.isnan(tm):
                ax.text(cx, floor_dbm + 0.35, "0 reads\n(putus)", ha="center", va="bottom", fontsize=8.0, fontweight="bold", color="#991b1b")
            else:
                ax.text(
                    cx,
                    tm + 0.25,
                    f"{fmt_id(tm, 2)}\n(n={cnt})",
                    ha="center",
                    va="bottom",
                    fontsize=8.0,
                    fontweight="bold",
                    color="#0f172a",
                )

    ax.annotate(
        "Port 3 anjlok -4,80 dB\n(-72,73 → -77,53 dBm)\nPort 1 bangkit (6 → 334)",
        xy=(1 + width + 0.11, -78.8),
        xytext=(1.42, -70.6),
        fontsize=8.5,
        fontweight="bold",
        color="#991b1b",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#fee2e2", edgecolor="#dc2626"),
        arrowprops=dict(arrowstyle="->", color="#dc2626", lw=1.35, connectionstyle="arc3,rad=-0.18"),
        zorder=8,
    )

    ax.set_xticks(x)
    ax.set_xticklabels(stage_labels, fontsize=9.5, fontweight="bold")
    ax.set_ylim(-84.0, -68.0)
    ax.set_ylabel("Truncated Mean RSSI (dBm)\n(Lebih Tinggi = Sinyal Lebih Kuat)")
    ax.set_xlabel("Tahap Uji Diagnostik Rotasi Yaw TAG #05 di Titik Tetap 3,50 m A3")
    ax.legend(loc="upper right", frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Pengujian Titik Diagnostik A3: Bukti Sensitivitas Rotasi Yaw pada 3,50 m",
        "Setup v2 (4 Des 2026, 15:29–15:46 WITA) | Posisi part baja tetap, hanya orientasi yaw TAG #05 yang diputar",
        "DIAGNOSTIC_YAW_PROOF",
        "#b45309",
    )
    fig.subplots_adjust(top=0.84)
    save_fig(fig, out_path)


def plot_eval2d_timeline(rows: list, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.0, 5.8))
    start_s, end_s = "2026-12-04 16:43:30", "2026-12-04 16:56:40"

    band_colors = ["#dbeafe", "#fee2e2", "#fef3c7", "#e0e7ff", "#dcfce7"]
    for idx, (_, short_lbl, _, s, e) in enumerate(EVAL2D_WINDOWS):
        ds, de = parse_ts(s), parse_ts(e)
        ax.axvspan(ds, de, color=band_colors[idx], alpha=0.52, zorder=0)
        mid = ds + (de - ds) / 2
        y_pos = -60.9 if idx % 2 == 0 else -62.7
        ax.text(
            mid,
            y_pos,
            short_lbl,
            ha="center",
            va="top",
            fontsize=8.2,
            fontweight="bold",
            color="#0f172a",
            bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#94a3b8", alpha=0.94),
            zorder=7,
        )

    for port in (1, 2, 3):
        p_rows = [(dt, rssi) for ts_s, dt, p, rssi, _ in rows if p == port and start_s <= ts_s <= end_s]
        ax.scatter(
            [r[0] for r in p_rows],
            [r[1] for r in p_rows],
            s=8,
            alpha=0.22,
            color=PORT_COLORS[port],
            edgecolors="none",
            zorder=2,
        )
        bx, by = bin_series(rows, port, start_s, end_s, bin_sec=3)
        ax.plot(bx, by, color=PORT_COLORS[port], lw=1.7, label=f"{PORT_LABELS[port]} (median 3 dtk)", zorder=4)

    ax.set_ylim(-84.5, -60.0)
    ax.set_xlim(parse_ts(start_s), parse_ts(end_s))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M:%S"))
    ax.set_xlabel("Waktu Lokal Bengkel (WITA, 4 Desember 2026)")
    ax.set_ylabel("RSSI Terukur (dBm)")
    ax.legend(loc="lower left", ncol=3, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Timeline Kronologis RSSI Pengujian Titik 2D Provisional (T05 & T01 → T01')",
        "Orientasi terkunci menghadap A2 (Δh = 1,25 m) | T01' = 1,50 m A2 (1,761; 5,239) beririsan 9 dtk dengan catatan geser",
        "VALID_PROVISIONAL",
        "#0369a1",
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def plot_eval2d_boxplot(rows: list, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.0, 6.0))
    group_x = np.arange(len(EVAL2D_WINDOWS)) * 4.0
    offsets = {1: -0.95, 2: 0.0, 3: 0.95}

    for g_idx, (lbl, _, _, s, e) in enumerate(EVAL2D_WINDOWS):
        for port in (1, 2, 3):
            vals = filter_window(rows, s, e, port=port)
            pos = group_x[g_idx] + offsets[port]
            if len(vals) == 0:
                ax.text(pos, -82.0, "P3=0\n(blind)", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#991b1b")
                continue
            bp = ax.boxplot(
                [vals],
                positions=[pos],
                widths=0.72,
                patch_artist=True,
                showfliers=True,
                flierprops=dict(marker="o", markersize=2.3, alpha=0.35, markerfacecolor="#64748b", markeredgecolor="none"),
                medianprops=dict(color="#111827", lw=1.6),
                whiskerprops=dict(color="#475569", lw=1.0),
                capprops=dict(color="#475569", lw=1.0),
            )
            bp["boxes"][0].set_facecolor(PORT_COLORS[port])
            bp["boxes"][0].set_alpha(0.55)
            bp["boxes"][0].set_edgecolor("#0f172a")
            tm = truncated_mean_ceil(vals)
            sd = sample_std(vals)
            ax.scatter([pos], [tm], marker="D", s=34, color="#111827", zorder=6)
            ax.text(pos, max(vals) + 0.35, f"{fmt_id(tm, 1)}", ha="center", va="bottom", fontsize=7.3, fontweight="bold")
            ax.text(pos, min(vals) - 0.35, f"n={len(vals)}\nσ={fmt_id(sd, 2)}", ha="center", va="top", fontsize=6.9, color="#475569")

    ax.set_xticks(group_x)
    ax.set_xticklabels([w[0] for w in EVAL2D_WINDOWS], fontsize=9.2, fontweight="bold")
    ax.set_ylim(-88.8, -61.8)
    ax.set_ylabel("Distribusi RSSI per Port (dBm)")
    ax.set_xlabel("Titik Uji 2D Provisional (Orientasi Terkunci Menghadap A2)")
    handles = [mpatches.Patch(facecolor=PORT_COLORS[p], alpha=0.65, edgecolor="#0f172a", label=PORT_LABELS[p]) for p in (1, 2, 3)]
    handles.append(plt.Line2D([0], [0], marker="D", color="w", markerfacecolor="#111827", markersize=6.5, label="Truncated Mean (α=0,20)"))
    ax.legend(handles=handles, loc="upper right", ncol=2, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Boxplot Distribusi RSSI 3-Port pada Pengujian Titik 2D Provisional",
        "Perbandingan paritas T05 (803/803/803, SD 0,50–0,59 dB), blind spot T01 nominal (P3=0), & pemulihan T01'",
        "VALID_PROVISIONAL",
        "#0369a1",
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def compute_eval2d_results(rows: list, a2_ols: OlsResult) -> list[dict]:
    results = []
    for full_lbl, short_lbl, (gx, gy), s, e in EVAL2D_WINDOWS:
        tms = []
        cnts = []
        for port in (1, 2, 3):
            vals = filter_window(rows, s, e, port=port)
            cnts.append(len(vals))
            tms.append(truncated_mean_ceil(vals) if len(vals) > 0 else None)
        entry = {
            "full_lbl": full_lbl,
            "short_lbl": short_lbl,
            "gt": (gx, gy),
            "cnts": cnts,
            "tms": tms,
            "models": {},
        }
        if all(v is not None for v in tms):
            for mkey, n_val in [("A2Cal", a2_ols.n_exp), ("1-Arah", 2.0), ("Backscatter", 4.0)]:
                d_xys = tuple(invert_3d_ldpl_to_dxy(v, a2_ols.rssi0, n_val)[0] for v in tms)  # type: ignore[arg-type]
                clamped_cnt = sum(1 for v in tms if invert_3d_ldpl_to_dxy(v, a2_ols.rssi0, n_val)[2])  # type: ignore[arg-type]
                px, py = solve_2d_lls(d_xys)
                err = math.hypot(px - gx, py - gy)
                entry["models"][mkey] = {"est": (px, py), "err": err, "clamped": clamped_cnt}
        results.append(entry)
    return results


def plot_eval2d_vector_map(eval_results: list[dict], out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(9.8, 8.6))

    # Antenna triangle & convex hull
    tri_x = [ANCHORS_2D[1][0], ANCHORS_2D[2][0], ANCHORS_2D[3][0], ANCHORS_2D[1][0]]
    tri_y = [ANCHORS_2D[1][1], ANCHORS_2D[2][1], ANCHORS_2D[3][1], ANCHORS_2D[1][1]]
    ax.fill(tri_x, tri_y, color="#dbeafe", alpha=0.25, label="Convex hull segitiga jangkar (A1–A2–A3)")
    ax.plot(tri_x, tri_y, color="#1e40af", lw=1.8, ls="--")

    # Observation box 3.00 x 3.00 m
    box = mpatches.Rectangle((0.70, 3.30), 3.00, 3.00, fill=False, edgecolor="#64748b", lw=1.2, ls=":", label="Zona observasi 3,00 × 3,00 m")
    ax.add_patch(box)

    # Plot anchors
    for p, (ax_x, ax_y) in ANCHORS_2D.items():
        ax.scatter([ax_x], [ax_y], s=190, marker="^", color=PORT_COLORS[p], edgecolor="#0f172a", lw=1.2, zorder=8)
        dy = 0.14 if p != 1 else -0.22
        ax.text(ax_x, ax_y + dy, f"A{p} ({fmt_id(ax_x, 2)}; {fmt_id(ax_y, 2)})", ha="center", fontsize=9.0, fontweight="bold", color=PORT_COLORS[p])

    # Plot primary provisional points: T05, T01 nominal (blind), and T01' (settled)
    focus_keys = {"T05", "T01 nom", "T01'"}
    model_styles = {
        "A2Cal": ("#d62728", "o", "Estimasi A2Cal (n = 1,021)"),
        "1-Arah": (COLOR_BASELINE_1WAY, "s", "Estimasi Baseline 1-Arah (n = 2,0)"),
        "Backscatter": (COLOR_BASELINE_2WAY, "D", "Estimasi Backscatter 2-Arah (γ = 4,0)"),
    }
    plotted_labels: set[str] = set()

    for res in eval_results:
        if res["short_lbl"] not in focus_keys:
            continue
        gx, gy = res["gt"]
        if res["short_lbl"] == "T01 nom":
            ax.scatter([gx], [gy], s=110, marker="x", color="#991b1b", lw=2.2, zorder=7, label="T01 nominal (P3 = 0, blind spot)")
            ax.text(gx + 0.08, gy + 0.07, "T01 nominal (1,10; 5,90)\n[P3 = 0 → N/A]", fontsize=8.4, fontweight="bold", color="#991b1b")
            continue

        gt_lbl = "Ground truth titik uji (T05 & T01')" if "GT" not in plotted_labels else None
        plotted_labels.add("GT")
        ax.scatter([gx], [gy], s=150, marker="*", color="#111827", zorder=9, label=gt_lbl)
        if res["short_lbl"] == "T05":
            ax.annotate(
                f"T05 ({fmt_id(gx, 2)}; {fmt_id(gy, 2)})",
                xy=(gx, gy),
                xytext=(1.10, 4.30),
                fontsize=8.9,
                fontweight="bold",
                color="#111827",
                bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#475569", alpha=0.94),
                arrowprops=dict(arrowstyle="->", color="#475569", lw=1.0),
                zorder=10,
            )
        else:
            ax.annotate(
                f"T01' ({fmt_id(gx, 2)}; {fmt_id(gy, 2)})",
                xy=(gx, gy),
                xytext=(1.60, 5.82),
                fontsize=8.9,
                fontweight="bold",
                color="#111827",
                bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="#475569", alpha=0.94),
                arrowprops=dict(arrowstyle="->", color="#475569", lw=1.0),
                zorder=10,
            )

        for mkey, (col, mk, leg_txt) in model_styles.items():
            px, py = res["models"][mkey]["est"]
            err = res["models"][mkey]["err"]
            lbl = leg_txt if mkey not in plotted_labels else None
            plotted_labels.add(mkey)
            ax.scatter([px], [py], s=75, marker=mk, color=col, edgecolor="#0f172a", lw=0.9, zorder=8, label=lbl)
            ax.annotate(
                "",
                xy=(px, py),
                xytext=(gx, gy),
                arrowprops=dict(arrowstyle="->", color=col, lw=1.7, shrinkA=4, shrinkB=4),
                zorder=7,
            )
            if res["short_lbl"] == "T01'":
                target_xy = {
                    "A2Cal": (0.42, 5.20),
                    "1-Arah": (2.52, 5.56),
                    "Backscatter": (2.78, 5.02),
                }[mkey]
                ax.annotate(
                    f"T01' {mkey}: e={fmt_id(err, 2)} m",
                    xy=(px, py),
                    xytext=target_xy,
                    fontsize=8.1,
                    fontweight="bold",
                    color=col,
                    bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor=col, alpha=0.94),
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.0, shrinkA=2, shrinkB=4),
                    zorder=10,
                )
            elif res["short_lbl"] == "T05" and mkey == "A2Cal":
                ax.annotate(
                    f"T05 A2Cal: e={fmt_id(err, 2)} m\n(1-Arah 0,03 | γ=4 0,01 m*)",
                    xy=(px, py),
                    xytext=(2.58, 4.18),
                    fontsize=8.0,
                    fontweight="bold",
                    color=col,
                    bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor=col, alpha=0.94),
                    arrowprops=dict(arrowstyle="->", color=col, lw=1.0, shrinkA=2, shrinkB=4),
                    zorder=10,
                )

    ax.text(
        0.02,
        0.02,
        "*Catatan batas generalisasi: T05 berada tepat di pusat simetri (d₁=d₂=d₃) sehingga n saling meniadakan;\nT01' = 1,50 m A2 bersifat in-sample & pada sumbu boresight (φ=0°). Uji penuh U01–U09 dilaksanakan Hari-2.",
        transform=ax.transAxes,
        ha="left",
        va="bottom",
        fontsize=8.1,
        color="#334155",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#fffbeb", edgecolor="#d97706"),
    )

    ax.set_aspect("equal", adjustable="box")
    ax.set_xlim(0.30, 4.10)
    ax.set_ylim(2.90, 6.70)
    ax.set_xlabel("Koordinat Lokal X (meter)")
    ax.set_ylabel("Koordinat Lokal Y (meter)")
    ax.legend(loc="lower right", bbox_to_anchor=(0.99, 0.11), frameon=True, facecolor="white", framealpha=0.95, fontsize=8.4)
    add_header_and_badge(
        fig,
        "Peta Vektor Galat 2D Provisional — A2Cal vs. Dual Baseline (T05 & T01')",
        "Setup v2 (L = 3,000 m, Δh = 1,25 m) | Trilaterasi LLS (Jo & Kim, 2018) pada data settled 4 Des 2026",
        "VALID_PROVISIONAL",
        "#0369a1",
    )
    fig.subplots_adjust(top=0.87)
    save_fig(fig, out_path)


def plot_eval2d_error_bars(eval_results: list[dict], out_path: Path) -> None:
    valid_res = [r for r in eval_results if r["models"]]
    fig, ax = plt.subplots(figsize=(12.2, 6.2))
    x = np.arange(len(valid_res)) * 1.18
    width = 0.29

    specs = [
        ("A2Cal", "A2Cal Terkalibrasi (n = 1,021)", "#d62728"),
        ("1-Arah", "Baseline 1-Arah (n = 2,0)", COLOR_BASELINE_1WAY),
        ("Backscatter", "Backscatter 2-Arah (γ = 4,0)", COLOR_BASELINE_2WAY),
    ]
    for idx, (mkey, lbl, col) in enumerate(specs):
        errs = [r["models"][mkey]["err"] for r in valid_res]
        clamps = [r["models"][mkey]["clamped"] for r in valid_res]
        offset = (idx - 1) * width
        bars = ax.bar(x + offset, errs, width=width * 0.88, color=col, alpha=0.88, edgecolor="#0f172a", lw=0.8, label=lbl, zorder=3)
        for b, ev, cl in zip(bars, errs, clamps):
            note = f"{fmt_id(ev, 2)} m" + (f"\n(cl {cl}/3)" if cl > 0 else "")
            ax.text(
                b.get_x() + b.get_width() / 2.0,
                ev + 0.03,
                note,
                ha="center",
                va="bottom",
                fontsize=7.6,
                fontweight="bold",
                color="#0f172a",
            )

    ax.annotate(
        "Titik asimetris T01':\nA2Cal pangkas galat\n-41% vs n=2,0 (0,49→0,29 m)\n-51% vs γ=4,0 (0,59→0,29 m)",
        xy=(x[3] - width - 0.10, valid_res[3]["models"]["A2Cal"]["err"] * 0.85),
        xytext=(x[3] - 0.55, 1.32),
        fontsize=8.3,
        fontweight="bold",
        color="#166534",
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#dcfce7", edgecolor="#16a34a"),
        arrowprops=dict(arrowstyle="->", color="#16a34a", lw=1.35, connectionstyle="arc3,rad=0.22"),
        zorder=8,
    )

    ax.set_xticks(x)
    ax.set_xticklabels([r["full_lbl"] for r in valid_res], fontsize=9.2, fontweight="bold")
    ax.set_ylim(0.0, 1.85)
    ax.set_ylabel("Galat Euklidean 2D e_k (meter)")
    ax.set_xlabel("Titik Uji 2D Provisional dengan Cakupan Penuh 3-Port (cl = jumlah port terjepit clamping 3D→2D)")
    ax.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Perbandingan Galat Euklidean 2D Provisional — A2Cal vs. Dual Baseline",
        "Menampilkan efek simetri di T05, clamping 3D→2D pada γ=4,0, dan penurunan galat signifikan di titik asimetris T01'",
        "VALID_PROVISIONAL",
        "#0369a1",
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


# ---------------------------------------------------------------------------
# Stage 1 Analytical Chart Generators (6 Charts, 2–3 Dec 2026)
# ---------------------------------------------------------------------------
STAGE1_DEC2_STEEL_WINDOWS = [
    ("1. Awal 30 dtk\n(17:27:10–39)", "2026-12-02 17:27:10", "2026-12-02 17:27:39"),
    ("2. Statis 146 dtk\n(17:27:10–29:35)", "2026-12-02 17:27:10", "2026-12-02 17:29:35"),
    ("3. Geser Titik\n(17:33:20–57)", "2026-12-02 17:33:20", "2026-12-02 17:33:57"),
    ("4. Putar Yaw\n(17:34:25–46)", "2026-12-02 17:34:25", "2026-12-02 17:34:46"),
    ("5. Pulih 100%\n(17:35:40–52)", "2026-12-02 17:35:40", "2026-12-02 17:35:52"),
]

STAGE1_DEC3_WINDOWS = [
    ("U05 Tengah\n(LULUS)", "2026-12-03 11:26:00", "2026-12-03 11:26:29", 30, "LULUS", True),
    ("U09 Lebar→A2\n(LULUS)", "2026-12-03 11:28:47", "2026-12-03 11:29:06", 20, "LULUS", True),
    ("U09 Sempit→A2\n(NULL P2)", "2026-12-03 11:30:41", "2026-12-03 11:31:00", 20, "NULL", True),
    ("U09 Salah Yaw\n(NULL P2)", "2026-12-03 11:32:48", "2026-12-03 11:33:07", 20, "NULL", False),
    ("U09 Geser 10–15cm\n(TEBING)", "2026-12-03 11:35:56", "2026-12-03 11:36:15", 20, "TEBING", False),
    ("U07 Sempit→A1\n(PARSIAL)", "2026-12-03 11:39:22", "2026-12-03 11:39:41", 20, "PARSIAL", True),
    ("U07 Lebar→A1\n(LULUS)", "2026-12-03 11:41:15", "2026-12-03 11:41:34", 20, "LULUS", True),
    ("U07 A-B-A Sempit\n(DROP)", "2026-12-03 11:43:19", "2026-12-03 11:43:38", 20, "DROP", False),
    ("U07 Sempit Lanjut\n(DROP P3)", "2026-12-03 11:44:58", "2026-12-03 11:45:17", 20, "DROP", False),
    ("U01 Nominal\n(BLIND)", "2026-12-03 11:47:41", "2026-12-03 11:48:00", 20, "BLIND", True),
    ("U01 Lebar→U\n(BLIND)", "2026-12-03 11:48:15", "2026-12-03 11:48:34", 20, "BLIND", False),
    ("U01 Masuk 20–25cm\n(LULUS)", "2026-12-03 11:53:30", "2026-12-03 11:53:49", 20, "LULUS", False),
    ("U01 Masuk Lebar\n(LULUS)", "2026-12-03 11:54:17", "2026-12-03 11:54:36", 20, "LULUS", False),
    ("U01 Masuk Tenang\n(LULUS OPT)", "2026-12-03 11:55:57", "2026-12-03 11:56:16", 20, "LULUS", True),
    ("U03 Masuk 10–15cm\n(LULUS)", "2026-12-03 12:01:23", "2026-12-03 12:01:42", 20, "LULUS", True),
    ("U03 Ortogonal 90°\n(LULUS FINAL)", "2026-12-03 12:02:20", "2026-12-03 12:02:39", 20, "LULUS", False),
]


def plot_stage1_dec2_full_timeline(rows_all: list, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.2, 6.0))
    start_s, end_s = "2026-12-02 11:29:00", "2026-12-02 17:42:00"
    phases = [
        ("2026-12-02 13:01:00", "2026-12-02 13:52:00", "Audit &\nCoax Swap", "#fee2e2"),
        ("2026-12-02 13:54:00", "2026-12-02 14:30:00", "Klaster 7 Tag\nLantai z=0", "#e9ecef"),
        ("2026-12-02 14:32:00", "2026-12-02 15:28:00", "U05 Non-Logam\n(P2 Tercekik)", "#fef3c7"),
        ("2026-12-02 15:30:00", "2026-12-02 16:26:00", "Cek 2 RF Tuning\n(Mode 8/M8/S0)", "#dbeafe"),
        ("2026-12-02 17:24:00", "2026-12-02 17:38:00", "Part Baja\nTAG #05", "#dcfce7"),
    ]
    for s, e, lbl, col in phases:
        ds, de = parse_ts(s), parse_ts(e)
        ax.axvspan(ds, de, color=col, alpha=0.55, zorder=0)
        mid = ds + (de - ds) / 2
        ax.text(
            mid,
            -60.5,
            lbl,
            ha="center",
            va="top",
            fontsize=8.2,
            fontweight="bold",
            color="#0f172a",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#94a3b8", alpha=0.92),
        )

    for port in (1, 2, 3):
        xs, ys = bin_series(rows_all, port, start_s, end_s, bin_sec=15)
        ax.plot(xs, ys, color=PORT_COLORS[port], lw=1.45, alpha=0.9, label=f"{PORT_LABELS[port]} (median 15 dtk)", zorder=3)

    ax.axhline(-79.0, color="#6c757d", ls=":", lw=1.1, label="Ambang praktis (-79,0 dBm)")
    ax.set_ylim(-85.0, -59.5)
    ax.set_xlim(parse_ts("2026-12-02 11:28:00"), parse_ts("2026-12-02 17:44:00"))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.xaxis.set_major_locator(mdates.MinuteLocator(interval=30))
    ax.set_xlabel("Waktu Lokal Bengkel (WITA, 2 Desember 2026)")
    ax.set_ylabel("RSSI Terukur Seluruh EPC (dBm)")
    ax.legend(loc="lower left", ncol=2, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Full Timeline Kronologis RSSI Tahap 1 Hari-1 (2 Desember 2026, Seluruh EPC)",
        "Setup v2 (L = 3,000 m, z_ant = 1,45 m, downtilt 30°) | 116.654 baris (wita_timestamp): Coax Swap → Cek 2 → Part Baja",
        "TAHAP 1 LULUS",
        COLOR_OK,
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def plot_stage1_dec2_steel_timeline(rows_t05: list, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.0, 5.8))
    start_s, end_s = "2026-12-02 17:26:45", "2026-12-02 17:36:15"
    bands = [
        ("Statis 146 dtk\n(935/935/937)", "2026-12-02 17:27:10", "2026-12-02 17:29:35", "#dcfce7"),
        ("Geser Titik\n(SD 0,32–0,34)", "2026-12-02 17:33:20", "2026-12-02 17:33:57", "#dbeafe"),
        ("Putar Yaw\n(P3 → 0)", "2026-12-02 17:34:25", "2026-12-02 17:34:46", "#fee2e2"),
        ("Pulih\n100%", "2026-12-02 17:35:40", "2026-12-02 17:35:52", "#dcfce7"),
    ]
    for lbl, s, e, col in bands:
        ds, de = parse_ts(s), parse_ts(e)
        ax.axvspan(ds, de, color=col, alpha=0.52, zorder=0)
        mid = ds + (de - ds) / 2
        ax.text(
            mid,
            -70.5,
            lbl,
            ha="center",
            va="top",
            fontsize=8.2,
            fontweight="bold",
            color="#0f172a",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#94a3b8", alpha=0.92),
        )

    for port in (1, 2, 3):
        p_rows = [(dt, rssi) for ts_s, dt, p, rssi, _ in rows_t05 if p == port and start_s <= ts_s <= end_s]
        ax.scatter([r[0] for r in p_rows], [r[1] for r in p_rows], s=9, alpha=0.25, color=PORT_COLORS[port], edgecolors="none", zorder=2)
        bx, by = bin_series(rows_t05, port, start_s, end_s, bin_sec=2)
        ax.plot(bx, by, color=PORT_COLORS[port], lw=1.7, label=f"{PORT_LABELS[port]} (median 2 dtk)", zorder=4)

    ax.set_ylim(-82.5, -69.8)
    ax.set_xlim(parse_ts(start_s), parse_ts(end_s))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M:%S"))
    ax.set_xlabel("Waktu Lokal Bengkel (WITA, 2 Desember 2026)")
    ax.set_ylabel("RSSI TAG #05 di Atas Part Baja (dBm)")
    ax.legend(loc="lower left", ncol=3, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Timeline Kronologis Terobosan Ground-Plane Part Baja TAG #05 (2 Des 2026)",
        "TAG #05 datar (+Z) di atas part baja (z ≈ 0,30 m, Δh = 1,15 m) | Paritas 6,4 Hz/port & uji A-B-A rotasi yaw",
        "TAHAP 1 LULUS",
        COLOR_OK,
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def plot_stage1_dec2_steel_boxplot(rows_t05: list, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(12.6, 5.9))
    group_x = np.arange(len(STAGE1_DEC2_STEEL_WINDOWS)) * 4.0
    offsets = {1: -0.95, 2: 0.0, 3: 0.95}

    for g_idx, (lbl, s, e) in enumerate(STAGE1_DEC2_STEEL_WINDOWS):
        for port in (1, 2, 3):
            vals = filter_window(rows_t05, s, e, port=port)
            pos = group_x[g_idx] + offsets[port]
            if not vals:
                continue
            bp = ax.boxplot(
                [vals],
                positions=[pos],
                widths=0.72,
                patch_artist=True,
                showfliers=True,
                flierprops=dict(marker="o", markersize=2.5, alpha=0.35, markerfacecolor="#64748b", markeredgecolor="none"),
                medianprops=dict(color="#111827", lw=1.6),
                whiskerprops=dict(color="#475569", lw=1.0),
                capprops=dict(color="#475569", lw=1.0),
            )
            bp["boxes"][0].set_facecolor(PORT_COLORS[port])
            bp["boxes"][0].set_alpha(0.55)
            bp["boxes"][0].set_edgecolor("#0f172a")
            mu = float(np.mean(vals))
            sd = sample_std(vals)
            ax.scatter([pos], [mu], marker="D", s=30, color="#111827", zorder=6)
            ax.text(pos, max(vals) + 0.28, f"{fmt_id(mu, 2)}", ha="center", va="bottom", fontsize=7.3, fontweight="bold")
            ax.text(pos, min(vals) - 0.30, f"n={len(vals)}\nσ={fmt_id(sd, 2)}", ha="center", va="top", fontsize=6.9, color="#475569")

    ax.set_xticks(group_x)
    ax.set_xticklabels([w[0] for w in STAGE1_DEC2_STEEL_WINDOWS], fontsize=9.2, fontweight="bold")
    ax.set_ylim(-83.0, -70.0)
    ax.set_ylabel("Distribusi RSSI 3-Port (dBm)")
    ax.set_xlabel("Jendela Uji Part Baja TAG #05 (2 Desember 2026)")
    handles = [mpatches.Patch(facecolor=PORT_COLORS[p], alpha=0.65, edgecolor="#0f172a", label=PORT_LABELS[p]) for p in (1, 2, 3)]
    handles.append(plt.Line2D([0], [0], marker="D", color="w", markerfacecolor="#111827", markersize=6.2, label="Mean RSSI"))
    ax.legend(handles=handles, loc="lower left", ncol=4, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Boxplot Distribusi RSSI 3-Port — Terobosan Part Baja TAG #05 (2 Des 2026)",
        "Penyempitan fluktuasi ke SD 0,28–0,34 dB di posisi seimbang vs. lonjakan deviasi & drop Port 3 saat rotasi yaw",
        "TAHAP 1 LULUS",
        COLOR_OK,
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def plot_stage1_dec3_full_timeline(rows_dec3: list, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.2, 5.9))
    start_s, end_s = "2026-12-03 11:25:00", "2026-12-03 12:04:00"
    phases = [
        ("2026-12-03 11:25:50", "2026-12-03 11:27:00", "U05\nTengah", "#dcfce7"),
        ("2026-12-03 11:28:30", "2026-12-03 11:36:30", "U09 Pojok Jauh\n(Lebar / Sempit / Geser)", "#fef3c7"),
        ("2026-12-03 11:39:00", "2026-12-03 11:45:30", "U07 Uji A-B-A\n(Sempit–Lebar–Sempit)", "#dbeafe"),
        ("2026-12-03 11:47:20", "2026-12-03 11:56:40", "U01 Blind Spot →\nMasuk 20–25 cm Tenang", "#fee2e2"),
        ("2026-12-03 12:01:00", "2026-12-03 12:03:00", "U03 Masuk\n10–15 cm", "#e0e7ff"),
    ]
    for s, e, lbl, col in phases:
        ds, de = parse_ts(s), parse_ts(e)
        ax.axvspan(ds, de, color=col, alpha=0.52, zorder=0)
        mid = ds + (de - ds) / 2
        ax.text(
            mid,
            -63.8,
            lbl,
            ha="center",
            va="top",
            fontsize=8.2,
            fontweight="bold",
            color="#0f172a",
            bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor="#94a3b8", alpha=0.92),
        )

    for port in (1, 2, 3):
        xs, ys = bin_series(rows_dec3, port, start_s, end_s, bin_sec=4)
        ax.plot(xs, ys, color=PORT_COLORS[port], lw=1.55, alpha=0.92, label=f"{PORT_LABELS[port]} (median 4 dtk)", zorder=3)

    ax.axhline(-79.0, color="#6c757d", ls=":", lw=1.1, label="Ambang RSSI Tahap 1 (-79,0 dBm)")
    ax.set_ylim(-84.0, -62.8)
    ax.set_xlim(parse_ts(start_s), parse_ts(end_s))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M"))
    ax.xaxis.set_major_locator(mdates.MinuteLocator(interval=5))
    ax.set_xlabel("Waktu Lokal Bengkel (WITA, 3 Desember 2026)")
    ax.set_ylabel("RSSI TAG #05 (dBm)")
    ax.legend(loc="lower left", ncol=2, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Full Timeline Kronologis RSSI Uji Cakupan Sudut Tahap 1 (3 Des 2026)",
        "TAG #05 di atas part baja (z ≈ 0,30 m, Δh = 1,15 m) | 24.762 baris (wita_timestamp): U05, U09, U07, U01, U03",
        "TAHAP 1 LULUS",
        COLOR_OK,
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def plot_stage1_dec3_corner_boxplot(rows_dec3: list, out_path: Path) -> None:
    key_windows = [w for w in STAGE1_DEC3_WINDOWS if w[5]]
    fig, ax = plt.subplots(figsize=(13.4, 6.1))
    group_x = np.arange(len(key_windows)) * 4.2
    offsets = {1: -1.0, 2: 0.0, 3: 1.0}

    for g_idx, (lbl, s, e, _, _, _) in enumerate(key_windows):
        for port in (1, 2, 3):
            vals = filter_window(rows_dec3, s, e, port=port)
            pos = group_x[g_idx] + offsets[port]
            if not vals:
                ax.text(pos, -82.2, "0", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color="#991b1b")
                continue
            bp = ax.boxplot(
                [vals],
                positions=[pos],
                widths=0.76,
                patch_artist=True,
                showfliers=True,
                flierprops=dict(marker="o", markersize=2.0, alpha=0.35, markerfacecolor="#64748b", markeredgecolor="none"),
                medianprops=dict(color="#111827", lw=1.5),
                whiskerprops=dict(color="#475569", lw=1.0),
                capprops=dict(color="#475569", lw=1.0),
            )
            bp["boxes"][0].set_facecolor(PORT_COLORS[port])
            bp["boxes"][0].set_alpha(0.55)
            bp["boxes"][0].set_edgecolor("#0f172a")
            mu = float(np.mean(vals))
            ax.scatter([pos], [mu], marker="D", s=24, color="#111827", zorder=6)
            ax.text(pos, max(vals) + 0.3, f"{fmt_id(mu, 1)}", ha="center", va="bottom", fontsize=6.8, fontweight="bold")

    ax.axhline(-79.0, color="#b91c1c", ls="--", lw=1.3, label="Ambang kelulusan RSSI Tahap 1 (-79,0 dBm)")
    ax.set_xticks(group_x)
    ax.set_xticklabels([w[0] for w in key_windows], fontsize=8.4, fontweight="bold")
    ax.set_ylim(-83.5, -64.5)
    ax.set_ylabel("Distribusi RSSI 3-Port (dBm)")
    ax.set_xlabel("Kondisi Uji Sudut Kunci Tahap 1 (3 Desember 2026, jendela 20–30 dtk)")
    handles = [mpatches.Patch(facecolor=PORT_COLORS[p], alpha=0.65, edgecolor="#0f172a", label=PORT_LABELS[p]) for p in (1, 2, 3)]
    handles.append(plt.Line2D([0], [0], color="#b91c1c", ls="--", lw=1.3, label="Ambang RSSI (-79,0 dBm)"))
    ax.legend(handles=handles, loc="upper right", ncol=2, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Boxplot Distribusi RSSI 3-Port pada Kondisi Uji Sudut Kunci Tahap 1 (3 Des 2026)",
        "Kontras langsung kondisi LULUS (sisi lebar 86 mm & inset aman) vs. NULL/BLIND SPOT (sisi sempit 25 mm & U01 nominal)",
        "TAHAP 1 LULUS",
        COLOR_OK,
    )
    fig.subplots_adjust(top=0.85)
    save_fig(fig, out_path)


def plot_stage1_dec3_corner_read_rate(rows_dec3: list, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.6, 6.4))
    x = np.arange(len(STAGE1_DEC3_WINDOWS))
    width = 0.26

    for idx, port in enumerate((1, 2, 3)):
        hz_vals = []
        for _, s, e, dur_s, _, _ in STAGE1_DEC3_WINDOWS:
            cnt = len(filter_window(rows_dec3, s, e, port=port))
            hz_vals.append(cnt / float(dur_s))
        offset = (idx - 1) * width
        ax.bar(
            x + offset,
            hz_vals,
            width=width * 0.92,
            color=PORT_COLORS[port],
            alpha=0.86,
            edgecolor="#0f172a",
            lw=0.6,
            label=PORT_LABELS[port],
            zorder=3,
        )

    ax.axhspan(2.0, 3.0, color="#fef3c7", alpha=0.45, zorder=1, label="Rentang ambang kelulusan Tahap 1 (2–3 Hz)")
    ax.axhline(2.0, color="#d97706", ls="--", lw=1.1, zorder=2)
    ax.axhline(3.0, color="#15803d", ls="--", lw=1.1, zorder=2)

    for idx, (_, s, e, dur_s, status, _) in enumerate(STAGE1_DEC3_WINDOWS):
        max_hz = max(len(filter_window(rows_dec3, s, e, port=p)) / float(dur_s) for p in (1, 2, 3))
        col = COLOR_OK if status == "LULUS" else COLOR_WARN
        ax.text(idx, max_hz + 0.18, status, ha="center", va="bottom", fontsize=7.1, fontweight="bold", color=col)

    ax.set_xticks(x)
    ax.set_xticklabels([w[0].replace("\n", " ") for w in STAGE1_DEC3_WINDOWS], rotation=28, ha="right", fontsize=8.0)
    ax.set_ylim(0.0, 8.3)
    ax.set_ylabel("Laju Baca per Port (Hz = bacaan / detik)")
    ax.set_xlabel("Seluruh 16 Jendela Pengujian Titik Sudut & Sensitivitas Yaw (3 Desember 2026)")
    ax.legend(loc="upper right", ncol=2, frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        "Pengujian Titik Sudut Tahap 1: Laju Baca (Hz) 3-Port pada 16 Kondisi Uji",
        "Seluruh sudut tervalidasi mencapai 5,40–6,50 Hz serempak per port pada sisi lebar 86 mm & inset aman U01/U03",
        "TAHAP 1 LULUS",
        COLOR_OK,
    )
    fig.subplots_adjust(top=0.85, bottom=0.22)
    save_fig(fig, out_path)


# ---------------------------------------------------------------------------
# Per-Port (1 Chart = 1 Antenna/Port) Reusable Generators (27 PNGs)
# ---------------------------------------------------------------------------
def plot_single_port_timeline(
    rows: list,
    port: int,
    start_s: str,
    end_s: str,
    xlim_start_s: str,
    xlim_end_s: str,
    phases: list[tuple[str, str, str, str]],
    bin_sec: int,
    ymin: float,
    ymax: float,
    title: str,
    subtitle: str,
    xlabel: str,
    ylabel: str,
    badge_text: str,
    badge_bg: str,
    out_path: Path,
    major_interval_min: int | None = None,
    ts_fmt: str = "%H:%M",
    stagger_phases: bool = False,
    threshold_dbm: float | None = -79.0,
) -> None:
    fig, ax = plt.subplots(figsize=(13.2, 6.1))
    p_rows = [(dt, rssi) for ts_s, dt, p, rssi, _ in rows if p == port and start_s <= ts_s <= end_s]
    raw_x = [r[0] for r in p_rows]
    raw_y = [r[1] for r in p_rows]

    step = max(1, len(raw_x) // 7500)
    if raw_x:
        ax.scatter(
            raw_x[::step],
            raw_y[::step],
            s=7,
            alpha=0.22,
            color=PORT_COLORS[port],
            edgecolors="none",
            label=f"Sampel mentah {PORT_LABELS[port]} (N = {fmt_int_id(len(raw_x))})",
            zorder=2,
        )
    bx, by = bin_series(rows, port, start_s, end_s, bin_sec=bin_sec)
    if bx:
        ax.plot(bx, by, color="#111827", lw=1.45, alpha=0.90, label=f"Median bergulir {bin_sec} dtk", zorder=4)

    for idx, (s, e, lbl, col) in enumerate(phases):
        ds, de = parse_ts(s), parse_ts(e)
        cnt = len(filter_window(rows, s, e, port=port))
        ax.axvspan(ds, de, color=col, alpha=0.46, zorder=0)
        mid = ds + (de - ds) / 2
        y_lbl = (ymax - 0.45) if (not stagger_phases or idx % 2 == 0) else (ymax - 2.65)
        cnt_tag = f"n={fmt_int_id(cnt)}" if cnt > 0 else "n=0 (putus)"
        txt_col = "#991b1b" if cnt == 0 else "#0f172a"
        edge_col = "#dc2626" if cnt == 0 else "#94a3b8"
        ax.text(
            mid,
            y_lbl,
            f"{lbl}\n[{cnt_tag}]",
            ha="center",
            va="top",
            fontsize=7.6,
            fontweight="bold",
            color=txt_col,
            bbox=dict(boxstyle="round,pad=0.17", facecolor="white", edgecolor=edge_col, lw=0.75, alpha=0.93),
            zorder=6,
        )

    if threshold_dbm is not None:
        ax.axhline(
            threshold_dbm,
            color="#6c757d",
            ls=":",
            lw=1.15,
            label=f"Ambang praktis ({fmt_id(threshold_dbm, 1)} dBm)",
            zorder=3,
        )

    ax.set_ylim(ymin, ymax)
    ax.set_xlim(parse_ts(xlim_start_s), parse_ts(xlim_end_s))
    ax.xaxis.set_major_formatter(mdates.DateFormatter(ts_fmt))
    if major_interval_min is not None:
        ax.xaxis.set_major_locator(mdates.MinuteLocator(interval=major_interval_min))
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.14),
        ncol=3,
        frameon=True,
        facecolor="white",
        framealpha=0.95,
    )
    add_header_and_badge(fig, title, subtitle, badge_text, badge_bg)
    fig.subplots_adjust(top=0.85, bottom=0.21)
    save_fig(fig, out_path)


def plot_single_port_window_boxplot(
    rows: list,
    port: int,
    windows: list[tuple[str, str, str]],
    ymin: float,
    ymax: float,
    title: str,
    subtitle: str,
    xlabel: str,
    ylabel: str,
    badge_text: str,
    badge_bg: str,
    out_path: Path,
    threshold_dbm: float | None = None,
    use_tmean: bool = True,
) -> None:
    fig_w = 13.8 if len(windows) >= 7 else 12.8
    fig, ax = plt.subplots(figsize=(fig_w, 6.2))
    positions = np.arange(1, len(windows) + 1)
    labels = [w[0] for w in windows]

    trend_x: list[float] = []
    trend_y: list[float] = []
    mean_x: list[float] = []
    mean_y: list[float] = []
    has_zero = False

    for idx, (lbl, s, e) in enumerate(windows):
        pos = float(positions[idx])
        vals = filter_window(rows, s, e, port=port)
        if not vals:
            has_zero = True
            ax.text(
                pos,
                ymin + (ymax - ymin) * 0.22,
                "0 reads\n(blind / null)",
                ha="center",
                va="center",
                fontsize=8.1,
                fontweight="bold",
                color="#991b1b",
                bbox=dict(boxstyle="round,pad=0.25", facecolor="#fee2e2", edgecolor="#dc2626"),
                zorder=6,
            )
            continue

        bp = ax.boxplot(
            [vals],
            positions=[pos],
            widths=0.50,
            patch_artist=True,
            showfliers=True,
            flierprops=dict(marker="o", markersize=2.6, alpha=0.35, markerfacecolor="#64748b", markeredgecolor="none"),
            medianprops=dict(color="#111827", lw=1.8),
            whiskerprops=dict(color="#475569", lw=1.1),
            capprops=dict(color="#475569", lw=1.1),
        )
        bp["boxes"][0].set_facecolor(PORT_COLORS[port])
        bp["boxes"][0].set_alpha(0.48)
        bp["boxes"][0].set_edgecolor("#0f172a")

        mu = float(np.mean(vals))
        tm = truncated_mean_ceil(vals)
        sd = sample_std(vals)
        mean_x.append(pos)
        mean_y.append(mu)
        trend_x.append(pos)
        trend_y.append(tm if use_tmean else mu)

        top_val = tm if use_tmean else mu
        top_prefix = "tm" if use_tmean else "μ"
        ax.text(
            pos,
            max(vals) + 0.35,
            f"{top_prefix} {fmt_id(top_val, 2)}",
            ha="center",
            va="bottom",
            fontsize=8.0,
            fontweight="bold",
            color="#0f172a",
            bbox=dict(boxstyle="round,pad=0.10", facecolor="white", edgecolor="none", alpha=0.88),
            zorder=7,
        )
        ax.text(
            pos,
            min(vals) - 0.38,
            f"n={len(vals)}\nσ={fmt_id(sd, 2)}",
            ha="center",
            va="top",
            fontsize=7.6,
            color="#334155",
            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.90),
            zorder=7,
        )

    if mean_x:
        ax.plot(
            mean_x,
            mean_y,
            marker="s",
            markersize=5.2,
            ls="none",
            color="#f59e0b",
            markeredgecolor="#78350f",
            label="Mean mentah",
            zorder=5,
        )
    if trend_x and use_tmean:
        ax.plot(
            trend_x,
            trend_y,
            marker="D",
            markersize=6.0,
            ls="-",
            lw=1.55,
            color="#111827",
            markerfacecolor=PORT_COLORS[port],
            label="Truncated Mean (α = 0,20; ceil)",
            zorder=6,
        )

    if threshold_dbm is not None:
        ax.axhline(
            threshold_dbm,
            color="#b91c1c",
            ls="--",
            lw=1.25,
            label=f"Ambang RSSI ({fmt_id(threshold_dbm, 1)} dBm)",
            zorder=2,
        )

    ax.set_xticks(positions)
    ax.set_xticklabels(labels, fontsize=8.1 if len(windows) >= 7 else 8.8, fontweight="bold")
    ax.set_xlim(0.35, len(windows) + 0.65)
    ax.set_ylim(ymin, ymax)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)

    handles, _ = ax.get_legend_handles_labels()
    handles.insert(0, mpatches.Patch(facecolor=PORT_COLORS[port], alpha=0.55, edgecolor="#0f172a", label=f"IQR & Whisker {PORT_LABELS[port]}"))
    if has_zero:
        handles.append(mpatches.Patch(facecolor="#fee2e2", edgecolor="#dc2626", label="0 reads (blind spot / null)"))
    ax.legend(
        handles=handles,
        loc="upper center",
        bbox_to_anchor=(0.5, -0.16),
        ncol=min(4, len(handles)),
        frameon=True,
        facecolor="white",
        framealpha=0.95,
    )
    add_header_and_badge(fig, title, subtitle, badge_text, badge_bg)
    fig.subplots_adjust(top=0.85, bottom=0.23)
    save_fig(fig, out_path)


def plot_single_port_read_rate(rows_dec3: list, port: int, out_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(13.6, 6.5))
    x = np.arange(len(STAGE1_DEC3_WINDOWS))
    hz_vals: list[float] = []
    cnts: list[int] = []
    for _, s, e, dur_s, _, _ in STAGE1_DEC3_WINDOWS:
        c = len(filter_window(rows_dec3, s, e, port=port))
        cnts.append(c)
        hz_vals.append(c / float(dur_s))

    bar_colors = [PORT_COLORS[port] if h >= 2.0 else "#f87171" for h in hz_vals]
    bars = ax.bar(x, hz_vals, width=0.62, color=bar_colors, alpha=0.88, edgecolor="#0f172a", lw=0.75, zorder=3)

    ax.axhspan(2.0, 3.0, color="#fef3c7", alpha=0.45, zorder=1, label="Rentang ambang kelulusan Tahap 1 (2–3 Hz)")
    ax.axhline(2.0, color="#d97706", ls="--", lw=1.1, zorder=2)
    ax.axhline(3.0, color="#15803d", ls="--", lw=1.1, zorder=2)

    for b, hz, cnt in zip(bars, hz_vals, cnts):
        cx = b.get_x() + b.get_width() / 2.0
        col = "#991b1b" if hz < 2.0 else "#0f172a"
        ax.text(
            cx,
            hz + 0.16,
            f"{fmt_id(hz, 2)}\n(n={cnt})",
            ha="center",
            va="bottom",
            fontsize=7.3,
            fontweight="bold",
            color=col,
            bbox=dict(boxstyle="round,pad=0.12", facecolor="white", edgecolor="none", alpha=0.90),
            zorder=7,
        )

    ax.set_xticks(x)
    ax.set_xticklabels([w[0].replace("\n", " ") for w in STAGE1_DEC3_WINDOWS], rotation=28, ha="right", fontsize=8.0)
    ax.set_ylim(0.0, 8.9)
    ax.set_ylabel(f"Laju Baca {PORT_LABELS[port]} (Hz = bacaan / detik)")
    ax.set_xlabel("Seluruh 16 Jendela Pengujian Titik Sudut & Sensitivitas Yaw (3 Desember 2026)")

    handles = [
        mpatches.Patch(facecolor=PORT_COLORS[port], alpha=0.88, edgecolor="#0f172a", label=f"{PORT_LABELS[port]} ≥ 2,0 Hz (memenuhi ambang)"),
        mpatches.Patch(facecolor="#f87171", alpha=0.88, edgecolor="#0f172a", label=f"{PORT_LABELS[port]} < 2,0 Hz (drop / null / blind spot)"),
        mpatches.Patch(facecolor="#fef3c7", alpha=0.65, edgecolor="#d97706", label="Rentang ambang Tahap 1 (2–3 Hz)"),
    ]
    ax.legend(handles=handles, loc="upper right", frameon=True, facecolor="white", framealpha=0.95)
    add_header_and_badge(
        fig,
        f"Pengujian Titik Sudut Tahap 1 ({PORT_LABELS[port]}): Laju Baca 16 Kondisi Uji",
        f"3 Desember 2026 (TAG #05, z ≈ 0,30 m, Δh = 1,15 m) | Skala Y seragam 0–8,9 Hz antar-port",
        f"TAHAP 1 — A{port} (PORT {port})",
        PORT_COLORS[port],
    )
    fig.subplots_adjust(top=0.85, bottom=0.22)
    save_fig(fig, out_path)


def generate_stage2_per_port(rows: list) -> list[Path]:
    out: list[Path] = []
    full_phases = [
        ("2026-12-04 13:45:48", "2026-12-04 14:02:00", "Bring-up &\nMover", "#e9ecef"),
        ("2026-12-04 14:03:30", "2026-12-04 14:43:30", "A1: 11 Titik\n(Pra-Kunci)", "#dbeafe"),
        ("2026-12-04 14:48:00", "2026-12-04 15:25:30", "A3: 11 Titik\n(Yaw Ad-hoc)", "#dcfce7"),
        ("2026-12-04 15:29:00", "2026-12-04 15:46:30", "Uji Yaw\n3,50 m", "#fef3c7"),
        ("2026-12-04 16:04:00", "2026-12-04 16:07:00", "Kunci\nT05", "#ede9fe"),
        ("2026-12-04 16:10:00", "2026-12-04 16:42:00", "A2: 6 Titik\n(Terkunci)", "#fee2e2"),
        ("2026-12-04 16:44:00", "2026-12-04 16:56:30", "Uji 2D\nProvisional", "#e0f2fe"),
    ]
    eval2d_phases = [
        (s, e, short_lbl, col)
        for (_, short_lbl, _, s, e), col in zip(
            EVAL2D_WINDOWS, ["#dbeafe", "#fee2e2", "#fef3c7", "#e0e7ff", "#dcfce7"]
        )
    ]
    eval2d_box_wins = [(full_lbl, s, e) for full_lbl, _, _, s, e in EVAL2D_WINDOWS]

    for port in (1, 2, 3):
        suf = f"a{port}_p{port}"

        p = CHARTS_STAGE2_PER_PORT_DIR / f"tahap2_hari1_20261204_full_timeline_rssi_{suf}.png"
        plot_single_port_timeline(
            rows=rows,
            port=port,
            start_s="2026-12-04 13:45:00",
            end_s="2026-12-04 16:57:00",
            xlim_start_s="2026-12-04 13:42:00",
            xlim_end_s="2026-12-04 17:00:00",
            phases=full_phases,
            bin_sec=10,
            ymin=-86.0,
            ymax=-61.0,
            title=f"Full Timeline Kronologis RSSI Tahap 2 Hari-1 — {PORT_LABELS[port]} (TAG #05)",
            subtitle="Setup v2 (4 Des 2026, Δh = 1,25 m, received_at_wita) | Raw scatter + median 10 dtk, skala Y seragam antar-port",
            xlabel="Waktu Lokal Bengkel (WITA, 4 Desember 2026)",
            ylabel=f"RSSI {PORT_LABELS[port]} (dBm)",
            badge_text=f"TAHAP 2A — A{port} (PORT {port})",
            badge_bg=PORT_COLORS[port],
            out_path=p,
            major_interval_min=15,
            ts_fmt="%H:%M",
            stagger_phases=False,
        )
        out.append(p)

        p = CHARTS_STAGE2_PER_PORT_DIR / f"eval2d_provisional_timeline_rssi_{suf}.png"
        plot_single_port_timeline(
            rows=rows,
            port=port,
            start_s="2026-12-04 16:43:30",
            end_s="2026-12-04 16:56:40",
            xlim_start_s="2026-12-04 16:43:00",
            xlim_end_s="2026-12-04 16:57:05",
            phases=eval2d_phases,
            bin_sec=3,
            ymin=-85.5,
            ymax=-58.5,
            title=f"Timeline Kronologis Pengujian Titik 2D Provisional — {PORT_LABELS[port]}",
            subtitle="Orientasi terkunci menghadap A2 (4 Des 16:43–16:56 WITA) | Raw scatter + median 3 dtk, skala Y seragam antar-port",
            xlabel="Waktu Lokal Bengkel (WITA, 4 Desember 2026)",
            ylabel=f"RSSI {PORT_LABELS[port]} (dBm)",
            badge_text=f"PROVISIONAL 2D — A{port} (PORT {port})",
            badge_bg=PORT_COLORS[port],
            out_path=p,
            major_interval_min=None,
            ts_fmt="%H:%M:%S",
            stagger_phases=True,
        )
        out.append(p)

        p = CHARTS_STAGE2_PER_PORT_DIR / f"eval2d_provisional_rssi_boxplot_{suf}.png"
        plot_single_port_window_boxplot(
            rows=rows,
            port=port,
            windows=eval2d_box_wins,
            ymin=-88.8,
            ymax=-61.8,
            title=f"Boxplot Distribusi RSSI Pengujian Titik 2D Provisional — {PORT_LABELS[port]}",
            subtitle="4 Des 2026 (orientasi terkunci A2-facing, Δh = 1,25 m) | Skala Y seragam antar-port dengan Truncated Mean α=0,20",
            xlabel="Titik Uji 2D Provisional (T05 → T01 nominal → geser → T01' settled)",
            ylabel=f"Distribusi RSSI {PORT_LABELS[port]} (dBm)",
            badge_text=f"PROVISIONAL 2D — A{port} (PORT {port})",
            badge_bg=PORT_COLORS[port],
            out_path=p,
            threshold_dbm=-79.0,
            use_tmean=True,
        )
        out.append(p)

    return out


def generate_stage1_per_port(rows_dec2_all: list, rows_dec2_t05: list, rows_dec3_t05: list) -> list[Path]:
    out: list[Path] = []
    dec2_phases = [
        ("2026-12-02 13:01:00", "2026-12-02 13:52:00", "Audit &\nCoax Swap", "#fee2e2"),
        ("2026-12-02 13:54:00", "2026-12-02 14:30:00", "Klaster 7 Tag\nLantai z=0", "#e9ecef"),
        ("2026-12-02 14:32:00", "2026-12-02 15:28:00", "U05 Non-Logam\n(P2 Tercekik)", "#fef3c7"),
        ("2026-12-02 15:30:00", "2026-12-02 16:26:00", "Cek 2 RF\n(Mode 8/M8/S0)", "#dbeafe"),
        ("2026-12-02 17:24:00", "2026-12-02 17:38:00", "Part Baja\nTAG #05", "#dcfce7"),
    ]
    dec2_steel_phases = [
        ("2026-12-02 17:27:10", "2026-12-02 17:29:35", "Statis 146 dtk", "#dcfce7"),
        ("2026-12-02 17:33:20", "2026-12-02 17:33:57", "Geser Titik", "#dbeafe"),
        ("2026-12-02 17:34:25", "2026-12-02 17:34:46", "Putar Yaw", "#fee2e2"),
        ("2026-12-02 17:35:40", "2026-12-02 17:35:52", "Pulih 100%", "#dcfce7"),
    ]
    dec3_phases = [
        ("2026-12-03 11:25:50", "2026-12-03 11:27:00", "U05\nTengah", "#dcfce7"),
        ("2026-12-03 11:28:30", "2026-12-03 11:36:30", "U09 Pojok Jauh\n(Lebar/Sempit)", "#fef3c7"),
        ("2026-12-03 11:39:00", "2026-12-03 11:45:30", "U07 Uji A-B-A\n(Sempit–Lebar)", "#dbeafe"),
        ("2026-12-03 11:47:20", "2026-12-03 11:56:40", "U01 Blind →\nMasuk Tenang", "#fee2e2"),
        ("2026-12-03 12:01:00", "2026-12-03 12:03:00", "U03 Masuk\n10–15 cm", "#e0e7ff"),
    ]
    dec3_key_box_wins = [(w[0], w[1], w[2]) for w in STAGE1_DEC3_WINDOWS if w[5]]

    for port in (1, 2, 3):
        suf = f"a{port}_p{port}"

        p = CHARTS_STAGE1_PER_PORT_DIR / f"tahap1_20261202_full_timeline_rssi_{suf}.png"
        plot_single_port_timeline(
            rows=rows_dec2_all,
            port=port,
            start_s="2026-12-02 11:29:00",
            end_s="2026-12-02 17:42:00",
            xlim_start_s="2026-12-02 11:24:00",
            xlim_end_s="2026-12-02 17:48:00",
            phases=dec2_phases,
            bin_sec=15,
            ymin=-86.0,
            ymax=-56.0,
            title=f"Full Timeline Kronologis RSSI Tahap 1 Hari-1 (2 Des) — {PORT_LABELS[port]}",
            subtitle="Setup v2 (2 Des 2026, seluruh EPC, wita_timestamp) | Raw scatter + median 15 dtk, skala Y seragam antar-port",
            xlabel="Waktu Lokal Bengkel (WITA, 2 Desember 2026)",
            ylabel=f"RSSI {PORT_LABELS[port]} (dBm)",
            badge_text=f"TAHAP 1 — A{port} (PORT {port})",
            badge_bg=PORT_COLORS[port],
            out_path=p,
            major_interval_min=30,
            ts_fmt="%H:%M",
            stagger_phases=False,
        )
        out.append(p)

        p = CHARTS_STAGE1_PER_PORT_DIR / f"tahap1_20261202_steel_part_timeline_rssi_{suf}.png"
        plot_single_port_timeline(
            rows=rows_dec2_t05,
            port=port,
            start_s="2026-12-02 17:26:45",
            end_s="2026-12-02 17:36:15",
            xlim_start_s="2026-12-02 17:26:25",
            xlim_end_s="2026-12-02 17:36:35",
            phases=dec2_steel_phases,
            bin_sec=2,
            ymin=-83.0,
            ymax=-68.0,
            title=f"Timeline Terobosan Ground-Plane Part Baja TAG #05 (2 Des) — {PORT_LABELS[port]}",
            subtitle="TAG #05 datar (+Z) di atas part baja (z ≈ 0,30 m, Δh = 1,15 m) | Raw scatter + median 2 dtk, skala Y seragam",
            xlabel="Waktu Lokal Bengkel (WITA, 2 Desember 2026)",
            ylabel=f"RSSI {PORT_LABELS[port]} (dBm)",
            badge_text=f"TAHAP 1 — A{port} (PORT {port})",
            badge_bg=PORT_COLORS[port],
            out_path=p,
            major_interval_min=None,
            ts_fmt="%H:%M:%S",
            stagger_phases=False,
        )
        out.append(p)

        p = CHARTS_STAGE1_PER_PORT_DIR / f"tahap1_20261202_steel_part_rssi_boxplot_{suf}.png"
        plot_single_port_window_boxplot(
            rows=rows_dec2_t05,
            port=port,
            windows=STAGE1_DEC2_STEEL_WINDOWS,
            ymin=-83.5,
            ymax=-69.5,
            title=f"Boxplot Distribusi RSSI Terobosan Part Baja TAG #05 (2 Des) — {PORT_LABELS[port]}",
            subtitle="5 jendela uji part baja (z ≈ 0,30 m, Δh = 1,15 m) | Skala Y seragam antar-port",
            xlabel="Jendela Uji Part Baja TAG #05 (2 Desember 2026)",
            ylabel=f"Distribusi RSSI {PORT_LABELS[port]} (dBm)",
            badge_text=f"TAHAP 1 — A{port} (PORT {port})",
            badge_bg=PORT_COLORS[port],
            out_path=p,
            threshold_dbm=-79.0,
            use_tmean=False,
        )
        out.append(p)

        p = CHARTS_STAGE1_PER_PORT_DIR / f"tahap1_20261203_full_timeline_rssi_{suf}.png"
        plot_single_port_timeline(
            rows=rows_dec3_t05,
            port=port,
            start_s="2026-12-03 11:25:00",
            end_s="2026-12-03 12:04:00",
            xlim_start_s="2026-12-03 11:24:00",
            xlim_end_s="2026-12-03 12:05:00",
            phases=dec3_phases,
            bin_sec=4,
            ymin=-84.5,
            ymax=-60.0,
            title=f"Full Timeline Kronologis Uji Cakupan Sudut Tahap 1 (3 Des) — {PORT_LABELS[port]}",
            subtitle="TAG #05 di atas part baja (z ≈ 0,30 m, wita_timestamp) | Raw scatter + median 4 dtk, skala Y seragam",
            xlabel="Waktu Lokal Bengkel (WITA, 3 Desember 2026)",
            ylabel=f"RSSI {PORT_LABELS[port]} (dBm)",
            badge_text=f"TAHAP 1 — A{port} (PORT {port})",
            badge_bg=PORT_COLORS[port],
            out_path=p,
            major_interval_min=5,
            ts_fmt="%H:%M",
            stagger_phases=False,
        )
        out.append(p)

        p = CHARTS_STAGE1_PER_PORT_DIR / f"tahap1_20261203_corner_tests_rssi_boxplot_{suf}.png"
        plot_single_port_window_boxplot(
            rows=rows_dec3_t05,
            port=port,
            windows=dec3_key_box_wins,
            ymin=-84.5,
            ymax=-63.5,
            title=f"Boxplot RSSI Kondisi Uji Sudut Kunci Tahap 1 (3 Des) — {PORT_LABELS[port]}",
            subtitle="8 kondisi uji sudut kunci (jendela 20–30 dtk) | Menampilkan kontras LULUS vs. NULL/BLIND SPOT spesifik port",
            xlabel="Kondisi Uji Sudut Kunci Tahap 1 (3 Desember 2026)",
            ylabel=f"Distribusi RSSI {PORT_LABELS[port]} (dBm)",
            badge_text=f"TAHAP 1 — A{port} (PORT {port})",
            badge_bg=PORT_COLORS[port],
            out_path=p,
            threshold_dbm=-79.0,
            use_tmean=False,
        )
        out.append(p)

        p = CHARTS_STAGE1_PER_PORT_DIR / f"tahap1_20261203_corner_tests_read_rate_{suf}.png"
        plot_single_port_read_rate(rows_dec3_t05, port=port, out_path=p)
        out.append(p)

    return out


# ---------------------------------------------------------------------------
# Main Orchestration & Parity Verification
# ---------------------------------------------------------------------------
def run_stage2(verify_stats: bool, per_port_only: bool = False) -> list[Path]:
    csv_path = DATASETS_DIR / "raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv"
    rows = load_csv_rows(csv_path, ts_col="received_at_wita", epc_filter=TAG05_EPC)

    # Compute canonical 1D stats for A1, A2, A3
    a1_d = [w[0] for w in A1_CLEAN_WINDOWS]
    a1_tm = [truncated_mean_ceil(filter_window(rows, s, e, port=1)) for _, s, e in A1_CLEAN_WINDOWS]
    a1_ols_all = fit_3d_ldpl(a1_d, a1_tm)
    core_set = {1.00, 1.50, 2.00, 2.50, 3.00, 3.50}
    a1_core_idx = [i for i, d in enumerate(a1_d) if d in core_set]
    a1_ols_core = fit_3d_ldpl([a1_d[i] for i in a1_core_idx], [a1_tm[i] for i in a1_core_idx])

    a2_d = [w[0] for w in A2_CLEAN_WINDOWS]
    a2_tm = [truncated_mean_ceil(filter_window(rows, s, e, port=2)) for _, s, e in A2_CLEAN_WINDOWS]
    a2_ols = fit_3d_ldpl(a2_d, a2_tm)

    a3_d = [w[0] for w in A3_DIAG_WINDOWS]
    a3_tm = [truncated_mean_ceil(filter_window(rows, s, e, port=3)) for _, s, e in A3_DIAG_WINDOWS]
    a3_ols_all = fit_3d_ldpl(a3_d, a3_tm)
    a3_core_idx = [i for i, d in enumerate(a3_d) if d in core_set]
    a3_ols_core = fit_3d_ldpl([a3_d[i] for i in a3_core_idx], [a3_tm[i] for i in a3_core_idx])

    eval2d_res = compute_eval2d_results(rows, a2_ols)

    if verify_stats:
        print("=== STAGE 2 DAY-1 PARITY CHECK (received_at_wita, ceil alpha=0.20, Δh=1.25 m) ===")
        print(f"A1 ALL_11 : RSSI0={a1_ols_all.rssi0:.4f}, n1={a1_ols_all.n_exp:.4f}, R2={a1_ols_all.r2:.4f}, RMSE={a1_ols_all.rmse_db:.4f} dB")
        print(f"A1 CORE_6 : RSSI0={a1_ols_core.rssi0:.4f}, n1={a1_ols_core.n_exp:.4f}, R2={a1_ols_core.r2:.4f}, RMSE={a1_ols_core.rmse_db:.4f} dB")
        print(f"A2 LOCKED : RSSI0={a2_ols.rssi0:.4f}, n2={a2_ols.n_exp:.4f}, R2={a2_ols.r2:.4f}, RMSE={a2_ols.rmse_db:.4f} dB")
        print(f"A3 ALL_11 : RSSI0={a3_ols_all.rssi0:.4f}, n3={a3_ols_all.n_exp:.4f}, R2={a3_ols_all.r2:.4f}, RMSE={a3_ols_all.rmse_db:.4f} dB")
        print(f"A3 CORE_6 : RSSI0={a3_ols_core.rssi0:.4f}, n3={a3_ols_core.n_exp:.4f}, R2={a3_ols_core.r2:.4f}, RMSE={a3_ols_core.rmse_db:.4f} dB")
        for r in eval2d_res:
            if r["models"]:
                m = r["models"]
                print(
                    f"2D {r['short_lbl']:12s}: A2Cal={m['A2Cal']['err']:.2f} m | "
                    f"1-Arah={m['1-Arah']['err']:.2f} m | Backscatter={m['Backscatter']['err']:.2f} m"
                )
        # Strict assertions against published report values
        assert abs(a2_ols.rssi0 - (-71.9368)) < 1e-3, f"A2 RSSI0 mismatch: {a2_ols.rssi0}"
        assert abs(a2_ols.n_exp - 1.0213) < 1e-3, f"A2 n2 mismatch: {a2_ols.n_exp}"
        assert abs(a2_ols.r2 - 0.8346) < 1e-3, f"A2 R2 mismatch: {a2_ols.r2}"
        assert abs(a1_ols_all.n_exp - 0.823) < 2e-3, f"A1 n1 mismatch: {a1_ols_all.n_exp}"
        assert abs(a3_ols_all.n_exp - (-0.859)) < 2e-3, f"A3 n3 mismatch: {a3_ols_all.n_exp}"
        assert abs(eval2d_res[0]["models"]["A2Cal"]["err"] - 0.22) < 0.015
        assert abs(eval2d_res[4]["models"]["A2Cal"]["err"] - 0.29) < 0.015

    if per_port_only:
        return generate_stage2_per_port(rows)

    generated: list[Path] = []
    # 1. Full session timeline
    p = CHARTS_STAGE2_DIR / "tahap2_hari1_20261204_full_timeline_rssi.png"
    plot_stage2_full_session_timeline(rows, p)
    generated.append(p)

    # 2–5. Antena 1 (4 charts)
    p = CHARTS_STAGE2_DIR / "a1_full_timeline_rssi.png"
    plot_antenna_timeline(
        rows,
        port=1,
        antenna_name="Antena 1",
        start_s="2026-12-04 13:52:00",
        end_s="2026-12-04 14:44:30",
        clean_windows=A1_CLEAN_WINDOWS,
        extra_bands=[
            ("+Mover\n1,00 m", "2026-12-04 13:55:00", "2026-12-04 13:55:30", "#fecaca"),
            ("+Mover\n1,25 m", "2026-12-04 14:04:00", "2026-12-04 14:04:30", "#fecaca"),
            ("+Mover\n2,00 m", "2026-12-04 14:19:45", "2026-12-04 14:21:00", "#fecaca"),
        ],
        subtitle="11 titik F1.00–F3.50 (Yaw 0° Utara pra-kunci) + 3 jendela pallet mover dieksklusi | Δh = 1,25 m",
        badge_text="PRE_LOCK_CONTROL",
        badge_bg="#475569",
        out_path=p,
        ymin=-84.0,
        ymax=-65.8,
    )
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "a1_rssi_boxplot_and_trimming.png"
    a1_box_segs = [("1,00 m\n+Mover", "2026-12-04 13:55:00", "2026-12-04 13:55:30", True)] + [
        (f"{fmt_id(d, 2)} m", s, e, False) for d, s, e in A1_CLEAN_WINDOWS
    ]
    plot_antenna_boxplot(
        rows,
        port=1,
        antenna_name="Antena 1",
        segments=a1_box_segs,
        subtitle="Kontrol pallet mover (SD 1,77 dB) vs. 11 titik bersih F1.00–F3.50 (Yaw 0° pra-kunci, Δh = 1,25 m)",
        badge_text="PRE_LOCK_CONTROL",
        badge_bg="#475569",
        out_path=p,
    )
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "a1_ldpl_3d_regression.png"
    plot_antenna_ldpl_regression(
        antenna_name="Antena 1",
        port=1,
        d_xy_all=a1_d,
        tm_all=a1_tm,
        ols_all=a1_ols_all,
        ols_core=a1_ols_core,
        core_distances=core_set,
        subtitle="Orientasi Yaw 0° Utara (pra-kunci) | Penurunan monoton bersih namun n₁ = 0,823 < 1,1; wajib ulang menghadap A2",
        badge_text="PRE_LOCK_CONTROL",
        badge_bg="#475569",
        out_path=p,
    )
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "a1_1d_distance_prediction_test.png"
    plot_antenna_1d_prediction_test(
        antenna_name="Antena 1",
        port=1,
        d_xy_all=a1_d,
        tm_all=a1_tm,
        ols_all=a1_ols_all,
        subtitle="Evaluasi inversi jarak 1D (in-sample) pada 11 titik F1.00–F3.50 (Yaw 0° pra-kunci) vs. dual baseline",
        badge_text="PRE_LOCK_CONTROL",
        badge_bg="#475569",
        out_path=p,
    )
    generated.append(p)

    # 6–9. Antena 2 (4 charts — VALID_LOCKED)
    p = CHARTS_STAGE2_DIR / "a2_full_timeline_rssi.png"
    plot_antenna_timeline(
        rows,
        port=2,
        antenna_name="Antena 2",
        start_s="2026-12-04 16:03:00",
        end_s="2026-12-04 16:42:30",
        clean_windows=A2_CLEAN_WINDOWS,
        extra_bands=[
            ("Kunci T05\n(641)", T05_LOCK_WINDOW[1], T05_LOCK_WINDOW[2], "#ede9fe"),
            ("+Pallet Mover\n(Eksklusi)", A2_MOVER_WINDOW[1], A2_MOVER_WINDOW[2], "#fecaca"),
        ],
        subtitle="Orientasi terkunci menghadap A2 (sisi lebar 86 mm) | 6 titik valid (2,75 m substitusi 3,50 m terhalang)",
        badge_text="VALID_LOCKED",
        badge_bg=COLOR_OK,
        out_path=p,
        ymin=-84.5,
        ymax=-66.0,
    )
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "a2_rssi_boxplot_and_trimming.png"
    a2_box_segs = [(A2_MOVER_WINDOW[0], A2_MOVER_WINDOW[1], A2_MOVER_WINDOW[2], True)] + [
        (f"{fmt_id(d, 2)} m" + ("\n(Sub 3,5m)" if d == 2.75 else "\n(Tersensor)" if d == 3.00 else ""), s, e, False)
        for d, s, e in A2_CLEAN_WINDOWS
    ]
    plot_antenna_boxplot(
        rows,
        port=2,
        antenna_name="Antena 2",
        segments=a2_box_segs,
        subtitle="Kontrol pallet mover vs. 6 titik terkunci A2-facing (Δh = 1,25 m) | Sorotan left-censoring di 3,00 m",
        badge_text="VALID_LOCKED",
        badge_bg=COLOR_OK,
        out_path=p,
        censor_label="3,00 m",
    )
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "a2_ldpl_3d_regression.png"
    plot_antenna_ldpl_regression(
        antenna_name="Antena 2",
        port=2,
        d_xy_all=a2_d,
        tm_all=a2_tm,
        ols_all=a2_ols,
        ols_core=None,
        core_distances=None,
        subtitle="Orientasi terkunci menghadap A2 (6 titik, 1,00–3,00 m) | RSSI₀ = -71,94 dBm, n₂ = 1,021, R² = 0,8346",
        badge_text="VALID_LOCKED",
        badge_bg=COLOR_OK,
        out_path=p,
        censor_dxy=3.00,
    )
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "a2_1d_distance_prediction_test.png"
    plot_antenna_1d_prediction_test(
        antenna_name="Antena 2",
        port=2,
        d_xy_all=a2_d,
        tm_all=a2_tm,
        ols_all=a2_ols,
        subtitle="Evaluasi inversi jarak 1D (in-sample) pada 6 titik terkunci A2-facing vs. Baseline 1-Arah & Backscatter 2-Arah",
        badge_text="VALID_LOCKED",
        badge_bg=COLOR_OK,
        out_path=p,
    )
    generated.append(p)

    # 10–13. Antena 3 (4 charts — DIAGNOSTIC_INVALID_YAW)
    p = CHARTS_STAGE2_DIR / "a3_full_timeline_rssi.png"
    plot_antenna_timeline(
        rows,
        port=3,
        antenna_name="Antena 3",
        start_s="2026-12-04 14:45:00",
        end_s="2026-12-04 15:47:00",
        clean_windows=A3_DIAG_WINDOWS,
        extra_bands=[
            ("Awal\nLemah", "2026-12-04 14:48:30", "2026-12-04 14:49:15", "#fecaca"),
            ("Uji Rotasi Yaw 3,50 m\n(15:29–15:46)", "2026-12-04 15:29:00", "2026-12-04 15:46:00", "#fef3c7"),
        ],
        subtitle="11 titik yaw ad-hoc (slope negatif) dilanjutkan uji rotasi yaw 3,50 m (-4,80 dB) | Wajib ulang Hari-2",
        badge_text="DIAGNOSTIC_INVALID_YAW",
        badge_bg=COLOR_WARN,
        out_path=p,
        ymin=-84.5,
        ymax=-63.5,
    )
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "a3_rssi_boxplot_and_trimming.png"
    a3_box_segs = [(f"{fmt_id(d, 2)} m", s, e, False) for d, s, e in A3_DIAG_WINDOWS]
    plot_antenna_boxplot(
        rows,
        port=3,
        antenna_name="Antena 3",
        segments=a3_box_segs,
        subtitle="Anomali yaw ad-hoc: RSSI memantul naik pada 3,00–3,50 m disertai pelebaran SD hingga 2,72 dB",
        badge_text="DIAGNOSTIC_INVALID_YAW",
        badge_bg=COLOR_WARN,
        out_path=p,
    )
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "a3_ldpl_3d_regression.png"
    plot_antenna_ldpl_regression(
        antenna_name="Antena 3",
        port=3,
        d_xy_all=a3_d,
        tm_all=a3_tm,
        ols_all=a3_ols_all,
        ols_core=a3_ols_core,
        core_distances=core_set,
        subtitle="Diagnostik kemiringan negatif (n₃ = -0,859) akibat penyesuaian yaw ad-hoc sebelum penguncian A2-facing",
        badge_text="DIAGNOSTIC_INVALID_YAW",
        badge_bg=COLOR_WARN,
        out_path=p,
    )
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "a3_yaw_rotation_diagnostic_test.png"
    plot_a3_yaw_rotation_test(rows, p)
    generated.append(p)

    # 14–17. Provisional 2D Evaluation (4 charts)
    p = CHARTS_STAGE2_DIR / "eval2d_provisional_timeline_rssi.png"
    plot_eval2d_timeline(rows, p)
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "eval2d_provisional_rssi_boxplot.png"
    plot_eval2d_boxplot(rows, p)
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "eval2d_provisional_2d_vector_map.png"
    plot_eval2d_vector_map(eval2d_res, p)
    generated.append(p)

    p = CHARTS_STAGE2_DIR / "eval2d_provisional_error_comparison.png"
    plot_eval2d_error_bars(eval2d_res, p)
    generated.append(p)

    generated.extend(generate_stage2_per_port(rows))
    return generated


def run_stage1(verify_stats: bool, per_port_only: bool = False) -> list[Path]:
    rows_dec2_all = load_csv_rows(
        DATASETS_DIR / "raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv",
        ts_col="wita_timestamp",
    )
    rows_dec2_t05 = load_csv_rows(
        DATASETS_DIR / "raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv",
        ts_col="wita_timestamp",
        epc_filter=TAG05_EPC,
    )
    rows_dec3_t05 = load_csv_rows(
        DATASETS_DIR / "raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv",
        ts_col="wita_timestamp",
        epc_filter=TAG05_EPC,
    )

    if verify_stats:
        print("=== STAGE 1 PARITY CHECK (wita_timestamp, 2–3 Dec 2026) ===")
        c_statis = [len(filter_window(rows_dec2_t05, "2026-12-02 17:27:10", "2026-12-02 17:29:35", p)) for p in (1, 2, 3)]
        c_u01_opt = [len(filter_window(rows_dec3_t05, "2026-12-03 11:55:57", "2026-12-03 11:56:16", p)) for p in (1, 2, 3)]
        c_u03_ok = [len(filter_window(rows_dec3_t05, "2026-12-03 12:01:23", "2026-12-03 12:01:42", p)) for p in (1, 2, 3)]
        print(f"2 Des Statis 146 dtk counts : {c_statis} (expected [935, 935, 937])")
        print(f"3 Des U01 masuk tenang      : {c_u01_opt} (expected [129, 130, 130])")
        print(f"3 Des U03 masuk 10–15 cm    : {c_u03_ok} (expected [128, 127, 126])")
        assert c_statis == [935, 935, 937]
        assert c_u01_opt == [129, 130, 130]
        assert c_u03_ok == [128, 127, 126]

    generated: list[Path] = []
    if not per_port_only:
        p = CHARTS_STAGE1_DIR / "tahap1_20261202_full_timeline_rssi.png"
        plot_stage1_dec2_full_timeline(rows_dec2_all, p)
        generated.append(p)

        p = CHARTS_STAGE1_DIR / "tahap1_20261202_steel_part_timeline_rssi.png"
        plot_stage1_dec2_steel_timeline(rows_dec2_t05, p)
        generated.append(p)

        p = CHARTS_STAGE1_DIR / "tahap1_20261202_steel_part_rssi_boxplot.png"
        plot_stage1_dec2_steel_boxplot(rows_dec2_t05, p)
        generated.append(p)

        p = CHARTS_STAGE1_DIR / "tahap1_20261203_full_timeline_rssi.png"
        plot_stage1_dec3_full_timeline(rows_dec3_t05, p)
        generated.append(p)

        p = CHARTS_STAGE1_DIR / "tahap1_20261203_corner_tests_rssi_boxplot.png"
        plot_stage1_dec3_corner_boxplot(rows_dec3_t05, p)
        generated.append(p)

        p = CHARTS_STAGE1_DIR / "tahap1_20261203_corner_tests_read_rate.png"
        plot_stage1_dec3_corner_read_rate(rows_dec3_t05, p)
        generated.append(p)

    generated.extend(generate_stage1_per_port(rows_dec2_all, rows_dec2_t05, rows_dec3_t05))
    return generated


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate separated 1-chart-per-topic & per-port PNGs for Setup v2.")
    parser.add_argument("--stage1-only", action="store_true", help="Only generate Stage 1 analytical charts (6 + 18 PNGs).")
    parser.add_argument("--stage2-only", action="store_true", help="Only generate Stage 2 Day-1 charts (17 + 9 PNGs).")
    parser.add_argument("--per-port-only", action="store_true", help="Only generate the 27 per-port charts (18 Stage 1 + 9 Stage 2).")
    parser.add_argument("--verify-stats", action="store_true", help="Print and assert numerical parity against reports.")
    args = parser.parse_args()

    configure_mpl()
    outputs: list[Path] = []
    if not args.stage2_only:
        outputs.extend(run_stage1(verify_stats=args.verify_stats, per_port_only=args.per_port_only))
    if not args.stage1_only:
        outputs.extend(run_stage2(verify_stats=args.verify_stats, per_port_only=args.per_port_only))

    print(f"Generated {len(outputs)} separated PNG charts:")
    for out in outputs:
        print(f"  - {out.relative_to(CAMPAIGN_DIR)} ({out.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
