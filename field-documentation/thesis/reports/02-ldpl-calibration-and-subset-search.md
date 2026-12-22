# Bagian 2: Kalibrasi 3D-LDPL Seluruh Titik, Pencarian `2.065` Kombinasi, dan Kalibrasi Terbaik

Bagian ini menyajikan kalibrasi **3D-LDPL** kanonis ($\text{RSSI}(d_{3\text{D}}) = \text{RSSI}_{0,i} - 10\,n_i\log_{10}(d_{3\text{D}})$, dengan $d_0 = 1{,}00\text{ m}$ dan $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$) dalam tiga tahap berurutan. Tahap pertama memakai seluruh titik kalibrasi untuk membandingkan jalur **tanpa *pre-processing*** (`RAW_POOLED_OLS`) dan jalur ***truncated mean* 20%** (`TM20_POINT_OLS`, $\alpha = 0{,}20$; Iannizzotto dkk., 2022). Tahap kedua mengevaluasi seluruh **`2.065` kombinasi subset titik** ($k \ge 3$; `A1`: `1.981` dari `11` titik, `A2`: `42` dari `6` titik, `A3`: `42` dari `6` titik) untuk kedua metode pada [`02_ldpl_combination_search_all.csv`](../results/02_ldpl_combination_search_all.csv). Tahap ketiga menjalankan kalibrasi pada himpunan titik terbaik dan merangkum parameternya pada [`03_ldpl_selected_models_and_dxy_audit.csv`](../results/03_ldpl_selected_models_and_dxy_audit.csv).

---

## 1. Kalibrasi Penuh Seluruh Titik (`ALL_RAW` vs. `ALL_TM20`)

Kalibrasi penuh menggunakan seluruh titik yang tersedia pada setiap antena, yaitu `11` titik Antena 1, `6` titik Antena 2, dan `6` titik Antena 3. Setiap titik dinilai melalui dua jalur, yaitu regresi pada seluruh sampel RSSI mentah valid (`RAW_POOLED_OLS`) dan regresi pada nilai agregat *truncated mean* 20% per titik jarak (`TM20_POINT_OLS`). Tabel berikut merangkum parameter kedua jalur.

| Antena | Jalur Kalibrasi | $k$ | Titik $d_{xy}$ (`m`) | $\text{RSSI}_0$ (`dBm`) | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ | $R^2_{\text{titik}}$ | $\sigma_{\text{smp}}$ (`dB`) |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`A1`** | Tanpa *Pre-Proc* (`RAW`) | `11` | `1,00–3,50` (penuh) | `-74,83` | `0,767` | `0,4173` | `0,7299` | `1,00` |
| **`A1`** | Dengan *Pre-Proc* (`TM20`) | `11` | `1,00–3,50` (penuh) | `-74,68` | `0,823` | `0,4126` | `0,7048` | `1,01` |
| **`A2`** | Tanpa *Pre-Proc* (`RAW`) | `6` | `1,00–3,00` (penuh) | `-71,11` | `1,306` | `0,6019` | `0,8764` | `1,06` |
| **`A2`** | Dengan *Pre-Proc* (`TM20`) | `6` | `1,00–3,00` (penuh) | `-71,94` | `1,021` | `0,5667` | `0,8346` | `1,11` |
| **`A3`** | Tanpa *Pre-Proc* (`RAW`) | `6` | `1,00–3,50` (penuh) | `-72,49` | `0,397` | `0,1265` | `0,1221` | `1,39` |
| **`A3`** | Dengan *Pre-Proc* (`TM20`) | `6` | `1,00–3,50` (penuh) | `-72,66` | `0,386` | `0,1194` | `0,1235` | `1,40` |

