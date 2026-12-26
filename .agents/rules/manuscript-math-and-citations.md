---
description: Mandatory standards for LaTeX mathematical formulations, equation numbering (2.1 to 2.12 and 4.1 to 4.3), Indonesian decimal comma formatting, ITK Harvard citations, and Gold Open Access literature rules
globs: "thesis/manuscript/**/*.md"
---

# Manuscript Mathematical Formulations & Citation Rules

## 1. Mathematical Notation, LaTeX Discipline & Indonesian Number Formatting

1. **Indonesian Decimal Comma & Thousands Separator Standard (PUEBI / EYD V)**:
   - Across all Indonesian prose, tables, figure captions, and LaTeX display/inline equations in `thesis/manuscript/`, decimal fractions **must use a comma** (`{,}` in LaTeX math mode to avoid spacing gaps, e.g., `$13{,}00\text{ m} \times 7{,}00\text{ m}$`, `$\epsilon_{\max} = 2{,}26\text{ m}$`, `$\alpha = 0{,}20$`, `$91{,}00\text{ m}^2$`).
   - Thousands separators use a period (e.g., `$1.000$`, `$2.400$`).
   - Never mix English decimal points (`13.00 m` or `2.26 m`) inside Indonesian manuscript text or equations.
   - **No Over-Padded Trailing Zeros on Exact Constants & Specifications**: Do not pad exact theoretical constants, datasheet nominal specifications, integer test limits, or exact integer durations with redundant trailing zeros (e.g., write `$+30\text{ dBm}$`, `$+10\text{ dB}$`, `$-6\text{ dB}$`, `$-3\text{ dB}$`, `$-1{,}8\text{ dB}$`, `$-40\text{ dB}$`, `$5\text{ dBi}$`, `$n = 4$`, `3 detik`, `$< 1\text{ m}$` — never `$+30{,}0000\text{ dBm}$`, `$-1{,}8000\text{ dB}$`, `$-40{,}0\text{ dB}$`, `$n = 4{,}0$`, or `$3{,}0$ detik`). Preserve meaningful fixed-precision significant figures on surveyed physical coordinates/dimensions (`$13{,}00\text{ m} \times 7{,}00\text{ m}$`, `$L = 3{,}00\text{ m}$`, `$(0{,}70\text{ m}, 3{,}30\text{ m})$`), statistical metrics (`MAE`, `RMSE`, $R^2$, estimated coordinates), and literal UI screenshot readouts. Enforced automatically against over-padded 3+ trailing zeros by `verify_manuscript.py`.

2. **Display Equation Formatting & Sequential Numbering**:
   - Every display equation must be enclosed in `$$ ... $$` on dedicated lines and numbered sequentially by chapter using `\tag{X.Y}` (e.g., `\tag{2.1}` through `\tag{2.12}` in Chapter 2; `\tag{4.1}` through `\tag{4.3}` in Chapter 4).
   - Every symbol and variable appearing in an equation must be explicitly defined in the immediately following prose (`dengan:` or `keterangan:` in flowing narrative or structured symbol definitions) together with its physical SI unit (`\text{dBm}`, `\text{m}`, `\text{s}`, `\text{Hz}`).
   - In ODT/DOCX submission outputs (`Proposal_TA_...` / `Laporan_TA_...`, `.odt` and `.docx`), all equations must be rendered as native editable Office Math Markup Language (OMML / StarMath) equation objects—never raw LaTeX strings or rasterized images.

---

## 2. Canonical Chapter 2 Equations (2.1 to 2.12) & Literature Attributions

Chapter 2 (`2.2.4`, `2.5.2`–`2.5.5`, `2.6.2`) maintains **12 numbered display equations** (`(2.1)` to `(2.12)`) in strictly ascending order of appearance. Their formulations and scholarly attributions are locked as follows:

