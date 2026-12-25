"""1D 3D-LDPL calibration curve, combination landscape, and Friis two-way backscatter comparison charts.

Supports both publication-grade 2+1 centered multi-antenna composites (with explicit
(a)/(b)/(c) subplot labels and uniform aspect ratios) and modular standalone per-antenna
PNG assets sharing identical panel drawing routines.
"""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator
import numpy as np

from ..config import (
    C_ALL,
    C_BEST,
    C_BORDER,
    C_FRIIS,
    C_NAVY,
    DPI,
    FRIIS_CABLE_LOSS_ONE_WAY_DB,
    FRIIS_FREQ_HZ,
    FRIIS_GR_DBI,
    FRIIS_GT_METAL_DBI,
    FRIIS_LOSS_FACTOR_METAL,
    FRIIS_POL_LOSS_ONE_WAY_DB,
    FRIIS_PT_DBM,
    PORT_NAMES,
)
from ..io_utils import fmt_id, fmt_int_id
from ..ldpl import compute_friis_two_way_backscatter_dbm, fit_raw_pooled_ldpl
from .common import create_2plus1_figure, id_comma_formatter

# Uniform axis bounds & modular standalone figure geometry for 1D propagation curves
D3D_AXIS_MAX = 4.0
D3D_FRIIS_MIN = 0.5
SINGLE_1D_FIGSIZE = (5.4, 4.25)
COMPOSITE_1D_FIGSIZE = (8.8, 7.25)
SUBPLOT_MARKERS = ("(a)", "(b)", "(c)")


def _left_extrap_grid(d_min_m: float, x_start: float = 1e-4) -> np.ndarray:
    """Dense left-side extrapolation grid extending smoothly to the left/top plot edge."""
    if d_min_m <= 0.05:
        return np.geomspace(x_start, d_min_m, 120)
    return np.concatenate([np.geomspace(x_start, 0.05, 80, endpoint=False), np.linspace(0.05, d_min_m, 120)])


def _apply_uniform_1d_x_axis(ax: plt.Axes, x_min: float = 0.0, x_max: float = D3D_AXIS_MAX) -> None:
    """Apply compact integer 1D distance ticks (0, 1, 2, 3, 4 m or 1, 2, 3, 4 m for Friis)."""
    ax.set_xlim(x_min, x_max)
    ax.xaxis.set_major_locator(MultipleLocator(1.0))
    ax.xaxis.set_major_formatter(id_comma_formatter(0))
    ax.set_xlabel(r"Jarak Miring 3D dari Antena, $d_{3\mathrm{D}}$ (m)", fontsize=9.6)
    ax.set_ylabel("RSSI (dBm)", fontsize=9.6)
    ax.tick_params(axis="both", labelsize=8.8)


def plot_1d_ldpl_single_antenna(
    out_path: Path,
    ant_label: str,
    ant_port: int,
    d_xy_all: list[float],
    samples_all: list[np.ndarray],
    delta_h: float,
    selected: dict[str, dict],
) -> None:
    """Plot single-panel canonical 3D-LDPL combining Kalibrasi Penuh and Kalibrasi Terbaik on d_3D."""
    d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]

    fit_all_raw = fit_raw_pooled_ldpl(d3d_all, samples_all)
    idx_best_raw = selected["BEST_COMB_K4"]["indices"]
    d3d_best_raw = [d3d_all[i] for i in idx_best_raw]
    fit_best_raw = fit_raw_pooled_ldpl(d3d_best_raw, [samples_all[i] for i in idx_best_raw])

    fig, ax = plt.subplots(figsize=(8.6, 5.4))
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

    mean_pts = [float(np.mean(arr)) for arr in samples_all]
    ax.scatter(
        d3d_all,
        mean_pts,
        s=44,
        facecolor="#ffffff",
        edgecolor=C_NAVY,
        linewidth=1.35,
        marker="o",
        label="Rata-Rata Mentah per Titik",
        zorder=7,
    )

    curves = [
        (fit_all_raw, d3d_all[0], d3d_all[-1], C_ALL, "--", 2.1, "Kalibrasi Penuh (Seluruh Titik)", 4),
        (fit_best_raw, d3d_best_raw[0], d3d_best_raw[-1], C_BEST, "-", 2.4, "Kalibrasi Terbaik (4 Titik)", 6),
    ]

    y_c_min, y_c_max = float("inf"), float("-inf")
    for fobj, d_min_m, d_max_m, col, ls, lw, clbl, zord in curves:
        x_left = _left_extrap_grid(float(d_min_m))
        y_left = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_left)
        ax.plot(x_left, y_left, color=col, ls=":", lw=1.6, alpha=0.75, zorder=3)

        x_meas = np.linspace(float(d_min_m), float(d_max_m), 180)
        y_meas = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_meas)
        ax.plot(x_meas, y_meas, color=col, ls=ls, lw=lw, label=clbl, zorder=zord)

        y_c_min = min(y_c_min, float(np.min(y_meas)))
        y_c_max = max(y_c_max, float(fobj["rssi0"] - 10.0 * fobj["n_exp"] * math.log10(0.25)), float(np.max(y_meas)))

        if float(d_max_m) < D3D_AXIS_MAX - 1e-6:
            x_right = np.linspace(float(d_max_m), D3D_AXIS_MAX, 100)
            y_right = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_right)
            ax.plot(x_right, y_right, color=col, ls=":", lw=1.6, alpha=0.75, zorder=3)
            y_c_min = min(y_c_min, float(np.min(y_right)))
            y_c_max = max(y_c_max, float(np.max(y_right)))

    ax.axvline(1.0, color="#64748b", ls=":", lw=1.0, alpha=0.65, zorder=1)
    ax.scatter(
        [1.0],
        [fit_best_raw["rssi0"]],
        marker="D",
        s=64,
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
            _fmt_row("Kalibrasi Penuh", fit_all_raw["rssi0"], fit_all_raw["n_exp"], fit_all_raw["r2_sample"], fit_all_raw["rmse_sample_db"]),
            _fmt_row("Kalibrasi Terbaik", fit_best_raw["rssi0"], fit_best_raw["n_exp"], fit_best_raw["r2_sample"], fit_best_raw["rmse_sample_db"]),
        ]
    )
    ax.text(
        0.022,
        0.032,
        eq_box,
        transform=ax.transAxes,
        fontsize=8.2,
        linespacing=1.45,
        color=C_NAVY,
        va="bottom",
        ha="left",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
        zorder=9,
    )

    _apply_uniform_1d_x_axis(ax, 0.0, D3D_AXIS_MAX)
    y_lo = min(float(np.min(all_y)), y_c_min) - 4.0
    y_hi = max(float(np.max(all_y)), y_c_max) + 1.4
    y_span = y_hi - y_lo
    ax.set_ylim(y_lo, y_hi)
    ax.yaxis.set_major_locator(MultipleLocator(2 if y_span <= 17.5 else 4))
    ax.yaxis.set_major_formatter(id_comma_formatter(0))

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
        fontsize=8.3,
        markerscale=1.0,
    )
    fig.suptitle(f"Kurva Kalibrasi 3D-LDPL {PORT_NAMES[ant_port]}", fontsize=11.8, fontweight="bold", y=0.982)

    fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.83))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Shared single-panel renderers (used identically by 2+1 composites & per-antenna PNGs)
