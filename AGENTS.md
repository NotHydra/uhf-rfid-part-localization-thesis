# DOX framework

- DOX is highly performant AGENTS.md hierarchy installed here
- Agent must follow DOX instructions across any edits

<a id="core-contract"></a>

## Core Contract

- AGENTS.md files are binding work contracts for their subtrees
- Work products, source materials, instructions, records, assets, and durable docs must stay understandable from the nearest applicable AGENTS.md plus every parent AGENTS.md above it
- Only Markdown files may be used as informational or semantic inputs anywhere in this repository
- PDF, DOCX, ODT, and other binary files are archival or operational artifacts only; agents may retain or use them mechanically, but must not extract facts, requirements, policy, guidance, or other meaning from them
- All AGENTS.md files, DOX contracts, skill instructions, and technical metadata representations must use formal technical English explanatory prose. Quoted exact Indonesian terms, headings, citation forms, and official metadata are permitted literals. Preserve the registered Indonesian thesis title in quotation marks with its English translation.
- Live Markdown under `../kra-traceability-workspace/workspace/repository/traceability-docs/` is the project-information authority for KRA Traceability; use it directly rather than copying it into this repository
- Before consuming KRA Traceability information, read `../kra-traceability-workspace/workspace/repository/traceability-docs/AGENTS.md`, every applicable child `AGENTS.md` on the path to the source, and any entrypoint those contracts require
- Use `../kra-traceability-workspace/workspace/repository/traceability-docs/requirement-analysis/ddd/` for business requirements, domain rules, terminology, statuses, gates, and canonical identifiers
- Use `../kra-traceability-workspace/workspace/repository/traceability-docs/architecture/system-design/` for technical architecture; use `architecture/api-contract/` as contract authority only after it contains substantive contract Markdown in addition to its `AGENTS.md`
- Preserve upstream identifiers, anchors, ownership, claim statuses, named gates, negative boundaries, and conflicts exactly; missing, gated, contradictory, or unresolved authority remains blocked and must not be inferred or promoted
- `guide/` Markdown governs academic TA rules, writing, and report structure; KRA Traceability Markdown governs project facts; `reference/` materials are supplementary and cannot override either owning authority
- Materials in `reference/temp/`, `reference/itk-students/`, `reference/other-students/`, and `field-documentation/office-experiments/` are strictly excluded and quarantined; agents must not extract facts, requirements, methodology, structure, or citations from them
- When using `field-documentation/` for any undergraduate thesis (TA) purpose, agents must strictly consume empirical data, statistical metrics, parameters, calculations, CSV tables, charts, UI screenshots, and reports exclusively from `field-documentation/thesis/` ([`field-documentation/thesis/AGENTS.md`](field-documentation/thesis/AGENTS.md) and [`.agents/rules/thesis-field-evidence-scope.md`](.agents/rules/thesis-field-evidence-scope.md)); never consume or cite `campaigns/`, `optimization-experiments/`, `briefings/`, `field-instructor-report/`, or `office-experiments/` directly for TA deliverables

## Ownership

