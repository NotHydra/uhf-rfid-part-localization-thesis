"""Structural tests verifying isolated imports and path invariants of thesis_package."""

from __future__ import annotations

import importlib
from pathlib import Path

import pytest

MODULE_EXPORTS = [
    ("thesis_package", ["compute_all", "write_all_csvs", "generate_all_charts"]),
    ("thesis_package.config", ["THESIS_FD_ROOT", "ANCHORS_2D", "U_GRID", "EPS_MAX"]),
    ("thesis_package.io_utils", ["fmt_id", "fmt_int_id", "parse_ts", "load_csv_rows", "write_csv"]),
    ("thesis_package.signal_processing", ["truncated_mean"]),
    ("thesis_package.ldpl", ["compute_friis_two_way_backscatter_dbm", "fit_raw_pooled_ldpl", "fit_tm20_point_ldpl", "invert_3d_ldpl", "ldpl_eq_str", "ldpl_eq_tex"]),
    ("thesis_package.combination_search", ["run_combination_search_for_antenna"]),
    ("thesis_package.trilateration", ["solve_2d_lls", "geom_residual_2d"]),
    ("thesis_package.evaluation_1d", ["extract_calibration_windows", "build_model_registry", "evaluate_1d_radial_accuracy"]),
    ("thesis_package.evaluation_2d", ["extract_grid_observations", "evaluate_2d_settled", "evaluate_2d_sliding_window"]),
    ("thesis_package.pipeline", ["compute_all", "write_all_csvs"]),
    ("thesis_package.audit", ["verify_persisted_csvs", "audit_markdown_reports"]),
    ("thesis_package.reporting", ["print_summary"]),
    ("thesis_package.charts", ["generate_all_charts"]),
    ("thesis_package.charts.common", ["configure_mpl", "create_2plus1_figure", "id_comma_formatter", "draw_active_zone_base"]),
    ("thesis_package.charts.timelines", ["plot_calibration_timeline", "plot_grid2d_timeline"]),
    ("thesis_package.charts.ldpl_1d", ["plot_1d_ldpl_single_antenna", "plot_combination_landscape", "plot_1d_full_calibration_curves", "plot_1d_best_calibration_curves", "plot_1d_friis_backscatter_curves", "plot_1d_three_model_comparison", "plot_1d_per_antenna_assets"]),
    ("thesis_package.charts.grid_2d", ["plot_2d_summary_vector_maps", "plot_2d_per_model_vector_maps", "plot_2d_error_per_point", "plot_2d_zone_comparison", "plot_2d_terkini_3_models", "plot_2d_precision_per_point_best", "plot_2d_status_distribution_best"]),
]


@pytest.mark.parametrize(("module_name", "expected_symbols"), MODULE_EXPORTS)
def test_submodule_imports_cleanly_and_exposes_symbols(module_name: str, expected_symbols: list[str]) -> None:
    mod = importlib.import_module(module_name)
    for sym in expected_symbols:
        assert hasattr(mod, sym), f"{module_name} missing expected symbol {sym}"


def test_config_paths_resolve_to_thesis_bundle() -> None:
    from thesis_package import config

    assert config.THESIS_FD_ROOT.name == "thesis"
    assert config.THESIS_FD_ROOT.parent.name == "field-documentation"
    assert config.CSV_DAY1.exists()
    assert config.CSV_DAY2.exists()
    assert config.RESULTS_DIR.exists()
    assert config.CHARTS_DIR.exists()
    assert config.REPORTS_DIR.exists()


def test_direct_pipeline_and_verifier_accept_explicit_target_dir(computed_ctx: dict, tmp_path: Path) -> None:
    from thesis_package.audit import verify_persisted_csvs
    from thesis_package.pipeline import write_all_csvs

    out_dir = tmp_path / "explicit_results"
    write_all_csvs(computed_ctx, results_dir=out_dir)
    verify_persisted_csvs(computed_ctx, results_dir=out_dir)
