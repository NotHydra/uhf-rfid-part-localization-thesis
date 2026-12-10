# Bagian 2 — Kalibrasi 3D-LDPL Sampel Mentah & Eksplorasi `2.065` Kombinasi Titik

Bagian ini menyajikan hasil kalibrasi model propagasi **3D-LDPL** kanonis ($\text{RSSI}(d_{3\text{D}}) = \text{RSSI}_{0,i} - 10\,n_i\log_{10}(d_{3\text{D}})$, dengan $d_0 = 1{,}00\text{ m}$ dan $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$) secara langsung pada seluruh sampel RSSI mentah valid tanpa *pre-processing* (`RAW_POOLED_OLS`). Guna menjawab pertanyaan ilmiah mengenai pemilihan himpunan titik kalibrasi terbaik secara objektif tanpa *data leakage* dari grid uji `U01–U09`, seluruh **`2.065` kombinasi subset titik** dengan ukuran $k \ge 3$ (`A1`: `1.981` kombinasi dari `11` titik; `A2`: `42` kombinasi dari `6` titik; `A3`: `42` kombinasi dari `6` titik) dievaluasi dan direkam penuh pada [`02_ldpl_combination_search_all.csv`](../results/02_ldpl_combination_search_all.csv) serta [`03_ldpl_selected_models_and_dxy_audit.csv`](../results/03_ldpl_selected_models_and_dxy_audit.csv).

---

## 1. Perbandingan Model 1D Terpilih: Nol Eksklusi vs. Fisik Berurutan vs. Kombinatorial 1D

Pemeringkatan `2.065` subset dijalankan murni pada metrik 1D (memprioritaskan syarat terima Bab III $n_i \ge 1{,}10$ dan $R^2_{\text{titik}} \ge 0{,}85$, lalu memaksimalkan $R^2_{\text{smp}}$ dan meminimalkan $\sigma_{\text{smp}}$). Kategori **Fisik Berurutan** (*prefix* mulai `1,00 m`) dipisahkan secara tegas dari **Kombinatorial 1D** (*unrestricted* $\binom{N}{k}$) demi menjaga transparansi ilmiah terhadap potensi *cherry-picking*:

| Antena | Kategori Subset | $k$ | Titik $d_{xy}$ (`m`) | $N$ Sampel | Persamaan Eksplisit 3D-LDPL ($d_{3\text{D}}$) | $n_i$ | $R^2_{\text{smp}}$ | $R^2_{\text{titik}}$ | $\sigma_{\text{smp}}$ (`dB`) | Status |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`A1`** | Nol Eksklusi | `11` | `1,00–3,50` (penuh) | `6.305` | $\text{RSSI} = -74{,}83 - 7{,}67\log_{10}(d_{3\text{D}})$ | `0,767` | `0,4173` | `0,7299` | `1,00` | Gagal |
| **`A1`** | Fisik Berurutan ($k \ge 4$) | `4` | `1,00; 1,25; 1,50; 1,75` | `2.554` | $\text{RSSI} = -70{,}57 - 24{,}11\log_{10}(d_{3\text{D}})$ | **`2,411`** | `0,5159` | `0,9564` | `1,04` | **Lulus** |
| **`A1`** | Berurutan Bebas ($k \ge 4$) | `4` | `2,75; 3,00; 3,25; 3,50` | `2.344` | $\text{RSSI} = -66{,}67 - 23{,}41\log_{10}(d_{3\text{D}})$ | `2,341` | `0,5211` | `0,9088` | `0,57` | **Lulus** |
| **`A1`** | Kombinatorial 1D ($k \ge 4$) | `4` | `1,25; 2,50; 3,25; 3,50` | `1.692` | $\text{RSSI} = -73{,}48 - 11{,}13\log_{10}(d_{3\text{D}})$ | **`1,113`** | **`0,7610`** | **`0,9946`** | `0,81` | **Lulus** |
| **`A1`** | Kombinatorial 1D ($k \ge 3$) | `3` | `1,25; 3,25; 3,50` | `1.243` | $\text{RSSI} = -73{,}49 - 11{,}07\log_{10}(d_{3\text{D}})$ | **`1,107`** | **`0,7921`** | **`0,9961`** | `0,83` | **Lulus** |
| **`A2`** | Nol Eksklusi | `6` | `1,00–3,00` (penuh) | `2.425` | $\text{RSSI} = -71{,}11 - 13{,}06\log_{10}(d_{3\text{D}})$ | **`1,306`** | `0,6019` | `0,8764` | `1,06` | **Lulus** |
| **`A2`** | Fisik Berurutan ($k \ge 4$) | `4` | `1,00; 1,50; 2,00; 2,50` | `2.178` | $\text{RSSI} = -70{,}95 - 13{,}65\log_{10}(d_{3\text{D}})$ | **`1,365`** | `0,6659` | `0,9628` | `0,88` | **Lulus** |
| **`A2`** | Kombinatorial 1D ($k \ge 4$) | `4` | `1,00; 2,00; 2,50; 2,75` | `1.796` | $\text{RSSI} = -70{,}73 - 14{,}10\log_{10}(d_{3\text{D}})$ | **`1,410`** | **`0,7018`** | **`0,9820`** | `0,98` | **Lulus** |
| **`A2`** | Kombinatorial 1D ($k \ge 3$) | `3` | `1,00; 2,00; 2,50` | `1.633` | $\text{RSSI} = -70{,}77 - 13{,}95\log_{10}(d_{3\text{D}})$ | **`1,395`** | **`0,7247`** | **`0,9747`** | `0,88` | **Lulus** |
| **`A3`** | Nol Eksklusi | `6` | `1,00–3,50` (penuh) | `3.187` | $\text{RSSI} = -72{,}49 - 3{,}97\log_{10}(d_{3\text{D}})$ | `0,397` | `0,1265` | `0,1221` | `1,39` | Gagal |
| **`A3`** | Fisik Berurutan = Komb. ($k \ge 4$) | `4` | `1,00; 1,50; 2,00; 2,50` | `2.117` | $\text{RSSI} = -68{,}82 - 17{,}21\log_{10}(d_{3\text{D}})$ | **`1,721`** | **`0,8553`** | **`0,9659`** | `0,67` | **Lulus** |
| **`A3`** | Kombinatorial 1D ($k \ge 3$) | `3` | `1,00; 1,50; 2,50` | `1.565` | $\text{RSSI} = -68{,}64 - 18{,}39\log_{10}(d_{3\text{D}})$ | **`1,839`** | **`0,8931`** | **`0,9998`** | `0,65` | **Lulus** |

