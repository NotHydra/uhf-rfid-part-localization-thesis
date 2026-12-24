"""Locked paths, Setup v2 physical constants, measurement windows, and chart palette."""

from __future__ import annotations

from pathlib import Path

# ---------------------------------------------------------------------------
# Workspace & Dataset Paths
# ---------------------------------------------------------------------------
THESIS_FD_ROOT = Path(__file__).resolve().parents[2]
FIELD_ROOT = THESIS_FD_ROOT.parent
V2_DATASETS = FIELD_ROOT / "campaigns" / "02-revised-v2" / "datasets"
RESULTS_DIR = THESIS_FD_ROOT / "results"
CHARTS_DIR = THESIS_FD_ROOT / "charts"
REPORTS_DIR = THESIS_FD_ROOT / "reports"

CSV_DAY1 = V2_DATASETS / "raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv"
CSV_DAY2 = V2_DATASETS / "raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv"
TAG05_EPC = "E280689400004035E34544F1"

# ---------------------------------------------------------------------------
# Locked Physical Setup v2 Geometry & Thresholds
# ---------------------------------------------------------------------------
ANCHORS_2D: dict[int, tuple[float, float]] = {
    1: (0.70, 3.30),
    2: (0.70, 6.30),
    3: (3.70, 6.30),
}
BAY_XMIN, BAY_XMAX = 0.00, 13.00
BAY_YMIN, BAY_YMAX = 0.00, 7.00
OBS_XMIN, OBS_XMAX = 0.70, 3.70
OBS_YMIN, OBS_YMAX = 3.30, 6.30
DH_DAY1 = 1.25  # z_ant = 1.45 m, Day-1 steel part z_tag ~= 0.20 m
DH_DAY2 = 1.20  # z_ant = 1.45 m, Day-2 replacement steel part z_tag ~= 0.25 m
EPS_MAX = 2.26  # sigma_d * sqrt(chi^2_{0.999, df=1}) = 0.6872 * 3.2905 = 2.261 m (zero-leakage 1D)
M_MIN = 5
DPI = 200

# Hardware-grounded Friis two-way backscatter (1/d^4) nominal metal-tag parameters
FRIIS_PT_DBM = 30.0
FRIIS_GR_DBI = 5.0
FRIIS_GT_METAL_DBI = -3.0
FRIIS_FREQ_HZ = 921.25e6
FRIIS_LOSS_FACTOR_METAL = 0.15
FRIIS_POL_LOSS_ONE_WAY_DB = 3.0
FRIIS_CABLE_LOSS_ONE_WAY_DB: dict[int, float] = {1: 1.5, 2: 0.9, 3: 1.5}

# ---------------------------------------------------------------------------
# 1D Calibration Measurement Windows (WITA)
# ---------------------------------------------------------------------------
A1_DAY1_WINDOWS: list[tuple[float, str, str]] = [
    (1.00, "2026-12-04 14:10:45", "2026-12-04 14:12:00"),
    (1.25, "2026-12-04 14:06:30", "2026-12-04 14:08:30"),
    (1.50, "2026-12-04 14:13:30", "2026-12-04 14:15:20"),
    (1.75, "2026-12-04 14:16:45", "2026-12-04 14:18:15"),
    (2.00, "2026-12-04 14:22:00", "2026-12-04 14:23:10"),
    (2.25, "2026-12-04 14:24:15", "2026-12-04 14:25:30"),
    (2.50, "2026-12-04 14:27:45", "2026-12-04 14:28:55"),
    (2.75, "2026-12-04 14:31:00", "2026-12-04 14:33:15"),
    (3.00, "2026-12-04 14:34:30", "2026-12-04 14:37:30"),
    (3.25, "2026-12-04 14:38:15", "2026-12-04 14:39:40"),
    (3.50, "2026-12-04 14:40:45", "2026-12-04 14:43:00"),
]

