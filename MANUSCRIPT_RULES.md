# Manuscript Rules

## Ownership and Applicability

This root-owned contract governs shared manuscript and report presentation. Read [root authority](AGENTS.md#core-contract) first, then every applicable section here and the owning subtree contract. Root authority and project scope remain in [AGENTS.md](AGENTS.md); proposal structure remains in [proposal/AGENTS.md](proposal/AGENTS.md). Missing required dependencies block their dependent workflow.

Rules retain the applicability stated in their text and original source scope. A proposal-only rule does not become a final-report requirement merely by relocation. Chapter-specific exceptions, including ordered lists in Chapter 1 and table-ending resource/schedule subsections, remain owned by the proposal contract. Original locators below identify the pre-consolidation instruction snapshot at `d219a20ff530f55abe062a4ddacc29631dc439e7`; they are provenance, not live line references.

<a id="prose"></a>

## Prose

<a id="prose-old-draft-purging-protocol"></a>

Apply the required [repository-wide location terminology clause](AGENTS.md#location-terminology-prose).

<!-- Original locators: AGENTS.md:177 -->

<a id="prose-replace-hardware-justifications-with-real-industrial-constraints-overhead-gantry-cranes-heavy"></a>

replace hardware justifications with real industrial constraints (overhead gantry cranes, heavy industrial vibration);

<!-- Original locators: AGENTS.md:177 -->

<a id="prose-and-maintain-continuous-2d-coordinate-estimation-x-y-targeting-the-pt-xyz-pre-machining-area"></a>

and maintain continuous 2D coordinate estimation $(x,y)$ targeting the PT XYZ Pre-Machining Area.

<!-- Original locators: AGENTS.md:177 -->

<a id="prose-academic-prose-style-invariants"></a>

<a id="prose-every-subchapter-must-begin-with-an-orientation-paragraph-outlining-its-scope-system-relevance"></a>

<a id="prose-subchapter-orientation-paragraph"></a>

Subchapter Orientation: Every subchapter must open with a comprehensive orientation paragraph defining its thematic scope, explicit relevance to the PT XYZ Pre-Machining part-localization system, and an outline of subordinate topics.

<!-- Original locators: AGENTS.md:182; proposal/AGENTS.md:83; .agents/skills/proposal-drafting-ops/SKILL.md:40 (item 1) -->

<a id="prose-figures-tables-and-mathematical-equations-must-be-proactively-introduced-before-display-and"></a>

figures, tables, and mathematical equations must be proactively introduced before display, and evaluated with deep analytical discussion immediately afterward;

<!-- Original locators: AGENTS.md:182 -->

<a id="prose-english-technical-terms-must-be-italicized-consistently"></a>

English technical terms must be italicized consistently;

<!-- Original locators: AGENTS.md:182 -->

<a id="prose-prioritize-continuous-fluid-narrative-prose-over-mechanical-numbered-lists-presentation-bulle"></a>

prioritize continuous, fluid narrative prose over mechanical numbered lists, presentation bullet points, or inline bold headings followed by colons (`1. **Judul**: ...`);

<!-- Original locators: AGENTS.md:182 -->

<a id="prose-frame-literature-reviews-thematically-around-technical-concepts-and-engineering-challenges-rath"></a>

frame literature reviews thematically around technical concepts and engineering challenges rather than author-centric formulas;

<!-- Original locators: AGENTS.md:182 -->

<a id="prose-maintain-assertive-high-impact-technical-diction-sangat-fundamental-sensitivitas-ekstrim"></a>

maintain assertive, high-impact technical diction (`"sangat fundamental"`, `"sensitivitas ekstrim"`, `"kendala fisik fundamental"`, `"memicu kesalahan pembacaan jarak yang masif"`, `"keruntuhan performa (catastrophic degradation)"`).

<!-- Original locators: AGENTS.md:182 -->


<a id="prose-narrative-first-prose"></a>

Narrative-First Prose: Prioritize continuous multi-sentence narrative prose over mechanical numbered lists, presentation bullet points, or inline bold headings followed by colons (`1. **Heading**: ...`)

<!-- Original locators: proposal/AGENTS.md:84 -->

<a id="prose-thematic-literature-reviews"></a>

Thematic Literature Reviews: Frame previous studies (*Penelitian Terdahulu*) around methods, physical phenomena, and engineering challenges rather than repetitive author-centric review formulas

<!-- Original locators: proposal/AGENTS.md:85 -->

<a id="prose-assertive-technical-diction"></a>

Assertive Technical Diction: Preserve strong technical phrasing (`"sangat fundamental"`, `"sensitivitas ekstrim"`, `"kendala fisik fundamental"`, `"memicu kesalahan pembacaan jarak yang masif"`, `"keruntuhan performa (catastrophic degradation)"`)

<!-- Original locators: proposal/AGENTS.md:86 -->

<a id="prose-technical-terms-in-english-must-be-italicized-consistently"></a>

Technical terms in English must be italicized consistently

<!-- Original locators: proposal/AGENTS.md:87 -->

<a id="prose-figures-tables-and-mathematical-equations-must-be-introduced-proactively-in-the-narrative-bef"></a>

Figures, tables, and mathematical equations must be introduced proactively in the narrative before display, and evaluated with deep analytical discussion immediately afterward

<!-- Original locators: proposal/AGENTS.md:88 -->

<a id="prose-visual-and-mathematical-substantiation-equations-mermaid-diagrams-parameter-tables-must-be"></a>

Visual and mathematical substantiation (equations, Mermaid diagrams, parameter tables) must be prioritized for all theoretical claims

<!-- Original locators: proposal/AGENTS.md:89 -->

<a id="prose-verify-that-no-ascii-control-characters-ord-c-32-except-newline-are-present-in-latex-equati"></a>

Verify that no ASCII control characters (`ord(c) < 32` except newline) are present in LaTeX equations

<!-- Original locators: proposal/AGENTS.md:90 -->

<a id="prose-apply-stylistic-patterns"></a>

Apply Stylistic Patterns: (1) Eliminate redundant English parentheticals, (2) Direct technical nomenclature with acronyms, (3) Use `jumlah pembacaan` for counts, (4) Use `nomor *port* antena` for physical hardware ports, and (5) Use single canonical terms like `*modulated backscatter*`

<!-- Original locators: proposal/AGENTS.md:91 -->


<a id="prose-deep-analytical-post-element-evaluation"></a>

Deep Analytical Post-Element Evaluation:
Immediately following a figure, table, or equation block, provide rigorous analytical synthesis:
   - Dissect key variables, parameters, and physical units.
   - Contrast theoretical assumptions against physical workshop realities (e.g., metal multipath reflection, RF shadowing).
   - Detail engineering trade-offs and concrete design decisions for the PT XYZ shop-floor environment.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:46 (item 3) -->

<a id="prose-discipline-in-typography-technical-terms"></a>

Discipline in Typography & Technical Terms:
All foreign-language technical terms (English) must be consistently italicized (e.g., *indoor localization*, *modular monolith*, *backscatter modulation*, *sliding window*).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:55 (item 5) -->

<a id="prose-narrative-first-fluid-academic-prose"></a>

Narrative-First Fluid Academic Prose:
Prioritize natural, continuous multi-sentence narrative prose over mechanical numbered lists, presentation-style bullet points (`1. ... 2. ...`), or inline bold subheadings followed by colons (`1. **Judul**: ...`). Use paragraphs with organic transitions (`"Pada tahap awal..."`, `"Namun demikian..."`, `"Sementara itu..."`) to develop arguments.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:64 (item 8) -->

<a id="prose-thematic-literature-review-cadence"></a>

Thematic Literature Review Cadence:
In literature reviews (*Penelitian Terdahulu*), structure paragraphs thematically around technical concepts, engineering trade-offs, and empirical findings rather than repetitive author-centric summaries (*"Zhang dkk. mengeksplorasi...", "Shi dkk. mengembangkan..."*).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:67 (item 9) -->

<a id="prose-technical-weight-assertiveness"></a>

Technical Weight & Assertiveness:
Maintain assertive, high-impact technical diction (`"sangat fundamental"`, `"sensitivitas ekstrim"`, `"kendala fisik fundamental"`, `"memicu kesalahan pembacaan jarak yang masif"`, `"keruntuhan performa (catastrophic degradation)"`) when explaining engineering constraints and physical phenomena; avoid diluting technical assertions into weak or passive language.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:70 (item 10) -->

<a id="prose-problem-grounded-scientific-justification-prior-to-architectural-mitigation-pola-40"></a>

Problem-Grounded Scientific Justification Prior to Architectural Mitigation (Pola 40):
- Every architectural mitigation mechanism (e.g., Redis caching for deduplication, SQLite local buffering, sliding-window truncated mean filtering, validation gates) must be introduced by first articulating and substantiating the root physical or network failure mode using reputable scientific citations.
    - The narrative must frame the engineering solution as a direct, evidence-based response to proven industrial/physical phenomena (such as RF multipath reflections, burst telemetry packet storms, or shop-floor connectivity dropouts), never presenting solutions in a vacuum or as arbitrary design choices.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:245 (item 50) -->

<a id="prose-universal-elimination-of-redundant-parenthetical-glosses-across-proposal-chapters-pola-42"></a>

Universal Elimination of Redundant Parenthetical Glosses across Proposal Chapters (Pola 42):
- Thoroughly eliminate unnecessary English glosses in parentheses (`(*...*)`) throughout Bab 1, Bab 2, and Bab 3 whenever clear Indonesian academic terms are available (e.g., `surat perintah kerja`, `waktu tunggu mesin`, `kondisi diam`, `pabrik cerdas`, `celah penelitian`, `komputasi awan`, `braket penjepit kaku`, `keragaman sudut kedatangan sinyal`, `catatan audit permanen`, `galat estimasi ekstrem`, `kondisi terburuk`).
    - Reserve parentheses exclusively for official acronym introductions on first occurrence (e.g., *Electronic Product Code* (EPC), *Received Signal Strength Indicator* (RSSI), *Message Queuing Telemetry Transport* (MQTT)) or use plain italics directly for terms without established Indonesian equivalents (*backscatter*, *firmware*, *broker*).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:254 (item 52) -->

<a id="prose-transformation-of-rigid-bulleted-lists-into-fluid-thematic-narrative-pola-43"></a>

Transformation of Rigid Bulleted Lists into Fluid Thematic Narrative (Pola 43):
- Strictly avoid presentation-style numbered lists with bold subheadings and colons (`1. **Judul**: ...`) in proposal prose (specifically in Subchapters 1.2, 1.5, 1.6, and theoretical reviews).
    - Transform rigid bullet enumerations into cohesive, multi-sentence academic narrative paragraphs structured by theme, utilizing organic transition phrases and logical topic sentences.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:258 (item 53) -->

<a id="prose-fluid-narrative-phrasing-in-sentence-colon-prohibition-pola-64"></a>

Fluid Narrative Phrasing & In-Sentence Colon Prohibition (Pola 64):
- **Anti-Parenthetical Insertion Invariant**: Never embed parenthetical explanatory clauses (such as `(maupun...)` or alternative phrasing) inside the subject or main clause of a sentence. Integrate both components into a fluid, unified subject structure (e.g. `Kondisi tersebut menyebabkan sinyal interogasi dari antena *reader* maupun respons hamburan balik dari *tag* merambat melalui...`).
    - **Anti-Colon Listing in Sentence Prose Invariant**: Never use a colon `:` in the middle of a narrative sentence to introduce categories, classifications, or dual conditions (such as `...merambat melalui dua kategori lintasan:`). Structure the sentence with fluid connective conjunctions (e.g. `...merambat melalui lintasan langsung (*Line-of-Sight* atau LOS) sekaligus menempuh berbagai lintasan pantulan (*Non-Line-of-Sight* atau NLOS)...`).
    - **Diction & Calque Hygiene**: Strictly avoid `di mana` as a relative pronoun; replace informal mathematical abbreviations like `($\text{Re}$ vs $\text{Im}$)` with formal Indonesian academic descriptions (`bidang kompleks dengan sumbu riil dan imajiner`); eliminate redundant foreign jargon glosses like `(*propagation delay*)` and `(*deep fading*)` when clear Indonesian explanations are provided.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:349 (item 74) -->

<a id="prose-in-sentence-colon-redundant-parenthetical-elimination-pola-83"></a>

In-Sentence Colon & Redundant Parenthetical Elimination (Pola 83):
- Never use a colon `:` in the middle of a narrative sentence to introduce items, classifications, or conditions. Structure sentences with fluid connective conjunctions.
    - Eliminate redundant foreign glosses in parentheses like `(system verification)`, `(end-to-end latency)`, `(N ant = 3)`, and `(n, RSSI_0)` when the Indonesian or mathematical narrative is self-evident.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:414 (item 83) -->

<a id="prose-anti-semicolon-anti-colon-clause-splitting-invariant-pola-90"></a>

Anti-Semicolon & Anti-Colon Clause Splitting Invariant (Pola 90):
- Prohibit colons (`:`) and semicolons (`;`) within sentences to split clauses or introduce details or inline formulas.
- Join clauses with natural formal conjunctions (`yang mencakup`, `melalui perumusan`, `melalui persamaan`, `dengan rentang`) or split them into complete independent narrative sentences.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:444 (item 90) -->

<a id="prose-narrative-fluidity-zero-semicolons-low-level-jargon-elimination-pola-120"></a>

Narrative Fluidity, Zero Semicolons & Low-Level Jargon Elimination (Pola 120):
- Semicolons (`;`) are strictly prohibited in all proposal narrative prose. Use fluid conjunctions (`dan`, `serta`, `sedangkan`) or independent sentences. The sole exception is authentic internal LaTeX parameter notation, such as `$f(q; \alpha)$` in Equation (2.1).
- In conceptual architecture narrative and general procedures, avoid micro-configuration such as `(TTL 60 detik)`, raw MQTT topic names, and parenthesized raw HTTP endpoints. Describe them functionally, such as `melalui topik telemetri observasi perangkat edge` and `melalui antarmuka HTTP REST`.
- Exclude internal field-tracking ticket codes such as `OI-URA4-003` and `OI-URA4-007` from academic manuscripts. Use formal engineering descriptions such as `survei lapangan terukur` or `standar keselamatan dan kesehatan kerja (K3)`.
- Replace bureaucratic metaphors such as `didelegasikan` with `dieksekusi secara terpisah oleh *server*...`, obsolete broadcast diction `disiarkan` with `didistribusikan secara waktu nyata` or `ditampilkan secara langsung`, and `vektor` in physical telemetry with `data observasi RSSI`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:558 (item 120) -->

<a id="prose-inserting-redundant-english-parenthetical-glosses-in-manuscript-narrative-prose-when-cl"></a>

Inserting redundant English parenthetical glosses (`(*...*)`) in manuscript narrative prose when clear Indonesian academic terms are available, inserting parenthetical explanation clauses `(maupun...)` inside sentence subjects, using colons `:` in the middle of narrative sentences to introduce category classifications, using rigid presentation-style numbered lists with bold headers (`1. **Judul**: ...`) instead of flowing narrative prose, inserting dense multi-paragraph analytical narrative cells into Chapter 2 theoretical tables rather than discussing them in post-table prose, or leaving English terms in Mermaid diagram node labels when established Indonesian terms are used in body text.

<!-- Original locators: AGENTS.md (guardrail 37) -->

<a id="terminology"></a>

## Terminology

<a id="terminology-database-prohibited-basis-data-invariant"></a>

*Database vs Basis Data Invariant*: Across all proposal manuscript prose, relational database schemes, and software stack descriptions, strictly prohibit using the Indonesian term `basis data`. Always use the canonical loanword `*database*` in italics (e.g. `*database* relasional PostgreSQL 18`, `skema *database*`).

<a id="terminology-part-lifecycle-vs-facility-area-diction-invariant"></a>

*Part Lifecycle vs Facility Area Diction Invariant*: Differentiate clearly between the physical facility area name (`area *pre-machining*` / `area kerja`) and the part manufacturing lifecycle. Strictly prohibit using "prapemesinan" to describe the part lifecycle (e.g. purge `tahapan prapemesinan *part* telah selesai`);

<!-- Original locators: AGENTS.md:124; proposal/AGENTS.md:52 -->

<a id="terminology-enforce-neutral-workspace-completion-phrasing-saat-pemrosesan-part-di-area-kerja-telah-selesai"></a>

enforce neutral workspace completion phrasing (`saat pemrosesan *part* di area kerja telah selesai` or `saat *part* telah menyelesaikan tahapan pengerjaan di area kerja`). Purge transactional ERP/MES database terms like `pemutusan asosiasi`, `surat perintah kerja`, and `status selesai (*finish*)` in favor of functional lifecycle descriptions (`penonaktifan status penautan secara otomatis oleh *server* saat pemrosesan *part* di area kerja telah selesai`).

<!-- Original locators: AGENTS.md:124; proposal/AGENTS.md:52 -->

<a id="terminology-spatial-reference-terminology-boundary-tone"></a>

Spatial Reference Terminology & Boundary Tone: Reader antenna reference positions are canonically termed `titik acuan` (strictly purging `simpul acuan`) and declared explicitly (`titik acuan penginderaan ditetapkan secara eksplisit pada 3 unit antena panel Chainway Ant-RC05...`), eliminating exclusionary tone (`secara eksklusif`).

<!-- Original locators: AGENTS.md:151; proposal/AGENTS.md:59 -->

<a id="terminology-physical-hardware-presentation-diction"></a>

Physical Hardware Presentation Diction: Physical hardware components, chassis, and antenna photographs (Gambar 2.2 Chainway URA4 and Gambar 2.3 Chainway Ant-RC05) are presented using direct natural Indonesian verbs: `diperlihatkan pada Gambar` (replacing decorative `diilustrasikan`), reserving `diilustrasikan` or `dimodelkan` strictly for conceptual diagrams.

<!-- Original locators: AGENTS.md:152; proposal/AGENTS.md:61 -->

<a id="terminology-direct-technical-english-terminology-invariant-pola-111"></a>

<a id="terminology-strictly-prohibit-awkward-literal-translations-and-calques-lintasan-jamak-garis-pandang-langs"></a>

<a id="terminology-direct-technical-english-terminology-invariant-pola-111-4ffdf00"></a>

Direct Technical English Terminology Invariant (Pola 111): Strictly enforce established direct international English terminology for RF and IoT physical hardware domains (`gangguan *multipath*`, `*Line-of-Sight* (LOS)`, `*Right-Hand Circular Polarization* (RHCP)`, `*fixed reader*`); strictly prohibit awkward literal translations and calques (`lintasan jamak`, `garis pandang langsung`, `sirkular kanan`, `*reader* tetap`).

<!-- Original locators: AGENTS.md:155; proposal/AGENTS.md:64; .agents/skills/proposal-drafting-ops/SKILL.md:533 (item 111) -->


<a id="terminology-computational-architecture-solver-diction-invariant-pola-112"></a>

<a id="terminology-strictly-prohibit-translating-mathematical-solver-as-pemecah-enforce-penyelesaian-matriks-or-k"></a>

<a id="terminology-computational-architecture-solver-diction-invariant-pola-112-b205b19"></a>

Computational Architecture & Solver Diction Invariant (Pola 112): Strictly prohibit the terms `modul` and `terdedikasi`, as well as the ambiguous calque `layanan inferensi` when referring to the spatial inference node/server (enforce `*server* inferensi spasial` for the software/network entity and `komputasi inferensi spasial` for algorithmic computation); strictly prohibit translating mathematical *solver* as `pemecah` (enforce `penyelesaian matriks` or `komputasi inversi matriks`).

<!-- Original locators: AGENTS.md:156; proposal/AGENTS.md:65; .agents/skills/proposal-drafting-ops/SKILL.md:536 (item 112) -->


<a id="terminology-physical-material-environmental-precision-invariant-pola-113"></a>

<a id="terminology-strictly-prohibit-vague-reflektif-in-rf-propagation-environments-enforce-dengan-tingkat-pantul"></a>

<a id="terminology-strictly-avoid-permesinan-presisi-in-facility-descriptions-enforce-permesinan-komponen-alat-be"></a>

<a id="terminology-physical-material-environmental-precision-invariant-pola-113-45aa950"></a>

Physical Material & Environmental Precision Invariant (Pola 113): Strictly prohibit `baja` when referring to structural facility columns or machinery (enforce `logam masif` or `kolom struktural`); strictly prohibit vague `reflektif` in RF propagation environments (enforce `dengan tingkat pantulan logam yang tinggi` or `bermaterial logam`); strictly avoid `permesinan presisi` in facility descriptions (enforce `permesinan komponen alat berat`) to prevent confusion with statistical repeatability precision metrics.

<!-- Original locators: AGENTS.md:157; proposal/AGENTS.md:66; .agents/skills/proposal-drafting-ops/SKILL.md:539 (item 113) -->



<a id="terminology-multi-tag-capacity-generalization-invariant-pola-114"></a>

<a id="terminology-generalize-to-functional-representations"></a>

<a id="terminology-multi-tag-capacity-generalization-invariant-pola-114-dceef10"></a>

<a id="terminology-multi-tag-capacity-generalization-invariant-pola-114-9c5a8d4"></a>

Multi-Tag Capacity Generalization Invariant (Pola 114): Strictly prohibit mentioning rigid unverified exact tag capacity numbers (`100 part`) in manuscript text; generalize to functional representations: `kapasitas operasional penuh area kerja` or `kepadatan populasi *part* dalam jumlah besar`.

<!-- Original locators: AGENTS.md:158; proposal/AGENTS.md:67; .agents/skills/proposal-drafting-ops/SKILL.md:542 (item 114) -->


<a id="terminology-tone-calque-antropomorphism-purging-invariant-pola-115"></a>

Tone, Calque & Antropomorphism Purging Invariant (Pola 115): Strictly prohibit colloquial calques, informal verbs, networking misnomers, and personified prose: purge `menyusuri` (enforce `memeriksa secara langsung`), `tidak terprediksi` (enforce `durasi pencarian yang tidak menentu`), `paket sinyal` (enforce `transmisi sinyal` or `respons sinyal`), `degradasi` (enforce `menyimpang secara signifikan` or `tidak lagi berlaku secara akurat`), `alih-alih` (enforce `untuk menggantikan asumsi teoretis...`), `waktu tunggu pencarian` (enforce `durasi pencarian *part*`), `kejenuhan kanal` (enforce `efisiensi transmisi nirkabel` and `kepadatan lalu lintas komunikasi nirkabel`), and `menuntut` (enforce `memerlukan` or `membutuhkan`).

<!-- Original locators: AGENTS.md:159; proposal/AGENTS.md:68; .agents/skills/proposal-drafting-ops/SKILL.md:545 (item 115) -->

<a id="terminology-diction-refinements-for-physical-academic-clarity-pola-116"></a>

<a id="terminology-strictly-prohibit-database-jargon-metadata-bisnis-when-referring-to-part-physical-administrativ"></a>

<a id="terminology-strictly-purge-inaccurate-claims-of-geometri-serupa-for-heavy-machinery-parts"></a>

<a id="terminology-strictly-prohibit-mesin-cnc-when-referring-broadly-to-primary-manufacturing-machinery"></a>

<a id="terminology-strictly-avoid-penanda-optik-for-physical-labels-enforce-label-identifikasi-konvensional-seper"></a>

<a id="terminology-strictly-avoid-informal-workshop-slang-serpihan-gram-besi-enforce-serpihan-logam"></a>

<a id="terminology-strictly-avoid-meredam-deviasi-galat-enforce-meminimalkan-galat-estimasi-posisi"></a>

<a id="terminology-strictly-avoid-merumuskan-penataan-enforce-menentukan-konfigurasi-penempatan"></a>

<a id="terminology-strictly-avoid-pedagogical-misnomer-pedagogis-in-engineering-academic-relevance-enforce-kontri"></a>

<a id="terminology-strictly-avoid-mentioning-internal-verification-status-gold-open-access-in-manuscript-prose-re"></a>

<a id="terminology-strictly-eliminate-pleonasm-layanan-background-service-enforce-aplikasi-background-service"></a>

<a id="terminology-strictly-enforce-direct-international-english-sliding-window-over-interval-jendela-waktu"></a>

<a id="terminology-strictly-avoid-dispersi-pengukuran-berulang-in-prose-summary-enforce-sebaran-pengukuran-berula"></a>

<a id="terminology-and-strictly-avoid-ambiguous-alur-registrasi-perangkat-bergerak-enforce-alur-kerja-penautan-pa"></a>

<a id="terminology-diction-refinements-for-physical-academic-clarity-pola-116-39ebee7"></a>

Diction Refinements for Physical & Academic Clarity (Pola 116): Strictly prohibit `kolom perimeter struktural` (enforce `di sepanjang perimeter area kerja` or `pada batas perimeter area kerja`); strictly prohibit database jargon `metadata bisnis` when referring to part physical/administrative attributes (enforce `atribut fisik maupun data administratif *part*`); strictly purge inaccurate claims of `geometri serupa` for heavy machinery parts; strictly prohibit `mesin CNC` when referring broadly to primary manufacturing machinery; strictly avoid `penanda optik` for physical labels (enforce `label identifikasi konvensional seperti kode QR`); strictly avoid informal workshop slang `serpihan gram besi` (enforce `serpihan logam`); strictly avoid `meredam deviasi galat` (enforce `meminimalkan galat estimasi posisi`); strictly avoid `merumuskan penataan` (enforce `menentukan konfigurasi penempatan`); strictly avoid pedagogical misnomer `pedagogis` in engineering academic relevance (enforce `kontribusi akademik`); strictly avoid mentioning internal verification status `Gold Open Access` in manuscript prose (reserve exclusively for DOX verification contracts; enforce `literatur ilmiah mutakhir`); strictly eliminate pleonasm `layanan background service` (enforce `aplikasi *background service*`); strictly enforce direct international English `*sliding window*` over `interval jendela waktu`; strictly avoid `dispersi pengukuran berulang` in prose summary (enforce `sebaran pengukuran berulang`); and strictly avoid ambiguous `alur registrasi perangkat bergerak` (enforce `alur kerja penautan *part* menggunakan perangkat genggam`).

<!-- Original locators: AGENTS.md:160; proposal/AGENTS.md:69; .agents/skills/proposal-drafting-ops/SKILL.md:548 (item 116) -->














<a id="terminology-theoretical-scoping-invariant-for-chapter-2-literature-methodology-separation-pola-117"></a>

Theoretical Scoping Invariant for Chapter 2 Literature & Methodology Separation (Pola 117): Chapter 2 (*Tinjauan Pustaka / Landasan Teori*) is strictly scoped to foundational physical phenomena, mathematical formulations, and conceptual testing frameworks;

<!-- Original locators: AGENTS.md:161; proposal/AGENTS.md:70 -->

<a id="terminology-empirical-facility-measurements-concrete-experimental-sample-counts-and-low-level-operational"></a>

empirical facility measurements, concrete experimental sample counts, and low-level operational configurations belong exclusively to Chapter 3 (*Metodologi & Desain Sistem*). Specifically: (1) strictly avoid embedding specific empirical workshop dimension numbers (e.g. `$0\leq x\leq13{,}00\text{ m}$ atau $0\leq y\leq7{,}00\text{ m}$`) in theoretical coordinate boundary validation explanations, formulating conceptual boundary phrasing (`rentang batas fisik area kerja yang telah ditentukan` or `rentang batas fisik area kerja`), delegating specific physical dimension numbers to Subchapter 2.4 and Chapter 3;

<!-- Original locators: AGENTS.md:161; proposal/AGENTS.md:70 -->

<a id="terminology-2-strictly-avoid-embedding-concrete-testing-sample-quantities-such-as-20-tag-50-tag-in-the"></a>

(2) strictly avoid embedding concrete testing sample quantities (such as `20 tag`, `50 tag`) in theoretical anti-collision protocol discussions (EPC Gen2 DFSA), enforcing conceptual graded population density phrasing (`variasi kepadatan populasi bertingkat, mulai dari skala ringan, sedang, hingga kapasitas operasional penuh area kerja`), delegating specific test scenario sample counts to Chapter 3 (Subchapter 3.3.3);

<!-- Original locators: AGENTS.md:161; proposal/AGENTS.md:70 -->

<a id="terminology-3-in-chapter-2-summary-and-responsiveness-paragraphs-such-as-subchapter-2-6-3-strictly-avo"></a>

(3) in Chapter 2 summary and responsiveness paragraphs (such as Subchapter 2.6.3), strictly avoid verbatim repetitive recitation of operational parameter numbers (`2 hingga 3 detik`, `30 detik`, `120 detik`) that were already introduced in earlier subsections, formulating unified conceptual terminology (`durasi interval observasi`, `batas toleransi penahanan koordinat`, `batas perubahan status keteramatan`);

<!-- Original locators: AGENTS.md:161; proposal/AGENTS.md:70 -->

<a id="terminology-and-4-strictly-enforce-terminological-guardrails"></a>

and (4) strictly enforce terminological guardrails: strictly prohibit `ground truth` in favor of `koordinat acuan aktual`, strictly prohibit `bingkai inventarisasi` / `ukuran bingkai` in favor of `alokasi *slot* waktu (*frame*) inventarisasi`, strictly prohibit `penahanan status` in favor of `penahanan koordinat`, strictly prohibit `tujuh modul` in favor of `tujuh komponen terdistribusi`, strictly avoid `dispersi posisi` in favor of `sebaran posisi dalam satuan meter`, and strictly avoid vague `refleksi lokal` in favor of `karakteristik pantulan logam lokal di sekitarnya`.

<!-- Original locators: AGENTS.md:161; proposal/AGENTS.md:70 -->

<a id="terminology-subchapter-2-5-technical-diction-invariant-pola-118"></a>

Subchapter 2.5 Technical Diction Invariant (Pola 118): Strictly enforce direct international technical terms for RF propagation, signal processing, and spatial trilaterasi in Subchapter 2.5: transmisi *downlink* from *reader* to *tag* and transmisi *uplink* via *modulated backscatter* (strictly purging literal calques `lintasan maju`, `lintasan balik`, and `hamburan balik`);

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-two-way-path-loss-with-rapid-attenuation-seiring-bertambahnya-jarak"></a>

two-way path loss with rapid attenuation seiring bertambahnya jarak;

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-wave-interference-that-is-in-phase-amplifying-rssi-beyond-free-space-and-out-of-phase-fading"></a>

wave interference that is *in-phase* (amplifying RSSI beyond free space) and *out-of-phase* (fading and degrading the natural correlation between RSSI and distance);

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-line-of-sight-los-shortest-direct-line-vs-multipath-variable-path-length"></a>

Line-of-Sight (LoS) shortest direct line vs multipath variable path length;

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-polarization-mismatch-causing-power-drop-on-radio-communication-between-reader-and-tag-purging"></a>

*polarization mismatch* causing power drop on radio communication between reader and tag (purging `redaman` and `tautan`);

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-overlapping-sliding-window-mechanism-gambar-2-8-and-daftar-gambar-md"></a>

*overlapping sliding window* mechanism (Gambar 2.8 and DAFTAR_GAMBAR.md);

<!-- Original locators: AGENTS.md:162 -->

<a id="terminology-continuous-observation-telemetry-data-grouping"></a>

continuous observation telemetry data grouping;

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-alpha-trimmed-mean-trimming-symmetric-lower-and-upper-bounds"></a>

alpha-trimmed mean trimming symmetric lower and upper bounds;

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-explicit-lceil-alpha-q-rceil-ceiling-function-explanation"></a>

explicit $\lceil \alpha q \rceil$ ceiling function explanation;

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-ascending-order-diurutkan-dari-nilai-terendah-hingga-tertinggi"></a>

ascending order (`diurutkan dari nilai terendah hingga tertinggi`);

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-clean-estimated-filtered-power"></a>

clean estimated filtered power;

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-strictly-eliminate-sah-in-favor-of-valid-non-empty-sample-evaluation-q-2lceil-alpha-q-rceil"></a>

strictly eliminate `sah` in favor of valid non-empty sample evaluation ($q - 2\lceil \alpha q \rceil \ge 1$);

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-separate-per-antenna-per-epc-preprocessing"></a>

separate per-antenna/per-EPC preprocessing;

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-preliminary-experimental-tuning-parameters-purging-hipotesis-rancangan"></a>

preliminary experimental tuning parameters (purging `hipotesis rancangan`);

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-and-naturalized-boundary-validation-prohibiting-artificial-error-manipulation-without-using-red"></a>

and naturalized boundary validation prohibiting artificial error manipulation without using `reduksi`, `artifisial`, and `proyeksi` (`agar nilai kesalahan tidak tampak mengecil secara semu akibat memaksakan titik perkiraan menempel ke garis batas area kerja`).

<!-- Original locators: AGENTS.md:162; proposal/AGENTS.md:71 -->

<a id="terminology-zero-narrative-semicolon-invariant-pola-120"></a>

Zero Narrative Semicolon Invariant (Pola 120): Semicolons (`;`) are strictly prohibited across all narrative prose in proposal manuscripts. All clauses must be constructed using fluid Indonesian conjunctions (*dan*, *serta*, *sedangkan*) or divided into separate sentences. The sole permitted exception is internal parameter notation within authentic LaTeX mathematical formulas (e.g., `$f(q; \alpha)$` in Equation 2.1).

<!-- Original locators: AGENTS.md:165; proposal/AGENTS.md:74 -->

<a id="terminology-conceptual-narrative-low-level-jargon-elimination-invariant-pola-120"></a>

Conceptual Narrative & Low-Level Jargon Elimination Invariant (Pola 120): Conceptual and architectural narrative in proposal text must remain free of low-level micro-configuration details (such as `TTL 60 detik`, raw MQTT topic paths, raw HTTP REST endpoint strings, and clustered protocol acronyms `BLE GATT`), and must remain free of internal shop-floor tracking issue codes (`OI-*`). Enforce formal engineering descriptions: replace bureaucratic/anthropomorphic metaphors like `didelegasikan` with `dieksekusi secara terpisah oleh *server*...`;

<!-- Original locators: AGENTS.md:166; proposal/AGENTS.md:75 -->

<a id="terminology-replace-obsolete-radio-broadcast-terms-like-disiarkan-with-didistribusikan-secara-waktu-nyata-o"></a>

replace obsolete radio broadcast terms like `disiarkan` with `didistribusikan secara waktu nyata` or `ditampilkan secara langsung`;

<!-- Original locators: AGENTS.md:166; proposal/AGENTS.md:75 -->

<a id="terminology-replace-mathematical-data-jargon-vektor-in-physical-observation-telemetry-with-data-observasi-r"></a>

replace mathematical data jargon `vektor` in physical observation telemetry with `data observasi RSSI`;

<!-- Original locators: AGENTS.md:166; proposal/AGENTS.md:75 -->

<a id="terminology-and-eliminate-pleonasms-like-ketinggian-elevasi-enforce-ketinggian"></a>

and eliminate pleonasms like `ketinggian elevasi` (enforce `ketinggian`).

<!-- Original locators: AGENTS.md:166; proposal/AGENTS.md:75 -->

<a id="terminology-testing-diction-naturalization-physical-part-academic-clarity-pola-121"></a>

Testing Diction Naturalization & Physical Part Academic Clarity (Pola 121): Formulate physical part testing and evaluation procedures naturally: (1) strictly prohibit biological/material term `spesimen` for industrial RFID workpiece testing (enforce `unit *part-associated tag carrier* uji` or `material *part* logam dan palet uji`);

<!-- Original locators: AGENTS.md:167; proposal/AGENTS.md:76 -->

<a id="terminology-2-strictly-prohibit-mathematical-calque-konvergensi-for-spatial-position-update-responsivenes"></a>

(2) strictly prohibit mathematical calque `konvergensi` for spatial position update responsiveness (enforce `respons pembaruan posisi` or `kecepatan respons sistem setelah *part* berhenti`);

<!-- Original locators: AGENTS.md:167; proposal/AGENTS.md:76 -->

<a id="terminology-3-describe-sample-collection-procedures-naturally-without-ungrounded-magic-numbers-formulate"></a>

(3) describe sample collection procedures naturally without ungrounded magic numbers (formulate as `perekaman pembacaan RSSI secara berulang dalam tiga sesi pengukuran independen untuk memperoleh data yang representatif`);

<!-- Original locators: AGENTS.md:167; proposal/AGENTS.md:76 -->

<a id="terminology-and-4-enforce-qr-code-work-order-over-kode-batang-or-barcode-work-order-matching-the-physical"></a>

and (4) enforce `QR code Work Order` over `kode batang` or `barcode Work Order` matching the physical salvaging thermal stickers on the shop floor.

<!-- Original locators: AGENTS.md:167; proposal/AGENTS.md:76 -->

<a id="terminology-accessible-diction-terminology-invariant"></a>

*Accessible Diction & Terminology Invariant*: In manuscript narrative, favor direct and accessible Indonesian terms over overly dense jargon: enforce `penyaringan` / `menyaring` (strictly purging obscure/literary `penapisan` and `tapis`);

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-enforce-meningkatkan-secara-semu-strictly-purging-metaphorical-menggelembungkan"></a>

enforce `meningkatkan ... secara semu` (strictly purging metaphorical `menggelembungkan`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-enforce-natural-contextual-indonesian-terms-for-distortion"></a>

enforce natural contextual Indonesian terms for distortion: `mengacaukan` or `merusak` (for estimation results / physical relations), `pergeseran waktu` (for timing and synchronization), and `mengalami penyimpangan akibat` (for deviation from theoretical models), strictly purging `mendistorsi`, `terdistorsi`, and `distorsi`;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-enforce-tahapan-estimasi-spasial-or-tahapan-pemrosesan-koordinat-strictly-purging-metaphorical"></a>

enforce `tahapan estimasi spasial` or `tahapan pemrosesan koordinat` (strictly purging metaphorical `pipa pemrosesan spasial`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-enforce-area-pre-machining-in-body-text-or-area-pre-machining-at-the-start-of-a-sentence-str"></a>

enforce `area *pre-machining*` in body text (or `Area *pre-machining*` at the start of a sentence), strictly purging capitalized plain `Area Pre-Machining`;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-simplify-hardware-chassis-diction-to-perangkat-di-dalam-perangkat-purging-sasis-aluminium-in"></a>

simplify hardware chassis diction to `perangkat` / `di dalam perangkat` (purging `sasis aluminium industri`, `sasis terproteksi`, `bodi`, and `radome` / `rumah pelindung`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-simplify-single-board-computer-mentions-to-kebutuhan-unit-single-board-computer-sbc-purging"></a>

simplify Single Board Computer mentions to `kebutuhan unit *Single Board Computer* (SBC)` (purging `kebutuhan unit komputer mini eksternal (*Single Board Computer* / SBC)`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-enforce-media-kartu-gantung-part-associated-tag-carrier-and-kawat-pengikat-fleksibel"></a>

strictly enforce `Media Kartu Gantung (*Part-Associated Tag Carrier*)` and `Kawat Pengikat Fleksibel` across the Bill of Materials and narrative (purging `lanyard`, `tali strap`, and `kantong pembawa/polimer`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-enforce-stiker-label-disassembly-dan-work-order-for-the-two-thermal-labels-on-the-part"></a>

strictly enforce `stiker label *Disassembly* dan *Work Order*` for the two thermal labels on the *part-associated tag carrier*;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-trim-redundant-adjectives-from-hardware-model-identifiers-e-g-tiga-unit-antena-chainway-ant-r"></a>

trim redundant adjectives from hardware model identifiers (e.g. `tiga unit antena Chainway Ant-RC05`, purging redundant `terarah` before antenna model name);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-enforce-area-kerja-area-produksi-area-pre-machining-preferring-area-over-literal-lantai-a"></a>

enforce `area kerja` / `area produksi` / `area pre-machining` (preferring `area` over literal `lantai`, and strictly purging `lantai produksi` from manuscript prose), `*part*` / `part` (strictly prohibited from using `benda kerja` or `komponen` when referring to tracked physical parts; use `komponen` only for software/architectural modules), `antena acuan` / `antena *reader*` (strictly prohibited from using `antena pengindera`), `nomor *port* antena` (not `nomor *port* antena pengindera`), `penalti kuadratik` (not `penalti bobot`), `pelemahan sinyal` (not `atenuasi`), and `gangguan sinyal` (not `derau` in general narrative). Strictly prohibit using English phrases in manuscript prose: `open bay` (enforce `tata letak terbuka` or `ruang kerja terbuka`), `engineering constraints` (enforce `batasan fisik operasional` or `kendala teknis`), `overhead gantry crane` (enforce `*overhead crane*`, `lintasan operasi *overhead crane*`, or `ruang operasi *overhead crane*`; strictly purging `derek jembatan (*crane*)`, `derek`, and `(*crane*)`), and `mutual coupling` (enforce `kopling medan dekat` or `interaksi medan dekat antar-*tag*`). Strictly eliminate clunky parenthetical translations / glosses in narrative when Indonesian terms are already established (such as `(*all-in-one edge computing device*)`, `(*anchors*)`, `(*anchor nodes*)`, `(*local buffering* berbasis SQLite)`, `(*FIFO replay*)`);

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-avoid-repetitive-stiff-shop-floor-phrasing-enforce-area-produksi-terbuka-rather-than-area-lan"></a>

avoid repetitive, stiff shop-floor phrasing (enforce `area produksi terbuka` rather than `area lantai produksi terbuka`, `lingkungan produksi` rather than `lingkungan lantai produksi`, `lingkungan manufaktur`, or `lantai produksi manufaktur`, and `area produksi pabrik` rather than `lantai produksi pabrik`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-raw-database-enum-literals-current-stale-and-unobserved-in-narrative-prose-or-diagrams-as-we"></a>

raw database enum literals `CURRENT`, `STALE`, and `UNOBSERVED` in narrative prose or diagrams, as well as formulaic enumeration patterns with parenthetical explanations (such as `"tiga kondisi: status terkini (*posisi aktif*)..."`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-enforce-fluid-direct-academic-indonesian-phrasing-status-terkini-status-tertahan-and-status"></a>

enforce fluid, direct academic Indonesian phrasing (`status terkini`, `status tertahan`, and `status belum teramati`) in narrative text, and clean uppercase identifiers (`TERKINI`, `TERTAHAN`, `BELUM_TERAMATI`) in diagrams and database schemas;

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-enforce-laravel-13-across-all-backend-references"></a>

enforce `Laravel 13` across all backend references;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-enforce-database-italicized-strictly-avoiding-and-purging-basis-data"></a>

enforce `*database*` (italicized, strictly avoiding and purging `basis data`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-avoid-em-dashes-in-manuscript-text"></a>

avoid em-dashes (`—`) in manuscript text;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-avoid-casual-parenthetical-variable-dumps-in-narrative-prose"></a>

avoid casual parenthetical variable dumps in narrative prose;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-in-chapter-2-subchapter-2-3-prune-micro-parameter-formulaic-clauses-such-as-delta-t-2"></a>

in Chapter 2 (Subchapter 2.3), prune micro parameter formulaic clauses (such as `($\Delta t = 2 - 3\text{ detik}$)`) from general IoT middleware descriptions, delegating specific parameter values to Subchapter 2.5 and Chapter 3;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-spell-out-full-english-acronyms-on-first-occurrence-in-narrative"></a>

spell out full English acronyms on first occurrence in narrative: `*Message Queuing Telemetry Transport* (MQTT)`;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-use-accessible-terms"></a>

use accessible terms: `*server*`, `*background service*`, `*publisher*`, `*subscriber*`, `antrean pemrosesan asinkron` (purging `(*Laravel Horizon*)`), `*buffering*` / `penyimpanan *cache*`, `*timestamp*`, `*wireless*`, `supervisor`, `perangkat *edge*`, and `identitas unik`;

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-purge-part-linking-detailed-implementation-architecture-and-sequence-diagrams-are-strictly-s"></a>

purge `(*part linking*)`. Detailed implementation architecture and sequence diagrams are strictly scoped to Chapter 3, while Chapter 2 uses standard conceptual literature models. Specific hardware placement coordinates, mounting brackets, and layout blueprints belong exclusively to Chapter 3 (Subchapter 3.4.2), while Chapter 2 (Subchapter 2.4) focuses strictly on physical object and environment characteristics. When deleting or relocating a figure, immediately renumber all subsequent figures and in-text figure callouts across the chapter. In Chapter 2 (Subchapter 2.3), focus IoT telemetry protocol discussions strictly on fundamental working principles, objective technical comparison (HTTP REST vs MQTT), and macro architectural roles, avoiding granular implementation details (microservice endpoints, database schemas, background queue jobs). In any engineering mitigation narrative (deduplication, buffering, outlier filtering), enforce the Problem-Grounded Justification Invariant: always articulate and substantiate the physical or operational failure mode with authoritative scientific citations before presenting the architectural solution. In Chapter 2, theoretical and comparative tables must remain clean, concise, and focused on core technical parameters/attributes without wide narrative analysis cells (such as `Analisis Karakteristik Teknis`), delegating deep trade-off and comparative analysis to dedicated analytical paragraphs immediately following the table. Thoroughly eliminate redundant English parenthetical glosses (`(*...*)`) throughout all proposal chapters whenever clear Indonesian academic terms are available (such as `penugasan kerja`, `waktu tunggu mesin`, `kondisi diam`, `pabrik cerdas`, `celah penelitian`, `komputasi awan`, `braket penjepit kaku`, `keragaman sudut kedatangan sinyal`, `catatan audit permanen`, `galat estimasi ekstrem`, `kondisi terburuk`). Prohibit rigid presentation-style numbered lists with bold headings and colons (`1. **Judul**: ...`) in proposal prose (Subchapters 1.2, 1.5, 1.6, and theoretical reviews);

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-structure-arguments-into-cohesive-thematic-paragraphs-with-logical-transition-sentences-harmon"></a>

structure arguments into cohesive thematic paragraphs with logical transition sentences. Harmonize node text and connection labels in Mermaid flowcharts and sequence diagrams with Indonesian narrative terms (e.g., `Duplikat (Pesan Berulang)`, `Proyeksi Pembatas Spasial`, `Uji Stres Kepadatan Multi-Tag`). In proposal manuscripts, enforce the Academic Modesty & Research Expectation Tone Invariant: strictly avoid using absolute deterministic claim verbs (`menjamin`, `memastikan`, `dapat dipertahankan secara konsisten`) to assert system performance or accuracy prior to empirical evaluation in Chapter 4;

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-employ-measurable-research-expectation-and-engineering-intent-phrasing-diharapkan-dapat-di"></a>

employ measurable research-expectation and engineering-intent phrasing (`diharapkan dapat...`, `dirancang agar...`, `memungkinkan dilakukannya...`, `menjaga...`, `menguji...`). Enforce Electromagnetic Field Interaction Precision: wave fields and electromagnetic phenomena do not collide;

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-reserve-tabrakan-strictly-for-radio-packet-transmission-collisions-tabrakan-sinyal-paket-radio"></a>

reserve `tabrakan` strictly for radio packet/transmission collisions (`tabrakan sinyal/paket radio`) or mechanical physical impacts, using `interaksi medan elektromagnetik`, `kopling medan dekat`, or `interferensi gelombang` for wave phenomena. De-complexify standard protocol theory: do not embed project-specific micro-implementation parameter numbers (such as `2 hingga 3 detik`) into introductory expositions of foundational international standards (EPCglobal Gen2, ISO/IEC 18000-63);

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-enforce-direct-technical-headings-invariant"></a>

enforce Direct Technical Headings Invariant: when naming technical methodologies, testing paradigms, or industry-standard frameworks in subchapter/section headings, prefer direct, concise standard terms (e.g. `*Black Box Testing*` and `Prosedur *Black Box Testing*`) over verbose composite titles (e.g. `Pengujian Fungsional Sistem (*Black Box Testing*)`), ensuring 1:1 cross-chapter parity for testing terms across Chapters 1, 2, and 3;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-pencilan-across-all-proposal-text-enforce-nilai-ekstrem-lonjakan-nilai-ekstrem"></a>

strictly purge `pencilan` across all proposal text (enforce `nilai ekstrem`, `lonjakan nilai ekstrem`, `sampel ekstrem`, or `anomali nilai`);

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-strictly-purge-armada-across-all-proposal-text-enforce-unit-forklift-or-forklift"></a>

strictly purge `armada` across all proposal text (enforce `unit *forklift*` or `*forklift*`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-permit-established-foreign-technical-terms-like-sliding-window-and-log-distance-path-loss-ldpl"></a>

permit established foreign technical terms like `*sliding window*` and `*Log-Distance Path Loss* (LDPL)` in italics;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-in-chapter-2-strictly-avoid-micro-implementation-details-specific-database-table-names-like-r"></a>

in Chapter 2, strictly avoid micro-implementation details (specific database table names like `raw_rfid_observations`, cache TTL seconds, internal HTTP REST routes like `POST /api/v1/spatial/infer-coordinate`), delegating low-level configuration to Chapter 3;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-treat-30-second-retention-and-120-second-unobserved-timeouts-as-provisional-parameters-that-ind"></a>

treat 30-second retention and 120-second unobserved timeouts as provisional parameters that indicate absence of valid localization evidence only and never prove that a part has physically exited the Pre-Machining Area;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-in-subchapter-2-5-1-strictly-avoid-ungrounded-quantitative-variance-claims-such-as-pm-4-hingg"></a>

in Subchapter 2.5.1, strictly avoid ungrounded quantitative variance claims (such as $\pm 4$ hingga $\pm 8\text{ dBm}$) without direct primary literature citations, favoring rigorous physical phenomenon descriptions supported by Baccinelli et al. (2020);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-enforce-substring-collision-prevention"></a>

enforce Substring Collision Prevention: to avoid triggering banned vocabulary checks (such as `basis data` prohibited in favor of `*database*`), strictly avoid writing prefixed variants like `berbasis data`;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-use-berdasarkan-pengukuran-fisik-di-lapangan-berdasarkan-data-observasi-or-berorientasi-data"></a>

use `berdasarkan pengukuran fisik di lapangan`, `berdasarkan data observasi`, or `berorientasi data`;

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-strictly-avoid-ambiguous-angle-terms-sudut-datang-sinyal-or-sudut-kedatangan-sinyal-that-could"></a>

strictly avoid ambiguous angle terms `sudut datang sinyal` or `sudut kedatangan sinyal` that could be confused with Angle of Arrival (AoA) positioning methods, enforcing physical antenna orientation (`orientasi fisik antena *tag*`) and spatial coverage diversity (`keragaman spasial arah cakupan antena (*spatial diversity*)`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-metaphorical-sarat-across-all-proposal-text-enforce-memiliki-fluktuasi-tinggi-a"></a>

strictly purge metaphorical `sarat` across all proposal text (enforce `memiliki fluktuasi tinggi akibat`, `dengan tingkat gangguan sinyal tinggi`, `dengan intensitas gangguan sinyal yang tinggi`, or `memiliki banyak pantulan`);

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-avoid-embedding-redundant-mechanical-explanations-into-long-nested-parenthetical-clauses"></a>

avoid embedding redundant mechanical explanations into long nested parenthetical clauses;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-oklusi-across-all-proposal-text-enforce-terhalang-sementara-sinyal-terhalang-s"></a>

strictly purge `oklusi` across all proposal text (enforce `terhalang sementara`, `sinyal terhalang sementara`, or `halangan fisik`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-usang-in-status-management-enforce-retensi-koordinat-or-perkiraan-batas-toleran"></a>

strictly purge `usang` in status management (enforce `retensi koordinat` or `perkiraan batas toleransi penahanan posisi`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-temporer-enforce-sementara-or-untuk-sementara-waktu"></a>

strictly purge `temporer` (enforce `sementara` or `untuk sementara waktu`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-domain-kerja-enforce-rentang-batas-fisik-area-kerja"></a>

strictly purge `domain kerja` (enforce `rentang batas fisik area kerja`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-jendela-berjalan-enforce-interval-sliding-window-or-interval-waktu-observasi"></a>

strictly purge `jendela berjalan` (enforce `interval *sliding window*` or `interval waktu observasi`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-estimasi-sintetik-koordinat-semu-and-posisi-semu-enforce-perhitungan-koordina"></a>

strictly purge `estimasi sintetik`, `koordinat semu`, and `posisi semu` (enforce `perhitungan koordinat baru dengan data yang tidak lengkap guna menghindari lonjakan galat posisi`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-sorotan-utama-berkas-antena-enforce-area-pancaran-utama-antena"></a>

strictly purge `sorotan utama berkas antena` (enforce `area pancaran utama antena`);

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-enforce-academic-modesty-for-operational-thresholds"></a>

enforce Academic Modesty for Operational Thresholds: all quantitative thresholds (such as 30s retention, 120s timeout, 2-3s window, and 20% trimming) must be explicitly framed as preliminary design estimates requiring empirical evaluation and tuning during field testing;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-enforce-narrative-formula-description-invariant-pola-91"></a>

<a id="terminology-enforce-narrative-formula-descriptions-without-vertical-bullets-under-di-mana"></a>

<a id="terminology-narrative-formula-description-invariant-pola-91"></a>

<a id="terminology-strictly-prohibit-vertical-bulleted-lists-under-di-mana"></a>

<a id="mathematics-narrative-formula-description-invariant-pola-91-supersedes-pola-60"></a>

<a id="mathematics-narrative-formula-description-invariant-pola-91"></a>

<a id="mathematics-narrative-formula-description-pola-91"></a>

Narrative Formula Definitions (Pola 91, replacing Pola 60): Immediately after every displayed equation, including equations in Chapters 2 and 3, explain every constituent symbol, variable, parameter, constant, and physical unit in cohesive, fluid academic narrative. Vertical bulleted definitions introduced by `di mana:` are strictly prohibited, including `di mana:` followed by `- $simbol$ adalah ...;`.

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39; proposal/AGENTS.md:44; .agents/skills/proposal-drafting-ops/SKILL.md:329 (item 70); .agents/skills/proposal-drafting-ops/SKILL.md:448 (item 91); .agents/skills/proposal-drafting-ops/SKILL.md:599 -->

<a id="terminology-strictly-prohibit-textbook-wavelength-derivation-formulas-lambda-frac-c-f-and-carrier-pha"></a>

strictly prohibit textbook wavelength derivation formulas ($\lambda = \frac{c}{f}$) and carrier phase difference formulas ($\Delta \phi_i = \frac{2\pi(d_i - d)}{\lambda}$) when carrier phase is unmeasured by the system, explaining constructive and destructive wave interference directly through engineering effects on received signal strength (RSSI) rather than phase equations, and strictly purging `pergeseran fase gelombang` in general narrative descriptions of RSSI multipath interference;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-ingress-in-narrative-prose-and-diagram-node-labels-enforcing-penerimaan-tele"></a>

strictly prohibit `ingress` in narrative prose and diagram node labels, enforcing `penerimaan telemetri` / `layanan penerima telemetri`;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-paket-telemetri-in-favor-of-data-telemetri-or-pesan-telemetri"></a>

strictly prohibit `paket telemetri` in favor of `data telemetri` or `pesan telemetri`;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-lapangan-bergerak-in-favor-of-perangkat-bergerak-or-perangkat-genggam"></a>

strictly prohibit `lapangan bergerak` in favor of `perangkat bergerak` or `perangkat genggam`;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-ground-truth-in-favor-of-acuan-aktual"></a>

strictly prohibit `ground truth` in favor of `acuan aktual`;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-locking-rigid-target-percentages-ge-98-and-latency-limits-4text-detik"></a>

strictly prohibit locking rigid target percentages ($\ge 98\%$) and latency limits ($< 4\text{ detik}$) in proposal chapters, evaluating anti-collision completeness and real-time update responsivity empirically;

<!-- Original locators: AGENTS.md:183; proposal/AGENTS.md:39 -->

<a id="terminology-soften-mae-le-1-5text-m-tolerance-to-evaluate-proximity-to-1-times-1text-m-pallet-without"></a>

soften MAE $\le 1{,}5\text{ m}$ tolerance to evaluate proximity to $1 \times 1\text{ m}$ pallet without rigid pass/fail threshold;

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-strictly-prohibit-colons"></a>

strictly prohibit colons (`:`) in the middle of sentences for listings and avoid raw English parenthetical glosses like `(system verification)`, `(end-to-end latency)`, `(N ant = 3)`;

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-adopt-established-international-technical-terms-directly-in-italics-tag-quieting-sliding-wind"></a>

adopt established international technical terms directly in italics (`*tag quieting*`, `*sliding window*`, `*modulated backscatter*`) without awkward literal calques or redundant parenthetical glosses (Pola 87);

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-strictly-purge-third-party-paper-testbed-labels-and-scenario-codes-like-environment-b-in-favo"></a>

strictly purge third-party paper testbed labels and scenario codes like `(*Environment B*)` in favor of substantive physical descriptions (Pola 88);

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-purge-low-level-protocol-states-and-micro-parameters-sesi-s1-parameter-awal-q-5-transisi-s"></a>

purge low-level protocol states and micro-parameters (`Sesi S1`, `parameter awal Q = 5`, `transisi status inventarisasi A -> B`, `slot waktu`) from literature tables and narrative overviews (Pola 89);

<!-- Original locators: AGENTS.md:183 -->

<a id="terminology-strictly-prohibit-semicolons-and-colons"></a>

strictly prohibit semicolons (`;`) and colons (`:`) splitting clauses within narrative sentences or table cells, formulating fluid cohesive sentences with natural conjunctions (Pola 90);

<!-- Original locators: AGENTS.md:183 -->


<a id="terminology-write-manuscript-prose-in-formal-academic-indonesian-adhering-to-the-user-s-style-conventions"></a>

Write manuscript prose in formal academic Indonesian adhering to the user's style conventions, while keeping this DOX contract strictly in 100% formal technical English

<!-- Original locators: proposal/AGENTS.md:37 -->

<a id="terminology-theoretical-scoping-invariant"></a>

Theoretical Scoping Invariant: Focus theoretical and mathematical coverage strictly on the designed engineering system (continuous 2D localization, LDPL trilateration, signal noise filtering, and empirical path loss exponent calibration);

<!-- Original locators: proposal/AGENTS.md:38 -->

<a id="terminology-exclude-generic-textbook-rf-physics-formulas-friis-radar-range-and-standard-protocol-flowcha"></a>

exclude generic textbook RF physics formulas (Friis, radar range) and standard protocol flowcharts in favor of concise narrative exposition

<!-- Original locators: proposal/AGENTS.md:38 -->

<a id="terminology-terminology-standards"></a>

Terminology Standards: Enforce canonical observation parameters: `jumlah pembacaan` (observation count in window), `nomor *port* antena` (reader physical ports), and `*Received Signal Strength Indicator* (RSSI)` without clunky parenthetical translations;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-enforce-direct-technical-terms-like-tag-quieting-strictly-avoiding-awkward-literal-ca"></a>

strictly enforce direct technical terms like `*tag quieting*` (strictly avoiding awkward literal calques like `peredaman respons *tag*` or `dibungkam sementara`, and purging redundant parenthetical glosses `(*tag quieting*)`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-standardize-direct-terms-reader-and-tag-tag-pasif-anti-logam-strictly-avoiding-and-purging-s"></a>

standardize direct terms `*reader*` and `*tag*` / `*tag* pasif anti-logam` (strictly avoiding and purging stiff double phrases like `perangkat pembaca`, `transponder`, or `penanda referensi`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-standardize-unbolded-part-associated-tag-carrier-strictly-prohibited-from-bolding-or-using-bar"></a>

standardize unbolded `*part-associated tag carrier*` (strictly prohibited from bolding or using bare `part-associated carrier`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-using-no-iden"></a>

strictly prohibit using `(NO/IDEN)`;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-english-phrases-in-manuscript-prose"></a>

strictly prohibit English phrases in manuscript prose: `open bay` (enforce `tata letak terbuka` or `ruang kerja terbuka`), `engineering constraints` (enforce `batasan fisik operasional` or `kendala teknis`), `overhead gantry crane` (enforce `*overhead crane*`, `lintasan operasi *overhead crane*`, or `ruang operasi *overhead crane*`; strictly purging `derek jembatan (*crane*)`, `derek`, and `(*crane*)`), and `mutual coupling` (enforce `interaksi medan dekat antar-*tag*`, strictly purging `kopling`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-eliminate-clunky-parenthetical-translations-glosses-in-narrative-when-indonesian-ter"></a>

strictly eliminate clunky parenthetical translations / glosses in narrative when Indonesian terms are already established (such as `(*all-in-one edge computing device*)`, `(*anchors*)`, `(*anchor nodes*)`, `(*local buffering* berbasis SQLite)`, `(*FIFO replay*)`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-enforce-fluid-direct-academic-indonesian-phrasing-status-terkini-status-tertahan-dan-status"></a>

enforce fluid, direct academic Indonesian phrasing (`status terkini`, `status tertahan`, and `status belum teramati`) in narrative text, and clean uppercase identifiers (`TERKINI`, `TERTAHAN`, `BELUM_TERAMATI`) in diagrams and database schemas;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-use-accessible-indonesian-and-standard-industry-terms"></a>

use accessible Indonesian and standard industry terms: `*server*` (purging `peladen`), enforce `area kerja` / `area produksi` / `area pre-machining` (preferring `area` over literal `lantai`, and strictly purging `lantai produksi` from manuscript prose), `*part*` / `part` (strictly prohibited from using `benda kerja` or `komponen` when referring to tracked physical parts; use `komponen` only for software/architectural modules), `antena acuan` / `antena *reader*` (strictly prohibited from using `antena pengindera`), `penalti kuadratik` (not `penalti bobot`), `supervisor` (not `penyelia`), `perangkat *edge*` / `*edge*` (not `tingkat tepi`), `*background service*` (not `layanan latar belakang`), `*publisher*` and `*subscriber*` (not `penerbit paket` / `penyerap`), `antrean pemrosesan asinkron` (purging `(*Laravel Horizon*)`), `*buffering*` / `penyimpanan *cache*` (not `penyangga memori`), `*timestamp*` (not `penanda waktu`), `*wireless*` (not `nirkabel` in technical connections), common terms for RF phenomena (`pelemahan sinyal` rather than `atenuasi`, `gangguan sinyal` / `gangguan` rather than `derau` in general narrative descriptions), and `pengelompokan data observasi multi-antena` (rather than `agregasi spasial`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-mentions-of-machine-learning-algorithms-or-the-broader-industrial-project-rep"></a>

strictly prohibit mentions of Machine Learning algorithms or the broader industrial project repository (`kra-traceability-workspace`) in Chapter 2 narrative conclusions;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-explicitly-scope-mobile-handheld-registration-devices-zebra-tc21-and-chainway-r6-specifically"></a>

explicitly scope mobile handheld registration devices (Zebra TC21 and Chainway R6) specifically to initial part registration and linking (purging `(*part linking*)`), clarifying they are not part of the continuous localization subsystem;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-purge-reference-tags-from-the-ta-manuscript"></a>

purge reference tags from the TA manuscript;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-direct-subsequent-calling-pada-downlink-melalui-uplink-and-direct-technical-terms-far-fiel"></a>

direct subsequent calling (`Pada *downlink*`, `melalui *uplink*`), and direct technical terms (`*far-field region*`, `*modulated backscatter*`) without redundant Indonesian-English parentheticals;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-enforce-penyaringan-menyaring-strictly-purging-obscure-literary-penapisan-and-tapis"></a>

enforce `penyaringan` / `menyaring` (strictly purging obscure/literary `penapisan` and `tapis`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-in-subchapter-2-3-focus-iot-telemetry-protocol-discussions-strictly-on-fundamental-working-pri"></a>

in Subchapter 2.3, focus IoT telemetry protocol discussions strictly on fundamental working principles, objective technical comparison (HTTP REST vs MQTT), and macro architectural roles, avoiding granular implementation details (microservice endpoints, database schemas, background queue jobs);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-enforce-the-problem-grounded-justification-invariant"></a>

enforce the Problem-Grounded Justification Invariant: always articulate and substantiate the physical or operational failure mode with authoritative scientific citations before presenting the architectural solution;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-in-chapter-2-theoretical-and-comparative-tables-must-remain-clean-concise-and-focused-on-cor"></a>

in Chapter 2, theoretical and comparative tables must remain clean, concise, and focused on core technical parameters/attributes without wide narrative analysis cells (such as *Analisis Karakteristik Teknis*), delegating deep trade-off and comparative analysis to dedicated analytical paragraphs immediately following the table;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-thoroughly-eliminate-redundant-english-parenthetical-glosses-throughout-all-proposal-ch"></a>

thoroughly eliminate redundant English parenthetical glosses (`(*...*)`) throughout all proposal chapters whenever clear Indonesian academic terms are available (such as `penugasan kerja`, `waktu tunggu mesin`, `kondisi diam`, `pabrik cerdas`, `celah penelitian`, `komputasi awan`, `braket penjepit kaku`, `keragaman sudut kedatangan sinyal`, `catatan audit permanen`, `kondisi terburuk`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-prohibit-rigid-presentation-style-numbered-lists-with-bold-headings-and-colons-1-judul"></a>

prohibit rigid presentation-style numbered lists with bold headings and colons (`1. **Judul**: ...`) in proposal prose (Subchapters 1.2, 1.5, 1.6, and theoretical reviews), structuring arguments into cohesive thematic paragraphs with logical transition sentences;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-harmonize-node-text-and-connection-labels-in-mermaid-flowcharts-and-sequence-diagrams-with-indo"></a>

harmonize node text and connection labels in Mermaid flowcharts and sequence diagrams with Indonesian narrative terms (e.g., `Duplikat (Pesan Berulang)`, `Proyeksi Pembatas Spasial`, `Uji Stres Kepadatan Multi-Tag`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-in-proposal-manuscripts-enforce-the-academic-modesty-research-expectation-tone-invariant"></a>

in proposal manuscripts, enforce the Academic Modesty & Research Expectation Tone Invariant: strictly avoid using absolute deterministic claim verbs (`menjamin`, `memastikan`, `dapat dipertahankan secara konsisten`) to assert system performance or accuracy prior to empirical evaluation in Chapter 4;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-employ-measurable-research-expectation-and-engineering-intent-phrasing-diharapkan-dapat-di-a1dc365"></a>

employ measurable research-expectation and engineering-intent phrasing (`diharapkan dapat...`, `dirancang agar...`, `memungkinkan dilakukannya...`, `menjaga...`, `menguji...`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-enforce-electromagnetic-field-interaction-precision"></a>

enforce Electromagnetic Field Interaction Precision: wave fields and electromagnetic phenomena do not collide;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-reserve-tabrakan-strictly-for-radio-packet-transmission-collisions-tabrakan-sinyal-paket-radio-45d30a5"></a>

reserve `tabrakan` strictly for radio packet/transmission collisions (`tabrakan sinyal/paket radio`) or mechanical physical impacts, using `interaksi medan elektromagnetik`, `interaksi medan dekat antar-*tag*`, or `interferensi gelombang` for wave phenomena;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-de-complexify-standard-protocol-theory"></a>

de-complexify standard protocol theory: do not embed project-specific micro-implementation parameter numbers (such as `2 hingga 3 detik`) into introductory expositions of foundational international standards (EPCglobal Gen2, ISO/IEC 18000-63);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-pencilan-across-all-proposal-text-permitting-the-use-of-ekstrem-such-as-nilai"></a>

strictly purge `pencilan` across all proposal text (permitting the use of `ekstrem`, such as `nilai ekstrem`, `lonjakan nilai ekstrem`, `fluktuasi ekstrem`, or `sampel ekstrem`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-bujur-sangkar-across-all-proposal-text-enforce-matriks-persegi-or-direct-dimens"></a>

strictly purge `bujur sangkar` across all proposal text (enforce `matriks persegi` or direct dimension `berukuran $2 \times 2$`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-residu-in-narrative-prose-enforce-galat-sisa-selisih-aljabar-linear-or-penyim"></a>

strictly purge `residu` in narrative prose (enforce `galat sisa`, `selisih aljabar linear`, or `penyimpangan jarak geometris`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-melayani-for-algorithms-or-backend-services-enforce-memproses-menjalankan-or"></a>

strictly purge `melayani` for algorithms or backend services (enforce `memproses`, `menjalankan`, or `mengeksekusi`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-monostatik-and-verbal-pangkat-empat-in-general-narrative-descriptions-enforce-d"></a>

strictly purge `monostatik` and verbal `pangkat empat` in general narrative descriptions (enforce direct physical explanation of two-way propagation with power loss $P_r \propto d^{-4}$);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-rintangan-across-all-proposal-text-enforce-halangan-fisik-or-objek-penghalang"></a>

strictly purge `rintangan` across all proposal text (enforce `halangan fisik` or `objek penghalang`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-avoid-piling-up-temporal-penyaringan-statistik-and-sesaat-in-data-processing-descriptions-e"></a>

avoid piling up `temporal`, `penyaringan`, `statistik`, and `sesaat` in data processing descriptions (enforce natural data grouping in sliding time-window);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-avoid-penyaringan-rata-rata-terpangkas-enforce-direct-algorithm-name-truncated-mean"></a>

avoid `penyaringan rata-rata terpangkas` (enforce direct algorithm name `*truncated mean*`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-enforce-theoretical-claim-citation-grounding"></a>

enforce Theoretical Claim Citation Grounding: every theoretical or mathematical assertion regarding computational efficiency or determinism of algorithms (such as closed-form LLS vs iterative optimization) must be explicitly grounded by authoritative primary literature citations (Stefanoni dkk., 2025, pp. 5–8) and framed with academic modesty / engineering intent;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-purge-metaphorical-sarat-across-all-proposal-text-enforce-memiliki-fluktuasi-tinggi-a-fd795a0"></a>

strictly purge metaphorical `sarat` across all proposal text (enforce `memiliki fluktuasi tinggi akibat`, `dengan tingkat gangguan sinyal tinggi`, `dengan intensitas gangguan sinyal yang tinggi`, or `memiliki banyak pantulan`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-enforce-literature-derived-authoritative-diagrams-vs-custom-mock-diagram-prohibitions"></a>

enforce Literature-Derived Authoritative Diagrams vs Custom Mock Diagram Prohibitions: for foundational and theoretical concepts (such as geometric trilateration circle intersections, sliding time window overlapping areas, and multipath reflection models), strictly prohibit fabricating custom mock diagrams or synthetic Mermaid charts;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-instead-extract-and-adapt-authoritative-published-diagrams-directly-from-cited-gold-open-acces"></a>

instead, extract and adapt authoritative published diagrams directly from cited Gold Open Access literature (saving as clean PNG in proposal/images/) with explicit source citations and in-depth contextual discussion;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-enforce-parameter-grounded-visual-scoping-sequential-renumbering-invariant"></a>

enforce Parameter-Grounded Visual Scoping & Sequential Renumbering Invariant: bound visual representations strictly to physical parameters measured by the system (e.g. geometric propagation paths in Gambar 2.8, avoiding complex-plane phasor diagrams when carrier phase is unmeasured), maintaining gapless sequential figure numbering across all Bab 2 figures (exactly 9 figures: Gambar 2.1 to Gambar 2.9) with 1:1 matching physical image filenames in `proposal/images/`;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-enforce-anti-parenthetical-insertion-invariant"></a>

enforce Anti-Parenthetical Insertion Invariant: strictly avoid embedding parenthetical explanatory clauses (such as `(maupun...)`) inside sentence subjects or main clauses, formulating unified and fluid academic sentences;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-enforce-anti-colon-narrative-invariant"></a>

enforce Anti-Colon Narrative Invariant: strictly avoid using colons `:` in the middle of narrative sentences to introduce category classifications, formulating fluid sentences with natural connective conjunctions;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-replace-informal-mathematical-abbreviations-like-text-re-vs-text-im-with-formal-indonesian"></a>

replace informal mathematical abbreviations like `($\text{Re}$ vs $\text{Im}$)` with formal Indonesian academic descriptions (`bidang kompleks dengan sumbu riil dan imajiner`), and eliminate redundant foreign jargon glosses like `(*propagation delay*)` and `(*deep fading*)`;

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-using-lingkaran-konsentris-or-awkward-calques-like-lingkaran-jarak-in-trilate"></a>

strictly prohibit using `lingkaran konsentris` or awkward calques like `lingkaran jarak` in trilateration discussions (enforce `tiga lingkaran yang berpusat pada masing-masing antena acuan`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-strictly-prohibit-using-awkward-literal-calques-and-stiff-jargon-in-manuscript-prose"></a>

strictly prohibit using awkward literal calques and stiff jargon in manuscript prose: purge `interogasi` / `gelombang interogasi` (enforce `sinyal radio pemindai`, `sinyal radio`, or `sinyal pancaran`), purge `fisis` (enforce natural `fisik` or omit redundant word), purge `berkas` in antenna radiation narratives (enforce `gelombang radio` or `pancaran gelombang`), purge `ruang kerja palet` (enforce `area palet` or `permukaan palet`), purge `bingkai (frame)` in protocol descriptions (enforce `alokasi *slot* waktu` or direct `*frame*`), purge `status bendera` / `bendera inventarisasi` (enforce `status inventarisasi`), and purge `bersaing pada putaran` (enforce `merespons pada siklus pembacaan berikutnya`), purge `residu matriks` (enforce `penyimpangan jarak geometris` or `galat penyimpangan jarak`), and enforce Generative AI Visual Attribution & Caption Cleanliness: when an illustrative 3D/isometric scenario is generated using an AI model (such as OpenAI GPT 5.6 Sol High), attribute the source transparently as `*(Sumber: GPT 5.6 Sol High, 2026)*` rather than claiming it as researcher field documentation (`Dokumentasi Peneliti, 2026`), and avoid clunky double phrasing in captions (e.g. use `Ilustrasi Skenario *Tag Collision* dan Singulasi pada Pembacaan Multi-*Part* di Area Produksi` instead of `Tabrakan Sinyal (*Tag Collision*)`);

<!-- Original locators: proposal/AGENTS.md:39 -->

<a id="terminology-direct-technical-terms-calque-purge-pola-87"></a>

Direct Technical Terms & Calque Purge (Pola 87): Adopt established technical terms directly in italics (`*tag quieting*`, `*sliding window*`, `*modulated backscatter*`);

<!-- Original locators: proposal/AGENTS.md:40 -->

<a id="terminology-strictly-purge-awkward-literal-calques-and-redundant-parentheticals-e-g-peredaman-respons-tag"></a>

strictly purge awkward literal calques and redundant parentheticals (e.g. `peredaman respons *tag* (*tag quieting*)` or `dibungkam sementara`).

<!-- Original locators: proposal/AGENTS.md:40 -->

<a id="terminology-paper-specific-benchmark-label-purge-pola-88"></a>

Paper-Specific Benchmark Label Purge (Pola 88): Strictly purge third-party paper testbed labels and scenario codes (such as `(*Environment B*)`, `Environment A`, `Scenario 1`) that lack standalone definition in this thesis;

<!-- Original locators: proposal/AGENTS.md:41 -->

<a id="terminology-express-physical-conditions-substantively-e-g-fasilitas-industri-manufaktur-berdensitas-logam"></a>

express physical conditions substantively (e.g. `fasilitas industri manufaktur berdensitas logam tinggi`).

<!-- Original locators: proposal/AGENTS.md:41 -->

<a id="terminology-protocol-micro-parameter-de-complexification-pola-89"></a>

Protocol Micro-Parameter De-complexification (Pola 89): Avoid unnecessary low-level protocol states or micro-parameters (such as `Sesi S1`, `parameter awal Q = 5`, `transisi status inventarisasi A -> B`, or `slot waktu`) in literature tables and narrative overviews, focusing on functional anti-collision and tag quieting mechanisms.

<!-- Original locators: proposal/AGENTS.md:42 -->

<a id="terminology-anti-semicolon-anti-colon-clause-splitting-pola-90"></a>

Anti-Semicolon & Anti-Colon Clause Splitting (Pola 90): Strictly avoid colons (`:`) and semicolons (`;`) splitting clauses within narrative sentences or table cells;

<!-- Original locators: proposal/AGENTS.md:43 -->

<a id="terminology-formulate-cohesive-unified-sentences-with-natural-connective-conjunctions-yang-mencakup-melal"></a>

formulate cohesive unified sentences with natural connective conjunctions (`yang mencakup`, `melalui perumusan`, `melalui persamaan`, `dengan rentang`) or split into well-formed separate sentences.

<!-- Original locators: proposal/AGENTS.md:43 -->



<a id="terminology-enterprise-benchmark-contract-label-purge-pola-100"></a>

Enterprise Benchmark & Contract Label Purge (Pola 100): Enterprise internal contract names and profile codes originating from `kra-traceability-workspace` (such as `Profile A` for HTTP REST inference) have no standalone definition in the TA proposal and are strictly prohibited from leaking into manuscript prose;

<!-- Original locators: proposal/AGENTS.md:53 -->

<a id="terminology-express-them-substantively-as-spesifikasi-kontrak-inferensi-spasial-deterministik-or-antarmuka"></a>

express them substantively as `spesifikasi kontrak inferensi spasial deterministik` or `antarmuka HTTP REST pada *endpoint* inferensi koordinat spasial`.

<!-- Original locators: proposal/AGENTS.md:53 -->

<a id="terminology-naturalized-spatial-bounds-diction-pola-101"></a>

Naturalized Spatial Bounds Diction (Pola 101): Rejecting out-of-bounds coordinate estimates outside the physical active working area ($13{,}00\text{ m} \times 7{,}00\text{ m}$) must avoid awkward calques and literal translations using "semu" (strictly purge `pemotongan nilai semu` and `tanpa menerapkan pemotongan nilai semu ke batas tepi`);

<!-- Original locators: proposal/AGENTS.md:54 -->

<a id="terminology-standardize-on-natural-engineering-prose"></a>

standardize on natural engineering prose: `tanpa memaksakan proyeksi koordinat ke batas area kerja`, `tanpa memproyeksikan koordinat secara paksa ke garis batas`, or `tanpa memaksakan proyeksi koordinat ke batas perimeter`.

<!-- Original locators: proposal/AGENTS.md:54 -->

<a id="terminology-rfid-theory-micro-parameter-pruning-pola-102"></a>

RFID Theory Micro-Parameter Pruning (Pola 102): In foundational theory (Subchapter 2.2), strictly prune micro-parameters and theoretical micro-loss formulas unmeasured by the system (such as polarization mismatch factor $p_m = 0{,}5$, theoretical attenuation constants $\approx 3\text{ dB}$, fine-grained coaxial cable attenuation rate calculations $0{,}55\text{ dB/m}$, $2{,}75\text{ dB}$, EIRP $32\text{ dBm}$, and protocol state transitions `State A ke State B`);

<!-- Original locators: proposal/AGENTS.md:55 -->

<a id="terminology-express-foundational-principles-through-macroscopic-physical-phenomena-and-functional-mechanism"></a>

express foundational principles through macroscopic physical phenomena and functional mechanisms (`keberhasilan pembacaan`, `ditransisikan status inventarisasinya sehingga tidak lagi merespons pada putaran pembacaan berikutnya dalam siklus inventarisasi yang sama`).

<!-- Original locators: proposal/AGENTS.md:55 -->

<a id="terminology-multi-tag-density-concurrency-diction-pola-103"></a>

Multi-Tag Density & Concurrency Diction (Pola 103): When describing dense pallet arrangements, prefer `penataan muatan palet yang padat` over `rapat`. Avoid `simultan` when describing simultaneous part presence or matrix computation in narrative Indonesian;

<!-- Original locators: proposal/AGENTS.md:56 -->

<a id="terminology-enforce-sekaligus-dalam-satu-zona-penginderaan-for-tag-density-and-diselesaikan-menggunakan-for"></a>

enforce `sekaligus dalam satu zona penginderaan` for tag density and `diselesaikan menggunakan formulasi matriks tertutup LLS` for spatial solving.

<!-- Original locators: proposal/AGENTS.md:56 -->

<a id="terminology-metallic-part-machinery-facility-diction-pola-104"></a>

Metallic Part & Machinery Facility Diction (Pola 104): Enforce `*part* logam` over `*part* baja` when describing tracked workpieces to reflect the multi-alloy industrial context and RF metal interaction;

<!-- Original locators: proposal/AGENTS.md:57 -->

<a id="terminology-enforce-gedung-machining-italicized-foreign-loan-over-translated-gedung-pemesinan"></a>

enforce `Gedung *Machining*` (italicized foreign loan) over translated `Gedung Pemesinan`.

<!-- Original locators: proposal/AGENTS.md:57 -->

<a id="terminology-rf-attenuation-vs-decay-tonnage-purge-pola-105"></a>

RF Attenuation vs Decay & Tonnage Purge (Pola 105): Enforce `pelemahan daya sinyal radio` over `peluruhan` when describing path loss in Log-Distance Path Loss models (aligning with `parameter eksponen pelemahan lintasan`);

<!-- Original locators: proposal/AGENTS.md:58 -->

<a id="terminology-strictly-purge-tonase-in-favor-of-berbobot-sangat-berat-or-bermassa-besar"></a>

strictly purge `tonase` in favor of `berbobot sangat berat` or `bermassa besar`;

<!-- Original locators: proposal/AGENTS.md:58 -->

<a id="terminology-and-streamline-optical-identification-examples-to-seperti-kode-qr"></a>

and streamline optical identification examples to `seperti kode QR`.

<!-- Original locators: proposal/AGENTS.md:58 -->

<a id="terminology-proprietary-data-presentation-diction-pola-107"></a>

Proprietary Data Presentation Diction (Pola 107): Internal manufacturing operational metrics that are not disclosed must be stated as not presented (`tidak disajikan dalam penelitian ini`), strictly purging the ethically loaded term `tidak difabrikasi`.

<!-- Original locators: proposal/AGENTS.md:60 -->


<a id="terminology-overlapping-sliding-window-mechanism-gambar-2-7-and-daftar-gambar-md"></a>

*overlapping sliding window* mechanism (Gambar 2.7 and DAFTAR_GAMBAR.md);

<!-- Original locators: proposal/AGENTS.md:71 -->

<a id="terminology-clunky-parenthetical-elimination-pola-1"></a>

Clunky Parenthetical Elimination (Pola 1):
Eliminate unnecessary parenthetical English translations when the Indonesian term is already established, natural, and clear (e.g., use `bukti observasi mentah`, `observasi teknis mentah` rather than `bukti observasi mentah (*raw physical observations*)`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:73 (item 11) -->

<a id="terminology-direct-technical-nomenclature-pola-2"></a>

Direct Technical Nomenclature (Pola 2):
State formal technical terms and acronyms directly without awkward, verbose Indonesian prefixes (e.g., use `*Received Signal Strength Indicator* (RSSI)` rather than `nilai daya sinyal terima (*Received Signal Strength Indicator* / RSSI)`; use `identitas berupa *Electronic Product Code* (EPC)` rather than `identitas transponder (*Electronic Product Code* / EPC)`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:76 (item 12) -->

<a id="terminology-standard-observation-metric-jumlah-pembacaan-pola-3"></a>

Standard Observation Metric "Jumlah Pembacaan" (Pola 3):
Standardize the observation count parameter within time windows to **`jumlah pembacaan`** ($C_i$), avoiding inconsistent terms like `laju pembacaan (*read count*)`, `hitungan baca`, or `laju baca`. Reserve `laju pembacaan efektif` exclusively for reader hardware decode rates in tags/second ($R_{eff}$).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:79 (item 13) -->

<a id="terminology-hardware-port-vs-rf-channel-precision-pola-4"></a>

Hardware Port vs. RF Channel Precision (Pola 4):
Consistently refer to physical reader antenna connectors as **`nomor *port* antena`** (strictly avoiding clunky suffixes like `nomor *port* antena pengindera`) and **`empat *port* Chainway URA4`**, strictly distinguishing them from wireless RF propagation channels (`kanal frekuensi` / `kondisi kanal di udara`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:82 (item 14) -->

<a id="terminology-single-canonical-technical-term-pola-5"></a>

Single Canonical Technical Term (Pola 5):
Use single canonical technical terms directly (e.g., `*modulated backscatter*`) without redundant double translations like `hamburan balik termodulasi (*modulated backscatter*)`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:85 (item 15) -->

<a id="terminology-observation-tuple-introduction-pola-6"></a>

Observation Tuple Introduction (Pola 6):
Use `informasi berupa...` rather than `identitas berupa...` when introducing raw RFID observation parameters, since observation sets contain diverse physical measurements (RSSI, count, antenna port) beyond transponder identity.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:88 (item 16) -->

<a id="terminology-direct-component-naming-reader-and-tag-pola-7"></a>

Direct Component Naming (Reader and Tag) (Pola 7):
Consistently use direct terms `*reader*` (or `perangkat *reader*`) and `*tag*` (or `*tag* RFID` / `*tag* pasif anti-logam`). Strictly purge stiff literal dual translations and legacy terms (`perangkat pembaca (*interrogator/reader*)` and `transponder`). Note that *reference tags* are strictly purged from the TA manuscript in accordance with DOX Guardrails.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:91 (item 17) -->

<a id="terminology-rf-spectrum-and-microwave-terminology-pola-8"></a>

RF Spectrum and Microwave Terminology (Pola 8):
Consistently use `*band* spektrum`, `*band* frekuensi`, and `gelombang *microwave*`. When classifying frequencies, adopt structured notation `[Band] ([Acronym]) dengan rentang [Range]` and use `pelacakan material produksi` (not `material bengkel`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:94 (item 18) -->

<a id="terminology-tag-power-source-construction-simplicity-pola-9"></a>

Tag Power Source & Construction Simplicity (Pola 9):
State tag power capability naturally as `dapat beroperasi sepenuhnya tanpa baterai` (drop `(*battery-free*)`). Refer to on-metal tags simply as `*tag* pasif anti-logam` (drop `transponder` and English parenthetical `(*on-metal passive tag*)`). State advantages concisely (`dimensi yang kecil, berat yang lebih ringan, usia penggunaan tak terbatas, serta biaya yang sangat ekonomis, sehingga ideal untuk diterapkan pada lingkungan manufaktur dengan jumlah *tag* yang masif`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:97 (item 19) -->

<a id="terminology-natural-indonesian-academic-diction-pola-11"></a>

Natural Indonesian Academic Diction (Pola 11):
Use natural, direct Indonesian academic vocabulary: `lantai produksi` (not `lantai bengkel` or `lantai kerja`), `*part*` / `part` (strictly prohibited from using `benda kerja` or `komponen` when referring to tracked physical parts; use `komponen` only for software/architectural modules), `antena acuan` / `antena *reader*` (strictly prohibited from using `antena pengindera`), `berat yang lebih ringan` (not `bobot`), `penalti kuadratik` (not `penalti bobot`), `usia penggunaan` (not `usia pakai`), `jumlah *tag* yang masif`, `dalam satu waktu` (not `secara serempak`), `memanfaatkan gelombang elektromagnetik` (drop unnecessary filler "interaksi"), `pada suatu objek fisik` (add indefinite article), and accessible terminology for physical phenomena (`pelemahan sinyal` rather than `atenuasi`; `gangguan sinyal` rather than `derau` in general narrative descriptions).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:103 (item 21) -->

<a id="terminology-direct-technical-nomenclature-without-parenthetical-bloat-pola-12"></a>

Direct Technical Nomenclature without Parenthetical Bloat (Pola 12):
Use established italicized technical terms directly without clumsy dual Indonesian-English parentheticals: write `*far-field region*` (not `zona medan jauh (*far-field region*)`) and `mekanisme *modulated backscatter*` (not `mekanisme pemantulan termodulasi (*modulated backscatter*)`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:106 (item 22) -->

<a id="terminology-subsequent-direct-technical-term-calling-pola-13"></a>

Subsequent Direct Technical Term Calling (Pola 13):
When a pair of concepts is introduced with Indonesian orientation (e.g., `jalur maju (*downlink*) dan jalur balik (*uplink*)`), subsequent sentences in the same paragraph/section must directly call `Pada *downlink*, ...` and `melalui *uplink*, ...` without repeating Indonesian words or slash labels (`*downlink / Power + Data*`). Use `pengiriman informasi EPC *tag*` and `Setelah sirkuit logika menyala`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:109 (item 23) -->

<a id="terminology-de-complexification-functional-system-exposition-pola-14"></a>

De-complexification & Functional System Exposition (Pola 14):
Avoid overly intricate silicon microelectronic details (voltage multipliers, RF energy harvesting frontends, exact dBm thresholds, short/open load switching) in introductory communication sections. Focus on functional system flows: reader emits wave -> tag antenna absorbs -> logic circuit turns on -> tag modulates reflection via uplink modulated backscatter -> reader decodes with sensitivity to surrounding metals (`logam-logam di sekitar`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:112 (item 24) -->

<a id="terminology-canonical-hardware-nomenclature-specs-pola-16"></a>

Canonical Hardware Nomenclature & Specs (Pola 16):
Consistently refer to the fixed reader as **Chainway URA4 berbasis sistem operasi Android 13** (never append synthetic variant suffixes such as `(A13)`). Citing the Ant-RC05 antenna must consistently specify **5 dBi** gain with Right-Hand Circular Polarization (RHCP), avoiding 6 dBi or 9 dBi.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:118 (item 26) -->

<a id="terminology-supporting-protocol-de-complexification-pola-17"></a>

Supporting Protocol De-Complexification (Pola 17):
For foundational protocols and standards not evaluated directly in Chapter 4 (such as EPCglobal Gen2 ALOHA Q-Algorithm and tag quieting in Subchapter 2.2.2), do NOT include mathematical formulas ($L = 2^Q$, $Q \leftarrow \min(15, Q+C)$) or elaborate step-by-step state mechanics. Summarize in a single concise, functional narrative paragraph emphasizing operational impact on dense part populations ($\pm 100\text{ parts}$) in the Pre-Machining Area before data forwarding.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:121 (item 27) -->

<a id="terminology-accessible-hardware-observation-parameter-phrasing-pola-18"></a>

Accessible Hardware Observation Parameter Phrasing (Pola 18):
Present raw RFID observation parameters using clear, direct phrasing:
    - EPC: `Informasi unik EPC tertanam pada *tag* dan berguna untuk ditautkan terhadap nomor identitas *part* (GS1, 2025, pp. 18–20)` (avoiding dense disquisitions on memory banks or surrogate keys in hardware overviews).
    - Read Count: `menunjukkan seberapa sering suatu *tag* berhasil dibaca oleh antena tertentu dalam satu jendela waktu observasi untuk menggambarkan kualitas komunikasi sinyal`.
    - Antenna Spatial Diversity: `nomor *port* fisik antena dicatat untuk menyediakan informasi keragaman spasial dan ini penting dalam membedakan titik kedatangan sinyal`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:124 (item 28) -->

<a id="terminology-streamlined-computing-iot-diction-pola-20"></a>

Streamlined Computing & IoT Diction (Pola 20):
Favor natural, established computing and networking terms:
    - Italicized foreign terms: `*database*` (strictly avoid and purge `basis data`), `*background service*` (not `layanan latar belakang`), `*publisher*` (not `penerbit paket`), `*subscriber*` (not `penyerap`), `perangkat *edge*` / `*edge*` (not `tingkat tepi`), `*wireless*` (not `nirkabel` in technical connections), `*buffering*` (not `penyanggaan`), and `*timestamp*` (`*source timestamp*`, `*server timestamp*` rather than `penanda waktu`).
    - Accessible Indonesian terms: `supervisor` (not `penyelia`), `antrean pemrosesan asinkron` (not `infrastruktur antrean kerja asinkron`, and drop `(*Laravel Horizon*)`), `penyimpanan *cache*` (not `penyangga memori`), and `identitas unik` (not `kunci` / `kunci identifikasi deterministik`).
    - Purge internal branding / tool noise: drop `(*Laravel Horizon*)` and `(*part linking*)`.
    - Avoid out-of-context analogies (such as `motor industri` in shop-floor narrative).
    - Explain technical deduplication/idempotency logic clearly: `"Laravel 13 dengan membuat identitas unik dari gabungan nomor EPC, identitas *reader*, nomor *port* antena, dan *source timestamp*"`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:133 (item 30) -->

<a id="terminology-no-narrative-variable-dumps-no-em-dashes-pola-21"></a>

No Narrative Variable Dumps & No Em-Dashes (Pola 21):
- Strictly avoid inserting mathematical variable symbols casually in the middle of narrative sentences where simple verbal descriptions suffice (e.g., eliminate `($t_{src}$)`, `($t_{srv}$)`, `($t_{srv} - t_{src}$)`, `($\pm 2 - 3\text{ detik}$)`).
    - Strictly avoid em-dashes (`—`) throughout manuscript text; use commas, standard hyphens (`-`), or natural sentence restructuring.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:141 (item 31) -->

<a id="terminology-banned-english-terminology-in-proposal-prose-pola-25"></a>

Banned English Terminology in Proposal Prose (Pola 25):
Strictly prohibit using the following 4 English phrases in Indonesian manuscript text:
    - `open bay` -> use `tata letak terbuka`, `ruang kerja terbuka`, or `area lantai produksi terbuka`.
    - `engineering constraints` -> use `batasan fisik operasional` or `kendala teknis`.
    - `overhead gantry crane` -> use `*overhead crane*`, `lintasan operasi *overhead crane*`, or `ruang operasi *overhead crane*`; strictly purging `derek jembatan (*crane*)`, `derek`, and `(*crane*)`.
    - `mutual coupling` -> use `kopling medan dekat` or `interaksi medan dekat antar-*tag*`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:157 (item 35) -->

<a id="terminology-tag-carrier-physical-ground-truth-typography-pola-26"></a>

Tag Carrier Physical Ground Truth & Typography (Pola 26):
- Never bold `*part-associated tag carrier*` in manuscript text; always use plain text or standard italics.
    - Physical ground truth: Based on field photographic evidence at PT XYZ, the carrier is an industrial laminated card with yellow border (*kartu gantung industri tebal berbingkai kuning yang dilapisi plastik pelindung kedap minyak dan debu*) with a hole for fastening (*lubang sebagai tempat pengait*). It is tied to heavy steel parts via a wire tie (*kawat pengikat*), NOT a fabric lanyard strap. Strictly avoid over-specifying mechanical minutiae or awkward English jargon (`laminated hang-tag`, `chamfered corners`, `metal eyelet / mata ayam`, `twist wire / kawat pilin fleksibel`). Its surface contains two white thermal salvage stickers: (1) Work Order / Salvage Barcode with Job Order, Part Number, and QR code, and (2) Routing / Repair Detail with mining heavy equipment model, assembly unit, machining instructions, and tracking QR code. A compact on-metal passive UHF RFID tag is attached to this laminated card.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:164 (item 36) -->

<a id="terminology-purge-internal-codes-business-rule-tags-pola-27"></a>

Purge Internal Codes & Business Rule Tags (Pola 27):
Strictly prohibit internal codes and operational abbreviations such as `(NO/IDEN)`, `(BR-LOC-004)`, and `(DEC-RFID-020)` in manuscript prose, tables, or figure captions. Replace them with standard descriptive academic phrasing (e.g., `nomor identitas unik *part*`, `Diagram Status Siklus Hidup Transisi Lokasi *Part*`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:168 (item 37) -->

<a id="terminology-purge-fractional-wavelength-coupling-formulas-pola-28"></a>

Purge Fractional Wavelength Coupling Formulas (Pola 28):
Do not introduce arbitrary fractional wavelength formulas (such as $\frac{\lambda}{8} \approx 4\text{ cm}$) for near-field tag coupling in narrative prose. Express coupling limits through empirical physical separation thresholds ($> 10 - 20\text{ cm}$) and resonance detuning concepts.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:171 (item 38) -->

<a id="terminology-location-status-phrasing-diagram-nomenclature-pola-30"></a>

Location Status Phrasing & Diagram Nomenclature (Pola 30):
Strictly prohibit using raw English database enum literals `CURRENT`, `STALE`, and `UNOBSERVED` in Indonesian manuscript narrative prose, tables, and diagrams.
    Furthermore, strictly avoid awkward listing patterns with explanatory parentheticals like `"tiga kondisi: status terkini (*posisi aktif*), status tertahan (*peringatan oklusi sementara*), dan status belum teramati"` or redundant parentheticals like `(*posisi aktif*)` and `(*peringatan oklusi sementara*)`.
    Instead, use natural, direct, and fluid academic Indonesian phrasing:
    - In narrative prose: use clean, direct terms without explanatory parentheses (`status terkini`, `status tertahan`, `status belum teramati`) or fluid functional descriptions (e.g., *part* terdeteksi aktif, posisi dipertahankan saat terhalang sementara, atau sinyal terputus di luar toleransi waktu).
    - In state machine diagrams and database table schemas: use clean uppercase identifiers (`TERKINI`, `TERTAHAN`, `BELUM_TERAMATI`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:177 (item 40) -->

<a id="terminology-typography-and-casing-of-area-pre-machining-pola-33"></a>

Typography and Casing of `area *pre-machining*` (Pola 33):
In all proposal manuscript body text, tables, figure captions, image alt text, and flowchart node strings, `"area *pre-machining*"` must be written in lowercase with foreign italics (or capitalized as `"Area *pre-machining*"` strictly when starting a sentence). Plain capitalized `"Area Pre-Machining"` is strictly prohibited in manuscript text. The registered Indonesian thesis working title in quotation marks remains the sole permitted exception.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:199 (item 43) -->

<a id="terminology-hardware-enclosure-edge-computing-diction-simplicity-pola-34"></a>

Hardware Enclosure & Edge Computing Diction Simplicity (Pola 34):
Do not use overly dense, synthetic, or awkward jargon to describe hardware enclosures or single board computers:
    - Replace `"sasis aluminium industri"` or `"sasis terproteksi"` with simple, accessible terms: `"perangkat"` or `"di dalam perangkat"`.
    - Simplify Single Board Computer mentions from bloated formulations like `"kebutuhan unit komputer mini eksternal (*Single Board Computer* / SBC)"` to direct, concise phrasing: `"kebutuhan unit *Single Board Computer* (SBC)"`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:202 (item 44) -->

<a id="terminology-crane-simplification-and-redundant-parenthetical-purging-pola-36"></a>

Crane Simplification and Redundant Parenthetical Purging (Pola 36):
- Purge `derek jembatan (*crane*)` and `(*crane*)` in favor of direct, natural terms: `derek`, `lintasan operasi derek`, or `ruang operasi derek`.
    - Purge redundant English glosses in parentheses when the Indonesian concept is already established (e.g., purge `(*all-in-one edge computing device*)`, `(*anchors*)`, `(*anchor nodes*)`, `(*local buffering* berbasis SQLite)`, `(*FIFO replay*)`).
    - Avoid repetitive, stiff shop-floor phrases: use `area produksi terbuka` (not `area lantai produksi terbuka`), `lingkungan produksi` (not `lingkungan lantai produksi`), and `area produksi pabrik` (not `lantai produksi pabrik`).
    - Remove unnecessary parentheses around numbers/clauses (e.g., `hingga lebih dari $20\text{ dB}$` instead of `(hingga lebih dari $20\text{ dB})`).
    - Keep Chapter 2 conceptually focused without dumping Chapter 3 implementation details (such as antenna mounting elevations or non-existent subchapter cross-references).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:217 (item 46) -->

<a id="terminology-factory-environment-diction-tag-carrier-labels-hardware-trim-pola-37"></a>

Factory Environment Diction, Tag Carrier Labels & Hardware Trim (Pola 37):
- Consistently use `lingkungan produksi` for the shop-floor / factory environment (purging `lingkungan manufaktur` and `lantai produksi manufaktur`).
    - Standardize the two thermal stickers on the *part-associated tag carrier* as `stiker label *Disassembly* dan *Work Order*`.
    - Trim redundant adjectives from hardware model identifiers (e.g., `tiga unit antena Chainway Ant-RC05`, purging redundant `terarah` before antenna model name).
    - Spell out full English acronyms on first occurrence in narrative: `*Message Queuing Telemetry Transport* (MQTT)`.
    - In Chapter 2 (Subchapter 2.3), prune micro parameter formulaic clauses (such as `($\Delta t = 2 - 3\text{ detik}$)`) from general IoT middleware descriptions, delegating specific parameter values to Subchapter 2.5 and Chapter 3.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:224 (item 47) -->

<a id="terminology-accessible-common-indonesian-technical-diction-pola-38"></a>

Accessible, Common Indonesian Technical Diction (Pola 38):
- Enforce common, accessible, and natural Indonesian vocabulary across all manuscript chapters:
      - Use `penyaringan` (strictly purge obscure/literary `penapisan` and `tapis`).
      - Use `meningkatkan ... secara semu` (strictly purge metaphorical `menggelembungkan`).
      - Use natural contextual Indonesian terms for distortion: `mengacaukan` or `merusak` (for estimation results / physical relations), `pergeseran waktu` (for timing and synchronization), and `mengalami penyimpangan akibat` (for deviation from theoretical models), strictly purging `mendistorsi`, `terdistorsi`, and `distorsi`.
      - Use direct functional phrasing: `tahapan estimasi spasial` or `tahapan pemrosesan koordinat` (strictly purging metaphorical `pipa pemrosesan spasial`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:231 (item 48) -->

<a id="terminology-harmonized-terminology-in-mermaid-flowchart-sequence-diagrams-pola-44"></a>

Harmonized Terminology in Mermaid Flowchart & Sequence Diagrams (Pola 44):
- Node text, branch conditions, and connection labels in Mermaid flowcharts and sequence diagrams must strictly align with the Indonesian academic terminology used in narrative prose (e.g., `Duplikat (Pesan Berulang)`, `Proyeksi Pembatas Spasial`, `Uji Stres Kepadatan Multi-Tag`).
    - Avoid leaving raw English words or half-translated hybrid phrases inside diagram node labels when established Indonesian terms are used in the text.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:262 (item 54) -->

<a id="terminology-electromagnetic-field-interaction-precision-pola-46"></a>

Electromagnetic Field Interaction Precision (Pola 46):
- Electromagnetic fields and wave phenomena do not collide mechanically.
    - Reserve the term `tabrakan` strictly for radio packet / transmission collisions (`tabrakan sinyal/paket radio`) or mechanical physical impacts.
    - For wave phenomena and electromagnetic field interactions, use physically precise terminology: `interaksi medan elektromagnetik`, `kopling medan dekat`, or `interferensi gelombang`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:271 (item 56) -->

<a id="terminology-direct-technical-headings-pola-48"></a>

Direct Technical Headings (Pola 48):
- When titling technical methodologies, testing paradigms, or industry-standard frameworks in subchapter/section headings, use the concise, recognized standard term directly (italicized for foreign terms, e.g. `### 2.6.1. *Black Box Testing*` and `#### 1. Prosedur *Black Box Testing*`), rather than verbose hybrid composite headings (such as `### 2.6.1. Pengujian Fungsional Sistem (*Black Box Testing*)` or `#### 1. Prosedur Pengujian Fungsional dan Integrasi Sistem (Black-Box Testing)`).
    - Ensure foreign terms are properly italicized to maintain full compliance with ITK academic typography guidelines.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:280 (item 58) -->

<a id="terminology-substring-collision-avoidance-for-banned-vocabulary-pola-50"></a>

Substring Collision Avoidance for Banned Vocabulary (Pola 50):
- Beware of substring collisions where a prohibited term (e.g., `basis data`) is embedded inside a legitimate Indonesian word (e.g., `berbasis data`).
    - Actively avoid writing the sequence `basis data` in any form; substitute with precise academic alternatives such as `berdasarkan pengukuran fisik di lapangan`, `berdasarkan data observasi`, or `berorientasi data`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:290 (item 60) -->

<a id="terminology-purging-armada-in-workshop-context-pola-51"></a>

Purging "Armada" in Workshop Context (Pola 51):
- Do not use the word `armada` (which carries mass-transport or military fleet connotations) to describe material handling vehicles in a workshop setting. Use `unit *forklift*`, `*forklift*`, or `pergerakan *forklift*`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:294 (item 61) -->

<a id="terminology-permitting-standard-foreign-technical-terms-pola-52"></a>

Permitting Standard Foreign Technical Terms (Pola 52):
- Standard foreign technical terms such as `*sliding window*` and `*Log-Distance Path Loss* (LDPL)` should be used directly in italics without forcing awkward or rigid literal translations.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:297 (item 62) -->

<a id="terminology-aoa-terminology-avoidance-physical-precision-pola-57"></a>

AoA Terminology Avoidance & Physical Precision (Pola 57):
- Strictly avoid using ambiguous angle phrases such as `sudut datang sinyal` or `sudut kedatangan sinyal` in manuscript narrative, as they create confusion with Angle of Arrival (AoA) localization techniques that require phased antenna arrays.
    - Substitute with physically precise terms: `orientasi fisik antena *tag*` (for swinging tag carriers) and `keragaman spasial arah cakupan antena (*spatial diversity*)` (for geometric antenna placement).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:311 (item 67) -->

<a id="terminology-metaphorical-term-sarat-avoidance-natural-narrative-phrasing-pola-58"></a>

Metaphorical Term "Sarat" Avoidance & Natural Narrative Phrasing (Pola 58):
- Strictly avoid the literary/metaphorical adjective `sarat` (e.g., `sarat dengan fluktuasi sinyal`, `sarat gangguan sinyal`, `sarat pantulan`). Substitute with objective, measured engineering expressions: `memiliki fluktuasi tinggi akibat`, `dengan tingkat gangguan sinyal tinggi`, `dengan intensitas gangguan sinyal yang tinggi`, or `memiliki banyak pantulan`.
    - Strictly avoid embedding redundant mechanical explanations into long, nested parenthetical clauses (such as `(*20% truncated mean* dengan mengeliminasi 20% nilai teratas dan 20% nilai terbawah serta menyisakan 60% sampel tengah)`). Formulate such algorithmic mechanics into elegant, free-flowing standalone narrative sentences.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:315 (item 68) -->

<a id="terminology-jargon-metaphor-elimination-operational-threshold-modesty-pola-59"></a>

Jargon & Metaphor Elimination & Operational Threshold Modesty (Pola 59):
- Strictly eliminate medical/specialist jargon `oklusi` in favor of natural accessible terms: `terhalang sementara`, `halangan fisik sementara`, `sinyal terhalang sementara`, or `halangan fisik logam`.
    - Strictly eliminate `usang` in status management descriptions in favor of `retensi koordinat` or `perkiraan batas toleransi penahanan posisi`.
    - Strictly eliminate loanword `temporer` in favor of standard Indonesian `sementara` or `untuk sementara waktu`.
    - Strictly eliminate abstract `domain kerja` in favor of concrete `rentang batas fisik area kerja efektif bersih`.
    - Strictly eliminate literal `jendela berjalan` in favor of standard technical `interval *sliding window*` or `interval waktu observasi`.
    - Strictly eliminate `estimasi sintetik`, `koordinat semu`, and `posisi semu` in favor of `perhitungan koordinat baru dengan data yang tidak lengkap guna menghindari lonjakan galat posisi`.
    - Strictly eliminate `sorotan utama berkas antena` in favor of `area pancaran utama antena` or `cakupan radiasi terarah`.
    - Academic Modesty for Operational Thresholds: Numerical parameters (such as $\Delta t = 2 - 3\text{ detik}$, $\alpha = 20\%$, $30\text{ detik}$ retention, and $120\text{ detik}$ timeout) must always be framed as preliminary design estimates subject to empirical evaluation and adjustment during field trials.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:319 (item 69) -->

<a id="terminology-natural-technical-indonesian-diction-vs-awkward-literal-calques-pola-67"></a>

Natural Technical Indonesian Diction vs. Awkward Literal Calques (Pola 67):
- **Calque Elimination Invariant**: Strictly purge literal, stiff translations (*calques*) of English RFID and network protocol literature into Indonesian.
    - **Interrogation**: Replace `interogasi` / `sinyal interogasi` with natural operational terms: `sinyal radio pemindai`, `sinyal radio dari antena *reader*`, or `sinyal pancaran dari antena *reader*`.
    - **Physical Interaction**: Drop redundant philosophical/physical markers like `fisis` or `fisik` when context is self-evident (e.g., `Interaksi antara gelombang radio...`, not `Interaksi fisis antara...`).
    - **Beam & Workspace**: Avoid optical terms like `berkas` and workshop-level terms like `ruang kerja` when referring to small load platforms: use `gelombang radio berpolarisasi melingkar (RHCP) yang mencakup seluruh area palet berdimensi $1{,}0\text{ m} \times 1{,}0\text{ m}$`.
    - **Frame**: In Gen2 DFSA protocol exposition, replace literal `bingkai (frame)` with operational time-slot allocation: `alokasi *slot* waktu` / `jumlah *slot* waktu`.
    - **Inventoried Flag**: Replace literal `status bendera` or `bendera inventarisasi` with formal technical state: `status inventarisasi ($A \to B$)`.
    - **Protocol Rounds / Contention**: Replace sports/competition metaphor `bersaing pada putaran` with protocol operational terminology: `merespons pada siklus pembacaan berikutnya`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:368 (item 77) -->

<a id="terminology-natural-academic-engineering-prose-connotation-hygiene-pola-68"></a>

Natural Academic Engineering Prose & Connotation Hygiene (Pola 68):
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

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:377 (item 78) -->

<a id="terminology-shop-floor-spatial-diction"></a>

Shop-Floor Spatial Diction: Preferring "Area" over "Lantai" (Pola 84):
- Prefer natural spatial terms `area kerja`, `area produksi`, or `area pre-machining` rather than literal calques like `lantai produksi`. Strictly purge `lantai produksi` from manuscript prose.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:418 (item 84) -->

<a id="terminology-de-escalation-of-network-data-jargon-pola-85"></a>

De-Escalation of Network & Data Jargon (Pola 85):
- Replace `ingress` in narrative and Mermaid diagram labels with `penerimaan telemetri` / `layanan penerima telemetri`.
    - Replace `paket telemetri` with `data telemetri` or `pesan telemetri`.
    - Replace `populasi pengujian` with `kumpulan titik pengujian`.
    - Replace `lapangan bergerak` with `perangkat bergerak` or `perangkat genggam`.
    - Replace `ground truth` with `acuan aktual`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:421 (item 85) -->

<a id="terminology-direct-standard-technical-terms-calque-purge-pola-87"></a>

Direct Standard Technical Terms & Calque Purge (Pola 87):
- Adopt established international technical terms directly in italics, such as `*tag quieting*`, `*sliding window*`, and `*modulated backscatter*`.
- Strictly prohibit stiff literal translations followed by redundant English parentheses, such as `peredaman respons *tag* (*tag quieting*)` or `dibungkam sementara`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:432 (item 87) -->

<a id="terminology-paper-specific-benchmark-scenario-label-purge-pola-88"></a>

Paper-Specific Benchmark/Scenario Label Purge (Pola 88):
- In Subchapter 2.1 and theoretical reviews, prohibit internal test-scenario labels or environment codes from third-party papers without standalone definitions in this manuscript, such as `(*Environment B*)`, `Environment A`, `Scenario 1`, or `Room 302`.
- Replace them with substantive physical-environment descriptions, such as `fasilitas industri manufaktur berdensitas logam tinggi`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:436 (item 88) -->

<a id="terminology-micro-parameter-protocol-state-de-complexification-pola-89"></a>

Micro-Parameter & Protocol State De-complexification (Pola 89):
- In literature tables, general narrative, and macro procedures, avoid internal protocol micro-parameters or state-machine transitions, such as `Sesi S1`, `Sesi $S_1$`, `parameter awal $Q = 5$`, `transisi status inventarisasi $A \to B$`, or `slot waktu`.
- Focus on functional principles and system effects, such as `mekanisme *tag quieting* guna mencegah tabrakan sinyal radio dan kejenuhan kanal komunikasi`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:440 (item 89) -->

<a id="terminology-part-lifecycle-vs-facility-area-diction-invariant-pola-99"></a>

Part Lifecycle vs Facility Area Diction Invariant (Pola 99):
- Differentiate clearly between the physical facility area name (`area *pre-machining*` / `area kerja`) and the part manufacturing lifecycle.
    - Strictly prohibit using "prapemesinan" to describe the part lifecycle (e.g. purge `tahapan prapemesinan *part* telah selesai`); enforce neutral workspace completion phrasing (`saat pemrosesan *part* di area kerja telah selesai` or `saat *part* telah menyelesaikan tahapan pengerjaan di area kerja`).
    - Purge transactional ERP/MES database terms like `pemutusan asosiasi`, `surat perintah kerja`, and `status selesai (*finish*)` in favor of functional lifecycle descriptions (`penonaktifan status penautan secara otomatis oleh *server* saat pemrosesan *part* di area kerja telah selesai`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:484 (item 99) -->

<a id="terminology-enterprise-benchmark-contract-label-purge-pola-100-2de11ab"></a>

Enterprise Benchmark & Contract Label Purge (Pola 100):
- Enterprise internal contract names and profile codes originating from `kra-traceability-workspace` (such as `Profile A` for HTTP REST inference) have no standalone definition in the TA proposal and are strictly prohibited from leaking into manuscript prose.
     - Express them substantively and definitively as `spesifikasi kontrak inferensi spasial deterministik` or `antarmuka HTTP REST pada *endpoint* inferensi koordinat spasial`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:489 (item 100) -->

<a id="terminology-naturalized-spatial-bounds-diction-pola-101-d7added"></a>

Naturalized Spatial Bounds Diction (Pola 101):
- Rejecting out-of-bounds coordinate estimates outside the physical net working area ($13{,}00\text{ m} \times 7{,}00\text{ m}$) must avoid awkward calques and literal translations using "semu" (strictly purge `pemotongan nilai semu` and `tanpa menerapkan pemotongan nilai semu ke batas tepi`).
     - Standardize on natural engineering prose: `tanpa memaksakan proyeksi koordinat ke batas area kerja`, `tanpa memproyeksikan koordinat secara paksa ke garis batas`, or `tanpa memaksakan proyeksi koordinat ke batas perimeter`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:493 (item 101) -->

<a id="terminology-rfid-theory-micro-parameter-pruning-pola-102-bcf26ad"></a>

RFID Theory Micro-Parameter Pruning (Pola 102):
- In foundational theory (Subchapter 2.2), strictly prune micro-parameters and theoretical micro-loss formulas unmeasured by the system (such as polarization mismatch factor $p_m = 0{,}5$, theoretical attenuation constants $\approx 3\text{ dB}$, fine-grained coaxial cable attenuation rate calculations $0{,}55\text{ dB/m}$, $2{,}75\text{ dB}$, EIRP $32\text{ dBm}$, and protocol state transitions `State A ke State B`).
     - Express foundational principles through macroscopic physical phenomena and functional mechanisms (`keberhasilan pembacaan`, `ditransisikan status inventarisasinya sehingga tidak lagi merespons pada putaran pembacaan berikutnya dalam siklus inventarisasi yang sama`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:497 (item 102) -->

<a id="terminology-multi-tag-density-concurrency-diction-pola-103-2aab14a"></a>

Multi-Tag Density & Concurrency Diction (Pola 103):
- When describing dense pallet arrangements, prefer `penataan muatan palet yang padat` over `rapat`.
     - Avoid `simultan` when describing simultaneous part presence or matrix computation in narrative Indonesian; enforce `sekaligus dalam satu zona penginderaan` for tag density and `diselesaikan menggunakan formulasi matriks tertutup LLS` for spatial solving.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:501 (item 103) -->

<a id="terminology-metallic-part-machinery-facility-diction-pola-104-6dec3cd"></a>

Metallic Part & Machinery Facility Diction (Pola 104):
- Enforce `*part* logam` over `*part* baja` when describing tracked workpieces to reflect the multi-alloy industrial context and RF metal interaction.
     - Enforce `Gedung *Machining*` (italicized foreign loan) over translated `Gedung Pemesinan` to match official facility nomenclature and system architecture.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:505 (item 104) -->

<a id="terminology-rf-attenuation-vs-decay-tonnage-purge-pola-105-9c1cf66"></a>

RF Attenuation vs Decay & Tonnage Purge (Pola 105):
- Enforce `pelemahan daya sinyal radio` over `peluruhan` when describing path loss in Log-Distance Path Loss models, perfectly aligning with `parameter eksponen pelemahan lintasan`.
     - Strictly purge `tonase` in favor of formal academic terms: `berbobot sangat berat` or `bermassa besar`.
     - Streamline optical identification comparison examples to `seperti kode QR`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:509 (item 105) -->

<a id="terminology-spatial-reference-terminology-tone-pola-106"></a>

Spatial Reference Terminology & Tone (Pola 106):
- Reader antenna reference positions are canonically termed `titik acuan` (strictly purging `simpul acuan`) and declared explicitly (`titik acuan penginderaan ditetapkan secara eksplisit pada 3 unit antena panel Chainway Ant-RC05...`), eliminating exclusionary tone (`secara eksklusif`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:514 (item 106) -->

<a id="terminology-proprietary-data-presentation-diction-pola-107-5744831"></a>

Proprietary Data Presentation Diction (Pola 107):
- Internal manufacturing operational metrics that are not disclosed must be stated as not presented (`tidak disajikan dalam penelitian ini`), strictly purging the ethically loaded term `tidak difabrikasi`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:517 (item 107) -->

<a id="terminology-physical-hardware-presentation-diction-pola-108"></a>

Physical Hardware Presentation Diction (Pola 108):
- Physical hardware components, chassis, and antenna photographs (Gambar 2.2 Chainway URA4 and Gambar 2.3 Chainway Ant-RC05) are presented using direct natural Indonesian verbs: `diperlihatkan pada Gambar` (replacing decorative `diilustrasikan`), reserving `diilustrasikan` or `dimodelkan` strictly for conceptual diagrams.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:520 (item 108) -->






<a id="terminology-testing-diction-naturalization-physical-part-academic-clarity-pola-121-cfc3500"></a>

Testing Diction Naturalization & Physical Part Academic Clarity (Pola 121):
- Prohibit `spesimen` for industrial RFID test objects. Use `unit *part-associated tag carrier* uji` or `perangkat *tag carrier* uji`.
- Prohibit `konvergensi` for spatial position responsiveness. Use `respons pembaruan posisi` or `kecepatan respons sistem setelah *part* berhenti`.
- Describe sample collection naturally without ungrounded magic numbers, for example `perekaman pembacaan RSSI secara berulang dalam tiga sesi pengukuran independen untuk memperoleh data yang representatif`.
- Use `QR code Work Order` instead of `kode batang` or `barcode Work Order`, matching physical salvage stickers.
- Prohibit `ketinggian elevasi`. Use `ketinggian`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:564 (item 121) -->

<a id="terminology-using-prohibited-english-terms-open-bay-engineering-constraints-overhead-gantry-crane-mutua"></a>

Using prohibited English terms (`open bay`, `engineering constraints`, `overhead gantry crane`, `mutual coupling`, `CURRENT`, `STALE`, `UNOBSERVED`, `long-tailed`) in Indonesian manuscript prose, tables, or diagrams, using prohibited rigid, informal, metaphorical, sensational, or awkward calque terms (`penapisan`, `menggelembungkan`, `mendistorsi`, `terdistorsi`, `distorsi`, `pipa pemrosesan spasial`, `sasis`, `bodi`, `radome`, `rumah pelindung`, `lingkaran konsentris`, `lingkaran jarak`, `interogasi`, `gelombang interogasi`, `fisis`, `berkas`, `ruang kerja palet`, `bingkai`, `status bendera`, `bersaing pada putaran`, `bujur sangkar`, `residu`, `melayani`, `monostatik`, `pangkat empat`, `rintangan`, `pergeseran fase gelombang`, `tonase`, `peluruhan`, `energi galat`), translating the Machining Building as `Gedung Pemesinan` (enforce `Gedung *Machining*`), restricting workpiece descriptions to `*part* baja` (enforce `*part* logam`), using formulaic listing patterns with parenthetical glosses for location statuses (such as `"tiga kondisi: status terkini (*posisi aktif*)..."`), bolding `*part-associated tag carrier*`, using arbitrary fractional wavelength formulas ($\frac{\lambda}{8}$) or unmeasured wave/phase micro-formulas ($\lambda = \frac{c}{f}$ and $\Delta \phi_i = \frac{2\pi (d_i - d)}{\lambda}$), using fabricated or modified mathematical formulas (such as custom repeatability formula `$s_{\mathrm{rep}}$` in Bab 2 or Bab 3), over-specifying mechanical minutiae or awkward jargon for tag carriers or hardware mounting (`laminated hang-tag`, `chamfered corners`, `metal eyelet / mata ayam`, `twist wire / kawat pilin fleksibel`, `dan mekanisme braket penjepit tiang`), or exposing internal operational abbreviations like `(NO/IDEN)` and business rule code tags in proposal text, tables, or figure captions.

<!-- Original locators: AGENTS.md (guardrail 36) -->

<a id="citations"></a>

## Citations

<a id="citations-publication-recency-invariant-2018"></a>

*Publication Recency Invariant (>= 2018)*: All scientific reference sources (reputable international journals, indexed proceedings, official GS1/ISO standards, manufacturer hardware datasheets) must have a publication date of **at least 2018 (range 2018 to 2026)**. Literature published prior to 2018 is strictly prohibited from in-text citations and bibliographies of the proposal and final thesis report.

<!-- Original locators: AGENTS.md:174 -->

<a id="citations-credible-full-access-gold-open-access-citation-invariant"></a>

*Credible Full-Access & Gold Open Access Citation Invariant*: Every scientific and theoretical claim must include a Harvard-style citation from a reputable journal or conference with **100% Gold Open Access** status (legally accessible full HTML/PDF directly from publisher platforms without institutional subscriptions or paywalls) or official technical standards (GS1, ISO/IEC) and official manufacturer datasheets. Citing literature locked behind commercial paywalls (such as closed IEEE Xplore articles) is strictly prohibited. Every citation must specify precise page or section locators (e.g., `Stefanoni et al., 2025, p. 7`) and active DOI/URLs in the bibliography.

<!-- Original locators: AGENTS.md:176 -->

<a id="citations-visual-mathematical-evidence-preference"></a>

*Visual & Mathematical Evidence Preference*: When selecting and citing reference literature to support an assertion or theoretical claim, prioritize sources that explain the assertion through diagrams, figures, system architectures, or explicit mathematical formulations rather than purely textual claims.

<!-- Original locators: AGENTS.md:178 -->

<a id="citations-single-source-citation-invariant"></a>

*Single-Source Citation Invariant*: For every statement, assertion, theoretical claim, parameter definition, or adapted figure/table caption in the thesis proposal and report, cite **exactly 1 primary reference source**. Combining multiple references with semicolons (e.g., `(Sumber A; Sumber B)`) is strictly prohibited;

<!-- Original locators: AGENTS.md:179 -->

<a id="citations-select-the-single-most-authoritative-visual-or-formula-substantiated-source"></a>

select the single most authoritative, visual, or formula-substantiated source.

<!-- Original locators: AGENTS.md:179 -->

<a id="citations-citation-storage-invariant-reference-citation"></a>

*Citation Storage Invariant (`reference/citation/`)*: Every cited reference in the thesis manuscript must have a dedicated directory under `reference/citation/<kebab-case-citation>/` formatted in kebab-case based on the ITK Harvard citation style (e.g., `stefanoni-dkk-2025`, `ahmed-dan-quanyuan-2019`, `chainway-ura4-datasheet-2026`). Inside each directory, the archival source file (open-access PDF / official standard / datasheet) and a structured Markdown metadata representation file must be stored.

<!-- Original locators: AGENTS.md:180 -->

<a id="citations-bi-directional-citation-parity-invariant"></a>

*Bi-Directional Citation Parity Invariant*: Every in-text citation in the proposal/thesis manuscript must have a corresponding bibliographic entry in `DAFTAR_PUSTAKA.md`, and every entry in `DAFTAR_PUSTAKA.md` must be actively cited in the manuscript text (zero orphaned references). Archival literature not currently cited may reside in `reference/citation/` for broader research context, but must not be listed in the proposal bibliography.

<!-- Original locators: AGENTS.md:181 -->

<a id="citations-all-in-text-citations-must-cite-100-gold-open-access-sources-ge-2018-registered-under-refere"></a>

All in-text citations must cite 100% Gold Open Access sources ($\ge 2018$) registered under `reference/citation/<kebab-case-key>/` with exact page/section locators inside parentheses: `(Author et al., Year, p. X)` or `Penulis dkk. (Tahun, p. X)`

<!-- Original locators: proposal/AGENTS.md:30 -->

<a id="citations-single-source-citation-invariant-0dfe5ed"></a>

Single-Source Citation Invariant: Every statement, assertion, theoretical claim, parameter definition, or adapted figure/table caption must cite exactly 1 primary reference source;

<!-- Original locators: proposal/AGENTS.md:31 -->

<a id="citations-combining-multiple-citations-with-semicolons-e-g-sumber-a-sumber-b-is-strictly-prohibited"></a>

combining multiple citations with semicolons (e.g. `(Sumber A; Sumber B)`) is strictly prohibited

<!-- Original locators: proposal/AGENTS.md:31 -->

<a id="citations-visual-mathematical-evidence-preference-56f0d8e"></a>

Visual & Mathematical Evidence Preference: Prioritize literature that substantiates claims through figures, diagrams, system architectures, or mathematical formulations over purely textual claims

<!-- Original locators: proposal/AGENTS.md:32 -->

<a id="citations-visual-mathematical-evidence-substantiation-preference"></a>

Visual & Mathematical Evidence Substantiation Preference:
When citing reference sources to support theoretical assertions, prioritize references that substantiate claims through figures, diagrams, system architectures, or mathematical formulations over purely textual claims.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:52 (item 4) -->

<a id="citations-single-source-citation-invariant-e267ca8"></a>

Single-Source Citation Invariant:
Every statement, assertion, theoretical claim, parameter definition, or adapted figure/table caption must cite **exactly 1 primary reference source**. Combining multiple references with semicolons (e.g., `(Sumber A; Sumber B)`) is strictly prohibited; select the single most authoritative, visual, or formula-substantiated source.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:61 (item 7) -->

<a id="citations-running-sentence-citation-diction-pola-10"></a>

Running-Sentence Citation Diction (Pola 10):
When a formal standard or author title forms the grammatical subject of the sentence, cite only the publication year and page locators inside parentheses (e.g., `GS1 EPC... (2024, pp. 21–25)` rather than repeating full organization title inside the citation parentheses).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:100 (item 20) -->

<a id="citations-rfid-spectrum-taxonomy-citation-grounding-pola-15"></a>

RFID Spectrum Taxonomy Citation Grounding (Pola 15):
Support the four-band RFID operating frequency taxonomy (LF 125–134 kHz, HF 13.56 MHz, UHF 860–960 MHz, and microwave 2.45 GHz and 5.8 GHz) with an explicit, valid single citation to `(Costa dkk., 2021, p. 25)` (*Table 8*).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:115 (item 25) -->

<a id="citations-theoretical-claim-citation-grounding-engineering-intent-tone-pola-56"></a>

Theoretical Claim Citation Grounding & Engineering Intent Tone (Pola 56):
- Every theoretical, mathematical, or comparative algorithmic claim (such as computational complexity, determinism, or convergence properties of closed-form Linear Least Squares vs iterative optimization) must be explicitly grounded with authoritative primary literature citations (e.g., Stefanoni dkk., 2025, pp. 5–8).
    - Avoid leaving comparative algorithmic advantages as bare, ungrounded assertions that read like speculative author claims.
    - Pair theoretical grounding with *engineering intent tone* (stating the design purpose and anticipated operational performance rather than asserting unverified absolute superiority before empirical testing).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:306 (item 66) -->

<a id="citations-scientific-citation-semantic-grounding-honest-design-boundary-specification-pola-66"></a>

Scientific Citation Semantic Grounding & Honest Design Boundary Specification (Pola 66):
- **Strict Semantic Attribution Invariant**: Never attribute algorithms, quantitative trimming parameters, or comparative performance claims to published literature unless the cited source explicitly describes, measures, or formulates them.
    - **Provisional System Design Parameter Separation**: Transparently demarcate researcher-designed system parameters (such as a 20% truncated mean filter on both tails, sliding window durations, and spatial retention timeouts) as *parameter perancangan awal yang dihipotesiskan oleh peneliti* to be empirically evaluated, rather than falsely attributing them to literature that studied different methods (e.g. curve fitting or Kalman filters).
    - **Closed-Form Matrix Derivations**: Ground circle subtraction, quadratic-term elimination, and the two-dimensional matrix system in Jo and Kim (2018, p. 5). When expressing the full-rank square-system inverse as $\hat{\mathbf{p}} = (\mathbf{A}^T\mathbf{A})^{-1}\mathbf{A}^T\mathbf{b}$, identify it as the algebraically equivalent LLS form and state the entries of $\mathbf{A}$ and $\mathbf{b}$ explicitly. Cannizzaro et al. (2020, p. 6) may support the adapted three-circle illustration but must not be cited as the source of the general LLS matrix equation.
    - **Source-Specific Formula Boundaries**: Attribute the alpha-trimmed mean formula and ceiling-based trimming count to Iannizzotto et al. (2022, p. 10). Attribute the passive UHF RFID LDPL equation, its algebraically correct distance inversion, and the distance-circle relation to Pereira (2025, p. 14). Treat the trimming proportion, time-window duration, minimum sample count, geometric threshold, and status timeouts as researcher-defined provisional parameters.
    - **Linear Algebraic vs Geometric Range Residual Distinction**: For square non-singular systems (e.g. $2 \times 2$ for 3 anchors), acknowledge that algebraic residual $\|\mathbf{A}\hat{\mathbf{p}} - \mathbf{b}\| = 0$ is trivially zero; validate spatial physical consistency strictly via the non-linear geometric range residual $\epsilon_{geom} = \sum (\sqrt{(\hat{x}-x_i)^2+(\hat{y}-y_i)^2} - \hat{d}_i)^2$ (Stefanoni et al., 2025).
    - **Terminology Precision in Geometry**: Strictly prohibit using `lingkaran konsentris` when describing distance circles centered at distinct perimeter reader antennas (enforce `tiga lingkaran jarak` / `lingkaran jarak`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:360 (item 76) -->

<a id="citations-dual-attribution-1-image-to-1-source-leeds-harvard-ai-image-referencing-pola-110"></a>

Dual Attribution & 1-Image-to-1-Source Leeds Harvard AI Image Referencing (Pola 110):
- Visual assets generated with generative AI assistance in Chapter 3 (Gambar 3.2 Diagram Arsitektur Sistem, Gambar 3.3 Diagram Tata Letak Penempatan Tiga Antena) adhere strictly to the University of Leeds Harvard standard for AI-generated images (`library.leeds.ac.uk/referencing-examples/9/leeds-harvard/110/image`):
       - **1-Image-to-1-Source Mapping**: Each AI image has exactly 1 dedicated entry in `DAFTAR_PUSTAKA.md`.
       - **Year Suffix Disambiguation**: Multiple images by the same corporate author in the same year use lowercase alphabetical suffixes (`OpenAI GPT Sol 5.6, 2026a` and `OpenAI GPT Sol 5.6, 2026b`).
       - **Dual Attribution**: Narrative text explicitly notes conceptual modeling with AI assistance under the author's scientific responsibility and technical control, while captions cite `(OpenAI GPT Sol 5.6, Year[suffix])`.
       - **Linter Compatibility**: Regex patterns in automated checking scripts must match `(20\d\d[a-z]?|19\d\d[a-z]?)` for both parenthetical and narrative in-text citations as well as bibliography lead matches.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:526 (item 110) -->

<a id="citations-citing-reference-literature-published-prior-to-2018-all-cited-literature-must-satisfy-the-publ"></a>

Citing reference literature published prior to 2018 (all cited literature must satisfy the publication recency threshold of 2018 or later / 2018–2026 range).

<!-- Original locators: AGENTS.md (guardrail 28) -->

<a id="citations-citing-referencing-or-including-literature-behind-a-paywall-or-subscription-gate-such-as-non"></a>

Citing, referencing, or including literature behind a paywall or subscription gate (such as non-Open Access IEEE Xplore, closed Elsevier/ScienceDirect, closed SpringerLink, etc.). All scientific and technical literature must be 100% Gold Open Access (Creative Commons / CC-BY licensed or equivalent, freely and legally downloadable in full HTML/PDF without requiring institutional logins or payment).

<!-- Original locators: AGENTS.md (guardrail 30) -->

<a id="mathematics"></a>

## Mathematics

<a id="mathematics-authentic-mathematical-source-fidelity-invariant"></a>

Authentic Mathematical Source Fidelity Invariant: Mathematical formulations cited from peer-reviewed literature must preserve their authentic structure, variables, cost functions, and physical units verbatim without synthesizing ad-hoc wrappers (such as arbitrarily adding square roots or sample division to turn a square-meter cost function into an ungrounded distance metric) unless explicitly defined in the cited source. Operational gating thresholds must evaluate the authentic formulation directly (e.g. $f(x, y) \le \epsilon_{\max}$).

<!-- Original locators: AGENTS.md:163; proposal/AGENTS.md:72 -->

<a id="mathematics-testing-diction-verification-standards-invariant-pola-119"></a>

Testing Diction & Verification Standards Invariant (Pola 119): Enforce rigorous academic software engineering diction in testing subchapters (Subchapters 2.6 and 3.3.3): (1) strictly prohibit translating "without knowledge of internal structure" as `tanpa menggunakan pengetahuan mengenai struktur internalnya` (enforce `tanpa memeriksa struktur internal kode program maupun perangkat keras di dalamnya`);

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-2-strictly-prohibit-menurut-waktu-yang-bersesuaian-awkward-keselarasan-stempel-waktu-and-re"></a>

(2) strictly prohibit `menurut waktu yang bersesuaian`, awkward `keselarasan stempel waktu`, and redundant parentheticals `stempel waktu (*timestamp*)` (enforce `pada *timestamp* yang sama`);

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-3-strictly-prohibit-awkward-interface-clause-status-tampil-pada-antarmuka-enforce-visualisas"></a>

(3) strictly prohibit awkward interface clause `status tampil pada antarmuka` (enforce `visualisasi koordinat dan status keteramatan *part* pada antarmuka dasbor pemantauan`);

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-4-strictly-prohibit-ambiguous-pembaruan-antarmuka-enforce-pembaruan-tampilan-posisi-pada-das"></a>

(4) strictly prohibit ambiguous `pembaruan antarmuka` (enforce `pembaruan tampilan posisi pada dasbor pemantauan`);

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-5-avoid-repetitive-literal-calque-kasus-uji-enforce-skenario-pengujian-or-direct-italicized"></a>

(5) avoid repetitive literal calque `kasus uji` (enforce `skenario pengujian` or direct italicized `*test case*`);

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-6-strictly-prohibit-console-log-status-100-persen-pass-enforce-kriteria-kelulusan-100"></a>

(6) strictly prohibit console log status `100 persen *PASS*` (enforce `kriteria kelulusan 100%`);

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-7-strictly-prohibit-ambiguous-persyaratan-sistem-enforce-spesifikasi-kebutuhan-fungsional-si"></a>

(7) strictly prohibit ambiguous `persyaratan sistem` (enforce `spesifikasi kebutuhan fungsional sistem`);

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-8-strictly-prohibit-energi-galat-enforce-besaran-galat-secara-menyeluruh-dengan-memberikan-b"></a>

(8) strictly prohibit `energi galat` (enforce `besaran galat secara menyeluruh dengan memberikan bobot penalti yang lebih besar`);

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-9-strictly-prohibit-raw-english-jargon-long-tailed-enforce-menunjukkan-pengaruh-keberadaan-n"></a>

(9) strictly prohibit raw English jargon `long-tailed` (enforce `menunjukkan pengaruh keberadaan nilai ekstrem`);

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-and-10-strictly-prohibit-modifying-or-creating-mathematical-formulas-that-are-not-explicitly"></a>

and (10) strictly prohibit modifying or creating mathematical formulas that are not explicitly present in the cited source per Authentic Mathematical Source Fidelity Invariant (formulate repeatability precision evaluation purely through narrative standard deviation around sample centroid citing Schyga dkk., 2022, p. 20; display equations in Bab 2 are strictly (2.1) to (2.9) with zero fabricated or modified equations).

<!-- Original locators: AGENTS.md:164; proposal/AGENTS.md:73 -->

<a id="mathematics-zero-ascii-control-characters-invariant"></a>

*Zero ASCII Control Characters Invariant*: Never introduce invisible ASCII control characters (`ord(c) < 32` except newline and carriage return) in LaTeX equations or Markdown text.

<!-- Original locators: AGENTS.md:184 -->


<a id="mathematics-unmeasured-wave-parameter-hygiene-direct-engineering-impact-explanation-pola-69"></a>

Unmeasured Wave Parameter Hygiene & Direct Engineering Impact Explanation (Pola 69):
- **Unmeasured Physical Parameter Rule**: When a sensing system does not measure a specific wave property (such as carrier phase $\phi$, angle of arrival $\theta$, or actual hopping frequency), strictly avoid displaying theoretical micro-formulas for those parameters (such as $\lambda = \frac{c}{f}$ or $\Delta\phi_i = \frac{2\pi(d_i - d)}{\lambda}$). Such formulas do not contribute to computational architecture and invite dangerous examiner traps during defense.
    - **Direct Engineering Impact Formulation**: Connect wave interference phenomena directly to the observable variable measured by the hardware (RSSI):
      - Constructive wave combination $\to$ artificial increase in received signal power (`meningkatkan daya sinyal terima secara semu`).
      - Destructive wave combination $\to$ sharp/extreme drop in received signal power (`menurunkan daya sinyal terima secara ekstrem` or `secara tajam`).
    - **Mathematical Proportionality**: In engineering methodology writing, present linear algebra systems directly in standard matrix form $\mathbf{A}\mathbf{p} = \mathbf{b}$ and cite primary literature derivations; avoid pedestrian step-by-step quadratic algebra elimination and omit unnecessary 3D slant-range elevation derivations when reader antennas are mounted at uniform elevation.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:392 (item 79) -->


<a id="mathematics-enclose-inline-formulas-in-and-display-equations-in"></a>

Enclose inline formulas in `$ ... $` and display equations in `$$ ... $$`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:595 -->

<a id="mathematics-zero-ascii-control-characters"></a>

**Zero ASCII Control Characters**: Never allow invisible ASCII control characters (`ord(c) < 32` except `\n` and `\r`) in LaTeX or markdown text, as they corrupt linters and markdown parsers.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:596 -->

<a id="mathematics-use-commas-as-indonesian-decimal-separators-in-regular-text-where-appropriate-but-maintain-cle"></a>

Use commas as Indonesian decimal separators in regular text where appropriate, but maintain clean standard LaTeX notation (e.g., `13{,}00\text{ m}`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:597 -->

<a id="mathematics-vectors-and-matrices-must-use-bold-notation-e-g-mathbf-p-x-y-t-mathbf-a-mathbf-p-m"></a>

Vectors and matrices must use bold notation (e.g., $\mathbf{p} = [x, y]^T$, $\mathbf{A}\mathbf{p} = \mathbf{b}$).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:598 -->


<a id="mathematics-authentic-mathematical-source-fidelity"></a>

**Authentic Mathematical Source Fidelity**: Formulations cited from peer-reviewed literature must preserve their authentic structure, variables, cost functions, and physical units verbatim without synthesizing ad-hoc wrappers (such as arbitrarily adding square roots or sample division to turn a square-meter cost function into an ungrounded distance metric) unless explicitly defined in the cited source. Operational gating thresholds must evaluate the authentic formulation directly (e.g. $f(x, y) \le \epsilon_{\max}$).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:600 -->

<a id="mathematics-testing-diction-verification-standards-pola-119"></a>

**Testing Diction & Verification Standards (Pola 119)**: Enforce rigorous academic software engineering diction in testing subchapters (Subchapter 2.6 and 3.3.3): (1) strictly prohibit translating "without knowledge of internal structure" as `tanpa menggunakan pengetahuan mengenai struktur internalnya` (enforce `tanpa memeriksa struktur internal kode program maupun perangkat keras di dalamnya`); (2) strictly prohibit `menurut waktu yang bersesuaian`, awkward `keselarasan stempel waktu`, and redundant parentheticals `stempel waktu (*timestamp*)` (enforce `pada *timestamp* yang sama`); (3) strictly prohibit awkward interface clause `status tampil pada antarmuka` (enforce `visualisasi koordinat dan status keteramatan *part* pada antarmuka dasbor pemantauan`); (4) strictly prohibit ambiguous `pembaruan antarmuka` (enforce `pembaruan tampilan posisi pada dasbor pemantauan`); (5) avoid repetitive literal calque `kasus uji` (enforce `skenario pengujian` or direct italicized `*test case*`); (6) strictly prohibit console log status `100 persen *PASS*` (enforce `kriteria kelulusan 100%`); (7) strictly prohibit ambiguous `persyaratan sistem` (enforce `spesifikasi kebutuhan fungsional sistem`); (8) strictly prohibit `energi galat` (enforce `besaran galat secara menyeluruh dengan memberikan bobot penalti yang lebih besar`); (9) strictly prohibit raw English jargon `long-tailed` (enforce `menunjukkan pengaruh keberadaan nilai ekstrem`); and (10) strictly prohibit modifying or creating mathematical formulas that are not explicitly present in the cited source per Authentic Mathematical Source Fidelity Invariant (formulate repeatability precision evaluation purely through narrative standard deviation around sample centroid citing Schyga dkk., 2022, p. 20; display equations in Bab 2 are strictly (2.1) to (2.9) with zero fabricated or modified equations).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:601 -->

<a id="mathematics-engineering-contribution-scoping"></a>

**Engineering Contribution Scoping**:

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:602 -->

<a id="mathematics-focus-theoretical-formulations-on-the-engineering-object-and-system-contributions-continuous-2"></a>

Focus theoretical formulations on the engineering object and system contributions (continuous 2D localization, deterministic LDPL trilateration solver using Linear Least Squares / LLS, distance estimation, sliding time-window aggregation with Truncated Mean Filtering, and residual validation gates).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:603 -->

<a id="mathematics-do-not-include-generic-textbook-rf-propagation-formulas-such-as-friis-transmission-or-monostat"></a>

Do NOT include generic textbook RF propagation formulas (such as Friis transmission or monostatic radar equations) or standard protocol flowcharts (such as Gen2 ALOHA Q-algorithm state charts); summarize standard background concepts in concise, fluid narrative prose.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:604 -->

<a id="visuals"></a>

## Visuals

<a id="visuals-gambar-3-2-canonical-title-invariant"></a>

*Gambar 3.2 Canonical Title Invariant*: Standardize the title of Gambar 3.2 strictly to `Diagram Arsitektur Sistem` across `proposal/3.4_Desain.md`, `proposal/DAFTAR_GAMBAR.md`, and all cross-referencing narrative sentences. Verbose formulations like `Diagram Arsitektur Pemrosesan Sistem Lokalisasi (*Input-Process-Output*)` are strictly prohibited.

<a id="visuals-dual-attribution-for-generative-ai-assets"></a>

Dual Attribution for Generative AI Assets: Visual assets generated with generative AI assistance in Chapter 3 (Gambar 3.2 Diagram Arsitektur Sistem, Gambar 3.3 Diagram Tata Letak Penempatan Tiga Antena) adhere strictly to the University of Leeds Harvard standard for AI-generated images (`library.leeds.ac.uk/referencing-examples/9/leeds-harvard/110/image`) with a dedicated 1-image-to-1-source mapping: in-text citations and figure captions cite the corporate author with lowercase alphabetical year suffixes (`OpenAI GPT Sol 5.6, 2026a` for Gambar 3.2 and `OpenAI GPT Sol 5.6, 2026b` for Gambar 3.3), narrative prose explicitly details the conceptual AI modeling under author validation, and the bibliography entries in `DAFTAR_PUSTAKA.md` follow the Leeds Harvard pattern separately: `OpenAI GPT Sol 5.6, 2026a. *AI generated image of distributed system architecture diagram*. [Online]. [Accessed 26 September 2026]. Available from: https://example.invalid/share/6ab75ebb-6a00-83ec-804e-33f036a3eeec.` and `OpenAI GPT Sol 5.6, 2026b. *AI generated image of three-antenna spatial placement layout diagram*. [Online]. [Accessed 26 September 2026]. Available from: https://example.invalid/share/6ab750a5-ba4c-83ec-ad59-3e29a80d01fa.`

<!-- Original locators: AGENTS.md:154; proposal/AGENTS.md:63 -->

<a id="visuals-diagrams-invariant-mermaid-js-mandatory-for-system-engineering"></a>

*Diagrams Invariant (Mermaid.js Mandatory for System Engineering)*: All architecture diagrams, data flows, system topologies, interaction sequences, and operational flowcharts designed for the proposed system across the entire repository (proposal manuscript, thesis report, system design architecture docs, and README files) must be authored using native **Mermaid.js** code blocks (` ```mermaid `). Text-based / ASCII art diagrams, PlantUML, and non-code graphic formats are strictly prohibited. All Mermaid diagrams must adhere to syntax cleanliness rules (no reserved keyword alias collisions, no semicolons, arrow operators, or nested arrows like `<->` or `-->` within sequence diagram message labels, and standard supported diagram types). For foundational or theoretical concepts from scientific literature, use authentic published diagrams rather than custom Mermaid drawings.

<!-- Original locators: AGENTS.md:185 -->

<a id="visuals-literature-derived-authoritative-diagrams-vs-custom-mock-diagram-prohibitions"></a>

*Literature-Derived Authoritative Diagrams vs Custom Mock Diagram Prohibitions*: For foundational and theoretical concepts (such as geometric trilateration circle intersections, sliding time window overlapping areas, and multipath reflections), strictly prohibit fabricating custom mock diagrams or synthetic Mermaid charts;

<!-- Original locators: AGENTS.md:186 -->

<a id="visuals-instead-extract-and-adapt-authoritative-published-diagrams-directly-from-cited-gold-open-acces"></a>

instead, extract and adapt authoritative published diagrams directly from cited Gold Open Access literature (saving as clean PNG in `proposal/images/`) with explicit source citations and in-depth contextual discussion.

<!-- Original locators: AGENTS.md:186 -->

<a id="visuals-proactive-narrative-introduction"></a>

Proactive Narrative Introduction:
Every diagram, flowchart, parameter table, or mathematical equation must be proactively introduced and contextualized in the preceding text before presentation. Never insert visual or tabular elements without narrative setup.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:43 (item 2) -->

<a id="visuals-figure-renumbering-post-deletion-pola-22"></a>

Figure Renumbering Post-Deletion (Pola 22):
When a figure is removed or relocated, immediately renumber all subsequent figures across the chapter (and update all in-text callouts) to maintain a continuous, gap-free numbering sequence (`Gambar 2.1`, `Gambar 2.2`, `Gambar 2.3`, `Gambar 2.4`, etc.).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:145 (item 32) -->

<a id="visuals-literature-derived-authoritative-diagrams-vs-custom-diagram-prohibitions-pola-61"></a>

Literature-Derived Authoritative Diagrams vs. Custom Diagram Prohibitions (Pola 61):
- Never fabricate custom mock diagrams, synthetic drawings, or artificial Mermaid charts for foundational and theoretical concepts (such as geometric trilateration circle intersections, sliding time window overlapping time slices, multipath reflections) when peer-reviewed, authoritative diagrams exist in cited Gold Open Access literature.
    - Extract the authentic diagram directly from the open-access source PDF, save it as a high-resolution clean PNG in `proposal/images/`, reference it with an academic Indonesian caption and explicit citation, and provide deep analytical narrative discussing its operational implications for the proposed system design.
    - Reserve native Mermaid.js blocks strictly for engineering system architecture, telemetry data flows, E2E sequence interactions, and operational flowcharts authored by the researcher.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:333 (item 71) -->

<a id="visuals-hardware-visual-introduction-protection-diction-precision-pola-62"></a>

Hardware Visual Introduction & Protection Diction Precision (Pola 62):
- Proactive figure introductions for hardware components must remain clean and directly introduce the principal visual object (e.g. `Bentuk fisik antena panel Chainway Ant-RC05 diilustrasikan pada Gambar 2.4.`), strictly avoiding premature or clunky mechanical minutiae (such as `dan mekanisme braket penjepit tiang`).
    - Strictly avoid colloquial or automotive terms like `bodi` as well as prohibited `sasis`; express passive cooling and physical construction via precise technical diction such as `struktur paduan aluminium pada perangkat` or `konstruksi paduan aluminium pada perangkat`.
    - Strictly avoid awkward literal translations with duplicate English glosses like `rumah pelindung (*radome*)`; express environmental durability via standard industrial protection concepts such as `tingkat proteksi fisik berstandar IP67` and simple mounting phrases (`dudukan penjepit pada bagian belakang`).
    - Eliminate synthetic literature gap flowcharts that duplicate comprehensive comparative literature tables; transition directly and cohesively from tabular syntheses into system engineering objectives.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:338 (item 72) -->

<a id="visuals-mermaid-js-for-system-engineering"></a>

**Mermaid.js for System Engineering**: All system architecture diagrams, telemetry data flows, interaction sequences, and operational flowcharts designed for the proposed system must be rendered using native Mermaid.js blocks (` ```mermaid `).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:610 -->

<a id="visuals-do-not-use-ascii-text-art-plantuml-or-non-code-graphic-formats"></a>

Do not use ASCII text art, PlantUML, or non-code graphic formats.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:611 -->

<a id="visuals-quote-node-labels-containing-parentheses-brackets-or-math-symbols"></a>

Quote node labels containing parentheses, brackets, or math symbols: `node["Label (Details)"]`.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:612 -->

<a id="visuals-avoid-reserved-keywords-as-node-identifiers-subgraph-end-style-graph"></a>

Avoid reserved keywords as node identifiers (`subgraph`, `end`, `style`, `graph`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:613 -->

<a id="visuals-clean-message-labels-in-sequence-diagrams"></a>

**Clean Message Labels in Sequence Diagrams**: Never use nested arrows (`<->`, `-->`, `<-`, `<--`), comparison operators (`<=`, `>=`), or semicolons (`;`) within message labels (`A->>B: message label`). Use explicit, descriptive prepositions (e.g., `Relasi X terhadap Y`, `X dengan Y`, or `X dan Y`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:614 -->

<a id="visuals-scoping-linter-checks-to-diagram-types"></a>

**Scoping Linter Checks to Diagram Types**: Arrow syntax checks in message labels apply strictly to `sequenceDiagram` blocks after the `:` separator; flowcharts (`flowchart TD`) and state diagrams naturally contain arrows connecting nodes and colons inside node text.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:615 -->

<a id="visuals-authentic-literature-figures-for-theoretical-concepts"></a>

**Authentic Literature Figures for Theoretical Concepts**: For theoretical/foundational concepts (such as geometric trilateration circles and sliding time windows), never fabricate custom drawings; extract authentic figures from cited Gold Open Access literature into `proposal/images/*.png` with precise source citations.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:616 -->

<a id="visuals-generative-scenario-visuals-attribution-clean-captions"></a>

**Generative Scenario Visuals Attribution & Clean Captions**: When an illustrative 3D/isometric scenario is generated using a generative AI model (such as OpenAI GPT 5.6 Sol High) to depict a physical plant layout or signal interaction scenario, attribute the source transparently as `*(Sumber: GPT 5.6 Sol High, 2026)*` rather than claiming it as researcher field documentation (`Dokumentasi Peneliti, 2026`). In captions, avoid clunky double phrasing (such as `Tabrakan Sinyal (*Tag Collision*)`); use direct, standard technical terms (e.g. `Ilustrasi Skenario *Tag Collision* dan Singulasi pada Pembacaan Multi-*Part* di Area Produksi`).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:617 -->

<a id="visuals-using-text-based-ascii-art-diagrams-plantuml-or-non-code-graphic-formats-all-architecture"></a>

Using text-based / ASCII art diagrams, PlantUML, or non-code graphic formats (all architecture, sequence, topology, and workflow diagrams must use native Mermaid.js code blocks ` ```mermaid `).

<!-- Original locators: AGENTS.md (guardrail 31) -->

<a id="visuals-fabricating-custom-mock-diagrams-or-synthetic-mermaid-charts-for-theoretical-concepts-such-as"></a>

Fabricating custom mock diagrams or synthetic Mermaid charts for theoretical concepts (such as trilateration geometry, sliding time window slicing, multipath reflection models) that already have authoritative published diagrams in cited Gold Open Access literature, failing to decompose multi-concept literature visuals into separate standalone figures with dedicated analytical evaluations, failing to maintain sequential gapless figure numbering across all subsequent figures in a chapter (e.g. Chapter 2 maintains exactly 9 figures from Gambar 2.1 to Gambar 2.9), or fabricating synthetic literature gap flowcharts that duplicate comprehensive comparative literature tables; agents must extract and adapt the authentic published figures into `proposal/images/` with proper citations, or transition directly from tabular literature syntheses to system engineering objectives.

<!-- Original locators: AGENTS.md (guardrail 39) -->

<a id="visuals-fabricating-false-research-documentation-claims-for-synthetic-or-ai-generated-scenario-visuals"></a>

Fabricating false research documentation claims for synthetic or AI-generated scenario visuals (such as attributing OpenAI GPT 5.6 Sol High 3D isometric renderings as `Dokumentasi Peneliti, 2026`), or cluttering figure captions with redundant dual-language parentheticals (e.g. `Tabrakan Sinyal (*Tag Collision*)`); agents must attribute generative visuals transparently as `*(Sumber: <AI Model>, <Year>)*` and use direct, professional technical terms in captions (e.g. `Ilustrasi Skenario *Tag Collision* dan Singulasi pada Pembacaan Multi-*Part* di Area Produksi`).

<!-- Original locators: AGENTS.md (guardrail 40) -->

<a id="evidence-status"></a>

## Evidence Status

<a id="evidence-status-system-robustness-framing-consistency-diction"></a>

System Robustness Framing & Consistency Diction: The experimental limitation regarding system performance across part tag density scenarios is formulated and bounded as system robustness (`konsistensi kinerja sistem pada berbagai tingkat kepadatan *tag part*`), evaluated through MAE, RMSE, error dispersion, and inventory read completeness across tiered tag density intervals, distinct from physical wear endurance or network recovery resilience.

<!-- Original locators: AGENTS.md:153; proposal/AGENTS.md:62 -->

<a id="evidence-status-positive-canonical-specification"></a>

Apply the required [repository-wide location terminology clause](AGENTS.md#location-terminology-status-positive-canonical-specification).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:58 (item 6) -->

<a id="evidence-status-academic-modesty-research-expectation-tone-in-proposal-manuscripts-pola-45"></a>

Academic Modesty & Research Expectation Tone in Proposal Manuscripts (Pola 45):
- In proposal manuscripts (Chapters 1–3), strictly avoid using absolute deterministic claim verbs (`menjamin`, `memastikan`, `dapat dipertahankan secara konsisten`) to assert system performance or accuracy prior to empirical evaluation in Chapter 4.
    - Employ measurable research-expectation and engineering-intent phrasing (`diharapkan dapat...`, `dirancang agar...`, `memungkinkan dilakukannya...`, `menjaga...`, `menguji...`).
    - Frame localization robustness, accuracy targets, and filtering stability as intended objectives and experimental hypotheses to be validated through empirical testing protocols.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:266 (item 55) -->

<a id="evidence-status-operational-time-threshold-evidence-boundary-pola-54"></a>

Operational Time-Threshold Evidence Boundary (Pola 54):
- Treat the 30-second retained-status threshold and the 120-second unobserved-status threshold as provisional research parameters requiring field evaluation. These statuses indicate only the absence of sufficient localization evidence and must never be presented as proof that a part is physically obstructed or has exited the Pre-Machining Area.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:303 (item 64) -->

<a id="evidence-status-proposal-expectation-tone-vs-rigid-performance-metric-locking-pola-86"></a>

Proposal Expectation Tone vs. Rigid Performance Metric Locking (Pola 86):
- In proposal chapters, strictly avoid locking rigid pass/fail target percentages ($\ge 98\%$) and absolute latency cutoffs ($< 4\text{ detik}$); frame them as empirical evaluations of protocol completeness and real-time update responsivity.
    - For spatial error, relax rigid pass/fail boundaries (such as $\text{MAE} \le 1{,}5\text{ m}$) into empirical evaluations of proximity to physical pallet dimensions ($\pm 1 \times 1\text{ m}$) within visual Line-of-Sight (Option B).

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:428 (item 86) -->

<a id="evidence-status-system-robustness-framing-consistency-diction-pola-109"></a>

System Robustness Framing & Consistency Diction (Pola 109):
- The experimental limitation regarding system performance across part tag density scenarios is formulated and bounded as system robustness (`konsistensi kinerja sistem pada berbagai tingkat kepadatan *tag part*`), evaluated through MAE, RMSE, error dispersion, and inventory read completeness across tiered tag density intervals, distinct from physical wear endurance or network recovery resilience.

<!-- Original locators: .agents/skills/proposal-drafting-ops/SKILL.md:523 (item 109) -->

<a id="evidence-status-using-absolute-deterministic-claim-verbs-menjamin-memastikan-dapat-dipertahankan-secara-kons"></a>

Using absolute deterministic claim verbs (`menjamin`, `memastikan`, `dapat dipertahankan secara konsisten`) to assert system accuracy or performance before empirical testing in Chapter 4, using physically inaccurate terminology for wave fields (`tabrakan medan magnet`, `tabrakan gelombang`), or premature micro-parameter specifications in introductory protocol theory standards.

<!-- Original locators: AGENTS.md (guardrail 38) -->

<a id="terminology-concrete-engineering-functional-diction-interoperabilitas-ban"></a>

Concrete Engineering Functional Diction & Prohibition of "Interoperabilitas" (Pola 127):
In technical descriptions of distributed system architecture, communication contracts, and software integration (Subchapter 3.4):
- Strictly prohibit using the high-level abstract term `interoperabilitas` when describing internal communication contracts (MQTT telemetry and HTTP REST API) between researcher-developed subsystems (edge reader service, backend Laravel, and spatial inference server).
- Replace abstract jargon with precise, concrete engineering functionality: `keandalan pertukaran data antarkomponen`, `konsistensi transmisi data antarlayanan`, or `integritas alir data observasi`.

<!-- Original locators: AGENTS.md (guardrail 42), Pola 127 -->

<a id="prose-natural-academic-phrasing-and-abstract-subject-purge-pola-128"></a>

Natural Academic Phrasing & Abstract Subject Purge (Pola 128):
In narrative and technical explanatory prose:
- Strictly avoid treating abstract procedural or design nouns (`Penerapan`, `Keseragaman`, `Standarisasi`) as autonomous active subjects acting on objects (e.g., avoid *"Penerapan skema data JSON yang terdefinisi menjaga kelancaran..."* or *"Standarisasi format pesan menjaga keandalan..."*).
- Enforce natural introductory prepositional phrases (`Melalui standardisasi skema data JSON pada kedua jalur komunikasi tersebut, ...` or `Dengan pendekatan ...`), followed directly by concrete operational flow effects (`aliran informasi dari perangkat pembaca menuju *server* dapat berjalan lancar`).
- Purge redundant passive qualifiers like `yang terdefinisi` when definition is already inherent to the specification or schema.
- Always enforce KBBI standard orthography: `standardisasi` (with 'd', derived from standardisation/standaardisatie).
- For mathematical and statistical formulas (e.g., sample standard deviation), avoid single-sentence run-on clauses that cram multiple definitions into a single sentence; decompose definitions into clean, step-by-step sentences and permit standard international English terms in italics (e.g., `*sample standard deviation*`) alongside Indonesian definitions.

<!-- Original locators: Pola 128 -->

<a id="terminology-shopfloor-physical-and-distributed-architecture-diction-hygiene-pola-129"></a>

Shop-Floor Physical & Distributed Architecture Diction Hygiene (Pola 129):
- **Physical Workshop Demarcation**: Strictly purge generic location terms `lantai produksi`, `lantai kerja`, and `area kerja` when referencing the Pre-Machining Area; always explicitly anchor to `area *pre-machining*`. Avoid vague wave-propagation abstractions like `objek pemantul`; explicitly anchor to tangible environment structures: `berbagai material logam dan struktur fasilitas di sekelilingnya`.
- **Distributed Architecture & IoT Diction**: Strictly avoid over-engineered, repetitive, or bureaucratic software engineering jargon in narrative prose:
  - Purge `isolasi fungsional` -> enforce `pemisahan tanggung jawab fungsional` or `pembagian beban komputasi`.
  - Purge repetitive `peran` / `pembagian peran` -> enforce `tanggung jawab fungsional` or `beban komputasi`.
  - Purge middleware jargon clusters like `format pesan`, `struktur muatan`, `antarmuka`, `antarkomponen` in general descriptive prose -> enforce natural operational descriptions like `skema data JSON`, `jalur komunikasi`, and `aliran informasi`.
  - Purge vague `lingkungan` when referring to software compute services -> enforce `komputasi inferensi spasial` or `*server* inferensi spasial`.

<!-- Original locators: Pola 129 -->

<a id="prose-research-questions-and-objectives-cleanliness-pola-130"></a>

Zero-Parentheses Invariant in Core Research Questions & Objectives (Pola 130):
In Subchapter 1.2 Rumusan Masalah and Subchapter 1.3 Tujuan:
- Strictly prohibit using parentheses `(` and `)` to introduce metric names, abbreviation expansions, or experimental ranges.
- Technical evaluation metrics (*Mean Absolute Error*, *Root Mean Square Error*) and operational test intervals (20, 50, hingga 100 tag aktif simultan) must be woven directly into sentence syntax using clear academic prepositions (`berdasarkan`, `menggunakan`, `bertingkat`).

<!-- Original locators: Pola 130 -->

<a id="prose-lean-problem-statement-scoping-untangled-clauses-pola-131"></a>

Lean Problem Statement Scoping & Untangled Comparative Clauses (Pola 131):
- Research questions in Subchapter 1.2 and objectives in Subchapter 1.3 must focus strictly on the core technical and scientific system problem without cluttering sentences with micro-implementation details (such as crane clearance heights, telemetry aggregation protocols, or continuous 2D coordinate formulas).
- Comparative questions must not stack multiple "terhadap" clauses (e.g. `pengaruh X serta perbandingan Y terhadap Z terhadap W`). Unpack them cleanly into: (1) what parameter values are extracted via field calibration, and (2) how the comparative accuracy of the calibrated model evaluates against the theoretical baseline across actual distances.
- Project objectives must maintain exact 1:1 structural and lexical symmetry with research questions, translating interrogative sentences directly into parallel active transitive verbs (*Mengimplementasikan*, *Menentukan*, *Mengevaluasi*).

<!-- Original locators: Pola 131 -->

<a id="prose-conjunction-anti-repetition-harmony-pola-132"></a>

Conjunction Anti-Repetition Harmony in Mathematical Clauses (Pola 132):
- When a clause already contains a mathematical or parameter pair linked by "dan" (such as `$n$ dan $\text{RSSI}_0$`), do not link the subsequent subordinate clause with `, dan bagaimana...`.
- Standardize to `, serta bagaimana...` or equivalent coordinating conjunctions to maintain sentence euphony and prevent conjunction fatigue.

<!-- Original locators: Pola 132 -->

<a id="prose-subchapter-1-1-eight-paragraph-funnel-invariant-pola-133"></a>

Subchapter 1.1 Eight-Paragraph Deductive Funnel Invariant (Pola 133):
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

<!-- Original locators: Pola 133 -->

<a id="citations-grounded-technology-justification-pola-134"></a>

Grounded Technology Justification & Single-Source Comparative Invariant (Pola 134):
- In Subchapter 1.1 Paragraph 5 and any comparative justification sections across the proposal:
  1. Every technical assertion contrasting competing tracking technologies (computer vision, BLE/Active RFID, and passive UHF RFID) must be explicitly substantiated with authoritative Gold Open Access peer-reviewed literature citations and exact page/section locators.
  2. Strictly enforce the Single Primary Reference per Sub-Claim rule: exactly one primary reference source per sub-claim without semicolon-joined multi-citations (e.g. `(Stefanoni dkk., 2025, pp. 11–13)` for Computer Vision LOS/occlusion, `(Cannizzaro dkk., 2020, pp. 1–3)` for BLE/Active RFID battery and industrial maintenance, and `(Costa dkk., 2021, pp. 1, 25)` for Passive UHF RFID battery-free and non-metal penetration).
  3. Maintain lean, streamlined sentence structures that eliminate redundant padding words (`juga`, `secara signifikan`, `sangat`, `penggunaan`) while preserving formal technical English loanwords in italics (`*computer vision*`, `*Line-of-Sight* (LOS)`, `*Bluetooth Low Energy* (BLE)`, `*Active RFID*`, `*zero maintenance*`).

<!-- Original locators: Pola 134 -->

<a id="prose-narrative-parentheses-elimination-industrial-diction-pola-135"></a>

Narrative Parentheses Elimination & Industrial Diction Simplification Invariant (Pola 135):
- Parentheses Elimination: Strictly prohibit using parentheses `(` and `)` for operational test intervals (e.g. replace `(interval 20, 50, ...)` with `pada tingkatan 20, 50, ...`), secondary physical dimensions (e.g. replace `selebar $9\text{ cm}$ ($0{,}09\text{ m}$)` with `selebar $9\text{ cm}$ atau $0{,}09\text{ m}$`, and `(luas area $91{,}00\text{ m}^2$)` with `dengan luas area $91{,}00\text{ m}^2$`), or parenthetical examples in running text; integrate them naturally into fluent prose sentences. Parentheses are reserved strictly for academic citations, official acronym abbreviations on first mention, equation numbers, and mathematical notation.
- Administrative & Fault Tolerance Diction: Simplify administrative clauses regarding industrial partnerships and internal data confidentiality by eliminating bureaucratic expressions (`dilaksanakan bekerja sama`, `di mana nilai metrik`). Unpack complex fault-tolerance and observation status mechanisms into step-by-step, plain sentences without parentheses.
- Physical Part Focus: Confine part descriptions strictly to the physical and electromagnetic properties of high-conductivity ferromagnetic metals (permeability, conductivity, reflection, eddy currents, detuning) and eliminate non-essential mechanical part names (shafts, flywheels, cylinders, articulation pins).
- Rigorous Theory Grounding: Ensure every technical parameter and theoretical assertion in Chapter 2 is grounded with authoritative primary citations while strictly eliminating deterministic claim verbs (`menjamin`, `memastikan`, `dapat dipertahankan secara konsisten`).

<!-- Original locators: Pola 135 -->

<a id="prose-continuous-narrative-paragraph-presentation-list-elimination-pola-136"></a>

Continuous Narrative Paragraph & Presentation-List Elimination Invariant (Pola 136):
- Numbered List Prohibition in Technical Narrative: In procedural descriptions (such as testing scenarios in Subchapter 3.3) and system design narratives (such as API abnormal condition handling in Subchapter 3.4), strictly prohibit formatting technical classifications, scenario variations, or error-handling flows as presentation-style numbered lists (`1. ... 2. ...`) or bulleted lists with bold/parenthetical headers.
- Continuous Narrative Integration: Convert classifications and conditions into cohesive, multi-sentence academic narrative paragraphs using fluid transitional conjunctions (`Pada skenario pertama, ... Sementara itu, pada skenario kedua, ...` or `Kondisi pertama adalah ... Kondisi kedua adalah ...`).
- Colon Elimination: Strictly prohibit colons (`:`) within narrative sentences to introduce classifications; join clauses with natural conjunctions or separate them into complete independent sentences.
- Slash Elimination: Strictly prohibit slashes (`/`) between alternative terms or designations in narrative body text; use descriptive conjunctions (`atau`, `serta`) or natural prepositional phrases.

<!-- Original locators: Pola 136 -->

<a id="prose-natural-technical-diction-parenthetical-jargon-purge-pola-137"></a>

Natural Technical Diction & Parenthetical Jargon Purge Invariant (Pola 137):
- Natural Loanwords over Awkward Calques: Permit direct international technical terms in italics (`*software stack*`, `sistem *indoor localization*`, `*modular monolith*`, `Eloquent ORM`, `Laravel Horizon`, `*background worker*`, `*Half-Power Beamwidth* (HPBW)`) rather than forced, clunky literal Indonesian translations followed by redundant parenthetical English glosses (e.g. avoid `tumpukan teknologi perangkat lunak (*software tech stack*)`, `penentuan posisi dalam ruangan (*indoor localization*)`, `sudut berkas separuh daya (*Half-Power Beamwidth*, HPBW)`).
- Narrative Calibration Distance Enumeration: In experimental procedure descriptions (Subchapter 3.3.3), prohibit rigid set-builder notation `$d_k \in \{1{,}00\text{ m}, \dots\}$`; enumerate distance points naturally in running text (`yaitu $1{,}00\text{ m}$, $1{,}50\text{ m}$, ...`) and formulate the Fraunhofer far-field condition smoothly without compound mathematical inequalities in parentheses.
- Formal Engineering Terminology: Prohibit colloquial engineering terms such as `rugi-rugi`; enforce formal physical terms such as `penurunan daya teoretis sebesar $3\text{ dB}$ akibat ketidaksesuaian polarisasi` or `pelemahan daya`.
- Systematic Parentheses Purge in Narrative: Strictly purge parenthetical system failure jargon such as `(*crash*)` from narrative prose; use clean Indonesian formulations (`kegagalan komputasi sistem`). Purge parenthetical status glosses and definition parentheses in running text (e.g. replace `kondisi *quasistatic* (posisi *part* diam ...)` with `kondisi *quasistatic*, yaitu saat posisi *part* diam ...`).
- Lean Partner Profile: In Subchapter 1.8 Profil Mitra Industri, avoid mechanical parts catalog enumeration (engines, transmissions, power modules, final drives, cylinders); focus strictly on industrial remanufacturing capabilities and the physical testing facilities provided.
- Canonical Architecture Figure Title: Standardize Gambar 3.2 caption to concise canonical form: `**Gambar 3.2.** Diagram Arsitektur Sistem` across `proposal/3.4_Desain.md` and `proposal/DAFTAR_GAMBAR.md`.

<!-- Original locators: Pola 137 -->