Kalibrasi penuh belum mampu merepresentasikan pelemahan sinyal secara konsisten. Pada Antena 3, kedua jalur menghasilkan eksponen di bawah `0,5`, yaitu `0,397` dan `0,386`, dengan $R^2_{\text{smp}}$ hanya `0,1265` dan `0,1194`. Nilai rata-rata RSSI pada antena tersebut menurun hingga `2,50 m`, tetapi kembali menguat pada `3,00` dan `3,50 m` akibat pantulan konstruktif dari struktur logam di sekitar ujung jangkauan. Pada Antena 1, eksponen `0,767` dan `0,823` masih positif tetapi jauh di bawah nilai ruang bebas, sedangkan $R^2_{\text{smp}}$ `0,4173` dan `0,4126` menunjukkan bahwa keragaman RSSI di dalam setiap *window* belum dijelaskan oleh tren jarak. Pada Antena 2, titik `3,00 m` hanya menghasilkan `84` sampel dengan simpangan baku `2,50 dB`, dengan nilai rata-rata mentah `-76,78 dBm` dan nilai `TM20` `-76,32 dBm`, sehingga nilai agregat titik ujung tersebut sangat memengaruhi regresi dan menurunkan eksponen jalur `TM20` dari `1,306` menjadi `1,021`.

Kurva kalibrasi penuh pada kedua jalur untuk ketiga antena ditunjukkan pada gambar berikut. Setiap panel memuat sebaran sampel RSSI mentah, titik agregat *truncated mean*, serta dua kurva hasil regresi sehingga selisih kemiringan antarantena dan pembalikan arah kurva pada Antena 3 dapat diperiksa secara visual.

![Kurva Kalibrasi Penuh 3D-LDPL per Antena pada Kedua Jalur Kalibrasi](../charts/ldpl-1d/07_ldpl_3d_kalibrasi_penuh_per_antena.png)

Perbedaan antara $R^2_{\text{smp}}$ dan $R^2_{\text{titik}}$ perlu dinyatakan secara eksplisit. Nilai $R^2_{\text{smp}}$ menyatakan proporsi varians RSSI yang dijelaskan model pada seluruh sampel individual sehingga tertekan oleh keragaman di dalam setiap *window*, sedangkan $R^2_{\text{titik}}$ menyatakan proporsi varians yang dijelaskan pada nilai agregat setiap titik jarak. Kedua nilai tersebut tidak saling menggantikan, karena yang pertama menilai kemampuan model menjelaskan sebaran pengukuran dan yang kedua menilai kemampuan model mengikuti tren jarak. Pemeringkatan kombinasi titik pada Subbagian 2 menggunakan $R^2_{\text{smp}}$ sebagai kriteria utama pada tingkat sampel, sedangkan $R^2_{\text{titik}}$ dilaporkan untuk menunjukkan kualitas kecocokan terhadap nilai agregat titik.

Kegagalan kalibrasi penuh pada Antena 3 dan tertekannya $R^2_{\text{smp}}$ pada Antena 1 dan Antena 2 menunjukkan bahwa seluruh titik tidak membentuk satu tren pelemahan yang konsisten. Pemilihan titik secara manual tidak dapat dipertanggungjawabkan karena setiap peneliti dapat memilih himpunan yang berbeda. Subbagian 2 mengevaluasi seluruh kombinasi subset titik secara sistematis untuk menetapkan himpunan yang menghasilkan kualitas regresi terbaik tanpa melibatkan data uji.

---

## 2. Pencarian `2.065` Kombinasi Titik

Pemeringkatan `2.065` subset dijalankan terpisah untuk `RAW_POOLED_OLS` maupun `TM20_POINT_OLS` hanya pada metrik regresi 1D tanpa menggunakan data `U01–U09` guna mencegah *data leakage* (Kapoor dan Narayanan, 2023; Schyga dkk., 2022; Li dkk., 2026). Sesuai prinsip OLS dua parameter ($\text{df} = k - 2 \ge 2$; Illowsky dan Dean, 2023), pelemahan sinyal positif ($n_i > 0$; Pereira, 2025), serta evaluasi kualitas regresi (Chicco dkk., 2021), setiap kombinasi dinilai dua kali, yaitu pada jalur sampel mentah dan pada jalur nilai agregat *truncated mean* per titik jarak.

