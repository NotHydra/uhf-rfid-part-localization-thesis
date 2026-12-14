"""Exhaustive 1D calibration-point subset combination search (zero-leakage Opsi A)."""

from __future__ import annotations

import itertools
import math

import numpy as np

from .io_utils import fmt_id
from .ldpl import fit_raw_pooled_ldpl, fit_tm20_point_ldpl


def run_combination_search_for_antenna(
    ant_label: str,
    d_xy_all: list[float],
    samples_all: list[np.ndarray],
    delta_h: float,
) -> tuple[list[dict], dict[str, dict]]:
    """Exhaustive 3D-LDPL search over all k >= 3 combinations for both RAW_POOLED_OLS and TM20_POINT_OLS.

    Ranks candidates strictly on Gold Open Access 1D OLS criteria (zero U01-U09 leakage):
      1. Positive physical attenuation exponent n_i > 0 (Pereira, 2025)
      2. Highest sample-level R^2_smp on raw samples (Chicco et al., 2021)
      3. Lowest sample-level residual RMSE sigma_smp
    Best operational subsets additionally require residual df = k - 2 >= 2 (k >= 4; Illowsky & Dean, 2023).
    """
    m = len(d_xy_all)
    d_3d_all = [math.hypot(d, delta_h) for d in d_xy_all]

    records: list[dict] = []
    for k in range(3, m + 1):
        for idxs in itertools.combinations(range(m), k):
            dxy_sub = [d_xy_all[i] for i in idxs]
            d3d_sub = [d_3d_all[i] for i in idxs]
            smp_sub = [samples_all[i] for i in idxs]
            fit = fit_raw_pooled_ldpl(d3d_sub, smp_sub)
            fit_tm = fit_tm20_point_ldpl(d3d_sub, smp_sub)

            is_all = k == m
            is_contig = all(idxs[j + 1] == idxs[j] + 1 for j in range(k - 1))
            is_prefix_1m = is_contig and idxs[0] == 0
            span = dxy_sub[-1] - dxy_sub[0]

            pos_decay = fit["n_exp"] > 0.0
            pos_decay_tm = fit_tm["n_exp"] > 0.0

            records.append(
                {
                    "antenna": ant_label,
                    "indices": idxs,
                    "k_points": k,
                    "distances_xy_str": ";".join(f"{d:.2f}" for d in dxy_sub),
                    "distances_xy_id": ", ".join(fmt_id(d, 2) for d in dxy_sub),
                    "d_xy_min_m": dxy_sub[0],
                    "d_xy_max_m": dxy_sub[-1],
                    "d_xy_span_m": span,
                    "delta_h_m": delta_h,
                    "is_all_points": is_all,
                    "is_contiguous": is_contig,
                    "is_prefix_from_1m": is_prefix_1m,
                    "n_samples_raw": fit["n_samples"],
                    "rssi0_dbm": fit["rssi0"],
                    "n_exp": fit["n_exp"],
                    "r2_sample": fit["r2_sample"],
                    "r2_point_mean": fit["r2_point_mean"],
                    "rmse_sample_db": fit["rmse_sample_db"],
                    "rmse_point_mean_db": fit["rmse_point_mean_db"],
                    "positive_decay": pos_decay,
                    "strictly_monotonic_means": fit["strictly_monotonic"],
                    "rssi0_tm20_dbm": fit_tm["rssi0"],
                    "n_exp_tm20": fit_tm["n_exp"],
                    "r2_point_tm20": fit_tm["r2_point_tm20"],
                    "rmse_point_tm20_db": fit_tm["rmse_point_tm20_db"],
                    "r2_sample_tm20_on_raw": fit_tm["r2_sample_on_raw"],
                    "rmse_sample_tm20_on_raw_db": fit_tm["rmse_sample_on_raw_db"],
                    "positive_decay_tm20": pos_decay_tm,
                    "strictly_monotonic_tm20": fit_tm["strictly_monotonic_tm20"],
                    "selection_tags": [],
                    "selection_tags_tm20": [],
                }
            )

    def rank_key_1d(r: dict) -> tuple:
        return (
            1 if r["positive_decay"] else 0,
            round(r["r2_sample"], 6),
            -round(r["rmse_sample_db"], 6),
        )

    def rank_key_tm20(r: dict) -> tuple:
        return (
            1 if r["positive_decay_tm20"] else 0,
            round(r["r2_sample_tm20_on_raw"], 6),
            -round(r["rmse_sample_tm20_on_raw_db"], 6),
        )

    # Sort all records by TM20 rank descending first to assign rank_1d_tm20 cleanly
    records_tm_sorted = sorted(records, key=rank_key_tm20, reverse=True)
    for rank_idx, rec in enumerate(records_tm_sorted, 1):
        rec["rank_1d_tm20"] = rank_idx

    # Sort all records by RAW 1D rank descending to assign rank_1d_all
    records.sort(key=rank_key_1d, reverse=True)
    for rank_idx, rec in enumerate(records, 1):
        rec["rank_1d_all"] = rank_idx

    # Select canonical zero-leakage representatives (RAW_POOLED_OLS & TM20_POINT_OLS)
    all_raw = next(r for r in records if r["is_all_points"])

    comb_k4 = [r for r in records if r["k_points"] - 2 >= 2]
    best_comb_k4 = max(comb_k4, key=rank_key_1d)
    best_comb_k3 = records[0]  # #1 overall across k >= 3

    best_comb_k4_tm20 = max(comb_k4, key=rank_key_tm20)
    best_comb_k3_tm20 = records_tm_sorted[0]

    selected_raw_tags = {
        "ALL_RAW": all_raw,
        "BEST_COMB_K4": best_comb_k4,
        "BEST_COMB_K3": best_comb_k3,
    }
    for tag, rec in selected_raw_tags.items():
        rec["selection_tags"].append(tag)

    selected_tm20_tags = {
        "ALL_TM20": all_raw,
        "BEST_COMB_K4_TM20": best_comb_k4_tm20,
        "BEST_COMB_K3_TM20": best_comb_k3_tm20,
    }
    for tag, rec in selected_tm20_tags.items():
        rec["selection_tags_tm20"].append(tag)

    selected = {**selected_raw_tags, **selected_tm20_tags}
    return records, selected
