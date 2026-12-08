# Subbab 3 — Lanjutan Hari-2: Kalibrasi Ulang `A3`, Audit FHSS, & Cek `A2` (`2026-12-07 WITA`)

Subbab ini mendokumentasikan sesi lapangan **Hari-2 `Tahap 2`** pada **7 Desember 2026 (`13:02:48–15:33:33 WITA`)** di Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$), dihitung langsung dari arsip imutabel [`raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv`](../../datasets/raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv) (`received_at_wita`, *Truncated Mean* $\alpha = 0{,}20$ dengan $k = \lceil 0{,}20 M \rceil$ per sisi, $d_0 = 1{,}00\text{ m}$).

> [!IMPORTANT]
> **Perubahan Fisik Kunci Hari-2 (`7 Des 2026`)**: *Part* baja Hari-1 (`z_tag ≈ 0,20 m`) telah dipindahkan oleh operasional bengkel sehingga sesi Hari-2 menggunakan ***part* baja pengganti berketinggian `z_tag ≈ 0,25 m` ($\Delta h = 1{,}45 - 0{,}25 = 1{,}20\text{ m}$)**. Demi mencegah benturan dengan kaki tripod pada `1,00 m` dan `3,50 m`, mayoritas bodi *part* ditempatkan di sisi luar segitiga sementara bagian atas *part* dan `TAG #05` disejajarkan di atas stiker ukur.

---

## 1. *Bring-Up*, Paritas `T05`, Gangguan *Forklift*, & Audit `frequency_mhz` (`13:02 – 13:49 WITA`)

1. **Verifikasi Awal & Pembersihan `TAG #10` (`13:02–13:25 WITA`)**: Pada `13:15–13:22 WITA`, `TAG #05` sempat hanya terbaca di `Port 3` (`250–282` bacaan/menit, `-76,3` s.d. `-76,6 dBm`) sedangkan `Port 1` dan `Port 2` nyaris `0` disertai kebocoran `TAG #10` (`301–316` bacaan/menit, `-66,7` s.d. `-68,3 dBm` di `Port 3`). Setelah `TAG #10` disingkirkan dan orientasi `TAG #05` diselaraskan (permukaan lebar menghadap antara `A1` dan `A2`, agak condong ke `A2`), paritas `T05 (2,20; 4,80)` langsung tercapai penuh pada **`13:25:20–13:25:55 WITA`** (`239 / 238 / 238` bacaan, `tmean20 -75,60 / -75,53 / -75,61 dBm`, `SD 0,29 dB`, `TAG #10 = 0`).
2. **Penyesuaian Letak *Part* di `T05` (`13:30:20–13:31:59 WITA`)**: Setelah mayoritas bodi *part* digeser keluar segitiga agar muat di `1,00 m` dan `3,50 m`, verifikasi ulang paritas `T05` menghasilkan **`641 / 636 / 635` bacaan** (`tmean20 -74,21 / -74,56 / -73,98 dBm`, `SD 0,93 / 0,80 / 0,67 dB`, `TAG #10 = 0`; jendela paling tenang `13:30:22–13:31:22`: `384 / 384 / 385`, `SD 0,24–0,25 dB`).
3. **Insiden *Forklift* & Pemulihan MQTT URA4 (`13:39:25–13:49:35 WITA`)**: Tepat setelah `2,00 m A3` selesai terekam (`13:39:25 WITA`), daya URA4 harus dicabut sementara untuk memberi jalan *forklift*. Penyambungan pertama menghasilkan semburan singkat (`13:44:42 WITA`) lalu terputus (*Mosquitto* `ura4-5c571638 disconnected: exceeded timeout`); setelah *power cycle* ulang, koneksi pulih permanen pada **`13:49:35 WITA`** dengan profil `Mode 8 / Miller-8 / S0` tetap utuh.
4. **Verifikasi Penuh `frequency_mhz` & `phase_angle`**: Dari `119.540` baris `TAG #05` Hari-2 (`37.360` P1 / `36.969` P2 / `45.211` P3), **`100,00%` (`119.540/119.540`)** mencatat `frequency_mhz` pada **`50` kanal FHSS (`902,750–927,250 MHz`)** dan **`99,95%` (`119.481/119.540`)** mencatat `phase_angle` (`0–359°`).

![Timeline Kronologis Penuh Sesi Tahap 2 Hari-2](../../charts/stage2-day2/tahap2_hari2_20261207_full_timeline_rssi.png)

