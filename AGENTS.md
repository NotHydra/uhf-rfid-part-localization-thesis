# Field Documentation DOX

## Purpose

- Govern empirical UHF RFID field test evidence, physical antenna calibration trials, raw sensor telemetry datasets, generated visualization charts, site photography, and analytical evaluation reports for the PT Komatsu Remanufacturing Asia Pre-Machining Area localization deployment.

## Ownership

- This directory owns all empirical field testing artifacts for the $13.00\text{ m} \times 7.00\text{ m}$ Pre-Machining open workshop bay:
  - `README.md` — central field index, hardware summary, directory map, photo and dataset catalogs, and calibration cheat sheet
  - `RINGKASAN-ASISTENSI-DOSEN.md` — concise, visual thesis-advisor briefing digest curated strictly from verified Pre-Machining reports, charts, and setup photos
  - `RANCANGAN-SETUP-REVISI-PROPOSED.md` — provisional post-consultation hardware revision proposal (`PROPOSED`, `27 Nov – 1 Des 2026`) detailing `3.00 m × 3.00 m` inward tripod geometry (`0.50 m` margin), URA4 on the floor beneath `A2`, floor-to-pole cable routing (`3 m` Port 2 vs. `5 m` Port 1/3), `z_ant = 1.45 m` with `30°` downtilt for `z_tag ≈ 0.30 m`, natural contour-following top-of-part tag placement/facing checks, 1D calibration rays (`F1.00–F3.50` at `0.25 m` steps, `11` pts/antenna = `33` total), and same-day/1-day LDPL–2D execution plan
  - `sop-pengukuran-setup-proposed/` — provisional 6-step field surveying, floor-marking, 1D LDPL calibration-ray marking (`F1.00–F3.50` at `0.25 m` steps, `33` pts total), URA4 floor/cable routing, tripod alignment, and pre-test verification SOP (`README.md`, `AGENTS.md`, and 6 step illustrations under `images/`)
  - `reports/` — comprehensive markdown analytical calibration reports and 2D spatial accuracy/precision evaluations
  - `datasets/` — immutable raw telemetry observation CSV files exported from the PostgreSQL database
  - `charts/` — high-resolution analytical plot PNG files generated from empirical datasets
  - `photos/` — site setup photography documenting physical reader, antenna, tag carrier, and floor test instrumentation
  - `office-experiments/` — informal office-desk and hardware bench diagnostics conducted outside the Pre-Machining workshop bay (**strictly excluded from the undergraduate thesis**)
- Direct child AGENTS.md: [`office-experiments/AGENTS.md`](office-experiments/AGENTS.md) and [`sop-pengukuran-setup-proposed/AGENTS.md`](sop-pengukuran-setup-proposed/AGENTS.md). Pre-Machining workshop calibration and evaluation assets operate across the flat four-folder evidence domain (`reports/`, `datasets/`, `charts/`, `photos/`).

## Local Contracts

- **Directory Organization & Modular Report Standard**:
  - Never introduce dated directory layers (e.g. `YYYY-MM-DD/`) directly under `field-documentation/`.
  - Pre-Machining workshop reports reside under `reports/` partitioned into focused per-antenna/per-phase subdirectories (e.g. `reports/antena-1/`, `reports/antena-2/`, `reports/antena-3/`, `reports/evaluasi-2d-diagnostik-20261124/` and `reports/evaluasi-2d-diagnostik-20261127/` baseline diagnostic archives, `reports/validasi-tahap1-setup-proposed-20261202-20261203/` for `PROPOSED` surveying/Cek-2 RF tuning/`Tahap 1` validation, and future `reports/evaluasi-2d/` post-recalibration validation).
  - Ad-hoc office-desk and non-workshop hardware diagnostics are quarantined strictly under [`office-experiments/`](office-experiments/AGENTS.md) and **must never** be cited in the undergraduate thesis (`2026-tugas-akhir`), merged into Pre-Machining `reports/` or `datasets/`, or treated as Pre-Machining calibration evidence.
  - Never create monolithic reports exceeding ~26 KB or transcribe raw observation tables into Markdown. Each calibration subdirectory must follow the concise modular layout:
    - `README.md` — concise summary, hardware/config metadata, summary tables, technical implications, and navigation index
    - `01-statistik-segmen.md` — per-segment descriptive statistics & Truncated Mean step-by-step derivations
    - `02-regresi-ols-final-dan-evaluasi.md` — Final OLS model, Free-Space baseline, in-sample & 1D out-of-sample evaluations step-by-step
    - `03-varian-model-pembanding.md` — non-final variant OLS step-by-step comparisons
  - All raw, unprocessed telemetry observation rows live exclusively inside immutable CSV datasets under `datasets/` (never duplicated as Markdown `raw-data/*.md` tables).
  - All analytical visualization charts must reside directly under `charts/`.
  - All physical site photos must reside directly under `photos/`.
  - The central directory guide resides at `README.md`.