- Root `AGENTS.md` owns repository-wide DOX policy, author and thesis scope guardrails, Git governance, and the top-level Child DOX Index
- Modular manuscript drafting rules live under `.agents/rules/` (owned by [`.agents/AGENTS.md`](.agents/AGENTS.md)):
  - [`.agents/rules/manuscript-prose-and-terminology.md`](.agents/rules/manuscript-prose-and-terminology.md) — academic Indonesian prose style, KBBI V lexical discipline, localization status terminology (`TERKINI`, `TERTAHAN`, `BELUM_TERAMATI`), and pre-implementation framing
  - [`.agents/rules/manuscript-math-and-citations.md`](.agents/rules/manuscript-math-and-citations.md) — LaTeX formulations, Equations `(2.1)`–`(2.12)` and `(4.1)`–`(4.3)`, Indonesian decimal commas, ITK Harvard citations, and Gold Open Access literature rules
  - [`.agents/rules/manuscript-visuals-and-tables.md`](.agents/rules/manuscript-visuals-and-tables.md) — `Gambar`/`Tabel` numbering (`Gambar 4.1`–`4.32`, `Tabel 4.1`–`4.15`), Mermaid diagrams, locked Pre-Machining spatial coordinates ($13{,}00\text{ m} \times 7{,}00\text{ m}$), and $L = 3{,}00\text{ m}$ antenna triangle geometry
  - [`.agents/rules/thesis-field-evidence-scope.md`](.agents/rules/thesis-field-evidence-scope.md) — strict boundary restricting all TA empirical field data, calculations, charts, UI screenshots, and reports sourced from `field-documentation/` exclusively to `field-documentation/thesis/`
  - [`.agents/rules/submission-build-standards.md`](.agents/rules/submission-build-standards.md) — OOXML component-cloning, LaTeX-to-OMML, Headless Chrome Cover/Bio rendering, Ghostscript prepress merging, and parallel visual QA standards for `thesis/submissions/`
- Direct child `AGENTS.md` files own the five domain subtrees listed in the Child DOX Index (`thesis/`, `guide/`, `reference/`, `field-documentation/`, `.agents/`)

## Read Before Editing

1. Read the root AGENTS.md
2. Identify every file or folder you expect to touch
3. Walk from the repository root to each target path
4. Read every AGENTS.md found along each route
5. If a parent AGENTS.md lists a child AGENTS.md whose scope contains the path, read that child and continue from there
6. Use the nearest AGENTS.md as the local contract and parent docs for repo-wide rules
7. If docs conflict, the closer doc controls local work details, but no child doc may weaken DOX

Do not rely on memory. Re-read the applicable DOX chain in the current session before editing.

## Update After Editing

Every meaningful change requires a DOX pass before the task is done.

Update the closest owning AGENTS.md when a change affects:

- purpose, scope, ownership, or responsibilities
- durable structure, contracts, workflows, or operating rules
- required inputs, outputs, permissions, constraints, side effects, or artifacts
- user preferences about behavior, communication, process, organization, or quality
- AGENTS.md creation, deletion, move, rename, or index contents

Update parent docs when parent-level structure, ownership, workflow, or child index changes. Update child docs when parent changes alter local rules. Remove stale or contradictory text immediately. Small edits that do not change behavior or contracts may leave docs unchanged, but the DOX pass still must happen.

## Hierarchy & Style

- Root AGENTS.md is the DOX rail: project-wide instructions, global preferences, durable workflow rules, and the top-level Child DOX Index
- Child AGENTS.md files own domain-specific instructions and their own Child DOX Index (`Purpose`, `Ownership`, `Local Contracts`, `Work Guidance`, `Verification`, `Child DOX Index`)
- Keep every `AGENTS.md`, rule, and skill file concise, operational, and strictly under **24,000 bytes**
- State contracts and specifications positively and definitively (*Positive Canonical Specification*); never resurrect, contrast with, or explain historical superseded terms or fabricate synthetic negative warnings

## Closeout

1. Re-check changed paths against the DOX chain
2. Update nearest owning docs and any affected parents or children
3. Refresh every affected Child DOX Index
4. Remove stale or contradictory text
5. Run existing verification when relevant (`python3 .agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py`, `python3 field-documentation/scripts/verify_field_docs.py`, and `git diff --check`)
6. Report any docs intentionally left unchanged and why

When KRA Traceability information was consumed, also record the consulted upstream Git revision, working-tree state, and consultation date in the owning citation or provenance record.

<a id="git-governance"></a>

## Git Governance

- **Strict Staging & Working Tree Protection**: Never execute `git add`, `git stage`, `git restore --staged`, `git reset`, `git commit`, or `git push` without explicit, direct human instruction in the current chat turn. Always preserve existing staged and unstaged changes untouched.
- **Multi-Atomic Commit Segmentation**: When explicitly instructed by the user to commit manuscript or documentation updates, segment changes into logical atomic Conventional Commits (`docs(bab1): ...`, `docs(bab2): ...`, `docs(bab3): ...`, `docs(bab4): ...`, `docs(bab5): ...`, `docs(pustaka): ...`, `build(thesis): ...`) rather than a single monolithic commit.

