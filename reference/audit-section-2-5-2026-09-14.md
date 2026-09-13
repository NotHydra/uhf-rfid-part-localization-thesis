# Section 2.5: Direct PDF Evidence Audit

## Scope and verdict

**Verdict: Section 2.5 does not pass scientific citation verification.** Several central methods and performance statements are attributed to papers that do not describe them. Correct figure provenance and bibliography parity do not resolve these semantic failures.

- Consultation date: 2026-09-14, Asia/Makassar.
- Audited manuscript: [Section 2.5](../proposal/2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md), all 105 lines, including the introduction, five subsections, five displayed equations, all parameter definitions, three figures and captions, and uncited design/status passages. There are no tables in this section.
- Repository HEAD: `c8a31c1f626ab728be47cd48d0ebcfd8cf93e0af`.
- Audited manuscript SHA-256: `bc59ee703a26d219a81c06886281af0bebcb37c01dc8fc85fbca54beff3c1120`.
- Baseline working tree: existing staged modifications to the root and proposal DOX, the drafting skill, and Section 2.5; one staged image deletion and two staged image renames. Findings refer to the working-tree manuscript, not the older HEAD version.
- Concurrent repository activity advanced HEAD to `7f54a794ba131e446a0f77dd1addf59c18d0ac8e` before closeout and committed the previously staged work. The manuscript SHA-256 remained identical, so the audited text and all line references remain current. This audit performed no staging, unstaging, or commits; equality of the initial and final staged diffs cannot be asserted across that external activity.
- Authorization: the user explicitly authorized direct semantic access to source PDFs for this audit. This task-specific exception does not establish a permanent change to the repository's Markdown-only policy.
- Source boundary: the eight archived PDFs actually cited in Section 2.5. Citation Markdown identified the files; conclusions below were checked against PDF text and, for selected equations and figures, rendered PDF pages. No quarantined sources were consulted. No additional reference was silently substituted.
- Coverage: 22 citation occurrences from eight sources, totaling 141 PDF pages. Every cited page range was inspected; full-document searches and relevant surrounding sections were used to investigate attribution gaps. This is a complete audit of the manuscript section, not a claim that every page of every paper received an independent editorial review.
- KRA Traceability project authority was not consulted. Project dimensions, hardware selections, capacities, and status policies are classified as project assertions requiring their own provenance, not certified as upstream requirements by this report.
- Manuscript, bibliography, citation metadata, PDFs, images, and staged changes were preserved. This report is the audit deliverable; corrections have not been applied.

## Priority findings

### F01. The truncated-mean method and its claimed comparative advantages are misattributed

**High priority; manuscript lines 33–35, with consequences at lines 48 and 54.** Tong, pp. 4–6, describes LDPL conversion followed by quadratic curve fitting over overlapping distance time slices and weighted fusion of fitted curves. Pages 7–8 add a Kalman filter. Page 8 and Figure 10 on p. 9 compare the proposed method with an ordinary mean filter. The paper does not establish RSSI sorting, symmetric tail trimming, a 20% trimming parameter, or superiority of a trimmed mean over a median. Full-document searches for trimming, truncation, median, and outlier terminology were followed by inspection of the actual method and comparison sections.

The manuscript assigns Tong a different algorithm. Its proposed preprocessing also occurs before distance conversion, whereas Tong's main curve-fitting method acts on distances after conversion. Retain the 20% value only as an explicitly provisional project parameter if that design remains intended; obtain a source for the actual estimator and separate any comparative claim from the design choice. Do not rename Tong's weighted fusion as a truncated mean. Define whether 20% applies to each tail: the present wording removes 40% in total and retains 60%, before rounding for finite sample counts. The text does not define rounding or a minimum valid sample count.

### F02. The cited Stefanoni pages do not establish the presented closed-form coordinate solver

**High priority; lines 75–93.** Stefanoni, p. 5, discusses LLS as a way of estimating the path-loss exponent. Pages 6–8 discuss channel response and CSI. They do not present the manuscript's circle-subtraction matrix, normal-equation inverse, or comparison against iterative local minima/divergence. The relevant trilateration section is pp. 27–28: Equation (32) is a nonlinear range-error objective followed by first-order Taylor approximation and iteration.

This is a substantive attribution mismatch, not merely an imprecise page locator. Cannizzaro, p. 6, supplies explicit three-beacon coordinate equations that can support a carefully identified algebraic adaptation; it does not print the general normal-equation formula used in the manuscript. Obtain a directly supporting primary source or explicitly show a derivation from a supported starting point. Do not retain the claim that Stefanoni pp. 5–8 proves stable, low-complexity, closed-form coordinate LLS.

### F03. The free-space exponent is ambiguous for passive backscatter RSSI

**High priority; lines 39–57.** The manuscript defines RSSI as the return signal measured by the reader but assigns the generic one-way free-space exponent `n = 2` without qualification. Zhang, p. 6, Equation (16), explicitly contains a distance-to-the-fourth denominator for received modulated backscatter power. Baccinelli, p. 8, Equation (1), likewise includes a fourth-power distance factor.

