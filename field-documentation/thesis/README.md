# Paket Data, Analisis, & Grafik Siap Skripsi (`field-documentation/thesis/`)

Direktori ini menghimpun seluruh bundel data empiris terkurasi, tabel CSV teraudit, laporan modular berbahasa Indonesia baku, serta `20` grafik PNG beresolusi tinggi (`200 DPI`), `12` tangkapan layar verifikasi antarmuka sistem *Traceability*, dan `7` foto fisik terkurasi Setup v2 ([`photos/README.md`](photos/README.md)) yang disiapkan khusus untuk penyusunan **Bab IV (Hasil dan Pembahasan)** dan **Lampiran** Tugas Akhir mengenai lokalisasi koordinat kontinu 2D $(x,y)$ *part* alat berat berbasis UHF RFID pada Area *Pre-Machining* ($13{,}00\text{ m} \times 7{,}00\text{ m}$) **PT Komatsu Remanufacturing Asia**.

Seluruh angka dan grafik dibangkitkan secara deterministik serta *read-only* dari arsip dataset imutabel **Pengujian 02 Setup v2** ([`../campaigns/02-revised-v2/README.md`](../campaigns/02-revised-v2/README.md)) dengan membandingkan **kalibrasi tanpa *pre-processing* (`RAW_POOLED_OLS`)** dan **kalibrasi dengan *pre-processing* *truncated mean* 20% (`TM20_POINT_OLS` sesuai Bab III Subbab 3.3.3)** dalam **4 model empiris utama** (`Kalibrasi Penuh` & `Kalibrasi Terbaik`, masing-masing `RAW` & `TM20`), menggunakan **jarak miring kanonis 3D-LDPL ($d_{3\text{D}}$)** dan **trilaterasi tertutup kanonis `LLS_2D`** (*zero ML*, *zero reference tag*, *zero data leakage*), serta perbandingan terhadap model ruang bebas **1-Arah ($n = 2{,}0$)** dan ***Backscatter* 2-Arah ($\gamma = 4{,}0$)**.

---

## 1. Ringkasan Eksekutif Hasil Utama (Siap Rujuk Bab IV)

### 1.1 Perbandingan Empat Model Kalibrasi 3D-LDPL per Antena (`RAW_POOLED_OLS` vs. `TM20_POINT_OLS` pada `2.065` Kombinasi)

| Antena | Versi Model 1D (Metode Kalibrasi) | Titik $d_{xy}$ Terpilih (`m`) | $\text{RSSI}_0$ (`dBm`) | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ | $R^2_{\text{titik}}$ | $\sigma_{\text{smp}}$ (`dB`) |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **`A1`** | **Kalibrasi Penuh (`RAW`)** / **(`TM20`)** (`11` ttk) | `1,00–3,50` (langkah `0,25`) | `-74,83` / `-74,68` | `0,767` / `0,823` | `0,4173` / `0,4126` | `0,7299` / `0,7048` | `1,00` / `1,01` |
| **`A1`** | **Kalibrasi Terbaik (`RAW`)** / **(`TM20`)** (`4` ttk) | `1,25; 2,50; 3,25; 3,50` | `-73,48` / `-73,45` | **`1,113`** / **`1,093`** | **`0,7610`** / **`0,7563`** | **`0,9946`** / **`0,9892`** | **`0,81`** / **`0,82`** |
| **`A2`** | **Kalibrasi Penuh (`RAW`)** / **(`TM20`)** (`6` ttk) | `1,00; 1,50; 2,00; 2,50; 2,75; 3,00` | `-71,11` / `-71,94` | `1,306` / `1,021` | `0,6019` / `0,5667` | `0,8764` / `0,8346` | `1,06` / `1,11` |
| **`A2`** | **Kalibrasi Terbaik (`RAW`)** / **(`TM20`)** (`4` ttk) | `1,00; 2,00; 2,50; 2,75` | `-70,73` / `-70,99` | **`1,410`** / **`1,316`** | **`0,7018`** / **`0,6974`** | **`0,9820`** / **`0,9751`** | **`0,98`** / **`0,99`** |
| **`A3`** | **Kalibrasi Penuh (`RAW`)** / **(`TM20`)** (`6` ttk) | `1,00; 1,50; 2,00; 2,50; 3,00; 3,50` | `-72,49` / `-72,66` | `0,397` / `0,386` | `0,1265` / `0,1194` | `0,1221` / `0,1235` | `1,39` / `1,40` |
| **`A3`** | **Kalibrasi Terbaik (`RAW`)** / **(`TM20`)** (`4` ttk) | `1,00; 1,50; 2,00; 2,50` | `-68,82` / `-68,82` | **`1,721`** / **`1,733`** | **`0,8553`** / **`0,8549`** | **`0,9659`** / **`0,9674`** | **`0,67`** / **`0,67`** |

