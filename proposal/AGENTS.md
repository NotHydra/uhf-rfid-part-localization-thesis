# Proposal DOX

## Purpose

- Own and govern modular proposal drafting, chapter compilation, academic citation integrity, and verification for the undergraduate thesis proposal (*Proposal Tugas Akhir*) under the ITK 2025 Project scheme.

## Ownership

- Own all modular proposal subchapters (`1.x`, `2.x`, `3.x`), front matter documents (`LEMBAR_PERSETUJUAN.md`, `KATA_PENGANTAR.md`, `ABSTRAK.md`, `ABSTRACT.md`, `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, `DAFTAR_NOTASI.md`), chapter orientation and index documents (`BAB_1.md`, `BAB_2.md`, `BAB_3.md`), bibliography (`DAFTAR_PUSTAKA.md`), and related artifacts in `proposal/`
- Ensure all diagrams and figures are authored in native Mermaid.js code blocks, or embedded as clean image assets under proposal/images/ when adapted directly from authoritative Gold Open Access literature with explicit source attribution
- Enforce Chapter 2 vs Chapter 3 architectural boundary: detailed implementation architecture and sequence diagrams belong exclusively to Bab 3; Bab 2 must use standard theoretical/conceptual literature diagrams (e.g., Aloraini dkk., 2022)
- Ensure all mathematical formulations adhere to LaTeX escaping standards without ASCII control characters

<a id="local-contracts"></a>

## Local Contracts

- Before proposal work, read [root authority](../AGENTS.md#core-contract), [shared manuscript rules](../MANUSCRIPT_RULES.md), and every relevant rule section. Missing dependencies block proposal work.
- Shared presentation rules retain the proposal-specific exceptions defined here.

- Maintain modular subchapters (`1.x`, `2.x`, `3.x`) and front matter documents (`LEMBAR_PERSETUJUAN.md`, `KATA_PENGANTAR.md`, `ABSTRAK.md`, `ABSTRACT.md`, `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, `DAFTAR_NOTASI.md`) as the Single Source of Truth (SSOT) for all technical content, formulas, tables, diagrams, and preliminary pages
- Front Matter Invariant: Maintain `LEMBAR_PERSETUJUAN.md`, `KATA_PENGANTAR.md`, `ABSTRAK.md`, `ABSTRACT.md`, `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, and `DAFTAR_NOTASI.md` conforming strictly to the ITK 2025 Project template. Author metadata is canonical: Rizky Irswanda Ramadhana, NIM 11231089, S.Kom, Informatika, Balikpapan 15 September 2026. `KATA_PENGANTAR.md` structures formal acknowledgments hierarchically ending with date and author block. `ABSTRAK.md` and `ABSTRACT.md` present the project summary in exactly 1 single paragraph between 200 and 350 words with up to 5 keywords (`UHF RFID, RSSI, lokalisasi part, trilaterasi, Log-Distance Path Loss`), where `ABSTRACT.md` is formatted in 100% italicized formal academic English matching the Indonesian abstract 1:1. `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, and `DAFTAR_NOTASI.md` enumerate all figures (15 items), tables (8 items), and physical variables/symbols with their descriptions and units 1:1 matching the manuscript.
- Chapter files (`BAB_1.md`, `BAB_2.md`, `BAB_3.md`) serve as clean chapter orientation entrypoints and subchapter navigation indices without duplicating modular subchapter body content
- Adhere strictly to the approved chapter structures:
  - **Chapter 1**: `1.1 Latar Belakang`; `1.2 Rumusan Masalah` (three flat ordered items, with `Objek yang Dirancang` omitted); `1.3 Tujuan` (three ordered items matching the problem statements 1:1); `1.4 Batasan Proyek` (seven flat ordered items without subcategories); `1.5 Urgensi` (exactly one cohesive academic paragraph); `1.6 Relevansi dengan Industri atau Akademik` (concise ordered items with one or two sentences each); `1.7 Kerangka Penelitian` (concise introduction and six format referensi-style stage descriptions without diagrams); `1.8 Mitra` (exactly one cohesive academic paragraph).
  - **Chapter 2**: `2.1 Penelitian Terdahulu`; `2.2 Teknologi UHF RFID`; `2.3 Internet of Things dan Integrasi Sistem Lokalisasi`; `2.4 Objek dan Lingkungan Lokalisasi`; `2.5 Lokalisasi Part Berbasis UHF RFID dan Trilaterasi Log-Distance Path Loss`; `2.6 Pengujian dan Evaluasi Sistem Lokalisasi`. Section 2.6 retains three pillars: `2.6.1 Black Box Testing` (functional verification of seven distributed IoT components, with 100% passing across defined scenarios traceable to functional requirements); `2.6.2 Evaluasi Akurasi dan Presisi Sistem Lokalisasi` (continuous 2D Euclidean error $E$, MAE/RMSE for accuracy/error, fixed-position repeated-estimate dispersion for precision, proximity to a $1 \times 1\text{ m}$ pallet in visual LOS without a rigid pass/fail threshold under Option B, and CDF excluded); `2.6.3 Parameter Kinerja dan Indikator Keberhasilan Sistem` (per-antenna calibration $n_i, \text{RSSI}_{0,i}$ with separate calibration/evaluation data, static/dynamic stability, multi-tag anti-collision completeness, and end-to-end update latency without rigid numeric pass/fail targets).
  - **Chapter 3**: `3.1 Garis Besar Proyek`; `3.2 Diagram Alir`; `3.3 Prosedur Pelaksanaan`; `3.4 Desain Sistem`; `3.5 Kebutuhan Sumber Daya`; `3.6 Rencana Jadwal Proyek`.
- Subchapter 1 Structural Invariant: Bab 1 adheres strictly to the ITK standard format: flat ordered lists for Rumusan Masalah (3 items), Tujuan (3 items matching Rumusan Masalah 1:1), and Batasan Proyek (7 items); exactly 1 unified narrative paragraph for Urgensi (`## 1.5. Urgensi`); concise ordered lists for Relevansi; format referensi-style concise stage descriptions for Kerangka Penelitian without diagrams or flowcharts (delegating full project workflow diagrams to Bab 3); exactly 1 unified narrative paragraph for Mitra (`## 1.8. Mitra`); and complete omission of "Objek yang Dirancang".
- Subchapter 2.1 Structural Invariant: Structure consists strictly of 1 opening paragraph introducing Tabel 2.1, Tabel 2.1 with 5 canonical columns (`No.`, `Peneliti/Sumber`, `Fokus Kajian`, `Metode/Temuan Utama`, `Keterkaitan dengan Penelitian`) and exactly 5 literature rows (no row 6), and 1 closing synthesis paragraph formulating the research gap.
- Subchapter 3 Structural Invariant: Bab 3 adheres strictly to Zaky and format referensi standard formats: Subchapter 3.1 introduces the high-level project narrative across physical sensing, edge computing, middleware, and dashboard presentation without diagrams or flowcharts. Subchapter 3.2 is structured as a unified two-column project flowchart with on-page connector A and decision loop (Gambar 3.1 Diagram Alir Proyek, authored in `proposal/diagrams/research.drawio`) followed by narrative descriptions of each stage framed consistently around project execution (`pelaksanaan proyek`) without 3.2.1/3.2.2 subheadings (Pola 94). Subchapter 3.3 introduces system requirements analysis in structured tables (Tabel 3.1 Functional Requirements & Tabel 3.2 Non-Functional Requirements with unified column headers: `Kode Kebutuhan`, `Nama Kebutuhan`, `Deskripsi Spesifikasi`), followed by data processing procedures across 4 operational phases as pure narrative paragraphs without H4 subheadings in Subchapter 3.3.2 (purging redundant technical processing flowcharts), and 5 testing procedures in Subchapter 3.3.3 written strictly as pure academic narrative paragraphs without H4 subheadings, presentation bullet points, or bold labels (purging isolation variable matrix tables per Pola 98). Subchapter 3.4 presents distributed system architecture (3.4.1, Gambar 3.2 Diagram Arsitektur Sistem, authored in `proposal/diagrams/system-architecture.drawio` and exported to `proposal/images/gambar-3.2-diagram-arsitektur-sistem.png`), spatial antenna layout (3.4.2, Gambar 3.3 Diagram Tata Letak Spasial Penempatan Tiga Antena Perimeter, 2D orthogonal CAD layout image `proposal/images/gambar-3.3-tata-letak-antena.png`), relational database ERD (3.4.3, Gambar 3.4 Entity Relationship Diagram, authored in `proposal/diagrams/erd-database.drawio` and exported to `proposal/diagrams/erd-database.png` / `proposal/images/gambar-3.4-erd-database.png`), system communication contracts (3.4.4, MQTT telemetry & HTTP REST API formatted as pure academic narrative paragraphs without raw JSON code blocks and without H4 subheadings), and user interface designs (3.4.5 Desain Antarmuka Pengguna, Gambar 3.5 Mockup Dasbor Pemantauan Spasial 2D, Gambar 3.6 Mockup Registrasi dan Penautan Part Perangkat Genggam, Gambar 3.7 Mockup Riwayat dan Pelacakan Spasial Part formatted as pure narrative paragraphs embedding native Mermaid UI wireframe layouts without H4 subheadings), purging redundant LDPL computational flowcharts per Cross-Chapter Deduplication Invariant. Subchapter 3.5 combines hardware and physical materials into 3.5.2 (Tabel 3.3, 7 items, RF coaxial cables of 5 m and 10 m as prescribed in the original ODT-alignment clause, purging auxiliary brackets/laser meters/dummy loads per Pola 97), presents software as a structured table in 3.5.3 (Tabel 3.4, 13 items as prescribed in the original ODT-alignment clause), and completely eliminates the budget estimate (RAB). Subchapter 3.6 adheres strictly to format referensi-style layout: exactly 1 introductory paragraph directly followed by a flat monthly matrix table (Tabel 3.5 Rencana Jadwal Kegiatan, 12 concise items as prescribed in the original ODT-alignment clause) across months 1–5 (July–November 2026) without Roman numeral phase rows or milestone diagrams.
- Cross-Chapter Deduplication Invariant: Subchapter 3.3 focuses strictly on system requirements (3.3.1), technical data processing procedures (3.3.2), and system evaluation procedures (3.3.3); Subchapter 3.4 focuses on structural architectures, spatial layout, database ERD, communication contracts, and UI mockups, delegating mathematical LDPL trilateration to Subchapter 2.5 and processing flowcharts to 3.3.2; project timeline calendar is owned exclusively by Subchapter 3.6 (Tabel 3.5). Subchapter 1.6.2 excludes bibliographic meta-commentary.
- Mathematical Equation Tagging & Cross-Chapter Parity Invariant: Display equations in Bab 2 are explicitly numbered sequentially from (2.1) to (2.10) using `\tag{2.x}` (Persamaan 2.1 truncated mean, 2.2 LDPL, 2.3 distance inversion, 2.4 trilateration circles, 2.5 LLS closed-form solver, 2.6 nonlinear geometric range error cost function $f(x, y)$ [Stefanoni dkk., 2025, p. 27], 2.7 Euclidean distance error $E$, 2.8 MAE, 2.9 RMSE, and 2.10 sample standard deviation repeatability precision [Illowsky dan Dean, 2023, p. 109]), matching the explicit cross-chapter references in Subchapter 3.3 (Persamaan 2.6, 2.7, 2.8, 2.9, 2.10) 1:1 without gaps or phantom citations.
- Whitespace Hygiene Invariant: Zero trailing whitespace across all markdown files, verified via `git diff --check`.
- Positive Canonical Specification: State contracts and specifications positively and definitively; strictly purge historical terms (`machine queue`, `antrean mesin`) and enforce continuous 2D $(x,y)$ coordinate localization in the PT Komatsu Remanufacturing Asia Pre-Machining Area ($13.00\text{ m} \times 7.00\text{ m}$ active working area, open bay layout without enclosing walls)
- Hardware Variant Invariant: Specify the fixed reader as the Chainway URA4 running Android 13.
- Main Gate Reader Demarcation: Mention the Main Gate reader (Electron HW-VX6346KL-V1 via Mini-PC) briefly in Subchapters 1.4 and 3.4 strictly as external context for factory-level building presence checkpoints; always explicitly bound it as outside the thesis scope, and exclude it from the thesis Bill of Materials (Tabel 3.3).
<a id="coordinate-validation"></a>

