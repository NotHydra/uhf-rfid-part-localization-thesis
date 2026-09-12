# Reference: shi-dkk-2020

## 1. Bibliographic Metadata

| Parameter | Value / Description |
|---|---|
| **Citation Key** | `shi-dkk-2020` |
| **Source Title** | An RSSI Classification and Tracing Algorithm to Improve Trilateration-Based Positioning |
| **Author / Publisher** | Yong Shi, Wenzhong Shi, Xintao Liu, and Xianjian Xiao |
| **Journal / Publication** | *Sensors* (MDPI) |
| **Volume / Issue / Pages** | Vol. 20, No. 15, Article 4244, pp. 1–17 |
| **Publication Year** | 2020 |
| **DOI / Identifier** | [10.3390/s20154244](https://doi.org/10.3390/s20154244) |
| **Access Status** | **100% Gold Open Access (CC BY 4.0)** |
| **License** | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| **Open Access Link** | [https://doi.org/10.3390/s20154244](https://doi.org/10.3390/s20154244) |

---

## 2. Standard Citation (Harvard Style)

> Shi, Y., Shi, W., Liu, X. and Xiao, X., 2020. An RSSI Classification and Tracing Algorithm to Improve Trilateration-Based Positioning. *Sensors*, 20(15), 4244, pp.1–17. https://doi.org/10.3390/s20154244.

### In-Text Citation & Locator Formatting Invariant
- **Narrative format**: `Shi dkk. (2020, p. 5)` or `Shi dkk. (2020, pp. 6–8)`
- **Parenthetical format**: `(Shi dkk., 2020, p. 5)` or `(Shi dkk., 2020, pp. 6–8)`

---

## 3. Core Insights & Relevance to PT XYZ Undergraduate Thesis

1. **Truncated Mean Filtering & RSSI Purification**:
   - Shi et al. (2020, pp. 4–7) formulate a statistical RSSI filtering and tracing method across observation windows.
   - By trimming extreme upper and lower percentiles ($\alpha = 20\%$ spurious outliers caused by constructive/destructive multipath phase shifts), the resulting central mean power level reflects physical Euclidean distance with significantly reduced variance.
   - Empirical experimental results prove that positioning stability improves by $4.45\text{-fold}$ based on sample standard variance compared to standard arithmetic averaging, while positioning accuracy improves by $20.5\%$ with an overall error below $1.46\text{ m}$.

2. **Enhancement of Log-Distance Path Loss (LDPL) Trilateration**:
   - Shi et al. (2020, pp. 8–12) integrate purified RSSI streams into the logarithmic path loss model and trilateration solving pipelines.
   - Mitigating severe RSSI fluctuations directly prevents non-intersecting range circles, ensuring the closed-form geometric or least-squares coordinate estimation converges reliably.

3. **Direct Relevance to the PT XYZ Pre-Machining Localization System**:
   - Serves as the primary theoretical authority for the sliding time-window aggregation ($\Delta t = 2 - 3\text{ s}$) and truncated mean filtering preprocessing module in the inference pipeline.
   - Establishes rigorous empirical justification that deterministic non-ML trilateration achieves resilient accuracy in industrial metal environments when supported by robust signal preprocessing.