A2_DAY1_WINDOWS: list[tuple[float, str, str]] = [
    (1.00, "2026-12-04 16:19:45", "2026-12-04 16:21:15"),
    (1.50, "2026-12-04 16:23:15", "2026-12-04 16:24:30"),
    (2.00, "2026-12-04 16:26:30", "2026-12-04 16:27:55"),
    (2.50, "2026-12-04 16:33:15", "2026-12-04 16:34:30"),
    (2.75, "2026-12-04 16:40:00", "2026-12-04 16:41:25"),
    (3.00, "2026-12-04 16:36:15", "2026-12-04 16:37:30"),
]

A3_DAY2_WINDOWS: list[tuple[float, str, str]] = [
    (1.00, "2026-12-07 13:33:30", "2026-12-07 13:34:55"),
    (1.50, "2026-12-07 13:35:30", "2026-12-07 13:36:44"),
    (2.00, "2026-12-07 13:38:00", "2026-12-07 13:39:25"),
    (2.50, "2026-12-07 14:05:15", "2026-12-07 14:06:25"),
    (3.00, "2026-12-07 14:08:50", "2026-12-07 14:10:05"),
    (3.50, "2026-12-07 14:11:15", "2026-12-07 14:12:45"),
]

# ---------------------------------------------------------------------------
# 2D 3x3 Test Grid Windows (U01-U09, Day 2 WITA)
# ---------------------------------------------------------------------------
U_GRID: list[tuple[str, tuple[float, float], str, str, str, int, str]] = [
    ("U01", (1.10, 5.90), "2026-12-07 15:15:30", "2026-12-07 15:18:15", "inside", 7, "Tetap (sama dengan U02)"),
    ("U02", (2.20, 5.90), "2026-12-07 15:10:45", "2026-12-07 15:13:25", "inside", 6, "Antara A2-A3 (condong A3)"),
    ("U03", (3.30, 5.90), "2026-12-07 15:02:45", "2026-12-07 15:06:30", "boundary", 5, "Menghadap A1 (+15-20 deg kiri)"),
    ("U04", (1.10, 4.80), "2026-12-07 15:20:15", "2026-12-07 15:23:15", "inside", 8, "Antara A1-A2 (condong A2)"),
    ("U05", (2.20, 4.80), "2026-12-07 15:26:00", "2026-12-07 15:28:45", "boundary", 9, "Tetap (sama dengan U04)"),
    ("U06", (3.30, 4.80), "2026-12-07 14:56:15", "2026-12-07 14:59:10", "outside", 4, "Antara A2-A3 (condong A2)"),
    ("U07", (1.10, 3.70), "2026-12-07 14:33:15", "2026-12-07 14:34:55", "boundary", 1, "Dibalik 180 deg (condong A1)"),
    ("U08", (2.20, 3.70), "2026-12-07 14:39:15", "2026-12-07 14:41:50", "outside", 2, "Tetap (sama dengan U07)"),
    ("U09", (3.30, 3.70), "2026-12-07 14:49:00", "2026-12-07 14:51:55", "outside", 3, "Tetap (sama dengan U07)"),
]

# ---------------------------------------------------------------------------
# Color Palette & Antenna Labels
# ---------------------------------------------------------------------------
PORT_COLORS: dict[int, str] = {1: "#0284c7", 2: "#dc2626", 3: "#16a34a"}
PORT_NAMES: dict[int, str] = {1: "Antena 1", 2: "Antena 2", 3: "Antena 3"}

C_NAVY = "#0f172a"
C_SLATE = "#475569"
C_BORDER = "#cbd5e1"
C_BEST = "#059669"       # Emerald: Kalibrasi Terbaik (4 Titik)
C_ALL = "#dc2626"        # Crimson: Kalibrasi Penuh (Seluruh Titik)
C_FRIIS = "#7c3aed"      # Purple: Friis Backscatter 2-Arah (Tag Logam, 1/d^4)
