# Chapter 1 and Chapter 3 Audit and Verification

## 1. Audit contract and result

| Field | Value |
|---|---|
| Audit ID | `TA-AUDIT-CH13-2026-09-14` |
| Consultation date | 2026-09-14, Asia/Makassar |
| Deliverable | Documentary audit and implementation handoff; no manuscript corrections |
| Overall assessment | **REQUIRES_REVISION** |
| Inspection coverage | All eight Chapter 1 modules, all six Chapter 3 modules, and both chapter entrypoints, including their prose, tables, formulas, JSON examples, and Mermaid source |
| Approved comparison baseline | Sections 2.1–2.6, manually approved by the user for writing style; read as comparison material and left unchanged |
| Thesis Git HEAD | `daa6baede02076bc179c99126d5ede6388236d0f` |
| Audited state | Existing working-tree contents, including staged and unstaged user edits; HEAD alone does not identify the audited manuscript |
| Source boundary | Markdown only; no PDF, DOCX, image, or other binary content interpreted |
| External verification | No publisher, regulatory, supplier-price, hardware, deployed API, or runtime verification |
| Authorized repository write | This Markdown report only |
| Findings | 34 findings: 23 HIGH and 11 MEDIUM; evidence classes are defined below |

The proposal has the required chapter structure and a coherent intended research direction: continuous two-dimensional localization in the PT XYZ pre-machining area, three reader antennas, deterministic LDPL trilateration, and empirical comparison. The existing automated proposal checker passes. Manual inspection nevertheless establishes contradictions in filtering, coordinate status transitions, preprocessing ownership, and API examples. Evidence gaps also affect business claims, scientific attribution, device specifications, and experimental reproducibility.

This report does not authorize implementation, manuscript editing, Chapter 2 revision, upstream reconciliation, staging, or commits. A successor agent must first obtain a task authorizing the relevant corrections. The approved Chapter 2 writing style is a reference for presentation, not independent proof that a scientific attribution or unresolved cross-chapter parameter is correct.

### Evidence and priority vocabulary

- `HIGH`: affects research validity, misleading factual claims, incompatible system behavior, or authority boundaries; resolve before treating the affected design as reproducible or approved.
- `MEDIUM`: affects completeness, traceability, academic presentation, or the ability to execute and interpret the proposed experiment.
- `LOW`: localized presentation inconsistency with limited semantic impact.
- `CONTRADICTION`: two inspected statements or examples disagree directly.
- `EVIDENCE_GAP`: the inspected permitted sources do not establish the claim. This does **not** prove that the original paper or an unavailable field record contradicts it.
- `DESIGN_GAP`: the manuscript leaves behavior or an experimental decision unspecified.
- `STYLE_DEVIATION`: a concrete departure from current writing instructions or the approved narrative pattern.

All findings remain `OPEN`. Suggested closure criteria are future acceptance checks, not changes performed by this audit.

## 2. Source registry and provenance

Source aliases below are local audit navigation labels, not project requirement identifiers. A location such as `P33:81` means line 81 in the linked file as inspected during this audit. Use the file hashes in Section 9 to detect later drift before applying line references.

### Manuscripts and local instructions

| Alias | Markdown source |
|---|---|
| ROOT | [Root DOX](../AGENTS.md) |
| PROP | [Proposal DOX](../proposal/AGENTS.md) |
| REF | [Reference DOX](AGENTS.md) |
| CITE | [Citation DOX](citation/AGENTS.md) |
| DRAFT | [Proposal drafting skill](../.agents/skills/proposal-drafting-ops/SKILL.md) |
| COPS | [Citation operations skill](../.agents/skills/citation-ops/SKILL.md) |
| GUIDE | [ITK 2025 Project template](../guide/Template_Laporan_TA_2025_PROYEK_FIX.md) |
| WRITE | [ITK 2025 writing guidance](../guide/[2025]%20B%20PANDUAN%20KEPENULISAN%20TUGAS%20AKHIR%20ITK.md) |
| P11 | [Section 1.1](../proposal/1.1_Latar_Belakang.md) |
| P12 | [Section 1.2](../proposal/1.2_Rumusan_Masalah_dan_Objek_yang_Dirancang.md) |
| P13 | [Section 1.3](../proposal/1.3_Tujuan.md) |
| P14 | [Section 1.4](../proposal/1.4_Batasan_Proyek.md) |
| P15 | [Section 1.5](../proposal/1.5_Urgensi.md) |
| P16 | [Section 1.6](../proposal/1.6_Relevansi_dengan_Industri_atau_Akademik.md) |
| P17 | [Section 1.7](../proposal/1.7_Kerangka_Penelitian.md) |
| P18 | [Section 1.8](../proposal/1.8_Mitra.md) |
| P21 | [Approved Section 2.1](../proposal/2.1_Penelitian_Terdahulu.md) |
| P22 | [Approved Section 2.2](../proposal/2.2_Teknologi_UHF_RFID.md) |
| P23 | [Approved Section 2.3](../proposal/2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md) |
| P24 | [Approved Section 2.4](../proposal/2.4_Objek_dan_Lingkungan_Lokalisasi.md) |
| P25 | [Approved Section 2.5](../proposal/2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md) |
| P26 | [Approved Section 2.6](../proposal/2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md) |
| P31 | [Section 3.1](../proposal/3.1_Garis_Besar_Proyek.md) |
| P32 | [Section 3.2](../proposal/3.2_Diagram_Alir_atau_Flowchart.md) |
| P33 | [Section 3.3](../proposal/3.3_Prosedur.md) |
| P34 | [Section 3.4](../proposal/3.4_Desain.md) |
| P35 | [Section 3.5](../proposal/3.5_Sumber_Daya.md) |
| P36 | [Section 3.6](../proposal/3.6_Rencana_Jadwal.md) |
| B1 | [Chapter 1 entrypoint](../proposal/BAB_1.md) |
| B3 | [Chapter 3 entrypoint](../proposal/BAB_3.md) |
| BIB | [Bibliography](../proposal/DAFTAR_PUSTAKA.md) |

The root, proposal, reference, citation, and guide DOX contracts were reread. The citation directory has no deeper child DOX contracts. Existing research notes were not used to establish the findings; source-level conclusions below were checked against current citation Markdown.

### Live KRA authority

- Repository: `../kra-traceability-workspace/repository/traceability-docs/`, relative to the thesis root.
- Consulted Git revision: `f37aa81be316c2bd1413afad7a073e432ba277ba`.
- Working-tree state at consultation: clean; `git status --short` returned no entries.
- Consultation date: 2026-09-14, Asia/Makassar.
- The parent DOX chains for `requirement-analysis/ddd/` and `architecture/system-design/` were read, together with their README entrypoints and DDD CONTRIBUTING guidance. Relevant domain-map and terminology records were consulted before applying their owning definitions.
- Upstream documents describe requirements and designs. Their consultation does not establish a deployed implementation, delivered device identity, or closed commissioning gate.

| Alias | Live Markdown authority and consulted scope |
|---|---|
| UMAP | [Domain map](../../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/01_domain_map.md), canonical process and `DEC-FLOW-001`, `INV-TIME-001` |
| UTERM | [Ubiquitous language](../../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/02_ubiquitous_language.md), Pre-Machining terminology and physical-context notes |
| UID | [RFID identity](../../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/03_rfid_identity_and_assignment.md), `DEC-RFID-006`, `DEC-RFID-020`, `DEC-RFID-022` |
| ULOC | [Location Tracking](../../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/04_location_tracking.md), lines 36–40, `DEC-LOC-002`, `OI-LOC-003`, `OI-ML-001`, `OI-TAG-001` |
| UEDGE | [Edge Device Operations](../../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/11_edge_device_operations.md), `DEC-ARCH-009`, `BR-TIME-001`, `BR-RET-001`, and device gates |
| UTECH | [Technology compatibility](../../kra-traceability-workspace/repository/traceability-docs/architecture/system-design/00_technology_compatibility.md), lines 24, 40–46 |
| UDB | [Database design](../../kra-traceability-workspace/repository/traceability-docs/architecture/system-design/05_database_design.md), lines 12–14, 31, 359–361, 768–778 |
| UINT | [Integration architecture](../../kra-traceability-workspace/repository/traceability-docs/architecture/system-design/07_integration_architecture.md), URA4 boundary and Python HTTP REST concept, lines 69–112 and 138–163 |
| UREC | [Recovery and idempotency](../../kra-traceability-workspace/repository/traceability-docs/architecture/system-design/19_failure_recovery_and_idempotency.md), lines 7–30, 44–48, 90–94 |
| UGATE | [Open gates](../../kra-traceability-workspace/repository/traceability-docs/architecture/system-design/22_open_gates_and_blocked_design.md), location, tag, and delivered-device gates |

