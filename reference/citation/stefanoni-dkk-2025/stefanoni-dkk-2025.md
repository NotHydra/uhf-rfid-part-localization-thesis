# Reference: Stefanoni et al. (2025) — Mathematical Formulation of LDPL Trilateration as Non-Machine Learning Baseline (100% Gold Open Access)

## 1. Bibliographic Metadata

| Parameter | Value / Description |
|---|---|
| **Article Title** | A Survey on the Main Techniques Adopted in Indoor and Outdoor Localization |
| **Authors** | Massimo Stefanoni, Imre Kovács, Peter Sarcevic, and Ákos Odry |
| **Journal Name** | *Electronics* (MDPI) |
| **Volume / Issue / Pages** | Vol. 14, No. 10, Article 2069, pp. 1–32 |
| **Publication Year** | 2025 (Published: May 20, 2025) |
| **DOI** | [10.3390/electronics14102069](https://doi.org/10.3390/electronics14102069) |
| **Full-Text HTML Link (Free)** | [https://www.mdpi.com/2079-9292/14/10/2069](https://www.mdpi.com/2079-9292/14/10/2069) |
| **Direct Download PDF Link (Free)** | [https://www.mdpi.com/2079-9292/14/10/2069/pdf](https://www.mdpi.com/2079-9292/14/10/2069/pdf) |
| **Access Status** | **100% Gold Open Access** (Free of charge, no paywall, no login required) |
| **License** | Creative Commons Attribution (*CC BY 4.0*) |
| **Consultation Date** | 2026-09-09 |

---

## 2. Standard Citation (Harvard Style)

> Stefanoni, M., Kovács, I., Sarcevic, P. and Odry, Á., 2025. A Survey on the Main Techniques Adopted in Indoor and Outdoor Localization. *Electronics*, 14(10), 2069, pp.1–32. https://doi.org/10.3390/electronics14102069.

---

## 3. Mathematical Formulation of Log-Distance Path Loss (LDPL) Trilateration with 3 Antennas

Stefanoni et al. (2025, pp. 8–14) detail the taxonomy and deterministic analytical formulation for estimating continuous two-dimensional $(x,y)$ coordinates based on Received Signal Strength Indicator (RSSI) observations without relying on Machine Learning algorithms:

### A. Log-Distance Path Loss (LDPL) Propagation Model
The attenuation of radio signal power between reader antenna $i$ ($i \in \{1, 2, 3\}$) and a transponder is modeled by the logarithmic path loss equation:
$$\text{RSSI}_i = \text{RSSI}_0 - 10n \log_{10}\left(\frac{d_i}{d_0}\right) + X_\sigma$$

where:
- $\text{RSSI}_i$ = Received power level at antenna $i$ (dBm).
- $\text{RSSI}_0$ = Reference received power level at baseline distance $d_0$ (conventionally $d_0 = 1\text{ meter}$).
- $n$ = Path loss exponent, where $n \approx 2$ in ideal free-space environments.
- $d_i$ = Physical Euclidean distance between antenna $i$ and target transponder (meters).
- $X_\sigma$ = Zero-mean Gaussian random variable with standard deviation $\sigma$ (dB) representing shadowing effects.

From the observed $\text{RSSI}_i$ value, the estimated radial distance $\hat{d}_i$ is computed analytically:
$$\hat{d}_i = d_0 \cdot 10^{\frac{\text{RSSI}_0 - \text{RSSI}_i}{10n}}$$

### B. 2D Geometric Solution via Linear Least Squares (LLS)
With **3 fixed Ant-RC05 panel antennas** deployed at known spatial coordinates $(x_1, y_1)$, $(x_2, y_2)$, and $(x_3, y_3)$, the target position $(x, y)$ satisfies the system of circular range equations:
$$(x - x_i)^2 + (y - y_i)^2 = \hat{d}_i^2, \quad \forall i \in \{1, 2, 3\}$$

Expanding each quadratic equation:
$$x^2 - 2x_i x + x_i^2 + y^2 - 2y_i y + y_i^2 = \hat{d}_i^2$$

To eliminate non-linear quadratic terms $(x^2 + y^2)$, equations for $i = 2$ and $i = 3$ are subtracted from the equation for $i = 1$:
$$2(x_2 - x_1)x + 2(y_2 - y_1)y = (\hat{d}_1^2 - \hat{d}_2^2) + (x_2^2 + y_2^2) - (x_1^2 + y_1^2)$$
$$2(x_3 - x_1)x + 2(y_3 - y_1)y = (\hat{d}_1^2 - \hat{d}_3^2) + (x_3^2 + y_3^2) - (x_1^2 + y_1^2)$$

This yields the linear matrix formulation:
$$\mathbf{A} \mathbf{p} = \mathbf{b}$$

where:
$$\mathbf{A} = 2 \begin{bmatrix} (x_2 - x_1) & (y_2 - y_1) \\ (x_3 - x_1) & (y_3 - y_1) \end{bmatrix}, \quad \mathbf{p} = \begin{bmatrix} x \\ y \end{bmatrix}$$
$$\mathbf{b} = \begin{bmatrix} \hat{d}_1^2 - \hat{d}_2^2 + (x_2^2 + y_2^2) - (x_1^2 + y_1^2) \\ \hat{d}_1^2 - \hat{d}_3^2 + (x_3^2 + y_3^2) - (x_1^2 + y_1^2) \end{bmatrix}$$

The analytical solution for the estimated continuous 2D coordinates $(\hat{x}, \hat{y})$ is obtained via Linear Least Squares (LLS) matrix inversion:
$$\hat{\mathbf{p}} = (\mathbf{A}^T \mathbf{A})^{-1} \mathbf{A}^T \mathbf{b}$$

### C. Weighted Linear Least Squares (WLLS) Solution
To mitigate the disproportionate distortion caused by distant, weak, and multipath-degraded measurements, Stefanoni et al. (2025, pp. 12–14) formulate the Weighted Linear Least Squares (WLLS) estimator:
$$\hat{\mathbf{p}} = (\mathbf{A}^T \mathbf{W} \mathbf{A})^{-1} \mathbf{A}^T \mathbf{W} \mathbf{b}$$

where $\mathbf{W}$ is a diagonal weight matrix derived from the inverse square of the estimated distances ($\mathbf{W} = \text{diag}(w_1, w_2)$ with $w_i \approx 1 / \hat{d}_i^2$). This weighting ensures that antennas closer to the target with stronger Line-of-Sight components exert a proportionally higher influence on coordinate resolution than distant antennas susceptible to severe industrial metal fading.

---

## 4. Physical Degradation Factors in the PT XYZ Pre-Machining Area

Stefanoni et al. (2025, pp. 10–12) highlight that analytical LDPL models suffer severe performance degradation in metallic industrial environments:
1. **Path Loss Exponent Fluctuations Due to Metallic Multipath**: The exponent $n$ exhibits extreme spatial non-uniformity across the workshop due to constructive and destructive reflections from structural steel, machine tools, and reinforced concrete floor surfaces, varying between $n = 1.5$ and $4.8$.
2. **Polarization Mismatch from Part Suspension Rotation (`DEC-RFID-020`)**: RFID tags mounted on part-associated carriers rotate freely ($360^\circ$) on hanging straps, inducing orientation attenuation that LDPL models incorrectly interpret as dozens of meters of radial distance offset.
3. **Metallic Shadowing & Non-Intersecting Range Circles**: Dense steel workpiece clusters on $1 \times 1\text{ m}$ pallets break Line-of-Sight (LOS) propagation, preventing range circles from intersecting consistently and leading to severe Euclidean distance estimation errors without proper signal filtering and weighting.

---

## 5. Relevance and Role in the PT XYZ Undergraduate Thesis

1. **Primary Mathematical Authority for LDPL & WLLS**:
   - Serves as the primary theoretical and mathematical authority for the Log-Distance Path Loss (LDPL) propagation equation, the 3-antenna quadratic circle elimination system, the Linear Least Squares (LLS) baseline, and the Weighted Linear Least Squares (WLLS) matrix solver in Chapter 2 and Chapter 3.
2. **Deterministic Continuous 2D Localization Foundation**:
   - Provides the analytical closed-form derivation that allows the localization system to estimate continuous $(x, y)$ planar coordinates without requiring black-box neural networks or proprietary positioning solvers.
3. **Baseline Benchmark and Engineering Justification**:
   - Forms the mathematical foundation for evaluating the empirical path loss exponent ($n$) and quantifying localization error bounds (MAE, RMSE, CDF P50/P90/P95) in the metal-dense Pre-Machining Area of PT XYZ.
