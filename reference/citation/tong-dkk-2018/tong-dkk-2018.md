# Reference: tong-dkk-2018

## 1. Bibliographic Metadata

| Parameter | Value / Description |
|---|---|
| **Citation Key** | `tong-dkk-2018` |
| **Source Title** | A low-cost indoor localization system based on received signal strength indicator by modifying trilateration for harsh environments |
| **Author / Publisher** | Haibin Tong, Qingxu Deng, Tianyu Zhang, and Yuanguo Bi |
| **Journal / Publication** | *International Journal of Distributed Sensor Networks* (SAGE Publishing) |
| **Volume / Issue / Pages** | Vol. 14, No. 6, pp. 1–11 |
| **Publication Year** | 2018 |
| **DOI / Identifier** | [10.1177/1550147718779680](https://doi.org/10.1177/1550147718779680) |
| **Access Status** | **100% Gold Open Access (CC BY 4.0)** |
| **License** | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| **Open Access Link** | [https://doi.org/10.1177/1550147718779680](https://doi.org/10.1177/1550147718779680) |

---

## 2. Standard Citation (Harvard Style)

> Tong, H., Deng, Q., Zhang, T. and Bi, Y., 2018. A low-cost indoor localization system based on received signal strength indicator by modifying trilateration for harsh environments. *International Journal of Distributed Sensor Networks*, 14(6), pp.1–11. https://doi.org/10.1177/1550147718779680.

### In-Text Citation & Locator Formatting Invariant
- **Narrative format**: `Tong dkk. (2018, p. 4)` or `Tong dkk. (2018, pp. 6–8)`
- **Parenthetical format**: `(Tong dkk., 2018, p. 4)` or `(Tong dkk., 2018, pp. 6–8)`

---

## 3. Core Insights & Relevance to PT XYZ Undergraduate Thesis

1. **Failure of Standard Trilateration in Harsh Environments**:
   - Tong et al. (2018, pp. 2–4) prove empirically that in environments with dense obstacles and severe electromagnetic interference, conventional LDPL-based trilateration yields massive positioning errors (reaching up to $13.27\text{ m}$).
   - The primary cause is non-linear error magnification over longer distances, causing estimated range circles ($\hat{d}_i$) from anchor nodes to fail to intersect at a common spatial point.

2. **Distance Filtering and Modified Trilateration Algorithm**:
   - Tong et al. (2018, pp. 5–7) propose distance filtering and deviation-based weighting to eliminate anomalous distance measurements prior to solving matrix equations.
   - Applying geometric filtering and optimization dramatically reduced localization error from $13.27\text{ m}$ down to $2.16\text{ m}$ without requiring additional hardware anchors.

3. **Relevance to PT XYZ Undergraduate Thesis**:
   - Serves as a primary theoretical reference justifying the integration of statistical preprocessing and spatial filtering on RSSI observations in the PT XYZ Pre-Machining Area, which is saturated with metallic reflections from raw steel workpieces.
   - Confirms that deterministic LDPL trilateration accuracy can be substantially enhanced through noise filtering and geometric weighting without requiring complex black-box architectures.