Material upstream statuses used in this audit are preserved as follows:

| Identifier / design | Status | Audit implication |
|---|---|---|
| `DEC-RFID-006`, `DEC-RFID-020` | `CONFIRMED` | Registration occurs in Pre-Machining; the carrier may contain both labels and the RFID tag. |
| `DEC-RFID-022` | `CONFIRMED` + `POC_REQUIRED` | On-metal selection is required; the actual tag and attachment still require qualification. |
| `DEC-ARCH-009` | `CONFIRMED` + `VENDOR_REQUIRED` | URA4 is ordered; three Ant-RC05 units are available; exact delivered URA4 identity remains unresolved. |
| `OI-URA4-001` | `VENDOR_REQUIRED` | Exact receiving/build evidence is required. |
| `OI-URA4-005`, `OI-URA4-006` | `POC_REQUIRED` | Exact SDK fields and observation identity/recovery behavior remain unproven. |
| `OI-TAG-001`, `OI-GATE-003` | `POC_REQUIRED` | Physical tag qualification and Main Gate commissioning remain open. |
| `OI-HANDHELD-001` | `STAKEHOLDER_REQUIRED` + `POC_REQUIRED` | Exact TC21/R6 build, SDK, and observation contract remain gated. |
| `OI-LOC-003` | `POC_REQUIRED` + `PRODUCTION_PLANNING_REQUIRED` | RF layout, cadence, and wider-area performance require evidence. |
| `OI-ML-001` | `POC_REQUIRED` | Industrial inference contract and evaluation details remain gated; LDPL/LLS filtering is identified as a non-ML baseline. |
| `BR-TIME-001`, `INV-TIME-001` | `CONFIRMED` | Preserve source and receive timestamps, validate skew, retain invalid-time evidence, and exclude invalid source-time latency. |
| `BR-RET-001` | `CONFIGURABLE` | Raw telemetry retention defaults to 90 days; permanent business evidence is distinct. |
| URA4 MQTT namespace | `DECIDED` | Device-scoped topics are selected; exact payload fields remain gated. |

The industrial project retains mandatory ML and reference-tag requirements. The user's explicit thesis scope selects deterministic LDPL/LLS and excludes reference tags. This is an intentional academic scope separation, **not a reason to add ML or reference tags to the thesis**. Differences in literal API contracts, state semantics, and gated device behavior must remain visible in provenance rather than being silently treated as synchronized.

## 3. Complete chapter coverage

| File | Assessment and finding coverage |
|---|---|
| B1 | Chapter orientation and all eight navigation targets present; preserve the entrypoint-only structure. |
| P11 | Coherent problem-to-method progression; unsupported operational assertions, citation limitations, terminology, and excessive benefit claims: F01–F07. |
| P12 | Five research questions and intended object present; presentation and measurability need work: F04, F05, F08. Hardware and data details also inherit F14, F18, F28. |
| P13 | Five goals map broadly to five questions; measurable closure and narrative presentation are incomplete: F03–F05, F08. |
| P14 | Core geographic, method, and feature boundaries preserved; physical qualification and retention behavior require clarification: F04, F10–F12, F18, F28. |
| P15 | No scientific citations; unsupported business quantities and broad literature assertions; formulaic narrative: F01, F03, F04, F06. |
| P16 | Intended relevance is clear; unsupported comparative cost/scalability claims and generic benefits: F03, F04, F06, F08. |
| P17 | Five phases, a Mermaid framework, integration testing, and empirical comparison present; preprocessing ownership, phase gates, and terminology differ: F04, F05, F13, F18, F30. |
| P18 | Partner role section present; NDA, company description, permissions, and process attribution need evidence: F02, F04. |
| B3 | Chapter orientation and all six navigation targets present; preserve the entrypoint-only structure. |
| P31 | Exactly three paragraphs, as required; method summary contains trimming ambiguity and overloaded clauses: F03–F05, F09, F13, F18. |
| P32 | Both technical and project flowcharts present; coordinate validity, timeout, timer, API, terminology, and gating issues: F05, F10–F12, F16, F18, F30. |
| P33 | All five evaluation procedures and seven functional categories present; major algorithmic, contract, measurement, and reproducibility issues: F06, F09–F27, F31, F32. |
| P34 | Architecture, layout, data examples, table, and solver pipeline present; defects in processing ownership, validity, contracts, history, scope attribution, and visual explanation: F05, F11–F19, F28, F33, F34. |
| P35 | Human, material, hardware, software, and budget categories present; evidence and planning gaps: F05, F18, F27–F29. |
| P36 | Dates and five phases present; week encoding, approval/commissioning dependencies, and schedule claims need clarification: F03, F05, F18, F30. |

### Approved style pattern to preserve

Use P23's layer-by-layer explanatory paragraphs and problem-before-mitigation progression, P24's movement from physical description to operational consequence, and P25's explicit distinction between preliminary design parameters and measured results. Preserve introductory orientation paragraphs, introduce every visual before display, and explain its engineering implications immediately afterward. Tables and procedural sequences remain appropriate when they improve comparison or execution; the issue is narrative replaced by nested presentation bullets, generic ordinal fillers, or unexplained code.

## 4. Findings

### F01 — Unsupported quantitative business claims

- **Priority / class:** HIGH / EVIDENCE_GAP.
- **Locations:** P15:7–11; supporting assertions in P11:7 and P31:3.
- **Evidence:** P15 specifies 15–45 minutes of delay per machining schedule change and cutting-tool damage valued in hundreds of millions of rupiah. It also asserts tens of tonnes of stored parts and demonstrated inadequacy of optical labels. No field-record citation accompanies these assertions. The inspected DDD Markdown and local source registry do not establish the delay or damage amounts.
- **Basis:** ROOT forbids inventing business quantities; GUIDE:287–309 requires a grounded problem and expected impact.
- **Impact:** These statements can be mistaken for measured industrial evidence.
- **Closure:** Cite an authorized Markdown field record with method, date, population, and actual results, or remove unsupported quantities and describe the observed problem qualitatively. Do not replace them with different guessed values or import them into Chapter 2.

### F02 — Partner facts, legal arrangement, and process roles lack provenance

- **Priority / class:** HIGH / EVIDENCE_GAP and CONTRADICTION.
- **Locations:** P11:3,7; P18:3,7,11–19; P35:7,63.
- **Evidence:** P18 presents an NDA as an existing agreement, describes national market standing and served sectors, and treats site access, samples, and support as granted. These are not established by the inspected sources. P18:7 assigns initial disassembly to Pre-Machining, whereas UMAP's `DEC-FLOW-001` places Disassembly before classification and Pre-Machining. P11 describes inspection and preparation activities without a cited owning record.
- **Impact:** Confidentiality pseudonymization becomes an unsupported legal fact; actual process boundaries become unclear.
- **Closure:** Keep PT XYZ. Use authorized Markdown evidence for company facts and granted contributions; distinguish planned support from confirmed support. Align process attribution with UMAP and UID. Do not infer an NDA from the pseudonymization requirement.

### F03 — Expected outcomes are written as demonstrated or guaranteed benefits

- **Priority / class:** MEDIUM / STYLE_DEVIATION and EVIDENCE_GAP.
- **Locations:** P11:15; P15:7–15; P16:9–11; P31:3,7; P33:60,86; P34:226; P36:53.
- **Evidence:** The text promises elimination of search waiting, precise visual certainty, failure-free long-term identification, scalable operation for thousands of parts, proof of calibration improvement, and sufficient schedule contingency. These outcomes have not been measured in the proposal. The conclusion at P34:226 assumes all observed performance differences can be assigned to calibration before the experimental controls are defined.
- **Basis:** ROOT and DRAFT require research-expectation language for performance; GUIDE:295–313 distinguishes objectives and expected benefits.
- **Closure:** Describe intended capability and measurable hypotheses. Allow experiments to show improvement, no improvement, or degradation. Do not add an OEE or financial-impact evaluation obligation to justify an unsupported promise. Apply the rule contextually: a phrase about keeping the research scope focused is not an accuracy guarantee.

### F04 — Presentation-style lists and generic ordinal prose dominate several modules

