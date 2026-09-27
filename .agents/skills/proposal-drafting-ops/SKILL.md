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
├── 1.1_Latar_Belakang.md ... 1.8_Mitra.md                 # Bab 1 Subchapters (SSOT)
├── BAB_1.md                                               # Bab 1 Overview & Subchapters Index
├── 2.1_Penelitian_Terdahulu.md ... 2.7_Pengujian_...md    # Bab 2 Subchapters (SSOT)
├── BAB_2.md                                               # Bab 2 Overview & Subchapters Index
├── 3.1_Garis_Besar_Proyek.md ... 3.6_Rencana_Jadwal.md    # Bab 3 Subchapters (SSOT)
├── BAB_3.md                                               # Bab 3 Overview & Subchapters Index
└── DAFTAR_PUSTAKA.md                                      # 100% Verified Bibliography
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
   State active contracts, physical bounds, and architectures positively and definitively. Strictly purge historical superseded terms (`machine queue`, `antrean mesin` as physical location/staging) and avoid negative contrast phrasing (*"bukan representasi antrean mesin"*). Do not include historical evaluations or justifications for rejected hardware alternatives (such as Zebra ATR-7000 ceiling beamformer or Raspberry Pi 5 SBC); state the selected and approved hardware architecture (Chainway URA4 Android 13 and Ant-RC05 antennas) positively and canonically.

7. **Single-Source Citation Invariant**:
   Every statement, assertion, theoretical claim, parameter definition, or adapted figure/table caption must cite **exactly 1 primary reference source**. Combining multiple references with semicolons (e.g., `(Sumber A; Sumber B)`) is strictly prohibited; select the single most authoritative, visual, or formula-substantiated source.

8. **Narrative-First Fluid Academic Prose**:
   Prioritize natural, continuous multi-sentence narrative prose over mechanical numbered lists, presentation-style bullet points (`1. ... 2. ...`), or inline bold subheadings followed by colons (`1. **Judul**: ...`). Use paragraphs with organic transitions (`"Pada tahap awal..."`, `"Namun demikian..."`, `"Sementara itu..."`) to develop arguments.

9. **Thematic Literature Review Cadence**:
   In literature reviews (*Penelitian Terdahulu*), structure paragraphs thematically around technical concepts, engineering trade-offs, and empirical findings rather than repetitive author-centric summaries (*"Zhang dkk. mengeksplorasi...", "Shi dkk. mengembangkan..."*).

10. **Technical Weight & Assertiveness**:
    Maintain assertive, high-impact technical diction (`"sangat fundamental"`, `"sensitivitas ekstrim"`, `"kendala fisik fundamental"`, `"memicu kesalahan pembacaan jarak yang masif"`, `"keruntuhan performa (catastrophic degradation)"`) when explaining engineering constraints and physical phenomena; avoid diluting technical assertions into weak or passive language.

11. **Clunky Parenthetical Elimination (Pola 1)**:
    Eliminate unnecessary parenthetical English translations when the Indonesian term is already established, natural, and clear (e.g., use `bukti observasi mentah`, `observasi teknis mentah` rather than `bukti observasi mentah (*raw physical observations*)`).

12. **Direct Technical Nomenclature (Pola 2)**:
    State formal technical terms and acronyms directly without awkward, verbose Indonesian prefixes (e.g., use `*Received Signal Strength Indicator* (RSSI)` rather than `nilai daya sinyal terima (*Received Signal Strength Indicator* / RSSI)`; use `identitas berupa *Electronic Product Code* (EPC)` rather than `identitas transponder (*Electronic Product Code* / EPC)`).

13. **Standard Observation Metric "Jumlah Pembacaan" (Pola 3)**:
    Standardize the observation count parameter within time windows to **`jumlah pembacaan`** ($C_i$), avoiding inconsistent terms like `laju pembacaan (*read count*)`, `hitungan baca`, or `laju baca`. Reserve `laju pembacaan efektif` exclusively for reader hardware decode rates in tags/second ($R_{eff}$).

14. **Hardware Port vs. RF Channel Precision (Pola 4)**:
    Consistently refer to physical reader antenna connectors as **`nomor *port* antena`** (strictly avoiding clunky suffixes like `nomor *port* antena pengindera`) and **`empat *port* Chainway URA4`**, strictly distinguishing them from wireless RF propagation channels (`kanal frekuensi` / `kondisi kanal di udara`).

15. **Single Canonical Technical Term (Pola 5)**:
    Use single canonical technical terms directly (e.g., `*modulated backscatter*`) without redundant double translations like `hamburan balik termodulasi (*modulated backscatter*)`.

16. **Observation Tuple Introduction (Pola 6)**:
    Use `informasi berupa...` rather than `identitas berupa...` when introducing raw RFID observation parameters, since observation sets contain diverse physical measurements (RSSI, count, antenna port) beyond transponder identity.

17. **Direct Component Naming (Reader and Tag) (Pola 7)**:
    Consistently use direct terms `*reader*` (or `perangkat *reader*`) and `*tag*` (or `*tag* RFID` / `*tag* pasif anti-logam`). Strictly purge stiff literal dual translations and legacy terms (`perangkat pembaca (*interrogator/reader*)` and `transponder`). Note that *reference tags* are strictly purged from the TA manuscript in accordance with DOX Guardrails.

18. **RF Spectrum and Microwave Terminology (Pola 8)**:
    Consistently use `*band* spektrum`, `*band* frekuensi`, and `gelombang *microwave*`. When classifying frequencies, adopt structured notation `[Band] ([Acronym]) dengan rentang [Range]` and use `pelacakan material produksi` (not `material bengkel`).

19. **Tag Power Source & Construction Simplicity (Pola 9)**:
    State tag power capability naturally as `dapat beroperasi sepenuhnya tanpa baterai` (drop `(*battery-free*)`). Refer to on-metal tags simply as `*tag* pasif anti-logam` (drop `transponder` and English parenthetical `(*on-metal passive tag*)`). State advantages concisely (`dimensi yang kecil, berat yang lebih ringan, usia penggunaan tak terbatas, serta biaya yang sangat ekonomis, sehingga ideal untuk diterapkan pada lingkungan manufaktur dengan jumlah *tag* yang masif`).

20. **Running-Sentence Citation Diction (Pola 10)**:
    When a formal standard or author title forms the grammatical subject of the sentence, cite only the publication year and page locators inside parentheses (e.g., `GS1 EPC... (2024, pp. 21–25)` rather than repeating full organization title inside the citation parentheses).

21. **Natural Indonesian Academic Diction (Pola 11)**:
    Use natural, direct Indonesian academic vocabulary: `lantai produksi` (not `lantai bengkel` or `lantai kerja`), `*part*` / `part` (strictly prohibited from using `benda kerja` or `komponen` when referring to tracked physical parts; use `komponen` only for software/architectural modules), `antena acuan` / `antena *reader*` (strictly prohibited from using `antena pengindera`), `berat yang lebih ringan` (not `bobot`), `penalti kuadratik` (not `penalti bobot`), `usia penggunaan` (not `usia pakai`), `jumlah *tag* yang masif`, `dalam satu waktu` (not `secara serempak`), `memanfaatkan gelombang elektromagnetik` (drop unnecessary filler "interaksi"), `pada suatu objek fisik` (add indefinite article), and accessible terminology for physical phenomena (`pelemahan sinyal` rather than `atenuasi`; `gangguan sinyal` rather than `derau` in general narrative descriptions).

22. **Direct Technical Nomenclature without Parenthetical Bloat (Pola 12)**:
    Use established italicized technical terms directly without clumsy dual Indonesian-English parentheticals: write `*far-field region*` (not `zona medan jauh (*far-field region*)`) and `mekanisme *modulated backscatter*` (not `mekanisme pemantulan termodulasi (*modulated backscatter*)`).

23. **Subsequent Direct Technical Term Calling (Pola 13)**:
    When a pair of concepts is introduced with Indonesian orientation (e.g., `jalur maju (*downlink*) dan jalur balik (*uplink*)`), subsequent sentences in the same paragraph/section must directly call `Pada *downlink*, ...` and `melalui *uplink*, ...` without repeating Indonesian words or slash labels (`*downlink / Power + Data*`). Use `pengiriman informasi EPC *tag*` and `Setelah sirkuit logika menyala`.

24. **De-complexification & Functional System Exposition (Pola 14)**:
    Avoid overly intricate silicon microelectronic details (voltage multipliers, RF energy harvesting frontends, exact dBm thresholds, short/open load switching) in introductory communication sections. Focus on functional system flows: reader emits wave -> tag antenna absorbs -> logic circuit turns on -> tag modulates reflection via uplink modulated backscatter -> reader decodes with sensitivity to surrounding metals (`logam-logam di sekitar`).

25. **RFID Spectrum Taxonomy Citation Grounding (Pola 15)**:
    Support the four-band RFID operating frequency taxonomy (LF 125–134 kHz, HF 13.56 MHz, UHF 860–960 MHz, and microwave 2.45 GHz and 5.8 GHz) with an explicit, valid single citation to `(Costa dkk., 2021, p. 25)` (*Table 8*).

26. **Canonical Hardware Nomenclature & Specs (Pola 16)**:
    Consistently refer to the fixed reader as **Chainway URA4 berbasis sistem operasi Android 13** (never append synthetic variant suffixes such as `(A13)`). Citing the Ant-RC05 antenna must consistently specify **5 dBi** gain with Right-Hand Circular Polarization (RHCP), avoiding 6 dBi or 9 dBi.

27. **Supporting Protocol De-Complexification (Pola 17)**:
    For foundational protocols and standards not evaluated directly in Chapter 4 (such as EPCglobal Gen2 ALOHA Q-Algorithm and tag quieting in Subchapter 2.2.2), do NOT include mathematical formulas ($L = 2^Q$, $Q \leftarrow \min(15, Q+C)$) or elaborate step-by-step state mechanics. Summarize in a single concise, functional narrative paragraph emphasizing operational impact on dense part populations ($\pm 100\text{ parts}$) in the Pre-Machining Area before data forwarding.

28. **Accessible Hardware Observation Parameter Phrasing (Pola 18)**:
    Present raw RFID observation parameters using clear, direct phrasing:
    - EPC: `Informasi unik EPC tertanam pada *tag* dan berguna untuk ditautkan terhadap nomor identitas *part* (GS1, 2025, pp. 18–20)` (avoiding dense disquisitions on memory banks or surrogate keys in hardware overviews).
    - Read Count: `menunjukkan seberapa sering suatu *tag* berhasil dibaca oleh antena tertentu dalam satu jendela waktu observasi untuk menggambarkan kualitas komunikasi sinyal`.
    - Antenna Spatial Diversity: `nomor *port* fisik antena dicatat untuk menyediakan informasi keragaman spasial dan ini penting dalam membedakan titik kedatangan sinyal`.