Kombinasi hanya diterima apabila menghasilkan eksponen pelemahan positif dan menyisakan derajat kebebasan residual sekurang-kurangnya dua. Di antara kombinasi yang memenuhi kedua syarat tersebut, peringkat tertinggi diberikan kepada kombinasi dengan $R^2_{\text{smp}}$ terbesar dan simpangan baku residual terkecil, sehingga kualitas kecocokan dinilai pada tingkat sampel dan bukan hanya pada tingkat rata-rata titik.

Hasil pemeringkatan menunjukkan konvergensi yang kuat. Kombinasi terbaik pada jalur sampel mentah dan kombinasi terbaik pada jalur agregat *truncated mean* menghasilkan himpunan titik yang identik untuk ketiga antena, yaitu `A1`: `1,25; 2,50; 3,25; 3,50 m`; `A2`: `1,00; 2,00; 2,50; 2,75 m`; dan `A3`: `1,00; 1,50; 2,00; 2,50 m`. Konvergensi tersebut menunjukkan bahwa pemilihan titik tidak ditentukan oleh cara agregasi sampel, melainkan oleh letak titik yang memang menyusun tren pelemahan sinyal secara konsisten. Sebaran nilai kriteria pada seluruh `2.065` kombinasi beserta posisi kombinasi terpilih ditunjukkan pada gambar berikut.

![Sebaran Kombinasi Titik Kalibrasi LDPL](../charts/ldpl-1d/04_ldpl_3d_perbandingan_kombinasi_titik.png)

Kombinasi yang terpilih pada Antena 3 secara khusus membuang dua titik terjauh, yaitu `3,00` dan `3,50 m`. Pembuangan tersebut diperlukan karena kedua titik tersebut menunjukkan penguatan kembali sinyal akibat pantulan konstruktif sebagaimana dilaporkan pada Subbagian 1, sehingga keberadaannya memaksa kurva regresi berbalik arah dan menurunkan eksponen pelemahan menjadi `0,397`. Setelah kedua titik tersebut dikeluarkan, eksponen Antena 3 meningkat menjadi `1,721` dan $R^2_{\text{titik}}$ meningkat dari `0,1221` menjadi `0,9659`. Perbaikan tersebut bukan bentuk penghapusan data yang tidak beralasan, karena kriteria penerimaan kombinasi diterapkan seragam pada seluruh kombinasi dan tidak menggunakan pengetahuan mengenai hasil evaluasi posisi.

---

## 3. Kalibrasi Terbaik (`BEST_RAW` vs. `BEST_TM20`)

Kalibrasi pada himpunan titik terpilih menghasilkan parameter perambatan yang konsisten pada ketiga antena. Tabel berikut merangkum parameter kalibrasi terbaik pada jalur sampel mentah dan jalur agregat *truncated mean*.

| Antena | Jalur Kalibrasi | $k$ | Titik $d_{xy}$ Terpilih (`m`) | $\text{RSSI}_0$ (`dBm`) | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ | $R^2_{\text{titik}}$ | $\sigma_{\text{smp}}$ (`dB`) |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`A1`** | Tanpa *Pre-Proc* (`RAW`) | `4` | `1,25; 2,50; 3,25; 3,50` | `-73,48` | `1,113` | `0,7610` | `0,9946` | `0,81` |
| **`A1`** | Dengan *Pre-Proc* (`TM20`) | `4` | `1,25; 2,50; 3,25; 3,50` | `-73,45` | `1,093` | `0,7563` | `0,9892` | `0,82` |
| **`A2`** | Tanpa *Pre-Proc* (`RAW`) | `4` | `1,00; 2,00; 2,50; 2,75` | `-70,73` | `1,410` | `0,7018` | `0,9820` | `0,98` |
| **`A2`** | Dengan *Pre-Proc* (`TM20`) | `4` | `1,00; 2,00; 2,50; 2,75` | `-70,99` | `1,316` | `0,6974` | `0,9751` | `0,99` |
| **`A3`** | Tanpa *Pre-Proc* (`RAW`) | `4` | `1,00; 1,50; 2,00; 2,50` | `-68,82` | `1,721` | `0,8553` | `0,9659` | `0,67` |
| **`A3`** | Dengan *Pre-Proc* (`TM20`) | `4` | `1,00; 1,50; 2,00; 2,50` | `-68,82` | `1,733` | `0,8549` | `0,9674` | `0,67` |

