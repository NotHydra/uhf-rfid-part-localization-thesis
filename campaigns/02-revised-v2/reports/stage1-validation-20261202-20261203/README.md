# Validasi `Tahap 1` Setup `PROPOSED`: Survei Laser Segitiga, Tuning RF Cek 2, & Cakupan Sudut *Part* Baja (`2026-12-02 – 2026-12-03`)

Dokumen induk ini mengarsipkan eksekusi lapangan dua hari pada **2 Desember 2026 (`08:41–17:41 WITA`)** dan **3 Desember 2026 (`11:04–12:04 WITA`)** di Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$) untuk mengimplementasikan dan memvalidasi `Tahap 1` rancangan setup revisi [`setup-design-spec.md`](../../protocol/setup-design-spec.md) (`L = 3,000 m`, `z_ant = 1,45 m`, *downtilt* `30°`, URA4 di lantai bawah `A2`, kabel `5 m` Port 1/3 vs. `3 m` Port 2, *part* baja `z_tag ≈ 0,30 m`, $\Delta h = 1{,}15\text{ m}$).

> [!IMPORTANT]
> **Status Provenansi (`PROPOSED — LULUS TAHAP 1`)**:
> 1. Seluruh hasil dalam direktori ini mendokumentasikan **penutupan geometri segitiga antena, perbaikan kabel/RF *tuning* (Cek 2), pembuktian *ground-plane* baja, dan kelulusan uji cepat cakupan sudut `Tahap 1`** sebagai gerbang wajib sebelum penandaan lantai penuh dan kalibrasi 1D/2D `Tahap 2`.
> 2. Selama periode `2–3 Desember 2026`, `rfid_coordinates_history` di PostgreSQL masih mengevaluasi telemetri terhadap bundel kalibrasi lama (`CALIB-PREMACHINING-FIELD-20261117`), sehingga riwayat koordinat pada arsip ini **bukan klaim akurasi 2D final pasca-rekalibrasi**.

---

## 1. Struktur Laporan Modular

| Berkas | Judul Subbab | Cakupan Teknis Utama |
| :--- | :--- | :--- |
| [`01-laser-triangle-survey-and-rf-cek2.md`](01-laser-triangle-survey-and-rf-cek2.md) | Survei Laser Segitiga `L = 3,000 m`, Perbaikan *Coax Swap*, & Tuning RF Cek 2 (`2 Des`) | Penutupan segitiga antena (`3,0087 m / 3,000 m / 4,241 m`, koreksi sudut `88,95°` via ayunan `5,5 cm`), perbaikan tertukarnya kabel `Port 1 ↔ Port 3` (`13:50:50 WITA`), uji klaster 7 tag lantai (`0/7` multi-*port*), audit akar masalah 5 lapis, uji A/B Cek 2 (`freq_mode = 8` vs `63`, `Miller-8 + Gen2 S0 + phase_angle`), dan pemantau *real-time* `/pre-machining/antennas`. |
| [`02-steel-part-breakthrough-and-stage1-pass.md`](02-steel-part-breakthrough-and-stage1-pass.md) | Terobosan *Ground-Plane* Baja & Validasi Cakupan Sudut `Tahap 1` (`2–3 Des`) | Terobosan `TAG #05` datar (`+Z`) di atas *part* baja (`z ≈ 30 cm`: `935/935/937` dalam `146 dtk`, `241/240/240` `SD 0,32–0,34 dB`, pemulihan *yaw* 100%), matriks validasi sudut `U05/U09/U07/U01/U03` (disebut verbal `T01–T09`) beserta pergeseran *inset* `10–25 cm` (`U01` masuk `129/130/130`, `U03` masuk `128/127/126`), serta 4 aturan kunci `Tahap 2`. |
| [`03-step-schematics-catalog.md`](03-step-schematics-catalog.md) | Katalog `18` Ilustrasi Skematik 2D Langkah Uji (`2–3 Des`) | Ilustrasi 2D terukur per langkah (`Langkah 01–07` Hari-1 & `Langkah 08–18` Hari-2 `Tahap 1`) lengkap dengan *zoom* tampak atas orientasi tag `+Z` (`sisi lebar 86 mm` vs. `sisi sempit 25 mm`), vektor arah antena, dan kartu statistik CSV. |
| [`04-per-port-charts-catalog.md`](04-per-port-charts-catalog.md) | Katalog `18` Grafik Terpisah Per-Port (`1 Chart = 1 Antena/Port`) | Pratinjau penuh `6` topik analitis `Tahap 1` (`2–3 Des`) yang dipisah per antena (`A1/P1`, `A2/P2`, `A3/P3`) dengan *raw scatter* + skala sumbu Y seragam. |

