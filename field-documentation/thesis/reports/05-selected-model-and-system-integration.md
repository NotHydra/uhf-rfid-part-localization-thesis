# Subbab 5: Penetapan Model Final Sistem *Traceability* (`BEST_RAW + TM20`) dan Verifikasi Integrasi Antarmuka

Laporan ini menetapkan **satu konfigurasi model spasial tunggal** hasil sintesis lengkap evaluasi 1D dan 2D pada Pengujian 02 *Setup v2* ([`02-ldpl-calibration-and-subset-search.md`](02-ldpl-calibration-and-subset-search.md) dan [`04-grid-3x3-evaluation-summary.md`](04-grid-3x3-evaluation-summary.md)), merinci penyelarasan seluruh parameter pada kode produksi `traceability-inference-server` dan `traceability-application-server`, serta memverifikasi tampilan aktual sistem melalui *headless browser* (`Playwright` / *Chromium*) dengan re-inferensi data telemetri lapangan asli.

---

## 1. Justifikasi Pemilihan Konfigurasi Tunggal (`BEST_RAW + TM20`)

Dari total `12` variasi evaluasi pada uji grid $3 \times 3$ (`U01–U09`), terdapat `4` konfigurasi empiris berbasis `Kalibrasi Terbaik` (`4` titik kalibrasi per antena) yang unggul jauh dibandingkan kalibrasi penuh `ALL_RAW`/`ALL_TM20` maupun model ruang bebas ($n = 2{,}0$ dan $\gamma = 4{,}0$). Tabel berikut merangkum perbandingan kuantitatif langsung untuk penetapan model final.

| Kandidat Model Kalibrasi | Inferensi *Real-Time* | `MAE` *Settled* (`m`) | `RMSE` *Settled* (`m`) | `< 1,0 m` | *Clamp* | `2,5 s` `TERKINI` | `2,5 s` `ANOM/OOB` | `2,5 s` $s_{xy}$ (`m`) | Status Keputusan |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`BEST_RAW` (`BEST_COMB_K4`)** | **`TM20` ($\alpha = 0{,}20$)** | **`1,397`** | **`1,455`** | **`2/9`** | **`3/27`** | **`60,17%`** | **`24,33%`** | **`0,147`** | **Dipilih (Konfigurasi Final)** |
| `BEST_RAW` (`BEST_COMB_K4`) | `RAW_MEAN` | `1,393` | `1,449` | `2/9` | `3/27` | `59,83%` | `24,67%` | `0,129` | Alternatif tanpa filter *outlier* |
| `BEST_TM20` (`BEST_COMB_K4_TM20`) | `TM20` ($\alpha = 0{,}20$) | `1,394` | `1,449` | `2/9` | `3/27` | `59,00%` | `25,50%` | `0,162` | Kalah ketersediaan `TERKINI` & $s_{xy}$ |
| `BEST_TM20` (`BEST_COMB_K4_TM20`) | `RAW_MEAN` | `1,391` | `1,444` | `2/9` | `3/27` | `59,17%` | `25,33%` | `0,142` | Selisih `MAE` `6 mm`; tanpa filter *outlier* |
| `ALL_RAW` (`11/6/6` titik penuh) | `TM20` ($\alpha = 0{,}20$) | `8,680` | `12,679` | `0/9` | `8/27` | `25,17%` | `59,33%` | `0,318` | Ditolak (bias pantulan `A3`) |
| Ruang Bebas 1-Arah ($n = 2{,}0$) | `TM20` ($\alpha = 0{,}20$) | `1,337` | `1,403` | `2/9` | `7/27` | `40,00%` | `44,50%` | `0,064` | Ditolak (*clamping* tinggi, `ANOM 44,5%`) |
| *Backscatter* 2-Arah ($\gamma = 4{,}0$) | `TM20` ($\alpha = 0{,}20$) | `1,214` | `1,293` | `1/9` | `13/27` | `0,17%` | `84,33%` | `-` | Ditolak (kolaps `ANOM 84,33%`) |

