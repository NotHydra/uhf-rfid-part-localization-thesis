# Kalibrasi 1D 3D-LDPL `Tahap 2` — Arsip Hari-1 (`2026-12-04 WITA`)

Dokumen induk ini mengarsipkan eksekusi lapangan **Hari-1 `Tahap 2`** pada **4 Desember 2026 (`13:44–16:56 WITA`)** di Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$) menggunakan konfigurasi **Revised Setup v2** (`L = 3,000 m`, `z_ant = 1,45 m`, *downtilt* `30°`, `Mode 8 / Miller-8 / Gen2 S0 / phase_angle ON`, `+30,0 dBm`, URA4 di lantai bawah `A2`, kabel `5 m / 3 m / 5 m`).

> [!IMPORTANT]
> **Status Provenansi (`TAHAP 2A — HARI-1 TERARSIP, LANJUTAN A3 SENIN 7 DES 2026`)**:
> 1. **Antena 1 (`Port 1`, `11` titik) & Antena 2 (`Port 2`, `6` titik)** pada `4 Des` **sama-sama direkam dengan orientasi konsisten menghadap `A2` (sisi lebar `86 mm` `TAG #05` datar `+Z` menghadap `A2` / bisektor `-45°`)** pada elevasi *part* baja **`z_tag ≈ 0,20 m` ($\Delta h = 1{,}25\text{ m}$)**: **`A1`** mencapai **`RSSI₀ = -74,68 dBm, n₁ = 0,823, R² = 0,7048, RMSE = 0,620 dB`** (`CORE_6`: **`-74,80 dBm, n₁ = 0,816, R² = 0,8145, RMSE = 0,489 dB`**) dan **`A2`** mencapai **`RSSI₀ = -71,94 dBm, n₂ = 1,021, R² = 0,8346, RMSE = 0,493 dB`**. Keduanya dinyatakan **valid tanpa perlu kalibrasi ulang `A1` pada Senin `7 Desember 2026`**.
> 2. Hanya pengukuran **`A3` (`11` titik diagnostik *yaw* ad-hoc, kemiringan negatif `n₃ = -0,859`)** yang melenceng orientasi dan **wajib diambil ulang pada Senin `7 Desember 2026`** (setelah verifikasi paritas `T05`), dilanjutkan evaluasi 2D penuh `U01–U09`.
> 3. Berkas `hist_*` pada arsip ini masih menghitung koordinat *real-time* memakai bundel *baseline* v1 (`CALIB-PREMACHINING-FIELD-20261117`, `32.472` baris + `10 UNKNOWN`), sehingga **bukan metrik akurasi final `Tahap 2`**. Aliran *idle* pasca-`Tahap 1` pada `3 Des 12:04–13:52 WITA` (`49.880` baris) tidak diekspor ke `datasets/` secara sengaja.

---

## 1. Struktur Laporan Modular