1. **Equation (2.1) — RF Power-to-dBm Logarithmic Conversion** in `2.2.4`:
   $$P_{\mathrm{dBm}} = 10 \log_{10}\!\left(\frac{P_{\mathrm{mW}}}{1\text{ mW}}\right) \tag{2.1}$$
   - Converts linear RF power $P_{\mathrm{mW}}$ (in $\text{mW}$) into logarithmic $\text{dBm}$ referenced to $1\text{ mW}$ (attributed to **Retscher, 2020, Sec. 2.1, p. 4**), explaining why passive UHF RFID backscatter powers below $1\text{ mW}$ produce negative $\text{dBm}$ values that grow more negative with distance.

2. **Equation (2.2) — Alpha-Trimmed Mean (*Truncated Mean Filtering*)** in `2.5.2`:
   $$f(q; \alpha) = \frac{1}{q - 2\lceil \alpha q \rceil} \sum_{i=\lceil \alpha q \rceil + 1}^{q - \lceil \alpha q \rceil} \mathrm{RSSI}_i \tag{2.2}$$
   - Symmetric tail-trim proportion $\alpha = 0{,}20$ over $q$ ascending-sorted observations with ceiling rounding $\lceil \alpha q \rceil$ as published (attributed to **Iannizzotto dkk., 2022, p. 10**).
   - The implemented system adopts $M_{\min} = 5$, applies floor trimming $\lfloor \alpha q \rfloor$ so that $q = 5$ retains $5 - 2\lfloor 0{,}20 \cdot 5 \rfloor = 3$ core samples, and falls back to the direct arithmetic mean (*rata-rata langsung*) for $1 \le q < 5$. The prose following `(2.2)` states this implementation adaptation explicitly while keeping the literature equation verbatim.
   - Time-windowed RSSI segmentation at $\Delta t = 2\text{--}3\text{ s}$ is attributed to **Tong dkk., 2018** in the same subchapter and carries no separate equation number.

3. **Equation (2.3) — Friis Two-Way UHF RFID Backscatter Propagation ($1/d^4$)** in `2.5.3`:
   $$\mathrm{RSSI} = \frac{G_T^2 \, G_R^2 \, \lambda^4 \, P_T \, L}{(4\pi)^4 \, d^4} \tag{2.3}$$
   - Theoretical two-way monostatic backscatter radar equation decaying inversely with $d^4$ (`-40 dB` per $10\times$ distance after dBm conversion via `(2.1)`), attributed to **Khan dkk., 2024, Sec. 3.1, p. 3, Eq. 1** (with round-trip RHCP-linear polarization coupling $\rho_{\mathrm{pol}}$ per **Rubio dan Bolduc, 2026, Sec. 2.1**, one-way $1/d^2$ contrast per **Retscher, 2020, Sec. 2.2.1, p. 5**, and metallic surface impedance-matching/gain degradation per **Zhang dkk., 2022, Sec. 5.1.1**).

4. **Equation (2.4) — Forward Log-Distance Path Loss (LDPL) Propagation Model** in `2.5.4`:
   $$P_r = P_t - 10n \log_{10}\left(\frac{d}{d_0}\right) + X_\sigma \tag{2.4}$$
   - Relates received power $P_r$ to distance $d$ relative to reference distance $d_0 = 1{,}00\text{ m}$, reference power $P_t$, path-loss exponent $n$, and zero-mean Gaussian shadowing term $X_\sigma$ verbatim from **Pereira, 2025, p. 14**; the prose explains that in the implemented 3D-LDPL system $d$ represents the 3D slant distance $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$.

5. **Equation (2.5) — LDPL Distance Inversion** in `2.5.4`:
   $$\hat{d}_i = d_0 \cdot 10^{\frac{P_{t,i} - P_{r,i}}{10n_i}} \tag{2.5}$$
   - Inverts the deterministic LDPL relation per antenna $i$ verbatim from **Pereira, 2025, p. 14**; the following prose explains the 3D-LDPL horizontal projection $\hat{d}_{xy,i} = \sqrt{\max(0,\, \hat{d}_{3\text{D},i}^2 - \Delta h^2)}$ with antenna-to-tag elevation offset $\Delta h = z_{\text{ant}} - z_{\text{tag}}$ and non-negative clamping at $0$ (**Tran dan Ryoo, 2025, Sec. 2**).

