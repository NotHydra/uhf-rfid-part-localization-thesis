# Dokumentasi Pengujian & Kalibrasi Empiris Lapangan UHF RFID
### Area Pre-Machining PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$)

Dokumentasi ini memuat seluruh data telemetri mentah, laporan analisis statistik, grafik peluruhan daya (*path loss*), foto instrumen fisik, dan model empiris Log-Distance Path Loss (LDPL) hasil pengujian langsung di bengkel *Pre-Machining* PT Komatsu Remanufacturing Asia (PT KRA).

> [!TIP]
> **Ringkasan Asistensi & Usulan Revisi**: Ringkasan bimbingan: [`RINGKASAN-ASISTENSI-DOSEN.md`](RINGKASAN-ASISTENSI-DOSEN.md). Usulan revisi (`PROPOSED`: `3,00×3,00 m`, URA4 lantai bawah `A2`, `z_ant = 1,45 m`, *downtilt* `30°`, `z_tag ≈ 0,30 m`, kabel `3 m` vs `5 m`): [`RANCANGAN-SETUP-REVISI-PROPOSED.md`](RANCANGAN-SETUP-REVISI-PROPOSED.md) & SOP 6 langkah: [`sop-pengukuran-setup-proposed/README.md`](sop-pengukuran-setup-proposed/README.md).

---

## 1. Arsitektur & Parameter Fisik Lapangan

Pengujian lapangan ini mengimplementasikan **Profile A (Undergraduate Thesis / TA Scope)** untuk pelokalisasian koordinat kontinu 2D $(x,y)$ berbasis trilaterasi deterministik LDPL + *Linear Least Squares* (LLS) dengan *Truncated Mean Filtering* ($\alpha = 0{,}20$, $M_{\min} = 5$):

- **Dimensi Area Uji**: $13{,}00\text{ m} \times 7{,}00\text{ m}$ (luas $91{,}00\text{ m}^2$) dibatasi marka cat kuning lantai bengkel terbuka (*open workshop bay*).
- **Perangkat Pembaca (Reader)**: Chainway URA4 4-Port Fixed RFID Reader (Android 13, Qualcomm 8-Core, `device_identifier = 5c571638`).
  - Daya RF: $30{,}0\text{ dBm}$ (maksimum regulasi Indonesia / ETSI/FCC).
  - Parameter Gen2: Sesi S1, *Dynamic* Q-value = 4, *Inventory Scan Interval* = 100 ms.
  - Antarmuka Jaringan: Tailscale VPN (`ip-lokal-ura4`) via Wi-Fi internal, MQTT 5 mTLS ke Mosquitto (`mqtt-broker-internal:8883`).
- **Antena Pembaca**: 3 unit Chainway Ant-RC05 (5 dBi RHCP, *beamwidth* resmi $80^\circ\text{ H} \times 70^\circ\text{ E}$) terpasang pada tiang perimeter/kolom baja barat laut:
  - Kabel: Koaksial *low-loss* $5\text{ m}$ ($L_{\text{cable}} = 5\text{ m}$) pada setiap port.
  - Elevasi Antena: $z_{\text{ant}} = 0{,}60\text{ m}$ seragam.
  - Segitiga Geometri Antena: Siku-siku sama kaki dengan panjang sisi siku-siku $L = 3{,}40\text{ m}$:
    - **Antena 1 (Port 1)**: $(0{,}20\text{ m}, 3{,}40\text{ m})$, sudut azimut $+45^\circ$.
    - **Antena 2 (Port 2)**: $(0{,}20\text{ m}, 6{,}80\text{ m})$, sudut azimut $-45^\circ$.
    - **Antena 3 (Port 3)**: $(3{,}60\text{ m}, 6{,}80\text{ m})$, sudut azimut $225^\circ$.
