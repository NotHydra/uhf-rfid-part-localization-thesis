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

### Log-Distance Path Loss (LDPL) Relation (`Sec. 2.2.1`, p. 5, Eq. 3)

In Section 2.2.1, the survey summarizes RSSI-based localization using at least three anchors and formulates the Log-Normal Distance Path Loss (LDPL) model (`Eq. 3`), noting that localization accuracy depends on knowing the path-loss exponent $n$ (often estimated via MLE or LLS) and that small-scale shadowing and multipath propagation cause non-monotonic trends:

$$PL_d = \overline{PL(d_0)} + 10n \log_{10}\left(\frac{d}{d_0}\right)$$

### Non-Linear Geometric Range Error Cost Function (`Sec. 3.1.2`, p. 27, Eq. 32)

In Section 3.1.2 (Trilateration and Multilateration), the survey notes failure modes when anchor points are collinear or distance circles do not intersect at a single point, and presents the non-linear range error function `Eq. (32)` between estimated coordinates $(x, y)$ and anchor positions $(a_i, b_i)$ with measured ranges $d_i$ (noting Taylor-series approximation and iterative minimization):

$$f(x, y) = \sum_{i=1}^{3} \left(\sqrt{(x - a_i)^2 + (y - b_i)^2} - d_i\right)^2$$