29. **Chapter 2 vs. Chapter 3 Diagramming Boundary (Pola 19)**:
    Detailed implementation system architecture diagrams (containing specific project technologies such as Laravel 13, Vue.js, Inertia.js, PostgreSQL 18, Redis 8.8, Python FastAPI inference microservice, Chainway URA4 Android edge service, and Zebra TC21 BLE sled) and detailed end-to-end data flow sequence diagrams belong strictly to **Bab 3 (Rancangan Proyek / Desain Sistem)**, NOT Bab 2. Bab 2 (specifically 2.3.1) must use standard conceptual/literature 4-layer IoT architecture diagrams from reputable Gold Open Access publications (e.g., Aloraini dkk., 2022).

30. **Streamlined Computing & IoT Diction (Pola 20)**:
    Favor natural, established computing and networking terms:
    - Italicized foreign terms: `*database*` (strictly avoid and purge `basis data`), `*background service*` (not `layanan latar belakang`), `*publisher*` (not `penerbit paket`), `*subscriber*` (not `penyerap`), `perangkat *edge*` / `*edge*` (not `tingkat tepi`), `*wireless*` (not `nirkabel` in technical connections), `*buffering*` (not `penyanggaan`), and `*timestamp*` (`*source timestamp*`, `*server timestamp*` rather than `penanda waktu`).
    - Accessible Indonesian terms: `supervisor` (not `penyelia`), `antrean pemrosesan asinkron` (not `infrastruktur antrean kerja asinkron`, and drop `(*Laravel Horizon*)`), `penyimpanan *cache*` (not `penyangga memori`), and `identitas unik` (not `kunci` / `kunci identifikasi deterministik`).
    - Purge internal branding / tool noise: drop `(*Laravel Horizon*)` and `(*part linking*)`.
    - Avoid out-of-context analogies (such as `motor industri` in shop-floor narrative).
    - Explain technical deduplication/idempotency logic clearly: `"Laravel 13 dengan membuat identitas unik dari gabungan nomor EPC, identitas *reader*, nomor *port* antena, dan *source timestamp*"`.

31. **No Narrative Variable Dumps & No Em-Dashes (Pola 21)**:
    - Strictly avoid inserting mathematical variable symbols casually in the middle of narrative sentences where simple verbal descriptions suffice (e.g., eliminate `($t_{src}$)`, `($t_{srv}$)`, `($t_{srv} - t_{src}$)`, `($\pm 2 - 3\text{ detik}$)`).
    - Strictly avoid em-dashes (`—`) throughout manuscript text; use commas, standard hyphens (`-`), or natural sentence restructuring.

32. **Figure Renumbering Post-Deletion (Pola 22)**:
    When a figure is removed or relocated, immediately renumber all subsequent figures across the chapter (and update all in-text callouts) to maintain a continuous, gap-free numbering sequence (`Gambar 2.1`, `Gambar 2.2`, `Gambar 2.3`, `Gambar 2.4`, etc.).

33. **Main Gate Reader Demarcation & Boundary (Pola 23)**:
    Acknowledge the factory Main Gate reader canonically as **Electron HW-VX6346KL-V1** (interfaced via Python edge daemon on Mini-PC `traceability-hw-vx6346kl-v1-edge` for building presence / checkpoint tracking).
    - In the proposal manuscript, mention this device briefly and strictly in Subchapters 1.4 (Batasan Proyek) and 3.4.1 (Desain Arsitektur Sistem Terdistribusi) to provide complete industrial architecture context.
    - Every mention must be explicitly bounded as being **outside the thesis scope**, preserving 100% focus on continuous 2D localization in the Pre-Machining Area using the Chainway URA4.
    - Never include the Electron HW-VX6346KL-V1 in the thesis Bill of Materials (Tabel 3.2) or project resource tables.

34. **Undergraduate Thesis Boundary on Machine Learning (Pola 24)**:
    In Chapter 2 and the academic proposal manuscript, strictly prohibit mentions of Machine Learning algorithms or the broader industrial project repository (`kra-traceability-workspace`) in narrative conclusions. The academic thesis scope is 100% de-scoped to physical UHF RFID sensing, RF propagation in metal environments, and deterministic LDPL trilateration.

35. **Banned English Terminology in Proposal Prose (Pola 25)**:
    Strictly prohibit using the following 4 English phrases in Indonesian manuscript text:
    - `open bay` -> use `tata letak terbuka`, `ruang kerja terbuka`, or `area lantai produksi terbuka`.
    - `engineering constraints` -> use `batasan fisik operasional` or `kendala teknis`.
    - `overhead gantry crane` -> use `derek`, `lintasan operasi derek`, or `ruang operasi derek`; strictly purging `derek jembatan (*crane*)` and `(*crane*)`.
    - `mutual coupling` -> use `kopling medan dekat` or `interaksi medan dekat antar-*tag*`.

36. **Tag Carrier Physical Ground Truth & Typography (Pola 26)**:
    - Never bold `*part-associated tag carrier*` in manuscript text; always use plain text or standard italics.
    - Physical ground truth: Based on field photographic evidence at PT XYZ, the carrier is an industrial laminated card with yellow border (*kartu gantung industri tebal berbingkai kuning yang dilapisi plastik pelindung kedap minyak dan debu*) with a hole for fastening (*lubang sebagai tempat pengait*). It is tied to heavy steel parts via a wire tie (*kawat pengikat*), NOT a fabric lanyard strap. Strictly avoid over-specifying mechanical minutiae or awkward English jargon (`laminated hang-tag`, `chamfered corners`, `metal eyelet / mata ayam`, `twist wire / kawat pilin fleksibel`). Its surface contains two white thermal salvage stickers: (1) Work Order / Salvage Barcode with Job Order, Part Number, and QR code, and (2) Routing / Repair Detail with mining heavy equipment model, assembly unit, machining instructions, and tracking QR code. A compact on-metal passive UHF RFID tag is attached to this laminated card.

37. **Purge Internal Codes & Business Rule Tags (Pola 27)**:
    Strictly prohibit internal codes and operational abbreviations such as `(NO/IDEN)`, `(BR-LOC-004)`, and `(DEC-RFID-020)` in manuscript prose, tables, or figure captions. Replace them with standard descriptive academic phrasing (e.g., `nomor identitas unik *part*`, `Diagram Status Siklus Hidup Transisi Lokasi *Part*`).

38. **Purge Fractional Wavelength Coupling Formulas (Pola 28)**:
    Do not introduce arbitrary fractional wavelength formulas (such as $\frac{\lambda}{8} \approx 4\text{ cm}$) for near-field tag coupling in narrative prose. Express coupling limits through empirical physical separation thresholds ($> 10 - 20\text{ cm}$) and resonance detuning concepts.

39. **Chapter 2 vs. Chapter 3 Scoping Boundary for Physical Layout (Pola 29)**:
    Chapter 2 (Subchapter 2.4) must strictly focus on the physical characteristics of the tracked parts, tag carriers, and open workshop environment. Specific hardware coordinates ($\mathbf{a}_1, \mathbf{a}_2, \mathbf{a}_3$), azimuth orientations ($+45^\circ, -45^\circ, 180^\circ$), mounting elevations ($1{,}0\text{ m}$), clamping bracket details, and hardware placement layout blueprints belong exclusively to Chapter 3 (Subchapter 3.4.2).

40. **Location Status Phrasing & Diagram Nomenclature (Pola 30)**:
    Strictly prohibit using raw English database enum literals `CURRENT`, `STALE`, and `UNOBSERVED` in Indonesian manuscript narrative prose, tables, and diagrams.
    Furthermore, strictly avoid awkward listing patterns with explanatory parentheticals like `"tiga kondisi: status terkini (*posisi aktif*), status tertahan (*peringatan oklusi sementara*), dan status belum teramati"` or redundant parentheticals like `(*posisi aktif*)` and `(*peringatan oklusi sementara*)`.
    Instead, use natural, direct, and fluid academic Indonesian phrasing:
    - In narrative prose: use clean, direct terms without explanatory parentheses (`status terkini`, `status tertahan`, `status belum teramati`) or fluid functional descriptions (e.g., *part* terdeteksi aktif, posisi dipertahankan saat terhalang sementara, atau sinyal terputus di luar toleransi waktu).
    - In state machine diagrams and database table schemas: use clean uppercase identifiers (`TERKINI`, `TERTAHAN`, `BELUM_TERAMATI`).

41. **Subchapter 3.1 Structural Conciseness (Pola 31)**:
    Subchapter 3.1 (*Garis Besar Proyek*) must strictly be bounded to exactly 3 cohesive, dense paragraphs:
    - Paragraph 1: Problem background, engineering object, and clean working area spatial bounding box ($13{,}00\text{ m} \times 7{,}00\text{ m}$).
    - Paragraph 2: Physical sensing hardware (Chainway URA4, Ant-RC05, *part-associated tag carrier*, Zebra TC21), MQTT/Redis middleware, and Python FastAPI LDPL trilateration solver.
    - Paragraph 3: System deliverables (continuous 2D $(x,y)$ coordinates, location freshness/retention tracking, and real-time Vue.js/Inertia.js web dashboard).

42. **Multi-Atomic Commit & Staging Governance (Pola 32)**:
    - **Strict Manual User Command Gate (`git add` and `git commit`)**: Autonomous agents are strictly prohibited from executing `git add` or `git commit` on behalf of the user unless the user explicitly and unambiguously commands `git add` or `commit` in the current chat turn. Automated review hooks, stop hooks, or artifact approvals (`RequestFeedback: true` auto-approvals) DO NOT constitute permission to stage or commit. All modifications and newly created files must remain strictly in the unstaged working tree / untracked files until the user explicitly commands to stage them.
    - When executing git commits upon explicit user instruction, strictly organize changes into multiple atomic commits rather than a single squash commit:
      - Separate specific subchapter textual refactoring from broad manuscript-wide terminology sweeps.
      - For multi-chapter proposal audits and sweeps, organize commits into clean chapter-level atomic commits (e.g. separate commits for Bab 1, Bab 2, Bab 3, and governance/linting).
      - Keep DOX contracts, skill documentation, and automated verification linters in a distinct governance commit.
      - If the user has manually staged all changes across multiple chapters at once, use pathspec-targeted commits (`git commit <paths> -m "..."`) to commit changes atomically chapter by chapter without resetting or un-staging the index.
      - Ensure every commit has a clear Conventional Commits message (`refactor(...)`, `docs(...)`, etc.) and leaves the repository in a clean, passing verification state.

43. **Typography and Casing of `area *pre-machining*` (Pola 33)**:
    In all proposal manuscript body text, tables, figure captions, image alt text, and flowchart node strings, `"area *pre-machining*"` must be written in lowercase with foreign italics (or capitalized as `"Area *pre-machining*"` strictly when starting a sentence). Plain capitalized `"Area Pre-Machining"` is strictly prohibited in manuscript text. The registered Indonesian thesis working title in quotation marks remains the sole permitted exception.

44. **Hardware Enclosure & Edge Computing Diction Simplicity (Pola 34)**:
    Do not use overly dense, synthetic, or awkward jargon to describe hardware enclosures or single board computers:
    - Replace `"sasis aluminium industri"` or `"sasis terproteksi"` with simple, accessible terms: `"perangkat"` or `"di dalam perangkat"`.
    - Simplify Single Board Computer mentions from bloated formulations like `"kebutuhan unit komputer mini eksternal (*Single Board Computer* / SBC)"` to direct, concise phrasing: `"kebutuhan unit *Single Board Computer* (SBC)"`.

