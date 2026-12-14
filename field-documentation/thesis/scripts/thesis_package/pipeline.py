"""Top-level Setup v2 computation orchestrator and CSV writer."""

from __future__ import annotations

from pathlib import Path

from .config import (
    A1_DAY1_WINDOWS,
    A2_DAY1_WINDOWS,
    A3_DAY2_WINDOWS,
    CSV_DAY1,
    CSV_DAY2,
    DH_DAY1,
    DH_DAY2,
    RESULTS_DIR,
)
from .evaluation_1d import (
    build_model_registry,
    build_selected_models_dxy_audit,
    evaluate_1d_radial_accuracy,
    extract_calibration_windows,
    run_all_antenna_combination_searches,
)
from .evaluation_2d import (
    evaluate_2d_settled,
    evaluate_2d_sliding_window,
    extract_grid_observations,
)
from .io_utils import load_csv_rows, write_csv


def compute_all() -> dict:
    """Run the complete deterministic, zero-leakage 1D calibration & 2D LLS_2D evaluation pipeline."""
    rows_d1 = load_csv_rows(CSV_DAY1)
    rows_d2 = load_csv_rows(CSV_DAY2)

    a1_d, a1_s, w_a1 = extract_calibration_windows(rows_d1, A1_DAY1_WINDOWS, 1, DH_DAY1, "A1", "2026-12-04")
    a2_d, a2_s, w_a2 = extract_calibration_windows(rows_d1, A2_DAY1_WINDOWS, 2, DH_DAY1, "A2", "2026-12-04")
    a3_d, a3_s, w_a3 = extract_calibration_windows(rows_d2, A3_DAY2_WINDOWS, 3, DH_DAY2, "A3", "2026-12-07")
    csv01_rows = w_a1 + w_a2 + w_a3

    ant_data = {
        "A1": (1, a1_d, a1_s, DH_DAY1),
        "A2": (2, a2_d, a2_s, DH_DAY1),
        "A3": (3, a3_d, a3_s, DH_DAY2),
    }

    combos_by_ant, selected_by_ant, csv02_rows = run_all_antenna_combination_searches(ant_data)
    csv03_rows = build_selected_models_dxy_audit(ant_data, selected_by_ant)
    model_registry = build_model_registry(selected_by_ant)
    radial_1d_eval = evaluate_1d_radial_accuracy(ant_data, model_registry)

    u_raw_stats, u_ts_series = extract_grid_observations(rows_d2)
    eval_settled, csv04_rows = evaluate_2d_settled(u_raw_stats, model_registry)
    sw_summary, csv05_rows = evaluate_2d_sliding_window(u_ts_series, model_registry)

    # Featured Kalibrasi Terbaik model: zero-leakage 1D-optimal df >= 2 combinatorial bundle (direct 1D parameters)
    # selected strictly by n_i > 0 (Pereira, 2025) and highest R^2_smp / lowest RMSE_smp (Chicco et al., 2021).
    featured_key = "BEST_COMB_K4_DIRECT"
    featured_label = "Kalibrasi Terbaik (4 Titik)"

    return {
        "rows_d1": rows_d1,
        "rows_d2": rows_d2,
        "ant_data": ant_data,
        "combos_by_ant": combos_by_ant,
        "selected_by_ant": selected_by_ant,
        "u_raw_stats": u_raw_stats,
        "radial_1d_eval": radial_1d_eval,
        "eval_settled": eval_settled,
        "sw_summary": sw_summary,
        "featured_key": featured_key,
        "featured_label": featured_label,
        "csv01_rows": csv01_rows,
        "csv02_rows": csv02_rows,
        "csv03_rows": csv03_rows,
        "csv04_rows": csv04_rows,
        "csv05_rows": csv05_rows,
    }


def write_all_csvs(ctx: dict, results_dir: Path | None = None) -> None:
    """Persist all 5 audited thesis result CSV tables."""
    target_dir = results_dir if results_dir is not None else RESULTS_DIR
    write_csv(
        target_dir / "01_calibration_windows_summary.csv",
        list(ctx["csv01_rows"][0].keys()),
        ctx["csv01_rows"],
    )
    write_csv(
        target_dir / "02_ldpl_combination_search_all.csv",
        list(ctx["csv02_rows"][0].keys()),
        ctx["csv02_rows"],
    )
    write_csv(
        target_dir / "03_ldpl_selected_models_and_dxy_audit.csv",
        list(ctx["csv03_rows"][0].keys()),
        ctx["csv03_rows"],
    )
    write_csv(
        target_dir / "04_grid_u01_u09_2d_lls_settled.csv",
        list(ctx["csv04_rows"][0].keys()),
        ctx["csv04_rows"],
    )
    write_csv(
        target_dir / "05_grid_u01_u09_sliding_window.csv",
        list(ctx["csv05_rows"][0].keys()),
        ctx["csv05_rows"],
    )
