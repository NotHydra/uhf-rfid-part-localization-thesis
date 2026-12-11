# Pengujian 02 — Revised Setup v2 (`AKTIF — TAHAP 1 LULUS, TAHAP 2A & 2B HARI-2 TERARSIP`)

Pengujian ini adalah **rangkaian pengujian empiris utama Skripsi / Bab IV** di Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$) menggunakan rancangan revisi tervalidasi (`L = 3,000 m`, `z_ant = 1,45 m`, *downtilt* `30°`, `Mode 8 / Miller-8 / Gen2 S0 / phase_angle ON`).

---

## 1. Status Progres Eksekusi

| Tahap | Deskripsi | Status | Dokumen / Target |
| :--- | :--- | :---: | :--- |
| **Protokol** | Rancangan revisi geometri 3D & SOP 6 langkah survei solo | **TERKUNCI** | [`setup-design-spec.md`](protocol/setup-design-spec.md) · [`measurement-sop/README.md`](protocol/measurement-sop/README.md) |
| **Tahap 0–1** | Survei segitiga `L = 3,000 m`, *tuning* RF Cek 2, terobosan *part* baja, & cek sudut `U05/U09/U07/U01/U03` (`2–3 Des 2026`) | **LULUS** | [`stage1-validation-20261202-20261203/README.md`](reports/stage1-validation-20261202-20261203/README.md) |
| **Tahap 2A** | Kalibrasi 1D 3D-LDPL 3 antena (Hari-1 `4 Des`: `A1`/`A2` `VALID_LOCKED` `z_tag ≈ 0,20 m`; Hari-2 `7 Des`: `A3` `z_tag ≈ 0,25 m` `4-pt` `n₃ = 1,733, R² = 0,9674` vs. `6-pt` `n₃ = 0,386`, cek `A2`, & audit `50` kanal FHSS) | **TERARSIP (`4 & 7 Des`)** | [`stage2-1d-ldpl/README.md`](reports/stage2-1d-ldpl/README.md) |
| **Tahap 2B** | Evaluasi 2D grid penuh `3×3` (`U01–U09`, `7 Des 2026`), akurasi multi-model (`MAE 1,183–1,455 m`), presisi `2,5 dtk` ($s_{xy}$), *fallback* `TERTAHAN`, *convex hull*, & *backup* PostgreSQL `63 MB` *(`FR-01..FR-11` & foto tertunda; uji pergerakan periodik dibatalkan `8 Des 2026`)* | **TERARSIP (`7 Des`, *OFFLINE*)** | [`stage2-2d-evaluation/README.md`](reports/stage2-2d-evaluation/README.md) |

---

## 2. Konfigurasi Fisik & RF Terkunci (`Tahap 1` & `Tahap 2A` Hari-1)

- **Segitiga Antena (`L = 3,000 m`)**: `A2 ↔ A1 = 3,0087 m`, `A2 ↔ A3 = 3,000 m`, `A1 ↔ A3 = 4,241 m` (`-2 mm` vs. nominal `4,243 m`); jarak tepi marka cat kuning Barat `74,2 cm` dan Utara `~61,7 cm` (`≥ 55 cm`).
- **Elevasi, *Downtilt*, & Kabel**: `z_ant = 1,45 m`, *downtilt* `30°`, Ant-RC05 (`5 dBi` RHCP, `80° H / 70° E`); Chainway URA4 di lantai bawah `A2` dengan kabel terverifikasi 1:1 (`5 m` Port 1/3, `3 m` Port 2).
- **Profil RF URA4 (Cek 2)**: `freq_mode = 8` (`902–928 MHz`), `Miller-8` (`rf_link = 0`), `Gen2 Session S0` (`target = 0`, `tagFocus = false`), daya `+30,0 dBm`, `phase_angle = ON` (`0–359°`), dan kolom `frequency_mhz` diaktifkan pra-Hari-2 *(dipertahankan untuk kontinuitas riset karena `0x3F` di URA4 memancarkan `923,75–924,75 MHz`, dengan catatan batasan eksperimental terhadap KEPMEN KOMINFO No. 260/2024 pita `920–923 MHz`)*.
- **Disiplin Target `TAG #05` (`Tahap 2` Hari-1 vs. Hari-2)**: EPC `E280689400004035E34544F1` datar `+Z` di atas *part* baja aktif (**Hari-1 `4 Des`**: `z_tag ≈ 0,20 m`, $\Delta h = 1{,}25\text{ m}$, menghadap `A2`; **Hari-2 `7 Des`**: *part* pengganti `z_tag ≈ 0,25 m`, $\Delta h = 1{,}20\text{ m}$, `100%` `frequency_mhz` pada `50` kanal `902,750–927,250 MHz`, dengan penyesuaian *yaw* per-titik pada `U07/U06/U03/U02/U04` demi konsistensi 3-*port*); *hand pallet mover* wajib keluar bay.
- **Ringkasan Hasil `Tahap 2` & *Backup* DB**: Kalibrasi Hari-1 `A2` (`n₂ = 1,021, R² = 0,8346`) & `A1` (`n₁ = 0,823`); Hari-2 `A3` `4-pt` (`n₃ = 1,733, R² = 0,9674`) vs. `6-pt` (`n₃ = 0,386`, pantulan logam `3,00–3,50 m`); evaluasi 2D `U01–U09` (`A2Cal MAE = 1,288 m`, `Per-Jangkar 4-pt = 1,455 m`, `1-Arah = 1,198 m`, `Backscatter = 1,183 m`, `A3 6-pt = 8,077 m`). *Backup* penuh PostgreSQL `18.6` tersimpan di `repository/traceability-application-server/storage/app/backups/backup_traceability_20261207_075610_manual.dump` (`63 MB`, `sha256sum OK`, `467.093` baris).