Penetapan **`BEST_RAW + TM20`** sebagai satu-satunya konfigurasi produksi pada sistem *Traceability* didasarkan pada empat argumen teknis dan metodologis berikut.

1. **Ketersediaan Operasional `TERKINI` Tertinggi dan Penolakan Anomali Terendah**: Pada skenario jendela geser `2,5 detik` yang menjadi interval operasional sistem, `BEST_RAW + TM20` mencatat persentase pembaruan **`TERKINI` tertinggi peringkat pertama (`60,17%`)** serta proporsi penolakan residual/keluar-batas **`ANOM/OOB` terendah peringkat pertama (`24,33%`)**. Model ruang bebas $n = 2{,}0$ dan $\gamma = 4{,}0$ tidak layak digunakan karena masing-masing memaksa `7/27` (`25,9%`) dan `13/27` (`48,1%`) estimasi jarak menumbuk radius batas minimum *clamping*, sehingga mayoritas jendela ditolak oleh gerbang residual $\chi^2$ (`44,50%` dan `84,33%`).
2. **Perbedaan Akurasi Statik Bersifat Sub-Sentimeter**: Selisih `MAE` *settled* antara `BEST_RAW + TM20` (`1,397 m`) dan `BEST_TM20 + RAW_MEAN` (`1,391 m`) hanyalah **`0,006 m` (`6 mm`)**. Secara fisik pada ukuran *part* alat berat dan simpangan baku presisi pengulangan $s_{xy} = 0{,}147\text{ m}$, selisih `6 mm` tidak signifikan secara praktis, sementara `BEST_RAW + TM20` sekaligus mencetak **`window MAE` lebih rendah (`1,509 m` vs. `1,514 m`)** pada jendela `2,5 detik` dibanding `BEST_RAW + RAW_MEAN` dan jumlah titik sub-meter yang identik (`2/9` titik: `U05 = 0,738 m` dan `U04 = 0,973 m`).
3. **Integritas Regresi Kalibrasi dan Ketahanan *Outlier* saat Inferensi**: Pada tahap kalibrasi statik, `RAW_POOLED_OLS` (`BEST_RAW`) merepresentasikan struktur varian dan jumlah sampel aktual pada setiap jarak tanpa mereduksi sampel menjadi empat titik rata-rata, sejalan dengan **Pereira (2025)** dan perbaikan metodologis pada [`02-ldpl-calibration-and-subset-search.md`](02-ldpl-calibration-and-subset-search.md). Sebaliknya, pada jalur inferensi *real-time* berdurasi pendek (`2,5 detik`, $M_{\min} = 5$), mempertahankan **`Truncated Mean` `TM20`** ($\alpha = 0{,}20$ per sisi) menjaga proteksi terhadap lonjakan atau pelemahan sinyal sesaat akibat perlintasan personel maupun refleksi multipantulan logam (**Tong dkk., 2018**; **Cannizzaro dkk., 2020**; **Iannizzotto dkk., 2022**), sekaligus selaras penuh dengan rancangan Bab III Subbab 3.3.3.
4. **Kualitas Kecocokan 1D 3D-LDPL yang Terverifikasi**: Keempat kombinasi titik terpilih pada `A1`, `A2`, dan `A3` menghasilkan eksponen *path loss* fisik yang positif dan konsisten ($n_1 = 1{,}1134$, $n_2 = 1{,}4101$, $n_3 = 1{,}7208$) dengan $R^2_{\text{titik}} = 0{,}9659\text{--}0{,}9946$ dan simpangan baku residual $\sigma_{\text{smp}} = 0{,}67\text{--}0{,}98\text{ dB}$.

---

## 2. Spesifikasi Parameter Final dan Sinkronisasi *Codebase*

Seluruh konstanta geometri, bundel kalibrasi empiris, ambang residual $\chi^2$, dan antarmuka pengguna disinkronkan antara repositori `traceability-inference-server` (FastAPI/NumPy) dan `traceability-application-server` (Laravel 13/Vue 3/Inertia).

