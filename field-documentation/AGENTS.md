# Field Documentation DOX

## Purpose

- Govern all empirical UHF RFID field evidence, physical antenna calibration records, raw PostgreSQL telemetry snapshots, analytical charts, site photography, measurement SOPs, and evaluation reports for the PT Komatsu Remanufacturing Asia $13.00\text{ m} \times 7.00\text{ m}$ Pre-Machining Area localization deployment (`Profile A` undergraduate thesis scope).

## Active Ground-Truth State (Read First)

| Domain / Campaign | Path | Lifecycle Status | Hardware & RF Regime | Thesis Eligibility |
| :--- | :--- | :---: | :--- | :---: |
| **Revised Setup v2** | [`campaigns/02-revised-v2/`](campaigns/02-revised-v2/AGENTS.md) | **ACTIVE** (`Stage 1 PASSED`, `Stage 2 Day 1 & Day 2 Archived 4 & 7 Dec`) | `L = 3.000 m`, `z_ant = 1.45 m`, `30°` downtilt, URA4 under `A2` (`5 m` P1/P3, `3 m` P2), `Mode 8 / Miller-8 / Gen2 S0 / phase_angle ON / +30.0 dBm`, `50`-ch `frequency_mhz`, `TAG #05` flat `+Z` atop steel *part* (`Day 1: 0.20 m / Δh 1.25 m`; `Day 2: 0.25 m / Δh 1.20 m`) | **RAW SOURCE INPUT ONLY** (for `thesis/` generator; never cite directly for TA) |
| **Baseline Setup v1** | [`campaigns/01-baseline-v1/`](campaigns/01-baseline-v1/AGENTS.md) | **SUPERSEDED / DIAGNOSTIC** (`16–27 Nov 2026`) | `L = 3.40 m`, `z_ant = 0.60 m`, `0°` flat, `Gen2 S1`, `CALIB-PREMACHINING-FIELD-20261117` | **EXCLUDED FROM DIRECT TA USE** (superseded diagnostic baseline) |
| **Offline Optimization** | [`optimization-experiments/`](optimization-experiments/AGENTS.md) | **DERIVED / OFFLINE LAB** (`1,138` main + `144` raw-cal + `104` Pak Adi `LLS_2D` on v2 CSVs) | Read-only zero-leakage ablation on final Setup v2 CSVs: Tier 1 (`3D-LDPL` RSSI + `3D-NLS`), Tier 2/2B (`Hybrid LDPL + FD-PDoA` / `Huber Bias-NLS` `0.639 m` SAFE, `0.681 m` BAY), Tier 3 (`Joint 2D + 3D-LDPL` `0.558 m` SAFE, `0.625 m` BAY, `8/9 < 1.00 m`), Raw-RSSI vs. `TM20` ablation (`Report 05`), & Pak Adi pre-report `LLS_2D` / polynomial / `d_3D`-vs-`d_xy` / `60 s` dwell verification (`Report 06`) | **OUTSIDE TA SCOPE** (isolated ablation lab; never cite for TA) |
| **Thesis Package** | [`thesis/`](thesis/AGENTS.md) | **CURATED THESIS PACKAGE** (`2,065` 1D combinations `RAW` + `U01–U09` `LLS_2D` `3` models `TM20`) | Read-only zero-leakage Bab IV & Lampiran package on Setup v2 CSVs: `6` chronological raw RSSI timelines (`A1–A3`), `2,065`-combination 3D-LDPL subset search (`k >= 3`, `RAW_POOLED_OLS`), canonical `LLS_2D` `U01–U09` evaluation across 3 core models (`ALL_RAW`, `BEST_COMB_K4_DIRECT`, `FRIIS_METAL_2WAY`) under uniform `TM20` runtime inference, `5` CSVs, `6` reports, `38` PNG charts (`20` primary + `18` modular per-panel), `12` verified system UI screenshots, & `7` curated Setup v2 `.jpg` site photos | **SOLE AUTHORIZED TA SOURCE** (100% exclusive for all TA use) |
| **Briefings** | [`briefings/`](briefings/README.md) | **DERIVED DIGEST** | Advisor/stakeholder snapshots derived from campaign reports | **EXCLUDED FROM DIRECT TA USE** (derived snapshot) |
| **Field Instructor Report** | [`field-instructor-report/`](field-instructor-report/README.md) | **DERIVED DIGEST** | Executive Bahasa Indonesia PDF-ready report (`U01–U09`, `7 Dec 2026`) & `15` simplified PNG charts | **EXCLUDED FROM DIRECT TA USE** (executive partner digest) |
| **Office Experiments** | [`office-experiments/`](office-experiments/AGENTS.md) | **QUARANTINED** | Informal office-desk / non-workshop hardware bench checks | **`NOT_FOR_THESIS` (STRICTLY EXCLUDED)** |

