# SOP Pengukuran & Penandaan Setup Pre-Machining (PROPOSED) — Local DOX

## Purpose

- Govern the provisional 6-step physical surveying, floor-marking (`3,00 m × 3,00 m` area, 2D grid `U01–U09` at `0,40 m` inset / `g = 1,10 m`, and per-antenna 1D LDPL calibration rays `F1.00–F3.50` at `0,25 m` steps, `11` pts/antenna = `33` total), URA4 floor placement beneath `A2`, floor-to-pole cable routing, tripod installation, antenna alignment, and pre-test verification Standard Operating Procedure (`SOP`) and per-step illustrations (`PROPOSED`, `27 Nov 2026`).

## Ownership

- Own all SOP instructions and visual step diagrams inside `field-documentation/sop-pengukuran-setup-proposed/`:
  - `README.md` — complete 6-step surveying, solo `Bosch GLM 40 + single tape measure` triangulation workflow, floor-marking, 1D calibration marking/protocol, alignment, and pre-test verification SOP (`WITA`)
  - `images/step_01_datum_dan_titik_ura4.png` through `images/step_06_posisi_part_tag_dan_isolasi_50cm.png` — 6 dedicated step schematics
  - `images/teknik_solo_glm40_dan_meteran.png` and `images/teknik_solo_grid_3x3_glm40.png` — 2 standalone solo triangulation schematics (`1 Bosch GLM 40` rear-edge default reference + `1 tape measure >= 5 m` + static vertical target box; `A2 → A3` bay-aligned with `≥ 0,55 m` yellow-line clearance)

## Local Contracts

- Read [workspace root AGENTS.md](../../AGENTS.md) and [field-documentation/AGENTS.md](../AGENTS.md) before editing.
- Preserve **`PROPOSED`** provenance: this SOP documents a provisional field setup plan pending empirical Stage 1/Stage 2 validation and does not supersede the `24 Nov 2026` baseline record in [`../README.md`](../README.md) until empirically validated.
- Keep `AGENTS.md` strictly `< 24 KB` and `README.md` strictly `< 26 KB`; verify all relative links (`images/*.png`, `../RANCANGAN-SETUP-REVISI-PROPOSED.md`, `../README.md`) resolve with zero broken links.
- Keep all geometric coordinates, Pythagorean checks (`0,990 m`, `4,243 m`, `3,111 m`, `2,121 m`), 1D calibration points (`F1.00–F3.50`, `0,25 m` spacing, `11` pts/antenna = `33` total), heights (`z_ant = 1,45 m`, `z_tag ≈ 0,30 m`, $\Delta h = 1{,}15\text{ m}$), downtilt angle (`30°`, tolerance `28°–32°`), tripod leg radii (`0,50 m` on `A1/A2`, `0,55 m` on `A3`), floor+pole cable routing (`3 m` Port 2 / `5 m` Port 1 & 3 from URA4 beneath `A2`), and official Ant-RC05 beamwidths (`80° H / 70° E`) strictly synchronized with [`../RANCANGAN-SETUP-REVISI-PROPOSED.md`](../RANCANGAN-SETUP-REVISI-PROPOSED.md).

## Work Guidance

- Regenerate all 6 PNGs whenever antenna spacing `L`, inward offset, `z_ant`, or `z_tag` changes, and inspect every PNG visually before closing the task.

## Verification

- Verify `README.md` and `AGENTS.md` sizes (`< 26 KB` / `< 24 KB`), 0 broken relative Markdown links, exact unrounded Pythagorean closure checks (`0,990 m`, `4,243 m`, `3,111 m`, `2,121 m`) and `d_3D` calibration coordinates, and `git diff --check`.

## Child DOX Index

- None. The `images/` asset folder is owned directly here.