- Enforce deterministic continuous 2D localization using Log-Distance Path Loss (LDPL) trilateration and signal filtering. Attribute overlapping time-window segmentation to Tong dkk. (2018, p. 5), the alpha-trimmed mean formula and integer rounding to Iannizzotto dkk. (2022, p. 10), the passive RFID LDPL model and its correct distance inversion to Pereira (2025, p. 14), circle subtraction and the two-dimensional matrix solution to Jo and Kim (2018, p. 5), Euclidean positioning error to Dahiya dkk. (2026, p. 5, Eq. 3) using the source's $E$, $(\tilde{x},\tilde{y})$, and $(x,y)$ notation, localization accuracy metrics (MAE, RMSE) to Yu dkk. (2026, p. 14), nonlinear geometric range error cost function to Stefanoni dkk. (2025, p. 27, Eq. 32), localization repeatability testing to Schyga dkk. (2022, p. 20), and sample standard deviation mathematical formulation to Illowsky dan Dean (2023, p. 109). Treat the 20% trimming proportion, minimum sample count, time-window duration, geometric threshold, and status timeouts as provisional research parameters. Calibrate $n_i$ and $\text{RSSI}_{0,i}$ per antenna using data separated from evaluation points. Preserve raw coordinates and reject out-of-bounds estimates instead of projecting them into the valid area for scientific evaluation.
- Atomic Technology Separation (Pola 92): In software resource tables (Tabel 3.4), strictly separate every operating system, programming language, framework, UI library, and SDK into an independent atomic row with its own specific system function; merge version/specs into the software name column yielding a lean 3-column table (13 atomic rows).
- Lean Table Subchapter Conclusion (Pola 93): Subchapters presenting technical resource tables (Subchapter 3.5) or schedule matrices (Subchapter 3.6) must not terminate with generic filler paragraphs (such as Docker Compose summaries or schedule commitments); conclude cleanly and definitively on the table itself.
- Two-Column Symmetrical Flowchart & Draw.io Preservation (Pola 94): Subchapter 3.2 project flowchart follows a symmetrical two-column layout with on-page circle connector A and decision diamond ("Hasil Valid?"), preserved as valid Draw.io XML at `proposal/diagrams/research.drawio` and exported to `proposal/diagrams/research.png`, followed by unified sequential narrative stage descriptions framed around project execution (`pelaksanaan proyek`) without numbered 3.2.1/3.2.2 subheadings.
- Coaxial Cable Specification (Pola 95): RF coaxial cables connecting reader to antennas are specified with a nominal length of $5\text{ m}$ ($50\ \Omega$, TNC to SMA, RG-58) conforming strictly to Tabel 3.3 in the submitted project proposal. Reader Chainway URA4 is housed in an industrial IP65/IP66 enclosure at the base of the northwest Antenna 2 pole $\mathbf{r}_0 = (0{,}20\text{ m}, 6{,}50\text{ m})$ at $0{,}20\text{ m}$ elevation, controlling an isosceles right triangle antenna baseline $L = 3{,}40\text{ m}$ consisting of Antenna 2 $(0{,}20\text{ m}, 6{,}50\text{ m})$, Antenna 3 $(3{,}60\text{ m}, 6{,}50\text{ m})$, and Antenna 1 $(0{,}20\text{ m}, 3{,}10\text{ m})$ at $1{,}20\text{ m}$ elevation. Minimum geometric cable route of $4{,}80\text{ m}$ via floor drive-over ramps leaves a $20\text{ cm}$ arithmetic margin to the $5{,}00\text{ m}$ limit, with exact installed assembly, bend radii, and K3 approval governed by field survey gates OI-URA4-003 and OI-URA4-007.
- Lean Monthly Schedule Matrix (Pola 96): Subchapter 3.6 presents the project schedule as a lean flat monthly matrix in Tabel 3.5 (12 activities aligned directly with the stages in proposal/diagrams/research.drawio across Months 1-5, July-November 2026) preceded by exactly 1 introductory paragraph without Roman numeral phase rows or milestone diagrams.
- Pure BoM Scoping (Pola 97): Hardware resource table (Tabel 3.3) is strictly scoped to 7 core localization items (purging auxiliary tools, dummy loads, structural clamps, and SBCs), and the budget estimate (RAB) table is completely eliminated.
- Pure Narrative Structuring & Anti-Bulleting Invariant (Pola 98): Enforce 100% continuous academic narrative paragraphs across Chapter 3 procedures (3.3.2 operational phases, 3.3.3 testing procedures), system design introductions (3.4), database entity reviews (3.4.3), communication contracts (3.4.4), and user interface designs (3.4.5); strictly prohibit presentation bullet lists (`-`), bold bullet headers (`- **Tujuan**:`, `- **Langkah Kerja**:`, `- **Kriteria Keberhasilan**:`, `*Uji ...*`), vertical numbered lists in subchapter intros or database entity descriptions, and letter-prefixed subheadings (`A.`, `B.`, `C.`), standardizing hierarchical numbered subheadings or seamless paragraph introductions without H4 subheadings in 3.3.2, 3.3.3, 3.4.4, and 3.4.5.
- Dynamic Workspace Parity Extraction & Document Sync Invariant (Pola 122): When synchronizing, auditing, or updating external document formats (such as Microsoft Word `.docx` or LibreOffice `.odt`) against the proposal manuscript, agents must dynamically extract paragraphs, headings, tables, and specifications directly from the canonical modular Markdown files under `proposal/` as the Single Source of Truth (SSOT). Hardcoding narrative text, table rows, or architectural descriptions into synchronization scripts is strictly prohibited. Verification must guarantee character-level and structural parity between the external document and the Markdown source.
- Front & Back Matter Typographical and Structural Parity Invariant (Pola 123): All preliminary front-matter documents (KATA PENGANTAR, ABSTRAK, ABSTRACT, DAFTAR GAMBAR, DAFTAR TABEL, DAFTAR NOTASI) and concluding back-matter (DAFTAR PUSTAKA) across the thesis proposal must maintain 100% typographical, structural, and metadata parity with the canonical workspace Markdown files: (1) Advisor credentials must include terminal periods (`Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.`); (2) Foreign technical terms in figure and table lists must preserve italics (`*Modulated Backscatter*`, `*Internet of Things*`, `*Part-Associated Tag Carrier*`, `*Functional Requirements*`, `*Non-Functional Requirements*`); (3) Anchored drawing shapes (e.g. signature image `image7.png`) and section break properties (`w:sectPr`) in WordprocessingML must be preserved without displacement; (4) Mathematical symbols and delimiters in DAFTAR NOTASI must use native OMML structures with exact delimiter brackets (`<m:d>` for `{1, 2, 3}`, `(x, y)`, `[x, y]^T`).
- LaTeX-Aware Numeric Auditing & Remote Issue Sync Invariant (Pola 124): When auditing, synchronizing, or verifying numerical specifications (such as facility dimensions, coordinate bounds, and timeout intervals) across technical documentation, code, and GitHub issues: (1) Search patterns and linters must account for LaTeX mathematical grouping syntax (e.g. `$13{,}00\text{ m}$`, `$13{,}249\text{ m}$`) using token-tolerant regular expressions rather than literal plain string matching; (2) When synchronizing remote GitHub issue bodies from local issue drafts (`traceability-docs/issues/.../*.md`), the YAML frontmatter block (`--- local_id: ... ---`) must be strictly stripped so the remote body begins cleanly with the markdown brief; (3) Formal adjustments to open gates or coordinate parameters must be accompanied by authoritative requirement-update comments on affected GitHub issues to maintain an immutable audit trail; (4) All git modifications in local repositories remain unstaged/uncommitted until explicit human instructions are provided, regardless of automated review approvals.
- Ungrounded Mathematical Index Purging & End-to-End Notation Grounding Parity Invariant (Pola 125): In narrative prose and mathematical models across proposal chapters: (1) Zero Phantom Index: strictly prohibit appending ungrounded or undefined mathematical indices (such as `$k$` to `kode EPC *part*`) to concepts or objects that are uniquely identified by physical string attributes (EPC); (2) Notation Grounding: every variable and index appearing in the narrative prose must be explicitly bound and defined in its accompanying display equation; (3) Table Parity: preliminary front matter `DAFTAR_NOTASI.md` must maintain 100% bi-directional parity with the active display equations and narrative descriptions in Chapters 2 and 3, purging stale or superseded variables (such as legacy $k$ and $\overline{\text{RSSI}}_k$) and registering active parameters ($q$, $\lceil \alpha q \rceil$, $\overline{\text{RSSI}}_i$).
- Multi-Sentence Paragraph Structural Hygiene Invariant (Pola 126): Every narrative paragraph throughout the academic proposal manuscript (Chapters 1, 2, and 3), including introductory lead-ins before figures, tables, and subchapter conclusions, must contain at least two complete, well-formed academic sentences (comprising a topic sentence and supporting explanatory/contextual sentences). Single-sentence paragraphs (*orphan lead-in pointers*) are strictly prohibited as they violate formal academic Indonesian prose hygiene. Supporting sentences must provide substantive technical justification or operational context without introducing prohibited deterministic claim verbs (`menjamin`, `memastikan`, `dapat dipertahankan secara konsisten`) or violating lean table conclusion boundaries (Pola 93).
  - *Display Math Block Cohesion Exception*: Sentences introducing display mathematical formulas (`$$...$$`) directly followed by parameter/notation definitions (`Pada Persamaan (X.Y), ...`) structurally and syntactically constitute a single cohesive mathematical paragraph. The text preceding display math is not an isolated paragraph and must not be padded with synthetic filler sentences.
  - *Software Framework Loanword Italicization Invariant*: References to application frameworks (e.g., Laravel, FastAPI, Vue.js, Tailwind CSS) in narrative prose and resource tables must consistently use the standardized, italicized technical term `*framework*` / `*framework* aplikasi` rather than literal Indonesian `kerangka kerja aplikasi` or unitalicized `Framework`.
