# Bagian 2 — Kalibrasi 3D-LDPL Sampel Mentah & Eksplorasi `2.065` Kombinasi Titik

Bagian ini menyajikan hasil kalibrasi model propagasi **3D-LDPL** kanonis ($\text{RSSI}(d_{3\text{D}}) = \text{RSSI}_{0,i} - 10\,n_i\log_{10}(d_{3\text{D}})$, dengan $d_0 = 1{,}00\text{ m}$ dan $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$) secara langsung pada seluruh sampel RSSI mentah valid tanpa *pre-processing* (`RAW_POOLED_OLS`). Guna menjawab pertanyaan ilmiah mengenai pemilihan himpunan titik kalibrasi terbaik secara objektif tanpa *data leakage* dari grid uji `U01–U09`, seluruh **`2.065` kombinasi subset titik** dengan ukuran $k \ge 3$ (`A1`: `1.981` kombinasi dari `11` titik; `A2`: `42` kombinasi dari `6` titik; `A3`: `42` kombinasi dari `6` titik) dievaluasi dan direkam penuh pada [`02_ldpl_combination_search_all.csv`](../results/02_ldpl_combination_search_all.csv) serta [`03_ldpl_selected_models_and_dxy_audit.csv`](../results/03_ldpl_selected_models_and_dxy_audit.csv).

---

## 1. Perbandingan Dua Versi Model 1D per Antena: Kalibrasi Penuh vs. Kalibrasi Terbaik (Kombinasi 4 Titik)

Pemeringkatan seluruh `2.065` subset ($k \ge 3$) dijalankan murni pada metrik kalibrasi 1D (*zero leakage* dari grid uji `U01–U09`). Untuk menjaga transparansi sekaligus kestabilan statistik regresi OLS (minimal $k \ge 4$ titik agar tersisa derajat bebas $\text{df} \ge 2$), setiap antena disederhanakan menjadi **dua versi kanonis**: **(1) `Kalibrasi Penuh`** (memakai seluruh titik ukur lapangan) dan **(2) `Kalibrasi Terbaik`** (pemenang kombinatorial 1D $k \ge 4$ yang memenuhi syarat Bab III $n_i \ge 1{,}10$ dan $R^2_{\text{titik}} \ge 0{,}85$ dengan $R^2_{\text{smp}}$ tertinggi serta $\sigma_{\text{smp}}$ terendah):

| Antena | Versi Model 1D | $k$ | Titik $d_{xy}$ Terpilih (`m`) | $N$ Sampel | Persamaan Eksplisit 3D-LDPL ($d_{3\text{D}}$) | $n_i$ | $R^2_{\text{smp}}$ | $R^2_{\text{titik}}$ | $\sigma_{\text{smp}}$ (`dB`) | Status |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`A1`** | **Kalibrasi Penuh** | `11` | `1,00–3,50` (penuh) | `6.305` | $\text{RSSI} = -74{,}83 - 7{,}67\log_{10}(d_{3\text{D}})$ | `0,767` | `0,4173` | `0,7299` | `1,00` | Gagal |
| **`A1`** | **Kalibrasi Terbaik** *(Kombinasi `4` ttk)* | `4` | `1,25; 2,50; 3,25; 3,50` | `1.692` | $\text{RSSI} = -73{,}48 - 11{,}13\log_{10}(d_{3\text{D}})$ | **`1,113`** | **`0,7610`** | **`0,9946`** | **`0,81`** | **Lulus** |
| **`A2`** | **Kalibrasi Penuh** | `6` | `1,00; 1,50; 2,00; 2,50; 2,75; 3,00` | `2.425` | $\text{RSSI} = -71{,}11 - 13{,}06\log_{10}(d_{3\text{D}})$ | **`1,306`** | `0,6019` | `0,8764` | `1,06` | **Lulus** |
| **`A2`** | **Kalibrasi Terbaik** *(Kombinasi `4` ttk)* | `4` | `1,00; 2,00; 2,50; 2,75` | `1.796` | $\text{RSSI} = -70{,}73 - 14{,}10\log_{10}(d_{3\text{D}})$ | **`1,410`** | **`0,7018`** | **`0,9820`** | **`0,98`** | **Lulus** |
| **`A3`** | **Kalibrasi Penuh** | `6` | `1,00; 1,50; 2,00; 2,50; 3,00; 3,50` | `3.187` | $\text{RSSI} = -72{,}49 - 3{,}97\log_{10}(d_{3\text{D}})$ | `0,397` | `0,1265` | `0,1221` | `1,39` | Gagal |
| **`A3`** | **Kalibrasi Terbaik** *(Kombinasi `4` ttk)* | `4` | `1,00; 1,50; 2,00; 2,50` | `2.117` | $\text{RSSI} = -68{,}82 - 17{,}21\log_{10}(d_{3\text{D}})$ | **`1,721`** | **`0,8553`** | **`0,9659`** | **`0,67`** | **Lulus** |

