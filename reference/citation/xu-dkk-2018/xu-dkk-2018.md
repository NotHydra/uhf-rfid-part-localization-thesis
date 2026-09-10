# Reference: Xu et al. (2018) — SVR-Based RFID Localization & Reference Tag Calibration

## 1. Bibliographic Metadata

| Field | Value |
|---|---|
| **Title** | An RFID Indoor Positioning Algorithm Based on Support Vector Regression |
| **Authors** | He Xu, Manxing Wu, Peng Li, Feng Zhu, and Ruchuan Wang |
| **Journal** | *Sensors* (MDPI) |
| **Volume / Issue / Article** | Vol. 18, No. 5, Article 1504 |
| **Year** | 2018 |
| **DOI** | [10.3390/s18051504](https://doi.org/10.3390/s18051504) |
| **Access Status** | Full Open Access (CC BY 4.0) |
| **Consultation Date** | 2026-09-08 |

---

## 2. Standard Citation (Harvard Style)

> Xu, H., Wu, M., Li, P., Zhu, F. and Wang, R., 2018. An RFID Indoor Positioning Algorithm Based on Support Vector Regression. *Sensors*, 18(5), p.1504. https://doi.org/10.3390/s18051504.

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
