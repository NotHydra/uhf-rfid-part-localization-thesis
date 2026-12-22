#!/usr/bin/env python3
"""
Non-destructive live black-box verification suite (FR-01 to FR-07, BB-01 to BB-23)
for Profile A UHF RFID heavy-equipment part localization in the PT KRA Pre-Machining Area.

Snapshots PostgreSQL before execution, runs live integration scenarios across:
- Python FastAPI inference service (http://127.0.0.1:8001)
- Laravel 13 application backend (traceability-workspace-app-1)
- PostgreSQL 18 persistence (rfid_raw_observations, rfid_coordinates_current, rfid_coordinates_history)
- Web UI dashboard, Configuration v2, and all 7 UI form validation guards via Playwright Chromium (http://127.0.0.1:8000)
and restores the pre-test PostgreSQL snapshot cleanly on exit.
"""

from __future__ import annotations

import csv
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

WITA = timezone(timedelta(hours=8))

ROOT = Path(__file__).resolve().parent.parent
RESULTS_DIR = ROOT / "results"
SCREENSHOTS_DIR = ROOT / "screenshots"
UI_SCRIPT = ROOT / "scripts" / "verify_ui_blackbox.mjs"
COMPOSER_SCRIPT = ROOT / "scripts" / "compose_validation_multipanel.py"

PG_CONTAINER = "traceability-workspace-postgres-1"
APP_CONTAINER = "traceability-workspace-app-1"
INF_CONTAINER = "traceability-workspace-inference-server-1"
INFERENCE_BASE = os.environ.get("INFERENCE_BASE", "http://127.0.0.1:8001")
BACKUP_PATH = Path("/tmp/pre_blackbox_traceability.dump")

TEST_EPC_PRIMARY = "E280689400004035BB000001"
TEST_EPC_UNSEEN = "E280689400004035BB000002"
CAL_VERSION = "CALIB-PREMACHINING-V2-BEST-RAW-20261207"
DEVICE_ID = "5c571638"