- Concrete Engineering Functional Diction Invariant (Pola 127): In technical descriptions of distributed system architecture, communication contracts, and software integration (Subchapter 3.4.4): strictly prohibit using abstract enterprise buzzwords such as `interoperabilitas` to describe internal communication contracts between researcher-built subsystems. Use concrete engineering functionality (`menjaga keandalan pertukaran data antarkomponen`) that accurately describes payload validation, message formats, and data integrity.
- Zero-Parentheses Invariant in Core Research Questions (Pola 130): In Subchapter 1.2 Rumusan Masalah and Subchapter 1.3 Tujuan, strictly prohibit using parentheses `(` and `)` to introduce metric names, abbreviation expansions, or experimental ranges. Metrics must be integrated using natural academic prepositional phrasing (e.g., `berdasarkan *Mean Absolute Error* dan *Root Mean Square Error*`), and tiered intervals must be stated directly in prose (e.g., `variasi kepadatan bertingkat 20, 50, hingga 100 *tag* aktif simultan`).
- Lean Problem Statement Scoping & Untangled Comparative Clauses (Pola 131): Research questions in Subchapter 1.2 and objectives in Subchapter 1.3 must focus strictly on the core technical and scientific system problem without cluttering sentences with micro-implementation details (such as crane clearance heights, telemetry aggregation protocols, or continuous 2D coordinate formulas). Comparative questions must not stack multiple "terhadap" clauses; unpack them cleanly into: (1) what parameter values are extracted via field calibration, and (2) how the comparative accuracy of the calibrated model evaluates against the theoretical baseline across actual distances.
- Conjunction Anti-Repetition Harmony in Mathematical Clauses (Pola 132): When a clause already contains a mathematical or parameter pair linked by "dan" (such as `$n$ dan $\text{RSSI}_0$`), do not link the subsequent subordinate clause with `, dan bagaimana...`. Standardize to `, serta bagaimana...` or equivalent coordinating conjunctions to maintain sentence euphony and prevent conjunction fatigue.
- Subchapter 1.1 Eight-Paragraph Deductive Funnel Invariant (Pola 133): Subchapter 1.1 Latar Belakang maintains an immutable 8-paragraph structure organized in a deductive inverted pyramid: P1 Industrial Context & Partner Profile; P2 Physical Environment & Open Bay Characteristics; P3 Field Problem Statement & Operational Downtime; P4 Proposed Solution & Passive UHF RFID Introduction; P5 Comparative Justification vs Computer Vision & Active RF/BLE; P6 Electromagnetic Propagation Challenges in Heavy Metal; P7 Theoretical LDPL Model Failure & Empirical Calibration Need; P8 Proposed Engineering Architecture & Thesis Contribution Synthesis. Merging or reducing these paragraphs is strictly prohibited as each paragraph directly defends an explicit thesis examination defense boundary.
- Grounded Technology Justification & Single-Source Comparative Invariant (Pola 134): In Subchapter 1.1 Paragraph 5 and any comparative justification sections across the proposal: (1) every technical assertion contrasting competing tracking technologies (computer vision, BLE/Active RFID, and passive UHF RFID) must be explicitly substantiated with authoritative Gold Open Access peer-reviewed literature citations and exact page/section locators; (2) strictly enforce the Single Primary Reference per Sub-Claim rule (exactly one primary reference source per sub-claim without semicolon-joined multi-citations); (3) maintain lean, streamlined sentence structures that eliminate redundant padding words (`juga`, `secara signifikan`, `sangat`, `penggunaan`) while preserving formal technical English loanwords in italics (`*computer vision*`, `*Line-of-Sight* (LOS)`, `*Bluetooth Low Energy* (BLE)`, `*Active RFID*`, `*zero maintenance*`).
- Narrative Parentheses Elimination & Industrial Diction Simplification Invariant (Pola 135): (1) Parentheses Elimination: Strictly prohibit using parentheses `(` and `)` for operational test intervals (e.g. replace `(interval 20, 50, ...)` with `pada tingkatan 20, 50, ...`), secondary physical dimensions (e.g. replace `selebar $9\text{ cm}$ ($0{,}09\text{ m}$)` with `selebar $9\text{ cm}$ atau $0{,}09\text{ m}$`, and `(luas area $91{,}00\text{ m}^2$)` with `dengan luas area $91{,}00\text{ m}^2$`), or parenthetical examples in running text; integrate them naturally into fluent prose sentences. Parentheses are reserved strictly for academic citations, official acronym abbreviations on first mention, equation numbers, and mathematical notation. (2) Administrative & Fault Tolerance Diction: Simplify administrative clauses regarding industrial partnerships and internal data confidentiality by eliminating bureaucratic expressions (`dilaksanakan bekerja sama`, `di mana nilai metrik`). Unpack complex fault-tolerance and observation status mechanisms into step-by-step, plain sentences without parentheses. (3) Physical Part Focus: Confine part descriptions strictly to the physical and electromagnetic properties of high-conductivity ferromagnetic metals (permeability, conductivity, reflection, eddy currents, detuning) and eliminate non-essential mechanical part names (shafts, flywheels, cylinders, articulation pins). (4) Rigorous Theory Grounding: Ensure every technical parameter and theoretical assertion in Chapter 2 is grounded with authoritative primary citations while strictly eliminating deterministic claim verbs (`menjamin`, `memastikan`, `dapat dipertahankan secara konsisten`).
- Continuous Narrative Paragraph & Presentation-List Elimination Invariant (Pola 136): (1) Numbered List Prohibition in Technical Narrative: In procedural descriptions (such as testing scenarios in Subchapter 3.3) and system design narratives (such as API abnormal condition handling in Subchapter 3.4), strictly prohibit formatting technical classifications, scenario variations, or error-handling flows as presentation-style numbered lists (`1. ... 2. ...`) or bulleted lists with bold/parenthetical headers. (2) Continuous Narrative Integration: Convert classifications and conditions into cohesive, multi-sentence academic narrative paragraphs using fluid transitional conjunctions (`Pada skenario pertama, ... Sementara itu, pada skenario kedua, ...` or `Kondisi pertama adalah ... Kondisi kedua adalah ...`). (3) Colon Elimination: Strictly prohibit colons (`:`) within narrative sentences to introduce classifications; join clauses with natural conjunctions or separate them into complete independent sentences. (4) Slash Elimination: Strictly prohibit slashes (`/`) between alternative terms or designations in narrative body text; use descriptive conjunctions (`atau`, `serta`) or natural prepositional phrases.

