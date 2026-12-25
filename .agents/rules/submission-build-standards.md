---
description: Mandatory OOXML component-cloning, LaTeX-to-OMML, Cover TA HTML/Chrome rendering, Ghostscript prepress merging, two-pass page-map synchronization, and parallel visual QA standards for building Final Tugas Akhir submission artifacts under thesis/submissions/
globs: "thesis/submissions/**/*"
---

# Thesis Submission Build & Layout Standards

## 1. Core Architecture: Component-Cloning OOXML Only

1. **No Scratch Regeneration or Cloud Docs Sync**:
   - Never build submission `.docx` files from scratch via `pandoc`, naive `python-docx`, or Google Docs API synchronization.
   - Always operate directly on an existing ITK-formatted OOXML `.docx` seed package (auto-seeded from the latest tracked `thesis/submissions/final-report/*/11231089_Tugas Akhir_Skema Proyek.docx`) by **cloning canonical XML prototypes** (`Heading1`, `Heading1` spacer, page break, `Heading2`, `Heading3`, body paragraph, numbered/bulleted lists, display equation row, image paragraph, caption paragraph, content table, bibliography item, `DAFTAR ISI` SDT entry, `DAFTAR GAMBAR`/`DAFTAR TABEL` entry, and `DAFTAR NOTASI` table) and overwriting their contents.
   - Resolve all XML prototypes semantically (by style, XML tag, or heading marker), never by brittle hardcoded numeric element indices, so the compiler remains idempotent across consecutive rebuilds.
2. **XML Namespace & Word Field Hygiene**:
   - Serialize `[Content_Types].xml` and `word/_rels/document.xml.rels` with default XML namespaces (`xmlns="..."`) so LibreOffice Writer and Microsoft Word load the archive without errors.
   - Set `<w:updateFields w:val="true"/>` in `word/settings.xml` and preserve all active relationships while pruning unreferenced `word/media/*` assets (retaining front-matter signature `media/image5.png`).

---

## 2. Page Geometry, Headings & Typography (ITK 2025 Compliance)

1. **Page Geometry & Continuous Numbering**:
   - Portrait A4 (`w=11920`, `h=16840` dxa) with inner left content alignment supplied via paragraph indent (`w:left="2070"`, `w:firstLine="630"`, `w:line="360"`, `w:jc="both"`).
   - Landscape A4 (`w=16840`, `h=11920`, `w:orient="landscape"`) automatically applied to wide tables (`>= 10` columns) or `>= 4`-column tables containing a single unbreakable `$...$` OMML formula `>= 42` visible chars (such as `Tabel 4.7`). Keep Arabic page numbering continuous across portrait/landscape section breaks by setting `<w:pgNumType w:start="1"/>` only once on the first Arabic section.
   - Front Matter uses a dynamic `lowerRoman` Word `PAGE` field (`word/footer_roman.xml`, `i, ii, iii, ...`), never hardcoded per-page static Roman strings.
2. **Headings & List Indentation**:
   - Insert the cloned `Heading1` spacer paragraph immediately after every `Heading1` (`BAB 1`–`BAB 5`, `DAFTAR PUSTAKA`, `LAMPIRAN`).
   - Keep `Heading2` and `Heading3` `spacing after="0"` and bind each chapter/subchapter prefix to cloned `word/numbering.xml` definitions (`4.%1.`, `4.1.%1.`, `5.%1.`, etc.).
   - Restart every numbered prose list with a fresh `numId` cloned from the template list definition; align explanatory sub-paragraphs underneath list items at `w:left="2700"`, `w:firstLine="0"`.
3. **Typography & Code/Pseudocode**:
   - Body text uses `Times New Roman 12 pt` (`sz="24"`), `1.5` line spacing; `ABSTRAK`, `ABSTRACT`, captions, table cells, and `LAMPIRAN` listings use single spacing (`line="240"`).
   - Render inline backticked identifiers (`U01`, `TERKINI`, `epc`, etc.) and `LAMPIRAN` pseudocode in regular **Times New Roman** (never monospace Courier/Consolas). Render `LAMPIRAN` pseudocode at `10 pt` (`sz="20"`) inside a bordered, lightly shaded single-cell frame aligned to `tblInd="2070"` with `keepNext` on its introductory paragraph.

---

## 3. Native Equations (`m:oMath`), Figures, Captions & Tables

