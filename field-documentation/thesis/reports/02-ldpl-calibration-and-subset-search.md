# Bagian 2: Kalibrasi 3D-LDPL Tanpa dan Dengan *Pre-Processing* `TM20` & Eksplorasi `2.065` Kombinasi

Bagian ini menyajikan perbandingan sistematis dua jalur kalibrasi **3D-LDPL** kanonis ($\text{RSSI}(d_{3\text{D}}) = \text{RSSI}_{0,i} - 10\,n_i\log_{10}(d_{3\text{D}})$, dengan $d_0 = 1{,}00\text{ m}$ dan $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$): **(a) tanpa *pre-processing*** langsung pada seluruh sampel RSSI mentah valid (`RAW_POOLED_OLS`) dan **(b) dengan *pre-processing* *truncated mean* 20%** (`TM20_POINT_OLS`, $\alpha = 0{,}20$ per jarak ukur sesuai Bab III Subbab 3.3.3; Iannizzotto dkk., 2022). Guna menjawab pemilihan himpunan titik kalibrasi secara objektif tanpa *data leakage* dari grid uji `U01–U09`, seluruh **`2.065` kombinasi subset titik** ($k \ge 3$; `A1`: `1.981` dari `11` titik, `A2`: `42` dari `6` titik, `A3`: `42` dari `6` titik) dievaluasi untuk kedua metode pada [`02_ldpl_combination_search_all.csv`](../results/02_ldpl_combination_search_all.csv) dan [`03_ldpl_selected_models_and_dxy_audit.csv`](../results/03_ldpl_selected_models_and_dxy_audit.csv).

---

## 1. Perbandingan Empat Model Kalibrasi 1D per Antena (`RAW_POOLED_OLS` vs. `TM20_POINT_OLS`)

Pemeringkatan `2.065` subset dijalankan terpisah untuk `RAW_POOLED_OLS` maupun `TM20_POINT_OLS` murni pada metrik regresi 1D tanpa mengintip data `U01–U09` guna mencegah *data leakage* (Kapoor dan Narayanan, 2023; Schyga dkk., 2022; Li dkk., 2026). Sesuai prinsip OLS dua parameter ($\text{df} = k - 2 \ge 2$; Illowsky dan Dean, 2023), pelemahan sinyal positif ($n_i > 0$; Pereira, 2025), serta evaluasi kebaikan suai regresi (Chicco dkk., 2021), setiap antena dibandingkan melalui **empat model empiris**:

| Antena | Versi Model 1D (Metode Kalibrasi) | $k$ | Titik $d_{xy}$ Terpilih (`m`) | $\text{RSSI}_0$ (`dBm`) | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ | $R^2_{\text{titik}}$ | $\sigma_{\text{smp}}$ (`dB`) |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`A1`** | **Kalibrasi Penuh** (Tanpa *Pre-Proc*, `RAW`) | `11` | `1,00–3,50` (penuh) | `-74,83` | `0,767` | `0,4173` | `0,7299` | `1,00` |
| **`A1`** | **Kalibrasi Penuh** (Dengan *Pre-Proc*, `TM20`) | `11` | `1,00–3,50` (penuh) | `-74,68` | `0,823` | `0,4126` | `0,7048` | `1,01` |
| **`A1`** | **Kalibrasi Terbaik** (Tanpa *Pre-Proc*, `RAW`) | `4` | `1,25; 2,50; 3,25; 3,50` | `-73,48` | **`1,113`** | **`0,7610`** | **`0,9946`** | **`0,81`** |
| **`A1`** | **Kalibrasi Terbaik** (Dengan *Pre-Proc*, `TM20`) | `4` | `1,25; 2,50; 3,25; 3,50` | `-73,45` | **`1,093`** | **`0,7563`** | **`0,9892`** | **`0,82`** |
| **`A2`** | **Kalibrasi Penuh** (Tanpa *Pre-Proc*, `RAW`) | `6` | `1,00; 1,50; 2,00; 2,50; 2,75; 3,00` | `-71,11` | `1,306` | `0,6019` | `0,8764` | `1,06` |
| **`A2`** | **Kalibrasi Penuh** (Dengan *Pre-Proc*, `TM20`) | `6` | `1,00; 1,50; 2,00; 2,50; 2,75; 3,00` | `-71,94` | `1,021` | `0,5667` | `0,8346` | `1,11` |
| **`A2`** | **Kalibrasi Terbaik** (Tanpa *Pre-Proc*, `RAW`) | `4` | `1,00; 2,00; 2,50; 2,75` | `-70,73` | **`1,410`** | **`0,7018`** | **`0,9820`** | **`0,98`** |
| **`A2`** | **Kalibrasi Terbaik** (Dengan *Pre-Proc*, `TM20`) | `4` | `1,00; 2,00; 2,50; 2,75` | `-70,99` | **`1,316`** | **`0,6974`** | **`0,9751`** | **`0,99`** |
| **`A3`** | **Kalibrasi Penuh** (Tanpa *Pre-Proc*, `RAW`) | `6` | `1,00; 1,50; 2,00; 2,50; 3,00; 3,50` | `-72,49` | `0,397` | `0,1265` | `0,1221` | `1,39` |
| **`A3`** | **Kalibrasi Penuh** (Dengan *Pre-Proc*, `TM20`) | `6` | `1,00; 1,50; 2,00; 2,50; 3,00; 3,50` | `-72,66` | `0,386` | `0,1194` | `0,1235` | `1,40` |
| **`A3`** | **Kalibrasi Terbaik** (Tanpa *Pre-Proc*, `RAW`) | `4` | `1,00; 1,50; 2,00; 2,50` | `-68,82` | **`1,721`** | **`0,8553`** | **`0,9659`** | **`0,67`** |
| **`A3`** | **Kalibrasi Terbaik** (Dengan *Pre-Proc*, `TM20`) | `4` | `1,00; 1,50; 2,00; 2,50` | `-68,82` | **`1,733`** | **`0,8549`** | **`0,9674`** | **`0,67`** |

