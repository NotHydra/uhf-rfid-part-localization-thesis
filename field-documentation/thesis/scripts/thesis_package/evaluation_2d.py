"""2D 3x3 test grid (U01-U09) observation extraction, settled LLS_2D, and sliding-window evaluation."""

from __future__ import annotations

import math

import numpy as np

from .config import BAY_XMAX, BAY_XMIN, BAY_YMAX, BAY_YMIN, DH_DAY2, EPS_MAX, M_MIN, U_GRID
from .evaluation_1d import ModelRegistry
from .io_utils import parse_ts
from .ldpl import invert_3d_ldpl
from .signal_processing import truncated_mean
from .trilateration import geom_residual_2d, solve_2d_lls


def extract_grid_observations(
    rows_d2: list[dict[str, str]],
) -> tuple[dict[str, dict], dict[str, tuple[float, dict[int, list[tuple[float, float]]]]]]:
    """Pre-extract U01-U09 settled summary statistics and per-port relative time series."""
    u_raw_stats: dict[str, dict] = {}
    u_ts_series: dict[str, tuple[float, dict[int, list[tuple[float, float]]]]] = {}
    for name, gt, t0, t1, zone, _ord, _ori in U_GRID:
        sub = [r for r in rows_d2 if t0 <= r["received_at_wita"][:19] <= t1]
        by_p = {p: [r for r in sub if int(r["antenna_port"]) == p] for p in (1, 2, 3)}
        rssi_p = {p: [float(r["rssi_dbm"]) for r in by_p[p]] for p in (1, 2, 3)}
        u_raw_stats[name] = {
            "gt": gt,
            "zone": zone,
            "counts": {p: len(rssi_p[p]) for p in (1, 2, 3)},
            "raw_mean": {p: float(np.mean(rssi_p[p])) for p in (1, 2, 3)},
            "tm20": {p: truncated_mean(rssi_p[p], 0.20) for p in (1, 2, 3)},
            "raw_sd": {p: float(np.std(rssi_p[p], ddof=1)) if len(rssi_p[p]) > 1 else 0.0 for p in (1, 2, 3)},
        }
        dt0, dt1 = parse_ts(t0), parse_ts(t1)
        dur = (dt1 - dt0).total_seconds()
        u_ts_series[name] = (
            dur,
            {p: [((parse_ts(r["received_at_wita"]) - dt0).total_seconds(), float(r["rssi_dbm"])) for r in by_p[p]] for p in (1, 2, 3)},
        )
    return u_raw_stats, u_ts_series