<a id="proposal-structure"></a>

## Additional Proposal Contracts

<a id="proposal-structure-approved-chapter-2-final-structure-user-approved"></a>

Approved Chapter 2 Final Structure (User Approved): 2.1 Previous Studies (*Penelitian Terdahulu*);

Original locators: `AGENTS.md:139`.

<a id="proposal-structure-2-2-uhf-rfid-technology-teknologi-uhf-rfid"></a>

2.2 UHF RFID Technology (*Teknologi UHF RFID*);

Original locators: `AGENTS.md:139`.

<a id="proposal-structure-2-3-internet-of-things-and-localization-system-integration-internet-of-things-dan-integrasi-si"></a>

2.3 Internet of Things and Localization System Integration (*Internet of Things dan Integrasi Sistem Lokalisasi*);

Original locators: `AGENTS.md:139`.

<a id="proposal-structure-2-4-localization-objects-and-environment-objek-dan-lingkungan-lokalisasi"></a>

2.4 Localization Objects and Environment (*Objek dan Lingkungan Lokalisasi*);

Original locators: `AGENTS.md:139`.

<a id="proposal-structure-2-5-part-localization-based-on-uhf-rfid-and-log-distance-path-loss-trilateration-lokalisasi-pa"></a>

2.5 Part Localization Based on UHF RFID and Log-Distance Path Loss Trilateration (*Lokalisasi Part Berbasis UHF RFID dan Trilaterasi Log-Distance Path Loss*);

Original locators: `AGENTS.md:139`.

<a id="proposal-structure-2-6-localization-system-testing-and-evaluation-pengujian-dan-evaluasi-sistem-lokalisasi-subc"></a>

2.6 Localization System Testing and Evaluation (*Pengujian dan Evaluasi Sistem Lokalisasi*). Subchapter 2.6 canonical three-pillar breakdown: 2.6.1 *Black Box Testing* (functional and end-to-end integration verification across 7 distributed IoT modules with a 100% pass criterion across defined functional test scenarios traceable to system functional requirements), 2.6.2 Evaluasi Akurasi dan Presisi Sistem Lokalisasi (continuous 2D Euclidean position error $E$, MAE and RMSE as accuracy/error metrics, and repeated fixed-position dispersion as the precision metric, evaluating proximity to a $1 \times 1\text{ m}$ pallet within visual LOS without a rigid pass/fail cutoff per Option B; CDF purged per advisor alignment), and 2.6.3 Parameter Kinerja dan Indikator Keberhasilan Sistem (per-antenna empirical calibration $n_i, \text{RSSI}_{0,i}$ using data separated from evaluation points, static and dynamic stability, multi-tag density stress testing evaluating anti-collision completeness, and real-time end-to-end update latency responsivity without rigid pass/fail target numbers).

Original locators: `AGENTS.md:139`.

<a id="proposal-structure-subchapter-1-structural-invariant"></a>

*Subchapter 1 Structural Invariant*: Bab 1 adheres strictly to the ITK standard format: flat ordered lists for Rumusan Masalah (3 items), Tujuan (3 items matching Rumusan Masalah 1:1), and Batasan Proyek (7 items);

Original locators: `AGENTS.md:140`.

<a id="proposal-structure-exactly-1-unified-narrative-paragraph-for-urgensi-1-5-urgensi"></a>

exactly 1 unified narrative paragraph for Urgensi (`## 1.5. Urgensi`);

Original locators: `AGENTS.md:140`.

<a id="proposal-structure-concise-ordered-lists-for-relevansi"></a>

concise ordered lists for Relevansi;

Original locators: `AGENTS.md:140`.

<a id="proposal-structure-referensi-format-style-concise-stage-descriptions-for-kerangka-penelitian-without-diagrams-or-flowcharts"></a>

format referensi-style concise stage descriptions for Kerangka Penelitian without diagrams or flowcharts (delegating full project workflow diagrams to Bab 3);

Original locators: `AGENTS.md:140`.

<a id="proposal-structure-exactly-1-unified-narrative-paragraph-for-mitra-1-8-mitra"></a>

exactly 1 unified narrative paragraph for Mitra (`## 1.8. Mitra`);

Original locators: `AGENTS.md:140`.

<a id="proposal-structure-and-complete-omission-of-objek-yang-dirancang"></a>

and complete omission of "Objek yang Dirancang".

Original locators: `AGENTS.md:140`.

<a id="proposal-structure-subchapter-2-1-structural-invariant"></a>

*Subchapter 2.1 Structural Invariant*: Subchapter 2.1 (*Penelitian Terdahulu*) adheres strictly to a 3-part lean structure: exactly 1 opening introductory paragraph $\to$ Tabel 2.1 $\to$ exactly 1 closing synthesis paragraph formulating the specific research gap. Tabel 2.1 must have exactly 5 columns (`No.`, `Peneliti/Sumber`, `Fokus Kajian`, `Metode/Temuan Utama`, `Keterkaitan dengan Penelitian`) and exactly 5 literature rows (Stefanoni dkk., 2025; Tong dkk., 2018; Cannizzaro dkk., 2020; Shi dkk., 2020; Zhang dkk., 2021). A 6th row or arbitrary additional rows are strictly prohibited.

Original locators: `AGENTS.md:141`.

<a id="proposal-structure-subchapter-3-structural-invariant"></a>

*Subchapter 3 Structural Invariant*: Bab 3 adheres strictly to Zaky and format referensi standard formats: Subchapter 3.1 introduces the high-level project narrative across physical sensing, edge computing, middleware, and dashboard presentation without diagrams or flowcharts. Subchapter 3.2 is structured as a unified two-column project flowchart with on-page connector A and decision loop (Gambar 3.1 Diagram Alir Proyek, authored in `proposal/diagrams/research.drawio`) followed by narrative descriptions of each stage framed consistently around project execution (*pelaksanaan proyek*) without 3.2.1/3.2.2 subheadings (Pola 94). Subchapter 3.3 introduces system requirements analysis in structured tables (Tabel 3.1 Functional Requirements & Tabel 3.2 Non-Functional Requirements with unified column headers: `Kode Kebutuhan`, `Nama Kebutuhan`, `Deskripsi Spesifikasi`), followed by data processing procedures across 4 operational phases as pure narrative paragraphs without H4 subheadings in Subchapter 3.3.2 (purging redundant technical processing flowcharts), and 5 testing procedures in Subchapter 3.3.3 written strictly as pure academic narrative paragraphs without H4 subheadings, presentation bullet points, or bold labels (purging isolation variable matrix tables per Pola 98). Subchapter 3.4 presents distributed system architecture (3.4.1, Gambar 3.2 Diagram Arsitektur Sistem, authored in `proposal/diagrams/system-architecture.drawio` and exported to `proposal/images/gambar-3.2-diagram-arsitektur-sistem.png`), spatial antenna layout (3.4.2, Gambar 3.3 Diagram Tata Letak Spasial Penempatan Tiga Antena Perimeter, 2D orthogonal CAD layout image `proposal/images/gambar-3.3-tata-letak-antena.png`), relational database ERD (3.4.3, Gambar 3.4 Entity Relationship Diagram, authored in `proposal/diagrams/erd-database.drawio` and exported to `proposal/diagrams/erd-database.png` / `proposal/images/gambar-3.4-erd-database.png`) with entity descriptions formulated as cohesive narrative prose, system communication contracts (3.4.4, MQTT telemetry & HTTP REST API formatted as pure academic narrative paragraphs without raw JSON code blocks and without H4 subheadings), and user interface designs (3.4.5 Desain Antarmuka Pengguna, Gambar 3.5 Mockup Dasbor Pemantauan Spasial 2D, Gambar 3.6 Mockup Registrasi dan Penautan Part Perangkat Genggam, Gambar 3.7 Mockup Riwayat dan Pelacakan Spasial Part formatted as pure narrative paragraphs embedding native Mermaid UI wireframe layouts without H4 subheadings), purging redundant LDPL computational flowcharts per Cross-Chapter Deduplication Invariant and eliminating letter-prefixed subheadings (Pola 98). Subchapter 3.5 combines hardware and physical materials into 3.5.2 (Tabel 3.3, 7 items, RF coaxial cables of 5 m and 10 m as prescribed in the original ODT-alignment clause, purging auxiliary brackets/laser meters/dummy loads per Pola 97), presents software as a lean 3-column structured table in 3.5.3 (Tabel 3.4, 13 items as prescribed in the original ODT-alignment clause), ends cleanly without filler paragraphs (Pola 93), and completely eliminates the budget estimate (RAB) (Pola 97). Subchapter 3.6 adheres strictly to format referensi-style layout: exactly 1 introductory paragraph directly followed by a flat monthly matrix table (Tabel 3.5 Rencana Jadwal Kegiatan, 12 concise items as prescribed in the original ODT-alignment clause) across months 1–5 (July–November 2026) without Roman numeral phase rows or milestone diagrams (Pola 96).

