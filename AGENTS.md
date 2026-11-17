# Field Documentation DOX

## Purpose

- Govern empirical UHF RFID field test evidence, physical antenna calibration trials, raw sensor telemetry datasets, generated visualization charts, site photography, and analytical evaluation reports for the PT Komatsu Remanufacturing Asia Pre-Machining Area localization deployment.

## Ownership

- This directory owns all empirical field testing artifacts for the $13.00\text{ m} \times 7.00\text{ m}$ Pre-Machining open workshop bay:
  - `README.md` — central field index, hardware summary, directory map, photo and dataset catalogs, and calibration cheat sheet
  - `reports/` — comprehensive markdown analytical calibration reports and 2D spatial accuracy/precision evaluations
  - `datasets/` — immutable raw telemetry observation CSV files exported from the PostgreSQL database
  - `charts/` — high-resolution analytical plot PNG files generated from empirical datasets
  - `photos/` — site setup photography documenting physical reader, antenna, tag carrier, and floor test instrumentation
- Direct child AGENTS.md: None. This directory operates as a flat four-folder functional evidence domain (`reports/`, `datasets/`, `charts/`, `photos/`).

## Local Contracts

- **Directory Organization & Date Partitioning**:
  - Never introduce dated directory layers (e.g. `YYYY-MM-DD/`) directly under `field-documentation/`.
  - All markdown reports must reside directly under `reports/`.
  - All raw telemetry datasets must reside directly under `datasets/`.
  - All analytical visualization charts must reside directly under `charts/`.
  - All physical site photos must reside directly under `photos/`.
  - The central directory guide resides at `README.md`.
- **Markdown-Only Semantic Authority**:
  - AI agents must read facts, parameters, and requirements only from Markdown files (`README.md`, `reports/*.md`).
  - CSV files in `datasets/`, PNG files in `charts/`, and JPG files in `photos/` are empirical source artifacts; agents must not extract facts, policy, or operational claims from them directly without explicit Markdown transcriptions.
- **Raw Telemetry Data Immutability**:
  - Files inside `datasets/` represent immutable physical measurement records. Never edit, re-sort, overwrite, truncate, or re-filter existing rows in place.
  - New experimental runs must be written to distinctly named CSV files carrying explicit antenna, run, and timeline qualifiers.
- **Reporting & Timestamp Standards**:
  - All narrative prose, table headers, and operational logs must state timestamps explicitly in local workshop time: WITA (`UTC+8`).
  - Raw CSV timestamps may include ISO-8601 UTC or converted WITA timestamps as documented in the corresponding report header.
  - Mathematical notation must specify the LDPL reference distance $d_0 = 1.00\text{ m}$, path loss exponent $n$, reference power $\text{RSSI}_0$, and Truncated Mean Filtering parameters ($\alpha = 0.20$, $M_{\min} = 5$).
- **Relative Markdown Link Integrity**:
  - In `reports/*.md`, links to datasets must use `../datasets/<filename>.csv`.
  - In `reports/*.md`, links to charts must use `../charts/<filename>.png`.
  - In `reports/*.md`, links to setup photos must use `../photos/<filename>.jpg`.
  - In `README.md`, links must use relative paths `reports/`, `datasets/`, `charts/`, and `photos/`.

## Work Guidance

- When recording a new antenna calibration run (e.g., Antena 3):
  1. Export raw telemetry from `rfid_raw_observations` into `datasets/raw_antena<port>_<qualifier>.csv`.
  2. Compute Truncated Mean ($\alpha = 0.20$) per stationary radial distance ($1.00, 1.50, 2.00, 2.50, 3.00, 4.00\text{ m}$).
  3. Fit Ordinary Least Squares (OLS) regression to obtain $\text{RSSI}_0$ and $n$.
  4. Generate standard 4-chart set in `charts/antena<port>_*.png`.
  5. Author the analytical report in `reports/KALIBRASI_ANTENA_<port>_LDPL.md` following the established format of Antena 1 and Antena 2 (including open inline step-by-step derivations displaying 4-decimal intermediates computed from full-precision data).
  6. Update `README.md` tables with the new report, datasets, charts, and model parameters.
- When executing Phase 2 (2D Accuracy & Precision across 15 Evaluation Points):
  1. Export multi-antenna observations into `datasets/eval_15points_raw.csv`.
  2. Author evaluation report in `reports/PENGUJIAN_AKURASI_2D.md`.
  3. Update `README.md` with Euclidean distance error ($e_k$), MAE, RMSE, and repeatability precision ($s_x, s_y$).

## Verification

- Verify that all relative links in `README.md` and `reports/*.md` resolve to existing files on disk with zero broken links.
- Confirm `AGENTS.md` and `README.md` remain strictly under 24,000 bytes.
- Run `git diff --check` to ensure clean whitespace and formatting across all Markdown additions.

## Child DOX Index

- None. Subdirectories `reports/`, `datasets/`, `charts/`, and `photos/` are owned directly by this contract.
