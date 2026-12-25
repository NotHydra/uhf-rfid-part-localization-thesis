# Bagian 2: Pemodelan Teoretis Friis, Kalibrasi 3D-LDPL Seluruh Titik, Pencarian `2.065` Kombinasi, dan Kalibrasi Terbaik

Bagian ini menyajikan penurunan model teoretis **Friis *Backscatter* Dua Arah ($1/d^4$, Tag Logam)** berbasis spesifikasi perangkat keras aktual diikuti kalibrasi empiris **3D-LDPL** kanonis ($\text{RSSI}(d_{3\text{D}}) = \text{RSSI}_{0,i} - 10\,n_i\log_{10}(d_{3\text{D}})$, dengan $d_0 = 1{,}00\text{ m}$ dan $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$) berbasis regresi *Ordinary Least Squares* pada seluruh sampel RSSI mentah valid (`RAW_POOLED_OLS`). Evaluasi mencakup seluruh **`2.065` kombinasi subset titik** ($k \ge 3$; `A1`: `1.981` dari `11` titik, `A2`: `42` dari `6` titik, `A3`: `42` dari `6` titik) pada [`02_ldpl_combination_search_all.csv`](../results/02_ldpl_combination_search_all.csv), audit jarak miring terhadap jarak datar pada [`03_ldpl_selected_models_and_dxy_audit.csv`](../results/03_ldpl_selected_models_and_dxy_audit.csv), serta perbandingan persamaan dan akurasi estimasi jarak radial ketiga model utama.

---

## 1. Model Teoretis Friis *Backscatter* Dua Arah ($1/d^4$, Tag Logam)

Sebagai *baseline* fisika ruang bebas bagi sistem UHF RFID pasif monostatik, daya terima teoretis absolut diturunkan dari persamaan transmisi Friis *backscatter* dua arah ($\mathrm{RSSI} \propto 1/d^4$, kemiringan `-40,0 dB` per kelipatan 10 kali jarak; Khan dkk., 2024, Sec. 3.1, p. 3, Eq. 1) yang dikonversi ke skala dBm menggunakan parameter perangkat keras aktual Setup v2 dan *tag* logam. Tabel berikut merinci seluruh komponen *link budget* pada jarak acuan $d_0 = 1{,}00\text{ m}$.

| Komponen *Link Budget* | Nilai | Keterangan dan Rujukan |
| :--- | :---: | :--- |
| Daya pancar *reader* ($P_T$) | `+30,0000 dBm` | Daya keluaran `1.000 mW` (Chainway, 2026b) |
| *Gain* antena *reader* dua arah ($2 G_R$) | `+10,0000 dB` | Antena Ant-RC05 $G_R = 5{,}0\text{ dBi}$ (Chainway, 2020) |
| *Gain* nominal *tag* logam dua arah ($2 G_T$) | `-6,0000 dB` | Estimasi $G_T = -3{,}0\text{ dBi}$ di atas baja (Zhang dkk., 2022) |
| Rugi lintasan ruang bebas dua arah di $d_0 = 1{,}00\text{ m}$ | `-63,4707 dB` | $40\log_{10}(\lambda / (4\pi d_0))$, $f = 921{,}25\text{ MHz}$, $\lambda = 0{,}3254\text{ m}$ (Khan dkk., 2024) |
| Faktor rugi transmisi *backscatter* ($10\log_{10} L$) | `-8,2391 dB` | Nominal $L = 0{,}15$ *tag* anti-logam (Zhang dkk., 2022) |
| *Polarization loss* RHCP ke linier dua arah | `-6,0000 dB` | Rugi `-3,0 dB` per arah (Rubio dan Bolduc, 2026) |
| *Cable loss* koaksial dua arah *Port* 1 & 3 | `-3,0000 dB` | Kabel `5,00 m` (`-1,5 dB` satu arah) |
| *Cable loss* koaksial dua arah *Port* 2 | `-1,8000 dB` | Kabel `3,00 m` (`-0,9 dB` satu arah) |
| **Total daya acuan $P_{r,0}$ pada $d_0 = 1{,}00\text{ m}$ (*Port* 1 & 3)** | **`-46,7098 dBm`** | Persamaan teoretis $P_{r,i}(d_{3\text{D}}) = -46{,}7098 - 40{,}0000\log_{10}(d_{3\text{D}})$ |
| **Total daya acuan $P_{r,0}$ pada $d_0 = 1{,}00\text{ m}$ (*Port* 2)** | **`-45,5098 dBm`** | Persamaan teoretis $P_{r,2}(d_{3\text{D}}) = -45{,}5098 - 40{,}0000\log_{10}(d_{3\text{D}})$ |

