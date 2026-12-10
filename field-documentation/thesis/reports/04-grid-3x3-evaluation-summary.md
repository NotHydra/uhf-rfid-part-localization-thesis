# Bagian 4 — Ringkasan Evaluasi Grid $3 \times 3$ (`U01–U09`), Presisi, & *Fallback*

Bagian ini mengevaluasi kinerja spasial 2D seluruh kandidat kalibrasi 1D terpilih (dari Bagian 2) terhadap rekaman RSSI grid $3 \times 3$ (Bagian 3) serta model teoretis ruang bebas **1-Arah ($n = 2{,}0$)** dan ***Backscatter* 2-Arah ($\gamma = 4{,}0$)** pada sembilan titik independen grid $3 \times 3$ (`U01–U09`, *zero data leakage*). Seluruh estimasi koordinat menggunakan algoritma **trilaterasi tertutup kanonis `LLS_2D`** (Jo dan Kim, 2018) dengan validasi residual geometris $\sqrt{f(\hat{x},\hat{y})} \le 2{,}50\text{ m}$ (Stefanoni *et al.*, 2025). Data lengkap tercatat pada [`04_grid_u01_u09_2d_lls_settled.csv`](../results/04_grid_u01_u09_2d_lls_settled.csv) dan [`05_grid_u01_u09_sliding_window.csv`](../results/05_grid_u01_u09_sliding_window.csv).

---

## 1. Perbandingan Akurasi Spasial 2D Lintas Model (`Settled Window`, `LLS_2D`)

Tabel berikut membandingkan performa seluruh model empiris hasil eksplorasi subset 1D (tanpa *re-anchoring* lintas hari maupun dengan *re-anchoring* pra-evaluasi `T05_RELOC` Hari-2 `13:30:20–13:31:59 WITA`) terhadap model ruang bebas $n = 2{,}0$ dan $\gamma = 4{,}0$ pada inferensi kanonis **`TM20`** ($\alpha = 0{,}20$) serta perbandingan `RAW_MEAN`:

| Model 3D-LDPL + `LLS_2D` | Inferensi | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Clamp* | `MAE` Dalam / Tepi / Luar (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LDPL Nol-Eksklusi (`ALL_RAW`)** | `TM20` | `8,680` | `12,679` | `24,496` | `0/9` | `8/27` | `1,422 / 13,503 / 11,117` |
| **LDPL Nol-Eksklusi (`ALL_RAW`)** | `RAW_MEAN` | `8,318` | `12,168` | `22,926` | `0/9` | `7/27` | `1,430 / 13,358 / 10,167` |
| **LDPL Fisik Berurutan $k \ge 4$ (Langsung)** | `TM20` | `1,391` | `1,448` | `2,141` | `2/9` | **`0/27`** | `1,335 / 1,433 / 1,405` |
| **LDPL Fisik Berurutan $k \ge 4$ (`T05 H2`)** | `TM20` | `1,369` | `1,424` | `1,917` | `2/9` | **`0/27`** | `1,215 / 1,409 / 1,483` |
| **LDPL Zona Bersih (`10/5/4-pt`, `T05 H2`)** | `TM20` | `1,317` | `1,387` | `2,368` | `2/9` | **`0/27`** | `1,149 / 1,329 / 1,473` |
| **LDPL Kombinasi 1D $k \ge 4$ (Langsung)** | `TM20` | `1,397` | `1,455` | `2,087` | `2/9` | `3/27` | `1,415 / 1,380 / 1,396` |
| **LDPL Terbaik Kombinasi $k \ge 4$ (`T05 H2`)** | `TM20` | **`1,210`** | **`1,306`** | `2,130` | **`3/9`** | **`0/27`** | **`1,177 / 0,999 / 1,454`** |
| **LDPL Terbaik Kombinasi $k \ge 4$ (`T05 H2`)** | `RAW_MEAN` | `1,195` | `1,289` | `2,030` | **`3/9`** | **`0/27`** | `1,175 / 0,980 / 1,431` |
| **LDPL Kombinasi 1D $k \ge 3$ (`T05 H2`)** | `TM20` | **`1,193`** | **`1,281`** | `2,052` | **`3/9`** | **`0/27`** | **`1,175 / 0,992 / 1,413`** |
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

Evaluasi jendela waktu geser non-tumpang-tindih (**`600` jendela pada `2,5 dtk`** dan **`498` jendela pada `3,0 dtk`**) mengungkap perbedaan operasional mendasar antara model terkalibrasi empiris dan model ruang bebas:

| Model (`LLS_2D`) | Inferensi | `2,5 dtk` `TERKINI` | `2,5 dtk` `INSUFF` | `2,5 dtk` `ANOM` | `2,5 dtk` $s_{xy}$ (`m`) | `2,5 dtk` `MAE` (`m`) | `3,0 dtk` `TERKINI` / $s_{xy}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LDPL Nol-Eksklusi (`ALL_RAW`)** | `TM20` | `27,50%` | `15,50%` | `57,00%` | `0,420` | `1,471` | `28,31% / 0,428 m` |
| **LDPL Fisik Berurutan $k \ge 4$ (`T05 H2`)** | `TM20` | **`84,50%`** | `15,50%` | **`0,00%`** | `0,179` | `1,330` | **`86,35% / 0,167 m`** |
| **LDPL Terbaik Kombinasi $k \ge 4$ (`T05 H2`)** | `TM20` | **`78,33%`** | `15,50%` | `6,17%` | **`0,148`** | **`1,150`** | **`79,52% / 0,162 m`** |
| **LDPL Terbaik Kombinasi $k \ge 4$ (`T05 H2`)** | `RAW_MEAN` | `79,00%` | `15,50%` | `5,50%` | `0,160` | `1,154` | `80,52% / 0,171 m` |
| **LDPL Kombinasi 1D $k \ge 3$ (`T05 H2`)** | `TM20` | **`79,00%`** | `15,50%` | `5,50%` | **`0,149`** | **`1,134`** | **`80,72% / 0,166 m`** |
| **A2Cal Seragam Mentah (`A2 6-pt`)** | `TM20` | `71,50%` | `15,50%` | `13,00%` | **`0,097`** | `1,222` | `74,30% / 0,099 m` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, Seragam)** | `TM20` | `61,50%` | `15,50%` | `23,00%` | `0,043` | `1,168` | `63,05% / 0,031 m` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, Seragam)** | `TM20` | **`9,67%`** | `15,50%` | **`74,83%`** | `0,008` | `0,973` | **`10,84% / 0,010 m`** |

