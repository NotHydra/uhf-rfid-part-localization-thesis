# Proposal DOX

## Purpose

- Own and govern modular proposal drafting, chapter compilation, academic citation integrity, and verification for the undergraduate thesis proposal (*Proposal Tugas Akhir*) under the ITK 2025 Project scheme.

## Ownership

- Own all modular proposal subchapters (`1.x`, `2.x`, `3.x`), chapter orientation and index documents (`BAB_1.md`, `BAB_2.md`, `BAB_3.md`), bibliography (`DAFTAR_PUSTAKA.md`), and related artifacts in `proposal/`
- Ensure all diagrams and figures are authored in native Mermaid.js code blocks, or embedded as clean image assets under proposal/images/ when adapted directly from authoritative Gold Open Access literature with explicit source attribution
- Enforce Chapter 2 vs Chapter 3 architectural boundary: detailed implementation architecture and sequence diagrams belong exclusively to Bab 3; Bab 2 must use standard theoretical/conceptual literature diagrams (e.g., Aloraini dkk., 2022)
- Ensure all mathematical formulations adhere to LaTeX escaping standards without ASCII control characters

## Local Contracts

- Maintain modular subchapters (`1.x`, `2.x`, `3.x`) as the Single Source of Truth (SSOT) for all technical content, formulas, tables, and diagrams
- Chapter files (`BAB_1.md`, `BAB_2.md`, `BAB_3.md`) serve as clean chapter orientation entrypoints and subchapter navigation indices without duplicating modular subchapter body content
- Adhere strictly to the approved chapter structures:
  - **Bab 1 (Pendahuluan)**: 1.1 Latar Belakang, 1.2 Rumusan Masalah dan Objek yang Dirancang, 1.3 Tujuan, 1.4 Batasan Proyek, 1.5 Urgensi, 1.6 Relevansi dengan Industri atau Akademik, 1.7 Kerangka Penelitian, 1.8 Mitra
  - **Bab 2 (Metodologi / Tinjauan Teori & Pustaka)**: 2.1 Penelitian Terdahulu, 2.2 Teknologi UHF RFID, 2.3 Internet of Things dan Integrasi Sistem Lokalisasi, 2.4 Objek dan Lingkungan Lokalisasi, 2.5 Lokalisasi Part Berbasis UHF RFID dan Trilaterasi Log-Distance Path Loss, 2.6 Pengujian dan Evaluasi Sistem Lokalisasi
  - **Bab 3 (Rancangan Proyek)**: 3.1 Garis Besar Proyek, 3.2 Diagram Alir atau Flowchart, 3.3 Prosedur, 3.4 Desain, 3.5 Sumber Daya, 3.6 Rencana Jadwal