- **Priority / class:** MEDIUM / STYLE_DEVIATION.
- **Locations:** P12:7–30; P13:3–17; P14:3–24; P17:53–74; P18:11–19; P33:7–110; P34:3–7,121–169; P15:7–17; P16:7–17.
- **Evidence:** Nested numbered items, bold labels followed by colons, and abbreviated fragments repeatedly substitute for connected explanation. P15/P16 have already become paragraphs, but many still use generic first/second/third labels rather than substantive thematic transitions.
- **Basis:** ROOT narrative preference, PROP Work Guidance, DRAFT patterns 43 and 64; approved P23–P25 demonstrate the desired explanatory flow.
- **Closure:** Convert argumentative and explanatory lists into thematic paragraphs. Retain concise tables and genuinely sequential experimental steps when needed. Preserve the five research questions and five objective meanings; do not remove measurable content merely to reduce lists. Keep the required symbol-definition bullets when display equations are used.

### F05 — Terminology, typography, and diagram labels remain inconsistent

- **Priority / class:** MEDIUM / STYLE_DEVIATION.
- **Locations:** P11:9,11,15; P12:29; P16:17; P17:18,24–26,31; P31:5,7; P32:12–22,42,46; P33:9,15–16,26,88,101; P34:15–21,47–52,74–80,123–146; P35:18,34–44; P36:14,21–24,39–43.
- **Evidence:** Wireless terminology, physical-part naming, window wording, and unitalicized English prose remain inconsistent. MQTT is used in Chapter 1 before its full expansion in P23. Several diagrams are dominated by English operational labels. P31:7 introduces states with a colon; P35:7 uses the first-person author designation prohibited by WRITE:465. Chapter 1 varies the canonical pre-machining term.
- **Closure:** Apply current ROOT/PROP terminology contextually, introduce acronyms at their first narrative occurrence, and align human-facing diagram labels with the surrounding Indonesian. Preserve literal JSON keys, endpoints, and code syntax. Do not perform blind substitutions that alter hardware names, identifiers, software-component references, or valid mathematical definitions.

### F06 — Citation syntax passes while scientific support remains incomplete

- **Priority / class:** HIGH / EVIDENCE_GAP.
- **Locations:** All 19 citation occurrences in P11 and P33; uncited theoretical/comparative statements in P12:18–19, P15:11–17, P16:9, P34:85,185–226, P35:17–44.
- **Evidence:** Current citation Markdown often contains only abstract-level summaries. It does not expose the cited LDPL, matrix, calibration, metric, or percentile passages at the manuscript's page locators. The specific 2–3-second window in P11:13 is attached to Shi 2020 although its Markdown describes a different RSSI classification filter. P33 attaches the 98% inventory target and four-second latency target to sources whose inspected records do not establish those numbers. See the complete occurrence ledger in Section 5.
- **Closure:** Distinguish literature-supported principles, algebraic adaptation, field facts, and researcher-defined parameters. Provide precise supporting Markdown before claiming full scientific verification. Citation absence in a design step is not automatically misconduct; the concern is an unsupported scientific or external factual assertion. Do not claim that the original paper lacks material merely because its current Markdown summary is incomplete.

### F07 — GS1 publication version and frequency range conflict with the stored record

- **Priority / class:** HIGH / CONTRADICTION.
- **Locations:** P11:9; BIB:21; comparison dependency P22:7.
- **Evidence:** P11 attributes 860–930 MHz to GS1 2018. The stored GS1 record, lines 9,11,18,22, identifies 860–960 MHz and Release 2.1. BIB calls the same source Release 2.0.1. These are documentary mismatches visible without opening a PDF.
- **Closure:** Reconcile the scientific description and bibliography with the selected source record in a separately authorized edit. Keep an international standard's range distinct from a device regional variant and an Indonesian operating configuration. P22 shares the discrepancy, so complete reconciliation requires explicit permission covering that approved section; do not silently edit it.

### F08 — Research questions and objectives lack complete measurable closure

- **Priority / class:** MEDIUM / DESIGN_GAP.
- **Locations:** P12:8–12; P13:5–17; P17:66–73; P33:62–110.
- **Evidence:** Five questions broadly map to five objectives, but the signal-filtering question lacks an isolated filter-effect test, the radial-distance calibration question is primarily evaluated using final position error, and end-to-end functionality is specified chiefly in later chapters. Objective wording does not make each verification artifact explicit.
- **Closure:** Create a question-to-objective-to-procedure-to-output mapping using Section 7. Define a direct radial-distance assessment where that remains a research question and a justified filtering sensitivity comparison. Preserve continuous spatial metrics; do not introduce pallet classification accuracy or business metadata as localization features.

### F09 — Truncated-mean percentages are contradictory and sparse-window behavior is absent

- **Priority / class:** HIGH / CONTRADICTION and DESIGN_GAP.
- **Locations:** P31:5; P33:33–36,68,81; approved baseline P25:35–38.
- **Evidence:** P25 explicitly removes 20% from each tail, retaining approximately 60%. P33:81 instead removes 10% from each tail, retaining 80%. P31 says 20% of outer data without stating the convention. P33's operational procedure does not reproduce P25's floor rule or arithmetic-mean fallback below five samples. Three antennas with one sample each pass its count gate.
- **Closure:** Apply one declared per-tail convention to calibration and inference. Define rounding, the zero-sample case, the one-to-four-sample fallback, count semantics before/after filtering, and separate quality acceptance. For 100 ordered samples, the approved convention removes 20 from each end and averages 60.

### F10 — The 30-second and 120-second status transitions disagree

- **Priority / class:** HIGH / CONTRADICTION and DESIGN_GAP.
- **Locations:** P32:38–40; P33:51–53,70; approved baseline P25:110–114.
- **Evidence:** P32 moves directly to `BELUM_TERAMATI` after 30 seconds. P33 waits until more than 120 seconds, while defining retained behavior only through 30 seconds. The 30–120-second interval is therefore unresolved. P25 also does not fully specify this interval. P32 labels the no-observation outcome as physically outside the area, which is not established by radio silence.
- **Closure:** Define one exhaustive transition table, including exact equality at both thresholds and long-term detection failure. Preserve uncertainty about physical departure. Resolve the shared baseline ambiguity explicitly; the audit does not choose a new timeout policy or authorize a Chapter 2 change.

### F11 — Geometric consistency validation is missing from the executable design narrative

- **Priority / class:** HIGH / CONTRADICTION and DESIGN_GAP.
- **Locations:** P14:20; P32:30–36; P33:43–51,69; P34:166,200–220; approved baseline P25:102,110.
- **Evidence:** The boundary promises retention when range inconsistency is excessive, and P25 describes a geometric check. Chapter 3's flow proceeds from solve to clipping to a current coordinate. Its response includes `residual_error` without definition, units, threshold, or a rejection branch. A square non-singular two-equation LLS system does not gain a useful validity test from its algebraic residual alone.
- **Closure:** Specify the geometric range-deviation definition, evaluation order relative to clipping, provisional threshold determination, invalid/nonfinite/singular outcomes, and retention behavior. Link the formula to P25 and an adequate source representation. Test three inconsistent ranges that still produce an algebraically exact linear solution. A bounded coordinate alone is not proof of a valid estimate.

### F12 — Missing data, missing history, and time ordering have no complete lifecycle

- **Priority / class:** HIGH / DESIGN_GAP.
- **Locations:** P32:11–47; P33:13,30–37,50–54; P34:180–181.
- **Evidence:** Processing starts with a read event and iterates over EPCs detected in the active interval. No timer/sweep is described for a previously known EPC when all reads stop. Retention assumes a previous coordinate exists. The meaning of the last-seen time is unclear for partial reads and conflicting multi-antenna timestamps; late replay could be accepted after a newer estimate. NTP is mentioned without an invalid-time policy.
- **Basis:** UEDGE `BR-TIME-001`, UMAP `INV-TIME-001`, and the manuscript's own status promises.
- **Closure:** Specify timer-driven reevaluation, first-observation behavior with no valid coordinate, source/receive time roles, invalid-time retention, monotonic update ordering, and partial-observation semantics. Never initialize a missing coordinate to a numeric origin merely to fill a required field.

### F13 — Preprocessing has multiple incompatible owners

- **Priority / class:** HIGH / CONTRADICTION.
- **Locations:** P12:24–27; P17:25–26,64–65; P31:5; P32:26,53; P33:29–43; P34:149–153,185–193.
- **Evidence:** P31/P33 place filtering in Laravel and send filtered RSSI to Python. P17 assigns aggregation and filtering to Python as well. P34 describes its pipeline as running on Python, then starts with raw window samples and another filter, even though its request contains only filtered values. P32's explanation additionally suggests edge filtering without defining it.
- **Closure:** Establish one responsibility map for capture, transport, grouping, filtering, inversion, solving, validation, persistence, and visualization. Make every diagram and request example follow it. Do not add double filtering or unsupported raw samples to an interface as an implicit repair.