*Catatan tampilan grafik 1D*: Selaras dengan `06-pak-adi-raw-ldpl-lls-verification.md`, ketiga grafik kalibrasi (`01`–`03`) serta grafik perbandingan ruang bebas (`05`) diplot langsung pada sumbu jarak horizontal dari dasar *stand* antena $d_{xy}$ dengan rentang seragam `0,0–3,5 m`, ekstrapolasi kurva logaritmik putus-putus `0,15–3,50 m`, serta sebaran (*jitter*) tampilan horizontal `±0,016 m` pada sampel RSSI mentah semata-mata demi keterbacaan densitas data (tanpa titik rata-rata maupun *pre-processing* pada perhitungan). Adapun parameter regresi pada tabel di atas dan evaluasi 2D `LLS_2D` tetap memakai jarak miring kanonis 3D-LDPL ($d_{3\text{D}}$) sebagaimana diaudit pada Bagian 3 di bawah.

![Kurva Kalibrasi LDPL Antena 1](../charts/ldpl-1d/01_ldpl_3d_antena1_kurva_kalibrasi.png)

![Kurva Kalibrasi LDPL Antena 2](../charts/ldpl-1d/02_ldpl_3d_antena2_kurva_kalibrasi.png)

![Kurva Kalibrasi LDPL Antena 3](../charts/ldpl-1d/03_ldpl_3d_antena3_kurva_kalibrasi.png)

---

## 2. Lanskap Eksplorasi `2.065` Kombinasi & Interpretasi Fisika

![Sebaran Kombinasi Titik Kalibrasi LDPL](../charts/ldpl-1d/04_ldpl_3d_perbandingan_kombinasi_titik.png)

1. **Antena 1 (`1.981` kombinasi)**: Pada cakupan penuh `11` titik (**Kalibrasi Penuh**), osilasi gelombang berdiri logam di jarak menengah menekan eksponen ke `n₁ = 0,767` (`R²_smp = 0,4173`). Pencarian kombinatorial menemukan subset **Kalibrasi Terbaik (`4` titik: `1,25; 2,50; 3,25; 3,50 m`)** yang membentang sepanjang lintasan penuh dengan menghindari puncak gelombang berdiri lokal sehingga mencetak **`n₁ = 1,113`**, **`R²_smp = 0,7610`**, dan **`R²_titik = 0,9946`** (lulus penuh syarat Bab III).
2. **Antena 2 (`42` kombinasi)**: Antena 2 merupakan satu-satunya jangkar yang **sudah lulus penuh pada kondisi Kalibrasi Penuh (`6` titik: `n₂ = 1,306`, `R²_titik = 0,8764`)**. Penghilangan titik tersensor kiri di ambang derau (`3,00 m`, hanya `84` sampel dengan `SD = 2,50 dB`) dan penyesuaian kombinasi **Kalibrasi Terbaik (`1,00; 2,00; 2,50; 2,75 m`)** meningkatkan kualitas kecocokan menjadi **`n₂ = 1,410`**, **`R²_smp = 0,7018`**, dan **`R²_titik = 0,9820`**.
3. **Antena 3 (`42` kombinasi)**: Pemangkasan jarak `3,00–3,50 m` pada subset **Kalibrasi Terbaik (`1,00; 1,50; 2,00; 2,50 m`)** memisahkan zona pantulan logam konstruktif yang meruntuhkan **Kalibrasi Penuh** ke `n₃ = 0,397` (`R²_smp = 0,1265`), sehingga eksponen pulih ke **`n₃ = 1,721`** dengan **`R²_smp = 0,8553`**, **`R²_titik = 0,9659`**, dan **`σ_smp = 0,67 dB`**.