Pada jalur sampel mentah, Antena 1 menghasilkan $n_1 = 1{,}1134$ dengan $R^2_{\text{titik}} = 0{,}9946$, Antena 2 menghasilkan $n_2 = 1{,}4101$ dengan $R^2_{\text{titik}} = 0{,}9820$, dan Antena 3 menghasilkan $n_3 = 1{,}7208$ dengan $R^2_{\text{titik}} = 0{,}9659$. Dalam bentuk persamaan matematis eksplisit lengkap dengan variabel acak *shadowing* Gaussian $X_{\sigma_i} \sim \mathcal{N}(0,\, \sigma_i^2)$ berbasis simpangan baku residual tingkat sampel $\sigma_{\text{smp}}$, ketiga model kalibrasi terbaik jalur sampel mentah dinyatakan sebagai berikut:

$$P_{r,1}(d_{3\text{D}}) = -73{,}4807 - 10(1{,}1134)\log_{10}(d_{3\text{D}}) + X_{\sigma_1}, \quad X_{\sigma_1} \sim \mathcal{N}(0,\; 0{,}8146^2)\text{ dB}$$

$$P_{r,2}(d_{3\text{D}}) = -70{,}7273 - 10(1{,}4101)\log_{10}(d_{3\text{D}}) + X_{\sigma_2}, \quad X_{\sigma_2} \sim \mathcal{N}(0,\; 0{,}9831^2)\text{ dB}$$

$$P_{r,3}(d_{3\text{D}}) = -68{,}8215 - 10(1{,}7208)\log_{10}(d_{3\text{D}}) + X_{\sigma_3}, \quad X_{\sigma_3} \sim \mathcal{N}(0,\; 0{,}6663^2)\text{ dB}$$

Jalur agregat *truncated mean* menghasilkan nilai yang hampir setara, yaitu $n_1 = 1{,}0929$, $n_2 = 1{,}3158$, dan $n_3 = 1{,}7326$. Seluruh eksponen berada pada kisaran `1,09` hingga `1,73`, yaitu lebih kecil daripada nilai ruang bebas satu arah $n = 2{,}0$ dan jauh lebih kecil daripada nilai *backscatter* dua arah $\gamma = 4{,}0$. Eksponen di bawah nilai ruang bebas tersebut konsisten dengan pengaruh permukaan logam yang memandu sebagian energi di sepanjang lantai dan permukaan *part*, sehingga penurunan kuat sinyal terhadap jarak menjadi lebih landai daripada perambatan di ruang terbuka.

Perbandingan antara jalur tanpa *pre-processing* dan jalur dengan agregasi *truncated mean* menunjukkan bahwa pemangkasan ekor distribusi tidak mengubah kesimpulan secara mendasar. Pada Antena 1, selisih eksponen antara kedua jalur hanya `0,0205`, sedangkan pada Antena 3 selisih tersebut `0,0118`. Perbedaan yang lebih besar muncul pada Antena 2, yaitu `1,410` berbanding `1,316`, karena titik `3,00 m` yang hanya memiliki `84` sampel dengan simpangan baku `2,50 dB` telah dikeluarkan dari himpunan terpilih sehingga perbedaan yang tersisa berasal dari cara pembobotan sampel pada titik lain. Selisih $R^2_{\text{smp}}$ antara kedua jalur tidak lebih dari `0,0047`. Perbandingan kurva kalibrasi antara jalur sampel mentah dan jalur agregat *truncated mean* pada himpunan titik terpilih ditunjukkan pada gambar berikut.

