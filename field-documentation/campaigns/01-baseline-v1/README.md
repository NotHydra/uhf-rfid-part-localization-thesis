# Pengujian 01 — Baseline Setup v1 (`16–27 November 2026`)

> [!IMPORTANT]
> **Status Provenansi (`SUPERSEDED / DIAGNOSTIC BASELINE`)**: Pengujian ini mengarsipkan konfigurasi fisik awal (`L = 3,40 m`, `z_ant = 0,60 m`, elevasi datar `0°`, `Gen2 S1`) beserta hasil kalibrasi `CALIB-PREMACHINING-FIELD-20261117` dan diagnostik 2D `24/27 Nov 2026`. Seluruh dataset di sini **tidak boleh dicampur** dengan pengujian aktif [`02-revised-v2`](../02-revised-v2/README.md).

---

## 1. Profil Fisik & RF Baseline v1

- **Area Uji**: $13{,}00\text{ m} \times 7{,}00\text{ m}$ (area bengkel terbuka *Pre-Machining* PT KRA, marka cat kuning $9\text{ cm}$).
- **Reader**: Chainway URA4 (Android 13, `device_identifier = 5c571638`), daya $+30{,}0\text{ dBm}$, Gen2 Sesi `S1`, *Dynamic Q = 4*, *Scan Interval* `100 ms`.
- **Antena & Geometri**: 3 unit Chainway Ant-RC05 (`5 dBi` RHCP, $80^\circ\text{ H} \times 70^\circ\text{ E}$), elevasi seragam $z_{\text{ant}} = 0{,}60\text{ m}$ datar (`0°`), segitiga siku-siku $L = 3{,}40\text{ m}$:
  - **Antena 1 (`Port 1`)**: $(0{,}20; 3{,}40)\text{ m}$, azimut $+45^\circ$, kabel $5\text{ m}$.
  - **Antena 2 (`Port 2`)**: $(0{,}20; 6{,}80)\text{ m}$, azimut $-45^\circ$, terindikasi kabel $3\text{ m}$.
  - **Antena 3 (`Port 3`)**: $(3{,}60; 6{,}80)\text{ m}$, azimut $225^\circ$, kabel $5\text{ m}$.
- **Target**: `TAG #05` (`E280689400004035E34544F1`) pada *part-associated tag carrier* di *part* baja ($z_{\text{tag}} \approx 0{,}30\text{ m}$), ditambah diagnostik tripod `TAG #04` ($z \approx 0{,}60\text{ m}$) pada `27 Nov`.

---

## 2. Indeks Laporan Modular (`reports/`)

| Laporan | Cakupan | Sampel Bersih | Parameter / Metrik Kunci | Status |
| :--- | :--- | :---: | :--- | :---: |
| [`1d-calibration-a1/README.md`](reports/1d-calibration-a1/README.md) | Kalibrasi 1D A1 (`1,00–4,00 m`) | `1.528` / `38.447` | $\text{RSSI}_0=-71{,}91$, $n=0{,}788$, $R^2=0{,}8644$, MAE `0,382 m` | **BASELINE-V1 (DIGANTIKAN)** |
| [`1d-calibration-a2/README.md`](reports/1d-calibration-a2/README.md) | Kalibrasi 1D A2 (`1,00–4,00 m`) | `1.109` / `3.122` | $\text{RSSI}_0=-77{,}71$, $n=0{,}219$, $R^2=0{,}5562$, MAE `0,772 m` | **BASELINE-V1 (DIGANTIKAN)** |
| [`1d-calibration-a3/README.md`](reports/1d-calibration-a3/README.md) | Kalibrasi 1D A3 (`1,00–4,00 m` + `T1–T3`) | `23.091` / `94.968` | $\text{RSSI}_0=-75{,}09$, $n=0{,}315$, $R^2=0{,}1421$, MAE `2,826 m` | **BASELINE-V1 (DIGANTIKAN)** |
| [`2d-diagnostic-20261124/README.md`](reports/2d-diagnostic-20261124/README.md) | Diagnostik Port & Grid `3×3` (`24 Nov`) | `7.646` `TAG #05` (`4/9` 3-*port*) | LDPL MAE `64,045 m` vs. Ruang Bebas **`1,481 m`** | **DIAGNOSTIK** |
| [`2d-diagnostic-20261127/README.md`](reports/2d-diagnostic-20261127/README.md) | Tripod `TAG #04` & *Part* `T01–T09` (`27 Nov`) | `75.229` *raw* (`4/9` 3-*port*) | LDPL MAE `10,662 m` vs. Ruang Bebas **`1,464 m`** | **DIAGNOSTIK** |

