# Eksperimen Optimasi *Offline* Deterministik Lokalisasi UHF RFID
### Pengujian Komprehensif `1.002` Kombinasi Tanpa *Machine Learning* & Nol *Data Leakage* pada Dataset Final Setup v2

Direktori ini merupakan **domain eksperimen terisolasi** di bawah `field-documentation/` untuk mengevaluasi seluruh kombinasi peningkatan akurasi (`MAE`, `RMSE`, `max e_k`), presisi pengulangan ($s_x, s_y, s_{xy}$), serta ketersediaan jendela (`TERKINI %`) secara *offline* menggunakan **dataset mentah imutabel final `campaigns/02-revised-v2/datasets/`** (Hari-1 `4 Des 2026` dan Hari-2 `7 Des 2026`) **tanpa mengubah satu pun berkas kampanye awal, naskah `thesis/manuscript/`, maupun kode *runtime* `traceability-inference-server`**.

> [!IMPORTANT]
> **Invarian Nol *Data Leakage* & Deterministik Murni**: Seluruh parameter kalibrasi (eksponen $n_i$, $\text{RSSI}_{0,i}$ pra-uji pada `T05_RELOC 13:30:20–13:31:59 WITA`, dan *offset* panjang listrik kabel koaksial untuk `FD-PDoA`) diturunkan **eksklusif dari jendela pra-evaluasi sebelum grid `U01–U09` (`14:33–15:28 WITA`)**. Tidak ada *Machine Learning*, tidak ada *tag referensi* pasif, dan tidak ada data dari `office-experiments/` maupun `01-baseline-v1/datasets/`.

---

## 1. Ringkasan Pemenang *Before vs. After* (Seluruh `9/9` Titik `U01–U09`)

| Kategori / Konfigurasi Pemenang | Ruang Lingkup | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | `Clamping` / `ANOM` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline Awal: `Per-Jangkar` (Mix H1+H2) + `LLS 2D`** | RSSI-Only (Awal) | `1,454` | `1,505` | `2,284` | `1 / 9` | `7/27` (`25,9%`) |
| **Baseline Awal: `A2Cal` (`6-pt`, H1) + `LLS 2D`** | RSSI-Only (Awal) | `1,288` | `1,358` | `1,907` | `1 / 9` | `3/27` (`11,1%`) · `ANOM 20,8%` |
| **Tingkat 1 (Kanonis LLS): `Per-Jangkar Uncensored + T05 H2` + `LLS 2D`** | **RSSI-Only (`Profile A`)** | **`1,265`** | **`1,342`** | `2,315` | **`4 / 9`** | **`0/27` (`0,0%`)** |
| **Tingkat 1 (RSSI Terbaik): `Backscatter γ=4,0 + T05 H2` + `DRSS-ML`** | **RSSI-Only (Berbatas)** | **`1,205`** | **`1,294`** | `1,669` | `1 / 9` | **`0/27` (`0,0%`)** |
| **Tingkat 1 (Presisi & *Availability*): `A2 5-pt T05` + `3D-NLS` (`3,0 s`, `M≥5`, `Kalman`)** | **Jendela Cepat (`3,0 s`)** | `1,467` | `1,596`\* | — | — | **`ANOM 0,0%` · `TERKINI 86,3%` · $s_{xy} = 0{,}108\text{ m}$** |
| **Tingkat 1 (Presisi & *Availability* Terbaik): `Backscatter T05` + `3D-NLS` (`3,0 s`, `M≥3`, `Kalman`)** | **Jendela Cepat (`3,0 s`)** | `1,236` | `1,283`\* | — | — | **`ANOM 0,0%` · `TERKINI 91,2%` · $s_{xy} = 0{,}054\text{ m}$** |
| **Tingkat 2 (*Gate* Ketat): `Hybrid LDPL + FD-PDoA` (`BW ≥ 10–15 MHz`, `PH1_RS05`, `3D-NLS`)** | **Hibrida Statis** | **`0,857`** | **`0,996`** | `2,060` | **`7 / 9`** | **`0/27` · `-33,5%` MAE** |
| **Tingkat 2 (Pemenang Utama): `Hybrid LDPL + FD-PDoA` (`BW ≥ 8,0 MHz`, `PH1_RS025`, `3D-NLS`)** | **Hibrida Statis** | **`0,672`** | **`0,724`** | **`1,273`** | **`8 / 9`** | **`0/27` · `-47,8%` MAE · Nol Kolaps Sentroid** |

*\*Catatan metrik `RMSE` jendela geser (`win_rmse_m`): dihitung sebagai akar rata-rata MSE spasial-temporal berbobot titik setara $\sqrt{\frac{1}{9}\sum_{p=1}^{9} \overline{e_p^2}}$ agar sebanding langsung dengan `RMSE` jendela *settled* lintas 9 titik (`pooled_win_rmse_m` juga tersimpan pada CSV `03`).*

---

## 2. Navigasi Laporan Modular (`reports/`)

1. [**Subbab 1 — Optimasi Tingkat 1: Kalibrasi 1D, Matriks RSSI `336` Kombinasi, & *Sliding Window* `216` Kombinasi**](reports/01-tier1-ldpl-rssi-optimization.md)  
   Eksklusi *left-censoring* `A2` (`R² 0,8346 → 0,9691`, `n₂ 1,021 → 1,276`), penyelarasan *offset* lintas-hari `T05_RELOC`, matriks penuh Kalibrasi × Agregator × *Solver*, serta lonjakan ketersediaan jendela `TERKINI` (`63,7% → 91,2%`) dan presisi $s_{xy}$ (`0,144 → 0,054 m`).
