---
name: thesis-submission-build
description: >-
  End-to-end compilation runbook and reusable toolchain for building Final Tugas Akhir submission
  deliverables (DOCX via semantic OOXML component-cloning + native LaTeX-to-OMML equations,
  two-pass LibreOffice Writer PDF export and page-number synchronization, Headless Chrome 3-page
  Cover TA + Riwayat Penulis PDF generation, Ghostscript prepress PDF merging, and 4-way parallel
  subagent visual QA) under thesis/submissions/final-report/.
---

# Thesis Submission Build & QA Runbook (`thesis-submission-build`)

## Governing Prerequisites

> **Explicit Human Trigger Only**: Never run this build pipeline automatically after manuscript, chart, or field-data edits; build or overwrite submission deliverables under `thesis/submissions/` strictly when explicitly instructed by the user in the current chat turn.

Before executing any compilation or synchronization workflow in this skill, read:
- [Root Authority](../../../AGENTS.md#core-contract) & [Git Governance](../../../AGENTS.md#git-governance)
- [Local Agent Operations](../../AGENTS.md)
- [Thesis DOX Contract](../../../thesis/AGENTS.md)
- [Submission Build & Layout Standards](../../rules/submission-build-standards.md)
- [Manuscript Drafting & Verification Runbook](../manuscript-drafting-ops/SKILL.md)

---

## 1. System Prerequisites & Preflight Check

Verify all required local CLI tools and Python packages before invoking the pipeline:

```bash
which soffice google-chrome pdftotext pdftoppm pdfimages pdfseparate pdfinfo gs && \
python3 -c "import PIL; print('Pillow OK:', PIL.__version__)"
```

- **`libreoffice-writer` (`soffice`)**: Required for headless `.docx` $\rightarrow$ `.pdf` conversion. Note that `libreoffice-calc` alone cannot open `.docx`; if `soffice --headless --convert-to pdf` fails to load `.docx`, install `libreoffice-writer`.
- **`google-chrome`**: Required for headless `596pt × 842pt` `Cover TA.pdf` rendering (`--no-pdf-header-footer`).
- **`poppler-utils`** (`pdftotext`, `pdftoppm`, `pdfimages`, `pdfseparate`, `pdfinfo`) & **`ghostscript` (`gs`)**: Required for asset extraction, page-map extraction, prepress merging, and 150 DPI QA rasterization.
- **Seed Files (Tracked In-Repo — Zero External Dependencies)**:
  - Seed `.docx`: Auto-detected as the latest `thesis/submissions/final-report/*/11231089_Tugas Akhir_Skema Proyek.docx`.
  - Seed Cover PDF: `thesis/submissions/final-report/Cover TA.pdf` (contains the 3 ITK A4 banners + 3×4 portrait photo).

---

## 2. Script Suite (`scripts/`)

All scripts reside under `.agents/skills/thesis-submission-build/scripts/` and run cleanly from the repository root:

| Script | Responsibility |
| :--- | :--- |
| `build_submission.py` | **One-command orchestrator**: runs pre-flight `verify_manuscript.py`, Pass 1 DOCX $\rightarrow$ PDF $\rightarrow$ page-map, Pass 2 (plus Pass 3 retry if any page shifts) DOCX $\rightarrow$ PDF $\rightarrow$ parity gate, `Cover TA.pdf`, Ghostscript merged `Draft Laporan TA`, optional `--sync-manuscript`, and optional `--render-qa-dir`. |
| `build_docx.py` | Semantic OOXML component-cloning compiler (`thesis/manuscript/*.md` $\rightarrow$ `.docx`) with recursive-descent LaTeX-to-OMML (`m:oMath`), dynamic `word/numbering.xml`, portrait/landscape table engine, dynamic `lowerRoman` front-matter footers, `PAGEREF` indices (including `RIWAYAT PENULIS` at `N+1`), and built-in `--validate` XML/asset/leak verifier. |
| `extract_page_map.py` | Extracts exact Roman (`i..xiv`) and Arabic (`1..N`, plus `RIWAYAT PENULIS = N+1`) page numbers from LibreOffice PDF output, checks 1:1 heading/figure/table parity, monotonic order, and `0` blank/sparse pages, and optionally syncs `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, and `DAFTAR_TABEL.md` (`--sync-manuscript`). |
| `build_cover.py` | Extracts the 3 ITK cover banners and 3×4 portrait photo from the tracked `Cover TA.pdf` via `pdfimages` (or crops a custom `--photo`), injects `thesis/manuscript/RIWAYAT_PENULIS.md` into Page 3, and renders the 3-page `Cover TA.pdf` via Headless Chrome. |
| `merge_submission_pdf.py` | Splits `Cover TA.pdf` via `pdfseparate` and merges `[part-1, part-2, report_pdf, part-3]` with Ghostscript `-dPDFSETTINGS=/prepress -dDetectDuplicateImages=true` and `DOCINFO` `pdfmark` into `Draft Laporan TA_Rizky Irswanda Ramadhana_11231089.pdf`. |

---

## 3. Standard Execution Workflows

### A. Dry-Run Build (Verification Without Touching Repo Submissions)

```bash
python3 .agents/skills/thesis-submission-build/scripts/build_submission.py \
  --out-dir /tmp/ta-dryrun \
  --render-qa-dir /tmp/ta-dryrun-qa
```

### B. Full Production Snapshot Build + Manuscript Page-Number Sync

1. Confirm front-matter dates and metadata in `thesis/manuscript/PERNYATAAN_ORISINALITAS.md`, `PERNYATAAN_PUBLIKASI.md`, `LEMBAR_PENGESAHAN.md`, `KATA_PENGANTAR.md`, `ABSTRAK.md`, `ABSTRACT.md`, and `RIWAYAT_PENULIS.md`.
2. Run the orchestrator targeting a new timestamped snapshot folder (e.g., `thesis/submissions/final-report/2026-12-26-10-00-00`):
   ```bash
   STAMP=$(date +%Y-%m-%d-%H-%M-%S)
   python3 .agents/skills/thesis-submission-build/scripts/build_submission.py \
     --out-dir "thesis/submissions/final-report/$STAMP" \
     --sync-manuscript \
     --update-root-cover \
     --render-qa-dir "/tmp/ta-qa-$STAMP"
   # Optional: Local gitignored signed submission snapshot (never committed to public Git)
   python3 .agents/skills/thesis-submission-build/scripts/build_submission.py \
     --out-dir "thesis/submissions/final-report/${STAMP}-signed" \
     --signature thesis/submissions/private/signature.png \
     --render-qa-dir "/tmp/ta-qa-${STAMP}-signed"
   ```
3. Run the 4-way parallel visual QA sweep (Section 4) and resolve any reported layout defects before updating the synchronization line in `thesis/AGENTS.md`.
4. Re-verify repository integrity:
   ```bash
   python3 .agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py
   git diff --check
   ```

### C. Individual Stage Invocation (When Debugging a Single Artifact)

```bash
# Cover TA only (e.g., after editing RIWAYAT_PENULIS.md or replacing photo)
python3 .agents/skills/thesis-submission-build/scripts/build_cover.py \
  --output thesis/submissions/final-report/Cover\ TA.pdf

# Merge only
python3 .agents/skills/thesis-submission-build/scripts/merge_submission_pdf.py \
  --cover "thesis/submissions/final-report/<STAMP>/Cover TA.pdf" \
  --report "thesis/submissions/final-report/<STAMP>/11231089_Tugas Akhir_Skema Proyek.pdf" \
  --output "thesis/submissions/final-report/<STAMP>/Draft Laporan TA_Rizky Irswanda Ramadhana_11231089.pdf"
```

---

## 4. Mandatory 4-Way Parallel Visual QA Protocol

Never load dozens of rendered PDF page PNGs directly into the main conversation context (bulk images invalidate prompt cache and inflate TTFT). Always render at `150 DPI` (`--render-qa-dir`) and dispatch **4 parallel read-only `research` subagents**, each inspecting a quarter of the pages (`1..Q1`, `Q1+1..Q2`, `Q2+1..Q3`, `Q3+1..N`) and returning **text-only** findings.

### Visual QA Checklist (Include Verbatim in Subagent Briefs)

1. **Front Matter & Cover**:
   - `Cover TA.pdf` Pages 1–2: ITK banners crisp, title italics (`PART`, `LOG-DISTANCE PATH LOSS`, `PRE-MACHINING`), `LAPORAN TUGAS AKHIR PROYEK`, balanced vertical spacing.
   - `Cover TA.pdf` Page 3 (`RIWAYAT PENULIS`): 3×4 portrait photo sharp, clean text wrap, zero bottom clipping, matches `RIWAYAT_PENULIS.md`.
   - `LEMBAR PENGESAHAN`, `ABSTRAK`, and `ABSTRACT`: each fits strictly on **1 page** with centered layout and single-line examiner rows.
   - `KATA PENGANTAR`: continuous `1..N` numbering with uniform spacing and atomic signature block (date + blank signing space + `Penulis,` + author name never split across pages).
   - `DAFTAR ISI`, `DAFTAR GAMBAR`, `DAFTAR TABEL`: clean dot leaders, right-aligned Roman/Arabic page numbers, zero blank/sparse trailing pages.
2. **Chapters, Math & Lists**:
   - Proper vertical breathing room after every `Heading1`, zero orphan headings at page bottom, aligned `2700 dxa` sub-paragraphs under numbered lists (`1.7`).
   - Native OMML equations crisp with no raw `$`, `\`, or overlapping `\sum`/matrix/subscript glyphs, and right-aligned `(X.Y)` tags.
3. **Tables & Figures**:
   - Every portrait table aligns exactly with left/right body margins (`7860 dxa`), every landscape table (`>= 10` cols) rotates cleanly with continuous Arabic footer numbering.
   - Horizontal rules present on every row; zero clipped words (`Clampin/g`, `TERTAHA/N`), zero split negative signs (`-` / `73,50`), zero missing table borders.
   - Every figure sharp, properly scaled, attached to its caption on the same page, with clean inline `(Author, Year)` citations across all body prose, tables, and captions (zero `p.`/`pp.`/`Sec.` locators or `telah diolah` before `DAFTAR PUSTAKA`, no separate `Sumber:` lines, no table sources).
4. **Back Matter**:
   - `DAFTAR PUSTAKA`: hanging indent `630 dxa`, clickable DOIs/URLs, zero orphaned lines.
   - `LAMPIRAN`: `Lampiran 1..N` intro paragraphs attached to bordered/shaded `10 pt` Times New Roman code frames; URLs clean without stretched justification.

---

## 5. Known Edge Cases & Troubleshooting Playbook

| Symptom | Root Cause | Built-In Fix / Action |
| :--- | :--- | :--- |
| `soffice --convert-to pdf` fails to load `.docx` | Only `libreoffice-calc` installed, missing `libreoffice-writer` | Install `libreoffice-writer` (`sudo apt install -y libreoffice-writer`). |
| LibreOffice rejects generated `.docx` | `ElementTree` writes `ns0:` prefixes on `[Content_Types].xml` or `.rels` | `build_docx.py` explicitly registers default XML namespaces (`""`) before serialization. |
| Pass 2 page count shifts by ±1 after injecting page numbers | Narrow TOC/LOF/LOT line wraps change when `—` becomes a 2- or 3-digit number | `build_submission.py` automatically runs a Pass 3 convergence cycle and verifies `Exact page_map parity: True`. |
| Word splits uppercase tokens (`TERTAHA/N`) or negative signs (`-` / `73,50`) in tables | Underestimated column floor or breakable ASCII hyphen `-` | `build_docx.py` applies `1.18x` header floor, `1.32x` uppercase-word floor, and converts numeric minus signs to non-breaking `\u2212` / `\u2011`. |
| Duplicate `footer_roman.xml` or duplicate `LEMBAR PENGESAHAN` spacers on re-seed | Running updater on an already-updated `.docx` | Semantic locator checks existing `footer_roman.xml` rels/overrides and cleans elements by structure rather than hardcoded indices. |
