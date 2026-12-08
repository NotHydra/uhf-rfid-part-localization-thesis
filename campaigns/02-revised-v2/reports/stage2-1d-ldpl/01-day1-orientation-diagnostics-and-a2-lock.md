# Subbab 1 — Kalibrasi Valid `A1`/`A2` & Diagnostik Orientasi `A3` (`2026-12-04 WITA`)

Seluruh statistik pada subbab ini dihitung langsung dari data *settled* PostgreSQL yang telah diarsipkan pada [`raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv`](../../datasets/raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv) (`received_at_wita`, EPC `TAG #05` = `E280689400004035E34544F1`), memakai *Truncated Mean* $\alpha = 0{,}20$ ($k = \lceil 0{,}20 M \rceil$ per sisi), $d_0 = 1{,}00\text{ m}$, serta jarak miring 3D $d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$ dengan **$\Delta h = 1{,}45 - 0{,}20 = 1{,}25\text{ m}$**.

---

## 1. *Bring-Up* Perangkat Keras, Dampak *Pallet Mover*, & Dasar Literatur (`13:44 – 14:02 WITA`)

1. **Verifikasi Awal & Isolasi `TAG #10` (`13:44:31 WITA`)**: Pengecekan awal `rfid_raw_observations` mengonfirmasi `Port 1–3` aktif dengan `phase_angle = ON` (`99,95%` terisi sepanjang hari), namun `TAG #10` (`E280689400004035E344D0F1`) masih bocor (`9.349` baris total hari itu) sehingga seluruh analisis memfilter ketat `epc = 'E280689400004035E34544F1'`.
2. **Bukti Empiris Pengaruh *Hand Pallet Mover* Baja di `1,00 m A1` (`13:55–13:57 WITA`)**:
   - **Dengan *pallet mover* di bawah palet (`13:55:00–13:55:30 WITA`)**: `Port 1 = 192` bacaan (`tmean20 -76,47 dBm`, **`SD 1,77 dB`**), `Port 2 = 172` (`-77,46 dBm`, `SD 1,08`), `Port 3 = 162` (`-77,37 dBm`, `SD 0,84`).
   - **Bersih tanpa *pallet mover* (`13:56:15–13:57:15 WITA`, `60 dtk`)**: `Port 1 = 397` (`tmean20 -76,21 dBm`, **`SD 0,81 dB`**), `Port 2 = 391` (`-76,54 dBm`, `SD 0,84`), `Port 3 = 288` (`-76,79 dBm`, `SD 0,86`). Mengeluarkan *pallet mover* memangkas simpangan baku `Port 1` sebesar **`> 54%`**.
3. **Verifikasi Metodologi *Gold Open Access* (`13:58–14:01 WITA`)**: Rujukan *Gold Open Access* untuk UHF RFID — **Pereira (2025)** (`10.3390/s25082542`), **El-Absi dkk. (2020)** (`10.3390/s20143933`), dan **El-Absi dkk. (2023)** (`10.1109/ACCESS.2023.3317892`) — membedakan pemodelan peluruhan *backscatter* dua arah ($\gamma = 4{,}0$ di ruang bebas teoretis, bukan $n = 2{,}0$ satu arah) dan menegaskan kalibrasi 1D (`RSSI₀,ᵢ`, `nᵢ`) dievaluasi **per jangkar (*per-anchor*)** sambil menjaga seluruh 3 *port* memindai agar *TDMA duty cycle* identik dengan tahap 2D (sedangkan **Jo & Kim, 2018** `10.3390/s18113987` khusus menjadi dasar perumusan matriks linier LLS).
4. **Ketinggian Aktual *Part* Baja (`14:02:40 WITA`)**: *Part* baja aktif untuk `Tahap 2` menempatkan `TAG #05` pada **`z_tag ≈ 0,20 m`** ($\Delta h = 1{,}25\text{ m}$), menggeser titik proyeksi *boresight* vertikal `30°` ke $1{,}25 / \tan(30^\circ) \approx 2{,}165\text{ m}$.

