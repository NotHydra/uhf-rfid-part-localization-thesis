# Reference: stefanoni-dkk-2025

## 1. Bibliographic Metadata

| Parameter | PDF-Grounded Value |
|---|---|
| **Citation Key** | `stefanoni-dkk-2025` |
| **Source Title** | *A Survey on the Main Techniques Adopted in Indoor and Outdoor Localization* (p. 1) |
| **Authors** | Massimo Stefanoni, Imre Kovács, Peter Sarcevic, and Ákos Odry (p. 1) |
| **Publication** | *Electronics*, Volume 14, Article 2069 (p. 1) |
| **Publication Date** | 20 May 2025 (p. 1) |
| **PDF Length** | 49 pages |
| **DOI** | [10.3390/electronics14102069](https://doi.org/10.3390/electronics14102069) (p. 1) |
| **Access and License Statement** | Open access under the Creative Commons Attribution 4.0 license (p. 1) |

## 2. Standard Citation (Harvard Style)

> Stefanoni, M., Kovács, I., Sarcevic, P. and Odry, Á., 2025. A Survey on the Main Techniques Adopted in Indoor and Outdoor Localization. *Electronics*, 14, 2069. https://doi.org/10.3390/electronics14102069.

## 3. Source-Supported Summary

- The paper reviews localization and orientation technologies and their fundamental operating principles and implementation algorithms (p. 1).
- The reviewed technologies include radio-frequency and RFID systems, laser-based systems, vision, light-based positioning, inertial measurement units, odometry, and ultrasound (p. 1).
- The paper states that accurate and reliable localization often requires fusion of multiple sensors or systems or estimation of hidden states, for which Kalman filters, particle filters, or neural networks are commonly used (p. 1).
- The review provides summary tables of reported accuracy results for the technologies and systems it examines (p. 1).

---

## 4. Key Mathematical Formulations (Verbatim Concepts)

### Linear Least Squares (LLS) Closed-Form Trilateration (pp. 5–8)

The survey articulates that trilateration based on distance estimates from multiple fixed reference nodes can be linearized by subtracting circle equations to form a system of linear equations solvable via closed-form Linear Least Squares (LLS), eliminating the divergence risk of iterative non-linear solvers in embedded microservices.

### Non-Linear Geometric Range Error Cost Function (p. 27, Eq. 32)

In geometric range evaluation, consistency between an estimated position $(x, y)$ and radial range measurements $d_i$ across 3 fixed anchor positions $(a_i, b_i)$ is formulated verbatim as the non-linear error function (p. 27, Eq. 32):

$$f(x, y) = \sum_{i=1}^{3} \left(\sqrt{(x - a_i)^2 + (y - b_i)^2} - d_i\right)^2$$

In operational quality gating, this geometric range error function (in $\text{m}^2$) evaluates whether intersecting circles converge to a single consistent point ($f(x, y) \approx 0$) or diverge due to severe multi-path propagation anomalies on metallic workshop surfaces, serving as an admission threshold gate $f(x, y) \le \epsilon_{\max}$.