## Ownership

- Root `field-documentation/` owns:
  - `AGENTS.md` — this top-level DOX contract, ground-truth state matrix, isolation guardrails, and Child DOX Index
  - `README.md` — concise executive map and active vs. superseded configuration summary (`< 8 KB`)
  - `briefings/` — advisor/stakeholder summary digests and derived briefing charts
  - `field-instructor-report/` — non-technical Bahasa Indonesia PDF-ready executive report for the PT KRA Pre-Machining field instructor (`pre-machining-uhf-rfid-localization-report.md`, `README.md`, `15` simplified PNG charts in `charts/`)
  - `scripts/verify_field_docs.py` — zero-dependency integrity checker (links, byte caps, asset cataloging, quarantine/campaign isolation)
  - `scripts/generate_v2_separated_charts.py` — reproducible Python generator (`csv` + `numpy` + `matplotlib`, zero `pandas`) producing `88` single-topic, per-port, per-test-point & per-model PNG charts for `Stage 1` and `Stage 2 Day 1` (`charts/stage1-analytics/` + `per-port/` and `charts/stage2-day1/` + `per-port/` + `per-test-point/` + `per-model/`)
  - `scripts/generate_v2_day2_charts.py` — reproducible Python generator (`csv` + `numpy` + `matplotlib`, zero `pandas`) producing `83` full-parity PNG charts for `Stage 2 Day 2 (7 Dec 2026)` under `campaigns/02-revised-v2/charts/stage2-day2/` (`13` single-topic + `9` `per-port/` + `9` `per-test-point/` + `52` `per-model/`)
  - `scripts/generate_field_instructor_charts.py` — reproducible Python generator (`csv` + `numpy` + `matplotlib`, zero `pandas`) producing `15` simplified non-technical Bahasa Indonesia PNG charts under `field-instructor-report/charts/` (`2` overview + `9` per-point `U01–U09` + `4` chronological RSSI timelines)
- Direct child `AGENTS.md` files own the five self-contained empirical domains listed in the Child DOX Index (`campaigns/01-baseline-v1/`, `campaigns/02-revised-v2/`, `optimization-experiments/`, `thesis/`, `office-experiments/`).

## Local Contracts

- **Campaign-First Self-Contained Bundles**:
  - Every physical setup campaign owns its own `AGENTS.md`, `README.md`, `reports/`, `datasets/`, `charts/`, and `photos/` (plus `protocol/` when governing an active revised SOP).
  - Never introduce ad-hoc dated folders (`YYYY-MM-DD/`) directly under `field-documentation/`.
  - Never store raw telemetry tables inside Markdown (`raw-data/*.md`); raw rows live exclusively in immutable CSVs under `<campaign>/datasets/`.
- **Naming & Immutability Standards**:
  - Use consistent **English kebab-case** for directory names and Markdown filenames (`setup-design-spec.md`, `01-segment-statistics.md`, etc.). Academic Indonesian prose is preserved inside thesis-facing reports and SOP contents.
  - Files inside `*/datasets/*.csv` are immutable physical records: never edit, re-sort, overwrite, truncate, or rename existing raw `.csv`, `.png`, or `.jpg` basenames. New experimental runs must use distinctly named files with explicit stage/antenna/date qualifiers.
- **Strict Isolation Guardrails**:
  - **Exclusive TA Consumption Boundary (`field-documentation/thesis/` Only)**: Whenever `field-documentation/` is used for any undergraduate thesis (TA) purpose, agents must strictly consume data, calculations, parameters, CSV tables, charts, UI screenshots, and reports exclusively from [`thesis/`](thesis/AGENTS.md) per [`../.agents/rules/thesis-field-evidence-scope.md`](../.agents/rules/thesis-field-evidence-scope.md). Never consume, cite, or transfer numbers or visuals from `campaigns/`, `optimization-experiments/`, `briefings/`, `field-instructor-report/`, or `office-experiments/` directly into TA deliverables (`campaigns/02-revised-v2/datasets/` serves solely as immutable mechanical input to `thesis/scripts/generate_thesis_package.py`).
  - **Quarantine (`NOT_FOR_THESIS`)**: Zero links or data transfers from `campaigns/` or `briefings/` into `office-experiments/`.
  - **Cross-Campaign Dataset Isolation**: Never link, merge, or train `campaigns/02-revised-v2/` models on `campaigns/01-baseline-v1/datasets/` CSVs (hardware geometry, elevation, downtilt, and RF mode are incompatible). Prose citations to v1 diagnostic *reports* within campaign logs require explicit `v1` provenance.