1. **100% Native Editable Equations**:
   - Convert every inline (`$...$`) and display (`$$...$$`) LaTeX expression to native Office Math Markup Language (`<m:oMath>`) using the recursive-descent converter in `build_docx.py`. Zero raw `$` / LaTeX tokens and zero rasterized formulas are permitted.
   - Format display equations using the cloned center/right tab-stop row (`<m:oMath>` centered + right-aligned `(X.Y)` tag), set explicit `subHide`/`supHide` properties on `<m:nary>` (`\sum`), map `\sim` to Unicode Mathematical Tilde Operator `U+223C` (`∼`, never ASCII `~` which LibreOffice StarMath treats as whitespace), and automatically render long multi-clause display equations (`> 60` visible chars containing `\quad`, such as Equations `(4.1)`–`(4.3)`) in a borderless 2-column table (`7060 + 800 = 7860 dxa`, `tblInd="2058"`) with centered stacked math lines and a vertically centered right-aligned `(X.Y)` tag aligned strictly to body margins.
2. **Figures, Captions & Source Attribution**:
   - Embed active images at exact Pillow aspect ratios capped to portrait text width (`4,991,100` EMU) and safe page height (`6,600,000` EMU), with `keepNext` on the image paragraph and `keepLines` + `after="120"` on the caption paragraph.
   - Merge trailing `*(Sumber: ...)*` lines inline at the end of centered figure captions as `(Author, Year)` with `, p. X` and `telah diolah` stripped, while keeping `DAFTAR GAMBAR` entries free of source suffixes.
   - Omit `*(Sumber: ...)*` lines from rendered DOCX tables.
3. **Table Alignment, Borders & Wrapping Guards**:
   - Lock outer table width and indentation to match body text margins exactly: Portrait `tblW="7860"`, `tblInd="2058"`; Landscape `tblW="12780"`, `tblInd="2058"`.
   - Render thin horizontal dividers (`sz="4"`) on every data row with `sz="6"` header and final closing borders, `<w:tblHeader/>` on row 0, `<w:cantSplit/>` on every row, and a clean spacer paragraph (`line="200"`) after every table.
   - Apply font scaling (`20` half-pt for `<= 6` cols, `17` for `7` cols or landscape tables, `16` for `8`–`9` cols), `1.18x` header width floors, `1.45x` bold uppercase header and `1.32x` uppercase body width floors (preventing splits such as `TERKIN/I` or `TERTAHA/N`), unbreakable-formula width floors up to `52%` of table width, non-breaking hyphens/minus signs (`-\u2060`) so negative numeric values never wrap across lines, justified alignment only for wide long-narrative columns (`> 48` chars and `>= 2200` dxa), and left alignment for narrow/short labels.

---

## 4. Front Matter, Cover TA (`Cover TA.pdf`) & Merged PDF Assembly

1. **Final Report Front-Matter Boundaries**:
   - Exclude Proposal-only sections (`LEMBAR PERSETUJUAN` and `3.6 Rencana Jadwal`) from Final TA builds.
   - Fit `LEMBAR PENGESAHAN`, `ABSTRAK`, and `ABSTRACT` cleanly on 1 page each; keep `KATA PENGANTAR` closing paragraph through author name atomic (`keepNext` + `keepLines`, `before="140"` below signature stroke); merge `DAFTAR NOTASI` into a single repeating-header `Table2`.
2. **Cover & `RIWAYAT PENULIS` Single Source of Truth**:
   - Generate the 3-page A4 `Cover TA.pdf` (`596pt × 842pt`) via Headless Chrome (`google-chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf`) using background banners and the 3×4 portrait photo auto-extracted via `pdfimages` from `thesis/submissions/final-report/Cover TA.pdf`.
   - Drive Page 3 (`RIWAYAT PENULIS`, `Times New Roman 10.5 pt`, `line-height: 1.45`, floated `112pt × 149.3pt` photo) strictly from `thesis/manuscript/RIWAYAT_PENULIS.md`. Index `RIWAYAT PENULIS` as the final bold `DAFTAR ISI` entry at `last_body_page + 1` without duplicating it inside the `.docx` body.
3. **Prepress PDF Merge**:
   - Split `Cover TA.pdf` via `pdfseparate` (`part-1` Sampul Luar, `part-2` Sampul Dalam, `part-3` Riwayat Penulis) and merge `[part-1, part-2, report_pdf, part-3]` with Ghostscript `-dPDFSETTINGS=/prepress -dDetectDuplicateImages=true` plus `DOCINFO` `pdfmark` into `Draft Laporan TA_Rizky Irswanda Ramadhana_11231089.pdf`.

---

## 5. Mandatory Verification & Parallel Visual QA Gate

Before declaring any submission build complete:
1. Confirm `verify_manuscript.py` passes `14/14` checks.
2. Run the two-pass LibreOffice Writer (`soffice --headless --convert-to pdf`) build and verify `Exact page_map parity: True` with `0` blank or sparse pages and `0` DOCX XML/relationship/syntax-leak errors.
3. Render all pages via `pdftoppm -png -r 150` and delegate page-by-page inspection to **4 parallel read-only visual QA subagents** returning concise text-only defect reports (keeping bulk PNGs out of the main context window). Fix every reported defect and re-verify until all pages pass cleanly.