---

## 3. Katalog Dataset Imutabel (`datasets/`, `16` CSV)

| Berkas CSV | Ukuran | Baris | Rentang (`WITA`) | Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| [`raw_antena1_full_timeline_1255_1502_wita.csv`](datasets/raw_antena1_full_timeline_1255_1502_wita.csv) | `4,54 MB` | `38.447` | `16 Nov 12:55–15:02` | Rekaman penuh Port 1 `TAG #05`. |
| [`raw_antena1_experiment_segments.csv`](datasets/raw_antena1_experiment_segments.csv) | `551 KB` | `3.954` | `16 Nov 13:00–14:55` | Berlabel 19 segmen kalibrasi A1. |
| [`raw_antena1_transition_only.csv`](datasets/raw_antena1_transition_only.csv) | `3,97 MB` | `34.493` | `16 Nov 12:55–15:02` | Observasi transisi antar-titik A1. |
| [`raw_antena2_full_timeline_1618_1702_wita.csv`](datasets/raw_antena2_full_timeline_1618_1702_wita.csv) | `356 KB` | `3.122` | `16 Nov 16:18–17:02` | Rekaman penuh Port 2 (termasuk insiden URA4). |
| [`raw_antena2_experiment_segments.csv`](datasets/raw_antena2_experiment_segments.csv) | `255 KB` | `1.775` | `16 Nov 16:18–17:01` | Berlabel 9 segmen uji A2. |
| [`raw_antena2_transition_only.csv`](datasets/raw_antena2_transition_only.csv) | `155 KB` | `1.347` | `16 Nov 16:20–16:59` | Observasi transisi antar-titik A2. |
| [`raw_antena3_full_timeline_1436_1632_wita.csv`](datasets/raw_antena3_full_timeline_1436_1632_wita.csv) | `10,83 MB` | `94.968` | `17 Nov 14:36–16:32` | Rekaman penuh Port 3 kalibrasi & uji 1D. |
| [`raw_antena3_experiment_segments.csv`](datasets/raw_antena3_experiment_segments.csv) | `8,96 MB` | `62.762` | `17 Nov 14:36–16:32` | Berlabel 12 segmen kalibrasi & `T1–T3` A3. |
| [`raw_antena3_transition_only.csv`](datasets/raw_antena3_transition_only.csv) | `3,67 MB` | `32.206` | `17 Nov 15:26–16:32` | Observasi transisi & jeda A3. |
| [`raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv`](datasets/raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv) | `872 KB` | `7.646` | `24 Nov 17:22–17:45` | Target `TAG #05` 9 titik `T01–T09`. |
| [`raw_eval2d_diagnostik_20261124_1722_1745_wita_all_epcs.csv`](datasets/raw_eval2d_diagnostik_20261124_1722_1745_wita_all_epcs.csv) | `1,18 MB` | `10.365` | `24 Nov 17:22–17:45` | Gabungan `TAG #05` + `2.719` *background* `TAG #10`. |
| [`raw_eval2d_diagnostik_20261124_1445_1721_wita_pretest_all_epcs.csv`](datasets/raw_eval2d_diagnostik_20261124_1445_1721_wita_pretest_all_epcs.csv) | `20,35 MB` | `178.502` | `24 Nov 14:45–17:21` | Prapengujian: isolasi `50 cm`, tukar kabel `P1↔P3`, `TAG #04`. |
| [`raw_eval2d_diagnostik_20261127_1440_1700_wita_tag04_tripod.csv`](datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_tag04_tripod.csv) | `5,89 MB` | `50.804` | `27 Nov 14:40–17:00` | Uji ketinggian tripod `TAG #04` (`z ≈ 0,60 m`). |
| [`raw_eval2d_diagnostik_20261127_1440_1700_wita_tag05_part.csv`](datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_tag05_part.csv) | `2,20 MB` | `18.980` | `27 Nov 14:40–17:00` | *Safety-net* `TAG #05` `T01–T09` + tahan statis `5 mnt T05`. |
| [`raw_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv`](datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv) | `8,73 MB` | `75.229` | `27 Nov 14:40–17:00` | Seluruh 9 EPC sesi sore `27 Nov`. |
| [`hist_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv`](datasets/hist_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv) | `2,70 MB` | `13.307` | `27 Nov 14:40–17:00` | Riwayat inferensi koordinat PostgreSQL (`27 Nov`). |