---

## 2. Konfigurasi Fisik & RF Terkunci Pasca-`Tahap 1`

| Parameter | Nilai Terverifikasi Lapangan (`2–3 Des 2026 WITA`) |
| :--- | :--- |
| **Geometri Segitiga Antena (`L = 3,000 m`)** | `A2 ↔ A1 = 3,0087 m` (tepi Barat `74,2 cm`); `A2 ↔ A3 = 3,000 m` (tepi Utara `~61,7 cm ≥ 55 cm`); `A1 ↔ A3 = 4,241 m` (`-2 mm` vs. nominal `4,243 m`). |
| **Elevasi, *Downtilt*, & Rute Kabel** | `z_ant = 1,45 m` seragam, *downtilt* `30°`, Ant-RC05 (`5 dBi` RHCP, `80° H / 70° E`); URA4 di lantai bawah `A2`, kabel `5 m` (`Port 1/3`) dan `3 m` (`Port 2`) terverifikasi 1:1. |
| **Profil RF URA4 Terkunci (Cek 2)** | `freq_mode = 8` (`902–928 MHz`), `Miller-8` (`rf_link = 0`), `Gen2 Session S0` (`target = 0`, `tagFocus = false`), daya `+30,0 dBm`, `phase_angle = ON` (`0–359°`, `99,95%` terisi). |
| **Target *Tag* & Kondisi Uji** | `TAG #05` (`E280689400004035E34544F1`), datar menghadap ke atas (`+Z`) di atas *part* baja nyata (`z_tag ≈ 0,30 m`, $\Delta h = 1{,}15\text{ m}$), permukaan lebar menghadap array/Utara. |

---

## 3. Inventaris Dataset Imutabel & Grafik Analitis

### Dataset PostgreSQL (`campaigns/02-revised-v2/datasets/`)

| Berkas CSV | Ukuran | Baris | Rentang Waktu (`WITA`) | Cakupan |
| :--- | :---: | :---: | :---: | :--- |
| [`raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv`](../../datasets/raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv) | `13,58 MB` | `116.654` | `2 Des 11:29:35–17:41:25` | Seluruh `12` EPC Hari-1 (`50.240` baris berfase pasca-Cek 2). |
| [`raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv`](../../datasets/raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv) | `1,53 MB` | `12.815` | `2 Des 11:29:35–17:41:25` | Subset `TAG #05` Hari-1 (`4.712` P1 / `3.791` P2 / `4.312` P3; terobosan *part* baja). |
| [`hist_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv`](../../datasets/hist_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv) | `8,08 MB` | `44.350` | `2 Des 11:27:49–17:41:26` | Riwayat inferensi Hari-1 (`1.949 CURRENT`, `39.254 FAILED`, `3.147 OUT_OF_BOUNDS`). |
| [`raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv`](../../datasets/raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv) | `3,74 MB` | `31.294` | `3 Des 11:04:57–12:04:00` | Seluruh `2` EPC (`TAG #05` & `TAG #10`) sesi `Tahap 1` (`31.279` berfase). |
| [`raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv`](../../datasets/raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv) | `2,96 MB` | `24.762` | `3 Des 11:04:57–12:04:00` | Subset `TAG #05` uji sudut & *yaw* `Tahap 1` (`9.576` P1 / `8.163` P2 / `7.023` P3). |
| [`hist_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv`](../../datasets/hist_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv) | `1,66 MB` | `7.857` | `3 Des 09:38:58–12:04:00` | Riwayat inferensi `Tahap 1` (`500 CURRENT`, `5.682 FAILED`, `1.675 OUT_OF_BOUNDS`). |

### Grafik & Diagram (`campaigns/02-revised-v2/charts/`)