---

## 3. Audit Sensitivitas Jarak Miring $d_{3\text{D}}$ vs. Jarak Datar $d_{xy}$ & Perbandingan Ruang Bebas ($n = 2{,}0$, $\gamma = 4{,}0$)

Tabel berikut membuktikan mengapa formulasi jarak miring kanonis $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$ wajib dipertahankan sesuai Persamaan (2.5) Bab II/III:

| Antena & Versi Model | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ ($d_{3\text{D}}$) | $n_i$ ($d_{xy}$) | $R^2_{\text{smp}}$ ($d_{xy}$) | Pergeseran $n_i$ ($d_{xy}$ vs. $d_{3\text{D}}$) | Syarat Bab III ($d_{3\text{D}} \rightarrow d_{xy}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `A1` — **Kalibrasi Penuh** (`11` ttk) | `0,767` | `0,4173` | `0,539` | `0,4414` | `-29,75%` | Gagal → Gagal |
| `A1` — **Kalibrasi Terbaik** (`4` ttk) | **`1,113`** | `0,7610` | `0,780` | `0,7610` | `-29,91%` | **Lulus → Gagal** |
| `A2` — **Kalibrasi Penuh** (`6` ttk) | `1,306` | `0,6019` | `0,826` | `0,6193` | `-36,79%` | **Lulus → Gagal** |
| `A2` — **Kalibrasi Terbaik** (`4` ttk) | **`1,410`** | `0,7018` | `0,858` | `0,7084` | `-39,15%` | **Lulus → Gagal** |
| `A3` — **Kalibrasi Penuh** (`6` ttk) | `0,397` | `0,1265` | `0,328` | `0,1800` | `-17,40%` | Gagal → Gagal |
| `A3` — **Kalibrasi Terbaik** (`4` ttk) | **`1,721`** | `0,8553` | `1,054` | `0,8382` | `-38,76%` | **Lulus → Gagal** |

Mengabaikan selisih elevasi $\Delta h = 1{,}20\text{--}1{,}25\text{ m}$ menekan eksponen $n_i$ sebesar **`-17,40%` hingga `-39,15%`** dan menjatuhkan seluruh versi **Kalibrasi Terbaik** pada `A1`, `A2`, dan `A3` ke bawah ambang $n \ge 1{,}10$. Sebaliknya, pada grafik perbandingan terhadap model teoretis ruang bebas berikut, terlihat jelas bahwa peluruhan empiris bengkel logam ($n_i \approx 1{,}11\text{--}1{,}72$) lebih landai dibandingkan ruang bebas **1-Arah ($n = 2{,}0$)** dan jauh lebih landai daripada ***Backscatter* 2-Arah ($\gamma = 4{,}0$)** akibat efek pandu gelombang (*waveguide*) permukaan logam bengkel.

![Kurva LDPL Empiris dan Model Ruang Bebas](../charts/ldpl-1d/05_ldpl_3d_vs_ruang_bebas_n2_gamma4.png)

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 1 — Timeline Kronologis Kalibrasi Antena](01-calibration-rssi-timelines.md) | Lanjut ke: [Bagian 3 — Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md)