![Full Timeline Kronologis RSSI Seluruh Sesi Tahap 2 Hari-1](../../charts/stage2-day1/tahap2_hari1_20261204_full_timeline_rssi.png)

---

## 2. Kalibrasi Valid `A1` `11` Titik (`Menghadap A2`, `14:04 – 14:46 WITA`)

Seluruh `11` titik `F1.00–F3.50` direkam pada `Port 1` dengan orientasi `TAG #05` datar `+Z` **menghadap `A2` (`-45°` bisektor, sisi lebar `86 mm` ke arah `A2`)**—sama dengan orientasi terkunci pada sesi `A2`. Jendela tercemar *pallet mover* di `1,25 m` (`14:04:00–14:04:30`: `P1 n=191, tm=-78,06, SD=0,87`) dan `2,00 m` (`14:19:45–14:21:00`: `P1 n=474, tm=-78,06, SD=0,97`) dieksklusi; titik `1,00 m` memakai jendela ulang bersih `14:10:45–14:12:00`.

| $d_{xy}$ (m) | $d_{3\text{D}}$ ($\Delta h = 1{,}25\text{ m}$) | Jendela Bersih (`WITA`) | `Port 1` `reads` | `P1 mean / tmean20 / SD` (`dBm`) | `P1` `[min..max]` | `Port 2` `n / tmean20` | `Port 3` `n / tmean20` | `TAG #10` (`P1/P2/P3`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1,00`** | `1,601` | `14:10:45–14:12:00` | `492` | `-75,69 / -75,78 / 1,28` | `[-78,4..-70,2]` | `467 / -76,18` | `59 / -77,01` | `0/18/0` |
| **`1,25`** | `1,768` | `14:06:30–14:08:30` | `773` | `-76,22 / -76,09 / 0,93` | `[-80,1..-72,2]` | `760 / -76,56` | `696 / -76,75` | `0/10/0` |
| **`1,50`** | `1,953` | `14:13:30–14:15:20` | `713` | `-77,87 / -78,08 / 1,03` | `[-79,4..-71,3]` | `666 / -78,57` | `571 / -78,72` | `0/11/0` |
| **`1,75`** | `2,151` | `14:16:45–14:18:15` | `576` | `-78,49 / -78,53 / 0,80` | `[-81,5..-74,9]` | `327 / -78,82` | `57 / -79,21` | `0/24/2` |
| **`2,00`** | `2,358` | `14:22:00–14:23:10` | `448` | `-77,94 / -77,89 / 0,76` | `[-79,9..-73,4]` | `424 / -78,09` | `427 / -78,13` | `0/5/0` |
| **`2,25`** | `2,574` | `14:24:15–14:25:30` | `510` | `-77,37 / -77,37 / 0,53` | `[-79,0..-75,9]` | `0 / —` | `470 / -77,41` | `0/20/0` |
| **`2,50`** | `2,795` | `14:27:45–14:28:55` | `449` | `-78,50 / -78,47 / 0,78` | `[-81,2..-76,4]` | `0 / —` | `383 / -78,51` | `0/24/0` |
| **`2,75`** | `3,021` | `14:31:00–14:33:15` | `874` | `-77,91 / -77,91 / 0,52` | `[-79,3..-76,5]` | `0 / —` | `739 / -77,95` | `0/50/0` |
| **`3,00`** | `3,250` | `14:34:30–14:37:30` | `1000` | `-78,64 / -78,63 / 0,56` | `[-80,7..-77,1]` | `0 / —` | `817 / -78,63` | `0/71/0` |
| **`3,25`** | `3,482` | `14:38:15–14:39:40` | `375` | `-79,53 / -79,50 / 0,53` | `[-82,4..-78,1]` | `0 / —` | `36 / -79,73` | `0/28/0` |
| **`3,50`** | `3,717` | `14:40:45–14:43:00` | `95` | `-79,63 / -79,48 / 0,84` | `[-83,2..-78,2]` | `0 / —` | `512 / -79,30` | `0/102/0` |

- **Hasil Regresi OLS 3D-LDPL `A1` (`VALID_LOCKED`, menghadap `A2`)**:
  - **`ALL_11`**: **`RSSI₀ = -74,68 dBm`**, **`n₁ = 0,823`**, **`R² = 0,7048`**, **`RMSE = 0,620 dB`**.
  - **`CORE_6` (`0,50 m` inti)**: **`RSSI₀ = -74,80 dBm`**, **`n₁ = 0,816`**, **`R² = 0,8145`**, **`RMSE = 0,489 dB`**.
- **Catatan *Stray* Minor**: Selama rentang `14:33:54` dan `14:41:33–14:48:29 WITA`, tercatat `1` baris `E280689400004035E34454D0` (`Port 1`) dan `9` baris `5236303136323535` (`Port 2`), keduanya tereksklusi otomatis oleh filter `TAG #05`.
- **Kesimpulan `A1`**: Penurunan RSSI monoton bersih dengan kesesuaian `CORE_6` sangat konsisten (`RMSE = 0,489 dB`, `R² = 0,8145` setara `A2Cal`) di bawah orientasi konsisten menghadap `A2`; nilai `RSSI₀ = -74,68 dBm` dan `n₁ = 0,823` mencerminkan rugi kabel `5 m` (vs. `3 m` `A2`), geometri sisi sempit tag relatif terhadap garis radial `A1` (`90°` dari bisektor `A2`), serta efek pandu gelombang logam bengkel, dan **diterima sebagai kalibrasi valid tanpa perlu pengambilan ulang pada `7 Des 2026`**.

![Timeline Kronologis RSSI Antena 1 Menghadap A2](../../charts/stage2-day1/a1_full_timeline_rssi.png)

![Boxplot Distribusi RSSI dan Truncated Mean Antena 1](../../charts/stage2-day1/a1_rssi_boxplot_and_trimming.png)

![Regresi OLS 3D-LDPL Valid vs Dual Baseline Antena 1](../../charts/stage2-day1/a1_ldpl_3d_regression.png)

![Pengujian Titik 1D Estimasi Jarak vs Aktual Antena 1](../../charts/stage2-day1/a1_1d_distance_prediction_test.png)

---

## 3. Diagnostik `A3` `11` Titik (*Slope* Negatif) & Isolasi Akar Masalah (`14:47 – 15:53 WITA`)

Setelah bacaan awal `1,00 m A3` lemah (`14:48:30–14:49:15`: `P1 = 20 @ -81,08`, `P2 = 0`, `P3 = 15 @ -81,64 dBm`), sedikit penyesuaian *yaw* tag di `14:50 WITA` tanpa penguncian ulang di pusat `T05` menyebabkan kurva `A3` justru menguat pada jarak jauh:

| $d_{xy}$ (m) | $d_{3\text{D}}$ ($\Delta h = 1{,}25\text{ m}$) | Jendela Bersih (`WITA`) | `Port 3` `reads` | `P3 mean / tmean20 / SD` (`dBm`) | `Port 1` `n / tmean20` | `Port 2` `n / tmean20` | `TAG #10` (`P1/P2/P3`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1,00`** | `1,601` | `14:50:00–14:51:30` | `621` | `-74,49 / -74,42 / 1,07` | `0 / —` | `53 / -74,47` | `0/40/0` |
| **`1,25`** | `1,768` | `14:53:15–14:56:30` | `434` | `-78,88 / -78,97 / 1,27` | `0 / —` | `912 / -79,21` | `0/52/2` |
| **`1,50`** | `1,953` | `14:57:30–14:59:45` | `281` | `-78,30 / -78,24 / 1,27` | `1 / -77,10` | `894 / -77,67` | `0/49/0` |
| **`1,75`** | `2,151` | `15:02:15–15:03:30` | `232` | `-77,06 / -76,86 / 1,54` | `0 / —` | `499 / -76,14` | `0/16/1` |
| **`2,00`** | `2,358` | `15:04:30–15:06:15` | `680` | `-74,67 / -74,69 / 0,75` | `2 / -76,85` | `687 / -74,68` | `0/37/0` |
| **`2,25`** | `2,574` | `15:08:00–15:09:30` | `547` | `-75,38 / -75,29 / 1,04` | `10 / -77,00` | `594 / -74,92` | `0/27/0` |
| **`2,50`** | `2,795` | `15:11:45–15:12:30` | `225` | `-75,29 / -75,09 / 1,44` | `0 / —` | `296 / -74,26` | `0/17/0` |
| **`2,75`** | `3,021` | `15:13:15–15:14:45` | `457` | `-75,38 / -75,16 / 1,28` | `0 / —` | `606 / -74,48` | `0/31/0` |
| **`3,00`** | `3,250` | `15:17:00–15:18:45` | `408` | `-76,31 / -75,95 / 2,15` | `27 / -77,09` | `684 / -73,46` | `0/53/0` |
| **`3,25`** | `3,482` | `15:20:45–15:22:00` | `202` | `-73,65 / -73,34 / 2,10` | `21 / -73,23` | `506 / -71,78` | `0/19/0` |
| **`3,50`** | `3,717` | `15:23:45–15:25:10` | `271` | `-74,45 / -73,82 / 2,72` | `7 / -72,83` | `550 / -71,43` | `0/35/0` |

![Ringkasan Multi-Panel A1 vs A3 Slope Negatif dan Bukti Rotasi Yaw 3,50 m](../../charts/kalibrasi_tahap2_hari1_20261204_a1_a3_diagnostik_orientasi.png)

*(Catatan provenansi grafik ringkasan: berkas gambar di atas dipertahankan imutabel dari arsip `4 Des`, di mana panel `A1` secara fisik telah menggunakan orientasi menghadap `A2` sama seperti `A2Cal` sedangkan anomali orientasi hanya terjadi pada `A3`.)*

- **Hasil Regresi OLS 3D-LDPL `A3` (`DIAGNOSTIC_INVALID_YAW`)**: `ALL_11`: **`RSSI₀ = -79,06 dBm, n₃ = -0,859, R² = 0,3538, RMSE = 1,351 dB`**; `CORE_6`: **`RSSI₀ = -76,73 dBm, n₃ = -0,341, R² = 0,0886, RMSE = 1,373 dB`** (`Port 3` selama run `A1` juga negatif: `RSSI₀ = -80,10 dBm, n₃ = -0,494, R² = 0,4284, RMSE = 0,692 dB`). Tidak dapat diinversi menjadi estimasi jarak.
- **Pembuktian Akar Masalah melalui Uji Rotasi *Yaw* di `3,50 m A3` (`15:29–15:46 WITA`)**:
  1. Tahan diam (`15:29:00–15:31:20`): anomali terbukti berulang (`P1 = 6 @ -73,90`, `P2 = 975 @ -72,21`, `P3 = 504 @ -72,73 dBm`).
  2. Putar *yaw* `TAG #05` (`15:35:00–15:36:00`): `Port 3` seketika turun **`-4,80 dB`** (`-72,73 → -77,53 dBm`) dan `Port 1` bangkit (`6 → 334 @ -74,89 dBm`).
  3. Stabilisasi akhir (`15:43:30–15:46:00`): `P1 = 965 @ -77,28`, `P2 = 0`, `P3 = 736 @ -77,45 dBm`. Bukti ini memicu keputusan mengunci orientasi simetris 3-*port* terlebih dahulu di pusat `T05`.

![Timeline Kronologis RSSI Antena 3 Diagnostik Yaw](../../charts/stage2-day1/a3_full_timeline_rssi.png)

![Boxplot Distribusi RSSI dan Truncated Mean Antena 3](../../charts/stage2-day1/a3_rssi_boxplot_and_trimming.png)

![Regresi OLS 3D-LDPL Diagnostik Kemiringan Negatif Antena 3](../../charts/stage2-day1/a3_ldpl_3d_regression.png)

![Pengujian Titik Diagnostik Rotasi Yaw 3,50 m Antena 3](../../charts/stage2-day1/a3_yaw_rotation_diagnostic_test.png)

---

## 4. Penguncian Orientasi `T05` & Kalibrasi Valid `A2` `6` Titik (`16:04 – 16:42 WITA`)

1. **Penguncian Orientasi di `T05 (2,20; 4,80)` (`16:04:45–16:06:29 WITA`)**: Mengarahkan **sisi lebar `86 mm` `TAG #05` (datar `+Z`) menghadap `A2` (`-45°` bisektor)** langsung menghasilkan paritas 3-*port* ideal: **`P1 = 618` (`mean -76,99, tmean20 -76,96, SD 0,77 dB`)**, **`P2 = 641` (`mean -76,29, tmean20 -76,43, SD 0,96 dB`)**, **`P3 = 620` (`mean -76,94, tmean20 -76,93, SD 0,78 dB`)**.
2. **Kontrol *Pallet Mover* di `1,00 m A2` (`16:10:00–16:18:30 WITA`)**: Membiarkan *pallet mover* di bawah palet memicu `Port 1 SD` melonjak ke **`1,73 dB`** (`P2 n=3480, mean=-74,62, tm=-74,59, SD=1,17 dB`); setelah *mover* dikeluarkan ke luar bay, rekaman bersih dimulai pada `16:19:45 WITA`.
3. **Substitusi Fisik `3,50 m → 2,75 m A2` (`16:38–16:41 WITA`)**: Karena *part* baja terhalang fisik untuk maju ke `3,50 m A2`, tag **tidak dilepas** dari baja (demi mempertahankan *tuning* *on-metal* dan `z_tag = 0,20 m`) dan digantikan oleh titik **`2,75 m A2`** (`16:40:00–16:41:25 WITA`).

| $d_{xy}$ (m) | $d_{3\text{D}}$ ($\Delta h = 1{,}25\text{ m}$) | Jendela Bersih (`WITA`) | `Port 2` `reads` | `P2 mean / tmean20 / SD` (`dBm`) | `OLS Pred` / `Resid` (`dB`) | `Port 1` `n / tmean20` | `Port 3` `n / tmean20` | `TAG #10` (`P1/P2/P3`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1,00`** | `1,601` | `16:19:45–16:21:15` | `617` | `-73,54 / -73,56 / 1,18` | `-74,02 / +0,46` | `17 / -74,32` | `173 / -75,27` | `0/0/56` |
| **`1,50`** | `1,953` | `16:23:15–16:24:30` | `545` | `-75,15 / -75,11 / 0,81` | `-74,90 / -0,21` | `16 / -76,03` | `0 / —` | `0/0/62` |
| **`2,00`** | `2,358` | `16:26:30–16:27:55` | `537` | `-76,27 / -76,26 / 0,56` | `-75,74 / -0,52` | `531 / -76,42` | `534 / -76,44` | `0/0/16` |
| **`2,50`** | `2,795` | `16:33:15–16:34:30` | `479` | `-76,76 / -76,64 / 0,58` | `-76,50 / -0,15` | `478 / -76,58` | `485 / -76,08` | `0/0/10` |
| **`2,75`** | `3,021` | `16:40:00–16:41:25` | `163` | `-77,60 / -77,27 / 1,68` | `-76,84 / -0,43` | `158 / -77,27` | `562 / -76,20` | `0/1/47` |
| **`3,00`** | `3,250` | `16:36:15–16:37:30` | `84` | `-76,78 / -76,32 / 2,50` | `-77,16 / +0,85` | `0 / —` | `497 / -73,47` | `0/1/32` |

![Kalibrasi Valid 1D 3D-LDPL Antena 2 Terkunci Menghadap A2 dan Kontrol Operasional Hari-1](../../charts/kalibrasi_tahap2_hari1_20261204_a2_ldpl_terkunci.png)

- **Parameter Tervalidasi `A2` (`VALID_LOCKED`, $\Delta h = 1{,}25\text{ m}$)**: **`RSSI₀ = -71,94 dBm`** (`-71,9368`), **`n₂ = 1,021`** (`1,0213`), **`R² = 0,8346`**, **`RMSE = 0,493 dB`** (`0,4932`).
- **Diagnostik *Left-Censoring*, Amplifikasi Galat, & *Clamping* 3D-ke-2D**:
  1. **Bias *Left-Censoring* di Ambang Lantai Derau (`3,00 m A2`)**: Laju baca `Port 2` turun `-86,4%` dari `617` (`1,00 m`) ke `163` (`2,75 m`) dan **`84` (`3,00 m`)** disertai rata-rata RSSI memantul naik `+0,95 dB` (`-77,27 → -76,32 dBm`, `SD 2,50 dB`) karena sampel lemah gagal melewati ambang sensitivitas (`~ -79` s.d. `-82 dBm`). Sesuai **Karttunen, Valkama, & Talvitie (2021)** (`10.3390/s21030987`), OLS pada titik tersensor kiri dengan `df = 4` menekan kemiringan `n₂` menjadi terlalu datar.
  2. **Amplifikasi Galat Jarak Eksponensial**: Pada `n₂ = 1,0213` (setara `10,2 dB/dekade` bolak-balik dibanding ruang bebas *backscatter* $\gamma = 4{,}0$ / `40 dB/dekade`), deviasi `1,0 dB` menggelembungkan $\hat{d}_{3\text{D}}$ sebesar **`+25,3%`** dan `2,0 dB` sebesar **`+57,0%`** (vs. `+5,9%/dB` pada $\gamma = 4{,}0$); bias *single-sample* pertidaksamaan Jensen pada `SD = 2,50 dB` mencapai `+17,2%` (diredam sebagian oleh *Truncated Mean* `2–3 dtk`, namun tetap sensitif).
  3. **Singularitas *Clamping* Proyeksi 3D ($\Delta h = 1{,}25\text{ m}$)**: Dengan `A2Cal`, setiap bacaan lebih kuat dari `-72,93 dBm` menghasilkan $\hat{d}_{3\text{D}} < 1{,}25\text{ m}$ sehingga proyeksi $\hat{d}_{xy}$ terjepit ke nol (terbukti di `T01` `-66,35 dBm`, $\hat{d}_{3\text{D}} = 0{,}284\text{ m}$). Karena itu, Hari-2 (`7 Des`) mengutamakan `11` titik `0,25 m` bila waktu bengkel mencukupi dan menandai titik dengan *drop* bacaan `> 50%`.

![Timeline Kronologis RSSI Antena 2 Terkunci](../../charts/stage2-day1/a2_full_timeline_rssi.png)

![Boxplot Distribusi RSSI dan Truncated Mean Antena 2 Terkunci](../../charts/stage2-day1/a2_rssi_boxplot_and_trimming.png)

![Regresi OLS 3D-LDPL Valid vs Dual Baseline Antena 2](../../charts/stage2-day1/a2_ldpl_3d_regression.png)

![Pengujian Titik 1D Estimasi Jarak vs Aktual Antena 2](../../charts/stage2-day1/a2_1d_distance_prediction_test.png)

- Katalog versi terpisah **1 model propagasi per grafik** (`Terkalibrasi`, `1-Arah n = 2,0`, dan `Backscatter γ = 4,0`) untuk regresi 3D-LDPL serta prediksi jarak 1D `A1` & `A2` tersedia pada [`02d-day1-per-model-charts-catalog.md`](02d-day1-per-model-charts-catalog.md).

---
Lanjut ke: [Subbab 2 — Evaluasi 2D Provisional & Daftar Lanjutan Senin](02-provisional-2d-lls-and-monday-handover.md) · [Subbab 2d — Katalog Grafik Per-Model](02d-day1-per-model-charts-catalog.md) | Kembali ke: [Hub Laporan Tahap 2A](README.md)