Audit inference: under fixed gains and other fixed factors in the ideal monostatic return-power model, `P_r ∝ d^-4`, corresponding to a `-40 log10(d/d0)` slope. If that entire slope is represented as `-10n log10(d/d0)`, its ideal effective exponent is 4. This does not require an empirically fitted exponent to equal 4 in the actual environment. It requires the manuscript to define whether `n` denotes a one-way channel exponent or an effective return-link exponent. Stefanoni p. 5 does not establish `n = 2` for the particular reader-return RSSI observable.

### F04. The phase and eight-centimeter interference explanation exceeds the source

**High priority; lines 7 and 16.** Zhang, p. 6, Equation (18), supports path-dependent complex phases and superposition; p. 7, Figure 4, depicts vector addition. The manuscript's phase-difference expression is a derivation of the propagation term, not a printed equation from the cited page, and its sign depends on the phase-delay convention. Reflection coefficients and geometry also matter.

A quarter-wavelength change in the path-length difference gives a propagation-phase change of `π/2` in the manuscript's own expression. Opposite-phase interference requires a change of `π`. A physical reflector displacement can produce twice that path-length change under a particular geometry, but an arbitrary object or reflector displacement does not. Zhang does not establish the manuscript's general eight-centimeter switching rule. Remove that quantitative generalization or supply its exact geometric assumptions and direct evidence. Multipath is caused by multiple propagation paths, not simply by operating at 920 MHz.

### F05. The metal-conductivity claim is not supported by Baccinelli pp. 6–8

**High priority; line 7.** Those pages describe inventory settings, coding and acquisition frequency, and RSSI/phase measures in upper-limb rehabilitation. They do not substantiate high conductivity causing strong reflection with relatively small energy loss from the listed industrial steel objects. Page 8 supports a multipath contribution and noise oscillations at unchanged distance. It is not evidence for the separate material-reflection assertion. Narrow the claim to what is present or obtain an appropriate primary material/propagation source.

### F06. Industrial obstruction duration and carrier motion are overextended citations

**Medium priority; line 18.** Cannizzaro pp. 6–9 covers BLE localization, industrial experimental environments, and averaging. General shadowing is discussed elsewhere, including p. 2 and the conclusion on p. 15, but the cited range does not establish passive UHF RFID communication interruption lasting several seconds due to a passing forklift or worker. The source has no measured duration supporting that sentence.

Ahmed and Quanyuan pp. 2–4 describes reader antenna geometry, design evolution, and parametric analysis. The p. 1 introduction discusses arbitrary tag orientation and circular polarization, but does not investigate a freely swinging industrial tag carrier. Separate a supported polarization/orientation statement from the proposed mechanical scenario. Correcting the page number alone will not establish that scenario.

### F07. DFSA evidence does not validate the selected window or installed reader throughput

**Medium priority; line 22.** Jiang pp. 4–7 analyzes frame sizes, population estimates, and successful/idle slot probabilities. Its results on p. 9 use MATLAB simulations with 1,000–10,000 tags; it is not a Chainway URA4 multi-antenna timing experiment. The paper supports DFSA principles, not the sufficiency of 2–3 seconds for 100 parts or the effect on moving-part displacement. The manuscript does correctly call the window provisional. Preserve that qualification and separate the protocol citation from the project-specific capacity/timing hypothesis.

### F08. Read count does not establish unobstructed main-beam coverage

**Medium priority; line 35.** Jo and Park pp. 4–5 studies head orientation, reader distance, tag spacing, and tag construction. Page 5 associates different tag counts with different tag dimensions and types. It does not establish that high detection frequency proves main-beam placement without significant obstruction. Read count may be evaluated as a quality feature, but the proposed physical interpretation is unsupported and confounded by variables examined by the source itself.

### F09. The stochastic LDPL equation and calibration recipe are only partly sourced

**High priority; lines 39–57.** Stefanoni p. 5, Equation (3), is a path-loss equation without `X_sigma`. It defines a reference distance but does not fix it at one meter, give the manuscript's normal-distribution term, or provide the full joint slope/intercept fitting procedure for `n` and reference RSSI. Tong p. 4, Equation (1), does explicitly contain zero-mean normal shadowing, but it is not the source cited at this equation and uses an active 433 MHz system in its experiment.

Converting path loss to RSSI and algebraically inverting the model are defensible derivations under stated assumptions. They are not verbatim source formulas. Omitting the random term yields a nominal inversion, not proof of unbiased distance estimation. Neither cited source proves that the selected trimmed mean removes shadowing or that calibration will significantly reduce error at PT XYZ. Identify transformations, justify the observable model, provide a direct fitting source or a transparent derivation, and frame improvement as an evaluation hypothesis.

### F10. The geometric solver omits validity conditions and conflates residuals

**High priority; lines 61–93 and 101.** Circles centered at different antennas are not concentric. Three range measurements provide a unique ideal 2D solution only under suitable geometry and consistency conditions. Stefanoni pp. 27–28 explicitly discusses collinearity and inconsistent intersections, but the manuscript does not carry those conditions into the inverse or its observation gate.

The normal-equation expression is defined only when the geometry matrix has full column rank. With three anchors, the subtracted system is square, `2 × 2`. For a nonsingular matrix it is exactly determined and has zero linear residual even when the original range circles are inconsistent. Minimizing that linear residual is not equivalent to minimizing the original geometric range-error objective. See the independent calculation below. Claims of numerical stability also need conditioning qualifications; deterministic execution alone does not establish stability or accuracy.