Perbandingan langsung antara kurva teoretis Friis *backscatter* dua arah dan sebaran data RSSI lapangan pada masing-masing antena ditunjukkan pada gambar berikut.

![Kurva Model Teoretis Friis Backscatter Dua Arah per Antena](../charts/ldpl-1d/08_ldpl_3d_model_teoretis_friis_per_antena.png)

Aset modular per antena: [`friis_a1.png`](../charts/ldpl-1d/per-antenna/friis_a1.png) | [`friis_a2.png`](../charts/ldpl-1d/per-antenna/friis_a2.png) | [`friis_a3.png`](../charts/ldpl-1d/per-antenna/friis_a3.png).

Kurva teoretis tersebut berada `3,8` hingga `20,8 dB` di atas rata-rata pengukuran lapangan (`10,1–20,8 dB` pada `A1`, `10,8–19,9 dB` pada `A2`, dan `3,8–17,7 dB` pada `A3`) pada rentang $d_{3\text{D}} \in [1{,}56;\, 3{,}72]\text{ m}$ serta menurun jauh lebih curam (`-40,0 dB` per kelipatan 10 kali jarak) dibandingkan tren RSSI area kerja logam. Selisih sistematis ini memotivasi perlunya kalibrasi empiris 3D-LDPL mandiri per antena pada Subbagian 2 hingga 4.

---

## 2. Kalibrasi Penuh Seluruh Titik (`ALL_RAW`)

Kalibrasi penuh menggunakan seluruh titik yang tersedia pada setiap antena, yaitu `11` titik Antena 1, `6` titik Antena 2, dan `6` titik Antena 3 melalui regresi langsung pada seluruh sampel RSSI mentah valid (`RAW_POOLED_OLS`). Tabel berikut merangkum parameter kalibrasi penuh ketiga antena.

| Antena | $k$ | Titik $d_{xy}$ (`m`) | $\text{RSSI}_0$ (`dBm`) | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ | $R^2_{\text{titik}}$ | $\sigma_{\text{smp}}$ (`dB`) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`A1`** | `11` | `1,00–3,50` (penuh) | `-74,83` | `0,767` | `0,4173` | `0,7299` | `1,00` |
| **`A2`** | `6` | `1,00–3,00` (penuh) | `-71,11` | `1,306` | `0,6019` | `0,8764` | `1,06` |
| **`A3`** | `6` | `1,00–3,50` (penuh) | `-72,49` | `0,397` | `0,1265` | `0,1221` | `1,39` |

Kalibrasi penuh belum mampu merepresentasikan pelemahan sinyal secara konsisten. Pada Antena 3, eksponen jatuh di bawah `0,5`, yaitu `0,397`, dengan $R^2_{\text{smp}}$ hanya `0,1265` dan $R^2_{\text{titik}}$ `0,1221`. Nilai rata-rata RSSI pada antena tersebut menurun hingga `2,50 m`, tetapi kembali menguat pada `3,00` dan `3,50 m` akibat pantulan konstruktif dari struktur logam di sekitar ujung jangkauan. Pada Antena 1, eksponen `0,767` masih positif tetapi jauh di bawah nilai ruang bebas, sedangkan $R^2_{\text{smp}}$ `0,4173` menunjukkan bahwa keragaman RSSI di dalam setiap *window* belum dijelaskan oleh tren jarak. Pada Antena 2, titik `3,00 m` hanya menghasilkan `84` sampel dengan simpangan baku `2,50 dB` serta rata-rata mentah `-76,78 dBm`, sehingga variabilitas di tepi jangkauan tetap menekan kualitas kecocokan regresi.