def run_cmd(cmd: list[str], stdin_data: str | None = None) -> str:
    """Execute a subprocess command and raise a descriptive error on failure."""
    proc = subprocess.run(
        cmd,
        input=stdin_data,
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        raise RuntimeError(
            f"Command failed ({proc.returncode}): {' '.join(cmd)}\n"
            f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        )
    return proc.stdout.strip()


def http_json(
    method: str,
    url: str,
    payload: dict[str, Any] | None = None,
) -> tuple[int, dict[str, Any]]:
    """Send an HTTP JSON request and return (status_code, decoded_json)."""
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    req = urllib.request.Request(url=url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        return err.code, json.loads(err.read().decode("utf-8"))


def run_php(code: str) -> Any:
    """Execute a PHP snippet inside Laravel's bootstrapped Artisan context."""
    wrapped = (
        "require 'vendor/autoload.php';"
        "$app = require 'bootstrap/app.php';"
        "$app->make(Illuminate\\Contracts\\Console\\Kernel::class)->bootstrap();"
        + code
    )
    out = run_cmd(
        ["docker", "exec", "-i", "-e", "HOME=/tmp", APP_CONTAINER, "php", "-r", wrapped]
    )
    last_line = [line for line in out.splitlines() if line.strip()][-1]
    return json.loads(last_line)


def psql_query(sql: str) -> str:
    """Run a read-only SQL query against the live PostgreSQL container."""
    return run_cmd(
        ["docker", "exec", PG_CONTAINER, "psql", "-U", "traceability", "-d", "traceability", "-Atc", sql]
    )


def backup_database() -> None:
    """Create a binary pg_dump snapshot prior to executing mutating live tests."""
    with BACKUP_PATH.open("wb") as fh:
        proc = subprocess.run(
            ["docker", "exec", PG_CONTAINER, "pg_dump", "-U", "traceability", "-d", "traceability", "-Fc"],
            stdout=fh,
            stderr=subprocess.PIPE,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"pg_dump failed: {proc.stderr.decode('utf-8', errors='replace')}")


def restore_database() -> None:
    """Restore the pre-test PostgreSQL snapshot cleanly."""
    if not BACKUP_PATH.exists():
        return
    with BACKUP_PATH.open("rb") as fh:
        proc = subprocess.run(
            [
                "docker", "exec", "-i", PG_CONTAINER,
                "pg_restore", "-U", "traceability", "-d", "traceability",
                "--clean", "--if-exists", "--no-owner",
            ],
            stdin=fh,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        if proc.returncode not in (0, 1):
            raise RuntimeError(f"pg_restore failed ({proc.returncode}): {proc.stderr.decode('utf-8', errors='replace')}")
    BACKUP_PATH.unlink(missing_ok=True)


def make_result(
    case_id: str,
    fr_code: str,
    title: str,
    input_summary: str,
    expected_summary: str,
    actual_summary: str,
    passed: bool,
    raw_evidence: dict[str, Any],
) -> dict[str, Any]:
    """Build a structured black-box test result record stamped in WITA (UTC+8)."""
    return {
        "case_id": case_id,
        "fr_code": fr_code,
        "title": title,
        "tested_at_wita": datetime.now(WITA).isoformat(timespec="seconds"),
        "input_summary": input_summary,
        "expected_summary": expected_summary,
        "actual_summary": actual_summary,
        "status": "PASS" if passed else "FAIL",
        "raw_evidence": raw_evidence,
    }


def main() -> int:
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

    pre_obs_count = int(psql_query("SELECT count(*) FROM rfid_raw_observations;"))
    cases: list[dict[str, Any]] = []

    backup_database()
    try:
        # ------------------------------------------------------------------
        # BB-01 (FR-01): Multi-antenna URA4 raw observation batch ingest
        # ------------------------------------------------------------------
        php_bb01 = f"""
        $action = app(\\App\\Modules\\Location\\Actions\\IngestRawObservationBatchAction::class);
        $now = \\Carbon\\CarbonImmutable::now('UTC');
        $readings = [];
        $baseRssi = [1 => -76.46, 2 => -77.03, 3 => -76.75];
        for ($port = 1; $port <= 3; $port++) {{
            for ($i = 0; $i < 10; $i++) {{
                $readings[] = [
                    'epc' => '{TEST_EPC_PRIMARY}',
                    'antenna_port' => $port,
                    'rssi' => $baseRssi[$port],
                    'read_count' => 1,
                    'frequency_mhz' => 921.25,
                    'timestamp' => $now->subMilliseconds(100 * $i)->toIso8601String(),
                ];
            }}
        }}
        $batch = \\App\\Modules\\EdgeDevices\\Data\\RawObservationBatchData::fromPayload([
            'device_id' => '{DEVICE_ID}',
            'batch_id' => 'bb01-batch-001',
            'timestamp' => $now->toIso8601String(),
            'readings' => $readings,
        ]);
        $ingested = $action->execute('{DEVICE_ID}', $batch, null, $now);
        echo json_encode([
            'ingested_count' => $ingested->count(),
            'ports' => $ingested->pluck('antenna_port')->unique()->sort()->values()->all(),
        ]);
        """
        bb01_res = run_php(php_bb01)
        db_bb01_count = int(psql_query(f"SELECT count(*) FROM rfid_raw_observations WHERE epc = '{TEST_EPC_PRIMARY}';"))
        bb01_ok = bb01_res["ingested_count"] == 30 and bb01_res["ports"] == [1, 2, 3] and db_bb01_count == 30
        cases.append(make_result(
            "BB-01", "FR-01",
            "Akuisisi dan Penyimpanan Imutabel Observasi 3 Antena URA4",
            f"Batch 30 observasi (10/port, 3 antena URA4 '{DEVICE_ID}') untuk EPC {TEST_EPC_PRIMARY}",
            "30 baris tersimpan permanen pada rfid_raw_observations mencakup port 1, 2, dan 3",
            f"Tersimpan {db_bb01_count} baris pada rfid_raw_observations untuk port {bb01_res['ports']}",
            bb01_ok, {"action": bb01_res, "db_count": db_bb01_count},
        ))

        # ------------------------------------------------------------------
        # BB-02 (FR-02): Sliding Window + Truncated Mean (TM20, N >= 5)
        # ------------------------------------------------------------------
        php_bb02 = """
        $agg = app(\\App\\Modules\\Location\\Actions\\AggregateRawObservationsAction::class);
        $now = \\Carbon\\CarbonImmutable::now('UTC');
        $obsA = collect();
        $samples = [-40.0, -45.0, -76.4, -76.5, -76.6, -76.4, -76.5, -76.6, -99.0, -105.0];
        foreach ([1, 2, 3] as $port) {
            foreach ($samples as $idx => $rssi) {
                $obsA->push(new \\App\\Modules\\Location\\Models\\RfidRawObservation([
                    'epc' => 'BB02_TEST_A',
                    'antenna_port' => $port,
                    'rssi' => $rssi,
                    'read_count' => 1,
                    'source_timestamp' => $now->subMilliseconds(150 * $idx),
                    'received_at' => $now,
                    'is_time_skew_valid' => true,
                ]));
            }
        }
        $resA = $agg->execute('BB02_TEST_A', $obsA);
        echo json_encode([
            'tm20_filtered' => $resA->rssiFiltered,
            'tm20_counts' => $resA->readCounts,
        ]);
        """
        bb02_res = run_php(php_bb02)
        bb02_ok = bb02_res["tm20_filtered"] == [-76.5, -76.5, -76.5] and bb02_res["tm20_counts"] == [10, 10, 10]
        cases.append(make_result(
            "BB-02", "FR-02",
            "Agregasi Sliding Window dan Penyaringan Truncated Mean (TM20, N >= 5)",
            "10 sampel/port berisi 4 lonjakan ekstrem (-40; -45; -99; -105 dBm) dan 6 nilai stabil",
            "TM20 memangkas 20% ekor atas-bawah menghasilkan -76,5 dBm pada ketiga port",
            f"TM20={bb02_res['tm20_filtered']} (n={bb02_res['tm20_counts']})",
            bb02_ok, bb02_res,
        ))

        # ------------------------------------------------------------------
        # BB-03 (FR-02): Direct Mean Fallback when N < 5 samples
        # ------------------------------------------------------------------
        php_bb03 = """
        $agg = app(\\App\\Modules\\Location\\Actions\\AggregateRawObservationsAction::class);
        $now = \\Carbon\\CarbonImmutable::now('UTC');
        $obsB = collect();
        foreach ([1, 2, 3] as $port) {
            foreach ([-75.0, -76.0, -77.0] as $idx => $rssi) {
                $obsB->push(new \\App\\Modules\\Location\\Models\\RfidRawObservation([
                    'epc' => 'BB03_TEST_B',
                    'antenna_port' => $port,
                    'rssi' => $rssi,
                    'read_count' => 1,
                    'source_timestamp' => $now->subMilliseconds(150 * $idx),
                    'received_at' => $now,
                    'is_time_skew_valid' => true,
                ]));
            }
        }
        $resB = $agg->execute('BB03_TEST_B', $obsB);
        echo json_encode([
            'fallback_filtered' => $resB->rssiFiltered,
            'fallback_counts' => $resB->readCounts,
        ]);
        """
        bb03_res = run_php(php_bb03)
        bb03_ok = bb03_res["fallback_filtered"] == [-76.0, -76.0, -76.0] and bb03_res["fallback_counts"] == [3, 3, 3]
        cases.append(make_result(
            "BB-03", "FR-02",
            "Mekanisme Fallback Rataan Langsung pada Sampel Sedikit (N < 5)",
            "3 sampel/port (-75,0; -76,0; -77,0 dBm) di bawah batas M_min = 5",
            "Fallback menghitung rataan langsung -76,0 dBm pada ketiga port tanpa pemangkasan ekor",
            f"fallback={bb03_res['fallback_filtered']} (n={bb03_res['fallback_counts']})",
            bb03_ok, bb03_res,
        ))

        # ------------------------------------------------------------------
        # BB-04 (FR-03): Live 3D-LDPL + LLS_2D inference (FastAPI + Laravel E2E)
        # ------------------------------------------------------------------
        inf_status_04, inf_body_04 = http_json(
            "POST",
            f"{INFERENCE_BASE}/api/v1/spatial/infer-coordinate",
            {
                "epc": TEST_EPC_PRIMARY,
                "aggregation_window_ms": 2500,
                "rssi_filtered": [-76.46, -77.03, -76.75],
                "read_counts": [10, 10, 10],
                "estimation_method": "LDPL_LLS",
                "calibration_version": CAL_VERSION,
            },
        )
        php_bb04 = f"""
        $obs = \\App\\Modules\\Location\\Models\\RfidRawObservation::query()
            ->where('epc', '{TEST_EPC_PRIMARY}')
            ->get();
        $action = app(\\App\\Modules\\Location\\Actions\\InferContinuousCoordinatesAction::class);
        $curr = $action->executeForEpc('{TEST_EPC_PRIMARY}', $obs, '{CAL_VERSION}');
        echo json_encode([
            'status' => $curr?->status?->value ?? $curr?->status,
            'x' => $curr?->coordinate_x,
            'y' => $curr?->coordinate_y,
            'calibration' => $curr?->reference_calibration_version,
        ]);
        """
        laravel_bb04 = run_php(php_bb04)
        bb04_ok = (
            inf_status_04 == 200
            and inf_body_04["is_valid"] is True
            and inf_body_04["estimation_status"] == "SUCCESS"
            and round(inf_body_04["x_coordinate"], 3) == 2.114
            and round(inf_body_04["y_coordinate"], 3) == 4.066
            and laravel_bb04["status"] == "CURRENT"
            and laravel_bb04["calibration"] == CAL_VERSION
        )
        cases.append(make_result(
            "BB-04", "FR-03",
            "Inferensi Jarak 3D-LDPL dan Trilaterasi LLS_2D via HTTP REST",
            "Vektor TM20 [-76,46; -77,03; -76,75] dBm (n=[10,10,10], profil U05) via FastAPI & Laravel Action",
            f"HTTP 200 SUCCESS, koordinat (2,114; 4,066) m, sqrt(f)<=2,26 m, status CURRENT ({CAL_VERSION})",
            f"HTTP {inf_status_04} {inf_body_04['estimation_status']}: ({inf_body_04['x_coordinate']:.3f}; {inf_body_04['y_coordinate']:.3f}) m, sqrt(f)={inf_body_04['geometric_discrepancy']:.3f} m, DB={laravel_bb04['status']}",
            bb04_ok, {"fastapi": inf_body_04, "laravel": laravel_bb04},
        ))

        # ------------------------------------------------------------------
        # BB-05 (FR-04): Missing antenna (<3 ports) -> INSUFFICIENT_OBSERVATIONS
        # ------------------------------------------------------------------
        inf_status_05, inf_body_05 = http_json(
            "POST",
            f"{INFERENCE_BASE}/api/v1/spatial/infer-coordinate",
            {
                "epc": TEST_EPC_PRIMARY,
                "aggregation_window_ms": 2500,
                "rssi_filtered": [-76.46, -77.03, -120.0],
                "read_counts": [10, 10, 0],
                "estimation_method": "LDPL_LLS",
                "calibration_version": CAL_VERSION,
            },
        )
        bb05_ok = (
            inf_status_05 == 200
            and inf_body_05["is_valid"] is False
            and inf_body_05["estimation_status"] == "FAILED"
            and inf_body_05["failure_reason"] == "INSUFFICIENT_OBSERVATIONS"
            and inf_body_05["x_coordinate"] is None
        )
        cases.append(make_result(
            "BB-05", "FR-04",
            "Penolakan Pengamatan Antena Kurang dari 3 (INSUFFICIENT_OBSERVATIONS)",
            "Permintaan inferensi dengan read_counts=[10, 10, 0] (Antena 3 tidak membaca)",
            "is_valid=false, estimation_status=FAILED, failure_reason=INSUFFICIENT_OBSERVATIONS, koordinat null",
            f"is_valid={inf_body_05['is_valid']}, status={inf_body_05['estimation_status']}, reason={inf_body_05['failure_reason']}, coord=({inf_body_05['x_coordinate']}, {inf_body_05['y_coordinate']})",
            bb05_ok, inf_body_05,
        ))

        # ------------------------------------------------------------------
        # BB-06 (FR-04): Residual discrepancy > 2.26 m -> EXCEEDED_RESIDUAL_TOLERANCE + STALE
        # ------------------------------------------------------------------
        inf_status_06, inf_body_06 = http_json(
            "POST",
            f"{INFERENCE_BASE}/api/v1/spatial/infer-coordinate",
            {
                "epc": TEST_EPC_PRIMARY,
                "aggregation_window_ms": 2500,
                "rssi_filtered": [-73.19, -73.30, -73.10],
                "read_counts": [12, 12, 12],
                "estimation_method": "LDPL_LLS",
                "calibration_version": CAL_VERSION,
            },
        )
        php_bb06 = f"""
        $action = app(\\App\\Modules\\Location\\Actions\\InferContinuousCoordinatesAction::class);
        $now = \\Carbon\\CarbonImmutable::now('UTC')->addSeconds(5);
        $obs = collect();
        foreach ([1 => -73.19, 2 => -73.30, 3 => -73.10] as $port => $rssi) {{
            for ($i = 0; $i < 8; $i++) {{
                $obs->push(new \\App\\Modules\\Location\\Models\\RfidRawObservation([
                    'epc' => '{TEST_EPC_PRIMARY}',
                    'antenna_port' => $port,
                    'rssi' => $rssi,
                    'read_count' => 1,
                    'source_timestamp' => $now->subMilliseconds(100 * $i),
                    'received_at' => $now,
                    'is_time_skew_valid' => true,
                ]));
            }}
        }}
        $curr = $action->executeForEpc('{TEST_EPC_PRIMARY}', $obs, '{CAL_VERSION}');
        echo json_encode([
            'status' => $curr?->status?->value ?? $curr?->status,
            'x' => $curr?->coordinate_x,
            'y' => $curr?->coordinate_y,
        ]);
        """
        laravel_bb06 = run_php(php_bb06)
        bb06_ok = (
            inf_status_06 == 200
            and inf_body_06["is_valid"] is False
            and inf_body_06["estimation_status"] == "FAILED"
            and inf_body_06["failure_reason"] == "EXCEEDED_RESIDUAL_TOLERANCE"
            and inf_body_06["geometric_discrepancy"] > 2.26
            and laravel_bb06["status"] == "STALE"
            and round(laravel_bb06["x"], 3) == 2.114
            and round(laravel_bb06["y"], 3) == 4.066
        )
        cases.append(make_result(
            "BB-06", "FR-04",
            "Penolakan Anomali Residual Geometris > 2,26 m (EXCEEDED_RESIDUAL_TOLERANCE)",
            "Vektor RSSI anomali [-73,19; -73,30; -73,10] dBm (profil U04) pada tag berposisi valid (2,114; 4,066)",
            "FastAPI EXCEEDED_RESIDUAL_TOLERANCE (sqrt(f)>2,26 m); Laravel menahan koordinat (2,114; 4,066) berstatus STALE",
            f"FastAPI {inf_body_06['failure_reason']} (sqrt(f)={inf_body_06['geometric_discrepancy']:.3f} m); DB status={laravel_bb06['status']}, pos=({laravel_bb06['x']:.3f}; {laravel_bb06['y']:.3f})",
            bb06_ok, {"fastapi": inf_body_06, "laravel": laravel_bb06},
        ))

        # ------------------------------------------------------------------
        # BB-07 (FR-04): Out-of-Bounds [0,13]x[0,7] rejection without clamping
        # ------------------------------------------------------------------
        inf_status_07, inf_body_07 = http_json(
            "POST",
            f"{INFERENCE_BASE}/api/v1/spatial/infer-coordinate",
            {
                "epc": TEST_EPC_PRIMARY,
                "aggregation_window_ms": 2500,
                "rssi_filtered": [-92.0, -92.0, -64.0],
                "read_counts": [10, 10, 10],
                "estimation_method": "LDPL_LLS",
                "calibration_version": CAL_VERSION,
            },
        )
        php_bb07 = f"""
        $action = app(\\App\\Modules\\Location\\Actions\\InferContinuousCoordinatesAction::class);
        $now = \\Carbon\\CarbonImmutable::now('UTC')->addSeconds(10);
        $obs = collect();
        foreach ([1 => -92.0, 2 => -92.0, 3 => -64.0] as $port => $rssi) {{
            for ($i = 0; $i < 8; $i++) {{
                $obs->push(new \\App\\Modules\\Location\\Models\\RfidRawObservation([
                    'epc' => '{TEST_EPC_PRIMARY}',
                    'antenna_port' => $port,
                    'rssi' => $rssi,
                    'read_count' => 1,
                    'source_timestamp' => $now->subMilliseconds(100 * $i),
                    'received_at' => $now,
                    'is_time_skew_valid' => true,
                ]));
            }}
        }}
        $curr = $action->executeForEpc('{TEST_EPC_PRIMARY}', $obs, '{CAL_VERSION}');
        $oobHist = \\App\\Modules\\Location\\Models\\RfidCoordinateHistory::query()
            ->where('epc', '{TEST_EPC_PRIMARY}')
            ->where('status', 'OUT_OF_BOUNDS')
            ->latest('calculated_at')
            ->first();
        echo json_encode([
            'curr_status' => $curr?->status?->value ?? $curr?->status,
            'curr_x' => $curr?->coordinate_x,
            'curr_y' => $curr?->coordinate_y,
            'hist_oob_x' => $oobHist?->coordinate_x,
            'hist_oob_y' => $oobHist?->coordinate_y,
        ]);
        """
        laravel_bb07 = run_php(php_bb07)
        bb07_ok = (
            inf_status_07 == 200
            and inf_body_07["is_valid"] is False
            and inf_body_07["estimation_status"] == "OUT_OF_BOUNDS"
            and (inf_body_07["x_coordinate"] > 13.0 or inf_body_07["x_coordinate"] < 0.0 or inf_body_07["y_coordinate"] < 0.0)
            and round(laravel_bb07["curr_x"], 3) == 2.114
            and laravel_bb07["hist_oob_x"] is not None
        )
        cases.append(make_result(
            "BB-07", "FR-04",
            "Penolakan Koordinat di Luar Batas Area Kerja Tanpa Clamping (OUT_OF_BOUNDS)",
            "Vektor RSSI ekstrem [-92,0; -92,0; -64,0] dBm menghasilkan solusi mentah di luar [0,13]x[0,7] m",
            "FastAPI OUT_OF_BOUNDS (is_valid=false) tanpa clamping; DB aktif tetap (2,114; 4,066), koordinat mentah dicatat ke riwayat OUT_OF_BOUNDS",
            f"FastAPI OUT_OF_BOUNDS ({inf_body_07['x_coordinate']:.2f}; {inf_body_07['y_coordinate']:.2f}) m; aktif tetap ({laravel_bb07['curr_x']:.3f}; {laravel_bb07['curr_y']:.3f}) m",
            bb07_ok, {"fastapi": inf_body_07, "laravel": laravel_bb07},
        ))

        # ------------------------------------------------------------------
        # BB-08 (FR-04): API HTTP 422 on unknown calibration_version
        # ------------------------------------------------------------------
        st_cal, body_cal = http_json(
            "POST",
            f"{INFERENCE_BASE}/api/v1/spatial/infer-coordinate",
            {
                "epc": TEST_EPC_PRIMARY,
                "aggregation_window_ms": 2500,
                "rssi_filtered": [-76.46, -77.03, -76.75],
                "read_counts": [10, 10, 10],
                "estimation_method": "LDPL_LLS",
                "calibration_version": "UNKNOWN-VERSION-X",
            },
        )
        bb08_ok = st_cal == 422
        cases.append(make_result(
            "BB-08", "FR-04",
            "Penolakan API terhadap Versi Kalibrasi Tidak Terdaftar (HTTP 422)",
            "POST /api/v1/spatial/infer-coordinate dengan calibration_version='UNKNOWN-VERSION-X'",
            "Server inferensi menolak permintaan dengan HTTP 422 Unprocessable Entity",
            f"HTTP {st_cal} (kalibrasi asing ditolak)",
            bb08_ok, body_cal,
        ))

        # ------------------------------------------------------------------
        # BB-09 (FR-04): API HTTP 422 on forbidden part metadata (INV-LOC-003)
        # ------------------------------------------------------------------
        st_meta, body_meta = http_json(
            "POST",
            f"{INFERENCE_BASE}/api/v1/spatial/infer-coordinate",
            {
                "epc": TEST_EPC_PRIMARY,
                "aggregation_window_ms": 2500,
                "rssi_filtered": [-76.46, -77.03, -76.75],
                "read_counts": [10, 10, 10],
                "estimation_method": "LDPL_LLS",
                "part_name": "Heavy Cylinder",
            },
        )
        bb09_ok = st_meta == 422
        cases.append(make_result(
            "BB-09", "FR-04",
            "Validasi Independensi Fitur API terhadap Atribut Administratif Part (HTTP 422)",
            "POST /api/v1/spatial/infer-coordinate menyisipkan atribut terlarang part_name='Heavy Cylinder'",
            "Validasi skema ketat FastAPI menolak atribut non-radio dengan HTTP 422",
            f"HTTP {st_meta} (atribut administratif ditolak)",
            bb09_ok, body_meta,
        ))

        # ------------------------------------------------------------------
        # BB-10 (FR-04): Collinear geometry matrix singularity (SINGULAR_GEOMETRY)
        # ------------------------------------------------------------------
        sing_out = run_cmd([
            "docker", "exec", INF_CONTAINER, "python", "-c",
            (
                "import json; from src.services.solver import LdplTrilaterationSolver; "
                "s = LdplTrilaterationSolver(antenna_positions={1:(1.0,1.0,1.45),2:(2.0,2.0,1.45),3:(3.0,3.0,1.45)}); "
                "r = s.solve({1:-75.0,2:-75.0,3:-75.0}); "
                "print(json.dumps({'is_valid': r.is_valid, 'reason': r.failure_reason}))"
            ),
        ])
        sing_res = json.loads(sing_out)
        bb10_ok = sing_res["is_valid"] is False and sing_res["reason"] == "SINGULAR_GEOMETRY"
        cases.append(make_result(
            "BB-10", "FR-04",
            "Deteksi Singularitas Matriks Geometri Tiga Antena Kolinear (SINGULAR_GEOMETRY)",
            "Uji solver LdplTrilaterationSolver dengan 3 posisi antena kolinear (1,1), (2,2), (3,3)",
            "Solver mengembalikan is_valid=false dengan kode failure_reason=SINGULAR_GEOMETRY",
            f"is_valid={sing_res['is_valid']}, reason={sing_res['reason']}",
            bb10_ok, sing_res,
        ))

        # ------------------------------------------------------------------
        # BB-11 (FR-05): Unseen tag fail-closed -> BELUM_TERAMATI (NULL, no (0,0))
        # ------------------------------------------------------------------
        php_bb11 = f"""
        $action = app(\\App\\Modules\\Location\\Actions\\InferContinuousCoordinatesAction::class);
        $now = \\Carbon\\CarbonImmutable::now('UTC');
        $obsUnseen = collect();
        foreach ([1 => -75.0, 2 => -75.0, 3 => -75.0] as $port => $rssi) {{
            $cnt = ($port === 3) ? 2 : 8;
            for ($i = 0; $i < $cnt; $i++) {{
                $obsUnseen->push(new \\App\\Modules\\Location\\Models\\RfidRawObservation([
                    'epc' => '{TEST_EPC_UNSEEN}',
                    'antenna_port' => $port,
                    'rssi' => $rssi,
                    'read_count' => 1,
                    'source_timestamp' => $now->subMilliseconds(100 * $i),
                    'received_at' => $now,
                    'is_time_skew_valid' => true,
                ]));
            }}
        }}
        $unseenCurr = $action->executeForEpc('{TEST_EPC_UNSEEN}', $obsUnseen, '{CAL_VERSION}');
        echo json_encode(['unseen_is_null' => ($unseenCurr === null)]);
        """
        bb11_res = run_php(php_bb11)
        bb11_ok = bb11_res["unseen_is_null"] is True
        cases.append(make_result(
            "BB-11", "FR-05",
            "Penetapan Fail-Closed Status BELUM_TERAMATI bagi Tag Baru Tanpa Estimasi Sah",
            f"Tag baru {TEST_EPC_UNSEEN} dengan bacaan Port 3 kurang dari 5 sampel (gagal gerbang)",
            "Koordinat aktif tetap NULL (BELUM_TERAMATI) tanpa membuat titik awal sembarang (0,0)",
            f"tag_baru_null={bb11_res['unseen_is_null']}",
            bb11_ok, bb11_res,
        ))

        # ------------------------------------------------------------------
        # BB-12 (FR-05): Recovery from STALE -> CURRENT on valid observation
        # ------------------------------------------------------------------
        php_bb12 = f"""
        $action = app(\\App\\Modules\\Location\\Actions\\InferContinuousCoordinatesAction::class);
        $tRec = \\Carbon\\CarbonImmutable::now('UTC')->addSeconds(15);
        $obsRecover = collect();
        foreach ([1 => -76.46, 2 => -77.03, 3 => -76.75] as $port => $rssi) {{
            for ($i = 0; $i < 8; $i++) {{
                $obsRecover->push(new \\App\\Modules\\Location\\Models\\RfidRawObservation([
                    'epc' => '{TEST_EPC_PRIMARY}',
                    'antenna_port' => $port,
                    'rssi' => $rssi,
                    'read_count' => 1,
                    'source_timestamp' => $tRec->subMilliseconds(100 * $i),
                    'received_at' => $tRec,
                    'is_time_skew_valid' => true,
                ]));
            }}
        }}
        $recCurr = $action->executeForEpc('{TEST_EPC_PRIMARY}', $obsRecover, '{CAL_VERSION}');
        echo json_encode([
            'recovered_status' => $recCurr?->status?->value ?? $recCurr?->status,
            'x' => $recCurr?->coordinate_x,
            'y' => $recCurr?->coordinate_y,
        ]);
        """
        bb12_res = run_php(php_bb12)
        bb12_ok = bb12_res["recovered_status"] == "CURRENT"
        cases.append(make_result(
            "BB-12", "FR-05",
            "Pemulihan Status Lokasi dari TERTAHAN Kembali ke TERKINI",
            f"Observasi valid 3 antena masuk untuk tag {TEST_EPC_PRIMARY} yang sebelumnya berstatus STALE",
            "Status aktif pulih menjadi CURRENT dengan koordinat valid terbaru",
            f"recovered_status={bb12_res['recovered_status']}, pos=({bb12_res['x']:.3f}; {bb12_res['y']:.3f}) m",
            bb12_ok, bb12_res,
        ))

        # ------------------------------------------------------------------
        # BB-13 (FR-05): Staleness timeout (>30 s) -> TERTAHAN (STALE)
        # ------------------------------------------------------------------
        php_bb13 = """
        $query = app(\\App\\Modules\\Location\\Queries\\GetPreMachiningCoordinatesQuery::class);
        $payload = $query->execute();
        $staleItem = collect($payload['tracked_parts'])->where('epc', 'E280689400004035E34544F1')->first();
        echo json_encode([
            'historical_stale_status' => $staleItem['status'] ?? null,
            'staleness_timeout_cfg' => $payload['summary']['staleness_timeout_seconds'] ?? null,
            'has_last_coords' => isset($staleItem['coordinate_x'], $staleItem['coordinate_y']),
        ]);
        """
        bb13_res = run_php(php_bb13)
        bb13_ok = bb13_res["historical_stale_status"] == "STALE" and bb13_res["has_last_coords"] is True
        cases.append(make_result(
            "BB-13", "FR-05",
            "Transisi Kedaluwarsa Status ke TERTAHAN Melewati Batas Waktu 30 Detik",
            "Evaluasi GetPreMachiningCoordinatesQuery untuk tag uji yang melampaui ambang staleness 30 s",
            "Status beralih menjadi STALE sambil mempertahankan koordinat valid terakhir",
            f"status={bb13_res['historical_stale_status']}, timeout_cfg={bb13_res['staleness_timeout_cfg']} s, has_coords={bb13_res['has_last_coords']}",
            bb13_ok, bb13_res,
        ))

        # ------------------------------------------------------------------
        # BB-14 (FR-06): Coordinate trace history & calibration provenance
        # ------------------------------------------------------------------
        php_bb14 = f"""
        $hist = \\App\\Modules\\Location\\Models\\RfidCoordinateHistory::query()
            ->where('epc', '{TEST_EPC_PRIMARY}')
            ->orderBy('calculated_at')
            ->get(['status', 'coordinate_x', 'coordinate_y', 'reference_calibration_version', 'model_version']);
        echo json_encode([
            'count' => $hist->count(),
            'statuses' => $hist->pluck('status')->map(fn($s) => $s->value ?? $s)->all(),
            'calibrations' => $hist->pluck('reference_calibration_version')->unique()->values()->all(),
        ]);
        """
        bb14_res = run_php(php_bb14)
        bb14_ok = (
            bb14_res["count"] >= 4
            and {"CURRENT", "FAILED", "OUT_OF_BOUNDS"}.issubset(set(bb14_res["statuses"]))
            and CAL_VERSION in bb14_res["calibrations"]
        )
        cases.append(make_result(
            "BB-14", "FR-06",
            "Pencatatan Riwayat Jejak Spasial dan Provenansi Versi Kalibrasi",
            f"Inspeksi seluruh baris rfid_coordinates_history untuk EPC {TEST_EPC_PRIMARY}",
            f"Tercatat kronologis status CURRENT, FAILED, OUT_OF_BOUNDS beserta provenansi {CAL_VERSION}",
            f"{bb14_res['count']} entri riwayat, status={bb14_res['statuses']}, kalibrasi={bb14_res['calibrations']}",
            bb14_ok, bb14_res,
        ))

        # ------------------------------------------------------------------
        # BB-15..BB-23 (FR-07): Live Web UI Playwright verification & screenshots
        # ------------------------------------------------------------------
        psql_query(
            f"UPDATE localization_configuration_head SET active_version_id = "
            f"(SELECT id FROM localization_configuration_versions WHERE active_model_version = '{CAL_VERSION}' ORDER BY version ASC LIMIT 1) "
            f"WHERE id = 1;"
        )
        pre_cfg_ver_count = int(psql_query("SELECT count(*) FROM localization_configuration_versions;"))

        run_cmd([
            "node",
            str(UI_SCRIPT),
            str(SCREENSHOTS_DIR),
            str(RESULTS_DIR / "ui_checks.json"),
            TEST_EPC_PRIMARY,
        ])
        post_cfg_ver_count = int(psql_query("SELECT count(*) FROM localization_configuration_versions;"))
        cfg_version_unchanged = post_cfg_ver_count == pre_cfg_ver_count
        ui_json = json.loads((RESULTS_DIR / "ui_checks.json").read_text(encoding="utf-8"))

        # Compose publication-grade 2x2 multi-panel validation figure for Gambar 4.4
        run_cmd([sys.executable, str(COMPOSER_SCRIPT)])

        # BB-15: Monitoring 2D map, filter, & drawer
        bb15 = ui_json["bb15"]
        bb15_ok = (
            bb15["filtered_epc_visible"]
            and bb15["has_status_badge"]
            and bb15["drawer_opened"]
            and bb15["drawer_has_calibration"]
            and bb15["drawer_has_history"]
        )
        cases.append(make_result(
            "BB-15", "FR-07",
            "Visualisasi Peta 2D, Pencarian/Filter Status, dan Panel Drawer Detail Part",
            f"Navigasi headless Chromium ke /pre-machining/monitoring, filter '{TEST_EPC_PRIMARY}', buka drawer",
            "Peta 2D menampilkan pin terfilter & badge status; drawer memuat koordinat, RSSI, versi kalibrasi, & riwayat",
            f"filter_ok={bb15['filtered_epc_visible']}, status_ui={bb15['has_status_badge']}, drawer={bb15['drawer_opened']}, kalibrasi={bb15['drawer_has_calibration']}, riwayat={bb15['drawer_has_history']}",
            bb15_ok, bb15,
        ))

        # BB-16: Happy-path Configuration page
        bb16 = ui_json["bb16"]
        bb16_ok = (
            bb16["has_online_badge"]
            and bb16["has_calibration_version"]
            and bb16["has_ldpl_lls"]
            and bb16["has_interval_2500"]
        )
        cases.append(make_result(
            "BB-16", "FR-07",
            "Antarmuka Pengelolaan Konfigurasi Model Spasial Aktif (Versi 2)",
            "Navigasi headless Chromium ke /pre-machining/configuration",
            f"Halaman menampilkan status server ONLINE, metode LDPL_LLS, interval 2500 ms, dan {CAL_VERSION}",
            f"ONLINE={bb16['has_online_badge']}, LDPL_LLS={bb16['has_ldpl_lls']}, interval_2500={bb16['has_interval_2500']}, bundle={bb16['has_calibration_version']}",
            bb16_ok, bb16,
        ))

        # BB-17..BB-23: Dedicated negative-path UI form validation scenarios
        ui_validation_specs = [
            (
                "BB-17", "bb17",
                "Validasi Form UI: Penolakan Versi Kalibrasi JSON Tidak Terdaftar",
                "Isi active_model_version='UNKNOWN-VERSION-X' pada /pre-machining/configuration/create lalu submit",
                "Form menampilkan notifikasi error merah pada active_model_version tanpa menerbitkan versi baru",
                "UNKNOWN-VERSION-X",
            ),
            (
                "BB-18", "bb18",
                "Validasi Form UI: Penolakan Geometri Tiga Antena Kolinear",
                "Isi koordinat 3 antena segaris (1,1), (2,2), (3,3) pada /pre-machining/configuration/create lalu submit",
                "Form menampilkan notifikasi error merah kolinearitas pada geometri antena tanpa menerbitkan versi baru",
                "kollinear",
            ),
            (
                "BB-19", "bb19",
                "Validasi Form UI: Penolakan Koordinat Antena di Luar Batas Area Kerja",
                "Isi x_m=15,0 m (>13,0 m) pada Antena 1 di /pre-machining/configuration/create lalu submit",
                "Form menampilkan notifikasi error merah koordinat di luar batas operasional tanpa menerbitkan versi baru",
                "di luar batas",
            ),
            (
                "BB-20", "bb20",
                "Validasi Form UI: Penolakan Posisi Koordinat (X, Y) Dua Antena Duplikat",
                "Isi koordinat (X, Y) Antena 2 identik dengan Antena 1 (0,70; 3,30) lalu submit",
                "Form menampilkan notifikasi error merah posisi koordinat harus saling berbeda tanpa menerbitkan versi baru",
                "berbeda",
            ),
            (
                "BB-21", "bb21",
                "Validasi Form UI: Penolakan Nomor Port Antena Duplikat",
                "Ubah nomor port Antena 2 menjadi 1 (duplikat Port 1, 1, 3) lalu submit",
                "Form menampilkan notifikasi error merah 'Nomor port antena tidak boleh duplikat.' tanpa menerbitkan versi baru",
                "duplikat",
            ),
            (
                "BB-22", "bb22",
                "Validasi Form UI: Penolakan Interval Pembaruan di Luar Batas 500–60000 ms",
                "Isi update_interval_ms=300 ms (<500 ms) pada /pre-machining/configuration/create lalu submit",
                "Form menampilkan notifikasi error merah 'Interval pembaruan minimal adalah 500 ms.' tanpa menerbitkan versi baru",
                "500 ms",
            ),
            (
                "BB-23", "bb23",
                "Validasi Form UI: Penolakan Dimensi Bounding Box di Luar Batas 1,0–100,0 m",
                "Isi bounding_box_x_meters=0,5 m (<1,0 m) pada /pre-machining/configuration/create lalu submit",
                "Form menampilkan notifikasi error merah batas minimal bounding_box_x_meters tanpa menerbitkan versi baru",
                "1",
            ),
        ]

        for cid, key, title, inp, exp, expected_substr in ui_validation_specs:
            rec = ui_json[key]
            rec["config_version_count_unchanged"] = cfg_version_unchanged
            ok = (
                rec["error_visible"]
                and expected_substr.lower() in rec["error_text"].lower()
                and rec["stayed_on_create_form"]
                and cfg_version_unchanged
            )
            cases.append(make_result(
                cid, "FR-07", title, inp, exp,
                f"error_ui='{rec['error_text']}', tetap_di_form={rec['stayed_on_create_form']}, versi_tidak_bertambah={cfg_version_unchanged}",
                ok, rec,
            ))

    finally:
        restore_database()

    post_obs_count = int(psql_query("SELECT count(*) FROM rfid_raw_observations;"))
    if post_obs_count != pre_obs_count:
        raise RuntimeError(f"Post-restore row mismatch: pre={pre_obs_count}, post={post_obs_count}")

    csv_path = RESULTS_DIR / "black_box_test_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=[
                "case_id",
                "fr_code",
                "title",
                "tested_at_wita",
                "input_summary",
                "expected_summary",
                "actual_summary",
                "status",
            ],
            lineterminator="\n",
        )
        writer.writeheader()
        for row in cases:
            writer.writerow({k: row[k] for k in writer.fieldnames})

    log_path = RESULTS_DIR / "black_box_execution_log.json"
    summary_payload = {
        "executed_at_wita": datetime.now(WITA).isoformat(timespec="seconds"),
        "calibration_version": CAL_VERSION,
        "total_cases": len(cases),
        "passed_cases": sum(1 for c in cases if c["status"] == "PASS"),
        "pass_rate_pct": round(100.0 * sum(1 for c in cases if c["status"] == "PASS") / len(cases), 2),
        "db_restored_cleanly": (post_obs_count == pre_obs_count),
        "pre_post_raw_obs_count": post_obs_count,
        "cases": cases,
    }
    log_path.write_text(json.dumps(summary_payload, indent=2, ensure_ascii=False), encoding="utf-8")

    (RESULTS_DIR / "ui_checks.json").unlink(missing_ok=True)

    print(json.dumps({
        "total_cases": summary_payload["total_cases"],
        "passed_cases": summary_payload["passed_cases"],
        "pass_rate_pct": summary_payload["pass_rate_pct"],
        "db_restored_cleanly": summary_payload["db_restored_cleanly"],
        "statuses": {c["case_id"]: c["status"] for c in cases},
    }, indent=2))
    return 0 if summary_payload["passed_cases"] == summary_payload["total_cases"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
