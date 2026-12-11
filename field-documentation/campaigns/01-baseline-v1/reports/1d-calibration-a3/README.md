# Laporan Lengkap Kalibrasi Empiris LDPL — Antena 3 (`antenna_port = 3`)
- **Tanggal Pelaksanaan**: `17 November 2026` (`14:36–16:32 WITA`)
- **Lokasi**: Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$)
- **Antena Acuan 3**: Chainway Ant-RC05 (5 dBi RHCP), koordinat $(3{,}60\text{ m}, 6{,}80\text{ m})$, azimut $225^\circ$, elevasi aktual lapangan $z_{\text{ant}} = 0{,}60\text{ m}$ *(sesuai sesi kalibrasi Antena 1 & 2)*
- **Reader & Konfigurasi**: Chainway URA4 (`device_identifier = 5c571638`), **hanya `Port 3` aktif** (`rf_power_dbm = 30,0 dBm`; `Port 1, 2, 4` `isEnabled = false` guna mencegah pantulan VSWR terbuka), `gen2_session = S1`, `gen2_q_value = 4`, `scan_interval_ms = 100 ms`, kabel koaksial *low-loss* $5\text{ m}$
- **EPC Target**: `E280689400004035E34544F1` (`TAG #05`), $z_{\text{tag}} \approx 0{,}30\text{ m}$
- **Total Observasi Mentah Terekam (`14:36–16:32 WITA`)**: **94,968 baris** (`62,762` baris di 12 segmen eksperimen terstruktur + `32,206` baris di segmen transisi/perpindahan palet & pasca-*pickup*)

> **Konvensi Numerik & Reproduksibilitas**: Seluruh langkah antara (*intermediate*) ditampilkan hingga **4 angka di belakang koma** menggunakan presisi *floating-point* penuh agar cocok 100% dengan keluaran skrip `calibration.py`. Angka pada tabel memakai titik (`.`) selaras dengan dataset CSV, sedangkan teks narasi memakai koma (`,`). Seluruh data observasi mentah tersimpan eksklusif di CSV [`datasets/`](../../datasets/).

## Navigasi Dokumen Kalibrasi Modular

| Dokumen | Cakupan & Isi |
| :--- | :--- |
| [01-segment-statistics.md](01-segment-statistics.md) | Penurunan *step-by-step* statistik deskriptif & *Truncated Mean* ($\alpha=0{,}20$) seluruh `12` segmen + grafik *timeline* & *boxplot*. |
| [02-final-ols-regression-and-evaluation.md](02-final-ols-regression-and-evaluation.md) | Penurunan OLS *step-by-step* **Model A Final**, *Baseline* Ruang Bebas ($n=2{,}0$), prediksi *in-sample*, serta uji evaluasi 1D (`T1–T3`) + grafik regresi. |
| [03-comparison-model-variants.md](03-comparison-model-variants.md) | Penurunan OLS *step-by-step* lengkap `4` varian model pembanding non-final (`F3.0_FORKLIFT`, `F4.0_PRE`, `5 Titik`, dan `Zona Primer 1,00–2,50 m`). |

## 1. Tautan Dataset Mentah Lengkap (CSV)
- [raw_antena3_full_timeline_1436_1632_wita.csv](../../datasets/raw_antena3_full_timeline_1436_1632_wita.csv) — seluruh **94,968 baris** observasi mentah `Port 3` untuk `TAG #05` dari `14:36:12` hingga `16:32:48 WITA`.
- [raw_antena3_experiment_segments.csv](../../datasets/raw_antena3_experiment_segments.csv) — **62,762 baris** berlabel `segment_id`, `status`, dan `distance_m` untuk `12` segmen eksperimen.
- [raw_antena3_transition_only.csv](../../datasets/raw_antena3_transition_only.csv) — **32,206 baris** selama jeda, pergeseran palet, dan pasca-*pickup* akhir `T3`.

## 2. Ringkasan Seluruh Segmen Eksperimen & Kalibrasi (Final & Tidak Digunakan)