45. **Multi-Chapter Terminology Sweep Protocol (Pola 35)**:
    When user feedback introduces a terminology change or stylistic correction, never restrict the update to the subchapters touched in the previous turn. Always execute a repository-wide grep sweep across ALL 20 proposal subchapters (Bab 1, Bab 2, Bab 3), chapter index files, and DOX contracts.
    Enforce universal bans across the manuscript:
    - `benda kerja` -> `*part*` / `part`
    - physical `komponen` -> `*part*` / `part` (preserve `komponen` only for software/hardware modules or budget items)
    - `bengkel` / `lantai bengkel` -> `lantai produksi` / `fasilitas manufaktur`
    - `lanyard`, `tali strap`, `kantong pembawa`, `kantong polimer` -> `Media Kartu Gantung (*Part-Associated Tag Carrier*)` and `Kawat Pengikat Fleksibel`
    - `basis data` -> `*database*`
    - No mentions of Machine Learning in the proposal manuscript (including Chapter 3 conclusions).

46. **Crane Simplification and Redundant Parenthetical Purging (Pola 36)**:
    - Purge `derek jembatan (*crane*)` and `(*crane*)` in favor of direct, natural terms: `derek`, `lintasan operasi derek`, or `ruang operasi derek`.
    - Purge redundant English glosses in parentheses when the Indonesian concept is already established (e.g., purge `(*all-in-one edge computing device*)`, `(*anchors*)`, `(*anchor nodes*)`, `(*local buffering* berbasis SQLite)`, `(*FIFO replay*)`).
    - Avoid repetitive, stiff shop-floor phrases: use `area produksi terbuka` (not `area lantai produksi terbuka`), `lingkungan produksi` (not `lingkungan lantai produksi`), and `area produksi pabrik` (not `lantai produksi pabrik`).
    - Remove unnecessary parentheses around numbers/clauses (e.g., `hingga lebih dari $20\text{ dB}$` instead of `(hingga lebih dari $20\text{ dB})`).
    - Keep Chapter 2 conceptually focused without dumping Chapter 3 implementation details (such as antenna mounting elevations or non-existent subchapter cross-references).

47. **Factory Environment Diction, Tag Carrier Labels & Hardware Trim (Pola 37)**:
    - Consistently use `lingkungan produksi` for the shop-floor / factory environment (purging `lingkungan manufaktur` and `lantai produksi manufaktur`).
    - Standardize the two thermal stickers on the *part-associated tag carrier* as `stiker label *Disassembly* dan *Work Order*`.
    - Trim redundant adjectives from hardware model identifiers (e.g., `tiga unit antena Chainway Ant-RC05`, purging redundant `terarah` before antenna model name).
    - Spell out full English acronyms on first occurrence in narrative: `*Message Queuing Telemetry Transport* (MQTT)`.
    - In Chapter 2 (Subchapter 2.3), prune micro parameter formulaic clauses (such as `($\Delta t = 2 - 3\text{ detik}$)`) from general IoT middleware descriptions, delegating specific parameter values to Subchapter 2.5 and Chapter 3.

48. **Accessible, Common Indonesian Technical Diction (Pola 38)**:
    - Enforce common, accessible, and natural Indonesian vocabulary across all manuscript chapters:
      - Use `penyaringan` (strictly purge obscure/literary `penapisan` and `tapis`).
      - Use `meningkatkan ... secara semu` (strictly purge metaphorical `menggelembungkan`).
      - Use natural contextual Indonesian terms for distortion: `mengacaukan` or `merusak` (for estimation results / physical relations), `pergeseran waktu` (for timing and synchronization), and `mengalami penyimpangan akibat` (for deviation from theoretical models), strictly purging `mendistorsi`, `terdistorsi`, and `distorsi`.
      - Use direct functional phrasing: `tahapan estimasi spasial` or `tahapan pemrosesan koordinat` (strictly purging metaphorical `pipa pemrosesan spasial`).

49. **Theoretical Scoping & Granularity Boundary for IoT Protocols (Bab 2 vs Bab 3) (Pola 39)**:
    - Subchapter 2.3 must strictly remain theoretical and conceptual:
      - Explain the fundamental principles and mechanics of HTTP REST and MQTT (request-response vs publish-subscribe, TCP overhead, QoS mechanisms, payload efficiency).
      - Contrast their technical trade-offs objectively in a structured comparative table without bias.
      - Map them to high-level architectural roles in the project (e.g. HTTP REST for synchronous spatial coordinate inference; MQTT for high-frequency telemetry observation streaming).
      - Avoid granular implementation details (such as microservice endpoints, database schemas, controller logic, or edge service background threads) in Chapter 2; reserve all implementation specifics strictly for Chapter 3.

50. **Problem-Grounded Scientific Justification Prior to Architectural Mitigation (Pola 40)**:
    - Every architectural mitigation mechanism (e.g., Redis caching for deduplication, SQLite local buffering, sliding-window truncated mean filtering, validation gates) must be introduced by first articulating and substantiating the root physical or network failure mode using reputable scientific citations.
    - The narrative must frame the engineering solution as a direct, evidence-based response to proven industrial/physical phenomena (such as RF multipath reflections, burst telemetry packet storms, or shop-floor connectivity dropouts), never presenting solutions in a vacuum or as arbitrary design choices.

51. **Clean Theoretical Table Design & Post-Table Analytical Exposition (Bab 2) (Pola 41)**:
    - Comparative or theoretical review tables in Chapter 2 must remain clean, concise, and focused on core comparative technical parameters/attributes.
    - Strictly avoid embedding dense narrative analysis columns (such as `Analisis Karakteristik Teknis`) inside table cells.
    - Dissecting trade-offs, engineering implications, and detailed technical rationale must be developed in depth within dedicated analytical paragraphs immediately following the table.

52. **Universal Elimination of Redundant Parenthetical Glosses across Proposal Chapters (Pola 42)**:
    - Thoroughly eliminate unnecessary English glosses in parentheses (`(*...*)`) throughout Bab 1, Bab 2, and Bab 3 whenever clear Indonesian academic terms are available (e.g., `surat perintah kerja`, `waktu tunggu mesin`, `kondisi diam`, `pabrik cerdas`, `celah penelitian`, `komputasi awan`, `braket penjepit kaku`, `keragaman sudut kedatangan sinyal`, `catatan audit permanen`, `galat estimasi ekstrem`, `kondisi terburuk`).
    - Reserve parentheses exclusively for official acronym introductions on first occurrence (e.g., *Electronic Product Code* (EPC), *Received Signal Strength Indicator* (RSSI), *Message Queuing Telemetry Transport* (MQTT)) or use plain italics directly for terms without established Indonesian equivalents (*backscatter*, *firmware*, *broker*).

53. **Transformation of Rigid Bulleted Lists into Fluid Thematic Narrative (Pola 43)**:
    - Strictly avoid presentation-style numbered lists with bold subheadings and colons (`1. **Judul**: ...`) in proposal prose (specifically in Subchapters 1.2, 1.5, 1.6, and theoretical reviews).
    - Transform rigid bullet enumerations into cohesive, multi-sentence academic narrative paragraphs structured by theme, utilizing organic transition phrases and logical topic sentences.

54. **Harmonized Terminology in Mermaid Flowchart & Sequence Diagrams (Pola 44)**:
    - Node text, branch conditions, and connection labels in Mermaid flowcharts and sequence diagrams must strictly align with the Indonesian academic terminology used in narrative prose (e.g., `Duplikat (Pesan Berulang)`, `Proyeksi Pembatas Spasial`, `Uji Stres Kepadatan Multi-Tag`).
    - Avoid leaving raw English words or half-translated hybrid phrases inside diagram node labels when established Indonesian terms are used in the text.

55. **Academic Modesty & Research Expectation Tone in Proposal Manuscripts (Pola 45)**:
    - In proposal manuscripts (Chapters 1–3), strictly avoid using absolute deterministic claim verbs (`menjamin`, `memastikan`, `dapat dipertahankan secara konsisten`) to assert system performance or accuracy prior to empirical evaluation in Chapter 4.
    - Employ measurable research-expectation and engineering-intent phrasing (`diharapkan dapat...`, `dirancang agar...`, `memungkinkan dilakukannya...`, `menjaga...`, `menguji...`).
    - Frame localization robustness, accuracy targets, and filtering stability as intended objectives and experimental hypotheses to be validated through empirical testing protocols.

56. **Electromagnetic Field Interaction Precision (Pola 46)**:
    - Electromagnetic fields and wave phenomena do not collide mechanically.
    - Reserve the term `tabrakan` strictly for radio packet / transmission collisions (`tabrakan sinyal/paket radio`) or mechanical physical impacts.
    - For wave phenomena and electromagnetic field interactions, use physically precise terminology: `interaksi medan elektromagnetik`, `kopling medan dekat`, or `interferensi gelombang`.

57. **De-complexifying Standard Protocol Theory (Pola 47)**:
    - Do not embed project-specific micro-implementation parameter numbers (such as `2 hingga 3 detik` or specific moving-average filter windows) into introductory expositions of foundational international standards (EPCglobal Gen2, ISO/IEC 18000-63).
    - Maintain standard protocol theoretical explanations at the architectural and standard-compliant level, delegating system-specific filtering parameters and implementation constants strictly to the localization methodology and experimental design subchapters (Subchapter 2.5 and Chapter 3).

58. **Direct Technical Headings (Pola 48)**:
    - When titling technical methodologies, testing paradigms, or industry-standard frameworks in subchapter/section headings, use the concise, recognized standard term directly (italicized for foreign terms, e.g. `### 2.6.1. *Black Box Testing*` and `#### 1. Prosedur *Black Box Testing*`), rather than verbose hybrid composite headings (such as `### 2.6.1. Pengujian Fungsional Sistem (*Black Box Testing*)` or `#### 1. Prosedur Pengujian Fungsional dan Integrasi Sistem (Black-Box Testing)`).
    - Ensure foreign terms are properly italicized to maintain full compliance with ITK academic typography guidelines.

59. **Dual-Pillar Systems Engineering Evaluation Framework (Pola 49)**:
    - In systems engineering projects ("Rancang Bangun Sistem..."), structure performance evaluation into two mandatory pillars:
      1. Structural software/hardware integration verification (*Black Box Testing* of distributed data pipelines across all 7 architectural modules with 100% PASS criterion).
      2. Empirical validation of continuous physical metrics (Euclidean spatial error, MAE and RMSE as accuracy/error metrics, repeated fixed-position dispersion as the precision metric, empirical propagation parameter calibration, multi-tag density, and latency). CDF is excluded per advisor alignment.
    - Maintain 1:1 cross-chapter synchronization between Chapter 1 (research framework), Chapter 2 (theoretical foundation), and Chapter 3 (technical flowchart, testing procedures, and project schedule).

60. **Substring Collision Avoidance for Banned Vocabulary (Pola 50)**:
    - Beware of substring collisions where a prohibited term (e.g., `basis data`) is embedded inside a legitimate Indonesian word (e.g., `berbasis data`).
    - Actively avoid writing the sequence `basis data` in any form; substitute with precise academic alternatives such as `berdasarkan pengukuran fisik di lapangan`, `berdasarkan data observasi`, or `berorientasi data`.