## User Preferences

- **Student Profile & Author Metadata**:
  - **Student Name**: Rizky Irswanda Ramadhana
  - **NIM**: 11231089
  - **Study Program**: `Informatika`
  - **Department & Faculty**: `Jurusan Teknik Elektro, Informatika, dan Bisnis (JTEIB)` / `Fakultas Sains dan Teknologi Informasi (FSTI)` / `Institut Teknologi Kalimantan (ITK)`
  - **Academic Degree**: `Sarjana Komputer (S.Kom)`
  - **Proposal Endorsement Place and Date**: `Balikpapan, 15 September 2026`
  - **Abstract Keywords**:
    - Indonesian: `UHF RFID, RSSI, lokalisasi part, trilaterasi, Log-Distance Path Loss`
    - English: `UHF RFID, RSSI, part localization, trilateration, Log-Distance Path Loss`
- **TA Working Title**: `"Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT Komatsu Remanufacturing Asia"` (English translation: `"Design and Construction of a UHF RFID-Based Heavy Equipment Part Localization System Using Trilateration and Log-Distance Path Loss Model in the PT Komatsu Remanufacturing Asia Pre-Machining Area"`).
- **TA Advisors, Examiners & Assessment Rubric**:
  - **Primary Advisor**: Boby Mugi Pratama, S.Si., M.Han. (`NIP. [REDACTED-NIP]`)
  - **Secondary Advisor**: Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D. (`NIP. [REDACTED-NIP]`)
  - **Examiners**: Penguji I `Aninditya Anggari Nuryono, S.T., M.Eng.` (`NIP. [REDACTED-NIP]`); Penguji II `Bima Prihasto, S.Si., M.Si., Ph.D.` (`NIP. [REDACTED-NIP]`)
  - **Rubric Alignment**: Emphasize IoT hardware instrumentation, physical UHF RF propagation in metallic environments, empirical antenna calibration, and deterministic mathematical modeling (LDPL + LLS trilateration).
- **TA Project Topic & Scope**:
  - Focus strictly on the **part localization subsystem** within the **PT Komatsu Remanufacturing Asia Pre-Machining Area**. The Machining Building and Main Gate checkpoint (`Electron HW-VX6346KL-V1`) lie outside the scope of this undergraduate thesis (serving solely as external factory context in Subchapters 1.4 and 3.4).
  - The primary target output is a **continuous local 2D coordinate $(x,y)$**, not discrete pallet cell classification and not machine queue (*antrean mesin*).
  - Position accuracy is evaluated using Euclidean distance error ($e_k$), MAE, and RMSE. Repeatability precision ($s_x, s_y, s_{xy}$) is evaluated separately through the dispersion of repeated estimates at fixed reference positions. CDF is excluded per advisor alignment.
  - **Physical Dimensions of the Pre-Machining Area**: Active coordinate bounding box $13{,}00\text{ m} \times 7{,}00\text{ m}$ (area $91{,}00\text{ m}^2$) delimited by $9\text{ cm}$ inward painted yellow floor markings in an open workshop bay (*area bengkel terbuka*) without enclosing room walls. Local coordinates $(x,y)$ span $[0{,}00\text{ m}, 13{,}00\text{ m}] \times [0{,}00\text{ m}, 7{,}00\text{ m}]$.