---

## 3. Indeks Protokol & Laporan (`protocol/`, `reports/`)

- **Spesifikasi Setup**: [`protocol/setup-design-spec.md`](protocol/setup-design-spec.md)
- **SOP Pengukuran Solo (6 Langkah + 8 Ilustrasi)**: [`protocol/measurement-sop/README.md`](protocol/measurement-sop/README.md)
- **Laporan `Tahap 1` (`2–3 Des 2026`)**: [`reports/stage1-validation-20261202-20261203/README.md`](reports/stage1-validation-20261202-20261203/README.md) (ringkasan & 4 subbab modular termasuk katalog 18 skematik langkah & 18 grafik per-port)
- **Laporan `Tahap 2A` (`4 & 7 Des 2026`)**: [`reports/stage2-1d-ldpl/README.md`](reports/stage2-1d-ldpl/README.md) (Hari-1 `A1`/`A2`/`A3` + `T05`/`T01'`, serta Hari-2 `03-day2-a3-recalibration-and-a2-check.md`)
- **Laporan `Tahap 2B` (`7 Des 2026`, `U01–U09`)**: [`reports/stage2-2d-evaluation/README.md`](reports/stage2-2d-evaluation/README.md) (telemetri & log orientasi `U01–U09`, evaluasi multi-model/presisi/*fallback*/*convex hull*, plus katalog `02b`/`02c`/`02d` untuk `83` grafik Hari-2)
- **Indeks Laporan Pengujian v2**: [`reports/README.md`](reports/README.md)

---

## 4. Katalog Dataset Imutabel (`datasets/`, `12` CSV: `6` Tahap 1 + `3` Hari-1 + `3` Hari-2)

