# Campaign 02 — Revised Setup v2 DOX (`ACTIVE THESIS CAMPAIGN`)

## Purpose

- Govern the active Pre-Machining UHF RFID empirical campaign (`2 Dec 2026+`) implementing the advisor-approved revised tripod geometry (`L = 3.000 m`, `z_ant = 1.45 m`, `30°` downtilt, `Mode 8 / Miller-8 / Gen2 S0 / phase_angle ON / +30.0 dBm`, `TAG #05` flat `+Z` atop a real steel *part*: `Stage 1 z_tag ≈ 0.30 m / Δh = 1.15 m`, `Stage 2 Day 1 z_tag ≈ 0.20 m / Δh = 1.25 m`, `Stage 2 Day 2 z_tag ≈ 0.25 m / Δh = 1.20 m`) across `Stage 1` validation (`PASSED`) and `Stage 2` 1D 3D-LDPL + 2D `U01–U09` evaluation (`Day 1 Archived 4 Dec 2026` & `Day 2 Archived 7 Dec 2026`; `120` full-resolution `.jpg` site photos archived and cataloged; `FR-01..FR-11` pending; periodic movement test cancelled `8 Dec 2026`).

## Ownership

- `README.md` — active campaign hub, stage checklist, locked physical/RF profile, protocol links, dataset catalog, and chart index
- `protocol/` — setup specification and field execution SOP:
  - `protocol/setup-design-spec.md` — hardware geometry, 3D slant distances (`F1.00–F3.50`), and `U01–U09` safe-zone grid specification
  - `protocol/measurement-sop/` — 6-step solo surveying (`Bosch GLM 40 + tape measure`), floor-marking, alignment, and pre-test verification SOP (`AGENTS.md`, `README.md`, `8` step schematics in `images/`)
- `reports/` — modular empirical reports (`reports/README.md` + `stage1-validation-20261202-20261203/` + `stage2-1d-ldpl/` Day 1 & Day 2 + `stage2-2d-evaluation/` Day 2 `U01–U09`)
- `datasets/` — immutable PostgreSQL CSV exports for Setup v2 (`6` `Stage 1` + `3` `Stage 2 Day 1` + `3` `Stage 2 Day 2` = `12` total)
- `charts/` — Setup v2 blueprint & analytical PNG charts (`8` main summary PNGs + `stage1-steps/` `18` PNGs + `stage1-analytics/` `6 + 18` PNGs + `stage2-day1/` `17 + 9 + 5 + 33` PNGs + `stage2-day2/` `13 + 9 + 9 + 52` PNGs)
- `photos/` — Setup v2 physical site photography (`photos/README.md`, `120` full-resolution `.jpg` files across `1–7 Dec 2026` cataloged in modular per-stage `.md` files; gitignored via `.gitignore`)

## Local Contracts

- **Locked Hardware & RF Configuration (`Stage 1 PASSED`, `2–3 Dec 2026`)**:
  - Antenna triangle (`L = 3.000 m`): `A2 ↔ A1 = 3.0087 m`, `A2 ↔ A3 = 3.000 m`, `A1 ↔ A3 = 4.241 m` (`-2 mm` vs. nominal `4.243 m`), clear of yellow floor borders by `74.2 cm` West / `~61.7 cm` North (`≥ 55 cm`).
  - Elevation & cabling: `z_ant = 1.45 m`, `30°` downtilt, Ant-RC05 (`5 dBi` RHCP, `80° H / 70° E`); URA4 on the floor under `A2` with verified 1:1 coax (`5 m` Port 1/3, `3 m` Port 2).
  - Locked URA4 RF profile: `freq_mode = 8` (`902–928 MHz`), `Miller-8` (`rf_link = 0`), `Gen2 Session S0` (`target = 0`, `tagFocus = false`), `+30.0 dBm`, `phase_angle = ON` (`0–359°`). Retained for Stage 2 research continuity because URA4 SDK `0x3F` (`63`) empirically emitted `923.75–924.75 MHz` (blinding `P1/P2`); transparently documented as a pre-production limitation requiring **KEPMEN KOMINFO No. 260 Tahun 2024** (`920–923 MHz`, `≤ 26.02 dBm` EIRP) compliance before production.
  - Target placement & Stage 2 Day-1 locked discipline (`4 Dec 2026`): `TAG #05` (`E280689400004035E34544F1`) flat `+Z` upward atop the active Stage 2 steel *part* (`z_tag ≈ 0.20 m`, `Δh = 1.25 m`, `30°` boresight at `2.165 m`; `Stage 1` used `0.30 m` / `1.15 m`) with its **broad `86 mm` side locked facing `A2` (`-45°` bisector)** across both `A1` (`14:04–14:43`) and `A2` (`16:19–16:41`) calibrations (with only `A3` experiencing unaligned ad-hoc yaw prior to the formal `16:04` `T05` 3-port parity lock `618/641/620` -> `803/803/803`). Remove steel hand pallet mover outside the observation bay before clean windows; never detach `EL-UHF-MT05` from the steel *part*; expel `TAG #10` (`E280689400004035E344D0F1`) outside the bay.
  - Confirmed safe-zone insets & floor marking: all `33` 1D marks (`F1.00–F3.50`, `A1` left / `A3` right of hypotenuse) and outer corners (`T01/T03/T07/T09`) completed `3–4 Dec 2026`; `U01` stabilizes at `T01' = 1.50 m A2` (`1.761, 5.239`, provisional `A2Cal E = 0.29 m` vs. `FS 0.49 m`) and `U03` `~10–15 cm` inward.
  - Validated Day-1 calibrations (`4 Dec 2026`, `A2`-facing, `z_tag ≈ 0.20 m / Δh = 1.25 m`): **`A1` (`Port 1`, `11` pts, `VALID_LOCKED`)**: `ALL_11 RSSI₀ = -74.68 dBm, n₁ = 0.823, R² = 0.7048, RMSE = 0.620 dB` (`CORE_6`: `-74.80 / 0.816 / 0.8145 / 0.489 dB`); **`A2` (`Port 2`, `6` pts, `VALID_LOCKED`)**: `RSSI₀ = -71.94 dBm, n₂ = 1.021, R² = 0.8346, RMSE = 0.493 dB`.
  - Archived Day-2 execution (`7 Dec 2026`, replacement steel *part* `z_tag ≈ 0.25 m / Δh = 1.20 m`, `100%` `frequency_mhz` across `50` FHSS channels `902.750–927.250 MHz`, `99.95%` `phase_angle`, verified PostgreSQL `18.6` backup `backup_traceability_20261207_075610_manual.dump` `63 MB` / `467,093` rows): **`A3` 1D** passed near-to-mid `4-pt (1.00–2.50 m)` (`RSSI₀ = -68.82 dBm, n₃ = 1.733, R² = 0.9674, RMSE = 0.296 dB`) but failed full `6-pt (1.00–3.50 m)` (`RSSI₀ = -72.66 dBm, n₃ = 0.386, R² = 0.1235, RMSE = 1.321 dB`) due to constructive metallic rebound at `3.00–3.50 m`; **`A2` 2-pt check** dropped monotonically `-2.01 dB` (`-73.85 → -75.86 dBm`, `P3 > P1 > P2` at `3.00 m`); **`U01–U09` 2D grid** (`9/9` 3-port reads, per-point yaw adjustments at `U07/U06/U03/U02/U04`) archived offline (`A2Cal MAE = 1.288 m`, `Per-Anchor 4-pt = 1.455 m`, `1-Arah = 1.198 m`, `Backscatter = 1.183 m`, `A3 6-pt = 8.077 m` divergence; `traceability-inference-server` runtime bundle unchanged). Pending items: `FR-01..FR-11` and `.jpg` photo upload (periodic movement test formally cancelled by author decision `8 Dec 2026`).