### F14 — Internal inference examples are incompatible and lack reproducibility context

- **Priority / class:** HIGH / CONTRADICTION and DESIGN_GAP.
- **Locations:** P33:40–42; P34:143–169.
- **Evidence:** P33 sends `rssi_values` and `method: LDPL_TRILATERATION`; P34 sends `rssi_filtered` and `estimation_method: LDPL_CALIBRATED`. No normalization layer is stated. Array-to-antenna binding, window identity, effective timestamp, coordinate-frame version, and calibration provenance are not established by the shown request or response. Only a success response is shown.
- **Closure:** Use one explicitly provisional thesis request/response contract with a defined antenna order or mapping, configuration provenance, and failure behavior. Keep the user-selected thesis endpoint. Separate protocol examples from approved industrial wire contracts; do not adopt an upstream payload containing reference tags.

### F15 — Timestamp-based Redis deduplication is neither complete nor authoritative

- **Priority / class:** HIGH / CONTRADICTION and DESIGN_GAP.
- **Locations:** P33:27,67; P34:180; approved comparison P23:51.
- **Evidence:** The key omits `reader_id`, even though P23 includes it. It expires after 60 seconds despite replay after disconnection. Once expired, the described procedure admits a replay as new; a timestamp collision can also suppress distinct observations. No durable uniqueness or atomic persistence relationship is described. UREC:90 explicitly leaves heuristic device observation keys unapproved under the relevant URA4 gates.
- **Closure:** Preserve the exact observation-identity gate, document replay-safe requirements, and make any thesis example explicitly provisional. Specify acceptance behavior for replay beyond the cache TTL, device identity collisions, concurrent deliveries, and cache/database failure. Do not invent a new supposedly authoritative key.

### F16 — The MQTT design diverges from the upstream transport boundary

- **Priority / class:** HIGH / CONTRADICTION and DESIGN_GAP.
- **Locations:** P32:13; P33:26–27,66; P34:43,124–139.
- **Evidence:** The thesis uses `factory/pre-machining/ura4/observations` and depicts port 1883. UINT:81–112 selects device-scoped `traceability/v1/devices/{device_id}/observations`, mTLS/ACL authentication, source/receive provenance, and a Laravel durable receipt before local completion. The thesis describes buffering and QoS 1 but not the application receipt boundary. Port 1883 alone does not prove encryption is absent; the documented security behavior is incomplete.
- **Closure:** Document the thesis adapter mapping or reconcile the namespace within authorized scope. Distinguish broker acknowledgement from durable application acceptance. Describe device authentication and durable outbox completion while preserving unresolved payload/receipt gates. Keep this architecture discussion in Chapter 3.

### F17 — Permanent raw telemetry and current-only coordinate storage need reconciliation

- **Priority / class:** HIGH / CONTRADICTION and DESIGN_GAP.
- **Locations:** P34:174–181; P33:51,88–110.
- **Evidence:** The schema calls all raw observations permanent audit records. UEDGE `BR-RET-001` gives configurable 90-day raw telemetry retention, while UDB:768 distinguishes permanent business or designated PoC evidence. The coordinate table is keyed only by part and represents the latest position; no separate research-result history is identified for the many samples needed by MAE, RMSE, CDF, stability, or replay analysis.
- **Closure:** Distinguish raw telemetry policy, permanently retained business evidence, and experiment datasets. Identify how ordered per-window results, configuration versions, validity outcomes, and ground truth are retained for analysis. Do not overwrite the only experimental record or impose permanent retention on every raw event by assumption.

### F18 — Proposal maturity and hardware commissioning gates are not visible in the work plan

- **Priority / class:** HIGH / EVIDENCE_GAP and DESIGN_GAP.
- **Locations:** P17:23–35,61–70; P31:5; P33:9–13,65,77–83; P34:91; P35:32–44,63; P36:39–43.
- **Evidence:** The draft specifies SDK controls, exact RF settings, coordinates stated as measured, and physical tests without identifying mock/emulated ingress or commissioning prerequisites. ROOT and UEDGE distinguish an ordered URA4 from a verified delivered device. The plan's approval milestone is a target, not evidence that proposal approval occurred.
- **Closure:** Explicitly distinguish proposed configuration, mock integration verification, delivered-device contract testing, physical calibration, and field evaluation. Preserve `OI-URA4-001`, `OI-URA4-005`, `OI-URA4-006`, `OI-TAG-001`, and `OI-HANDHELD-001` in provenance. Keep Main Gate commissioning outside the thesis test obligations. No code implementation is authorized by this report.

### F19 — The baseline lacks a complete physical and numerical definition

- **Priority / class:** HIGH / DESIGN_GAP; shared baseline dependency.
- **Locations:** P11:13; P12:11; P13:12; P33:47,91; P34:63,208; approved comparison P25:42–60 and P26:64.
- **Evidence:** Chapter 3 calls `n = 2` a theoretical free-space baseline but never supplies the theoretical `RSSI_0`, its provenance, or an explicit reference-distance contract. P25 defines `n` as an effective two-way exponent and discusses fourth-power received-power dependence, while P26 also retains `n = 2`. The same baseline terminology therefore spans unresolved modeling conventions.
- **Closure:** Define what the baseline tests, all numerical inputs, their sources, and identical preprocessing/evaluation conditions. Resolve the exponent interpretation with the approved baseline owner. Do not silently change `n` to another value, fabricate an intercept, add a textbook RF derivation, or claim calibration benefit against an undefined comparator.

### F20 — The calibration protocol is underdetermined for the intended field conditions

- **Priority / class:** MEDIUM / DESIGN_GAP.
- **Locations:** P33:74–83; P34:91; P14:15; P25:64.
- **Evidence:** Six distances and 100 RSSI samples per point are specified, but the protocol does not say whether it fits one pair of parameters or one pair per antenna, how fits are accepted, how repeated sessions are handled, or whether calibration and final testing are independent. Calibration uses a fixed facing orientation and clear LOS, while the target problem includes rotating carriers and obstructions. The actual part/tag attachment and operating RF settings must remain traceable.
- **Closure:** Specify fit ownership, units, reference distance, sessions, configuration recording, fit assessment, and evaluation independence. Record orientation and load as controlled experimental conditions, not business-metadata input features. Explain the calibration conditions' limits instead of assuming that a clear-LOS fit resolves all field effects.

### F21 — Spatial evaluation cannot yet be reproduced or audited for selection bias

- **Priority / class:** HIGH / DESIGN_GAP.
- **Locations:** P33:85–94; P34:165–167,215–226.
- **Evidence:** A uniformly distributed grid is mentioned without point count, spacing, repetitions, observation duration, session structure, or a final evaluation split. The protocol does not define the evaluated population when inference is rejected, a coordinate is retained, or clipping changes a result. Baseline and calibrated configurations can have different valid subsets.
- **Closure:** Define a reproducible sampling plan and the unit of analysis, separate calibration/tuning from final evaluation, pair both configurations on the same observations, and account for rejected/missing windows. Preserve raw and displayed coordinate distinctions in analysis. Report metric denominators and acceptance coverage so a low error on a small surviving subset cannot masquerade as full-area performance.

### F22 — Moving-part evaluation only measures post-stop convergence

- **Priority / class:** HIGH / DESIGN_GAP.
- **Locations:** P14:19; P17:34,70; P33:95–99; approved comparison P26:66.
- **Evidence:** The stated scope includes periodic estimates while parts are moving. The detailed procedure starts its measured latency when the pallet has already stopped at the destination. It gives no synchronized reference positions during motion. Its use of `MAE <= 1.5 m` as an instantaneous convergence condition also lacks an averaging interval and stability duration.
- **Closure:** Distinguish periodic moving-position evaluation from post-stop convergence. Define sampled ground-truth times and positions during movement without expanding to continuous trajectory reconstruction. Define the convergence statistic, interval, and persistence criterion, and preserve the provisional nature of the target.

### F23 — Ground truth is not tied to an unambiguous tracked physical point