- **Methodology & Inference Architecture**:
  - *Industrial Project vs. TA Thesis Scope Separation*:
    1. **Profile A — Deterministic LDPL + LLS Trilateration (Undergraduate Thesis / TA Scope in `2026-tugas-akhir` and `traceability-inference-server`)**: Deployed exclusively in the **Pre-Machining Area** ($13{,}00\text{ m} \times 7{,}00\text{ m}$ open workshop bay). Focuses strictly on physical UHF RFID sensing, RF propagation in metallic environments, and continuous 2D coordinate localization using **Log-Distance Path Loss (LDPL) Trilateration (Linear Least Squares / LLS) and Truncated Mean Filtering** sourced from the 11 retained Gold Open Access primary references (Jo and Kim, 2018; Tong et al., 2018; Cannizzaro et al., 2020; Jiang et al., 2020; Zhang et al., 2021; Iannizzotto et al., 2022; Schyga et al., 2022; Pereira, 2025; Stefanoni et al., 2025; Dahiya et al., 2026; Yu et al., 2026), executed on `traceability-inference-server` (`POST /api/v1/spatial/infer-coordinate` with `estimation_method: "LDPL_LLS"`).
    2. **Profile C — Discrete Antenna-Zone / Machine-Area Presence Identification (PT KRA Operational & Internship Scope in `kra-traceability-workspace`)**: Deployed exclusively in the **Machining Building** using a 1:1 mapping of 4-port Chainway URA4 reader ports to machine staging areas (`arema_machines.machine_ref`) with dual-stage crosstalk arbitration ($\Delta_{\text{RSSI}} \ge 6{,}0\text{ dBm}$ margin + state hysteresis) executed directly inside `traceability-application-server` Laravel workers.
    3. **Profile B — Machine Learning Coordinate Regression (Unused / Cancelled)**: Machine Learning localization and dynamic reference-tag environmental recalibration are not used in either workspace.
  - *Anchor Nodes & Purging of Reference Tags*: Passive RFID reference tags are strictly purged from the thesis manuscript, layout blueprints, and bill of materials. Anchor nodes are strictly the **3 directional Ant-RC05 reader antennas** (5 dBi RHCP) mounted on portable tripods inset $\ge 0{,}50\text{ m}$ inside the northwestern floor markings forming a right-angled isosceles triangle with baseline spacing **$L = 3{,}00\text{ m}$** (hypotenuse $4{,}24\text{ m}$) at $(0{,}70\text{ m}, 3{,}30\text{ m})$ (Antena 1, Port 1, azimut $+45^\circ$), $(0{,}70\text{ m}, 6{,}30\text{ m})$ (Antena 2, Port 2, azimut $-45^\circ$), and $(3{,}70\text{ m}, 6{,}30\text{ m})$ (Antena 3, Port 3, azimut $225^\circ$) at uniform elevation $z_{\text{ant}} = 1{,}45\text{ m}$ with $30^\circ$ downtilt, connected to the **Chainway URA4** running Android 13 (placed on the floor directly beneath Antena 2) via $5{,}00\text{ m}$ coaxial cables on Ports 1 and 3 and a $3{,}00\text{ m}$ coaxial cable on Port 2.
  - *Distributed Computing Architecture*: Spatial coordinate calculations execute on the dedicated Python spatial inference microservice (`traceability-inference-server`) communicating with the primary Laravel 13 backend (`traceability-application-server`) over `POST /api/v1/spatial/infer-coordinate`.
  - *Signal Preprocessing & Fallback Governance*: Uses a sliding time window ($\Delta t = 2\text{--}3\text{ s}$) with *Truncated Mean Filtering* ($\alpha = 0{,}20$ tail trimming per side, $M_{\min} = 5$). If $< 3$ antennas are observed (`INSUFFICIENT_OBSERVATIONS`) or the nonlinear geometric residual exceeds the calibration-derived $\chi^2$ threshold $\sqrt{f(\hat{x},\hat{y})} > \epsilon_{\max} = 2{,}26\text{ m}$ ($\sigma_d \sqrt{\chi^2_{0,999,\,1}}$ with $\sigma_d = 0{,}6872\text{ m}$ over 23 1D `2.5 s` calibration windows at $\text{df} = 1$, $\alpha = 0{,}001$; `ANOMALOUS_GEOMETRY`), the system retains the *last known coordinate* with status `TERTAHAN` (`status tertahan` in narrative prose).
  - *Part-Associated Tag Carrier & Protocol Background*: Passive *on-metal* UHF RFID tags are mounted on a *part-associated tag carrier* (plain italics, never bolded)—an industrial yellow-bordered laminated card attached to steel *parts* via a wire tie (*kawat pengikat*) bearing Work Order and Routing thermal salvage stickers. EPCglobal Gen2 DFSA Q-algorithm anti-collision and *tag quieting* are documented as architectural protocol background while experimental localization evaluation focuses on controlled target-part testing.
  - *Supporting System Context*: Handheld **Zebra TC21** + **Chainway R6** BLE registration and *offline* URA4 edge buffering lie outside the core Pre-Machining localization functional scope (`FR-01`–`FR-07`) and black-box testing boundaries.