2. [**Subbab 2 — Optimasi Tingkat 2: Hibrida Deterministik `3D-LDPL + FD-PDoA` (`450` Kombinasi)**](reports/02-tier2-hybrid-ldpl-fdpdoa.md)  
   Pemanfaatan kolom `phase_angle` (`99,95%`) dan `frequency_mhz` (`50` kanal FHSS) melalui *matched filter* `mod π`, kalibrasi *offset* kabel pra-uji, pemotongan galat ke **`MAE = 0,672 m` (`8/9 < 1,00 m`)**, dan kurva konvergensi *dwell time* (`3 dtk → Penuh`).
3. [**Subbab 3 — Papan Peringkat Gabungan, Analisis *Convex Hull*, & Rekomendasi Bab IV/V**](reports/03-leaderboard-and-recommendations.md)  
   Sintesis perbandingan lintas tingkat, pemetaan rekomendasi konkret untuk naskah utama *Profile A* (`LDPL + LLS`), *pipeline* operasional, serta bahan diskusi bimbingan dosen pembimbing.

---

## 3. Katalog Aset Reproduksibel

### 3.1 Skrip Eksperimen (`scripts/`)
- [`scripts/run_offline_optimization.py`](scripts/run_offline_optimization.py) — generator deterministik (`csv`, `numpy`, `scipy`, `matplotlib`; nol `pandas`) untuk mereproduksi `10` varian kalibrasi 1D, `1.002` kombinasi lokalisasi 2D, 4 berkas CSV hasil, 6 grafik PNG, serta audit otomatis CSV↔Markdown (`--audit-reports`):
  ```bash
  <external-workspace>/repository/traceability-inference-server/.venv/bin/python \
    <repo-root>/field-documentation/optimization-experiments/scripts/run_offline_optimization.py --verify-stats --audit-reports
  ```

### 3.2 Tabel Hasil Terstruktur (`results/`)
- [`results/01_calibration_1d_matrix.csv`](results/01_calibration_1d_matrix.csv) — `10` varian regresi kalibrasi 1D `A1`, `A2`, dan `A3` (*OLS*, eksklusi *left-censoring*, dan *WLS*).
- [`results/02_tier1_rssi_settled_matrix.csv`](results/02_tier1_rssi_settled_matrix.csv) — `336` kombinasi Tingkat 1 RSSI-Only (`8` kalibrasi × `7` agregator × `6` *solver*) pada *settled window* `U01–U09`.
- [`results/03_tier1_sliding_window_matrix.csv`](results/03_tier1_sliding_window_matrix.csv) — `216` kombinasi evaluasi jendela geser (`6` pasangan kalibrasi/*solver* × `3` durasi `2,5 / 3,0 / 5,0 s` × `2` ambang `M_min 5 / 3` × `6` *filter* temporal kausal).
- [`results/04_tier2_hybrid_pdoa_matrix.csv`](results/04_tier2_hybrid_pdoa_matrix.csv) — `450` kombinasi Tingkat 2 Hibrida `3D-LDPL + FD-PDoA` (`3` metode fase × `2` *fallback* RSSI × `5` *gate* BW × `3` *gate* koherensi × `[4 bobot 3D-NLS + 1 LLS seragam]`).

### 3.3 Grafik Perbandingan *Before vs. After* (`charts/`)
- [`charts/01_cal1d_a2_left_censoring_and_t05_offset.png`](charts/01_cal1d_a2_left_censoring_and_t05_offset.png) — Perbaikan kurva 1D `A2` pasca-eksklusi *left-censoring* & pergeseran *offset* `T05` Hari-1 vs Hari-2.
- [`charts/02_tier1_rssi_matrix_heatmap.png`](charts/02_tier1_rssi_matrix_heatmap.png) — Peta panas (*heatmap*) `MAE` & *clamping* matriks Tingkat 1 (Kalibrasi × *Solver*).
- [`charts/03_tier1_window_availability_and_precision.png`](charts/03_tier1_window_availability_and_precision.png) — Lonjakan ketersediaan `TERKINI %`, eliminasi `ANOMALOUS_GEOMETRY`, dan peningkatan presisi $s_{xy}$.
- [`charts/04_tier2_hybrid_before_after_2d_map.png`](charts/04_tier2_hybrid_before_after_2d_map.png) — Peta vektor galat 2D berdampingan: Baseline `A2Cal LLS` vs Tingkat 1 `Per-Jangkar T05` vs Tingkat 2 `Hybrid LDPL + FD-PDoA`.
- [`charts/05_tier2_per_point_error_and_dwell_curve.png`](charts/05_tier2_per_point_error_and_dwell_curve.png) — Perbandingan galat per-titik `U01–U09` dan kurva konvergensi *dwell time* (`3 dtk → Penuh`).
- [`charts/06_grand_pareto_accuracy_vs_precision.png`](charts/06_grand_pareto_accuracy_vs_precision.png) — Ringkasan akhir `MAE`, `RMSE`, dan galat maksimum lintas tingkat.

---

### 3.4 Tautan Sumber Data Imutabel (Hanya-Baca)
- Dataset Hari-1 (`4 Des 2026`): [`raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv`](../campaigns/02-revised-v2/datasets/raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv)
- Dataset Hari-2 (`7 Des 2026`): [`raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv`](../campaigns/02-revised-v2/datasets/raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv)
- Indeks utama dokumentasi lapangan: [`field-documentation/README.md`](../README.md) | Kampanye Setup v2: [`campaigns/02-revised-v2/README.md`](../campaigns/02-revised-v2/README.md)
