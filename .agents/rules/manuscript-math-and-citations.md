---
description: Mandatory standards for LaTeX mathematical formulations, equation numbering (2.1 to 2.10), Indonesian decimal comma formatting, ITK Harvard citations, and Gold Open Access literature rules
globs: "thesis/manuscript/**/*.md"
---

# Manuscript Mathematical Formulations & Citation Rules

## 1. Mathematical Notation, LaTeX Discipline & Indonesian Number Formatting

1. **Indonesian Decimal Comma & Thousands Separator Standard (PUEBI / EYD V)**:
   - Across all Indonesian prose, tables, figure captions, and LaTeX display/inline equations in `thesis/manuscript/`, decimal fractions **must use a comma** (`{,}` in LaTeX math mode to avoid spacing gaps, e.g., `$13{,}00\text{ m} \times 7{,}00\text{ m}$`, `$\epsilon_{\max} = 2{,}26\text{ m}$`, `$\alpha = 0{,}20$`, `$91{,}00\text{ m}^2$`).
   - Thousands separators use a period (e.g., `$1.000$`, `$2.400$`).
   - Never mix English decimal points (`13.00 m` or `2.26 m`) inside Indonesian manuscript text or equations.

2. **Display Equation Formatting & Sequential Numbering**:
   - Every display equation must be enclosed in `$$ ... $$` on dedicated lines and numbered sequentially by chapter using `\tag{X.Y}` (e.g., `\tag{2.1}` through `\tag{2.10}` in Chapter 2).
   - Every symbol and variable appearing in an equation must be explicitly defined in the immediately following prose (`dengan:` or `keterangan:` in flowing narrative or structured symbol definitions) together with its physical SI unit ($\text{dBm}$, $\text{m}$, $\text{s}$, $\text{Hz}$).
   - In ODT/DOCX submission outputs (`Proposal_TA_...` / `Laporan_TA_...`, `.odt` and `.docx`), all equations must be rendered as native editable Office Math Markup Language (OMML / StarMath) equation objects—never raw LaTeX strings or rasterized images.

---

## 2. Canonical Chapter 2 Equations (2.1 to 2.10) & Literature Attributions

Chapter 2 (`thesis/manuscript/2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md` and `thesis/manuscript/2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`) maintains the **10 numbered display equations** (`(2.1)` to `(2.10)`). Their formulations and scholarly attributions are locked as follows:

1. **Equation (2.1) — Time-Windowed RSSI Observation Set**:
   $$S_i(t) = \{\text{RSSI}_{i,1}, \text{RSSI}_{i,2}, \dots, \text{RSSI}_{i,M_i}\} \tag{2.1}$$
   - Sliding/discrete observation window $\Delta t = 2\text{--}3\text{ s}$ for antenna $i \in \{1, 2, 3\}$ containing $M_i$ raw samples (attributed to **Tong et al., 2018** for time-windowed RSSI segmentation).

2. **Equation (2.2) — Order-Statistic Sorting & Trim Count $k$**:
   $$\text{RSSI}_{i,(1)} \le \text{RSSI}_{i,(2)} \le \dots \le \text{RSSI}_{i,(M_i)}, \quad k = \lfloor \alpha \cdot M_i \rfloor \tag{2.2}$$
   - Ascending order statistics with tail trim proportion $\alpha = 0{,}20$ (20% lower tail and 20% upper tail) and integer floor rounding $\lfloor \cdot \rfloor$ (attributed to **Iannizzotto et al., 2022**).

3. **Equation (2.3) — Alpha-Trimmed Mean (*Truncated Mean Filtering*)**:
   $$\overline{\text{RSSI}}_i = \frac{1}{M_i - 2k} \sum_{j=k+1}^{M_i - k} \text{RSSI}_{i,(j)} \tag{2.3}$$
   - Computes the robust filtered RSSI for antenna $i$ when $M_i \ge M_{\min} = 5$ (or falls back to the median when $1 \le M_i < 5$) (attributed to **Iannizzotto et al., 2022**).