def evaluate_2d_settled(
    u_raw_stats: dict[str, dict],
    model_registry: ModelRegistry,
) -> tuple[dict[tuple[str, str], dict], list[dict]]:
    """Evaluate all 12 settled LLS_2D variations (6 models x TM20/RAW_MEAN) and build CSV 04 rows."""
    eval_settled: dict[tuple[str, str], dict] = {}
    csv04_rows: list[dict] = []
    for mkey, mlabel, params in model_registry:
        for inf_agg in ("TM20", "RAW_MEAN"):
            pts_out: dict[str, dict] = {}
            zone_errs: dict[str, list[float]] = {"inside": [], "boundary": [], "outside": []}
            all_errs: list[float] = []
            clamp_total = 0

            for name, (gx, gy), _t0, _t1, zone, _ord, _ori in U_GRID:
                rvals = [u_raw_stats[name]["tm20" if inf_agg == "TM20" else "raw_mean"][p] for p in (1, 2, 3)]
                dxy_l = []
                d3d_l = []
                cl_cnt = 0
                for p in (1, 2, 3):
                    r0, ne = params[p]
                    dxy_p, d3d_p, cl = invert_3d_ldpl(rvals[p - 1], r0, ne, DH_DAY2)
                    dxy_l.append(dxy_p)
                    d3d_l.append(d3d_p)
                    if cl:
                        cl_cnt += 1
                xh, yh = solve_2d_lls(dxy_l)
                ek = math.hypot(xh - gx, yh - gy)
                gres = geom_residual_2d(xh, yh, dxy_l)
                clamp_total += cl_cnt
                all_errs.append(ek)
                zone_errs[zone].append(ek)
                pts_out[name] = {
                    "est_x": xh,
                    "est_y": yh,
                    "err_m": ek,
                    "geom_res_m": gres,
                    "d_xy": dxy_l,
                    "d_3d": d3d_l,
                    "clamped_ports": cl_cnt,
                }

            mae = float(np.mean(all_errs))
            rmse = math.sqrt(float(np.mean([e * e for e in all_errs])))
            max_e = max(all_errs)
            subm = sum(1 for e in all_errs if e < 1.0)
            z_mae = {z: float(np.mean(vs)) for z, vs in zone_errs.items()}

            eval_settled[(mkey, inf_agg)] = {
                "label": mlabel,
                "params": params,
                "points": pts_out,
                "mae_m": mae,
                "rmse_m": rmse,
                "max_err_m": max_e,
                "submeter_count": subm,
                "clamp_count": clamp_total,
                "zone_mae": z_mae,
            }
            row_d = {
                "model_key": mkey,
                "model_label": mlabel,
                "inference_agg": inf_agg,
                "mae_m": f"{mae:.4f}",
                "rmse_m": f"{rmse:.4f}",
                "max_err_m": f"{max_e:.4f}",
                "submeter_count": subm,
                "clamp_count_of_27": clamp_total,
                "mae_inside_m": f"{z_mae['inside']:.4f}",
                "mae_boundary_m": f"{z_mae['boundary']:.4f}",
                "mae_outside_m": f"{z_mae['outside']:.4f}",
            }
            for name, *_ in U_GRID:
                pm = pts_out[name]
                row_d[f"{name}_est_x"] = f"{pm['est_x']:.4f}"
                row_d[f"{name}_est_y"] = f"{pm['est_y']:.4f}"
                row_d[f"{name}_err_m"] = f"{pm['err_m']:.4f}"
            csv04_rows.append(row_d)

    return eval_settled, csv04_rows