- **Semantic Separation & Raw Data Boundaries**:
  - AI agents must read derived facts, parameters, segment statistics, derivations, and operational conclusions exclusively from Markdown files (`README.md`, `reports/**/*.md`).
  - CSV files in `datasets/`, PNG files in `charts/`, and JPG files in `photos/` are empirical source artifacts; verification and calibration scripts may process `datasets/*.csv` mechanically, while agents must not invent or infer semantic claims directly from unprocessed binary/raw dumps without explicit Markdown documentation.
- **Raw Telemetry Data Immutability**:
  - Files inside `datasets/` represent immutable physical measurement records. Never edit, re-sort, overwrite, truncate, or re-filter existing rows in place.
  - New experimental runs must be written to distinctly named CSV files carrying explicit antenna, run, and timeline qualifiers.
- **Reporting & Timestamp Standards**:
  - All narrative prose, table headers, and operational logs must state timestamps explicitly in local workshop time: WITA (`UTC+8`).
  - Raw CSV timestamps may include ISO-8601 UTC or converted WITA timestamps as documented in the corresponding report header.
  - Mathematical notation must specify the LDPL reference distance $d_0 = 1.00\text{ m}$, path loss exponent $n$, reference power $\text{RSSI}_0$, and Truncated Mean Filtering parameters ($\alpha = 0.20$, $M_{\min} = 5$).
- **Relative Markdown Link Integrity**:
  - From `reports/antena-<port>/*.md`, links to datasets, charts, and photos must use `../../datasets/`, `../../charts/`, and `../../photos/`.
  - From `README.md`, links must use relative paths `reports/`, `datasets/`, `charts/`, and `photos/`.

## Work Guidance

- When recording a new antenna calibration run (e.g., Antena 3):
  1. Export raw telemetry from `rfid_raw_observations` into `datasets/raw_antena<port>_<qualifier>.csv`.
  2. Compute Truncated Mean ($\alpha = 0.20$) per stationary radial distance ($1.00, 1.50, 2.00, 2.50, 3.00, 4.00\text{ m}$).
  3. Fit Ordinary Least Squares (OLS) regression to obtain $\text{RSSI}_0$ and $n$.
  4. Generate standard 4-chart set in `charts/antena<port>_*.png`.
  5. Author the modular calibration directory under `reports/antena-<port>/` (`README.md`, `01-statistik-segmen.md`, `02-regresi-ols-final-dan-evaluasi.md`, `03-varian-model-pembanding.md`) with open inline step-by-step derivations displaying 4-decimal intermediates computed from full-precision CSV data.
  6. Update `reports/README.md` and `README.md` tables with the new report directory, datasets, charts, and model parameters.
- When executing Phase 2 (2D Accuracy & Precision across Evaluation Points):
  1. Run a mandatory **pre-test 50 cm 3-tag coaxial port-swap isolation check** placing distinct test tags `~50 cm` in front of Antennas 1, 2, and 3 and verifying 1:1 `Port 1/2/3` mapping + symmetric read rates (`~6.6–7.8 Hz`) in URA4 `logcat`/PostgreSQL before recording grid data.
  2. Export multi-antenna observations into `datasets/` (diagnostic baseline under distinct dated qualifiers; final post-recalibration run to `datasets/eval_15points_raw.csv` or approved `3×3` grid qualifier).
  3. Author modular evaluation reports under `reports/evaluasi-2d/` (keeping diagnostic baseline runs isolated under `reports/evaluasi-2d-diagnostik-YYYYMMDD/` without claiming them as final post-recalibration validation).
  4. Update `reports/README.md` and `README.md` with Euclidean distance error ($e_k$), MAE, RMSE, and repeatability precision ($s_x, s_y$).

## Verification

- Verify that all relative links in `README.md` and `reports/**/*.md` resolve to existing files on disk with zero broken links.
- Confirm `AGENTS.md`, `README.md`, and every Markdown report file remain strictly `< 26 KB` and that zero raw-observation Markdown transcription dumps (`raw-data/*.md`) exist.
- Run `git diff --check` to ensure clean whitespace and formatting across all Markdown additions.

## Child DOX Index

- [`office-experiments/AGENTS.md`](office-experiments/AGENTS.md) — non-thesis office-desk and hardware bench diagnostics explicitly excluded from Pre-Machining thesis evidence (`NOT_FOR_THESIS`)
- [`sop-pengukuran-setup-proposed/AGENTS.md`](sop-pengukuran-setup-proposed/AGENTS.md) — provisional 6-step surveying, floor-marking, 1D calibration-ray marking, tripod/downtilt alignment, and pre-test isolation SOP (`PROPOSED`) with per-step illustrations
- Subdirectories `reports/`, `datasets/`, `charts/`, and `photos/` are owned directly by this contract.
