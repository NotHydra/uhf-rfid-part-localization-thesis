"""2D U01-U09 evaluation summary charts (vector maps, per-point error, zones, TERKINI, precision, status)."""

from __future__ import annotations

import math
from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator
import numpy as np

from ..config import (
    C_ALL,
    C_BEST,
    C_FRIIS,
    C_NAVY,
    C_SLATE,
    DPI,
    U_GRID,
)
from ..io_utils import fmt_id
from .common import create_2plus1_figure, draw_active_zone_base, id_comma_formatter


def _draw_2d_vector_map_panel(
    ax: plt.Axes,
    eval_settled: dict[tuple[str, str], dict],
    mkey: str,
    mtitle: str,
    col: str,
    badge_fontsize: float = 7.4,
) -> None:
    """Render a single 2D U01-U09 error vector map panel for one propagation model."""
    xlo, xhi = 0.25, 4.15
    ylo, yhi = 2.52, 6.75
    draw_active_zone_base(ax)
    res_tm = eval_settled[(mkey, "TM20")]
    n_offmap_tm = 0
    for name, gt, *_ in U_GRID:
        gx, gy = gt
        ax.scatter([gx], [gy], marker="*", s=118, color="#f59e0b", edgecolor=C_NAVY, linewidth=0.75, zorder=6)

        ex, ey = res_tm["points"][name]["est_x"], res_tm["points"][name]["est_y"]
        in_bounds = (xlo + 0.08 <= ex <= xhi - 0.08) and (ylo + 0.08 <= ey <= yhi - 0.08)
        if in_bounds:
            ax.scatter([ex], [ey], marker="o", s=56, color=col, edgecolor=C_NAVY, linewidth=0.8, zorder=6)
            ax.annotate(
                "",
                xy=(ex, ey),
                xytext=(gx, gy),
                arrowprops=dict(arrowstyle="->", color=col, lw=1.45, alpha=0.88),
                zorder=5,
            )
        else:
            n_offmap_tm += 1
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
                arrowprops=dict(
                    arrowstyle="-|>",
                    color=col,
                    lw=1.5,
                    ls="--",
                    alpha=0.90,
                ),
                zorder=6,
            )

        dx_u, dy_u = (0.11, 0.14) if name == "U05" else (0.06, 0.07)
        ax.text(
            gx + dx_u,
            gy + dy_u,
            name,
            fontsize=8.0,
            fontweight="bold",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.08", facecolor="white", edgecolor="none", alpha=0.80),
            zorder=8,
        )

    offmap_line = ""
    if n_offmap_tm > 0:
        offmap_line = f"\nPanah putus: {n_offmap_tm}/9 estimasi di luar batas peta"
    badge = (
        f"MAE {fmt_id(res_tm['mae_m'], 3)} m | RMSE {fmt_id(res_tm['rmse_m'], 3)} m | Clamping {res_tm['clamp_count']}/27"
        f"{offmap_line}"
    )
    ax.text(
        0.972,
        0.022,
        badge,
        transform=ax.transAxes,
        ha="right",
        va="bottom",
        fontsize=badge_fontsize,
        linespacing=1.35,
        fontweight="bold",
        color=C_NAVY,
        bbox=dict(boxstyle="round,pad=0.34", facecolor="#f8fafc", edgecolor=col, linewidth=1.1, alpha=0.96),
        zorder=9,
    )
    if mtitle:
        ax.set_title(mtitle, fontsize=10.3, pad=7)
    ax.tick_params(axis="both", labelsize=8.6)