| Komponen Sistem | Parameter Final Terkalibrasi | Lokasi Implementasi pada *Codebase* |
| :--- | :--- | :--- |
| **Identitas Bundel Kalibrasi** | `CALIB-PREMACHINING-V2-BEST-RAW-20261207` (`LDPL_LLS`) | `data/calibration_bundle_field.json`, tabel `localization_configuration_versions` (`v2`) |
| **Parameter 3D-LDPL `Antena 1`** | $(0{,}70;\; 3{,}30;\; 1{,}45)\text{ m}$, azimut $+45^\circ$, $\text{RSSI}_0 = -73{,}4807\text{ dBm}$, $n_1 = 1{,}1134$ (`1,25; 2,50; 3,25; 3,50 m`) | `calibration_bundle_field.json`, `src/config.py`, `LocalizationConfigurationSeeder.php` |
| **Parameter 3D-LDPL `Antena 2`** | $(0{,}70;\; 6{,}30;\; 1{,}45)\text{ m}$, azimut $-45^\circ$, $\text{RSSI}_0 = -70{,}7273\text{ dBm}$, $n_2 = 1{,}4101$ (`1,00; 2,00; 2,50; 2,75 m`) | `calibration_bundle_field.json`, `src/config.py`, `LocalizationConfigurationSeeder.php` |
| **Parameter 3D-LDPL `Antena 3`** | $(3{,}70;\; 6{,}30;\; 1{,}45)\text{ m}$, azimut $225^\circ$, $\text{RSSI}_0 = -68{,}8215\text{ dBm}$, $n_3 = 1{,}7208$ (`1,00; 1,50; 2,00; 2,50 m`) | `calibration_bundle_field.json`, `src/config.py`, `LocalizationConfigurationSeeder.php` |
| **Geometri Segitiga & Elevasi** | Bidang $[0{,}00, 13{,}00] \times [0{,}00, 7{,}00]\text{ m}$, $L = 3{,}00\text{ m}$, *Ant-RC05 (RHCP)*, $z_{\text{tag}} = 0{,}25\text{ m}$ | `src/config.py`, `src/services/solver.py`, `GetPreMachiningCoordinatesQuery.php`, `Configuration.vue`, `PreMachiningMap.vue` |
| **Prapemrosesan & *Gating* $\chi^2$** | `TM20` ($\alpha = 0{,}20$, $M_{\min} = 5$), jendela agregasi `2500 ms` (`2,5 detik`), batas residual $\epsilon_{\max} = 2{,}26\text{ m}$ | `AggregateRawObservationsAction.php`, `src/config.py`, `InferContinuousCoordinatesAction.php`, `AutoRefreshControl.vue` |

---

## 3. Verifikasi Tampilan Sistem dan Re-Inferensi Data Lapangan Asli

Untuk memverifikasi integrasi *end-to-end*, bundel kalibrasi `CALIB-PREMACHINING-V2-BEST-RAW-20261207` diaktifkan pada kontainer `traceability-inference-server` (`GET /health` -> `UP`), konfigurasi versi **`v2`** diterbitkan dengan pemeriksaan kesehatan server aktif pada `traceability-application-server`, kemudian seluruh observasi telemetri asli `rfid_raw_observations` (`TAG #05` sepanjang rangkaian `U07 → U08 → U09 → U06 → U03 → U02 → U01 → U04 → U05` tanggal `7 Desember 2026`, `TAG #10` tanggal `7 Desember 2026`, dan `TAG #09` tanggal `2 Desember 2026`) diproses melalui `InferContinuousCoordinatesAction` ke endpoint `POST /api/v1/spatial/infer-coordinate`.

### 3.1 Re-Inferensi Sekuensial Data Uji `U01–U09` (`TAG #05`, `7 Desember 2026`)

