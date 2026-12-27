---
description: Mandatory OOXML component-cloning, LaTeX-to-OMML, Cover TA HTML/Chrome rendering, Ghostscript prepress merging, two-pass page-map synchronization, and parallel visual QA standards for building Final Tugas Akhir submission artifacts under thesis/submissions/
globs: "thesis/submissions/**/*"
---

# Thesis Submission Build & Layout Standards

## 1. Core Architecture: Component-Cloning OOXML Only

0. **Explicit Human Trigger Only**:
   - Never build, rebuild, or overwrite submission deliverables under `thesis/submissions/` (including running `build_submission.py`, `build_docx.py`, `build_cover.py`, or `merge_submission_pdf.py`) automatically after manuscript, chart, or field-data edits. Execute submission builds strictly when explicitly instructed by the user in the current chat turn.
1. **No Scratch Regeneration or Cloud Docs Sync**:
   - Never build submission `.docx` files from scratch via `pandoc`, naive `python-docx`, or Google Docs API synchronization.
   - Always operate directly on an existing ITK-formatted OOXML `.docx` seed package (auto-seeded from the latest tracked `thesis/submissions/final-report/*/11231089_Tugas Akhir_Skema Proyek.docx`) by **cloning canonical XML prototypes** (`Heading1`, `Heading1` spacer, page break, `Heading2`, `Heading3`, body paragraph, numbered/bulleted lists, display equation row, image paragraph, caption paragraph, content table, bibliography item, `DAFTAR ISI` SDT entry, `DAFTAR GAMBAR`/`DAFTAR TABEL` entry, and `DAFTAR NOTASI` table) and overwriting their contents.
   - Resolve all XML prototypes semantically (by style, XML tag, or heading marker), never by brittle hardcoded numeric element indices, so the compiler remains idempotent across consecutive rebuilds.
2. **XML Namespace, Font Defaults & Word Field Hygiene**:
   - Serialize `[Content_Types].xml` and `word/_rels/document.xml.rels` with default XML namespaces (`xmlns="..."`) so LibreOffice Writer and Microsoft Word load the archive without errors.
   - Normalize `word/styles.xml` by replacing any template `Calibri` `<w:rFonts>` defaults with `Times New Roman`, split dynamic `PAGE` footer fields (`word/footer_roman.xml` and `word/footer13.xml`) into explicit `Times New Roman 12 pt` runs, and attach explicit `Times New Roman 12 pt` `<w:rPr>` to every `PAGEREF` field run (`begin`, `instrText`, `separate`, cached text, `end`) and `<w:tab/>` dot-leader run so LibreOffice never falls back to sans-serif (`NotoSans`) in `DAFTAR ISI`, `DAFTAR GAMBAR`, `DAFTAR TABEL`, or page footers.
   - Align `DAFTAR ISI`, `DAFTAR GAMBAR`, and `DAFTAR TABEL` uniformly to a `9900 dxa` right dot-leader tab stop with consistent inline Markdown italics (`*...*`) and regular `Times New Roman 12 pt` dot leaders.
   - Set `<w:updateFields w:val="true"/>` in `word/settings.xml` and preserve all active relationships while pruning unreferenced `word/media/*` assets (retaining front-matter signature `media/image5.png`).

---

## 2. Page Geometry, Headings & Typography (ITK 2025 Compliance)

1. **Page Geometry & Continuous Numbering**:
   - Portrait A4 (`w=11920`, `h=16840` dxa) with inner left content alignment supplied via paragraph indent (`w:left="2070"`, `w:firstLine="630"`, `w:line="360"`, `w:jc="both"`).
   - Landscape A4 (`w=16840`, `h=11920`, `w:orient="landscape"`) automatically applied to wide tables (`>= 10` columns) or `>= 4`-column tables containing a single unbreakable `$...$` OMML formula `>= 42` visible chars (such as `Tabel 4.7`). Keep Arabic page numbering continuous across portrait/landscape section breaks by setting `<w:pgNumType w:start="1"/>` only once on the first Arabic section.
   - Front Matter uses a dynamic `lowerRoman` Word `PAGE` field (`word/footer_roman.xml`, `i, ii, iii, ...`), never hardcoded per-page static Roman strings.