6. **Equation (2.6) — 2D Circle-Intersection Trilateration System** in `2.5.5`:
   $$(x - x_i)^2 + (y - y_i)^2 = d_i^2 \tag{2.6}$$
   - Geometric distance equations from anchor coordinates $(x_i, y_i)$ to the target part coordinate $(x, y)$ (attributed to **Pereira, 2025, p. 14**).

7. **Equation (2.7) — Linearized System Matrices $\mathbf{A}_{2,2}\mathbf{X} = \mathbf{B}_{2,1}$** in `2.5.5`:
   $$\mathbf{A}_{2,2}\mathbf{X} = \mathbf{B}_{2,1} \implies \mathbf{X} = \mathbf{A}_{2,2}^{-1}\mathbf{B}_{2,1} \tag{2.7}$$
   - Subtracting successive circle equations eliminates the quadratic terms and yields the closed-form system with $\mathbf{A}_{2,2} = \begin{bmatrix} 2(x_1 - x_2) & 2(y_1 - y_2) \\ 2(x_2 - x_3) & 2(y_2 - y_3) \end{bmatrix}$, $\mathbf{X} = [x, y]^T$, and $\mathbf{B}_{2,1} = \begin{bmatrix} x_1^2 - x_2^2 + y_1^2 - y_2^2 - d_1^2 + d_2^2 \\ x_2^2 - x_3^2 + y_2^2 - y_3^2 - d_2^2 + d_3^2 \end{bmatrix}$ as written in the manuscript component block (strictly attributed to **Jo dan Kim, 2018, p. 5**).

8. **Equation (2.8) — Nonlinear Geometric Residual Cost Function** in `2.5.5`:
   $$f(x, y) = \sum_{i=1}^{3} \left[\sqrt{(x - a_i)^2 + (y - b_i)^2} - d_i\right]^2 \tag{2.8}$$
   - Euclidean distance residual cost function $f(x, y)$ in $\text{m}^2$ bounded by the zero-leakage calibration-derived $\chi^2$ anomaly threshold $\sqrt{f(x, y)} \le \epsilon_{\max} = \sigma_d \sqrt{\chi^2_{0,999,\,1}} = 2{,}26\text{ m}$ ($\sigma_d = 0{,}6872\text{ m}$ across 23 1D calibration windows at $\text{df} = m - 2 = 1$ and $\alpha = 0{,}001$, attributed to **Stefanoni dkk., 2025, p. 27**; **Olawoye dan Gross, 2026, Sec. 4.1**; **Wang dkk., 2019**; **Jing dkk., 2019**).
   - **Critical Attribution Boundary**: Never attribute the linearized matrix subtraction $\mathbf{A}_{2,2}\mathbf{X} = \mathbf{B}_{2,1}$ to Stefanoni dkk. (2025). Jo dan Kim (2018) owns the linearized matrix formulation, while Stefanoni dkk. (2025) owns the nonlinear cost function $f(x,y)$ used for geometric residual validation.

9. **Equation (2.9) — Euclidean Position Error** in `2.6.2`:
   $$E=\sqrt{(\tilde{x}-x)^2+(\tilde{y}-y)^2} \tag{2.9}$$
   - Pointwise 2D Euclidean positioning error $E$ between the estimated coordinate $(\tilde{x}, \tilde{y})$ and the reference coordinate $(x, y)$ (attributed to **Dahiya dkk., 2026, p. 5**).

10. **Equation (2.10) — Mean Absolute Error (MAE)** in `2.6.2`:
    $$\mathrm{MAE}=\frac{1}{T}\sum_{t=1}^{T}d_t \tag{2.10}$$
    - Mean absolute positioning error across $T$ observations with pointwise Euclidean error $d_t$ (attributed to **Yu dkk., 2026, p. 14**).

11. **Equation (2.11) — Root Mean Square Error (RMSE)** in `2.6.2`:
    $$\mathrm{RMSE}=\sqrt{\frac{1}{T}\sum_{t=1}^{T}d_t^2} \tag{2.11}$$
    - Root mean square positioning error that penalizes large excursions more heavily than MAE (attributed to **Yu dkk., 2026, p. 14**). Cumulative Distribution Function (CDF) is excluded per advisor alignment.