4. **Equation (2.4) — Forward Log-Distance Path Loss (LDPL) Propagation Model**:
   $$\overline{\text{RSSI}}_i = \text{RSSI}_{0,i} - 10 \cdot n_i \cdot \log_{10}\left(\frac{d_i}{d_0}\right) + X_{\sigma,i} \tag{2.4}$$
   - Relates filtered RSSI to slant distance $d_i$ relative to reference distance $d_0 = 1{,}00\text{ m}$, antenna reference power $\text{RSSI}_{0,i}$, path-loss exponent $n_i$, and zero-mean Gaussian shadowing term $X_{\sigma,i}$ (attributed to **Pereira, 2025**; **Schyga et al., 2022**).

5. **Equation (2.5) — LDPL Distance Inversion & Ground-Plane Slant-Range Projection**:
   $$\hat{d}_{3\text{D},i} = d_0 \cdot 10^{\left(\frac{\text{RSSI}_{0,i} - \overline{\text{RSSI}}_i}{10 \cdot n_i}\right)}, \quad d_i = \sqrt{\max\left(\hat{d}_{3\text{D},i}^2 - \Delta h_i^2, \, d_{\min}^2\right)} \tag{2.5}$$
   - Inverts the deterministic LDPL relation into 3D slant range $\hat{d}_{3\text{D},i}$ and projects it onto the 2D horizontal plane via Pythagorean vertical-offset correction with non-negative real-domain clamping using antenna-to-tag elevation offset $\Delta h_i = h_{\text{ant},i} - h_{\text{tag}}$ and lower bound $d_{\min} = 0{,}10\text{ m}$ (attributed to **Pereira, 2025**; **Dahiya et al., 2026**; **Tran dan Ryoo, 2025**).

6. **Equation (2.6) — 2D Circle-Intersection Trilateration System**:
   $$(x - x_i)^2 + (y - y_i)^2 = d_i^2, \quad i \in \{1, 2, 3\} \tag{2.6}$$
   - Geometric distance equations from anchor coordinates $(x_i, y_i)$ to target part coordinate $(x, y)$ (attributed to **Jo dan Kim, 2018**; **Yu et al., 2026**).

7. **Equation (2.7) — Linearized System Matrices $\mathbf{A}\mathbf{p} = \mathbf{b}$**:
   $$\mathbf{A} = \begin{bmatrix} 2(x_2 - x_1) & 2(y_2 - y_1) \\ 2(x_3 - x_1) & 2(y_3 - y_1) \end{bmatrix}, \quad \mathbf{p} = \begin{bmatrix} x \\ y \end{bmatrix}, \quad \mathbf{b} = \begin{bmatrix} d_1^2 - d_2^2 + x_2^2 - x_1^2 + y_2^2 - y_1^2 \\ d_1^2 - d_3^2 + x_3^2 - x_1^2 + y_3^2 - y_1^2 \end{bmatrix} \tag{2.7}$$
   - Subtracting the first anchor equation ($i = 1$) as reference from equations $i = 2, 3$ yields the linear system $\mathbf{A}\mathbf{p} = \mathbf{b}$ (strictly attributed to **Jo dan Kim, 2018**).

