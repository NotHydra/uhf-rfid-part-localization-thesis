# Campaign 02 — Revised Setup v2 DOX (`ACTIVE THESIS CAMPAIGN`)

## Purpose

- Govern the active Pre-Machining UHF RFID empirical campaign (`2 Dec 2026+`) implementing the advisor-approved revised tripod geometry (`L = 3.000 m`, `z_ant = 1.45 m`, `30°` downtilt, `Mode 8 / Miller-8 / Gen2 S0 / phase_angle ON / +30.0 dBm`, `TAG #05` flat `+Z` atop a real steel *part* at `z_tag ≈ 0.30 m`, `Δh = 1.15 m`) across `Stage 1` validation (`PASSED`) and `Stage 2` 1D 3D-LDPL calibration + 2D `U01–U09` evaluation (`PENDING`).

## Ownership

- `README.md` — active campaign hub, stage checklist, locked physical/RF profile, protocol links, dataset catalog, and chart index
- `protocol/` — setup specification and field execution SOP:
  - `protocol/setup-design-spec.md` — hardware geometry, 3D slant distances (`F1.00–F3.50`), and `U01–U09` safe-zone grid specification
  - `protocol/measurement-sop/` — 6-step solo surveying (`Bosch GLM 40 + tape measure`), floor-marking, alignment, and pre-test verification SOP (`AGENTS.md`, `README.md`, 8 step schematics in `images/`)
- `reports/` — modular empirical reports (`reports/README.md` + `stage1-validation-20261202-20261203/` + planned `stage2-1d-ldpl/` and `stage2-2d-evaluation/`)
- `datasets/` — immutable PostgreSQL CSV exports for Setup v2 (`Stage 1` 6 CSVs + upcoming `Stage 2` CSVs)
- `charts/` — Setup v2 blueprint & analytical PNG charts (`stage1-steps/` holds the 18 chronological step schematics)
- `photos/` — Setup v2 physical site photography (`photos/README.md` placeholder until Stage 2 photos are added)

## Local Contracts

- **Locked Hardware & RF Configuration (`Stage 1 PASSED`, `2–3 Dec 2026`)**:
  - Antenna triangle (`L = 3.000 m`): `A2 ↔ A1 = 3.0087 m`, `A2 ↔ A3 = 3.000 m`, `A1 ↔ A3 = 4.241 m` (`-2 mm` vs. nominal `4.243 m`), clear of yellow floor borders by `74.2 cm` West / `~61.7 cm` North (`≥ 55 cm`).
  - Elevation & cabling: `z_ant = 1.45 m`, `30°` downtilt, Ant-RC05 (`5 dBi` RHCP, `80° H / 70° E`); URA4 on the floor under `A2` with verified 1:1 coax (`5 m` Port 1/3, `3 m` Port 2).
  - Locked URA4 RF profile: `freq_mode = 8` (`902–928 MHz`), `Miller-8` (`rf_link = 0`), `Gen2 Session S0` (`target = 0`, `tagFocus = false`), `+30.0 dBm`, `phase_angle = ON` (`0–359°`).
  - Target placement discipline: `TAG #05` (`E280689400004035E34544F1`) flat `+Z` upward atop the real steel *part* (`z_tag ≈ 0.30 m`, `Δh = 1.15 m`), broad `86 mm` side facing North (`+Y`, the `13.00 m` yellow edge from `(0.00, 7.00)` toward `(13.00, 7.00)`) as `Yaw 0°`. `TAG #10` (`E280689400004035E344D0F1`) purged from the bay.
  - Confirmed `Stage 1` corner inset adjustment: `U01` stabilizes `~20–25 cm` inward and `U03` `~10–15 cm` inward (`~0.55–0.60 m` effective inset).
- **Live PostgreSQL Telemetry Contract**:
  - Query container `traceability-postgres` (`psql -U traceability -d traceability`), table `rfid_raw_observations`.
  - Filter strictly on `received_at` (or `source_timestamp`) and `epc = 'E280689400004035E34544F1'`. Never reference non-existent column `observed_at`.
  - Use `<external-workspace>/repository/traceability-inference-server/.venv/bin/python` for empirical Python analysis (`numpy`, `matplotlib`).
- **Stage 2 Acceptance Gates & Reporting**:
  - **1D 3D-LDPL (`stage2-1d-ldpl/`)**: Minimum `6` core distances per antenna (`1.00, 1.50, 2.00, 2.50, 3.00, 3.50 m`, `60–90 s`/pt, optional `0.25 m` infill), `≥ 100` samples/pt, Truncated Mean ($\alpha = 0.20$), 3D slant distance $d_{\text{3D}} = \sqrt{d_{xy}^2 + \Delta h^2}$, passing OLS fit target $R^2 \ge 0.85$ and $n_i \ge 1.1$.
  - **2D Grid Evaluation (`stage2-2d-evaluation/`)**: Execute within **`0–1 calendar day`** of 1D LDPL (`U01–U09`, `2.5–3 min`/pt, plus static hold, periodic movement, latency, and `FR-01..FR-11` checks). Report Euclidean error $e_k$, MAE, RMSE, and repeatability ($s_x, s_y, s_{xy}$) vs. raw-RSSI LLS and free-space baselines.
- **Strict Isolation**: Inherit [`../../AGENTS.md`](../../AGENTS.md). Never link to `../01-baseline-v1/datasets/` or `../../office-experiments/`.

## Work Guidance

- Before executing any Stage 2 measurement, verify `rfid_raw_observations` live ingestion on `TAG #05` across Ports 1, 2, and 3 and confirm zero `TAG #10` interference.
- Store step-by-step schematics inside dedicated subfolders under `charts/` (e.g., `charts/stage1-steps/`, `charts/stage2-steps/`) so top-level `charts/` stays uncluttered.

## Verification

- Run `python3 <external-workspace>/field-documentation/scripts/verify_field_docs.py` after adding any Stage 2 report, CSV, chart, or photo.

## Child DOX Index

- [`protocol/measurement-sop/AGENTS.md`](protocol/measurement-sop/AGENTS.md) — 6-step solo surveying (`Bosch GLM 40 + tape measure`), floor marking, 1D ray marking, tripod/downtilt alignment, and pre-test verification SOP (`8` illustrations)
- Subdirectories `reports/`, `datasets/`, `charts/`, `photos/`, and `protocol/setup-design-spec.md` are owned directly by this contract.