| ID | Kategori & Kondisi | $d$ (m) | Rentang Waktu (WITA) | $N_{\text{raw}}$ | $N_{\text{trim}}$ ($\alpha=0{,}20$) | Mean (dBm) | **Truncated Mean (dBm)** | Median (dBm) | Std Dev $\sigma$ (dB) | Min / Max (dBm) | Status | Alasan / Catatan |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `PRE_OUTAGE` | 1.00 m (pra-pemulihan) — Inisialisasi awal, reset jam OS, 2x putus daya, & drain outbox | `1.00` | `14:36:12–15:24:48` | `10,423` | `6,255` | `-75.21` | **`-74.82`** | `-74.30` | `1.97` | `-82.3` / `-68.8` | `TIDAK_DIGUNAKAN` | Mencakup fase reset jam ke 2026-03-17 dan dua insiden putus daya (~15:15 & ~15:24 WITA) sebelum port dikunci ke Port 3. |
| `F1.0` | 1.00 m — Posisi atas part menghadap ke atas (window stabil) | `1.00` | `15:24:49–15:26:40` | `2,815` | `1,689` | `-74.03` | **`-74.03`** | `-74.00` | `0.23` | `-74.7` / `-73.1` | `FINAL_KALIBRASI` | Masuk regresi OLS Model A Final Antena 3 (sd = 0,23 dB, ~25 Hz). |
| `F1.5` | 1.50 m — Posisi atas part menghadap ke atas | `1.50` | `15:33:50–15:34:50` | `1,338` | `804` | `-76.53` | **`-76.30`** | `-76.00` | `1.40` | `-81.1` / `-72.5` | `FINAL_KALIBRASI` | Masuk regresi OLS Model A Final Antena 3. |
| `F2.0` | 2.00 m — Posisi atas part menghadap ke atas | `2.00` | `15:38:25–15:38:58` | `823` | `495` | `-76.76` | **`-76.70`** | `-76.50` | `0.94` | `-78.8` / `-74.2` | `FINAL_KALIBRASI` | Masuk regresi OLS Model A Final Antena 3. |
| `F2.5` | 2.50 m — Posisi atas part menghadap ke atas | `2.50` | `15:46:13–15:46:50` | `222` | `134` | `-78.68` | **`-78.71`** | `-78.70` | `0.93` | `-81.9` / `-74.9` | `FINAL_KALIBRASI` | Titik RSSI terlemah (lembah interferensi destruktif); masuk Model A Final. |
| `F3.0_FORKLIFT` | 3.00 m (gangguan forklift) — Forklift membawa part melintas ~0,5 m | `3.00` | `15:50:35–15:56:29` | `8,772` | `5,264` | `-75.51` | **`-75.23`** | `-74.80` | `2.09` | `-81.5` / `-70.9` | `TIDAK_DIGUNAKAN` | 3 kali perlintasan forklift menurunkan RSSI sesaat ke -78,4 s/d -79,2 dBm; dipisahkan dari Model A Final. |
| `F3.0` | 3.00 m — Posisi atas part menghadap ke atas (window tenang bebas forklift) | `3.00` | `15:56:30–15:57:59` | `2,261` | `1,357` | `-74.08` | **`-74.06`** | `-74.10` | `0.41` | `-76.6` / `-72.9` | `FINAL_KALIBRASI` | Sub-window stasioner murni bebas forklift; masuk Model A Final sesuai pilihan model final. |
| `F4.0_PRE` | 4.00 m (pra-penyesuaian) — Sebelum penyesuaian orientasi Antena 3 | `4.00` | `16:01:25–16:09:59` | `11,409` | `6,847` | `-75.88` | **`-75.57`** | `-75.40` | `1.20` | `-83.2` / `-72.8` | `TIDAK_DIGUNAKAN` | Digantikan segmen F4.0 pasca verifikasi dan penyesuaian orientasi Antena 3. |
| `F4.0` | 4.00 m — Posisi atas part menghadap ke atas (pasca-orientasi s/d sebelum diangkat) | `4.00` | `16:10:00–16:21:30` | `15,632` | `9,380` | `-77.00` | **`-76.92`** | `-77.00` | `1.16` | `-82.1` / `-74.2` | `FINAL_KALIBRASI` | Window stasioner penuh pasca penyesuaian orientasi; masuk Model A Final. |
| `T1` | Uji Prediksi Buta 1 (aktual 3,25 m) | `3.25` | `16:22:35–16:24:25` | `2,713` | `1,629` | `-75.66` | **`-75.73`** | `-75.70` | `0.99` | `-80.3` / `-71.8` | `UJI_PREDIKSI_1D` | Validasi out-of-sample 1D: lereng turun puncak pantulan konstruktif 3,00 -> 4,00 m. |
| `T2` | Uji Prediksi Buta 2 (aktual 2,75 m) | `2.75` | `16:27:05–16:29:59` | `4,191` | `2,515` | `-73.93` | **`-73.80`** | `-73.80` | `1.01` | `-79.5` / `-69.6` | `UJI_PREDIKSI_1D` | Validasi out-of-sample 1D: awal puncak standing wave (-73,80 dBm > F1.0 -74,03 dBm). |
| `T3` | Uji Prediksi Buta 3 (aktual 1,75 m, sebelum pickup 16:32:30) | `1.75` | `16:31:00–16:32:29` | `2,163` | `1,299` | `-75.91` | **`-75.77`** | `-75.60` | `1.18` | `-79.7` / `-71.3` | `UJI_PREDIKSI_1D` | Validasi out-of-sample 1D di zona linear normal (< 2,50 m); seluruh model unggul atas Ruang Bebas. |