8. **Equation (2.8) — Closed-Form Linear Least Squares (LLS) Normal Equation & Residual Check**:
   $$\hat{\mathbf{p}} = (\mathbf{A}^T \mathbf{A})^{-1} \mathbf{A}^T \mathbf{b}, \quad \sqrt{f(\hat{x}, \hat{y})} = \sqrt{\sum_{i=1}^{3} \left(\sqrt{(\hat{x} - x_i)^2 + (\hat{y} - y_i)^2} - d_i\right)^2} \le \epsilon_{\max} \tag{2.8}$$
   - Closed-form LLS estimator $\hat{\mathbf{p}} = [\hat{x}, \hat{y}]^T$ (attributed to **Jo dan Kim, 2018**) paired with the nonlinear Euclidean distance residual cost function $f(\hat{x}, \hat{y})$ (attributed to **Stefanoni et al., 2025**) bounded by the zero-leakage calibration-derived $\chi^2$ anomaly threshold $\epsilon_{\max} = \sigma_d \sqrt{\chi^2_{0,999,\,1}} = 2{,}26\text{ m}$ ($\sigma_d = 0{,}6872\text{ m}$ across 23 1D calibration windows at $\text{df} = m - 2 = 1$ and $\alpha = 0{,}001$, attributed to **Olawoye dan Gross, 2026**; **Wang dkk., 2019**; **Jing dkk., 2019**).
   - **Critical Attribution Boundary**: Never attribute the linearized matrix subtraction $\mathbf{A}\mathbf{p} = \mathbf{b}$ to Stefanoni et al. (2025). Jo and Kim (2018) owns the linearized LLS matrix formulation; Stefanoni et al. (2025) owns the nonlinear cost function $f(x,y)$ used for geometric residual validation.

9. **Equation (2.9) — Euclidean Localization Error, MAE & RMSE**:
   $$e_k = \sqrt{(\hat{x}_k - x_k)^2 + (\hat{y}_k - y_k)^2}, \quad \text{MAE} = \frac{1}{N}\sum_{k=1}^{N} e_k, \quad \text{RMSE} = \sqrt{\frac{1}{N}\sum_{k=1}^{N} e_k^2} \tag{2.9}$$
   - Pointwise 2D Euclidean positioning error $e_k$, Mean Absolute Error ($\text{MAE}$), and Root Mean Square Error ($\text{RMSE}$) across $N$ evaluation trials (attributed to **Iannizzotto et al., 2022**; **Dahiya et al., 2026**). Cumulative Distribution Function (CDF) is excluded per advisor alignment.

10. **Equation (2.10) — Coordinate Repeatability Precision (Standard Deviation)**:
    $$s_x = \sqrt{\frac{1}{R - 1}\sum_{r=1}^{R} (\hat{x}_r - \bar{x})^2}, \quad s_y = \sqrt{\frac{1}{R - 1}\sum_{r=1}^{R} (\hat{y}_r - \bar{y})^2}, \quad s_{xy} = \sqrt{s_x^2 + s_y^2} \tag{2.10}$$
    - Measures spatial dispersion across $R$ repeated estimations at a fixed reference coordinate $(\bar{x}, \bar{y})$.

11. **Section 2.11 — Empirical LDPL Calibration Invariants & Two-Tier Evaluation Architecture**:
    - **Sequential Single-Tag Calibration Invariant**: Empirical calibration of antenna propagation parameters $(P_{t,i}, n_i)$ must be executed strictly sequentially using exactly 1 physical *part-associated tag carrier* repositioned incrementally along each antenna's boresight axis facing the antenna. Simultaneous multi-tag calibration is strictly prohibited to prevent mutual shadowing, reactive near-field mutual coupling, EPC Gen2 DFSA frame collision degradation, receiver AGC dynamic compression, and confounding tag-to-tag chip manufacturing variance ($\pm 0{,}5\text{--}1{,}5\text{ dB}$).
    - **Floor Marking Boundary Clipping & Independent Per-Antenna 3D-Slant Regressions**: Ordinary Least Squares (OLS) regression is performed independently per antenna against 3D slant distance $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$ over the $1{,}00\text{--}3{,}50\text{ m}$ horizontal range (`6` core points at $0{,}50\text{ m}$ step up to `11` points `F1.00–F3.50` at $0{,}25\text{ m}$ step), stopping safely in front of opposing tripods and absorbing per-port cable attenuation differences (`3,00 m` Port 2 vs. `5,00 m` Ports 1/3).
    - **Two-Tier Evaluation Hierarchy**:
      - *Tier 1 (Propagation Model Calibration Quality)*: Evaluated per antenna using strictly literature-backed OLS goodness-of-fit metrics (positive path-loss decay $n_i > 0$, Pereira, 2025; residual degrees of freedom $\text{df} = k - 2 \ge 2$, Illowsky dan Dean, 2023; coefficient of determination $R^2$ as the primary regression evaluation metric alongside residual RMSE $\sigma$, Chicco *et al.*, 2021) and 1D distance estimation errors $|\hat{d}_{3\text{D},i} - d_{3\text{D},i}|$, strictly separated from 2D test coordinates to prevent data leakage (Kapoor dan Narayanan, 2023; Schyga *et al.*, 2022; Li *et al.*, 2026).
      - *Tier 2 (2D Spatial Localization System Performance)*: Evaluated separately using **9 independent test reference positions** arranged in a forklift-safe $3 \times 3$ grid (`U01`–`U09`, $g = 1{,}10\text{ m}$, inset $0{,}40\text{ m}$ inside the $3{,}00\text{ m} \times 3{,}00\text{ m}$ active zone, stratified into inside/boundary/outside *convex hull* zones), measuring 2D Euclidean localization error ($e_k$), MAE, RMSE, and repeatability precision ($s_x, s_y, s_{xy}$) (Pereira, 2025; Schyga et al., 2022).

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
   - **3 or More Authors**: Use first author surname followed by italicized `*et al.*`: `Iannizzotto *et al.* (2022)` or `(Iannizzotto *et al.*, 2022)`.
   - **Multiple Citations in One Parenthesis**: Separate with semicolons in chronological or alphabetical order: `(Jo dan Kim, 2018; Iannizzotto *et al.*, 2022)`.

