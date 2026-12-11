# Laporan Lengkap Kalibrasi Empiris LDPL — Antena 1 (`antenna_port = 1`)
- **Tanggal Pelaksanaan**: `16 November 2026` (`12:55–15:02 WITA`)
- **Lokasi**: Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$)
- **Antena Acuan 1**: Chainway Ant-RC05 (5 dBi RHCP), koordinat $(0{,}20\text{ m}, 3{,}40\text{ m})$, azimut $+45^\circ$, elevasi aktual $z_{\text{ant}} = 0{,}60\text{ m}$
- **Reader & Konfigurasi**: Chainway URA4 (`device_identifier = 5c571638`), `rf_power_dbm = 30,0 dBm`, `gen2_session = S1`, `gen2_q_value = 4`, `scan_interval_ms = 100 ms`, kabel koaksial *low-loss* $5\text{ m}$
- **EPC Target**: `E280689400004035E34544F1` (`TAG #05`), $z_{\text{tag}} \approx 0{,}30\text{ m}$
- **Total Observasi Mentah Terekam (`12:55–15:02 WITA`)**: **38,447 baris** (`3,954` baris di 18 segmen eksperimen berisi data + 1 segmen `H6` bernilai 0 baris + `34,493` baris di segmen transisi/pergeseran palet)

> **Konvensi Numerik & Reproduksibilitas**: Seluruh langkah antara (*intermediate*) dalam penurunan matematis di bawah ditampilkan hingga **4 angka di belakang koma**, sedangkan perhitungan akhir tetap menggunakan presisi *floating-point* penuh agar cocok 100% dengan keluaran skrip `calibration.py`. Angka pada tabel menggunakan pemisah titik (`.`) selaras dengan dataset CSV, sedangkan teks narasi memakai koma (`,`). Seluruh data observasi mentah tersimpan eksklusif di CSV [`datasets/`](../../datasets/).

## Navigasi Dokumen Kalibrasi Modular

| Dokumen | Cakupan & Isi |
| :--- | :--- |
| [01-segment-statistics.md](01-segment-statistics.md) | Penurunan *step-by-step* statistik deskriptif & *Truncated Mean* ($\alpha=0{,}20$) seluruh segmen + grafik *timeline* & *boxplot*. |
| [02-final-ols-regression-and-evaluation.md](02-final-ols-regression-and-evaluation.md) | Penurunan OLS *step-by-step* **Model Final**, *Baseline* Ruang Bebas ($n=2{,}0$), prediksi *in-sample*, serta uji evaluasi 1D + grafik regresi. |
| [03-comparison-model-variants.md](03-comparison-model-variants.md) | Penurunan OLS *step-by-step* lengkap seluruh varian model pembanding non-final. |

## 1. Tautan Dataset Mentah Lengkap (CSV)
- [raw_antena1_full_timeline_1255_1502_wita.csv](../../datasets/raw_antena1_full_timeline_1255_1502_wita.csv) — seluruh **38,447 baris** observasi mentah `Port 1` untuk `TAG #05` dari `12:55:00` hingga `15:02:54 WITA`.
- [raw_antena1_experiment_segments.csv](../../datasets/raw_antena1_experiment_segments.csv) — **3,954 baris** berlabel `segment_id`, `status`, dan `distance_m` untuk seluruh segmen uji/kalibrasi.
- [raw_antena1_transition_only.csv](../../datasets/raw_antena1_transition_only.csv) — **34,493 baris** selama jeda, pergeseran palet, dan diskusi antar-titik.

## 2. Ringkasan Seluruh Segmen Eksperimen & Kalibrasi (Final & Tidak Digunakan)

