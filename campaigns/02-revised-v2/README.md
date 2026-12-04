# Kampanye 02 — Revised Setup v2 (`AKTIF — TAHAP 1 LULUS, TAHAP 2 SIAP`)

Kampanye ini adalah **kampanye empiris utama Skripsi / Bab IV** di Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$) menggunakan rancangan revisi tervalidasi (`L = 3,000 m`, `z_ant = 1,45 m`, *downtilt* `30°`, `Mode 8 / Miller-8 / Gen2 S0 / phase_angle ON`).

---

## 1. Status Progres Eksekusi

| Tahap | Deskripsi | Status | Dokumen / Target |
| :--- | :--- | :---: | :--- |
| **Protokol** | Rancangan revisi geometri 3D & SOP 6 langkah survei solo | **TERKUNCI** | [`setup-design-spec.md`](protocol/setup-design-spec.md) · [`measurement-sop/README.md`](protocol/measurement-sop/README.md) |
| **Tahap 0–1** | Survei segitiga `L = 3,000 m`, *tuning* RF Cek 2, terobosan *part* baja, & cek sudut `U05/U09/U07/U01/U03` (`2–3 Des 2026`) | **LULUS** | [`stage1-validation-20261202-20261203/README.md`](reports/stage1-validation-20261202-20261203/README.md) |
| **Tahap 2A** | Kalibrasi 1D 3D-LDPL 3 antena (`A1`, `A2`, `A3`; `6` titik inti `1,00–3,50 m` ± `5` titik sela `0,25 m`, target $R^2 \ge 0{,}85$, $n_i \ge 1{,}1$) | **SIAP EKSEKUSI** | *(Mendatang)* `reports/stage2-1d-ldpl/` |
| **Tahap 2B** | Evaluasi 2D grid `3×3` (`U01–U09`, `2,5–3 mnt/titik`), akurasi (`E`, MAE, RMSE), presisi ($s_x, s_y, s_{xy}$), tahan statis, pergerakan, & `FR-01..FR-11` (`jeda 0–1 hari`) | **MENUNGGU 2A** | *(Mendatang)* `reports/stage2-2d-evaluation/` |

---

## 2. Konfigurasi Fisik & RF Terkunci Pasca-`Tahap 1`

- **Segitiga Antena (`L = 3,000 m`)**: `A2 ↔ A1 = 3,0087 m`, `A2 ↔ A3 = 3,000 m`, `A1 ↔ A3 = 4,241 m` (`-2 mm` vs. nominal `4,243 m`); jarak tepi marka cat kuning Barat `74,2 cm` dan Utara `~61,7 cm` (`≥ 55 cm`).
- **Elevasi, *Downtilt*, & Kabel**: `z_ant = 1,45 m`, *downtilt* `30°`, Ant-RC05 (`5 dBi` RHCP, `80° H / 70° E`); Chainway URA4 di lantai bawah `A2` dengan kabel terverifikasi 1:1 (`5 m` Port 1/3, `3 m` Port 2).
- **Profil RF URA4 (Cek 2)**: `freq_mode = 8` (`902–928 MHz`), `Miller-8` (`rf_link = 0`), `Gen2 Session S0` (`target = 0`, `tagFocus = false`), daya `+30,0 dBm`, `phase_angle = ON` (`0–359°`).
- **Disiplin Target `TAG #05`**: EPC `E280689400004035E34544F1` datar menghadap `+Z` di atas *part* baja nyata (`z_tag ≈ 0,30 m`, $\Delta h = 1{,}15\text{ m}$), sisi lebar `86 mm` menghadap Utara (`+Y`, tepi `13,00 m` sebagai `Yaw 0°`); `TAG #10` telah disingkirkan dari bay; *inset* efektif `U01` masuk `~20–25 cm` dan `U03` masuk `~10–15 cm`.

---

## 3. Indeks Protokol & Laporan (`protocol/`, `reports/`)

- **Spesifikasi Setup**: [`protocol/setup-design-spec.md`](protocol/setup-design-spec.md)
- **SOP Pengukuran Solo (6 Langkah + 8 Ilustrasi)**: [`protocol/measurement-sop/README.md`](protocol/measurement-sop/README.md)
- **Laporan `Tahap 1` (`2–3 Des 2026`)**: [`reports/stage1-validation-20261202-20261203/README.md`](reports/stage1-validation-20261202-20261203/README.md) (ringkasan & 3 subbab modular termasuk katalog 18 skematik langkah)
- **Indeks Laporan Kampanye v2**: [`reports/README.md`](reports/README.md)

