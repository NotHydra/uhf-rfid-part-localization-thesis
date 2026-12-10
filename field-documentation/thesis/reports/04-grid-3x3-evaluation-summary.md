# Bagian 4: Ringkasan Evaluasi Grid $3 \times 3$ (`U01–U09`), Presisi, & *Fallback*

Bagian ini mengevaluasi kinerja spasial 2D seluruh kandidat kalibrasi 1D terpilih (dari Bagian 2) secara langsung tanpa penyesuaian ulang lintas hari terhadap rekaman RSSI grid $3 \times 3$ (Bagian 3) serta model teoretis ruang bebas **1-Arah ($n = 2{,}0$)** dan ***Backscatter* 2-Arah ($\gamma = 4{,}0$)** pada sembilan titik independen grid $3 \times 3$ (`U01–U09`, *zero data leakage*). Seluruh estimasi koordinat menggunakan algoritma **trilaterasi tertutup kanonis `LLS_2D`** (Jo dan Kim, 2018) dengan validasi residual geometris $\sqrt{f(\hat{x},\hat{y})} \le 2{,}50\text{ m}$ (Stefanoni *et al.*, 2025). Data lengkap tercatat pada [`04_grid_u01_u09_2d_lls_settled.csv`](../results/04_grid_u01_u09_2d_lls_settled.csv) dan [`05_grid_u01_u09_sliding_window.csv`](../results/05_grid_u01_u09_sliding_window.csv).

---

## 1. Perbandingan Akurasi Spasial 2D Lintas Model (`Settled Window`, `LLS_2D`)

Tabel berikut membandingkan performa seluruh model empiris hasil eksplorasi subset 1D langsung (memakai parameter kalibrasi $\text{RSSI}_{0,i}$ dan $n_i$ apa adanya dari Hari-1 dan Hari-2) terhadap model ruang bebas $n = 2{,}0$ dan $\gamma = 4{,}0$ pada inferensi kanonis **`TM20`** ($\alpha = 0{,}20$) serta perbandingan `RAW_MEAN`:

| Model 3D-LDPL + `LLS_2D` | Inferensi | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Clamp* | `MAE` Dalam / Tepi / Luar (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LDPL Kalibrasi Penuh (`ALL_RAW`)** | `TM20` | `8,680` | `12,679` | `24,496` | `0/9` | `8/27` | `1,422 / 13,503 / 11,117` |
| **LDPL Kalibrasi Penuh (`ALL_RAW`)** | `RAW_MEAN` | `8,318` | `12,168` | `22,926` | `0/9` | `7/27` | `1,430 / 13,358 / 10,167` |
| **LDPL Terbaik (Kombinasi 4 Titik)** *(Utama)* | `TM20` | **`1,397`** | **`1,455`** | `2,087` | **`2/9`** | `3/27` | `1,415 / 1,380 / 1,396` |
| **LDPL Terbaik (Kombinasi 4 Titik)** | `RAW_MEAN` | `1,393` | `1,449` | `2,089` | **`2/9`** | `3/27` | `1,416 / 1,394 / 1,368` |
| **LDPL Terbaik (Kombinasi 3 Titik)** | `TM20` | `1,376` | `1,430` | `2,027` | `2/9` | `3/27` | `1,428 / 1,367 / 1,334` |
| **LDPL Fisik Berurutan (`4` Titik dari `1,00 m`)** | `TM20` | `1,391` | `1,448` | `2,141` | `2/9` | **`0/27`** | `1,335 / 1,433 / 1,405` |
| **LDPL Zona Bersih (`A1 10-pt + A2 5-pt + A3 4-pt`)** | `TM20` | `1,424` | `1,481` | `2,188` | `2/9` | `6/27` | `1,411 / 1,452 / 1,410` |
| **A2Cal Seragam Mentah (`A2 6-pt`)** | `TM20` | `1,256` | `1,330` | `1,781` | `1/9` | `2/27` | `1,314 / 1,139 / 1,313` |
| **A2Cal Seragam Mentah (`A2 5-pt`)** | `TM20` | `1,250` | `1,326` | `1,761` | `1/9` | `1/27` | `1,311 / 1,131 / 1,308` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, Seragam)** | `TM20` | `1,204` | `1,288` | `1,626` | `1/9` | `3/27` | `1,278 / 1,072 / 1,262` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, Seragam)** | `TM20` | `1,186` | `1,274` | `1,576` | `1/9` | `10/27` | `1,259 / 1,045 / 1,254` |