## 3. Hasil Pemrosesan Model LDPL Terkalibrasi (OLS) & Perbandingan Varian

Model Log-Distance Path Loss (LDPL) pada jarak acuan $d_0 = 1{,}00\text{ m}$ diformulasikan sebagai:

$$\overline{\text{RSSI}}_3(d) = \text{RSSI}_{0,3} - 10 \cdot n_3 \cdot \log_{10}\left(\frac{d}{d_0}\right)$$

dengan inversi estimasi jarak radial $\hat{d}_3 = 10^{(\text{RSSI}_{0,3} - \overline{\text{RSSI}}_3)/(10 \cdot n_3)}$. Berikut perbandingan ringkas seluruh kandidat model:

| Varian Model | Sumber Titik | $\text{RSSI}_{0,3}$ (dBm) | Eksponen $n_3$ | $R^2$ | MAE Radial (m) | RMSE Radial (m) | Status Penggunaan |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Model A Final (Atas *Part*, 6 titik bersih)** | `F1.0, F1.5, F2.0, F2.5, F3.0 (bebas forklift), F4.0` | **`-75.09`** | **`0.315`** | **`0.1421`** | **`2.826`** | **`4.871`** | **DIPAKAI (Final Antena 3)** |
| Varian Memakai `F3.0_FORKLIFT` | `F1.0..F2.5, F3.0_FORKLIFT, F4.0` | `-75.04` | `0.391` | `0.2828` | `1.787` | `2.692` | Pembanding saat forklift melintas di 3,00 m |
| Varian Memakai `F4.0_PRE` | `F1.0..F3.0, F4.0_PRE` | `-75.39` | `0.155` | `0.0359` | `24.783` | `55.165` | Tidak dipakai (pra-penyesuaian orientasi Antena 3) |
| Varian 5 Titik (Tanpa `3,00 m`) | `F1.0, F1.5, F2.0, F2.5, F4.0` | `-74.94` | `0.539` | `0.5323` | `0.981` | `1.362` | Pembanding sensitivitas anomali *lobe* 3,00 m |
| Varian Zona Primer (`1,00–2,50 m`) | `F1.0, F1.5, F2.0, F2.5` | `-74.06` | `1.085` | `0.9442` | `0.137` | `0.164` | Analisis batas linearitas zona dekat (< 2,75 m) |
| *Baseline* Ruang Bebas ($n = 2{,}0$) | Referensi $1{,}00\text{ m}$ (`F1.0`) + $n = 2{,}0$ | `-74.03` | `2.000` | — | `1.038` | `1.405` | Pembanding Rumusan Masalah #2 |

## 4. Implikasi Teknis untuk Bundle Kalibrasi 3 Antena & Pengujian 2D
1. **Validasi Parameter Bengkel Logam (`src/config.py` & `src/schemas/spatial.py`)**: Model A Final Antena 3 menghasilkan $\text{RSSI}_{0,3} = -75.09\text{ dBm}$ (`-75.0928 dBm`), $n_3 = 0.315$ (`0.3151`), dan $R^2 = 0.1421$ (`LOW_R2_WARNING`). Bersama Antena 1 ($\text{RSSI}_{0,1} = -71{,}91\text{ dBm}$, $n_1 = 0{,}788$) dan Antena 2 ($\text{RSSI}_{0,2} = -77{,}71\text{ dBm}$, $n_2 = 0{,}219$), batas validasi keras pada `traceability-inference-server` diperluas ke $n \in [0{,}15,\ 4{,}0]$ dan $\text{RSSI}_0 \in [-90{,}0,\ -25{,}0]\text{ dBm}$ lalu diaktifkan melalui `CALIB-PREMACHINING-FIELD-20261117`.
2. **Zona *Standing Wave* (`2,75–4,00 m`)**: Di luar rentang linear `1,00–2,50 m` ($R^2 = 0{,}9442$, $\text{MAE} = 0{,}137\text{ m}$), pantulan konstruktif sisi barat jalur $225^\circ$ mengangkat RSSI di `2,75–3,00 m` melebihi `1,00 m`, sedangkan `4,00 m` menjadi batas aman terjauh sebelum koridor forklift. Pengujian 2D 3 antena akan mengevaluasi kemampuan LLS + ambang residual $\epsilon_{\max} = 2{,}5\text{ m}$ dalam meredam bias multi-antena.