- All in-text citations must cite 100% Gold Open Access sources ($\ge 2018$) registered under `reference/citation/<kebab-case-key>/` with exact page/section locators inside parentheses: `(Author et al., Year, p. X)` or `Penulis dkk. (Tahun, p. X)`
- Single-Source Citation Invariant: Every statement, assertion, theoretical claim, parameter definition, or adapted figure/table caption must cite exactly 1 primary reference source; combining multiple citations with semicolons (e.g. `(Sumber A; Sumber B)`) is strictly prohibited
- Visual & Mathematical Evidence Preference: Prioritize literature that substantiates claims through figures, diagrams, system architectures, or mathematical formulations over purely textual claims
- Positive Canonical Specification: State contracts and specifications positively and definitively; strictly purge historical terms (`machine queue`, `antrean mesin`) and enforce continuous 2D $(x,y)$ coordinate localization in the PT XYZ Pre-Machining Area ($13.069\text{ m} \times 6.996\text{ m}$ net working area, open bay layout without enclosing walls)
- Hardware Variant Invariant: Specify the fixed reader as the Chainway URA4 running Android 13.
- Main Gate Reader Demarcation: Mention the Main Gate reader (Electron HW-VX6346KL-V1 via Mini-PC) briefly in Subchapters 1.4 and 3.4 strictly as external context for factory-level building presence checkpoints; always explicitly bound it as outside the thesis scope, and exclude it from the thesis Bill of Materials (Tabel 3.3) and budget (Tabel 3.4).
- Enforce deterministic continuous 2D localization using Log-Distance Path Loss (LDPL) Trilateration and signal noise filtering (Stefanoni dkk., 2025; Tong dkk., 2018; Cannizzaro dkk., 2020; Shi dkk., 2020), evaluating empirical parameter calibration ($n, \text{RSSI}_0$) and comparing uncalibrated free-space baseline against the empirically calibrated LDPL model in metal-rich industrial environments
- Write manuscript prose in formal academic Indonesian adhering to the user's style conventions, while keeping this DOX contract strictly in 100% formal technical English
- Theoretical Scoping Invariant: Focus theoretical and mathematical coverage strictly on the designed engineering system (continuous 2D localization, LDPL trilateration, signal noise filtering, and empirical path loss exponent calibration); exclude generic textbook RF physics formulas (Friis, radar range) and standard protocol flowcharts in favor of concise narrative exposition
- Terminology Standards: Enforce canonical observation parameters: `jumlah pembacaan` (observation count in window), `nomor *port* antena` (reader physical ports), and `*Received Signal Strength Indicator* (RSSI)` without clunky parenthetical translations; standardize direct terms `*reader*` and `*tag*` / `*tag* pasif anti-logam` (strictly avoiding and purging stiff double phrases like `perangkat pembaca`, `transponder`, or `penanda referensi`); standardize unbolded `*part-associated tag carrier*` (strictly prohibited from bolding or using bare `part-associated carrier`); strictly prohibit using `(NO/IDEN)`; strictly prohibit English phrases in manuscript prose: `open bay` (enforce `tata letak terbuka` or `ruang kerja terbuka`), `engineering constraints` (enforce `batasan fisik operasional` or `kendala teknis`), `overhead gantry crane` (enforce `derek jembatan (*crane*)`), `mutual coupling` (enforce `kopling medan dekat`), raw database enum literals `CURRENT`, `STALE`, and `UNOBSERVED` in narrative prose or diagrams, as well as formulaic enumeration patterns with parenthetical explanations (such as `"tiga kondisi: status terkini (*posisi aktif*)..."`); enforce fluid, direct academic Indonesian phrasing (`status terkini`, `status tertahan`, and `status belum teramati`) in narrative text, and clean uppercase identifiers (`TERKINI`, `TERTAHAN`, `BELUM_TERAMATI`) in diagrams and database schemas; enforce `Laravel 13` across all backend references; enforce `*database*` (italicized, strictly avoiding and purging `basis data`); avoid em-dashes (`—`) in manuscript text; avoid casual parenthetical variable dumps in narrative prose; use accessible Indonesian and standard industry terms: `*server*` (purging `peladen`), `lantai produksi` (not `lantai bengkel`, `lantai pabrik`, or `lantai kerja`), `*part*` / `part` (strictly prohibited from using `benda kerja` or `komponen` when referring to tracked physical parts; use `komponen` only for software/architectural modules), `antena acuan` / `antena *reader*` (strictly prohibited from using `antena pengindera`), `penalti kuadratik` (not `penalti bobot`), `supervisor` (not `penyelia`), `perangkat *edge*` / `*edge*` (not `tingkat tepi`), `*background service*` (not `layanan latar belakang`), `*publisher*` and `*subscriber*` (not `penerbit paket` / `penyerap`), `antrean pemrosesan asinkron` (purging `(*Laravel Horizon*)`), `*buffering*` / `penyimpanan *cache*` (not `penyangga memori`), `*timestamp*` (not `penanda waktu`), `*wireless*` (not `nirkabel` in technical connections), common terms for RF phenomena (`pelemahan sinyal` rather than `atenuasi`, `gangguan sinyal` / `gangguan` rather than `derau` in general narrative descriptions), and `pengelompokan data observasi multi-antena` (rather than `agregasi spasial`); strictly prohibit mentions of Machine Learning algorithms or the broader industrial project repository (`kra-traceability-workspace`) in Chapter 2 narrative conclusions; explicitly scope mobile handheld registration devices (Zebra TC21 and Chainway R6) specifically to initial part registration and linking (purging `(*part linking*)`), clarifying they are not part of the continuous localization subsystem; purge reference tags from the TA manuscript; direct subsequent calling (`Pada *downlink*`, `melalui *uplink*`), and direct technical terms (`*far-field region*`, `*modulated backscatter*`) without redundant Indonesian-English parentheticals

## Work Guidance

- Every subchapter must begin with an orientation paragraph outlining its scope, system relevance, and subordinate topics
- Narrative-First Prose: Prioritize continuous multi-sentence narrative prose over mechanical numbered lists, presentation bullet points, or inline bold headings followed by colons (`1. **Heading**: ...`)
- Thematic Literature Reviews: Frame previous studies (*Penelitian Terdahulu*) around methods, physical phenomena, and engineering challenges rather than repetitive author-centric review formulas
- Assertive Technical Diction: Preserve strong technical phrasing (`"sangat fundamental"`, `"sensitivitas ekstrim"`, `"kendala fisik fundamental"`, `"memicu kesalahan pembacaan jarak yang masif"`, `"keruntuhan performa (catastrophic degradation)"`)
- Technical terms in English must be italicized consistently
- Figures, tables, and mathematical equations must be introduced proactively in the narrative before display, and evaluated with deep analytical discussion immediately afterward
- Visual and mathematical substantiation (equations, Mermaid diagrams, parameter tables) must be prioritized for all theoretical claims
- Verify that no ASCII control characters (`ord(c) < 32` except newline) are present in LaTeX equations
- Apply Stylistic Patterns: (1) Eliminate redundant English parentheticals, (2) Direct technical nomenclature with acronyms, (3) Use `jumlah pembacaan` for counts, (4) Use `nomor *port* antena` for physical hardware ports, and (5) Use single canonical terms like `*modulated backscatter*`

## Verification

- Confirm all 35 root DOX guardrails are satisfied across all proposal files
- Run automated verification script `python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py` and confirm 0 errors (0 control characters, 0 prohibited terms, 20 subchapters present, 100% bi-directional citation parity, clean Mermaid sequence diagram labels)
- Confirm all diagrams render as valid Mermaid.js blocks
- Confirm all mathematical symbols and coordinate axes match canonical specifications ($(x,y)$, meters)

## Child DOX Index

- None