| Urutan & Titik Uji | *Ground Truth* $(x, y)$ (`m`) | Jumlah Bacaan `[P1, P2, P3]` | `TM20` RSSI `[P1, P2, P3]` (`dBm`) | Koordinat Sistem $(\hat{x}, \hat{y})$ (`m`) | Discrepancy $\sqrt{f}$ (`m`) | Status Sistem |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `#1` · `U07` | `(1,10; 3,70)` | `[631, 646, 645]` | `[-73,83; -73,35; -73,50]` | *Ditolak* (`EXCEEDED_RESIDUAL_TOLERANCE`) | `2,353` (`> 2,26`) | `FAILED` |
| `#2` · `U08` | `(2,20; 3,70)` | `[962, 988, 981]` | `[-72,52; -72,11; -71,88]` | *Ditolak* (`EXCEEDED_RESIDUAL_TOLERANCE`) | `2,914` (`> 2,26`) | `FAILED` |
| `#3` · `U09` | `(3,30; 3,70)` | `[948, 550, 224]` | `[-75,53; -75,80; -76,78]` | `(1,671; 4,315)` | `0,564` | `TERKINI` |
| `#4` · `U06` | `(3,30; 4,80)` | `[1155, 756, 948]` | `[-75,05; -76,18; -75,79]` | `(2,113; 4,130)` | `1,151` | `TERKINI` |
| `#5` · `U03` | `(3,30; 5,90)` | `[1412, 1342, 1389]` | `[-76,53; -76,75; -76,49]` | `(2,094; 4,197)` | `0,281` | `TERKINI` |
| `#6` · `U02` | `(2,20; 5,90)` | `[917, 980, 998]` | `[-74,75; -74,79; -74,14]` | `(2,136; 4,454)` | `1,749` | `TERKINI` |
| `#7` · `U01` | `(1,10; 5,90)` | `[1065, 934, 1053]` | `[-74,44; -75,05; -74,70]` | `(2,080; 4,364)` | `1,831` | `TERKINI` |
| `#8` · `U04` | `(1,10; 4,80)` | `[1166, 1166, 1167]` | `[-73,19; -73,30; -73,10]` | *Tertahan di* `(2,080; 4,364)` | `2,444` (`> 2,26`) | `TERTAHAN` |
| `#9` · `U05` | `(2,20; 4,80)` | `[1064, 891, 1059]` | `[-76,46; -77,03; -76,75]` | **`(2,114; 4,066)`** | **`0,255`** | **`TERKINI`** |

Hasil eksekusi *pipeline* Laravel hingga FastAPI di atas cocok hingga tiga angka di belakang koma terhadap perhitungan analitik teraudit pada [`04-grid-3x3-evaluation-summary.md`](04-grid-3x3-evaluation-summary.md), serta mendemonstrasikan mekanisme *fail-closed* secara nyata saat titik `U04` ($\sqrt{f} = 2{,}444\text{ m} > 2{,}26\text{ m}$) ditahan pada posisi valid `U01` sebelum kembali diperbarui di `U05` (`(2,114; 4,066) m`). Selain itu, re-inferensi jendela 3-*port* valid terakhir untuk `TAG #10` (`7 Desember 2026`) menempatkan pin pada `(3,605; 4,016) m` ($\sqrt{f} = 1{,}210\text{ m}$) dan `TAG #09` (`2 Desember 2026`) pada `(2,439; 4,355) m` ($\sqrt{f} = 2{,}053\text{ m}$).

### 3.2 *Screenshot* Verifikasi Antarmuka Sistem *Traceability*

![Halaman Konfigurasi dan Model Spasial Versi 2 pada Sistem Traceability](../charts/system-ui/01_konfigurasi_model_spasial.png)

