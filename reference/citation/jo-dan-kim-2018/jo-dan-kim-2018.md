# Reference: jo-dan-kim-2018

## 1. Bibliographic Metadata

| Parameter | PDF-Grounded Value |
|---|---|
| **Citation Key** | `jo-dan-kim-2018` |
| **Source Title** | *Indoor Smartphone Localization Based on LOS and NLOS Identification* (p. 1) |
| **Authors** | Hyeon Jeong Jo and Seungku Kim (p. 1) |
| **Publication** | *Sensors*, Volume 18, Article 3987 (p. 1) |
| **Publication Date** | 16 November 2018 (p. 1) |
| **PDF Length** | 14 pages |
| **DOI** | [10.3390/s18113987](https://doi.org/10.3390/s18113987) (p. 1) |
| **Access and License Statement** | Open access under the Creative Commons Attribution 4.0 license (p. 14) |

## 2. Standard Citation (Harvard Style)

> Jo, H.J. and Kim, S., 2018. Indoor Smartphone Localization Based on LOS and NLOS Identification. *Sensors*, 18, 3987. https://doi.org/10.3390/s18113987.

## 3. Source-Supported Summary

- The source expresses indoor received power through a log-distance path-loss model and derives propagation distance from the received-power relation (Equations 4 through 7, pp. 4-5).
- Three known anchor coordinates and three estimated distances define three two-dimensional circle equations (Equation 8, p. 5).
- Subtracting the circle equations eliminates their quadratic terms and produces a two-by-two matrix system (Equations 9 and 10, p. 5).
- The estimated two-dimensional position is obtained by multiplying the right-hand-side vector by the inverse of the full-rank geometry matrix (Equation 11, p. 5).
- The experimental study uses Wi-Fi smartphone localization; its algebraic trilateration derivation is technology-independent, but its radio measurements are not UHF RFID measurements (pp. 1 and 5).

---

## 4. Key Mathematical Formulations (Verbatim Equations)

### 2D Non-Linear Circle Equations (Equation 8, p. 5)

$$(x - x_i)^2 + (y - y_i)^2 = d_i^2, \quad i \in \{1, 2, 3\}$$

### Linearized 2x2 Matrix System (Equations 9 & 10, p. 5)

$$\mathbf{A}_{2,2}\mathbf{X} = \mathbf{B}_{2,1}$$

with matrix and vector definitions:

$$\mathbf{A}_{2,2} = \begin{bmatrix} 2(x_1 - x_2) & 2(y_1 - y_2) \\ 2(x_2 - x_3) & 2(y_2 - y_3) \end{bmatrix}, \quad \mathbf{X} = \begin{bmatrix} x \\ y \end{bmatrix}, \quad \mathbf{B}_{2,1} = \begin{bmatrix} x_1^2 - x_2^2 + y_1^2 - y_2^2 - d_1^2 + d_2^2 \\ x_2^2 - x_3^2 + y_2^2 - y_3^2 - d_2^2 + d_3^2 \end{bmatrix}$$

### Closed-Form Matrix Inverse Solution (Equation 11, p. 5)

$$\mathbf{X} = \mathbf{A}_{2,2}^{-1}\mathbf{B}_{2,1}$$
