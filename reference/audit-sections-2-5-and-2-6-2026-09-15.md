# Sections 2.5 and 2.6: Direct PDF Evidence Audit

## Scope and verdict

**Verdict: neither Section 2.5 nor Section 2.6 passes semantic citation verification in its current working-tree state.** The three literature figures are authentic and several foundational statements are supported, but central equations, metric interpretations, and operational conclusions exceed or contradict the cited PDF evidence.

- Consultation date: 2026-09-15, Asia/Makassar.
- Audited manuscripts: `proposal/2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md` and `proposal/2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md` in their current working-tree state.
- Repository HEAD at audit start: `11cf5204be9e8a758e4474488f7c8fe630e78c8c`.
- Section 2.5 SHA-256: `8fc54ee5423a95fab8aedb07b1fe3393aedb21e1df32c96605bf22530831dfd7`.
- Section 2.6 SHA-256: `977ee15e4036d57b2b56bc833e35062e5e9554d15f589cdcfe1b37eeece5dd75`.
- Baseline working tree: both audited manuscripts already had staged modifications. This audit did not modify, stage, unstage, or commit either manuscript.
- Authorization: the user explicitly authorized direct semantic inspection of the cited PDFs for this audit. The authorization is task-specific.
- Evidence boundary: the eight archived PDFs cited by the two audited sections. No quarantined reference directory was consulted, and no uncited paper was silently substituted as evidence.
- Coverage: every paragraph, displayed equation, figure, caption, parameter definition, and material design/status assertion in the two files was classified below.

## Classification

| Code | Meaning |
|---|---|
| **D** | Directly supported by the cited PDF at the stated locator. |
| **P** | Partially supported, but the manuscript adds scope, causality, precision, or implementation details absent from the source. |
| **U** | Unsupported or uncited scientific/theoretical claim. |
| **X** | Incorrect, misleading, internally inconsistent, or contradicted by the cited PDF. |
| **R** | Researcher-defined objective, architecture, test plan, threshold, or editorial statement; it is not a literature result and must be presented as such. |

## Source evidence register

| Key | Direct PDF evidence inspected | What it supports | What it does not support in the manuscripts |
|---|---|---|---|
| **Z**: Zhang et al. (2021) | pp. 6–7, Section 3.3, Equations (16)–(19), Figures 3–4 | Passive UHF RFID backscatter power with fourth-power distance dependence; LOS/NLOS multipath paths; coherent combination of path components. | PT XYZ site observations, a fixed Indonesian 920 MHz operating point, a universal 32 cm wavelength, or the asserted magnitude and timing of local RSSI fluctuations. |
| **C**: Cannizzaro et al. (2020) | p. 2 and p. 6, Section 3 and Figure 1 | Metal-rich industrial environments create interference, multipath, and shadowing in BLE; ideal 2D three-beacon trilateration geometry and its scalar closed-form coordinates. | UHF-specific forklift blockage durations, the manuscript's general matrix pseudoinverse, or a claim that the displayed solver is LLS taken from this source. |
| **A**: Ahmed and Quanyuan (2019) | p. 1 | Passive UHF tags can be arbitrarily oriented and circular polarization is used to improve communication reliability. | Measurements of the proposed hanging carrier, its gain response, or the adequacy of temporal aggregation. |
| **J**: Jiang et al. (2020) | pp. 4–7, Equations (1)–(11), Tables 1–3 | DFSA access efficiency, successful slots, tag-number estimation, and optimal frame-size selection. | Chainway URA4 multi-antenna scan time, a 2–3 second observation window, or the manuscript's inventory-completeness ratio. |
| **T**: Tong et al. (2018) | p. 5, Figure 5 and Equations (3)–(7) | Basic time units, overlapping time slices, quadratic curve fitting, and weighted fusion in overlap regions. | Truncated mean filtering, uninterrupted hardware capture, or proof that no data are lost at window boundaries. |
| **S20**: Shi et al. (2020) | pp. 2–3 and 7–8, plus pp. 12–14 for source-context confirmation | RSSI instability and skew; environment-dependent RSSI-distance mapping; the paper's tri-partition classification filter; empirical path-loss fitting as a general need. | Truncated mean filtering; the 20% trim; a comparison of an uncalibrated free-space model with an empirically calibrated model at pp. 7–8. The PDF's Equation (3) also prints the inverse exponent with the opposite sign from the audited manuscript. |
| **JP**: Jo and Park (2025) | pp. 5–6, Figures 4–6 | RSSI and tag-count observations vary with tag spacing, tag type, and experimental orientation geometry. | A general proof that read count is a sufficient telemetry-quality measure for the proposed localization system. |
| **S25**: Stefanoni et al. (2025) | p. 5, Equation (3); pp. 27–28, Equation (32); p. 35 | Generic LDPL path-loss relation and dependence on path-loss exponent; trilateration sensitivity to range errors and anchor geometry; nonlinear geometric range-error function; distinction between accuracy and precision; list of possible error metrics. | The manuscript's stochastic RSSI equation, joint fitting of both RSSI reference power and exponent, the 2x2 matrix pseudoinverse, low-latency/stability claims, or the displayed MAE and RMSE formulas. Page 35 explicitly states that precision is repeatability and was not investigated in the review. |

