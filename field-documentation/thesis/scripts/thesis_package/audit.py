"""Zero-write CSV persistence verification and Markdown report cell-by-cell/hygiene audits."""

from __future__ import annotations

import csv
import math
import re
from pathlib import Path

import numpy as np

from .config import (
    EPS_MAX,
    FRIIS_CABLE_LOSS_ONE_WAY_DB,
    FRIIS_FREQ_HZ,
    FRIIS_GR_DBI,
    FRIIS_GT_METAL_DBI,
    FRIIS_LOSS_FACTOR_METAL,
    FRIIS_POL_LOSS_ONE_WAY_DB,
    FRIIS_PT_DBM,
    REPORTS_DIR,
    RESULTS_DIR,
    THESIS_FD_ROOT,
    U_GRID,
)
from .io_utils import fmt_id, fmt_int_id
from .ldpl import compute_friis_two_way_backscatter_dbm
from .signal_processing import truncated_mean


def verify_persisted_csvs(ctx: dict, results_dir: Path | None = None) -> None:
    """Assert exact row count and cell-by-cell parity for all 5 persisted result CSVs."""
    target_dir = results_dir if results_dir is not None else RESULTS_DIR
    checks = [
        ("01_calibration_windows_summary.csv", ctx["csv01_rows"]),
        ("02_ldpl_combination_search_all.csv", ctx["csv02_rows"]),
        ("03_ldpl_selected_models_and_dxy_audit.csv", ctx["csv03_rows"]),
        ("04_grid_u01_u09_2d_lls_settled.csv", ctx["csv04_rows"]),
        ("05_grid_u01_u09_sliding_window.csv", ctx["csv05_rows"]),
    ]
    for fname, expected in checks:
        path = target_dir / fname
        if not path.exists():
            raise AssertionError(f"Missing CSV: {path}")
        with path.open("r", encoding="utf-8", newline="") as f:
            actual = list(csv.DictReader(f))
        if len(actual) != len(expected):
            raise AssertionError(f"Row count mismatch in {fname}: {len(actual)} vs {len(expected)}")
        for idx, (a, e) in enumerate(zip(actual, expected)):
            for k, v in e.items():
                if str(a.get(k, "")) != str(v):
                    raise AssertionError(f"Value mismatch in {fname} row {idx} col {k}: {a.get(k)} != {v}")
    print(f"CSV VERIFICATION PASSED: 5 CSVs verified ({len(ctx['csv02_rows'])} 1D combinations, {len(ctx['csv04_rows'])} 2D settled rows).")


def _parse_md_tables(md_path: Path) -> list[list[list[str]]]:
    tables: list[list[list[str]]] = []
    cur: list[list[str]] = []
    for line in md_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cur.append([c.strip() for c in stripped.strip("|").split("|")])
        elif cur:
            tables.append(cur)
            cur = []
    if cur:
        tables.append(cur)
    cleaned: list[list[list[str]]] = []
    for tbl in tables:
        cleaned.append([r for r in tbl if not all(re.fullmatch(r":?-+:?", c) for c in r)])
    return cleaned


def _clean_md_cell(s: str) -> str:
    return s.replace("**", "").replace("*", "").replace("`", "").strip()


def _fmt_pct_id(val: float, decimals: int = 2) -> str:
    """Format Indonesian percentage, omitting redundant trailing .0/.00 on exact integers."""
    rounded = round(float(val), decimals)
    if abs(rounded - round(rounded)) < 1e-9:
        return f"{int(round(rounded))}%"
    return f"{fmt_id(val, decimals)}%"