### F11. The range-to-planar-circle transition lacks a height assumption

**High priority; lines 43, 50–54 and 61–66.** The distance is defined as physical Euclidean antenna-to-tag separation and then used directly as a 2D circle radius. That requires coplanar geometry or an explicit relation between slant range and planar range. Neither the cited geometry passage nor the manuscript establishes equal antenna/tag elevation or a height-compensation assumption for the proposed installation. This is a mathematical modeling gap identified by the audit, not a claim that the PDFs studied the PT XYZ mounting arrangement. Resolve the assumption before interpreting solver outputs as measured planar coordinates.

### F12. Floor markings are treated as an impermeable physical constraint

**High priority; line 97.** A painted boundary does not establish that a physical part cannot cross it. The stated bounding rectangle is a project parameter with no citation in this paragraph. Projection into it is a proposed policy, not evidence that the object is inside it. A projection may be useful under an explicit inside-area prior, but cannot itself establish that prior or replace handling of departures and inconsistent observations. Keep geometry provenance, computational projection, and physical-presence evidence distinct.

### F13. Missing signal is promoted into knowledge of physical location or departure

**High priority; lines 99–105.** The five-to-twenty-second forklift duration is uncited. The 30-second and 120-second thresholds are properly described as provisional, but the ensuing narrative still treats retained coordinates as knowledge that the object remains there and prolonged silence as confirmation of departure. None of the eight cited PDFs validates these thresholds or those state meanings. Missing reads alone do not distinguish departure, obstruction, reader failure, or other unavailable observations.

The text also leaves the interval after 30 seconds and through 120 seconds unspecified, omits the case where no previous valid coordinate exists, and treats detection by all three antennas as sufficient for a new valid position without a geometry or range-consistency check. These are design completeness issues in addition to citation gaps. Keep them as unresolved design questions requiring the owning project authority; this report does not choose new policy values or statuses.

### F14. Source context and primary-source requirements need explicit treatment

**Medium priority; throughout.** Stefanoni is a survey, not a primary experiment or an original derivation of the chosen solver. Tong's platform uses active 433 MHz nodes; Cannizzaro uses BLE beacons; Zhang localizes a mobile reader using fixed tags and phase differences; Baccinelli addresses rehabilitation; Jo and Park addresses wearable head orientation. Their relevant mathematical or physical concepts can be transferable, but their setups and performance cannot be presented as direct validation of this passive UHF RFID part-localization design. The repository's primary-source requirement also remains unresolved where only a survey is cited. Do not automatically import older references from those papers: a new source must independently meet the publication/access rules.

### F15. Citation presence and repository instructions can conceal semantic failures

**Medium priority; lines 3, 16, 18, 30, 48–57, 75–105.** Several assertions carry no adjacent citation or rely on a paragraph-end source that establishes only part of the paragraph. The introduction mixes design scope with unsourced performance and RF claims. The existing proposal verifier passes citation parity and syntax but does not compare assertions with PDFs.

The proposal DOX also prescribes Stefanoni pp. 5–8 as evidence for efficiency/determinism of closed-form LLS. The PDF does not substantiate that prescription. The DOX's association of the selected filtering approach with Tong likewise cannot act as scientific evidence. These attribution instructions require reconciliation when the manuscript is corrected; they were recorded here rather than silently treated as valid source content.

## Source evidence register

Page numbers below are one-based physical PDF pages. They correspond to printed article pages for these files; Jo and Park uses the `e7-` prefix. Each PDF is linked directly. All eight files have adjacent citation Markdown and matching bibliography entries. All eight PDFs state Creative Commons open-access licensing. The issue years are within 2018–2025; Cannizzaro and Jiang belong to 2020 issues but display online publication dates in December 2019. This distinction does not invalidate their issue-year citations or the recency requirement.