---

## 4. Katalog Dataset Imutabel (`datasets/`, `6` CSV Tahap 1)

| Berkas CSV | Ukuran | Baris | Rentang (`WITA`) | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| [`raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv`](datasets/raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv) | `13,58 MB` | `116.654` | `2 Des 11:29–17:41` | Seluruh `12` EPC Hari-1 (`50.240` baris berfase pasca-Cek 2). |
| [`raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv`](datasets/raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv) | `1,53 MB` | `12.815` | `2 Des 11:29–17:41` | Subset `TAG #05` Hari-1 (terobosan *part* baja & uji *yaw*). |
| [`hist_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv`](datasets/hist_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv) | `8,08 MB` | `44.350` | `2 Des 11:27–17:41` | Riwayat inferensi Hari-1 (masih bundel v1; bukan evaluasi 2D final). |
| [`raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv`](datasets/raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv) | `3,74 MB` | `31.294` | `3 Des 11:04–12:04` | Seluruh `2` EPC sesi `Tahap 1` (`31.279` baris berfase). |
| [`raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv`](datasets/raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv) | `2,96 MB` | `24.762` | `3 Des 11:04–12:04` | Subset `TAG #05` uji sudut `U05/U09/U07/U01/U03` & *yaw* `Tahap 1`. |
| [`hist_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv`](datasets/hist_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv) | `1,66 MB` | `7.857` | `3 Des 09:38–12:04` | Riwayat inferensi `Tahap 1` (bundel v1; bukan evaluasi 2D final). |

---

## 5. Katalog Grafik & Skematik (`charts/`, `5` Utama + `18` Langkah)

| Berkas Grafik | Cakupan |
| :--- | :--- |
| [`setup_revisi_proposed_20261127.png`](charts/setup_revisi_proposed_20261127.png) | Cetak biru denah 2D `3,00×3,00 m` & tampak samping `z_ant = 1,45 m`, *downtilt* `30°`. |
| [`validasi_tahap1_20261202_cek2_rf_tuning_dan_fase.png`](charts/validasi_tahap1_20261202_cek2_rf_tuning_dan_fase.png) | *Timeline* Hari-1 (`2 Des`), pemulihan `Port 2` pasca-Cek 2, & aktivasi sudut fase `0–359°`. |
| [`validasi_tahap1_20261202_pola_radiasi_dan_orientasi_tag.png`](charts/validasi_tahap1_20261202_pola_radiasi_dan_orientasi_tag.png) | Diagram pola radiasi *patch* *on-metal*, sudut elevasi `27,4°`, & *ground-plane* baja. |
| [`validasi_tahap1_20261202_terobosan_part_baja_tag05.png`](charts/validasi_tahap1_20261202_terobosan_part_baja_tag05.png) | Paritas `10 dtk` (`935/935/937`, `241/240/240`) & uji *yaw* A-B-A `TAG #05` di atas *part* baja. |
| [`validasi_tahap1_20261203_cakupan_sudut_dan_orientasi.png`](charts/validasi_tahap1_20261203_cakupan_sudut_dan_orientasi.png) | Laju baca (`Hz`) & RSSI (`±1 SD`) seluruh sudut uji `Tahap 1` (`3 Des`). |
| **`charts/stage1-steps/` (`18` PNG)** | Skematik 2D `ilustrasi_langkah_01..18_2026120*.png`; lihat katalog beranotasi di [`03-step-schematics-catalog.md`](reports/stage1-validation-20261202-20261203/03-step-schematics-catalog.md). |

## 6. Dokumentasi Foto Setup v2 (`photos/`)

Slot foto fisik untuk tripod `z_ant = 1,45 m`, penandaan lantai `L = 3,000 m`, dan *part* baja `Tahap 2` dikelola di [`photos/README.md`](photos/README.md).

---
Kembali ke: [Dokumentasi Lapangan Utama](../../README.md) | [Arsip Baseline `01-baseline-v1`](../01-baseline-v1/README.md)