## Material findings

### F01 — RMSE is incorrectly promoted as the system's precision metric

Section 2.6 lines 29–32 cite S25 p. 35 while calling RMSE a measure of precision and repeatability. The source instead defines accuracy as position-distance error and precision as repeatability, then explicitly states that it only considers accuracy. RMSE computed from ground-truth distance errors remains an accuracy/error-magnitude metric with greater sensitivity to large errors; it is not, by itself, a repeatability metric. Repeated-position dispersion, such as the planned fixed-point coordinate standard deviations in line 40, is the relevant precision construct.

### F02 — Near equality of RMSE and MAE does not prove precision or absence of extreme errors

For nonnegative distance errors, RMSE is at least MAE, and equality occurs when all error magnitudes are equal. A small difference indicates limited dispersion of the observed error magnitudes, but it cannot prove high repeatability, small absolute error, or the absence of operationally important extremes. A data set in which every estimate is displaced by the same large distance can have RMSE equal to MAE while remaining inaccurate. The absolute verb `membuktikan` in Section 2.6 line 32 is therefore mathematically and academically unjustified.

### F03 — Stefanoni p. 35 does not contain Equations (2.6)–(2.8)

S25 p. 35 lists Euclidean distance, MAE, RMSE, and other functions as possible accuracy measures, but it prints none of the three formulas shown in the manuscript. Equation (2.6) is a valid 2D Euclidean-distance definition, Equation (2.7) is a valid arithmetic mean of nonnegative distance errors, and Equation (2.8) is a valid root mean square of those errors. Their mathematics can be retained, but direct formula attribution to S25 p. 35 is too strong and the role assigned to RMSE must be corrected.

### F04 — The cited Shi inverse is textually inconsistent with the manuscript and algebraically suspect

S20 p. 3 prints `rho = alpha - 10 beta log(d)` and then prints `d = 10^((rho-alpha)/(10 beta))`. Direct inversion of the first equation requires the opposite numerator order, `alpha-rho`, which is the sign used by manuscript Equation (2.3). The manuscript equation is algebraically consistent with its own Equation (2.2), but it is not the equation printed by the cited PDF. The audit must therefore record a citation mismatch rather than silently treating S20 Equation (3) as direct support.

### F05 — The LDPL equation is an adaptation, not a verbatim Stefanoni model

S25 p. 5 gives path loss in dB as `PL(d) = PL(d0) + 10n log10(d/d0)`. Manuscript Equation (2.2) converts this into received RSSI, reverses the sign, and adds a stochastic term `X_sigma`. That adaptation is conventional in broad terms, but the cited page neither defines `X_sigma` nor specifies its distribution. Moreover, Z p. 6 models passive backscatter received power with fourth-power distance dependence. The thesis must explicitly define `n` as an empirically fitted effective exponent for the complete observed backscatter link rather than importing an unexplained one-way free-space interpretation.

### F06 — The truncated-mean method is now honestly researcher-selected but remains uncited and incomplete

The current text no longer attributes truncated mean to Tong, which resolves the earlier false attribution. Nevertheless, the ordering rule and Equation (2.1) are theoretical/statistical content without a cited PDF. The integer rule is also incomplete: `m = alpha M` is not necessarily an integer, so the manuscript must state a rounding convention such as `floor(alpha M)`. The `M >= 5` threshold and arithmetic-mean fallback are researcher-defined policies, not validated results.

### F07 — The Cannizzaro source does not provide the manuscript's LLS matrix solver

C p. 6 gives a scalar closed-form trilateration solution for the special coordinate arrangement `B1(0,0)`, `B2(U,0)`, and `B3(Vx,Vy)`. It does not print `A p = b`, the entries of `A` and `b`, or `(A^T A)^-1 A^T b`, and it does not identify that displayed solution as the manuscript's LLS formulation. The circle-subtraction derivation is mathematically valid, but the manuscript must display `A` and `b` explicitly and distinguish an author-derived algebraic generalization from a formula directly reported by Cannizzaro.