| ID | Archived source and DOI | Directly verified evidence and contextual limits |
|---|---|---|
| Z | [Zhang et al., 2021 PDF](citation/zhang-dkk-2021/zhang-dkk-2021.pdf), [DOI](https://doi.org/10.3390/s21093286) | 14 pages. P. 5, Eqs. (8)–(15): two-way phase and PDOA ranging. P. 6, Section 3.3, Eqs. (16)–(18), Fig. 3: passive backscatter, shadowing/multipath factors, LOS/NLOS paths. P. 7, Fig. 4 and Eqs. (19)–(21): vector superposition and nonlinear localization/convex relaxation. No general eight-centimeter motion rule. |
| B | [Baccinelli et al., 2020 PDF](citation/baccinelli-dkk-2020/baccinelli-dkk-2020.pdf), [DOI](https://doi.org/10.3390/s20113224) | 15 pages. Pp. 6–7: inventory/encoding tests. P. 8, Section 2.3, Eqs. (1)–(2): RSSI, phase, multipath term, fourth-power distance dependence, and noise at unchanged distance. No steel-reflectivity experiment supporting the manuscript's conductivity sentence. |
| C | [Cannizzaro et al., 2020 PDF](citation/cannizzaro-dkk-2020/cannizzaro-dkk-2020.pdf), [DOI](https://doi.org/10.3390/electronics9010044) | 17 pages. P. 6, Section 3, Fig. 1: three-beacon geometry and explicit x/y expressions. P. 8, Section 4.1: BLE setup and industrial environments. P. 9: averaging over 1 minute for training and 20 seconds for testing. P. 2 and p. 15: industrial interference/shadowing context. No measured forklift interruption duration. |
| A | [Ahmed and Quanyuan, 2019 PDF](citation/ahmed-dan-quanyuan-2019/ahmed-dan-quanyuan-2019.pdf), [DOI](https://doi.org/10.1155/2019/2497450) | 9 pages. P. 1 introduction: arbitrary tag orientation and motivation for circularly polarized readers. Pp. 2–4: antenna design and parametric analysis. No swinging carrier experiment. |
| J | [Jiang et al., 2020 PDF](citation/jiang-dkk-2020/jiang-dkk-2020.pdf), [DOI](https://doi.org/10.3390/s20010228) | 13 pages. Pp. 4–7: DFSA population/frame-size analysis. P. 9: simulation setup, 1,000–10,000 tags and 5,000 simulation repetitions. No URA4 inventory timing test. |
| T | [Tong et al., 2018 PDF](citation/tong-dkk-2018/tong-dkk-2018.pdf), [DOI](https://doi.org/10.1177/1550147718779680) | 11 pages. P. 4, Eqs. (1)–(2): LDPL and normal shadowing. P. 5, Fig. 5 and Eqs. (3)–(7): overlapping slices, quadratic fitting, weighted fusion. P. 6, Eq. (8): center-dependent weights and distance-ratio localization. Pp. 7–8: Kalman filtering. Pp. 8–9: active CC1101 433 MHz system and ordinary mean-filter comparison. No trimmed-mean/median comparison or 20% trimming. |
| P | [Jo and Park, 2025 PDF](citation/jo-dan-park-2025/jo-dan-park-2025.pdf), [DOI](https://doi.org/10.1017/wtc.2024.26) | 13 pages. Pp. e7-4–e7-5, Sections 2.2–2.4: distance, spacing, tag types, RSSI and counts. Tag counts vary with construction and dimensions. No inference rule equating high count with unobstructed main-beam placement. |
| S | [Stefanoni et al., 2025 PDF](citation/stefanoni-dkk-2025/stefanoni-dkk-2025.pdf), [DOI](https://doi.org/10.3390/electronics14102069) | 49 pages. P. 5, Eq. (3): generic LDPL and exponent estimation. Pp. 6–8: CIR/CFR/CSI. Pp. 27–28, Section 3.1.2, Eq. (32): trilateration, geometry problems, nonlinear range objective and iterative Taylor approximation. This source is a survey. |

## Complete claim and content matrix

The following 70 units cover the entire section. A unit may group an equation with its immediately following symbol definitions or split a compound sentence into different evidence claims. Counts describe these audit units, not an automatically inferred number of scientific sentences. Line references address the fixed manuscript hash above.

The matrix contains 9 directly supported units, 23 partially supported units, 12 unsupported or uncited units, 10 incorrect or materially misleading units, and 16 project/editorial units. A partially supported unit still requires correction; these counts are not a percentage score of manuscript validity.

- **D: directly supported** by the cited PDF for the limited assertion recorded.
- **P: partially supported**; a relevant concept exists but the assertion, locator, scope, or required assumptions exceed the citation.
- **U: unsupported attribution or uncited scientific assertion** in the audited text. This does not establish that the proposition is universally false.
- **X: incorrect or materially misleading as stated**, established by the source or the independent checks below.
- **R: project requirement, proposed design, or editorial scope**; requires appropriate design/provenance treatment rather than being represented as a published result. This status does not certify upstream authority.

### Opening paragraph

| Unit | Lines | Claim or content | Status | Evidence and required action |
|---|---|---|---|---|
| A01 | 3 | Industrial localization requires adequate accuracy and efficient deterministic computation. | U | No source at the claim. Present measurable engineering objectives; determinism is a selected design property, not a universal scientific requirement. F15. |
| A02 | 3 | The thesis targets continuous local 2D coordinates in meters. | R | Thesis scope statement; no PDF validation is implied or needed for declaring the objective. |
| A03 | 3 | Raw RFID observations fluctuate due to multipath and cannot directly be interpreted as coordinates. | U | Relevant evidence exists in Z p. 6 and B p. 8, but no source accompanies the assertion here. Add one appropriately scoped primary citation. |
| A04 | 3 | Processing proceeds through filtering, propagation, ranging, trilateration, bounds, and status management. | R | The selected system sequence is a design synthesis, not a complete method established by any cited paper. |
| A05 | 3 | The paragraph enumerates the subsection's intended topics. | R | Editorial orientation. It does not itself validate the named truncated-mean/LLS choices. |

### Subsection 2.5.1

| Unit | Lines | Claim or content | Status | Evidence and required action |
|---|---|---|---|---|
| A06 | 7 | Exactly three physical uncertainty forms describe the industrial setting. | U | No source establishes an exhaustive three-class taxonomy. Present selected mechanisms instead. |
| A07 | 7 | Multipath comprises different propagation paths interacting with environmental boundaries. | D | Z p. 6, Section 3.3, Eq. (18), Fig. 3. |
| A08 | 7 | Multipath occurs because UHF RFID operates at 920 MHz. | X | Z explains reflection/multiple paths, not frequency as a sufficient cause. The operating frequency is also project-specific. F04. |
| A09 | 7 | Wavelength follows c/f and is approximately 32.5 cm at 920 MHz. | U | Numerically close: approximately 32.586 cm using c = 299,792,458 m/s. A derived calculation and its frequency assumption need attribution; the cited Z page gives a USA band, not a universal fixed frequency. |
| A10 | 7 | PT XYZ has an open production area with specified steel objects and crane structures. | R | Local environmental facts require field/upstream provenance; not facts established by the cited papers. |
| A11 | 7 | High steel conductivity causes strong reflection with relatively small energy loss. | U | B pp. 6–8 does not substantiate this material claim. F05. |
| A12 | 7 | Interrogation/backscatter can travel through direct and reflected paths. | P | Z p. 6 supports the general mechanism; the named local steel objects are contextual additions, not source observations. |
| A13 | 9–14 | Figure 2.7 depicts direct/reflected UHF RFID propagation and is attributed to Zhang p. 6. | D | Visually matched to Z Fig. 3. It is a source-system conceptual illustration, not the PT XYZ installation. |
| A14 | 16 | The direct path has length d and reflected paths have lengths d_i. | D | Z p. 6, Eq. (18), defines these quantities and paths. The local surface examples remain adaptations. |
| A15 | 16 | Relative phase equals 2π(d_i-d)/λ. | P | Derivable as the propagation phase-delay difference from Z Eq. (18), subject to convention and reflection effects; not printed as the asserted complete relation. F04. |
| A16 | 16 | Reflected and direct wave components superpose and reinforce/cancel according to phase. | P | Z pp. 6–7, Eq. (18), Fig. 4 support the mechanism. Complete cancellation requires amplitudes as well as opposing phase; do not imply it always occurs. |
| A17 | 16 | Any quarter-wavelength object/reflector movement can switch constructive to destructive interference. | X | The physical displacement-to-path difference relation is unspecified; the general rule does not follow. F04. |
| A18 | 16 | A stationary part's RSSI fluctuates rapidly/randomly on the specified metal floor, invalidating instantaneous ranging. | P | Z supports multipath effects, not this site-specific temporal/floor experiment. B p. 8 notes noise at unchanged distance. Separate the broad mechanism from claimed local behavior. |
| A19 | 18 | Forklift/worker shadowing interrupts UHF communication for several seconds. | P | C supports general industrial shadowing, but not this technology-specific timing observation or the cited pp. 6–9 locator. F06. |
| A20 | 18 | Swinging carriers change tag gain; therefore one sample must never be used and temporal statistical aggregation is required. | P | A p. 1 gives polarization/orientation context, not the cited pp. 2–4 carrier scenario. The mandatory aggregation conclusion is a design choice; C p. 9 provides a scoped averaging example. F06/F15. |

### Subsection 2.5.2

| Unit | Lines | Claim or content | Status | Evidence and required action |
|---|---|---|---|---|
| A21 | 22 | The system uses sliding-window aggregation to suppress fluctuations. | R | Design choice requiring empirical evaluation; T supplies overlapping distance-processing context. |
| A22 | 22 | W_k = [t-Δt,t] with a 2–3 second duration. | R | Explicit preliminary parameter. Define window indexing independently from EPC indexing, since k is later reused for the tag. |
| A23 | 22 | DFSA coordinates inventory through population-dependent frames. | D | J pp. 4–7 provides relevant frame/population analysis. The citation supports this narrow protocol concept only. |
| A24 | 22 | 2–3 seconds accommodates URA4 multi-antenna inventory for 100 parts while limiting motion. | P | The provisional phrasing is appropriate, but J does not establish the hardware throughput or motion effect. F07. |
| A25 | 22 | The duration will be evaluated and sensitivity-tested in the field. | R | Planned evaluation, not a result from J. |
| A26 | 24–28 | Figure 2.8 shows overlapping time slices from Tong p. 5. | D | Visually matched to T Fig. 5. |
| A27 | 30 | Slices consist of n basic units t and overlap neighboring slices. | D | T p. 5 explicitly defines t, n·t, and overlapping starts. |
| A28 | 30 | Overlap maintains uninterrupted RSSI capture across window transitions. | P | T uses overlapping fits to mitigate boundary-fitting effects; it does not prove uninterrupted hardware capture. Separate data acquisition from window reuse. |
| A29 | 30 | Samples in each window can be processed to reduce transient anomalies. | R | Plausible processing intent; the selected estimator's effectiveness remains to be evaluated. |
| A30 | 33 | Samples are grouped by EPC and each of three reader antennas. | R | Proposed feature organization, not T's active-node architecture. |
| A31 | 33 | Tong specifies sorting RSSI, removing α from each tail, and averaging the rest. | U | T pp. 4–7 uses curve fitting/weighted fusion, not the attributed algorithm. F01. |
| A32 | 35 | A 20% trimmed mean removes multipath extremes and is more stable than mean/more responsive than median for LDPL. | U | No such result or comparison in T. The numeric choice is provisional, but the literature claim is still false attribution. Define total/per-tail trimming separately. F01. |
| A33 | 35 | Read count indicates an unobstructed main beam; filtered values form a three-element input vector. | P | P pp. 4–5 does not establish the count interpretation. The vector construction and planned testing are project choices. F08. |

### Subsection 2.5.3

| Unit | Lines | Claim or content | Status | Evidence and required action |
|---|---|---|---|---|
| A34 | 39–40 | LDPL links received signal and distance using the displayed stochastic RSSI equation. | P | S p. 5 Eq. (3) supports generic path loss only. RSSI conversion and the added random term need explicit treatment. F03/F09. |
| A35 | 41–42 | RSSI_i is the received power measured at antenna i in dBm. | P | This is the manuscript's observable definition; S Eq. (3) is path loss in dB, not the same measured quantity. B p. 8 defines reader RSSI but requires a suitable link-model adaptation. |
| A36 | 43 | RSSI_0 is reference received power at the standard distance of one meter. | P | A reference distance is supported by S; a universal one-meter standard is not stated there. Label d0 = 1 m as a chosen convention if retained. |
| A37 | 44 | n describes environmental loss and equals two in theoretical free space. | X | The role of an exponent is supported; n = 2 is ambiguous/misleading for the defined passive return-power observable. Z Eq. (16), B Eq. (1), F03. |
| A38 | 45 | d_i is physical Euclidean antenna-to-tag distance in meters. | R | Model definition; carry its physical dimension into the 2D geometry consistently. F11. |
| A39 | 46 | X_sigma is zero-mean normal shadowing with variance σ². | U | Absent from S p. 5 Eq. (3). T p. 4 Eq. (1) supports a normal-shadowing term in its model, but is not cited here. F09. |
| A40 | 48 | The preceding trimmed mean suppresses the random shadowing variable. | U | No cited evidence for that estimator, its distributional assumptions, or its efficacy against sustained shadowing. F01/F09. |
| A41 | 48–49 | Distance equals d0·10^((RSSI0-filtered RSSI)/(10n)). | P | Algebraically follows from the stated noise-free nominal model with n nonzero. Identify the derivation and omission of the random term; do not imply an unbiased estimate. |
| A42 | 50–54 | The inverse equation's symbols denote estimated distance, reference distance/power, filtered per-antenna RSSI, and calibrated exponent. | P | Internally consistent definitions apart from the unsupported one-meter standard and unresolved observable/filter assumptions. F01/F03/F09. |
| A43 | 55 | Accuracy depends on an appropriate environment-dependent path-loss exponent. | D | S p. 5 states this dependency. It provides general survey evidence, not local experimental validation; F14 still applies. |
| A44 | 55 | A free-space n = 2 baseline becomes unreliable due to local steel reflections. | P | General multipath/environment sensitivity is supported by S p. 5; the return-link exponent and site-specific assertions require separate justification. F03/F05. |
| A45 | 57 | Known-distance calibration jointly fits n/RSSI0 by linear least squares and significantly suppresses radial error after server deployment. | P | S mentions exponent estimation with LLS but not this complete joint-fitting protocol or local performance. The measurement/setup/server steps are proposed design. F09. |

### Subsection 2.5.4

| Unit | Lines | Claim or content | Status | Evidence and required action |
|---|---|---|---|---|
| A46 | 61 | Three different antenna centers define concentric circles. | X | Distinct centers are incompatible with concentricity. C Fig. 1 and S pp. 27–28 show different centers. F10. |
| A47 | 61–62 | Each antenna range obeys (x-x_i)²+(y-y_i)² = estimated d_i². | P | Supported as ideal planar geometry by S pp. 27–28 and C p. 6; measured noisy ranges need not share an exact solution. The slant-range assumption is missing. F10/F11. |
| A48 | 63–66 | Coordinates, antenna positions, index, and radii have the listed meanings and meter units. | P | Valid notation under a planar-range interpretation; source support does not establish the specific perimeter installation. F11. |
| A49 | 68–73 | Figure 2.9 illustrates three-reference trilateration and is attributed to Cannizzaro p. 6. | D | Visually matched to C Fig. 1; original source uses BLE beacons. |
| A50 | 75 | B1(0,0), B2(U,0), B3(Vx,Vy), radii r1/r2/r3 and P(x,y) match the source. | D | C p. 6, Section 3, Fig. 1 and coordinate equations. |
| A51 | 75 | Successive circles reduce the location to a unique intersection. | P | C presents ideal geometry. Uniqueness requires valid geometry and consistent ranges; exact circles intersect in points, whereas uncertainty areas require additional interpretation. |
| A52 | 75 | Noisy estimated circles generally fail to intersect at exactly one point. | U | Supported in S pp. 27–28, but the manuscript provides no citation at this distinct assertion. Add one and qualify the physical context. |
| A53 | 75 | LLS minimizes the accumulated spatial residual from the linearized circles. | X | Linear algebraic residual and geometric range residual are not interchangeable. With nonsingular 2×2 A, linear residual can vanish for inconsistent ranges. F10 and independent check. |
| A54 | 77 | Circle subtraction removes quadratic terms without iterations prone to local minima. | P | The elimination is algebraically valid; the unqualified computational/local-minima comparison is uncited and not established by S pp. 5–8. F02. |
| A55 | 78–82 | Ap=b uses a 2×2 geometry matrix, a 2D position vector and two distance/position constants. | P | Correct dimensions for three anchors, but no matrix entries or supporting citation are supplied. Explicit entries and consistent subtraction signs are needed. |
| A56 | 84–85 | The position is obtained as (AᵀA)^-1 Aᵀb. | P | Conditional linear-algebra solution, not found in the cited S passages. Requires rank(A)=2; no unconditional inverse exists. F02/F10. |
| A57 | 86–91 | The vector, transpose, matrix product inverse, and constants are defined. | P | Symbol roles are consistent; the inverse's existence and numerical conditioning remain unstated. |
| A58 | 93 | The solver is low-complexity, stable and deterministic without iterative divergence, enabling low-latency multi-object processing. | U | S pp. 5–8 does not substantiate the compound claim. Separate algebraic operation structure from stability and unmeasured system latency. F02/F10. |

### Subsection 2.5.5

| Unit | Lines | Claim or content | Status | Evidence and required action |
|---|---|---|---|---|
| A59 | 97 | The system projects estimates into a spatial bounding box. | R | Explicit project policy, with no scientific citation or independently audited upstream authority here. |
| A60 | 97 | Parts cannot physically cross the painted boundary. | X | A location definition is not an impermeable barrier. The same subsection discusses physical departures. F12. |
| A61 | 97 | The net rectangle is 0≤x≤13.069 m and 0≤y≤6.996 m. | R | Project geometry requiring measurement/provenance; not found or expected in the literature PDFs. |
| A62 | 97 | Projection prevents confusing anomalous dashboard coordinates. | R | Intended interface effect, not a measured usability result or proof of correct physical location. F12. |
| A63 | 99 | Location reliability depends on temporal evidence and the design distinguishes active, retained, and disconnected states. | R | Separate a reasonable design motivation from the declared status policy; neither has a source here. |
| A64 | 99 | Signal disconnection identifies that the part has left the working area. | X | The text equates missing observations with one physical cause without evidence. F13. |
| A65 | 101 | Detection by all three antennas makes the data valid for trilateration. | X | Necessary observation count is not sufficient; geometry, sample/range quality, and dimensional assumptions also matter. F10/F11/F13. |
| A66 | 101 | The server updates position, current status, and latest visibility time. | R | Proposed state transition and processing responsibility; no PDF validation or runtime verification. |
| A67 | 103 | Fewer than three reads leads to retaining the last coordinate instead of estimating a new one. | R | Proposed fallback; separately define the initial case with no last valid coordinate. No blanket source proof of error reduction. |
| A68 | 103 | Forklift maneuvers typically block reads for 5–20 seconds, motivating 30 seconds. | U | No citation or field measurement is provided for the 5–20 second claim. The 30-second value is explicitly provisional. F13. |
| A69 | 103 | Within 30 seconds, retention tells the operator the object remains there and prevents flicker. | X | Stored last position does not establish current presence; flicker prevention is only an intended UI behavior. The 30–120 second interval is undefined. F13. |
| A70 | 105 | After 120 seconds the unobserved state confirms likely exit and lets operators distinguish actual departures while preserving real-time integrity. | X | The timeout is a provisional design choice; silence does not establish departure or validated real-time integrity. Exactly 120 seconds and intermediate states need an explicit policy. F13. |

## Independent mathematical checks

These checks are audit calculations, not results reported by the cited authors or field measurements. They diagnose the manuscript without introducing a new production algorithm.

### Circle subtraction and residual distinction

Subtracting circle i from circle 1 and rearranging gives, for i = 2, 3:

$$2(x_i-x_1)x+2(y_i-y_1)y=\hat d_1^2-\hat d_i^2+x_i^2+y_i^2-x_1^2-y_1^2.$$

Here `(x,y)` is the unknown planar position, `(x_i,y_i)` is anchor i, and estimated `d_i` is the associated planar radius. Thus the matrix and constants corresponding to this sign convention are:

$$A=2\begin{bmatrix}x_2-x_1&y_2-y_1\\x_3-x_1&y_3-y_1\end{bmatrix},\qquad b=\begin{bmatrix}\hat d_1^2-\hat d_2^2+x_2^2+y_2^2-x_1^2-y_1^2\\\hat d_1^2-\hat d_3^2+x_3^2+y_3^2-x_1^2-y_1^2\end{bmatrix}.$$

`A` contains the geometry coefficients and `b` contains the squared-distance/coordinate differences. When `A` is nonsingular, `(AᵀA)^-1 Aᵀb = A^-1b`, so `Ap-b = 0` for any `b` in exact arithmetic. This residual therefore cannot certify the consistency of the original three circles.

For a reproducible synthetic counterexample, use anchors `(0,0)`, `(4,0)`, `(0,3)` and estimated radii `(1,1,1)` meters. Then `A = diag(8,6)`, `b = (16,9)ᵀ`, and the solver returns `(2,1.5)`. The linear residual is `(0,0)`, while the actual distances from that returned point to all three anchors equal 2.5 m, yielding geometric range residuals of 1.5 m each. The first two unit-radius circles cannot intersect because their centers are 4 m apart. A statement that this square linear solve minimizes the original range errors is therefore unjustified. A geometric residual such as the one appearing in S Eq. (32) must be distinguished from `Ap-b`; its eventual threshold is a separate design decision.

### Planar versus physical range

If `s_i` is physical slant range, `h_i` is the antenna-to-tag elevation difference, and `rho_i` is planar range, Euclidean geometry gives `rho_i² = s_i²-h_i²`. Reusing `s_i` as `rho_i` requires `h_i=0` or a justified approximation. The manuscript currently neither establishes that assumption nor defines handling when an estimated range is inconsistent with an assumed elevation difference. The audit does not assume actual mounting heights.

### Wavelength and tail trimming

- At 920 MHz, wavelength is approximately 0.325861 m and one quarter is approximately 0.081465 m. If that quarter wavelength is the change in path-length difference, the displayed phase formula changes by `π/2`, not `π`. Physical displacement is not automatically equal to path-length change.
- Removing 20% from each of two tails retains 60% of observations, before integer rounding. Removing 20% in total is a different parameterization. No source reviewed here validates either choice for the proposed system.

## Figure and formal-integrity checks

| Manuscript asset | Original PDF object | Result and limitation |
|---|---|---|
| [Figure 2.7](../proposal/images/gambar-2.7-skenario-propagasi-multipath-zhang-2021.png) | Z p. 6, Fig. 3 | Visual match. Its moving-reader/fixed-tag room scene is conceptual source context, not evidence of the thesis layout or of a steel floor. |
| [Figure 2.8](../proposal/images/gambar-2.8-irisan-waktu-berjalan-tong-2018.png) | T p. 5, Fig. 5 | Visual match. Supports overlap geometry; does not establish a truncated-mean algorithm. |
| [Figure 2.9](../proposal/images/gambar-2.9-geometri-trilaterasi-cannizzaro-2020.png) | C p. 6, Fig. 1 | Visual match. Supports generic planar trilateration; does not establish passive UHF hardware performance or concentricity. |

- Every citation occurrence uses one source and an explicit page locator inside the parentheses. Some cited ranges are substantively wrong despite correct syntax.
- All eight unique citations have corresponding bibliography entries and paired source/metadata files.
- Existing proposal verification command: `python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py`. It passed: 20 modular subchapters, 20 bibliography entries with bidirectional parity, no prohibited terms/control characters, and its citation/Mermaid syntax checks. Those are formal checks, not a semantic endorsement of Section 2.5.
- The current verifier was rerun after the concurrent commits and also passed the new check for exactly nine sequential Chapter 2 figures. Report validation passed for all 70 consecutive audit identifiers, 15 finding identifiers, local links, table structure, control characters, the unchanged manuscript hash, and the independent residual counterexample. Both working-tree and staged whitespace checks passed; this report was the only untracked file at closeout.
- DOI access was attempted for three identifiers; the web tool returned fetch/safety errors. Live DOI resolution was therefore not certified. Source identity and semantic findings here rely on the archived PDFs, not web snippets or citation summaries.

## Required correction sequence

1. Resolve the actual estimator and its source: preserve the chosen research scope while removing Tong's incorrect truncated-mean attribution and unsupported comparisons. Retain provisional numbers only as explicit design hypotheses.
2. Define the passive-backscatter observable and path-loss exponent convention; separate published equations from transformations and empirical calibration choices.
3. Correct the phase/motion explanation, geometry terminology, planar-range assumption, rank conditions, and residual interpretation. Ground the selected solver and calibration method in direct primary evidence or clearly identified derivations.
4. Narrow the material, obstruction, orientation, read-count, and inventory statements to what each source actually establishes; obtain field evidence for project-specific timing/capacity claims.
5. Reconcile status and bounds semantics with the owning project authority in a subsequent correction task, retaining unresolved states and assumptions explicitly. Do not equate silence with departure or clipping with confirmed presence.
6. Reconcile the DOX's unsupported prescribed source attributions alongside the corrected manuscript, and repeat both formal checks and this claim-to-source audit. Preserve the approved research objective unless the user changes it.

## DOX closeout and artifact integrity

This report is a research/evidence record governed by the existing root and `reference/AGENTS.md`. It adds no new directory, workflow, or authority boundary; their child indices remain accurate. All AGENTS files were intentionally left unchanged because this task audits the current manuscript rather than approving replacements for the existing methodology or governance. F15 explicitly records the source-attribution conflict that requires reconciliation during correction. Citation metadata remains source-only and was not polluted with project-specific audit interpretations. No upstream project material was consumed, so no upstream consultation revision is asserted.

The temporary PDF text extractions and rendered checking pages were kept outside the repository under `/tmp/audit-2-5-20260914/`. They are working artifacts, not authoritative citation records. The PDF hashes below identify the durable source evidence.

| Source | SHA-256 |
|---|---|
| Z | `ef4e1a86e1f54837dfe603b79d07e5ee858941e92d5fa6e9cc88ee2dc4764a8f` |
| B | `ab54b6a91706b1306696b59e11b768d9b308c070b5d0879c467d43862f0ba0b2` |
| C | `7de653b8cf85a0c230d1a7608076df2f6314627beb08efd9d5e8748a5c1d7f13` |
| A | `3863bd6a9c1a54b82d07697aeb090b7d843334c51493ee7291cdbc424e6eed29` |
| J | `ee27eae9a34bf0f0aa76391d853a62120f43ca5103da8da3061a51f54676ccb8` |
| T | `4b3e1952616ba31696315335f6a65999ff48652b4943bfe7e604b8d948011523` |
| P | `e628489f8c9d959c15099c507a95b7dfb41ee10a910d453d3bcff2b497b3a51a` |
| S | `0cf955e95421d5edec954b14f33574a6e5670d43d89d74ffd6065b8e9ed4e11a` |
