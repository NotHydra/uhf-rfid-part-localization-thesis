# Thesis Empirical Package DOX (`THESIS-READY CURATED PACKAGE`)

## Purpose

- Govern the curated, thesis-ready empirical data, statistical CSV tables, modular academic Indonesian reports, `38` publication-grade PNG figures (`20` primary + `18` modular per-antenna/per-model assets), `12` headless-browser system integration UI screenshots, and `7` curated Setup v2 site photographs under `field-documentation/thesis/` prepared directly for **Bab IV** and **Lampiran** of the undergraduate thesis on continuous 2D heavy-equipment *part* localization in the PT Komatsu Remanufacturing Asia $13.00\text{ m} \times 7.00\text{ m}$ Pre-Machining Area (`Profile A`).

## Ownership

- `README.md`: academic Indonesian thesis navigation hub, Bab IV figure/table mapping, executive 1D/2D summary, and complete catalog of all `5` result CSVs, `6` reports, `38` analysis charts (`20` primary + `18` modular per-panel), and `12` UI verification screenshots
- `scripts/`: modular reproducible Python generator (`stdlib` + `numpy` + `matplotlib`, zero `pandas`, zero ML, zero leakage) plus regression tests and navigation guide:
  - [`scripts/README.md`](scripts/README.md): concept-to-code navigation guide mapping thesis methods (`TM20`, `RAW_POOLED_OLS`, clamping, `2,065`-subset search, `LLS_2D`, chi-square residual gate, Friis two-way backscatter, charts, audits) to exact modules and functions
  - `scripts/generate_thesis_package.py`: thin backward-compatible CLI entrypoint and symbol facade (`--verify-stats`, `--audit-reports`, `--csv-only`)
  - `scripts/thesis_package/`: domain-grouped Python modules (`config.py`, `io_utils.py`, `signal_processing.py`, `ldpl.py`, `combination_search.py`, `trilateration.py`, `evaluation_1d.py`, `evaluation_2d.py`, `pipeline.py`, `audit.py`, `reporting.py`, and `charts/{common,timelines,ldpl_1d,grid_2d}.py`) computing all `2,065` 3D-LDPL subset combinations (`k >= 3`, `RAW_POOLED_OLS`), canonical `LLS_2D` evaluations across 3 core models (`ALL_RAW`, `BEST_COMB_K4_DIRECT`, `FRIIS_METAL_2WAY`) under uniform `TM20` runtime inference on `U01–U09`, `5` CSVs, `38` PNGs (`20` primary + `18` modular), and automated parity audits
  - `scripts/tests/`: serial `pytest` unit, byte-exact CSV, Markdown audit, package structure, and 38-PNG pixel-level regression suite (writes exclusively to `tmp_path`)
- `results/`: `5` machine-readable CSV tables:
  - `01_calibration_windows_summary.csv`
  - `02_ldpl_combination_search_all.csv` (`2,065` combinations for `RAW_POOLED_OLS`)
  - `03_ldpl_selected_models_and_dxy_audit.csv` (`6` rows: 2 empirical models per antenna)
  - `04_grid_u01_u09_2d_lls_settled.csv` (`3` rows: 3 core models under `TM20` inference)
  - `05_grid_u01_u09_sliding_window.csv` (`6` rows: 3 core models × 2 windows under `TM20` inference)
- `reports/`: `6` modular academic Indonesian reports (`00-setup-v1-diagnostic-baseline-summary.md`, `01-calibration-rssi-timelines.md`, `02-ldpl-calibration-and-subset-search.md`, `03-grid-3x3-rssi-timelines.md`, `04-grid-3x3-evaluation-summary.md`, `05-selected-model-and-system-integration.md`)
- `charts/`: `38` publication-grade PNG analysis charts (`20` primary + `18` modular per-panel) + `12` verified system UI screenshots organized cleanly into:
  - `timelines/` (`6` per-antenna chronological raw RSSI timelines with `(WITA)` axis labels: `A1–A3` calibration + `A1–A3` `U01–U09`)
  - `ldpl-1d/` (`8` primary 3D-LDPL single-panel / `2+1` centered `(a)–(c)` charts with compact `0–4 m` x-axis ticks and uniform aspect ratios + `15` modular standalone single-antenna PNGs under `ldpl-1d/per-antenna/` covering Friis, full calibration, combination search, best calibration, and 3-model comparison)
  - `grid-2d-summary/` (`6` primary 2D `U01–U09` summary charts under uniform `TM20` inference including the `2+1` centered `(a)–(c)` 3-model vector map, per-point/zone broken Y-axis error bars, `TERKINI` bars, `$s_{xy}$` bars, and status chart + `3` modular standalone per-model vector map PNGs under `grid-2d-summary/per-model/`)
  - `system-ui/` (`12` verified headless Chromium screenshots of live `Traceability System` after `CALIB-PREMACHINING-V2-BEST-RAW-20261207` Setup v2 integration: `01_konfigurasi_model_spasial.png`, `02_monitoring_peta_2d.png`, `03_monitoring_drawer_detail_part.png`, plus `9` isolated per-point `U01–U09` captures `u01..u09_monitoring_tag05.png`)
