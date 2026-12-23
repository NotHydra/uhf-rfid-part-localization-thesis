"""1D 3D-LDPL calibration curve, combination landscape, and theoretical comparison charts."""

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
    C_G4,
    C_N2,
    C_NAVY,
    C_TM20_ALL,
    C_TM20_BEST,
    DPI,
    PORT_NAMES,
)
from ..io_utils import fmt_id
from ..ldpl import compute_friis_two_way_backscatter_dbm, fit_raw_pooled_ldpl, fit_tm20_point_ldpl
from ..signal_processing import truncated_mean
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
    """Plot single-panel canonical 3D-LDPL combining Kalibrasi Penuh & Terbaik (RAW & TM20) on d_3D."""
    d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]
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

        x_full = np.concatenate([np.geomspace(1e-4, 0.05, 80, endpoint=False), np.linspace(0.05, 3.88, 400)])
        emp_curves = [
            (fit_all_raw, d3d_all[0], d3d_all[-1], C_ALL, "-", 1.9, "Kalibrasi Penuh (RAW)", 4),
            (fit_all_tm, d3d_all[0], d3d_all[-1], C_TM20_ALL, "--", 2.0, "Kalibrasi Penuh (TM20)", 5),
            (fit_best_raw, d3d_br[0], d3d_br[-1], C_BEST, "-", 2.3, "Kalibrasi Terbaik (RAW)", 6),
            (fit_best_tm, d3d_bt[0], d3d_bt[-1], C_TM20_BEST, "--", 2.3, "Kalibrasi Terbaik (TM20)", 6),
        ]
        for fobj, d_min_m, d_max_m, col, ls, lw, clbl, zord in emp_curves:
            x_lo = _left_extrap_grid(float(d_min_m))
            x_hi = np.linspace(float(d_min_m), float(d_max_m), 180)
            ax.plot(x_hi, fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_hi), color=col, ls=ls, lw=lw, label=clbl, zorder=zord)
            ax.plot(x_lo, fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_lo), color=col, ls=":", lw=1.5, alpha=0.75, zorder=3)
            if float(d_max_m) < 3.88 - 1e-6:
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
            x_lo = _left_extrap_grid(float(d_min_m))
            ax.plot(x_lo, fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_lo), color=col, ls=":", lw=1.5, alpha=0.75, zorder=3)

            x_meas = np.linspace(float(d_min_m), float(d_max_m), 200)
            y_meas = fobj["rssi0"] - 10.0 * fobj["n_exp"] * np.log10(x_meas)
            ax.plot(x_meas, y_meas, color=col, ls=ls, lw=lw, label=clbl, zorder=zord)
            y_c_min = min(y_c_min, float(np.min(y_meas)))
            y_c_max = max(y_c_max, float(np.max(y_meas)), float(fobj["rssi0"] - 10.0 * fobj["n_exp"] * math.log10(0.25)))

            if float(d_max_m) < 3.88 - 1e-6:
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
    fig.suptitle("Perbandingan Kurva Kalibrasi Terbaik 3D-LDPL Tanpa dan Dengan Pre-Processing TM20", fontsize=11.6, fontweight="bold", y=0.990)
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
            x_left = _left_extrap_grid(d3d_all[0])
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