def plot_2d_summary_vector_maps(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """2+1 centered aggregate vector map comparing 3 core propagation models under TM20 inference."""
    panels = [
        ("FRIIS_METAL_2WAY", r"(a) Friis Backscatter 2-Arah ($1/d^4$)", C_FRIIS),
        ("ALL_RAW", "(b) Kalibrasi Penuh (Seluruh Titik)", C_ALL),
        (featured_key, "(c) Kalibrasi Terbaik (4 Titik)", C_BEST),
    ]
    fig, axes = create_2plus1_figure(
        figsize=(9.0, 9.15),
        left=0.075,
        right=0.985,
        top=0.868,
        bottom=0.058,
        wspace=0.44,
        hspace=0.28,
    )
    for ax, (mkey, mtitle, col) in zip(axes, panels):
        _draw_2d_vector_map_panel(ax, eval_settled, mkey, mtitle, col, badge_fontsize=7.3)

    handles = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor="#f59e0b", markeredgecolor=C_NAVY, ms=10.5, label="Koordinat Aktual (U01–U09)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=C_SLATE, markeredgecolor=C_NAVY, ms=7.5, label="Estimasi Posisi"),
        Line2D([0], [0], color=C_SLATE, lw=1.6, ls="--", label="Batas Segitiga Antena"),
    ]
    fig.legend(
        handles=handles,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.946),
        ncol=3,
        frameon=True,
        facecolor="#f8fafc",
        edgecolor="#cbd5e1",
        fontsize=8.6,
    )
    fig.suptitle("Peta Vektor Galat Lokalisasi 2D pada 3 Model Propagasi", fontsize=12.2, fontweight="bold", y=0.986)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_per_model_vector_maps(
    out_dir: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
) -> list[Path]:
    """Export 3 modular standalone per-model 2D error vector map PNG assets."""
    panels = [
        ("FRIIS_METAL_2WAY", r"Peta Vektor Galat 2D: Friis Backscatter 2-Arah ($1/d^4$)", C_FRIIS, "peta_vektor_friis.png"),
        ("ALL_RAW", "Peta Vektor Galat 2D: Kalibrasi Penuh (Seluruh Titik)", C_ALL, "peta_vektor_kalibrasi_penuh.png"),
        (featured_key, "Peta Vektor Galat 2D: Kalibrasi Terbaik (4 Titik)", C_BEST, "peta_vektor_kalibrasi_terbaik.png"),
    ]
    handles = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor="#f59e0b", markeredgecolor=C_NAVY, ms=10.0, label="Koordinat Aktual (U01–U09)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=C_SLATE, markeredgecolor=C_NAVY, ms=7.2, label="Estimasi Posisi"),
        Line2D([0], [0], color=C_SLATE, lw=1.5, ls="--", label="Batas Segitiga Antena"),
    ]
    created: list[Path] = []
    out_dir.mkdir(parents=True, exist_ok=True)
    for mkey, mtitle, col, fname in panels:
        fig, ax = plt.subplots(figsize=(5.5, 5.75))
        _draw_2d_vector_map_panel(ax, eval_settled, mkey, "", col, badge_fontsize=7.6)
        fig.suptitle(mtitle, fontsize=10.2, fontweight="bold", y=0.976)
        fig.legend(
            handles=handles,
            loc="upper center",
            bbox_to_anchor=(0.5, 0.930),
            ncol=3,
            frameon=True,
            facecolor="#f8fafc",
            edgecolor="#cbd5e1",
            fontsize=6.9,
            columnspacing=0.9,
            handletextpad=0.35,
        )
        fig.tight_layout(rect=(0.0, 0.0, 1.0, 0.875))
        out_path = out_dir / fname
        fig.savefig(out_path, dpi=DPI)
        plt.close(fig)
        created.append(out_path)
    return created


def _add_broken_yaxis_marks(
    ax_top: plt.Axes,
    ax_bot: plt.Axes,
    height_ratios: tuple[float, float],
) -> None:
    """Style a clean two-panel broken Y-axis with matched-angle diagonal slash marks on the left spine."""
    ax_top.spines["bottom"].set_visible(False)
    ax_bot.spines["top"].set_visible(False)
    ax_top.tick_params(axis="x", which="both", bottom=False, top=False, labelbottom=False)

    h_top, h_bot = height_ratios
    dx = 0.0085
    dy_bot = 0.028
    dy_top = dy_bot * (h_bot / h_top)
    mark_kw = dict(color=C_NAVY, lw=1.25, clip_on=False, zorder=10)
    ax_top.plot((-dx, +dx), (-dy_top, +dy_top), transform=ax_top.transAxes, **mark_kw)
    ax_bot.plot((-dx, +dx), (1.0 - dy_bot, 1.0 + dy_bot), transform=ax_bot.transAxes, **mark_kw)


