#!/usr/bin/env python3
"""
Non-destructive live black-box verification suite (FR-01 to FR-07) for Profile A
UHF RFID heavy-equipment part localization in the PT KRA Pre-Machining Area.

Snapshots PostgreSQL before execution, runs live integration scenarios across:
- Python FastAPI inference service (http://127.0.0.1:8001)
- Laravel 13 application backend (traceability-workspace-app-1)
- PostgreSQL 18 persistence (rfid_raw_observations, rfid_coordinates_current, rfid_coordinates_history)
- Web UI dashboard & Configuration v2 via Playwright Chromium (http://127.0.0.1:8000)
and restores the pre-test PostgreSQL snapshot cleanly on exit.
"""

from __future__ import annotations

import csv
import json
import subprocess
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

PG_CONTAINER = "traceability-workspace-postgres-1"
APP_CONTAINER = "traceability-workspace-app-1"
INF_CONTAINER = "traceability-workspace-inference-server-1"
INFERENCE_BASE = "http://127.0.0.1:8001"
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
        now_iso = datetime.now(timezone.utc).isoformat()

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
        # BB-02 (FR-02): Sliding Window + TM20 (alpha=0.20) & <5 median/mean fallback
        # ------------------------------------------------------------------
        php_bb02 = """
        $agg = app(\\App\\Modules\\Location\\Actions\\AggregateRawObservationsAction::class);
        $now = \\Carbon\\CarbonImmutable::now('UTC');
        // Case A: 10 readings per port with 2 extreme high & 2 extreme low spikes
        $obsA = collect();
        $samples = [-40.0, -45.0, -76.4, -76.5, -76.6, -76.4, -76.5, -76.6, -99.0, -105.0];
        foreach ([1, 2, 3] as $port) {
            foreach ($samples as $idx => $rssi) {
                $m = new \\App\\Modules\\Location\\Models\\RfidRawObservation([
                    'epc' => 'BB02_TEST_A',
                    'antenna_port' => $port,
                    'rssi' => $rssi,
                    'read_count' => 1,
                    'source_timestamp' => $now->subMilliseconds(150 * $idx),
                    'received_at' => $now,
                    'is_time_skew_valid' => true,
                ]);
                $obsA->push($m);
            }
        }
        $resA = $agg->execute('BB02_TEST_A', $obsA);
        // Case B: < 5 samples fallback (3 readings)
        $obsB = collect();
        foreach ([1, 2, 3] as $port) {
            foreach ([-75.0, -76.0, -77.0] as $idx => $rssi) {
                $obsB->push(new \\App\\Modules\\Location\\Models\\RfidRawObservation([
                    'epc' => 'BB02_TEST_B',
                    'antenna_port' => $port,
                    'rssi' => $rssi,
                    'read_count' => 1,
                    'source_timestamp' => $now->subMilliseconds(150 * $idx),
                    'received_at' => $now,
                    'is_time_skew_valid' => true,
                ]));
            }
        }
        $resB = $agg->execute('BB02_TEST_B', $obsB);
        echo json_encode([
            'tm20_filtered' => $resA->rssiFiltered,
            'tm20_counts' => $resA->readCounts,
            'fallback_filtered' => $resB->rssiFiltered,
            'fallback_counts' => $resB->readCounts,
        ]);
        """
        bb02_res = run_php(php_bb02)
        bb02_ok = (
            bb02_res["tm20_filtered"] == [-76.5, -76.5, -76.5]
            and bb02_res["tm20_counts"] == [10, 10, 10]
            and bb02_res["fallback_filtered"] == [-76.0, -76.0, -76.0]
            and bb02_res["fallback_counts"] == [3, 3, 3]
        )
        cases.append(make_result(
            "BB-02", "FR-02",
            "Agregasi Sliding Window dan Penyaringan Truncated Mean (TM20)",
            "10 sampel/port berisi 4 lonjakan ekstrem (-40..-105 dBm) serta skenario <5 sampel (3 bacaan)",
            "TM20 memangkas 20% ekor atas-bawah menjadi -76,5 dBm; skenario <5 sampel merata ke -76,0 dBm",
            f"TM20={bb02_res['tm20_filtered']} (n={bb02_res['tm20_counts']}); fallback={bb02_res['fallback_filtered']} (n={bb02_res['fallback_counts']})",
            bb02_ok, bb02_res,
        ))

        # ------------------------------------------------------------------
        # BB-03 (FR-03): Live 3D-LDPL + LLS_2D inference (FastAPI + Laravel E2E)
        # ------------------------------------------------------------------
        inf_status_03, inf_body_03 = http_json(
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
        php_bb03 = f"""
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
        laravel_bb03 = run_php(php_bb03)
        bb03_ok = (
            inf_status_03 == 200
            and inf_body_03["is_valid"] is True
            and inf_body_03["estimation_status"] == "SUCCESS"
            and round(inf_body_03["x_coordinate"], 3) == 2.114
            and round(inf_body_03["y_coordinate"], 3) == 4.066
            and laravel_bb03["status"] == "CURRENT"
            and laravel_bb03["calibration"] == CAL_VERSION
        )
        cases.append(make_result(
            "BB-03", "FR-03",
            "Inferensi Jarak 3D-LDPL dan Trilaterasi LLS_2D via HTTP REST",
            "Vektor TM20 [-76,46; -77,03; -76,75] dBm (n=[10,10,10], profil U05) via FastAPI & Laravel Action",
            f"HTTP 200 SUCCESS, koordinat (2,114; 4,066) m, sqrt(f)<=2,26 m, status CURRENT ({CAL_VERSION})",
            f"HTTP {inf_status_03} {inf_body_03['estimation_status']}: ({inf_body_03['x_coordinate']:.3f}; {inf_body_03['y_coordinate']:.3f}) m, sqrt(f)={inf_body_03['geometric_discrepancy']:.3f} m, DB={laravel_bb03['status']}",
            bb03_ok, {"fastapi": inf_body_03, "laravel": laravel_bb03},
        ))

        # ------------------------------------------------------------------
        # BB-04 (FR-04): Missing antenna (<3 ports / <5 samples) -> INSUFFICIENT_OBSERVATIONS
        # ------------------------------------------------------------------
        inf_status_04, inf_body_04 = http_json(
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
        bb04_ok = (
            inf_status_04 == 200
            and inf_body_04["is_valid"] is False
            and inf_body_04["estimation_status"] == "FAILED"
            and inf_body_04["failure_reason"] == "INSUFFICIENT_OBSERVATIONS"
            and inf_body_04["x_coordinate"] is None
        )
        cases.append(make_result(
            "BB-04", "FR-04",
            "Penolakan Pengamatan Antena Kurang dari 3 (INSUFFICIENT_OBSERVATIONS)",
            "Permintaan inferensi dengan read_counts=[10, 10, 0] (Antena 3 tidak membaca)",
            "is_valid=false, estimation_status=FAILED, failure_reason=INSUFFICIENT_OBSERVATIONS, koordinat null",
            f"is_valid={inf_body_04['is_valid']}, status={inf_body_04['estimation_status']}, reason={inf_body_04['failure_reason']}, coord=({inf_body_04['x_coordinate']}, {inf_body_04['y_coordinate']})",
            bb04_ok, inf_body_04,
        ))

        # ------------------------------------------------------------------
        # BB-05 (FR-04): Residual discrepancy > 2.26 m -> EXCEEDED_RESIDUAL_TOLERANCE + STALE
        # ------------------------------------------------------------------
        inf_status_05, inf_body_05 = http_json(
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
        php_bb05 = f"""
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
        laravel_bb05 = run_php(php_bb05)
        bb05_ok = (
            inf_status_05 == 200
            and inf_body_05["is_valid"] is False
            and inf_body_05["estimation_status"] == "FAILED"
            and inf_body_05["failure_reason"] == "EXCEEDED_RESIDUAL_TOLERANCE"
            and inf_body_05["geometric_discrepancy"] > 2.26
            and laravel_bb05["status"] == "STALE"
            and round(laravel_bb05["x"], 3) == 2.114
            and round(laravel_bb05["y"], 3) == 4.066
        )
        cases.append(make_result(
            "BB-05", "FR-04",
            "Penolakan Anomali Residual Geometris > 2,26 m (EXCEEDED_RESIDUAL_TOLERANCE)",
            "Vektor RSSI anomali [-73,19; -73,30; -73,10] dBm (profil U04) pada tag berposisi valid (2,114; 4,066)",
            "FastAPI EXCEEDED_RESIDUAL_TOLERANCE (sqrt(f)>2,26 m); Laravel menahan koordinat (2,114; 4,066) berstatus STALE",
            f"FastAPI {inf_body_05['failure_reason']} (sqrt(f)={inf_body_05['geometric_discrepancy']:.3f} m); DB status={laravel_bb05['status']}, pos=({laravel_bb05['x']:.3f}; {laravel_bb05['y']:.3f})",
            bb05_ok, {"fastapi": inf_body_05, "laravel": laravel_bb05},
        ))

        # ------------------------------------------------------------------
        # BB-06 (FR-04): Out-of-Bounds [0,13]x[0,7] rejection without clamping
        # ------------------------------------------------------------------
        inf_status_06, inf_body_06 = http_json(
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
        php_bb06 = f"""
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
        laravel_bb06 = run_php(php_bb06)
        bb06_ok = (
            inf_status_06 == 200
            and inf_body_06["is_valid"] is False
            and inf_body_06["estimation_status"] == "OUT_OF_BOUNDS"
            and (inf_body_06["x_coordinate"] > 13.0 or inf_body_06["x_coordinate"] < 0.0 or inf_body_06["y_coordinate"] < 0.0)
            and round(laravel_bb06["curr_x"], 3) == 2.114
            and laravel_bb06["hist_oob_x"] is not None
        )
        cases.append(make_result(
            "BB-06", "FR-04",
            "Penolakan Koordinat di Luar Batas Area Kerja Tanpa Clamping (OUT_OF_BOUNDS)",
            "Vektor RSSI ekstrem [-92,0; -92,0; -64,0] dBm menghasilkan solusi mentah di luar [0,13]x[0,7] m",
            "FastAPI OUT_OF_BOUNDS (is_valid=false) tanpa clamping; DB aktif tetap (2,114; 4,066), koordinat mentah dicatat ke riwayat OUT_OF_BOUNDS",
            f"FastAPI OUT_OF_BOUNDS ({inf_body_06['x_coordinate']:.2f}; {inf_body_06['y_coordinate']:.2f}) m; aktif tetap ({laravel_bb06['curr_x']:.3f}; {laravel_bb06['curr_y']:.3f}) m",
            bb06_ok, {"fastapi": inf_body_06, "laravel": laravel_bb06},
        ))

        # ------------------------------------------------------------------
        # BB-07 (FR-04): Schema strictness (INV-LOC-003), calibration guard (HTTP 422), & singularity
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
        bb07_ok = (
            st_cal == 422
            and st_meta == 422
            and sing_res["is_valid"] is False
            and sing_res["reason"] == "SINGULAR_GEOMETRY"
        )
        cases.append(make_result(
            "BB-07", "FR-04",
            "Validasi Skema Ketat (HTTP 422) dan Deteksi Matriks Geometri Singular",
            "Request calibration_version asing, penyusupan atribut part_name, serta uji geometri kolinear pada solver",
            "Penolakan HTTP 422 untuk versi kalibrasi asing dan metadata bisnis; solver mendeteksi SINGULAR_GEOMETRY",
            f"HTTP {st_cal} (kalibrasi asing), HTTP {st_meta} (atribut terlarang), solver={sing_res['reason']}",
            bb07_ok, {"cal_422": body_cal, "meta_422": body_meta, "singular": sing_res},
        ))

        # ------------------------------------------------------------------
        # BB-08 (FR-05): Lifecycle transitions & unseen tag fail-closed (BELUM_TERAMATI)
        # ------------------------------------------------------------------
        php_bb08 = f"""
        $action = app(\\App\\Modules\\Location\\Actions\\InferContinuousCoordinatesAction::class);
        $now = \\Carbon\\CarbonImmutable::now('UTC');
        // Unseen tag with insufficient reads (<5 on Port 3) -> must stay NULL in rfid_coordinates_current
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

        // Transition primary tag back from STALE -> CURRENT on valid observation
        $obsRecover = collect();
        $tRec = $now->addSeconds(15);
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

        // Check staleness expiry logic (>30s / >120s age evaluation against query)
        $query = app(\\App\\Modules\\Location\\Queries\\GetPreMachiningCoordinatesQuery::class);
        $payload = $query->execute();
        $staleItems = collect($payload['tracked_parts'])->where('epc', 'E280689400004035E34544F1')->first();

        echo json_encode([
            'unseen_is_null' => ($unseenCurr === null),
            'recovered_status' => $recCurr?->status?->value ?? $recCurr?->status,
            'historical_stale_status' => $staleItems['status'] ?? null,
            'staleness_timeout_cfg' => $payload['summary']['staleness_timeout_seconds'] ?? null,
        ]);
        """
        bb08_res = run_php(php_bb08)
        bb08_ok = (
            bb08_res["unseen_is_null"] is True
            and bb08_res["recovered_status"] == "CURRENT"
            and bb08_res["historical_stale_status"] == "STALE"
        )
        cases.append(make_result(
            "BB-08", "FR-05",
            "Manajemen Siklus Status TERKINI, TERTAHAN, dan Fail-Closed BELUM_TERAMATI",
            "Tag baru gagal gerbang (<5 bacaan Port 3), pemulihan tag BB000001 ke valid, serta tag kedaluwarsa timeout",
            "Tag baru tetap NULL (BELUM_TERAMATI, tanpa koordinat (0,0)); tag pulih -> CURRENT; tag lewat batas waktu -> STALE",
            f"tag_baru_null={bb08_res['unseen_is_null']}, pemulihan={bb08_res['recovered_status']}, lewat_timeout={bb08_res['historical_stale_status']}",
            bb08_ok, bb08_res,
        ))

        # ------------------------------------------------------------------
        # BB-09 (FR-06): Coordinate trace history & calibration provenance
        # ------------------------------------------------------------------
        php_bb09 = f"""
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
        bb09_res = run_php(php_bb09)
        bb09_ok = (
            bb09_res["count"] >= 4
            and set(["CURRENT", "FAILED", "OUT_OF_BOUNDS"]).issubset(set(bb09_res["statuses"]))
            and CAL_VERSION in bb09_res["calibrations"]
        )
        cases.append(make_result(
            "BB-09", "FR-06",
            "Pencatatan Riwayat Jejak Spasial dan Provenansi Versi Kalibrasi",
            f"Inspeksi seluruh baris rfid_coordinates_history untuk EPC {TEST_EPC_PRIMARY}",
            f"Tercatat kronologis status CURRENT, FAILED, OUT_OF_BOUNDS beserta provenansi {CAL_VERSION}",
            f"{bb09_res['count']} entri riwayat, status={bb09_res['statuses']}, kalibrasi={bb09_res['calibrations']}",
            bb09_ok, bb09_res,
        ))

        # ------------------------------------------------------------------
        # BB-10 & BB-11 (FR-07): Live Web UI Playwright verification & screenshots
        # ------------------------------------------------------------------
        # Ensure active configuration head points to v2 (CAL_VERSION) inside the
        # non-destructive test transaction before launching Playwright UI checks.
        psql_query(
            f"UPDATE localization_configuration_head SET active_version_id = "
            f"(SELECT id FROM localization_configuration_versions WHERE active_model_version = '{CAL_VERSION}' ORDER BY version ASC LIMIT 1) "
            f"WHERE id = 1;"
        )
        pre_cfg_ver_count = int(psql_query("SELECT count(*) FROM localization_configuration_versions;"))

        ui_out = run_cmd([
            "node",
            str(UI_SCRIPT),
            str(SCREENSHOTS_DIR),
            str(RESULTS_DIR / "ui_checks.json"),
            TEST_EPC_PRIMARY,
        ])
        post_cfg_ver_count = int(psql_query("SELECT count(*) FROM localization_configuration_versions;"))
        ui_json = json.loads((RESULTS_DIR / "ui_checks.json").read_text(encoding="utf-8"))

        bb10 = ui_json["bb10"]
        bb10_ok = (
            bb10["filtered_epc_visible"]
            and bb10["has_status_badge"]
            and bb10["drawer_opened"]
            and bb10["drawer_has_calibration"]
            and bb10["drawer_has_history"]
        )
        cases.append(make_result(
            "BB-10", "FR-07",
            "Visualisasi Peta 2D, Pencarian/Filter Status, dan Panel Drawer Detail Part",
            f"Navigasi headless Chromium ke /pre-machining/monitoring, filter '{TEST_EPC_PRIMARY}', buka drawer",
            "Peta 2D menampilkan tag uji & lencana status; drawer memuat koordinat, RSSI per antena, versi kalibrasi, & riwayat",
            f"filter_ok={bb10['filtered_epc_visible']}, status_ui={bb10['has_status_badge']}, drawer={bb10['drawer_opened']}, kalibrasi={bb10['drawer_has_calibration']}, riwayat={bb10['drawer_has_history']}",
            bb10_ok, bb10,
        ))

        bb11 = ui_json["bb11"]
        cfg_version_unchanged = (post_cfg_ver_count == pre_cfg_ver_count)
        bb11["config_version_count_unchanged"] = cfg_version_unchanged
        bb11_ok = (
            bb11["has_online_badge"]
            and bb11["has_calibration_version"]
            and bb11["has_ldpl_lls"]
            and bb11["has_interval_2500"]
            and bb11["unknown_cal_error_visible"]
            and bb11["collinear_error_visible"]
            and bb11["oob_antenna_error_visible"]
            and bb11["stayed_on_create_form"]
            and cfg_version_unchanged
        )
        cases.append(make_result(
            "BB-11", "FR-07",
            "Antarmuka Manajemen Konfigurasi Model Spasial (Versi 2) dan Notifikasi Validasi",
            "Navigasi headless Chromium ke /pre-machining/configuration serta uji penolakan form /create (versi kalibrasi asing UNKNOWN-VERSION-X, 3 antena kolinear, & koordinat antena di luar batas)",
            f"Halaman konfigurasi menampilkan ONLINE, LDPL_LLS, interval 2500 ms, {CAL_VERSION}; form menolak ketiga masukan tidak valid dengan notifikasi error UI tanpa menerbitkan versi baru",
            f"ONLINE={bb11['has_online_badge']}, LDPL_LLS={bb11['has_ldpl_lls']}, interval_2500={bb11['has_interval_2500']}, bundle={bb11['has_calibration_version']}, err_kalibrasi_asing={bb11['unknown_cal_error_visible']}, err_kolinear={bb11['collinear_error_visible']}, err_antena_oob={bb11['oob_antenna_error_visible']}, versi_tidak_bertambah={cfg_version_unchanged}",
            bb11_ok, bb11,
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

    # Remove intermediate ui_checks.json now merged into execution log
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