![Analisis Presisi Repeatability dan Tata Kelola Fallback TERTAHAN Grid U01-U09](../charts/grid-2d-summary/03_grid_2d_presisi_dan_fallback_jendela.png)

---

## 3. Sintesis Temuan Utama untuk Pembahasan Bab IV

1. **Bukti Empiris Keunggulan Kalibrasi 1D Terpilih vs. Nol Eksklusi**: Memaksakan `A3` `3,00–3,50 m` pada **`ALL_RAW`** menghancurkan lokalisasi 2D (`MAE = 8,680 m`, `Maks = 24,496 m`, `ANOMALOUS = 57,00%`). Sebaliknya, model yang dipilih secara objektif dari kualitas 1D tanpa mengintip `U01–U09` menurunkan `MAE` hingga **`1,210 m`** (`Kombinasi k ≥ 4`, `3/9` titik sub-meter: `U05 = 0,241 m`, `U04 = 0,969 m`, `U02 = 0,971 m`) dan **`1,193 m`** (`Kombinasi k ≥ 3`), sementara model berurutan fisik **`Fisik Berurutan k ≥ 4`** (`1,00 m` *prefix*) mencetak ketersediaan tertinggi **`84,50% TERKINI`** dengan **`0,00% ANOMALOUS_GEOMETRY`**.
2. **Mengapa `n = 2,0` dan `γ = 4,0` Tampak Rendah di *Settled* Namun Gagal Secara Operasional**: Meskipun `Backscatter γ = 4,0` mencatat `MAE` statis `1,186 m`, peta vektor membuktikan seluruh `9` estimasinya kolaps ke sentroid `(2,20; 4,80)` akibat `10/27` (`37,0%`) *clamping* radius nol dan hanya mencapai `1/9` titik sub-meter (`U05`). Pada jendela waktu nyata `2,5 dtk`, **`γ = 4,0` ditolak `74,83%` oleh gerbang residual geometris (`TERKINI` hanya `9,67%`)** dan `n = 2,0` ditolak `23,00%` (`TERKINI = 61,50%`), sedangkan kalibrasi 3D-LDPL empiris mempertahankan **`0/27` *clamping*** dan **`78,33–84,50% TERKINI`**.
3. **Kontribusi Terukur *Truncated Mean Filtering* (`TM20`) pada Tahap Inferensi**: Pada model unggulan `BEST_COMB_K4_T05H2`, penerapan `TM20` ($\alpha = 0{,}20$) pada jendela `2,5 dtk` menurunkan dispersi presisi rata-rata $s_{xy}$ sebesar **`-7,1%`** (`0,160 → 0,148 m`) dan menekan fluktuasi titik pusat `U05` sebesar **`-23,1%`** (`0,268 → 0,206 m`), seraya mempertahankan `win_MAE = 1,150 m` lebih tajam dibandingkan `RAW_MEAN` (`1,154 m`).

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 3 — Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md) | Lanjut ke: [Bagian 5 — Katalog Grafik Per Titik `U01–U09`](05-grid-3x3-per-point-catalog.md)