---

## 4. Katalog Grafik Analitis (`charts/`, `18` PNG)

| Grup | Berkas Grafik |
| :--- | :--- |
| **Antena 1 (`4`)** | [`timeline`](charts/antena1_full_timeline_rssi.png) · [`boxplot`](charts/antena1_raw_rssi_boxplot_and_trimming.png) · [`ldpl`](charts/antena1_ldpl_regression_comparison.png) · [`prediksi 1D`](charts/antena1_distance_prediction_and_1d_tests.png) |
| **Antena 2 (`4`)** | [`timeline`](charts/antena2_full_timeline_rssi.png) · [`boxplot`](charts/antena2_raw_rssi_boxplot_and_trimming.png) · [`ldpl`](charts/antena2_ldpl_regression_comparison.png) · [`prediksi 1D`](charts/antena2_distance_prediction_and_1d_tests.png) |
| **Antena 3 (`4`)** | [`timeline`](charts/antena3_full_timeline_rssi.png) · [`boxplot`](charts/antena3_raw_rssi_boxplot_and_trimming.png) · [`ldpl`](charts/antena3_ldpl_regression_comparison.png) · [`prediksi 1D`](charts/antena3_distance_prediction_and_1d_tests.png) |
| **Diagnostik `24 Nov` (`3`)** | [`grid 3×3`](charts/eval2d_diagnostik_20261124_grid_3x3.png) · [`timeline RSSI`](charts/eval2d_diagnostik_20261124_timeline_rssi.png) · [`LLS vs RB`](charts/eval2d_diagnostik_20261124_lls_vs_freespace.png) |
| **Diagnostik `27 Nov` (`3`)** | [`tripod vs part`](charts/eval2d_diagnostik_20261127_tag04_tripod_vs_tag05_coverage.png) · [`timeline RSSI`](charts/eval2d_diagnostik_20261127_timeline_rssi.png) · [`LLS vs RB`](charts/eval2d_diagnostik_20261127_lls_vs_freespace_offline.png) |

---

## 5. Katalog Foto Fisik Setup v1 (`photos/`, `49` JPG Terkurasi + `19` JPG Diagnostik `24 Nov`, Lokal via `.gitignore`)

- **Foto Tambahan Diagnostik 2D (`24 Nov 2026`, `19` JPG)**: Lihat [`photos/diag-20261124-20261126.md`](photos/diag-20261124-20261126.md) (seluruh berkas `.jpg` disimpan lokal dan diabaikan oleh `.gitignore`).

