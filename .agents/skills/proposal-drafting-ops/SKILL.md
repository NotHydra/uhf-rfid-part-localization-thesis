---
name: proposal-drafting-ops
description: >-
  Operational runbook and standards for drafting modular proposal subchapters (20 subchapters across
  Bab I, Bab II, and Bab III), enforcing academic Indonesian prose style, auditing advisor coaching
  transcripts against manuscript claims, and executing automated integrity verifications
  (verify_proposal.py) for the Tugas Akhir project.
---

# Proposal Drafting & Verification Runbook (`proposal-drafting-ops`)

## Governing Prerequisites

Before executing any workflow in this skill, read:
- [Root Authority](../../../AGENTS.md#core-contract) & [Git Governance](../../../AGENTS.md#git-governance)
- [Local Agent Operations](../../AGENTS.md)
- [Proposal DOX Contract](../../../proposal/AGENTS.md) & [Guide DOX Contract](../../../guide/AGENTS.md)
- Modular Manuscript Rules:
  - [`manuscript-prose-and-terminology.md`](../../rules/manuscript-prose-and-terminology.md)
  - [`manuscript-math-and-citations.md`](../../rules/manuscript-math-and-citations.md)
  - [`manuscript-visuals-and-tables.md`](../../rules/manuscript-visuals-and-tables.md)

---

## 1. Modular 20-Subchapter Manuscript Architecture

The undergraduate thesis Proposal in `proposal/` is organized into front matter, chapter navigation indices, 20 modular subchapter files, and `DAFTAR_PUSTAKA.md`:

| Group | Files in `proposal/` | Scope & Responsibility |
| :--- | :--- | :--- |
| **Front Matter & Indices** | `LEMBAR_PERSETUJUAN.md`, `KATA_PENGANTAR.md`, `ABSTRAK.md`, `ABSTRACT.md`, `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, `DAFTAR_NOTASI.md` | Endorsement (`Balikpapan, 15 September 2026`), Indonesian & English abstracts, and master lists of contents, figures, tables, and mathematical symbols |
| **Chapter Indices** | `BAB_1.md`, `BAB_2.md`, `BAB_3.md` | Chapter entrypoints linking the modular subchapters |
| **Bab I (8 files)** | `1.1_Latar_Belakang.md` – `1.8_Mitra.md` | Background, problem formulation, objectives, project boundaries, urgency, industrial/academic relevance, research framework, and PT Komatsu Remanufacturing Asia profile |
| **Bab II (6 files)** | `2.1_Penelitian_Terdahulu.md` – `2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md` | Prior research (`Tabel 2.1`), UHF RFID & hardware (`Gambar 2.1`–`2.4`), IoT integration (`Gambar 2.5`), Pre-Machining environment & *part-associated tag carrier* (`Gambar 2.6`–`2.7`), LDPL + LLS trilateration (`Gambar 2.8`, Equations `(2.1)`–`(2.8)`), and evaluation metrics (Equations `(2.9)`–`(2.10)`) |
| **Bab III (6 files)** | `3.1_Garis_Besar_Proyek.md` – `3.6_Rencana_Jadwal.md` | Project overview, flowcharts (`Gambar 3.1`), 3D-LDPL calibration & `U01–U09` testing procedures, architecture & physical layout ($13{,}00\text{ m} \times 7{,}00\text{ m}$, $L = 3{,}00\text{ m}$ Setup v2 tripod antenna triangle, `Gambar 3.2`–`3.7`), software/hardware resources (`Tabel 3.3`–`3.4`), and schedule (`Tabel 3.5`) |
| **Bibliography** | `DAFTAR_PUSTAKA.md` | Alphabetical ITK Harvard bibliography (100% 1:1 bidirectional parity with in-text citations) |

### Standard Editing & Synchronization Sequence
1. **Edit Modular Subchapters First**: Apply all prose, mathematical, visual, or citation edits directly to the owning subchapter files (`1.1_...` through `3.6_...`).
2. **Synchronize Front Matter & Lists**: Update `ABSTRAK.md`, `ABSTRACT.md`, `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, `DAFTAR_NOTASI.md`, and `DAFTAR_PUSTAKA.md` whenever headings, captions, symbols, or citations change.
3. **Run Automated Verification**:
   ```bash
   python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py
   git diff --check
   ```

---

## 2. Native Equation (OMML / StarMath) & Submission Document Standards

When generating or updating binary submission documents (`ODT` / `DOCX`) upon explicit user request:

1. **Mermaid Diagram Rasterization Pre-Pass**:
   - Render all Mermaid diagrams in `proposal/` into high-resolution PNG files (`proposal/images/`, minimum width `1800px`, scale `2` or `3`) using `@mermaid-js/mermaid-cli` (`mmdc`).
   - Keep fenced `mermaid` blocks intact in the tracked Markdown source files.

2. **Native Editable Equations (Zero Raw LaTeX / Zero Raster Equations)**:
   - Every inline math expression (`$...$`) and display equation (`$$...$$`) must convert into native **Office Math Markup Language (OMML)** in `.docx` and native **StarMath / MathML** in `.odt`.

3. **Typography & Page Layout Compliance (ITK 2025 Guide)**:
   - Font family: `Times New Roman`, 12 pt body text, 14 pt chapter titles (`BAB I`, `BAB II`, `BAB III`), 10 pt table cells and captions.
   - Line spacing: `1.5` lines for body paragraphs; `1.0` (single spacing) for `ABSTRAK`, `ABSTRACT`, table contents, figure/table captions, and bibliography entries.

---

## 3. Stage 8 Coaching & Defense Transcript Audit Matrix

When auditing the proposal manuscript against newly curated academic advisor coaching or defense examination transcripts from `../kra-traceability-workspace/information/`:

1. Extract every concrete advisor directive, examiner question, or scope ruling from the curated transcript record.
2. Classify each item against the current 20 modular proposal subchapters using the **Four-Status Manuscript Audit Matrix**:
   - **`ALIGNED`**: Manuscript prose, equations, tables, and diagrams already satisfy the directive completely.
   - **`PARTIAL`**: Addressed in one subchapter (e.g., Bab III) but missing corresponding synchronization in another section (e.g., `1.4_Batasan_Proyek.md` or `ABSTRAK.md`).
   - **`CONFLICTING`**: Manuscript text contradicts the advisor's ruling and requires immediate remediation.
   - **`MISSING`**: Directive is not yet reflected in the manuscript and must be drafted into the owning subchapter.
3. Verify that all locked advisor rulings remain intact:
   - **Title & Scope**: Locked Indonesian title naming `PT Komatsu Remanufacturing Asia`, `Trilaterasi`, and `Model Log-Distance Path Loss`; zero Machine Learning in thesis scope; zero passive reference tags; CDF metric excluded.
   - **Physical Layout & Hardware**: $13{,}00\text{ m} \times 7{,}00\text{ m}$ ($91{,}00\text{ m}^2$) Pre-Machining open workshop bay; 3 directional Ant-RC05 antennas (5 dBi RHCP) on portable tripods inset $\ge 0{,}50\text{ m}$ inside northwestern floor borders ($L = 3{,}00\text{ m}$ at $(0{,}70, 3{,}30)$, $(0{,}70, 6{,}30)$, $(3{,}70, 6{,}30)$, $z_{\text{ant}} = 1{,}45\text{ m}$, $30^\circ$ downtilt) connected to Chainway URA4 running Android 13 (on floor under `A2`) via $5{,}00\text{ m}$ coaxial cables (Ports 1 & 3) and a $3{,}00\text{ m}$ coaxial cable (Port 2), evaluating `9` test points `U01–U09` ($3 \times 3$ grid, $g = 1{,}10\text{ m}$).
   - **Mathematical Attribution**: Jo and Kim (2018) owns the linearized matrix $\mathbf{A}\mathbf{p} = \mathbf{b}$ and LLS normal equation; Stefanoni et al. (2025) owns the nonlinear residual cost function $f(\hat{x},\hat{y})$ ($\epsilon_{\max} = 2{,}5\text{ m}$).
   - **Tag Carrier**: *part-associated tag carrier* (plain italics, yellow-bordered laminated card attached with wire tie); EPCglobal Gen2 DFSA Q-algorithm anti-collision remains architectural background only.

---

## 4. Automated Integrity Verification (`scripts/verify_proposal.py`)

Always run `python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py` before closing out any edit in `2026-tugas-akhir`. The verifier enforces:

1. **Control Character & Banned Diction Check**: Scans `proposal/*.md` for illegal control characters, banned informal/colloquial words, raw English database status enums (`CURRENT`, `STALE`, `UNOBSERVED`), and Bab II strict diction rules.
2. **20-Subchapter Structural Check**: Verifies all 8 Bab I subchapters, 6 Bab II subchapters, 6 Bab III subchapters, chapter indices, front matter, and `DAFTAR_PUSTAKA.md`.
3. **1:1 Bidirectional Citation Parity & Single-Source Invariant**: Verifies that every in-text citation matches `DAFTAR_PUSTAKA.md`, zero orphaned bibliography entries exist, author conjunctions use `dan` (never `and`), and zero multi-source semicolon citations appear in prose.
4. **Mermaid Cleanliness, Sequential `Gambar 2.1`–`2.8` & Zero Narrative Semicolons**: Validates Mermaid sequence diagram syntax, gapless `Gambar 2.1` to `Gambar 2.8` numbering in Bab II, and zero semicolons in narrative prose.
5. **DOX, Rule & Skill Size (< 24,000 B), Frontmatter & Link Integrity**: Verifies that every `AGENTS.md`, `.agents/rules/*.md`, and `.agents/skills/*/SKILL.md` in `2026-tugas-akhir` is strictly under **24,000 bytes**, has valid YAML frontmatter, and has 0 broken relative Markdown links.
