"""3D Log-Distance Path Loss (LDPL) OLS calibration, inversion, and clamping."""

from __future__ import annotations

import math

import numpy as np

from .config import DH_DAY2
from .io_utils import fmt_id
from .signal_processing import truncated_mean


def fit_raw_pooled_ldpl(
    d_vals: list[float],
    samples_by_pt: list[np.ndarray],
) -> dict[str, float]:
    """Unweighted pooled raw-RSSI OLS fit: RSSI(d) = rssi0 - 10 * n * log10(d)."""
    x_pts = np.log10(np.asarray(d_vals, dtype=float))
    y_means = np.asarray([float(np.mean(arr)) for arr in samples_by_pt], dtype=float)
    x_all = np.concatenate([np.full(len(arr), xp, dtype=float) for xp, arr in zip(x_pts, samples_by_pt)])
    y_all = np.concatenate(samples_by_pt)

    slope, intercept = np.polyfit(x_all, y_all, 1)
    n_exp = float(-slope / 10.0)
    rssi0 = float(intercept)

    yhat_all = rssi0 - 10.0 * n_exp * x_all
    yhat_pts = rssi0 - 10.0 * n_exp * x_pts

    ss_res_all = float(np.sum((y_all - yhat_all) ** 2))
    ss_tot_all = float(np.sum((y_all - np.mean(y_all)) ** 2))
    r2_smp = 1.0 - ss_res_all / ss_tot_all if ss_tot_all > 0 else 0.0
    rmse_smp = math.sqrt(ss_res_all / max(1, len(y_all) - 2))

    ss_res_pt = float(np.sum((y_means - yhat_pts) ** 2))
    ss_tot_pt = float(np.sum((y_means - np.mean(y_means)) ** 2))
    r2_pt = 1.0 - ss_res_pt / ss_tot_pt if ss_tot_pt > 0 else 0.0
    rmse_pt = math.sqrt(ss_res_pt / max(1, len(y_means) - 2))

    strictly_mono = all(y_means[i + 1] <= y_means[i] for i in range(len(y_means) - 1))
    return {
        "n_samples": int(len(y_all)),
        "rssi0": rssi0,
        "n_exp": n_exp,
        "r2_sample": r2_smp,
        "r2_point_mean": r2_pt,
        "rmse_sample_db": rmse_smp,
        "rmse_point_mean_db": rmse_pt,
        "strictly_monotonic": strictly_mono,
    }


def fit_tm20_point_ldpl(
    d_vals: list[float],
    samples_by_pt: list[np.ndarray],
) -> dict[str, float]:
    """Bab III Subbab 3.3.3 preprocessing OLS: 20% truncated mean per distance point, then OLS over k points."""
    x_pts = np.log10(np.asarray(d_vals, dtype=float))
    y_tm = np.asarray([truncated_mean(arr, 0.20) for arr in samples_by_pt], dtype=float)
    x_all = np.concatenate([np.full(len(arr), xp, dtype=float) for xp, arr in zip(x_pts, samples_by_pt)])
    y_all = np.concatenate(samples_by_pt)

    slope, intercept = np.polyfit(x_pts, y_tm, 1)
    n_exp = float(-slope / 10.0)
    rssi0 = float(intercept)

    yhat_pts = rssi0 - 10.0 * n_exp * x_pts
    ss_res_pt = float(np.sum((y_tm - yhat_pts) ** 2))
    ss_tot_pt = float(np.sum((y_tm - np.mean(y_tm)) ** 2))
    r2_pt = 1.0 - ss_res_pt / ss_tot_pt if ss_tot_pt > 0 else 0.0
    rmse_pt = math.sqrt(ss_res_pt / max(1, len(y_tm) - 2))

    yhat_all = rssi0 - 10.0 * n_exp * x_all
    ss_res_all = float(np.sum((y_all - yhat_all) ** 2))
    ss_tot_all = float(np.sum((y_all - np.mean(y_all)) ** 2))
    r2_smp_raw = 1.0 - ss_res_all / ss_tot_all if ss_tot_all > 0 else 0.0
    rmse_smp_raw = math.sqrt(ss_res_all / max(1, len(y_all) - 2))

    strictly_mono_tm = all(y_tm[i + 1] <= y_tm[i] for i in range(len(y_tm) - 1))
    return {
        "n_samples": int(len(y_all)),
        "rssi0": rssi0,
        "n_exp": n_exp,
        "r2_point_tm20": r2_pt,
        "rmse_point_tm20_db": rmse_pt,
        "r2_sample_on_raw": r2_smp_raw,
        "rmse_sample_on_raw_db": rmse_smp_raw,
        "strictly_monotonic_tm20": strictly_mono_tm,
    }


