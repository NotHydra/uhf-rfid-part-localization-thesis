# Reference: yu-dkk-2026

## 1. Bibliographic Metadata

| Parameter | Source-Grounded Value |
|---|---|
| **Citation Key** | `yu-dkk-2026` |
| **Source Title** | Heteroscedastic Bias-Robust Projected Gradient Descent for UWB Localization in Complex Indoor Environments |
| **Authors or Organization** | Zhongyang Yu, Qinghua Liu, Yong Qian (Sensors 2026, 26(14), 4578, p. 1) |
| **Publication** | *Sensors*, Volume 26, Issue 14, Article 4578 |
| **Publication Date** | 19 July 2026 (Sensors 2026, 26(14), 4578, p. 1) |
| **PDF Length** | 21 pages (Sensors 2026, 26(14), 4578, pp. 1–21) |
| **DOI or Identifier** | https://doi.org/10.3390/s26144578, PMCID: PMC13418692 |
| **Access and License Statement** | Open Access, distributed under the Creative Commons Attribution (CC BY) license (Sensors 2026, 26(14), 4578, p. 1) |

---

## 2. Standard Citation (Harvard Style)

> Yu, Z., Liu, Q. dan Qian, Y., 2026. Heteroscedastic Bias-Robust Projected Gradient Descent for UWB Localization in Complex Indoor Environments. *Sensors*, 26(14), 4578, pp.1–21. https://doi.org/10.3390/s26144578.

### In-Text Citation & Locator Formatting Invariant
- **Narrative format**: `Yu dkk. (2026, p. 14)`
- **Parenthetical format**: `(Yu dkk., 2026, p. 14)`

---

## 3. Source-Supported Summary

- Pointwise localization error is defined as the Euclidean distance between the estimated coordinate vector $\hat{\mathbf{x}}_t$ and the ground-truth coordinate vector $\mathbf{x}_t^{gt}$: $d_t = \|\hat{\mathbf{x}}_t - \mathbf{x}_t^{gt}\|_2$ (Section 4.2, Equation 25, p. 14).
- Root Mean Square Error (RMSE) evaluates the overall error energy and sensitivity to large errors across $T$ evaluation observations: $\text{RMSE} = \sqrt{\frac{1}{T} \sum_{t=1}^T d_t^2}$ (Section 4.2, Equation 26, p. 14).
- Mean Absolute Error (MAE) measures the average absolute localization deviation across $T$ evaluation observations: $\text{MAE} = \frac{1}{T} \sum_{t=1}^T d_t$ (Section 4.2, Equation 27, p. 14).
- RMSE penalizes large errors more heavily than MAE, making it suitable for capturing the impact of long-tailed outliers on localization accuracy, while MAE provides an intuitive measure of typical absolute deviation (Section 4.2, p. 14).