- **Transponder Target**: *On-metal* UHF RFID Tag terpasang pada *part-associated tag carrier* (laminasi berbingkai kuning) di atas *part* baja berat:
  - EPC Target: `E280689400004035E34544F1` (**TAG #05**).
  - Elevasi Tag: $z_{\text{tag}} \approx 0{,}30\text{ m}$ (menghadap ke atas untuk visibilitas omnidirectional $360^\circ$ ke ketiga antena).

---

## 2. Struktur Direktori

Direktori `field-documentation/` dikelompokkan secara terstruktur ke dalam 4 subfolder fungsional:

```
field-documentation/
├── AGENTS.md                               <- Kontrak kerja DOX lokal & integritas data
├── README.md                               <- Panduan utama & indeks navigasi ini
├── RANCANGAN-SETUP-REVISI-PROPOSED.md      <- Usulan rancangan revisi setup (PROPOSED, 27 Nov 2026)
├── sop-pengukuran-setup-proposed/          <- SOP 6 langkah pengukuran, penandaan, kalibrasi 1D, & ilustrasi (PROPOSED)
│   ├── AGENTS.md                           <- Kontrak DOX lokal SOP pengukuran
│   ├── README.md                           <- Panduan step-by-step (Langkah 1–6) & tabel checksum
│   └── images/                             <- 6 ilustrasi skematik resolusi tinggi (step_01..step_06)
├── RINGKASAN-ASISTENSI-DOSEN.md            <- Ringkasan eksekutif & visual inti untuk bimbingan TA
├── reports/                                <- Laporan analisis modular per antena & tahap
│   ├── README.md
│   ├── antena-1/                           <- Hub & 3 modul analisis (<26 KB); raw data eksklusif di datasets/
│   ├── antena-2/                           <- Hub & 3 modul analisis (<15 KB); raw data eksklusif di datasets/
│   ├── antena-3/                           <- Hub & 3 modul analisis (<21 KB); raw data eksklusif di datasets/
│   ├── evaluasi-2d-diagnostik-20261124/    <- Arsip diagnostik port, OOM ingress & grid 3×3 (24 Nov 2026)
│   ├── evaluasi-2d-diagnostik-20261127/    <- Arsip diagnostik tripod TAG #04 & safety-net T01–T09 (27 Nov 2026)
│   └── validasi-tahap1-setup-proposed-20261202-20261203/ <- Survei L=3,00 m, Cek 2 RF, & lulus Tahap 1 (2–3 Des)
├── datasets/                               <- Dataset mentah & riwayat telemetri RFID (*.csv)
│   ├── raw_antena1..3_*.csv                           <- 9 CSV kalibrasi 1D A1–A3 (full, segments, transition)
│   ├── raw_eval2d_diagnostik_20261124_*.csv           <- 3 CSV diagnostik 24 Nov (tag05, all_epcs, pretest)
│   ├── ..._diagnostik_20261127_1440_1700_wita_*.csv   <- 4 CSV sesi 27 Nov (tag04, tag05, all_epcs, hist)
│   └── ..._validasi_tahap1_20261202..03_*.csv         <- 6 CSV sesi 2–3 Des (raw all_epcs/tag05 & hist)
├── charts/                                 <- Grafik visualisasi analitis resolusi tinggi (*.png)
│   ├── antena1_*.png / antena2_*.png / antena3_*.png  <- Set 4 grafik per antena (12 file PNG)
│   ├── asistensi_01..03_*.png                         <- 3 grafik ringkas untuk presentasi asistensi dosen
│   ├── eval2d_diagnostik_20261124_*.png               <- 3 grafik diagnostik 24 Nov 2026
│   ├── eval2d_diagnostik_20261127_*.png               <- 3 grafik diagnostik tripod & part 27 Nov 2026
│   ├── setup_revisi_proposed_20261127.png             <- Denah 2D aman & tampak samping Z usulan revisi (27 Nov)
│   ├── validasi_tahap1_2026120*.png                   <- 4 grafik/diagram RF Cek 2, part baja, & sudut Tahap 1 (2–3 Des)
│   └── ilustrasi_langkah_01..18_2026120*.png          <- 18 skematik 2D per langkah uji Hari 1 & 2 (lihat subbab 03)
└── photos/                                 <- Foto instrumen, penandaan, & kalibrasi (49 file *.jpg)
    ├── antena-1..3-setup-01..03.jpg        <- Setup fisik Antena 1–3, konektor, & segitiga L = 3,40 m
    ├── antena-1..3-penandaan-*.jpg         <- Penandaan meteran lantai kalibrasi Antena 1–3
    ├── antena-1..3-kalibrasi-*.jpg         <- Uji penempatan titik kalibrasi Antena 1–3
    ├── part-tag-carrier-setup-01.jpg       <- Pemasangan tag carrier di atas part baja
    └── uji-baca-4-tag-lantai-01..03.jpg    <- Uji sensitivitas pembacaan awal 4 tag di lantai
office-experiments/                         <- Eksperimen meja kantor/bench (NOT_FOR_THESIS)
├── AGENTS.md / README.md / *.md            <- Guardrail eksklusi & indeks pengujian non-Pre-Machining
└── datasets/                               <- Snapshot CSV telemetri uji meja kantor
```

---

## 3. Indeks Laporan Eksperimen & Kalibrasi (`reports/`)

| Dokumen Laporan | Objek Pengujian | Titik Jarak | Sampel Bersih | Parameter Terkalibrasi | Metrik Evaluasi | Status |
| :--- | :--- | :---: | :---: | :--- | :--- | :---: |
| [antena-1/README.md](reports/antena-1/README.md) | Antena 1 (`Port 1`) | 6 titik (`1,00–4,00 m`) | 1.528 sampel (dari 38.447 total) | $\text{RSSI}_{0,1} = -71{,}91\text{ dBm}$<br>$n_1 = 0{,}788$ | $R^2 = 0{,}8644$<br>$\text{MAE} = 0{,}382\text{ m}$<br>$\text{RMSE} = 0{,}458\text{ m}$ | **FINAL** |
| [antena-2/README.md](reports/antena-2/README.md) | Antena 2 (`Port 2`) | 6 titik (`1,00–4,00 m`) | 1.109 sampel (dari 3.122 total) | $\text{RSSI}_{0,2} = -77{,}71\text{ dBm}$<br>$n_2 = 0{,}219$ | $R^2 = 0{,}5562$<br>$\text{MAE} = 0{,}772\text{ m}$<br>$\text{RMSE} = 1{,}006\text{ m}$ | **FINAL** |
| [antena-3/README.md](reports/antena-3/README.md) | Antena 3 (`Port 3`) | 6 titik (`1,00–4,00 m`) + 3 uji 1D (`T1–T3`) | 23.091 sampel bersih (dari 94.968 total) | $\text{RSSI}_{0,3} = -75{,}09\text{ dBm}$<br>$n_3 = 0{,}315$ *(Model A)* | $R^2 = 0{,}1421$<br>$\text{MAE} = 2{,}826\text{ m}$<br>$\text{RMSE} = 4{,}871\text{ m}$ | **FINAL** |
| [evaluasi-2d-diagnostik-20261124/README.md](reports/evaluasi-2d-diagnostik-20261124/README.md) | Diagnostik Port & Grid 2D `3×3` (`24 Nov`) | 9 titik grid `3×3` (`3,40×3,40 m`, `T01–T09`) | 7.646 baris `TAG #05` (`4` segmen 3-*port*) | `CALIB-PREMACHINING-FIELD-20261117` vs. Ruang Bebas | LDPL MAE `64,045 m` / Free-Space **`1,481 m`** | **DIAGNOSTIK** |
| [evaluasi-2d-diagnostik-20261127/README.md](reports/evaluasi-2d-diagnostik-20261127/README.md) | Diagnostik Tripod & `T01–T09` *Part* (`27 Nov`) | 6 titik tripod `TAG #04` + 9 titik `TAG #05` (`5 mnt T05`) | 75.229 *raw* sesi sore (`4` segmen 3-*port*) | `CALIB-PREMACHINING-FIELD-20261117` vs. Ruang Bebas | LDPL MAE `10,662 m` (`T04: 1,972 m`) / RB **`1,464 m`** | **DIAGNOSTIK** |
| [validasi-tahap1-setup-proposed-20261202-20261203/README.md](reports/validasi-tahap1-setup-proposed-20261202-20261203/README.md) | Survei `L=3,00 m`, RF Cek 2, & `Tahap 1` (`2–3 Des`) | Segitiga `A1–A3` + `U05/U09/U07/U01/U03` | `147.948` *raw* (`37.577` `TAG #05`, `81.519` fase) | `Mode 8 / Miller-8 / S0`, `A1↔A3 = 4,241 m` | `5,40–6,50 Hz/port`, `SD 0,19–0,87 dB` | **TAHAP 1 LULUS** |
| *(Mendatang)* `evaluasi-2d/README.md` | Validasi Final 2D | Grid `3×3` / `15` titik | 2,5–3 mnt / titik | *Bundle 3-Antena Terkalibrasi Ulang* | Galat Euklides ($e_k$), MAE, RMSE, Presisi ($s_x, s_y$) | *Direncanakan* |

---

## 4. Katalog Dataset Mentah Telemetri (`datasets/`)

Seluruh data diekspor langsung dari tabel `rfid_raw_observations` basis data PostgreSQL (`traceability-postgres`).

| Nama File Dataset | Ukuran | Jumlah Baris | Rentang Waktu (WITA) | Cakupan & Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| [raw_antena1_full_timeline_1255_1502_wita.csv](datasets/raw_antena1_full_timeline_1255_1502_wita.csv) | 4,54 MB | 38.447 baris | `12:55:00–15:02:54` | Rekaman lengkap tanpa filter Port 1 TAG #05 sepanjang sesi kalibrasi siang. |
| [raw_antena1_experiment_segments.csv](datasets/raw_antena1_experiment_segments.csv) | 538 KB | 3.954 baris | `13:00:00–14:55:11` | Data observasi yang telah dilabeli 19 `segment_id`, `status`, dan `distance_m`. |
| [raw_antena1_transition_only.csv](datasets/raw_antena1_transition_only.csv) | 3,80 MB | 34.493 baris | `12:55:00–15:02:54` | Data observasi saat transisi, diskusi, dan pergeseran palet antar-titik ukur. |
| [raw_antena2_full_timeline_1618_1702_wita.csv](datasets/raw_antena2_full_timeline_1618_1702_wita.csv) | 368 KB | 3.122 baris | `16:18:38–17:02:00` | Rekaman lengkap Port 2 TAG #05 sepanjang sesi kalibrasi sore (termasuk insiden URA4). |
| [raw_antena2_experiment_segments.csv](datasets/raw_antena2_experiment_segments.csv) | 215 KB | 1.775 baris | `16:18:38–17:01:25` | Observasi Port 2 berlabel 9 segmen uji (`FINAL_KALIBRASI` dan `TIDAK_DIGUNAKAN`). |
| [raw_antena2_transition_only.csv](datasets/raw_antena2_transition_only.csv) | 153 KB | 1.347 baris | `16:20:31–16:59:06` | Observasi Port 2 selama masa pemindahan part dan jeda antar-titik kalibrasi. |
| [raw_antena3_full_timeline_1436_1632_wita.csv](datasets/raw_antena3_full_timeline_1436_1632_wita.csv) | 10,83 MB | 94.968 baris | `14:36:12–16:32:48` | Rekaman lengkap Port 3 TAG #05 sepanjang sesi kalibrasi & uji 1D (`17 Nov 2026`). |
| [raw_antena3_experiment_segments.csv](datasets/raw_antena3_experiment_segments.csv) | 8,96 MB | 62.762 baris | `14:36:12–16:32:29` | Observasi Port 3 berlabel 12 segmen (`FINAL_KALIBRASI`, `TIDAK_DIGUNAKAN`, `UJI_PREDIKSI_1D`). |
| [raw_antena3_transition_only.csv](datasets/raw_antena3_transition_only.csv) | 3,67 MB | 32.206 baris | `15:26:41–16:32:48` | Observasi Port 3 selama perpindahan palet, jeda pengukuran, dan pasca-*pickup* akhir `T3`. |
| [raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv](datasets/raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv) | 872 KB | 7.646 baris | `17:22:09–17:45:30` | Rekaman target `TAG #05` (`24 Nov 2026`) selama eksekusi diagnostik 9 titik `T01–T09`. |
| [raw_eval2d_diagnostik_20261124_1722_1745_wita_all_epcs.csv](datasets/raw_eval2d_diagnostik_20261124_1722_1745_wita_all_epcs.csv) | 1,18 MB | 10.365 baris | `17:22:09–17:45:30` | Gabungan `TAG #05` (`7.646`) dan *background* `TAG #10` (`2.719` baris, mayoritas Port 3). |
| [raw_eval2d_diagnostik_20261124_1445_1721_wita_pretest_all_epcs.csv](datasets/raw_eval2d_diagnostik_20261124_1445_1721_wita_pretest_all_epcs.csv) | 20,35 MB | 178.502 baris | `14:45:00–17:21:59` | Telemetri prapengujian: isolasi `50 cm`, tukar kabel `P1↔P3`, dan pelacakan `TAG #04`. |
| [raw_eval2d_diagnostik_20261127_1440_1700_wita_tag04_tripod.csv](datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_tag04_tripod.csv) | 5,89 MB | 50.804 baris | `14:40:00–17:00:00` | Uji diagnostik ketinggian tripod `TAG #04` (`z ≈ 0,60 m`) pada `27 Nov 2026`. |
| [raw_eval2d_diagnostik_20261127_1440_1700_wita_tag05_part.csv](datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_tag05_part.csv) | 2,20 MB | 18.980 baris | `14:40:00–17:00:00` | Rekaman *safety-net* `TAG #05` *part* logam `T01–T09` dan tahan statis `5 mnt T05`. |
| [raw_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv](datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv) | 8,73 MB | 75.229 baris | `14:40:00–17:00:00` | Gabungan seluruh 9 EPC aktif sesi sore `27 Nov` (termasuk `3.604` `TAG #10`). |
| [hist_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv](datasets/hist_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv) | 2,70 MB | 13.307 baris | `14:40:00–17:00:00` | Riwayat inferensi koordinat PostgreSQL sesi sore (`4.633 CURRENT` / `8.658 FAILED`). |
| [raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv](datasets/raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv) | 13,58 MB | 116.654 baris | `2 Des 11:29–17:41` | *Raw* Hari-1 (`12` EPC, `50.240` fase); subset [tag05_part](datasets/raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv) (`12.815`) & [hist](datasets/hist_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv) (`44.350`). |
| [raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv](datasets/raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv) | 3,74 MB | 31.294 baris | `3 Des 11:04–12:04` | *Raw* `Tahap 1` (`31.279` fase); subset [tag05_part](datasets/raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv) (`24.762`) & [hist](datasets/hist_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv) (`7.857`). |

---

## 5. Katalog Grafik Analitis (`charts/`)

| File Grafik | Ukuran | Antena | Tipe Visualisasi & Analisis |
| :--- | :---: | :---: | :--- |
| [antena1_full_timeline_rssi.png](charts/antena1_full_timeline_rssi.png) | 186 KB | A1 | *Timeline* 38.447 baris Port 1 (`12:55–15:02 WITA`). |
| [antena1_raw_rssi_boxplot_and_trimming.png](charts/antena1_raw_rssi_boxplot_and_trimming.png) | 105 KB | A1 | *Boxplot* RSSI mentah, batas $\alpha=0{,}20$, & *truncated mean* 19 segmen. |
| [antena1_ldpl_regression_comparison.png](charts/antena1_ldpl_regression_comparison.png) | 198 KB | A1 | Fitting OLS LDPL vs $\log_{10}(d/d_0)$ dan kurva ruang bebas. |
| [antena1_distance_prediction_and_1d_tests.png](charts/antena1_distance_prediction_and_1d_tests.png) | 147 KB | A1 | Galat prediksi jarak in-sample 6 titik & uji 1D `T1–T3`. |
| [antena2_full_timeline_rssi.png](charts/antena2_full_timeline_rssi.png) | 141 KB | A2 | *Timeline* 3.122 baris Port 2 (`16:18–17:02 WITA`). |
| [antena2_raw_rssi_boxplot_and_trimming.png](charts/antena2_raw_rssi_boxplot_and_trimming.png) | 75 KB | A2 | *Boxplot* RSSI mentah, insiden URA4, & *truncated mean*. |
| [antena2_ldpl_regression_comparison.png](charts/antena2_ldpl_regression_comparison.png) | 155 KB | A2 | Fitting OLS LDPL A2 & anomali pantulan $2{,}50\text{ m}$. |
| [antena2_distance_prediction_and_1d_tests.png](charts/antena2_distance_prediction_and_1d_tests.png) | 120 KB | A2 | Rekonstruksi jarak 6 titik & perbandingan galat vs ruang bebas. |
| [antena3_full_timeline_rssi.png](charts/antena3_full_timeline_rssi.png) | 263 KB | A3 | *Timeline* 94.968 baris Port 3 (`14:36–16:32 WITA`) `F1.0–F4.0` & `T1–T3`. |
| [antena3_raw_rssi_boxplot_and_trimming.png](charts/antena3_raw_rssi_boxplot_and_trimming.png) | 159 KB | A3 | *Boxplot* RSSI mentah & *truncated mean* 12 segmen Antena 3. |
| [antena3_ldpl_regression_comparison.png](charts/antena3_ldpl_regression_comparison.png) | 224 KB | A3 | Regresi Model A ($n=0{,}315$), 4 varian pembanding, & overlay `T1–T3`. |
| [antena3_distance_prediction_and_1d_tests.png](charts/antena3_distance_prediction_and_1d_tests.png) | 150 KB | A3 | Prediksi jarak & uji buta 1D (`T1=3,25 m`, `T2=2,75 m`, `T3=1,75 m`). |
| [eval2d_diagnostik_20261124_grid_3x3.png](charts/eval2d_diagnostik_20261124_grid_3x3.png) | 406 KB | 3 Antena | Tata letak optimal grid 9 titik simetris `3×3` ($g=1{,}20\text{ m}$) dalam zona observasi `3,40×3,40 m`. |
| [eval2d_diagnostik_20261124_timeline_rssi.png](charts/eval2d_diagnostik_20261124_timeline_rssi.png) | 578 KB | 3 Antena | *Timeline* `7.646` observasi RSSI mentah `TAG #05` (`Port 1–3`) sepanjang `T01–T09` (`24 Nov 2026`). |
| [eval2d_diagnostik_20261124_lls_vs_freespace.png](charts/eval2d_diagnostik_20261124_lls_vs_freespace.png) | 294 KB | 3 Antena | Peta LLS 2D *offline* & grafik logaritmik $e_k$ (`LDPL MAE 64,045 m` vs. `Ruang Bebas MAE 1,481 m`). |
| [eval2d_diagnostik_20261127_tag04_tripod_vs_tag05_coverage.png](charts/eval2d_diagnostik_20261127_tag04_tripod_vs_tag05_coverage.png) | 291 KB | 3 Antena | Komparasi keterbacaan `3×3` (`24 Nov` vs. `27 Nov` tripod `TAG #04` & *part* `TAG #05`). |
| [eval2d_diagnostik_20261127_timeline_rssi.png](charts/eval2d_diagnostik_20261127_timeline_rssi.png) | 929 KB | 3 Antena | *Timeline* RSSI `27 Nov` sesi tripod `TAG #04` dan *part* `TAG #05` (`T01–T09` + `T05` 5 mnt). |
| [eval2d_diagnostik_20261127_lls_vs_freespace_offline.png](charts/eval2d_diagnostik_20261127_lls_vs_freespace_offline.png) | 247 KB | 3 Antena | Peta & grafik galat $e_k$ LLS *offline* `27 Nov` (`LDPL MAE 10,662 m` vs. `Ruang Bebas 1,464 m`). |
| [asistensi_01_kalibrasi_1d_ringkas.png](charts/asistensi_01_kalibrasi_1d_ringkas.png) | 242 KB | 3 Antena | Grafik ringkas kalibrasi 1D (`Antena 1–3`) untuk presentasi asistensi dosen pembimbing. |
| [asistensi_02_layout_grid_3x3.png](charts/asistensi_02_layout_grid_3x3.png) | 207 KB | 3 Antena | Peta ringkas zona aman `3×3`, jalur *forklift*, dan status keterbacaan `T01–T09` untuk asistensi. |
| [asistensi_03_perbandingan_galat_2d.png](charts/asistensi_03_perbandingan_galat_2d.png) | 251 KB | 3 Antena | Peta posisi (Ruang Bebas & LDPL terkalibrasi) serta grafik galat 2D untuk asistensi. |
| [setup_revisi_proposed_20261127.png](charts/setup_revisi_proposed_20261127.png) | 612 KB | 3 Antena | Cetak biru usulan revisi (`PROPOSED`): `3,00×3,00 m`, URA4 lantai bawah `A2`, `z = 1,45 m`, *downtilt* `30°`. |
| [validasi_tahap1_20261202_cek2_rf_tuning_dan_fase.png](charts/validasi_tahap1_20261202_cek2_rf_tuning_dan_fase.png) | 870 KB | 3 Antena | *Timeline* Hari-1 (`2 Des`), pemulihan `Port 2` pasca-Cek 2, & sudut fase `0–359°` ([pola radiasi](charts/validasi_tahap1_20261202_pola_radiasi_dan_orientasi_tag.png)). |
| [validasi_tahap1_20261202_terobosan_part_baja_tag05.png](charts/validasi_tahap1_20261202_terobosan_part_baja_tag05.png) | 674 KB | 3 Antena | Terobosan *part* baja (`935/935/937`), [sudut `Tahap 1`](charts/validasi_tahap1_20261203_cakupan_sudut_dan_orientasi.png), & [18 skematik langkah](reports/validasi-tahap1-setup-proposed-20261202-20261203/03-katalog-ilustrasi-langkah-uji.md). |

---

## 6. Katalog Foto Dokumentasi Fisik (`photos/`)

### 6.1 Setup Instrumen, *Tag Carrier*, & Uji Baca Awal (`13 Foto`)

| File Foto | Ukuran | Objek & Perspektif | Keterangan Fisik |
| :--- | :---: | :--- | :--- |
| [antena-1-setup-01.jpg](photos/antena-1-setup-01.jpg) | 74 KB | Antena 1 pada tiang perimeter | Ketinggian $z = 0{,}60\text{ m}$, sudut elevasi datar, kabel koaksial $5\text{ m}$. |
| [antena-1-setup-02.jpg](photos/antena-1-setup-02.jpg) | 92 KB | Antena 1 sudut diagonal | Orientasi azimut $+45^\circ$ mengarah ke tengah area kerja *Pre-Machining*. |
| [antena-1-setup-03.jpg](photos/antena-1-setup-03.jpg) | 60 KB | Detail konektor Antena 1 | Konektor TNC/SMA berpelindung dan klem dudukan tiang. |
| [antena-2-setup-01.jpg](photos/antena-2-setup-01.jpg) | 83 KB | Antena 2 pada tiang perimeter | Ketinggian $z = 0{,}60\text{ m}$, sudut azimut $-45^\circ$ di koordinat $(0{,}20, 6{,}80)$. |
| [antena-2-setup-02.jpg](photos/antena-2-setup-02.jpg) | 100 KB | Antena 2 perspektif frontal | Menghadap ke arah tenggara melintasi zona uji. |
| [antena-2-setup-03.jpg](photos/antena-2-setup-03.jpg) | 65 KB | Antena 2 terhadap lantai kerja | Menunjukkan batas marka garis kuning $9\text{ cm}$ di lantai bengkel. |
| [antena-3-setup-01.jpg](photos/antena-3-setup-01.jpg) | 85 KB | Antena 3 pada tiang perimeter | Koordinat $(3{,}60, 6{,}80)$, azimut $225^\circ$ (menghadap barat daya). |
| [antena-3-setup-02.jpg](photos/antena-3-setup-02.jpg) | 117 KB | Antena 3 sudut samping | Memperlihatkan formasi segitiga siku-siku terhadap Antena 2 ($L = 3{,}40\text{ m}$). |
| [antena-3-setup-03.jpg](photos/antena-3-setup-03.jpg) | 108 KB | Antena 3 detail kabel URA4 | Rute kabel koaksial terlindung menuju reader Chainway URA4. |
| [part-tag-carrier-setup-01.jpg](photos/part-tag-carrier-setup-01.jpg) | 99 KB | Pembawa Tag Terkait *Part* | Kartu laminasi berbingkai kuning diikat kawat pada part baja, tag menghadap ke atas. |
| [uji-baca-4-tag-lantai-01.jpg](photos/uji-baca-4-tag-lantai-01.jpg) | 151 KB | Uji baca 4 tag di lantai (jarak jauh) | Verifikasi pembacaan awal multi-tag di atas permukaan lantai beton. |
| [uji-baca-4-tag-lantai-02.jpg](photos/uji-baca-4-tag-lantai-02.jpg) | 108 KB | Uji baca 4 tag di lantai (jarak sedang) | Distribusi spasial 4 tag uji saat pengujian sensitivitas reader URA4. |
| [uji-baca-4-tag-lantai-03.jpg](photos/uji-baca-4-tag-lantai-03.jpg) | 69 KB | Uji baca 4 tag di lantai (jarak dekat) | Identifikasi EPC tag uji dan orientasi polarisasi antena. |

### 6.2 Foto Penandaan & Percobaan Kalibrasi LDPL (`36 Foto`, `720×1280` Auto-Oriented)

| Antena & Tahap | Titik 1 (`1,0 m`) | Titik 2 (`1,5 m`) | Titik 3 (`2,0 m`) | Titik 4 (`2,5 m` / `6,0 m`) | Titik 5 (`3,0 m`) | Titik 6 (`4,0 m`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Antena 1 — Penandaan** | [1 m](photos/antena-1-penandaan-1m.jpg) | [1,5 m](photos/antena-1-penandaan-1-5m.jpg) | [2 m](photos/antena-1-penandaan-2m.jpg) | [6 m](photos/antena-1-penandaan-6m.jpg) | [3 m](photos/antena-1-penandaan-3m.jpg) | [4 m](photos/antena-1-penandaan-4m.jpg) |
| **Antena 1 — Percobaan** | [1 m](photos/antena-1-kalibrasi-1m.jpg) | [1,5 m](photos/antena-1-kalibrasi-1-5m.jpg) | [2 m](photos/antena-1-kalibrasi-2m.jpg) | [2,5 m](photos/antena-1-kalibrasi-2-5m.jpg) | [3 m](photos/antena-1-kalibrasi-3m.jpg) | [4 m](photos/antena-1-kalibrasi-4m.jpg) |
| **Antena 2 — Penandaan** | [1 m](photos/antena-2-penandaan-1m.jpg) | [1,5 m](photos/antena-2-penandaan-1-5m.jpg) | [2 m](photos/antena-2-penandaan-2m.jpg) | [2,5 m](photos/antena-2-penandaan-2-5m.jpg) | [3 m](photos/antena-2-penandaan-3m.jpg) | [4 m](photos/antena-2-penandaan-4m.jpg) |
| **Antena 2 — Percobaan** | [1 m](photos/antena-2-kalibrasi-1m.jpg) | [1,5 m](photos/antena-2-kalibrasi-1-5m.jpg) | [2 m](photos/antena-2-kalibrasi-2m.jpg) | [2,5 m](photos/antena-2-kalibrasi-2-5m.jpg) | [3 m](photos/antena-2-kalibrasi-3m.jpg) | [4 m](photos/antena-2-kalibrasi-4m.jpg) |
| **Antena 3 — Penandaan** | [1 m](photos/antena-3-penandaan-1m.jpg) | [1,5 m](photos/antena-3-penandaan-1-5m.jpg) | [2 m](photos/antena-3-penandaan-2m.jpg) | [2,5 m](photos/antena-3-penandaan-2-5m.jpg) | [3 m](photos/antena-3-penandaan-3m.jpg) | [4 m](photos/antena-3-penandaan-4m.jpg) |
| **Antena 3 — Percobaan** | [1 m](photos/antena-3-kalibrasi-1m.jpg) | [1,5 m](photos/antena-3-kalibrasi-1-5m.jpg) | [2 m](photos/antena-3-kalibrasi-2m.jpg) | [2,5 m](photos/antena-3-kalibrasi-2-5m.jpg) | [3 m](photos/antena-3-kalibrasi-3m.jpg) | [4 m](photos/antena-3-kalibrasi-4m.jpg) |

---

## 7. Ringkasan Parameter Model LDPL Terkalibrasi

Model Log-Distance Path Loss (LDPL) pada jarak referensi $d_0 = 1{,}00\text{ m}$:

$$\overline{\text{RSSI}}_i(d) = \text{RSSI}_{0,i} - 10 \cdot n_i \cdot \log_{10}\left(\frac{d}{d_0}\right)$$

Estimasi jarak radial inversi:

$$\hat{d}_i = d_0 \cdot 10^{\frac{\text{RSSI}_{0,i} - \overline{\text{RSSI}}_i}{10 \cdot n_i}}$$

### Tabel Rekapitulasi Parameter OLS:

| Antena Pembaca | Jarak Acuan $d_0$ | $\text{RSSI}_0$ Empiris | Eksponen $n$ | $R^2$ | MAE Radial | RMSE Radial | Karakteristik Lingkungan |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Antena 1 (Port 1)** | $1{,}00\text{ m}$ | **`-71,91 dBm`** | **`0,788`** | `0,8644` | `0,382 m` | `0,458 m` | Efek *waveguide* logam moderat; uji 1D `T1–T3` **MAE `0,715 m` / RMSE `0,850 m`** (vs. Ruang Bebas `1,114 / 1,286 m`). |
| **Antena 2 (Port 2)** | $1{,}00\text{ m}$ | **`-77,71 dBm`** | **`0,219`** | `0,5562` | `0,772 m` | `1,006 m` | Pantulan konstruktif `2,50 m`; **belum ada uji 1D (`0/3`)**; cek kabel `3 m` vs. `5 m`. |
| **Antena 3 (Port 3)** | $1{,}00\text{ m}$ | **`-75,09 dBm`** | **`0,315`** | `0,1421` | `2,826 m` | `4,871 m` | Model A uji 1D `T1–T3` MAE `1,379` / RMSE **`1,668 m`** vs. Ruang Bebas `1,446 / 1,589 m` *(zona dekat: $n=1{,}085, R^2=0{,}9442$)*. |
| *Baseline* Ruang Bebas | $1{,}00\text{ m}$ | `-71,54 s.d. -77,79` | `2,000` | — | `0,906–1,255 m` | `1,168–1,562 m` | Pembanding **analitik *offline*** (pengujian *live* hanya memakai LDPL); 2D diagnostik `4` titik **MAE `1,481 m`**. |

---

## 8. Eksperimen Meja Kantor / Non-Workshop (`office-experiments/`)

Pengujian *ad-hoc* yang dilakukan di luar bengkel *Pre-Machining* (seperti uji jarak baca di area meja kantor) diarsipkan secara terpisah di [`office-experiments/README.md`](office-experiments/README.md) dan **dikecualikan secara ketat dari naskah Tugas Akhir (`NOT_FOR_THESIS`)** sehingga tidak tercampur dengan dataset maupun parameter kalibrasi *Pre-Machining*.
