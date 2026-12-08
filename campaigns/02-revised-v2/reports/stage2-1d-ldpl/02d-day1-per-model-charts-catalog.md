# Subbab 2d — Katalog `33` Grafik Terpisah Per-Model Hari-1 (`2026-12-04 WITA`)

Dokumen ini menyajikan `33` grafik analitis versi **1 model propagasi per gambar** di bawah `charts/stage2-day1/per-model/` untuk memisahkan secara bersih perilaku **(a) Model Terkalibrasi (`A1Cal` / `A2Cal`)**, **(b) Baseline Ruang Bebas 1-Arah ($n = 2{,}0$)**, dan **(c) Baseline *Backscatter* 2-Arah ($\gamma = 4{,}0$)** pada seluruh keluarga grafik multi-model Hari-1 `Tahap 2` (`4 Desember 2026 WITA`). Pada peta trilaterasi 2D, setiap varian model menampilkan lingkaran jarak $\hat{d}_{xy,i}$ (*atau cincin clamping 3D→2D*), vektor galat LLS, dan kartu telemetri khususnya sendiri.

---

## 1. Peta Trilaterasi 2D Per-Titik Uji × Per-Model (`5 × 3 = 15` Grafik)

### 1.1 `T05 (2,20; 4,80)` — Pusat Simetri (`16:44:30–16:46:35 WITA`)
![T05 2D Trilaterasi Terkalibrasi A2Cal](../../charts/stage2-day1/per-model/eval2d_t05_2d_trilateration_map_terkalibrasi.png)
![T05 2D Trilaterasi Baseline 1-Arah](../../charts/stage2-day1/per-model/eval2d_t05_2d_trilateration_map_1arah_n2.png)
![T05 2D Trilaterasi Backscatter 2-Arah](../../charts/stage2-day1/per-model/eval2d_t05_2d_trilateration_map_backscatter_g4.png)

### 1.2 `T01` Nominal `(1,10; 5,90)` — *Blind Spot* `P3 = 0` & *Clamping* 3D (`16:49:00–16:49:30 WITA`)
![T01 Nominal 2D Terkalibrasi A2Cal](../../charts/stage2-day1/per-model/eval2d_t01_nominal_2d_trilateration_map_terkalibrasi.png)
![T01 Nominal 2D Baseline 1-Arah](../../charts/stage2-day1/per-model/eval2d_t01_nominal_2d_trilateration_map_1arah_n2.png)
![T01 Nominal 2D Backscatter 2-Arah](../../charts/stage2-day1/per-model/eval2d_t01_nominal_2d_trilateration_map_backscatter_g4.png)

### 1.3 `T01` Geser `~20–25 cm` `(~1,26; 5,74)` — Transisi Awal (`16:50:32–16:50:57 WITA`)
![T01 Geser 20-25 cm Terkalibrasi A2Cal](../../charts/stage2-day1/per-model/eval2d_t01_geser_20_25cm_2d_trilateration_map_terkalibrasi.png)
![T01 Geser 20-25 cm Baseline 1-Arah](../../charts/stage2-day1/per-model/eval2d_t01_geser_20_25cm_2d_trilateration_map_1arah_n2.png)
![T01 Geser 20-25 cm Backscatter 2-Arah](../../charts/stage2-day1/per-model/eval2d_t01_geser_20_25cm_2d_trilateration_map_backscatter_g4.png)

### 1.4 `T01` Geser `~10–15 cm` `(~1,35; 5,65)` — Transisi Mendekati `T01'` (`16:52:34–16:52:54 WITA`)
![T01 Geser 10-15 cm Terkalibrasi A2Cal](../../charts/stage2-day1/per-model/eval2d_t01_geser_10_15cm_2d_trilateration_map_terkalibrasi.png)
![T01 Geser 10-15 cm Baseline 1-Arah](../../charts/stage2-day1/per-model/eval2d_t01_geser_10_15cm_2d_trilateration_map_1arah_n2.png)
![T01 Geser 10-15 cm Backscatter 2-Arah](../../charts/stage2-day1/per-model/eval2d_t01_geser_10_15cm_2d_trilateration_map_backscatter_g4.png)

### 1.5 `T01' = 1,50 m A2` `(1,761; 5,239)` *(Settled)* (`16:52:45–16:56:26 WITA`)
![T01 Prime Settled Terkalibrasi A2Cal](../../charts/stage2-day1/per-model/eval2d_t01_prime_settled_2d_trilateration_map_terkalibrasi.png)
![T01 Prime Settled Baseline 1-Arah](../../charts/stage2-day1/per-model/eval2d_t01_prime_settled_2d_trilateration_map_1arah_n2.png)
![T01 Prime Settled Backscatter 2-Arah](../../charts/stage2-day1/per-model/eval2d_t01_prime_settled_2d_trilateration_map_backscatter_g4.png)