61. **Purging "Armada" in Workshop Context (Pola 51)**:
    - Do not use the word `armada` (which carries mass-transport or military fleet connotations) to describe material handling vehicles in a workshop setting. Use `unit *forklift*`, `*forklift*`, or `pergerakan *forklift*`.

62. **Permitting Standard Foreign Technical Terms (Pola 52)**:
    - Standard foreign technical terms such as `*sliding window*` and `*Log-Distance Path Loss* (LDPL)` should be used directly in italics without forcing awkward or rigid literal translations.

63. **De-cluttering Micro-Implementation Details from Chapter 2 (Pola 53)**:
    - Theoretical discussions in Chapter 2 must remain at the conceptual signal processing and architectural module level. Exclude granular micro-implementation details (such as specific SQL table names like `raw_rfid_observations`, Redis TTL seconds, internal HTTP REST routes like `POST /api/v1/spatial/...`, or specific UI framework bindings), delegating them to Chapter 3.

64. **Operational Time-Threshold Evidence Boundary (Pola 54)**:
    - Treat the 30-second retained-status threshold and the 120-second unobserved-status threshold as provisional research parameters requiring field evaluation. These statuses indicate only the absence of sufficient localization evidence and must never be presented as proof that a part is physically obstructed or has exited the Pre-Machining Area.

66. **Theoretical Claim Citation Grounding & Engineering Intent Tone (Pola 56)**:
    - Every theoretical, mathematical, or comparative algorithmic claim (such as computational complexity, determinism, or convergence properties of closed-form Linear Least Squares vs iterative optimization) must be explicitly grounded with authoritative primary literature citations (e.g., Stefanoni dkk., 2025, pp. 5–8).
    - Avoid leaving comparative algorithmic advantages as bare, ungrounded assertions that read like speculative author claims.
    - Pair theoretical grounding with *engineering intent tone* (stating the design purpose and anticipated operational performance rather than asserting unverified absolute superiority before empirical testing).

67. **AoA Terminology Avoidance & Physical Precision (Pola 57)**:
    - Strictly avoid using ambiguous angle phrases such as `sudut datang sinyal` or `sudut kedatangan sinyal` in manuscript narrative, as they create confusion with Angle of Arrival (AoA) localization techniques that require phased antenna arrays.
    - Substitute with physically precise terms: `orientasi fisik antena *tag*` (for swinging tag carriers) and `keragaman spasial arah cakupan antena (*spatial diversity*)` (for geometric antenna placement).

68. **Metaphorical Term "Sarat" Avoidance & Natural Narrative Phrasing (Pola 58)**:
    - Strictly avoid the literary/metaphorical adjective `sarat` (e.g., `sarat dengan fluktuasi sinyal`, `sarat gangguan sinyal`, `sarat pantulan`). Substitute with objective, measured engineering expressions: `memiliki fluktuasi tinggi akibat`, `dengan tingkat gangguan sinyal tinggi`, `dengan intensitas gangguan sinyal yang tinggi`, or `memiliki banyak pantulan`.
    - Strictly avoid embedding redundant mechanical explanations into long, nested parenthetical clauses (such as `(*20% truncated mean* dengan mengeliminasi 20% nilai teratas dan 20% nilai terbawah serta menyisakan 60% sampel tengah)`). Formulate such algorithmic mechanics into elegant, free-flowing standalone narrative sentences.

69. **Jargon & Metaphor Elimination & Operational Threshold Modesty (Pola 59)**:
    - Strictly eliminate medical/specialist jargon `oklusi` in favor of natural accessible terms: `terhalang sementara`, `halangan fisik sementara`, `sinyal terhalang sementara`, or `halangan fisik logam`.
    - Strictly eliminate `usang` in status management descriptions in favor of `retensi koordinat` or `perkiraan batas toleransi penahanan posisi`.
    - Strictly eliminate loanword `temporer` in favor of standard Indonesian `sementara` or `untuk sementara waktu`.
    - Strictly eliminate abstract `domain kerja` in favor of concrete `rentang batas fisik area kerja efektif bersih`.
    - Strictly eliminate literal `jendela berjalan` in favor of standard technical `interval *sliding window*` or `interval waktu observasi`.
    - Strictly eliminate `estimasi sintetik`, `koordinat semu`, and `posisi semu` in favor of `perhitungan koordinat baru dengan data yang tidak lengkap guna menghindari lonjakan galat posisi`.
    - Strictly eliminate `sorotan utama berkas antena` in favor of `area pancaran utama antena` or `cakupan radiasi terarah`.
    - Academic Modesty for Operational Thresholds: Numerical parameters (such as $\Delta t = 2 - 3\text{ detik}$, $\alpha = 20\%$, $30\text{ detik}$ retention, and $120\text{ detik}$ timeout) must always be framed as preliminary design estimates subject to empirical evaluation and adjustment during field trials.

70. **Narrative Formula Description Invariant (Pola 91 - Supersedes Pola 60)**:
    - Every display math equation (`$$ ... $$`) across Chapters 2 and 3 must define all constituent symbols, parameters, and physical units directly in cohesive, fluid academic narrative paragraphs immediately following the equation.
    - Strictly prohibit using vertical bulleted definition lists under `di mana:` (e.g., `di mana:` followed by `- $simbol$ adalah ...;`).

71. **Literature-Derived Authoritative Diagrams vs. Custom Diagram Prohibitions (Pola 61)**:
    - Never fabricate custom mock diagrams, synthetic drawings, or artificial Mermaid charts for foundational and theoretical concepts (such as geometric trilateration circle intersections, sliding time window overlapping time slices, multipath reflections) when peer-reviewed, authoritative diagrams exist in cited Gold Open Access literature.
    - Extract the authentic diagram directly from the open-access source PDF, save it as a high-resolution clean PNG in `proposal/images/`, reference it with an academic Indonesian caption and explicit citation, and provide deep analytical narrative discussing its operational implications for the proposed system design.
    - Reserve native Mermaid.js blocks strictly for engineering system architecture, telemetry data flows, E2E sequence interactions, and operational flowcharts authored by the researcher.

72. **Hardware Visual Introduction & Protection Diction Precision (Pola 62)**:
    - Proactive figure introductions for hardware components must remain clean and directly introduce the principal visual object (e.g. `Bentuk fisik antena panel Chainway Ant-RC05 diilustrasikan pada Gambar 2.4.`), strictly avoiding premature or clunky mechanical minutiae (such as `dan mekanisme braket penjepit tiang`).
    - Strictly avoid colloquial or automotive terms like `bodi` as well as prohibited `sasis`; express passive cooling and physical construction via precise technical diction such as `struktur paduan aluminium pada perangkat` or `konstruksi paduan aluminium pada perangkat`.
    - Strictly avoid awkward literal translations with duplicate English glosses like `rumah pelindung (*radome*)`; express environmental durability via standard industrial protection concepts such as `tingkat proteksi fisik berstandar IP67` and simple mounting phrases (`dudukan penjepit pada bagian belakang`).
    - Eliminate synthetic literature gap flowcharts that duplicate comprehensive comparative literature tables; transition directly and cohesively from tabular syntheses into system engineering objectives.

73. **Parameter-Grounded Visual Scoping & Literature Decomposition (Pola 63)**:
    - Bound visual representations strictly to physical parameters measured by the system (e.g. geometric propagation paths in Gambar 2.6, avoiding complex-plane phasor diagrams when carrier phase is unmeasured).
    - Avoid merging disparate visual concepts into composite figures. When theoretical phenomena have distinct dimensions, present the directly measured physical aspect visually (LOS vs NLOS geometry) and explain the underlying phase/interference phenomena in fluid, qualitative analytical narrative without introducing unmeasured domain diagrams.
    - Maintain gapless sequential figure numbering across all subsequent figures in the chapter, synchronizing all text callouts and physical image filenames in `proposal/images/` 1:1. Bab 2 maintains exactly 8 sequential figures (Gambar 2.1 to Gambar 2.8).

74. **Fluid Narrative Phrasing & In-Sentence Colon Prohibition (Pola 64)**:
    - **Anti-Parenthetical Insertion Invariant**: Never embed parenthetical explanatory clauses (such as `(maupun...)` or alternative phrasing) inside the subject or main clause of a sentence. Integrate both components into a fluid, unified subject structure (e.g. `Kondisi tersebut menyebabkan sinyal interogasi dari antena *reader* maupun respons hamburan balik dari *tag* merambat melalui...`).
    - **Anti-Colon Listing in Sentence Prose Invariant**: Never use a colon `:` in the middle of a narrative sentence to introduce categories, classifications, or dual conditions (such as `...merambat melalui dua kategori lintasan:`). Structure the sentence with fluid connective conjunctions (e.g. `...merambat melalui lintasan langsung (*Line-of-Sight* atau LOS) sekaligus menempuh berbagai lintasan pantulan (*Non-Line-of-Sight* atau NLOS)...`).
    - **Diction & Calque Hygiene**: Strictly avoid `di mana` as a relative pronoun; replace informal mathematical abbreviations like `($\text{Re}$ vs $\text{Im}$)` with formal Indonesian academic descriptions (`bidang kompleks dengan sumbu riil dan imajiner`); eliminate redundant foreign jargon glosses like `(*propagation delay*)` and `(*deep fading*)` when clear Indonesian explanations are provided.

75. **Parameter-Grounded Visual Scoping & Defense Boundary Preservation (Pola 65)**:
    - **Academic Defense Boundary Invariant**: Every figure included in theoretical literature reviews must align strictly with the sensing capabilities and processing boundaries of the proposed hardware/software architecture.
    - Avoid introducing figures representing unmeasured signal features (e.g., carrier phase, complex phasor planes, AoA angle vectors, Doppler shifts, CSI amplitude-phase matrices) when the engineered system relies strictly on RSSI (scalar received power).
    - **Qualitative Analytical Exposition**: Explain underlying physical mechanisms (such as wave phase difference and constructive/destructive interference) qualitatively in narrative prose to justify empirical signal fluctuations and preprocessing needs (such as sliding window and truncated mean filtering), without exposing the defense to questions on why unmeasured signal domains are visually diagrammed.
    - **Figure Renumbering Invariant**: When a figure is eliminated or merged, renumber all subsequent figures without gaps, maintaining exact 1:1 alignment between text callouts, captions, and image filenames in `proposal/images/`. Bab 2 strictly maintains 8 sequential figures (Gambar 2.1 to Gambar 2.8).