*Catatan tampilan grafik 3D-LDPL*: Grafik `01`–`03`, `05`, dan `06` diplot secara konsisten pada sumbu jarak miring tiga dimensi kanonis $d_{3\text{D}}$ dimulai dari `0,0 m` (`0,00–3,88 m`) dengan ekstrapolasi putus-putus melewati titik referensi $d_0 = 1{,}00\text{ m}$ dan *jitter* tampilan `±0,016 m` pada sampel mentah, sehingga kurva, kotak persamaan, tabel kalibrasi di atas, serta seluruh evaluasi 2D `LLS_2D` selaras penuh pada parameter 3D-LDPL ($d_{3\text{D}}$). Karena jarak minimum fisik pada elevasi $\Delta h = 1{,}20\text{--}1{,}25\text{ m}$ berada di $d_{3\text{D}} = 1{,}56\text{--}1{,}60\text{ m}$ (saat $d_{xy} = 1{,}00\text{ m}$), nilai $\text{RSSI}_0$ pada $d_0 = 1{,}00\text{ m}$ (medan jauh di atas batas Fraunhofer $d_{\text{far}} \approx 0{,}258\text{ m}$) diestimasi secara simultan bersama $n_i$ sebagai intersep regresi OLS tanpa mengharuskan adanya sampel fisik tepat di $d_{3\text{D}} = 1{,}00\text{ m}$ (Pereira, 2025; Kommey dkk., 2023).

![Kurva Kalibrasi LDPL Antena 1](../charts/ldpl-1d/01_ldpl_3d_antena1_kurva_kalibrasi.png)

![Kurva Kalibrasi LDPL Antena 2](../charts/ldpl-1d/02_ldpl_3d_antena2_kurva_kalibrasi.png)

![Kurva Kalibrasi LDPL Antena 3](../charts/ldpl-1d/03_ldpl_3d_antena3_kurva_kalibrasi.png)

---

## 2. Lanskap Eksplorasi `2.065` Kombinasi & Perbandingan Kalibrasi `RAW` vs. `TM20`

![Sebaran Kombinasi Titik Kalibrasi LDPL](../charts/ldpl-1d/04_ldpl_3d_perbandingan_kombinasi_titik.png)

![Perbandingan Kalibrasi LDPL Tanpa dan Dengan Pre-Processing TM20](../charts/ldpl-1d/06_ldpl_3d_perbandingan_raw_vs_tm20.png)