### 1.2 Ringkasan Evaluasi 2D Grid $3 \times 3$ (`U01–U09`, Kanonis `LLS_2D`, Matriks Lengkap 12 Variasi `TM20` vs. `RAW_MEAN`, Gerbang $\epsilon_{\max} = 2{,}26\text{ m}$ & Batas $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$)

| Model Kalibrasi / Teoretis | Inferensi | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Clamp* | `2,5 s` `TERKINI` | `2,5 s` `ANOM/OOB` | `2,5 s` $s_{xy}$ (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `TM20` | `8,680` | `12,679` | `24,496` | `0/9` | `8/27` | `25,2%` | `59,3%` | `0,318` |
| **Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `RAW_MEAN` | `8,318` | `12,168` | `22,926` | `0/9` | `7/27` | `25,3%` | `59,2%` | `0,271` |
| **Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `TM20` | `8,077` | `11,762` | `22,972` | `0/9` | `8/27` | `24,2%` | `60,3%` | `0,307` |
| **Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `RAW_MEAN` | `7,730` | `11,265` | `21,441` | `0/9` | `8/27` | `24,2%` | `60,3%` | `0,266` |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** *(Utama)* | `TM20` | **`1,397`** | **`1,455`** | `2,087` | **`2/9`** | `3/27` | **`60,2%`** | **`24,3%`** | **`0,147`** |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** *(Utama)* | `RAW_MEAN` | `1,393` | `1,449` | `2,089` | `2/9` | `3/27` | `59,8%` | `24,7%` | `0,129` |
| **Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `TM20` | **`1,394`** | **`1,449`** | `2,075` | **`2/9`** | `3/27` | `59,0%` | `25,5%` | `0,162` |
| **Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `RAW_MEAN` | `1,391` | `1,444` | `2,077` | `2/9` | `3/27` | `59,2%` | `25,3%` | `0,142` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | `1,337` | `1,403` | `2,007` | `2/9` | `7/27` | `40,0%` | `44,5%` | `0,064` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `RAW_MEAN` | `1,332` | `1,398` | `2,009` | `2/9` | `7/27` | `40,0%` | `44,5%` | `0,062` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | `1,214` | `1,293` | `1,671` | `1/9` | `13/27` | `0,2%` | `84,3%` | `-` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `RAW_MEAN` | `1,212` | `1,292` | `1,672` | `1/9` | `13/27` | `0,2%` | `84,3%` | `-` |

---

## 2. Katalog Laporan Modular & Pemetaan Bab IV

| Laporan | Pemetaan Naskah TA | Cakupan Grafik Tertaut |
| :--- | :--- | :--- |
| [`reports/00-setup-v1-diagnostic-baseline-summary.md`](reports/00-setup-v1-diagnostic-baseline-summary.md) | Bab IV (Motivasi Evolusi Setup v1 ke Setup v2 & Pengamanan Lonjakan) | Ringkasan kegagalan deteksi Setup v1 (`0,60 m / 0°`, `4/9` titik 3 antena, eksponen landai) tanpa menautkan dataset mentah Setup v1 |
| [`reports/01-calibration-rssi-timelines.md`](reports/01-calibration-rssi-timelines.md) | Bab IV (Akuisisi Kalibrasi 1D) & Lampiran | `3` grafik *timeline* kronologis RSSI mentah kalibrasi antena (`charts/timelines/01..03`) |
| [`reports/02-ldpl-calibration-and-subset-search.md`](reports/02-ldpl-calibration-and-subset-search.md) | Bab IV (Kalibrasi Penuh, Pencarian `2.065` Kombinasi, Kalibrasi Terbaik, Friis $1/d^4$, & Jarak Radial) | `8` grafik kurva 3D-LDPL, `2.065` kombinasi, `RAW` vs. `TM20`, perbandingan ruang bebas $n=2{,}0$ / $\gamma=4{,}0$, serta kurva teoretis absolut Friis dua arah $1/d^4$ (`charts/ldpl-1d/01..08`) |
| [`reports/03-grid-3x3-rssi-timelines.md`](reports/03-grid-3x3-rssi-timelines.md) | Bab IV (Akuisisi Evaluasi Grid 3×3) & Lampiran | `3` grafik *timeline* kronologis RSSI mentah evaluasi grid `U01–U09` (`charts/timelines/04..06`) |
| [`reports/04-grid-3x3-evaluation-summary.md`](reports/04-grid-3x3-evaluation-summary.md) | Bab IV (Evaluasi Grid 3×3 & Presisi) | Matriks lengkap `12` variasi (`TM20` vs. `RAW_MEAN`) serta `6` grafik mandiri ringkasan vektor `2×3`, galat per titik, galat per zona, `TERKINI` `12` variasi, presisi `BEST_RAW`, & status `TERTAHAN` (`charts/grid-2d-summary/01..06`) |
| [`reports/05-selected-model-and-system-integration.md`](reports/05-selected-model-and-system-integration.md) | Bab IV (Penetapan Model Final & Implementasi Sistem) | Penetapan konfigurasi tunggal **`BEST_RAW + TM20`** (`CALIB-PREMACHINING-V2-BEST-RAW-20261207`), sinkronisasi *Setup v2*, re-inferensi `U01–U09`, & `12` tangkapan layar antarmuka sistem (`3` utama + `9` per titik `u01–u09` di `charts/system-ui/`) |

---

## 3. Katalog Tabel Data CSV (`results/`) & Reproduksibilitas

| Berkas CSV | Baris | Deskripsi Isi |
| :--- | :---: | :--- |
| [`results/01_calibration_windows_summary.csv`](results/01_calibration_windows_summary.csv) | `23` | Statistik mentah per jarak kalibrasi `A1` (`11` ttk), `A2` (`6` ttk), & `A3` (`6` ttk) beserta `TM20` |
| [`results/02_ldpl_combination_search_all.csv`](results/02_ldpl_combination_search_all.csv) | `2.065` | Hasil eksplorasi seluruh kombinasi titik $k \ge 3$ untuk `RAW_POOLED_OLS` dan `TM20_POINT_OLS` secara *zero-leakage* |
| [`results/03_ldpl_selected_models_and_dxy_audit.csv`](results/03_ldpl_selected_models_and_dxy_audit.csv) | `12` | Perbandingan `4` model per antena (`Penuh` & `Terbaik`, masing-masing `RAW` & `TM20`) beserta audit $d_{3\text{D}}$ vs. $d_{xy}$ |
| [`results/04_grid_u01_u09_2d_lls_settled.csv`](results/04_grid_u01_u09_2d_lls_settled.csv) | `12` | Evaluasi *settled* `LLS_2D` `U01–U09` lintas `6` model (`4` model utama + `2` ruang bebas) × `2` inferensi (`TM20` & `RAW_MEAN`) |
| [`results/05_grid_u01_u09_sliding_window.csv`](results/05_grid_u01_u09_sliding_window.csv) | `24` | Evaluasi jendela geser `2,5 s` & `3,0 s` ($s_x, s_y, s_{xy}$, `valid_sxy_points`, `TERKINI`, `INSUFFICIENT`, `ANOMALOUS`, `OUT_OF_BOUNDS`) |

### Perintah Regenerasi & Audit Otomatis

```bash
<external-workspace>/repository/traceability-inference-server/.venv/bin/python -B \
  <repo-root>/field-documentation/thesis/scripts/generate_thesis_package.py \
  --verify-stats --audit-reports
```

---
Kembali ke: [Dokumentasi Lapangan Utama](../README.md) | [Pengujian 02 Setup v2](../campaigns/02-revised-v2/README.md) | [Kontrak DOX Paket Skripsi](AGENTS.md)