Original locators: `AGENTS.md:142`.

<a id="proposal-structure-cross-chapter-deduplication-invariant"></a>

*Cross-Chapter Deduplication Invariant*: Strictly avoid verbatim duplication of content across proposal chapters. Specifically:

Original locators: `AGENTS.md:143`.

<a id="proposal-structure-subchapter-3-3-prosedur-pelaksanaan-owns-system-requirements-3-3-1-procedural-technical-wo"></a>

Subchapter 3.3 (*Prosedur Pelaksanaan*) owns system requirements (3.3.1), procedural technical workflows (3.3.2), and experimental testing/evaluation procedures (3.3.3) only; it must never duplicate the project execution calendar, week-by-week activities, and milestones, which belong exclusively to Subchapter 3.6 (*Rencana Jadwal Proyek* / Tabel 3.5).

Original locators: `AGENTS.md:144`.

<a id="proposal-structure-subchapter-1-6-2-relevansi-dengan-pengembangan-akademik-must-detail-substantive-scientific-an"></a>

Subchapter 1.6.2 (*Relevansi dengan Pengembangan Akademik*) must detail substantive scientific and pedagogical contributions only (e.g. applied IIoT research, empirical comparative evaluation); meta-commentary regarding bibliographic compliance (such as adherence to $\ge 2018$ Gold Open Access citation standards) is strictly prohibited from being presented as an academic project contribution.

Original locators: `AGENTS.md:145`.

<a id="proposal-structure-subchapter-1-5-2-urgensi-akademik-must-avoid-repetitive-urgency-items-combine-related-empiri"></a>

Subchapter 1.5.2 (*Urgensi Akademik*) must avoid repetitive urgency items; combine related empirical propagation calibration aspects into a single coherent urgency pillar.

Original locators: `AGENTS.md:146`.

<a id="proposal-structure-proposal-front-matter-invariant"></a>

