# Evaluasi 2D Grid `3×3` (`U01–U09`) `Tahap 2B` — Hari-2 (`2026-12-07 WITA`)

Dokumen induk ini mengarsipkan evaluasi lokalisasi 2D penuh **`9` titik grid `3×3` (`U01–U09`)** pada **7 Desember 2026 (`14:33:15–15:28:45 WITA`)** di Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$) menggunakan **Revised Setup v2** (`L = 3,000 m`, `z_ant = 1,45 m`, *downtilt* `30°`, `Mode 8 / Miller-8 / Gen2 S0 / phase_angle ON`, `50` kanal `frequency_mhz` aktif, *part* baja pengganti `z_tag ≈ 0,25 m` / $\Delta h = 1{,}20\text{ m}$).

> [!IMPORTANT]
> **Status Provenansi & Batas Validitas (`TAHAP 2B — HARI-2 TERARSIP, BUNDEL RUNTIME TETAP`)**:
> 1. Seluruh `9` titik `U01–U09` terekam penuh (`100–225 dtk/titik`, `224–1.412` bacaan/port) dengan `100%` `frequency_mhz` (`902,750–927,250 MHz`) dan `99,95%` `phase_angle`, serta seluruh basis data telah di-*backup* terverifikasi ke `repository/traceability-application-server/storage/app/backups/backup_traceability_20261207_075610_manual.dump` (`63 MB`, PostgreSQL `18.6` `-F c`, `sha256sum -c OK`, `467.093` total baris termasuk `130.897` baris `7 Des`).
> 2. Karena sesi Hari-2 memakai ***part* baja pengganti (`z_tag ≈ 0,25 m` vs. Hari-1 `0,20 m`)** dan memerlukan **penyesuaian *yaw* tag per-titik** pada `5` titik (`U07`, `U06`, `U03`, `U02`, `U04`) agar ketiga antena membaca konsisten, beda RSSI antar-*port* terkompresi (`< 0,7 dB`) sehingga estimasi 2D seluruh model tertarik ke pusat segitiga `(2,20; 4,80)`. Oleh sebab itu, evaluasi ini diarsipkan sebagai **evaluasi empiris *offline* multi-model** tanpa mengubah bundel *runtime* `traceability-inference-server` (`CALIB-PREMACHINING-FIELD-20261117`).
> 3. **Item yang Sengaja Ditunda/Dilewati/Dibatalkan (`7–8 Des 2026`)**: Mini-uji opsional `U05` (*yaw*/tinggi/`±30°`, dilewati atas keputusan penulis `7 Des 15:05 WITA`), uji pergerakan periodik (ditunda `7 Des 15:32 WITA` lalu **dibatalkan resmi** atas keputusan penulis `8 Des 2026`), daftar cek formal `FR-01..FR-11` (tertunda), dan unggah foto fisik `.jpg` (`photos/` masih `0` berkas, tertunda).

---

## 1. Struktur Laporan Modular `Tahap 2B`