| ID | Kategori & Kondisi | $d$ (m) | Rentang Waktu (WITA) | $N_{\text{raw}}$ | $N_{\text{trim}}$ ($\alpha=0{,}20$) | Mean (dBm) | **Truncated Mean (dBm)** | Median (dBm) | Std Dev $\sigma$ (dB) | Min / Max (dBm) | Status | Alasan / Catatan |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `O1` | 1.00 m — Rebah mendatar di atas flens part | `1.00` | `13:00:00–13:01:00` | `332` | `200` | `-76.25` | **`-75.74`** | `-75.60` | `1.60` | `-81.3` / `-74.3` | `TIDAK_DIGUNAKAN` | Tag rebah mendatar menghadap atas di flens besi; detuning logam & misorientasi (mean `-76,25 dBm`). |
| `O2` | 1.00 m — Dipegang vertikal bebas di udara (uji isolasi) | `1.00` | `13:18:20–13:18:59` | `264` | `160` | `-68.62` | **`-68.34`** | `-68.70` | `4.73` | `-82.4` / `-57.7` | `TIDAK_DIGUNAKAN` | Tag dipegang tangan bebas tanpa bodi part baja; tidak merepresentasikan kondisi operasional. |
| `H1` | 1.00 m — Gantung vertikal di sisi part | `1.00` | `13:21:20–13:22:30` | `534` | `322` | `-71.60` | **`-71.56`** | `-71.40` | `2.48` | `-79.7` / `-65.2` | `TIDAK_DIGUNAKAN` | Digantikan Seri 2 (posisi atas part) agar visibilitas 360 derajat ke 3 antena terjaga. |
| `H2` | 1.50 m — Gantung vertikal di sisi part | `1.50` | `13:26:56–13:27:28` | `245` | `147` | `-72.52` | **`-72.57`** | `-72.70` | `1.70` | `-76.4` / `-68.2` | `TIDAK_DIGUNAKAN` | Digantikan Seri 2 (posisi atas part). |
| `H3` | 2.00 m — Gantung vertikal di sisi part | `2.00` | `13:31:53–13:32:25` | `232` | `140` | `-75.94` | **`-76.28`** | `-76.40` | `1.77` | `-80.0` / `-71.0` | `TIDAK_DIGUNAKAN` | Digantikan Seri 2 (posisi atas part). |
| `H4` | 3.00 m — Gantung vertikal di sisi part (ganti part palet) | `3.00` | `13:44:04–13:44:39` | `154` | `94` | `-77.27` | **`-77.36`** | `-77.40` | `1.61` | `-82.5` / `-71.7` | `TIDAK_DIGUNAKAN` | Digantikan Seri 2 (posisi atas part); part awal diambil untuk proses bengkel. |
| `H5` | 4.00 m — Gantung vertikal di sisi part | `4.00` | `13:51:13–13:53:20` | `11` | `7` | `-78.85` | **`-78.79`** | `-78.70` | `1.07` | `-81.0` / `-77.0` | `TIDAK_DIGUNAKAN` | Digantikan Seri 2; laju baca lambat (11 sampel/127 dtk) karena mendekati lantai sensitivitas. |
| `H5_RAISE` | 4.00 m — Uji naik elevasi sedikit sambil vertikal | `4.00` | `13:56:50–13:57:20` | `1` | `1` | `-80.90` | **`-80.90`** | `-80.90` | `0.00` | `-80.9` / `-80.9` | `TIDAK_DIGUNAKAN` | Hanya 1 bacaan pada `13:57:10 WITA` (`-80,90 dBm`) di batas sensitivitas. |
| `H6` | 6.00 m — Uji jangkauan maksimum gantung vertikal | `6.00` | `14:03:20–14:04:03` | `0` | `0` | — | — | — | — | — | `TIDAK_DIGUNAKAN` | 0 bacaan (out-of-range pada z_tag = 0,30 m). |
| `F2.5_OLD` | 2.50 m (awal) — Posisi atas part menghadap ke atas | `2.50` | `14:11:13–14:12:46` | `257` | `155` | `-72.98` | **`-72.85`** | `-72.90` | `1.67` | `-79.7` / `-67.3` | `TIDAK_DIGUNAKAN` | Variansi tinggi (sigma = 1,67 dB) & rata-rata melambung (-72,85 dBm); digantikan pengambilan ulang F2.5. |
| `F1.0` | 1.00 m — Posisi atas part menghadap ke atas | `1.00` | `14:18:45–14:19:18` | `286` | `172` | `-71.56` | **`-71.54`** | `-71.50` | `0.45` | `-72.9` / `-70.7` | `FINAL_KALIBRASI` | Masuk regresi OLS final Antena 1. |
| `F1.5` | 1.50 m — Posisi atas part menghadap ke atas | `1.50` | `14:23:03–14:23:36` | `281` | `169` | `-74.31` | **`-74.34`** | `-74.30` | `0.44` | `-75.9` / `-71.4` | `FINAL_KALIBRASI` | Masuk regresi OLS final Antena 1. |
| `F2.0` | 2.00 m — Posisi atas part menghadap ke atas | `2.00` | `14:27:48–14:28:20` | `259` | `157` | `-73.82` | **`-74.00`** | `-74.00` | `1.74` | `-77.1` / `-69.4` | `FINAL_KALIBRASI` | Masuk regresi OLS final Antena 1. |
| `F3.0` | 3.00 m — Posisi atas part menghadap ke atas | `3.00` | `14:30:58–14:31:30` | `273` | `165` | `-74.89` | **`-74.90`** | `-74.90` | `0.34` | `-76.2` / `-73.5` | `FINAL_KALIBRASI` | Masuk regresi OLS final Antena 1. |
| `F4.0` | 4.00 m — Posisi atas part menghadap ke atas | `4.00` | `14:34:24–14:34:56` | `153` | `93` | `-77.34` | **`-77.24`** | `-77.30` | `1.17` | `-81.2` / `-75.0` | `FINAL_KALIBRASI` | Masuk regresi OLS final Antena 1. |
| `T1` | Uji Prediksi 1 (aktual ~1,75 m) | `1.75` | `14:42:09–14:42:24` | `132` | `80` | `-74.49` | **`-74.55`** | `-74.50` | `0.45` | `-75.5` / `-72.6` | `UJI_PREDIKSI_1D` | Validasi 1D out-of-sample pada jarak ~1,75 m. |
| `F2.5` | 2.50 m (ulang) — Posisi atas part menghadap ke atas | `2.50` | `14:47:22–14:47:55` | `276` | `166` | `-74.87` | **`-74.84`** | `-74.90` | `0.75` | `-78.1` / `-73.5` | `FINAL_KALIBRASI` | Pengambilan ulang bersih (sigma = 0,75 dB); masuk regresi OLS final Antena 1. |
| `T2` | Uji Prediksi 2 (diam di 2,50 m) | `2.50` | `14:48:57–14:49:12` | `130` | `78` | `-74.52` | **`-74.49`** | `-74.40` | `0.99` | `-76.3` / `-69.9` | `UJI_PREDIKSI_1D` | Validasi drift temporal statis pada jarak 2,50 m. |
| `T3` | Uji Prediksi 3 (aktual ~3,25 m) | `3.25` | `14:54:56–14:55:11` | `134` | `82` | `-74.08` | **`-74.08`** | `-74.10` | `0.15` | `-74.6` / `-73.7` | `UJI_PREDIKSI_1D` | Validasi 1D out-of-sample pada jarak ~3,25 m (efek two-ray reflection). |

