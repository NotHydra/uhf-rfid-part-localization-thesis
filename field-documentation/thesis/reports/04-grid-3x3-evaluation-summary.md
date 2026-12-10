# Bagian 4 — Ringkasan Evaluasi Grid $3 \times 3$ (`U01–U09`), Presisi, & *Fallback*

Bagian ini mengevaluasi kinerja spasial 2D seluruh kandidat kalibrasi 1D terpilih (dari Bagian 2) terhadap rekaman RSSI grid $3 \times 3$ (Bagian 3) serta model teoretis ruang bebas **1-Arah ($n = 2{,}0$)** dan ***Backscatter* 2-Arah ($\gamma = 4{,}0$)** pada sembilan titik independen grid $3 \times 3$ (`U01–U09`, *zero data leakage*). Seluruh estimasi koordinat menggunakan algoritma **trilaterasi tertutup kanonis `LLS_2D`** (Jo dan Kim, 2018) dengan validasi residual geometris $\sqrt{f(\hat{x},\hat{y})} \le 2{,}50\text{ m}$ (Stefanoni *et al.*, 2025). Data lengkap tercatat pada [`04_grid_u01_u09_2d_lls_settled.csv`](../results/04_grid_u01_u09_2d_lls_settled.csv) dan [`05_grid_u01_u09_sliding_window.csv`](../results/05_grid_u01_u09_sliding_window.csv).

---

## 1. Perbandingan Akurasi Spasial 2D Lintas Model (`Settled Window`, `LLS_2D`)

Tabel berikut membandingkan performa seluruh model empiris hasil eksplorasi subset 1D (tanpa *re-anchoring* lintas hari maupun dengan *re-anchoring* pra-evaluasi `T05_RELOC` Hari-2 `13:30:20–13:31:59 WITA`) terhadap model ruang bebas $n = 2{,}0$ dan $\gamma = 4{,}0$ pada inferensi kanonis **`TM20`** ($\alpha = 0{,}20$) serta perbandingan `RAW_MEAN`:

| Model 3D-LDPL + `LLS_2D` | Inferensi | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Clamp* | `MAE` Dalam / Tepi / Luar (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LDPL Kalibrasi Penuh (`ALL_RAW`)** | `TM20` | `8,680` | `12,679` | `24,496` | `0/9` | `8/27` | `1,422 / 13,503 / 11,117` |
| **LDPL Kalibrasi Penuh (`ALL_RAW`)** | `RAW_MEAN` | `8,318` | `12,168` | `22,926` | `0/9` | `7/27` | `1,430 / 13,358 / 10,167` |
| **LDPL Terbaik (Kombinasi 4 Titik, Langsung)** | `TM20` | `1,397` | `1,455` | `2,087` | `2/9` | `3/27` | `1,415 / 1,380 / 1,396` |
| **LDPL Terbaik (Kombinasi 4 Titik, `T05 H2`)** | `TM20` | **`1,210`** | **`1,306`** | `2,130` | **`3/9`** | **`0/27`** | **`1,177 / 0,999 / 1,454`** |
| **LDPL Terbaik (Kombinasi 4 Titik, `T05 H2`)** | `RAW_MEAN` | `1,195` | `1,289` | `2,030` | **`3/9`** | **`0/27`** | `1,175 / 0,980 / 1,431` |
| **A2Cal Seragam Mentah (`A2 6-pt`)** | `TM20` | `1,256` | `1,330` | `1,781` | `1/9` | `2/27` | `1,314 / 1,139 / 1,313` |
| **A2Cal Seragam Mentah (`A2 5-pt`)** | `TM20` | `1,250` | `1,326` | `1,761` | `1/9` | `1/27` | `1,311 / 1,131 / 1,308` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, Seragam)** | `TM20` | `1,204` | `1,288` | `1,626` | `1/9` | `3/27` | `1,278 / 1,072 / 1,262` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, `T05 H2`)** | `TM20` | `1,265` | `1,358` | `1,999` | `1/9` | `0/27` | `1,210 / 1,121 / 1,464` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, Seragam)** | `TM20` | `1,186` | `1,274` | `1,576` | `1/9` | `10/27` | `1,259 / 1,045 / 1,254` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, `T05 H2`)** | `TM20` | `1,213` | `1,302` | `1,725` | `1/9` | `0/27` | `1,230 / 1,069 / 1,341` |

![Peta Vektor Galat 2D Kanonis LLS_2D Grid 3x3 U01-U09](../charts/grid-2d-summary/01_grid_2d_peta_vektor_ringkasan.png)

![Evaluasi Akurasi 2D LLS_2D Per Titik dan Segmentasi Zona Convex Hull](../charts/grid-2d-summary/02_grid_2d_perbandingan_galat_dan_zona.png)

---

## 2. Presisi Pengulangan (`2,5 dtk` & `3,0 dtk`), *Truncated Mean*, & Tata Kelola `TERTAHAN`

Evaluasi *sliding window* non-tumpang-tindih (**`600` *window* pada `2,5 dtk`** dan **`498` *window* pada `3,0 dtk`**) mengungkap perbedaan operasional mendasar antara model terkalibrasi empiris dan model ruang bebas:

| Model (`LLS_2D`) | Inferensi | `2,5 dtk` `TERKINI` | `2,5 dtk` `INSUFF` | `2,5 dtk` `ANOM` | `2,5 dtk` $s_{xy}$ (`m`) | `2,5 dtk` `MAE` (`m`) | `3,0 dtk` `TERKINI` / $s_{xy}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LDPL Kalibrasi Penuh (`ALL_RAW`)** | `TM20` | `27,50%` | `15,50%` | `57,00%` | `0,420` | `1,471` | `28,31% / 0,428 m` |
| **LDPL Terbaik (Kombinasi 4 Titik, `T05 H2`)** | `TM20` | **`78,33%`** | `15,50%` | **`6,17%`** | **`0,148`** | **`1,150`** | **`79,52% / 0,162 m`** |
| **LDPL Terbaik (Kombinasi 4 Titik, `T05 H2`)** | `RAW_MEAN` | `79,00%` | `15,50%` | `5,50%` | `0,160` | `1,154` | `80,52% / 0,171 m` |
| **A2Cal Seragam Mentah (`A2 6-pt`)** | `TM20` | `71,50%` | `15,50%` | `13,00%` | **`0,097`** | `1,222` | `74,30% / 0,099 m` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, Seragam)** | `TM20` | `61,50%` | `15,50%` | `23,00%` | `0,043` | `1,168` | `63,05% / 0,031 m` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, Seragam)** | `TM20` | **`9,67%`** | `15,50%` | **`74,83%`** | `0,008` | `0,973` | **`10,84% / 0,010 m`** |

![Analisis Presisi Repeatability dan Tata Kelola Fallback TERTAHAN Grid U01-U09](../charts/grid-2d-summary/03_grid_2d_presisi_dan_fallback_jendela.png)

---

## 3. Sintesis Temuan Utama untuk Pembahasan Bab IV

1. **Bukti Empiris Keunggulan Kalibrasi LDPL Terbaik vs. Kalibrasi Penuh**: Memaksakan `A3` `3,00–3,50 m` pada **`ALL_RAW`** menghancurkan lokalisasi 2D (`MAE = 8,680 m`, `Maks = 24,496 m`, `ANOMALOUS = 57,00%`). Sebaliknya, model **`LDPL Terbaik` (`Kombinasi 4 Titik`)** yang dipilih objektif dari kualitas 1D tanpa mengintip `U01–U09` menurunkan `MAE` hingga **`1,210 m`** (`3/9` titik sub-meter: `U05 = 0,241 m`, `U04 = 0,969 m`, `U02 = 0,971 m`) dengan **`0/27` *clamping*** serta ketersediaan **`78,33% TERKINI`** (`6,17% ANOMALOUS_GEOMETRY`).
2. **Mengapa `n = 2,0` dan `γ = 4,0` Tampak Rendah di *Settled* Namun Gagal Secara Operasional**: Meskipun `Backscatter γ = 4,0` mencatat `MAE` statis `1,186 m`, peta vektor membuktikan seluruh `9` estimasinya kolaps ke sentroid `(2,20; 4,80)` akibat `10/27` (`37,0%`) *clamping* radius nol dan hanya mencapai `1/9` titik sub-meter (`U05`). Pada *window* waktu nyata `2,5 dtk`, **`γ = 4,0` ditolak `74,83%` oleh gerbang residual geometris (`TERKINI` hanya `9,67%`)** dan `n = 2,0` ditolak `23,00%` (`TERKINI = 61,50%`), sedangkan **LDPL Terbaik** mempertahankan **`0/27` *clamping*** dan **`78,33% TERKINI`**.
3. **Kontribusi Terukur *Truncated Mean Filtering* (`TM20`) pada Tahap Inferensi**: Pada model unggulan `BEST_COMB_K4_T05H2`, penerapan `TM20` ($\alpha = 0{,}20$) pada *window* `2,5 dtk` menurunkan dispersi presisi rata-rata $s_{xy}$ sebesar **`-7,1%`** (`0,160 → 0,148 m`) dan menekan fluktuasi titik pusat `U05` sebesar **`-23,1%`** (`0,268 → 0,206 m`), seraya mempertahankan `win_MAE = 1,150 m` lebih tajam dibandingkan `RAW_MEAN` (`1,154 m`).
4. **Dampak Degradasi GDOP di Luar *Convex Hull* & Atentuasi *Off-Boresight* Pola Radiasi**: Pengelompokan titik uji di dalam, tepi, dan luar *convex hull* segitiga antena `A1`–`A2`–`A3` mengikuti skema evaluasi realistis **Nguyen, Vy, dan Shin (2019)** (*Sensors*, 19(9), 2121) untuk menguji efek *Geometric Dilution of Precision* (GDOP) di luar *convex hull* antena acuan. Pada model **`LDPL Terbaik` (`T05 H2`, `TM20`)**, `MAE` meningkat dari zona **Dalam (`1,177 m`)** dan **Tepi (`0,999 m`)** ke zona **Luar Segitiga (`1,454 m`)**. Perbandingan titik simetris `U01` (`(1,10; 5,90) m`) dan `U09` (`(3,30; 3,70) m`), yang sama-sama berada pada deviasi *off-azimuth* $36{,}3^\circ$ terhadap `A1` dan `A3`, memperlihatkan interaksi gabungan antara geometri GDOP di luar *convex hull* dan pelemahan *gain off-boresight* serta *multipath* logam, di mana `U09` kehilangan banyak pembacaan `A3` (`224` sampel vs. `1.053` sampel pada `U01`) dengan rata-rata RSSI lebih lemah (`-76,73` vs. `-74,75 dBm`).

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 3 — Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md) | Lanjut ke: [Bagian 5 — Katalog Grafik Per Titik `U01–U09`](05-grid-3x3-per-point-catalog.md)