Kurva kalibrasi penuh untuk ketiga antena ditunjukkan pada gambar berikut. Setiap panel memuat sebaran sampel RSSI mentah, rata-rata mentah per titik jarak, serta kurva hasil regresi sehingga selisih kemiringan antarantena dan pembalikan arah kurva pada Antena 3 dapat diperiksa secara visual.

![Kurva Kalibrasi Penuh 3D-LDPL per Antena](../charts/ldpl-1d/05_ldpl_3d_kalibrasi_penuh_per_antena.png)

Aset modular per antena: [`kalibrasi_penuh_a1.png`](../charts/ldpl-1d/per-antenna/kalibrasi_penuh_a1.png) | [`kalibrasi_penuh_a2.png`](../charts/ldpl-1d/per-antenna/kalibrasi_penuh_a2.png) | [`kalibrasi_penuh_a3.png`](../charts/ldpl-1d/per-antenna/kalibrasi_penuh_a3.png).

Perbedaan antara $R^2_{\text{smp}}$ dan $R^2_{\text{titik}}$ perlu dinyatakan secara eksplisit. Nilai $R^2_{\text{smp}}$ menyatakan proporsi varians RSSI yang dijelaskan model pada seluruh sampel individual sehingga tertekan oleh keragaman di dalam setiap *window*, sedangkan $R^2_{\text{titik}}$ menyatakan proporsi varians yang dijelaskan pada rata-rata setiap titik jarak. Pemeringkatan kombinasi titik pada Subbagian 3 menggunakan $R^2_{\text{smp}}$ sebagai kriteria utama pada tingkat sampel, sedangkan $R^2_{\text{titik}}$ dilaporkan untuk menunjukkan kualitas kecocokan terhadap tren rata-rata titik.

Kegagalan kalibrasi penuh pada Antena 3 dan tertekannya $R^2_{\text{smp}}$ pada Antena 1 dan Antena 2 menunjukkan bahwa seluruh titik tidak membentuk satu tren pelemahan yang konsisten. Pemilihan titik secara manual tidak dapat dipertanggungjawabkan karena setiap peneliti dapat memilih himpunan yang berbeda. Subbagian 3 mengevaluasi seluruh kombinasi subset titik secara sistematis untuk menetapkan himpunan yang menghasilkan kualitas regresi terbaik tanpa melibatkan data uji.

---

## 3. Pencarian `2.065` Kombinasi Titik

Pemeringkatan `2.065` subset dijalankan berbasis regresi sampel mentah (`RAW_POOLED_OLS`) hanya pada metrik regresi 1D tanpa menggunakan data `U01–U09` guna mencegah *data leakage* (Kapoor dan Narayanan, 2023; Schyga dkk., 2022; Li dkk., 2026). Sesuai prinsip OLS dua parameter ($\text{df} = k - 2 \ge 2$; Illowsky dan Dean, 2023), pelemahan sinyal positif ($n_i > 0$; Pereira, 2025), serta evaluasi kualitas regresi (Chicco dkk., 2021), kombinasi hanya diterima apabila menghasilkan eksponen pelemahan positif dan menyisakan derajat kebebasan residual sekurang-kurangnya dua. Di antara kombinasi yang memenuhi kedua syarat tersebut, peringkat tertinggi diberikan kepada kombinasi dengan $R^2_{\text{smp}}$ terbesar dan simpangan baku residual terkecil.