76. **Scientific Citation Semantic Grounding & Honest Design Boundary Specification (Pola 66)**:
    - **Strict Semantic Attribution Invariant**: Never attribute algorithms, quantitative trimming parameters, or comparative performance claims to published literature unless the cited source explicitly describes, measures, or formulates them.
    - **Provisional System Design Parameter Separation**: Transparently demarcate researcher-designed system parameters (such as a 20% truncated mean filter on both tails, sliding window durations, and spatial retention timeouts) as *parameter perancangan awal yang dihipotesiskan oleh peneliti* to be empirically evaluated, rather than falsely attributing them to literature that studied different methods (e.g. curve fitting or Kalman filters).
    - **Closed-Form Matrix Derivations**: Ground circle subtraction, quadratic-term elimination, and the two-dimensional matrix system in Jo and Kim (2018, p. 5). When expressing the full-rank square-system inverse as $\hat{\mathbf{p}} = (\mathbf{A}^T\mathbf{A})^{-1}\mathbf{A}^T\mathbf{b}$, identify it as the algebraically equivalent LLS form and state the entries of $\mathbf{A}$ and $\mathbf{b}$ explicitly. Cannizzaro et al. (2020, p. 6) may support the adapted three-circle illustration but must not be cited as the source of the general LLS matrix equation.
    - **Source-Specific Formula Boundaries**: Attribute the alpha-trimmed mean formula and ceiling-based trimming count to Iannizzotto et al. (2022, p. 10). Attribute the passive UHF RFID LDPL equation, its algebraically correct distance inversion, and the distance-circle relation to Pereira (2025, p. 14). Treat the trimming proportion, time-window duration, minimum sample count, geometric threshold, and status timeouts as researcher-defined provisional parameters.
    - **Linear Algebraic vs Geometric Range Residual Distinction**: For square non-singular systems (e.g. $2 \times 2$ for 3 anchors), acknowledge that algebraic residual $\|\mathbf{A}\hat{\mathbf{p}} - \mathbf{b}\| = 0$ is trivially zero; validate spatial physical consistency strictly via the non-linear geometric range residual $\epsilon_{geom} = \sum (\sqrt{(\hat{x}-x_i)^2+(\hat{y}-y_i)^2} - \hat{d}_i)^2$ (Stefanoni et al., 2025).
    - **Terminology Precision in Geometry**: Strictly prohibit using `lingkaran konsentris` when describing distance circles centered at distinct perimeter reader antennas (enforce `tiga lingkaran jarak` / `lingkaran jarak`).

77. **Natural Technical Indonesian Diction vs. Awkward Literal Calques (Pola 67)**:
    - **Calque Elimination Invariant**: Strictly purge literal, stiff translations (*calques*) of English RFID and network protocol literature into Indonesian.
    - **Interrogation**: Replace `interogasi` / `sinyal interogasi` with natural operational terms: `sinyal radio pemindai`, `sinyal radio dari antena *reader*`, or `sinyal pancaran dari antena *reader*`.
    - **Physical Interaction**: Drop redundant philosophical/physical markers like `fisis` or `fisik` when context is self-evident (e.g., `Interaksi antara gelombang radio...`, not `Interaksi fisis antara...`).
    - **Beam & Workspace**: Avoid optical terms like `berkas` and workshop-level terms like `ruang kerja` when referring to small load platforms: use `gelombang radio berpolarisasi melingkar (RHCP) yang mencakup seluruh area palet berdimensi $1{,}0\text{ m} \times 1{,}0\text{ m}$`.
    - **Frame**: In Gen2 DFSA protocol exposition, replace literal `bingkai (frame)` with operational time-slot allocation: `alokasi *slot* waktu` / `jumlah *slot* waktu`.
    - **Inventoried Flag**: Replace literal `status bendera` or `bendera inventarisasi` with formal technical state: `status inventarisasi ($A \to B$)`.
    - **Protocol Rounds / Contention**: Replace sports/competition metaphor `bersaing pada putaran` with protocol operational terminology: `merespons pada siklus pembacaan berikutnya`.

78. **Natural Academic Engineering Prose & Connotation Hygiene (Pola 68)**:
    - **Connotation Hygiene**: Purge technical terms with misleading everyday or chemical associations:
      - `bujur sangkar` -> use formal linear algebra term `matriks persegi` or direct dimension `berukuran $2 \times 2$`.
      - `residu` -> replace with engineering precision: `galat sisa`, `selisih aljabar linear`, or `penyimpangan jarak geometris`.
      - `rintangan` -> replace obstacle-race diction with factory environment terminology: `objek penghalang` or `halangan fisik`.
      - `melayani` -> replace consumer service calque of *serving* with computational verbs: `memproses`, `menjalankan`, or `mengeksekusi`.
    - **Statistical & Physical Outlier Terminology**: The word `ekstrem` is explicitly permitted for describing statistical distributions, signal fluctuations, or physical operating conditions (e.g. `nilai ekstrem`, `secara ekstrem`, `fluktuasi ekstrem`, `galat ekstrem`), while `pencilan` remains strictly purged.
    - **De-Jargonization to Grounded Physics**:
      - Avoid stacking abstract theoretical physics terms (`fase`, `orde`, `pemantul`) in summary clauses; express physical effects directly as shifts in wave combination patterns across centimeter scales.
      - Avoid `sudut datang` (*angle of arrival*) to prevent confusion with AoA positioning methods; express as tag antenna orientation and alignment of antenna faces.
      - Avoid specialist radar terms like `monostatik` and verbal `pangkat empat` in general narratives; explain two-way propagation round-trip power loss $P_r \propto d^{-4}$.
    - **Natural Computational Phrasing**:
      - Avoid piling up abstract jargon (`temporal`, `penyaringan`, `statistik`, `sesaat`); describe concrete computational grouping in sliding time-windows.
      - Avoid stiff literal translation `penyaringan rata-rata terpangkas`; use the standard algorithm name `*truncated mean*`.

79. **Unmeasured Wave Parameter Hygiene & Direct Engineering Impact Explanation (Pola 69)**:
    - **Unmeasured Physical Parameter Rule**: When a sensing system does not measure a specific wave property (such as carrier phase $\phi$, angle of arrival $\theta$, or actual hopping frequency), strictly avoid displaying theoretical micro-formulas for those parameters (such as $\lambda = \frac{c}{f}$ or $\Delta\phi_i = \frac{2\pi(d_i - d)}{\lambda}$). Such formulas do not contribute to computational architecture and invite dangerous examiner traps during defense.
    - **Direct Engineering Impact Formulation**: Connect wave interference phenomena directly to the observable variable measured by the hardware (RSSI):
      - Constructive wave combination $\to$ artificial increase in received signal power (`meningkatkan daya sinyal terima secara semu`).
      - Destructive wave combination $\to$ sharp/extreme drop in received signal power (`menurunkan daya sinyal terima secara ekstrem` or `secara tajam`).
    - **Mathematical Proportionality**: In engineering methodology writing, present linear algebra systems directly in standard matrix form $\mathbf{A}\mathbf{p} = \mathbf{b}$ and cite primary literature derivations; avoid pedestrian step-by-step quadratic algebra elimination and omit unnecessary 3D slant-range elevation derivations when reader antennas are mounted at uniform elevation.

80. **Subchapter 2.1 Structural Invariant (Pola 80)**:
    - **Lean 3-Part Structure**: Subchapter 2.1 (*Penelitian Terdahulu*) consists strictly of:
      1. Exactly 1 introductory paragraph introducing Tabel 2.1 directly (`"...disajikan pada Tabel 2.1."`).
      2. Tabel 2.1 with exactly 5 canonical columns (`No.`, `Peneliti/Sumber`, `Fokus Kajian`, `Metode/Temuan Utama`, `Keterkaitan dengan Penelitian`) and exactly 5 literature rows (Stefanoni dkk., 2025; Tong dkk., 2018; Cannizzaro dkk., 2020; Shi dkk., 2020; Zhang dkk., 2021). A 6th row or arbitrary extra rows are strictly prohibited.
      3. Exactly 1 closing synthesis paragraph formulating the distinct research gap resolved by the thesis system.
    - Avoid preliminary narrative summaries or bullet points before the table.

81. **Cross-Chapter Deduplication & Procedural Scoping (Subbab 3.3 vs Subbab 3.6) (Pola 81)**:
    - **Procedural Scoping in Subchapter 3.3**: Subchapter 3.3 (*Prosedur Pelaksanaan*) owns system requirements (3.3.1), technical data processing workflows (3.3.2), and system testing/evaluation procedures (3.3.3) only.
    - **Zero Schedule Duplication**: Do NOT duplicate the project timeline calendar, weekly task allocations, or milestone summaries in Subchapter 3.3; all chronological schedule details belong exclusively to Subchapter 3.6 (*Rencana Jadwal Proyek* / Tabel 3.4).

82. **Academic Relevance Hygiene (No Meta-Commentary in Subchapter 1.6) (Pola 82)**:
    - Subchapter 1.6.2 (*Relevansi dengan Pengembangan Akademik*) must focus purely on genuine scientific, technical, and pedagogical contributions of the engineered system (e.g. applied IIoT research, empirical comparative evaluation).
    - Meta-commentary regarding authorial bibliographic compliance (such as citing $\ge 2018$ Gold Open Access literature) does NOT constitute a system contribution and is strictly prohibited from being listed as an academic project relevance.

83. **In-Sentence Colon & Redundant Parenthetical Elimination (Pola 83)**:
    - Never use a colon `:` in the middle of a narrative sentence to introduce items, classifications, or conditions. Structure sentences with fluid connective conjunctions.
    - Eliminate redundant foreign glosses in parentheses like `(system verification)`, `(end-to-end latency)`, `(N ant = 3)`, and `(n, RSSI_0)` when the Indonesian or mathematical narrative is self-evident.

84. **Shop-Floor Spatial Diction: Preferring "Area" over "Lantai" (Pola 84)**:
    - Prefer natural spatial terms `area kerja`, `area produksi`, or `area pre-machining` rather than literal calques like `lantai produksi`. Strictly purge `lantai produksi` from manuscript prose.

85. **De-Escalation of Network & Data Jargon (Pola 85)**:
    - Replace `ingress` in narrative and Mermaid diagram labels with `penerimaan telemetri` / `layanan penerima telemetri`.
    - Replace `paket telemetri` with `data telemetri` or `pesan telemetri`.
    - Replace `populasi pengujian` with `kumpulan titik pengujian`.
    - Replace `lapangan bergerak` with `perangkat bergerak` or `perangkat genggam`.
    - Replace `ground truth` with `acuan aktual`.

86. **Proposal Expectation Tone vs. Rigid Performance Metric Locking (Pola 86)**:
    - In proposal chapters, strictly avoid locking rigid pass/fail target percentages ($\ge 98\%$) and absolute latency cutoffs ($< 4\text{ detik}$); frame them as empirical evaluations of protocol completeness and real-time update responsivity.
    - For spatial error, relax rigid pass/fail boundaries (such as $\text{MAE} \le 1{,}5\text{ m}$) into empirical evaluations of proximity to physical pallet dimensions ($\pm 1 \times 1\text{ m}$) within visual Line-of-Sight (Option B).

87. **Direct Standard Technical Terms & Calque Purge (Pola 87)**:
    - Adopsi langsung istilah teknis internasional yang telah mapan dalam cetak miring (*italics*), seperti `*tag quieting*`, `*sliding window*`, dan `*modulated backscatter*`.
    - Dilarang keras menggunakan terjemahan harfiah kaku (*calque*) yang diikuti oleh kurung bahasa Inggris redundan, seperti `peredaman respons *tag* (*tag quieting*)` atau `dibungkam sementara`.