# ---------------------------------------------------------------------------


def _draw_combination_landscape_panel(
    fig: plt.Figure,
    ax: plt.Axes,
    ant: str,
    title: str,
    recs: list[dict],
    sel: dict[str, dict],
) -> None:
    xs = np.asarray([r["n_exp"] for r in recs])
    ys = np.asarray([r["r2_sample"] for r in recs])
    ks = np.asarray([r["k_points"] for r in recs])

    sc = ax.scatter(
        xs,
        ys,
        c=ks,
        cmap="viridis",
        s=14 if ant == "A1" else 36,
        alpha=0.45 if ant == "A1" else 0.74,
        edgecolors="none",
        rasterized=(ant == "A1"),
        zorder=2,
    )
    cbar = fig.colorbar(sc, ax=ax, pad=0.025, aspect=22)
    cbar.set_label("Jumlah Titik (k)", fontsize=8.4)
    cbar.set_ticks(list(range(3, 12, 2)) if ant == "A1" else [3, 4, 5, 6])
    cbar.ax.tick_params(labelsize=8.0)

    highlights = [
        (sel["ALL_RAW"], C_ALL, "s", 74),
        (sel["BEST_COMB_K4"], C_BEST, "*", 175),
    ]
    for rec, col, mk, sz in highlights:
        ax.scatter(
            [rec["n_exp"]],
            [rec["r2_sample"]],
            color=col,
            marker=mk,
            s=sz,
            edgecolor=C_NAVY,
            linewidth=0.9,
            zorder=6,
        )

    ax.set_title(title, fontsize=10.2, pad=7)
    ax.set_xlabel(r"Eksponen Path Loss Empiris 3D-LDPL, $n_i$", fontsize=9.4)
    ax.set_ylabel(r"Koefisien Determinasi Sampel, $R^2_{\mathrm{smp}}$", fontsize=9.4)
    ax.set_ylim(-0.08, 1.05)
    ax.xaxis.set_major_formatter(id_comma_formatter(1))
    ax.yaxis.set_major_formatter(id_comma_formatter(2))
    ax.tick_params(axis="both", labelsize=8.6)