![Perbandingan Kalibrasi LDPL Tanpa dan Dengan Pre-Processing TM20](../charts/ldpl-1d/06_ldpl_3d_perbandingan_raw_vs_tm20.png)

Kemiripan kedua kurva menunjukkan bahwa pada titik-titik kalibrasi terpilih distribusi RSSI sudah mendekati simetris, sehingga pemangkasan ekor distribusi tidak lagi mengubah kemiringan kurva secara berarti. Kondisi tersebut berbeda dari kalibrasi penuh yang masih memuat titik dengan sebaran ekstrem. Dengan demikian, pemilihan antara kedua jalur kalibrasi pada tahap ini tidak lagi dipengaruhi oleh kualitas regresi, melainkan oleh pertimbangan struktur data dan kestabilan parameter, yang dibahas lebih lanjut pada [`05-selected-model-and-system-integration.md`](05-selected-model-and-system-integration.md).

---

## 4. Kurva Model LDPL Terpilih per Antena

Kurva kalibrasi penuh dan kurva kalibrasi terbaik pada kedua jalur ditunjukkan untuk setiap antena pada gambar berikut. Ketiga grafik memperlihatkan sebaran sampel mentah, titik agregat *truncated mean*, serta empat kurva model sehingga model yang akan digunakan pada setiap antena dapat dibandingkan langsung dengan kurva kalibrasi penuh. Dua kurva terbaik pada setiap panel merupakan enam model terpilih yang parameternya dirangkum pada Subbagian 3.

![Kurva Kalibrasi LDPL Antena 1](../charts/ldpl-1d/01_ldpl_3d_antena1_kurva_kalibrasi.png)

![Kurva Kalibrasi LDPL Antena 2](../charts/ldpl-1d/02_ldpl_3d_antena2_kurva_kalibrasi.png)

![Kurva Kalibrasi LDPL Antena 3](../charts/ldpl-1d/03_ldpl_3d_antena3_kurva_kalibrasi.png)

---

## 5. Audit Jarak Miring versus Jarak Datar dan Perbandingan Ruang Bebas

Tabel berikut membuktikan bahwa pengabaian elevasi $\Delta h = 1{,}20\text{–}1{,}25\text{ m}$ menekan eksponen $n_i$ secara sistematis baik pada kalibrasi tanpa *pre-processing* maupun kalibrasi `TM20`.