### F08 — The square three-anchor solve requires rank and conditioning qualifications

With three planar anchors, subtracting one circle equation produces a 2x2 system. Non-collinearity is sufficient for exact rank two, but near-collinearity can still make the system ill-conditioned and numerically unstable. The current text correctly moves toward a geometric distance-deviation check, as supported by S25 Equation (32), but it does not define that check or its threshold. A zero linear residual of `A p-b` cannot validate the original three ranges because any nonsingular 2x2 system solves its two linearized equations exactly.

### F09 — Equal antenna elevation does not make slant range a planar circle radius

Section 2.5 line 63 states that uniform antenna elevation allows estimated physical radial distance to be used directly as a 2D circle radius. Equal elevation among the antennas does not establish zero vertical separation between antenna phase centers and the tag. If `s_i` is slant range and `h_i` is the antenna-to-tag height difference, the planar radius is `sqrt(s_i^2-h_i^2)`. The manuscript must either establish a coplanar approximation with an error analysis or project slant ranges into the horizontal plane.

### F10 — Figure provenance passes, but adaptation scope must remain explicit

All three images are direct crops of the cited objects: Section 2.5 Figure 2.8 matches Z Figure 3 on p. 6, Figure 2.9 matches T Figure 5 on p. 5, and Figure 2.10 matches C Figure 1 on p. 6. Z depicts an indoor autonomous-vehicle experiment, T depicts curve-fitting time slices, and C depicts BLE beacon trilateration. These figures support their generic concepts, not the PT XYZ installation, truncated mean, passive-UHF range performance, or the proposed antenna geometry.

### F11 — Black-box theory has no citation, and passing selected cases cannot guarantee integrity

Section 2.6 line 7 defines black-box testing and line 15 states that 100% PASS is an absolute prerequisite that guarantees data-flow integrity. The definition is an uncited software-testing claim. A 100% result across the designed cases is a legitimate project acceptance criterion, but it only establishes that those cases passed; it cannot guarantee absence of untested faults or complete end-to-end integrity.

### F12 — The cited Shi pages do not support the proposed calibration comparison

Section 2.6 line 38 cites S20 pp. 7–8 for comparing an uncalibrated theoretical vacuum exponent with an empirically calibrated on-site model. Those pages discuss the feasibility and sample-count behavior of Shi's tri-partition filter. The later experiment compares path-loss fitting and localization obtained with that filter against a mean filter, not an uncalibrated free-space baseline against field calibration. The locator and method attribution are both mismatched. `Ruang hampa` is also an unsuitable label for a practical free-space propagation baseline.

### F13 — Jiang does not define Equation (2.9)

J pp. 4–6 define expected access efficiency as successful slots divided by frame size and analyze optimal frame size as a function of tag population. The source does not define inventory completeness as identified unique tags divided by total active tags. Equation (2.9) is a reasonable researcher-defined test ratio, but it must not be presented as a Jiang formula or as proof that DFSA will recognize every tag in one observation cycle.

### F14 — Time thresholds and physical-state inference are not evidence-backed

The 30-second retention threshold and 120-second unobserved threshold are correctly described as preliminary design values, but the assertions about typical temporary blockage duration have no citation or field measurement. More importantly, radio silence cannot distinguish physical departure from shielding, tag orientation, collision, hardware failure, or network loss. The unobserved state may report absence of recent valid evidence; it cannot let an operator distinguish that a part has actually left the area without an independent observation.

### F15 — Spatial clipping is an interface policy, not localization validation

Bounding an out-of-range estimate keeps a dashboard marker inside the visual rectangle, but it does not make the estimate physically correct. Projection can conceal solver failure and accumulate invalid estimates on the boundary. The raw estimate, clipped display value, validation status, and geometric-range deviation should remain distinguishable.

## Section 2.5 claim-by-claim matrix

### Opening and Subsection 2.5.1