- **Academic Thesis Lifecycle Boundary**:
  - Adheres to the ITK 2025 Project scheme (`guide/Template_Laporan_TA_2025_PROYEK_FIX.md`). The unified `thesis/` workspace hosts both the Seminar Proposal (Chapters 1–3) and the Final Tugas Akhir Report (Chapters 1–5, Lampiran, Riwayat Penulis), along with functional black-box test evidence (`thesis/black-box-testing/`), presentations, submission snapshots, visual assets, explainer media, and correspondence.
  - Partner Identity: **PT Komatsu Remanufacturing Asia** across the thesis title and manuscript text; unavailable quantitative business statistics are stated as `tidak disajikan dalam penelitian ini`.
  - **Setup v2 Field & Black-Box Evidence Status (`Dec 2026`)**: Empirical Setup v2 data (`Stage 1` `2–3 Dec`, `Stage 2 Day 1` `4 Dec`, `Stage 2 Day 2` `7 Dec`) are archived under `field-documentation/campaigns/02-revised-v2/` and curated for TA exclusively under `field-documentation/thesis/` (`38` PNGs: `20` primary `2+1` `(a)–(c)` + `18` modular `per-antenna/`/`per-model/`, `6` reports including curated Setup v1 summary, `3` core propagation models evaluated uniformly under `TM20` runtime inference); functional black-box verification (`FR-01`–`FR-07`, `BB-01`–`BB-23` `100% PASS`) resides under `thesis/black-box-testing/`, and Bab I–V plus `LAMPIRAN.md` (`Persamaan (2.1)`–`(2.12)`, `Persamaan (4.1)`–`(4.3)`, `Tabel 4.1`–`4.15`, `Gambar 4.1`–`4.32`) are synchronized with post-defense revisions `DIR-002`–`DIR-009` (15 Dec) and `DIR-001`–`DIR-004` (23 Dec).

<a id="design-evidence-status"></a>
<a id="open-workshop-layout"></a>

## Anti-Assumption Guardrails

