# Subbab 3 — Papan Peringkat Gabungan & Rekomendasi Keputusan Skripsi

Subbab ini merangkum seluruh `1.002` kombinasi deterministik yang telah diuji pada dataset final Setup v2 menjadi **papan peringkat keputusan berdasarkan target pemakaian**, memisahkan secara tegas antara konfigurasi yang 100% patuh terhadap persamaan kanonis proposal (*Profile A*: `LDPL + LLS`), perbaikan *pipeline* waktu nyata RSSI-only, dan temuan sub-meter `Hybrid LDPL + FD-PDoA`.

---

## 1. Papan Peringkat Pemenang Lintas Skenario Pemakaian

| Peringkat / Peran | Konfigurasi Lengkap | Akurasi (`MAE` / `RMSE` / Maks) | Presisi ($s_{xy}$) & `TERKINI %` | Kepatuhan Judul Proposal (`LDPL + LLS`) |
| :--- | :--- | :---: | :---: | :--- |
| **Pemenang Akurasi Absolut (Statis)** | **`MODPI_COH` + `PERANC_UNCENS_T05H2` + `BW≥8 MHz` + `PH1_RS025` + `3D-NLS`** | **`0,672 / 0,724 / 1,273 m`** (`8/9 < 1 m`) | Aktif pada *dwell* `≥ 90–180 dtk` | Perluasan deterministik berbasis fase-frekuensi *(sangat kuat sebagai ablasi Bab IV/V atau refinement atas izin pembimbing)* |
| **Pemenang Hibrida *Gate* Ketat** | **`MODPI_COH` + `PERANC_UNCENS_T05H2` + `BW≥10–15 MHz` + `PH1_RS05` + `3D-NLS`** | **`0,857 / 0,996 / 2,060 m`** (`7/9 < 1 m`) | Aktif pada *dwell* `≥ 120 dtk` | Sama seperti di atas; membuktikan hasil sub-meter tidak sensitif terhadap *threshold* |
| **Pemenang RSSI-Only Kanonis (`LLS 2D`)** | **`PERANC_UNCENS_T05H2` (`A1 10-pt` + `A2 5-pt` + `A3 4-pt` + `T05` H2) + `TM20` + `LLS 2D`** | **`1,265 / 1,342 / 2,315 m`** (`4/9 < 1 m`, `0/27` *clamping*) | `63,2%` (`2,5 s`) · **`s_xy = 0,126 m`** (`+EMA 0,20`, `Win MAE = 1,207 m`) | **100% kanonis** *(Persamaan 2.1–2.8 tanpa ubah solver)* |
| **Pemenang RSSI-Only Akurasi Tertinggi** | **`FS_BACKSCAT_G4_T05H2` + `TM20` / `RAW` + `DRSS-ML`** | **`1,205–1,207 / 1,294–1,297 / 1,669 m`** | — | Pembanding teoretis *backscatter* dua arah ($\gamma = 4{,}0$) |
| **Pemenang Presisi & Ketersediaan `3,0 s`** | **`FS_BACKSCAT_G4_T05H2` + `3D-NLS` (`3,0 s`, `M≥3`, `KALMAN_1D`)** | `1,236 / 1,283 m` *(window)* | **`TERKINI 91,2%` · `ANOM 0,0%` · `s_xy = 0,054 m`** | **100% RSSI-Only**, cocok untuk pemantauan waktu nyata `3,0 s` |
| **Pemenang Kalibrasi Empiris `3,0 s`** | **`A2_5PT_T05H2` + `3D-NLS` (`3,0 s`, `M≥5`, `KALMAN_1D`)** | `1,467 / 1,596 m` *(window)* | **`TERKINI 86,3%` · `ANOM 0,0%` · `s_xy = 0,108 m`** | **100% RSSI-Only Empiris** (`A2 5-pt` lulus *gate* `R² = 0,9691`) |
| *Acuan Baseline Lama* | *`BASE_A2CAL_H1` (`6-pt`) + `TM20` + `LLS 2D` (`2,5 s`, `M≥5`, `NONE`)* | *`1,288 / 1,358 / 1,907 m`* | *`TERKINI 63,7%` · `ANOM 20,8%` · `s_xy = 0,144 m`* | *Baseline arsip `stage2-2d-evaluation/`* |

![Ringkasan Pemenang Lintas Tingkat Akurasi dan Galat Maksimum](../charts/06_grand_pareto_accuracy_vs_precision.png)

---

## 2. Analisis Komparatif Per-Zona *Convex Hull* (`Inside` vs `Boundary` vs `Outside`)

