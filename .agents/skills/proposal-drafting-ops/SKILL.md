---
name: proposal-drafting-ops
description: >-
  Operational runbook and standards for drafting modular proposal chapters,
  enforcing academic Indonesian prose style, compiling master manuscripts,
  and executing automated integrity verifications (citations, LaTeX formulas,
  banned vocabulary, and Mermaid diagrams) for the Tugas Akhir project.
---

# Proposal Drafting & Verification Operations (`proposal-drafting-ops`)

## Purpose

Enforce rigorous, high-quality academic authoring, modular file management, narrative style consistency, and automated manuscript integrity checking for the undergraduate thesis proposal (*Proposal Tugas Akhir*) under the ITK 2025 Project scheme (`guide/Template_Laporan_TA_2025_PROYEK_FIX.md`).

---

## 1. Modular Proposal Directory Structure

All proposal files reside under `proposal/` with clear modular divisions:

```
proposal/
├── AGENTS.md                                              # Local DOX contract
├── 1.1_Latar_Belakang.md ... 1.8_Mitra.md                 # Bab 1 Subchapters
├── BAB_1.md                                               # Compiled Bab 1 Master
├── 2.1_Penelitian_Terdahulu.md ... 2.8_Pengujian_...md    # Bab 2 Subchapters
├── BAB_2.md                                               # Compiled Bab 2 Master
├── 3.1_Garis_Besar_Proyek.md ... 3.6_Rencana_Jadwal.md    # Bab 3 Subchapters
├── BAB_3.md                                               # Compiled Bab 3 Master
├── DAFTAR_PUSTAKA.md                                      # 100% Verified Bibliography
└── PROPOSAL_LENGKAP.md                                    # Master Unified Proposal Manuscript
```

---

## 2. Indonesian Academic Prose Style Invariants

When writing or editing thesis manuscripts in formal academic Indonesian:

1. **Subchapter Orientation Paragraph**:
   Every subchapter must open with a comprehensive introductory paragraph defining its thematic scope, explicit relevance to the PT XYZ Pre-Machining part localization system, and an outline of its subordinate discussions.

2. **Proactive Narrative Introduction**:
   Every diagram, flowchart, parameter table, or mathematical equation must be proactively introduced and contextualized in the preceding text before presentation. Never insert visual or tabular elements without narrative setup.

3. **Deep Analytical Post-Element Evaluation**:
   Immediately following a figure, table, or equation block, provide rigorous analytical synthesis:
   - Dissect key variables, parameters, and physical units.
   - Contrast theoretical assumptions against physical workshop realities (e.g., metal multipath reflection, RF shadowing).
   - Detail engineering trade-offs and concrete design decisions for the PT XYZ shop-floor environment.

4. **Visual & Mathematical Evidence Substantiation Preference**:
   When citing reference sources to support theoretical assertions, prioritize references that substantiate claims through figures, diagrams, system architectures, or mathematical formulations over purely textual claims.

5. **Discipline in Typography & Technical Terms**:
   All foreign-language technical terms (English) must be consistently italicized (e.g., *indoor localization*, *modular monolith*, *backscatter modulation*, *sliding window*).

6. **Positive Canonical Specification**:
   State active contracts, physical bounds, and architectures positively and definitively. Strictly purge historical superseded terms (`machine queue`, `antrean mesin` as physical location/staging) and avoid negative contrast phrasing (*"bukan representasi antrean mesin"*).

---

## 3. LaTeX & Mathematical Notation Guidelines

- Enclose inline formulas in `$ ... $` and display equations in `$$ ... $$`.
- **Zero ASCII Control Characters**: Never allow invisible ASCII control characters (`ord(c) < 32` except `\n` and `\r`) in LaTeX or markdown text, as they corrupt linters and markdown parsers.
- Use commas as Indonesian decimal separators in regular text where appropriate, but maintain clean standard LaTeX notation (e.g., `13{,}069\text{ m}`).
- Vectors and matrices must use bold notation (e.g., $\mathbf{p} = [x, y]^T$, $\mathbf{A}\mathbf{p} = \mathbf{b}$).

---

## 4. Mermaid.js Diagramming Standards

- All diagrams must be rendered using native Mermaid.js blocks (` ```mermaid `).
- Do not use ASCII text art, PlantUML, or non-code graphic formats.
- Quote node labels containing parentheses, brackets, or math symbols: `node["Label (Details)"]`.
- Avoid reserved keywords as node identifiers (`subgraph`, `end`, `style`, `graph`).

---

## 5. Automated Proposal Verification Suite

Always run the automated verification script before closing any proposal editing session:

```bash
python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py
```

The script verifies:
1. **Control Characters**: Zero illegal ASCII control characters in any `.md` file.
2. **Prohibited Vocabulary**: Zero occurrences of `antrean mesin` or `machine queue` in manuscript prose.
3. **In-Text Citations Matching**: 100% of Harvard in-text citation patterns match entries in `DAFTAR_PUSTAKA.md` and registered directories in `reference/citation/`.
4. **Mermaid Block Syntax**: Basic structural integrity of Mermaid code fences.

---

## 6. Compilation Workflow

When subchapters are added or edited:
1. Compile individual chapters (`BAB_1.md`, `BAB_2.md`, `BAB_3.md`) by concatenating their corresponding modular subchapters.
2. Compile the full proposal manuscript (`PROPOSAL_LENGKAP.md`) concatenating all chapters and `DAFTAR_PUSTAKA.md` with appropriate markdown page separators (`---`).
3. Run the verification script to guarantee document integrity.