88. **Paper-Specific Benchmark/Scenario Label Purge (Pola 88)**:
    - Dalam tinjauan pustaka (Subbab 2.1) dan tinjauan teori, dilarang menyerap label skenario pengujian internal atau kode lingkungan milik paper pihak ketiga yang tidak didefinisikan secara mandiri dalam naskah kita (seperti `(*Environment B*)`, `Environment A`, `Scenario 1`, `Room 302`).
    - Gantikan dengan penjelasan substantif karakteristik fisik lingkungan nyata (misalnya: `fasilitas industri manufaktur berdensitas logam tinggi`).

89. **Micro-Parameter & Protocol State De-complexification (Pola 89)**:
    - Pada tabel tinjauan pustaka, teks narasi umum, dan prosedur makro, hindari mencantumkan parameter mikro internal protokol atau status transisi mesin kondisi (seperti `Sesi S1`, `Sesi $S_1$`, `parameter awal $Q = 5$`, `transisi status inventarisasi $A \to B$`, atau `slot waktu`).
    - Fokuskan penjelasan pada prinsip fungsional dan dampaknya terhadap sistem (misalnya: `mekanisme *tag quieting* guna mencegah tabrakan sinyal radio dan kejenuhan kanal komunikasi`).

90. **Anti-Semicolon & Anti-Colon Clause Splitting Invariant (Pola 90)**:
    - Dilarang menggunakan tanda titik dua (`:`) atau titik koma (`;`) di tengah kalimat untuk memecah klausa atau memperkenalkan perincian/formula inline.
    - Satukan klausa menggunakan konjungsi penghubung alami formal (`yang mencakup`, `melalui perumusan`, `melalui persamaan`, `dengan rentang`) atau pisahkan menjadi dua kalimat naratif yang utuh dan mandiri.

91. **Narrative Formula Description Invariant (Pola 91)**:
    - Penjelasan simbol, variabel, parameter, konstanta, dan satuan fisik pada setiap persamaan matematika (`$$ ... $$`) wajib diuraikan secara mengalir dalam bentuk paragraf naratif akademis yang kohesif langsung di bawah persamaan terkait.
    - Dilarang keras menggunakan format daftar berbutir vertikal di bawah frasa `di mana:` (seperti `di mana:` yang diikuti oleh `- $simbol$ adalah ...;`). Pola ini secara tegas menggantikan aturan penulisan rumus berbasis daftar butir (Pola 60 terdahulu).

92. **Atomic Technology Separation Invariant (Pola 92)**:
    - Dalam tabel kebutuhan perangkat lunak (seperti Tabel 3.3), setiap teknologi, sistem operasi, bahasa pemrograman, *framework*, antarmuka pengguna/CSS, atau SDK wajib dipisahkan menjadi baris atomik tersendiri dengan fungsi spesifiknya masing-masing.
    - Dilarang keras menggabungkan beberapa teknologi ke dalam satu baris (misal: "Ubuntu 24.04 LTS & Android 13", "PHP 8.4 & Laravel 13", "Python 3.12 & FastAPI", "Vue.js 3, Inertia.js, & Tailwind CSS", "Android SDK 34 & Kotlin 2.0").
    - Kolom versi/spesifikasi digabung langsung ke kolom nama perangkat lunak, menghasilkan struktur tabel 3 kolom yang ramping: `No.`, `Perangkat Lunak`, dan `Fungsi dalam Sistem`.

93. **Lean Table Subchapter Conclusion Invariant (Pola 93)**:
    - Subbab yang menyajikan tabel inventaris sumber daya (Subbab 3.5) maupun matriks jadwal (Subbab 3.6) tidak boleh ditutup dengan paragraf kesimpulan pengisi (*filler*) generik (seperti ringkasan Docker Compose, manajemen paket, atau penegasan ulang komitmen jadwal).
    - Subbab harus diakhiri secara bersih, profesional, dan definitif langsung pada tabel terkait.

94. **Two-Column Symmetrical Flowchart & Draw.io Preservation Invariant (Pola 94)**:
    - Diagram alir penelitian pada Subbab 3.2 mengadopsi tata letak dua kolom simetris yang dihubungkan dengan konektor lingkaran satu halaman (*on-page connector* `A`), simpul keputusan (*decision diamond*) "Hasil Valid?", serta simpul akhir "Selesai", mengacu pada format referensi format ITK (00000000, Gambar 3.2).
    - Setiap simpul proses berbentuk persegi panjang yang mencantumkan nama tahapan beserta cakupan lingkup dalam tanda kurung.
    - Berkas sumber diagram vektor wajib dibuat dan dipelihara dalam XML Draw.io yang valid pada `proposal/diagrams/research.drawio`, dengan ekspor gambar pada `proposal/diagrams/research.png`, serta dirender ulang menggunakan Mermaid pada naskah markdown.
    - Teks naskah Subbab 3.2 menyajikan deskripsi tahapan secara berurutan tanpa sub-heading bernomor (`3.2.1`/`3.2.2`), dan mendelegasikan diagram alir teknis pemrosesan data RFID ke Subbab 3.3.2 (Gambar 3.2).

95. **Coaxial Cable Uniform Length Constraint (Pola 95)**:
    - Panjang kabel koaksial RF penghubung *reader* ke antena Ant-RC05 ditetapkan seragam secara pasti sepanjang $5\text{ m}$ ($50\ \Omega$, TNC ke SMA).
    - Dilarang keras mencantumkan opsi panjang ganda atau alternatif arbitrer (seperti $10\text{ m}$) pada Bill of Materials (Tabel 3.2) maupun naskah narasi.
    - Penempatan *fixed reader* Chainway URA4 pada kolom perimeter barat $\mathbf{r}_0 = (0{,}20\text{ m}, 3{,}50\text{ m})$ menjamin ketiga antena acuan (Antena 1 di $(0{,}20, 0{,}50)$, Antena 2 di $(0{,}20, 6{,}50)$, dan Antena 3 di $(3{,}80, 6{,}50)$) berada dalam jangkauan fisik kabel $\le 5{,}0\text{ m}$ tanpa melintasi lantai kerja atau jalur derek.

96. **Lean Monthly Schedule Matrix Invariant (Pola 96)**:
    - Matriks jadwal pelaksanaan proyek (Tabel 3.4) disajikan secara ringkas dan padat mengacu pada gaya format referensi: tepat 1 paragraf naratif pengantar langsung diikuti tabel matriks datar (12 butir kegiatan yang diselaraskan langsung dengan tahapan pada `proposal/diagrams/research.drawio`) melintasi 5 bulan kalender (Juli–November 2026).
    - Dilarang menyertakan baris header fase angka Romawi yang berlebihan, sub-kegiatan berjenjang yang terlalu granular, atau diagram *milestone* redundan yang menduplikasi rincian prosedur Subbab 3.3.

97. **Pure BoM Scoping Invariant (Pola 97)**:
    - Daftar kebutuhan bahan fisik dan perangkat keras (Tabel 3.2) hanya memuat komponen inti sistem lokalisasi (Chainway URA4, 3 Antena Ant-RC05, Tag On-Metal, Zebra TC21, Chainway R6, Tag Carrier & Kawat, dan Kabel Koaksial 5m).
    - Mengeliminasi perangkat utilitas umum (meteran laser), komponen cadangan (beban dummy terminator), komponen pelengkap struktural umum (braket kolom), dan perkiraan biaya proyek (RAB).

98. **Pure Narrative Structuring & Anti-Bulleting Invariant (Pola 98)**:
    - Enforce 100% continuous academic narrative paragraphs across Chapter 3 procedures (3.3.2 operational phases, 3.3.3 testing procedures), system design introductions (3.4), database entity reviews (3.4.3), communication contracts (3.4.4), and user interface designs (3.4.5).
    - Strictly prohibit presentation bullet lists (`-`), bold bullet headers (`- **Tujuan**:`, `- **Langkah Kerja**:`, `- **Kriteria Keberhasilan**:`, `*Uji ...*`), vertical numbered lists in subchapter intros or database entity descriptions, and letter-prefixed subheadings (`A.`, `B.`, `C.`), standardizing hierarchical numbered subheadings or seamless paragraph introductions without H4 subheadings in 3.3.2, 3.3.3, 3.4.4, and 3.4.5.

99. **Part Lifecycle vs Facility Area Diction Invariant (Pola 99)**:
    - Differentiate clearly between the physical facility area name (`area *pre-machining*` / `area kerja`) and the part manufacturing lifecycle.
    - Strictly prohibit using "prapemesinan" to describe the part lifecycle (e.g. purge `tahapan prapemesinan *part* telah selesai`); enforce neutral workspace completion phrasing (`saat pemrosesan *part* di area kerja telah selesai` or `saat *part* telah menyelesaikan tahapan pengerjaan di area kerja`).
    - Purge transactional ERP/MES database terms like `pemutusan asosiasi`, `surat perintah kerja`, and `status selesai (*finish*)` in favor of functional lifecycle descriptions (`penonaktifan status penautan secara otomatis oleh *server* saat pemrosesan *part* di area kerja telah selesai`).

100. **Enterprise Benchmark & Contract Label Purge (Pola 100)**:
     - Enterprise internal contract names and profile codes originating from `kra-traceability-workspace` (such as `Profile A` for HTTP REST inference) have no standalone definition in the TA proposal and are strictly prohibited from leaking into manuscript prose.
     - Express them substantively and definitively as `spesifikasi kontrak inferensi spasial deterministik` or `antarmuka HTTP REST pada *endpoint* inferensi koordinat spasial`.

101. **Naturalized Spatial Bounds Diction (Pola 101)**:
     - Rejecting out-of-bounds coordinate estimates outside the physical net working area ($13{,}00\text{ m} \times 7{,}00\text{ m}$) must avoid awkward calques and literal translations using "semu" (strictly purge `pemotongan nilai semu` and `tanpa menerapkan pemotongan nilai semu ke batas tepi`).
     - Standardize on natural engineering prose: `tanpa memaksakan proyeksi koordinat ke batas area kerja`, `tanpa memproyeksikan koordinat secara paksa ke garis batas`, or `tanpa memaksakan proyeksi koordinat ke batas perimeter`.

102. **RFID Theory Micro-Parameter Pruning (Pola 102)**:
     - In foundational theory (Subchapter 2.2), strictly prune micro-parameters and theoretical micro-loss formulas unmeasured by the system (such as polarization mismatch factor $p_m = 0{,}5$, theoretical attenuation constants $\approx 3\text{ dB}$, fine-grained coaxial cable attenuation rate calculations $0{,}55\text{ dB/m}$, $2{,}75\text{ dB}$, EIRP $32\text{ dBm}$, and protocol state transitions `State A ke State B`).
     - Express foundational principles through macroscopic physical phenomena and functional mechanisms (`keberhasilan pembacaan`, `ditransisikan status inventarisasinya sehingga tidak lagi merespons pada putaran pembacaan berikutnya dalam siklus inventarisasi yang sama`).