def plot_1d_vs_friis_backscatter(
    out_path: Path,
    ant_data: dict[str, tuple[int, list[float], list[np.ndarray], float]],
    selected_by_ant: dict[str, dict[str, dict]],
) -> None:
    """1x3 absolute physical Friis two-way backscatter (1/d^4) vs empirical BEST_RAW 3D-LDPL."""
    fig, axes = plt.subplots(1, 3, figsize=(15.4, 5.65))
    rng = np.random.default_rng(313)

    # Per-port nominal round-trip coaxial attenuation (Ports 1 & 3: 5.00 m; Port 2: 3.00 m)
    cable_one_way_nom = {1: 1.5, 2: 0.9, 3: 1.5}
    x_friis = np.linspace(0.50, 3.88, 400)

    for ax, ant in zip(axes, ("A1", "A2", "A3")):
        port, d_xy_all, samples_all, delta_h = ant_data[ant]
        d3d_all = [math.hypot(d, delta_h) for d in d_xy_all]
        sel = selected_by_ant[ant]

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

        tm_pts = [truncated_mean(arr, 0.20) for arr in samples_all]
        ax.scatter(
            d3d_all,
            tm_pts,
            s=34,
            facecolor="#ffffff",
            edgecolor=C_NAVY,
            linewidth=1.25,
            marker="o",
            label="Titik TM20 (α = 0,20)",
            zorder=7,
        )

        # Empirical BEST_RAW curve (solid inside selected span, dotted outside)
        x_lo = np.linspace(0.50, float(d3d_br[0]), 120)
        x_hi = np.linspace(float(d3d_br[0]), float(d3d_br[-1]), 180)
        ax.plot(x_hi, fit_best_raw["rssi0"] - 10.0 * fit_best_raw["n_exp"] * np.log10(x_hi), color=C_BEST, ls="-", lw=2.4, label="Kalibrasi Terbaik (RAW)", zorder=6)
        ax.plot(x_lo, fit_best_raw["rssi0"] - 10.0 * fit_best_raw["n_exp"] * np.log10(x_lo), color=C_BEST, ls=":", lw=1.6, alpha=0.80, zorder=5)
        if float(d3d_br[-1]) < 3.88 - 1e-6:
            x_rt = np.linspace(float(d3d_br[-1]), 3.88, 90)
            ax.plot(x_rt, fit_best_raw["rssi0"] - 10.0 * fit_best_raw["n_exp"] * np.log10(x_rt), color=C_BEST, ls=":", lw=1.6, alpha=0.80, zorder=5)

        # Theoretical Friis two-way backscatter curves (1/d^4, -40 dB/decade)
        c_nom = cable_one_way_nom[port]
        y_friis_ideal = compute_friis_two_way_backscatter_dbm(
            x_friis, pt_dbm=30.0, gr_dbi=5.0, gt_dbi=0.0, loss_factor=1.0, pol_loss_one_way_db=3.0, cable_loss_one_way_db=0.0
        )
        y_friis_hi = compute_friis_two_way_backscatter_dbm(
            x_friis, pt_dbm=30.0, gr_dbi=5.0, gt_dbi=0.0, loss_factor=0.25, pol_loss_one_way_db=3.0, cable_loss_one_way_db=c_nom - 0.3
        )
        y_friis_nom = compute_friis_two_way_backscatter_dbm(
            x_friis, pt_dbm=30.0, gr_dbi=5.0, gt_dbi=-3.0, loss_factor=0.15, pol_loss_one_way_db=3.0, cable_loss_one_way_db=c_nom
        )
        y_friis_lo = compute_friis_two_way_backscatter_dbm(
            x_friis, pt_dbm=30.0, gr_dbi=5.0, gt_dbi=-6.0, loss_factor=0.05, pol_loss_one_way_db=3.0, cable_loss_one_way_db=c_nom + 0.5
        )

        ax.plot(
            x_friis,
            y_friis_ideal,
            color=C_G4,
            ls="--",
            lw=2.0,
            label=r"Friis 2-Arah Ideal ($1/d^4$, $L = 1{,}0$)",
            zorder=5,
        )
        ax.fill_between(
            x_friis,
            y_friis_lo,
            y_friis_hi,
            color=C_N2,
            alpha=0.17,
            label="Sensitivity Band Friis (Tag Logam & Kabel)",
            zorder=3,
        )
        ax.plot(
            x_friis,
            y_friis_nom,
            color=C_N2,
            ls="-.",
            lw=2.0,
            label=r"Friis 2-Arah Nominal Tag Logam ($1/d^4$)",
            zorder=5,
        )

        ax.axvline(1.0, color="#64748b", lw=0.9, ls=":", alpha=0.7, zorder=1)

        n_emp = fmt_id(fit_best_raw["n_exp"], 3).replace(",", "{,}")
        r0_emp = fmt_id(fit_best_raw["rssi0"], 2).replace(",", "{,}")
        sig_emp = fmt_id(fit_best_raw["rmse_sample_db"], 2).replace(",", "{,}")
        info_txt = (
            rf"Empiris: $\mathrm{{RSSI}}_0 = {r0_emp}\ \mathrm{{dBm}}$, $n = {n_emp}$, $\sigma = {sig_emp}\ \mathrm{{dB}}$"
            "\n"
            r"Friis 2-Arah: kemiringan $-40{,}0$ dB per $10\times$ jarak ($\propto 1/d^4$)"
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
            bbox=dict(boxstyle="round,pad=0.42", facecolor="#f8fafc", edgecolor=C_BORDER, linewidth=0.95, alpha=0.96),
            zorder=8,
        )

        ax.set_xlim(0.50, 3.88)
        ax.xaxis.set_major_locator(MultipleLocator(0.5))
        ax.xaxis.set_major_formatter(id_comma_formatter(1))
        ax.set_ylim(-89.0, -24.0)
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
        fontsize=7.6,
        markerscale=1.05,
    )
    fig.suptitle(
        r"Kurva Teoretis Friis Backscatter Dua Arah ($1/d^4$) terhadap Model Empiris 3D-LDPL",
        fontsize=11.6,
        fontweight="bold",
        y=0.988,
    )
    fig.tight_layout(rect=[0, 0, 1, 0.845])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)
