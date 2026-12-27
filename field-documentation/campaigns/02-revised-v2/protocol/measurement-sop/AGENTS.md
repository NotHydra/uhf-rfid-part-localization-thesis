# Measurement & Marking SOP (`campaigns/02-revised-v2/protocol/measurement-sop/`) — Local DOX

## Purpose

- Govern the 6-step physical surveying, solo `Bosch GLM 40 + single tape measure` floor-marking (`3.00 m × 3.00 m` area, 2D grid `U01–U09` at `0.40 m` nominal inset / `g = 1.10 m`, and per-antenna 1D LDPL calibration rays `F1.00–F3.50` at `0.25 m` steps, `11` pts/antenna = `33` total), URA4 floor placement beneath `A2`, floor-to-pole cable routing, tripod installation, antenna alignment, and pre-test verification SOP and its `8` visual schematics.

## Ownership

- Own all SOP instructions and visual step diagrams inside `campaigns/02-revised-v2/protocol/measurement-sop/`:
  - `README.md` — complete 6-step surveying, solo triangulation workflow, floor-marking, 1D calibration protocol, alignment, Stage 1 pass notes, and Stage 2 sequence (`WITA`)
  - `images/step_01_datum_dan_titik_ura4.png` through `images/step_06_posisi_part_tag_dan_isolasi_50cm.png` — 6 dedicated step schematics
  - `images/teknik_solo_glm40_dan_meteran.png` and `images/teknik_solo_grid_3x3_glm40.png` — 2 standalone solo triangulation schematics

## Local Contracts

- Read [workspace root AGENTS.md](../../../../../AGENTS.md), [field-documentation/AGENTS.md](../../../../AGENTS.md), and [campaigns/02-revised-v2/AGENTS.md](../../AGENTS.md) before editing.
- Keep `AGENTS.md` strictly `< 24 KB` and `README.md` strictly `< 26 KB`; verify all relative links (`images/*.png`, `../setup-design-spec.md`, `../../reports/stage1-validation-20261202-20261203/03-step-schematics-catalog.md`) resolve with zero broken links.
- Keep all geometric coordinates, Pythagorean checks (`0.990 m`, `4.243 m`, `3.111 m`, `2.121 m`), 1D calibration points (`F1.00–F3.50`, all `33` marks physically completed `3–4 Dec 2026`), heights (`z_ant = 1.45 m`; `Stage 1 z_tag ≈ 0.30 m / Δh = 1.15 m`, active `Stage 2 z_tag ≈ 0.20 m / Δh = 1.25 m`), locked `A2`-facing (`-45°` bisector) tag orientation, downtilt angle (`30°`, tolerance `28°–32°`), cable routing (`3 m` Port 2 / `5 m` Port 1 & 3 from URA4 beneath `A2`), and official Ant-RC05 beamwidths (`80° H / 70° E`) strictly synchronized with [`../setup-design-spec.md`](../setup-design-spec.md).

## Work Guidance

- Regenerate affected PNGs in `images/` whenever antenna spacing `L`, inward offset, `z_ant`, or `z_tag` changes, and inspect every PNG visually before closing the task.

## Verification

- Covered by `python3 <home>/Downloads/uhf-rfid-part-localization-thesis/field-documentation/scripts/verify_field_docs.py` and `git -C <home>/Downloads/uhf-rfid-part-localization-thesis diff --check`.

## Child DOX Index

- None. The `images/` asset folder is owned directly here.