| Unit | Lines | Claim or content | Status | Determination |
|---|---:|---|:---:|---|
| 2.5-01 | 3 | Industrial UHF RFID localization requires adequate accuracy and efficient, deterministic distributed inference. | U/R | Accuracy is a general objective; deterministic distributed computation is the selected architecture, not a cited universal requirement. |
| 2.5-02 | 3 | The system targets continuous 2D coordinates in meters. | R | Thesis scope statement. |
| 2.5-03 | 3 | Raw observations fluctuate due to interference and multipath and cannot directly be treated as coordinates. | P | Z supports multipath; the conclusion about the complete raw observation pipeline is a system-level synthesis. |
| 2.5-04 | 3 | The pipeline runs from preprocessing through ranging, trilateration, clipping, and status management. | R | Proposed processing architecture. |
| 2.5-05 | 3 | The paragraph enumerates the subsection's topics. | R | Editorial orientation. |
| 2.5-06 | 7 | Metal-dense industrial UHF observations have dominant physical uncertainties and rapid multipath fluctuation. | P | General environmental sensitivity is supported, but no cited source measures PT XYZ. |
| 2.5-07 | 7 | Multipath means arrival through multiple paths created by environmental interactions. | D | Z p. 6, Equation (18) and Figure 3. |
| 2.5-08 | 7 | The system operates at 920 MHz with a wavelength of tens of centimeters and strong boundary sensitivity. | P/U | Z states the US 902–928 MHz band; it does not establish the thesis's exact operating channel or local sensitivity magnitude. |
| 2.5-09 | 7 | PT XYZ contains the listed steel plates, structures, machines, and crane path. | R | Local project/site fact, outside literature verification. |
| 2.5-10 | 7 | Those metal surfaces create strong reflection fields. | P | Z supports reflection from indoor objects; material-specific strength at the site is unmeasured. |
| 2.5-11 | 7 | Reader and tag paths include LOS and reflected NLOS paths at the site. | P | Generic UHF mechanism is supported by Z; the named local reflectors are an adaptation. |
| 2.5-12 | 9–14 | Figure 2.8 is sourced from Zhang p. 6. | D | Exact visual crop of Z Figure 3. |
| 2.5-13 | 16 | `d` is LOS length and `d_i` is reflected NLOS length. | D | Z p. 6 defines these quantities. |
| 2.5-14 | 16 | Different path lengths produce different arrival phases/times and coherent combination. | D/P | Z Equations (18)–(19) support coherent multipath; the manuscript's time-domain wording is a paraphrased inference. |
| 2.5-15 | 16 | Constructive/destructive combination raises or lowers received power. | P | Supported by vector combination in Z; complete cancellation also depends on amplitudes and reflection coefficients. |
| 2.5-16 | 16 | UHF wavelength is about 32 cm and a few centimeters of movement can drastically change the pattern. | P/U | Numerically plausible near 920 MHz, but the cited pages do not state this displacement rule or site effect. |
| 2.5-17 | 16 | A stationary part's RSSI fluctuates randomly and extremely over short periods in the local metal area. | P | General small-scale multipath variability is supported; the magnitude, randomness, timing, and PT XYZ setting are not measured. |
| 2.5-18 | 18 | Forklifts/workers cause shadowing and lost reads. | P | C p. 2 supports metal-object shadowing in BLE industry; it does not test UHF forklifts or workers. |
| 2.5-19 | 18 | Such blockage interrupts communication for several seconds. | U | No cited source or field observation establishes the duration. |
| 2.5-20 | 18 | Arbitrary tag orientation changes communication response. | P | A p. 1 supports arbitrary orientation and polarization reliability, not the proposed carrier's measured gain response. |
| 2.5-21 | 18 | One sample cannot be relied upon and temporal cleaning is required. | U/R | Reasonable design motivation, but the absolute claim and selected mitigation lack a direct source here. |

### Subsection 2.5.2