2. **Headings, Page Breaks & List Indentation**:
   - Format chapter headings (`BAB 1`–`BAB 5`) as two centered `14 pt` bold lines (`BAB N` + `<w:br/>` + `JUDUL BAB`, `line="276"`) inside a single `Heading1` paragraph per ITK Guide Section 3.3, while preserving single-line `BAB N JUDUL BAB` entries in `DAFTAR ISI` (leaving `DAFTAR PUSTAKA` and `LAMPIRAN` single-line).
   - Start `BAB 2`–`BAB 5`, `DAFTAR PUSTAKA`, and `LAMPIRAN` via native `<w:pageBreakBefore/>` on `Heading1` (never standalone blank page-break paragraphs that risk empty separator pages), followed by the cloned `Heading1` spacer paragraph. Enable `<w:widowControl w:val="1"/>` on body/bibliography paragraphs and `<w:keepNext/>` only on code-frame lead-ins or short (`<= 180` chars) colon-terminated display-equation lead-ins so multi-line prose paragraphs never create bottom page voids.
   - Keep `Heading2` and `Heading3` `spacing after="0"` and bind each chapter/subchapter prefix to cloned `word/numbering.xml` definitions (`4.%1.`, `4.1.%1.`, `5.%1.`, etc.).
   - Restart every numbered prose list with a fresh `numId` cloned from the template list definition; align explanatory sub-paragraphs underneath list items at `w:left="2700"`, `w:firstLine="0"`.
3. **Typography, Identifier Wrapping & Code/Pseudocode**:
   - Body text uses `Times New Roman 12 pt` (`sz="24"`), `1.5` line spacing; `ABSTRAK`, `ABSTRACT`, captions, table cells, and `LAMPIRAN` listings use single spacing (`line="240"`).
   - Render inline backticked identifiers (`U01`, `TERKINI`, `epc`, etc.) and `LAMPIRAN` pseudocode in regular **Times New Roman** (never monospace Courier/Consolas). Insert soft break opportunities (`\u200b`) after `_` and `/` in long technical identifiers/API paths and bibliography display URLs, attach Word Joiners (`\u2060`) before trailing punctuation, and absorb tight outer parentheses around inline math (`($...$)` $\rightarrow$ `$(...)$`) so LibreOffice never strands `(` at line ends.
   - Render `LAMPIRAN` subheadings left-aligned and `LAMPIRAN` pseudocode at `10 pt` (`sz="20"`) inside a multi-row 1-column bordered, lightly shaded (`#F7F7F7`) frame aligned to `tblInd="2070"` with `keepNext` on its introductory paragraph and first 3 code lines so long listings split cleanly across pages without leaving sparse intro pages.
   - Strip inline page/section citation locators (`, p. X`, `, pp. X–Y`, `, Sec. X.Y`, etc.) at build time via `strip_citation_locators()` across body paragraphs, list items, table headers/cells, and figure/table captions so compiled `.docx`/`.pdf` submissions render clean ITK Harvard `(Author, Year)` and `Author (Year)` citations per ITK Guide Section 3.6k, while retaining locators in `thesis/manuscript/*.md` for audit traceability and preserving full bibliographic page ranges in `DAFTAR PUSTAKA`. Never convert LaTeX `--` to en-dash `–` (`U+2013`), and enforce zero pre-bibliography locator leaks plus zero en-dash leaks outside `DAFTAR PUSTAKA` automatically inside `validate_docx()`.
   - Keep `DAFTAR PUSTAKA` entries atomic across page breaks via `<w:keepLines/>`.

---

## 3. Native Equations (`m:oMath`), Figures, Captions & Tables

