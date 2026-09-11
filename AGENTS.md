# DOX framework

- DOX is highly performant AGENTS.md hierarchy installed here
- Agent must follow DOX instructions across any edits

## Core Contract

- AGENTS.md files are binding work contracts for their subtrees
- Work products, source materials, instructions, records, assets, and durable docs must stay understandable from the nearest applicable AGENTS.md plus every parent AGENTS.md above it
- Only Markdown files may be used as informational or semantic inputs anywhere in this repository
- PDF, DOCX, and other binary files are archival or operational artifacts only; agents may retain or use them mechanically, but must not extract facts, requirements, policy, guidance, or other meaning from them
- The root-level duplicate guidance PDFs are subject to the same binary-file restriction
- All AGENTS.md files, DOX contracts, skill instructions, and technical metadata representations must be authored strictly in 100% formal, technical English; mixed-language text is prohibited. The officially registered Indonesian thesis title in quotation marks, accompanied by its English translation, is the sole permitted exception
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
5. Run existing verification when relevant
6. Report any docs intentionally left unchanged and why

When KRA Traceability information was consumed, also record the consulted upstream Git revision, working-tree state, and consultation date in the owning citation or provenance record.

## User Preferences

- **TA Working Title**: "Rancang Bangun Sistem Lokalisasi Part Berbasis UHF RFID dan Machine Learning untuk Estimasi Koordinat Dua Dimensi pada Area Pre-Machining PT XYZ" (English translation: "Design and Construction of a UHF RFID and Machine Learning-Based Part Localization System for Two-Dimensional Coordinate Estimation in the PT XYZ Pre-Machining Area"; confirmed working title in Indonesian as officially registered with ITK, locked without modification from non-ML baseline additions).
- **TA Project Topic & Scope**: Focus strictly on the **part localization subsystem** within the **PT XYZ Pre-Machining Area**. The Machining Building lies outside the scope of this undergraduate thesis (serving solely as future project context). The primary target output is a **continuous local 2D coordinate $(x,y)$**, not discrete pallet cell classification and not machine queue. Model performance is evaluated purely using continuous Euclidean distance error metrics (MAE, RMSE, CDF / percentiles P50/P90/P95).
  - **Physical Dimensions of the Pre-Machining Area**: Outer length $\pm 13.249\text{ m}$ and outer width $7.176\text{ m}$ (gross area $\approx 95.08\text{ m}^2$). The perimeter border stroke has a thickness of $9\text{ cm}$ ($0.09\text{ m}$) inward, yielding a net effective working area of $13.069\text{ m} \times 6.996\text{ m}$ ($\approx 91.43\text{ m}^2$). These parameters establish the spatial bounding box and local coordinate reference frame $(x,y)$.
  - **Open Bay Layout Characteristics**: The Pre-Machining Area is an open workshop bay on the factory floor without enclosing walls. Boundaries are delimited entirely by $9\text{ cm}$ floor paint markings, with open perimeter access for forklift / pallet mover circulation and open vertical clearance beneath the active path of an overhead gantry crane. Antenna and reference tag mounting must never assume enclosing room walls.