Hasil pemeringkatan menetapkan himpunan 4 titik terbaik pada masing-masing antena, yaitu `A1`: `1,25; 2,50; 3,25; 3,50 m`; `A2`: `1,00; 2,00; 2,50; 2,75 m`; dan `A3`: `1,00; 1,50; 2,00; 2,50 m`. Sebaran nilai kriteria pada seluruh `2.065` kombinasi beserta posisi kalibrasi penuh dan kombinasi terpilih ditunjukkan pada gambar berikut.

![Sebaran Kombinasi Titik Kalibrasi LDPL](../charts/ldpl-1d/04_ldpl_3d_perbandingan_kombinasi_titik.png)

Aset modular per antena: [`kombinasi_titik_a1.png`](../charts/ldpl-1d/per-antenna/kombinasi_titik_a1.png) | [`kombinasi_titik_a2.png`](../charts/ldpl-1d/per-antenna/kombinasi_titik_a2.png) | [`kombinasi_titik_a3.png`](../charts/ldpl-1d/per-antenna/kombinasi_titik_a3.png).

Kombinasi yang terpilih pada Antena 3 secara khusus mengeluarkan dua titik terjauh, yaitu `3,00` dan `3,50 m`. Pembuangan tersebut diperlukan karena kedua titik tersebut menunjukkan penguatan kembali sinyal akibat pantulan konstruktif sebagaimana dilaporkan pada Subbagian 2, sehingga keberadaannya memaksa kurva regresi berbalik arah dan menurunkan eksponen pelemahan menjadi `0,397`. Setelah kedua titik tersebut dikeluarkan, eksponen Antena 3 meningkat menjadi `1,721` dan $R^2_{\text{titik}}$ meningkat dari `0,1221` menjadi `0,9659`.

---

## 4. Kalibrasi Terbaik (`BEST_RAW`)

Kalibrasi pada himpunan titik terpilih menghasilkan parameter perambatan yang konsisten pada ketiga antena. Tabel berikut merangkum parameter kalibrasi terbaik.

| Antena | $k$ | Titik $d_{xy}$ Terpilih (`m`) | $\text{RSSI}_0$ (`dBm`) | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ | $R^2_{\text{titik}}$ | $\sigma_{\text{smp}}$ (`dB`) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`A1`** | `4` | `1,25; 2,50; 3,25; 3,50` | `-73,48` | `1,113` | `0,7610` | `0,9946` | `0,81` |
| **`A2`** | `4` | `1,00; 2,00; 2,50; 2,75` | `-70,73` | `1,410` | `0,7018` | `0,9820` | `0,98` |
| **`A3`** | `4` | `1,00; 1,50; 2,00; 2,50` | `-68,82` | `1,721` | `0,8553` | `0,9659` | `0,67` |

Antena 1 menghasilkan $n_1 = 1{,}1134$ dengan $R^2_{\text{titik}} = 0{,}9946$, Antena 2 menghasilkan $n_2 = 1{,}4101$ dengan $R^2_{\text{titik}} = 0{,}9820$, dan Antena 3 menghasilkan $n_3 = 1{,}7208$ dengan $R^2_{\text{titik}} = 0{,}9659$. Dalam bentuk persamaan matematis eksplisit lengkap dengan variabel acak *shadowing* Gaussian $X_{\sigma_i} \sim \mathcal{N}(0,\, \sigma_i^2)$ berbasis simpangan baku residual tingkat sampel $\sigma_{\text{smp}}$, ketiga model kalibrasi terbaik dinyatakan sebagai berikut:

$$P_{r,1}(d_{3\text{D}}) = -73{,}4807 - 10(1{,}1134)\log_{10}(d_{3\text{D}}) + X_{\sigma_1}, \quad X_{\sigma_1} \sim \mathcal{N}(0,\; 0{,}8146^2)\text{ dB}$$

$$P_{r,2}(d_{3\text{D}}) = -70{,}7273 - 10(1{,}4101)\log_{10}(d_{3\text{D}}) + X_{\sigma_2}, \quad X_{\sigma_2} \sim \mathcal{N}(0,\; 0{,}9831^2)\text{ dB}$$

