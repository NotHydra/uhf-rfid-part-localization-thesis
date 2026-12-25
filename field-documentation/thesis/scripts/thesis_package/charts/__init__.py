"""Chart generation orchestrator for all 38 publication-grade thesis PNGs (20 primary + 18 modular per-panel)."""

from __future__ import annotations

from pathlib import Path

from ..config import A1_DAY1_WINDOWS, A2_DAY1_WINDOWS, A3_DAY2_WINDOWS, CHARTS_DIR
from .common import configure_mpl, create_2plus1_figure, draw_active_zone_base, id_comma_formatter
from .grid_2d import (
    plot_2d_error_per_point,
    plot_2d_per_model_vector_maps,
    plot_2d_precision_per_point_best,
    plot_2d_status_distribution_best,
    plot_2d_summary_vector_maps,
    plot_2d_terkini_3_models,
    plot_2d_zone_comparison,
)
from .ldpl_1d import (
    plot_1d_best_calibration_curves,
    plot_1d_friis_backscatter_curves,
    plot_1d_full_calibration_curves,
    plot_1d_ldpl_single_antenna,
    plot_1d_per_antenna_assets,
    plot_1d_three_model_comparison,
    plot_combination_landscape,
)
from .timelines import plot_calibration_timeline, plot_grid2d_timeline


def generate_all_charts(ctx: dict, charts_dir: Path | None = None) -> list[Path]:
    """Generate all 38 PNG charts (20 primary + 15 ldpl-1d/per-antenna + 3 grid-2d-summary/per-model)."""
    configure_mpl()
    root_dir = charts_dir if charts_dir is not None else CHARTS_DIR
    created: list[Path] = []
    t_dir = root_dir / "timelines"
    l_dir = root_dir / "ldpl-1d"
    s_dir = root_dir / "grid-2d-summary"

    # 1. Six per-antenna chronological raw RSSI timelines
    p = t_dir / "01_timeline_kalibrasi_a1_hari1.png"
    plot_calibration_timeline(
        p,
        1,
        "Timeline RSSI Kalibrasi Antena 1",
        ctx["rows_d1"],
        A1_DAY1_WINDOWS,
        "2026-12-04 14:04:00",
        "2026-12-04 14:44:00",
    )
    created.append(p)

    p = t_dir / "02_timeline_kalibrasi_a2_hari1.png"
    plot_calibration_timeline(
        p,
        2,
        "Timeline RSSI Kalibrasi Antena 2",
        ctx["rows_d1"],
        A2_DAY1_WINDOWS,
        "2026-12-04 16:18:30",
        "2026-12-04 16:42:30",
    )
    created.append(p)

    p = t_dir / "03_timeline_kalibrasi_a3_hari2.png"
    plot_calibration_timeline(
        p,
        3,
        "Timeline RSSI Kalibrasi Antena 3",
        ctx["rows_d2"],
        A3_DAY2_WINDOWS,
        "2026-12-07 13:32:30",
        "2026-12-07 14:13:30",
        extra_annotation=("2026-12-07 13:39:30", "2026-12-07 14:04:45", "Gangguan Forklift dan Jeda Daya\n(Dieksklusi)"),
    )
    created.append(p)

    for idx, port in enumerate((1, 2, 3), 4):
        p = t_dir / f"0{idx}_timeline_grid_2d_a{port}_hari2.png"
        plot_grid2d_timeline(p, port, ctx["rows_d2"])
        created.append(p)

    # 2. Eight 1D 3D-LDPL charts (RAW calibration, standalone Friis 1/d^4, & unified 3-model comparison)
    for idx, ant in enumerate(("A1", "A2", "A3"), 1):
        port, d_xy_all, smp_all, dh = ctx["ant_data"][ant]
        p = l_dir / f"0{idx}_ldpl_3d_antena{port}_kurva_kalibrasi.png"
        plot_1d_ldpl_single_antenna(p, ant, port, d_xy_all, smp_all, dh, ctx["selected_by_ant"][ant])
        created.append(p)

    p = l_dir / "04_ldpl_3d_perbandingan_kombinasi_titik.png"
    plot_combination_landscape(p, ctx["combos_by_ant"], ctx["selected_by_ant"])
    created.append(p)

    p = l_dir / "05_ldpl_3d_kalibrasi_penuh_per_antena.png"
    plot_1d_full_calibration_curves(p, ctx["ant_data"])
    created.append(p)

    p = l_dir / "06_ldpl_3d_kalibrasi_terbaik_per_antena.png"
    plot_1d_best_calibration_curves(p, ctx["ant_data"], ctx["selected_by_ant"])
    created.append(p)

    p = l_dir / "07_ldpl_3d_perbandingan_tiga_model_dan_friis.png"
    plot_1d_three_model_comparison(p, ctx["ant_data"], ctx["selected_by_ant"])
    created.append(p)

    p = l_dir / "08_ldpl_3d_model_teoretis_friis_per_antena.png"
    plot_1d_friis_backscatter_curves(p, ctx["ant_data"])
    created.append(p)

    # 2b. Fifteen modular single-antenna 1D PNG assets (5 topics x 3 antennas)
    created.extend(
        plot_1d_per_antenna_assets(
            l_dir / "per-antenna",
            ctx["ant_data"],
            ctx["combos_by_ant"],
            ctx["selected_by_ant"],
        )
    )

    # 3. Six 2D summary charts (3 core models under uniform TM20 inference) + 3 modular per-model vector maps
    fk, fl = ctx["featured_key"], ctx["featured_label"]
    p = s_dir / "01_grid_2d_peta_vektor_ringkasan.png"
    plot_2d_summary_vector_maps(p, ctx["eval_settled"], fk, fl)
    created.append(p)

    created.extend(plot_2d_per_model_vector_maps(s_dir / "per-model", ctx["eval_settled"], fk))

    p = s_dir / "02_grid_2d_galat_per_titik.png"
    plot_2d_error_per_point(p, ctx["eval_settled"], fk, fl)
    created.append(p)

    p = s_dir / "03_grid_2d_galat_per_zona.png"
    plot_2d_zone_comparison(p, ctx["eval_settled"], fk, fl)
    created.append(p)

    p = s_dir / "04_grid_2d_status_terkini_3_model.png"
    plot_2d_terkini_3_models(p, ctx["sw_summary"], fk)
    created.append(p)

    p = s_dir / "05_grid_2d_presisi_per_titik_best_raw.png"
    plot_2d_precision_per_point_best(p, ctx["sw_summary"], fk)
    created.append(p)

    p = s_dir / "06_grid_2d_distribusi_status_best_raw.png"
    plot_2d_status_distribution_best(p, ctx["sw_summary"], fk)
    created.append(p)

    return created


__all__ = [
    "configure_mpl",
    "create_2plus1_figure",
    "draw_active_zone_base",
    "generate_all_charts",
    "id_comma_formatter",
    "plot_1d_best_calibration_curves",
    "plot_1d_friis_backscatter_curves",
    "plot_1d_full_calibration_curves",
    "plot_1d_ldpl_single_antenna",
    "plot_1d_per_antenna_assets",
    "plot_1d_three_model_comparison",
    "plot_2d_error_per_point",
    "plot_2d_per_model_vector_maps",
    "plot_2d_precision_per_point_best",
    "plot_2d_status_distribution_best",
    "plot_2d_summary_vector_maps",
    "plot_2d_terkini_3_models",
    "plot_2d_zone_comparison",
    "plot_calibration_timeline",
    "plot_combination_landscape",
    "plot_grid2d_timeline",
]
