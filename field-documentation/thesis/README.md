# Paket Data, Analisis, & Grafik Siap Skripsi (`field-documentation/thesis/`)

Direktori ini menghimpun seluruh bundel data empiris terkurasi, tabel CSV teraudit, laporan modular berbahasa Indonesia baku, serta `23` grafik PNG beresolusi tinggi (`200–210 DPI`) yang disiapkan khusus untuk penyusunan **Bab IV (Hasil dan Pembahasan)** dan **Lampiran** Tugas Akhir mengenai lokalisasi koordinat kontinu 2D $(x,y)$ *part* alat berat berbasis UHF RFID pada Area *Pre-Machining* ($13{,}00\text{ m} \times 7{,}00\text{ m}$) **PT Komatsu Remanufacturing Asia**.

Seluruh angka dan grafik dibangkitkan secara deterministik serta *read-only* dari arsip dataset imutabel **Kampanye 02 Setup v2** ([`../campaigns/02-revised-v2/README.md`](../campaigns/02-revised-v2/README.md)) dengan kebijakan ketat **tanpa *pre-processing* RSSI pada kalibrasi 1D (`RAW_POOLED_OLS`)**, **jarak miring kanonis 3D-LDPL ($d_{3\text{D}}$)**, **trilaterasi tertutup kanonis `LLS_2D`** (*zero ML*, *zero reference tag*, *zero data leakage*), serta perbandingan lengkap terhadap model teoretis ruang bebas **1-Arah ($n = 2{,}0$)** dan ***Backscatter* 2-Arah ($\gamma = 4{,}0$)**.

---

## 1. Ringkasan Eksekutif Hasil Utama (Siap Rujuk Bab IV)

### 1.1 Perbandingan Dua Versi Model Kalibrasi 3D-LDPL per Antena (Kalibrasi Penuh vs. LDPL Terbaik dari `2.065` Kombinasi)

| Antena | Versi Model 1D (Tanpa *Leakage* `U01–U09`) | Titik $d_{xy}$ Terpilih (`m`) | $N$ Sampel | $\text{RSSI}_0$ (`dBm`) | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ | $R^2_{\text{titik}}$ | $\sigma_{\text{smp}}$ (`dB`) | Syarat Bab III |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`A1`** | **Kalibrasi Penuh** (`11` ttk) | `1,00–3,50` (langkah `0,25`) | `6.305` | `-74,83` | `0,767` | `0,4173` | `0,7299` | `1,00` | Gagal |
| **`A1`** | **LDPL Terbaik** *(Kombinasi `4` ttk, $k \ge 4$)* | `1,25; 2,50; 3,25; 3,50` | `1.692` | `-73,48` | **`1,113`** | **`0,7610`** | **`0,9946`** | **`0,81`** | **Lulus** |
| **`A2`** | **Kalibrasi Penuh** (`6` ttk) | `1,00; 1,50; 2,00; 2,50; 2,75; 3,00` | `2.425` | `-71,11` | **`1,306`** | `0,6019` | `0,8764` | `1,06` | **Lulus** |
| **`A2`** | **LDPL Terbaik** *(Kombinasi `4` ttk, $k \ge 4$)* | `1,00; 2,00; 2,50; 2,75` | `1.796` | `-70,73` | **`1,410`** | **`0,7018`** | **`0,9820`** | **`0,98`** | **Lulus** |
| **`A3`** | **Kalibrasi Penuh** (`6` ttk) | `1,00; 1,50; 2,00; 2,50; 3,00; 3,50` | `3.187` | `-72,49` | `0,397` | `0,1265` | `0,1221` | `1,39` | Gagal |
| **`A3`** | **LDPL Terbaik** *(Kombinasi `4` ttk, $k \ge 4$)* | `1,00; 1,50; 2,00; 2,50` | `2.117` | `-68,82` | **`1,721`** | **`0,8553`** | **`0,9659`** | **`0,67`** | **Lulus** |

### 1.2 Ringkasan Evaluasi 2D Grid $3 \times 3$ (`U01–U09`, Kanonis `LLS_2D`, Inferensi `TM20`)