| Berkas CSV | Ukuran | Baris | Rentang (`WITA`) | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| [`raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv`](datasets/raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv) | `13,58 MB` | `116.654` | `2 Des 11:29–17:41` | Seluruh `12` EPC Hari-1 (`50.240` baris berfase pasca-Cek 2). |
| [`raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv`](datasets/raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv) | `1,53 MB` | `12.815` | `2 Des 11:29–17:41` | Subset `TAG #05` Hari-1 (terobosan *part* baja & uji *yaw*). |
| [`hist_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv`](datasets/hist_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv) | `8,08 MB` | `44.350` | `2 Des 11:27–17:41` | Riwayat inferensi Hari-1 (masih bundel v1; bukan evaluasi 2D final). |
| [`raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv`](datasets/raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv) | `3,74 MB` | `31.294` | `3 Des 11:04–12:04` | Seluruh `2` EPC sesi `Tahap 1` (`31.279` baris berfase). |
| [`raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv`](datasets/raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv) | `2,96 MB` | `24.762` | `3 Des 11:04–12:04` | Subset `TAG #05` uji sudut `U05/U09/U07/U01/U03` & *yaw* `Tahap 1`. |
| [`hist_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv`](datasets/hist_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv) | `1,66 MB` | `7.857` | `3 Des 09:38–12:04` | Riwayat inferensi `Tahap 1` (bundel v1; bukan evaluasi 2D final). |
| [`raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_all_epcs.csv`](datasets/raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_all_epcs.csv) | `18,42 MB` | `138.348` | `4 Des 13:44–16:56` | Seluruh `4` EPC `Tahap 2` Hari-1 (`128.989` `TAG #05`, `9.349` `TAG #10`, `10` *stray* minor). |
| [`raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv`](datasets/raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv) | `17,17 MB` | `128.989` | `4 Des 13:45–16:56` | Subset `TAG #05` Hari-1 (`38.847` P1 / `43.784` P2 / `46.358` P3; `99,95%` berfase). |
| [`hist_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_all_epcs.csv`](datasets/hist_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_all_epcs.csv) | `6,54 MB` | `32.482` | `4 Des 13:44–16:56` | Riwayat inferensi Hari-1 (masih bundel v1 `20261117`; bukan evaluasi 2D final). |
| [`raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_all_epcs.csv`](datasets/raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_all_epcs.csv) | `18,42 MiB` | `130.897` | `7 Des 13:02–15:33` | Seluruh `6` EPC Hari-2 (`119.540` `TAG #05`, `11.331` `TAG #10`, `26` *stray*; `100%` `frequency_mhz`). |
| [`raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv`](datasets/raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv) | `16,83 MiB` | `119.540` | `7 Des 13:02–15:33` | Subset `TAG #05` Hari-2 (`37.360` P1 / `36.969` P2 / `45.211` P3; `50` kanal FHSS, `99,95%` berfase). |
| [`hist_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_all_epcs.csv`](datasets/hist_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_all_epcs.csv) | `5,27 MiB` | `26.351` | `7 Des 13:02–15:33` | Riwayat inferensi Hari-2 (masih bundel v1 `20261117`; evaluasi 2D *offline* di `stage2-2d-evaluation/`). |

---

## 5. Katalog Grafik & Skematik (`charts/`, `8` Ringkasan Utama + `171` Grafik Terpisah + `18` Langkah)

| Berkas Grafik | Cakupan |
| :--- | :--- |
| [`setup_revisi_proposed_20261127.png`](charts/setup_revisi_proposed_20261127.png) | Cetak biru denah 2D `3,00×3,00 m` & tampak samping `z_ant = 1,45 m`, *downtilt* `30°`. |
| [`validasi_tahap1_20261202_cek2_rf_tuning_dan_fase.png`](charts/validasi_tahap1_20261202_cek2_rf_tuning_dan_fase.png) | *Timeline* Hari-1 (`2 Des`), pemulihan `Port 2` pasca-Cek 2, & aktivasi sudut fase `0–359°`. |
| [`validasi_tahap1_20261202_pola_radiasi_dan_orientasi_tag.png`](charts/validasi_tahap1_20261202_pola_radiasi_dan_orientasi_tag.png) | Diagram pola radiasi *patch* *on-metal*, sudut elevasi `27,4°`, & *ground-plane* baja. |
| [`validasi_tahap1_20261202_terobosan_part_baja_tag05.png`](charts/validasi_tahap1_20261202_terobosan_part_baja_tag05.png) | Paritas `10 dtk` (`935/935/937`, `241/240/240`) & uji *yaw* A-B-A `TAG #05` di atas *part* baja. |
| [`validasi_tahap1_20261203_cakupan_sudut_dan_orientasi.png`](charts/validasi_tahap1_20261203_cakupan_sudut_dan_orientasi.png) | Laju baca (`Hz`) & RSSI (`±1 SD`) seluruh sudut uji `Tahap 1` (`3 Des`). |
| [`kalibrasi_tahap2_hari1_20261204_a1_a3_diagnostik_orientasi.png`](charts/kalibrasi_tahap2_hari1_20261204_a1_a3_diagnostik_orientasi.png) | Ringkasan multi-panel `A1` (`11` titik menghadap `A2`, label grafik historis), `A3` *slope* negatif, & rotasi *yaw* `3,50 m`. |
| [`kalibrasi_tahap2_hari1_20261204_a2_ldpl_terkunci.png`](charts/kalibrasi_tahap2_hari1_20261204_a2_ldpl_terkunci.png) | Ringkasan multi-panel 3D-LDPL `A2` terkunci (`n₂ = 1,021, R² = 0,8346`), *pallet mover*, & `T05`. |
| [`eval2d_provisional_tahap2_hari1_20261204_t05_t01.png`](charts/eval2d_provisional_tahap2_hari1_20261204_t05_t01.png) | Ringkasan multi-panel peta vektor & galat 2D provisional di `T05` (`0,22 m`) dan `T01'` (`0,29 m`). |
| **`charts/stage1-steps/` (`18` PNG)** | Skematik 2D `ilustrasi_langkah_01..18_2026120*.png`; lihat katalog beranotasi di [`03-step-schematics-catalog.md`](reports/stage1-validation-20261202-20261203/03-step-schematics-catalog.md). |