def _draw_full_calibration_panel(
    ax: plt.Axes,
    port: int,
    d_xy_all: list[float],
    samples_all: list[np.ndarray],
    delta_h: float,
    title: str,
    info_fontsize: float = 7.7,
) -> None:
    rng = np.random.default_rng(211 + port)
    d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]
    fit_all_raw = fit_raw_pooled_ldpl(d3d_all, samples_all)

    all_x = np.concatenate(
        [np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)]
    )
    all_y = np.concatenate(samples_all)
    ax.scatter(all_x, all_y, s=9, alpha=0.15, color="#2563eb", edgecolors="none", rasterized=True, label="Sampel RSSI Mentah", zorder=2)

    mean_pts = [float(np.mean(arr)) for arr in samples_all]
    ax.scatter(d3d_all, mean_pts, s=40, facecolor="#ffffff", edgecolor=C_NAVY, linewidth=1.3, marker="o", label="Rata-Rata Mentah per Titik", zorder=7)

    x_left = _left_extrap_grid(d3d_all[0])
    ax.plot(x_left, fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_left), color=C_ALL, ls=":", lw=1.6, alpha=0.75, zorder=3)

    x_meas = np.linspace(d3d_all[0], d3d_all[-1], 220)
    y_meas = fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_meas)
    ax.plot(x_meas, y_meas, color=C_ALL, ls="-", lw=2.3, label="Kalibrasi Penuh (Seluruh Titik)", zorder=5)

    y_c_min = float(np.min(y_meas))
    y_c_max = max(float(np.max(y_meas)), float(fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * math.log10(0.25)))
    if d3d_all[-1] < D3D_AXIS_MAX - 1e-6:
        x_right = np.linspace(d3d_all[-1], D3D_AXIS_MAX, 120)
        y_right = fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_right)
        ax.plot(x_right, y_right, color=C_ALL, ls=":", lw=1.6, alpha=0.75, zorder=3)
        y_c_min = min(y_c_min, float(np.min(y_right)))
        y_c_max = max(y_c_max, float(np.max(y_right)))

    ax.axvline(1.0, color="#64748b", ls=":", lw=0.95, alpha=0.7, zorder=1)
    ax.scatter(
        [1.0],
        [fit_all_raw["rssi0"]],
        marker="D",
        s=50,
        facecolor="none",
        edgecolor=C_ALL,
        linewidth=1.55,
        label=r"Titik Referensi $d_0 = 1{,}00$ m",
        zorder=8,
    )

    info_txt = (
        rf"$\mathrm{{RSSI}}_0 = {fmt_id(fit_all_raw['rssi0'], 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, "
        rf"$n = {fmt_id(fit_all_raw['n_exp'], 3).replace(',', '{,}')}$"
        "\n"
        rf"$R^2_{{\mathrm{{smp}}}} = {fmt_id(fit_all_raw['r2_sample'], 4).replace(',', '{,}')}$, "
        rf"$\sigma = {fmt_id(fit_all_raw['rmse_sample_db'], 2).replace(',', '{,}')}\ \mathrm{{dB}}$"
    )
    ax.text(
        0.028,
        0.032,
        info_txt,
        transform=ax.transAxes,
        fontsize=info_fontsize,
        linespacing=1.40,
        va="bottom",
        ha="left",
        color=C_NAVY,
        bbox=dict(boxstyle="round,pad=0.40", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
        zorder=8,
    )

    _apply_uniform_1d_x_axis(ax, 0.0, D3D_AXIS_MAX)
    y_lo = min(float(np.min(all_y)), y_c_min) - 4.2
    y_hi = max(float(np.max(all_y)), y_c_max) + 1.2
    ax.set_ylim(y_lo, y_hi)
    ax.yaxis.set_major_locator(MultipleLocator(2 if (y_hi - y_lo) <= 16.5 else 4))
    ax.yaxis.set_major_formatter(id_comma_formatter(0))
    ax.set_title(title, fontsize=10.2, pad=7)


def _draw_best_calibration_panel(
    ax: plt.Axes,
    port: int,
    d_xy_all: list[float],
    samples_all: list[np.ndarray],
    delta_h: float,
    sel: dict[str, dict],
    title: str,
    info_fontsize: float = 7.7,
) -> None:
    rng = np.random.default_rng(108 + port)
    d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]

    idx_best = sel["BEST_COMB_K4"]["indices"]
    d3d_best = [d3d_all[i] for i in idx_best]
    fit_best = fit_raw_pooled_ldpl(d3d_best, [samples_all[i] for i in idx_best])

    all_x = np.concatenate(
        [np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)]
    )
    all_y = np.concatenate(samples_all)
    ax.scatter(all_x, all_y, s=9, alpha=0.15, color="#2563eb", edgecolors="none", rasterized=True, label="Sampel RSSI Mentah", zorder=2)

    mean_pts = [float(np.mean(arr)) for arr in samples_all]
    ax.scatter(d3d_all, mean_pts, s=40, facecolor="#ffffff", edgecolor=C_NAVY, linewidth=1.3, marker="o", label="Rata-Rata Mentah per Titik", zorder=7)

    ax.scatter(
        d3d_best,
        [float(np.mean(samples_all[i])) for i in idx_best],
        s=62,
        facecolor=C_BEST,
        edgecolor=C_NAVY,
        linewidth=1.2,
        marker="s",
        label=f"Titik Kalibrasi Terpilih (k = {len(idx_best)})",
        zorder=8,
    )

    x_lo = _left_extrap_grid(float(d3d_best[0]))
    ax.plot(x_lo, fit_best["rssi0"] - 10.0 * fit_best["n_exp"] * np.log10(x_lo), color=C_BEST, ls=":", lw=1.6, alpha=0.75, zorder=3)

    x_meas = np.linspace(float(d3d_best[0]), float(d3d_best[-1]), 200)
    y_meas = fit_best["rssi0"] - 10.0 * fit_best["n_exp"] * np.log10(x_meas)
    ax.plot(x_meas, y_meas, color=C_BEST, ls="-", lw=2.4, label="Kalibrasi Terbaik (4 Titik)", zorder=6)

    y_c_min = float(np.min(y_meas))
    y_c_max = max(float(np.max(y_meas)), float(fit_best["rssi0"] - 10.0 * fit_best["n_exp"] * math.log10(0.25)))
    if float(d3d_best[-1]) < D3D_AXIS_MAX - 1e-6:
        x_rt = np.linspace(float(d3d_best[-1]), D3D_AXIS_MAX, 90)
        y_rt = fit_best["rssi0"] - 10.0 * fit_best["n_exp"] * np.log10(x_rt)
        ax.plot(x_rt, y_rt, color=C_BEST, ls=":", lw=1.6, alpha=0.75, zorder=3)
        y_c_min = min(y_c_min, float(np.min(y_rt)))
        y_c_max = max(y_c_max, float(np.max(y_rt)))

    ax.axvline(1.0, color="#64748b", ls=":", lw=0.95, alpha=0.7, zorder=1)
    ax.scatter(
        [1.0],
        [fit_best["rssi0"]],
        marker="D",
        s=50,
        facecolor="none",
        edgecolor=C_BEST,
        linewidth=1.55,
        label=r"Titik Referensi $d_0 = 1{,}00$ m",
        zorder=8,
    )

    info_txt = (
        rf"$\mathrm{{RSSI}}_0 = {fmt_id(fit_best['rssi0'], 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, "
        rf"$n = {fmt_id(fit_best['n_exp'], 3).replace(',', '{,}')}$"
        "\n"
        rf"$R^2_{{\mathrm{{smp}}}} = {fmt_id(fit_best['r2_sample'], 4).replace(',', '{,}')}$, "
        rf"$\sigma = {fmt_id(fit_best['rmse_sample_db'], 2).replace(',', '{,}')}\ \mathrm{{dB}}$"
    )
    ax.text(
        0.028,
        0.032,
        info_txt,
        transform=ax.transAxes,
        fontsize=info_fontsize,
        linespacing=1.40,
        va="bottom",
        ha="left",
        color=C_NAVY,
        bbox=dict(boxstyle="round,pad=0.40", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
        zorder=8,
    )

    _apply_uniform_1d_x_axis(ax, 0.0, D3D_AXIS_MAX)
    y_lo = min(float(np.min(all_y)), y_c_min) - 4.2
    y_hi = max(float(np.max(all_y)), y_c_max) + 1.2
    ax.set_ylim(y_lo, y_hi)
    ax.yaxis.set_major_locator(MultipleLocator(2 if (y_hi - y_lo) <= 16.5 else 4))
    ax.yaxis.set_major_formatter(id_comma_formatter(0))
    ax.set_title(title, fontsize=10.2, pad=7)


def _draw_friis_backscatter_panel(
    ax: plt.Axes,
    port: int,
    d_xy_all: list[float],
    samples_all: list[np.ndarray],
    delta_h: float,
    title: str,
    info_fontsize: float = 7.6,
) -> None:
    rng = np.random.default_rng(409 + port)
    x_friis = np.linspace(D3D_FRIIS_MIN, D3D_AXIS_MAX, 400)
    d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]

    all_x = np.concatenate(
        [np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)]
    )
    all_y = np.concatenate(samples_all)
    ax.scatter(all_x, all_y, s=9, alpha=0.15, color="#2563eb", edgecolors="none", rasterized=True, label="Sampel RSSI Mentah", zorder=2)

    mean_pts = [float(np.mean(arr)) for arr in samples_all]
    ax.scatter(d3d_all, mean_pts, s=40, facecolor="#ffffff", edgecolor=C_NAVY, linewidth=1.3, marker="o", label="Rata-Rata Mentah per Titik", zorder=7)

    c_nom = FRIIS_CABLE_LOSS_ONE_WAY_DB[port]
    y_friis = compute_friis_two_way_backscatter_dbm(
        x_friis,
        pt_dbm=FRIIS_PT_DBM,
        gr_dbi=FRIIS_GR_DBI,
        gt_dbi=FRIIS_GT_METAL_DBI,
        freq_hz=FRIIS_FREQ_HZ,
        loss_factor=FRIIS_LOSS_FACTOR_METAL,
        pol_loss_one_way_db=FRIIS_POL_LOSS_ONE_WAY_DB,
        cable_loss_one_way_db=c_nom,
    )
    r0_friis = float(
        compute_friis_two_way_backscatter_dbm(
            1.0,
            pt_dbm=FRIIS_PT_DBM,
            gr_dbi=FRIIS_GR_DBI,
            gt_dbi=FRIIS_GT_METAL_DBI,
            freq_hz=FRIIS_FREQ_HZ,
            loss_factor=FRIIS_LOSS_FACTOR_METAL,
            pol_loss_one_way_db=FRIIS_POL_LOSS_ONE_WAY_DB,
            cable_loss_one_way_db=c_nom,
        )
    )
    friis_at_pts = np.asarray(
        compute_friis_two_way_backscatter_dbm(
            np.asarray(d3d_all, dtype=float),
            pt_dbm=FRIIS_PT_DBM,
            gr_dbi=FRIIS_GR_DBI,
            gt_dbi=FRIIS_GT_METAL_DBI,
            freq_hz=FRIIS_FREQ_HZ,
            loss_factor=FRIIS_LOSS_FACTOR_METAL,
            pol_loss_one_way_db=FRIIS_POL_LOSS_ONE_WAY_DB,
            cable_loss_one_way_db=c_nom,
        ),
        dtype=float,
    )
    gaps = friis_at_pts - np.asarray(mean_pts, dtype=float)
    gap_min = float(np.min(gaps))
    gap_max = float(np.max(gaps))

    ax.plot(
        x_friis,
        y_friis,
        color=C_FRIIS,
        ls="-.",
        lw=2.3,
        label=r"Friis Backscatter 2-Arah Tag Logam ($1/d^4$)",
        zorder=5,
    )

    ax.axvline(1.0, color="#64748b", ls=":", lw=0.95, alpha=0.7, zorder=1)
    ax.scatter(
        [1.0],
        [r0_friis],
        marker="D",
        s=50,
        facecolor="none",
        edgecolor=C_FRIIS,
        linewidth=1.55,
        label=r"Titik Referensi $d_0 = 1{,}00$ m",
        zorder=8,
    )

    info_txt = (
        rf"$P_{{r,0}} = {fmt_id(r0_friis, 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, "
        rf"$n = 4{{,}}00$, kabel $= {fmt_id(-2.0 * c_nom, 1).replace(',', '{,}')}\ \mathrm{{dB}}$"
        "\n"
        rf"Selisih vs lapangan: ${fmt_id(gap_min, 1).replace(',', '{,}')}$–${fmt_id(gap_max, 1).replace(',', '{,}')}\ \mathrm{{dB}}$"
    )
    ax.text(
        0.028,
        0.032,
        info_txt,
        transform=ax.transAxes,
        fontsize=info_fontsize,
        linespacing=1.40,
        va="bottom",
        ha="left",
        color=C_NAVY,
        bbox=dict(boxstyle="round,pad=0.40", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
        zorder=8,
    )

    _apply_uniform_1d_x_axis(ax, D3D_FRIIS_MIN, D3D_AXIS_MAX)
    ax.set_ylim(-94.0, -32.0)
    ax.yaxis.set_major_locator(MultipleLocator(10.0))
    ax.yaxis.set_major_formatter(id_comma_formatter(0))
    ax.set_title(title, fontsize=10.2, pad=7)


def _draw_three_model_comparison_panel(
    ax: plt.Axes,
    port: int,
    d_xy_all: list[float],
    samples_all: list[np.ndarray],
    delta_h: float,
    sel: dict[str, dict],
    title: str,
    info_fontsize: float = 7.2,
) -> None:
    rng = np.random.default_rng(313 + port)
    x_friis = np.linspace(D3D_FRIIS_MIN, D3D_AXIS_MAX, 400)
    d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]

    fit_all_raw = fit_raw_pooled_ldpl(d3d_all, samples_all)
    idx_br = sel["BEST_COMB_K4"]["indices"]
    d3d_br = [d3d_all[i] for i in idx_br]
    fit_best_raw = fit_raw_pooled_ldpl(d3d_br, [samples_all[i] for i in idx_br])

    all_x = np.concatenate(
        [np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)]
    )
    all_y = np.concatenate(samples_all)
    ax.scatter(all_x, all_y, s=9, alpha=0.15, color="#2563eb", edgecolors="none", rasterized=True, label="Sampel RSSI Mentah", zorder=2)

    mean_pts = [float(np.mean(arr)) for arr in samples_all]
    ax.scatter(d3d_all, mean_pts, s=36, facecolor="#ffffff", edgecolor=C_NAVY, linewidth=1.25, marker="o", label="Rata-Rata Mentah per Titik", zorder=7)

    c_nom = FRIIS_CABLE_LOSS_ONE_WAY_DB[port]
    y_friis = compute_friis_two_way_backscatter_dbm(
        x_friis,
        pt_dbm=FRIIS_PT_DBM,
        gr_dbi=FRIIS_GR_DBI,
        gt_dbi=FRIIS_GT_METAL_DBI,
        freq_hz=FRIIS_FREQ_HZ,
        loss_factor=FRIIS_LOSS_FACTOR_METAL,
        pol_loss_one_way_db=FRIIS_POL_LOSS_ONE_WAY_DB,
        cable_loss_one_way_db=c_nom,
    )
    r0_friis = float(
        compute_friis_two_way_backscatter_dbm(
            1.0,
            pt_dbm=FRIIS_PT_DBM,
            gr_dbi=FRIIS_GR_DBI,
            gt_dbi=FRIIS_GT_METAL_DBI,
            freq_hz=FRIIS_FREQ_HZ,
            loss_factor=FRIIS_LOSS_FACTOR_METAL,
            pol_loss_one_way_db=FRIIS_POL_LOSS_ONE_WAY_DB,
            cable_loss_one_way_db=c_nom,
        )
    )
    ax.plot(
        x_friis,
        y_friis,
        color=C_FRIIS,
        ls="-.",
        lw=2.2,
        label=r"Friis Backscatter 2-Arah Tag Logam ($1/d^4$)",
        zorder=5,
    )

    x_lo_a = np.linspace(D3D_FRIIS_MIN, float(d3d_all[0]), 120)
    x_hi_a = np.linspace(float(d3d_all[0]), float(d3d_all[-1]), 180)
    ax.plot(x_hi_a, fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_hi_a), color=C_ALL, ls="--", lw=2.1, label="Kalibrasi Penuh (Empiris)", zorder=5)
    ax.plot(x_lo_a, fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_lo_a), color=C_ALL, ls=":", lw=1.5, alpha=0.75, zorder=4)
    if float(d3d_all[-1]) < D3D_AXIS_MAX - 1e-6:
        x_rt_a = np.linspace(float(d3d_all[-1]), D3D_AXIS_MAX, 90)
        ax.plot(x_rt_a, fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_rt_a), color=C_ALL, ls=":", lw=1.5, alpha=0.75, zorder=4)

    x_lo_b = np.linspace(D3D_FRIIS_MIN, float(d3d_br[0]), 120)
    x_hi_b = np.linspace(float(d3d_br[0]), float(d3d_br[-1]), 180)
    ax.plot(x_hi_b, fit_best_raw["rssi0"] - 10.0 * fit_best_raw["n_exp"] * np.log10(x_hi_b), color=C_BEST, ls="-", lw=2.4, label="Kalibrasi Terbaik (Empiris, 4 Titik)", zorder=6)
    ax.plot(x_lo_b, fit_best_raw["rssi0"] - 10.0 * fit_best_raw["n_exp"] * np.log10(x_lo_b), color=C_BEST, ls=":", lw=1.6, alpha=0.80, zorder=5)
    if float(d3d_br[-1]) < D3D_AXIS_MAX - 1e-6:
        x_rt_b = np.linspace(float(d3d_br[-1]), D3D_AXIS_MAX, 90)
        ax.plot(x_rt_b, fit_best_raw["rssi0"] - 10.0 * fit_best_raw["n_exp"] * np.log10(x_rt_b), color=C_BEST, ls=":", lw=1.6, alpha=0.80, zorder=5)

    ax.axvline(1.0, color="#64748b", lw=0.95, ls=":", alpha=0.7, zorder=1)

    info_txt = (
        rf"Friis 2-Arah: $P_{{r,0}} = {fmt_id(r0_friis, 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, $n = 4{{,}}00$"
        "\n"
        rf"Penuh: $\mathrm{{RSSI}}_0 = {fmt_id(fit_all_raw['rssi0'], 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, $n = {fmt_id(fit_all_raw['n_exp'], 3).replace(',', '{,}')}$"
        "\n"
        rf"Terbaik: $\mathrm{{RSSI}}_0 = {fmt_id(fit_best_raw['rssi0'], 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, $n = {fmt_id(fit_best_raw['n_exp'], 3).replace(',', '{,}')}$"
    )
    ax.text(
        0.028,
        0.032,
        info_txt,
        transform=ax.transAxes,
        fontsize=info_fontsize,
        linespacing=1.36,
        va="bottom",
        ha="left",
        color=C_NAVY,
        bbox=dict(boxstyle="round,pad=0.38", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
        zorder=8,
    )

    _apply_uniform_1d_x_axis(ax, D3D_FRIIS_MIN, D3D_AXIS_MAX)
    ax.set_ylim(-98.0, -32.0)
    ax.yaxis.set_major_locator(MultipleLocator(10.0))
    ax.yaxis.set_major_formatter(id_comma_formatter(0))
    ax.set_title(title, fontsize=10.2, pad=7)


# ---------------------------------------------------------------------------
# 2+1 Centered Multi-Antenna Composites (Bab IV Figures 4.8 - 4.12)
# ---------------------------------------------------------------------------


def plot_combination_landscape(
    out_path: Path,
    combos_by_ant: dict[str, list[dict]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """2+1 centered exhaustive combination search landscape (RAW pooled OLS)."""
    fig, axes = create_2plus1_figure(
        figsize=(9.0, 7.35),
        left=0.088,
        right=0.975,
        top=0.848,
        bottom=0.078,
        wspace=0.68,
        hspace=0.40,
    )
    ant_specs = [
        ("A1", f"(a) Antena 1 ({fmt_int_id(len(combos_by_ant['A1']))} kombinasi)"),
        ("A2", f"(b) Antena 2 ({fmt_int_id(len(combos_by_ant['A2']))} kombinasi)"),
        ("A3", f"(c) Antena 3 ({fmt_int_id(len(combos_by_ant['A3']))} kombinasi)"),
    ]

    for ax, (ant, title) in zip(axes, ant_specs):
        _draw_combination_landscape_panel(fig, ax, ant, title, combos_by_ant[ant], selected_by_ant[ant])

    shared_handles = [
        Line2D([0], [0], marker="s", color="w", markerfacecolor=C_ALL, markeredgecolor=C_NAVY, ms=8.0, label="Kalibrasi Penuh (Seluruh Titik)"),
        Line2D([0], [0], marker="*", color="w", markerfacecolor=C_BEST, markeredgecolor=C_NAVY, ms=12.0, label="Kalibrasi Terbaik (4 Titik)"),
    ]
    fig.legend(
        handles=shared_handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.942),
        ncol=2,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=8.8,
    )
    fig.suptitle("Sebaran Kombinasi Titik Kalibrasi 3D-LDPL", fontsize=12.0, fontweight="bold", y=0.985)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_full_calibration_curves(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
) -> None:
    """2+1 centered 3D-LDPL full-point calibration curves (RAW pooled OLS) on d_3D."""
    fig, axes = create_2plus1_figure(
        figsize=COMPOSITE_1D_FIGSIZE,
        left=0.088,
        right=0.982,
        top=0.818,
        bottom=0.075,
        wspace=0.56,
        hspace=0.39,
    )

    for ax, marker, ant in zip(axes, SUBPLOT_MARKERS, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        title = f"{marker} {PORT_NAMES[port]} (k = {len(d_xy_all)} titik)"
        _draw_full_calibration_panel(ax, port, d_xy_all, samples_all, delta_h, title)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.944),
        ncol=2,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=8.6,
        markerscale=1.15,
    )
    fig.suptitle("Kurva Kalibrasi Penuh 3D-LDPL per Antena", fontsize=12.0, fontweight="bold", y=0.986)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_best_calibration_curves(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """2+1 centered zoomed-in 3D-LDPL best-subset (k = 4) calibration curves (RAW pooled OLS) on d_3D."""
    fig, axes = create_2plus1_figure(
        figsize=COMPOSITE_1D_FIGSIZE,
        left=0.088,
        right=0.982,
        top=0.814,
        bottom=0.075,
        wspace=0.56,
        hspace=0.39,
    )

    for ax, marker, ant in zip(axes, SUBPLOT_MARKERS, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        k_best = len(selected_by_ant[ant]["BEST_COMB_K4"]["indices"])
        title = f"{marker} {PORT_NAMES[port]} (k = {k_best} titik terpilih)"
        _draw_best_calibration_panel(ax, port, d_xy_all, samples_all, delta_h, selected_by_ant[ant], title)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.944),
        ncol=3,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=8.2,
        markerscale=1.08,
    )
    fig.suptitle("Kurva Kalibrasi Terbaik 3D-LDPL per Antena", fontsize=12.0, fontweight="bold", y=0.986)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_friis_backscatter_curves(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
) -> None:
    """2+1 centered standalone hardware-grounded Friis two-way backscatter (1/d^4, metal tag) curves vs field RSSI."""
    fig, axes = create_2plus1_figure(
        figsize=COMPOSITE_1D_FIGSIZE,
        left=0.088,
        right=0.982,
        top=0.818,
        bottom=0.075,
        wspace=0.56,
        hspace=0.39,
    )

    for ax, marker, ant in zip(axes, SUBPLOT_MARKERS, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        cable_len_str = "3,00 m" if port == 2 else "5,00 m"
        title = f"{marker} {PORT_NAMES[port]} (kabel {cable_len_str})"
        _draw_friis_backscatter_panel(ax, port, d_xy_all, samples_all, delta_h, title)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.944),
        ncol=2,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=8.4,
        markerscale=1.10,
    )
    fig.suptitle(
        r"Kurva Model Teoretis Friis Backscatter Dua Arah ($1/d^4$) terhadap Data RSSI Lapangan per Antena",
        fontsize=11.4,
        fontweight="bold",
        y=0.986,
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_three_model_comparison(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """2+1 centered unified 3-model comparison: Friis 2-Way Metal Tag (1/d^4) vs Full Empirical vs Best Empirical."""
    fig, axes = create_2plus1_figure(
        figsize=(8.8, 7.50),
        left=0.088,
        right=0.982,
        top=0.812,
        bottom=0.072,
        wspace=0.56,
        hspace=0.39,
    )

    for ax, marker, ant in zip(axes, SUBPLOT_MARKERS, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        title = f"{marker} {PORT_NAMES[port]}"
        _draw_three_model_comparison_panel(ax, port, d_xy_all, samples_all, delta_h, selected_by_ant[ant], title)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.942),
        ncol=2,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=8.2,
        markerscale=1.08,
    )
    fig.suptitle(
        r"Perbandingan Kurva 3D-LDPL Empiris terhadap Model Teoretis Friis Backscatter Dua Arah ($1/d^4$)",
        fontsize=11.4,
        fontweight="bold",
        y=0.986,
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Modular Standalone Per-Antenna Assets (charts/ldpl-1d/per-antenna/, 15 PNGs)
# ---------------------------------------------------------------------------


def _save_single_1d_figure(
    fig: plt.Figure,
    ax: plt.Axes,
    out_path: Path,
    title: str,
    *,
    legend_ncol: int = 2,
    legend_fontsize: float = 7.5,
    legend_handles: list | None = None,
    top_rect: float = 0.78,
) -> Path:
    ax.set_title("")
    fig.suptitle(title, fontsize=10.3, fontweight="bold", y=0.976)
    if legend_handles is not None:
        fig.legend(
            handles=legend_handles,
            loc="upper center",
            bbox_to_anchor=(0.5, 0.922),
            ncol=legend_ncol,
            frameon=True,
            facecolor="#f8fafc",
            edgecolor=C_BORDER,
            fontsize=legend_fontsize,
        )
    else:
        handles, labels = ax.get_legend_handles_labels()
        fig.legend(
            handles,
            labels,
            loc="upper center",
            bbox_to_anchor=(0.5, 0.922),
            ncol=legend_ncol,
            frameon=True,
            facecolor="#f8fafc",
            edgecolor=C_BORDER,
            fontsize=legend_fontsize,
            markerscale=1.05,
        )
    fig.tight_layout(rect=(0.0, 0.0, 1.0, top_rect))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)
    return out_path


def plot_1d_per_antenna_assets(
    out_dir: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    combos_by_ant: dict[str, list[dict]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> list[Path]:
    """Export 15 modular uniform-aspect single-antenna PNG assets (5 topics x 3 antennas)."""
    created: list[Path] = []
    out_dir.mkdir(parents=True, exist_ok=True)

    for ant in ("A1", "A2", "A3"):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        sel = selected_by_ant[ant]
        ant_slug = f"a{port}"
        cable_len_str = "3,00 m" if port == 2 else "5,00 m"
        k_best = len(sel["BEST_COMB_K4"]["indices"])

        # 1. Friis standalone per antenna
        fig, ax = plt.subplots(figsize=SINGLE_1D_FIGSIZE)
        _draw_friis_backscatter_panel(
            ax,
            port,
            d_xy_all,
            samples_all,
            delta_h,
            "",
            info_fontsize=8.0,
        )
        created.append(
            _save_single_1d_figure(
                fig,
                ax,
                out_dir / f"friis_{ant_slug}.png",
                f"Friis Backscatter 2-Arah: {PORT_NAMES[port]} (kabel {cable_len_str})",
                legend_ncol=2,
                top_rect=0.80,
            )
        )

        # 2. Full calibration per antenna
        fig, ax = plt.subplots(figsize=SINGLE_1D_FIGSIZE)
        _draw_full_calibration_panel(
            ax,
            port,
            d_xy_all,
            samples_all,
            delta_h,
            "",
            info_fontsize=8.0,
        )
        created.append(
            _save_single_1d_figure(
                fig,
                ax,
                out_dir / f"kalibrasi_penuh_{ant_slug}.png",
                f"Kalibrasi Penuh 3D-LDPL: {PORT_NAMES[port]} (k = {len(d_xy_all)} titik)",
                legend_ncol=2,
                top_rect=0.80,
            )
        )

        # 3. Combination search landscape per antenna
        fig, ax = plt.subplots(figsize=SINGLE_1D_FIGSIZE)
        _draw_combination_landscape_panel(
            fig,
            ax,
            ant,
            "",
            combos_by_ant[ant],
            sel,
        )
        shared_handles = [
            Line2D([0], [0], marker="s", color="w", markerfacecolor=C_ALL, markeredgecolor=C_NAVY, ms=7.5, label="Kalibrasi Penuh"),
            Line2D([0], [0], marker="*", color="w", markerfacecolor=C_BEST, markeredgecolor=C_NAVY, ms=11.0, label="Kalibrasi Terbaik (4 Titik)"),
        ]
        created.append(
            _save_single_1d_figure(
                fig,
                ax,
                out_dir / f"kombinasi_titik_{ant_slug}.png",
                f"Sebaran Kombinasi 3D-LDPL: {PORT_NAMES[port]} ({fmt_int_id(len(combos_by_ant[ant]))} kombinasi)",
                legend_ncol=2,
                legend_handles=shared_handles,
                top_rect=0.84,
            )
        )

        # 4. Best calibration per antenna
        fig, ax = plt.subplots(figsize=(5.4, 4.40))
        _draw_best_calibration_panel(
            ax,
            port,
            d_xy_all,
            samples_all,
            delta_h,
            sel,
            "",
            info_fontsize=8.0,
        )
        created.append(
            _save_single_1d_figure(
                fig,
                ax,
                out_dir / f"kalibrasi_terbaik_{ant_slug}.png",
                f"Kalibrasi Terbaik 3D-LDPL: {PORT_NAMES[port]} (k = {k_best} titik terpilih)",
                legend_ncol=2,
                legend_fontsize=7.3,
                top_rect=0.75,
            )
        )

        # 5. Three-model comparison per antenna
        fig, ax = plt.subplots(figsize=(5.4, 4.45))
        _draw_three_model_comparison_panel(
            ax,
            port,
            d_xy_all,
            samples_all,
            delta_h,
            sel,
            "",
            info_fontsize=7.6,
        )
        created.append(
            _save_single_1d_figure(
                fig,
                ax,
                out_dir / f"perbandingan_3_model_{ant_slug}.png",
                f"Perbandingan 3 Model Propagasi: {PORT_NAMES[port]}",
                legend_ncol=2,
                legend_fontsize=7.2,
                top_rect=0.76,
            )
        )

    return created