*Proposal Front Matter Invariant*: Maintain modular front matter documents (`proposal/LEMBAR_PERSETUJUAN.md`, `proposal/KATA_PENGANTAR.md`, `proposal/ABSTRAK.md`, `proposal/ABSTRACT.md`, `proposal/DAFTAR_ISI.md`, `proposal/DAFTAR_GAMBAR.md`, `proposal/DAFTAR_TABEL.md`, and `proposal/DAFTAR_NOTASI.md`) in accordance with the ITK 2025 Project template. `KATA_PENGANTAR.md` features formal acknowledgments with hierarchical ordering and closing date/author block. `ABSTRAK.md` and `ABSTRACT.md` provide a comprehensive project summary in exactly 1 single paragraph between 200 and 350 words accompanied by up to 5 keywords, with `ABSTRACT.md` formatted in 100% italicized formal academic English matching the Indonesian abstract 1:1. `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, and `DAFTAR_NOTASI.md` enumerate all figures (15 items), tables (8 items), and physical variables/symbols with their descriptions and units 1:1 matching the manuscript.

Original locators: `AGENTS.md:147`.

<a id="proposal-structure-mathematical-equation-tagging-cross-chapter-parity-invariant"></a>

*Mathematical Equation Tagging & Cross-Chapter Parity Invariant*: Display equations in Bab 2 are explicitly numbered sequentially from (2.1) to (2.10) using `\tag{2.x}` (Persamaan 2.1 truncated mean, 2.2 LDPL, 2.3 distance inversion, 2.4 trilateration circles, 2.5 LLS closed-form solver, 2.6 nonlinear geometric range error cost function $f(x, y)$ [Stefanoni dkk., 2025, p. 27], 2.7 Euclidean distance error $E$, 2.8 MAE, 2.9 RMSE, and 2.10 sample standard deviation repeatability precision [Illowsky dan Dean, 2023, p. 109]), matching the explicit cross-chapter references in Subchapter 3.3 (Persamaan 2.6, 2.7, 2.8, 2.9, 2.10) 1:1 without gaps or phantom citations.

Original locators: `AGENTS.md:148`.

<a id="proposal-structure-project-schedule"></a>

Project Schedule: Spans calendar year **2026** (Phases 1–5: July 13, 2026 to November 17, 2026).

Original locators: `AGENTS.md:149`.

<a id="proposal-structure-dynamic-workspace-parity-extraction-document-sync-invariant-pola-122"></a>

Dynamic Workspace Parity Extraction & Document Sync Invariant (Pola 122): When synchronizing, auditing, or updating external document formats (such as Microsoft Word `.docx` or LibreOffice `.odt`) against the proposal manuscript, agents must dynamically extract paragraphs, headings, tables, and specifications directly from the canonical modular Markdown files under `proposal/` as the Single Source of Truth (SSOT). Hardcoding narrative text, table rows, or architectural descriptions into synchronization scripts is strictly prohibited. Verification must guarantee character-level and structural parity between the external document and the Markdown source.

Original locators: `AGENTS.md:168`.

<a id="proposal-structure-front-back-matter-typographical-and-structural-parity-invariant-pola-123"></a>

Front & Back Matter Typographical and Structural Parity Invariant (Pola 123): All preliminary front-matter documents (KATA PENGANTAR, ABSTRAK, ABSTRACT, DAFTAR GAMBAR, DAFTAR TABEL, DAFTAR NOTASI) and concluding back-matter (DAFTAR PUSTAKA) across the thesis proposal must maintain 100% typographical, structural, and metadata parity with the canonical workspace Markdown files: (1) Advisor credentials must include terminal periods (`Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.`);

Original locators: `AGENTS.md:169`.

<a id="proposal-structure-2-foreign-technical-terms-in-figure-and-table-lists-must-preserve-italics-modulated-backscat"></a>

(2) Foreign technical terms in figure and table lists must preserve italics (`*Modulated Backscatter*`, `*Internet of Things*`, `*Part-Associated Tag Carrier*`, `*Functional Requirements*`, `*Non-Functional Requirements*`);

Original locators: `AGENTS.md:169`.

<a id="proposal-structure-3-anchored-drawing-shapes-e-g-signature-image-image7-png-and-section-break-properties-w"></a>

(3) Anchored drawing shapes (e.g. signature image `image7.png`) and section break properties (`w:sectPr`) in WordprocessingML must be preserved without displacement;

Original locators: `AGENTS.md:169`.

<a id="proposal-structure-4-mathematical-symbols-and-delimiters-in-daftar-notasi-must-use-native-omml-structures-with-e"></a>

(4) Mathematical symbols and delimiters in DAFTAR NOTASI must use native OMML structures with exact delimiter brackets (`<m:d>` for `{1, 2, 3}`, `(x, y)`, `[x, y]^T`).

Original locators: `AGENTS.md:169`.

<a id="proposal-structure-latex-aware-numeric-auditing-remote-issue-sync-invariant-pola-124"></a>

LaTeX-Aware Numeric Auditing & Remote Issue Sync Invariant (Pola 124): When auditing, synchronizing, or verifying numerical specifications (such as facility dimensions, coordinate bounds, and timeout intervals) across technical documentation, code, and GitHub issues: (1) Search patterns and linters must account for LaTeX mathematical grouping syntax (e.g. `$13{,}00\text{ m}$`, `$13{,}249\text{ m}$`) using token-tolerant regular expressions rather than literal plain string matching;

Original locators: `AGENTS.md:170`.

<a id="proposal-structure-2-when-synchronizing-remote-github-issue-bodies-from-local-issue-drafts-traceability-docs-is"></a>

(2) When synchronizing remote GitHub issue bodies from local issue drafts (`traceability-docs/issues/.../*.md`), the YAML frontmatter block (`--- local_id: ... ---`) must be strictly stripped so the remote body begins cleanly with the markdown brief;

Original locators: `AGENTS.md:170`.

<a id="proposal-structure-3-formal-adjustments-to-open-gates-or-coordinate-parameters-must-be-accompanied-by-authoritat"></a>

(3) Formal adjustments to open gates or coordinate parameters must be accompanied by authoritative requirement-update comments on affected GitHub issues to maintain an immutable audit trail;

Original locators: `AGENTS.md:170`.

<a id="proposal-structure-4-all-git-modifications-in-local-repositories-remain-unstaged-uncommitted-until-explicit-huma"></a>

(4) All git modifications in local repositories remain unstaged/uncommitted until explicit human instructions are provided, regardless of automated review approvals.

Original locators: `AGENTS.md:170`.

<a id="proposal-structure-modular-drafting"></a>

*Modular Drafting*: Write proposal subchapters modularly in the `proposal/` directory (e.g., `proposal/2.2_Teknologi_UHF_RFID.md`) before compiling into complete chapter manuscripts.

Original locators: `AGENTS.md:175`.

<a id="proposal-structure-strictly-separate-distinct-technologies-into-atomic-rows-in-software-resource-tables-tabel-3-4"></a>

strictly separate distinct technologies into atomic rows in software resource tables (Tabel 3.4) (Pola 92);

Original locators: `AGENTS.md:183`.

<a id="proposal-structure-eliminate-trailing-filler-paragraphs-following-technical-resource-and-schedule-tables-pola-93"></a>

eliminate trailing filler paragraphs following technical resource and schedule tables (Pola 93);

Original locators: `AGENTS.md:183`.

<a id="proposal-structure-maintain-referensi-format-style-two-column-research-flowcharts-with-on-page-connector-a-decision-loop-a"></a>

maintain format referensi-style two-column research flowcharts with on-page connector A, decision loop, and XML source in `proposal/diagrams/research.drawio` (Pola 94);

Original locators: `AGENTS.md:183`.

<a id="proposal-structure-enforce-candidate-symmetric-baseline-l-3-40text-m-with-reader-enclosure-at-the-base-of-no"></a>

enforce candidate symmetric baseline $L = 3{,}40\text{ m}$ with reader enclosure at the base of northwest Antenna 2 pole $\mathbf{r}_0 = (0{,}20\text{ m}, 6{,}50\text{ m})$ at $0{,}20\text{ m}$ elevation, Antenna 2 $(0{,}20, 6{,}50)$ at $1{,}20\text{ m}$, Antenna 3 $(3{,}60, 6{,}50)$ at $1{,}20\text{ m}$, Antenna 1 $(0{,}20, 3{,}10)$ at $1{,}20\text{ m}$, minimum geometric cable route of $4{,}80\text{ m}$ ($20\text{ cm}$ margin to $5{,}00\text{ m}$ limit), and field survey verification gates OI-URA4-003 and OI-URA4-007 (Pola 95);

Original locators: `AGENTS.md:183`.

<a id="proposal-structure-enforce-lean-flat-monthly-schedule-matrices-in-tabel-3-5-aligned-directly-with-research-drawio"></a>

enforce lean flat monthly schedule matrices in Tabel 3.5 aligned directly with research.drawio without Roman numeral phase rows or milestone diagrams (Pola 96);

Original locators: `AGENTS.md:183`.

<a id="proposal-structure-and-enforce-pure-bom-scoping-of-core-localization-items-in-tabel-3-3-while-eliminating-auxiliar"></a>

and enforce pure BoM scoping of core localization items in Tabel 3.3 while eliminating auxiliary utility tools, dummy loads, structural clamps, and RAB budget estimate tables (Pola 97);

Original locators: `AGENTS.md:183`.

<a id="proposal-structure-enforce-pure-narrative-structuring-without-h4-subheadings-in-3-3-2-3-3-3-3-4-4-and-3-4-5-po"></a>

enforce pure narrative structuring without H4 subheadings in 3.3.2, 3.3.3, 3.4.4, and 3.4.5 (Pola 98).

Original locators: `AGENTS.md:183`.

<a id="proposal-structure-chapter-2-vs-chapter-3-diagramming-boundary-pola-19"></a>

Chapter 2 vs. Chapter 3 Diagramming Boundary (Pola 19):
Detailed implementation system architecture diagrams (containing specific project technologies such as Laravel 13, Vue.js, Inertia.js, PostgreSQL 18, Redis 8.8, Python FastAPI inference microservice, Chainway URA4 Android edge service, and Zebra TC21 BLE sled) and detailed end-to-end data flow sequence diagrams belong strictly to **Bab 3 (Rancangan Proyek / Desain Sistem)**, NOT Bab 2. Bab 2 (specifically 2.3.1) must use standard conceptual/literature 4-layer IoT architecture diagrams from reputable Gold Open Access publications (e.g., Aloraini dkk., 2022).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:130 (item 29)`.

<a id="proposal-structure-main-gate-reader-demarcation-boundary-pola-23"></a>

Main Gate Reader Demarcation & Boundary (Pola 23):
Acknowledge the factory Main Gate reader canonically as **Electron HW-VX6346KL-V1** (interfaced via Python edge daemon on Mini-PC `traceability-hw-vx6346kl-v1-edge` for building presence / checkpoint tracking).
    - In the proposal manuscript, mention this device briefly and strictly in Subchapters 1.4 (Batasan Proyek) and 3.4.1 (Desain Arsitektur Sistem Terdistribusi) to provide complete industrial architecture context.
    - Every mention must be explicitly bounded as being **outside the thesis scope**, preserving 100% focus on continuous 2D localization in the Pre-Machining Area using the Chainway URA4.
    - Never include the Electron HW-VX6346KL-V1 in the thesis Bill of Materials (Tabel 3.2) or project resource tables.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:148 (item 33)`.

<a id="proposal-structure-undergraduate-thesis-boundary-on-machine-learning-pola-24"></a>

Undergraduate Thesis Boundary on Machine Learning (Pola 24):
In Chapter 2 and the academic proposal manuscript, strictly prohibit mentions of Machine Learning algorithms or the broader industrial project repository (`kra-traceability-workspace`) in narrative conclusions. The academic thesis scope is 100% de-scoped to physical UHF RFID sensing, RF propagation in metal environments, and deterministic LDPL trilateration.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:154 (item 34)`.

<a id="proposal-structure-chapter-2-vs-chapter-3-scoping-boundary-for-physical-layout-pola-29"></a>

Chapter 2 vs. Chapter 3 Scoping Boundary for Physical Layout (Pola 29):
Chapter 2 (Subchapter 2.4) must strictly focus on the physical characteristics of the tracked parts, tag carriers, and open workshop environment. Specific hardware coordinates ($\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$), azimuth orientations ($+45^\circ, -45^\circ, 180^\circ$), mounting elevations ($1{,}0\text{ m}$), clamping bracket details, and hardware placement layout blueprints belong exclusively to Chapter 3 (Subchapter 3.4.2).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:174 (item 39)`.

<a id="proposal-structure-subchapter-3-1-structural-conciseness-pola-31"></a>

Subchapter 3.1 Structural Conciseness (Pola 31):
Subchapter 3.1 (*Garis Besar Proyek*) must strictly be bounded to exactly 3 cohesive, dense paragraphs:
    - Paragraph 1: Problem background, engineering object, and clean working area spatial bounding box ($13{,}00\text{ m} \times 7{,}00\text{ m}$).
    - Paragraph 2: Physical sensing hardware (Chainway URA4, Ant-RC05, *part-associated tag carrier*, Zebra TC21), MQTT/Redis middleware, and Python FastAPI LDPL trilateration solver.
    - Paragraph 3: System deliverables (continuous 2D $(x,y)$ coordinates, location freshness/retention tracking, and real-time Vue.js/Inertia.js web dashboard).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:184 (item 41)`.

<a id="proposal-structure-theoretical-scoping-granularity-boundary-for-iot-protocols-bab-2-vs-bab-3-pola-39"></a>

Theoretical Scoping & Granularity Boundary for IoT Protocols (Bab 2 vs Bab 3) (Pola 39):
- Subchapter 2.3 must strictly remain theoretical and conceptual:
      - Explain the fundamental principles and mechanics of HTTP REST and MQTT (request-response vs publish-subscribe, TCP overhead, QoS mechanisms, payload efficiency).
      - Contrast their technical trade-offs objectively in a structured comparative table without bias.
      - Map them to high-level architectural roles in the project (e.g. HTTP REST for synchronous spatial coordinate inference; MQTT for high-frequency telemetry observation streaming).
      - Avoid granular implementation details (such as microservice endpoints, database schemas, controller logic, or edge service background threads) in Chapter 2; reserve all implementation specifics strictly for Chapter 3.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:238 (item 49)`.

<a id="proposal-structure-clean-theoretical-table-design-post-table-analytical-exposition-bab-2-pola-41"></a>

Clean Theoretical Table Design & Post-Table Analytical Exposition (Bab 2) (Pola 41):
- Comparative or theoretical review tables in Chapter 2 must remain clean, concise, and focused on core comparative technical parameters/attributes.
    - Strictly avoid embedding dense narrative analysis columns (such as `Analisis Karakteristik Teknis`) inside table cells.
    - Dissecting trade-offs, engineering implications, and detailed technical rationale must be developed in depth within dedicated analytical paragraphs immediately following the table.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:249 (item 51)`.

<a id="proposal-structure-de-complexifying-standard-protocol-theory-pola-47"></a>

De-complexifying Standard Protocol Theory (Pola 47):
- Do not embed project-specific micro-implementation parameter numbers (such as `2 hingga 3 detik` or specific moving-average filter windows) into introductory expositions of foundational international standards (EPCglobal Gen2, ISO/IEC 18000-63).
    - Maintain standard protocol theoretical explanations at the architectural and standard-compliant level, delegating system-specific filtering parameters and implementation constants strictly to the localization methodology and experimental design subchapters (Subchapter 2.5 and Chapter 3).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:276 (item 57)`.

<a id="proposal-structure-dual-pillar-systems-engineering-evaluation-framework-pola-49"></a>

Dual-Pillar Systems Engineering Evaluation Framework (Pola 49):
- In systems engineering projects ("Rancang Bangun Sistem..."), structure performance evaluation into two mandatory pillars:
      1. Structural software/hardware integration verification (*Black Box Testing* of distributed data pipelines across all 7 architectural modules with 100% PASS criterion).
      2. Empirical validation of continuous physical metrics (Euclidean spatial error, MAE and RMSE as accuracy/error metrics, repeated fixed-position dispersion as the precision metric, empirical propagation parameter calibration, multi-tag density, and latency). CDF is excluded per advisor alignment.
    - Maintain 1:1 cross-chapter synchronization between Chapter 1 (research framework), Chapter 2 (theoretical foundation), and Chapter 3 (technical flowchart, testing procedures, and project schedule).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:284 (item 59)`.

<a id="proposal-structure-de-cluttering-micro-implementation-details-from-chapter-2-pola-53"></a>

De-cluttering Micro-Implementation Details from Chapter 2 (Pola 53):
- Theoretical discussions in Chapter 2 must remain at the conceptual signal processing and architectural module level. Exclude granular micro-implementation details (such as specific SQL table names like `raw_rfid_observations`, Redis TTL seconds, internal HTTP REST routes like `POST /api/v1/spatial/...`, or specific UI framework bindings), delegating them to Chapter 3.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:300 (item 63)`.

<a id="proposal-structure-parameter-grounded-visual-scoping-literature-decomposition-pola-63"></a>

Parameter-Grounded Visual Scoping & Literature Decomposition (Pola 63):
- Bound visual representations strictly to physical parameters measured by the system (e.g. geometric propagation paths in Gambar 2.6, avoiding complex-plane phasor diagrams when carrier phase is unmeasured).
    - Avoid merging disparate visual concepts into composite figures. When theoretical phenomena have distinct dimensions, present the directly measured physical aspect visually (LOS vs NLOS geometry) and explain the underlying phase/interference phenomena in fluid, qualitative analytical narrative without introducing unmeasured domain diagrams.
    - Maintain gapless sequential figure numbering across all subsequent figures in the chapter, synchronizing all text callouts and physical image filenames in `proposal/images/` 1:1. Bab 2 maintains exactly 8 sequential figures (Gambar 2.1 to Gambar 2.8).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:344 (item 73)`.

<a id="proposal-structure-parameter-grounded-visual-scoping-defense-boundary-preservation-pola-65"></a>

Parameter-Grounded Visual Scoping & Defense Boundary Preservation (Pola 65):
- **Academic Defense Boundary Invariant**: Every figure included in theoretical literature reviews must align strictly with the sensing capabilities and processing boundaries of the proposed hardware/software architecture.
    - Avoid introducing figures representing unmeasured signal features (e.g., carrier phase, complex phasor planes, AoA angle vectors, Doppler shifts, CSI amplitude-phase matrices) when the engineered system relies strictly on RSSI (scalar received power).
    - **Qualitative Analytical Exposition**: Explain underlying physical mechanisms (such as wave phase difference and constructive/destructive interference) qualitatively in narrative prose to justify empirical signal fluctuations and preprocessing needs (such as sliding window and truncated mean filtering), without exposing the defense to questions on why unmeasured signal domains are visually diagrammed.
    - **Figure Renumbering Invariant**: When a figure is eliminated or merged, renumber all subsequent figures without gaps, maintaining exact 1:1 alignment between text callouts, captions, and image filenames in `proposal/images/`. Bab 2 strictly maintains 8 sequential figures (Gambar 2.1 to Gambar 2.8).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:354 (item 75)`.

<a id="proposal-structure-subchapter-2-1-structural-invariant-pola-80"></a>

Subchapter 2.1 Structural Invariant (Pola 80):
- **Lean 3-Part Structure**: Subchapter 2.1 (*Penelitian Terdahulu*) consists strictly of:
      1. Exactly 1 introductory paragraph introducing Tabel 2.1 directly (`"...disajikan pada Tabel 2.1."`).
      2. Tabel 2.1 with exactly 5 canonical columns (`No.`, `Peneliti/Sumber`, `Fokus Kajian`, `Metode/Temuan Utama`, `Keterkaitan dengan Penelitian`) and exactly 5 literature rows (Stefanoni dkk., 2025; Tong dkk., 2018; Cannizzaro dkk., 2020; Shi dkk., 2020; Zhang dkk., 2021). A 6th row or arbitrary extra rows are strictly prohibited.
      3. Exactly 1 closing synthesis paragraph formulating the distinct research gap resolved by the thesis system.
    - Avoid preliminary narrative summaries or bullet points before the table.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:399 (item 80)`.

<a id="proposal-structure-cross-chapter-deduplication-procedural-scoping-subbab-3-3-vs-subbab-3-6-pola-81"></a>

Cross-Chapter Deduplication & Procedural Scoping (Subbab 3.3 vs Subbab 3.6) (Pola 81):
- **Procedural Scoping in Subchapter 3.3**: Subchapter 3.3 (*Prosedur Pelaksanaan*) owns system requirements (3.3.1), technical data processing workflows (3.3.2), and system testing/evaluation procedures (3.3.3) only.
    - **Zero Schedule Duplication**: Do NOT duplicate the project timeline calendar, weekly task allocations, or milestone summaries in Subchapter 3.3; all chronological schedule details belong exclusively to Subchapter 3.6 (*Rencana Jadwal Proyek* / Tabel 3.4).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:406 (item 81)`.

<a id="proposal-structure-academic-relevance-hygiene-no-meta-commentary-in-subchapter-1-6-pola-82"></a>

Academic Relevance Hygiene (No Meta-Commentary in Subchapter 1.6) (Pola 82):
- Subchapter 1.6.2 (*Relevansi dengan Pengembangan Akademik*) must focus purely on genuine scientific, technical, and pedagogical contributions of the engineered system (e.g. applied IIoT research, empirical comparative evaluation).
    - Meta-commentary regarding authorial bibliographic compliance (such as citing $\ge 2018$ Gold Open Access literature) does NOT constitute a system contribution and is strictly prohibited from being listed as an academic project relevance.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:410 (item 82)`.

<a id="proposal-structure-atomic-technology-separation-invariant-pola-92"></a>

Atomic Technology Separation Invariant (Pola 92):
- In software resource tables (such as `Tabel 3.3` in this original pattern), separate every technology, operating system, programming language, framework, UI/CSS library, or SDK into an atomic row with its own function.
- Prohibit combining technologies into a single row, such as `Ubuntu 24.04 LTS & Android 13`, `PHP 8.4 & Laravel 13`, `Python 3.12 & FastAPI`, `Vue.js 3, Inertia.js, & Tailwind CSS`, or `Android SDK 34 & Kotlin 2.0`.
- Merge version/specification into the software-name column, yielding three columns: `No.`, `Perangkat Lunak`, and `Fungsi dalam Sistem`.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:452 (item 92)`.

<a id="proposal-structure-lean-table-subchapter-conclusion-invariant-pola-93"></a>

Lean Table Subchapter Conclusion Invariant (Pola 93):
- Resource-inventory subsections in Subchapter 3.5 and schedule matrices in Subchapter 3.6 must conclude directly on their table without generic filler paragraphs, such as Docker Compose summaries, package management, or renewed schedule commitments.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:457 (item 93)`.

<a id="proposal-structure-two-column-symmetrical-flowchart-draw-io-preservation-invariant-pola-94"></a>

Two-Column Symmetrical Flowchart & Draw.io Preservation Invariant (Pola 94):
- The Subchapter 3.2 research flowchart uses two symmetrical columns linked by an on-page circle connector `A`, decision diamond `Hasil Valid?`, and final node `Selesai`, following referensi format ITK (00000000, Gambar 3.2).
- Each rectangular process node states the stage name and parenthesized scope.
- Maintain valid Draw.io XML at `proposal/diagrams/research.drawio`, export `proposal/diagrams/research.png`, and render the diagram using Mermaid in the Markdown manuscript.
- Describe stages sequentially without numbered `3.2.1`/`3.2.2` subheadings and delegate the RFID processing flowchart to Subchapter 3.3.2 (`Gambar 3.2` in this original pattern).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:461 (item 94)`.

<a id="proposal-structure-coaxial-cable-uniform-length-constraint-pola-95"></a>

Coaxial Cable Uniform Length Constraint (Pola 95):
- RF coaxial cables connecting the reader to Ant-RC05 antennas are specified uniformly and definitively as $5\text{ m}$ ($50\ \Omega$, TNC to SMA).
- Strictly prohibit dual-length options or arbitrary alternatives such as $10\text{ m}$ in the Bill of Materials (`Tabel 3.2` in this original pattern) and narrative.
- Reader Chainway URA4 placement on the west perimeter column $\mathbf{r}_0 = (0{,}20\text{ m}, 3{,}50\text{ m})$ guarantees that Antenna 1 $(0{,}20, 0{,}50)$, Antenna 2 $(0{,}20, 6{,}50)$, and Antenna 3 $(3{,}80, 6{,}50)$ remain within the $\le 5{,}0\text{ m}$ physical cable reach without crossing the work floor or crane path.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:467 (item 95)`.

<a id="proposal-structure-lean-monthly-schedule-matrix-invariant-pola-96"></a>

Lean Monthly Schedule Matrix Invariant (Pola 96):
- The project schedule matrix (`Tabel 3.4` in this original pattern) follows format referensi's concise style: exactly one introductory paragraph followed by a flat matrix of 12 activities aligned directly with `proposal/diagrams/research.drawio`, spanning five calendar months, July–November 2026.
- Prohibit redundant Roman-numeral phase header rows, excessively detailed hierarchical subactivities, and redundant milestone diagrams duplicating Subchapter 3.3 procedures.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:472 (item 96)`.

<a id="proposal-structure-pure-bom-scoping-invariant-pola-97"></a>

Pure BoM Scoping Invariant (Pola 97):
- The hardware/materials list (`Tabel 3.2` in this original pattern) contains only core localization items: Chainway URA4, three Ant-RC05 antennas, on-metal tags, Zebra TC21, Chainway R6, tag carrier and wire tie, and 5 m coaxial cables.
- Eliminate general utilities such as laser meters, spare dummy terminator loads, general structural brackets, and project budget estimates (`RAB`).

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:476 (item 97)`.

<a id="proposal-structure-pure-narrative-structuring-anti-bulleting-invariant-pola-98"></a>

Pure Narrative Structuring & Anti-Bulleting Invariant (Pola 98):
- Enforce 100% continuous academic narrative paragraphs across Chapter 3 procedures (3.3.2 operational phases, 3.3.3 testing procedures), system design introductions (3.4), database entity reviews (3.4.3), communication contracts (3.4.4), and user interface designs (3.4.5).
    - Strictly prohibit presentation bullet lists (`-`), bold bullet headers (`- **Tujuan**:`, `- **Langkah Kerja**:`, `- **Kriteria Keberhasilan**:`, `*Uji ...*`), vertical numbered lists in subchapter intros or database entity descriptions, and letter-prefixed subheadings (`A.`, `B.`, `C.`), standardizing hierarchical numbered subheadings or seamless paragraph introductions without H4 subheadings in 3.3.2, 3.3.3, 3.4.4, and 3.4.5.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:480 (item 98)`.

<a id="proposal-structure-theoretical-scoping-invariant-for-chapter-2-literature-methodology-separation-pola-117"></a>

Theoretical Scoping Invariant for Chapter 2 Literature & Methodology Separation (Pola 117):
Chapter 2 (*Tinjauan Pustaka / Landasan Teori*) is strictly scoped to foundational physical phenomena, mathematical formulations, and conceptual testing frameworks; empirical facility measurements, concrete experimental sample counts, and low-level operational configurations belong exclusively to Chapter 3 (*Metodologi & Desain Sistem*). Specifically:
     - **Physical Dimension Metrics**: Strictly avoid embedding specific empirical workshop dimension numbers (e.g. `$0\leq x\leq13{,}00\text{ m}$ atau $0\leq y\leq7{,}00\text{ m}$`) in theoretical coordinate boundary validation explanations; formulate conceptual boundary phrasing (`rentang batas fisik area kerja yang telah ditentukan` or `rentang batas fisik area kerja`), delegating specific physical dimension numbers to Subchapter 2.4 and Chapter 3.
     - **Empirical Sample Counts in Protocol Theory**: Strictly avoid embedding concrete testing sample quantities (such as `20 tag`, `50 tag`) in theoretical anti-collision protocol discussions (EPC Gen2 DFSA); enforce conceptual graded population density phrasing (`variasi kepadatan populasi bertingkat, mulai dari skala ringan, sedang, hingga kapasitas operasional penuh area kerja`), delegating specific test scenario sample counts to Chapter 3 (Subchapter 3.3.3).
     - **Repetitive Timeout/Window Recitation**: In Chapter 2 summary and responsiveness paragraphs (such as Subchapter 2.6.3), strictly avoid verbatim repetitive recitation of operational parameter numbers (`2 hingga 3 detik`, `30 detik`, `120 detik`) that were already introduced in earlier subsections; formulate unified conceptual terminology (`durasi interval observasi`, `batas toleransi penahanan koordinat`, `batas perubahan status keteramatan`).
     - **Terminological Guardrails**: Strictly prohibit `ground truth` in favor of `koordinat acuan aktual`; strictly prohibit `bingkai inventarisasi` / `ukuran bingkai` in favor of `alokasi *slot* waktu (*frame*) inventarisasi`; strictly prohibit `penahanan status` in favor of `penahanan koordinat`; strictly prohibit `tujuh modul` in favor of `tujuh komponen terdistribusi`; strictly avoid `dispersi posisi` in favor of `sebaran posisi dalam satuan meter`; and strictly avoid vague `refleksi lokal` in favor of `karakteristik pantulan logam lokal di sekitarnya`.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:551 (item 117)`.

<a id="proposal-structure-natural-academic-phrasing-and-abstract-subject-purge-pola-128"></a>

Natural Academic Phrasing & Abstract Subject Purge (Pola 128):
In narrative and technical explanatory prose:
- Strictly avoid treating abstract procedural or design nouns (`Penerapan`, `Keseragaman`, `Standarisasi`) as autonomous active subjects acting on objects (e.g., avoid *"Penerapan skema data JSON yang terdefinisi menjaga kelancaran..."* or *"Standarisasi format pesan menjaga keandalan..."*).
- Enforce natural introductory prepositional phrases (`Melalui standardisasi skema data JSON pada kedua jalur komunikasi tersebut, ...` or `Dengan pendekatan ...`), followed directly by concrete operational flow effects (`aliran informasi dari perangkat pembaca menuju *server* dapat berjalan lancar`).
- Purge redundant passive qualifiers like `yang terdefinisi` when definition is already inherent to the specification or schema.
- Always enforce KBBI standard orthography: `standardisasi` (with 'd', derived from standardisation/standaardisatie).
- For mathematical and statistical formulas (e.g., sample standard deviation), avoid single-sentence run-on clauses that cram multiple definitions into a single sentence; decompose definitions into clean, step-by-step sentences and permit standard international English terms in italics (e.g., `*sample standard deviation*`) alongside Indonesian definitions.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md (item 128)`.

<a id="proposal-structure-shopfloor-physical-and-distributed-architecture-diction-hygiene-pola-129"></a>

Shop-Floor Physical & Distributed Architecture Diction Hygiene (Pola 129):
- **Physical Workshop Demarcation**: Strictly purge generic location terms `lantai produksi`, `lantai kerja`, and `area kerja` when referencing the Pre-Machining Area; always explicitly anchor to `area *pre-machining*`. Avoid vague wave-propagation abstractions like `objek pemantul`; explicitly anchor to tangible environment structures: `berbagai material logam dan struktur fasilitas di sekelilingnya`.
- **Distributed Architecture & IoT Diction Hygiene**: Strictly avoid over-engineered, repetitive, or bureaucratic software engineering jargon in narrative prose:
  - Purge `isolasi fungsional` -> enforce `pemisahan tanggung jawab fungsional` or `pembagian beban komputasi`.
  - Purge repetitive `peran` / `pembagian peran` -> enforce `tanggung jawab fungsional` or `beban komputasi`.
  - Purge middleware jargon clusters like `format pesan`, `struktur muatan`, `antarmuka`, `antarkomponen` in general descriptive prose -> enforce natural operational descriptions like `skema data JSON`, `jalur komunikasi`, and `aliran informasi`.
  - Purge vague `lingkungan` when referring to software compute services -> enforce `komputasi inferensi spasial` or `*server* inferensi spasial`.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md (item 129)`.

<a id="proposal-structure-natural-technical-diction-and-parenthetical-jargon-purge-pola-137"></a>

Natural Technical Diction & Parenthetical Jargon Purge (Pola 137):
- **Natural Loanwords over Awkward Calques**: Permit direct international technical terms in italics (`*software stack*`, `sistem *indoor localization*`, `*modular monolith*`, `Eloquent ORM`, `Laravel Horizon`, `*background worker*`, `*Half-Power Beamwidth* (HPBW)`) rather than forced, clunky literal Indonesian translations followed by redundant parenthetical English glosses (e.g. avoid `tumpukan teknologi perangkat lunak (*software tech stack*)`, `penentuan posisi dalam ruangan (*indoor localization*)`, `sudut berkas separuh daya (*Half-Power Beamwidth*, HPBW)`).
- **Narrative Calibration Distance Enumeration**: In experimental procedure descriptions (Subchapter 3.3.3), prohibit rigid set-builder notation `$d_k \in \{1{,}00\text{ m}, \dots\}$`; enumerate distance points naturally in running text (`yaitu $1{,}00\text{ m}$, $1{,}50\text{ m}$, ...`) and formulate the Fraunhofer far-field condition smoothly without compound mathematical inequalities in parentheses.
- **Formal Engineering Terminology**: Prohibit colloquial engineering terms such as `rugi-rugi`; enforce formal physical terms such as `penurunan daya teoretis sebesar $3\text{ dB}$ akibat ketidaksesuaian polarisasi` or `pelemahan daya`.
- **Systematic Parentheses Purge in Narrative**: Strictly purge parenthetical system failure jargon such as `(*crash*)` from narrative prose; use clean Indonesian formulations (`kegagalan komputasi sistem`). Purge parenthetical status glosses and definition parentheses in running text (e.g. replace `kondisi *quasistatic* (posisi *part* diam ...)` with `kondisi *quasistatic*, yaitu saat posisi *part* diam ...`).
- **Lean Partner Profile**: In Subchapter 1.8 Profil Mitra Industri, avoid mechanical parts catalog enumeration (engines, transmissions, power modules, final drives, cylinders); focus strictly on industrial remanufacturing capabilities and the physical testing facilities provided.
- **Canonical Architecture Figure Title**: Standardize Gambar 3.2 caption to concise canonical form: `**Gambar 3.2.** Diagram Arsitektur Sistem` across `proposal/3.4_Desain.md` and `proposal/DAFTAR_GAMBAR.md`.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md (item 137)`.

## Work Guidance

- Apply [shared manuscript presentation](../MANUSCRIPT_RULES.md), with the chapter and table-ending exceptions in Local Contracts.


## Verification

- Confirm all 40 root DOX guardrails are satisfied across all proposal files
- Run automated verification script `python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py` and confirm 0 errors (0 control characters, 0 prohibited terms, 20 subchapters present, 100% bi-directional citation parity, clean Mermaid sequence diagram labels)
- Run `git diff --check` to confirm 0 trailing whitespace errors
- Confirm all diagrams render as valid Mermaid.js blocks
- Confirm all mathematical symbols and coordinate axes match canonical specifications ($(x,y)$, meters)

## Child DOX Index

- None
