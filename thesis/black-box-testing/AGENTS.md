# Black-Box Functional Verification DOX (`FR-01`–`FR-07`)

## Purpose

- Govern the functional black-box verification suite, reproducible execution script, request/response test logs, UI verification screenshots, and Markdown evaluation report stored under `thesis/black-box-testing/` addressing **Rumusan Masalah 1** (`FR-01`–`FR-07`) for the PT Komatsu Remanufacturing Asia $13{,}00\text{ m} \times 7{,}00\text{ m}$ Pre-Machining Area UHF RFID localization system.

## Ownership

- `README.md`: academic Indonesian functional black-box test plan, scenario-to-requirement (`FR-01`–`FR-07`) traceability matrix, execution results (`100%` pass target), and embedded UI screenshots
- `scripts/run_black_box_tests.py`: reproducible Python black-box verification runner targeting the live stack (`http://localhost:8000` Laravel 13, `http://localhost:8001` Python FastAPI, PostgreSQL 18, and headless Chromium/Playwright) with non-destructive database state restoration
- `results/`: machine-readable test outputs (`black_box_test_results.csv`, `black_box_execution_log.json`)
- `screenshots/`: Playwright UI captures verifying Web Monitoring 2D Map filtering, `CoordinatePartDrawer` telemetry & history inspection, `TERTAHAN` fallback rendering, `Configuration v2` management, and live `/pre-machining/configuration/create` form validation error notifications (`bb11b_konfigurasi_validasi_error.png`)

## Local Contracts

- Read [`../AGENTS.md`](../AGENTS.md) and [`../../.agents/rules/thesis-field-evidence-scope.md`](../../.agents/rules/thesis-field-evidence-scope.md).
- Keep functional black-box test artifacts cleanly separated from empirical 1D/2D RF accuracy/precision data (`../field-documentation/thesis/`).
- Preserve existing production/snapshot database records: always snapshot PostgreSQL before running mutating live scenarios and restore the snapshot upon suite completion.
- Keep `AGENTS.md < 24,000` bytes and `README.md < 26,624` bytes.

## Verification

- Re-run `python3 <repo-root>/thesis/black-box-testing/scripts/run_black_box_tests.py` against the active local stack (`http://localhost:8000`, `http://localhost:8001`) with pre/post DB state guard.
- Run `python3 <repo-root>/.agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py` and `git -C <repo-root> diff --check`.

## Child DOX Index

- None. `scripts/`, `results/`, and `screenshots/` are owned directly by this contract.