![Peta Vektor Galat Lokalisasi 2D](../charts/grid-2d-summary/01_grid_2d_peta_vektor_ringkasan.png)

![Perbandingan Galat Lokalisasi 2D](../charts/grid-2d-summary/02_grid_2d_perbandingan_galat_dan_zona.png)

---

## 2. Presisi Pengulangan (`2,5 dtk` & `3,0 dtk`), *Truncated Mean*, & Tata Kelola `TERTAHAN`

Evaluasi *sliding window* non-tumpang-tindih (**`600` *window* pada `2,5 dtk`** dan **`498` *window* pada `3,0 dtk`**) mengungkap perbedaan operasional mendasar antara model terkalibrasi empiris dan model ruang bebas:

| Model (`LLS_2D`) | Inferensi | `2,5 dtk` `TERKINI` | `2,5 dtk` `INSUFF` | `2,5 dtk` `ANOM` | `2,5 dtk` $s_{xy}$ (`m`) | `2,5 dtk` `MAE` (`m`) | `3,0 dtk` `TERKINI` / $s_{xy}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **LDPL Kalibrasi Penuh (`ALL_RAW`)** | `TM20` | `27,50%` | `15,50%` | `57,00%` | `0,420` | `1,471` | `28,31% / 0,428 m` |
| **LDPL Terbaik (Kombinasi 4 Titik)** | `TM20` | `65,00%` | `15,50%` | `19,50%` | **`0,122`** | `1,489` | `67,47% / 0,107 m` |
| **LDPL Terbaik (Kombinasi 4 Titik)** | `RAW_MEAN` | `65,17%` | `15,50%` | `19,33%` | `0,111` | `1,489` | `67,27% / 0,110 m` |
| **LDPL Fisik Berurutan (`4` Titik dari `1,00 m`)** | `TM20` | **`78,00%`** | `15,50%` | **`6,50%`** | `0,130` | `1,409` | **`79,92% / 0,117 m`** |
| **A2Cal Seragam Mentah (`A2 6-pt`)** | `TM20` | `71,50%` | `15,50%` | `13,00%` | **`0,097`** | `1,222` | `74,30% / 0,099 m` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, Seragam)** | `TM20` | `61,50%` | `15,50%` | `23,00%` | `0,043` | `1,168` | `63,05% / 0,031 m` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, Seragam)** | `TM20` | **`9,67%`** | `15,50%` | **`74,83%`** | `0,008` | `0,973` | **`10,84% / 0,010 m`** |

![Presisi Pengulangan dan Status Lokalisasi](../charts/grid-2d-summary/03_grid_2d_presisi_dan_fallback_jendela.png)

---

## 3. Sintesis Temuan Utama untuk Pembahasan Bab IV