- **Priority / class:** HIGH / DESIGN_GAP.
- **Locations:** P14:13; P33:77,79,89–90,98–99; P34:89–91; approved comparison P24:11,17 and P25:76.
- **Evidence:** The system estimates an RFID tag position associated with a part, but tests place a loaded pallet at a grid point. The manuscript never defines whether the reference point is the tag, part center, pallet center, or another surveyed point. Carrier swing and heterogeneous loads can change that relationship. A laser distance from a single origin does not alone define two independent coordinate components. Equal reader elevations do not document the tag-height conditions used in the 2D experiment.
- **Closure:** Define the physical reference point, coordinate-survey method, frame origin, tag-height/attachment recording, and measurement uncertainty. Keep the thesis output two-dimensional and avoid adding an unnecessary 3D solver. The goal is an explicit experimental approximation and reference convention, not scope expansion.

### F24 — Inventory completeness is conflated with localization availability

- **Priority / class:** HIGH / DESIGN_GAP.
- **Locations:** P33:104–110; P32:28; approved comparison P26:68–76.
- **Evidence:** Inventory counts a tag identified at least once, whereas a valid position requires three antenna observations and a consistency check. A 98% inventory score does not establish 98% valid positions. At a 20-tag load, 19 identified tags give 95%, so the target requires all 20; the protocol does not define rounding or aggregation over repeated windows. Pallet distribution and load-profile variation are also unspecified.
- **Closure:** Keep inventory completeness separate from three-antenna coverage and valid-coordinate availability. Define unique-tag counts, denominators, window aggregation, pallet allocation, repetitions, and retained/rejected outcomes for 20, 50, and 100 parts. Do not introduce classification metrics for spatial accuracy.

### F25 — End-to-end latency has no operational measurement contract

- **Priority / class:** MEDIUM / DESIGN_GAP.
- **Locations:** P33:13,30,99,110; P34:150,165–167; approved comparison P26:76.
- **Evidence:** The four-second target spans observation through dashboard display, but no exact sample timestamp, window reference, browser measurement, clock reconciliation, aggregation statistic, or replay exclusion is defined. At full density, per-EPC HTTP requests and queue delay may affect the result; the specified window already consumes part of the latency budget.
- **Closure:** Define start and end events, measurement clocks, source-time validation, per-load reporting, and the target statistic. Separate replay age, ordinary processing latency, and post-stop convergence. Report the number of excluded invalid-time samples under the upstream time policy. Do not infer a latency guarantee from fast matrix arithmetic.

### F26 — Functional test categories lack failure cases and observable evidence

- **Priority / class:** HIGH / DESIGN_GAP.
- **Locations:** P33:62–72; P32:28–47; P34:156–169.
- **Evidence:** Seven functional categories align with P26, but they mainly describe successful operation. Expected behavior is absent for no prior coordinate, long silence, invalid ranges, API timeout, delayed/repeated messages, cache/database interruption, clock skew, unknown EPC, and BLE reconnection. A 100% PASS target has no defined test-record structure or distinction between mock and delivered-hardware results.
- **Closure:** Use explicit inputs, preconditions, expected observations, evidence artifacts, and test modes. Include the boundary cases in Section 8. Preserve seven functional categories; they are not seven executing repositories. Do not pull the excluded Main Gate reader into the thesis merely to reach a repository count.

### F27 — Radio inventory settings are fixed without a repeated multi-antenna sampling plan

- **Priority / class:** HIGH / EVIDENCE_GAP and DESIGN_GAP.
- **Locations:** P33:11–13,33–36,65,78–81; P35:17,22.
- **Evidence:** The design fixes S1, initial Q=5, three active ports, and tag quieting, but does not explain how each tag continues contributing repeated samples at every antenna within the window. The GS1 record describes session flags and their inversion, not proof that this specific URA4 SDK configuration yields the required sample population. The 920–923 MHz compliance statement and terminator requirement have no authoritative Markdown support for the delivered configuration.
- **Closure:** Treat settings as provisional commissioning inputs. Verify port scheduling, session/target behavior, observed per-port sample counts, and dense-load performance on the delivered reader. Add current official regulatory and manufacturer Markdown evidence before asserting compliance or mandatory hardware handling. This audit makes no legal determination or alternative RF-setting recommendation.

### F28 — Physical layout and hardware specifications exceed the available evidence

- **Priority / class:** HIGH / EVIDENCE_GAP and DESIGN_GAP.
- **Locations:** P12:18–19; P34:20,89–117; P35:17,20–22,32–44.
- **Evidence:** Exact antenna locations, compass orientations, structural-column counts, tag ferrite construction, EPC memory size, TC21 Android versions/camera, R6 chip alternatives, and instrument accuracy are presented without dedicated supporting Markdown records. The RF cable row offers RG-58 or LMR-195 and 5 m/10 m lengths without a per-port route or loss assessment. Primary reader placement and power provision are not defined. Antenna gain/polarization and selected URA4 Android 13 are supported by the existing datasheet records, but generic family evidence does not close delivered-device gates.
- **Closure:** Distinguish selected hardware, candidate specifications, measured geometry, and open procurement/commissioning details. Obtain source-backed specifications and a proposed per-port cable/power layout. Record orientation conventions and coverage qualification; do not claim optimal coverage from three non-collinear coordinates alone. Keep wall-free mounting and the three-antenna thesis boundary.

### F29 — Resource and budget provenance is incomplete although arithmetic is correct

- **Priority / class:** MEDIUM / EVIDENCE_GAP and DESIGN_GAP.
- **Locations:** P35:17–22,30–38,48–63.
- **Evidence:** The seven budget rows correctly total Rp12,200,000. Unit prices have no quotation/date basis. The note attributes major equipment to laboratory/partner procurement without distinguishing available, ordered, borrowed, or still planned items. Hardware quantities are missing from Table 3.3; the relation between 150 supplied tags and a 100-part experiment is unexplained. Power accessories, measuring equipment, networking, and compute provisioning are not reconciled with the budget or in-kind supply statement.
- **Closure:** Keep the total only as a sourced or explicitly provisional estimate; record price basis and procurement status in Markdown. Add quantity and provision responsibility where needed. Explain spares and existing resources. Do not invent vendor prices or classify every uncited estimate as an actual purchase.

### F30 — The schedule cannot be mapped reliably to calendar weeks and gates

- **Priority / class:** MEDIUM / CONTRADICTION and DESIGN_GAP.
- **Locations:** P36:3,9–33,39–53; P17:45–48; P32:99–102.
- **Evidence:** The fixed date interval spans 127 elapsed days, or 128 inclusive days: 18 weeks plus two inclusive days. A calendar week 19 starts on 16 November if week 1 starts on 13 July. The table distributes 18 numbered weeks into month cells but uses unpositioned repeated `[X]` marks, so exact active weeks cannot be recovered. Sequential phase diagrams and potentially overlapping activities are not reconciled. Approval, delivered hardware, and field access are not explicit gating dependencies.
- **Closure:** Preserve the user-locked 13 July–17 November 2026 dates. Define the meaning of 18 effective weeks, partial weeks, exact task intervals, dependencies, and commissioning milestones. Keep past milestone dates marked as planned unless completion evidence exists. Avoid asserting realistic contingency or guaranteed completion without a visible allocation.

### F31 — Window length, stride, and sensitivity experiments are not distinguished

- **Priority / class:** MEDIUM / DESIGN_GAP.
- **Locations:** P33:30–38,68,98; P32:22–26; approved comparison P25:22–29,38.
- **Evidence:** P25 describes overlapping windows. P33 evaluates once per 2–3-second window without specifying a separate update stride or overlap. The evaluated timestamp and membership rules at boundaries are absent. P25 promises sensitivity evaluation for provisional window/filter settings, but Chapter 3 lists no sensitivity procedure.
- **Closure:** Define window duration, stride, boundary inclusion, event-time handling, and the experimental comparison needed to assess provisional settings. Keep the tuning protocol separate from the final test data. Do not equate a 2–3-second window automatically with the same update cadence.

### F32 — Quantitative targets lack consistent design-status attribution

- **Priority / class:** MEDIUM / EVIDENCE_GAP and STYLE_DEVIATION.
- **Locations:** P11:13; P12:9,24; P13:8; P31:5; P33:30,52–53,99,109–110; P34:150,201,208.
- **Evidence:** The 2–3-second window, trimming percentage, 30/120-second timeouts, 1.5 m target, 98% inventory target, and four-second latency target are inconsistently presented as fixed behavior, literature results, or proposed parameters. Their numbers alone do not establish validity or stakeholder acceptance.
- **Closure:** Provide one parameter registry giving meaning, unit, initial value, source or design owner, tuning method, and acceptance status. Retain approved targets as design hypotheses where appropriate. Do not silently strengthen them into demonstrated performance or abandon them solely because their scientific provenance is incomplete.