4. **1:1 Bidirectional Bibliography Synchronization (`thesis/manuscript/DAFTAR_PUSTAKA.md`)**:
   - Every in-text citation in the manuscript must appear in `thesis/manuscript/DAFTAR_PUSTAKA.md`, and every entry in `thesis/manuscript/DAFTAR_PUSTAKA.md` must be cited at least once in the manuscript.
   - Bibliography entries must be sorted strictly alphabetically by first author surname and formatted in ITK Harvard style with complete author lists, publication year, title, italicized journal/proceedings name, volume(issue), page/article numbers, and DOI/URL.
   - **Single-Source Citation Invariant**: Cite at most one primary reference per parenthetical citation (never combine multiple sources with semicolons `(Source A; Source B)` in narrative prose).

5. **Canonical 11 Retained Primary Academic References**:
   - **Cannizzaro *et al.* (2020)** — Industrial UHF RFID RSSI propagation and multipath impairments.
   - **Dahiya *et al.* (2026)** — RSSI-based indoor distance estimation and MAE/RMSE localization evaluation.
   - **Iannizzotto *et al.* (2022)** — Alpha-trimmed (*truncated mean*) RSSI filtering and outlier suppression.
   - **Jiang *et al.* (2020)** — Passive UHF RFID tag behavior and metallic interference analysis.
   - **Jo dan Kim (2018)** — Linearized trilateration matrix formulation $\mathbf{A}\mathbf{p} = \mathbf{b}$ and closed-form LLS solver $\hat{\mathbf{p}} = (\mathbf{A}^T\mathbf{A})^{-1}\mathbf{A}^T\mathbf{b}$.
   - **Pereira (2025)** — Log-Distance Path Loss (LDPL) empirical calibration ($n$, $\text{RSSI}_0$) and distance inversion.
   - **Schyga *et al.* (2022)** — UHF RFID propagation modeling in industrial logistics/metal environments.
   - **Stefanoni *et al.* (2025)** — 2D trilateration nonlinear residual cost function $f(x,y)$ and geometric anomaly validation.
   - **Tong *et al.* (2018)** — Sliding/overlapping time-window RSSI aggregation ($\Delta t$).
   - **Yu *et al.* (2026)** — Trilateration geometry and multi-anchor spatial positioning.
   - **Zhang *et al.* (2021)** — Anti-collision and high-density UHF RFID tag reading characteristics.
   *(Plus hardware datasheets/manuals for **Chainway (2023)** URA4, **Chainway (2022)** R6, and **Zebra Technologies (2023)** TC21).*