| Konfigurasi | *Inside Hull* (`U01, U02, U04`) | *Boundary* (`U03, U05, U07`) | *Outside Hull* (`U06, U08, U09`) | Kesimpulan Geometris |
| :--- | :---: | :---: | :---: | :--- |
| Baseline `A2Cal + LLS` | `1,330 m` | `1,191 m` | `1,343 m` | Seragam `~1,2–1,3 m` karena kolaps sentroid |
| Tingkat 1 `A2_5PT_H1 + 3D-NLS` | **`0,965 m`** | `1,283 m` | `1,527 m` | Sub-meter hanya di dalam segitiga jangkar |
| Tingkat 1 `Per-Jangkar T05 + LLS` | `1,123 m` | `1,229 m` | `1,444 m` | Memperbaiki zona dalam, namun terhambat GDOP luar |
| **Tingkat 2 `Hybrid LDPL + FD-PDoA`** | **`0,691 m`** | **`0,862 m`** | **`0,463 m`** | **Menaklukkan GDOP luar (`-65,5%` vs Baseline!)** |

---

## 3. Rekomendasi Strategis untuk Penulisan Bab IV–V & Bimbingan Dosen

Karena data mentah URA4 sudah final, berikut strategi penyajian paling kuat secara ilmiah tanpa mengorbankan kejujuran metodologis:

1. **Perbaikan Langsung di Bab IV (Tetap 100% di Dalam Koridor `LDPL + Trilaterasi`)**:
   - Laporkan perbaikan kalibrasi 1D **`A2_5PT`** (*eksklusi left-censoring `3,00 m`*, `R² = 0,8346 → 0,9691`, `n₂ = 1,021 → 1,276`, `RMSE = 0,493 → 0,230 dB`) berdampingan dengan `A3_4PT` (`R² = 0,9674`, `n₃ = 1,733`).
   - Terapkan penyelarasan *offset* lintas-hari **`T05_RELOC`** untuk menyelamatkan model `Per-Jangkar` (`1,454 → 1,265 m`, *clamping* `25,9% → 0,0%`).
   - Tunjukkan studi ablasi *sliding window* (`3,0 s` + `3D-NLS` berbatas + `KALMAN_1D` / `EMA 0,20`) yang menghapus `ANOMALOUS_GEOMETRY` (`20,8% → 0,0%`), mendongkrak ketersediaan `TERKINI` (`63,7% → 86,3–91,2%`), dan memotong dispersi presisi $s_{xy}$ lebih dari separuh (`0,144 → 0,051–0,108 m`).
2. **Diskusi Bimbingan dengan Pak Boby & Pak Adi Terkait Tingkat 2 (`MAE = 0,672 m`)**:
   - Bawa hasil `Hybrid 3D-LDPL + FD-PDoA` (`04_tier2_hybrid_before_after_2d_map.png` dan `05_tier2_per_point_error_and_dwell_curve.png`) beserta uji pelepasan batas kotak observasi (**`FULL_BAY 13×7 m / UNBOUNDED: MAE = 0,729 m, RMSE = 0,788 m, 7/9 < 1,00 m`**) sebagai jawaban proaktif terhadap pertanyaan penguji mengenai potensi efek *bounding box*.
   - **Skenario Konservatif (Paling Aman)**: Pertahankan `3D-LDPL + LLS` sebagai metode utama Bab III–IV sesuai judul terdaftar, dan masukkan **Tingkat 2 (`MAE = 0,672 m`)** sebagai subbab **Analisis Diagnostik Keterbatasan RSSI & Studi Ablasi Fase-Frekuensi** pada Bab IV/V — membuktikan secara empiris bahwa keterbatasan `~1,26 m` bukan karena perangkat rusak, melainkan batas fisika RSSI pada baja yang dapat ditekan **`-47,8%`** hingga sub-meter dengan data fase URA4 yang sama.
   - **Skenario Arsitektur Dua-Tahap (Jika Disetujui Pembimbing)**: Jadikan `3D-LDPL` (`3,0 s`) sebagai tahap lokalisasi cepat dan `Hybrid LDPL + FD-PDoA` (`≥ 90 dtk` statis) sebagai tahap *refinement* posisi stasioner *part* di *Pre-Machining*.

---
Sebelumnya: [Subbab 2 — Hibrida Deterministik `3D-LDPL + FD-PDoA`](02-tier2-hybrid-ldpl-fdpdoa.md) | Kembali ke: [Hub Eksperimen Optimasi](../README.md)