- [`validasi_tahap1_20261202_cek2_rf_tuning_dan_fase.png`](../../charts/validasi_tahap1_20261202_cek2_rf_tuning_dan_fase.png) — *Timeline* RSSI, pemulihan laju baca 3-*port* pasca-Cek 2, & aktivasi sudut fase `0–359°`.
- [`validasi_tahap1_20261202_pola_radiasi_dan_orientasi_tag.png`](../../charts/validasi_tahap1_20261202_pola_radiasi_dan_orientasi_tag.png) — Diagram 3-panel pola radiasi *patch* *on-metal* (`E-plane`/`H-plane`), sudut elevasi `27,4°`, & *ground-plane* baja.
- [`validasi_tahap1_20261202_terobosan_part_baja_tag05.png`](../../charts/validasi_tahap1_20261202_terobosan_part_baja_tag05.png) — Paritas `10 dtk` (`935/935/937`, `241/240/240`) & uji *yaw* A-B-A `TAG #05` di atas *part* baja.
- [`validasi_tahap1_20261203_cakupan_sudut_dan_orientasi.png`](../../charts/validasi_tahap1_20261203_cakupan_sudut_dan_orientasi.png) — Komparasi laju baca (`Hz`) & RSSI (`±1 SD`) pada seluruh sudut uji `Tahap 1` terhadap ambang `2–3 Hz` & `-79 dBm`.
- **`18` Skematik Langkah Uji (`ilustrasi_langkah_01..18_20261202..03_*.png`)**: Lihat katalog visual lengkap di [`03-step-schematics-catalog.md`](03-step-schematics-catalog.md).
- **Grafik Terpisah `1 Chart = 1 Topik` (`charts/stage1-analytics/`, `6` PNG)**:
  - **Hari-1 (`2 Des`)**: [`full timeline semua EPC`](../../charts/stage1-analytics/tahap1_20261202_full_timeline_rssi.png) · [`timeline part baja`](../../charts/stage1-analytics/tahap1_20261202_steel_part_timeline_rssi.png) · [`boxplot part baja`](../../charts/stage1-analytics/tahap1_20261202_steel_part_rssi_boxplot.png)
  - **Hari-2 (`3 Des`)**: [`full timeline uji sudut`](../../charts/stage1-analytics/tahap1_20261203_full_timeline_rssi.png) · [`boxplot sudut kunci`](../../charts/stage1-analytics/tahap1_20261203_corner_tests_rssi_boxplot.png) · [`laju baca 16 titik`](../../charts/stage1-analytics/tahap1_20261203_corner_tests_read_rate.png)
  - **Versi Per-Port (`charts/stage1-analytics/per-port/`, `18` PNG)**: Lihat katalog pratinjau lengkap di [`04-per-port-charts-catalog.md`](04-per-port-charts-catalog.md).

---

## 4. Ringkasan Eksekutif & Gerbang Kesiapan `Tahap 2`

1. **Segitiga Antena Tertutup Presisi (`2 Des 10:08 WITA`)**: Hipotenusa `A1 ↔ A3 = 4,241 m` (`-2 mm` dari target `4,243 m`) dengan jarak aman tepi cat kuning Barat `74,2 cm` dan Utara `~61,7 cm` (`≥ 55 cm`).
2. **Akar Masalah `Port 2` Terselesaikan di Lapisan RF (`2 Des 15:56 WITA`)**: Setelah kabel `Port 1 ↔ Port 3` yang tertukar dibenahi (`13:50:50 WITA`), profil Cek 2 (`freq_mode = 8`, `Miller-8`, `Gen2 S0`, `phase_angle = ON`) menyeimbangkan ketiga *port* dari `3–7 reads/mnt` menjadi `346–384 reads/mnt` per *port*.
3. **Wajib *Ground-Plane* Baja, Disiplin *Yaw*, & *Inset* Efektif `U01/U03` (`2–3 Des`)**: Meletakkan `TAG #05` datar (`+Z`) di atas *part* baja nyata (`z ≈ 30 cm`) mengangkat laju baca sudut aman menjadi seragam `5,40–6,50 Hz` per *port* (`SD 0,19–0,87 dB` pada kondisi tenang) di `U05`, `U09`, `U07` (`sisi lebar 86 mm` ke `A1`), `U01` masuk `20–25 cm` (*inset* efektif `~0,55–0,60 m`), dan `U03` masuk `10–15 cm`, sedangkan tepat di `U01` (`inset 0,40 m`) dan arah `sisi sempit 25 mm` terbukti memicu *blind spot*/*null*.
4. **Siap Masuk `Tahap 2`**: Seluruh gerbang `Tahap 0` & `Tahap 1` lulus; langkah langsung berikutnya adalah menandai grid `U01–U09` dan lintasan kalibrasi 1D `F1.00–F3.50`, menyingkirkan `TAG #10` ke luar bay, lalu merekam `6` titik inti 1D (`60–90 dtk/titik`) untuk verifikasi OLS 3D ($R^2 \ge 0{,}85$, $n \ge 1{,}1$) sebelum mengambil `U01–U09` (`2,5–3 mnt/titik`).