$$P_{r,3}(d_{3\text{D}}) = -68{,}8215 - 10(1{,}7208)\log_{10}(d_{3\text{D}}) + X_{\sigma_3}, \quad X_{\sigma_3} \sim \mathcal{N}(0,\; 0{,}6663^2)\text{ dB}$$

Seluruh eksponen berada pada kisaran `1,113` hingga `1,721`, yaitu jauh lebih kecil daripada eksponen teoretis *backscatter* dua arah $n = 4{,}0$ ($1/d^4$) karena permukaan logam memandu sebagian energi di sepanjang lantai dan permukaan *part*. Kurva kalibrasi terbaik yang menyoroti keempat titik terpilih per antena ditunjukkan pada gambar berikut.

![Kurva Kalibrasi Terbaik 3D-LDPL per Antena](../charts/ldpl-1d/06_ldpl_3d_kalibrasi_terbaik_per_antena.png)

Aset modular per antena: [`kalibrasi_terbaik_a1.png`](../charts/ldpl-1d/per-antenna/kalibrasi_terbaik_a1.png) | [`kalibrasi_terbaik_a2.png`](../charts/ldpl-1d/per-antenna/kalibrasi_terbaik_a2.png) | [`kalibrasi_terbaik_a3.png`](../charts/ldpl-1d/per-antenna/kalibrasi_terbaik_a3.png).

---

## 5. Kurva Perbandingan Penuh versus Terbaik per Antena

Perbandingan rinci antara kurva kalibrasi penuh dan kalibrasi terbaik untuk masing-masing antena secara individual ditunjukkan pada ketiga gambar berikut.

![Kurva Kalibrasi LDPL Antena 1](../charts/ldpl-1d/01_ldpl_3d_antena1_kurva_kalibrasi.png)

![Kurva Kalibrasi LDPL Antena 2](../charts/ldpl-1d/02_ldpl_3d_antena2_kurva_kalibrasi.png)

![Kurva Kalibrasi LDPL Antena 3](../charts/ldpl-1d/03_ldpl_3d_antena3_kurva_kalibrasi.png)

---

## 6. Audit Jarak Miring versus Jarak Datar dan Perbandingan Tiga Model Utama

Tabel berikut membuktikan bahwa pengabaian elevasi $\Delta h = 1{,}20\text{–}1{,}25\text{ m}$ menekan eksponen $n_i$ secara sistematis sebesar `17,40%` hingga `39,15%` sehingga mengurangi kemiringan kurva pelemahan sinyal secara artifisial dibandingkan jarak rambat aktual 3D.