| Unit | Lines | Claim or content | Status | Determination |
|---|---:|---|:---:|---|
| 2.5-22 | 22 | Sliding-window aggregation is used to suppress fluctuations. | R | Selected design. |
| 2.5-23 | 22 | `W(t)=[t-Delta t,t]` with `Delta t=2–3 s`. | R | Preliminary researcher-defined parameter. |
| 2.5-24 | 22 | Two to three seconds is adequate for URA4 multi-antenna DFSA scanning. | P/R | J supports DFSA frame optimization, not URA4 timing or this duration. |
| 2.5-25 | 22 | The duration limits target displacement and will be sensitivity-tested. | R | Planned test, not a source result. |
| 2.5-26 | 24–27 | Figure 2.9 is sourced from Tong p. 5. | D | Exact visual crop of T Figure 5. |
| 2.5-27 | 29 | Time slices have length `n*t` and overlap adjacent slices. | D | T p. 5 states this directly. |
| 2.5-28 | 29 | Overlap ensures continuous acquisition with no data loss at boundaries. | X | T reuses samples for curve fitting; it does not prove uninterrupted hardware capture or zero loss. |
| 2.5-29 | 29 | Samples in each slice can be processed to reduce anomalies. | R | Generic processing intent; Tong's actual method is quadratic fitting and weighted fusion. |
| 2.5-30 | 31 | Indoor RSSI can be unstable/skewed and requires processing before ranging. | D/P | S20 pp. 2–3 supports instability, skew, and preprocessing, but not the manuscript's metal-specific mechanism. |
| 2.5-31 | 31 | Samples are grouped by EPC and three antenna indices. | R | Proposed data organization. |
| 2.5-32 | 31–36 | Symmetric truncated mean and Equation (2.1) define the estimator. | U | Mathematically recognizable, but no cited PDF supports the displayed algorithm or notation. F06. |
| 2.5-33 | 33–38 | `m=alpha*M` determines the number removed from each tail. | X | `m` must be an integer; no rounding rule is defined. |
| 2.5-34 | 38 | `alpha=20%` per tail removes 40% total and retains 60%. | R/P | Arithmetic is correct when integer handling is defined; empirical suitability is unverified. |
| 2.5-35 | 38 | The 20% choice balances anomaly rejection and retained samples. | R | Explicit hypothesis, requiring field evaluation. |
| 2.5-36 | 38 | `M>=5` is sufficient, with arithmetic mean below five. | R | Researcher-defined minimum and fallback; no cited performance basis. |
| 2.5-37 | 38 | Read count monitors tag readability across orientation variation. | P | JP records tag counts and orientation-related RSSI, but does not validate this as a sufficient localization-quality variable. |
| 2.5-38 | 38 | Three filtered RSSIs form the radial-ranging input vector. | R | Proposed interface. |

### Subsections 2.5.3 and 2.5.4

| Unit | Lines | Claim or content | Status | Determination |
|---|---:|---|:---:|---|
| 2.5-39 | 42 | Passive UHF uses two-way backscatter and ideal received power follows `d^-4`. | D | Z p. 6, Equation (16). |
| 2.5-40 | 42–45 | Equation (2.2) is the standard cited LDPL model with the stated RSSI/noise variables. | P | It is an adaptation from S25 path loss to RSSI and adds an unsupported stochastic term. F05. |
| 2.5-41 | 45 | `d0=1 m` is a standard reference distance and `X_sigma` represents shadowing fluctuation. | P/U | S20 says the reference is usually 1 m; S25 does not define `X_sigma` at the cited page. |
| 2.5-42 | 47 | Truncated mean suppresses `X_sigma`. | U | No cited experiment establishes this estimator against the assumed stochastic term or sustained shadowing. |
| 2.5-43 | 47–50 | Equation (2.3) is supported by Shi p. 3. | X/P | The manuscript sign is algebraically correct for Equation (2.2), but the cited PDF prints the opposite sign and omits explicit `d0`. F04. |
| 2.5-44 | 50 | The inverse uses calibrated `n`, reference power, and filtered RSSI to estimate distance. | R/P | Internally consistent design interpretation, subject to the unresolved link and noise model. |
| 2.5-45 | 52 | Ranging accuracy depends strongly on environment-appropriate path-loss parameters. | D | S25 p. 5 directly supports dependence on the path-loss exponent. |
| 2.5-46 | 52 | An uncalibrated theoretical exponent in local steel conditions causes large errors. | P | General degradation is supported; the local magnitude and passive-link baseline are unmeasured. |
| 2.5-47 | 54 | Calibration uses known distances and average RSSI at field points. | R | Proposed experiment. |
| 2.5-48 | 54 | Joint `n` and `RSSI0` are fitted by linear least squares. | P | S25 p. 5 mentions LLS for path-loss-exponent estimation, not this complete joint regression protocol. |
| 2.5-49 | 54 | Deploying the calibrated pair significantly reduces radial error. | U/X | Expected effect, not an established result before the field experiment; `significantly` implies unperformed statistical evidence. |
| 2.5-50 | 58–61 | Three antenna ranges define ideal 2D distance circles and Equation (2.4). | P | C p. 6 supports the geometry and solved scalar form, but does not print the general circle system. |
| 2.5-51 | 63 | Equal antenna elevations justify treating radial estimates as planar radii. | X | The antenna-to-tag height difference remains unresolved. F09. |
| 2.5-52 | 65–70 | Figure 2.10 is sourced from Cannizzaro p. 6. | D | Exact visual crop of C Figure 1. |
| 2.5-53 | 72 | Three ideal ranges reduce the location to one intersection. | P | C supports the ideal case; uniqueness requires compatible ranges and valid geometry. |
| 2.5-54 | 72 | Environmental range errors generally prevent a single exact common intersection. | P/U | S25 pp. 27–28 supports this, but the sentence itself only carries the preceding Cannizzaro citation. |
| 2.5-55 | 74–76 | Circle subtraction eliminates quadratic terms and gives `A p=b`. | P/U | Algebraically valid, but not shown by C p. 6 and the actual entries of `A` and `b` are missing. |
| 2.5-56 | 74 | The approach is efficient because it avoids complicated numerical iterations. | U | No cited source provides this comparative computational claim. |
| 2.5-57 | 78–81 | Equation (2.5) is a Cannizzaro LLS formula. | X | C provides neither this matrix expression nor that attribution. F07. |
| 2.5-58 | 81–83 | Three non-collinear anchors give a unique 2x2 analytical solution. | D/P | S25 p. 27 identifies collinearity as a problem; exact uniqueness additionally requires rank and numerical conditioning. |
| 2.5-59 | 83 | The closed form is deterministic, efficient, and low-latency for many objects. | U | No cited benchmark, complexity analysis, or system measurement supports the compound claim. |
| 2.5-60 | 83 | Geometric distance deviation should check physical consistency. | D/P | S25 Equation (32) supports nonlinear range error, but the manuscript does not define its calculation or acceptance threshold. |

