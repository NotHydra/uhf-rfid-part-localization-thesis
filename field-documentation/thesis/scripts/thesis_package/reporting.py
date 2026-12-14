"""Console summary printer for 1D calibration search and 2D LLS_2D evaluation."""

from __future__ import annotations


def print_summary(ctx: dict) -> None:
    """Print human-readable 1D combination search and 2D LLS_2D evaluation summaries."""
    print("\n=== 1D EXHAUSTIVE COMBINATION SEARCH SUMMARY (2,065 SUBSETS, RAW & TM20 3D-LDPL) ===")
    for ant in ("A1", "A2", "A3"):
        print(f"\n[{ant}] total combinations = {len(ctx['combos_by_ant'][ant])}")
        for tag in ("ALL_RAW", "BEST_COMB_K4", "BEST_COMB_K3"):
            r = ctx["selected_by_ant"][ant][tag]
            print(
                f"  RAW  {tag:<18} k={r['k_points']:<2} pts=[{r['distances_xy_str']:<42}] "
                f"RSSI0={r['rssi0_dbm']:7.2f} n={r['n_exp']:6.3f} R2_smp={r['r2_sample']:.4f} "
                f"R2_pt={r['r2_point_mean']:.4f} RMSE_smp={r['rmse_sample_db']:.2f}"
            )
        for tag in ("ALL_TM20", "BEST_COMB_K4_TM20", "BEST_COMB_K3_TM20"):
            r = ctx["selected_by_ant"][ant][tag]
            print(
                f"  TM20 {tag:<18} k={r['k_points']:<2} pts=[{r['distances_xy_str']:<42}] "
                f"RSSI0={r['rssi0_tm20_dbm']:7.2f} n={r['n_exp_tm20']:6.3f} R2_smp={r['r2_sample_tm20_on_raw']:.4f} "
                f"R2_pt_tm={r['r2_point_tm20']:.4f} RMSE_smp={r['rmse_sample_tm20_on_raw_db']:.2f}"
            )

    print(f"\n=== FEATURED 1D-OPTIMAL MODEL (df >= 2): {ctx['featured_key']} ({ctx['featured_label']}) ===")
    print("\n=== 2D LLS_2D SETTLED EVALUATION (U01-U09, TM20 INFERENCE) ===")
    for r in ctx["csv04_rows"]:
        if r["inference_agg"] == "TM20":
            print(
                f"  {r['model_key']:<24} MAE={r['mae_m']} RMSE={r['rmse_m']} Max={r['max_err_m']} "
                f"<1m={r['submeter_count']}/9 Clamp={r['clamp_count_of_27']}/27 "
                f"Zone(I/B/O)={r['mae_inside_m']}/{r['mae_boundary_m']}/{r['mae_outside_m']}"
            )
    print("\n=== 2D LLS_2D SLIDING WINDOW (2.5 s, TM20 vs RAW_MEAN) ===")
    for r in ctx["csv05_rows"]:
        if r["window_sec"] == "2.5":
            print(
                f"  {r['model_key']:<24} {r['inference_agg']:<8} TERKINI={r['terkini_pct']:>6}% "
                f"INSUFF={r['insufficient_pct']:>5}% ANOM={r['anomalous_pct']:>5}% "
                f"s_xy={r['mean_sxy_m']:>6} win_MAE={r['win_mae_m']:>6}"
            )
