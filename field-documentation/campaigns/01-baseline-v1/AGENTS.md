# Campaign 01 — Baseline Setup v1 DOX (`SUPERSEDED / DIAGNOSTIC`)

## Purpose

- Archive the initial Pre-Machining physical baseline (`16–27 November 2026`: `L = 3.40 m`, `z_ant = 0.60 m`, `0°` flat elevation, Gen2 S1, calibration bundle `CALIB-PREMACHINING-FIELD-20261117`) and its 2D diagnostic audits (`24 Nov` and `27 Nov 2026`) that motivated the revised Setup v2 geometry.

## Ownership

- `README.md` — complete v1 campaign hub, hardware profile, report index, 16-CSV dataset catalog, 18-chart catalog, 49-photo matrix, and v1 OLS summary table
- `reports/` — modular Markdown reports:
  - `reports/README.md` — v1 report hub
  - `reports/1d-calibration-a1/`, `reports/1d-calibration-a2/`, `reports/1d-calibration-a3/` — initial 1D LDPL calibrations (`16–17 Nov 2026`)
  - `reports/2d-diagnostic-20261124/` — port-swap audit, ingress OOM audit, and first `3×3` diagnostic baseline (`24 Nov 2026`)
  - `reports/2d-diagnostic-20261127/` — tripod elevation diagnostic (`TAG #04`) and `TAG #05` steel-part safety-net run (`27 Nov 2026`)
- `datasets/` — 16 PostgreSQL CSV exports (`16–27 Nov 2026`; partner part identifiers in `hist_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv` are anonymized as `PART-V1-01`..`PART-V1-05`)
- `charts/` — 18 analytical PNG figures (`12` 1D calibration charts + `6` 2D diagnostic charts)
- `photos/` — `49` curated site setup, marking, and calibration JPG photos (`16–17 Nov 2026`) plus `19` full-resolution Pre-Machining 2D diagnostic JPG photos (`24 Nov 2026`, cataloged in `photos/diag-20261124-20261126.md`); all `.jpg` files are kept local-only via `.gitignore`

## Local Contracts

- **Superseded Status Guardrail**:
  - This entire campaign is **`SUPERSEDED / DIAGNOSTIC BASELINE`** following advisor consultation (`26–27 Nov 2026`) and `Stage 1` validation of [`../02-revised-v2/`](../02-revised-v2/AGENTS.md).
  - Never present `1d-calibration-a1..a3/` parameters (`n₁ = 0.788`, `n₂ = 0.219`, `n₃ = 0.315`) as final thesis calibration models for Setup v2, and never merge CSVs from `datasets/` into [`../02-revised-v2/datasets/`](../02-revised-v2/datasets/).
- **Immutability**: Treat this campaign directory as a frozen historical archive. Do not alter raw CSV rows, delete diagnostic evidence, or overwrite v1 charts/photos.
- **Link & Size Discipline**: Inherit [`../../AGENTS.md`](../../AGENTS.md). Relative links from `reports/<slug>/*.md` point strictly to intra-repository artifacts (`../../datasets/`, `../../charts/`, `../../photos/`); cite external application or inference source filenames as inline code spans.

## Work Guidance

- Cite `2d-diagnostic-20261124/` and `2d-diagnostic-20261127/` only as empirical diagnostic justification explaining why `L = 3.40 m / z_ant = 0.60 m` suffered flat path-loss exponents (`n₂ = 0.219`, `n₃ = 0.315`), metal self-shadowing, and `4/9` 3-port blind spots.

## Verification

- Covered by `python3 field-documentation/scripts/verify_field_docs.py`.

## Child DOX Index

- None. `reports/`, `datasets/`, `charts/`, and `photos/` are owned directly by this contract.