def invert_3d_ldpl(
    rssi: float,
    rssi0: float,
    n_exp: float,
    delta_h: float = DH_DAY2,
) -> tuple[float, float, bool]:
    """Invert 3D-LDPL RSSI into slant distance d_3D and horizontal projection d_xy.

    Clamps d_xy to 0.0 m whenever the inverted slant distance d_3D < delta_h.
    """
    d3d = 10.0 ** ((rssi0 - rssi) / (10.0 * n_exp))
    clamped = d3d < delta_h
    d_xy = math.sqrt(max(0.0, d3d * d3d - delta_h * delta_h))
    return d_xy, d3d, clamped


def compute_friis_two_way_backscatter_dbm(
    d_3d_m: float | np.ndarray,
    pt_dbm: float = 30.0,
    gr_dbi: float = 5.0,
    gt_dbi: float = 0.0,
    freq_hz: float = 921.25e6,
    loss_factor: float = 1.0,
    pol_loss_one_way_db: float = 3.0,
    cable_loss_one_way_db: float = 0.0,
) -> float | np.ndarray:
    """Compute theoretical monostatic two-way UHF RFID Friis backscatter RSSI in dBm.

    Follows Khan et al. (2024, Sec. 3.1, p. 3, Eq. 1) combined with two-way
    polarization coupling (Rubio & Bolduc, 2026, Sec. 2.1) and optional round-trip
    coaxial feeder attenuation:
        RSSI = (G_T^2 * G_R^2 * lambda^4 * P_T * L) / ((4 * pi)^4 * d^4) * rho_pol^2 / L_cable^2
        RSSI_dBm = 10 * log10(RSSI / 1 mW)
    """
    c_m_s = 299_792_458.0
    wavelength_m = c_m_s / freq_hz
    d_arr = np.asarray(d_3d_m, dtype=float)
    fspl_two_way_db = 40.0 * np.log10(wavelength_m / (4.0 * math.pi * d_arr))
    rssi_dbm = (
        pt_dbm
        + 2.0 * gr_dbi
        + 2.0 * gt_dbi
        + fspl_two_way_db
        + 10.0 * math.log10(loss_factor)
        - 2.0 * pol_loss_one_way_db
        - 2.0 * cable_loss_one_way_db
    )
    if np.ndim(d_3d_m) == 0:
        return float(rssi_dbm)
    return rssi_dbm


def ldpl_eq_str(rssi0: float, n_exp: float, var: str = "d_3D") -> str:
    """Format a plain-text Indonesian LDPL equation string."""
    coef = 10.0 * n_exp
    if coef >= 0:
        return f"RSSI({var}) = {fmt_id(rssi0, 2)} - {fmt_id(coef, 2)} log10({var})"
    return f"RSSI({var}) = {fmt_id(rssi0, 2)} + {fmt_id(abs(coef), 2)} log10({var})"


def ldpl_eq_tex(rssi0: float, n_exp: float) -> str:
    """Format a Matplotlib mathtext LDPL equation string."""
    coef = 10.0 * n_exp
    if coef >= 0:
        return rf"$\mathrm{{RSSI}} = {fmt_id(rssi0, 2)} - {fmt_id(coef, 2)}\log_{{10}}(d_{{3\mathrm{{D}}}})$"
    return rf"$\mathrm{{RSSI}} = {fmt_id(rssi0, 2)} + {fmt_id(abs(coef), 2)}\log_{{10}}(d_{{3\mathrm{{D}}}})$"