Tangkapan layar `/pre-machining/configuration` menunjukkan `Konfigurasi Aktif v2` dengan status server inferensi **`ONLINE`**, metode `LDPL_LLS` terikat langsung pada bundel **`CALIB-PREMACHINING-V2-BEST-RAW-20261207`**, interval `2500 ms` (`Nominal: 2.5s`), ketiga koordinat survei `Ant-RC05 (RHCP)` dengan $L = 3{,}00\text{ m}$ dan $z_{\text{ant}} = 1{,}45\text{ m}$, ringkasan metrik *benchmark* (`RMSE: 1.455 m`, `MAE: 1.397 m`, `Sampel: 9 titik`), serta tabel jejak audit versi `v2 (AKTIF)` dan `v1 (ARSIP)`.

![Tampilan Peta 2D Area Pre-Machining Hasil Re-Inferensi Model BEST_RAW + TM20](../charts/system-ui/02_monitoring_peta_2d.png)

Tangkapan layar `/pre-machining/monitoring` memvisualisasikan denah aktif $13{,}00\text{ m} \times 7{,}00\text{ m}$ lengkap pada sumbu $X$ (`0m–13m`) dan $Y$ (`0m–7m`), segitiga antena *Setup v2* beserta pola radiasi `Ant-RC05` ($80^\circ$ HPBW), interval pembaruan `Auto: 2.5s`, kartu filter segitiga $L = 3{,}00\text{ m}$, serta ketiga pin tag lapangan hasil re-inferensi aktual (`TAG #05` di `(2,11; 4,07) m`, `TAG #09` di `(2,44; 4,36) m`, dan `TAG #10` di `(3,60; 4,02) m`) yang tampil tertata tanpa tumpang tindih label. Karena seluruh data berasal dari pengujian lapangan historis tanggal `2` dan `7 Desember 2026` (melampaui batas *timeout* `30 detik` terhadap waktu eksekusi sistem `11 Desember 2026`), mekanisme penjadwalan otomatis menampilkan status `Posisi Ditahan` (`STALE`) secara konsisten sesuai aturan siklus koordinat tanpa merekayasa *timestamp* pembacaan.