---

## 2. Peta Vektor Galat 2D Agregat (`T05` & `T01'`) Per-Model (`3` Grafik)

![Peta Vektor 2D Terkalibrasi A2Cal](../../charts/stage2-day1/per-model/eval2d_provisional_2d_vector_map_terkalibrasi.png)
![Peta Vektor 2D Baseline 1-Arah](../../charts/stage2-day1/per-model/eval2d_provisional_2d_vector_map_1arah_n2.png)
![Peta Vektor 2D Backscatter 2-Arah](../../charts/stage2-day1/per-model/eval2d_provisional_2d_vector_map_backscatter_g4.png)

---

## 3. Diagram Batang Galat Euklidean 2D Provisional Per-Model (`3` Grafik)

![Galat Euklidean 2D Terkalibrasi A2Cal](../../charts/stage2-day1/per-model/eval2d_provisional_error_comparison_terkalibrasi.png)
![Galat Euklidean 2D Baseline 1-Arah](../../charts/stage2-day1/per-model/eval2d_provisional_error_comparison_1arah_n2.png)
![Galat Euklidean 2D Backscatter 2-Arah](../../charts/stage2-day1/per-model/eval2d_provisional_error_comparison_backscatter_g4.png)

---

## 4. Uji Prediksi Jarak 1D (`A1` & `A2`) Per-Model (`2 × 3 = 6` Grafik)

### 4.1 Antena 1 (`Port 1`, `VALID_LOCKED` `11` Titik — Menghadap `A2`)
![Uji Jarak 1D A1 Terkalibrasi](../../charts/stage2-day1/per-model/a1_1d_distance_prediction_test_terkalibrasi.png)
![Uji Jarak 1D A1 Baseline 1-Arah](../../charts/stage2-day1/per-model/a1_1d_distance_prediction_test_1arah_n2.png)
![Uji Jarak 1D A1 Backscatter 2-Arah](../../charts/stage2-day1/per-model/a1_1d_distance_prediction_test_backscatter_g4.png)

### 4.2 Antena 2 (`Port 2`, `VALID_LOCKED` `6` Titik)
![Uji Jarak 1D A2 Terkalibrasi](../../charts/stage2-day1/per-model/a2_1d_distance_prediction_test_terkalibrasi.png)
![Uji Jarak 1D A2 Baseline 1-Arah](../../charts/stage2-day1/per-model/a2_1d_distance_prediction_test_1arah_n2.png)
![Uji Jarak 1D A2 Backscatter 2-Arah](../../charts/stage2-day1/per-model/a2_1d_distance_prediction_test_backscatter_g4.png)

---

## 5. Kurva 3D-LDPL 1D (`A1` & `A2`) Per-Model (`2 × 3 = 6` Grafik)

### 5.1 Antena 1 (`Port 1`, `VALID_LOCKED` `11` Titik — Menghadap `A2`)
![Kurva 3D-LDPL A1 Terkalibrasi](../../charts/stage2-day1/per-model/a1_ldpl_3d_regression_terkalibrasi.png)
![Kurva 3D-LDPL A1 Baseline 1-Arah](../../charts/stage2-day1/per-model/a1_ldpl_3d_regression_1arah_n2.png)
![Kurva 3D-LDPL A1 Backscatter 2-Arah](../../charts/stage2-day1/per-model/a1_ldpl_3d_regression_backscatter_g4.png)

### 5.2 Antena 2 (`Port 2`, `VALID_LOCKED` `6` Titik)
![Kurva 3D-LDPL A2 Terkalibrasi](../../charts/stage2-day1/per-model/a2_ldpl_3d_regression_terkalibrasi.png)
![Kurva 3D-LDPL A2 Baseline 1-Arah](../../charts/stage2-day1/per-model/a2_ldpl_3d_regression_1arah_n2.png)
![Kurva 3D-LDPL A2 Backscatter 2-Arah](../../charts/stage2-day1/per-model/a2_ldpl_3d_regression_backscatter_g4.png)

---
Kembali ke: [`README.md`](README.md) | [`01-day1-orientation-diagnostics-and-a2-lock.md`](01-day1-orientation-diagnostics-and-a2-lock.md) | [`02-provisional-2d-lls-and-monday-handover.md`](02-provisional-2d-lls-and-monday-handover.md) | [`02b-day1-per-port-charts-catalog.md`](02b-day1-per-port-charts-catalog.md) · [`02c-day1-per-point-2d-charts-catalog.md`](02c-day1-per-point-2d-charts-catalog.md)