def evaluate_2d_sliding_window(
    u_ts_series: dict[str, tuple[float, dict[int, list[tuple[float, float]]]]],
    model_registry: ModelRegistry,
) -> tuple[dict[tuple[str, str, float], dict], list[dict]]:
    """Evaluate 2.5 s and 3.0 s sliding windows with M_MIN, bounds, and chi-square EPS_MAX gates (CSV 05)."""
    sw_keys = [
        "ALL_RAW",
        "ALL_TM20",
        "BEST_COMB_K4_DIRECT",
        "BEST_COMB_K4_TM20",
        "FS_N2_PER_ANT",
        "FS_G4_PER_ANT",
    ]
    params_map = {k: p for k, _, p in model_registry}
    label_map = {k: l for k, l, _ in model_registry}

    sw_summary: dict[tuple[str, str, float], dict] = {}
    csv05_rows: list[dict] = []
    for mkey in sw_keys:
        params = params_map[mkey]
        for inf_agg in ("TM20", "RAW_MEAN"):
            for win_s in (2.5, 3.0):
                pts_sw: dict[str, dict] = {}
                tot_w = tot_ok = tot_ins = tot_ano = tot_oob = 0
                sxy_valid: list[float] = []
                w_errs_all: list[float] = []

                for name, (gx, gy), *_ in U_GRID:
                    dur, per_p = u_ts_series[name]
                    n_wins = int(dur // win_s)
                    xs_ok: list[float] = []
                    ys_ok: list[float] = []
                    es_ok: list[float] = []
                    n_ins = n_ano = n_oob = 0

                    for wi in range(n_wins):
                        t_lo = wi * win_s
                        t_hi = t_lo + win_s
                        p_vals = {}
                        insuff = False
                        for p in (1, 2, 3):
                            vs = [v for t, v in per_p[p] if t_lo <= t < t_hi]
                            if len(vs) < M_MIN:
                                insuff = True
                                break
                            p_vals[p] = truncated_mean(vs, 0.20) if inf_agg == "TM20" else float(np.mean(vs))
                        if insuff:
                            n_ins += 1
                            continue
                        dxy_l = [invert_3d_ldpl(p_vals[p], params[p][0], params[p][1], DH_DAY2)[0] for p in (1, 2, 3)]
                        xh, yh = solve_2d_lls(dxy_l)
                        if not (BAY_XMIN <= xh <= BAY_XMAX and BAY_YMIN <= yh <= BAY_YMAX):
                            n_oob += 1
                            continue
                        if geom_residual_2d(xh, yh, dxy_l) > EPS_MAX:
                            n_ano += 1
                            continue
                        xs_ok.append(xh)
                        ys_ok.append(yh)
                        es_ok.append(math.hypot(xh - gx, yh - gy))

                    n_ok = len(xs_ok)
                    tot_w += n_wins
                    tot_ok += n_ok
                    tot_ins += n_ins
                    tot_ano += n_ano
                    tot_oob += n_oob

                    if n_ok >= 2:
                        sx = float(np.std(xs_ok, ddof=1))
                        sy = float(np.std(ys_ok, ddof=1))
                        sxy = math.hypot(sx, sy)
                        sxy_valid.append(sxy)
                    else:
                        sx = sy = sxy = float("nan")

                    mae_pt = float(np.mean(es_ok)) if es_ok else float("nan")
                    w_errs_all.extend(es_ok)

                    pts_sw[name] = {
                        "n_windows": n_wins,
                        "n_terkini": n_ok,
                        "n_insuff": n_ins,
                        "n_anom": n_ano,
                        "n_oob": n_oob,
                        "terkini_pct": 100.0 * n_ok / n_wins if n_wins else 0.0,
                        "insufficient_pct": 100.0 * n_ins / n_wins if n_wins else 0.0,
                        "anomalous_pct": 100.0 * n_ano / n_wins if n_wins else 0.0,
                        "out_of_bounds_pct": 100.0 * n_oob / n_wins if n_wins else 0.0,
                        "anom_or_oob_pct": 100.0 * (n_ano + n_oob) / n_wins if n_wins else 0.0,
                        "sx_m": sx,
                        "sy_m": sy,
                        "sxy_m": sxy,
                        "mae_win_m": mae_pt,
                    }

                mean_sxy = float(np.mean(sxy_valid)) if sxy_valid else float("nan")
                mean_mae_w = float(np.mean(w_errs_all)) if w_errs_all else float("nan")
                agg_d = {
                    "points": pts_sw,
                    "n_windows": tot_w,
                    "terkini_pct": 100.0 * tot_ok / tot_w if tot_w else 0.0,
                    "insufficient_pct": 100.0 * tot_ins / tot_w if tot_w else 0.0,
                    "anomalous_pct": 100.0 * tot_ano / tot_w if tot_w else 0.0,
                    "out_of_bounds_pct": 100.0 * tot_oob / tot_w if tot_w else 0.0,
                    "anom_or_oob_pct": 100.0 * (tot_ano + tot_oob) / tot_w if tot_w else 0.0,
                    "valid_sxy_points": len(sxy_valid),
                    "mean_sxy_m": mean_sxy,
                    "win_mae_m": mean_mae_w,
                }
                sw_summary[(mkey, inf_agg, win_s)] = agg_d

                row_sw = {
                    "model_key": mkey,
                    "model_label": label_map[mkey],
                    "inference_agg": inf_agg,
                    "window_sec": f"{win_s:.1f}",
                    "n_windows_total": tot_w,
                    "terkini_pct": f"{agg_d['terkini_pct']:.2f}",
                    "insufficient_pct": f"{agg_d['insufficient_pct']:.2f}",
                    "anomalous_pct": f"{agg_d['anomalous_pct']:.2f}",
                    "out_of_bounds_pct": f"{agg_d['out_of_bounds_pct']:.2f}",
                    "valid_sxy_points": f"{len(sxy_valid)}/9",
                    "mean_sxy_m": "" if math.isnan(mean_sxy) else f"{mean_sxy:.4f}",
                    "win_mae_m": "" if math.isnan(mean_mae_w) else f"{mean_mae_w:.4f}",
                }
                for name, *_ in U_GRID:
                    ps = pts_sw[name]
                    row_sw[f"{name}_sxy_m"] = "" if math.isnan(ps["sxy_m"]) else f"{ps['sxy_m']:.4f}"
                    row_sw[f"{name}_terkini_pct"] = f"{ps['terkini_pct']:.2f}"
                csv05_rows.append(row_sw)

    return sw_summary, csv05_rows