### Subsection 2.5.5

| Unit | Lines | Claim or content | Status | Determination |
|---|---:|---|:---:|---|
| 2.5-61 | 87 | Estimates are projected into the stated site bounding box. | R | Project/interface policy and local geometry. |
| 2.5-62 | 87 | Projection ensures a consistent in-bounds dashboard display. | R/P | True as a display operation, but it does not validate physical position and can hide solver failure. F15. |
| 2.5-63 | 89–91 | The three status classes and transition responsibilities are defined. | R | Project state model, not a literature result. |
| 2.5-64 | 91 | Three-antenna detection plus an acceptable geometric deviation makes data valid. | P/R | Plausible gate, but the deviation metric/threshold, conditioning, sample quality, and height assumptions remain unspecified. |
| 2.5-65 | 93 | Fewer than three antennas leads to retention rather than a new coordinate. | R | Proposed fallback; the no-prior-coordinate case must remain explicit elsewhere. |
| 2.5-66 | 93 | Thirty seconds reflects typical temporary physical blockage. | U/R | The value is provisional, but the claimed typical duration lacks evidence. |
| 2.5-67 | 93 | Retention means the object is probably still at the last coordinate and prevents dashboard flicker. | P/R | Flicker suppression is a UI intent; radio silence does not support current physical presence. |
| 2.5-68 | 95 | Two minutes exceeds temporary blockage and indicates probable movement outside the area or long-term failure. | U/R | Explicit preliminary policy, but no cited or field evidence establishes the duration or cause. |
| 2.5-69 | 95 | The statuses let operators distinguish active, temporarily blocked, and departed parts. | X | The unobserved state cannot distinguish departure from detection or infrastructure failure. F14. |
| 2.5-70 | 95 | The scheme preserves real-time spatial information integrity. | U/X | No runtime evidence or source establishes this outcome; status age must remain visible and qualified. |

## Section 2.6 claim-by-claim matrix

### Opening and Subsection 2.6.1

| Unit | Lines | Claim or content | Status | Determination |
|---|---:|---|:---:|---|
| 2.6-01 | 3 | Evaluation is organized into functional, spatial-error, and operational-stability pillars. | R | Research design and editorial structure. |
| 2.6-02 | 3 | This localization task uses continuous Euclidean error rather than discrete classification metrics. | R | Thesis evaluation boundary. |
| 2.6-03 | 3 | Reliability depends on calibration, static/moving stability, multi-tag behavior, and end-to-end response time. | R/P | Reasonable engineering dimensions, but not an exhaustive cited theory. |
| 2.6-04 | 7 | Black-box testing evaluates input/output behavior without inspecting internal code. | U | Standard definition, but no source is cited. |
| 2.6-05 | 7 | Black-box testing verifies complete end-to-end distributed-IoT telemetry reliability. | U/R | Proposed application; functional cases can test interfaces but cannot alone prove reliability. |
| 2.6-06 | 9–13 | The seven-module test scope and each module's expected behavior are specified. | R | Project test plan; not literature claims. |
| 2.6-07 | 9 | Tag quieting prevents signal collision during the proposed scan. | P/U | Protocol intent is plausible, but the absolute prevention claim has no citation or test evidence here. |
| 2.6-08 | 11 | The 2–3 second window, 20% trim, and three-antenna gate are test parameters. | R | Researcher-defined cases inherited from Section 2.5. |
| 2.6-09 | 15 | 100% PASS is the functional acceptance criterion. | R | Legitimate chosen criterion when scoped to all defined cases. |
| 2.6-10 | 15 | Passing the cases is an absolute prerequisite that guarantees data-flow integrity. | X | It can establish conformance for tested cases, not guarantee exhaustive integrity. F11. |