### F33 — Layout and schema displays lack immediate analytical explanation

- **Priority / class:** MEDIUM / STYLE_DEVIATION and DESIGN_GAP.
- **Locations:** P34:95–119,174–183; P35:13–24,28–40,50–63.
- **Evidence:** Figure 3.4 ends at its caption and immediately advances to Section 3.4.3. Table 3.1 similarly advances to the next subsection. Resource tables have introductory sentences but little analysis of selection, ownership, constraints, or trade-offs afterward. Figure 3.4 is a flowchart containing coordinates and column nodes, not a geometrically scaled plot; its blueprint description overstates the spatial information encoded.
- **Closure:** Add concise post-display interpretation, including physical mounting constraints, coordinate origin, coverage limits, data ownership, and resource assumptions. Keep system diagrams in native Mermaid as required, and identify a topological layout representation accurately. Resolve any need for a true engineering drawing against GUIDE:365–371 and the applicable DOX before introducing another artifact type.

### F34 — Chapter 3 does not distinguish the thesis contract from upstream conceptual contracts

- **Priority / class:** HIGH / CONTRADICTION and DESIGN_GAP.
- **Locations:** P34:121–181; P33:41–42; UTECH:40; UINT:138–163; UGATE location rows.
- **Evidence:** Chapter 3 calls its interfaces standardized contracts. The user-selected thesis route is `POST /api/v1/spatial/infer-coordinate`; upstream documents show the concept `POST /infer-coordinates`, a batch shape, and still-open `OI-ML-001`. The thesis's table names also differ from upstream persistence designs. The architecture's HTTP boundary is supported, but literal wire/schema parity is not.
- **Closure:** Mark the thesis examples as proposed thesis contracts and document the unresolved mapping in provenance. Preserve the explicit thesis endpoint preference. Do not copy industrial ML/reference-tag payloads, raw upstream status literals into Indonesian narrative, or new SQL names merely to make the documents look identical. Any upstream contract reconciliation requires its own authorized scope and gate-aware review.

## 5. Citation occurrence ledger

### Current source records

| Key | Inspected Markdown | Support visible in the current record |
|---|---|---|
| GS1 2018 | [GS1 record](citation/gs1-epc-gen2-standard-2018/gs1-epc-gen2-standard-2018.md) | Release 2.1; 860–960 MHz; passive operation p. 7; inventory commands/session mechanics pp. 57–58 and Annex D p. 141. |
| Kommey 2023 | [Kommey record](citation/kommey-dkk-2023/kommey-dkk-2023.md) | Passive energy harvesting and backscatter p. 2; prototype-specific construction and results. No generic industrial immunity or PT XYZ costs. |
| Baccinelli 2020 | [Baccinelli record](citation/baccinelli-dkk-2020/baccinelli-dkk-2020.md) | RSSI definition, gain/multipath dependence, and noise at unchanged distance in Section 2.3, p. 8. |
| Ahmed and Quanyuan 2019 | [Ahmed record](citation/ahmed-dan-quanyuan-2019/ahmed-dan-quanyuan-2019.md) | Arbitrary linear tag orientation motivates circular reader polarization on p. 1. No PT XYZ carrier-motion experiment. |
| Jiang 2020 | [Jiang record](citation/jiang-dkk-2020/jiang-dkk-2020.md) | LC-DFSA and simulated access-efficiency results pp. 1–2. No recorded 98% three-antenna localization criterion. |
| Stefanoni 2025 | [Stefanoni record](citation/stefanoni-dkk-2025/stefanoni-dkk-2025.md) | Survey scope and technology overview on p. 1. The cited p. 5, pp. 27–28, and p. 35 passages are not represented. |
| Cannizzaro 2020 | [Cannizzaro record](citation/cannizzaro-dkk-2020/cannizzaro-dkk-2020.md) | BLE comparison and industrial RSSI limitations; Section 4.2 p. 10 reports 3.3 m and 5.4 m median trilateration errors. No directly reproduced calibration or matrix derivation. |
| Shi 2020 | [Shi 2020 record](citation/shi-dkk-2020/shi-dkk-2020.md) | Tri-partition classification/tracing filter and abstract-level performance results p. 1. No reproduced 20% truncated-mean or 2–3-second parameter. |
| Shi 2019 | [Shi 2019 record](citation/shi-dkk-2019/shi-dkk-2019.md) | IKULDAS method and abstract-level results p. 1. The cited p. 15 CDF material is not represented. |
| Tong 2018 | [Tong record](citation/tong-dkk-2018/tong-dkk-2018.md) | Curve fitting, modified distance-ratio localization, and Kalman smoothing p. 1. Read to assess the proposed methodological reference mapping; no Chapter 1/3 in-text occurrence. |
| Chainway URA4 2026 | [URA4 record](citation/chainway-ura4-datasheet-2026/chainway-ura4-datasheet-2026.md) | Android 13, Impinj E-Series, regional ranges, RF power, four TNC ports, and compute specifications pp. 1–2. |
| Chainway Ant-RC05 2020 | [Ant-RC05 record](citation/chainway-ant-rc05-datasheet-2020/chainway-ant-rc05-datasheet-2020.md) | Regional variants, RHCP, 5 dBi, beamwidth, impedance, mounting, and IP67 pp. 1–2. |

The nine sources actually cited in Chapters 1 and 3 have bibliography entries, matching citation directories, Markdown records, and recorded publication years within 2018–2026. Journal records state open-access licenses; this audit did not independently verify publisher-level Gold Open Access status or live accessibility. Standards and manufacturer records use the explicit official-source exception. Archive existence is a mechanical check only.

| Occurrence | Claim attached to citation | Documentary assessment |
|---|---|---|
| P11:9, GS1 2018 pp. 21–25 | Standard and 860–930 MHz range | Range conflicts with the selected record; locator not represented. F07. |
| P11:9, Kommey 2023 p. 2 | Passive operation, no visual contact, environmental durability, economical tags | Energy harvesting/backscatter supported at p. 2; the broader durability and cost bundle is not established. |
| P11:11, Baccinelli 2020 pp. 4–6 | Metal structures cause reflection/refraction/diffraction | Record gives general multipath dependence at p. 8; stated locator and full phenomenon list remain unverified. |
| P11:11, Baccinelli 2020 p. 6 | Irregular RSSI-distance relation | Qualitative signal-noise relevance exists at p. 8; precise p. 6 attribution remains unverified. |
| P11:11, Ahmed 2019 pp. 2–4 | Carrier rotation motivates on-metal tag and RHCP | Record supports the circular-reader motivation at p. 1; carrier construction, unrestricted rotation, and on-metal necessity need separate grounding. |
| P11:11, Jiang 2020 pp. 2–5 | Dense tag populations can collide | Topic matches the record; exact claimed page range is only partially represented. Local 100-part capacity is a project fact, not a Jiang result. |
| P11:13, Stefanoni 2025 p. 5 | LDPL generally assumes uniform free-space attenuation | Not verifiable from the record; distinguish the general model from its selected free-space baseline. |
| P11:13, Cannizzaro 2020 pp. 5–8 | Uncalibrated propagation is unreliable in metal environments | Industrial limitation supported at p. 10; the causal calibration claim and stated locator are not fully represented. |
| P11:13, Shi 2020 pp. 4–7 | 2–3-second RSSI filtering before inversion | Filter motivation broadly relevant; numerical window and exact method not represented. |
| P11:13, Cannizzaro 2020 pp. 8–10 | Fit environment exponent and reference power empirically | Current record does not reproduce that calibration procedure. |
| P11:13, Stefanoni 2025 pp. 5,27 | LDPL distances and three-anchor trilateration | Relevant survey topic; detailed equations and locators absent from the Markdown representation. |
| P33:43, Stefanoni 2025 p. 5 | Inverse LDPL distance | Formula-level support unavailable in the record. |
| P33:45, Stefanoni 2025 pp. 27–28 | Form the LLS geometry matrix and range vector | Formula-level support unavailable; PROP instead routes the adapted matrix to algebraic derivation from Cannizzaro. Do not silently swap citations without checking source meaning. |
| P33:75, Shi 2020 pp. 7–8 | Empirically fit the pair of propagation parameters | Record describes classification/tracing, not this exact field calibration protocol. |
| P33:82, Stefanoni 2025 p. 5 | Linear fit of RSSI against logarithmic distance | Detailed fitting support unavailable in the current record. |
| P33:92, Stefanoni 2025 p. 35 | Euclidean position error | Equation is internally intelligible; source locator cannot be verified from the record. |
| P33:93, Shi 2019 p. 15 | MAE, RMSE, CDF and selected percentiles | Page-specific metric support not represented. Mathematical correctness alone does not verify attribution. |
| P33:109, Jiang 2020 pp. 4–6 | Inventory completeness formula and 98% target | Neither this exact completeness statistic nor the selected target is established by the inspected summary. |
| P33:110, Stefanoni 2025 p. 35 | Reader-to-dashboard latency below four seconds | This target is not established by the record; treat as a provisional system target. |