## 5. Dokumentasi Foto Lapangan (`../../photos/`)

| Tahap / Jarak | Foto Dokumentasi | Waktu Tangkap (`WITA`) | Keterangan Fisik |
| :--- | :--- | :---: | :--- |
| Setup Antena 3 | [antena-3-setup-01.jpg](../../photos/antena-3-setup-01.jpg), [02](../../photos/antena-3-setup-02.jpg), [03](../../photos/antena-3-setup-03.jpg) | `16 Nov 2026` | Pemasangan tripod Antena 3 ($z=0{,}60\text{ m}$, $225^\circ$), geometri terhadap Antena 2, dan rute kabel URA4. |
| *Tag Carrier* | [part-tag-carrier-setup-01.jpg](../../photos/part-tag-carrier-setup-01.jpg) | `16 Nov 2026` | Posisi *part-associated tag carrier* di atas *part* baja menghadap ke atas. |
| Penandaan `1,00 m` | [antena-3-penandaan-1m.jpg](../../photos/antena-3-penandaan-1m.jpg) | `14:46:25` | Penandaan titik ukur & meteran pada jarak radial $1{,}00\text{ m}$ dari Antena 3. |
| Penandaan `1,50 m` | [antena-3-penandaan-1-5m.jpg](../../photos/antena-3-penandaan-1-5m.jpg) | `14:46:41` | Penandaan titik ukur & meteran pada jarak radial $1{,}50\text{ m}$ dari Antena 3. |
| Penandaan `2,00 m` | [antena-3-penandaan-2m.jpg](../../photos/antena-3-penandaan-2m.jpg) | `14:47:20` | Penandaan titik ukur & meteran pada jarak radial $2{,}00\text{ m}$ dari Antena 3. |
| Penandaan `2,50 m` | [antena-3-penandaan-2-5m.jpg](../../photos/antena-3-penandaan-2-5m.jpg) | `14:47:32` | Penandaan titik ukur & meteran pada jarak radial $2{,}50\text{ m}$ dari Antena 3. |
| Penandaan `3,00 m` | [antena-3-penandaan-3m.jpg](../../photos/antena-3-penandaan-3m.jpg) | `14:47:45` | Penandaan titik ukur & meteran pada jarak radial $3{,}00\text{ m}$ dari Antena 3. |
| Penandaan `4,00 m` | [antena-3-penandaan-4m.jpg](../../photos/antena-3-penandaan-4m.jpg) | `14:47:59` | Penandaan titik ukur & meteran pada jarak radial $4{,}00\text{ m}$ dari Antena 3. |
| Percobaan `1,00 m` | [antena-3-kalibrasi-1m.jpg](../../photos/antena-3-kalibrasi-1m.jpg) | `15:29:20` | Posisi palet & *tag* pada titik kalibrasi $1{,}00\text{ m}$ Antena 3. |
| Percobaan `1,50 m` | [antena-3-kalibrasi-1-5m.jpg](../../photos/antena-3-kalibrasi-1-5m.jpg) | `15:34:10` | Posisi palet & *tag* pada titik kalibrasi $1{,}50\text{ m}$ Antena 3. |
| Percobaan `2,00 m` | [antena-3-kalibrasi-2m.jpg](../../photos/antena-3-kalibrasi-2m.jpg) | `15:38:48` | Posisi palet & *tag* pada titik kalibrasi $2{,}00\text{ m}$ Antena 3. |
| Percobaan `2,50 m` | [antena-3-kalibrasi-2-5m.jpg](../../photos/antena-3-kalibrasi-2-5m.jpg) | `15:46:39` | Posisi palet & *tag* pada titik kalibrasi $2{,}50\text{ m}$ Antena 3. |
| Percobaan `3,00 m` | [antena-3-kalibrasi-3m.jpg](../../photos/antena-3-kalibrasi-3m.jpg) | `15:51:16` | Posisi palet & *tag* pada titik kalibrasi $3{,}00\text{ m}$ Antena 3. |
| Percobaan `4,00 m` | [antena-3-kalibrasi-4m.jpg](../../photos/antena-3-kalibrasi-4m.jpg) | `16:02:27` | Posisi palet & *tag* pada titik kalibrasi $4{,}00\text{ m}$ Antena 3. |

---

Kembali ke: [Indeks Laporan v1 (`reports/README.md`)](../README.md) | [Pengujian 01 Baseline v1](../../README.md) | [Dokumentasi Lapangan Utama](../../../../README.md)