| Model Kalibrasi / Teoretis | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Clamp* | `2,5 dtk` `TERKINI` | `2,5 dtk` `ANOM` | `2,5 dtk` $s_{xy}$ (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LDPL Kalibrasi Penuh (`ALL_RAW`)** | `8,680` | `12,679` | `24,496` | `0/9` | `8/27` | `27,5%` | `57,0%` | `0,420` |
| **LDPL Terbaik (Kombinasi 4 Titik)** *(Utama Peta)* | **`1,397`** | **`1,455`** | `2,087` | **`2/9`** | `3/27` | **`65,0%`** | **`19,5%`** | **`0,122`** |
| **LDPL Fisik Berurutan (`4` Titik dari `1,00 m`)** | `1,391` | `1,448` | `2,141` | `2/9` | **`0/27`** | **`78,0%`** | **`6,5%`** | `0,130` |
| **A2Cal Seragam Mentah (`A2 6-pt`)** | `1,256` | `1,330` | `1,781` | `1/9` | `2/27` | `71,5%` | `13,0%` | **`0,097`** |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, Seragam)** | `1,204` | `1,288` | `1,626` | `1/9` | `3/27` | `61,5%` | `23,0%` | `0,043` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, Seragam)** | `1,186` | `1,274` | `1,576` | `1/9` | `10/27` | `9,7%` | `74,8%` | `0,008` |

---

## 2. Katalog Laporan Modular & Pemetaan Bab IV

| Laporan | Pemetaan Naskah TA | Cakupan Grafik Tertaut |
| :--- | :--- | :--- |
| [`reports/01-calibration-rssi-timelines.md`](reports/01-calibration-rssi-timelines.md) | Bab IV (Akuisisi Kalibrasi 1D) & Lampiran | `3` grafik *timeline* kronologis RSSI mentah kalibrasi antena (`charts/timelines/01..03`) |
| [`reports/02-ldpl-calibration-and-subset-search.md`](reports/02-ldpl-calibration-and-subset-search.md) | Bab IV (Hasil Kalibrasi 3D-LDPL) | `5` grafik kurva 3D-LDPL, eksplorasi `2.065` kombinasi, & vs. $n=2{,}0$ / $\gamma=4{,}0$ (`charts/ldpl-1d/01..05`) |
| [`reports/03-grid-3x3-rssi-timelines.md`](reports/03-grid-3x3-rssi-timelines.md) | Bab IV (Akuisisi Evaluasi Grid 3×3) & Lampiran | `3` grafik *timeline* kronologis RSSI mentah evaluasi grid `U01–U09` (`charts/timelines/04..06`) |
| [`reports/04-grid-3x3-evaluation-summary.md`](reports/04-grid-3x3-evaluation-summary.md) | Bab IV (Evaluasi Grid 3×3 & Presisi) | `3` grafik ringkasan vektor 2D, galat/zona, & presisi/*fallback* (`charts/grid-2d-summary/01..03`) |
| [`reports/05-grid-3x3-per-point-catalog.md`](reports/05-grid-3x3-per-point-catalog.md) | Bab IV / Lampiran (Peta Per Titik) | `9` grafik peta trilaterasi 2D terpadu `U01–U09` (`charts/grid-2d-per-point/u01..u09`) |

---

## 3. Katalog Tabel Data CSV (`results/`) & Reproduksibilitas

| Berkas CSV | Baris | Deskripsi Isi |
| :--- | :---: | :--- |
| [`results/01_calibration_windows_summary.csv`](results/01_calibration_windows_summary.csv) | `23` | Statistik mentah per jarak kalibrasi `A1` (`11` ttk), `A2` (`6` ttk), & `A3` (`6` ttk) beserta `TM20` |
| [`results/02_ldpl_combination_search_all.csv`](results/02_ldpl_combination_search_all.csv) | `2.065` | Hasil eksplorasi seluruh kombinasi titik $k \ge 3$ (`A1`: `1.981`, `A2`: `42`, `A3`: `42`) secara *zero-leakage* |
| [`results/03_ldpl_selected_models_and_dxy_audit.csv`](results/03_ldpl_selected_models_and_dxy_audit.csv) | `6` | Perbandingan `2` versi per antena (`Kalibrasi Penuh` vs. `LDPL Terbaik`) serta audit $d_{3\text{D}}$ vs. $d_{xy}$ |
| [`results/04_grid_u01_u09_2d_lls_settled.csv`](results/04_grid_u01_u09_2d_lls_settled.csv) | `20` | Evaluasi *settled* `LLS_2D` `U01–U09` lintas `10` model langsung × `2` inferensi (`TM20` & `RAW_MEAN`) |
| [`results/05_grid_u01_u09_sliding_window.csv`](results/05_grid_u01_u09_sliding_window.csv) | `40` | Evaluasi *sliding window* `2,5 dtk` & `3,0 dtk` ($s_x, s_y, s_{xy}$, `TERKINI`, `INSUFFICIENT`, `ANOMALOUS`) |

### Perintah Regenerasi & Audit Otomatis

```bash
<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B \
  <repo-root>/field-documentation/thesis/scripts/generate_thesis_package.py \
  --verify-stats --audit-reports
```

---
Kembali ke: [Dokumentasi Lapangan Utama](../README.md) | [Kampanye 02 Setup v2](../campaigns/02-revised-v2/README.md) | [Kontrak DOX Paket Skripsi](AGENTS.md)
