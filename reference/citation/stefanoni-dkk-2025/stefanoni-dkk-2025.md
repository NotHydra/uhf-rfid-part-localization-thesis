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

### Non-Linear Geometric Range Error Cost Function (pp. 27–28)

In geometric range evaluation, consistency between an estimated position $\hat{\mathbf{p}}$ and radial range measurements $\hat{d}_i$ across $N$ anchor nodes $\mathbf{a}_i$ is quantified by evaluating the non-linear range residuals:

$$f(\hat{\mathbf{p}}) = \sum_{i=1}^{N} \left(\|\hat{\mathbf{p}} - \mathbf{a}_i\|_2 - \hat{d}_i\right)^2$$

In operational quality gating, this geometric range error serves to detect inconsistent intersection circles caused by severe multi-path fading or antenna occlusion.