1. **Konvergensi subset pemenang `TM20_POINT_OLS` vs. `RAW_POOLED_OLS`**: Meskipun seluruh `2.065` kombinasi ($k \ge 3$) diranking ulang secara independen dengan pra-pemrosesan *truncated mean* 20% sesuai Bab III Subbab 3.3.3, himpunan titik **Kalibrasi Terbaik ($\text{df} \ge 2$)** pada `TM20_POINT_OLS` konvergen persis ke subset yang sama dengan `RAW_POOLED_OLS` (`A1`: `1,25; 2,50; 3,25; 3,50 m`; `A2`: `1,00; 2,00; 2,50; 2,75 m`; `A3`: `1,00; 1,50; 2,00; 2,50 m`).
2. **Dampak fisika *truncated mean* 20% pada `Kalibrasi Penuh`**: Pada `A2` penuh (`6` titik), titik jauh `3,00 m` hanya menyisakan `84` bacaan tersensor di lantai derau (`-76,78 dBm` mentah vs. `-76,32 dBm` `TM20`) sehingga regresi berbobot sama antar-jarak (`TM20_POINT_OLS`) memberi bobot setara kepada titik ujung terpencil dan menekan eksponen `A2` dari `n₂ = 1,306` menjadi `1,021`. Pada `A3` penuh (`6` titik), pantulan logam konstruktif `3,00–3,50 m` tetap mematahkan gradien logaritmik meski sudah dirata-rata pangkas (`n₃ = 0,386`, `R²_smp = 0,1194`).
3. **Kesetaraan pada `Kalibrasi Terbaik`**: Begitu zona gangguan lokal dipisahkan, kurva `Kalibrasi Terbaik RAW` dan `Kalibrasi Terbaik TM20` nyaris berimpit pada ketiga antena (`Δn = 0,012–0,094`, `ΔR²_smp ≤ 0,0047`), menandakan distribusi RSSI di titik-titik kalibrasi bersih sudah mendekati simetris.

---

## 3. Audit Sensitivitas Jarak Miring $d_{3\text{D}}$ vs. Jarak Datar $d_{xy}$ & Perbandingan Ruang Bebas ($n = 2{,}0$, $\gamma = 4{,}0$)

Tabel berikut membuktikan bahwa pengabaian elevasi $\Delta h = 1{,}20\text{--}1{,}25\text{ m}$ menekan eksponen $n_i$ secara sistematis baik pada kalibrasi tanpa *pre-processing* maupun kalibrasi `TM20`:

| Antena & Model Kalibrasi (`RAW` vs. `TM20`) | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ ($d_{3\text{D}}$) | $n_i$ ($d_{xy}$) | $R^2_{\text{smp}}$ ($d_{xy}$) | Pergeseran $n_i$ ($d_{xy}$ vs. $d_{3\text{D}}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `A1` **Kalibrasi Penuh** (`RAW` / `TM20`) | `0,767` / `0,823` | `0,4173` / `0,4126` | `0,539` / `0,580` | `0,4414` / `0,4355` | `-29,75%` / `-29,53%` |
| `A1` **Kalibrasi Terbaik** (`RAW` / `TM20`) | **`1,113`** / **`1,093`** | `0,7610` / `0,7563` | `0,780` / `0,785` | `0,7610` / `0,7569` | `-29,91%` / `-28,15%` |
| `A2` **Kalibrasi Penuh** (`RAW` / `TM20`) | `1,306` / `1,021` | `0,6019` / `0,5667` | `0,826` / `0,686` | `0,6193` / `0,5959` | `-36,79%` / `-32,82%` |
| `A2` **Kalibrasi Terbaik** (`RAW` / `TM20`) | **`1,410`** / **`1,316`** | `0,7018` / `0,6974` | `0,858` / `0,820` | `0,7084` / `0,7064` | `-39,15%` / `-37,65%` |
| `A3` **Kalibrasi Penuh** (`RAW` / `TM20`) | `0,397` / `0,386` | `0,1265` / `0,1194` | `0,328` / `0,325` | `0,1800` / `0,1740` | `-17,40%` / `-15,84%` |
| `A3` **Kalibrasi Terbaik** (`RAW` / `TM20`) | **`1,721`** / **`1,733`** | `0,8553` / `0,8549` | `1,054` / `1,074` | `0,8382` / `0,8376` | `-38,76%` / `-38,03%` |

Mengabaikan selisih elevasi $\Delta h = 1{,}20\text{--}1{,}25\text{ m}$ menekan eksponen $n_i$ sebesar **`-15,84%` hingga `-39,15%`** sehingga mengurangi kemiringan kurva pelemahan sinyal secara artifisial dibandingkan jarak rambat aktual 3D. Sebaliknya, pada grafik perbandingan model teoretis berikut, pelemahan sinyal empiris area *Pre-Machining* bermaterial logam ($n_i \approx 1{,}09\text{--}1{,}73$) lebih kecil dibandingkan ruang bebas **1-Arah ($n = 2{,}0$)** dan ***Backscatter* 2-Arah ($\gamma = 4{,}0$)** akibat efek *waveguide* permukaan logam.

![Kurva LDPL Empiris dan Model Ruang Bebas](../charts/ldpl-1d/05_ldpl_3d_vs_ruang_bebas_n2_gamma4.png)

---

## 4. Perbandingan Akurasi Estimasi Jarak Radial (Model Empiris Terkalibrasi vs. Ruang Bebas)

Untuk menjawab perbandingan akurasi estimasi jarak radial pada berbagai jarak aktual (`23` titik kalibrasi: `A1` `11` titik `1,00–3,50 m`, `A2` `6` titik `1,00–3,00 m`, `A3` `6` titik `1,00–3,50 m`), persamaan 3D-LDPL diinversi terhadap nilai RSSI `TM20` per jendela menggunakan $\hat{d}_{3\text{D}} = 10^{(\text{RSSI}_{0,i} - \text{RSSI}_i)/(10\,n_i)}$ dan proyeksi radial horizontal $\hat{d}_{xy} = \sqrt{\max(0, \hat{d}_{3\text{D}}^2 - \Delta h^2)}$:

| Model Kalibrasi / Teoretis | `MAE` $d_{xy}$ `A1` (`m`) | `MAE` $d_{xy}$ `A2` (`m`) | `MAE` $d_{xy}$ `A3` (`m`) | `MAE` $d_{xy}$ Total (`m`) | `RMSE` $d_{xy}$ Total (`m`) | `MAE` $d_{3\text{D}}$ Total (`m`) | *Clamp* (`/23`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `0,494` | `0,232` | `2,531` | `0,957` | `2,104` | `0,857` | `1/23` |
| **Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `0,430` | `0,301` | `2,471` | `0,929` | `2,033` | `0,829` | `1/23` |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** | **`0,317`** | `0,237` | `0,640` | **`0,380`** | **`0,632`** | **`0,332`** | **`0/23`** |
| **Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `0,323` | **`0,216`** | **`0,639`** | **`0,378`** | **`0,633`** | **`0,329`** | **`0/23`** |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `1,148` | `0,827` | `0,828` | `0,980` | `1,161` | `0,798` | `0/23` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `1,904` | `1,649` | `1,639` | `1,768` | `1,887` | `1,244` | `3/23` |

1. **Keunggulan Kalibrasi Terbaik atas Model Ruang Bebas**: Model **Kalibrasi Terbaik (`BEST_RAW` / `BEST_TM20`)** menghasilkan galat estimasi jarak radial terendah dengan `MAE` $d_{xy} = 0{,}380\text{ m}$ (`0,378 m` untuk `BEST_TM20`) dan `RMSE` $d_{xy} = 0{,}632\text{ m}$ (`0/23` *clamp*). Sebaliknya, model ruang bebas **1-Arah ($n = 2{,}0$)** dan ***Backscatter* 2-Arah ($\gamma = 4{,}0$)** menghasilkan galat jauh lebih besar (`MAE` $d_{xy} = 0{,}980\text{ m}$ dan `1,768 m`, serta `3/23` *clamp* pada $\gamma = 4{,}0$) karena memaksa kemiringan teoretis terlalu curam sehingga jarak estimasi selalu mengecil (*underestimate*) di lingkungan logam.
2. **Dampak anomali refleksi `A3` pada `Kalibrasi Penuh`**: Pada `Kalibrasi Penuh` (`ALL_RAW` / `ALL_TM20`), `MAE` $d_{xy}$ pada `A1` (`0,494 m` / `0,430 m`) dan `A2` (`0,232 m` / `0,301 m`) tergolong rendah, tetapi lonjakan pantulan konstruktif `A3` di `3,00–3,50 m` ($n_3 = 0,397$) meledakkan `MAE` `A3` menjadi `2,531 m` (`RMSE` total `2,104 m`), menegaskan pentingnya pemisahan zona refleksi lokal melalui `Kalibrasi Terbaik`.

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 1: Timeline Kronologis Kalibrasi Antena](01-calibration-rssi-timelines.md) | Lanjut ke: [Bagian 3: Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md)