For source-grounding closure, verify each claim against an authorized Markdown representation exposing the relevant passage. Do not extract semantic evidence from archival PDFs under the current contract. If additional evidence remains unavailable, retain `EVIDENCE_GAP` rather than reporting a fabricated semantic PASS.

## 6. Verification results and limits

| Check | Result | Meaning / limitation |
|---|---|---|
| Existing `verify_proposal.py` | PASS, exit 0 | Reports 25 Markdown files, 20 modules, 20 unique citation patterns, 20 bibliography entries, no detected orphan entries, no detected combined citations, clean checked diagram labels, and 10 sequential Chapter 2 figures. Does not resolve the manual findings. |
| Required Chapter 1/3 modules and entrypoints | PASS | Eight Chapter 1 and six Chapter 3 modules; both indices resolve. |
| Whole-proposal local file/image targets | PASS | No missing linked local targets. Images were checked for existence only. |
| Chapter 1 figure numbering | PASS | One caption and valid prose callouts: Figure 1.1. |
| Chapter 3 figure numbering | PASS | Figures 3.1–3.6 sequential, unique, introduced before display. |
| Chapter 3 table numbering | PASS | Tables 3.1–3.5 sequential, unique, introduced before display. |
| Post-display analysis | FAIL | Missing immediately after Figure 3.4 and Table 3.1; several resource tables lack adequate explanation. F33. |
| Mermaid source coverage | PARTIAL | Seven flowcharts in Chapters 1 and 3; fences balanced. No `mmdc` executable available; rendering and visual readability were not verified. The suite's sequence-label check is not flowchart rendering proof. |
| Embedded JSON syntax | PASS | Three JSON blocks and one schema block in the audit target parse successfully. Example EPCs contain 24 hexadecimal characters and match the shown regex. This does not establish hardware EPC length or agreement between the two API examples. |
| Control characters | PASS | No prohibited controls in the inspected Chapter 1/3 Markdown. |
| Citation inventory | PASS structurally / INCOMPLETE semantically | 19 occurrences, nine source keys in the target chapters. Complete occurrence-level limitations listed in Section 5. |
| Budget arithmetic | PASS | Rp3,750,000 + 3,000,000 + 1,050,000 + 750,000 + 150,000 + 2,000,000 + 1,500,000 = Rp12,200,000. No current-price validation. |
| Spatial dimensions | PASS for linear dimensions | 13.249 - 2(0.09) = 13.069 m; 7.176 - 2(0.09) = 6.996 m. Net product is 91.430724 square metres. Gross product is 95.074824 square metres; the approved approximate 95.08 figure was not altered or treated as a material defect given approximate input dimensions. |
| Proposed antenna geometry | PASS algebraically / UNVERIFIED physically | Listed points yield A = [[0,12],[25.2,6]] and determinant -302.4 square metres; they are non-collinear. This proves neither actual column positions nor three-antenna RF coverage. |
| Schedule arithmetic | NEEDS CLARIFICATION | 127 elapsed days / 128 inclusive days; partial week and effective-week semantics unresolved. F30. |
| `git diff --check` | PASS | Existing unstaged diff has no reported whitespace errors. |
| `git diff --cached --check` | FAIL, pre-existing | Trailing spaces at P22:26,45,75; these are Markdown line-break spaces in user-staged material. Not introduced or modified by this audit. |
| Live DOI, Gold OA, prices, regulation, delivered hardware, API behavior | NOT VERIFIED | Outside this local Markdown documentary verification; no runtime claim is made. |

The artifact does not validate binary image contents, page-layout typography in exported manuscripts, full Mermaid rendering, actual radio propagation, physical survey accuracy, current regulatory compliance, laboratory results, production acceptance, or the complete upstream 236-item RTM. Upstream inspection was restricted to facts and boundaries material to this audit.

## 7. Research traceability and parameter decisions

### Research-question mapping

| Research question / objective | Existing Chapter 3 coverage | Missing closure |
|---|---|---|
| P12:8 / P13:5–6: integrated system | P33 functional cases; P34 architecture | Explicit observable pass criteria, failure behavior, mock/physical distinction. |
| P12:9 / P13:7–8: RSSI preprocessing | P33 filtering procedure | Consistent trimming, sparse windows, ownership, window stride, sensitivity evaluation. |
| P12:10 / P13:9–10: empirical parameters and distance accuracy | P33 calibration | Per-antenna/global definition, independent evaluation, radial-distance assessment. |
| P12:11 / P13:11–15: calibrated vs baseline position accuracy | P33 spatial comparison | Complete comparator, sample plan, pairing, exclusions, metric denominators. |
| P12:12 / P13:16–17: density robustness | P33 density procedure | Inventory versus valid-coordinate availability, load distribution, repetitions, latency contract. |

### Decisions a successor must not invent

| Decision | Existing starting point | Required resolution |
|---|---|---|
| Trimming convention | P25 explicitly uses 20% per tail | Synchronize calibration and inference; retain rounding/fallback semantics. |
| Window | Initial 2–3 seconds | Define stride, membership, clock, and evaluation plan. |
| Status thresholds | Initial 30 and 120 seconds | Resolve the middle interval, equality boundaries, initial history, and no-event timer. |
| Residual | Range-consistency intent exists | Definition, units, threshold tuning, and evaluation order remain unspecified. |
| Baseline | `n = 2`, theoretical intercept unspecified | Resolve effective-exponent interpretation and complete the comparator. |
| Coordinate point | Continuous part-associated position | Define surveyed reference point and attachment/height convention. |
| Spatial quality target | P26 mentions MAE <= 1.5 m | Preserve as a provisional target unless authoritative acceptance evidence exists; define aggregation. |
| Inventory target | At least 98% per observation interval | Define exact counting and repeated-window aggregation separately from localization coverage. |
| Latency target | Below four seconds | Define clock-valid start/end events and target statistic. |
| Device observation identity | Gated upstream | Do not invent a timestamp heuristic as the final contract. |
| Thesis API route | Explicit user-selected route | Preserve it; document upstream mapping separately. |

Some issues reach the approved Chapter 2 baseline: F07, F10, F19, and F22. Record the dependency and seek explicit scope for any necessary baseline clarification. Style approval must be preserved, and this report grants no authority to rewrite those sections.

## 8. Successor workflow and verification cases

Recommended order after explicit correction authorization:

1. Resolve unsupported field/partner claims and identify the evidence boundary for each scientific claim: F01, F02, F06, F07.
2. Resolve shared decisions and lifecycle contradictions: F09–F14, F19, F31, F32.
3. Define gate-aware interfaces, persistence, and commissioning boundaries: F15–F18, F27, F28, F34.
4. Complete the experimental protocol and question-to-evidence mapping: F08, F20–F26.
5. Reconcile resources and calendar dependencies: F29, F30.
6. Apply narrative, terminology, and post-display improvements to authorized Chapter 1/3 files: F03–F05, F33.
7. Run the existing checker and repeat semantic comparison. Preserve user staging; a passing linter alone cannot close this audit.

Minimum future verification cases:

