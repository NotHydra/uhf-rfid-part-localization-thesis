"""End-to-end golden regression tests for compute_all, 5 persisted CSVs, report audits, and CLI."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

import generate_thesis_package as gtp

EXPECTED_CSV_FILES = [
    "01_calibration_windows_summary.csv",
    "02_ldpl_combination_search_all.csv",
    "03_ldpl_selected_models_and_dxy_audit.csv",
    "04_grid_u01_u09_2d_lls_settled.csv",
    "05_grid_u01_u09_sliding_window.csv",
]


def test_compute_all_row_counts_and_headline_metrics(computed_ctx: dict) -> None:
    assert len(computed_ctx["csv01_rows"]) == 23
    assert len(computed_ctx["combos_by_ant"]["A1"]) == 1981
    assert len(computed_ctx["combos_by_ant"]["A2"]) == 42
    assert len(computed_ctx["combos_by_ant"]["A3"]) == 42
    assert len(computed_ctx["csv02_rows"]) == 2065
    assert len(computed_ctx["csv03_rows"]) == 12
    assert len(computed_ctx["csv04_rows"]) == 12
    assert len(computed_ctx["csv05_rows"]) == 24
    assert computed_ctx["featured_key"] == "BEST_COMB_K4_DIRECT"

    # Lock verified Bab IV / V headline numbers for BEST_COMB_K4_DIRECT + TM20
    best_settled = computed_ctx["eval_settled"][("BEST_COMB_K4_DIRECT", "TM20")]
    assert best_settled["mae_m"] == pytest.approx(1.397, abs=1e-3)
    assert best_settled["rmse_m"] == pytest.approx(1.455, abs=1e-3)
    assert best_settled["submeter_count"] == 2
    assert best_settled["clamp_count"] == 3

    best_sw25 = computed_ctx["sw_summary"][("BEST_COMB_K4_DIRECT", "TM20", 2.5)]
    assert best_sw25["terkini_pct"] == pytest.approx(60.17, abs=0.02)
    assert best_sw25["mean_sxy_m"] == pytest.approx(0.147, abs=1e-3)


def test_write_all_csvs_matches_committed_files_byte_for_byte(
    computed_ctx: dict,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    committed_results_dir = gtp.RESULTS_DIR
    out_dir = tmp_path / "results"
    monkeypatch.setattr(gtp, "RESULTS_DIR", out_dir)

    gtp.write_all_csvs(computed_ctx)

    for fname in EXPECTED_CSV_FILES:
        generated = out_dir / fname
        committed = committed_results_dir / fname
        assert generated.exists(), f"Missing generated CSV: {fname}"
        assert committed.exists(), f"Missing committed CSV: {fname}"
        assert generated.read_bytes() == committed.read_bytes(), f"CSV byte drift in {fname}"


def test_verify_persisted_csvs_and_audit_markdown_reports_pass(computed_ctx: dict) -> None:
    gtp.verify_persisted_csvs(computed_ctx)
    gtp.audit_markdown_reports(computed_ctx)


def test_markdown_table_parser_and_cell_cleaner(tmp_path: Path) -> None:
    sample_md = tmp_path / "sample.md"
    sample_md.write_text(
        "# Heading\n\n"
        "| Col A | Col B |\n"
        "| :--- | :---: |\n"
        "| **`1,23`** | *italic* |\n",
        encoding="utf-8",
    )
    tables = gtp._parse_md_tables(sample_md)
    assert len(tables) == 1
    assert tables[0] == [["Col A", "Col B"], ["**`1,23`**", "*italic*"]]
    assert gtp._clean_md_cell("**`1,23`**") == "1,23"
    assert gtp._clean_md_cell("*italic*") == "italic"


def test_cli_verify_stats_and_audit_reports_subprocess() -> None:
    script_path = Path(gtp.__file__).resolve()
    proc = subprocess.run(
        [sys.executable, "-B", str(script_path), "--verify-stats", "--audit-reports"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, f"stderr:\n{proc.stderr}\nstdout:\n{proc.stdout}"
    assert "CSV VERIFICATION PASSED" in proc.stdout
    assert "THESIS REPORT AUDIT PASSED" in proc.stdout
