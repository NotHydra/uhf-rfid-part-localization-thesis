# DOX framework

- DOX is highly performant AGENTS.md hierarchy installed here
- Agent must follow DOX instructions across any edits

<a id="core-contract"></a>

## Core Contract

- AGENTS.md files are binding work contracts for their subtrees
- Work products, source materials, instructions, records, assets, and durable docs must stay understandable from the nearest applicable AGENTS.md plus every parent AGENTS.md above it
- Only Markdown files may be used as informational or semantic inputs anywhere in this repository
- PDF, DOCX, and other binary files are archival or operational artifacts only; agents may retain or use them mechanically, but must not extract facts, requirements, policy, guidance, or other meaning from them
- The root-level duplicate guidance PDFs are subject to the same binary-file restriction
- All AGENTS.md files, DOX contracts, skill instructions, and technical metadata representations must use formal technical English explanatory prose. Quoted exact Indonesian terms, headings, citation forms, and official metadata are permitted literals. Preserve the registered Indonesian thesis title in quotation marks with its English translation.
- Live Markdown under `../kra-traceability-workspace/repository/traceability-docs/` is the project-information authority for KRA Traceability; use it directly rather than copying it into this repository
- Before consuming KRA Traceability information, read `../kra-traceability-workspace/repository/traceability-docs/AGENTS.md`, every applicable child `AGENTS.md` on the path to the source, and any entrypoint those contracts require
- Use `../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/` for business requirements, domain rules, terminology, statuses, gates, and canonical identifiers
- Use `../kra-traceability-workspace/repository/traceability-docs/architecture/system-design/` for technical architecture; use `architecture/api-contract/` as contract authority only after it contains substantive contract Markdown in addition to its `AGENTS.md`
- Preserve upstream identifiers, anchors, ownership, claim statuses, named gates, negative boundaries, and conflicts exactly; missing, gated, contradictory, or unresolved authority remains blocked and must not be inferred or promoted
- `guide/` Markdown governs academic TA rules, writing, and report structure; KRA Traceability Markdown governs project facts; `reference/` materials are supplementary and cannot override either owning authority
- Materials in `reference/temp/`, `reference/itk-students/`, and `reference/other-students/` are strictly excluded and quarantined; agents must not extract facts, requirements, methodology, structure, or citations from them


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

## Hierarchy

- Root AGENTS.md is the DOX rail: project-wide instructions, global preferences, durable workflow rules, and the top-level Child DOX Index
- Child AGENTS.md files own domain-specific instructions and their own Child DOX Index
- Each parent explains what its direct children cover and what stays owned by the parent
- The closer a doc is to the work, the more specific and practical it must be

## Child Doc Shape

- Create a child AGENTS.md when a folder becomes a durable boundary with its own purpose, rules, responsibilities, workflow, materials, or quality standards
- Work Guidance must reflect the current standards of the project or user instructions; if there are no specific standards or instructions yet, leave it empty
- Verification must reflect an existing check; if no verification framework exists yet, leave it empty and update it when one exists

Default section order:
- Purpose
- Ownership
- Local Contracts
- Work Guidance
- Verification
- Child DOX Index

## Style

- Keep docs concise, current, and operational
- Document stable contracts, not diary entries
- Put broad rules in parent docs and concrete details in child docs
- Prefer direct bullets with explicit names
- Do not duplicate rules across many files unless each scope needs a local version
- Delete stale notes instead of explaining history
- Trim obvious statements, repeated rules, misplaced detail, and warnings for risks that no longer exist
- State contracts and specifications positively and definitively (*Positive Canonical Specification*); never resurrect, contrast with, or explain historical superseded terms or fabricate synthetic negative warnings

## Closeout

1. Re-check changed paths against the DOX chain
2. Update nearest owning docs and any affected parents or children
3. Refresh every affected Child DOX Index
4. Remove stale or contradictory text
5. Run existing verification when relevant (including `verify_proposal.py` and `git diff --check` for whitespace hygiene)
6. Report any docs intentionally left unchanged and why

When KRA Traceability information was consumed, also record the consulted upstream Git revision, working-tree state, and consultation date in the owning citation or provenance record.

## User Preferences