| Berkas | Judul Subbab | Cakupan Teknis Utama |
| :--- | :--- | :--- |
| [`01-day1-orientation-diagnostics-and-a2-lock.md`](01-day1-orientation-diagnostics-and-a2-lock.md) | Kalibrasi Valid `A1`/`A2` & Diagnostik Orientasi `A3` (`4 Des`) | Bukti dampak *hand pallet mover* (`SD 1,77 → 0,81 dB`), landasan literatur *Gold Open Access* LDPL per jangkar, tabel penuh kalibrasi valid `A1` (`11` titik menghadap `A2`), diagnostik `A3` (`11` titik *slope* negatif + bukti rotasi `3,50 m` `-4,80 dB`), penguncian `T05` (`618/641/620`), serta regresi & residual `A2` (`6` titik). |
| [`02-provisional-2d-lls-and-monday-handover.md`](02-provisional-2d-lls-and-monday-handover.md) | Evaluasi 2D Provisional (`T05`/`T01'`) & Daftar Lanjutan Senin (`7 Des`) | Catatan penyelesaian penandaan lantai (`33` titik 1D + sudut `T01/T03/T07/T09`), evaluasi 2D provisional *settled* `T05` (`803/803/803`, `E = 0,22 m`) & `T01' = 1,50 m A2` (`874/1321/333`, **`E = 0,29 m`** vs. `Baseline 1-Arah n = 2,0` `0,49 m`) beserta batas generalisasi, matriks evaluasi TA (dual baseline `γ = 4,0` & `n = 2,0`, *censoring*, mini-uji *yaw*/tinggi/*off-azimuth*), dan daftar eksekusi Senin. |
| [`02b-day1-per-port-charts-catalog.md`](02b-day1-per-port-charts-catalog.md) | Katalog `9` Grafik Terpisah Per-Port Hari-1 (`1 Chart = 1 Antena/Port`) | Pratinjau penuh *full timeline* sesi `4 Des`, *timeline* uji 2D provisional, dan *boxplot* uji 2D provisional yang dipecah khusus per antena (`A1/P1`, `A2/P2`, `A3/P3`) dengan skala sumbu Y seragam. |
| [`02c-day1-per-point-2d-charts-catalog.md`](02c-day1-per-point-2d-charts-catalog.md) | Katalog `5` Grafik Prediksi 2D Per-Titik Uji (`1 Titik = 1 Chart`) | Peta trilaterasi spasial seragam untuk setiap titik uji (`T05`, `T01` nominal, `T01 ~20–25 cm`, `T01 ~10–15 cm`, `T01'`) lengkap dengan lingkaran jarak `A2Cal`, vektor galat dual baseline, dan kartu telemetri LLS. |
| [`02d-day1-per-model-charts-catalog.md`](02d-day1-per-model-charts-catalog.md) | Katalog `33` Grafik Terpisah Per-Model (`1 Model = 1 Chart`) | Pemisahan bersih model `Terkalibrasi`, `Baseline 1-Arah (n = 2,0)`, dan `Backscatter 2-Arah (γ = 4,0)` pada peta 2D per-titik (`15`), peta vektor (`3`), bar galat (`3`), prediksi jarak 1D `A1`/`A2` (`6`), & kurva 3D-LDPL (`6`). |
| *(Mendatang)* `03-day2-locked-a3-and-final-bundle.md` | Lanjutan Hari-2: Kalibrasi Terkunci `A3` & Bundel Kalibrasi Final | Recalibrasi bertahap `6 → 11` titik `A3` menghadap `A2` (`7 Des 2026`, penandaan *censoring* `> 50%` *drop*), komparasi sebelum/sesudah penguncian `A3`, penggabungan dengan `A1`/`A2` Hari-1, dan `calibration_bundle_field.json`. |

---

## 2. Invarian Fisik & Operasional Baru yang Dikunci (`4 Des 2026`)

| Invarian | Nilai / Aturan Tervalidasi (`Tahap 2 Hari-1`) | Dasar Empiris & Pustaka |
| :--- | :--- | :--- |
| **Elevasi *Part* Baja & $\Delta h$** | **`z_tag ≈ 0,20 m`** → **$\Delta h = 1{,}45 - 0{,}20 = 1{,}25\text{ m}$**; proyeksi vertikal *boresight* `30°` di lantai $= 2{,}165\text{ m}$. | Ketinggian fisik *part* baja aktif `Tahap 2` (vs. `0,30 m` / $\Delta h = 1{,}15\text{ m}$ saat `Tahap 1`). |
| **Orientasi Terkunci `TAG #05`** | **Datar `+Z` di puncak *part* baja, sisi lebar `86 mm` menghadap `A2` (`-45°` bisektor)**. | Konsisten dipakai pada `A1` (`14:04`) dan `A2` (`16:19`), lalu dikunci resmi di `T05` (`618/641/620` → `803/803/803`) pasca-anomali `A3`. |
| **Sterilisasi *Hand Pallet Mover*** | *Hand pallet mover* baja **wajib dikeluarkan** dari bay sebelum jendela ukur bersih dimulai. | Keberadaan *mover* menggandakan `SD` (`1,77 → 0,81 dB` di `A1 1,00 m`; `1,73 dB` di `A2 1,00 m`). |
| **Integritas *On-Metal* Baja** | **Jangan melepas `EL-UHF-MT05`** dari *part* baja untuk menjangkau titik terhalang; substitusi jarak terdekat (mis. `2,75 m` menggantikan `3,50 m A2`). | Menjaga *tuning* impedansi *ground-plane* baja dan elevasi konstan `z_tag ≈ 0,20 m`. |
| **Kalibrasi 1D Per Jangkar** | Kalibrasi 1D `(RSSI₀,ᵢ, nᵢ)` dievaluasi per antena sembari menjaga seluruh 3 *port* memindai (*TDMA duty cycle* konstan), dengan penandaan titik tersensor kiri (`> 50%` *drop* bacaan). | *Gold Open Access*: Pereira (2025, `10.3390/s25082542`), El-Absi dkk. (2020, `10.3390/s20143933`; 2023, `10.1109/ACCESS.2023.3317892`), Karttunen dkk. (2021, `10.3390/s21030987`); Jo & Kim (2018, `10.3390/s18113987`) untuk LLS. |

---

## 3. Inventaris Dataset Imutabel & Grafik Analitis Hari-1

### Dataset PostgreSQL (`campaigns/02-revised-v2/datasets/`)

| Berkas CSV | Ukuran | Baris | Rentang (`WITA`) | Cakupan |
| :--- | :---: | :---: | :---: | :--- |
| [`raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_all_epcs.csv`](../../datasets/raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_all_epcs.csv) | `18,42 MB` | `138.348` | `4 Des 13:44:39–16:56:26` | Seluruh `4` EPC Hari-1 (`128.989` `TAG #05`, `9.349` `TAG #10`, `9` & `1` *stray* minor); memuat kolom `received_at_wita`. |
| [`raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv`](../../datasets/raw_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_tag05_part.csv) | `17,17 MB` | `128.989` | `4 Des 13:45:48–16:56:26` | Subset `TAG #05` (`38.847` P1 / `43.784` P2 / `46.358` P3; `128.930` berfase = `99,95%`); sumber penuh grafik Hari-1. |
| [`hist_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_all_epcs.csv`](../../datasets/hist_kalibrasi_dan_eval_tahap2_hari1_20261204_1344_1656_wita_all_epcs.csv) | `6,54 MB` | `32.482` | `4 Des 13:44:39–16:56:26` | Riwayat inferensi *runtime* Hari-1 (`1.949 CURRENT`, `22.885 FAILED`, `7.648 OUT_OF_BOUNDS`; masih bundel v1 `20261117`). |

### Grafik Analitis (`campaigns/02-revised-v2/charts/`)

- **Grafik Ringkasan Multi-Panel (`3` PNG)**:
  - [`kalibrasi_tahap2_hari1_20261204_a1_a3_diagnostik_orientasi.png`](../../charts/kalibrasi_tahap2_hari1_20261204_a1_a3_diagnostik_orientasi.png) — Ringkasan 3-panel `A1` (`11` titik menghadap `A2`; catatan: label panel gambar masih arsip historis `4 Des`), `A3` (`11` titik kemiringan negatif), dan bukti rotasi *yaw* `3,50 m A3` (`-4,80 dB`).
  - [`kalibrasi_tahap2_hari1_20261204_a2_ldpl_terkunci.png`](../../charts/kalibrasi_tahap2_hari1_20261204_a2_ldpl_terkunci.png) — Ringkasan OLS 3D-LDPL `A2` terkunci (`6` titik, `RSSI₀ = -71,94 dBm, n₂ = 1,021, R² = 0,8346`), kontrol *pallet mover*, dan paritas `T05`.
  - [`eval2d_provisional_tahap2_hari1_20261204_t05_t01.png`](../../charts/eval2d_provisional_tahap2_hari1_20261204_t05_t01.png) — Ringkasan peta vektor galat 2D & komparasi galat Euklidean di `T05` (`0,22 m`) dan `T01'` (`0,29 m`).
- **Grafik Terpisah `1 Chart = 1 Topik` (`charts/stage2-day1/`, `17` PNG, dibangkitkan oleh `scripts/generate_v2_separated_charts.py`)**:
  - **Sesi Penuh**: [`tahap2_hari1_20261204_full_timeline_rssi.png`](../../charts/stage2-day1/tahap2_hari1_20261204_full_timeline_rssi.png)
  - **Antena 1 (`VALID_LOCKED`)**: [`timeline`](../../charts/stage2-day1/a1_full_timeline_rssi.png) · [`boxplot`](../../charts/stage2-day1/a1_rssi_boxplot_and_trimming.png) · [`regresi 3D-LDPL`](../../charts/stage2-day1/a1_ldpl_3d_regression.png) · [`uji jarak 1D`](../../charts/stage2-day1/a1_1d_distance_prediction_test.png)
  - **Antena 2 (`VALID_LOCKED`)**: [`timeline`](../../charts/stage2-day1/a2_full_timeline_rssi.png) · [`boxplot`](../../charts/stage2-day1/a2_rssi_boxplot_and_trimming.png) · [`regresi 3D-LDPL`](../../charts/stage2-day1/a2_ldpl_3d_regression.png) · [`uji jarak 1D`](../../charts/stage2-day1/a2_1d_distance_prediction_test.png)
  - **Antena 3 (`DIAGNOSTIC_INVALID_YAW`)**: [`timeline`](../../charts/stage2-day1/a3_full_timeline_rssi.png) · [`boxplot`](../../charts/stage2-day1/a3_rssi_boxplot_and_trimming.png) · [`regresi 3D-LDPL`](../../charts/stage2-day1/a3_ldpl_3d_regression.png) · [`uji rotasi yaw`](../../charts/stage2-day1/a3_yaw_rotation_diagnostic_test.png)
  - **Evaluasi 2D Provisional (`T05`/`T01'`)**: [`timeline 2D`](../../charts/stage2-day1/eval2d_provisional_timeline_rssi.png) · [`boxplot 2D`](../../charts/stage2-day1/eval2d_provisional_rssi_boxplot.png) · [`peta vektor 2D`](../../charts/stage2-day1/eval2d_provisional_2d_vector_map.png) · [`bar galat`](../../charts/stage2-day1/eval2d_provisional_error_comparison.png)
  - **Versi Per-Port (`charts/stage2-day1/per-port/`, `9` PNG)**: Lihat katalog pratinjau lengkap di [`02b-day1-per-port-charts-catalog.md`](02b-day1-per-port-charts-catalog.md).
  - **Versi Per-Titik Uji 2D (`charts/stage2-day1/per-test-point/`, `5` PNG)**: Lihat katalog peta trilaterasi individual di [`02c-day1-per-point-2d-charts-catalog.md`](02c-day1-per-point-2d-charts-catalog.md).
  - **Versi Per-Model (`charts/stage2-day1/per-model/`, `33` PNG)**: Pemisahan `Terkalibrasi` vs. `1-Arah n = 2,0` vs. `Backscatter γ = 4,0` — lihat [`02d-day1-per-model-charts-catalog.md`](02d-day1-per-model-charts-catalog.md).

---

## 4. Ringkasan Skor Hari-1 & Gerbang Lanjutan Senin (`7 Des 2026`)

| Antena / Uji | Kondisi Orientasi | Hasil OLS 3D-LDPL / 2D LLS (`Δh = 1,25 m`) | Status Validitas | Tindak Lanjut Senin (`7 Des`) |
| :--- | :--- | :--- | :---: | :--- |
| **`A1` (`Port 1`)** | **Terkunci menghadap `A2`** (`-45°` bisektor) | `ALL_11`: `RSSI₀ = -74,68`, `n₁ = 0,823`, `R² = 0,7048` (`CORE_6`: `0,816 / 0,8145`) | **`VALID_LOCKED`** | Pertahankan (**tidak perlu kalibrasi ulang**; siap masuk bundel final pasca-`A3`). |
| **`A3` (`Port 3`)** | *Yaw* ad-hoc (`14:50`) | `ALL_11`: `RSSI₀ = -79,06`, `n₃ = -0,859`, `R² = 0,3538` (terbalik) | `DIAGNOSTIC_INVALID_YAW` | Ulang `6` titik inti (lanjut `11` jika cukup waktu) menghadap `A2` *(prioritas wajib)*; tandai *drop* `> 50%`. |
| **`A2` (`Port 2`)** | **Terkunci menghadap `A2`** | **`6` titik (`1,00–3,00 m`)**: **`RSSI₀ = -71,94`**, **`n₂ = 1,021`**, **`R² = 0,8346`**, **`RMSE = 0,493 dB`** *(tersensor `3,00 m`: `84` bacaan)* | **`VALID_LOCKED`** | Pertahankan; lengkapi `5` titik sela jika waktu cukup & cek paritas `T05`. |
| **2D Provisional** | **Terkunci menghadap `A2`** | `T05`: `A2Cal 0,22 m` (`1-arah 0,03 m`); **`T01'` (`1,50 m A2`)**: **`A2Cal 0,29 m`** (`1-arah 0,49 m`) | **`VALID_PROVISIONAL`** *(Jangan digeneralisasi)* | Uji penuh `U01–U09` independen, mini-uji *yaw*/tinggi/`±30°`, `FR-01..FR-11`, & foto fisik. |

---
Kembali ke: [Indeks Laporan Kampanye v2](../README.md) | [Kampanye 02 Revised v2](../../README.md)
