---
name: proposal-drafting-ops
description: >-
  Operational runbook and standards for drafting modular proposal chapters,
  enforcing academic Indonesian prose style, compiling master manuscripts,
  and executing automated integrity verifications (citations, LaTeX formulas,
  banned vocabulary, and Mermaid diagrams) for the Tugas Akhir project.
---

# Proposal Drafting & Verification Operations (`proposal-drafting-ops`)

## Governing Prerequisites

Before this workflow, read [root authority](../../../AGENTS.md#core-contract), [Git governance](../../../AGENTS.md#git-governance), and [local operations](../../AGENTS.md), [proposal contracts](../../../proposal/AGENTS.md), and the relevant sections of [manuscript rules](../../../MANUSCRIPT_RULES.md). Missing dependencies block dependent work. Read target-path and external contracts before their operations. Apply root Markdown-only, authorization, quarantine, and proposal-phase boundaries; semantic non-Markdown inspection requires an explicit task-specific user exception. Commands use the workspace root unless the procedure specifies otherwise.


## Purpose

Enforce rigorous, high-quality academic authoring, modular file management, narrative style consistency, and automated manuscript integrity checking for the undergraduate thesis proposal (*Proposal Tugas Akhir*) under the ITK 2025 Project scheme (`guide/Template_Laporan_TA_2025_PROYEK_FIX.md`).

---

## 1. Modular Proposal Directory Structure

All proposal files reside under `proposal/` with clear modular divisions:

```
proposal/
├── AGENTS.md                                              # Local DOX contract
├── 1.1_Latar_Belakang.md ... 1.8_Mitra.md                 # Bab 1 Subchapters (SSOT)
├── BAB_1.md                                               # Bab 1 Overview & Subchapters Index
├── 2.1_Penelitian_Terdahulu.md ... 2.6_Pengujian_...md    # Bab 2 Subchapters (SSOT)
├── BAB_2.md                                               # Bab 2 Overview & Subchapters Index
├── 3.1_Garis_Besar_Proyek.md ... 3.6_Rencana_Jadwal.md    # Bab 3 Subchapters (SSOT)
├── BAB_3.md                                               # Bab 3 Overview & Subchapters Index
└── DAFTAR_PUSTAKA.md                                      # 100% Verified Bibliography
```

---

## 2. Governing Manuscript Policy

Apply the required manuscript rules and proposal contract before drafting. The owning rule inventory below preserves the original pattern identifiers and applicability. Patterns without an original standalone definition are not newly defined here.

- Item 1: [owning rule](../../../MANUSCRIPT_RULES.md#prose-subchapter-orientation-paragraph).
- Item 2: [owning rule](../../../MANUSCRIPT_RULES.md#visuals-proactive-narrative-introduction).
- Item 3: [owning rule](../../../MANUSCRIPT_RULES.md#prose-deep-analytical-post-element-evaluation).
- Item 4: [owning rule](../../../MANUSCRIPT_RULES.md#citations-visual-mathematical-evidence-substantiation-preference).
- Item 5: [owning rule](../../../MANUSCRIPT_RULES.md#prose-discipline-in-typography-technical-terms).
- Item 6: [owning rule](../../../MANUSCRIPT_RULES.md#evidence-status-positive-canonical-specification).
- Item 7: [owning rule](../../../MANUSCRIPT_RULES.md#citations-single-source-citation-invariant-e267ca8).
- Item 8: [owning rule](../../../MANUSCRIPT_RULES.md#prose-narrative-first-fluid-academic-prose).
- Item 9: [owning rule](../../../MANUSCRIPT_RULES.md#prose-thematic-literature-review-cadence).
- Item 10: [owning rule](../../../MANUSCRIPT_RULES.md#prose-technical-weight-assertiveness).
- Item 11: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-clunky-parenthetical-elimination-pola-1).
- Item 12: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-direct-technical-nomenclature-pola-2).
- Item 13: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-standard-observation-metric-jumlah-pembacaan-pola-3).
- Item 14: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-hardware-port-vs-rf-channel-precision-pola-4).
- Item 15: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-single-canonical-technical-term-pola-5).
- Item 16: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-observation-tuple-introduction-pola-6).
- Item 17: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-direct-component-naming-reader-and-tag-pola-7).
- Item 18: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-rf-spectrum-and-microwave-terminology-pola-8).
- Item 19: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-tag-power-source-construction-simplicity-pola-9).
- Item 20: [owning rule](../../../MANUSCRIPT_RULES.md#citations-running-sentence-citation-diction-pola-10).
- Item 21: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-natural-indonesian-academic-diction-pola-11).
- Item 22: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-direct-technical-nomenclature-without-parenthetical-bloat-pola-12).
- Item 23: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-subsequent-direct-technical-term-calling-pola-13).
- Item 24: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-de-complexification-functional-system-exposition-pola-14).
- Item 25: [owning rule](../../../MANUSCRIPT_RULES.md#citations-rfid-spectrum-taxonomy-citation-grounding-pola-15).
- Item 26: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-canonical-hardware-nomenclature-specs-pola-16).
- Item 27: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-supporting-protocol-de-complexification-pola-17).
- Item 28: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-accessible-hardware-observation-parameter-phrasing-pola-18).
- Item 29: [owning rule](../../../proposal/AGENTS.md#proposal-structure-chapter-2-vs-chapter-3-diagramming-boundary-pola-19).
- Item 30: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-streamlined-computing-iot-diction-pola-20).
- Item 31: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-no-narrative-variable-dumps-no-em-dashes-pola-21).
- Item 32: [owning rule](../../../MANUSCRIPT_RULES.md#visuals-figure-renumbering-post-deletion-pola-22).
- Item 33: [owning rule](../../../proposal/AGENTS.md#proposal-structure-main-gate-reader-demarcation-boundary-pola-23).
- Item 34: [owning rule](../../../proposal/AGENTS.md#proposal-structure-undergraduate-thesis-boundary-on-machine-learning-pola-24).
- Item 35: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-banned-english-terminology-in-proposal-prose-pola-25).
- Item 36: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-tag-carrier-physical-ground-truth-typography-pola-26).
- Item 37: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-purge-internal-codes-business-rule-tags-pola-27).
- Item 38: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-purge-fractional-wavelength-coupling-formulas-pola-28).
- Item 39: [owning rule](../../../proposal/AGENTS.md#proposal-structure-chapter-2-vs-chapter-3-scoping-boundary-for-physical-layout-pola-29).
- Item 40: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-location-status-phrasing-diagram-nomenclature-pola-30).
- Item 41: [owning rule](../../../proposal/AGENTS.md#proposal-structure-subchapter-3-1-structural-conciseness-pola-31).
- Item 42: [owning rule](../../../AGENTS.md#git-governance).
- Item 43: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-typography-and-casing-of-area-pre-machining-pola-33).
- Item 44: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-hardware-enclosure-edge-computing-diction-simplicity-pola-34).
- Item 45: [owning rule](#operational-patterns).
- Item 46: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-crane-simplification-and-redundant-parenthetical-purging-pola-36).
- Item 47: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-factory-environment-diction-tag-carrier-labels-hardware-trim-pola-37).
- Item 48: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-accessible-common-indonesian-technical-diction-pola-38).
- Item 49: [owning rule](../../../proposal/AGENTS.md#proposal-structure-theoretical-scoping-granularity-boundary-for-iot-protocols-bab-2-vs-bab-3-pola-39).
- Item 50: [owning rule](../../../MANUSCRIPT_RULES.md#prose-problem-grounded-scientific-justification-prior-to-architectural-mitigation-pola-40).
- Item 51: [owning rule](../../../proposal/AGENTS.md#proposal-structure-clean-theoretical-table-design-post-table-analytical-exposition-bab-2-pola-41).
- Item 52: [owning rule](../../../MANUSCRIPT_RULES.md#prose-universal-elimination-of-redundant-parenthetical-glosses-across-proposal-chapters-pola-42).
- Item 53: [owning rule](../../../MANUSCRIPT_RULES.md#prose-transformation-of-rigid-bulleted-lists-into-fluid-thematic-narrative-pola-43).
- Item 54: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-harmonized-terminology-in-mermaid-flowchart-sequence-diagrams-pola-44).
- Item 55: [owning rule](../../../MANUSCRIPT_RULES.md#evidence-status-academic-modesty-research-expectation-tone-in-proposal-manuscripts-pola-45).
- Item 56: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-electromagnetic-field-interaction-precision-pola-46).
- Item 57: [owning rule](../../../proposal/AGENTS.md#proposal-structure-de-complexifying-standard-protocol-theory-pola-47).
- Item 58: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-direct-technical-headings-pola-48).
- Item 59: [owning rule](../../../proposal/AGENTS.md#proposal-structure-dual-pillar-systems-engineering-evaluation-framework-pola-49).
- Item 60: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-substring-collision-avoidance-for-banned-vocabulary-pola-50).
- Item 61: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-purging-armada-in-workshop-context-pola-51).
- Item 62: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-permitting-standard-foreign-technical-terms-pola-52).
- Item 63: [owning rule](../../../proposal/AGENTS.md#proposal-structure-de-cluttering-micro-implementation-details-from-chapter-2-pola-53).
- Item 64: [owning rule](../../../MANUSCRIPT_RULES.md#evidence-status-operational-time-threshold-evidence-boundary-pola-54).
- Item 66: [owning rule](../../../MANUSCRIPT_RULES.md#citations-theoretical-claim-citation-grounding-engineering-intent-tone-pola-56).
- Item 67: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-aoa-terminology-avoidance-physical-precision-pola-57).
- Item 68: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-metaphorical-term-sarat-avoidance-natural-narrative-phrasing-pola-58).
- Item 69: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-jargon-metaphor-elimination-operational-threshold-modesty-pola-59).
- Item 70: [owning rule](../../../MANUSCRIPT_RULES.md#mathematics-narrative-formula-description-invariant-pola-91-supersedes-pola-60).
- Item 71: [owning rule](../../../MANUSCRIPT_RULES.md#visuals-literature-derived-authoritative-diagrams-vs-custom-diagram-prohibitions-pola-61).
- Item 72: [owning rule](../../../MANUSCRIPT_RULES.md#visuals-hardware-visual-introduction-protection-diction-precision-pola-62).
- Item 73: [owning rule](../../../proposal/AGENTS.md#proposal-structure-parameter-grounded-visual-scoping-literature-decomposition-pola-63).
- Item 74: [owning rule](../../../MANUSCRIPT_RULES.md#prose-fluid-narrative-phrasing-in-sentence-colon-prohibition-pola-64).
- Item 75: [owning rule](../../../proposal/AGENTS.md#proposal-structure-parameter-grounded-visual-scoping-defense-boundary-preservation-pola-65).
- Item 76: [owning rule](../../../MANUSCRIPT_RULES.md#citations-scientific-citation-semantic-grounding-honest-design-boundary-specification-pola-66).
- Item 77: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-natural-technical-indonesian-diction-vs-awkward-literal-calques-pola-67).
- Item 78: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-natural-academic-engineering-prose-connotation-hygiene-pola-68).
- Item 79: [owning rule](../../../MANUSCRIPT_RULES.md#mathematics-unmeasured-wave-parameter-hygiene-direct-engineering-impact-explanation-pola-69).
- Item 80: [owning rule](../../../proposal/AGENTS.md#proposal-structure-subchapter-2-1-structural-invariant-pola-80).
- Item 81: [owning rule](../../../proposal/AGENTS.md#proposal-structure-cross-chapter-deduplication-procedural-scoping-subbab-3-3-vs-subbab-3-6-pola-81).
- Item 82: [owning rule](../../../proposal/AGENTS.md#proposal-structure-academic-relevance-hygiene-no-meta-commentary-in-subchapter-1-6-pola-82).
- Item 83: [owning rule](../../../MANUSCRIPT_RULES.md#prose-in-sentence-colon-redundant-parenthetical-elimination-pola-83).
- Item 84: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-shop-floor-spatial-diction).
- Item 85: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-de-escalation-of-network-data-jargon-pola-85).
- Item 86: [owning rule](../../../MANUSCRIPT_RULES.md#evidence-status-proposal-expectation-tone-vs-rigid-performance-metric-locking-pola-86).
- Item 87: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-direct-standard-technical-terms-calque-purge-pola-87).
- Item 88: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-paper-specific-benchmark-scenario-label-purge-pola-88).
- Item 89: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-micro-parameter-protocol-state-de-complexification-pola-89).
- Item 90: [owning rule](../../../MANUSCRIPT_RULES.md#prose-anti-semicolon-anti-colon-clause-splitting-invariant-pola-90).
- Item 91: [owning rule](../../../MANUSCRIPT_RULES.md#mathematics-narrative-formula-description-invariant-pola-91).
- Item 92: [owning rule](../../../proposal/AGENTS.md#proposal-structure-atomic-technology-separation-invariant-pola-92).
- Item 93: [owning rule](../../../proposal/AGENTS.md#proposal-structure-lean-table-subchapter-conclusion-invariant-pola-93).
- Item 94: [owning rule](../../../proposal/AGENTS.md#proposal-structure-two-column-symmetrical-flowchart-draw-io-preservation-invariant-pola-94).
- Item 95: [owning rule](../../../proposal/AGENTS.md#proposal-structure-coaxial-cable-uniform-length-constraint-pola-95).
- Item 96: [owning rule](../../../proposal/AGENTS.md#proposal-structure-lean-monthly-schedule-matrix-invariant-pola-96).
- Item 97: [owning rule](../../../proposal/AGENTS.md#proposal-structure-pure-bom-scoping-invariant-pola-97).
- Item 98: [owning rule](../../../proposal/AGENTS.md#proposal-structure-pure-narrative-structuring-anti-bulleting-invariant-pola-98).
- Item 99: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-part-lifecycle-vs-facility-area-diction-invariant-pola-99).
- Item 100: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-enterprise-benchmark-contract-label-purge-pola-100-2de11ab).
- Item 101: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-naturalized-spatial-bounds-diction-pola-101-d7added).
- Item 102: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-rfid-theory-micro-parameter-pruning-pola-102-bcf26ad).
- Item 103: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-multi-tag-density-concurrency-diction-pola-103-2aab14a).
- Item 104: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-metallic-part-machinery-facility-diction-pola-104-6dec3cd).
- Item 105: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-rf-attenuation-vs-decay-tonnage-purge-pola-105-9c1cf66).
- Item 106: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-spatial-reference-terminology-tone-pola-106).
- Item 107: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-proprietary-data-presentation-diction-pola-107-5744831).
- Item 108: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-physical-hardware-presentation-diction-pola-108).
- Item 109: [owning rule](../../../MANUSCRIPT_RULES.md#evidence-status-system-robustness-framing-consistency-diction-pola-109).
- Item 110: [owning rule](../../../MANUSCRIPT_RULES.md#citations-dual-attribution-1-image-to-1-source-leeds-harvard-ai-image-referencing-pola-110).
- Item 111: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-direct-technical-english-terminology-invariant-pola-111-4ffdf00).
- Item 112: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-computational-architecture-solver-diction-invariant-pola-112-b205b19).
- Item 113: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-physical-material-environmental-precision-invariant-pola-113-45aa950).
- Item 114: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-multi-tag-capacity-generalization-invariant-pola-114-9c5a8d4).
- Item 115: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-tone-calque-antropomorphism-purging-invariant-pola-115).
- Item 116: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-diction-refinements-for-physical-academic-clarity-pola-116-39ebee7).
- Item 117: [owning rule](../../../proposal/AGENTS.md#proposal-structure-theoretical-scoping-invariant-for-chapter-2-literature-methodology-separation-pola-117).
- Item 120: [owning rule](../../../MANUSCRIPT_RULES.md#prose-narrative-fluidity-zero-semicolons-low-level-jargon-elimination-pola-120).
- Item 121: [owning rule](../../../MANUSCRIPT_RULES.md#terminology-testing-diction-naturalization-physical-part-academic-clarity-pola-121-cfc3500).
- Item 122: [owning rule](#operational-patterns).
- Item 123: [owning rule](#operational-patterns).
- Item 124: [owning rule](#operational-patterns).
- Item 125: [owning rule](#operational-patterns).

## 3. Mathematical Policy

Apply [mathematical fidelity](../../../MANUSCRIPT_RULES.md#mathematics), including narrative definitions, units, notation, source fidelity, and the pending control-character conflict.

## 4. Visual Policy

Apply [visual rules](../../../MANUSCRIPT_RULES.md#visuals) and [proposal artifact contracts](../../../proposal/AGENTS.md#local-contracts). Diagram format conflicts remain pending.

## 5. Automated Proposal Verification Suite & Diagram Export Tooling

### 5.1 Automated Verification Checks

Always run the automated verification suite before closing any proposal editing session:

```bash
python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py
git diff --check
```

### 5.2 Headless Draw.io Export Tooling

Convert `.drawio` XML diagram files into publication-grade cropped PNG images using headless Google Chrome and PIL autocrop:

```bash
python3 .agents/skills/proposal-drafting-ops/scripts/export_drawio.py proposal/diagrams/system-architecture.drawio proposal/images/gambar-3.2-diagram-arsitektur-sistem.png
```

The checks verify:
1. **Control Characters**: Zero illegal ASCII control characters in any `.md` file.
2. **Prohibited Vocabulary**: Zero occurrences of prohibited terms in manuscript prose:
   - Prohibited generic/legacy terms: `antrean mesin`, `machine queue`, `bengkel`, `basis data`, `open bay`, `overhead gantry crane`, `lanyard`, `sasis`, `bodi`, `radome`, `penapisan`, `oklusi`, `usang`, `temporer`, `domain kerja`, `jendela berjalan`, and other prohibited terms.
   - Pola 111–115 & Spatial Inference Diction invariants: `layanan inferensi`, `modul inferensi`, `lintasan jamak`, `garis pandang langsung`, `sirkular kanan`, `reader tetap`, `pemecah`, `100 part`, `paket sinyal`, `alih-alih`, `waktu tunggu pencarian`, `kejenuhan kanal`, `efisiensi kanal`, `rekayasa sistem yang terstruktur`, `pantulan sinyal lintasan jamak`.
   - Pola 116 Physical & Academic Clarity invariants: `kapasitas operasional penampungan`, `bertingkat pantulan logam tinggi`, `beban puncak`, `kolom perimeter struktural`, `metadata bisnis`, `mekanisme penahanan status koordinat`, `geometri serupa`, `mesin cnc`, `penanda optik`, `serpihan gram besi`, `meredam deviasi galat`, `merumuskan penataan`, `pedagogis`, `layanan background service`, `dispersi pengukuran berulang`, `alur registrasi perangkat bergerak`, `gold open access`.
   - Pola 117 Theoretical Scoping & Literature Refinements: `ground truth`, `penahanan status`, `bingkai inventarisasi`, `ukuran bingkai`, `tujuh modul`, `dispersi posisi`.
   - Pola 119 Testing Diction & Verification Standards: `tanpa menggunakan pengetahuan`, `menurut waktu yang bersesuaian`, `keselarasan stempel waktu`, `stempel waktu (*timestamp*)`, `status tampil pada antarmuka`, `pembaruan antarmuka`, `100 persen pass`, `persyaratan sistem`, `energi galat`, `long-tailed`.
   - Pola 120 & 121 Low-Level Jargon & Testing Diction invariants: `didelegasikan`, `disiarkan`, `ble gatt`, `ketinggian elevasi`, `spesimen`, `kode batang`.
   - Pola 128 & 129 Natural Academic Phrasing & Diction Hygiene invariants: `lantai produksi`, `isolasi fungsional`, `objek pemantul`.
3. **In-Text Citations Matching & Bi-Directional Parity**: 100% of Harvard in-text citation patterns match entries in `DAFTAR_PUSTAKA.md` and registered directories in `reference/citation/`, and vice versa (zero orphaned bibliography entries). Citation parser and bibliography matchers must use the regex pattern `(20\d\d[a-z]?|19\d\d[a-z]?)` to support lowercase alphabetical year suffixes (e.g., `2026a`, `2026b`) for same-year corporate or author disambiguation.
4. **Single-Source Citation Invariant**: Zero multi-citations with semicolons (e.g., `(Sumber A; Sumber B)`) across manuscript text.
5. **Zero Narrative Semicolons**: Zero semicolons (`;`) across manuscript narrative prose outside authentic display equations (`$$ ... $$`) and inline LaTeX math expressions (`$ ... $`).
6. **Mermaid Block Syntax**: Basic structural integrity of Mermaid code fences.
7. **Whitespace Cleanliness**: Zero trailing whitespace errors via `git diff --check`.

---

## 6. Single Source of Truth (SSOT) Workflow

When proposal content is authored or edited:
1. Make all technical and textual modifications directly in the owning modular subchapters (`1.x`, `2.x`, `3.x`).
2. Keep chapter entrypoints (`BAB_1.md`, `BAB_2.md`, `BAB_3.md`) focused strictly on the chapter title, opening orientation paragraph, and subchapter index.
3. Run the verification script and whitespace check to guarantee manuscript integrity across all markdown files.

---

## 7. Git Governance

Apply [root Git governance](../../../AGENTS.md#git-governance). Artifact approvals do not authorize staging or commits.

### Ultra-Fine-Grained Atomic Commit Segmentation Protocol
When staging and committing proposal changes across multiple chapters, diagrams, or governance contracts:
1. **Never Propose Coarse Chapter Commits**: When asked to plan commits, default to the finest atomic granularity ("More Atomic!"):
   - Split Bab 1 into: (a) Problem background & objectives (`1.1`–`1.5`), (b) Academic relevance, framework, partner profile, and compiled master (`1.6`–`1.8`, `BAB_1.md`).
   - Split Bab 2 into: (a) RFID physics, polarization & environment (`2.1`–`2.4`), (b) Mathematical formulations, rank proofs, density metrics, and compiled master (`2.5`–`2.6`, `BAB_2.md`).
   - Split Bab 3 into: (a) Workflow & experimental procedures (`3.1`–`3.3`), (b) System design, fallback logic, BOM, and compiled master (`3.4`–`3.5`, `BAB_3.md`).
2. **Diagram Independence**: Pair each vector `.drawio` file strictly with its exported `.png` / `.jpg` asset in a dedicated commit.
3. **Preliminaries Partitioning**: Keep narrative text (Abstracts & Approval) separate from catalog lists (Daftar Gambar, Notasi, Pustaka).
4. **Draft Correspondence**: Isolate email drafts and advisor correspondence from compiled PDF releases.
5. **Pathspec Selective Committing**: Commit staged subsets strictly via `git commit <paths> -m "..."` without running `git reset` or `git restore --staged`, leaving untracked workspaces untouched and preserving the index.

## 8. Document Audit & ODT Comparison Guidelines

When comparing markdown proposal files against external user documents or word processor exports (e.g., LibreOffice/Word `.odt` or `.docx`):

1. **XML Annotation Tail Preservation (LibreOffice/Word ODT)**:
   - In LibreOffice or Word exported ODT archives (`content.xml`), editorial comments and annotations are wrapped in `<office:annotation>` XML tags.
   - When annotations are attached to headings or inline text spans, the text immediately following the tag is stored in the `element.tail` attribute by Python's `xml.etree.ElementTree`.
   - Calling `elem.clear()` or naively deleting the annotation element discards `elem.tail`, causing headings or sentence fragments to vanish silently from the parsed markdown/text stream.
   - **Mandatory Extraction Rule**: Always merge `annotation.tail` into the parent element's text or previous sibling's `tail` before stripping `<office:annotation>` elements.

2. **Project Scheme vs. Pure Research Diction Alignment**:
   - For the ITK 2025 Project scheme (`Template_Laporan_TA_2025_PROYEK_FIX.md`), enforce project implementation framing (*pelaksanaan proyek*) in procedural contexts such as **Gambar 3.1 Diagram Alir Proyek**.
   - Maintain lean, unified tables: Tabel 3.3 (7 rows, RF coaxial cables 5m and 10m), Tabel 3.4 (13 rows), and Tabel 3.5 (12 concise activities across months `Ke-1` to `Ke-5`).
   - Standardize UI mockup figures with the `Mockup ...` prefix (Gambar 3.5, 3.6, 3.7).

---

## 9. External Document Synchronization & Native OMML Math Runbook

When synchronizing the proposal manuscript with external WordprocessingML formats (`.docx`):

### 9.1 Dynamic Workspace Extraction Workflow
1. **Never Hardcode Narrative Strings**: Always parse the canonical Markdown files (`proposal/*.md`) dynamically in synchronization scripts.
2. **Modular Section Mapping**: Map Markdown heading tags (`#`, `##`, `###`) to Word paragraph styles (`Heading 1`, `Heading 2`, `Heading 3`).
3. **Table Extraction**: Dynamically parse Markdown table structures into 2D cell grids, ensuring 1:1 cell parity for functional requirements (Tabel 3.1), non-functional requirements (Tabel 3.2), bill of materials (Tabel 3.3), software specifications (Tabel 3.4), and project schedules (Tabel 3.5).

### 9.2 Native OMML Equation Conversion Rules
1. **Greedy Prefix Ordering**:
   Mathematical replacement engines must replace tokens in strict descending length order:
   - `\geq` $\to$ `≥` BEFORE `\ge` $\to$ `≥`
   - `\leq` $\to$ `≤` BEFORE `\le` $\to$ `≤`
   - `\times` $\to$ `×`
   - `\propto` $\to$ `∝`
2. **Native OMML Structural Tags**:
   - Inline Math: Wrap expressions in `<m:oMath>`.
   - Display Math: Wrap equations in `<m:oMathPara><m:oMath>...</m:oMath></m:oMathPara>`.
   - Subscripts: Convert `$X_i$` to `<m:sSub><m:e><m:r><m:t>X</m:t></m:r></m:e><m:sub><m:r><m:t>i</m:t></m:r></m:sub></m:sSub>`.
   - Radicals: Convert `\sqrt{expr}` to `<m:rad><m:radPr><m:degHide m:val="on"/></m:radPr><m:e>expr</m:e></m:rad>`.
3. **Run Splitting**:
   When replacing `$math$` in mixed narrative paragraphs, split runs into plain text `<w:r>` and equation `<m:oMath>` elements to preserve font styling and avoid enclosing entire sentences in math mode.

### 9.3 WordprocessingML Structural Hygiene
1. **Front-Matter Disambiguation**:
   Table of Contents (TOC) entries in `word/document.xml` contain heading text strings identical to body headings. Scripts must gate heading search by paragraph style (`w:pStyle[@w:val='HeadingX']`) and document body index (e.g. `body_index >= 250` for Bab 3) to prevent corrupting TOC field codes.
2. **ZIP & XML Integrity**:
   Verify XML well-formedness using `xml.etree.ElementTree` before repackaging `.docx` archives. Always inspect the generated archive with `zipfile.ZipFile.testzip()` to guarantee zero compression corruption.
3. **Positional Boundary Gating for Multi-Occurrence Entities**:
   Entities appearing in multiple sections (author name, supervisor names, titles) must be targeted using positional body index ranges (e.g. `115 <= index <= 130` for KATA PENGANTAR) to prevent accidental mutation of earlier cover or preliminary pages.
4. **Drawing Anchor & Section Property (`w:sectPr`) Preservation**:
   Drawings (`<w:drawing>`, e.g. signature image `image7.png`) and section properties (`<w:sectPr>`) attached to paragraphs must never be removed or displaced. When adding lines to a paragraph holding a `sectPr`, use inline breaks (`<w:br/>`) instead of creating a new paragraph, keeping section boundaries and header/footer bindings intact.
5. **Native OMML Delimiter `<m:d>` & Delimiter-Aware Auditing**:
   Mathematical delimiters (parentheses, brackets, curly set braces) must use `<m:d>` structures. Because delimiter characters are stored in XML attributes (`begChr`, `endChr`), text-based extraction (`itertext()`) will omit them; automated verification suites must inspect `<m:dPr>` attributes directly.

<a id="operational-patterns"></a>
## Operational Patterns

45. **Multi-Chapter Terminology Sweep Protocol (Pola 35)**:
    When user feedback introduces a terminology change or stylistic correction, never restrict the update to the subchapters touched in the previous turn. Always execute a repository-wide grep sweep across ALL 20 proposal subchapters (Bab 1, Bab 2, Bab 3), chapter index files, and DOX contracts.
    Enforce universal bans across the manuscript:
    - `benda kerja` -> `*part*` / `part`
    - physical `komponen` -> `*part*` / `part` (preserve `komponen` only for software/hardware modules or budget items)
    - `bengkel` / `lantai bengkel` / `lantai kerja` / `lantai produksi` -> `area *pre-machining*` / `fasilitas manufaktur`
    - `lanyard`, `tali strap`, `kantong pembawa`, `kantong polimer` -> `Media Kartu Gantung (*Part-Associated Tag Carrier*)` and `Kawat Pengikat Fleksibel`
    - `basis data` -> `*database*`
    - No mentions of Machine Learning in the proposal manuscript (including Chapter 3 conclusions).

122. **Dynamic Workspace Parity Extraction & Document Sync Invariant (Pola 122)**:
     When synchronizing proposal content with external document formats (such as Microsoft Word `.docx` or LibreOffice `.odt`):
     - **Dynamic Extraction Only**: Extract all narrative text, headings, tables, and specifications dynamically from the modular Markdown files under `proposal/`. Hardcoded prose strings in sync scripts are strictly prohibited.
     - **Exhaustive Automated Parity Audit**: Always execute an automated verification pass comparing character lengths, paragraph counts, and table cells between the target document and the extracted workspace Markdown before declaring completion.
     - **Greedy Prefix Replacement**: In mathematical and string translation pipelines, always match and replace longer LaTeX control tokens (`\geq`, `\leq`, `\times`, `\sqrt`) before shorter substrings (`\ge`, `\le`) to avoid partial token corruption.

123. **Front & Back Matter Typographical and Structural Parity Invariant (Pola 123)**:
     When synchronizing or verifying front and back matter sections:
     - **Advisor Credentials**: Ensure academic degrees are complete and standardized (e.g. `Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.`).
     - **Italicization in Lists**: In DAFTAR GAMBAR and DAFTAR TABEL, foreign technical terms must be italicized (`*Modulated Backscatter*`, `*Internet of Things*`, `*Part-Associated Tag Carrier*`, `*Functional Requirements*`, `*Non-Functional Requirements*`) using run splitting so tab leaders and page numbers remain undisturbed.
     - **Mathematical Delimiters**: Delimiters in DAFTAR NOTASI (such as curly set braces `{1, 2, 3}` or coordinate parentheses) must be structured using native OMML `<m:d>` tags.

124. **LaTeX-Aware Numeric Auditing & Remote Issue Sync Invariant (Pola 124)**:
     When auditing, synchronizing, or verifying numerical specifications (such as facility dimensions, coordinate bounds, and timeout intervals) across technical documentation, code, and GitHub issues:
     - **LaTeX-Aware Regex Matching**: Search patterns and linters must account for LaTeX mathematical grouping syntax (e.g. `$13{,}00\text{ m}$`, `$13{,}249\text{ m}$`) using token-tolerant regular expressions rather than literal plain string matching.
     - **Issue Draft Frontmatter Stripping**: When synchronizing remote GitHub issue bodies from local issue drafts (`traceability-docs/issues/.../*.md`), the YAML frontmatter block (`--- local_id: ... ---`) must be strictly stripped so the remote body begins cleanly with the markdown brief.
     - **Authoritative Issue Trail Comments**: Formal adjustments to open gates or coordinate parameters must be accompanied by authoritative requirement-update comments on affected GitHub issues to maintain an immutable audit trail.
     - **Strict Working Tree Preservation**: All git modifications in local repositories remain unstaged/uncommitted until explicit human instructions are provided, regardless of automated review approvals.

125. **Ungrounded Mathematical Index Purging & End-to-End Notation Grounding Parity Invariant (Pola 125)**:
     In narrative text and mathematical formulations across proposal chapters:
     - **Zero Phantom Index**: Strictly prohibit appending ungrounded or undefined mathematical indices (such as `$k$` to `kode EPC *part*`) to concepts or objects that are uniquely identified by physical string attributes (EPC).
     - **Notation Grounding**: Every variable and index appearing in the narrative prose must be explicitly bound and defined in its accompanying display equation before or during its usage.
     - **Table Parity**: Preliminary front matter `DAFTAR_NOTASI.md` must maintain 100% bi-directional parity with the active display equations and narrative descriptions in Chapters 2 and 3, purging stale or superseded variables (such as legacy $k$ and $\overline{\text{RSSI}}_k$) and registering active parameters ($q$, $\lceil \alpha q \rceil$, $\overline{\text{RSSI}}_i$).

126. **Multi-Sentence Paragraph Structural Hygiene Invariant (Pola 126)**:
     In narrative prose across proposal chapters (Chapters 1, 2, and 3):
     - **Minimum Two Sentences**: Every narrative paragraph, including introductory lead-ins before figures, tables, and subchapter conclusions, must contain at least two complete, well-formed academic sentences (comprising a topic sentence and supporting explanatory/contextual sentences).
     - **Zero Orphan Lead-In**: Single-sentence paragraphs are strictly prohibited as they violate formal academic Indonesian prose hygiene.
     - **Display Math Block Cohesion Exception**: Sentences introducing display equations (`$$...$$`) followed by notation expositions (`Pada Persamaan (X.Y), ...`) form a single continuous mathematical paragraph. Do not artificially inject synthetic sentences before display equations.
     - **Software Framework Loanword Italicization Invariant**: Use italicized `*framework*` / `*framework* aplikasi` consistently across narrative and software resource tables (Tabel 3.4), avoiding unitalicized `Framework` or literal `kerangka kerja aplikasi`.

127. **Concrete Engineering Functional Diction Invariant (Pola 127)**:
     In technical descriptions of distributed system architecture, communication contracts, and software integration (Subchapter 3.4.4):
     - **Prohibition of "Interoperabilitas"**: Strictly prohibit using high-level abstract enterprise buzzwords such as `interoperabilitas` to describe internal communication contracts between researcher-built subsystems.
     - **Concrete Engineering Functionality**: Use precise, concrete functional descriptions (`menjaga keandalan pertukaran data antarkomponen`, `konsistensi transmisi data antarlayanan`, `integritas alir data observasi`) that accurately describe payload structure validation and data transmission.

128. **Natural Academic Phrasing & Abstract Subject Purge Invariant (Pola 128)**:
     In narrative and technical explanatory prose:
     - **Prohibition of Abstract Subjects**: Strictly avoid treating abstract procedural or design nouns (`Penerapan`, `Keseragaman`, `Standarisasi`) as autonomous active subjects acting on objects (e.g., avoid *"Penerapan skema data JSON yang terdefinisi menjaga kelancaran..."* or *"Standarisasi format pesan menjaga keandalan..."*).
     - **Natural Prepositional Phrasing**: Enforce natural introductory prepositional phrases (`Melalui standardisasi skema data JSON pada kedua jalur komunikasi tersebut, ...` or `Dengan pendekatan ...`), followed directly by concrete operational flow effects (`aliran informasi dari perangkat pembaca menuju *server* dapat berjalan lancar`).
     - **Purge Redundant Passive Modifiers**: Purge redundant passive qualifiers like `yang terdefinisi` when definition is already inherent to the specification or schema.
     - **KBBI Orthography Parity**: Always enforce KBBI standard orthography: `standardisasi` (with 'd', derived from standardisation/standaardisatie).
     - **Step-by-Step Formula Variable Decomposition**: For mathematical and statistical formulas (e.g., sample standard deviation), avoid single-sentence run-on clauses that cram multiple definitions into a single sentence; decompose definitions into clean, step-by-step sentences and permit standard international English terms in italics (e.g., `*sample standard deviation*`) alongside Indonesian definitions.

129. **Shop-Floor Physical & Distributed Architecture Diction Hygiene Invariant (Pola 129)**:
     - **Physical Workshop Demarcation**: Strictly purge generic location terms `lantai produksi`, `lantai kerja`, and `area kerja` when referencing the Pre-Machining Area; always explicitly anchor to `area *pre-machining*`. Avoid vague wave-propagation abstractions like `objek pemantul`; explicitly anchor to tangible environment structures: `berbagai material logam dan struktur fasilitas di sekelilingnya`.
     - **Distributed Architecture & IoT Diction Hygiene**: Strictly avoid over-engineered, repetitive, or bureaucratic software engineering jargon in narrative prose:
       - Purge `isolasi fungsional` -> enforce `pemisahan tanggung jawab fungsional` or `pembagian beban komputasi`.
       - Purge repetitive `peran` / `pembagian peran` -> enforce `tanggung jawab fungsional` or `beban komputasi`.
       - Purge middleware jargon clusters like `format pesan`, `struktur muatan`, `antarmuka`, `antarkomponen` in general descriptive prose -> enforce natural operational descriptions like `skema data JSON`, `jalur komunikasi`, and `aliran informasi`.
       - Purge vague `lingkungan` when referring to software compute services -> enforce `komputasi inferensi spasial` or `*server* inferensi spasial`.

130. **Zero-Parentheses Invariant in Core Research Questions & Objectives (Pola 130)**:
     In Subchapter 1.2 Rumusan Masalah and Subchapter 1.3 Tujuan:
     - **Strict Parentheses Prohibition**: Strictly prohibit using parentheses `(` and `)` to introduce metric names, abbreviation expansions, or experimental ranges.
     - **Natural Academic Integration**: Technical evaluation metrics (*Mean Absolute Error*, *Root Mean Square Error*) and operational test intervals (20, 50, hingga 100 tag aktif simultan) must be woven directly into sentence syntax using clear academic prepositions (`berdasarkan`, `menggunakan`, `bertingkat`).

131. **Lean Problem Statement Scoping & Untangled Comparative Clauses Invariant (Pola 131)**:
     - **Lean Core Focus**: Research questions in Subchapter 1.2 and objectives in Subchapter 1.3 must focus strictly on the core technical and scientific system problem without cluttering sentences with micro-implementation details (such as crane clearance heights, telemetry aggregation protocols, or continuous 2D coordinate formulas).
     - **Untangled Relational Syntax**: Comparative questions must not stack multiple "terhadap" clauses (e.g. `pengaruh X serta perbandingan Y terhadap Z terhadap W`). Unpack them cleanly into: (1) what parameter values are extracted via field calibration, and (2) how the comparative accuracy of the calibrated model evaluates against the theoretical baseline across actual distances.
     - **Strict 1:1 Objective Symmetry**: Project objectives must maintain exact 1:1 structural and lexical symmetry with research questions, translating interrogative sentences directly into parallel active transitive verbs (*Mengimplementasikan*, *Menentukan*, *Mengevaluasi*).

132. **Conjunction Anti-Repetition Harmony in Mathematical Clauses Invariant (Pola 132)**:
     - When a clause already contains a mathematical or parameter pair linked by "dan" (such as `$n$ dan $\text{RSSI}_0$`), do not link the subsequent subordinate clause with `, dan bagaimana...`.
     - Standardize to `, serta bagaimana...` or equivalent coordinating conjunctions to maintain sentence euphony and prevent conjunction fatigue.

133. **Subchapter 1.1 Eight-Paragraph Deductive Funnel Invariant (Pola 133)**:
     - Subchapter 1.1 Latar Belakang maintains an immutable 8-paragraph structure organized in a deductive inverted pyramid:
       1. Industrial Context & Partner Profile (PT Komatsu Remanufacturing Asia).
       2. Physical Environment & Open Bay Characteristics ($13{,}00\text{ m} \times 7{,}00\text{ m}$, 9 cm floor markings, overhead crane, and forklift access).
       3. Field Problem Statement & Operational Downtime (manual searching, QR limitations, lack of continuous coordinates).
       4. Proposed Solution & Passive UHF RFID Introduction (Gen2/ISO 18000-63, 920–923 MHz, non-LOS, zero-battery).
       5. Comparative Justification vs Computer Vision & Active RF/BLE (non-LOS obstruction, zero maintenance, industrial dust/vibration).
       6. Electromagnetic Propagation Challenges in Heavy Metal (multipath fading, part-associated tag carrier rotation, RHCP antenna).
       7. Theoretical LDPL Model Failure & Empirical Calibration Need (free space failure, sliding window filtering, empirical $n$ and $A$ extraction).
       8. Proposed Engineering Architecture & Thesis Contribution Synthesis (Chainway URA4, spatial inference server, LLS closed-form solver).
     - Merging or reducing these paragraphs is strictly prohibited as each paragraph directly defends an explicit thesis examination defense boundary.
     - **Interactive Drafting Adjudication**: When proposing editorial adjustments or refactoring core academic questions (Rumusan Masalah, Tujuan), agents must use the interactive `ask_question` tool to solicit the user's explicit preference between alternative options rather than assuming choices in static text.

134. **Grounded Technology Justification & Single-Source Comparative Invariant (Pola 134)**:
     - In Subchapter 1.1 Paragraph 5 and any comparative justification sections across the proposal:
       1. **Authoritative Literature Grounding**: Every technical assertion contrasting competing tracking technologies (computer vision, BLE/Active RFID, and passive UHF RFID) must be explicitly substantiated with authoritative Gold Open Access peer-reviewed literature citations and exact page/section locators.
       2. **Single Primary Reference per Sub-Claim**: Strictly enforce the Single Primary Reference per Sub-Claim rule (exactly one primary reference source per sub-claim without semicolon-joined multi-citations):
          - *Computer Vision LOS & Occlusion*: `Stefanoni dkk. (2025, pp. 11–13)`
          - *BLE & Active RFID Battery & Industrial Maintenance*: `Cannizzaro dkk. (2020, pp. 1–3)`
          - *Passive UHF RFID Battery-Free & Non-Metal Penetration*: `Costa dkk. (2021, pp. 1, 25)`
       3. **Lean Streamlined Sentence Hygiene**: Maintain lean, streamlined sentence structures that eliminate redundant padding words (`juga`, `secara signifikan`, `sangat`, `penggunaan`) while preserving formal technical English loanwords in italics (`*computer vision*`, `*Line-of-Sight* (LOS)`, `*Bluetooth Low Energy* (BLE)`, `*Active RFID*`, `*zero maintenance*`).

135. **Narrative Parentheses Elimination & Industrial Diction Simplification Invariant (Pola 135)**:
     - **Parentheses Elimination**: Strictly prohibit using parentheses `(` and `)` for operational test intervals (e.g. replace `(interval 20, 50, ...)` with `pada tingkatan 20, 50, ...`), secondary physical dimensions (e.g. replace `selebar $9\text{ cm}$ ($0{,}09\text{ m}$)` with `selebar $9\text{ cm}$ atau $0{,}09\text{ m}$`, and `(luas area $91{,}00\text{ m}^2$)` with `dengan luas area $91{,}00\text{ m}^2$`), or parenthetical examples in running text; integrate them naturally into fluent prose sentences. Parentheses are reserved strictly for academic citations, official acronym abbreviations on first mention, equation numbers, and mathematical notation.
     - **Administrative & Fault Tolerance Diction**: Simplify administrative clauses regarding industrial partnerships and internal data confidentiality by eliminating bureaucratic expressions (`dilaksanakan bekerja sama`, `di mana nilai metrik`). Unpack complex fault-tolerance and observation status mechanisms into step-by-step, plain sentences without parentheses.
     - **Physical Part Focus**: Confine part descriptions strictly to the physical and electromagnetic properties of high-conductivity ferromagnetic metals (permeability, conductivity, reflection, eddy currents, detuning) and eliminate non-essential mechanical part names (shafts, flywheels, cylinders, articulation pins).
     - **Rigorous Theory Grounding**: Ensure every technical parameter and theoretical assertion in Chapter 2 is grounded with authoritative primary citations while strictly eliminating deterministic claim verbs (`menjamin`, `memastikan`, `dapat dipertahankan secara konsisten`).

136. **Continuous Narrative Paragraph & Presentation-List Elimination Invariant (Pola 136)**:
     - **Numbered List Prohibition in Technical Narrative**: In procedural descriptions (such as testing scenarios in Subchapter 3.3) and system design narratives (such as API abnormal condition handling in Subchapter 3.4), strictly prohibit formatting technical classifications, scenario variations, or error-handling flows as presentation-style numbered lists (`1. ... 2. ...`) or bulleted lists with bold/parenthetical headers.
     - **Continuous Narrative Integration**: Convert classifications and conditions into cohesive, multi-sentence academic narrative paragraphs using fluid transitional conjunctions (`Pada skenario pertama, ... Sementara itu, pada skenario kedua, ...` or `Kondisi pertama adalah ... Kondisi kedua adalah ...`).
     - **Colon Elimination**: Strictly prohibit colons (`:`) within narrative sentences to introduce classifications; join clauses with natural conjunctions or separate them into complete independent sentences.
     - **Slash Elimination**: Strictly prohibit slashes (`/`) between alternative terms or designations in narrative body text; use descriptive conjunctions (`atau`, `serta`) or natural prepositional phrases.

137. **Natural Technical Diction & Parenthetical Jargon Purge Invariant (Pola 137)**:
     - **Natural Loanwords over Awkward Calques**: Permit direct international technical terms in italics (`*software stack*`, `sistem *indoor localization*`, `*modular monolith*`, `Eloquent ORM`, `Laravel Horizon`, `*background worker*`, `*Half-Power Beamwidth* (HPBW)`) rather than forced, clunky literal Indonesian translations followed by redundant parenthetical English glosses (e.g. avoid `tumpukan teknologi perangkat lunak (*software tech stack*)`, `penentuan posisi dalam ruangan (*indoor localization*)`, `sudut berkas separuh daya (*Half-Power Beamwidth*, HPBW)`).
     - **Narrative Calibration Distance Enumeration**: In experimental procedure descriptions (Subchapter 3.3.3), prohibit rigid set-builder notation `$d_k \in \{1{,}00\text{ m}, \dots\}$`; enumerate distance points naturally in running text (`yaitu $1{,}00\text{ m}$, $1{,}50\text{ m}$, ...`) and formulate the Fraunhofer far-field condition smoothly without compound mathematical inequalities in parentheses.
     - **Formal Engineering Terminology**: Prohibit colloquial engineering terms such as `rugi-rugi`; enforce formal physical terms such as `penurunan daya teoretis sebesar $3\text{ dB}$ akibat ketidaksesuaian polarisasi` or `pelemahan daya`.
     - **Systematic Parentheses Purge in Narrative**: Strictly purge parenthetical system failure jargon such as `(*crash*)` from narrative prose; use clean Indonesian formulations (`kegagalan komputasi sistem`). Purge parenthetical status glosses and definition parentheses in running text (e.g. replace `kondisi *quasistatic* (posisi *part* diam ...)` with `kondisi *quasistatic*, yaitu saat posisi *part* diam ...`).
     - **Lean Partner Profile**: In Subchapter 1.8 Profil Mitra Industri, avoid mechanical parts catalog enumeration (engines, transmissions, power modules, final drives, cylinders); focus strictly on industrial remanufacturing capabilities and the physical testing facilities provided.
     - **Canonical Architecture Figure Title**: Standardize Gambar 3.2 caption to concise canonical form: `**Gambar 3.2.** Diagram Arsitektur Sistem` across `proposal/3.4_Desain.md` and `proposal/DAFTAR_GAMBAR.md`.

---

## 3. Operational Pre-Commit & Verification Guidelines

### Prohibited Terms Pre-Commit Hygiene
- **Canonical Term `*database*`**: Ensure that all references to database systems and relational tables use `*database*` in italics. Never introduce `basis data`, which is strictly checked and blocked by `verify_proposal.py`.
- **Sub-string Collision Vigilance**: Avoid combinations that accidentally form `basis data` (e.g. rewrite `berbasis data` to `berdasarkan data observasi` or `secara empiris`).

### Interactive Clarification & Consultation Protocol
- When the user's prompt contains instructions to discuss, verify, or confirm before modifying (`Diskusikan dulu semua ini dengan ku sebelum melakukan perubahan!`, `tanyakan/konfirmasi secara interaktif!`), agents must invoke the interactive `ask_question` tool before generating draft plans or executing replacements.
- Each interactive question must provide concrete, user-centric response options to resolve alternative formulations cleanly without guessing.