1. **Bukti Empiris Keunggulan Kalibrasi LDPL Terbaik vs. Kalibrasi Penuh**: Memaksakan `A3` `3,00–3,50 m` pada **`ALL_RAW`** menghancurkan lokalisasi 2D (`MAE = 8,680 m`, `Maks = 24,496 m`, `ANOMALOUS = 57,00%`). Sebaliknya, model **`LDPL Terbaik` (`Kombinasi 4 Titik`)** yang dipilih objektif dari kualitas 1D tanpa mengintip `U01–U09` menurunkan `MAE` menjadi **`1,397 m`** (`RMSE = 1,455 m`, `2/9` titik sub-meter: `U05 = 0,738 m` dan `U04 = 0,973 m`) dengan *clamping* rendah (`3/27`) serta `65,00% TERKINI` pada *window* `2,5 dtk` ($s_{xy} = 0{,}122\text{ m}$), sedangkan varian `LDPL Fisik Berurutan` (`4` titik awal `1,00 m`) mencapai **`0/27` *clamping*** dan **`78,00% TERKINI`** dengan `MAE = 1,391 m`.
2. **Mengapa `n = 2,0` dan `γ = 4,0` Tampak Rendah di *Settled* Namun Gagal Secara Operasional**: Meskipun `Backscatter γ = 4,0` mencatat `MAE` statis `1,186 m`, peta vektor membuktikan seluruh `9` estimasinya kolaps ke sentroid `(2,20; 4,80)` akibat `10/27` (`37,0%`) *clamping* radius nol dan hanya mencapai `1/9` titik sub-meter (`U05`). Pada *window* waktu nyata `2,5 dtk`, **`γ = 4,0` ditolak `74,83%` oleh gerbang residual geometris (`TERKINI` hanya `9,67%`)** dan `n = 2,0` ditolak `23,00%` (`TERKINI = 61,50%`), sehingga keduanya tidak layak dipakai dibandingkan model terkalibrasi empiris seperti `LDPL Terbaik` (`65,00% TERKINI`), `A2Cal` (`71,50% TERKINI`), maupun `LDPL Fisik Berurutan` (`78,00% TERKINI`).
3. **Kontribusi Terukur *Truncated Mean Filtering* (`TM20`) pada Tahap Inferensi**: Pada model unggulan `BEST_COMB_K4_DIRECT`, inferensi `TM20` ($\alpha = 0{,}20$) mempertahankan `win_MAE = 1,489 m` setara dengan `RAW_MEAN` (`1,489 m`) sekaligus menstabilkan presisi pada `window` `3,0 dtk` ($s_{xy}$ turun dari `0,110 m` ke **`0,107 m`** dengan `67,47% TERKINI`) serta menekan dispersi pada titik yang lebih fluktuatif seperti `U05` (`0,128 → 0,118 m`) dan `U04` (`0,040 → 0,030 m`) pada *window* `2,5 dtk`.
4. **Analisis Zona *Convex Hull*, Bias Lintas Hari, & Atentuasi *Off-Boresight* Pola Radiasi**: Pengelompokan titik uji di dalam, tepi, dan luar *convex hull* segitiga antena `A1`–`A2`–`A3` mengikuti skema evaluasi realistis **Nguyen, Vy, dan Shin (2019)** (*Sensors*, 19(9), 2121) untuk menguji efek *Geometric Dilution of Precision* (GDOP) terhadap konfigurasi jangkar terpusat. Tanpa penyelarasan ulang *offset* lintas hari antar-sesi, galat `LDPL Terbaik` (`TM20`) tersebar relatif merata pada ketiga zona (**Dalam `1,415 m`**, **Tepi `1,380 m`**, **Luar `1,396 m`**) karena pergeseran ketinggian *part* baja Hari-1 (`0,20 m`) vs. Hari-2 (`0,25 m`) mendorong estimasi agak tertarik menjauhi jangkar menuju tengah-selatan area. Meskipun demikian, perbandingan titik simetris `U01` (`(1,10; 5,90) m`) dan `U09` (`(3,30; 3,70) m`), yang sama-sama berada pada deviasi *off-azimuth* $36{,}3^\circ$ terhadap `A1` dan `A3`, tetap menyingkap efek gabungan GDOP di luar *convex hull* dan pelemahan *gain off-boresight* (`U09` hanya mencatat `224` sampel `A3` dengan `-76,73 dBm` dan ketersediaan `18,6% TERKINI`, dibandingkan `U01` dengan `1.053` sampel `A3` dan `95,5% TERKINI`).

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 3: Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md) | Lanjut ke: [Bagian 5: Katalog Grafik Per Titik `U01–U09`](05-grid-3x3-per-point-catalog.md)