1. **100% Native Editable Equations & Uniform Table Math Typography**:
   - Convert every display (`$$...$$`) and body inline (`$...$`) LaTeX expression to native Office Math Markup Language (`<m:oMath>`) using the recursive-descent converter in `build_docx.py`. Zero raw `$` / LaTeX tokens and zero rasterized formulas are permitted.
   - Inside body tables (`Tabel 2.1`–`Tabel 4.15`) and `DAFTAR NOTASI`, render linear `$...$` expressions (variables, subscripts `_`, superscripts `^`, Greek letters, `\log_{10}`, `\text{}`/`\mathrm{}`, operators, decimal commas, units) via `append_table_math_runs()` as native editable Word `<w:r>` runs in exact table **`Times New Roman`**, exact table `font_sz`, matching header bold weight, native `<w:vertAlign>` subscript/superscript, tight decimal commas, and upright units so LibreOffice StarMath's fixed 12 pt Cambria Math rendering never produces font-family or font-size mismatches inside tables (`Tabel 4.7`, `Tabel 4.14`, etc.). Retain `<m:oMath>` inside tables strictly for 2D/accented constructs (`\sqrt`, `\frac`, `\sum`, `\hat`, `\bar`, `\tilde`, `\overline`, `\lceil`, `\lfloor`, `\mathcal`).
   - Format display equations using the cloned center/right tab-stop row (`<m:oMath>` centered + right-aligned `(X.Y)` tag), set explicit `subHide`/`supHide` properties on `<m:nary>` (`\sum`), map `\sim` to Unicode Mathematical Tilde Operator `U+223C` (`∼`, never ASCII `~` which LibreOffice StarMath treats as whitespace), and automatically render long multi-clause display equations (`> 60` visible chars containing `\quad`, such as Equations `(4.1)`–`(4.3)`) in a borderless 2-column table (`7060 + 800 = 7860 dxa`, `tblInd="2058"`) with centered stacked math lines and a vertically centered right-aligned `(X.Y)` tag aligned strictly to body margins.
   - Set `w:firstLine="0"` (flush left, equivalent to LaTeX `\noindent`) on every body paragraph immediately following a `display_eq` block because post-equation variable definitions, matrix continuations, and immediate formula substitutions continue the same paragraph introduced above the equation, while preserving normal `630 dxa` first-line indentation on new paragraphs following figures or tables.
2. **Figures, Captions & Source Attribution**:
   - Embed active images at exact Pillow aspect ratios capped to portrait text width (`4,991,100` EMU / `5.46 in`) and balanced page height (`4,755,000` EMU / `5.20 in`), applying semantic per-figure width caps (`FIGURE_MAX_WIDTH_IN` in `build_docx.py`: `2.70–3.70 in` for square/hardware product cutouts, low-res conceptual diagrams, and tag-carrier photos; `4.20–4.90 in` for standalone site photos, flowcharts, airy architecture/elevation schematics, and `gambar-4.3-peta-2d-pengujian-black-box.png` at `4.60 in` so it fits cleanly below its introductory paragraph without forcing a page break; full `5.20–5.46 in` for dense floorplans, multi-panel charts, and UI captures), with `keepNext` on the image paragraph and `keepLines` + `after="120"` on the caption paragraph.
   - Pair dedicated figure-discussion paragraphs with their immediately following figure via `<w:keepNext/>` + `<w:keepLines/>` **strictly inside sequential single-figure galleries** (preceded by `fig_cap` or starting a sequential `para -> image -> fig_cap -> para -> image` gallery, tall figure `>= 4.40 in`, short dedicated paragraph `<= 780` chars that does not reference the preceding figure or any table, `est_para_in + img_h_in <= 8.95 in` — such as `Gambar 4.24`–`4.32`) so general academic prose always flows naturally into remaining page space without bottom voids while sequential UI walkthroughs stay paired 1:1 on the same page.
   - Merge trailing `*(Sumber: ...)*` lines inline at the end of centered figure captions as `(Author, Year)` with inline citation locators and `telah diolah` stripped, while keeping `DAFTAR GAMBAR` entries free of source suffixes.
   - Omit `*(Sumber: ...)*` lines from rendered DOCX tables.
3. **Table Alignment, Borders & Wrapping Guards**:
   - Lock outer table width and indentation to match body text margins exactly: Portrait `tblW="7860"`, `tblInd="2058"`; Landscape `tblW="12780"`, `tblInd="2058"`.
   - Render thin horizontal dividers (`sz="4"`) on every data row with `sz="6"` header and final closing borders, `<w:tblHeader/>` on row 0, `<w:cantSplit/>` on every row, and a clean spacer paragraph (`line="200"`) after every table.
   - Apply font scaling (`20` half-pt for `<= 6` cols, `17` for `7` cols or landscape tables, `16` for `8`–`9` cols), content-proportional width allocation (no `24`-char cap, prioritizing compact single-line labels/headers/triples while scaling prose columns by `0.65·avg + 0.35·max`), exact Times New Roman glyph-width floors (`_tnr_text_width_dxa`) for atomic numeric+unit strings and slash-separated antenna numeric triples (`1.412 / 1.342 / 1.389`, `-76,53 / -76,75 / -76,49` joined with non-breaking `\u00a0/\u00a0` so `Tabel 4.9` and `Tabel 4.15` records stay on 1 line in Portrait), line-budgeted atomic `keepNext` only on compact short tables (`<= 5` rows and `<= 10` estimated wrapped lines, preventing tall multi-line prose tables like `Tabel 3.2` from leaving half-page voids), adaptive vertical cell padding (`32`/`36`/`45 dxa`), non-breaking hyphens/minus signs (`-\u2060`) and non-breaking numeric range hyphens (`\u2060-\u2060` between digits), non-breaking numeric units (`\u00a0m`, `\u00a0dBm`, `\u2060%`), non-breaking 2D coordinates `(x,\u00a0y)`, non-breaking short model codes (`EL\u2011UHF\u2011MT05`), and clean left alignment for left-aligned table body cells.