12. **Equation (2.12) — Coordinate Repeatability Precision (Sample Standard Deviation)** in `2.6.2`:
    $$s = \sqrt{\frac{\sum (p - \bar{p})^2}{m - 1}} \tag{2.12}$$
    - Measures spatial dispersion across $m$ repeated estimations at a fixed reference position, with $p$ as each estimated coordinate component and $\bar{p}$ as its mean (attributed to **Illowsky dan Dean, 2023, p. 109**; repeated-experiment precision framing from **Schyga dkk., 2022, p. 20**). Chapter 4 reports the per-axis components $s_x$ and $s_y$ together with the combined 2D precision $s_{xy} = \sqrt{s_x^2 + s_y^2}$.

13. **Section 2.13 — Empirical LDPL Calibration Invariants & Two-Tier Evaluation Architecture**:
    - **Sequential Single-Tag Calibration Invariant**: Empirical calibration of antenna propagation parameters $(P_{t,i}, n_i)$ must be executed strictly sequentially using exactly 1 physical *part-associated tag carrier* repositioned incrementally along each antenna's boresight axis facing the antenna. Simultaneous multi-tag calibration is strictly prohibited to prevent mutual shadowing, reactive near-field mutual coupling, EPC Gen2 DFSA frame collision degradation, receiver AGC dynamic compression, and confounding tag-to-tag chip manufacturing variance ($\pm 0{,}5\text{--}1{,}5\text{ dB}$).
    - **Floor Marking Boundary Clipping & Independent Per-Antenna 3D-Slant Regressions**: Ordinary Least Squares (OLS) regression is performed independently per antenna against 3D slant distance $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$ over the $1{,}00\text{--}3{,}50\text{ m}$ horizontal range (`6` core points at $0{,}50\text{ m}$ step up to `11` points `F1.00–F3.50` at $0{,}25\text{ m}$ step), stopping safely in front of opposing tripods and absorbing per-port cable attenuation differences (`3,00 m` Port 2 vs. `5,00 m` Ports 1/3).
    - **Two-Tier Evaluation Hierarchy**:
      - *Tier 1 (Propagation Model Calibration Quality)*: Evaluated per antenna using strictly literature-backed OLS goodness-of-fit metrics (positive path-loss decay $n_i > 0$, Pereira, 2025; residual degrees of freedom $\text{df} = k - 2 \ge 2$, Illowsky dan Dean, 2023; coefficient of determination $R^2$ as the primary regression evaluation metric alongside residual RMSE $\sigma$, Chicco dkk., 2021) and 1D distance estimation errors $|\hat{d}_{3\text{D},i} - d_{3\text{D},i}|$, strictly separated from 2D test coordinates to prevent data leakage (Kapoor dan Narayanan, 2023; Schyga dkk., 2022; Li dkk., 2026).
      - *Tier 2 (2D Spatial Localization System Performance)*: Evaluated separately using **9 independent test reference positions** arranged in a forklift-safe $3 \times 3$ grid (`U01`–`U09`, $g = 1{,}10\text{ m}$, inset $0{,}40\text{ m}$ inside the $3{,}00\text{ m} \times 3{,}00\text{ m}$ active zone, stratified into inside/boundary/outside *convex hull* zones), measuring 2D Euclidean localization error ($e_k$), MAE, RMSE, and repeatability precision ($s_x, s_y, s_{xy}$) (Pereira, 2025; Schyga dkk., 2022).

---

## 3. ITK Harvard Citation Style & Gold Open Access Literature Rules

1. **Publication Recency & 100% Gold Open Access Mandate**:
   - Every cited academic paper must be published in or after **2018** ($\ge 2018$) and must be **100% Gold Open Access** (or an official publicly accessible technical standard/datasheet) with a verified local archive entry under `reference/citation/<kebab-case-citation>/`.
   - Never cite paywalled, subscription-gated, or unverified literature, and never cite sources from quarantined folders (`reference/temp/`, `reference/itk-students/`, `reference/other-students/`).