### 5.1 Grafik Terpisah `Tahap 2 Hari-1` (`charts/stage2-day1/`, `17` Topik + `9` `per-port/` + `5` `per-test-point/` + `33` `per-model/`)

| Grup | Berkas Grafik Terpisah |
| :--- | :--- |
| **Sesi Penuh (`1`)** | [`full timeline 3-port`](charts/stage2-day1/tahap2_hari1_20261204_full_timeline_rssi.png) |
| **Antena 1 (`4`, `VALID_LOCKED`)** | [`timeline`](charts/stage2-day1/a1_full_timeline_rssi.png) · [`boxplot`](charts/stage2-day1/a1_rssi_boxplot_and_trimming.png) · [`regresi 3D-LDPL`](charts/stage2-day1/a1_ldpl_3d_regression.png) · [`uji jarak 1D`](charts/stage2-day1/a1_1d_distance_prediction_test.png) |
| **Antena 2 (`4`, `VALID_LOCKED`)** | [`timeline`](charts/stage2-day1/a2_full_timeline_rssi.png) · [`boxplot`](charts/stage2-day1/a2_rssi_boxplot_and_trimming.png) · [`regresi 3D-LDPL`](charts/stage2-day1/a2_ldpl_3d_regression.png) · [`uji jarak 1D`](charts/stage2-day1/a2_1d_distance_prediction_test.png) |
| **Antena 3 (`4`, `DIAGNOSTIC_INVALID_YAW`)** | [`timeline`](charts/stage2-day1/a3_full_timeline_rssi.png) · [`boxplot`](charts/stage2-day1/a3_rssi_boxplot_and_trimming.png) · [`regresi 3D-LDPL`](charts/stage2-day1/a3_ldpl_3d_regression.png) · [`uji rotasi yaw`](charts/stage2-day1/a3_yaw_rotation_diagnostic_test.png) |
| **Uji Titik 2D Provisional (`4`)** | [`timeline 2D`](charts/stage2-day1/eval2d_provisional_timeline_rssi.png) · [`boxplot 2D`](charts/stage2-day1/eval2d_provisional_rssi_boxplot.png) · [`peta vektor 2D`](charts/stage2-day1/eval2d_provisional_2d_vector_map.png) · [`komparasi galat`](charts/stage2-day1/eval2d_provisional_error_comparison.png) |
| **Versi `1 Chart = 1 Port` (`per-port/`, `9`)** | Full timeline (`A1`/`A2`/`A3`), timeline 2D, & boxplot 2D per-port — lihat pratinjau lengkap di [`02b-day1-per-port-charts-catalog.md`](reports/stage2-1d-ldpl/02b-day1-per-port-charts-catalog.md). |
| **Versi `1 Titik = 1 Chart` (`per-test-point/`, `5`)** | Peta trilaterasi spasial & vektor galat per titik uji (`T05`, `T01` nominal, `T01 ~20–25 cm`, `T01 ~10–15 cm`, `T01'`) — lihat pratinjau lengkap di [`02c-day1-per-point-2d-charts-catalog.md`](reports/stage2-1d-ldpl/02c-day1-per-point-2d-charts-catalog.md). |
| **Versi `1 Model = 1 Chart` (`per-model/`, `33`)** | Pemisahan `Terkalibrasi`, `Baseline 1-Arah (n=2,0)`, & `Backscatter (γ=4,0)` lintas peta 2D per-titik, vektor agregat, galat bar, serta kurva 1D `A1`/`A2` — lihat [`02d-day1-per-model-charts-catalog.md`](reports/stage2-1d-ldpl/02d-day1-per-model-charts-catalog.md). |

### 5.2 Grafik Terpisah `Tahap 2 Hari-2` (`charts/stage2-day2/`, `13` Topik + `9` `per-port/` + `9` `per-test-point/` + `52` `per-model/` = `83` PNG)