| Antena & Model Kalibrasi | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ ($d_{3\text{D}}$) | $n_i$ ($d_{xy}$) | $R^2_{\text{smp}}$ ($d_{xy}$) | Pergeseran $n_i$ ($d_{xy}$ vs $d_{3\text{D}}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `A1` **Kalibrasi Penuh** | `0,767` | `0,4173` | `0,539` | `0,4414` | `-29,75%` |
| `A1` **Kalibrasi Terbaik** | **`1,113`** | `0,7610` | `0,780` | `0,7610` | `-29,91%` |
| `A2` **Kalibrasi Penuh** | `1,306` | `0,6019` | `0,826` | `0,6193` | `-36,79%` |
| `A2` **Kalibrasi Terbaik** | **`1,410`** | `0,7018` | `0,858` | `0,7084` | `-39,15%` |
| `A3` **Kalibrasi Penuh** | `0,397` | `0,1265` | `0,328` | `0,1800` | `-17,40%` |
| `A3` **Kalibrasi Terbaik** | **`1,721`** | `0,8553` | `1,054` | `0,8382` | `-38,76%` |

Untuk membandingkan secara utuh model teoretis Friis *backscatter* dua arah ($1/d^4$, Tag Logam) yang telah dirinci pada Subbagian 1 bersama hasil kalibrasi empiris penuh pada Subbagian 2 dan kalibrasi terbaik pada Subbagian 4, persamaan matematis eksplisit ketiga model pada seluruh antena dirangkum pada tabel berikut.

| Model Propagasi 1D | Antena | Persamaan Model Propagasi ($d_0 = 1{,}00\text{ m}$) | Eksponen | $\sigma_{\text{smp}}$ / Keterangan |
| :--- | :---: | :--- | :---: | :--- |
| **Friis *Backscatter* 2-Arah (Tag Logam)** | `A1` | $P_{r,1}(d_{3\text{D}}) = -46{,}7098 - 40{,}0000\log_{10}(d_{3\text{D}})$ | `4,0000` | Teoretis deterministik (`5,00 m` kabel) |
| **Friis *Backscatter* 2-Arah (Tag Logam)** | `A2` | $P_{r,2}(d_{3\text{D}}) = -45{,}5098 - 40{,}0000\log_{10}(d_{3\text{D}})$ | `4,0000` | Teoretis deterministik (`3,00 m` kabel) |
| **Friis *Backscatter* 2-Arah (Tag Logam)** | `A3` | $P_{r,3}(d_{3\text{D}}) = -46{,}7098 - 40{,}0000\log_{10}(d_{3\text{D}})$ | `4,0000` | Teoretis deterministik (`5,00 m` kabel) |
| **Kalibrasi Penuh Empiris (`ALL_RAW`)** | `A1` | $P_{r,1}(d_{3\text{D}}) = -74{,}8277 - 10(0{,}7673)\log_{10}(d_{3\text{D}}) + X_{\sigma_1}$ | `0,7673` | $\sigma_1 = 1{,}0026\text{ dB}$ (`11` titik) |
| **Kalibrasi Penuh Empiris (`ALL_RAW`)** | `A2` | $P_{r,2}(d_{3\text{D}}) = -71{,}1114 - 10(1{,}3061)\log_{10}(d_{3\text{D}}) + X_{\sigma_2}$ | `1,3061` | $\sigma_2 = 1{,}0649\text{ dB}$ (`6` titik) |
| **Kalibrasi Penuh Empiris (`ALL_RAW`)** | `A3` | $P_{r,3}(d_{3\text{D}}) = -72{,}4949 - 10(0{,}3965)\log_{10}(d_{3\text{D}}) + X_{\sigma_3}$ | `0,3965` | $\sigma_3 = 1{,}3917\text{ dB}$ (`6` titik) |
| **Kalibrasi Terbaik Empiris (`BEST_RAW`)** | `A1` | $P_{r,1}(d_{3\text{D}}) = -73{,}4807 - 10(1{,}1134)\log_{10}(d_{3\text{D}}) + X_{\sigma_1}$ | `1,1134` | $\sigma_1 = 0{,}8146\text{ dB}$ (`4` titik) |
| **Kalibrasi Terbaik Empiris (`BEST_RAW`)** | `A2` | $P_{r,2}(d_{3\text{D}}) = -70{,}7273 - 10(1{,}4101)\log_{10}(d_{3\text{D}}) + X_{\sigma_2}$ | `1,4101` | $\sigma_2 = 0{,}9831\text{ dB}$ (`4` titik) |
| **Kalibrasi Terbaik Empiris (`BEST_RAW`)** | `A3` | $P_{r,3}(d_{3\text{D}}) = -68{,}8215 - 10(1{,}7208)\log_{10}(d_{3\text{D}}) + X_{\sigma_3}$ | `1,7208` | $\sigma_3 = 0{,}6663\text{ dB}$ (`4` titik) |

Perbandingan visual ketiga model utama pada rentang jarak kalibrasi terukur ($d_{3\text{D}} \in [1{,}56;\, 3{,}72]\text{ m}$) ditunjukkan pada gambar berikut.

![Perbandingan Kurva 3D-LDPL Empiris terhadap Model Teoretis Friis Backscatter Dua Arah](../charts/ldpl-1d/07_ldpl_3d_perbandingan_tiga_model_dan_friis.png)

Aset modular per antena: [`perbandingan_3_model_a1.png`](../charts/ldpl-1d/per-antenna/perbandingan_3_model_a1.png) | [`perbandingan_3_model_a2.png`](../charts/ldpl-1d/per-antenna/perbandingan_3_model_a2.png) | [`perbandingan_3_model_a3.png`](../charts/ldpl-1d/per-antenna/perbandingan_3_model_a3.png).

Grafik perbandingan tersebut memperlihatkan dua kesenjangan fisika utama antara teori ruang bebas dan area kerja logam. Pertama, tingkat daya terima empiris berada `3,8` hingga `20,8 dB` di bawah kurva teoretis Friis nominal *tag* logam akibat rugi *backscatter* aktual dan pergeseran *impedance matching* di atas struktur baja (Zhang dkk., 2022, Sec. 5.1.1). Kedua, laju penurunan RSSI empiris (`-11,1` hingga `-17,2 dB` per kelipatan 10 kali jarak) jauh lebih landai daripada penurunan teoretis $1/d^4$ (`-40,0 dB` per kelipatan 10 kali jarak) karena pantulan *multipath* dari permukaan baja memandu energi sinyal pada jarak lebih jauh.

---

## 7. Akurasi Estimasi Jarak Radial

Perbandingan akurasi estimasi jarak radial dilakukan pada `23` titik kalibrasi (`A1` `11` titik, `A2` `6` titik, `A3` `6` titik) dengan membalik persamaan propagasi terhadap nilai RSSI `TM20` per *window* menggunakan $\hat{d}_{3\text{D}} = 10^{(\text{RSSI}_{0,i} - \text{RSSI}_i)/(10\,n_i)}$ dan proyeksi horizontal $\hat{d}_{xy} = \sqrt{\max(0, \hat{d}_{3\text{D}}^2 - \Delta h^2)}$.

| Model Kalibrasi / Teoretis | `MAE` $d_{xy}$ `A1` (`m`) | `MAE` $d_{xy}$ `A2` (`m`) | `MAE` $d_{xy}$ `A3` (`m`) | `MAE` $d_{xy}$ Total (`m`) | `RMSE` $d_{xy}$ Total (`m`) | `MAE` $d_{3\text{D}}$ Total (`m`) | *Clamping* (`/23`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Friis *Backscatter* 2-Arah (`FRIIS_METAL_2WAY`)** | `3,680` | `3,489` | `2,477` | `3,317` | `3,406` | `3,100` | `0/23` |
| **Kalibrasi Penuh (`ALL_RAW`)** | `0,494` | `0,232` | `2,531` | `0,957` | `2,104` | `0,857` | `1/23` |
| **Kalibrasi Terbaik (`BEST_RAW`)** | **`0,317`** | **`0,237`** | **`0,640`** | **`0,380`** | **`0,632`** | **`0,332`** | **`0/23`** |

Model **Kalibrasi Terbaik (`BEST_RAW`)** menghasilkan galat estimasi jarak radial terendah dengan `MAE` $d_{xy} = 0{,}380\text{ m}$ dan `RMSE` $d_{xy} = 0{,}632\text{ m}$ (`0/23` *clamping*). Pada **Kalibrasi Penuh (`ALL_RAW`)**, pantulan konstruktif `A3` pada `3,00–3,50 m` ($n_3 = 0{,}397$) membuat `MAE` `A3` melonjak ke `2,531 m` (`RMSE` total `2,104 m`). Sebaliknya, model teoretis **Friis *Backscatter* 2-Arah** menghasilkan galat terbesar (`MAE` $d_{xy} = 3{,}317\text{ m}$, `RMSE` `3,406 m`) karena tingkat daya terima teoretis yang lebih tinggi daripada pengukuran nyata di lingkungan logam menyebabkan hasil inversi jarak selalu berlebih (*overestimation*).

---

Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 1: Timeline Kronologis Kalibrasi Antena](01-calibration-rssi-timelines.md) | Lanjut ke: [Bagian 3: Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md)
