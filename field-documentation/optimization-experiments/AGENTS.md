# Offline Optimization Experiments DOX (`DERIVED / OFFLINE LAB`)

## Purpose

- Govern the isolated, purely deterministic (zero-ML, zero-reference-tag, zero-data-leakage) offline optimization and ablation benchmark operating strictly read-only on the final immutable Setup v2 datasets (`campaigns/02-revised-v2/datasets/`) to maximize 2D localization accuracy (`MAE`, `RMSE`, `max e_k`), repeatability precision (`s_x, s_y, s_xy`), and sliding-window availability (`TERKINI %`) without modifying `campaigns/02-revised-v2/`, `thesis/manuscript/`, or `traceability-inference-server`.

## Ownership

- `README.md` — academic Indonesian executive hub, before-vs-after leaderboard, and complete catalog of all scripts, summary CSV matrices (`results/*.csv`), modular reports (`reports/*.md`), and charts (`charts/*.png`)
- `scripts/run_offline_optimization.py` — reproducible Python runner (`csv`, `numpy`, `scipy`, `matplotlib`; zero `pandas`) executing `10` 1D calibration variants and `1,138` 2D localization combinations (`336` Tier 1 RSSI settled + `216` Tier 1 sliding-window + `450` Tier 2 Hybrid `3D-LDPL + FD-PDoA` + `64` Tier 2B Robust Huber/Bias 3D-NLS + `72` Tier 3 Joint 2D Coherent Holography + active `3D-LDPL`), 3-tier stationary dwell-time convergence curves, `SAFE_BOX`/`FULL_BAY`/`UNBOUNDED` bounding-box sensitivity checks, diagnostic Oracle physical-floor checks, and automated CSV-to-Markdown report auditing (`--audit-reports`)
- `scripts/run_raw_ldpl_calibration_ablation.py` — isolated zero-leakage ablation runner (`21` 1D calibration models + `48` 2D settled + `96` 2D sliding-window evaluations = `144` 2D evaluations) comparing unfiltered raw-RSSI 3D-LDPL calibration (`RAW_POOLED_OLS` & `RAW_MEAN_OLS`) against canonical `TM20_OLS`, with automated CSV-to-Markdown report auditing (`--audit-reports`)
- `results/` — `9` machine-readable benchmark summary CSVs (`01_calibration_1d_matrix.csv`..`05_tier3_joint2d_holography_matrix.csv`, plus raw-calibration ablation `06_raw_vs_tm20_calibration_1d.csv`, `07_raw_cal_2d_settled_matrix.csv`, `08_raw_cal_2d_sliding_window_matrix.csv`)
- `reports/` — `5` concise modular academic Indonesian reports (`01-tier1-ldpl-rssi-optimization.md`..`04-tier3-coherent-holography-and-title-compliance.md`, plus `05-raw-rssi-ldpl-calibration-ablation.md`)
- `charts/` — `10` publication-grade before-vs-after comparison PNG charts (`01_cal1d_a2_left_censoring_and_t05_offset.png` through `10_raw_vs_tm20_2d_accuracy_and_window_precision.png`)

## Local Contracts

- **Zero-Leakage Pre-Evaluation Calibration Invariant**:
  - Every calibration parameter (`1D 3D-LDPL` slopes $n_i$, Day-2 `T05_RELOC` reference power $\text{RSSI}_{0,i}$ from `2026-12-07 13:30:20–13:31:59 WITA`, and per-port coaxial electrical length offsets for `FD-PDoA` from `T05_RELOC` `P1/P2` and `A3 1.00–2.00 m` `P3`) must be computed exclusively from pre-evaluation windows recorded prior to `U01–U09` (`14:33:15 WITA`).
  - Test grid `U01–U09` observations are strictly held out for evaluation only.
- **Deterministic Physics & Scope Guardrails**:
  - Zero Machine Learning models and zero passive RFID reference tags.
  - Clearly separate **Tier 1 (`3D-LDPL` RSSI-Only, canonical `Profile A` alignment)**, **Tier 2 / 2B (`Hybrid 3D-LDPL + FD-PDoA` literal 3-anchor `3D-NLS` / `Huber Bias-NLS`)**, and **Tier 3 (`Joint 2D Coherent Holography + Active 3D-LDPL`)** so thesis claims remain strictly compliant with the registered thesis title and advisor guidance.
  - Do not modify immutable source CSVs under `../campaigns/02-revised-v2/datasets/`, existing `../campaigns/02-revised-v2/` reports/charts, `../../thesis/manuscript/`, or `traceability-inference-server`.
- **Strict Isolation & Size Discipline**:
  - Inherit [`../AGENTS.md`](../AGENTS.md). Zero links or reads into `../office-experiments/` (`NOT_FOR_THESIS`) or `../campaigns/01-baseline-v1/datasets/`.
  - Keep `AGENTS.md` strictly `< 24,000` bytes and every other `.md` strictly `< 26,624` bytes (`26 KiB`).
  - Register every `results/*.csv` in `README.md` and embed every `charts/*.png` in at least one Markdown report.

## Work Guidance

- Execute the benchmark using `<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B scripts/run_offline_optimization.py` (pass `--verify-stats --audit-reports` to verify numbers and assert 0 CSV-to-Markdown drift across all 6 CSVs and 5 Markdown documents without regenerating PNGs; pass `-B` to avoid mutating tracked bytecode).
- Update `results/*.csv`, `charts/*.png`, and `reports/*.md` together whenever adding a new deterministic variant so every reported table matches CSV outputs verbatim.

## Verification

- Run `<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B <repo-root>/field-documentation/optimization-experiments/scripts/run_offline_optimization.py --verify-stats --audit-reports`.
- Run `<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B <repo-root>/field-documentation/optimization-experiments/scripts/run_raw_ldpl_calibration_ablation.py --verify-stats --audit-reports`.
- Run `python3 <repo-root>/field-documentation/scripts/verify_field_docs.py` (must report `0` broken links, `0` byte-limit breaches, `0` orphan CSV/PNG/JPG assets, and `0` isolation breaches).

## Child DOX Index

- None. Subdirectories `scripts/`, `results/`, `reports/`, and `charts/` are owned directly by this contract.