| Case | Required observable result |
|---|---|
| 100 RSSI samples, approved 20% per-tail rule | Exactly 20 samples discarded at each end; 60 averaged in both calibration and inference. |
| Zero samples; one through four samples; five samples | Explicit no-data outcome or documented fallback, with no division by zero and no fabricated coordinate. |
| Three non-collinear antennas with inconsistent ranges | Geometric-consistency failure prevents a false current update even when the linear equations solve exactly. |
| First encounter with fewer than three antenna observations | No invented prior coordinate. |
| Previously valid part with no further messages | Timer-driven state progression occurs without requiring a new tag read. |
| Ages exactly 30 seconds, between 30 and 120 seconds, exactly 120 seconds, above 120 seconds | One documented transition table applies consistently in prose, flowchart, tests, and presentation. |
| Delayed older observation after a newer coordinate | Raw evidence preserved without incorrectly regressing current position/time. |
| Replayed observation after 60 seconds or process restart | Outcome follows the approved durable identity/replay contract; no inflated read counts. |
| HTTP timeout, nonfinite distance, missing antenna, invalid response | Explicit failure/retention behavior with recorded reason and preserved evidence. |
| Network outage followed by MQTT acknowledgement only | Local completion follows the documented application receipt boundary. |
| Multi-tag windows at 20, 50, and 100 tags | Separate inventory counts, three-antenna coverage, valid-position counts, exclusions, and latency records. |
| Paired baseline/calibrated evaluation | Same raw windows, documented preprocessing, complete parameter versions, separate tuning/test data, explicit denominators. |
| Moving part and post-stop convergence | Distinct synchronized measurement protocols with interpretable spatial error and convergence duration. |
| Mock integration and delivered-hardware integration | Results labelled separately; mock PASS does not close RF/SDK or field-performance gates. |

## 9. Snapshot and preservation evidence

The existing user changes at the captured hash/index baseline were:

```text
M  proposal/1.1_Latar_Belakang.md
M  proposal/1.2_Rumusan_Masalah_dan_Objek_yang_Dirancang.md
M  proposal/1.3_Tujuan.md
M  proposal/1.4_Batasan_Proyek.md
M  proposal/1.5_Urgensi.md
M  proposal/1.6_Relevansi_dengan_Industri_atau_Akademik.md
M  proposal/1.7_Kerangka_Penelitian.md
M  proposal/2.1_Penelitian_Terdahulu.md
M  proposal/2.2_Teknologi_UHF_RFID.md
M  proposal/2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md
M  proposal/3.1_Garis_Besar_Proyek.md
M  proposal/3.2_Diagram_Alir_atau_Flowchart.md
M  proposal/3.3_Prosedur.md
M  proposal/3.4_Desain.md
M  proposal/3.5_Sumber_Daya.md
M  proposal/3.6_Rencana_Jadwal.md
```

The final preservation check compares existing Markdown hashes and complete Git index entries against the pre-audit snapshot. File hashes and final check results follow.

### Audited manuscript SHA-256 manifest

| Path | SHA-256 |
|---|---|
| `proposal/1.1_Latar_Belakang.md` | `c61e073c975dff1b5dde82733c564a8534546b0f4e2bc50bd1bbb1ead105aa28` |
| `proposal/1.2_Rumusan_Masalah_dan_Objek_yang_Dirancang.md` | `f49e54d9d5d199c40c0816a6861b9abbe15a01092ad93065d51082e94900dd00` |
| `proposal/1.3_Tujuan.md` | `1bd5988c102d3a9c816efec41b779804cf4e44813415e8f4fe137bee6afd2ac9` |
| `proposal/1.4_Batasan_Proyek.md` | `3f01d2b3970346722c8be4af54f26893ec1ad1cd5f29e29054155798e22329c7` |
| `proposal/1.5_Urgensi.md` | `e221d4f87bb94c22975a68cb1c65c8852356578c18bab542a6bc8a8f48deac66` |
| `proposal/1.6_Relevansi_dengan_Industri_atau_Akademik.md` | `a52889cd5e10c3b54d96df5e977375341b1d99403d0e7958c90a11d6d80c9c0c` |
| `proposal/1.7_Kerangka_Penelitian.md` | `9282a7143a50c3ff169a74f517981230e4cbeae2d59d10ff4b14bde8020bdabc` |
| `proposal/1.8_Mitra.md` | `3c63a1b6054218b9d4ce23549372f25c5f19202a0a4a40a6299942249eb38fb3` |
| `proposal/2.1_Penelitian_Terdahulu.md` | `b4fab67addc1c846aff6a714f75842cc2a63fd25a2b0d8e4ac2ec563ee061a03` |
| `proposal/2.2_Teknologi_UHF_RFID.md` | `b469a2c3c79cf18a645fca61bd934db8929ce6cf8eafe791c7112ee3e2799d43` |
| `proposal/2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md` | `5eb5fe57525f9f74da78495816af79fac0591985a84bd367c9fef089a178cbdd` |
| `proposal/2.4_Objek_dan_Lingkungan_Lokalisasi.md` | `097b54e8be2954b795b947fc5ae9deef0732b4b0297617841d68dc78a2dfcdec` |
| `proposal/2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md` | `f6b8109c9a76953224f3411fdb7689c0b6665d3599989a12feba5aa8b6b70c3a` |
| `proposal/2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md` | `3dd1ff04c29b134bc09e89a92e5692aecb4e659873e7b46aea435b44217faed2` |
| `proposal/3.1_Garis_Besar_Proyek.md` | `07bdb9d85c06301e16993aa5b078ca1eb690caa202cd1f2d917375e9817dd071` |
| `proposal/3.2_Diagram_Alir_atau_Flowchart.md` | `a8e144db0a992de8893fe5747a73eae0046cba5eacb370b729b148c01bf3887e` |
| `proposal/3.3_Prosedur.md` | `9d9fcdab2659f5a0c6c487fe329491ab6a7dbb102f2ab65ca5a90269dbb2b16c` |
| `proposal/3.4_Desain.md` | `8534396c839b2487ea46adf7532c6b7768227ca3485012ee9b2f39c2fca5fca5` |
| `proposal/3.5_Sumber_Daya.md` | `b232e6061f35312efe9e4283003053a8c3572fb9cdc5c853e83fb56ce7579cb7` |
| `proposal/3.6_Rencana_Jadwal.md` | `d42c6a0482b76dc1e8f19361fc19b00aad9e2d84d2ae0c7d1f02c90bb98619ab` |
| `proposal/BAB_1.md` | `5a2f60d5864a2349e37d029a4d618df9aad4f3e74259af5ec2174b83d804f38d` |
| `proposal/BAB_2.md` | `8e7d45776a8ff91d0f242f7373b1af1c4e27424d6d9bdb2e3b5e45019a84b059` |
| `proposal/BAB_3.md` | `c8fa802a473f67dee3ecea919106c79c3e11fadd959c98d689f9c2c5834aa194` |
| `proposal/DAFTAR_PUSTAKA.md` | `670be408ba2dbe47799b9e789d3008ace4596fae5b3ace724831f797fa841781` |

### Concurrent changes and final preservation checks

- All 24 captured proposal manuscript/index/bibliography files retain their SHA-256 values.
- Complete Git index entries are identical to the hash-snapshot baseline. The earlier discovery scan had shown mixed staged/unstaged manuscript states; staging changed externally before that baseline was captured. This audit issued no Git index mutation.
- Three pre-existing instruction files changed during the audit through external workspace activity: `AGENTS.md`, `proposal/AGENTS.md`, and `.agents/skills/proposal-drafting-ops/SKILL.md`. Their diff was reread. No manuscript content changed.
- The new guidance confirms that Section 3.3 owns procedures and Section 3.6 owns the calendar, Section 1.6 excludes bibliographic compliance as an academic contribution, and Section 1.5 should avoid duplicate calibration urgency. The inspected P33:3, P16:15–17, and P15:15 already satisfy these specific requirements. The added Chapter 2.1 structure rule does not authorize an audit-driven change to that protected section.
- The other 59 pre-existing Markdown files in the captured thesis snapshot retain their SHA-256 values.
- All 44 captured upstream Markdown files retain their SHA-256 values; upstream working-tree status remains clean.
- This report is the only repository file created or edited by this audit and remains untracked.

| Concurrent instruction file | SHA-256 after rereading |
|---|---|
| `AGENTS.md` | `86125def5b0ed20110e6e7cb548ab921c33dd510a8d84884d483faebe83df268` |
| `proposal/AGENTS.md` | `7bfa2b77213a78edea097d5fbede5717333b89121f609b360a612167ca8fdf35` |
| `.agents/skills/proposal-drafting-ops/SKILL.md` | `ef76658ab4cb4461af391b255786c6a322bb5aaabce60a2ec0d5b0f34d5e6173` |

## 10. DOX closeout

The closest owner is `reference/AGENTS.md`, which already owns research notes, evidence review, and provenance. This report adds an audit record within that existing boundary; it creates no new directory, child DOX, ownership rule, or workflow contract. Root and child DOX files were intentionally not edited by this audit, as were all manuscripts, the bibliography, citation records, skills, and upstream documents, in accordance with the user's read-only audit instruction.

No staging, unstaging, commits, manuscript corrections, hardware operations, or implementation work were performed by this audit. The only authorized repository addition is this report.
