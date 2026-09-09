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
  - Menganalisis batasan kalibrasi dinamis pada LANDMARC klasik (*Location Identification based on Dynamic Active RFID Calibration*).
  - Mengidentifikasi bahwa ketergantungan LANDMARC pada kerapatan tinggi tag referensi dan interpolasi tetangga terdekat ($k$-NN) rentan terhadap derau lingkungan dalam ruangan (*indoor multipath fading*).
- **Section 3 (Gaussian-Kalman Filter Theorem, pp. 4–6)**:
  - Menerapkan filtering sinyal untuk mereduksi fluktuasi acak RSSI sebelum dilakukan ekstraksi fitur dan pemetaan spasial.
- **Section 4 (Proposed SVR-Based Positioning Algorithm, pp. 6–10)**:
  - Menggabungkan perhitungan bobot panjang lintasan (*weighted path length*) dengan *Support Vector Regression* (SVR).
  - Reference tags permanen digunakan sebagai *anchor* kalibrasi dinamis guna mengoreksi fluktuasi sinyal aktual tanpa perlu melatih ulang bobot kernel SVR dari awal (*avoiding frequent full retraining*).
- **Section 5 (Experimental Results, pp. 10–14)**:
  - Evaluasi eksperimental menggunakan *reader* UHF RFID tetap (*Impinj Speedway R420*) dan susunan tag UHF pasif, membuktikan bahwa kalibrasi SVR berbasis tag referensi mampu mempertahankan akurasi estimasi posisi yang stabil meskipun kerapatan tag dikurangi.

---

## 4. Relevance to Tugas Akhir PT XYZ

1. **Environmental Recalibration Authority ([`DEC-LOC-005`](../../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/04_location_tracking.md#dec-loc-005))**:
   - Mendukung justifikasi teoritis bahwa *reference tags* permanen berfungsi sebagai kompensasi *baseline* RF lingkungan dinamis dan indikator pergeseran sinyal (*drift*), bukan menentukan koordinat secara langsung melalui interpolasi LANDMARC.
2. **Pembedaan Recalibration vs Full Retraining**:
   - Memperkuat batasan bahwa penyesuaian berkala terhadap fluktuasi lingkungan dilakukan melalui normalisasi parameter kalibrasi (*lightweight calibration update*), bukan melatih ulang seluruh model ML (*Anti-Assumption Rule #9*).
3. **Penyusunan Proposal BAB 2**:
   - Menjadi rujukan primer *open-access* yang valid dan dapat dikutip pada Subbab 2.4 (*Lokalisasi Part Berbasis UHF RFID dan Machine Learning*) serta Subbab 2.7 (*Recalibration Sistem Lokalisasi Berbasis Reference Tag*).