103. **Multi-Tag Density & Concurrency Diction (Pola 103)**:
     - When describing dense pallet arrangements, prefer `penataan muatan palet yang padat` over `rapat`.
     - Avoid `simultan` when describing simultaneous part presence or matrix computation in narrative Indonesian; enforce `sekaligus dalam satu zona penginderaan` for tag density and `diselesaikan menggunakan formulasi matriks tertutup LLS` for spatial solving.

104. **Metallic Part & Machinery Facility Diction (Pola 104)**:
     - Enforce `*part* logam` over `*part* baja` when describing tracked workpieces to reflect the multi-alloy industrial context and RF metal interaction.
     - Enforce `Gedung *Machining*` (italicized foreign loan) over translated `Gedung Pemesinan` to match official facility nomenclature and system architecture.

105. **RF Attenuation vs Decay & Tonnage Purge (Pola 105)**:
     - Enforce `pelemahan daya sinyal radio` over `peluruhan` when describing path loss in Log-Distance Path Loss models, perfectly aligning with `parameter eksponen pelemahan lintasan`.
     - Strictly purge `tonase` in favor of formal academic terms: `berbobot sangat berat` or `bermassa besar`.
     - Streamline optical identification comparison examples to `seperti kode QR`.

106. **Spatial Reference Terminology & Tone (Pola 106)**:
     - Reader antenna reference positions are canonically termed `titik acuan` (strictly purging `simpul acuan`) and declared explicitly (`titik acuan penginderaan ditetapkan secara eksplisit pada 3 unit antena panel Chainway Ant-RC05...`), eliminating exclusionary tone (`secara eksklusif`).

107. **Proprietary Data Presentation Diction (Pola 107)**:
     - Internal manufacturing operational metrics that are not disclosed must be stated as not presented (`tidak disajikan dalam penelitian ini`), strictly purging the ethically loaded term `tidak difabrikasi`.

108. **Physical Hardware Presentation Diction (Pola 108)**:
     - Physical hardware components, chassis, and antenna photographs (Gambar 2.2 Chainway URA4 and Gambar 2.3 Chainway Ant-RC05) are presented using direct natural Indonesian verbs: `diperlihatkan pada Gambar` (replacing decorative `diilustrasikan`), reserving `diilustrasikan` or `dimodelkan` strictly for conceptual diagrams.

109. **System Robustness Framing & Consistency Diction (Pola 109)**:
     - The experimental limitation regarding system performance across part tag density scenarios is formulated and bounded as system robustness (`konsistensi kinerja sistem pada berbagai tingkat kepadatan *tag part*`), evaluated through MAE, RMSE, error dispersion, and inventory read completeness across tiered tag density intervals, distinct from physical wear endurance or network recovery resilience.

110. **Dual Attribution & 1-Image-to-1-Source Leeds Harvard AI Image Referencing (Pola 110)**:
     - Visual assets generated with generative AI assistance in Chapter 3 (Gambar 3.2 Diagram Arsitektur Sistem, Gambar 3.3 Diagram Tata Letak Penempatan Tiga Antena) adhere strictly to the University of Leeds Harvard standard for AI-generated images (`library.leeds.ac.uk/referencing-examples/9/leeds-harvard/110/image`):
       - **1-Image-to-1-Source Mapping**: Each AI image has exactly 1 dedicated entry in `DAFTAR_PUSTAKA.md`.
       - **Year Suffix Disambiguation**: Multiple images by the same corporate author in the same year use lowercase alphabetical suffixes (`OpenAI GPT Sol 5.6, 2026a` and `OpenAI GPT Sol 5.6, 2026b`).
       - **Dual Attribution**: Narrative text explicitly notes conceptual modeling with AI assistance under the author's scientific responsibility and technical control, while captions cite `(OpenAI GPT Sol 5.6, Year[suffix])`.
       - **Linter Compatibility**: Regex patterns in automated checking scripts must match `(20\d\d[a-z]?|19\d\d[a-z]?)` for both parenthetical and narrative in-text citations as well as bibliography lead matches.

111. **Direct Technical English Terminology Invariant (Pola 111)**:
     Strictly enforce established direct international English terminology for RF and IoT physical hardware domains (`gangguan *multipath*`, `*Line-of-Sight* (LOS)`, `*Right-Hand Circular Polarization* (RHCP)`, `*fixed reader*`); strictly prohibit awkward literal translations and calques (`lintasan jamak`, `garis pandang langsung`, `sirkular kanan`, `*reader* tetap`).

112. **Computational Architecture & Solver Diction Invariant (Pola 112)**:
     Strictly prohibit the terms `modul` and `terdedikasi`, as well as the ambiguous calque `layanan inferensi` when referring to the spatial inference node/server (enforce `*server* inferensi spasial` for the software/network entity and `komputasi inferensi spasial` for algorithmic computation); strictly prohibit translating mathematical *solver* as `pemecah` (enforce `penyelesaian matriks` or `komputasi inversi matriks`).

113. **Physical Material & Environmental Precision Invariant (Pola 113)**:
     Strictly prohibit `baja` when referring to structural facility columns or machinery (enforce `logam masif` or `kolom struktural`); strictly prohibit vague `reflektif` in RF propagation environments (enforce `dengan tingkat pantulan logam yang tinggi` or `bermaterial logam`); strictly avoid `permesinan presisi` in facility descriptions (enforce `permesinan komponen alat berat`) to prevent confusion with statistical repeatability precision metrics.

114. **Multi-Tag Capacity Generalization Invariant (Pola 114)**:
     Strictly prohibit mentioning rigid unverified exact tag capacity numbers (`100 part`) in manuscript text; generalize to functional representations: `kapasitas operasional penuh area kerja` or `kepadatan populasi *part* dalam jumlah besar`.

115. **Tone, Calque & Antropomorphism Purging Invariant (Pola 115)**:
     Strictly prohibit colloquial calques, informal verbs, networking misnomers, and personified prose: purge `menyusuri` (enforce `memeriksa secara langsung`), `tidak terprediksi` (enforce `durasi pencarian yang tidak menentu`), `paket sinyal` (enforce `transmisi sinyal` or `respons sinyal`), `degradasi` (enforce `menyimpang secara signifikan` or `tidak lagi berlaku secara akurat`), `alih-alih` (enforce `untuk menggantikan asumsi teoretis...`), `waktu tunggu pencarian` (enforce `durasi pencarian *part*`), `kejenuhan kanal` (enforce `efisiensi transmisi nirkabel` and `kepadatan lalu lintas komunikasi nirkabel`), and `menuntut` (enforce `memerlukan` or `membutuhkan`).

116. **Diction Refinements for Physical & Academic Clarity (Pola 116)**:
     Strictly prohibit `kolom perimeter struktural` (enforce `di sepanjang perimeter area kerja` or `pada batas perimeter area kerja`); strictly prohibit database jargon `metadata bisnis` when referring to part physical/administrative attributes (enforce `atribut fisik maupun data administratif *part*`); strictly purge inaccurate claims of `geometri serupa` for heavy machinery parts; strictly prohibit `mesin CNC` when referring broadly to primary manufacturing machinery; strictly avoid `penanda optik` for physical labels (enforce `label identifikasi konvensional seperti kode QR`); strictly avoid informal workshop slang `serpihan gram besi` (enforce `serpihan logam`); strictly avoid `meredam deviasi galat` (enforce `meminimalkan galat estimasi posisi`); strictly avoid `merumuskan penataan` (enforce `menentukan konfigurasi penempatan`); strictly avoid pedagogical misnomer `pedagogis` in engineering academic relevance (enforce `kontribusi akademik`); strictly avoid mentioning internal verification status `Gold Open Access` in manuscript prose (reserve exclusively for DOX verification contracts; enforce `literatur ilmiah mutakhir`); strictly eliminate pleonasm `layanan background service` (enforce `aplikasi *background service*`); strictly enforce direct international English `*sliding window*` over `interval jendela waktu`; strictly avoid `dispersi pengukuran berulang` in prose summary (enforce `sebaran pengukuran berulang`); and strictly avoid ambiguous `alur registrasi perangkat bergerak` (enforce `alur kerja penautan *part* menggunakan perangkat genggam`).

117. **Theoretical Scoping Invariant for Chapter 2 Literature & Methodology Separation (Pola 117)**:
     Chapter 2 (*Tinjauan Pustaka / Landasan Teori*) is strictly scoped to foundational physical phenomena, mathematical formulations, and conceptual testing frameworks; empirical facility measurements, concrete experimental sample counts, and low-level operational configurations belong exclusively to Chapter 3 (*Metodologi & Desain Sistem*). Specifically:
     - **Physical Dimension Metrics**: Strictly avoid embedding specific empirical workshop dimension numbers (e.g. `$0\leq x\leq13{,}00\text{ m}$ atau $0\leq y\leq7{,}00\text{ m}$`) in theoretical coordinate boundary validation explanations; formulate conceptual boundary phrasing (`rentang batas fisik area kerja yang telah ditentukan` or `rentang batas fisik area kerja`), delegating specific physical dimension numbers to Subchapter 2.4 and Chapter 3.
     - **Empirical Sample Counts in Protocol Theory**: Strictly avoid embedding concrete testing sample quantities (such as `20 tag`, `50 tag`) in theoretical anti-collision protocol discussions (EPC Gen2 DFSA); enforce conceptual graded population density phrasing (`variasi kepadatan populasi bertingkat, mulai dari skala ringan, sedang, hingga kapasitas operasional penuh area kerja`), delegating specific test scenario sample counts to Chapter 3 (Subchapter 3.3.3).
     - **Repetitive Timeout/Window Recitation**: In Chapter 2 summary and responsiveness paragraphs (such as Subchapter 2.6.3), strictly avoid verbatim repetitive recitation of operational parameter numbers (`2 hingga 3 detik`, `30 detik`, `120 detik`) that were already introduced in earlier subsections; formulate unified conceptual terminology (`durasi interval observasi`, `batas toleransi penahanan koordinat`, `batas perubahan status keteramatan`).
     - **Terminological Guardrails**: Strictly prohibit `ground truth` in favor of `koordinat acuan aktual`; strictly prohibit `bingkai inventarisasi` / `ukuran bingkai` in favor of `alokasi *slot* waktu (*frame*) inventarisasi`; strictly prohibit `penahanan status` in favor of `penahanan koordinat`; strictly prohibit `tujuh modul` in favor of `tujuh komponen terdistribusi`; strictly avoid `dispersi posisi` in favor of `sebaran posisi dalam satuan meter`; and strictly avoid vague `refleksi lokal` in favor of `karakteristik pantulan logam lokal di sekitarnya`.

