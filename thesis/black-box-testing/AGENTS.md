# Black-Box Functional Verification DOX (`FR-01`–`FR-07`)

## Purpose

- Govern the functional black-box verification suite, reproducible execution script, request/response test logs, UI verification screenshots, and Markdown evaluation report stored under `thesis/black-box-testing/` addressing **Rumusan Masalah 1** (`FR-01`–`FR-07`) for the PT Komatsu Remanufacturing Asia $13{,}00\text{ m} \times 7{,}00\text{ m}$ Pre-Machining Area UHF RFID localization system.

## Ownership

- `README.md`: academic Indonesian functional black-box test plan, scenario-to-requirement (`FR-01`–`FR-07`, `BB-01`–`BB-23`) traceability matrix, execution results (`100%` pass target), and embedded UI screenshots
- `scripts/run_black_box_tests.py`, `scripts/verify_ui_blackbox.mjs`, & `scripts/compose_validation_multipanel.py`: reproducible Python + Playwright black-box verification runner targeting the live stack (`http://localhost:8000` Laravel 13, Python FastAPI inference server, PostgreSQL 18, and headless Chromium) with non-destructive database state restoration and deterministic 2×2 validation panel composition
- `results/`: machine-readable test outputs (`black_box_test_results.csv`, `black_box_execution_log.json`)
- `screenshots/`: Playwright UI captures verifying Web Monitoring 2D Map filtering (`bb15a`), `CoordinatePartDrawer` telemetry & history inspection (`bb15b`), `TERTAHAN` fallback rendering, `Configuration v2` management (`bb16`), all 7 live `/pre-machining/configuration/create` form validation error notifications (`bb17`–`bb23`), and the 2×2 composite figure (`bb_validasi_form_multipanel.png`)

## Local Contracts

- Read [`../AGENTS.md`](../AGENTS.md) and [`../../.agents/rules/thesis-field-evidence-scope.md`](../../.agents/rules/thesis-field-evidence-scope.md).
- Keep functional black-box test artifacts cleanly separated from empirical 1D/2D RF accuracy/precision data (`../field-documentation/thesis/`).
- Preserve existing production/snapshot database records: always snapshot PostgreSQL before running mutating live scenarios and restore the snapshot upon suite completion.
- Keep `AGENTS.md < 24,000` bytes and `README.md < 26,624` bytes.

## Verification

- Re-run `python3 <home>/Downloads/uhf-rfid-part-localization-thesis/thesis/black-box-testing/scripts/run_black_box_tests.py` against the active local stack (`http://localhost:8000`, `http://localhost:8001`) with pre/post DB state guard.
- Run `python3 <home>/Downloads/uhf-rfid-part-localization-thesis/.agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py` and `git -C <home>/Downloads/uhf-rfid-part-localization-thesis diff --check`.

## Child DOX Index

- None. `scripts/`, `results/`, and `screenshots/` are owned directly by this contract.
