# Bagian 4: Ringkasan Evaluasi Grid $3 \times 3$ (`U01–U09`), Presisi, & *Fallback*

Bagian ini mengevaluasi kinerja spasial 2D keempat model kalibrasi 1D utama (**Kalibrasi Penuh** dan **Kalibrasi Terbaik**, masing-masing **Tanpa *Pre-Processing* `RAW`** dan **Dengan *Pre-Processing* `TM20`**) serta model pembanding fisik/teoretis (**1-Arah $n = 2{,}0$** dan ***Backscatter* $\gamma = 4{,}0$**) langsung tanpa penyesuaian ulang lintas hari pada sembilan titik independen grid $3 \times 3$ (`U01–U09`, *zero data leakage*). Seluruh estimasi koordinat memakai algoritma **trilaterasi tertutup kanonis `LLS_2D`** (Jo dan Kim, 2018) dengan gerbang residual geometris $\sqrt{f(\hat{x},\hat{y})} \le 2{,}50\text{ m}$ (Stefanoni *et al.*, 2025). Data lengkap tercatat pada [`04_grid_u01_u09_2d_lls_settled.csv`](../results/04_grid_u01_u09_2d_lls_settled.csv) dan [`05_grid_u01_u09_sliding_window.csv`](../results/05_grid_u01_u09_sliding_window.csv).

---

## 1. Perbandingan Akurasi Spasial 2D Keempat Model Utama & Pembanding (`Settled Window`, `LLS_2D`)

Tabel berikut membandingkan langsung performa keempat model kalibrasi empiris pada inferensi kanonis **`TM20`** ($\alpha = 0{,}20$) beserta baseline `RAW_MEAN` dan model ruang bebas:

| Model 3D-LDPL + `LLS_2D` | Inferensi | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Clamp* | `MAE` Dalam / Tepi / Luar (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `TM20` | `8,680` | `12,679` | `24,496` | `0/9` | `8/27` | `1,422 / 13,502 / 11,117` |
| **2. Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `TM20` | `8,077` | `11,762` | `22,972` | `0/9` | `8/27` | `1,394 / 12,493 / 10,345` |
| **3. Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** *(Utama)* | `TM20` | **`1,397`** | **`1,455`** | `2,087` | **`2/9`** | `3/27` | `1,415 / 1,380 / 1,396` |
| **4. Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `TM20` | **`1,394`** | **`1,449`** | `2,075` | **`2/9`** | `3/27` | `1,413 / 1,393 / 1,377` |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** | `RAW_MEAN` | `1,393` | `1,449` | `2,089` | `2/9` | `3/27` | `1,416 / 1,394 / 1,368` |
| **Kalibrasi Terbaik (Kombinasi 3 Titik `RAW`)** | `TM20` | `1,376` | `1,430` | `2,027` | `2/9` | `3/27` | `1,428 / 1,367 / 1,334` |
| **LDPL Fisik Berurutan (`4` Titik dari `1,00 m`)** | `TM20` | `1,391` | `1,448` | `2,141` | `2/9` | **`0/27`** | `1,335 / 1,433 / 1,405` |
| **LDPL Zona Bersih (`A1 10-pt + A2 5-pt + A3 4-pt`)** | `TM20` | `1,424` | `1,481` | `2,188` | `2/9` | `6/27` | `1,411 / 1,452 / 1,410` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | `1,337` | `1,403` | `2,007` | `2/9` | `7/27` | `1,281 / 1,296 / 1,433` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | `1,214` | `1,293` | `1,671` | `1/9` | `13/27` | `1,246 / 1,107 / 1,288` |

![Peta Vektor Galat Lokalisasi 2D 4 Model Kalibrasi vs Model Ruang Bebas](../charts/grid-2d-summary/01_grid_2d_peta_vektor_ringkasan.png)

![Perbandingan Galat Lokalisasi 2D](../charts/grid-2d-summary/02_grid_2d_perbandingan_galat_dan_zona.png)

---

## 2. Presisi Pengulangan (`2,5 dtk` & `3,0 dtk`), *Truncated Mean*, & Tata Kelola `TERTAHAN`

Evaluasi *sliding window* non-tumpang-tindih (**`600` *window* pada `2,5 dtk`** dan **`498` *window* pada `3,0 dtk`**) mengungkap kestabilan operasional keempat model utama serta batas kelayakan model teoretis:

| Model (`LLS_2D`) | Inferensi | `2,5 dtk` `TERKINI` | `2,5 dtk` `INSUFF` | `2,5 dtk` `ANOM` | `2,5 dtk` $s_{xy}$ (`m`) | `2,5 dtk` `MAE` (`m`) | `3,0 dtk` `TERKINI` / $s_{xy}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `TM20` | `27,50%` | `15,50%` | `57,00%` | `0,420` | `1,471` | `28,31% / 0,428 m` |
| **2. Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `TM20` | `27,33%` | `15,50%` | `57,17%` | `0,473` | `1,475` | `28,31% / 0,463 m` |
| **3. Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** | `TM20` | **`65,00%`** | `15,50%` | **`19,50%`** | **`0,122`** | `1,489` | `67,47% / 0,107 m` |
| **4. Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `TM20` | `63,83%` | `15,50%` | `20,67%` | `0,138` | `1,494` | `66,47% / 0,120 m` |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** | `RAW_MEAN` | `65,17%` | `15,50%` | `19,33%` | `0,111` | `1,489` | `67,27% / 0,110 m` |
| **LDPL Fisik Berurutan (`4` Titik dari `1,00 m`)** | `TM20` | **`78,00%`** | `15,50%` | **`6,50%`** | `0,130` | `1,409` | **`79,92% / 0,117 m`** |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | `59,00%` | `15,50%` | `25,50%` | `0,052` | `1,405` | `61,04% / 0,052 m` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | **`3,50%`** | `15,50%` | **`81,00%`** | `0,008` | `0,862` | **`4,02% / 0,006 m`** |

![Presisi Pengulangan dan Status Lokalisasi](../charts/grid-2d-summary/03_grid_2d_presisi_dan_fallback_jendela.png)

---

## 3. Sintesis Temuan Utama untuk Pembahasan Bab IV

1. **Komparasi Langsung `RAW_POOLED_OLS` vs. `TM20_POINT_OLS` pada 4 Model Utama**: Baik pada **Kalibrasi Penuh** (`ALL_RAW` `MAE = 8,680 m` vs. `ALL_TM20` `8,077 m`; keduanya tetap divergen di `U03`, `U05`, `U06`, `U09` dengan `ANOMALOUS ~57%`) maupun pada **Kalibrasi Terbaik** (`BEST_RAW` `MAE = 1,397 m`, `RMSE = 1,455 m` vs. `BEST_TM20` `MAE = 1,394 m`, `RMSE = 1,449 m`), pra-pemrosesan *truncated mean* 20% sebelum regresi OLS menghasilkan performa akhir yang nyaris identik (`ΔMAE = 3 mm`, *clamping* identik `3/27`). Temuan ini membuktikan dua hal sekaligus: (a) penyaringan pra-pemrosesan `TM20` tidak mampu menyelamatkan `Kalibrasi Penuh` dari bias fisika pantulan konstruktif `A3` `3,00–3,50 m`, dan (b) ketika jalur bersih dipilih (`Kalibrasi Terbaik`), prosedur Bab III (`TM20_POINT_OLS`) dan kalibrasi sampel mentah (`RAW_POOLED_OLS`) konsisten konvergen ke himpunan titik dan akurasi yang sama. Pada *window* `2,5 dtk`, `Kalibrasi Terbaik RAW` unggul tipis dalam ketersediaan `TERKINI` (`65,00%` vs. `63,83%`) dan presisi $s_{xy}$ (`0,122 m` vs. `0,138 m`).
2. **Keunggulan Pemilihan Titik 1D vs. Kalibrasi Penuh**: Membuang pantulan konstruktif `A3` `3,00–3,50 m` menurunkan `MAE` dari `8,077–8,680 m` ke **`1,394–1,397 m`** (`2/9` titik sub-meter: `U05 = 0,738 m` / `0,787 m` dan `U04 = 0,973 m` / `0,963 m`), sedangkan `LDPL Fisik Berurutan` meraih **`0/27` *clamping*** dan **`78,00% TERKINI`**.
3. **Mengapa `n = 2,0` dan `γ = 4,0` Gagal Secara Operasional**: Dengan mengacu pada $\text{RSSI}_{0,i}$ per antena, `Backscatter γ = 4,0` mencatat `MAE` statis `1,214 m` akibat `13/27` (`48,1%`) estimasi jarak terpotong (*clamping*) ke radius nol dan ditolak **`81,00%`** oleh gerbang residual `2,5 dtk` (`TERKINI = 3,50%`), sementara `n = 2,0` mengalami `7/27` *clamping* (`TERKINI = 59,00%`, `ANOMALOUS = 25,50%`).
4. **Kontribusi `TM20` pada Inferensi & Analisis Zona *Convex Hull***: Inferensi `TM20` menstabilkan presisi `window` `3,0 dtk` `BEST_RAW` ($s_{xy}$ turun dari `0,110 m` ke **`0,107 m`**) dan menekan dispersi titik fluktuatif seperti `U04` (`0,040 → 0,030 m`). Mengikuti skema **Nguyen, Vy, dan Shin (2019)**, perbedaan ekstrem antara titik simetris `U01` (zona dalam, `95,5% TERKINI`, `1.053` sampel `A3`) dan `U09` (zona luar, `18,6% TERKINI`, `224` sampel `A3`) tetap mengonfirmasi interaksi GDOP di luar *convex hull* segitiga antena serta pelemahan pola radiasi *off-boresight*.

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 3: Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md) | Lanjut ke: [Bagian 5: Katalog Grafik Per Titik `U01–U09`](05-grid-3x3-per-point-catalog.md)
