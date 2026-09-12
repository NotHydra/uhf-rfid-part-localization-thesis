# Reference: xu-dkk-2018

## 1. Bibliographic Metadata

| Parameter | Value / Description |
|---|---|
| **Citation Key** | `xu-dkk-2018` |
| **Source Title** | An RFID Indoor Positioning Algorithm Based on Support Vector Regression |
| **Author / Publisher** | He Xu, Manxing Wu, Peng Li, Feng Zhu, and Ruchuan Wang |
| **Journal / Publication** | *Sensors* (MDPI) |
| **Volume / Issue / Pages** | Vol. 18, No. 5, Article 1504, pp. 1–15 |
| **Publication Year** | 2018 |
| **DOI / Identifier** | [10.3390/s18051504](https://doi.org/10.3390/s18051504) |
| **Access Status** | **100% Gold Open Access (CC BY 4.0)** |
| **License** | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| **Open Access Link** | [https://doi.org/10.3390/s18051504](https://doi.org/10.3390/s18051504) |

---

## 2. Standard Citation (Harvard Style)

> Xu, H., Wu, M., Li, P., Zhu, F. and Wang, R., 2018. An RFID Indoor Positioning Algorithm Based on Support Vector Regression. *Sensors*, 18(5), 1504, pp.1–15. https://doi.org/10.3390/s18051504.

---

## 3. Core Contributions & Key Sections

- **Section 2 (Background of LANDMARC Algorithm, pp. 2–4)**:
  - Analyzes the limitations of dynamic calibration in classical LANDMARC (*Location Identification based on Dynamic Active RFID Calibration*).
  - Identifies that LANDMARC's reliance on high reference tag density and nearest-neighbor ($k$-NN) interpolation is highly vulnerable to indoor multipath fading noise.
- **Section 3 (Gaussian-Kalman Filter Theorem, pp. 4–6)**:
  - Applies signal filtering to reduce stochastic RSSI fluctuations prior to feature extraction and spatial mapping.
- **Section 4 (Proposed SVR-Based Positioning Algorithm, pp. 6–10)**:
  - Combines weighted path length calculations with Support Vector Regression (SVR).
  - Permanent reference tags serve as dynamic calibration anchors to correct for real-time signal fluctuations without retraining SVR kernel weights from scratch (*avoiding frequent full retraining*).
- **Section 5 (Experimental Results, pp. 10–14)**:
  - Experimental evaluation using a fixed UHF RFID reader (*Impinj Speedway R420*) and passive UHF tag arrays demonstrates that reference-tag-assisted SVR calibration maintains stable coordinate estimation accuracy even when tag density is reduced.

---

## 4. Relevance to PT XYZ Undergraduate Thesis

1. **Environmental Recalibration Authority ([`DEC-LOC-005`](../../../../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/04_location_tracking.md#dec-loc-005))**:
   - Supports the theoretical justification that permanently deployed reference tags serve as dynamic RF baseline compensation and drift indicators, rather than determining target coordinates directly via LANDMARC interpolation.
2. **Recalibration vs Full Retraining Distinction**:
   - Reinforces the architectural boundary that periodic adjustments against environmental variations are executed through lightweight calibration parameter normalization, rather than retraining the entire ML model (*DOX Guardrail #9*).
3. **Chapter 2 Proposal Manuscript Composition**:
   - Serves as a primary open-access peer-reviewed citation in Subchapter 2.4 (*UHF RFID and Machine Learning Based Part Localization*) and Subchapter 2.7 (*Reference Tag Based Localization System Recalibration*).
