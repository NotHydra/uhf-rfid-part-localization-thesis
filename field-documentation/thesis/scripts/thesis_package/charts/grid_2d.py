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
    C_G4,
    C_N2,
    C_NAVY,
    C_SLATE,
    C_TM20_ALL,
    C_TM20_BEST,
    DPI,
    U_GRID,
)
from ..io_utils import fmt_id
from .common import draw_active_zone_base, id_comma_formatter


def plot_2d_summary_vector_maps(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """2x3 aggregate vector map comparing all 12 variations (6 models x TM20 & RAW_MEAN)."""
    panels = [
        ("ALL_RAW", "Kalibrasi Penuh (RAW)", C_ALL),
        (featured_key, "Kalibrasi Terbaik (RAW)", C_BEST),
        ("FS_N2_PER_ANT", "Ruang Bebas 1-Arah (n = 2,0)", C_N2),
        ("ALL_TM20", "Kalibrasi Penuh (TM20)", C_TM20_ALL),
        ("BEST_COMB_K4_TM20", "Kalibrasi Terbaik (TM20)", C_TM20_BEST),
        ("FS_G4_PER_ANT", "Backscatter 2-Arah (γ = 4,0)", C_G4),
    ]
    xlo, xhi = 0.25, 4.15
    ylo, yhi = 2.52, 6.75
    fig, axes = plt.subplots(2, 3, figsize=(16.0, 10.6))
    for ax, (mkey, mtitle, col) in zip(axes.flat, panels):
        draw_active_zone_base(ax)
        res_tm = eval_settled[(mkey, "TM20")]
        res_rw = eval_settled[(mkey, "RAW_MEAN")]
        n_offmap_tm = 0
        n_offmap_rw = 0
        for name, gt, *_ in U_GRID:
            gx, gy = gt
            ax.scatter([gx], [gy], marker="*", s=110, color="#f59e0b", edgecolor=C_NAVY, linewidth=0.7, zorder=6)

            for agg_tag, res_a, is_tm in (("RAW_MEAN", res_rw, False), ("TM20", res_tm, True)):
                ex, ey = res_a["points"][name]["est_x"], res_a["points"][name]["est_y"]
                in_bounds = (xlo + 0.08 <= ex <= xhi - 0.08) and (ylo + 0.08 <= ey <= yhi - 0.08)
                if in_bounds:
                    if is_tm:
                        ax.scatter([ex], [ey], marker="o", s=48, color=col, edgecolor=C_NAVY, linewidth=0.7, zorder=6)
                        ax.annotate(
                            "",
                            xy=(ex, ey),
                            xytext=(gx, gy),
                            arrowprops=dict(arrowstyle="->", color=col, lw=1.25, alpha=0.82),
                            zorder=5,
                        )
                    else:
                        ax.scatter([ex], [ey], marker="D", s=22, facecolor="white", edgecolor=C_NAVY, linewidth=0.75, zorder=7)
                        ax.annotate(
                            "",
                            xy=(ex, ey),
                            xytext=(gx, gy),
                            arrowprops=dict(arrowstyle="->", color="#64748b", lw=0.85, ls=":", alpha=0.68),
                            zorder=4,
                        )
                else:
                    if is_tm:
                        n_offmap_tm += 1
                    else:
                        n_offmap_rw += 1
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
                            color=col if is_tm else "#64748b",
                            lw=1.45 if is_tm else 0.95,
                            ls="--" if is_tm else ":",
                            alpha=0.90 if is_tm else 0.70,
                        ),
                        zorder=6 if is_tm else 4,
                    )

            dx_u, dy_u = (0.11, 0.14) if name == "U05" else (0.06, 0.07)
            ax.text(
                gx + dx_u,
                gy + dy_u,
                name,
                fontsize=7.5,
                fontweight="bold",
                color=C_NAVY,
                bbox=dict(boxstyle="round,pad=0.08", facecolor="white", edgecolor="none", alpha=0.78),
                zorder=8,
            )

        offmap_line = ""
        if n_offmap_tm > 0 or n_offmap_rw > 0:
            offmap_line = f"\nPanah putus: {n_offmap_tm}/9 (TM20) dan {n_offmap_rw}/9 (Rata-Rata Mentah) di luar peta"
        badge = (
            f"TM20: MAE {fmt_id(res_tm['mae_m'], 3)} m | RMSE {fmt_id(res_tm['rmse_m'], 3)} m | Clamping {res_tm['clamp_count']}/27\n"
            f"Rata-Rata Mentah: MAE {fmt_id(res_rw['mae_m'], 3)} m | RMSE {fmt_id(res_rw['rmse_m'], 3)} m | Clamping {res_rw['clamp_count']}/27"
            f"{offmap_line}"
        )
        ax.text(
            0.985,
            0.018,
            badge,
            transform=ax.transAxes,
            ha="right",
            va="bottom",
            fontsize=5.85,
            linespacing=1.32,
            fontweight="bold",
            color=C_NAVY,
            bbox=dict(boxstyle="round,pad=0.34", facecolor="#f8fafc", edgecolor=col, linewidth=1.1, alpha=0.96),
            zorder=9,
        )
        ax.set_title(mtitle, fontsize=10.0, pad=8)

    handles = [
        Line2D([0], [0], marker="*", color="w", markerfacecolor="#f59e0b", markeredgecolor=C_NAVY, ms=10, label="Koordinat Aktual (U01–U09)"),
        Line2D([0], [0], marker="o", color="w", markerfacecolor=C_SLATE, markeredgecolor=C_NAVY, ms=7, label="Estimasi TM20"),
        Line2D([0], [0], marker="D", color="w", markerfacecolor="white", markeredgecolor=C_NAVY, ms=5.5, label="Estimasi Rata-Rata Mentah"),
        Line2D([0], [0], color=C_SLATE, lw=1.5, ls="--", label="Batas Segitiga Antena"),
    ]
    fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.962), ncol=4, frameon=True, facecolor="white")
    fig.suptitle("Peta Vektor Galat Lokalisasi 2D: 12 Variasi Model Kalibrasi dan Ruang Bebas", fontsize=12.2, fontweight="bold", y=0.992)
    fig.tight_layout(rect=[0, 0, 1, 0.932])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_error_per_point(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """Standalone per-point 12-variation Euclidean error chart (U01-U09, TM20 vs RAW_MEAN)."""
    fig, ax1 = plt.subplots(figsize=(13.6, 5.2))
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    models = [
        (featured_key, "Terbaik (RAW)", C_BEST),
        ("BEST_COMB_K4_TM20", "Terbaik (TM20)", C_TM20_BEST),
        ("ALL_RAW", "Penuh (RAW)", C_ALL),
        ("ALL_TM20", "Penuh (TM20)", C_TM20_ALL),
        ("FS_N2_PER_ANT", "1-Arah (n = 2,0)", C_N2),
        ("FS_G4_PER_ANT", "Backscatter (γ = 4,0)", C_G4),
    ]
    pair_step = 0.144
    w_half = 0.065
    y_cap = 3.2
    for idx, (mkey, mlbl, col) in enumerate(models):
        errs_tm = [eval_settled[(mkey, "TM20")]["points"][n]["err_m"] for n in names]
        errs_rw = [eval_settled[(mkey, "RAW_MEAN")]["points"][n]["err_m"] for n in names]
        center_off = (idx - (len(models) - 1) / 2.0) * pair_step
        x_tm = x + center_off - w_half / 2.0
        x_rw = x + center_off + w_half / 2.0

        ax1.bar(
            x_tm,
            [min(e, y_cap) for e in errs_tm],
            width=w_half,
            color=col,
            alpha=0.90,
            edgecolor=C_NAVY,
            linewidth=0.35,
            label=mlbl,
            zorder=3,
        )
        ax1.bar(
            x_rw,
            [min(e, y_cap) for e in errs_rw],
            width=w_half,
            color=col,
            alpha=0.38,
            hatch="///",
            edgecolor=C_NAVY,
            linewidth=0.35,
            zorder=3,
        )
        for bx_t, bx_r, et, er in zip(x_tm, x_rw, errs_tm, errs_rw):
            if et > y_cap:
                ax1.text(bx_t, y_cap + 0.08, fmt_id(et, 1), ha="center", va="bottom", fontsize=5.6, fontweight="bold", color=col, rotation=90)
            if er > y_cap:
                ax1.text(bx_r, y_cap + 0.08, fmt_id(er, 1), ha="center", va="bottom", fontsize=5.6, color=col, rotation=90)

    ax1.axhline(1.0, color="#0f172a", lw=1.1, ls="--", zorder=4)
    legend_handles = [
        mpatches.Patch(facecolor=col, edgecolor=C_NAVY, alpha=0.90, label=mlbl)
        for _mk, mlbl, col in models
    ] + [
        mpatches.Patch(facecolor=C_SLATE, edgecolor=C_NAVY, alpha=0.90, label="Solid: TM20 (α = 0,20)"),
        mpatches.Patch(facecolor=C_SLATE, edgecolor=C_NAVY, alpha=0.38, hatch="///", label="Arsir: Rata-Rata Mentah"),
        Line2D([0], [0], color="#0f172a", lw=1.1, ls="--", label="Target 1,00 m"),
    ]
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontweight="bold")
    ax1.set_ylim(0.0, 4.75)
    ax1.yaxis.set_major_formatter(id_comma_formatter(1))
    ax1.set_ylabel(r"Galat Euclidean 2D, $e_k$ (m) [dipotong di 3,2 m]")
    ax1.set_title("Galat Euclidean per Titik Uji (12 Variasi: TM20 vs. Rata-Rata Mentah)", fontsize=11.4, fontweight="bold", pad=10)
    ax1.legend(handles=legend_handles, loc="upper left", frameon=True, facecolor="white", framealpha=0.95, fontsize=7.5, ncol=5)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_zone_comparison(
    out_path: Path,
    eval_settled: dict[tuple[str, str], dict],
    featured_key: str,
    featured_label: str,
) -> None:
    """Standalone zone MAE comparison chart across inside/boundary/outside triangle zones."""
    fig, ax2 = plt.subplots(figsize=(8.6, 5.0))
    zones = ["inside", "boundary", "outside"]
    zone_x = np.arange(len(zones))
    zone_lbls = ["Dalam Segitiga\n(U01, U02, U04)", "Tepi Segitiga\n(U03, U05, U07)", "Luar Segitiga\n(U06, U08, U09)"]
    stable_models = [
        (featured_key, "Terbaik (RAW)", C_BEST),
        ("BEST_COMB_K4_TM20", "Terbaik (TM20)", C_TM20_BEST),
        ("FS_N2_PER_ANT", "1-Arah (n = 2,0)", C_N2),
        ("FS_G4_PER_ANT", "Backscatter (γ = 4,0)", C_G4),
    ]
    w2 = 0.18
    step2 = 0.20
    for idx, (mkey, mlbl, col) in enumerate(stable_models):
        res = eval_settled[(mkey, "TM20")]
        zvals = [res["zone_mae"][z] for z in zones]
        offset = (idx - (len(stable_models) - 1) / 2.0) * step2
        bars = ax2.bar(zone_x + offset, zvals, width=w2, color=col, alpha=0.88, edgecolor=C_NAVY, linewidth=0.45, label=f"{mlbl} (Clamping {res['clamp_count']}/27)", zorder=3)
        for bar, v in zip(bars, zvals):
            ax2.text(
                bar.get_x() + bar.get_width() / 2.0,
                v + 0.03,
                fmt_id(v, 2),
                ha="center",
                va="bottom",
                fontsize=7.6,
                fontweight="bold",
                color=C_NAVY,
            )

    ax2.axhline(1.0, color="#0f172a", lw=1.1, ls="--", label="Target 1,00 m", zorder=4)
    ax2.set_xticks(zone_x)
    ax2.set_xticklabels(zone_lbls, fontsize=8.8, fontweight="bold")
    ax2.set_ylim(0.0, 2.15)
    ax2.yaxis.set_major_locator(MultipleLocator(0.5))
    ax2.yaxis.set_major_formatter(id_comma_formatter(1))
    ax2.set_ylabel("Rata-Rata Galat Zona, MAE (m)")
    ax2.set_title("Rata-Rata Galat per Zona Segitiga (TM20)", fontsize=11.4, fontweight="bold", pad=10)
    ax2.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.94, fontsize=7.6, ncol=2)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_terkini_12_variations(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
) -> None:
    """Standalone 12-variation TERKINI (%) comparison on 2.5 s sliding windows."""
    fig, ax_terk = plt.subplots(figsize=(8.8, 4.9))
    model_order = [
        ("ALL_RAW", "Penuh\n(RAW)", C_ALL),
        ("ALL_TM20", "Penuh\n(TM20)", C_TM20_ALL),
        (featured_key, "Terbaik\n(RAW)", C_BEST),
        ("BEST_COMB_K4_TM20", "Terbaik\n(TM20)", C_TM20_BEST),
        ("FS_N2_PER_ANT", "1-Arah\n(n = 2,0)", C_N2),
        ("FS_G4_PER_ANT", "Backscatter\n(γ = 4,0)", C_G4),
    ]
    x6 = np.arange(len(model_order))
    w6 = 0.34
    for idx, (mkey, _mlbl, col) in enumerate(model_order):
        sw_tm = sw_rows_by_key[(mkey, "TM20", 2.5)]
        sw_rw = sw_rows_by_key[(mkey, "RAW_MEAN", 2.5)]
        bx_tm = x6[idx] - w6 / 2.0 - 0.015
        bx_rw = x6[idx] + w6 / 2.0 + 0.015

        t_tm, t_rw = sw_tm["terkini_pct"], sw_rw["terkini_pct"]
        ax_terk.bar([bx_tm], [t_tm], width=w6, color=col, alpha=0.90, edgecolor=C_NAVY, linewidth=0.5, zorder=3)
        ax_terk.bar([bx_rw], [t_rw], width=w6, color=col, alpha=0.38, hatch="///", edgecolor=C_NAVY, linewidth=0.5, zorder=3)
        ax_terk.text(bx_tm, t_tm + 1.2, f"{fmt_id(t_tm, 1)}%", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color=C_NAVY, rotation=35)
        ax_terk.text(bx_rw, t_rw + 1.2, f"{fmt_id(t_rw, 1)}%", ha="center", va="bottom", fontsize=7.2, color=C_SLATE, rotation=35)

    inf_handles = [
        mpatches.Patch(facecolor=C_SLATE, edgecolor=C_NAVY, alpha=0.90, label="Inferensi TM20 (α = 0,20)"),
        mpatches.Patch(facecolor=C_SLATE, edgecolor=C_NAVY, alpha=0.38, hatch="///", label="Inferensi Rata-Rata Mentah (tanpa filter)"),
    ]
    ax_terk.set_xticks(x6)
    ax_terk.set_xticklabels([m[1] for m in model_order], fontsize=8.6, fontweight="bold")
    ax_terk.set_ylim(0.0, 78.0)
    ax_terk.yaxis.set_major_locator(MultipleLocator(15.0))
    ax_terk.yaxis.set_major_formatter(id_comma_formatter(0))
    ax_terk.set_ylabel("Ketersediaan Status TERKINI (%)")
    ax_terk.set_title("Status TERKINI 12 Variasi (Window 2,5 s)", fontsize=11.4, fontweight="bold", pad=10)
    ax_terk.legend(handles=inf_handles, loc="upper right", frameon=True, facecolor="white", framealpha=0.94, fontsize=8.0)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_precision_per_point_best(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
) -> None:
    """Standalone per-point 2.5 s repeatability s_xy chart for BEST_RAW (TM20 vs RAW_MEAN)."""
    fig, ax1 = plt.subplots(figsize=(9.2, 4.9))
    names = [g[0] for g in U_GRID]
    x = np.arange(len(names))

    tm = sw_rows_by_key[(featured_key, "TM20", 2.5)]
    rw = sw_rows_by_key[(featured_key, "RAW_MEAN", 2.5)]

    sxy_tm = [tm["points"][n]["sxy_m"] for n in names]
    sxy_rw = [rw["points"][n]["sxy_m"] for n in names]

    w = 0.34
    b1 = ax1.bar(x - w / 2 - 0.015, sxy_tm, width=w, color=C_BEST, edgecolor=C_NAVY, linewidth=0.5, label=f"TM20 (α = 0,20; rata-rata {fmt_id(tm['mean_sxy_m'],3)} m)", zorder=3)
    b2 = ax1.bar(x + w / 2 + 0.015, sxy_rw, width=w, color="#94a3b8", edgecolor=C_NAVY, linewidth=0.5, label=f"Rata-Rata Mentah (tanpa filter; rata-rata {fmt_id(rw['mean_sxy_m'],3)} m)", zorder=3)
    for bar, v in zip(b1, sxy_tm):
        if not math.isnan(v):
            ax1.text(bar.get_x() + bar.get_width() / 2 - 0.02, v + 0.009, fmt_id(v, 2), ha="center", va="bottom", fontsize=7.4, fontweight="bold", color=C_BEST)
    for bar, v in zip(b2, sxy_rw):
        if not math.isnan(v):
            ax1.text(bar.get_x() + bar.get_width() / 2 + 0.02, v + 0.009, fmt_id(v, 2), ha="center", va="bottom", fontsize=7.4, color=C_SLATE)

    ymax_s = max([v for v in sxy_tm + sxy_rw if not math.isnan(v)] + [0.4]) * 1.24
    ax1.set_ylim(0.0, ymax_s)
    ax1.set_xticks(x)
    ax1.set_xticklabels(names, fontsize=9.2, fontweight="bold")
    ax1.yaxis.set_major_formatter(id_comma_formatter(2))
    ax1.set_ylabel(r"Simpangan Baku Presisi 2D, $s_{xy}$ (m)")
    ax1.set_title("Presisi Pengulangan per Titik Uji (Kalibrasi Terbaik RAW)", fontsize=11.4, fontweight="bold", pad=10)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", framealpha=0.94, fontsize=8.2)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)


def plot_2d_status_distribution_best(
    out_path: Path,
    sw_rows_by_key: dict[tuple[str, str, float], dict],
    featured_key: str,
) -> None:
    """Standalone per-point 2.5 s localization status stacked bar chart for BEST_RAW TM20."""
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
    ax2.set_title("Distribusi Status Lokalisasi per Titik (Kalibrasi Terbaik RAW + TM20)", fontsize=11.4, fontweight="bold", pad=10)
    ax2.legend(loc="upper center", frameon=True, facecolor="white", framealpha=0.95, fontsize=7.6, ncol=3)

    fig.tight_layout()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=DPI)
    plt.close(fig)