![Audit Spektrum FHSS frequency_mhz dan Cakupan Fase Hari-2](../../charts/stage2-day2/a3_day2_fhss_frequency_and_phase_audit.png)

---

## 2. Kalibrasi Ulang 1D Antena 3 (`Port 3`, `6` Titik Inti, $\Delta h = 1{,}20\text{ m}$)

### 2.1 Tabel Jendela Bersih `A3` (`13:33 – 14:12 WITA`)

| $d_{xy}$ (m) | $d_{3\text{D}}$ ($\Delta h = 1{,}20\text{ m}$) | Jendela Bersih (`WITA`) | `Port 3` `reads` | `P3 mean / tmean20 / SD` (`dBm`) | `P3` `[min..max]` | `Port 1` `n / tmean20` | `Port 2` `n / tmean20` | `TAG #10` (`P1/P2/P3`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1,00`** | `1,562` | `13:33:30–13:34:55` | `633` | `-72,18 / -72,19 / 0,83` | `[-74,5..-69,4]` | `1 / -73,20` | `110 / -72,55` | `0/0/0` |
| **`1,50`** | `1,921` | `13:35:30–13:36:44` | `479` | `-73,89 / -73,93 / 0,59` | `[-75,4..-70,7]` | `459 / -74,92` | `469 / -74,58` | `0/0/0` |
| **`2,00`** | `2,332` | `13:38:00–13:39:25` | `552` | `-74,68 / -74,70 / 0,38` | `[-76,3..-72,1]` | `537 / -75,49` | `535 / -75,42` | `0/0/0` |
| **`2,50`** | `2,773` | `14:05:15–14:06:25` | `453` | `-76,77 / -76,76 / 0,37` | `[-77,7..-75,7]` | `454 / -77,17` | `454 / -76,98` | `0/0/0` |
| **`3,00`** | `3,231` | `14:08:50–14:10:05` | `486` | `-74,34 / -74,32 / 0,26` | `[-75,3..-73,5]` | `485 / -74,48` | `484 / -74,67` | `0/0/0` |
| **`3,50`** | `3,700` | `14:11:15–14:12:45` | `584` | `-73,20 / -73,19 / 0,23` | `[-74,4..-72,5]` | `585 / -72,93` | `579 / -73,03` | `0/0/0` |

### 2.2 Jendela Diagnostik Eksklusi (`Forklift` & *Run 1*)

| Segmen Diagnostik | Jendela (`WITA`) | `Port 3` `reads` | `P3 mean / tmean20 / SD` (`dBm`) | `TAG #10` (`P1/P2/P3`) | Catatan Lapangan |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`2,50 m` (+*Forklift*)** | `13:50:00–13:51:58` | `764` | `-73,53 / -73,48 / 0,84` | `6/0/6` | *Forklift* masih dekat bay; setelah menjauh (`14:05:15`), `2,50 m` turun `-3,28 dB` ke `-76,76 dBm`. |
| **`3,00 m` (Run 1)** | `13:53:00–13:55:35` | `997` | `-74,78 / -74,77 / 0,48` | `1/0/0` | Pra-perapihan tag (`13:56`); konsisten mendatar dekat `-74,3` s.d. `-74,8 dBm`. |
| **`3,50 m` (Run 1)** | `14:01:15–14:02:00` | `296` | `-74,19 / -74,19 / 0,55` | `2/0/2` | Bebas `TAG #10`, namun sudah menunjukkan pantulan balik naik dibanding `2,50 m`. |

### 2.3 Hasil Regresi OLS 3D-LDPL `A3` (`4`-Titik Lulus vs. `6`-Titik Gagal)

| Cakupan Regresi `A3` ($\Delta h = 1{,}20\text{ m}$) | $\text{RSSI}_0$ (`dBm`) | $n_3$ | $R^2$ | `RMSE` (`dB`) | Status Syarat ($R^2 \ge 0{,}85,\; n_3 \ge 1{,}1$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`A3_4PT` (`1,00–2,50 m`, dekat–menengah)** | **`-68,82`** | **`1,733`** | **`0,9674`** | **`0,296`** | **LULUS KUAT** *(peluruhan monoton bersih)* |
| **`A3_5PT` (`1,00–3,00 m`)** | `-71,00` | `0,940` | `0,5152` | `1,022` | **GAGAL** *(pantulan `+2,44 dB` di `3,00 m`)* |
| **`A3_6PT` (`1,00–3,50 m`, penuh)** | **`-72,66`** | **`0,386`** | **`0,1235`** | **`1,321`** | **GAGAL** *(pantulan `+3,57 dB` di `3,50 m`)* |

- **Analisis Fisika Pantulan `3,00–3,50 m`**: Pada `1,00–2,50 m` (jendela bebas *forklift*), `Port 3` meluruh sangat presisi (`-72,19 → -73,93 → -74,70 → -76,76 dBm`, $R^2 = 0{,}9674$, $n_3 = 1{,}733$). Namun pada `3,00 m` (`-74,32 dBm`) dan `3,50 m` (`-73,19 dBm`), ketiganya (`P1/P2/P3`) berimpit rapat dalam `≤ 0,35 dB` (`-72,93 / -73,03 / -73,19 dBm` di `3,50 m`) meskipun inspeksi `phase_angle` per kanal (`926,750 MHz`: `P1 94–102°`, `P2 95–104°`, `P3 19–23°`) membuktikan ketiga antena bekerja independen. Pemantulan konstruktif dari bodi *part* baja besar (`z_tag ≈ 0,25 m`) yang menjorok keluar hipotenusa `A1 ↔ A3` mencegah peluruhan lanjutan di atas `2,50 m`, sehingga bundel `A3_6PT` ($n_3 = 0{,}386$) **tidak layak dipromosikan ke *runtime*** (terbukti di laporan `Tahap 2B` memicu galat 2D hingga `22,97 m`).

![Timeline Kalibrasi Ulang 1D Antena 3 Hari-2](../../charts/stage2-day2/a3_day2_full_timeline_rssi.png)

![Boxplot Distribusi RSSI dan Truncated Mean Antena 3 Hari-2](../../charts/stage2-day2/a3_day2_rssi_boxplot_and_trimming.png)

![Regresi OLS 3D-LDPL Antena 3 Hari-2 4-Titik vs 6-Titik](../../charts/stage2-day2/a3_day2_ldpl_3d_regression.png)

![Evaluasi Prediksi Jarak 1D Antena 3 Hari-2](../../charts/stage2-day2/a3_day2_1d_distance_prediction_test.png)

---

## 3. Cek Diagnostik 2-Titik `A2` pada *Part* Pengganti (`14:16 – 14:25 WITA`)

Untuk memastikan apakah pendataran ujung jauh terjadi di seluruh jalur atau spesifik di hipotenusa `A1 ↔ A3`, dilakukan cek cepat `1,00 m` dan `3,00 m` pada jalur `A2` (stiker merah):

| $d_{xy}$ (m) | $d_{3\text{D}}$ ($\Delta h = 1{,}20\text{ m}$) | Jendela (`WITA`) | `Port 2` `reads` | `P2 mean / tmean20 / SD` (`dBm`) | `Port 1` `n / tmean20` | `Port 3` `n / tmean20` | `TAG #10` (`P1/P2/P3`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`1,00`** | `1,562` | `14:16:15–14:17:25` | `455` | `-73,84 / -73,85 / 0,23` | `453 / -74,46` | `453 / -73,88` | `0/0/0` |
| **`3,00`** | `3,231` | `14:24:15–14:25:45` | `544` | `-75,94 / -75,86 / 0,69` | `548 / -75,46` | `581 / -75,13` | `0/4/5` |

- `Port 2` turun monoton **`-2,01 dB`** (`-73,85 → -75,86 dBm`), sejalan dengan `1,00 m A2` Hari-1 (`-73,56 dBm`), dan pada `3,00 m A2` `(2,82; 4,18)` urutan kekuatan antena tepat mencerminkan jarak fisik: **`P3 (-75,13 dBm, 2,30 m) > P1 (-75,46 dBm, 2,45 m) > P2 (-75,86 dBm, 3,00 m)`**. Temuan ini mengonfirmasi perangkat keras `Port 1–3` sehat dan mendasari kelanjutan langsung ke evaluasi 2D `U01–U09` pada [`../stage2-2d-evaluation/README.md`](../stage2-2d-evaluation/README.md).

![Diagnostik 2-Titik Antena 2 pada Part Pengganti Hari-2](../../charts/stage2-day2/a2_day2_diagnostic_timeline_and_boxplot.png)

---
Kembali ke: [Hub Laporan Tahap 2A](README.md) | Lanjut ke: [Laporan Evaluasi 2D `U01–U09` (`Tahap 2B`)](../stage2-2d-evaluation/README.md)
