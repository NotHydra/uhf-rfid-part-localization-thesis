# Reference: olawoye-dan-gross-2026

## 1. Bibliographic Metadata

| Parameter | Source-Grounded Value |
|---|---|
| **Citation Key** | `olawoye-dan-gross-2026` |
| **Source Title** | *Geometric Clustering for Distributed Fault Detection and Identification in Range-Based Cooperative Localization Without Fixed Reference Nodes* |
| **Authors or Organization** | Uthman Olawoye and Jason N. Gross |
| **Publication** | *Applied Sciences*, Volume 16, Issue 10, Article 5137 (`pp. 1–24`) |
| **Publication Date** | 21 May 2026 |
| **Archival Format** | Gold Open Access article metadata (`10.3390/app16105137`; binary PDF archival blocked in terminal sandbox) |
| **DOI or Identifier** | [10.3390/app16105137](https://doi.org/10.3390/app16105137) |
| **Access and License Statement** | Gold Open Access under MDPI Creative Commons Attribution 4.0 (CC BY 4.0) |

---

## 2. Standard Citation (Harvard Style)

> Olawoye, U. and Gross, J.N., 2026. Geometric Clustering for Distributed Fault Detection and Identification in Range–Based Cooperative Localization Without Fixed Reference Nodes. *Applied Sciences*, 16(10), 5137, pp.1–24. https://doi.org/10.3390/app16105137.

---

## 3. Source-Supported Summary

- The study proposes a two-stage distributed Fault Detection and Identification (FDI) framework for range-based localization using Weighted Least-Squares (WLS) trilateration residuals (Section 4.1).
- In Stage 1 (Chi-Square Detection), a global chi-square ($\chi^2$) hypothesis test evaluates the WLS trilateration residual sum of squares ($\text{SSE}$) to detect faults such as non-line-of-sight or multipath anomalies (Section 4.1).
- Under fault-free conditions, the WLS residual sum of squares follows a $\chi^2$ distribution with degrees of freedom given by $n - p$, where $n$ is the number of range measurements and $p = 2$ for 2D position unknowns, yielding $n - 2$ degrees of freedom (Section 4.1).
- The Stage 1 detection threshold is determined from the critical $\chi^2$ quantile corresponding to a desired false-alarm significance level such as $\alpha = 0.001$ (99.9% confidence level) (Section 4.1).
- Once the Stage 1 threshold is exceeded, Stage 2 isolates anomalous measurements using Leave-One-Out and Leave-Two-Out subset solutions with geometric clustering (Section 4).