2. **Mandatory Gold Open Access Backing for Quantitative Thresholds & Selection Criteria**:
   - Every quantitative cutoff, statistical acceptance gate, model-selection criterion, or ranking rule stated in `thesis/manuscript/` or `field-documentation/thesis/` must be explicitly backed by a verified Gold Open Access source ($\ge 2018$) curated in `reference/citation/` or derive strictly from closed-form mathematical/physical laws (such as $n_i > 0$ attenuation monotonicity or $\text{df} = k - 2 \ge 2$ regression degrees of freedom).
   - Never introduce arbitrary unreferenced thresholds or ad-hoc heuristic tie-breakers into thesis evaluations or manuscripts.

3. **ITK Harvard In-Text Citation Formatting**:
   - **1 Author**: `Pereira (2025)` (narrative) or `(Pereira, 2025)` (parenthetical).
   - **2 Authors**: Always join with Indonesian `dan` (never `&` or `and`): `Jo dan Kim (2018)` or `(Jo dan Kim, 2018)`.
   - **3 or More Authors**: Use first author surname followed by plain `dkk.` (never `*et al.*`): `Iannizzotto dkk. (2022)` or `(Iannizzotto dkk., 2022)`.
   - **Single-Source Citation Invariant**: Cite strictly one primary reference per parenthetical citation; never combine multiple sources with semicolons `(Source A; Source B)` in narrative prose (enforced automatically by `verify_manuscript.py`).

4. **1:1 Bidirectional Bibliography Synchronization (`thesis/manuscript/DAFTAR_PUSTAKA.md`)**:
   - Every in-text citation in the manuscript must appear in `thesis/manuscript/DAFTAR_PUSTAKA.md`, and every entry in `thesis/manuscript/DAFTAR_PUSTAKA.md` must be cited at least once in the manuscript.
   - Bibliography entries must be sorted strictly alphabetically by first author surname and formatted in ITK Harvard style with complete author lists (joined with `dan`), publication year, title, italicized journal/proceedings name, volume(issue), page/article numbers, and DOI/URL.

5. **Canonical 11 Retained Primary Academic References**:
   - **Cannizzaro dkk. (2020)** — Industrial UHF RFID RSSI propagation and multipath impairments.
   - **Dahiya dkk. (2026)** — RSSI-based indoor distance estimation and MAE/RMSE localization evaluation.
   - **Iannizzotto dkk. (2022)** — Alpha-trimmed (*truncated mean*) RSSI filtering and outlier suppression.
   - **Jiang dkk. (2020)** — Passive UHF RFID tag behavior and metallic interference analysis.
   - **Jo dan Kim (2018)** — Linearized trilateration matrix formulation $\mathbf{A}_{2,2}\mathbf{X} = \mathbf{B}_{2,1}$ and closed-form LLS solver.
   - **Pereira (2025)** — Log-Distance Path Loss (LDPL) empirical calibration ($n$, $\text{RSSI}_0$) and distance inversion.
   - **Schyga dkk. (2022)** — UHF RFID propagation modeling in industrial logistics/metal environments.
   - **Stefanoni dkk. (2025)** — 2D trilateration nonlinear residual cost function $f(x,y)$ and geometric anomaly validation.
   - **Tong dkk. (2018)** — Sliding/overlapping time-window RSSI aggregation ($\Delta t$).
   - **Yu dkk. (2026)** — Trilateration geometry and multi-anchor spatial positioning.
   - **Zhang dkk. (2021)** — Anti-collision and high-density UHF RFID tag reading characteristics.
   *(Plus verified supplementary Gold OA physics/statistics papers and official hardware datasheets/standards in `DAFTAR_PUSTAKA.md`: **Chainway (2020)** Ant-RC05 datasheet, **Chainway (2026a)** Ant-RC05 product page, **Chainway (2026b)** URA4 datasheet, **Electron (2026)** EL-UHF-MT05, **GS1 (2018, 2025)**, and **PT Komatsu Remanufacturing Asia (2026)**.)*