## 3. Hasil Pemrosesan Model LDPL Terkalibrasi (OLS) & Perbandingan Varian

Model Log-Distance Path Loss (LDPL) pada jarak acuan $d_0 = 1{,}00\text{ m}$ diformulasikan sebagai:

$$\overline{\text{RSSI}}_1(d) = \text{RSSI}_{0,1} - 10 \cdot n_1 \cdot \log_{10}\left(\frac{d}{d_0}\right)$$

dengan inversi estimasi jarak radial $\hat{d}_1 = 10^{(\text{RSSI}_{0,1} - \overline{\text{RSSI}}_1)/(10 \cdot n_1)}$. Berikut perbandingan ringkas seluruh kandidat model yang diproses dari data lapangan Antena 1:

| Varian Model | Sumber Titik | $\text{RSSI}_{0,1}$ (dBm) | Eksponen $n_1$ | $R^2$ | MAE Radial (m) | RMSE Radial (m) | Status Penggunaan |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Model Final (Atas *Part*, 6 titik)** | `F1.0, F1.5, F2.0, F2.5 (ulang), F3.0, F4.0` | **`-71.91`** | **`0.788`** | **`0.8644`** | **`0.382`** | **`0.458`** | **DIPAKAI (Final Antena 1)** |
| Model Sebelum Ulang `2,50 m` | `F1.0, F1.5, F2.0, F2.5_OLD, F3.0, F4.0` | `-71.77` | `0.727` | `0.6628` | `0.647` | `0.870` | Tidak dipakai (tertarik outlier `F2.5_OLD`) |
| Model 5 Titik (Tanpa `2,50 m`) | `F1.0, F1.5, F2.0, F3.0, F4.0` | `-71.92` | `0.796` | `0.8663` | `0.416` | `0.475` | Pembanding saat uji awal |
| Model Seri 1 (Gantung Vertikal) | `H1, H2, H3, H4, H5` (`1,00–4,00 m`) | `-71.37` | `1.266` | `0.9394` | `0.182` | `0.239` | Tidak dipakai (orientasi diganti) |
| *Baseline* Ruang Bebas ($n = 2{,}0$) | Referensi $1{,}00\text{ m}$ (`F1.0`) + $n = 2{,}0$ | `-71.54` | `2.000` | — | `0.906` | `1.168` | Pembanding Rumusan Masalah #2 |

