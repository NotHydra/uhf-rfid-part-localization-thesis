#!/usr/bin/env python3
"""Reproducible Thesis Empirical Package Generator (field-documentation/thesis/).

Thin CLI entrypoint and backward-compatible facade delegating all domain logic
to the modular `thesis_package` library:
  - `thesis_package.config`: paths, Setup v2 geometry, Friis constants, windows, palette
  - `thesis_package.signal_processing`: TM20 truncated mean filtering
  - `thesis_package.ldpl`: 3D-LDPL OLS calibration (`RAW`), clamping inversion, & Friis 2-way backscatter
  - `thesis_package.combination_search`: 2,065-subset exhaustive 1D search (`n > 0`, `df >= 2`)
  - `thesis_package.trilateration`: closed-form 2D LLS trilateration & chi-square residual
  - `thesis_package.evaluation_1d` & `evaluation_2d`: 1D radial & 2D U01-U09 evaluation (3 models, TM20 inference)
  - `thesis_package.pipeline`: `compute_all` & CSV persistence
  - `thesis_package.charts`: 38 publication-grade PNG generators (20 primary + 18 modular per-panel assets)
  - `thesis_package.audit`: CSV verification & Markdown report parity/hygiene checks
  - `thesis_package.reporting`: console summary table output

Dependencies: Python stdlib + numpy + matplotlib (zero pandas, zero scipy).
"""

from __future__ import annotations

import argparse
from pathlib import Path

from thesis_package import (
    A1_DAY1_WINDOWS,
    A2_DAY1_WINDOWS,
    A3_DAY2_WINDOWS,
    ANCHORS_2D,
    BAY_XMAX,
    BAY_XMIN,
    BAY_YMAX,
    BAY_YMIN,
    C_ALL,
    C_BEST,
    C_BORDER,
    C_FRIIS,
    C_NAVY,
    C_SLATE,
    CHARTS_DIR,
    CSV_DAY1,
    CSV_DAY2,
    DH_DAY1,
    DH_DAY2,
    DPI,
    EPS_MAX,
    FIELD_ROOT,
    FRIIS_CABLE_LOSS_ONE_WAY_DB,
    FRIIS_FREQ_HZ,
    FRIIS_GR_DBI,
    FRIIS_GT_METAL_DBI,
    FRIIS_LOSS_FACTOR_METAL,
    FRIIS_POL_LOSS_ONE_WAY_DB,
    FRIIS_PT_DBM,
    M_MIN,
    OBS_XMAX,
    OBS_XMIN,
    OBS_YMAX,
    OBS_YMIN,
    PORT_COLORS,
    PORT_NAMES,
    REPORTS_DIR,
    RESULTS_DIR,
    TAG05_EPC,
    THESIS_FD_ROOT,
    U_GRID,
    V2_DATASETS,
    _clean_md_cell,
    _parse_md_tables,
    audit_markdown_reports as _audit_markdown_reports,
    compute_all,
    compute_friis_two_way_backscatter_dbm,
    configure_mpl,
    create_2plus1_figure,
    draw_active_zone_base,
    fit_raw_pooled_ldpl,
    fit_tm20_point_ldpl,
    fmt_id,
    fmt_int_id,
    generate_all_charts as _generate_all_charts,
    geom_residual_2d,
    id_comma_formatter,
    invert_3d_ldpl,
    ldpl_eq_str,
    ldpl_eq_tex,
    load_csv_rows,
    parse_ts,
    plot_1d_best_calibration_curves,
    plot_1d_friis_backscatter_curves,
    plot_1d_full_calibration_curves,
    plot_1d_ldpl_single_antenna,
    plot_1d_per_antenna_assets,
    plot_1d_three_model_comparison,
    plot_2d_error_per_point,
    plot_2d_per_model_vector_maps,
    plot_2d_precision_per_point_best,
    plot_2d_status_distribution_best,
    plot_2d_summary_vector_maps,
    plot_2d_terkini_3_models,
    plot_2d_zone_comparison,
    plot_calibration_timeline,
    plot_combination_landscape,
    plot_grid2d_timeline,
    print_summary,
    run_combination_search_for_antenna,
    solve_2d_lls,
    truncated_mean,
    verify_persisted_csvs as _verify_persisted_csvs,
    write_all_csvs as _write_all_csvs,
    write_csv,
)


def write_all_csvs(ctx: dict, results_dir: Path | None = None) -> None:
    _write_all_csvs(ctx, results_dir=RESULTS_DIR if results_dir is None else results_dir)


def generate_all_charts(ctx: dict, charts_dir: Path | None = None) -> list[Path]:
    return _generate_all_charts(ctx, charts_dir=CHARTS_DIR if charts_dir is None else charts_dir)


def verify_persisted_csvs(ctx: dict, results_dir: Path | None = None) -> None:
    _verify_persisted_csvs(ctx, results_dir=RESULTS_DIR if results_dir is None else results_dir)


def audit_markdown_reports(
    ctx: dict,
    thesis_fd_root: Path | None = None,
    reports_dir: Path | None = None,
) -> None:
    _audit_markdown_reports(
        ctx,
        thesis_fd_root=THESIS_FD_ROOT if thesis_fd_root is None else thesis_fd_root,
        reports_dir=REPORTS_DIR if reports_dir is None else reports_dir,
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Generate field-documentation/thesis/ empirical package.")
    ap.add_argument("--verify-stats", action="store_true", help="Verify persisted CSVs without regenerating charts.")
    ap.add_argument("--audit-reports", action="store_true", help="Audit numeric parity in README.md and reports/01..04.")
    ap.add_argument("--csv-only", action="store_true", help="Write CSVs and print summary without generating PNGs.")
    args = ap.parse_args()

    ctx = compute_all()

    if args.verify_stats:
        verify_persisted_csvs(ctx)
        if args.audit_reports:
            audit_markdown_reports(ctx)
        return 0

    write_all_csvs(ctx)
    print_summary(ctx)

    if not args.csv_only:
        created = generate_all_charts(ctx)
        print(f"\nGenerated {len(created)} publication-grade PNG charts under {CHARTS_DIR}.")

    if args.audit_reports:
        audit_markdown_reports(ctx)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