---

## 4. Front Matter, Cover TA (`Cover TA.pdf`) & Merged PDF Assembly

1. **Final Report Front-Matter Boundaries**:
   - Exclude Proposal-only sections (`LEMBAR PERSETUJUAN` and `3.6 Rencana Jadwal`) from Final TA builds.
   - Fit `LEMBAR PENGESAHAN`, `KATA PENGANTAR`, `ABSTRAK`, and `ABSTRACT` cleanly on **1 page each** (normalizing `Ph.D.` punctuation across abstract headers); size and position the floating transparent signature (`media/image5.png`, `behindDoc="0"`, `allowOverlap="1"`) consistently across `PERNYATAAN ORISINALITAS` (`2473900 × 1750000`, `posH=3516000`, `posV=233000`), `PERNYATAAN PERSETUJUAN PUBLIKASI` (`2233500 × 1580000`, `posH=3643000`, `posV=253000`, gap `line="380"`, name `before="140"`), and `KATA PENGANTAR` (`2092100 × 1480000`, `posH=3580000`, `posV=225000`, gap `line="410"`, name `before="300"`) so the bottom signature stem lightly touches the top of `Rizky Irswanda Ramadhana` on all three pages; keep `KATA PENGANTAR` compact (`1` heading spacer, `left="1211" hanging="360"` list indent, atomic closing-paragraph-through-signature block strictly on 1 page); keep `DAFTAR ISI` compact (`before="0"`, `line="188"`) without sparse trailing pages; merge `DAFTAR NOTASI` into a single repeating-header `Table2` (`1240/5440/1180 dxa` across `7860 dxa` with explicit `<w:tblCellMar top="10" bottom="10"/>` and `9.5 pt` body text so it spans 3 balanced pages without 1-row orphans).
2. **Cover & `RIWAYAT PENULIS` Single Source of Truth**:
   - Generate the 3-page A4 `Cover TA.pdf` (`596pt × 842pt`) via Headless Chrome (`google-chrome --headless --disable-gpu --no-pdf-header-footer --print-to-pdf`) using background banners and the 3×4 portrait photo auto-extracted via `pdfimages` from `thesis/submissions/final-report/Cover TA.pdf`.
   - Drive Page 3 (`RIWAYAT PENULIS`, `Times New Roman 10.5 pt`, `line-height: 1.45`, floated `112pt × 149.3pt` photo) strictly from `thesis/manuscript/RIWAYAT_PENULIS.md`. Index `RIWAYAT PENULIS` as the final bold `DAFTAR ISI` entry at `last_body_page + 1` without duplicating it inside the `.docx` body.
3. **Prepress PDF Merge**:
   - Split `Cover TA.pdf` via `pdfseparate` (`part-1` Sampul Luar, `part-2` Sampul Dalam, `part-3` Riwayat Penulis) and merge `[part-1, part-2, report_pdf, part-3]` with Ghostscript `-dPDFSETTINGS=/prepress -dDetectDuplicateImages=true` plus `DOCINFO` `pdfmark` into `Draft Laporan TA_Rizky Irswanda Ramadhana_11231089.pdf`.

---

## 5. Mandatory Verification & Parallel Visual QA Gate

Before declaring any submission build complete:
1. Confirm `verify_manuscript.py` passes `15/15` checks.
2. Run the two-pass LibreOffice Writer (`soffice --headless --convert-to pdf`) build and verify `Exact page_map parity: True` with `0` blank or sparse pages and `0` DOCX XML/relationship/syntax-leak errors.
3. Render all pages via `pdftoppm -png -r 150` and delegate page-by-page inspection to **4 parallel read-only visual QA subagents** returning concise text-only defect reports (keeping bulk PNGs out of the main context window). Fix every reported defect and re-verify until all pages pass cleanly.