![Panel Drawer Detail Part TAG #05 dengan Provenansi Kalibrasi dan Riwayat Koordinat](../charts/system-ui/03_monitoring_drawer_detail_part.png)

Tangkapan layar panel *slide-over drawer* `CoordinatePartDrawer` pada `TAG #05` memverifikasi judul `Part Belum Terdaftar - TAG #05`, estimasi koordinat final `U05` sebesar **`KOORDINAT X: 2.114 m`** dan **`KOORDINAT Y: 4.066 m`** (galat Euclidean `0,738 m` terhadap titik referensi `(2,20; 4,80) m`), visualisasi RSSI per antena dari `10` sampel terakhir di sekitar jendela inferensi (`Antena 1: -76.9 dBm`, `Antena 2: -77.4 dBm`, `Antena 3: -77.2 dBm`), label provenansi **`Versi Kalibrasi Aktif: CALIB-PREMACHINING-V2-BEST-RAW-20261207`**, fokus peta pada perbesaran `250%` tanpa garis pergerakan historis bawaan, serta tabel `RIWAYAT KOORDINAT TERBARU (15)`.

### 3.3 Katalog *Screenshot* Per Titik Uji `U01–U09` (`TAG #05`, Terisolasi)

Untuk memvalidasi respons antarmuka pada masing-masing dari `9` titik uji grid `3×3`, seluruh titik `U01–U09` dire-inferensi secara terisolasi (`TAG #05` tunggal) ke dalam sistem *Traceability* menggunakan bundel `CALIB-PREMACHINING-V2-BEST-RAW-20261207`. Keenam titik yang memenuhi gerbang residual $\epsilon_{\max} = 2{,}26\text{ m}$ (`U01`, `U02`, `U03`, `U05`, `U06`, `U09`) menampilkan pin `Terbaca Aktif` (`TERKINI`), titik `U04` ($\sqrt{f} = 2{,}444\text{ m}$) yang diuji setelah `U01` memperlihatkan mekanisme `Posisi Ditahan` (`TERTAHAN` pada koordinat `U01`), sedangkan pengujian terisolasi `U07` ($\sqrt{f} = 2{,}353\text{ m}$) dan `U08` ($\sqrt{f} = 2{,}914\text{ m}$) tanpa posisi awal memvalidasi perilaku *fail-closed* (`0` pin tanpa memunculkan koordinat semu `(0,0)`).

![Tampilan Sistem pada Titik Uji U01](../charts/system-ui/u01_monitoring_tag05.png)

*`U01` (`1,10; 5,90 m`)*: lolos gerbang ($\sqrt{f} = 1{,}831\text{ m}$), tampil `Terbaca Aktif` pada **`(2,080; 4,364) m`** (`e_k = 1,822 m`).

![Tampilan Sistem pada Titik Uji U02](../charts/system-ui/u02_monitoring_tag05.png)

*`U02` (`2,20; 5,90 m`)*: lolos gerbang ($\sqrt{f} = 1{,}749\text{ m}$), tampil `Terbaca Aktif` pada **`(2,136; 4,454) m`** (`e_k = 1,447 m`).

![Tampilan Sistem pada Titik Uji U03](../charts/system-ui/u03_monitoring_tag05.png)

*`U03` (`3,30; 5,90 m`)*: lolos gerbang ($\sqrt{f} = 0{,}281\text{ m}$), tampil `Terbaca Aktif` pada **`(2,094; 4,197) m`** (`e_k = 2,087 m`).

![Tampilan Sistem pada Titik Uji U04](../charts/system-ui/u04_monitoring_tag05.png)

*`U04` (`1,10; 4,80 m`)*: ditolak gerbang ($\sqrt{f} = 2{,}444\text{ m} > 2{,}26\text{ m}$), status bertransisi ke **`Posisi Ditahan`** dengan mempertahankan koordinat valid `U01` (`(2,080; 4,364) m`) serta mencatat `Gagal Dibaca` pada riwayat.

![Tampilan Sistem pada Titik Uji U05](../charts/system-ui/u05_monitoring_tag05.png)

*`U05` (`2,20; 4,80 m`)*: lolos gerbang ($\sqrt{f} = 0{,}255\text{ m}$), tampil `Terbaca Aktif` pada **`(2,114; 4,066) m`** (`e_k = 0,738 m`, sub-meter).

![Tampilan Sistem pada Titik Uji U06](../charts/system-ui/u06_monitoring_tag05.png)

*`U06` (`3,30; 4,80 m`)*: lolos gerbang ($\sqrt{f} = 1{,}151\text{ m}$), tampil `Terbaca Aktif` pada **`(2,113; 4,130) m`** (`e_k = 1,363 m`).

![Tampilan Sistem pada Titik Uji U07](../charts/system-ui/u07_monitoring_tag05.png)

*`U07` (`1,10; 3,70 m`)*: ditolak gerbang pada pengujian terisolasi ($\sqrt{f} = 2{,}353\text{ m} > 2{,}26\text{ m}$), peta tetap kosong (`Total Part Terpantau: 0`, bebas pin semu).

![Tampilan Sistem pada Titik Uji U08](../charts/system-ui/u08_monitoring_tag05.png)

*`U08` (`2,20; 3,70 m`)*: ditolak gerbang pada pengujian terisolasi ($\sqrt{f} = 2{,}914\text{ m} > 2{,}26\text{ m}$), peta tetap kosong (`Total Part Terpantau: 0`, bebas pin semu).

![Tampilan Sistem pada Titik Uji U09](../charts/system-ui/u09_monitoring_tag05.png)

*`U09` (`3,30; 3,70 m`)*: lolos gerbang ($\sqrt{f} = 0{,}564\text{ m}$), tampil `Terbaca Aktif` pada **`(1,671; 4,315) m`** (`e_k = 1,741 m`).

---
Kembali ke: [Subbab 4: Evaluasi Grid 2D 3×3](04-grid-3x3-evaluation-summary.md) | [Hub Paket Skripsi](../README.md)