Agents must never violate the following core guardrails:
1. Returning `machine queue` (*antrean mesin*) or discrete pallet-cell classification as the localization output instead of continuous 2D coordinates $(x,y)$.
2. Treating the Machining Building or Main Gate reader (`Electron HW-VX6346KL-V1`) as part of the undergraduate thesis scope or listing the Main Gate reader in `Tabel 3.4`.
3. Re-introducing passive reference tags (*tag referensi*) or Machine Learning models into the undergraduate thesis manuscript.
4. Using placeholder partner pseudonyms (`PT XYZ`) in the thesis manuscript or guides, or fabricating unavailable operational statistics.
5. Assuming the Pre-Machining Area has enclosing room walls (it is an open workshop bay bounded by $9\text{ cm}$ floor paint markings; antennas mount on portable tripods inset $\ge 0{,}50\text{ m}$ inside the northwestern floor markings at $z_{\text{ant}} = 1{,}45\text{ m}$, $30^\circ$ downtilt, $L = 3{,}00\text{ m}$, with $5{,}00\text{ m}$ coaxial cables on Ports 1 & 3 and $3{,}00\text{ m}$ on Port 2).
6. Including part business metadata (material, dimensions, part name) as localization inference features.
7. Claiming production deployment or empirical accuracy results for designs that remain in the Proposal phase, or using deterministic guarantee verbs (*menjamin*, *memastikan sepenuhnya*) for RF propagation.
8. Introducing dynamic moving-part, periodic movement, or continuous trajectory reconstruction tests into the undergraduate thesis evaluation scope (evaluation is strictly bounded to stationary/quasistatic part placement).
9. Presenting LDPL + LLS trilateration as an infallible silver bullet without analyzing metallic multipath/NLOS limitations, northwestern perimeter GDOP, and comparative evaluation against the hardware-grounded Friis two-way backscatter free-space model and unselective full-point calibration.
10. Attributing the linearized matrix equation $\mathbf{A}\mathbf{p} = \mathbf{b}$ to Stefanoni et al. (2025) instead of Jo and Kim (2018) (see [`.agents/rules/manuscript-math-and-citations.md`](.agents/rules/manuscript-math-and-citations.md)).
11. Citing literature published prior to 2018, citing paywalled/non-Open-Access sources, or extracting any content from quarantined folders (`reference/temp/`, `reference/itk-students/`, `reference/other-students/`, `field-documentation/office-experiments/`).
12. Introducing unreferenced quantitative thresholds, arbitrary acceptance cutoffs, or ad-hoc heuristic tie-breaking criteria in the thesis manuscript or `field-documentation/thesis/`; every quantitative threshold, gate, or model-selection criterion must be backed by a verified Gold Open Access source ($\ge 2018$) curated under `reference/citation/` or follow strictly from closed-form mathematical/physical definitions.
13. Violating prose, terminology, LaTeX decimal comma, or visual rules defined in [`.agents/rules/manuscript-prose-and-terminology.md`](.agents/rules/manuscript-prose-and-terminology.md), [`.agents/rules/manuscript-math-and-citations.md`](.agents/rules/manuscript-math-and-citations.md), and [`.agents/rules/manuscript-visuals-and-tables.md`](.agents/rules/manuscript-visuals-and-tables.md).
14. Executing `git add`, `git stage`, `git restore --staged`, `git reset`, `git commit`, or `git push` without explicit user instruction in the current turn.
15. Consuming, computing from, or citing empirical data, calculations, charts, datasets, screenshots, or reports from outside `field-documentation/thesis/` (such as `field-documentation/campaigns/`, `optimization-experiments/`, `briefings/`, `field-instructor-report/`, or `office-experiments/`) for undergraduate thesis (TA) purposes.
16. Building, rebuilding, or overwriting submission files under `thesis/submissions/` (e.g., running `build_submission.py`, `build_docx.py`, `build_cover.py`, or `merge_submission_pdf.py`) without explicit, direct human instruction in the current chat turn.

## Child DOX Index

- [`.agents/AGENTS.md`](.agents/AGENTS.md) — local manuscript & submission rules (`.agents/rules/*.md`), skill discovery manifest (`.agents/skills.json`), and operational skills (`manuscript-drafting-ops`, `thesis-submission-build`, `citation-ops`)
- [`field-documentation/AGENTS.md`](field-documentation/AGENTS.md) — empirical UHF RFID field testing evidence, physical antenna calibration records, raw telemetry datasets, analytical charts, measurement SOPs, site photography, and quarantined office bench diagnostics for the Pre-Machining Area
- [`guide/AGENTS.md`](guide/AGENTS.md) — official ITK Tugas Akhir writing guidelines and project report structure templates
- [`thesis/AGENTS.md`](thesis/AGENTS.md) — modular Tugas Akhir manuscript (`thesis/manuscript/`, Proposal Bab I–III & Final Report Bab IV–V/Lampiran), functional black-box verification evidence (`thesis/black-box-testing/`), visual assets, presentations, submission snapshots, explainer media, and advisor/examiner correspondence
- [`reference/AGENTS.md`](reference/AGENTS.md) — verified Gold Open Access literature (`reference/citation/`), technical calculation guides (`reference/guides/`), and quarantined student archives