| Berkas | Judul Subbab | Cakupan Teknis Utama |
| :--- | :--- | :--- |
| [`01-grid-u01-u09-telemetry-and-orientation-log.md`](01-grid-u01-u09-telemetry-and-orientation-log.md) | Telemetri Penuh `U01–U09` & Log Orientasi | Urutan lapangan `U07 → U08 → U09 → U06 → U03 → U02 → U01 → U04 → U05`, tabel `reads`, `tmean20`, `SD`, `TAG #10`, catatan perubahan orientasi tiap titik, & grafik *timeline*/*boxplot* 3-*port*. |
| [`02-multi-model-lls-accuracy-repeatability-and-fallback.md`](02-multi-model-lls-accuracy-repeatability-and-fallback.md) | Akurasi 2D Multi-Model, Presisi, & *Fallback* | Evaluasi `e_k`, MAE, RMSE lintas `5` model (`A2Cal`, `Per-Jangkar A3 4-pt`, `Per-Jangkar A3 6-pt`, `1-Arah n = 2,0`, `Backscatter γ = 4,0`), presisi jendela `2,5 dtk` ($s_x, s_y, s_{xy}$ vs. Raw-RSSI LLS), *fallback* `TERTAHAN`, *convex hull*, & *clamping* 3D→2D. |
| [`02b-day2-per-port-charts-catalog.md`](02b-day2-per-port-charts-catalog.md) | Katalog `9` Grafik Per-Port Hari-2 | Pemecahan `1 chart = 1 port` untuk *full timeline* sesi Hari-2, *timeline* grid `U01–U09`, dan *boxplot* `U01–U09`. |
| [`02c-day2-per-point-2d-charts-catalog.md`](02c-day2-per-point-2d-charts-catalog.md) | Katalog `9` Peta 2D Per-Titik Uji (`U01–U09`) | Peta trilaterasi individual (`1 titik = 1 chart`) berisi lingkaran $\hat{d}_{xy,i}$ `A2Cal`, vektor galat keempat model berbatas, dan kartu telemetri. |
| [`02d-day2-per-model-charts-catalog.md`](02d-day2-per-model-charts-catalog.md) | Katalog `52` Grafik Per-Model Hari-2 | Pemisahan `1 model = 1 chart` untuk peta `U01–U09` (`36`), peta vektor agregat (`4`), bar galat (`4`), serta kurva 3D-LDPL (`4`) & prediksi jarak 1D `A3` (`4`). |

---

## 2. Ringkasan Metrik Evaluasi 2D Lintas Model (`9` Titik `U01–U09`, $\Delta h = 1{,}20\text{ m}$)

| Model Propagasi (`LDPL + LLS`, *Truncated Mean* $\alpha = 0{,}20$) | `MAE` (`m`) | `RMSE` (`m`) | *Inside* (`U01/02/04`) | *Boundary* (`U03/05/07`) | *Outside* (`U06/08/09`) | *Clamping* 3D→2D | Catatan Empiris |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`A2Cal` Seragam** (`H1: -71,94 / n=1,021`) | **`1,288`** | **`1,358`** | `1,33` | `1,19` | `1,34` | `3/27` (`11,1%`) | Stabil terendah di antara model terkalibrasi; terbaik di `U05` (`0,42 m`). |
| **`Per-Jangkar` (`A1/A2 H1 + A3 4-pt H2`)** | `1,455` | `1,505` | `1,39` | `1,62` | `1,35` | `7/27` (`25,9%`) | Bias *offset* antar-*part* (`H1 0,20 m` vs. `H2 0,25 m`). |
| **`Per-Jangkar` (`A1/A2 H1 + A3 6-pt H2`)** | **`8,077`** | **`11,762`** | `1,39` | `12,49` | `10,34` | `8/27` (`29,6%`) | **Divergensi ekstrem** (maks `22,97 m` di `U09`) akibat $n_3 = 0{,}386$. |
| **`Baseline 1-Arah` ($n = 2{,}0$)** | `1,198` | `1,284` | `1,27` | `1,07` | `1,26` | `8/27` (`29,6%`) | Kolaps hampir persis ke sentroid `(2,20; 4,80)`. |
| **`Backscatter 2-Arah` ($\gamma = 4{,}0$)** | `1,183` | `1,271` | `1,25` | `1,04` | `1,25` | `16/27` (`59,3%`) | *Clamping* mayoritas menjepit estimasi tepat di `(2,20; 4,80)`. |

---

## 3. Dataset Imutabel & Grafik Terkait Hari-2

- **Dataset CSV (`campaigns/02-revised-v2/datasets/`)**:
  - [`raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_all_epcs.csv`](../../datasets/raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_all_epcs.csv) (`18,42 MiB`, `130.897` baris, `6` EPC).
  - [`raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv`](../../datasets/raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv) (`16,83 MiB`, `119.540` baris `TAG #05`, `100%` `frequency_mhz`, `99,95%` `phase_angle`).
  - [`hist_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_all_epcs.csv`](../../datasets/hist_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_all_epcs.csv) (`5,27 MiB`, `26.351` baris riwayat *runtime* v1).
- **Grafik Reproduksibel (`charts/stage2-day2/`, `83` PNG via `scripts/generate_v2_day2_charts.py`)**: `13` grafik topik utama (`7` pada [`03-day2-a3-recalibration-and-a2-check.md`](../stage2-1d-ldpl/03-day2-a3-recalibration-and-a2-check.md) + `6` pada subbab `01` & `02`), `9` `per-port/` (`02b`), `9` `per-test-point/` (`02c`), dan `52` `per-model/` (`02d`).

---
Kembali ke: [Indeks Laporan Pengujian v2](../README.md) | [Laporan Kalibrasi 1D (`Tahap 2A`)](../stage2-1d-ldpl/README.md) | [Pengujian 02 Revised v2](../../README.md)