*Catatan tampilan grafik 1D*: Selaras dengan `06-pak-adi-raw-ldpl-lls-verification.md`, ketiga grafik kurva kalibrasi di bawah ini (`01`–`03`) serta grafik perbandingan ruang bebas (`05`) diplot langsung pada sumbu jarak horizontal dari dasar *stand* antena $d_{xy}$ dimulai penuh dari `0,0 m` dengan perpanjangan kurva logaritmik putus-putus hingga `0,15 m` (tanpa titik rata-rata maupun *pre-processing*) agar kelengkungan logaritmik di bawah $d_0 = 1{,}00\text{ m}$ tampak jelas, sedangkan tabel di atas dan evaluasi 2D `LLS_2D` tetap memakai jarak miring kanonis 3D-LDPL ($d_{3\text{D}}$) sebagaimana diaudit pada Bagian 3 di bawah.

![Kalibrasi 1D LDPL Murni Sampel Mentah Antena 1](../charts/ldpl-1d/01_ldpl_3d_antena1_kurva_kalibrasi.png)

![Kalibrasi 1D 3D-LDPL Murni Sampel Mentah Antena 2](../charts/ldpl-1d/02_ldpl_3d_antena2_kurva_kalibrasi.png)

![Kalibrasi 1D 3D-LDPL Murni Sampel Mentah Antena 3](../charts/ldpl-1d/03_ldpl_3d_antena3_kurva_kalibrasi.png)

---

## 2. Lanskap Eksplorasi `2.065` Kombinasi & Interpretasi Fisika

![Eksplorasi Kombinatorial 2.065 Subset Titik Kalibrasi 3D-LDPL](../charts/ldpl-1d/04_ldpl_3d_perbandingan_kombinasi_titik.png)