- **Semantic & Size Discipline**:
  - AI agents read derived facts, statistics, parameters, and conclusions strictly from Markdown files (`AGENTS.md`, `README.md`, `reports/**/*.md`). Raw `.csv`, `.png`, and `.jpg` files are empirical source artifacts processed mechanically by scripts.
  - Keep every `AGENTS.md` strictly `< 24,000` bytes and every other `.md` file strictly `< 26,624` bytes (`26 KB`).
  - State all narrative timelines and operational logs in local workshop time: **WITA (`UTC+8`)**.
- **Canonical Database & Tag Reference (Active Setup v2)**:
  - PostgreSQL container: `traceability-postgres` (`-U traceability -d traceability`), table `rfid_raw_observations` (filter by `received_at` or `source_timestamp`, never `observed_at`).
  - Active test transponder: `TAG #05` (`E280689400004035E34544F1`). Background `TAG #10` (`E280689400004035E344D0F1`) is removed from the bay prior to `Stage 2`.

## Work Guidance

- Always inspect [`campaigns/02-revised-v2/AGENTS.md`](campaigns/02-revised-v2/AGENTS.md) before recording, analyzing, or adding new field datasets/reports.
- When adding a new modular report under `<campaign>/reports/<slug>/`, follow the concise multi-file pattern (`README.md` + numbered `01-*.md`, `02-*.md`, `03-*.md` modules) and register every new CSV/PNG/JPG in `<campaign>/README.md`.
- Preserve Git working-tree governance: never run `git add`, `git stage`, `git restore --staged`, `git reset`, `git commit`, or `git push` without explicit user instruction.

## Verification

- Run `python3 <repo-root>/field-documentation/scripts/verify_field_docs.py` after any change (must report `0` broken links, `0` byte-limit breaches, `0` orphan CSV/PNG/JPG assets, and `0` isolation breaches).
- Run `git -C <repo-root> diff --check` to ensure clean whitespace across modified Markdown files.

## Child DOX Index

- [`campaigns/01-baseline-v1/AGENTS.md`](campaigns/01-baseline-v1/AGENTS.md) — `SUPERSEDED / DIAGNOSTIC` baseline campaign (`16–27 Nov 2026`: `L = 3.40 m`, `z_ant = 0.60 m`, `0°` flat, Gen2 S1)
- [`campaigns/02-revised-v2/AGENTS.md`](campaigns/02-revised-v2/AGENTS.md) — `ACTIVE` thesis campaign (`Dec 2026+`: `L = 3.000 m`, `z_ant = 1.45 m`, `30°` downtilt, `Mode 8 / Miller-8 / S0`, `Stage 1 PASSED`, `Stage 2 Day 1 & Day 2 Archived 4 & 7 Dec`)
- [`optimization-experiments/AGENTS.md`](optimization-experiments/AGENTS.md) — `DERIVED / OFFLINE LAB` isolated zero-ML, zero-leakage deterministic optimization suite (`1,138` main combinations across Tier 1/2/2B/3 + `144` raw-RSSI calibration ablation + `72` 1D / `104` 2D Pak Adi `LLS_2D` pre-report verification evaluations, `12` CSVs, `6` reports, `14` PNG charts on final Setup v2 CSVs)
- [`thesis/AGENTS.md`](thesis/AGENTS.md) — `THESIS-READY CURATED PACKAGE` zero-ML, zero-leakage Bab IV & Lampiran empirical bundle on Setup v2 CSVs (`2,065` 3D-LDPL subset combinations `k >= 3` for `RAW_POOLED_OLS`, canonical `LLS_2D` `U01–U09` evaluation across 3 core models `ALL_RAW`, `BEST_COMB_K4_DIRECT`, & `FRIIS_METAL_2WAY` under uniform `TM20` runtime inference, `5` CSVs, `6` modular reports, `38` PNG analysis charts covering `6` per-antenna timelines, `8` primary + `15` modular `per-antenna/` 1D charts, & `6` primary + `3` modular `per-model/` 2D charts, plus `12` system UI screenshots)
- [`office-experiments/AGENTS.md`](office-experiments/AGENTS.md) — `QUARANTINED (NOT_FOR_THESIS)` office-desk and non-workshop bench diagnostics
- Subdirectories `briefings/`, `field-instructor-report/`, and `scripts/` are owned directly by this contract.