### Subsection 2.6.2

| Unit | Lines | Claim or content | Status | Determination |
|---|---:|---|:---:|---|
| 2.6-11 | 19–22 | Position error is the 2D Euclidean distance in Equation (2.6). | P | Mathematically valid; S25 p. 35 defines distance error conceptually but does not print the formula. |
| 2.6-12 | 24–27 | MAE in Equation (2.7) is the mean of nonnegative Euclidean errors and represents aggregate accuracy. | P | Mathematically valid; S25 lists MAE as an accuracy function but does not print this formula. |
| 2.6-13 | 27 | MAE assesses proximity to a 1x1 m pallet within visual operator range. | R | Project-specific interpretation and evaluation context. |
| 2.6-14 | 29 | RMSE applies a larger quadratic penalty to large error magnitudes. | D/P | Mathematically true, although S25 only lists RMSE and does not state this explanation. |
| 2.6-15 | 29–32 | RMSE in Equation (2.8) is a precision/repeatability metric. | X | Contradicts S25's accuracy/precision distinction. F01 and F03. |
| 2.6-16 | 32 | RMSE measures dispersion around the actual value. | X/P | It measures root mean squared ground-truth error; dispersion about a mean/centroid is a different quantity. |
| 2.6-17 | 32 | RMSE near MAE proves stable precision without extreme deviations. | X | Mathematical overclaim. F02. |

### Subsection 2.6.3

| Unit | Lines | Claim or content | Status | Determination |
|---|---:|---|:---:|---|
| 2.6-18 | 36 | Operational reliability needs additional performance parameters. | R | Evaluation rationale. |
| 2.6-19 | 38 | LDPL ranging accuracy depends on `n` and `RSSI0`. | D/P | S25 directly supports dependence on `n`; joint dependence on the fitted intercept follows from the adapted model. |
| 2.6-20 | 38 | Testing compares a theoretical vacuum exponent with an on-site calibrated model. | R/X | Proposed comparison, but `free-space baseline` is the technically appropriate term and the passive round-trip interpretation must be defined. |
| 2.6-21 | 38 | Shi pp. 7–8 support that calibration comparison and expected error reduction. | X | The cited pages concern tri-partition-filter feasibility, not this comparison. F12. |
| 2.6-22 | 40 | Static stability is assessed using `sigma_x` and `sigma_y`. | R/P | Reasonable repeatability plan if repeated estimates are taken at each fixed truth point; the sampling and aggregation definition is currently missing. |
| 2.6-23 | 40 | Moving tests use periodic estimates rather than continuous trajectory reconstruction. | R | Explicit thesis scope. |
| 2.6-24 | 40 | The test measures convergence speed and absence of out-of-bounds jumps. | R/U | Valid objective, but no metric, start/end rule, or convergence criterion is defined. |
| 2.6-25 | 42–45 | Multi-tag scenarios and Equation (2.9) define inventory completeness. | R/U | Reasonable project ratio, but not a formula from J. F13. |
| 2.6-26 | 42 | Jiang pp. 4–6 directly support Equation (2.9). | X | J defines access efficiency as successful slots per frame, not unique tags identified per total tags. |
| 2.6-27 | 45 | The ratio evaluates whether DFSA recognizes all dense parts in one observation cycle. | P/R | J supports collision/access-efficiency dynamics, not guaranteed complete recognition in the proposed hardware cycle. |
| 2.6-28 | 45 | End-to-end latency runs from antenna reception to dashboard update. | R | Clear researcher-defined system metric; start/end timestamp semantics still need operational definition. |
| 2.6-29 | 47 | The framework proves the system mathematically accurate, robust, and reliable in real production dynamics. | X/R | These are future empirical outcomes, not established proposal-stage facts. Use expectation/test-intent wording. |

## Independent mathematical checks

### Truncated mean

For a symmetric per-tail trim proportion `alpha`, an implementable definition requires an integer `m`, for example `m=floor(alpha M)`, and the denominator must remain positive. At `alpha=0.2`, retaining 60% is exact only before rounding or when `0.2M` is an integer. The current `M>=5` rule is a design choice, not source-validated sample adequacy.