- `photos/`: `7` curated full-resolution Setup v2 physical site photographs (`v2-01..v2-08*.jpg` excl. `v2-04`, gitignored via `.gitignore`) + `photos/README.md` catalog

## Local Contracts

- **Read-Only Provenance & Immutability**:
  - Derived strictly read-only from immutable Setup v2 datasets under `../campaigns/02-revised-v2/datasets/` (`raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv` and `raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv`, filtered strictly on `TAG #05` `E280689400004035E34544F1`).
  - Never modify source CSVs, `../campaigns/02-revised-v2/`, `../optimization-experiments/`, `../../thesis/manuscript/`, or `traceability-inference-server` from this package.
- **Zero-Leakage & Canonical Scope Guardrails**:
  - Calibration evaluates canonical 3D-LDPL ($d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$, $\Delta h = 1.25\text{ m}$ Day 1 / $1.20\text{ m}$ Day 2) under pooled raw samples (`RAW_POOLED_OLS`), comparing 3 core propagation models (`ALL_RAW`, `BEST_COMB_K4_DIRECT`, and hardware-grounded `FRIIS_METAL_2WAY` $1/d^4$) under uniform `TM20` runtime inference ($\alpha = 0.20, M_{\min} = 5$ per Iannizzotto dkk., 2022) on `U01–U09`.
  - All `2,065` subset combinations (`k >= 3`) are ranked strictly on Gold Open Access literature-backed 1D OLS metrics (positive attenuation $n_i > 0$ per Pereira, 2025; residual degrees of freedom $\text{df} = k - 2 \ge 2$ per Illowsky dan Dean, 2023; highest sample-level $R^2_{\text{smp}}$ and lowest residual $\sigma_{\text{smp}}$ on raw samples per Chicco dkk., 2021) with zero peeking at `U01–U09` (Kapoor dan Narayanan, 2023; Schyga dkk., 2022; Li dkk., 2026).
  - All 2D spatial positioning uses strictly canonical closed-form `LLS_2D` trilateration (Jo dan Kim, 2018) with both working-area physical bounds check ($[0.00, 13.00]\text{ m} \times [0.00, 7.00]\text{ m}$) and chi-square calibration-derived geometric residual threshold $\epsilon_{\max} = 2.26\text{ m}$ ($\sigma_d \sqrt{\chi^2_{0.999,1}}$ with $\sigma_d = 0.6872\text{ m}$ across `745` `2.5 s` calibration sub-windows on 23 1D calibration windows, $\text{df} = 1$, $\alpha = 0.001$; Stefanoni dkk., 2025; Olawoye dan Gross, 2026), zero Machine Learning, and zero passive reference tags.
- **Isolation & Size Discipline**:
  - Inherit [`../AGENTS.md`](../AGENTS.md). Zero links or data transfers from `../office-experiments/` (`NOT_FOR_THESIS`) or `../campaigns/01-baseline-v1/datasets/`.
  - Keep `AGENTS.md < 24,000` bytes and all other `.md` files `< 26,624` bytes (`26 KiB`). Register every `results/*.csv` in `README.md` and embed every `charts/**/*.png` in `reports/*.md`.

## Work Guidance

- Regenerate or audit via `<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/thesis/scripts/generate_thesis_package.py` (append `--verify-stats --audit-reports` for fast zero-write verification).
- Never run `git add`, `git commit`, or `git push` without explicit user instruction in the current turn.

## Verification

- Run `<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B -m pytest <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/thesis/scripts/tests -v`.
- Run `<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/thesis/scripts/generate_thesis_package.py --verify-stats --audit-reports`.
- Run `python3 <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/scripts/verify_field_docs.py`.
- Run `git -C <home>/Downloads/uhf-rfid-part-localization-thesis diff --check`.

## Child DOX Index

- None. Subdirectories `scripts/`, `results/`, `reports/`, `charts/`, and `photos/` are owned directly by this contract.