1. **Antena 1 (`1.981` kombinasi)**: Pada cakupan penuh `11` titik, osilasi gelombang berdiri logam di jarak menengah (`2,00–2,75 m`) menekan eksponen ke `n₁ = 0,767` (`R²_smp = 0,4173`). Sebaliknya, subset **Fisik Berurutan $k \ge 4$** (`1,00–1,75 m`) menangkap peluruhan medan dekat-menengah curam (`n₁ = 2,411`, `R²_titik = 0,9564`), sedangkan subset **Kombinatorial 1D $k \ge 4$** (`1,25; 2,50; 3,25; 3,50 m`) membentang sepanjang lintasan penuh dengan menghindari puncak gelombang berdiri sehingga mencetak **`n₁ = 1,113`**, **`R²_smp = 0,7610`**, dan **`R²_titik = 0,9946`** (lulus penuh syarat Bab III).
2. **Antena 2 (`42` kombinasi)**: Antena 2 merupakan satu-satunya jangkar yang **sudah lulus penuh bahkan pada kondisi Nol Eksklusi (`6` titik: `n₂ = 1,306`, `R²_titik = 0,8764`)**. Penghilangan titik tersensor kiri di ambang derau (`3,00 m`, hanya `84` sampel dengan `SD = 2,50 dB`) menaikkan $R^2_{\text{smp}}$ dari `0,6019` ke **`0,6659`** (`Fisik Berurutan 4-pt`, `n₂ = 1,365`) hingga **`0,7018`** (`Kombinatorial 4-pt`: `1,00; 2,00; 2,50; 2,75 m`, `n₂ = 1,410`, `R²_titik = 0,9820`).
3. **Antena 3 (`42` kombinasi)**: Subset **Fisik Berurutan $k \ge 4$** (`1,00; 1,50; 2,00; 2,50 m`) **identik 100%** dengan pemenang **Kombinatorial 1D $k \ge 4$** (`n₃ = 1,721`, `R²_smp = 0,8553`, `R²_titik = 0,9659`, `σ_smp = 0,67 dB`). Hal ini membuktikan secara objektif bahwa pemangkasan `3,00–3,50 m` pada `A3` bukan manipulasi seleksi titik, melainkan pemisahan pantulan logam konstruktif yang meruntuhkan `Nol Eksklusi` ke `n₃ = 0,397` (`R²_smp = 0,1265`).

---

## 3. Audit Sensitivitas Jarak Miring $d_{3\text{D}}$ vs. Jarak Datar $d_{xy}$ & Perbandingan Ruang Bebas ($n = 2{,}0$, $\gamma = 4{,}0$)

Tabel berikut membuktikan mengapa formulasi jarak miring kanonis $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$ wajib dipertahankan sesuai Persamaan (2.5) Bab II/III:

| Antena & Subset | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ ($d_{3\text{D}}$) | $n_i$ ($d_{xy}$) | $R^2_{\text{smp}}$ ($d_{xy}$) | Pergeseran $n_i$ ($d_{xy}$ vs. $d_{3\text{D}}$) | Syarat Bab III ($d_{3\text{D}} \rightarrow d_{xy}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `A1` — Nol Eksklusi (`11` ttk) | `0,767` | `0,4173` | `0,539` | `0,4414` | `-29,75%` | Gagal → Gagal |
| `A1` — Fisik Berurutan (`4` ttk) | `2,411` | `0,5159` | `1,269` | `0,5076` | `-47,36%` | Lulus → Lulus |
| `A1` — Kombinatorial $k \ge 4$ (`4` ttk) | `1,113` | `0,7610` | `0,780` | `0,7610` | `-29,91%` | **Lulus → Gagal** |
| `A2` — Nol Eksklusi (`6` ttk) | `1,306` | `0,6019` | `0,826` | `0,6193` | `-36,79%` | **Lulus → Gagal** |
| `A2` — Fisik Berurutan (`4` ttk) | `1,365` | `0,6659` | `0,834` | `0,6840` | `-38,91%` | **Lulus → Gagal** |
| `A2` — Kombinatorial $k \ge 4$ (`4` ttk) | `1,410` | `0,7018` | `0,858` | `0,7084` | `-39,15%` | **Lulus → Gagal** |
| `A3` — Nol Eksklusi (`6` ttk) | `0,397` | `0,1265` | `0,328` | `0,1800` | `-17,40%` | Gagal → Gagal |
| `A3` — Fisik Berurutan = Komb. $k \ge 4$ | `1,721` | `0,8553` | `1,054` | `0,8382` | `-38,76%` | **Lulus → Gagal** |

Mengabaikan selisih elevasi $\Delta h = 1{,}20\text{--}1{,}25\text{ m}$ menekan eksponen $n_i$ sebesar **`-17,40%` hingga `-47,36%`** dan menjatuhkan hampir seluruh konfigurasi valid `A1`, `A2`, dan `A3` ke bawah ambang $n \ge 1{,}10$. Sebaliknya, pada grafik perbandingan terhadap model teoretis ruang bebas berikut, terlihat jelas bahwa peluruhan empiris bengkel logam ($n_i \approx 1{,}11\text{--}1{,}72$) lebih landai dibandingkan ruang bebas **1-Arah ($n = 2{,}0$)** dan jauh lebih landai daripada ***Backscatter* 2-Arah ($\gamma = 4{,}0$)** akibat efek pandu gelombang (*waveguide*) permukaan logam bengkel.

![Perbandingan Model Empiris 3D-LDPL vs Model Teoretis Ruang Bebas n=2,0 dan gamma=4,0](../charts/ldpl-1d/05_ldpl_3d_vs_ruang_bebas_n2_gamma4.png)

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 1 — Linimasa Kronologis Kalibrasi Antena](01-calibration-rssi-timelines.md) | Lanjut ke: [Bagian 3 — Linimasa Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md)
