---
description: Restricts all empirical data, calculations, statistics, charts, UI screenshots, and reports consumed from field-documentation/ for undergraduate thesis (TA) deliverables exclusively to field-documentation/thesis/
trigger: always_on
---

# Thesis Field Evidence Scope Rule (`field-documentation/thesis/` Only)

## 1. Sole Authorized Empirical Source for TA

Whenever any agent accesses `<repo-root>/field-documentation/` for undergraduate thesis (Tugas Akhir / TA) purposes—including drafting or updating `thesis/manuscript/` (Front Matter, Bab I–V, Lampiran, Riwayat Penulis), `thesis/presentations/`, `thesis/submissions/`, `thesis/correspondence/`, or conducting TA data/result verification—the agent **must strictly use data, information, statistical metrics, model parameters, calculations, CSV tables, charts, system UI screenshots, and narrative reports exclusively from `field-documentation/thesis/`**.

Notice the functional/evidence split:
- Functional black-box test verification (`FR-01`–`FR-07`, addressing Rumusan Masalah 1) lives exclusively under `thesis/black-box-testing/`.
- Empirical RF field data, calculations, charts, system UI screenshots, and 1D/2D performance reports sourced from `field-documentation/` (addressing Rumusan Masalah 2–3) live exclusively under `field-documentation/thesis/`.

Authorized TA empirical evidence locations inside `field-documentation/` are strictly limited to:
- [`field-documentation/thesis/AGENTS.md`](../../field-documentation/thesis/AGENTS.md) and [`field-documentation/thesis/README.md`](../../field-documentation/thesis/README.md)
- `field-documentation/thesis/results/*.csv`
- `field-documentation/thesis/reports/*.md`
- `field-documentation/thesis/charts/**/*.png` (`timelines/`, `ldpl-1d/`, `grid-2d-summary/`, `system-ui/`)
- `field-documentation/thesis/photos/*.jpg` and `field-documentation/thesis/photos/README.md` (`7` curated Setup v2 photographs)
- `field-documentation/thesis/scripts/generate_thesis_package.py` (for reproducible audit and verification of the TA package itself)

## 2. Excluded Subdirectories for Direct TA Use

Agents **must never** read, extract, calculate from, cite, copy, or mix facts, metrics, parameters, charts, screenshots, or narrative claims from any other subdirectory under `field-documentation/` into any TA deliverable (`thesis/`):
- `field-documentation/campaigns/` (`01-baseline-v1/` and `02-revised-v2/`)
- `field-documentation/optimization-experiments/`
- `field-documentation/briefings/`
- `field-documentation/field-instructor-report/`
- `field-documentation/office-experiments/` (`NOT_FOR_THESIS` quarantined)

Immutable raw telemetry CSVs in `field-documentation/campaigns/02-revised-v2/datasets/` serve strictly as mechanical inputs to `field-documentation/thesis/scripts/generate_thesis_package.py` and must never be queried, recomputed ad-hoc, or cited directly for TA writing or evaluation outside `field-documentation/thesis/`.

## 3. Mandatory Verification Workflow

1. Before citing any empirical field result or asset in `thesis/`, read `field-documentation/thesis/AGENTS.md`, `field-documentation/thesis/README.md`, and the relevant `field-documentation/thesis/reports/*.md` file(s).
2. Confirm exact numerical values directly against `field-documentation/thesis/results/*.csv` or `field-documentation/thesis/reports/*.md`.
3. Only work inside other `field-documentation/` subdirectories when the user explicitly requests maintenance on those non-TA bundles, and never carry numbers or assets from those bundles back into `thesis/`.
