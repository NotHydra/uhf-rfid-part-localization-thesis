---
description: Mandatory academic Indonesian prose style, KBBI V lexical discipline, localization status terminology, and epistemic framing rules for the Tugas Akhir manuscript
globs: "thesis/manuscript/**/*.md"
---

# Manuscript Prose, Terminology & Academic Style Rules

## 1. Academic Indonesian Prose & Lexical Discipline

1. **Formal Passive Third-Person Voice (*Kalimat Pasif / Impersonal*)**:
   - All manuscript narrative prose must use formal, objective third-person passive or impersonal academic Indonesian (*"dilakukan"*, *"diperoleh"*, *"dirancang"*, *"dikalkulasikan"*, *"penelitian ini mengevaluasi"*).
   - First-person pronouns (*"saya"*, *"kami"*, *"kita"*, *"penulis mencoba"*) are strictly prohibited.

2. **Strictly Banned Informal, Colloquial & Loanword Vocabulary**:
   - Never use informal transitions or conversational fillers: *"dimana"* (as a relative conjunction), *"sedangkan"* at the start of a sentence, *"sehingga"* at the start of a sentence, *"oleh karena itu"* stacked consecutively, *"tentunya"*, *"pastinya"*, *"sangat sekali"*, *"bisa"*, *"bakal"*, *"cuma"*, *"nggak"*, *"gimana"*, or *"karena"* at the start of a clause without a main clause.
   - Replace *"dimana"* with context-appropriate formal connectors: *"yang"*, *"tempat"*, *"ketika"*, *"dengan ketentuan bahwa"*, or split into a new sentence.
   - Replace *"bisa"* with *"dapat"* or *"mampu"*.
   - Replace prohibited informal anglicisms with standard KBBI V equivalents:
     - *"meng-capture"* $\rightarrow$ *"menangkap"* or *"mengakuisisi"*
     - *"meng-update"* $\rightarrow$ *"memperbarui"*
     - *"meng-upload"* $\rightarrow$ *"mengunggah"*
     - *"interoperabilitas"* (when describing internal software component interfaces) $\rightarrow$ use concrete functional phrasing such as *"keandalan pertukaran data antarkomponen"* or *"keselarasan kontrak komunikasi antarlapisan"*.
     - *"kampanye"* (as a literal calque of *"campaign"* for field testing) $\rightarrow$ *"pengujian lapangan"* or *"rangkaian pengujian"*.
     - *"nilai wakil"* (as a calque of *"representative value"*) $\rightarrow$ *"nilai agregat"*.
     - *"menumbuk batas bawah domain"* (physical collision verb for a mathematical bound) $\rightarrow$ *"terpotong pada batas bawah domain"*.
     - *"penolakan residual"* (unlinked noun compound) $\rightarrow$ *"penolakan oleh gerbang residual"* or *"penerapan gerbang residual"*.
     - *"ditafsirkan bersama"* (for numeric tables) $\rightarrow$ *"dibaca bersama"*; tables and numeric results are read (*dibaca*), while *ditafsirkan* is reserved for texts, rules, or meanings.
     - *"non-tumpang-tindih"* (a `non-` prefix attached to an Indonesian reduplicative compound) $\rightarrow$ *"yang tidak bertumpang tindih"*.
     - *"suku"* (literal calque of mathematical *"term"*, e.g. *"suku shadowing Gaussian"*, *"suku acak"*, *"suku $\sqrt{\dots}$"*) $\rightarrow$ *"variabel acak"* for stochastic variables such as $X_\sigma$ (consistent with `2.5.4` and `DAFTAR_NOTASI.md`), or *"ekspresi"* / *"komponen"* for algebraic expressions.
     - *"dekade"* (as a literal calque of logarithmic *"decade"* in `dB/decade`, which reads ambiguously as "10 years" in Indonesian) $\rightarrow$ *"per kelipatan 10 kali jarak"* in prose (or `per $10\times$ jarak` in compact chart annotations).
     - *"jarak pisah"* (literal calque of *"separation distance"*) $\rightarrow$ *"titik jarak"* or *"jarak pengukuran"*; *"pencocokan kurva"* (calque of *"curve fitting"*) $\rightarrow$ *"curve fitting"* (italicized); *"Teorema Limit Pusat"* / *"Hukum Bilangan Besar"* $\rightarrow$ *"*Central Limit Theorem*"* / *"*Law of Large Numbers*"* (italicized); *"kanal"* (calque of RF *"channel"*) $\rightarrow$ contextual *"propagasi"*, *"lingkungan"*, or italicized *"*channel*"*; *"rataan"* (stiff calque of *"mean"*) $\rightarrow$ *"rata-rata"* (*"rata-rata langsung"*, *"rata-rata mentah"*, *"rata-rata *fallback*""*); *"menerbitkan"* / *"penerbitan"* (stiff calque of software *"publish"* for configuration versioning or MQTT) $\rightarrow$ *"menyimpan"* / *"menambah versi baru"* / *"mengaktifkan"* / *"penyimpanan"* for configuration versions and *"mengirimkan"* for MQTT telemetry (reserving *"diterbitkan"* only for administrative work orders/documents); *"berkode"* $\rightarrow$ *"dengan kode"* or direct code-subject phrasing (*"Kode `...` muncul apabila ..."*).

3. **Italicization of Foreign Technical Terms & Prohibition of Informal Hybrid Anglicisms**:
   - Do not leave unitalicized raw English words in Indonesian prose, and avoid colloquial hybrid prefixing (`meng-capture`, `meng-update`, `meng-upload`, `di-backup`, `di-restore`); pair italicized foreign nouns with formal Indonesian verbs/prepositions instead (e.g., `melalui proses *backup* ... dan *restore* ...`).
   - Standard RF, statistical, and software engineering terms may be written directly in their italicized English form rather than forced into stiff Indonesian translations (e.g., *real-time*, *online*, *offline*, *offline buffering*, *fallback*, *non-destructive*, *backup*, *restore*, *recovery*, *error*, *form*, *screenshot*, *downtilt*, *overhead crane*, *mutual detuning*, *shadowing*, *multipath*, *multipath fading*, *ground bounce*, *backscatter*, *gain*, *chip*, *impedance matching*, *far-field*, *near-field*, *standard error*, *blockage*, *blind spot*, *background job*, *scheduler*, *zoom*, *minimap*, *badge*, *read sensitivity*, *pre-processing*, *polarization loss*, *sensitivity band*, *cable loss*, *boundary clamping*, *subset*, *reader*, *tag*, *frame*, *slot*, *part*, *sliding window*, *truncated mean*, *outlier*, *path loss*, *broker*, *worker*, *daemon*, *payload*, *convex hull*, *waveguide*).
   - General non-technical English phrases still belong in natural Indonesian (`engineering constraints` $\rightarrow$ *kendala rekayasa*; `open-bay` $\rightarrow$ *area terbuka*).
   - Standard RF attenuation phrasing: use *"pelemahan sinyal"* or *"penurunan sinyal"* for signal attenuation and *"mengurangi kemiringan"* or *"lebih kecil"* for reduced path-loss slope.

4. **Anti-Redundant Parenthetical Glosses & Anti-Parenthetical Prose Asides**:
   - Do not insert repetitive English parenthetical translations after already clear Indonesian phrases across every paragraph (e.g., avoid repeating `pemudaran lintasan jamak (*multipath fading*)` on every occurrence). Introduce the italicized foreign term at most once at its primary definition in Chapter 1 or Chapter 2, then use the Indonesian term or the established italicized term consistently thereafter.
   - Never use formulaic parenthetical explanations for enumeration states or simple terms that are self-explanatory in Indonesian.
   - **Prohibition on Parenthetical Prose Asides (`(...)`)**: Do not enclose quantitative breakdowns, parameter enumerations, numeric ranges, metric comparisons, scenario/point lists, explanatory clauses, parenthetical section/equation references (`(Subbab 4.2.1)`, `(Persamaan (2.7))`), or numeric/relational math values (`($n = 4{,}0$)`, `($93{,}94\%$)`, `($3\text{ mm}$)`) in parentheses inside running manuscript prose (e.g., avoid `($k = 11$ pada Antena 1, ...)`, `($1{,}393$–$1{,}397\text{ m}$ berbanding ...)`, `($4$ hingga $6\text{ m}$)`, `(proporsi status \`TERKINI\` hanya $0{,}17\%$)`). Integrate those values and clauses directly into flowing Indonesian prose using natural connectors (`yakni`, `yaitu`, `dengan`, `sebesar`, `pada rentang`, `sehingga`, comma clauses, or a separate sentence).
   - Restrict running-prose parentheses strictly to ITK Harvard citations (`(Pereira, 2025)`), equation numbers (`Persamaan (2.4)`), official acronyms or unit abbreviations (`(LDPL)`, `(PT KRA)`, `(dBm)`), compact inline math symbols, SI units, or symbolic power-law notations (`($D$)`, `($\lambda$)`, `($\text{mW}$)`, `($\text{m}^2$)`, `($f(x, y)$)`, `($\chi^2$)`, `($1/d^2$)`, `($1/d^4$)`), mathematical expressions/coordinates inside `$...$` (`$(x, y)$`, `$P_r(d)$`), and first-mention italicized foreign-term glosses (`(*multipath fading*)`). Enforced automatically by `verify_manuscript.py`.

5. **Natural Flowing Paragraphs (Anti-Listicle / Anti-Colon Prose)**:
   - Academic paragraphs in Chapters 1–5 must read as cohesive, well-connected analytical prose.
   - Do not fragment narrative explanations into bulleted listicles where a continuous paragraph is appropriate, and avoid inline mid-sentence colon-delimited label lists (`... terdiri dari: (1) ..., (2) ...` or `- **Label**: penjelasan`) inside standard narrative subchapters unless required by the ITK template (such as `1.2 Rumusan Masalah`, `1.3 Tujuan Penelitian`, `1.4 Manfaat Penelitian`, `1.5 Batasan Masalah`, and `1.7 Sistematika Penulisan`).
   - Do not use mid-sentence explanatory colons (`: `) to connect two clauses inside running narrative prose (e.g., `...seluruh *port*: apabila ...`); split into two separate sentences or use a formal Indonesian conjunction instead, reserving `:` strictly for end-of-line list/equation introductions (`sebagai berikut:`, `didefinisikan sebagai:`), source attributions (`*(Sumber: ...)*`), numeric ratios (`1:1`), URLs, and front-matter metadata labels.

6. **Preference for Standard Italicized Foreign Technical Terms Over Stiff Translations**:
   - Per explicit author preference, standard English technical terms in RF, statistics, and software engineering should be used directly in plain italics rather than forced into stiff or artificial Indonesian translations (e.g., *real-time*, *online*, *offline*, *fallback*, *non-destructive*, *backup*, *restore*, *recovery*, *error*, *form*, *screenshot*, *downtilt*, *gain*, *chip*, *impedance matching*, *far-field*, *near-field*, *standard error*, *blockage*, *blind spot*, *background job*, *scheduler*, *zoom*, *minimap*, *badge*, *read sensitivity*, *pre-processing*, *polarization loss*, *sensitivity band*, *cable loss*, *mutual detuning*, *boundary clamping*, *clamping*, *outlier*, *boresight*, *settled window*, *sliding window*, *time window*, *timestamp*, *port*, *goodness of fit*, *ground truth*, *endpoint*, *subset*). Write *timestamp* directly instead of *cap waktu*, *badge* instead of *lencana*, *background job* instead of *pekerjaan latar*, *mutual detuning* instead of *pergeseran frekuensi resonansi timbal balik*, `secara *non-destructive*` instead of `secara tidak merusak`, `proses *backup* ... dan *restore*` instead of `dicadangkan`/`pencadangan` and `dipulihkan` for database operations, `rata-rata *fallback*` instead of `rataan cadangan`/`rataan *fallback*`, `notifikasi *error*` instead of `notifikasi galat`/`notifikasi kesalahan` for UI validation errors (reserving `galat` for mathematical errors), `*real-time*` instead of `waktu nyata`, `repositori *online*` instead of `repositori daring`, `*form*` instead of `formulir`, `*screenshot*` instead of `tangkapan layar`, and `*summary card*` instead of `kartu ringkasan` / `kartu status`.
   - Keep foreign terms consistently italicized per EYD/ITK rules (outside code spans, equations, and proper names); optional brief Indonesian context may be given only where helpful on first mention without repetitive parenthetical glosses.
   - The prohibited-term list enforced by `.agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py` remains the hard floor. Legacy English calques and low-quality Indonesian diction on that list stay prohibited regardless of this allowance.
   - Write *settled window* for a fixed-position observation segment in which the *tag* is stationary and the RSSI stream has stabilized. The term covers both calibration and evaluation windows, and the verifier rejects every occurrence of the calque `jendela`. Do not attach the bound Indonesian prefix `antar-` to multi-word foreign phrases (avoid `antar-*settled window*`; write `pada seluruh *settled window*` or `di antara setiap *settled window*`) and avoid stiff pseudo-academic phrases such as `konsistensi temporal` when describing uniform physical measurement conditions. Per EYD V, write `antar-` solid with lowercase Indonesian words (`antarlapisan`, `antarkomponen`, `antartitik`, `antarzona`) and hyphenated before single italicized foreign nouns (`antar-*tag*`, `antar-*part*`, never `antartag`).
   - Write *window* for a generic observation, aggregation, calibration, or classification segment, and *time window* when the segment is defined by a duration interval. Compound forms keep the foreign head, so write *sub-window*, `Bacaan dalam *Window*`, and $\text{MAE}$ *Window* in table headers. Indonesian modifiers stay after the italicized term, as in *window* terpanjang and *window* berstatus `TERKINI`.
   - Coordinate records *mencantumkan* the configuration version identity that produced them, with the record as the grammatical subject and an active verb.

7. **Numeral Formatting for Counts (Results Chapters)**:
   - Write cardinal counts of measured, evaluated, or computed items with digits: sample counts, readings, *windows*, sub-*windows*, estimates, test points, valid points, evaluated models, combinations, *clamping* events, test scenarios, and functional requirements. Representative forms are "3 model", "9 titik uji", "11 *settled window*", "8 dari 27 estimasi", and "3 *window* sah".
   - Keep number words for ordinals and collective numerals ("pertama", "kedua", "ketiga", "keempat", "keenam", "kesembilan", "kesebelas"), for the indefinite article "satu" ("satu *tag* sasaran", "satu nilai agregat"), for fixed technical phrases ("satu arah", "dua arah", "satu dimensi", "dua dimensi", "tiga dimensi", "dua parameter", "satu per sepuluh", "satu pun", "salah satu", "satu-satunya"), and for unit-bearing measures written as words ("satu meter").
   - A count that would open a sentence is rewritten so the numeral appears inward, using constructions such as "Sebanyak 3 unit antena ..." or "Terdapat 6 titik yang ...".
   - Captions, table cells, and index rows in `DAFTAR_GAMBAR.md` and `DAFTAR_TABEL.md` use the same numeral forms as the prose they accompany.
   - **Exact Integer Percentages Without Trailing Zeros**: Write exact integer percentages without redundant trailing `.0`, `,0`, or `,00` decimals across prose, abstracts, and tables (e.g., `100%`, `0%`, `23%` — never `100,0%`, `100.0%`, `0,00%`, or `23,00%`; enforced automatically by `verify_manuscript.py`).
   - **Prohibition on En-Dashes (`–`, `U+2013`) and LaTeX Range `--` Outside Bibliography & Biography**: Do not use en-dashes (`–`) or LaTeX `\text{--}` ranges in running prose, headings, captions, `DAFTAR_NOTASI.md`, or tables. Express numeric, equation, and code ranges with natural Indonesian `hingga` in prose, headings, captions, and `DAFTAR_NOTASI.md` (e.g., `860 hingga 960 MHz`, `U01 hingga U09`, `BB-01 hingga BB-23`, `Persamaan (4.1) hingga (4.3)`, `$0{,}20$ hingga $0{,}30\text{ m}$`), and use compact plain ASCII hyphens `-` in dense numeric table cells (e.g., `1,00-3,50 m`, `865-868 MHz`, `500-60.000 ms`). Retain standard `–` ranges strictly inside `DAFTAR_PUSTAKA.md` and `RIWAYAT_PENULIS.md` (enforced automatically by `verify_manuscript.py` Check `[15]` and `build_docx.py`).

---

## 2. Canonical Partner Identity, Scope & Domain Terminology

1. **Authorized Partner Identity**:
   - The official industrial partner name is **PT Komatsu Remanufacturing Asia** (abbreviated **PT KRA** after first full mention).
   - Never use placeholder pseudonyms such as `PT XYZ` in the thesis title, narrative chapters, tables, figures, or reference guides.
   - Unavailable internal business metrics or proprietary company operational statistics must be stated transparently as `tidak disajikan dalam penelitian ini` (never fabricate quantitative operational figures and never use the phrase `tidak difabrikasi`).

2. **Strict Undergraduate Thesis Scope Demarcation**:
   - The thesis focuses strictly on the **continuous 2D part localization subsystem** $(x,y)$ within the **Pre-Machining Area** ($13{,}00\text{ m} \times 7{,}00\text{ m}$, area $91{,}00\text{ m}^2$) of PT Komatsu Remanufacturing Asia.
   - **Pre-Machining** is an official canonical operational zone name (never describe it as an informal term).
   - The **Machining Building** and the **Main Gate checkpoint reader (`Electron HW-VX6346KL-V1`)** are strictly outside the undergraduate thesis scope; they may be mentioned briefly only in Subchapters 1.4 and 3.4 as external factory context.
   - Never return or refer to `machine queue` (*antrean mesin*) or discrete pallet-cell classification as the primary localization output.
   - **Passive RFID reference tags (*tag referensi*) are 100% purged** from the thesis methodology, spatial layout, and Bill of Materials. The sole spatial anchor nodes are the **3 directional Ant-RC05 reader antennas** (5 dBi RHCP).

3. **Canonical Hardware & Carrier Nomenclature**:
   - Fixed UHF RFID reader: **Chainway URA4** running Android 13 (never append the synthetic suffix `(A13)`).
   - Directional reader antennas: **3 unit antena direksional Ant-RC05** (5 dBi RHCP, $902\text{--}928\text{ MHz}$) mounted on portable tripods ($z_{\text{ant}} = 1{,}45\text{ m}$, $30^\circ$ downtilt) connected via **$5{,}00\text{ m}$ coaxial feeder cables on Ports 1 and 3** and a **$3{,}00\text{ m}$ coaxial feeder cable on Port 2** (attenuation difference absorbed by independent per-antenna LDPL calibration).
   - **No Internal Setup Version Labels (`Setup v1` / `Setup v2`)**: Never use internal experiment version labels (`Setup v1`, `Setup v2`) in manuscript prose, headings, or figure/table captions. Present the $z_{\text{ant}} = 1{,}45\text{ m}$, $30^\circ$ *downtilt*, $L = 3{,}00\text{ m}$ installation directly as the default thesis configuration, while describing the earlier $z_{\text{ant}} = 0{,}60\text{ m}$, $0^\circ$, $L = 3{,}40\text{ m}$ trial strictly as *percobaan lapangan awal* / *percobaan awal* whose empirical findings motivated the primary configuration (enforced automatically by `verify_manuscript.py`).
   - **Excluded Operational / Edge Auxiliaries**: Handheld **Zebra TC21** + **Chainway R6** BLE onboarding and URA4 offline edge buffering are outside the core localization FR and black-box testing scope (`FR-01`–`FR-07`).
   - Tag attachment medium: Always write `*part-associated tag carrier*` in plain italics (never bolded). Describe it accurately based on field evidence as an industrial laminated card with a yellow border attached to heavy steel *parts* via a wire tie (*kawat pengikat*), carrying two thermal salvage stickers (Work Order barcode and Routing/repair details with QR codes) and an *on-metal* passive UHF RFID *tag*. Avoid over-specifying mechanical minutiae (`laminated hang-tag`, `chamfered corners`, `metal eyelet / mata ayam`, `twist wire / kawat pilin fleksibel`).

4. **Canonical Localization Status Identifiers**:
   - Never use raw English database enum literals (`CURRENT`, `STALE`, `UNOBSERVED`) in manuscript prose, tables, or diagrams.
   - In **narrative prose**, use fluid Indonesian phrasing: `status terkini`, `status tertahan`, and `status belum teramati`.
   - In **Mermaid diagrams, JSON payloads, and database schema tables**, use clean uppercase Indonesian identifiers: `TERKINI`, `TERTAHAN`, and `BELUM_TERAMATI`.
   - Inference failure codes follow the live spatial inference contract: `INSUFFICIENT_OBSERVATIONS` ($< 3$ antennas detected in window $\Delta t$), `SINGULAR_GEOMETRY` (non-invertible geometry matrix), `EXCEEDED_RESIDUAL_TOLERANCE` (matrix residual $\sqrt{f(\hat{x},\hat{y})} > \epsilon_{\max} = 2{,}26\text{ m}$), and `OUT_OF_BOUNDS` (estimate outside $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$). `ANOMALOUS_GEOMETRY` names the grouped analytical anomaly category, while history records persist `FAILED` or `OUT_OF_BOUNDS` and the active record retains the *last known coordinate* with status `TERTAHAN`.

---

## 3. Pre-Implementation Proposal Framing & Anti-Overclaim Discipline

1. **Proposal Phase Epistemic Boundary**:
   - During the Proposal stage (Chapters 1–3), the system is a **planned engineering design and experimental methodology** awaiting physical site commissioning and empirical field testing.
   - Never claim that the system has already been deployed in production, nor fabricate empirical test results, calibration constants, or achieved accuracy numbers.

2. **Ban on Absolute Deterministic Claim Verbs**:
   - Never use absolute guarantee verbs for RF propagation or localization accuracy in a metallic industrial environment:
     - Prohibited: *"menjamin"*, *"memastikan sepenuhnya"*, *"menghilangkan seluruh kesalahan"*, *"dapat dipertahankan secara konsisten tanpa gangguan"*, *"pasti akurat"*, *"bebas dari kesalahan"*.
     - Required analytical phrasing: *"dirancang untuk menekan dampak..."*, *"bertujuan mereduksi fluktuasi..."*, *"diharapkan mampu meningkatkan keterlacakan..."*, *"dievaluasi kemampuannya dalam memitigasi..."*.

3. **Balanced Engineering Compromise Analysis (Anti-Silver-Bullet Rule)**:
   - Present the Log-Distance Path Loss (LDPL) and Linear Least Squares (LLS) trilateration method objectively alongside its physical limitations:
     - Sensitivity of UHF RSSI to metallic *multipath fading* and *non-line-of-sight* (NLOS) obstruction by heavy steel engine blocks, forklifts, or overhead crane hooks.
     - Geometric dilution of precision (GDOP) and spatial decoupling caused by the right-angled isosceles tripod antenna triangle ($L = 3{,}00\text{ m}$, $z_{\text{ant}} = 1{,}45\text{ m}$, $30^\circ$ downtilt) in the northwestern quadrant, especially for test points outside the triangle *convex hull* (`U06`, `U08`, `U09`).
     - Comparative empirical evaluation across full-point calibration, selective calibration, and the hardware-grounded Friis two-way backscatter free-space model under uniform *Truncated Mean Filtering* (`TM20`) inference.