### 5.1 Setup Instrumen, *Tag Carrier*, & Uji Baca Awal (`13` Foto)
- **Antena 1**: [`setup-01`](photos/antena-1-setup-01.jpg) · [`setup-02`](photos/antena-1-setup-02.jpg) · [`setup-03`](photos/antena-1-setup-03.jpg)
- **Antena 2**: [`setup-01`](photos/antena-2-setup-01.jpg) · [`setup-02`](photos/antena-2-setup-02.jpg) · [`setup-03`](photos/antena-2-setup-03.jpg)
- **Antena 3**: [`setup-01`](photos/antena-3-setup-01.jpg) · [`setup-02`](photos/antena-3-setup-02.jpg) · [`setup-03`](photos/antena-3-setup-03.jpg)
- **Carrier & Uji Lantai**: [`part-tag-carrier-setup-01`](photos/part-tag-carrier-setup-01.jpg) · [`uji-4-tag-01`](photos/uji-baca-4-tag-lantai-01.jpg) · [`uji-4-tag-02`](photos/uji-baca-4-tag-lantai-02.jpg) · [`uji-4-tag-03`](photos/uji-baca-4-tag-lantai-03.jpg)

### 5.2 Penandaan & Percobaan Kalibrasi 1D (`36` Foto)

| Antena & Tahap | `1,0 m` | `1,5 m` | `2,0 m` | `2,5 m` / `6,0 m` | `3,0 m` | `4,0 m` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **A1 — Penandaan** | [1 m](photos/antena-1-penandaan-1m.jpg) | [1,5 m](photos/antena-1-penandaan-1-5m.jpg) | [2 m](photos/antena-1-penandaan-2m.jpg) | [6 m](photos/antena-1-penandaan-6m.jpg) | [3 m](photos/antena-1-penandaan-3m.jpg) | [4 m](photos/antena-1-penandaan-4m.jpg) |
| **A1 — Kalibrasi** | [1 m](photos/antena-1-kalibrasi-1m.jpg) | [1,5 m](photos/antena-1-kalibrasi-1-5m.jpg) | [2 m](photos/antena-1-kalibrasi-2m.jpg) | [2,5 m](photos/antena-1-kalibrasi-2-5m.jpg) | [3 m](photos/antena-1-kalibrasi-3m.jpg) | [4 m](photos/antena-1-kalibrasi-4m.jpg) |
| **A2 — Penandaan** | [1 m](photos/antena-2-penandaan-1m.jpg) | [1,5 m](photos/antena-2-penandaan-1-5m.jpg) | [2 m](photos/antena-2-penandaan-2m.jpg) | [2,5 m](photos/antena-2-penandaan-2-5m.jpg) | [3 m](photos/antena-2-penandaan-3m.jpg) | [4 m](photos/antena-2-penandaan-4m.jpg) |
| **A2 — Kalibrasi** | [1 m](photos/antena-2-kalibrasi-1m.jpg) | [1,5 m](photos/antena-2-kalibrasi-1-5m.jpg) | [2 m](photos/antena-2-kalibrasi-2m.jpg) | [2,5 m](photos/antena-2-kalibrasi-2-5m.jpg) | [3 m](photos/antena-2-kalibrasi-3m.jpg) | [4 m](photos/antena-2-kalibrasi-4m.jpg) |
| **A3 — Penandaan** | [1 m](photos/antena-3-penandaan-1m.jpg) | [1,5 m](photos/antena-3-penandaan-1-5m.jpg) | [2 m](photos/antena-3-penandaan-2m.jpg) | [2,5 m](photos/antena-3-penandaan-2-5m.jpg) | [3 m](photos/antena-3-penandaan-3m.jpg) | [4 m](photos/antena-3-penandaan-4m.jpg) |
| **A3 — Kalibrasi** | [1 m](photos/antena-3-kalibrasi-1m.jpg) | [1,5 m](photos/antena-3-kalibrasi-1-5m.jpg) | [2 m](photos/antena-3-kalibrasi-2m.jpg) | [2,5 m](photos/antena-3-kalibrasi-2-5m.jpg) | [3 m](photos/antena-3-kalibrasi-3m.jpg) | [4 m](photos/antena-3-kalibrasi-4m.jpg) |

---
Kembali ke: [Dokumentasi Lapangan Utama](../../README.md) | [Pengujian Aktif `02-revised-v2`](../02-revised-v2/README.md)
