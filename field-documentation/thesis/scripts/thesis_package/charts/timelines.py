"""Chronological raw RSSI timeline charts (calibration A1-A3 and 2D grid U01-U09)."""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator
import numpy as np

from ..config import C_BORDER, C_NAVY, DPI, PORT_COLORS, PORT_NAMES, U_GRID
from ..io_utils import fmt_id, fmt_int_id, parse_ts
from .common import id_comma_formatter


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