### Circle subtraction and the matrix solver

Subtracting the first circle from circles two and three yields one valid sign convention:

$$
2(x_i-x_1)x+2(y_i-y_1)y
=\hat d_1^2-\hat d_i^2+x_i^2+y_i^2-x_1^2-y_1^2,
\qquad i\in\{2,3\}.
$$

Thus:

$$
\mathbf A=2
\begin{bmatrix}
x_2-x_1 & y_2-y_1\\
x_3-x_1 & y_3-y_1
\end{bmatrix},
\qquad
\mathbf b=
\begin{bmatrix}
\hat d_1^2-\hat d_2^2+x_2^2+y_2^2-x_1^2-y_1^2\\
\hat d_1^2-\hat d_3^2+x_3^2+y_3^2-x_1^2-y_1^2
\end{bmatrix}.
$$

When this 2x2 `A` is nonsingular, the linear system fits `b` exactly even if the original three circles are mutually inconsistent. Consequently, `||A p-b||` is not an adequate physical validity check. The nonlinear geometric range error in S25 Equation (32), or an explicitly defined normalized variant, is the relevant consistency quantity.

### Slant range versus planar radius

If the physical range is `s_i` and the antenna-to-tag height difference is `h_i`, the horizontal radius is `rho_i=sqrt(s_i^2-h_i^2)`. Equal antenna mounting heights do not imply `h_i=0`. The 2D solver must document its coplanar assumption or the projection used.

### MAE, RMSE, and precision

For nonnegative Euclidean errors `e_k`, `RMSE >= MAE`. Their difference describes variation in error magnitudes, not repeatability of estimated coordinates by itself. Precision requires repeated measurements under controlled identical conditions and a dispersion statistic such as coordinate covariance, radial standard deviation about the repeated-estimate centroid, or another explicitly defined repeatability measure.

## Figure verification

| Manuscript asset | PDF object | Result and limitation |
|---|---|---|
| `proposal/images/gambar-2.8-skenario-propagasi-multipath-zhang-2021.png` | Z p. 6, Figure 3 | **Pass.** Exact crop; source context is an indoor autonomous vehicle, not PT XYZ. |
| `proposal/images/gambar-2.9-irisan-waktu-berjalan-tong-2018.png` | T p. 5, Figure 5 | **Pass.** Exact crop; source method is quadratic curve fitting with weighted overlap fusion, not truncated mean. |
| `proposal/images/gambar-2.10-geometri-trilaterasi-cannizzaro-2020.png` | C p. 6, Figure 1 | **Pass.** Exact crop; source technology is BLE and the figure shows ideal geometry. |

## Required correction sequence

1. Correct the accuracy/precision framework first. Retain Euclidean error, MAE, and RMSE as accuracy/error metrics; define precision from repeated fixed-position estimates and remove the RMSE-near-MAE proof claim.
2. Replace or narrowly qualify the Stefanoni p. 35 attributions for Equations (2.6)–(2.8). The source supports the metric taxonomy, not the printed formulas.
3. Resolve Equation (2.3) with a primary source whose printed inverse has the same sign and reference-distance convention, or state it explicitly as the algebraic inversion of Equation (2.2) rather than attributing the mismatched Shi formula.
4. Ground truncated mean with a directly supporting cited PDF and define integer trimming. Keep `alpha=20%`, `M>=5`, and the fallback explicitly provisional until tested.
5. Present the full circle-subtraction derivation and explicit `A`/`b` entries; cite the source only for what it actually contains. Add rank, conditioning, slant-to-planar, and nonlinear geometric-range validation requirements.
6. Replace the Shi pp. 7–8 calibration citation or rewrite the comparison as an uncited researcher-designed experiment without claiming source validation.
7. Present Equation (2.9) as a researcher-defined completeness metric; do not attribute it to Jiang's access-efficiency equation.
8. Add an authoritative source for black-box theory and rewrite 100% PASS as conformance of all defined cases, not a guarantee of complete integrity.
9. Keep the 30-second and 120-second values provisional and ensure status wording reports evidence age rather than inferring physical departure.
10. Preserve the three figures and their locators, while stating their original experimental contexts when drawing project-specific implications.

## Formal-check boundary

Citation-directory presence, bibliography parity, equation numbering, and parser success are formal-integrity checks. They cannot establish that a cited PDF semantically supports a claim. The failures above therefore remain even if the automated proposal verifier reports zero formal errors.