120. **Narrative Fluidity, Zero Semicolons & Low-Level Jargon Elimination (Pola 120)**:
     - **Zero Narrative Semicolons**: Tanda titik koma (`;`) dilarang keras pada seluruh teks prosa naratif naskah proposal; susun kalimat secara mengalir menggunakan kata hubung (*dan*, *serta*, *sedangkan*) atau pecah menjadi kalimat mandiri. Pengecualian hanya berlaku untuk notasi parameter internal di dalam formula matematika LaTeX otentik (misalnya `$f(q; \alpha)$` pada Persamaan (2.1)).
     - **Low-Level Configuration & Routing Purge**: Dalam teks narasi konseptual arsitektur dan prosedur umum, hindari penulisan konfigurasi mikro seperti `(TTL 60 detik)`, penulisan nama topik MQTT mentah, dan *endpoint* HTTP mentah di dalam tanda kurung; uraikan secara fungsional (`melalui topik telemetri observasi perangkat edge` dan `melalui antarmuka HTTP REST`).
     - **Field Issue Ticket Codes Purge**: Hindari pemuatan kode tiket pelacak internal lapangan (seperti `OI-URA4-003`, `OI-URA4-007`) ke dalam naskah akademik; gunakan frasa formal rekayasa seperti `survei lapangan terukur` atau `standar keselamatan dan kesehatan kerja (K3)`.
     - **Anthropomorphic & Obsolete Networking Purge**: Gantikan metafora birokrasi `didelegasikan` dengan `dieksekusi secara terpisah oleh *server*...`; gantikan istilah radio usang `disiarkan` dengan `didistribusikan secara waktu nyata` atau `ditampilkan secara langsung`; gantikan istilah komputasi matematis `vektor` pada aliran data fisik dengan `data observasi RSSI`.

121. **Testing Diction Naturalization & Physical Part Academic Clarity (Pola 121)**:
     - **Specimen Purge**: Larang penggunaan istilah `spesimen` untuk benda uji pelacakan RFID industri (enforce `unit *part-associated tag carrier* uji` atau `perangkat *tag carrier* uji`).
     - **Convergence Purge**: Larang penggunaan kalkir `konvergensi` untuk respons pembaruan posisi spasial *part* (gantikan dengan `respons pembaruan posisi` atau `kecepatan respons sistem setelah *part* berhenti`).
     - **Sample Collection Naturalization**: Uraikan prosedur perekaman data uji secara alami tanpa mencantumkan *magic numbers* tanpa dasar teoretis (misalnya formulasikan sebagai `perekaman pembacaan RSSI secara berulang dalam tiga sesi pengukuran independen untuk memperoleh data yang representatif`).
     - **QR Code Work Order**: Gunakan istilah baku `QR code Work Order` alih-alih `kode batang` atau `barcode Work Order` sesuai karakteristik stiker salvaging fisik di area produksi.
     - **Pleonasme Purge**: Larang penggunaan frasa `ketinggian elevasi` (cukup gunakan `ketinggian`).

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


---

## 3. LaTeX & Mathematical Notation Guidelines

- Enclose inline formulas in `$ ... $` and display equations in `$$ ... $$`.
- **Zero ASCII Control Characters**: Never allow invisible ASCII control characters (`ord(c) < 32` except `\n` and `\r`) in LaTeX or markdown text, as they corrupt linters and markdown parsers.
- Use commas as Indonesian decimal separators in regular text where appropriate, but maintain clean standard LaTeX notation (e.g., `13{,}00\text{ m}`).
- Vectors and matrices must use bold notation (e.g., $\mathbf{p} = [x, y]^T$, $\mathbf{A}\mathbf{p} = \mathbf{b}$).
- **Narrative Formula Description (Pola 91)**: Always explain formula variables, symbols, constants, and physical units in cohesive narrative paragraphs immediately following display equations; vertical bullet lists under "di mana:" are strictly prohibited.
- **Authentic Mathematical Source Fidelity**: Formulations cited from peer-reviewed literature must preserve their authentic structure, variables, cost functions, and physical units verbatim without synthesizing ad-hoc wrappers (such as arbitrarily adding square roots or sample division to turn a square-meter cost function into an ungrounded distance metric) unless explicitly defined in the cited source. Operational gating thresholds must evaluate the authentic formulation directly (e.g. $f(x, y) \le \epsilon_{\max}$).
- **Testing Diction & Verification Standards (Pola 119)**: Enforce rigorous academic software engineering diction in testing subchapters (Subchapter 2.6 and 3.3.3): (1) strictly prohibit translating "without knowledge of internal structure" as `tanpa menggunakan pengetahuan mengenai struktur internalnya` (enforce `tanpa memeriksa struktur internal kode program maupun perangkat keras di dalamnya`); (2) strictly prohibit `menurut waktu yang bersesuaian`, awkward `keselarasan stempel waktu`, and redundant parentheticals `stempel waktu (*timestamp*)` (enforce `pada *timestamp* yang sama`); (3) strictly prohibit awkward interface clause `status tampil pada antarmuka` (enforce `visualisasi koordinat dan status keteramatan *part* pada antarmuka dasbor pemantauan`); (4) strictly prohibit ambiguous `pembaruan antarmuka` (enforce `pembaruan tampilan posisi pada dasbor pemantauan`); (5) avoid repetitive literal calque `kasus uji` (enforce `skenario pengujian` or direct italicized `*test case*`); (6) strictly prohibit console log status `100 persen *PASS*` (enforce `kriteria kelulusan 100%`); (7) strictly prohibit ambiguous `persyaratan sistem` (enforce `spesifikasi kebutuhan fungsional sistem`); (8) strictly prohibit `energi galat` (enforce `besaran galat secara menyeluruh dengan memberikan bobot penalti yang lebih besar`); (9) strictly prohibit raw English jargon `long-tailed` (enforce `menunjukkan pengaruh keberadaan nilai ekstrem`); and (10) strictly prohibit modifying or creating mathematical formulas that are not explicitly present in the cited source per Authentic Mathematical Source Fidelity Invariant (formulate repeatability precision evaluation purely through narrative standard deviation around sample centroid citing Schyga dkk., 2022, p. 20; display equations in Bab 2 are strictly (2.1) to (2.9) with zero fabricated or modified equations).
- **Engineering Contribution Scoping**:
  Focus theoretical formulations on the engineering object and system contributions (continuous 2D localization, deterministic LDPL trilateration solver using Linear Least Squares / LLS, distance estimation, sliding time-window aggregation with Truncated Mean Filtering, and residual validation gates).
  Do NOT include generic textbook RF propagation formulas (such as Friis transmission or monostatic radar equations) or standard protocol flowcharts (such as Gen2 ALOHA Q-algorithm state charts); summarize standard background concepts in concise, fluid narrative prose.

---

## 4. Diagramming Standards (Mermaid.js vs. Literature Figures)

- **Mermaid.js for System Engineering**: All system architecture diagrams, telemetry data flows, interaction sequences, and operational flowcharts designed for the proposed system must be rendered using native Mermaid.js blocks (` ```mermaid `).
- Do not use ASCII text art, PlantUML, or non-code graphic formats.
- Quote node labels containing parentheses, brackets, or math symbols: `node["Label (Details)"]`.
- Avoid reserved keywords as node identifiers (`subgraph`, `end`, `style`, `graph`).
- **Clean Message Labels in Sequence Diagrams**: Never use nested arrows (`<->`, `-->`, `<-`, `<--`), comparison operators (`<=`, `>=`), or semicolons (`;`) within message labels (`A->>B: message label`). Use explicit, descriptive prepositions (e.g., `Relasi X terhadap Y`, `X dengan Y`, or `X dan Y`).
- **Scoping Linter Checks to Diagram Types**: Arrow syntax checks in message labels apply strictly to `sequenceDiagram` blocks after the `:` separator; flowcharts (`flowchart TD`) and state diagrams naturally contain arrows connecting nodes and colons inside node text.
- **Authentic Literature Figures for Theoretical Concepts**: For theoretical/foundational concepts (such as geometric trilateration circles and sliding time windows), never fabricate custom drawings; extract authentic figures from cited Gold Open Access literature into `proposal/images/*.png` with precise source citations.
- **Generative Scenario Visuals Attribution & Clean Captions**: When an illustrative 3D/isometric scenario is generated using a generative AI model (such as OpenAI GPT 5.6 Sol High) to depict a physical plant layout or signal interaction scenario, attribute the source transparently as `*(Sumber: GPT 5.6 Sol High, 2026)*` rather than claiming it as researcher field documentation (`Dokumentasi Peneliti, 2026`). In captions, avoid clunky double phrasing (such as `Tabrakan Sinyal (*Tag Collision*)`); use direct, standard technical terms (e.g. `Ilustrasi Skenario *Tag Collision* dan Singulasi pada Pembacaan Multi-*Part* di Area Produksi`).

---

## 5. Automated Proposal Verification Suite

Always run the automated verification suite before closing any proposal editing session:

```bash
python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py
git diff --check
```

The checks verify:
1. **Control Characters**: Zero illegal ASCII control characters in any `.md` file.
2. **Prohibited Vocabulary**: Zero occurrences of prohibited terms in manuscript prose:
   - Prohibited generic/legacy terms: `antrean mesin`, `machine queue`, `bengkel`, `basis data`, `open bay`, `overhead gantry crane`, `lanyard`, `sasis`, `bodi`, `radome`, `penapisan`, `oklusi`, `usang`, `temporer`, `domain kerja`, `jendela berjalan`, dll.
   - Pola 111–115 & Spatial Inference Diction invariants: `layanan inferensi`, `modul inferensi`, `lintasan jamak`, `garis pandang langsung`, `sirkular kanan`, `reader tetap`, `pemecah`, `100 part`, `paket sinyal`, `alih-alih`, `waktu tunggu pencarian`, `kejenuhan kanal`, `efisiensi kanal`, `rekayasa sistem yang terstruktur`, `pantulan sinyal lintasan jamak`.
   - Pola 116 Physical & Academic Clarity invariants: `kapasitas operasional penampungan`, `bertingkat pantulan logam tinggi`, `beban puncak`, `kolom perimeter struktural`, `metadata bisnis`, `mekanisme penahanan status koordinat`, `geometri serupa`, `mesin cnc`, `penanda optik`, `serpihan gram besi`, `meredam deviasi galat`, `merumuskan penataan`, `pedagogis`, `layanan background service`, `dispersi pengukuran berulang`, `alur registrasi perangkat bergerak`, `gold open access`.
   - Pola 117 Theoretical Scoping & Literature Refinements: `ground truth`, `penahanan status`, `bingkai inventarisasi`, `ukuran bingkai`, `tujuh modul`, `dispersi posisi`.
   - Pola 119 Testing Diction & Verification Standards: `tanpa menggunakan pengetahuan`, `menurut waktu yang bersesuaian`, `keselarasan stempel waktu`, `stempel waktu (*timestamp*)`, `status tampil pada antarmuka`, `pembaruan antarmuka`, `100 persen pass`, `persyaratan sistem`, `energi galat`, `long-tailed`.
   - Pola 120 & 121 Low-Level Jargon & Testing Diction invariants: `didelegasikan`, `disiarkan`, `ble gatt`, `ketinggian elevasi`, `spesimen`, `kode batang`.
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

## 7. Strict Manual Git Commit Gate

- **Absolute Prohibition on Autonomous Commits**: Agents are strictly prohibited from running `git add` or `git commit` autonomously based on system review policies, stop-hook continuations, or inferred task completion.
- **Human Explicit Command Invariant**: Git commits permanently record repository VCS history and require explicit, direct, unambiguous text instruction from the human user (e.g., "lakukan commit", "commit the changes", "git commit sekarang").
- **Working Tree Preservation**: In the absence of an explicit human commit command, all modifications must remain in the working tree for user inspection.

---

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