## 4. Implikasi Teknis untuk Tahap Selanjutnya (`calibrate_ldpl.py` & Antena 2–3)
1. **Penyesuaian Batas Validasi `src/config.py` / `calibration.py`**: Dengan kabel koaksial $5\text{ m}$, posisi *tag* di atas *part* baja ($z_{\text{tag}} \approx 0{,}30\text{ m}$), dan lingkungan bengkel berlogam (*waveguide effect*), parameter terukur Antena 1 adalah $\text{RSSI}_{0,1} = -71{,}91\text{ dBm}$ (`-71.9053 dBm`) dan $n_1 = 0{,}788$ (`0.7885`). Batas validasi keras di `src/config.py` (`n in [1.5, 4.0]`, `RSSI_0 in [-60.0, -25.0]`) perlu disesuaikan sebelum pembuatan bundle lapangan akhir.
2. **Konsistensi Antena 2 & 3**: Lanjutkan kalibrasi Antena 2 & Antena 3 menggunakan posisi *tag carrier* yang sama (di atas *part*, menghadap ke atas, $z_{\text{tag}} \approx 0{,}30\text{ m}$) pada 6 jarak (`1.00, 1.50, 2.00, 2.50, 3.00, 4.00 m`) setelah memastikan tripod Antena 3 kembali di `(3,60, 6,80)`.

## 5. Dokumentasi Foto Lapangan (`../../photos/`)