- **Methodology & Inference Architecture**:
  - Machine Learning is a mandatory component for continuous coordinate estimation $(x,y)$ (final algorithm TBD / PoC benchmark).
  - *Non-Machine Learning Baseline Benchmark*: In accordance with objective research principles (Guardrail #27), the system includes a **single non-ML baseline method** for comparison in Chapter 3 testing: **Log-Distance Path Loss (LDPL) Trilateration** based on *Linear Least Squares* (LLS) using observations from 3 Ant-RC05 antennas (referencing formulations from Stefanoni et al., 2025 and Shi et al., 2019). Alternative non-ML methods such as Weighted Centroid Localization (WCL) or non-ML k-NN Fingerprinting are formally rejected due to centroid shrinkage bias and spatial resolution disparity. This baseline empirically demonstrates the failure of free-space theoretical propagation models in metal-dense industrial environments and quantifies the accuracy gain delivered by Machine Learning.
  - The localization inference model is planned to run on a **dedicated Python inference server** decoupled from the primary Laravel backend, communicating across an **HTTP REST API** adapter boundary.
  - Model inference features are derived purely from RFID observations without reliance on business part metadata (material, dimensions, part name).
  - Heterogeneous unseen-part generalization must be evaluated with disjoint physical part identities ($Part_{train} \cap Part_{test} = \emptyset$).
  - Testing encompasses both stationary parts and moving parts (*periodic moving estimation*, not continuous trajectory reconstruction).
  - If observation evidence is insufficient, the system retains the *last known coordinate* and flags it with `STALE` status (avoiding forced synthetic estimations).
  - *Environmental Recalibration*: Reference tags remain permanently installed for periodic/manual environmental recalibration; candidates are validated prior to activation; the legacy model remains active if a candidate is rejected; the auxiliary reference features approach (concatenating target RSSI + reference RSSI) is formally discarded.
  - *Reference Tag Deployment & Operational Constraints*: Considering parts are placed on pallets measuring $\pm 1 \times 1\text{ m}$ and transported by forklifts / pallet movers, reference tags are strictly prohibited on open floor surfaces where they risk being crushed by heavy vehicle wheels or obstructed by metal plates/pallets. The baseline physical deployment recommendation is **12 to 16 on-metal reference tags** utilizing vertical elevated mounting ($\pm 0.8 - 1.2\text{ m}$ above the floor) on perimeter structural steel columns of the building and/or perimeter boundary posts / pallet block dividers (never on room walls due to the open bay layout). This scheme ensures forklift traffic corridors remain completely unobstructed while balancing workshop spatial resolution (referencing test area scales in Xu et al., 2018 and Shi et al., 2019) and preventing computational overhead and RFID signal collisions (referencing Jiang et al., 2020).
  - *Dense Part Capacity & Pallet Load Profile*: The Pre-Machining Area is designed to accommodate an operational capacity of up to **$\pm 100\text{ parts}$ simultaneously**, with highly heterogeneous pallet load profiles (ranging from a single large steel part per pallet to more than a dozen smaller parts clustered on a single $\pm 1 \times 1\text{ m}$ pallet). Technical consequences and reliability guarantees:
    1. Dense multi-tag reading is supported by standard EPCglobal Gen2 / ISO/IEC 18000-63 anti-collision protocols based on *Dynamic Framed Slotted ALOHA* (DFSA) and the Q-algorithm ($Q \approx 5 - 6$ with theoretical cycle durations $\approx 0.25 - 0.5\text{ s}$) alongside *tag quieting* mechanisms (Sessions S1/S2/S3 with *Inventoried Flag* transitions $A \to B$) that prevent RF channel congestion (referencing experimental evidence in Jiang et al., 2020);
    2. Physical distances between tag carriers on palletized parts naturally exceed $> 10 - 20\text{ cm}$, remaining well above the critical near-field mutual coupling threshold ($< 12.7\text{ mm}$), so inter-tag frequency detuning is negligible;
    3. Effective read rates of the Chainway URA4 reader (Impinj Indy R2000, 100–300 tags/s in industrial environments) paired with a time-window aggregation mechanism ($\pm 2 - 3\text{ s}$) in the Laravel worker provide a $400\% - 1000\%$ time safety margin (4–8 repeated scan cycles) before forwarding observation evidence to the Python spatial inference server;
    4. Heavy metallic shadowing is mitigated through spatial diversity provided by 3 directional Ant-RC05 antennas along the perimeter (utilizing 3 active ports on the 4-port fixed Chainway URA4 reader, with the 4th port disabled via software and/or terminated with a $50\ \Omega$ dummy load);
    5. Smaller parts sharing the same pallet naturally form pallet-level coordinate clusters, while temporarily obstructed parts are handled consistently through `CURRENT` vs `STALE` status transitions (`BR-LOC-004`);
    6. The Chapter 3 evaluation protocol includes a tag density stress test across intervals of 20, 50, up to $\pm 100$ parts.
  - *Part-Associated Carrier Attachment*: In accordance with canonical architectural decision `DEC-RFID-020`, RFID tags are not glued or bolted directly to bare metal part surfaces, but are integrated into a *part-associated carrier* (housing the Disassembly label with `NO/IDEN`, the WO label, and the RFID tag) attached to the part via a lanyard/strap. Physical consequences: tags experience free dynamic rotation on the hanging strap and remain in close proximity to the steel part surface, making circular polarized reader antennas (RHCP) and on-metal (anti-metal) tag construction absolute prerequisites for reliable reading.
- **Supporting System Engineering**:
  - The end-to-end supporting system architecture encompasses 7 canonical repositories:
    1. `traceability-docs`: Authority for system architecture specifications, DDD, domain models, API contracts, and the Requirement Traceability Matrix (RTM).
    2. `traceability-application-server`: Modular monolith backend in Laravel 12 (PHP 8.4, PostgreSQL 18, Redis 8.8 / Horizon, MQTT Mosquitto ingress broker).
    3. `traceability-inference-server`: Dedicated Python spatial inference microservice (FastAPI, UV, containerized) for continuous coordinate estimation $(x,y)$ via HTTP REST.
    4. `traceability-model`: Machine Learning research environment, observation data pipelines, non-ML baseline experiments (LDPL-LLS Trilateration) vs ML models, and recalibration workflows.
    5. `perangkat-ura4-edge`: Native Android Kotlin background service running on the fixed Chainway URA4 reader (via Chainway SDK) for Pre-Machining Area RFID observation aggregation.
    6. `traceability-hw-vx6346kl-v1-edge`: Python edge daemon on a standalone Mini-PC controlling the integrated Electron HW-VX6346KL-V1 reader at the Main Gate via TCP socket / serial RS-232.
    7. `perangkat-tc21-r6-edge`: Native Android Kotlin application on the Zebra TC21 mobile computer connected to the Chainway R6 BLE RFID companion sled for field part registration.
    *(Note: `traceability-prototype-registration` is maintained strictly as an isolated exploratory early prototype sandbox).*
  - *Handheld Registration Device Specification*: The official handheld mobile computer deployed for shop-floor part registration and linking is the **Zebra TC21** (TC21), paired wirelessly via Bluetooth Low Energy (BLE) with the **Chainway R6** UHF RFID companion reader sled (`perangkat-tc21-r6-edge`). The handheld computing terminal is manufactured by Zebra Technologies, whereas Chainway manufactures the companion R6 RFID sled. Apply *Positive Canonical Specification*: state active hardware facts directly without resurrecting historical terms or constructing synthetic name combinations.
  - *BLE RFID Companion Lifecycle & Wake-on-Trigger Invariant*: In the Android edge application connected to the BLE RFID sled (Zebra TC21 / Chainway R6), the BLE GATT connection must be maintained persistently in the background using an Android Foreground Service of type `connectedDevice` (compliant with Android 14+ / API 34). The system must implement dual-listener trigger routing:
    1. *Active Activity Listener*: Handled by the currently active foreground Activity (`onResume`/`onPause`) for operational execution (e.g., RFID tag reading).
    2. *Global Background Listener*: Handled by the Foreground Service when the application is backgrounded or the screen is locked. When the gun trigger is pulled, the service must wake the screen (`PowerManager.SCREEN_BRIGHT_WAKE_LOCK or ACQUIRE_CAUSES_WAKEUP`), enable `setShowWhenLocked(true)` and `setTurnScreenOn(true)` on the main Activity, launch the task with `FLAG_ACTIVITY_NEW_TASK or FLAG_ACTIVITY_CLEAR_TOP`, utilize `SYSTEM_ALERT_WINDOW` permissions (*Display over other apps*) for instantaneous display, and provide a maximum-priority fallback notification with `fullScreenIntent` to overcome Android 10–15 Background Activity Launch (BAL) restrictions.
  - *Action Verification Policy Invariant (`DEC-AUTH-010`, `BR-AUTH-001`, `BR-AUTH-002`)*:
    Within the Action Verification module architecture and configuration:
    1. Verification policies must be independently configurable for each supported action context (`LOGIN`, `RFID_LINK`).
    2. In the `LOGIN` action context, biometric face verification functions as the standard/primary method on standard terminal operations to guarantee the physical presence of the operator at shift start, with IAM password fallback. `LOGIN` must maintain at least one active verification method (`login_face_enabled` or `login_password_enabled`); disabling both methods (`NONE`) is strictly prohibited and must be rejected by system validation.
    3. In operational shop-floor action contexts (`RFID_LINK` for new part registration and damaged tag replacement), biometric face verification is **optional** to prevent throughput bottlenecks during physical tag linking. The system can independently configure Face Biometrics, Password Fallback, Both, or Both Disabled (`method_path: NONE` / `METHODLESS_SESSION_ONLY`). When both methods are disabled, part registration authorization is granted immediately based on the operator's authenticated session and `RFID_LINK` capability without triggering camera capture (CameraX) or password prompts, while an action verification token (`attempt_token`) is still issued and recorded in the audit trail.
  - *UI Parity & Action Policy Guard Invariant*:
    In policy administration interfaces (such as `Policy.vue`):
    1. All supported action contexts (`LOGIN`, `RFID_LINK`) must maintain equal visual parity, including independent toggle controls and reactive Effective Mode Indicator cards detailing real-time operational impacts.
    2. The interface must enforce proactive client-side guards that disable the publish button and present contextual warning alerts if an administrator selects an invalid policy configuration (e.g., disabling both verification methods on `LOGIN`).
  - This device-to-server architecture is documented with concise functional brevity to support RFID observation data flows so the majority of scientific methodology remains centered on ML localization and recalibration.
- **Academic Proposal Phase Boundary & Guidelines**:
  - The undergraduate thesis proposal adheres to the ITK 2025 Project scheme (`guide/Template_Laporan_TA_2025_PROYEK_FIX.md`). The current phase is strictly bounded to drafting the Proposal manuscript (Chapters 1, 2, and 3); do not begin software or hardware implementation code before this phase is approved.
  - Approved Chapter 2 Final Structure (User Approved): 2.1 Previous Studies (*Penelitian Terdahulu*); 2.2 UHF RFID Technology (*Teknologi UHF RFID*); 2.3 Internet of Things and Localization System Integration (*Internet of Things dan Integrasi Sistem Lokalisasi*); 2.4 UHF RFID and Machine Learning Based Part Localization (*Lokalisasi Part Berbasis UHF RFID dan Machine Learning*); 2.5 Localization Objects and Environment (*Objek dan Lingkungan Lokalisasi*); 2.6 RFID Observation Processing for Location Estimation (*Pengolahan Observasi RFID untuk Estimasi Lokasi*); 2.7 Reference Tag Based Localization System Recalibration (*Recalibration Sistem Lokalisasi Berbasis Reference Tag*); 2.8 Localization System Testing and Evaluation (*Pengujian dan Evaluasi Sistem Lokalisasi*).
  - Project Schedule: Spans calendar year **2026** (Phases 1–5: July 13, 2026 to November 17, 2026).
  - Partner Identity Pseudonymization: The partner company name is pseudonymized as **PT XYZ** across the thesis title and text; never fabricate unavailable quantitative business metrics or operational statistics.
- **Hardware Availability**: The physical Chainway URA4 reader is currently on order. Architectural design, experimental procedures, and initial verification utilize mock/emulated ingress strategies while preserving formal hardware commissioning gates.
- **Academic Drafting & Citation Standards**:
  - *Publication Recency Invariant (>= 2018)*: All scientific reference sources (reputable international journals, indexed proceedings, official GS1/ISO standards, manufacturer hardware datasheets) must have a publication date of **at least 2018 (range 2018 to 2026)**. Literature published prior to 2018 is strictly prohibited from in-text citations and bibliographies of the proposal and final thesis report.
  - *Modular Drafting*: Write proposal subchapters modularly in the `proposal/` directory (e.g., `proposal/2.2_Teknologi_UHF_RFID.md`) before compiling into complete chapter manuscripts.
  - *Credible Full-Access & Gold Open Access Citation Invariant*: Every scientific and theoretical claim must include a Harvard-style citation from a reputable journal or conference with **100% Gold Open Access** status (legally accessible full HTML/PDF directly from publisher platforms without institutional subscriptions or paywalls) or official technical standards (GS1, ISO/IEC) and official manufacturer datasheets. Citing literature locked behind commercial paywalls (such as closed IEEE Xplore articles) is strictly prohibited. Every citation must specify precise page or section locators (e.g., `Stefanoni et al., 2025, p. 7`) and active DOI/URLs in the bibliography.
  - *Old Draft Purging Protocol*: When adapting historical drafts, thoroughly purge all mentions of `machine queue` or `antrean mesin`; replace hardware justifications with real industrial constraints (overhead gantry cranes, heavy industrial vibration); and maintain continuous 2D coordinate estimation $(x,y)$ targeting the PT XYZ Pre-Machining Area.
  - *Visual & Mathematical Evidence Preference*: When selecting and citing reference literature to support an assertion or theoretical claim, prioritize sources that explain the assertion through diagrams, figures, system architectures, or explicit mathematical formulations rather than purely textual claims.
  - *Single-Source Citation Invariant*: For every statement, assertion, theoretical claim, parameter definition, or adapted figure/table caption in the thesis proposal and report, cite **exactly 1 primary reference source**. Combining multiple references with semicolons (e.g., `(Sumber A; Sumber B)`) is strictly prohibited; select the single most authoritative, visual, or formula-substantiated source.
  - *Citation Storage Invariant (`reference/citation/`)*: Every cited reference in the thesis manuscript must have a dedicated directory under `reference/citation/<kebab-case-citation>/` formatted in kebab-case based on the ITK Harvard citation style (e.g., `stefanoni-dkk-2025`, `ahmed-dan-quanyuan-2019`, `chainway-ura4-datasheet-2025`). Inside each directory, the archival source file (open-access PDF / official standard / datasheet) and a structured Markdown metadata representation file must be stored.
  - *Academic Prose Style Invariants*: Every subchapter must open with a comprehensive orientation paragraph framing its thematic scope and system relevance; figures, tables, and mathematical equations must be proactively introduced before display, and evaluated with deep analytical discussion immediately afterward; English technical terms must be italicized consistently; prioritize continuous, fluid narrative prose over mechanical numbered lists, presentation bullet points, or inline bold headings followed by colons (`1. **Judul**: ...`); frame literature reviews thematically around technical concepts and engineering challenges rather than author-centric formulas; maintain assertive, high-impact technical diction (`"sangat fundamental"`, `"sensitivitas ekstrim"`, `"kendala fisik fundamental"`, `"memicu kesalahan pembacaan jarak yang masif"`, `"keruntuhan performa (catastrophic degradation)"`).
  - *Zero ASCII Control Characters Invariant*: Never introduce invisible ASCII control characters (`ord(c) < 32` except newline and carriage return) in LaTeX equations or Markdown text.
  - *Diagrams Invariant (Mermaid.js Mandatory)*: All architecture diagrams, data flows, system topologies, interaction sequences, and conceptual diagrams across the entire repository (proposal manuscript, thesis report, system design architecture docs, and README files) must be authored using native **Mermaid.js** code blocks (` ```mermaid `). Text-based / ASCII art diagrams, PlantUML, and non-code graphic formats are strictly prohibited. All Mermaid diagrams must adhere to syntax cleanliness rules (no reserved keyword alias collisions, no semicolons or arrow operators within message labels, and standard supported diagram types).

### Anti-Assumption List (DOX Guardrails)
Agents/LLMs are strictly prohibited from violating the following 35 guardrails:
1. Returning `machine queue` as the primary location state.
2. Using the term `antrean mesin` (machine queue) as the current localization state.
3. Treating the Machining Building as part of the undergraduate thesis scope.
4. Conflating the project-wide scope with the undergraduate thesis scope.
5. Using the real partner company name (use `PT XYZ` in both title and manuscript text).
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
19. Claiming implementation or deployment status for designs that remain planned or gated.
20. Specifying claimed target accuracy or error thresholds without actual empirical evidence.
21. Treating moving part localization as continuous trajectory reconstruction.
22. Excising discussions of server/IoT/application architecture entirely from the thesis manuscript.
23. Dominating Chapter 2 with generic IoT theory that does not directly support localization.
24. Referring to Pre-Machining as an informal term (Pre-Machining is an official canonical term).
25. Assuming the Pre-Machining Area has enclosing room walls (the area is an open workshop bay bounded by 9 cm floor paint markings; hardware mounting utilizes building structural steel columns or perimeter posts).
26. Executing `git add` or `git commit` automatically without explicit user instruction, and **strictly prohibited from un-staging changes staged by the user** (`git restore --staged` or `git reset`). If staged changes exist, preserve them completely.
27. Presenting the selected localization method as an infallible silver bullet / confirmation bias (must include physical compromise analysis, perimeter structural column spatial decoupling weaknesses, and mandatory non-complex baseline benchmark evaluation in Chapter 3).
28. Citing reference literature published prior to 2018 (all cited literature must satisfy the publication recency threshold of 2018 or later / 2018–2026 range).
29. Altering the continuous coordinate estimation formulation $(x,y)$ into discrete pallet cell/grid classification (such as Pallet-Level Hit Rate), or committing to a k-NN/Bayesian model prior to empirical PoC evaluation.
30. Citing, referencing, or including literature behind a paywall or subscription gate (such as non-Open Access IEEE Xplore, closed Elsevier/ScienceDirect, closed SpringerLink, etc.). All scientific and technical literature must be 100% Gold Open Access (Creative Commons / CC-BY licensed or equivalent, freely and legally downloadable in full HTML/PDF without requiring institutional logins or payment).
31. Using text-based / ASCII art diagrams, PlantUML, or non-code graphic formats (all architecture, sequence, topology, and workflow diagrams must use native Mermaid.js code blocks ` ```mermaid `).
32. Displaying internal business rule or architectural identifiers (such as `BR-*`, `UC-*`, `DEC-*`, `ADR-*`, `FR-*`, `NFR-*`) on user-facing interfaces (UI/UX) of mobile Android clients or web frontends. All labels, workflow titles, warning dialogs, validation messages, and toasts must be rendered in clean, contextual operational language without exposing internal traceability notations.
33. Assuming Action Verification for `RFID_LINK` must always trigger facial biometrics or password prompts (facial biometrics is standard/primary for `LOGIN`, but optional for shop-floor `RFID_LINK` operations to maintain part-linking throughput; all action policies must be independently configurable via policy versions, where `RFID_LINK` supports all 4 combinations including `method_path: NONE` / `METHODLESS_SESSION_ONLY`, whereas `LOGIN` must maintain at least 1 active method per `DEC-AUTH-010` and `BR-AUTH-001`).
34. Using, extracting, citing, or referencing information, data, structure, or text from `reference/temp/`, `reference/itk-students/`, and `reference/other-students/` (all files in these directories are strictly quarantined and blacklisted from semantic inputs and research).
35. Writing `AGENTS.md` files, instructions, or skills in Bahasa Indonesia or mixed English/Indonesian (excluding the officially registered Indonesian title string in quotes as legal academic metadata and authentic campus guidelines in `guide/`).


### Tool Execution & Cross-Repo Operations
1. **Cross-Repository Execution**: When running `run_command` to read or verify sibling repo `../kra-traceability-workspace/repository/traceability-docs/`, always use `BypassSandbox: true` to avoid sandbox isolation, while strictly ensuring `Cwd` remains within the workspace `<repo-root>`.
2. **Script Execution Best Practice**: Avoid inline `python3 -c "..."` with double quotes for text or regex parsing containing backticks or dollar signs due to bash expansion errors. Use script files in `scratch/` or invoke scripts from `.agents/skills/traceability-audit/`.
3. **Link & Canonical Integrity Verification**: Every change to the domain map or architecture must be cross-validated against 236 canonical items and 236 RTM rows (`23_requirement_traceability_matrix.md`) with 0 broken links.
4. **Tool ArtifactMetadata Boundary**: Do not include the `ArtifactMetadata` parameter in `write_to_file` when creating code or manuscript files in workspace project directories (`proposal/`, `.agents/`, etc.). `ArtifactMetadata` is valid only for artifacts saved in the brain directory (`<appDataDir>/brain/<conversation-id>/`).
5. **Strict No Unprompted Git Add or Commit & No Un-staging**: Never execute `git add` or `git commit` unless the user explicitly instructs to do so. All created or modified files must remain in the *working tree* (unstaged or untracked) so full control over staging and commit history rests with the user. If staged changes exist, never un-stage them (`git restore --staged` / `git reset`). Fully preserve existing staged changes. If the user explicitly stages changes and instructs a commit (e.g. "Commit the staged changes for me!"), execute `git commit` with a clear, precise conventional commit message for each affected repository without auto-adding other unstaged files.
6. **LaTeX Escape & Control Character Safety**: When writing or editing Markdown files containing LaTeX mathematical formulas (`$...$`), never allow escape characters to decompose into ASCII control characters (`\t`, `\x07`, etc.). Text processing scripts must use raw strings (`r"..."`) or double escape (`\\text`). All Markdown files must be free of ASCII control characters `ord(c) < 32` except newline (`\n`).
7. **Prohibited & Ubiquitous Language Invariant**: Strictly prohibited from using the terms `machine queue` or `antrean mesin` as physical location status, machine work queue, or operational boundary across all documents (proposal, final report, use cases, and system design). Use canonical terminology: `destination machine`, `allocated destination list`, or `machine staging area` / `bay`. The word `queue` is permitted only for technical software queues (`consumer queue`, `signal queue`, `task queue`) or when specifically discussing the secondary semantic projection gated under `OI-AREA-001`.
8. **Cross-Repository Link Path Depth Invariant**: When creating or updating relative Markdown links from subdirectories of `2026-tugas-akhir` (such as `reference/`, `proposal/`, `.agents/`) targeting the sibling repository at `../kra-traceability-workspace/`, accurately account for relative path depth relative to the calling file (e.g., files inside `reference/` must use `../../kra-traceability-workspace/...`, whereas files at the root use `../kra-traceability-workspace/...`). Never assume all relative links are computed from the working root directory.
9. **Hardware Datasheet Environmental Contextualization Invariant**: When citing hardware mounting options or capabilities from manufacturer datasheets (such as wall-mount options for the Ant-RC05 antenna), always include real physical implementation context for the PT XYZ Pre-Machining Area (mounting on perimeter structural steel columns or perimeter barrier posts) to enforce **Guardrail #25** (*open bay layout without enclosing walls*).
10. **Punctuation & Em-Dash Anchor Compatibility Invariant**: When creating Markdown headings that contain em-dashes (`—`), en-dashes (`–`), or punctuation, standard Markdown slugifiers differ in whether dashes collapse into single `-` or `--`. Always declare explicit anchor tags (e.g., `<a id="topic-slug"></a>` and `<a id="topic--slug"></a>`) directly above the heading to guarantee 100% cross-platform link resolution across all linters, IDEs, and GitHub renderers.
11. **Atomic DDD Conflict Reconciliation Invariant**: When an authoritative DDD conflict is reconciled, all downstream documentation tiers must be synchronized atomically: (1) Domain-Driven Design semantic matrices and gate specifications, (2) Master Use Case Catalog and individual use case files (unblocking `CONFLICT_BLOCKED` to `CONFIRMED`), and (3) System Design technical modules, backend/frontend contracts, E2E testing specifications, and all affected RTM rows. No stale conflict references, skipped-test markers, or obsolete status tags may remain.

## Child DOX Index

- `proposal/AGENTS.md` — owns modular proposal manuscripts, chapter compilation, bibliography, and academic drafting verification
- `guide/AGENTS.md` — owns official TA guidance, Markdown transcriptions, and report templates under `guide/`
- `reference/AGENTS.md` — owns project research, evidence sources, provenance, and citation records under `reference/` (excluding quarantined `temp/`, `itk-students/`, and `other-students/`)
- Root-owned files include repository configuration, root-level project documentation, and root-level archival or operational artifacts
