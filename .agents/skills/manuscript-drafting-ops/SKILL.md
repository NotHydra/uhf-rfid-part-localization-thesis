---
name: manuscript-drafting-ops
description: >-
  Operational runbook and standards for drafting modular Tugas Akhir manuscript sections (Proposal
  Bab I–III with 19 subchapters and 30 sub-subchapters, plus Final TA Report Bab IV–V and Lampiran),
  enforcing academic Indonesian prose style, auditing advisor coaching transcripts against manuscript
  claims, and executing automated integrity verifications (verify_manuscript.py) for the Tugas Akhir project.
---

# Manuscript Drafting & Verification Runbook (`manuscript-drafting-ops`)

## Governing Prerequisites

Before executing any workflow in this skill, read:
- [Root Authority](../../../AGENTS.md#core-contract) & [Git Governance](../../../AGENTS.md#git-governance)
- [Local Agent Operations](../../AGENTS.md)
- [Thesis DOX Contract](../../../thesis/AGENTS.md) & [Guide DOX Contract](../../../guide/AGENTS.md)
- Modular Manuscript Rules:
  - [`manuscript-prose-and-terminology.md`](../../rules/manuscript-prose-and-terminology.md)
  - [`manuscript-math-and-citations.md`](../../rules/manuscript-math-and-citations.md)
  - [`manuscript-visuals-and-tables.md`](../../rules/manuscript-visuals-and-tables.md)
  - [`thesis-field-evidence-scope.md`](../../rules/thesis-field-evidence-scope.md)
- [Thesis Empirical Package DOX (`field-documentation/thesis/` Only)](../../../field-documentation/thesis/AGENTS.md)

---

## 1. Modular Thesis Manuscript Architecture (`thesis/manuscript/`)

The undergraduate thesis manuscript in `thesis/manuscript/` covers both the Seminar Proposal (Bab I–III) and the Final TA Report (Bab I–V, Lampiran, and Riwayat Penulis). Tracked files comprise front matter, chapter navigation indices, `26` parent subchapter files (`1.1`–`5.2`), `49` standalone flat sub-subchapter files (`X.Y.Z_*.md`, preserving uniform `../assets/images/...` paths), `DAFTAR_PUSTAKA.md`, `LAMPIRAN.md`, and `RIWAYAT_PENULIS.md` (`93` Markdown files total). The `14` split parent files (`1.6`, `2.2`–`2.6`, `3.3`–`3.5`, `4.1`–`4.5`) hold pure introductory prose while `BAB_1.md`–`BAB_5.md` and `DAFTAR_ISI.md` provide full navigation links:

| Group | Files in `thesis/manuscript/` | Scope & Responsibility |
| :--- | :--- | :--- |
| **Front Matter & Indices** | `PERNYATAAN_ORISINALITAS.md`, `PERNYATAAN_PUBLIKASI.md`, `LEMBAR_PENGESAHAN.md`, `KATA_PENGANTAR.md`, `ABSTRAK.md`, `ABSTRACT.md`, `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, `DAFTAR_NOTASI.md` | Endorsement (`Balikpapan, Desember 2026`), Indonesian & English abstracts, and master lists of contents, figures, tables, and mathematical symbols |
| **Chapter Indices** | `BAB_1.md`, `BAB_2.md`, `BAB_3.md`, `BAB_4.md`, `BAB_5.md` | Chapter entrypoints linking all parent subchapters and nested sub-subchapters |
| **Bab I (`8 + 2` files)** | `1.1_Latar_Belakang.md` – `1.8_Mitra.md`, plus `1.6.1`–`1.6.2` | Background, problem formulation, objectives, project boundaries, urgency, industrial/academic relevance (`1.6.1`–`1.6.2`), research framework, and PT Komatsu Remanufacturing Asia profile |
| **Bab II (`6 + 17` files)** | `2.1_Penelitian_Terdahulu.md` – `2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`, plus `2.2.1`–`2.6.3` | Prior research (`Tabel 2.1`), UHF RFID, dBm conversion & hardware (`2.2.1`–`2.2.5`, `Gambar 2.1`–`2.5`, `Tabel 2.2`–`2.4`, Equation `(2.1)`), IoT integration (`2.3.1`, `Gambar 2.6`), Pre-Machining environment & *part-associated tag carrier* (`2.4.1`–`2.4.2`, `Gambar 2.7`), Friis $1/d^4$ + LDPL + LLS trilateration (`2.5.1`–`2.5.6`, `Gambar 2.8`–`2.10`, Equations `(2.2)`–`(2.8)`), and black-box/evaluation metrics (`2.6.1`–`2.6.3`, Equations `(2.9)`–`(2.12)`) |
| **Bab III (`5 + 11` files)** | `3.1_Garis_Besar_Proyek.md` – `3.5_Sumber_Daya.md`, plus `3.3.1`–`3.5.3` | Project overview, flowcharts (`Gambar 3.1`), `FR-01..FR-07`, black-box design matrix (`Tabel 3.1`–`3.3`), & 3D-LDPL / `U01–U09` procedures (`3.3.1`–`3.3.3`), architecture, physical layout ($13{,}00\text{ m} \times 7{,}00\text{ m}$, $L = 3{,}00\text{ m}$ Setup v2 tripod antenna triangle), schema, API, and web UI (`3.4.1`–`3.4.5`, `Gambar 3.2`–`3.7`), and resources (`3.5.1`–`3.5.3`, `Tabel 3.4`–`3.5`) |
| **Bab IV (`5 + 19` files)** | `4.1_Implementasi_dan_Verifikasi_Fungsional_Sistem.md` – `4.5_Pembahasan_Hasil_Proyek.md`, plus `4.1.1`–`4.5.4` | Realization & `BB-01`–`BB-23` black-box verification (`4.1.1`–`4.1.3`), theoretical Friis $1/d^4$ + 1D 3D-LDPL calibration (`4.2.1`–`4.2.5`), 2D `U01`–`U09` accuracy, precision & availability (`4.3.1`–`4.3.4`), final model, Equations `(4.1)`–`(4.3)`, & UI re-inference (`4.4.1`–`4.4.3`), and discussion (`4.5.1`–`4.5.4`) across `Tabel 4.1`–`4.15` and `Gambar 4.1`–`4.32` |
| **Bab V (`2` files)** | `5.1_Kesimpulan.md`, `5.2_Rekomendasi.md` | Conclusions answering all 3 problem statements and recommendations for future work |
| **Back Matter** | `DAFTAR_PUSTAKA.md`, `LAMPIRAN.md`, `RIWAYAT_PENULIS.md` | Alphabetical ITK Harvard bibliography (37 entries, 100% 1:1 bidirectional parity), algorithmic pseudocode + repository appendix (`Lampiran 1`–`4`), and author biography |

### Standard Editing & Synchronization Sequence
1. **Edit Modular Sections First**: Apply all prose, mathematical, visual, or citation edits directly to the owning subchapter (`X.Y_*.md`) or sub-subchapter (`X.Y.Z_*.md`) files.
2. **Synchronize Front Matter & Lists**: Update `ABSTRAK.md`, `ABSTRACT.md`, `BAB_1.md`–`BAB_5.md`, `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, `DAFTAR_NOTASI.md`, and `DAFTAR_PUSTAKA.md` whenever headings, captions, symbols, or citations change.
3. **Run Automated Verification**:
   ```bash
   python3 .agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py
   git diff --check
   ```

### Empirical Field-Data Source Rule (`field-documentation/thesis/` Only)

Whenever drafting, updating, or auditing Bab IV, Bab V, Lampiran, presentations, or correspondence using empirical field results from `field-documentation/`, consume **strictly and exclusively** the verified data, calculations, CSV tables (`results/`), modular reports (`reports/`), charts (`charts/`), and system UI screenshots (`charts/system-ui/`) inside `field-documentation/thesis/`. Never extract, compute from, or cite materials in `campaigns/`, `optimization-experiments/`, `briefings/`, `field-instructor-report/`, or `office-experiments/` directly for TA deliverables.

---

## 2. Native Equation (OMML / StarMath) & Submission Document Standards

When generating or updating binary submission documents (`ODT` / `DOCX`) upon explicit user request:

1. **Mermaid Diagram Rasterization Pre-Pass**:
   - Render all Mermaid diagrams in `thesis/manuscript/` into high-resolution PNG files (`thesis/assets/images/`, minimum width `1800px`, scale `2` or `3`) using `@mermaid-js/mermaid-cli` (`mmdc`).
   - Keep fenced `mermaid` blocks intact in the tracked Markdown source files.

2. **Native Editable Equations (Zero Raw LaTeX / Zero Raster Equations)**:
   - Every inline math expression (`$...$`) and display equation (`$$...$$`) must convert into native **Office Math Markup Language (OMML)** in `.docx` and native **StarMath / MathML** in `.odt`.

3. **Typography & Page Layout Compliance (ITK 2025 Guide)**:
   - Font family: `Times New Roman`, 12 pt body text, 14 pt chapter titles (`BAB I`, `BAB II`, `BAB III`), 10 pt table cells and captions.
   - Line spacing: `1.5` lines for body paragraphs; `1.0` (single spacing) for `ABSTRAK`, `ABSTRACT`, table contents, figure/table captions, and bibliography entries.

---

## 3. Stage 8 Coaching & Defense Transcript Audit Matrix

When auditing the thesis manuscript against newly curated academic advisor coaching or defense examination transcripts from `../kra-traceability-workspace/information/`:

1. Extract every concrete advisor directive, examiner question, or scope ruling from the curated transcript record.
2. Classify each item against the current modular manuscript files (`19` subchapters + `30` sub-subchapters in Bab I–III, plus any drafted Bab IV–V sections) using the **Four-Status Manuscript Audit Matrix**:
   - **`ALIGNED`**: Manuscript prose, equations, tables, and diagrams already satisfy the directive completely.
   - **`PARTIAL`**: Addressed in one subchapter (e.g., Bab III) but missing corresponding synchronization in another section (e.g., `1.4_Batasan_Proyek.md` or `ABSTRAK.md`).
   - **`CONFLICTING`**: Manuscript text contradicts the advisor's ruling and requires immediate remediation.
   - **`MISSING`**: Directive is not yet reflected in the manuscript and must be drafted into the owning subchapter.
3. Verify that all locked advisor rulings remain intact:
   - **Title & Scope**: Locked Indonesian title naming `PT Komatsu Remanufacturing Asia`, `Trilaterasi`, and `Model Log-Distance Path Loss`; zero Machine Learning in thesis scope; zero passive reference tags; CDF metric excluded.
   - **Physical Layout & Hardware**: $13{,}00\text{ m} \times 7{,}00\text{ m}$ ($91{,}00\text{ m}^2$) Pre-Machining open workshop bay; 3 directional Ant-RC05 antennas (5 dBi RHCP) on portable tripods inset $\ge 0{,}50\text{ m}$ inside northwestern floor borders ($L = 3{,}00\text{ m}$ at $(0{,}70, 3{,}30)$, $(0{,}70, 6{,}30)$, $(3{,}70, 6{,}30)$, $z_{\text{ant}} = 1{,}45\text{ m}$, $30^\circ$ downtilt) connected to Chainway URA4 running Android 13 (on floor under `A2`) via $5{,}00\text{ m}$ coaxial cables (Ports 1 & 3) and a $3{,}00\text{ m}$ coaxial cable (Port 2), evaluating `9` test points `U01–U09` ($3 \times 3$ grid, $g = 1{,}10\text{ m}$).
   - **Mathematical Attribution**: Jo and Kim (2018) owns the linearized matrix $\mathbf{A}\mathbf{p} = \mathbf{b}$ and LLS normal equation; Stefanoni et al. (2025) owns the nonlinear residual cost function $f(\hat{x},\hat{y})$; Olawoye and Gross (2026), Wang et al. (2019), and Jing et al. (2019) back the $\chi^2$ calibration-noise threshold $\epsilon_{\max} = 2{,}26\text{ m}$ ($\text{df} = 1$, $\alpha = 0{,}001$); Tran and Ryoo (2025) backs Pythagorean 3D slant-to-2D projection.
   - **Tag Carrier**: *part-associated tag carrier* (plain italics, yellow-bordered laminated card attached with wire tie); EPCglobal Gen2 DFSA Q-algorithm anti-collision remains architectural background only.

---

## 4. Automated Integrity Verification (`scripts/verify_manuscript.py`)

Always run `python3 .agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py` before closing out any edit in `2026-tugas-akhir`. The verifier enforces:

1. **Control Character & Banned Diction Check**: Scans `thesis/manuscript/*.md` for illegal control characters, banned informal/colloquial words, raw English database status enums (`CURRENT`, `STALE`, `UNOBSERVED`), and Bab II strict diction rules across both `2.X_*.md` and `2.X.Y_*.md`.
2. **Modular Structure Check (`19 + 30` Bab I–III Files + Optional Bab IV–V)**: Verifies all 8 Bab I subchapters (`+ 2` sub-subchapters), 6 Bab II subchapters (`+ 17` sub-subchapters), 5 Bab III subchapters (`+ 11` sub-subchapters), chapter indices, front matter, `DAFTAR_PUSTAKA.md`, and `thesis/AGENTS.md` (and automatically includes any future Bab IV–V/Lampiran files in all quality checks).
3. **1:1 Bidirectional Citation Parity & Single-Source Invariant**: Verifies that every in-text citation matches `DAFTAR_PUSTAKA.md`, zero orphaned bibliography entries exist, author conjunctions use `dan` (never `and`), and zero multi-source semicolon citations appear in prose.
4. **Mermaid Cleanliness, Caption Parity & Heading Parity**: Validates Mermaid sequence diagram syntax, exact caption parity between `DAFTAR_GAMBAR.md`/`DAFTAR_TABEL.md` and every `**Gambar X.Y.**`/`**Tabel X.Y.**` caption, and exact title parity between `DAFTAR_ISI.md`/`BAB_1.md`–`BAB_5.md` links and the heading of each target section file (emphasis markers and dashes normalized).
5. **Gapless Numbering, Visual Introduction & Provenance**: Verifies gapless ascending `Gambar 2.1`–`4.32` and `Tabel 2.1`–`4.15` numbering in reading order, confirms every visual is introduced by its explicit identifier in preceding prose with zero vague pointers (`gambar di bawah`, `tabel berikut`, and similar), checks that every active image in `thesis/assets/images/` (outside `archive/`) is referenced, and requires each `gambar-4.*` asset to be byte-identical to a source under `field-documentation/thesis/` or `thesis/black-box-testing/`.
6. **Zero Narrative Semicolons, Mid-Sentence Colons & Parenthetical Prose Asides**: Rejects semicolons, mid-sentence explanatory colons, and disallowed parenthetical prose asides (quantitative breakdowns, ranges, metric comparisons, lists, explanatory clauses, parenthetical section/equation references, and numeric/relational values) across all running manuscript prose, preserving ITK Harvard citations, equation numbers, official acronyms, compact math symbols/SI units/power-law notations (`($D$)`, `($\lambda$)`, `($\text{mW}$)`, `($1/d^2$)`, `($1/d^4$)`), and first-mention italicized foreign-term glosses.
7. **DOX, Rule & Skill Size (< 24,000 B), Frontmatter & Link Integrity**: Verifies that every `AGENTS.md`, `.agents/rules/*.md`, and `.agents/skills/*/SKILL.md` in `2026-tugas-akhir` is strictly under **24,000 bytes**, has valid YAML frontmatter, and has 0 broken relative Markdown/image links across DOX, `README.md`, `.agents/`, and `thesis/manuscript/`.