def plot_2d_error_per_point(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """Standalone per-point 3-model Euclidean error chart (U01-U09) with true two-panel broken Y-axis."""
    height_ratios = (1.05, 1.85)
    fig, (ax_top, ax_bot) = plt.subplots(
        2,
        1,
        sharex=True,
        figsize=(12.6, 5.75),
        gridspec_kw={"height_ratios": height_ratios, "hspace": 0.08},
    )
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    models = [
        ("FRIIS_METAL_2WAY", r"Friis 2-Arah Tag Logam ($1/d^4$)", C_FRIIS),
        ("ALL_RAW", "Kalibrasi Penuh", C_ALL),
        (featured_key, "Kalibrasi Terbaik (4 Titik)", C_BEST),
    ]
    step = 0.27
    w_bar = 0.245
    y_bot_hi = 3.25
    y_top_lo, y_top_hi = 3.8, 29.0

    for idx, (mkey, mlbl, col) in enumerate(models):
        errs_tm = [eval_settled[(mkey, "TM20")]["points"][n]["err_m"] for n in names]
        x_pos = x + (idx - (len(models) - 1) / 2.0) * step

        for ax in (ax_top, ax_bot):
            ax.bar(
                x_pos,
                errs_tm,
                width=w_bar,
                color=col,
                alpha=0.90,
                edgecolor=C_NAVY,
                linewidth=0.55,
                label=mlbl,
                zorder=3,
            )

        for bx, et in zip(x_pos, errs_tm):
            if et > y_bot_hi:
                ax_top.text(
                    bx,
                    et + 0.55,
                    fmt_id(et, 2),
                    ha="center",
                    va="bottom",
                    fontsize=7.6,
                    fontweight="bold",
                    color=col,
                    bbox=dict(boxstyle="round,pad=0.10", facecolor="white", edgecolor="none", alpha=0.92),
                    zorder=6,
                )
            else:
                ax_bot.text(
                    bx,
                    et + 0.05,
                    fmt_id(et, 2),
                    ha="center",
                    va="bottom",
                    fontsize=6.6,
                    fontweight="bold",
                    color=C_NAVY,
                    bbox=dict(boxstyle="round,pad=0.06", facecolor="white", edgecolor="none", alpha=0.88),
                    zorder=6,
                )

    ax_bot.axhline(1.0, color="#0f172a", lw=1.15, ls="--", zorder=2)
    legend_handles = [
        mpatches.Patch(facecolor=col, edgecolor=C_NAVY, alpha=0.90, label=mlbl)
        for _mk, mlbl, col in models
    ] + [
        Line2D([0], [0], color="#0f172a", lw=1.15, ls="--", label="Target 1,00 m"),
    ]

    ax_top.set_ylim(y_top_lo, y_top_hi)
    ax_top.set_yticks([5.0, 10.0, 15.0, 20.0, 25.0])
    ax_top.yaxis.set_major_formatter(id_comma_formatter(1))

    ax_bot.set_ylim(0.0, y_bot_hi)
    ax_bot.set_yticks([0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
    ax_bot.yaxis.set_major_formatter(id_comma_formatter(1))
    ax_bot.set_xticks(x)
    ax_bot.set_xticklabels(names, fontweight="bold")

    _add_broken_yaxis_marks(ax_top, ax_bot, height_ratios)

    fig.supylabel(r"Galat Euclidean 2D, $e_k$ (m)", x=0.016, y=0.47, fontsize=9.6, fontweight="bold")
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.525, 0.928),
        ncol=4,
        frameon=True,
        facecolor="white",
        framealpha=0.96,
        fontsize=8.3,
    )
    fig.suptitle("Galat Euclidean per Titik Uji pada 3 Model Propagasi", fontsize=11.6, fontweight="bold", y=0.978)
    fig.subplots_adjust(left=0.075, right=0.985, top=0.845, bottom=0.095, hspace=0.08)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_zone_comparison(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """Standalone zone MAE comparison chart across all 3 models with true two-panel broken Y-axis."""
    height_ratios = (1.0, 1.85)
    fig, (ax_top, ax_bot) = plt.subplots(
        2,
        1,
        sharex=True,
        figsize=(9.4, 5.55),
        gridspec_kw={"height_ratios": height_ratios, "hspace": 0.08},
    )
    zones = ["inside", "boundary", "outside"]
    zone_x = np.arange(len(zones))
    zone_lbls = ["Dalam Segitiga\n(U01, U02, U04)", "Tepi Segitiga\n(U03, U05, U07)", "Luar Segitiga\n(U06, U08, U09)"]
    models = [
        ("FRIIS_METAL_2WAY", r"Friis 2-Arah Tag Logam ($1/d^4$)", C_FRIIS),
        ("ALL_RAW", "Kalibrasi Penuh", C_ALL),
        (featured_key, "Kalibrasi Terbaik (4 Titik)", C_BEST),
    ]
    w2 = 0.24
    step2 = 0.265
    y_bot_hi = 2.78
    y_top_lo, y_top_hi = 9.0, 15.8

    for idx, (mkey, mlbl, col) in enumerate(models):
        res = eval_settled[(mkey, "TM20")]
        zvals = [res["zone_mae"][z] for z in zones]
        offset = (idx - (len(models) - 1) / 2.0) * step2

        for ax in (ax_top, ax_bot):
            ax.bar(
                zone_x + offset,
                zvals,
                width=w2,
                color=col,
                alpha=0.90,
                edgecolor=C_NAVY,
                linewidth=0.55,
                label=mlbl,
                zorder=3,
            )

        for bx, v in zip(zone_x + offset, zvals):
            if v > y_bot_hi:
                ax_top.text(
                    bx,
                    v + 0.18,
                    fmt_id(v, 2),
                    ha="center",
                    va="bottom",
                    fontsize=8.2,
                    fontweight="bold",
                    color=col,
                    bbox=dict(boxstyle="round,pad=0.10", facecolor="white", edgecolor="none", alpha=0.92),
                    zorder=6,
                )
            else:
                ax_bot.text(
                    bx,
                    v + 0.05,
                    fmt_id(v, 2),
                    ha="center",
                    va="bottom",
                    fontsize=8.2,
                    fontweight="bold",
                    color=C_NAVY,
                    bbox=dict(boxstyle="round,pad=0.08", facecolor="white", edgecolor="none", alpha=0.88),
                    zorder=6,
                )

    ax_bot.axhline(1.0, color="#0f172a", lw=1.15, ls="--", zorder=2)
    legend_handles = [
        mpatches.Patch(facecolor=col, edgecolor=C_NAVY, alpha=0.90, label=mlbl)
        for _mk, mlbl, col in models
    ] + [
        Line2D([0], [0], color="#0f172a", lw=1.15, ls="--", label="Target 1,00 m"),
    ]

    ax_top.set_ylim(y_top_lo, y_top_hi)
    ax_top.set_yticks([10.0, 12.0, 14.0])
    ax_top.yaxis.set_major_formatter(id_comma_formatter(1))

    ax_bot.set_ylim(0.0, y_bot_hi)
    ax_bot.set_yticks([0.0, 0.5, 1.0, 1.5, 2.0, 2.5])
    ax_bot.yaxis.set_major_formatter(id_comma_formatter(1))
    ax_bot.set_xticks(zone_x)
    ax_bot.set_xticklabels(zone_lbls, fontsize=8.8, fontweight="bold")

    _add_broken_yaxis_marks(ax_top, ax_bot, height_ratios)

    fig.supylabel("Rata-Rata Galat Zona, MAE (m)", x=0.018, y=0.47, fontsize=9.6, fontweight="bold")
    fig.legend(
        handles=legend_handles,
        loc="upper center",
        bbox_to_anchor=(0.535, 0.926),
        ncol=4,
        frameon=True,
        facecolor="white",
        framealpha=0.96,
        fontsize=7.9,
        columnspacing=1.1,
        handletextpad=0.5,
    )
    fig.suptitle("Rata-Rata Galat per Zona Segitiga", fontsize=11.6, fontweight="bold", y=0.978)
    fig.subplots_adjust(left=0.095, right=0.985, top=0.840, bottom=0.115, hspace=0.08)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_terkini_3_models(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
) -> None:
    """Standalone 3-model TERKINI (%) comparison on 2.5 s sliding windows (TM20 inference)."""
    fig, ax_terk = plt.subplots(figsize=(8.6, 4.9))
    model_order = [
        ("FRIIS_METAL_2WAY", "Friis Backscatter 2-Arah\n" + r"(Tag Logam, $1/d^4$)", C_FRIIS),
        ("ALL_RAW", "Kalibrasi Penuh\n(Seluruh Titik)", C_ALL),
        (featured_key, "Kalibrasi Terbaik\n(4 Titik)", C_BEST),
    ]
    x3 = np.arange(len(model_order))
    w3 = 0.46
    for idx, (mkey, _mlbl, col) in enumerate(model_order):
        sw_tm = sw_rows_by_key[(mkey, "TM20", 2.5)]
        t_tm = sw_tm["terkini_pct"]
        ax_terk.bar([x3[idx]], [t_tm], width=w3, color=col, alpha=0.90, edgecolor=C_NAVY, linewidth=0.6, zorder=3)
        ax_terk.text(x3[idx], t_tm + 1.4, f"{fmt_id(t_tm, 2)}%", ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=C_NAVY)

    ax_terk.set_xticks(x3)
    ax_terk.set_xticklabels([m[1] for m in model_order], fontsize=8.8, fontweight="bold")
    ax_terk.set_ylim(0.0, 74.0)
    ax_terk.yaxis.set_major_locator(MultipleLocator(15.0))
    ax_terk.yaxis.set_major_formatter(id_comma_formatter(0))
    ax_terk.set_ylabel("Ketersediaan Status TERKINI (%)")
    ax_terk.set_title("Status TERKINI 3 Model Propagasi (Window 2,5 s)", fontsize=11.4, fontweight="bold", pad=10)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_precision_per_point_best(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
) -> None:
    """Standalone per-point 2.5 s repeatability s_xy chart for Kalibrasi Terbaik (TM20 inference)."""
    fig, ax1 = plt.subplots(figsize=(9.2, 4.9))
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    tm = sw_rows_by_key[(featured_key, "TM20", 2.5)]
    sxy_tm = [tm["points"][n]["sxy_m"] for n in names]

    w = 0.56
    bars = ax1.bar(
        x,
        sxy_tm,
        width=w,
        color=C_BEST,
        alpha=0.90,
        edgecolor=C_NAVY,
        linewidth=0.55,
        label="Presisi per Titik",
        zorder=3,
    )
    mean_sxy = tm["mean_sxy_m"]
    ax1.axhline(
        mean_sxy,
        color=C_NAVY,
        lw=1.3,
        ls="--",
        label=f"Rata-Rata 9 Titik ($s_{{xy}}$ = {fmt_id(mean_sxy, 3)} m)",
        zorder=2,
    )
    for bar, v in zip(bars, sxy_tm):
        if not math.isnan(v):
            ax1.text(
                bar.get_x() + bar.get_width() / 2.0,
                v + 0.011,
                fmt_id(v, 2),
                ha="center",
                va="bottom",
                fontsize=8.2,
                fontweight="bold",
                color=C_NAVY,
                bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor="none", alpha=0.95),
                zorder=6,
            )

    ymax_s = max([v for v in sxy_tm if not math.isnan(v)] + [0.4]) * 1.24
    ax1.set_ylim(0.0, ymax_s)
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontsize=9.2, fontweight="bold")
    ax1.yaxis.set_major_formatter(id_comma_formatter(2))
    ax1.set_ylabel(r"Simpangan Baku Presisi 2D, $s_{xy}$ (m)")
    ax1.set_title("Presisi Pengulangan per Titik Uji (Kalibrasi Terbaik)", fontsize=11.4, fontweight="bold", pad=10)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.94, fontsize=8.4)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_status_distribution_best(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
) -> None:
    """Standalone per-point 2.5 s localization status stacked bar chart for Kalibrasi Terbaik + TM20."""
    fig, ax2 = plt.subplots(figsize=(9.2, 4.9))
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    tm = sw_rows_by_key[(featured_key, "TM20", 2.5)]
    p_terkini = [tm["points"][n]["terkini_pct"] for n in names]
    p_anom = [tm["points"][n]["anomalous_pct"] for n in names]
    p_insuff = [tm["points"][n]["insufficient_pct"] for n in names]

    ax2.bar(x, p_terkini, width=0.58, color=C_BEST, edgecolor=C_NAVY, linewidth=0.5, label=f"TERKINI ({fmt_id(tm['terkini_pct'],1)}%)", zorder=3)
    ax2.bar(x, p_anom, bottom=p_terkini, width=0.58, color="#f59e0b", edgecolor=C_NAVY, linewidth=0.5, label=f"TERTAHAN: Anomali ({fmt_id(tm['anomalous_pct'],1)}%)", zorder=3)
    b_ins = [a + b for a, b in zip(p_terkini, p_anom)]
    ax2.bar(x, p_insuff, bottom=b_ins, width=0.58, color=C_ALL, edgecolor=C_NAVY, linewidth=0.5, label=f"TERTAHAN: Kurang Sampel ({fmt_id(tm['insufficient_pct'],1)}%)", zorder=3)

    for xi, pt, pa, pi in zip(x, p_terkini, p_anom, p_insuff):
        if pt >= 12.0:
            ax2.text(xi, pt / 2.0, f"{fmt_id(pt,0)}%", ha="center", va="center", fontsize=8.0, fontweight="bold", color="white", zorder=5)
        elif pt >= 1.0:
            ax2.text(
                xi,
                pt + 2.6,
                f"{fmt_id(pt,0)}%",
                ha="center",
                va="bottom",
                fontsize=7.2,
                fontweight="bold",
                color=C_NAVY,
                bbox=dict(boxstyle="round,pad=0.14", facecolor="white", edgecolor=C_BEST, linewidth=0.8),
                zorder=6,
            )
        if pa >= 15.0:
            ax2.text(xi, pt + pa / 2.0, f"{fmt_id(pa,0)}%", ha="center", va="center", fontsize=7.6, fontweight="bold", color=C_NAVY, zorder=5)
        if pi >= 15.0:
            ax2.text(xi, pt + pa + pi / 2.0, f"{fmt_id(pi,0)}%", ha="center", va="center", fontsize=7.6, fontweight="bold", color="white", zorder=5)

    ax2.set_ylim(0.0, 114.0)
    ax2.set_xticks(x)
    ax2.set_xticklabels(names, fontsize=9.2, fontweight="bold")
    ax2.yaxis.set_major_locator(MultipleLocator(20.0))
    ax2.yaxis.set_major_formatter(id_comma_formatter(0))
    ax2.set_ylabel("Proporsi Window Pengamatan (%)")
    ax2.set_title("Distribusi Status Lokalisasi per Titik (Kalibrasi Terbaik)", fontsize=11.4, fontweight="bold", pad=10)
    ax2.legend(loc="upper center", frameon=True, facecolor="white", framealpha=0.95, fontsize=7.6, ncol=3)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)