| Tahap / Jarak | Foto Dokumentasi | Waktu Tangkap (`WITA`) | Keterangan Fisik |
| :--- | :--- | :---: | :--- |
| Setup Antena 1 | [antena-1-setup-01.jpg](../../photos/antena-1-setup-01.jpg), [02](../../photos/antena-1-setup-02.jpg), [03](../../photos/antena-1-setup-03.jpg) | `16 Nov 2026` | Pemasangan tripod Antena 1 ($z=0{,}60\text{ m}$, $+45^\circ$), kabel koaksial $5\text{ m}$, dan konektor. |
| *Tag Carrier* & Uji Lantai | [part-tag-carrier-setup-01.jpg](../../photos/part-tag-carrier-setup-01.jpg), [uji-01](../../photos/uji-baca-4-tag-lantai-01.jpg), [02](../../photos/uji-baca-4-tag-lantai-02.jpg), [03](../../photos/uji-baca-4-tag-lantai-03.jpg) | `16 Nov 2026` | Penempatan *part-associated tag carrier* di atas *part* baja dan uji baca 4 tag di lantai. |
| Penandaan `1,00 m` | [antena-1-penandaan-1m.jpg](../../photos/antena-1-penandaan-1m.jpg) | `11:04:32` | Penandaan titik kapur & meteran pada jarak radial $1{,}00\text{ m}$. |
| Penandaan `1,50 m` | [antena-1-penandaan-1-5m.jpg](../../photos/antena-1-penandaan-1-5m.jpg) | `11:04:47` | Penandaan titik kapur & meteran pada jarak radial $1{,}50\text{ m}$. |
| Penandaan `2,00 m` | [antena-1-penandaan-2m.jpg](../../photos/antena-1-penandaan-2m.jpg) | `11:05:30` | Penandaan titik kapur & meteran pada jarak radial $2{,}00\text{ m}$. |
| Penandaan `3,00 m` | [antena-1-penandaan-3m.jpg](../../photos/antena-1-penandaan-3m.jpg) | `11:05:42` | Penandaan titik kapur & meteran pada jarak radial $3{,}00\text{ m}$. |
| Penandaan `4,00 m` | [antena-1-penandaan-4m.jpg](../../photos/antena-1-penandaan-4m.jpg) | `11:06:02` | Penandaan titik kapur & meteran pada jarak radial $4{,}00\text{ m}$. |
| Penandaan `6,00 m` | [antena-1-penandaan-6m.jpg](../../photos/antena-1-penandaan-6m.jpg) | `11:06:27` | Penandaan titik kapur & meteran pada jarak radial $6{,}00\text{ m}$ (uji jangkauan `H6`). |
| Percobaan `1,00 m` | [antena-1-kalibrasi-1m.jpg](../../photos/antena-1-kalibrasi-1m.jpg) | `14:21:15` | Posisi palet & *tag* pada titik kalibrasi $1{,}00\text{ m}$ Antena 1. |
| Percobaan `1,50 m` | [antena-1-kalibrasi-1-5m.jpg](../../photos/antena-1-kalibrasi-1-5m.jpg) | `14:23:58` | Posisi palet & *tag* pada titik kalibrasi $1{,}50\text{ m}$ Antena 1. |
| Percobaan `2,00 m` | [antena-1-kalibrasi-2m.jpg](../../photos/antena-1-kalibrasi-2m.jpg) | `14:28:26` | Posisi palet & *tag* pada titik kalibrasi $2{,}00\text{ m}$ Antena 1. |
| Percobaan `2,50 m` | [antena-1-kalibrasi-2-5m.jpg](../../photos/antena-1-kalibrasi-2-5m.jpg) | `14:55:26` | Dokumentasi foto percobaan titik kalibrasi $2{,}50\text{ m}$ Antena 1. |
| Percobaan `3,00 m` | [antena-1-kalibrasi-3m.jpg](../../photos/antena-1-kalibrasi-3m.jpg) | `14:31:40` | Posisi palet & *tag* pada titik kalibrasi $3{,}00\text{ m}$ Antena 1. |
| Percobaan `4,00 m` | [antena-1-kalibrasi-4m.jpg](../../photos/antena-1-kalibrasi-4m.jpg) | `14:35:24` | Posisi palet & *tag* pada titik kalibrasi $4{,}00\text{ m}$ Antena 1. |

---

Kembali ke: [Indeks Laporan v1 (`reports/README.md`)](../README.md) | [Pengujian 01 Baseline v1](../../README.md) | [Dokumentasi Lapangan Utama](../../../../README.md)