- **Live PostgreSQL Telemetry Contract**:
  - Query container `traceability-postgres` (`psql -U traceability -d traceability`), table `rfid_raw_observations`.
  - Filter strictly on `received_at` (or `source_timestamp`) and `epc = 'E280689400004035E34544F1'`. Never reference non-existent column `observed_at`.
  - Use `<external-workspace>/repository/traceability-inference-server/.venv/bin/python` for empirical Python analysis (`numpy`, `matplotlib`).
- **Stage 2 Acceptance Gates & Reporting**:
  - **1D 3D-LDPL (`stage2-1d-ldpl/`)**: Phased protocol — execute `6` core distances first (`1.00, 1.50, 2.00, 2.50, 3.00, 3.50 m`, `60–90 s`/pt), then complete remaining `5` infill (`0.25 m`) points up to `11` points if workshop time permits; `≥ 100` samples/pt, Truncated Mean ($\alpha = 0.20$), 3D slant distance $d_{\text{3D}} = \sqrt{d_{xy}^2 + \Delta h^2}$, flag points with `> 50%` read-rate dropout for left-censoring sensitivity analysis, passing OLS fit target $R^2 \ge 0.85$ and $n_i \ge 1.1$.
  - **2D Grid Evaluation (`stage2-2d-evaluation/`)**: Keep **LDPL + LLS** canonical; execute within **`0–1 calendar day`** of 1D LDPL (`U01–U09` independent from calibration coordinates, `2.5–3 min`/pt, plus latency, `FR-01..FR-11`, and post-grid uncontrolled-yaw `0°/45°/90°/135°`, `+10 cm` height offset, and `±30°` off-azimuth mini-tests; periodic movement test cancelled `8 Dec 2026`). Report Euclidean error $e_k$, MAE, RMSE, and repeatability ($s_x, s_y, s_{xy}$) vs. raw-RSSI LLS, dual free-space baselines (two-way backscatter $\gamma = 4.0$ and one-way $n = 2.0$), inside/outside convex-hull breakdown, and 3D-to-2D clamping rate.
- **Strict Isolation**: Inherit [`../../AGENTS.md`](../../AGENTS.md). Never link to `../01-baseline-v1/datasets/` or `../../office-experiments/`.

## Work Guidance

- Before executing any Stage 2 measurement, verify `rfid_raw_observations` live ingestion on `TAG #05` across Ports 1, 2, and 3, confirm non-null `frequency_mhz` alongside `phase_angle`, and confirm zero `TAG #10` interference.
- Store step-by-step schematics and separated single-topic analytical chart bundles inside dedicated subfolders under `charts/` (e.g., `charts/stage1-steps/`, `charts/stage1-analytics/`, `charts/stage2-day1/`, `charts/stage2-day2/`) so top-level `charts/` stays uncluttered.

## Verification

- Run `python3 <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/scripts/verify_field_docs.py` after adding any Stage 2 report, CSV, chart, or photo.

## Child DOX Index

- [`protocol/measurement-sop/AGENTS.md`](protocol/measurement-sop/AGENTS.md) — 6-step solo surveying (`Bosch GLM 40 + tape measure`), floor marking, 1D ray marking, tripod/downtilt alignment, and pre-test verification SOP (`8` illustrations)
- Subdirectories `reports/`, `datasets/`, `charts/`, `photos/`, and `protocol/setup-design-spec.md` are owned directly by this contract.