| Antena & Model Kalibrasi (`RAW` vs `TM20`) | $n_i$ ($d_{3\text{D}}$) | $R^2_{\text{smp}}$ ($d_{3\text{D}}$) | $n_i$ ($d_{xy}$) | $R^2_{\text{smp}}$ ($d_{xy}$) | Pergeseran $n_i$ ($d_{xy}$ vs $d_{3\text{D}}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `A1` **Kalibrasi Penuh** (`RAW` / `TM20`) | `0,767` / `0,823` | `0,4173` / `0,4126` | `0,539` / `0,580` | `0,4414` / `0,4355` | `-29,75%` / `-29,53%` |
| `A1` **Kalibrasi Terbaik** (`RAW` / `TM20`) | **`1,113`** / **`1,093`** | `0,7610` / `0,7563` | `0,780` / `0,785` | `0,7610` / `0,7569` | `-29,91%` / `-28,15%` |
| `A2` **Kalibrasi Penuh** (`RAW` / `TM20`) | `1,306` / `1,021` | `0,6019` / `0,5667` | `0,826` / `0,686` | `0,6193` / `0,5959` | `-36,79%` / `-32,82%` |
| `A2` **Kalibrasi Terbaik** (`RAW` / `TM20`) | **`1,410`** / **`1,316`** | `0,7018` / `0,6974` | `0,858` / `0,820` | `0,7084` / `0,7064` | `-39,15%` / `-37,65%` |
| `A3` **Kalibrasi Penuh** (`RAW` / `TM20`) | `0,397` / `0,386` | `0,1265` / `0,1194` | `0,328` / `0,325` | `0,1800` / `0,1740` | `-17,40%` / `-15,84%` |
| `A3` **Kalibrasi Terbaik** (`RAW` / `TM20`) | **`1,721`** / **`1,733`** | `0,8553` / `0,8549` | `1,054` / `1,074` | `0,8382` / `0,8376` | `-38,76%` / `-38,03%` |

Mengabaikan selisih elevasi $\Delta h = 1{,}20\text{–}1{,}25\text{ m}$ menurunkan eksponen $n_i$ sebesar `15,84%` hingga `39,15%` sehingga mengurangi kemiringan kurva pelemahan sinyal secara artifisial dibandingkan jarak rambat aktual 3D. Sebaliknya, pada grafik perbandingan model teoretis berikut, pelemahan sinyal empiris area *Pre-Machining* bermaterial logam ($n_i \approx 1{,}09\text{–}1{,}73$) lebih kecil dibandingkan ruang bebas **1-Arah ($n = 2{,}0$)** dan ***Backscatter* 2-Arah ($\gamma = 4{,}0$)** akibat efek *waveguide* permukaan logam.

![Kurva LDPL Empiris dan Model Ruang Bebas](../charts/ldpl-1d/05_ldpl_3d_vs_ruang_bebas_n2_gamma4.png)

Sebagai pelengkap perbandingan kurva ruang bebas berjangkar $\text{RSSI}_{0,i}$ di atas, kurva daya terima teoretis absolut dari persamaan transmisi Friis *backscatter* dua arah ($P_r \propto 1/d^4$, kemiringan $-40{,}0\text{ dB}$ per kelipatan 10 kali jarak; Zhang dkk., 2022, Sec. 4.1.1, Eq. 5-6) dihitung langsung menggunakan parameter perangkat keras aktual ($P_t = +30{,}0\text{ dBm}$, $G_R = 5{,}0\text{ dBi}$, $f = 921{,}25\text{ MHz}$, $\lambda = 0{,}3254\text{ m}$, serta *polarization loss* RHCP-linier dua arah $-6{,}0\text{ dB}$; Rubio dan Bolduc, 2026, Sec. 2.1). Perbandingan kurva Friis ideal ($\tau = 1{,}0$, $G_T = 0\text{ dBi}$) dan *sensitivity band* *tag* pada permukaan logam ($G_T \in [-6;\, 0]\text{ dBi}$, $\tau \in [0{,}05;\, 0{,}25]$, serta *cable loss* koaksial dua arah) terhadap kurva empiris `Kalibrasi Terbaik (RAW)` ditunjukkan pada gambar berikut.

![Kurva Teoretis Friis Backscatter Dua Arah terhadap Model Empiris 3D-LDPL](../charts/ldpl-1d/08_ldpl_3d_vs_friis_two_way_backscatter.png)

Grafik Friis dua arah tersebut memperlihatkan 2 perbedaan fisika utama terhadap data lapangan. Pertama, pada rentang jarak kalibrasi terukur ($d_{3\text{D}} \in [1{,}60;\, 3{,}72]\text{ m}$), tingkat daya absolut terukur berada lebih rendah sekitar `26` hingga `38 dB` dibandingkan batas ideal tanpa rugi (`9` hingga `21 dB` di bawah kurva Friis nominal *tag* logam) akibat pergeseran *impedance matching* $\tau(\varepsilon_{\text{eff}})$ dan penurunan *gain* $G_T(\varepsilon_{\text{eff}})$ saat *tag* menempel di atas logam (Zhang dkk., 2022, Sec. 5.1.1) ditambah *cable loss* koaksial. Kedua, laju penurunan RSSI terukur terhadap jarak (`-11,1` hingga `-17,2 dB` per kelipatan 10 kali jarak) jauh lebih landai daripada penurunan teoretis $1/d^4$ (`-40,0 dB` per kelipatan 10 kali jarak) karena pantulan *multipath* dari permukaan baja mempertahankan energi sinyal pada jarak lebih jauh.

---

## 6. Akurasi Estimasi Jarak Radial

Perbandingan akurasi estimasi jarak radial dilakukan pada `23` titik kalibrasi, yaitu `A1` `11` titik `1,00–3,50 m`, `A2` `6` titik `1,00–3,00 m`, dan `A3` `6` titik `1,00–3,50 m`. Persamaan 3D-LDPL diinversi terhadap nilai RSSI `TM20` per *window* menggunakan $\hat{d}_{3\text{D}} = 10^{(\text{RSSI}_{0,i} - \text{RSSI}_i)/(10\,n_i)}$ dan proyeksi radial horizontal $\hat{d}_{xy} = \sqrt{\max(0, \hat{d}_{3\text{D}}^2 - \Delta h^2)}$.

| Model Kalibrasi / Teoretis | `MAE` $d_{xy}$ `A1` (`m`) | `MAE` $d_{xy}$ `A2` (`m`) | `MAE` $d_{xy}$ `A3` (`m`) | `MAE` $d_{xy}$ Total (`m`) | `RMSE` $d_{xy}$ Total (`m`) | `MAE` $d_{3\text{D}}$ Total (`m`) | *Clamping* (`/23`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `0,494` | `0,232` | `2,531` | `0,957` | `2,104` | `0,857` | `1/23` |
| **Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `0,430` | `0,301` | `2,471` | `0,929` | `2,033` | `0,829` | `1/23` |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** | **`0,317`** | `0,237` | `0,640` | **`0,380`** | **`0,632`** | **`0,332`** | **`0/23`** |
| **Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `0,323` | **`0,216`** | **`0,639`** | **`0,378`** | **`0,633`** | **`0,329`** | **`0/23`** |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `1,148` | `0,827` | `0,828` | `0,980` | `1,161` | `0,798` | `0/23` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `1,904` | `1,649` | `1,639` | `1,768` | `1,887` | `1,244` | `3/23` |

Model **Kalibrasi Terbaik (`BEST_RAW` / `BEST_TM20`)** menghasilkan galat estimasi jarak radial terendah dengan `MAE` $d_{xy} = 0{,}380\text{ m}$ (`0,378 m` untuk `BEST_TM20`) dan `RMSE` $d_{xy} = 0{,}632\text{ m}$ (`0/23` *clamping*). Sebaliknya, model ruang bebas **1-Arah ($n = 2{,}0$)** dan ***Backscatter* 2-Arah ($\gamma = 4{,}0$)** menghasilkan galat jauh lebih besar (`MAE` $d_{xy} = 0{,}980\text{ m}$ dan `1,768 m`, serta `3/23` *clamping* pada $\gamma = 4{,}0$) karena memaksa kemiringan teoretis terlalu curam sehingga jarak estimasi selalu mengecil di lingkungan logam.

Pada `Kalibrasi Penuh` (`ALL_RAW` / `ALL_TM20`), `MAE` $d_{xy}$ pada `A1` (`0,494 m` / `0,430 m`) dan `A2` (`0,232 m` / `0,301 m`) tergolong rendah, tetapi lonjakan pantulan konstruktif `A3` di `3,00–3,50 m` ($n_3 = 0,397$) membuat `MAE` `A3` menjadi `2,531 m` (`RMSE` total `2,104 m`). Kondisi tersebut menegaskan pentingnya pemisahan zona refleksi lokal melalui `Kalibrasi Terbaik`.

---

Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 1: Timeline Kronologis Kalibrasi Antena](01-calibration-rssi-timelines.md) | Lanjut ke: [Bagian 3: Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md)