- **Student Profile & Author Metadata**:
  - **Student Name**: Rizky Irswanda Ramadhana
  - **NIM**: 11231089
  - **Study Program**: `Informatika`
  - **Department**: `Jurusan Sains, Teknologi Pangan, dan Kemaritiman (JSTPK)` / `Institut Teknologi Kalimantan (ITK)`
  - **Academic Degree**: `Sarjana Komputer (S.Kom)`
  - **Proposal Endorsement Place and Date**: `Balikpapan, 15 September 2026`
  - **Abstract Keywords**:
    - Indonesian: `UHF RFID, RSSI, lokalisasi part, trilaterasi, Log-Distance Path Loss` (using `RSSI`, replacing `area pre-machining` per user's official submitted draft).
    - English: `UHF RFID, RSSI, part localization, trilateration, Log-Distance Path Loss`.
- **TA Working Title**: "Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT Komatsu Remanufacturing Asia" (English translation: "Design and Construction of a UHF RFID-Based Heavy Equipment Part Localization System Using Trilateration and Log-Distance Path Loss Model in the PT Komatsu Remanufacturing Asia Pre-Machining Area"; confirmed working title in Indonesian, locked per user approval).
- **TA Advisors**:
  - **Primary Advisor**: Boby Mugi Pratama, S.Si., M.Han.
  - **Secondary Advisor**: Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.
- **TA Project Topic & Scope**: Focus strictly on the **part localization subsystem** within the **PT Komatsu Remanufacturing Asia Pre-Machining Area**. The Machining Building lies outside the scope of this undergraduate thesis (serving solely as future project context). The primary target output is a **continuous local 2D coordinate $(x,y)$**, not discrete pallet cell classification and not machine queue. Position accuracy is evaluated using Euclidean distance error, MAE, and RMSE. Repeatability precision is evaluated separately through the dispersion of repeated estimates at fixed reference positions. CDF is excluded per advisor alignment.
  - **Physical Dimensions of the Pre-Machining Area**: The active coordinate bounding box is specified as $13.00\text{ m} \times 7.00\text{ m}$ (area $91.00\text{ m}^2$) delimited by $9\text{ cm}$ inward painted floor markings in an open workshop bay environment. These parameters establish the spatial bounding box and local coordinate reference frame $(x,y)$ on $[0, 13.00\text{ m}] \times [0, 7.00\text{ m}]$.
  - **Open Bay Layout Characteristics**: The Pre-Machining Area is an open workshop bay on the factory floor without enclosing walls. Boundaries are delimited entirely by $9\text{ cm}$ floor paint markings, with open perimeter access for forklift / pallet mover circulation and open vertical clearance beneath the active path of an overhead gantry crane. Antenna mounting must never assume enclosing room walls.
- **Methodology & Inference Architecture**:
  - *Industrial Project vs. TA Thesis Scope Separation*:
    1. **Broader Industrial Project (`kra-traceability-workspace`)**: Still maintains **Machine Learning** across the full 7-repository architecture. The dedicated Python spatial inference server (`traceability-inference-server`) hosts both production ML regression models (MLP, SVR, Random Forest) and the deterministic LDPL baseline solver.
    2. **Undergraduate Thesis (TA) Manuscript Scope (`2026-tugas-akhir`)**: Strategically de-scoped from Machine Learning defense to protect academic defense boundaries and align 100% with IoT/hardware advisor expertise. The academic thesis research focuses strictly on physical UHF RFID sensing, RF propagation in metal environments, and continuous 2D coordinate localization using **Log-Distance Path Loss (LDPL) Trilateration (Linear Least Squares / LLS) and Truncated Mean Filtering**. Primary formulations are sourced from Iannizzotto et al. (2022), Jo and Kim (2018), Schyga et al. (2022), Pereira (2025), Dahiya et al. (2026), Yu et al. (2026), and the retained directly relevant sources Stefanoni et al. (2025), Tong et al. (2018), Cannizzaro et al. (2020), Jiang et al. (2020), and Zhang et al. (2021).
  - *Purging of Reference Tags from TA Manuscript*: Passive RFID reference tags are strictly purged from the thesis manuscript, layout blueprints, and bill of materials, as authoritative LDPL trilateration literature utilizes reader antennas as sole anchor nodes. Anchor nodes are strictly the **3 Ant-RC05 reader antennas** (5 dBi RHCP).
  - *Distributed Computing Architecture*: In the thesis system design, spatial coordinate calculations are executed by the dedicated Python spatial inference server communicating with the primary Laravel backend across an **HTTP REST API** adapter boundary (`POST /api/v1/spatial/infer-coordinate`), executing the closed-form LDPL trilateration matrix solver for the thesis and providing ML capability for the broader project.
  - Localization features are derived purely from RFID observations without reliance on business part metadata (material, dimensions, part name).
  - Preprocessing incorporates a sliding time-window ($\Delta t = 2 - 3\text{ s}$) with *Truncated Mean Filtering* that removes 20% of samples from each distribution tail before distance extraction. Tong et al. (2018) supports overlapping time-window segmentation, while Iannizzotto et al. (2022) supports the alpha-trimmed mean formulation and integer rounding. The duration, trimming proportion, and minimum sample count are provisional research parameters subject to field evaluation.
  - Testing encompasses both stationary parts and moving parts (*periodic moving estimation*, not continuous trajectory reconstruction).
  - If observation evidence is insufficient ($< 3$ antennas detected) or matrix residual is excessive ($\sqrt{f(x,y)} > \epsilon_{\max} = 2{,}5\text{ m}$), the system triggers fallback (`INSUFFICIENT_OBSERVATION` or `ANOMALOUS_GEOMETRY`), retaining the *last known coordinate* with status `TERTAHAN` (avoiding forced synthetic estimations or singular matrix crashes). Overhead gantry crane & forklift dynamics are categorized as temporary environmental disturbances in quasistatic conditions with geometric discrepancy threshold $\epsilon_{\max} = 2{,}5\text{ m}$. In manuscript prose, tables, and diagrams, strictly prohibit using raw English database enum literals `CURRENT`, `STALE`, and `UNOBSERVED`. Strictly avoid formulaic enumeration patterns with parenthetical explanations; enforce fluid, direct academic Indonesian phrasing (`status terkini`, `status tertahan`, and `status belum teramati`) in narrative text, and clean uppercase identifiers (`TERKINI`, `TERTAHAN`, `BELUM_TERAMATI`) in diagrams and database schemas.
  - *Dense Part Capacity & Pallet Load Profile*: The Pre-Machining Area accommodates a dense population of parts up to full operational capacity (upper bounded at 100 active tags simultaneously on $1 \times 1\text{ m}$ pallets). Multi-tag density is handled via Gen2 DFSA Q-algorithm anti-collision and tag quieting (Sessions S1/S2/S3), inter-carrier spacing avoiding near-field interaction between tags, and spatial diversity across 3 directional Ant-RC05 antennas. The Chapter 3 evaluation protocol includes a tag density stress test across tiered intervals of 20, 50, up to 100 active tags simultaneously.
  - *Part-Associated Tag Carrier Attachment*: In accordance with canonical architectural decision `DEC-RFID-020`, RFID tags are integrated into a *part-associated tag carrier* (never bolded; use plain italics). Based on field evidence, the carrier is an industrial laminated card with yellow border, attached to heavy steel parts via a wire tie (not a fabric lanyard or polymer pouch). Strictly avoid over-specifying mechanical minutiae or awkward jargon (`laminated hang-tag`, `chamfered corners`, `metal eyelet / mata ayam`, `twist wire / kawat pilin fleksibel`). The carrier bears two thermal salvage stickers (Work Order barcode and Routing / repair detail with machine model, assembly unit, machining instructions, and QR codes) and an on-metal passive UHF RFID tag.
- **Supporting System Engineering**:
  - The end-to-end supporting system architecture encompasses 7 canonical repositories:
    1. `traceability-docs`: Authority for system architecture specifications, DDD, domain models, API contracts, and the Requirement Traceability Matrix (RTM).
    2. `traceability-application-server`: Modular monolith backend in Laravel 13 (PHP 8.4, PostgreSQL 18, Redis 8.8 / Horizon, MQTT Mosquitto ingress broker).
    3. `traceability-inference-server`: Dedicated Python spatial inference microservice (FastAPI, UV, containerized) executing spatial algorithms via HTTP REST.
    4. `traceability-model`: Research environment for observation data pipelines, LDPL baseline experiments, and ML models for the broader project.
    5. `perangkat-ura4-edge`: Native Android Kotlin background service running on the fixed Chainway URA4 reader for observation aggregation.
    6. `traceability-hw-vx6346kl-v1-edge`: Python edge daemon on Mini-PC controlling the Main Gate reader.
    7. `perangkat-tc21-r6-edge`: Native Android Kotlin application on the Zebra TC21 connected to Chainway R6 BLE RFID companion sled.
  - *Handheld Registration Device Specification*: Zebra TC21 mobile computer paired via BLE with Chainway R6 UHF RFID sled dedicated specifically to initial part registration and linking (not part of the continuous localization subsystem).
  - *BLE RFID Companion Lifecycle & Wake-on-Trigger Invariant*: Maintained via Android Foreground Service of type `connectedDevice`.
  - *Action Verification Policy Invariant (`DEC-AUTH-010`, `BR-AUTH-001`, `BR-AUTH-002`)*: Independent configuration for `LOGIN` and `RFID_LINK`.
- **Academic Proposal Phase Boundary & Guidelines**:
  - The undergraduate thesis proposal adheres to the ITK 2025 Project scheme (`guide/Template_Laporan_TA_2025_PROYEK_FIX.md`). The current phase is strictly bounded to drafting the Proposal manuscript (Chapters 1, 2, and 3); do not begin software or hardware implementation code before this phase is approved.
  - Partner Identity: The partner company name is **PT Komatsu Remanufacturing Asia** (KRA) across the thesis title and text (user explicitly authorized lifting the PT XYZ pseudonym); unavailable quantitative business metrics or operational statistics are strictly stated as not presented (`tidak disajikan dalam penelitian ini`, strictly purging `tidak difabrikasi`).
- **Hardware Availability & Canonical Nomenclature**: The selected fixed-reader variant is the **Chainway URA4 running Android 13** (canonical nomenclature; synthetic variant suffix `(A13)` is strictly prohibited). The physical reader is currently on order. Architectural design, experimental procedures, and initial verification utilize mock/emulated ingress strategies while preserving formal hardware commissioning gates.
  - *Main Gate Reader Demarcation Invariant*: The Main Gate checkpoint reader is canonically designated as **Electron HW-VX6346KL-V1** (controlled via Python edge daemon on Mini-PC `traceability-hw-vx6346kl-v1-edge`). It is mentioned briefly in the proposal manuscript (Subchapters 1.4 and 3.4) strictly as external context for factory-level building presence, and explicitly bounded as outside the undergraduate thesis scope. It must never be listed in the thesis Bill of Materials (Tabel 3.3).
### Anti-Assumption List (DOX Guardrails)
Agents/LLMs are strictly prohibited from violating the following 44 guardrails:
1. Returning `machine queue` as the primary location state.
2. Using the term `antrean mesin` (machine queue) as the current localization state.
3. Treating the Machining Building as part of the undergraduate thesis scope.
4. Conflating the project-wide scope with the undergraduate thesis scope.
5. Using pseudonymized partner names in the manuscript (user explicitly authorized and confirmed using PT Komatsu Remanufacturing Asia across the proposal manuscript and official profile).
6. Fabricating quantitative business data or statistics that are not available.
7. Assuming reference tags determine target coordinates directly (LANDMARC assumption).
8. Re-introducing auxiliary reference features without explicit user instruction.
9. Equating automatic recalibration with full model retraining.
10. Locking the final ML algorithm prior to PoC / experimental evaluation.
11. Locking the final preprocessing or feature engineering schema prior to PoC.
12. Locking the number or positions of antennas prior to site survey and PoC.
13. Locking the number or arrangement of reference tags prior to site survey and PoC.
14. Establishing the ~1 meter reference tag distance hypothesis as a rigid final requirement.
15. Locking the periodic update interval or default recalibration interval.
16. Assuming a fixed tag orientation.
17. Including part business metadata (material, dimensions, part name) in model inference features.
18. Relying on random sample splitting as the sole evidence of model generalization.
<a id="design-evidence-status"></a>

19. Claiming implementation or deployment status for designs that remain planned or gated.
20. Specifying claimed target accuracy or error thresholds without actual empirical evidence.
21. Treating moving part localization as continuous trajectory reconstruction.
22. Excising discussions of server/IoT/application architecture entirely from the thesis manuscript.
23. Dominating Chapter 2 with generic IoT theory that does not directly support localization.
24. Referring to Pre-Machining as an informal term (Pre-Machining is an official canonical term).
<a id="open-workshop-layout"></a>

25. Assuming the Pre-Machining Area has enclosing room walls (the area is an open workshop bay bounded by 9 cm floor paint markings; hardware mounting utilizes building structural steel columns or perimeter posts).
26. Apply [Git governance](#git-governance), preserving all existing staged changes.
27. Presenting the selected localization method as an infallible silver bullet / confirmation bias (must include physical compromise analysis, perimeter structural column spatial decoupling weaknesses, and mandatory non-complex baseline benchmark evaluation in Chapter 3).
28. Apply [the retained citations guardrail](MANUSCRIPT_RULES.md#citations-citing-reference-literature-published-prior-to-2018-all-cited-literature-must-satisfy-the-publ).
29. Altering the continuous coordinate estimation formulation $(x,y)$ into discrete pallet cell/grid classification (such as Pallet-Level Hit Rate), or committing to a k-NN/Bayesian model prior to empirical PoC evaluation.
30. Apply [the retained citations guardrail](MANUSCRIPT_RULES.md#citations-citing-referencing-or-including-literature-behind-a-paywall-or-subscription-gate-such-as-non).
31. Apply [the retained visuals guardrail](MANUSCRIPT_RULES.md#visuals-using-text-based-ascii-art-diagrams-plantuml-or-non-code-graphic-formats-all-architecture).
32. Displaying internal business rule or architectural identifiers (such as `BR-*`, `UC-*`, `DEC-*`, `ADR-*`, `FR-*`, `NFR-*`) on user-facing interfaces (UI/UX) of mobile Android clients or web frontends. All labels, workflow titles, warning dialogs, validation messages, and toasts must be rendered in clean, contextual operational language without exposing internal traceability notations.
33. Assuming Action Verification for `RFID_LINK` must always trigger facial biometrics or password prompts (facial biometrics is standard/primary for `LOGIN`, but optional for shop-floor `RFID_LINK` operations to maintain part-linking throughput; all action policies must be independently configurable via policy versions, where `RFID_LINK` supports all 4 combinations including `method_path: NONE` / `METHODLESS_SESSION_ONLY`, whereas `LOGIN` must maintain at least 1 active method per `DEC-AUTH-010` and `BR-AUTH-001`).
34. Using, extracting, citing, or referencing information, data, structure, or text from `reference/temp/`, `reference/itk-students/`, and `reference/other-students/` (all files in these directories are strictly quarantined and blacklisted from semantic inputs and research).
35. Use formal technical English explanations in contracts, skills, and metadata. Quoted exact Indonesian terms, headings, citation forms, and official metadata are permitted literals; authentic campus guidance in `guide/` retains its original wording.
36. Apply [the retained terminology guardrail](MANUSCRIPT_RULES.md#terminology-using-prohibited-english-terms-open-bay-engineering-constraints-overhead-gantry-crane-mutua).
37. Apply [the retained prose guardrail](MANUSCRIPT_RULES.md#prose-inserting-redundant-english-parenthetical-glosses-in-manuscript-narrative-prose-when-cl).
38. Apply [the retained evidence status guardrail](MANUSCRIPT_RULES.md#evidence-status-using-absolute-deterministic-claim-verbs-menjamin-memastikan-dapat-dipertahankan-secara-kons).
39. Apply [the retained visuals guardrail](MANUSCRIPT_RULES.md#visuals-fabricating-custom-mock-diagrams-or-synthetic-mermaid-charts-for-theoretical-concepts-such-as).
40. Apply [the retained visuals guardrail](MANUSCRIPT_RULES.md#visuals-fabricating-false-research-documentation-claims-for-synthetic-or-ai-generated-scenario-visuals).
41. Executing `git add` (staging) or `git restore --staged` / `git reset` (unstaging) without explicit, direct human instructions in the current chat turn.
42. Using the abstract buzzword `interoperabilitas` to describe internal software communication contracts between system components (use concrete functional descriptions such as `keandalan pertukaran data antarkomponen`).
43. Using rigid machine-translated abstract subjects (`Penerapan ... menjaga`, `Standarisasi ... menjaga`) or generic spatial/middleware jargon (`lantai produksi`, `lantai kerja`, `area kerja`, `objek pemantul`, `isolasi fungsional`) in proposal prose (apply Pola 128 and Pola 129 in [MANUSCRIPT_RULES.md](MANUSCRIPT_RULES.md)).
44. Using awkward literal Indonesian calques followed by redundant parenthetical English terms (such as *tumpukan teknologi perangkat lunak (*software tech stack*)* or *penentuan posisi dalam ruangan (*indoor localization*)*) when direct international technical terms in italics are clearer, using rigid mathematical set-builder notation ($d_k \in \{...\}$) in narrative procedure descriptions, using colloquial engineering jargon like *rugi-rugi*, or violating the prohibited term *basis data* in favor of *database* (apply Pola 136 and Pola 137 in [MANUSCRIPT_RULES.md](MANUSCRIPT_RULES.md)).


### Tool Execution & Cross-Repo Operations
1. **Cross-Repository Execution**: When running `run_command` to read or verify sibling repo `../kra-traceability-workspace/repository/traceability-docs/`, always use `BypassSandbox: true` to avoid sandbox isolation, while strictly ensuring `Cwd` remains within the workspace `<repo-root>`.
2. **Script Execution Best Practice**: Avoid inline `python3 -c "..."` with double quotes for text or regex parsing containing backticks or dollar signs due to bash expansion errors. Use script files in `scratch/` or invoke scripts from `.agents/skills/traceability-audit/`.
3. **Link & Canonical Integrity Verification**: Every change to the domain map or architecture must be cross-validated against 236 canonical items and 236 RTM rows (`23_requirement_traceability_matrix.md`) with 0 broken links.
4. **Tool ArtifactMetadata Boundary**: Do not include the `ArtifactMetadata` parameter in `write_to_file` when creating code or manuscript files in workspace project directories (`proposal/`, `.agents/`, etc.). `ArtifactMetadata` is valid only for artifacts saved in the brain directory (`<appDataDir>/brain/<conversation-id>/`).
6. **LaTeX Escape & Control Character Safety**: When writing or editing Markdown files containing LaTeX mathematical formulas (`$...$`), never allow escape characters to decompose into ASCII control characters (`\t`, `\x07`, etc.). Text processing scripts must use raw strings (`r"..."`) or double escape (`\\text`). All Markdown files must be free of ASCII control characters `ord(c) < 32` except newline (`\n`).
7. **Prohibited & Ubiquitous Language Invariant**: Strictly prohibited from using the terms `machine queue` or `antrean mesin` as physical location status, machine work queue, or operational boundary across all documents (proposal, final report, use cases, and system design). Use canonical terminology: `destination machine`, `allocated destination list`, or `machine staging area` / `bay`. The word `queue` is permitted only for technical software queues (`consumer queue`, `signal queue`, `task queue`) or when specifically discussing the secondary semantic projection gated under `OI-AREA-001`.
8. **Cross-Repository Link Path Depth Invariant**: When creating or updating relative Markdown links from subdirectories of `2026-tugas-akhir` (such as `reference/`, `proposal/`, `.agents/`) targeting the sibling repository at `../kra-traceability-workspace/`, accurately account for relative path depth relative to the calling file (e.g., files inside `reference/` must use `../../kra-traceability-workspace/...`, whereas files at the root use `../kra-traceability-workspace/...`). Never assume all relative links are computed from the working root directory.
9. **Hardware Datasheet Environmental Contextualization Invariant**: When citing hardware mounting options or capabilities from manufacturer datasheets (such as wall-mount options for the Ant-RC05 antenna), always include real physical implementation context for the PT Komatsu Remanufacturing Asia Pre-Machining Area (mounting on perimeter structural steel columns or perimeter barrier posts) to enforce [open workshop layout](#open-workshop-layout) (*open bay layout without enclosing walls*).
10. **Punctuation & Em-Dash Anchor Compatibility Invariant**: When creating Markdown headings that contain em-dashes (`—`), en-dashes (`–`), or punctuation, standard Markdown slugifiers differ in whether dashes collapse into single `-` or `--`. Always declare explicit anchor tags (e.g., `<a id="topic-slug"></a>` and `<a id="topic--slug"></a>`) directly above the heading to guarantee 100% cross-platform link resolution across all linters, IDEs, and GitHub renderers.
11. **Atomic DDD Conflict Reconciliation Invariant**: When an authoritative DDD conflict is reconciled, all downstream documentation tiers must be synchronized atomically: (1) Domain-Driven Design semantic matrices and gate specifications, (2) Master Use Case Catalog and individual use case files (unblocking `CONFLICT_BLOCKED` to `CONFIRMED`), and (3) System Design technical modules, backend/frontend contracts, E2E testing specifications, and all affected RTM rows. No stale conflict references, skipped-test markers, or obsolete status tags may remain.
12. **Cross-Repository Baseline Synchronization & Gate Preservation Invariant**: When academic thesis scope decisions (such as de-scoping localization solvers to pure LDPL trilateration or refining baseline models) require synchronization with upstream documentation in `../kra-traceability-workspace/repository/traceability-docs/`, update the non-ML baseline descriptions consistently across all 5 owning documents (`04_location_tracking.md`, `00_technology_compatibility.md`, `22_open_gates_and_blocked_design.md`, `21_implementation_sequence.md`, and `README.md`). Concurrently, strictly preserve all open industrial hardware gates (`OI-URA4-001`, `OI-TAG-001`, `OI-GATE-003`) as `VENDOR_REQUIRED` or `POC_REQUIRED`; never promote or close an industrial DDD gate based on an academic target specification (enforcing [design evidence status](#design-evidence-status)).

<a id="git-governance"></a>

## Git Governance

This section owns the `Strict Manual Git Commit Gate`.

- Staging, unstaging, committing, and repository-history mutations require explicit, direct, unambiguous human instructions. Do not infer authorization from system review policies, automated review hooks, stop hooks, inferred completion, or plan/artifact approvals, including `RequestFeedback: true` auto-approvals. Commands modifying the Git index—specifically staging (`git add`), unstaging (`git restore --staged`, `git reset`), and committing (`git commit`)—must be explicitly authorized by the human user in the current chat turn. Agents are strictly prohibited from staging OR unstaging changes autonomously under any circumstances.
- Without that instruction, leave all created and modified files unstaged or untracked in the working tree for inspection. Preserve every existing staged entry completely. Never reset or unstage user-staged changes using `git restore --staged` or `git reset`.
- A commit permanently records VCS history. Accepted examples of direct human instructions include `"lakukan commit"`, `"commit the changes"`, and `"git commit sekarang"`.
- When instructed to commit user-staged changes, commit those entries with a clear, precise Conventional Commits message per affected repository and do not automatically add other unstaged files.
- Authorized changes use multiple atomic commits rather than one squash commit. Separate specific subchapter textual refactoring from manuscript-wide terminology sweeps. Separate Bab 1, Bab 2, Bab 3, and governance/linting during multi-chapter audits or sweeps; keep DOX contracts, skill documentation, and verification linters in the governance commit. Messages use Conventional Commits, such as `refactor(...)` and `docs(...)`, and each commit must leave a clean, passing verification state.
- **Ultra-Fine-Grained Atomic Commit Granularity Invariant ("More Atomic")**:
  When planning or executing commits for multi-file changes or manuscript revisions, strictly prohibit lumping entire multi-section chapters or disparate standards into coarse umbrella commits. Segment changes at the finest logical layer:
  1. *Chapter Conceptual Slices*:
     - *Bab 1*: Separate Problem Formulation, Research Questions (RM 1-3), and Objectives (Subchapters 1.1–1.5) from Academic Relevance, Research Framework, Industrial Partner Profile, and Chapter Master (1.6–1.8, `BAB_1.md`).
     - *Bab 2*: Separate Physical Principles, UHF RFID Theory, Circular Polarization, and Harsh Metallic Environment (Subchapters 2.1–2.4) from Mathematical Formulations, LLS Matrix Inversion Full-Rank Proofs, Geometric Discrepancy Threshold, Tiered Tag Density Metrics, and Chapter Master (2.5–2.6, `BAB_2.md`).
     - *Bab 3*: Separate Experimental Workflow, Calibration Procedures, Two-Scenario Spatial Testing, and Tiered Tag Density Intervals (Subchapters 3.1–3.3) from System Architecture Design, Status `TERTAHAN` Fallback Logic, Hardware/Software Bill of Materials, and Chapter Master (3.4–3.5, `BAB_3.md`).
  2. *Visual & Diagram Assets*: Separate each architectural or spatial diagram into its own commit containing its vector source (`.drawio`) and generated bitmap assets (`.png`), never combining multiple independent diagrams.
  3. *Rules, Standards & Skills*: Commit each rule or operational skill as an independent single-file commit when governing distinct domain boundaries (e.g. design system, dev server ergonomics, container verification, edge fleet triage, domain negative boundaries).
  4. *Preliminaries*: Separate narrative front-matter (Abstracts in Indonesian & English, Approval Sheet, Foreword) from structural lists and bibliography (`DAFTAR_GAMBAR.md`, `DAFTAR_NOTASI.md`, `DAFTAR_PUSTAKA.md`).
  5. *Submission Bundles vs. Correspondence*: Separate official submission PDF release bundles from human communication drafts (examiner email drafts).
- Retain the existing pathspec instruction for manually staged multi-chapter changes: use `git commit <paths> -m "..."` chapter by chapter without resetting or unstaging the index. Its relationship to the staged-only instruction remains an unresolved operational ambiguity in [pending conflicts](#pending-conflicts); neither instruction authorizes adding unrelated working-tree content.

Original locators: root `AGENTS.md:21,237,245`, guardrail 26, proposal `AGENTS.md:28,39`, drafting item 42 (Pola 32) and §7, traceability §§6/8, and session-resume §§3/4, in the pre-consolidation snapshot.

<a id="location-terminology"></a>

## Location Terminology

<a id="location-terminology-prose"></a>

<a id="prose-old-draft-purging-protocol"></a>

*Old Draft Purging Protocol*: When adapting historical drafts, thoroughly purge all mentions of `machine queue` or `antrean mesin`;

Original locators: `AGENTS.md:177`.

<a id="location-terminology-status-positive-canonical-specification"></a>

Positive Canonical Specification:
State active contracts, physical bounds, and architectures positively and definitively. Strictly purge historical superseded terms (`machine queue`, `antrean mesin` as physical location/staging) and avoid negative contrast phrasing (*"bukan representasi antrean mesin"*). Do not include historical evaluations or justifications for rejected hardware alternatives (such as Zebra ATR-7000 ceiling beamformer or Raspberry Pi 5 SBC); state the selected and approved hardware architecture (Chainway URA4 Android 13 and Ant-RC05 antennas) positively and canonically.

Original locators: `.agents/skills/proposal-drafting-ops/SKILL.md:58 (item 6)`.

<a id="pending-conflicts"></a>

## Pending Instruction Conflicts

The following differing prescriptions remain retained. Consolidation does not select a winner, establish scientific support, commission hardware, or authorize binary semantic inspection or Git operations. Resolve each conflict explicitly before dependent work.

| Topic | Retained prescriptions and owners |
|---|---|
| Cable lengths | Proposal chapter structure and drafting §8 specify 5 m and 10 m; drafting Pola 95 prohibits 10 m; proposal Pola 95 specifies nominal 5 m. |
| Antenna geometry | Drafting Pola 95 retains its west-column coordinates and guaranteed reach; proposal Pola 95 and the relocated root terminology clause retain the 3.4 m candidate, arithmetic margin, and field gates. |
| Chapter 2 figures | Drafting Pola 63/65 prescribe eight; root/proposal clauses prescribe nine. The existing verifier's eight-figure result does not resolve policy. |
| Diagram formats | Shared visual rules mandate Mermaid and prohibit non-code formats; proposal contracts prescribe Draw.io, CAD, and AI images. Format exceptions remain undecided. |
| Processing flowcharts | Proposal Chapter 3 structure removes redundant processing flowcharts; its deduplication rule and drafting Pola 94 delegate them to §3.3.2. |
| Control characters | Shared mathematics and drafting §3 retain newline/carriage-return allowances; root tool safety and proposal verification permit newline only. |
| LLS attribution | Shared terminology/claim rules prescribe Stefanoni; proposal method guidance and drafting Pola 66 assign circle subtraction and matrix derivation to Jo and Kim. Historical source audits remain evidence, not adjudication by this consolidation. |
| Commit mechanics | Root Git governance retains pathspec commit examples and the instruction to commit only user-staged changes. These mechanics remain ambiguous. |
| Binary/session inspection | Drafting conversion and session JSONL inspection procedures remain documented, subject to root Markdown-only authority and an explicit task-specific user exception for semantic inspection. |
| Additional literal discrepancies | Original drafting patterns retain old table-number examples, `lantai produksi`, `lingkaran jarak`, and rigid capacity wording where present; differing proposal/root wording remains retained with its original applicability. These differences do not authorize restoring those terms to manuscript content. |

Consult [proposal contracts](proposal/AGENTS.md), the [drafting pattern inventory](.agents/skills/proposal-drafting-ops/SKILL.md#2-governing-manuscript-policy), [shared manuscript rules](MANUSCRIPT_RULES.md), and [Git governance](#git-governance) for the complete retained clauses.

## Child DOX Index

- [`.agents/AGENTS.md`](.agents/AGENTS.md) — owns local skill maintenance, dependency discovery, command context, and tool side-effect boundaries
- [proposal/AGENTS.md](proposal/AGENTS.md) — owns modular proposal manuscripts, chapter compilation, bibliography, and academic drafting verification
- [guide/AGENTS.md](guide/AGENTS.md) — owns official TA guidance, Markdown transcriptions, and report templates under `guide/`
- [reference/AGENTS.md](reference/AGENTS.md) — owns project research, evidence sources, provenance, and citation records under `reference/` (excluding quarantined `temp/`, `itk-students/`, and `other-students/`)
- [MANUSCRIPT_RULES.md](MANUSCRIPT_RULES.md) is root-owned; read its relevant sections for every manuscript or report task, together with the applicable subtree contract. Missing dependencies block dependent work.
- Root-owned files include repository configuration, root-level project documentation, and root-level archival or operational artifacts