| Grup | Berkas Grafik Terpisah |
| :--- | :--- |
| **Sesi Penuh & FHSS (`2`)** | [`full timeline Hari-2`](charts/stage2-day2/tahap2_hari2_20261207_full_timeline_rssi.png) · [`audit FHSS & fase`](charts/stage2-day2/a3_day2_fhss_frequency_and_phase_audit.png) |
| **Kalibrasi Ulang `A3` & Cek `A2` (`5`)** | [`timeline A3`](charts/stage2-day2/a3_day2_full_timeline_rssi.png) · [`boxplot A3`](charts/stage2-day2/a3_day2_rssi_boxplot_and_trimming.png) · [`regresi 3D-LDPL A3`](charts/stage2-day2/a3_day2_ldpl_3d_regression.png) · [`uji jarak 1D A3`](charts/stage2-day2/a3_day2_1d_distance_prediction_test.png) · [`cek 2-titik A2`](charts/stage2-day2/a2_day2_diagnostic_timeline_and_boxplot.png) |
| **Evaluasi Grid 2D `U01–U09` (`6`)** | [`timeline 2D`](charts/stage2-day2/eval2d_grid_timeline_rssi.png) · [`boxplot 2D`](charts/stage2-day2/eval2d_grid_rssi_boxplot.png) · [`peta vektor 2D`](charts/stage2-day2/eval2d_grid_2d_vector_map.png) · [`komparasi galat`](charts/stage2-day2/eval2d_grid_error_comparison.png) · [`presisi & fallback`](charts/stage2-day2/eval2d_grid_repeatability_and_fallback.png) · [`convex hull & clamping`](charts/stage2-day2/eval2d_grid_convex_hull_and_clamping.png) |
| **Katalog Pecahan Hari-2 (`70`)** | `9` `per-port/` di [`02b`](reports/stage2-2d-evaluation/02b-day2-per-port-charts-catalog.md) · `9` `per-test-point/` (`U01–U09`) di [`02c`](reports/stage2-2d-evaluation/02c-day2-per-point-2d-charts-catalog.md) · `52` `per-model/` di [`02d`](reports/stage2-2d-evaluation/02d-day2-per-model-charts-catalog.md). |

### 5.3 Grafik Terpisah `Tahap 1` (`charts/stage1-analytics/`, `6` Gabungan + `18` `per-port/`)

| Sesi `Tahap 1` | Berkas Grafik Terpisah |
| :--- | :--- |
| **Hari-1 (`2 Des 2026`, `3`)** | [`full timeline semua EPC`](charts/stage1-analytics/tahap1_20261202_full_timeline_rssi.png) · [`timeline part baja`](charts/stage1-analytics/tahap1_20261202_steel_part_timeline_rssi.png) · [`boxplot part baja`](charts/stage1-analytics/tahap1_20261202_steel_part_rssi_boxplot.png) |
| **Hari-2 (`3 Des 2026`, `3`)** | [`full timeline uji sudut`](charts/stage1-analytics/tahap1_20261203_full_timeline_rssi.png) · [`boxplot sudut kunci`](charts/stage1-analytics/tahap1_20261203_corner_tests_rssi_boxplot.png) · [`laju baca 16 titik`](charts/stage1-analytics/tahap1_20261203_corner_tests_read_rate.png) |
| **Versi `1 Chart = 1 Port` (`per-port/`, `18`)** | Seluruh `6` topik `2–3 Des` dipecah per antena (`A1/P1`, `A2/P2`, `A3/P3`) — lihat pratinjau lengkap di [`04-per-port-charts-catalog.md`](reports/stage1-validation-20261202-20261203/04-per-port-charts-catalog.md). |

## 6. Dokumentasi Foto Setup v2 (`photos/`, `120` JPG)

Seluruh `120` foto fisik beresolusi penuh untuk persiapan `1 Des`, `Tahap 1` (`2–3 Des`), serta `Tahap 2` Hari-1 (`4 Des`) dan Hari-2 (`7 Des`) diarsipkan dan dikatalogkan di [`photos/README.md`](photos/README.md) (diabaikan dari Git oleh `.gitignore`).

---
Kembali ke: [Dokumentasi Lapangan Utama](../../README.md) | [Arsip Baseline `01-baseline-v1`](../01-baseline-v1/README.md)
