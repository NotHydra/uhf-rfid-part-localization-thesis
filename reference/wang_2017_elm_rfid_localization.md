# Reference: Wang et al. (2017) — ELM-Based RFID Localization with Reference Tag Grid

> [!CAUTION]
> **STATUS: HISTORICAL ARCHIVE ONLY / DISALLOWED FOR TA CITATION**  
> Berdasarkan aturan kebaruan pustaka Tugas Akhir (*Publication Recency Invariant* $\ge 2018$ / Anti-Assumption #28), makalah ini (terbitan 2017) **dilarang dikutip dalam naskah proposal maupun laporan akhir TA**. Rujukan skala area dan regresi Machine Learning digantikan oleh pustaka mutakhir terbitan $\ge 2018$ seperti Xu et al. (2018) dan Shi et al. (2019).

## 1. Bibliographic Metadata

| Field | Value |
|---|---|
| **Title** | Intelligent RFID Indoor Localization System Using a Gaussian Filtering Based Extreme Learning Machine |
| **Authors** | Changzhi Wang, Zhicai Shi, and Fei Wu |
| **Journal** | *Symmetry* (MDPI) |
| **Volume / Issue / Article** | Vol. 9, No. 3, Article 30 |
| **Year** | 2017 |
| **DOI** | [10.3390/sym9030030](https://doi.org/10.3390/sym9030030) |
| **Access Status** | Full Open Access (CC BY 4.0) |
| **Consultation Date** | 2026-09-08 |

---

## 2. Standard Citation (Harvard Style)

> Wang, C., Shi, Z. and Wu, F., 2017. Intelligent RFID Indoor Localization System Using a Gaussian Filtering Based Extreme Learning Machine. *Symmetry*, 9(3), p.30. https://doi.org/10.3390/sym9030030.

---

## 3. Experimental Setup & Reference Tag Density

- **Dimensi Area Uji Coba**: Ruangan berukuran **$11\text{ m} \times 6\text{ m}$** (luas $66\text{ m}^2$) di laboratorium terbuka terkontrol.
- **Konfigurasi Reference Tag**: Menggunakan **60 buah *reference tags*** yang disusun membentuk *grid* dengan jarak antar-tag sebesar **$1{,}2\text{ meter}$**.
- **Perangkat Keras**: 4 antena UHF RFID di 4 sudut area menggunakan *reader* Laird-S8658WPL.
- **Metodologi**: 
  - Penyaringan nilai RSSI menggunakan *Gaussian Filter* guna meredam derau acak (*random noise*).
  - Menggunakan *Extreme Learning Machine* (ELM — varian *Single-Hidden Layer Feedforward Neural Network* / SLFN) untuk pemetaan non-linear sinyal ke koordinat posisi target secara cepat.

---

## 4. Key Takeaways & Relevance to Tugas Akhir PT XYZ

1. **Komparasi Dimensi Area Fisik**:
   - Menjadi bukti empiris bahwa area seluas $11 \times 6\text{ m}$ (sangat sebanding dengan Area Pre-Machining PT XYZ yang berukuran $13{,}25 \times 7{,}18\text{ m}$) dapat dilokalisasi secara efektif menggunakan 4 antena UHF RFID di perimeter.
2. **Justifikasi Penyesuaian Densitas Tag (Teori Lab vs Pabrik Nyata)**:
   - Di laboratorium terbuka tanpa aktivitas alat berat, Wang et al. menempatkan 60 tag di lantai.
   - Pada Area Pre-Machining PT XYZ, penempatan 60 tag di lantai terbukti **mustahil** karena:
     - Part ditaruh di atas palet berukuran $\pm 1 \times 1\text{ m}$, sehingga tag di lantai akan tertutup pelat/dasar palet logam (*full metal blockage*).
     - Lalu lintas alat angkut berat (*pallet mover* dan forklift) akan meremukkan tag yang ditempel di lantai.
   - Fakta ini mendasari keputusan perancangan untuk mengadopsi skema *semi-sparse elevated* (**12 hingga 16 tag bertipe *on-metal*** pada ketinggian $\pm 0{,}8 - 1{,}2\text{ m}$ pada tiang kolom baja struktural gedung di perimeter dan/atau patok penyangga perimeter / pembatas blok palet, bukan pada dinding ruangan karena area terbuka), yang menjamin koridor forklift steril sekaligus memenuhi kebutuhan resolusi spasial model Machine Learning.
3. **Penyusunan Proposal BAB 2**:
   - Menjadi rujukan primer *open-access* yang valid dan dapat dikutip pada Subbab 2.4 (*Lokalisasi Part Berbasis UHF RFID dan Machine Learning*) serta Subbab 2.7 (*Recalibration Sistem Lokalisasi Berbasis Reference Tag*).
