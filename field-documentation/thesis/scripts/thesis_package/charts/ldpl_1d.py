"""1D 3D-LDPL calibration curve, combination landscape, and Friis two-way backscatter comparison charts."""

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
from ..io_utils import fmt_id
from ..ldpl import compute_friis_two_way_backscatter_dbm, fit_raw_pooled_ldpl
from .common import id_comma_formatter


def _left_extrap_grid(d_min_m: float, x_start: float = 1e-4) -> np.ndarray:
    """Dense left-side extrapolation grid extending smoothly to the left/top plot edge."""
    if d_min_m <= 0.05:
        return np.geomspace(x_start, d_min_m, 120)
    return np.concatenate([np.geomspace(x_start, 0.05, 80, endpoint=False), np.linspace(0.05, d_min_m, 120)])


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
    d_axis_max = 3.88

    fit_all_raw = fit_raw_pooled_ldpl(d3d_all, samples_all)
    idx_best_raw = selected["BEST_COMB_K4"]["indices"]
    d3d_best_raw = [d3d_all[i] for i in idx_best_raw]
    fit_best_raw = fit_raw_pooled_ldpl(d3d_best_raw, [samples_all[i] for i in idx_best_raw])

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

    mean_pts = [float(np.mean(arr)) for arr in samples_all]
    ax.scatter(
        d3d_all,
        mean_pts,
        s=42,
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
            _fmt_row("Kalibrasi Penuh", fit_all_raw["rssi0"], fit_all_raw["n_exp"], fit_all_raw["r2_sample"], fit_all_raw["rmse_sample_db"]),
            _fmt_row("Kalibrasi Terbaik", fit_best_raw["rssi0"], fit_best_raw["n_exp"], fit_best_raw["r2_sample"], fit_best_raw["rmse_sample_db"]),
        ]
    )
    ax.text(
        0.022,
        0.030,
        eq_box,
        transform=ax.transAxes,
        fontsize=7.6,
        linespacing=1.45,
        color=C_NAVY,
        va="bottom",
        ha="left",
        bbox=dict(boxstyle="round,pad=0.45", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
        zorder=9,
    )

    ax.set_xlim(0.0, 3.88)
    ax.xaxis.set_major_locator(MultipleLocator(0.5))
    ax.xaxis.set_major_formatter(id_comma_formatter(1))
    y_lo = min(float(np.min(all_y)), y_c_min) - 4.0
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
        fontsize=7.8,
        markerscale=1.0,
    )
    fig.suptitle(f"Kurva Kalibrasi 3D-LDPL {PORT_NAMES[ant_port]}", fontsize=11.6, fontweight="bold", y=0.982)

    fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.83))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_combination_landscape(
    out_path: Path,
    combos_by_ant: dict[str, list[dict]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """1x3 exhaustive combination search landscape (RAW pooled OLS)."""
    fig, axes = plt.subplots(1, 3, figsize=(14.4, 5.15))
    ant_list = [("A1", "Antena 1"), ("A2", "Antena 2"), ("A3", "Antena 3")]

    for c_idx, (ant, title) in enumerate(ant_list):
        ax = axes[c_idx]
        recs = combos_by_ant[ant]
        sel = selected_by_ant[ant]
        xs = np.asarray([r["n_exp"] for r in recs])
        ys = np.asarray([r["r2_sample"] for r in recs])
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
            (sel["ALL_RAW"], C_ALL, "s", 74),
            (sel["BEST_COMB_K4"], C_BEST, "*", 165),
        ]
        for rec, col, mk, sz in highlights:
            ax.scatter([rec["n_exp"]], [rec["r2_sample"]], color=col, marker=mk, s=sz, edgecolor=C_NAVY, linewidth=0.9, zorder=6)

        ax.set_title(title, fontsize=9.8, pad=7)
        ax.set_xlabel(r"Eksponen Path Loss Empiris 3D-LDPL, $n_i$")
        if c_idx == 0:
            ax.set_ylabel(r"Koefisien Determinasi Sampel Mentah, $R^2_{\mathrm{smp}}$")
        ax.set_ylim(-0.08, 1.04)
        ax.xaxis.set_major_formatter(id_comma_formatter(1))
        ax.yaxis.set_major_formatter(id_comma_formatter(2))

    shared_handles = [
        Line2D([0], [0], marker="s", color="w", markerfacecolor=C_ALL, markeredgecolor=C_NAVY, ms=7.5, label="Kalibrasi Penuh (Seluruh Titik)"),
        Line2D([0], [0], marker="*", color="w", markerfacecolor=C_BEST, markeredgecolor=C_NAVY, ms=11.0, label="Kalibrasi Terbaik (4 Titik)"),
    ]
    fig.legend(handles=shared_handles, loc="upper center", bbox_to_anchor=(0.5, 0.935), ncol=2, frameon=True, facecolor="white", fontsize=8.4)
    fig.suptitle("Sebaran Kombinasi Titik Kalibrasi 3D-LDPL", fontsize=11.6, fontweight="bold", y=0.985)
    fig.tight_layout(rect=[0, 0, 1, 0.875])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_full_calibration_curves(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
) -> None:
    """1x3 3D-LDPL full-point calibration curves (RAW pooled OLS) on d_3D."""
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.45))
    rng = np.random.default_rng(211)

    for ax, ant in zip(axes, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]
        fit_all_raw = fit_raw_pooled_ldpl(d3d_all, samples_all)

        all_x = np.concatenate([np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)])
        all_y = np.concatenate(samples_all)
        ax.scatter(all_x, all_y, s=8, alpha=0.14, color="#2563eb", edgecolors="none", rasterized=True, label="Sampel RSSI Mentah", zorder=2)

        mean_pts = [float(np.mean(arr)) for arr in samples_all]
        ax.scatter(d3d_all, mean_pts, s=38, facecolor="#ffffff", edgecolor=C_NAVY, linewidth=1.3, marker="o", label="Rata-Rata Mentah per Titik", zorder=7)

        x_left = _left_extrap_grid(d3d_all[0])
        ax.plot(x_left, fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_left), color=C_ALL, ls=":", lw=1.6, alpha=0.75, zorder=3)

        x_meas = np.linspace(d3d_all[0], d3d_all[-1], 220)
        y_meas = fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_meas)
        ax.plot(x_meas, y_meas, color=C_ALL, ls="-", lw=2.25, label="Kalibrasi Penuh (Seluruh Titik)", zorder=5)

        y_c_min = float(np.min(y_meas))
        y_c_max = max(float(np.max(y_meas)), float(fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * math.log10(0.25)))
        if d3d_all[-1] < 3.88 - 1e-6:
            x_right = np.linspace(d3d_all[-1], 3.88, 120)
            y_right = fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_right)
            ax.plot(x_right, y_right, color=C_ALL, ls=":", lw=1.6, alpha=0.75, zorder=3)
            y_c_min = min(y_c_min, float(np.min(y_right)))
            y_c_max = max(y_c_max, float(np.max(y_right)))

        ax.axvline(1.0, color="#64748b", ls=":", lw=0.9, alpha=0.7, zorder=1)
        ax.scatter(
            [1.0],
            [fit_all_raw["rssi0"]],
            marker="D",
            s=48,
            facecolor="none",
            edgecolor=C_ALL,
            linewidth=1.5,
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
            0.03,
            0.032,
            info_txt,
            transform=ax.transAxes,
            fontsize=7.1,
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
        y_lo = min(float(np.min(all_y)), y_c_min) - 3.6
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
        bbox_to_anchor=(0.5, 0.942),
        ncol=4,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=8.0,
        markerscale=1.15,
    )
    fig.suptitle("Kurva Kalibrasi Penuh 3D-LDPL per Antena", fontsize=11.6, fontweight="bold", y=0.988)
    fig.tight_layout(rect=[0, 0, 1, 0.875])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_best_calibration_curves(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """1x3 zoomed-in 3D-LDPL best-subset (k = 4) calibration curves (RAW pooled OLS) on d_3D."""
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.45))
    rng = np.random.default_rng(108)

    for ax, ant in zip(axes, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]
        sel = selected_by_ant[ant]

        idx_best = sel["BEST_COMB_K4"]["indices"]
        d3d_best = [d3d_all[i] for i in idx_best]
        fit_best = fit_raw_pooled_ldpl(d3d_best, [samples_all[i] for i in idx_best])

        all_x = np.concatenate([np.full(len(arr), d) + rng.uniform(-0.016, 0.016, size=len(arr)) for d, arr in zip(d3d_all, samples_all)])
        all_y = np.concatenate(samples_all)
        ax.scatter(all_x, all_y, s=8, alpha=0.14, color="#2563eb", edgecolors="none", rasterized=True, label="Sampel RSSI Mentah", zorder=2)

        mean_pts = [float(np.mean(arr)) for arr in samples_all]
        ax.scatter(d3d_all, mean_pts, s=38, facecolor="#ffffff", edgecolor=C_NAVY, linewidth=1.3, marker="o", label="Rata-Rata Mentah per Titik", zorder=7)

        ax.scatter(
            d3d_best,
            [float(np.mean(samples_all[i])) for i in idx_best],
            s=60,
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
        ax.plot(x_meas, y_meas, color=C_BEST, ls="-", lw=2.35, label="Kalibrasi Terbaik (4 Titik)", zorder=6)

        y_c_min = float(np.min(y_meas))
        y_c_max = max(float(np.max(y_meas)), float(fit_best["rssi0"] - 10.0 * fit_best["n_exp"] * math.log10(0.25)))
        if float(d3d_best[-1]) < 3.88 - 1e-6:
            x_rt = np.linspace(float(d3d_best[-1]), 3.88, 90)
            y_rt = fit_best["rssi0"] - 10.0 * fit_best["n_exp"] * np.log10(x_rt)
            ax.plot(x_rt, y_rt, color=C_BEST, ls=":", lw=1.6, alpha=0.75, zorder=3)
            y_c_min = min(y_c_min, float(np.min(y_rt)))
            y_c_max = max(y_c_max, float(np.max(y_rt)))

        ax.axvline(1.0, color="#64748b", ls=":", lw=0.9, alpha=0.7, zorder=1)
        ax.scatter(
            [1.0],
            [fit_best["rssi0"]],
            marker="D",
            s=48,
            facecolor="none",
            edgecolor=C_BEST,
            linewidth=1.5,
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
            0.03,
            0.032,
            info_txt,
            transform=ax.transAxes,
            fontsize=7.1,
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
        y_lo = min(float(np.min(all_y)), y_c_min) - 3.6
        y_hi = max(float(np.max(all_y)), y_c_max) + 1.2
        ax.set_ylim(y_lo, y_hi)
        ax.yaxis.set_major_locator(MultipleLocator(2 if (y_hi - y_lo) <= 16.5 else 4))
        ax.yaxis.set_major_formatter(id_comma_formatter(0))
        ax.set_title(f"{PORT_NAMES[port]} (k = {len(idx_best)} titik terpilih)", fontsize=9.8, pad=6)
        ax.set_xlabel(r"Jarak Miring 3D dari Antena, $d_{3\mathrm{D}}$ (m)")
        ax.set_ylabel("RSSI (dBm)")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.942),
        ncol=5,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=7.6,
        markerscale=1.05,
    )
    fig.suptitle("Kurva Kalibrasi Terbaik 3D-LDPL per Antena", fontsize=11.6, fontweight="bold", y=0.988)
    fig.tight_layout(rect=[0, 0, 1, 0.875])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_friis_backscatter_curves(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
) -> None:
    """1x3 standalone hardware-grounded Friis two-way backscatter (1/d^4, metal tag) curves vs field RSSI."""
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.45))
    rng = np.random.default_rng(409)
    x_friis = np.linspace(0.50, 3.88, 400)

    for ax, ant in zip(axes, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]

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
            label="Sampel RSSI Mentah",
            zorder=2,
        )

        mean_pts = [float(np.mean(arr)) for arr in samples_all]
        ax.scatter(
            d3d_all,
            mean_pts,
            s=38,
            facecolor="#ffffff",
            edgecolor=C_NAVY,
            linewidth=1.3,
            marker="o",
            label="Rata-Rata Mentah per Titik",
            zorder=7,
        )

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

        ax.axvline(1.0, color="#64748b", ls=":", lw=0.9, alpha=0.7, zorder=1)
        ax.scatter(
            [1.0],
            [r0_friis],
            marker="D",
            s=48,
            facecolor="none",
            edgecolor=C_FRIIS,
            linewidth=1.5,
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
            0.03,
            0.032,
            info_txt,
            transform=ax.transAxes,
            fontsize=7.0,
            linespacing=1.42,
            va="bottom",
            ha="left",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.45", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
            zorder=8,
        )

        cable_len_str = "3,00 m" if port == 2 else "5,00 m"
        ax.set_xlim(0.50, 3.88)
        ax.xaxis.set_major_locator(MultipleLocator(0.5))
        ax.xaxis.set_major_formatter(id_comma_formatter(1))
        ax.set_ylim(-92.0, -32.0)
        ax.yaxis.set_major_locator(MultipleLocator(10.0))
        ax.yaxis.set_major_formatter(id_comma_formatter(0))
        ax.set_title(f"{PORT_NAMES[port]} (kabel {cable_len_str})", fontsize=9.8, pad=6)
        ax.set_xlabel(r"Jarak Miring 3D dari Antena, $d_{3\mathrm{D}}$ (m)")
        ax.set_ylabel("RSSI (dBm)")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.942),
        ncol=4,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=7.8,
        markerscale=1.08,
    )
    fig.suptitle(
        r"Kurva Model Teoretis Friis Backscatter Dua Arah ($1/d^4$) terhadap Data RSSI Lapangan per Antena",
        fontsize=11.4,
        fontweight="bold",
        y=0.988,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.875])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_1d_three_model_comparison(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """1x3 unified 3-model comparison: Friis 2-Way Metal Tag (1/d^4) vs Full Empirical vs Best Empirical."""
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.65))
    rng = np.random.default_rng(313)
    x_friis = np.linspace(0.50, 3.88, 400)

    for ax, ant in zip(axes, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]
        sel = selected_by_ant[ant]

        fit_all_raw = fit_raw_pooled_ldpl(d3d_all, samples_all)
        idx_br = sel["BEST_COMB_K4"]["indices"]
        d3d_br = [d3d_all[i] for i in idx_br]
        fit_best_raw = fit_raw_pooled_ldpl(d3d_br, [samples_all[i] for i in idx_br])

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
            label="Sampel RSSI Mentah",
            zorder=2,
        )

        mean_pts = [float(np.mean(arr)) for arr in samples_all]
        ax.scatter(
            d3d_all,
            mean_pts,
            s=34,
            facecolor="#ffffff",
            edgecolor=C_NAVY,
            linewidth=1.25,
            marker="o",
            label="Rata-Rata Mentah per Titik",
            zorder=7,
        )

        # Curve 1: Single hardware-grounded Friis two-way backscatter (1/d^4, nominal metal tag)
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

        # Curve 2: Kalibrasi Penuh (Empiris, seluruh titik)
        x_lo_a = np.linspace(0.50, float(d3d_all[0]), 120)
        x_hi_a = np.linspace(float(d3d_all[0]), float(d3d_all[-1]), 180)
        ax.plot(x_hi_a, fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_hi_a), color=C_ALL, ls="--", lw=2.1, label="Kalibrasi Penuh (Empiris)", zorder=5)
        ax.plot(x_lo_a, fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_lo_a), color=C_ALL, ls=":", lw=1.5, alpha=0.75, zorder=4)
        if float(d3d_all[-1]) < 3.88 - 1e-6:
            x_rt_a = np.linspace(float(d3d_all[-1]), 3.88, 90)
            ax.plot(x_rt_a, fit_all_raw["rssi0"] - 10.0 * fit_all_raw["n_exp"] * np.log10(x_rt_a), color=C_ALL, ls=":", lw=1.5, alpha=0.75, zorder=4)

        # Curve 3: Kalibrasi Terbaik (Empiris, 4 titik terpilih)
        x_lo_b = np.linspace(0.50, float(d3d_br[0]), 120)
        x_hi_b = np.linspace(float(d3d_br[0]), float(d3d_br[-1]), 180)
        ax.plot(x_hi_b, fit_best_raw["rssi0"] - 10.0 * fit_best_raw["n_exp"] * np.log10(x_hi_b), color=C_BEST, ls="-", lw=2.4, label="Kalibrasi Terbaik (Empiris, 4 Titik)", zorder=6)
        ax.plot(x_lo_b, fit_best_raw["rssi0"] - 10.0 * fit_best_raw["n_exp"] * np.log10(x_lo_b), color=C_BEST, ls=":", lw=1.6, alpha=0.80, zorder=5)
        if float(d3d_br[-1]) < 3.88 - 1e-6:
            x_rt_b = np.linspace(float(d3d_br[-1]), 3.88, 90)
            ax.plot(x_rt_b, fit_best_raw["rssi0"] - 10.0 * fit_best_raw["n_exp"] * np.log10(x_rt_b), color=C_BEST, ls=":", lw=1.6, alpha=0.80, zorder=5)

        ax.axvline(1.0, color="#64748b", lw=0.9, ls=":", alpha=0.7, zorder=1)

        info_txt = (
            rf"Friis 2-Arah: $P_{{r,0}} = {fmt_id(r0_friis, 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, $n = 4{{,}}00$"
            "\n"
            rf"Penuh: $\mathrm{{RSSI}}_0 = {fmt_id(fit_all_raw['rssi0'], 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, $n = {fmt_id(fit_all_raw['n_exp'], 3).replace(',', '{,}')}$"
            "\n"
            rf"Terbaik: $\mathrm{{RSSI}}_0 = {fmt_id(fit_best_raw['rssi0'], 2).replace(',', '{,}')}\ \mathrm{{dBm}}$, $n = {fmt_id(fit_best_raw['n_exp'], 3).replace(',', '{,}')}$"
        )
        ax.text(
            0.03,
            0.032,
            info_txt,
            transform=ax.transAxes,
            fontsize=6.55,
            linespacing=1.38,
            va="bottom",
            ha="left",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.42", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
            zorder=8,
        )

        ax.set_xlim(0.50, 3.88)
        ax.xaxis.set_major_locator(MultipleLocator(0.5))
        ax.xaxis.set_major_formatter(id_comma_formatter(1))
        ax.set_ylim(-92.0, -32.0)
        ax.yaxis.set_major_locator(MultipleLocator(10.0))
        ax.yaxis.set_major_formatter(id_comma_formatter(0))
        ax.set_title(f"{PORT_NAMES[port]}", fontsize=9.8, pad=6)
        ax.set_xlabel(r"Jarak Miring 3D dari Antena, $d_{3\mathrm{D}}$ (m)")
        ax.set_ylabel("RSSI (dBm)")

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(
        handles,
        labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.942),
        ncol=3,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor=C_BORDER,
        fontsize=7.8,
        markerscale=1.05,
    )
    fig.suptitle(
        r"Perbandingan Kurva 3D-LDPL Empiris terhadap Model Teoretis Friis Backscatter Dua Arah ($1/d^4$)",
        fontsize=11.4,
        fontweight="bold",
        y=0.988,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.855])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)