def audit_markdown_reports(
    ctx: dict,
    thesis_fd_root: Path | None = None,
    reports_dir: Path | None = None,
) -> None:
    """Full cell-by-cell & prose-hygiene audit across README.md, AGENTS.md, and reports/01..04."""
    root = thesis_fd_root if thesis_fd_root is not None else THESIS_FD_ROOT
    rep_dir = reports_dir if reports_dir is not None else REPORTS_DIR
    mismatches: list[str] = []

    def expect_substr(md_path: Path, token: str, desc: str) -> None:
        if not md_path.exists():
            mismatches.append(f"Missing report: {md_path.name}")
            return
        if token not in md_path.read_text(encoding="utf-8"):
            mismatches.append(f"{md_path.name} missing {desc}: expected `{token}`")

    # 1. Hygiene scan across every Markdown file in field-documentation/thesis/
    md_files = [root / "AGENTS.md", root / "README.md"] + sorted(rep_dir.glob("*.md"))
    banned_tokens = [
        ("—", "em-dash"),
        ("pandu gelombang", "banned calque"),
        ("selubung cembung", "banned calque"),
        ("melandaikan", "banned verb"),
        ("peluruhan", "banned noun"),
        ("di mana", "banned relative conjunction"),
        ("dimana", "banned relative conjunction"),
        ("bengkel", "banned term (use area kerja / area Pre-Machining)"),
        ("LDPL Terbaik", "banned label (use Kalibrasi Terbaik)"),
        ("Euklidean", "banned spelling (use Euclidean)"),
        ("et al.", "non-ITK citation style (use dkk.)"),
        ("06-pak-adi-raw-ldpl-lls-verification.md", "unlinked internal filename"),
        ("Target 1", "arbitrary unreferenced 1 m target threshold"),
        ("sub-meter", "arbitrary unreferenced 1 m cutoff phrasing"),
        ("< 1 m", "arbitrary unreferenced 1 m cutoff metric"),
    ]
    nested_italic_re = re.compile(r"(?<!\*)\*\([^*\n]*\*(?!\*)[^*\n]*\*(?!\*)")
    for mdp in md_files:
        if not mdp.exists():
            mismatches.append(f"Missing markdown file: {mdp.name}")
            continue
        txt = mdp.read_text(encoding="utf-8")
        for tok, reason in banned_tokens:
            if tok in txt:
                mismatches.append(f"{mdp.name} contains `{tok}` ({reason})")
        if nested_italic_re.search(txt):
            mismatches.append(f"{mdp.name} contains broken nested italics `*(...*...*`")

    # 2. Report 01 cell-by-cell audit (23 calibration windows) & narrative totals
    r01 = rep_dir / "01-calibration-rssi-timelines.md"
    for lbl, rows_src, port, t0_s, t1_s in [
        ("Cal A1 total", ctx["rows_d1"], 1, "2026-12-04 14:04:00", "2026-12-04 14:44:00"),
        ("Cal A2 total", ctx["rows_d1"], 2, "2026-12-04 16:18:30", "2026-12-04 16:42:30"),
        ("Cal A3 total", ctx["rows_d2"], 3, "2026-12-07 13:32:30", "2026-12-07 14:13:30"),
    ]:
        cnt_tot = sum(1 for r in rows_src if int(r["antenna_port"]) == port and t0_s <= r["received_at_wita"][:19] <= t1_s)
        expect_substr(r01, fmt_int_id(cnt_tot), lbl)
    for ant in ("A1", "A2", "A3"):
        expect_substr(r01, fmt_int_id(ctx["selected_by_ant"][ant]["ALL_RAW"]["n_samples_raw"]), f"{ant} clean sum")

    t01 = _parse_md_tables(r01)
    r01_rows = t01[0][1:] + t01[1][1:] + t01[2][1:]
    if len(r01_rows) != len(ctx["csv01_rows"]):
        mismatches.append(f"{r01.name} row count {len(r01_rows)} != {len(ctx['csv01_rows'])}")
    else:
        for idx, (mdr, csvr) in enumerate(zip(r01_rows, ctx["csv01_rows"])):
            _p, d_list, s_list, _dh = ctx["ant_data"][csvr["antenna"]]
            s_arr = s_list[d_list.index(float(csvr["d_xy_m"]))]
            got = [_clean_md_cell(x) for x in mdr]
            exp = [
                fmt_id(float(csvr["d_xy_m"]), 2),
                fmt_id(float(csvr["d_3d_m"]), 4),
                f"{csvr['window_start_wita'][11:]}–{csvr['window_end_wita'][11:]}",
                csvr["dwell_sec"],
                fmt_int_id(int(csvr["n_samples"])),
                fmt_id(len(s_arr) / float(csvr["dwell_sec"]), 2),
                fmt_id(float(np.mean(s_arr)), 2),
                fmt_id(float(np.std(s_arr, ddof=1)), 2),
                f"[{fmt_id(float(np.min(s_arr)), 2)}; {fmt_id(float(np.max(s_arr)), 2)}]",
                fmt_id(truncated_mean(s_arr, 0.20), 2),
            ]
            if got != exp:
                mismatches.append(f"{r01.name} row {idx} mismatch: got {got} != exp {exp}")

    # 3. Report 02 cell-by-cell audit
    # Table 1: 10 Friis link-budget rows; Table 2: 3 full rows; Table 3: 3 best rows;
    # Table 4: 6 d_3D vs d_xy audit rows; Table 5: 9 explicit equations (3 models x 3 antennas);
    # Table 6: 3 radial accuracy rows.
    r02 = rep_dir / "02-ldpl-calibration-and-subset-search.md"
    t02 = _parse_md_tables(r02)

    def _audit_r02_model_table(table_rows, tag: str, label: str) -> None:
        ants = ("A1", "A2", "A3")
        if len(table_rows) != len(ants):
            mismatches.append(f"{r02.name} {label} row count {len(table_rows)} != {len(ants)}")
            return
        for idx, (mdr, ant) in enumerate(zip(table_rows, ants)):
            rec = ctx["selected_by_ant"][ant][tag]
            got = [_clean_md_cell(x) for x in mdr]
            exp_vals = [
                str(rec["k_points"]),
                fmt_id(rec["rssi0_dbm"], 2),
                fmt_id(rec["n_exp"], 3),
                fmt_id(rec["r2_sample"], 4),
                fmt_id(rec["r2_point_mean"], 4),
                fmt_id(rec["rmse_sample_db"], 2),
            ]
            if got[1:2] + got[3:] != exp_vals:
                mismatches.append(f"{r02.name} {label} row {idx} ({ant} {tag}) mismatch: got {got[1:2]+got[3:]} != {exp_vals}")

    if len(t02) != 6:
        mismatches.append(f"{r02.name} table count {len(t02)} != 6")
    else:
        if len(t02[0][1:]) != 10:
            mismatches.append(f"{r02.name} Table 1 (Friis link budget) row count {len(t02[0][1:])} != 10")
        else:
            p0_p13 = float(
                compute_friis_two_way_backscatter_dbm(
                    1.0,
                    pt_dbm=FRIIS_PT_DBM,
                    gr_dbi=FRIIS_GR_DBI,
                    gt_dbi=FRIIS_GT_METAL_DBI,
                    freq_hz=FRIIS_FREQ_HZ,
                    loss_factor=FRIIS_LOSS_FACTOR_METAL,
                    pol_loss_one_way_db=FRIIS_POL_LOSS_ONE_WAY_DB,
                    cable_loss_one_way_db=FRIIS_CABLE_LOSS_ONE_WAY_DB[1],
                )
            )
            p0_p2 = float(
                compute_friis_two_way_backscatter_dbm(
                    1.0,
                    pt_dbm=FRIIS_PT_DBM,
                    gr_dbi=FRIIS_GR_DBI,
                    gt_dbi=FRIIS_GT_METAL_DBI,
                    freq_hz=FRIIS_FREQ_HZ,
                    loss_factor=FRIIS_LOSS_FACTOR_METAL,
                    pol_loss_one_way_db=FRIIS_POL_LOSS_ONE_WAY_DB,
                    cable_loss_one_way_db=FRIIS_CABLE_LOSS_ONE_WAY_DB[2],
                )
            )
            got_p13 = _clean_md_cell(t02[0][1:][8][1])
            got_p2 = _clean_md_cell(t02[0][1:][9][1])
            exp_p13 = f"{fmt_id(p0_p13, 4)} dBm"
            exp_p2 = f"{fmt_id(p0_p2, 4)} dBm"
            if got_p13 != exp_p13:
                mismatches.append(f"{r02.name} Table 1 row 8 (Port 1 & 3 Pr,0) mismatch: got {got_p13} != {exp_p13}")
            if got_p2 != exp_p2:
                mismatches.append(f"{r02.name} Table 1 row 9 (Port 2 Pr,0) mismatch: got {got_p2} != {exp_p2}")

        _audit_r02_model_table(t02[1][1:], "ALL_RAW", "Table 2 (full)")
        _audit_r02_model_table(t02[2][1:], "BEST_COMB_K4", "Table 3 (best)")

        if len(t02[3][1:]) != len(ctx["csv03_rows"]):
            mismatches.append(f"{r02.name} Table 4 row count {len(t02[3][1:])} != {len(ctx['csv03_rows'])}")
        else:
            for r_idx, (mdr, rr) in enumerate(zip(t02[3][1:], ctx["csv03_rows"])):
                got = [_clean_md_cell(x) for x in mdr]
                exp = [
                    fmt_id(float(rr["n_d3d"]), 3),
                    fmt_id(float(rr["r2_smp_d3d"]), 4),
                    fmt_id(float(rr["n_dxy"]), 3),
                    fmt_id(float(rr["r2_smp_dxy"]), 4),
                    f"{fmt_id(float(rr['n_shift_dxy_vs_d3d_pct']), 2)}%",
                ]
                if got[1:] != exp:
                    mismatches.append(f"{r02.name} Table 4 row {r_idx} mismatch: got {got[1:]} != {exp}")

        if len(t02[4][1:]) != 9:
            mismatches.append(f"{r02.name} Table 5 (equations) row count {len(t02[4][1:])} != 9")

        if len(t02[5][1:]) != len(ctx["radial_1d_eval"]):
            mismatches.append(f"{r02.name} Table 6 row count {len(t02[5][1:])} != {len(ctx['radial_1d_eval'])}")
        else:
            for r_idx, (mdr, rev) in enumerate(zip(t02[5][1:], ctx["radial_1d_eval"])):
                got = [_clean_md_cell(x) for x in mdr]
                exp = [
                    fmt_id(rev["mae_xy_a1"], 3),
                    fmt_id(rev["mae_xy_a2"], 3),
                    fmt_id(rev["mae_xy_a3"], 3),
                    fmt_id(rev["mae_xy_all"], 3),
                    fmt_id(rev["rmse_xy_all"], 3),
                    fmt_id(rev["mae_3d_all"], 3),
                    f"{rev['clamps']}/{rev['total_windows']}",
                ]
                if got[1:] != exp:
                    mismatches.append(f"{r02.name} Table 6 row {r_idx} ({rev['model_key']}) mismatch: got {got[1:]} != {exp}")

    expect_substr(r02, "-76,78", "A2 3.00m raw mean in prose")

    # 4. Report 03 cell-by-cell audit (9 grid points) & session totals
    r03 = rep_dir / "03-grid-3x3-rssi-timelines.md"
    for port, lbl in [(1, "Grid A1 total"), (2, "Grid A2 total"), (3, "Grid A3 total")]:
        cnt_tot = sum(1 for r in ctx["rows_d2"] if int(r["antenna_port"]) == port and "2026-12-07 14:32:00" <= r["received_at_wita"][:19] <= "2026-12-07 15:30:00")
        expect_substr(r03, fmt_int_id(cnt_tot), lbl)
    t03 = _parse_md_tables(r03)
    for idx, (mdr, ug) in enumerate(zip(t03[0][1:], sorted(U_GRID, key=lambda x: x[5]))):
        name, _gt, t0_s, t1_s, _z, ord_idx, _ori = ug
        st = ctx["u_raw_stats"][name]
        got = [_clean_md_cell(x) for x in mdr]
        exp = [
            str(ord_idx),
            f"{t0_s[11:]}–{t1_s[11:]}",
            f"{fmt_int_id(st['counts'][1])} / {fmt_int_id(st['counts'][2])} / {fmt_int_id(st['counts'][3])}",
            f"{fmt_id(st['raw_mean'][1], 2)} / {fmt_id(st['raw_mean'][2], 2)} / {fmt_id(st['raw_mean'][3], 2)}",
            f"{fmt_id(st['tm20'][1], 2)} / {fmt_id(st['tm20'][2], 2)} / {fmt_id(st['tm20'][3], 2)}",
        ]
        if [got[0]] + got[2:] != exp:
            mismatches.append(f"{r03.name} row {name} mismatch: got {[got[0]]+got[2:]} != {exp}")

    # 5. Report 04 & README cell-by-cell audit (3 core models under uniform TM20 inference)
    r04 = rep_dir / "04-grid-3x3-evaluation-summary.md"
    readme = root / "README.md"
    t04 = _parse_md_tables(r04)
    trd = _parse_md_tables(readme)

    sw_keys = ["FRIIS_METAL_2WAY", "ALL_RAW", ctx["featured_key"]]
    ordered_3 = [(mkey, "TM20") for mkey in sw_keys]

    if len(t04[0][1:]) != len(ordered_3):
        mismatches.append(f"{r04.name} Table 1 row count {len(t04[0][1:])} != {len(ordered_3)}")
    else:
        for idx, (mdr, (mkey, inf_agg)) in enumerate(zip(t04[0][1:], ordered_3)):
            res = ctx["eval_settled"][(mkey, inf_agg)]
            got = [_clean_md_cell(x) for x in mdr]
            exp = [
                fmt_id(res["mae_m"], 3),
                fmt_id(res["rmse_m"], 3),
                fmt_id(res["max_err_m"], 3),
                f"{res['clamp_count']}/27",
                f"{fmt_id(res['zone_mae']['inside'], 3)} / {fmt_id(res['zone_mae']['boundary'], 3)} / {fmt_id(res['zone_mae']['outside'], 3)}",
            ]
            if got[1:] != exp:
                mismatches.append(f"{r04.name} Table 1 row {idx} ({mkey} {inf_agg}) mismatch: got {got[1:]} != {exp}")

    if len(t04[1][1:]) != len(ordered_3):
        mismatches.append(f"{r04.name} Table 2 row count {len(t04[1][1:])} != {len(ordered_3)}")
    else:
        for idx, (mdr, (mkey, inf_agg)) in enumerate(zip(t04[1][1:], ordered_3)):
            sw25 = ctx["sw_summary"][(mkey, inf_agg, 2.5)]
            sw30 = ctx["sw_summary"][(mkey, inf_agg, 3.0)]
            got = [_clean_md_cell(x) for x in mdr]
            s25 = "-" if math.isnan(sw25["mean_sxy_m"]) else fmt_id(sw25["mean_sxy_m"], 3)
            m25 = "-" if math.isnan(sw25["win_mae_m"]) else fmt_id(sw25["win_mae_m"], 3)
            s30 = "-" if math.isnan(sw30["mean_sxy_m"]) else f"{fmt_id(sw30['mean_sxy_m'], 3)} m"
            exp = [
                _fmt_pct_id(sw25["terkini_pct"], 2),
                _fmt_pct_id(sw25["insufficient_pct"], 2),
                _fmt_pct_id(sw25["anomalous_pct"], 2),
                _fmt_pct_id(sw25["out_of_bounds_pct"], 2),
                s25,
                m25,
                f"{_fmt_pct_id(sw30['terkini_pct'], 2)} / {s30}",
            ]
            if got[1:] != exp:
                mismatches.append(f"{r04.name} Table 2 row {idx} ({mkey} {inf_agg}) mismatch: got {got[1:]} != {exp}")

    for r_idx, rr in enumerate(ctx["csv03_rows"]):
        got = [_clean_md_cell(x) for x in trd[0][1 + r_idx]]
        exp = [
            fmt_id(float(rr["rssi0_d3d_dbm"]), 2),
            fmt_id(float(rr["n_d3d"]), 3),
            fmt_id(float(rr["r2_smp_d3d"]), 4),
            fmt_id(float(rr["r2_pt_d3d"]), 4),
            fmt_id(float(rr["rmse_smp_d3d_db"]), 2),
        ]
        if got[3:] != exp:
            mismatches.append(f"{readme.name} Table 1.1 row {r_idx} mismatch: got {got[3:]} != {exp}")

    if len(trd[1][1:]) != len(ordered_3):
        mismatches.append(f"{readme.name} Table 1.2 row count {len(trd[1][1:])} != {len(ordered_3)}")
    else:
        for idx, (mdr, (mkey, inf_agg)) in enumerate(zip(trd[1][1:], ordered_3)):
            res = ctx["eval_settled"][(mkey, inf_agg)]
            sw25 = ctx["sw_summary"][(mkey, inf_agg, 2.5)]
            got = [_clean_md_cell(x) for x in mdr]
            s25 = "-" if math.isnan(sw25["mean_sxy_m"]) else fmt_id(sw25["mean_sxy_m"], 3)
            exp = [
                fmt_id(res["mae_m"], 3),
                fmt_id(res["rmse_m"], 3),
                fmt_id(res["max_err_m"], 3),
                f"{res['clamp_count']}/27",
                _fmt_pct_id(sw25["terkini_pct"], 1),
                _fmt_pct_id(sw25["anomalous_pct"], 1),
                _fmt_pct_id(sw25["out_of_bounds_pct"], 1),
                s25,
            ]
            if got[1:] != exp:
                mismatches.append(f"{readme.name} Table 1.2 row {idx} ({mkey} {inf_agg}) mismatch: got {got[1:]} != {exp}")

    eps_tok = fmt_id(EPS_MAX, 2)
    eps_tex = eps_tok.replace(",", "{,}")
    r04_text = r04.read_text(encoding="utf-8")
    if eps_tok not in r04_text and eps_tex not in r04_text:
        mismatches.append(f"{r04.name} missing EPS_MAX: expected `{eps_tok}` or `{eps_tex}`")
    if "0,6872" not in r04_text and "0{,}6872" not in r04_text:
        mismatches.append(f"{r04.name} missing exact sigma_d: expected `0,6872` or `0{{,}}6872`")
    expect_substr(r04, "745", "calibration sub-window count N=745")

    if mismatches:
        raise AssertionError("THESIS REPORT AUDIT FAILED:\n  - " + "\n  - ".join(mismatches))
    print("THESIS REPORT AUDIT PASSED: 0 numeric, cell, or prose-hygiene mismatches across README.md, AGENTS.md, and reports/01..04.")
