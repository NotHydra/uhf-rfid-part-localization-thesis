# Laporan Lengkap Kalibrasi Empiris LDPL — Antena 2 (`antenna_port = 2`)
- **Tanggal Pelaksanaan**: `16 November 2026` (`16:18–17:02 WITA`)
- **Lokasi**: Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$)
- **Antena Acuan 2**: Chainway Ant-RC05 (5 dBi RHCP), koordinat $(0{,}20\text{ m}, 6{,}80\text{ m})$, azimut $-45^\circ$, elevasi aktual $z_{\text{ant}} = 0{,}60\text{ m}$
- **Reader & Konfigurasi**: Chainway URA4 (`device_identifier = 5c571638`), `rf_power_dbm = 30,0 dBm`, `gen2_session = S1`, `gen2_q_value = 4`, `scan_interval_ms = 100 ms`, kabel koaksial *low-loss* $5\text{ m}$
- **EPC Target**: `E280689400004035E34544F1` (`TAG #05`), $z_{\text{tag}} \approx 0{,}30\text{ m}$
- **Total Observasi Mentah Terekam (`16:18–17:02 WITA`)**: **3,122 baris** (`1,775` baris di 9 segmen eksperimen terstruktur + `1,347` baris di segmen transisi/pergeseran palet)

> **Konvensi Numerik & Reproduksibilitas**: Seluruh langkah antara (*intermediate*) dalam penurunan matematis di bawah ditampilkan hingga **4 angka di belakang koma**, sedangkan perhitungan akhir tetap menggunakan presisi *floating-point* penuh agar cocok 100% dengan keluaran skrip `calibration.py`. Angka pada tabel menggunakan pemisah titik (`.`) selaras dengan dataset CSV, sedangkan teks narasi memakai koma (`,`). Seluruh data observasi mentah tersimpan eksklusif di CSV [`datasets/`](../../datasets/).

## Navigasi Dokumen Kalibrasi Modular

| Dokumen | Cakupan & Isi |
| :--- | :--- |
| [01-segment-statistics.md](01-segment-statistics.md) | Penurunan *step-by-step* statistik deskriptif & *Truncated Mean* ($\alpha=0{,}20$) seluruh segmen + grafik *timeline* & *boxplot*. |
| [02-final-ols-regression-and-evaluation.md](02-final-ols-regression-and-evaluation.md) | Penurunan OLS *step-by-step* **Model Final**, *Baseline* Ruang Bebas ($n=2{,}0$), prediksi *in-sample*, serta uji evaluasi 1D + grafik regresi. |
| [03-comparison-model-variants.md](03-comparison-model-variants.md) | Penurunan OLS *step-by-step* lengkap seluruh varian model pembanding non-final. |

## 1. Tautan Dataset Mentah Lengkap (CSV)
- [raw_antena2_full_timeline_1618_1702_wita.csv](../../datasets/raw_antena2_full_timeline_1618_1702_wita.csv) — seluruh **3,122 baris** observasi mentah `Port 2` untuk `TAG #05` dari `16:18:38` hingga `17:02:00 WITA`.
- [raw_antena2_experiment_segments.csv](../../datasets/raw_antena2_experiment_segments.csv) — **1,775 baris** berlabel `segment_id`, `status`, dan `distance_m` untuk seluruh segmen kalibrasi & non-final.
- [raw_antena2_transition_only.csv](../../datasets/raw_antena2_transition_only.csv) — **1,347 baris** selama jeda, pergeseran palet, dan persiapan antar-titik.

## 2. Ringkasan Seluruh Segmen Eksperimen & Kalibrasi (Final & Tidak Digunakan)

| ID | Kategori & Kondisi | $d$ (m) | Rentang Waktu (WITA) | $N_{\text{raw}}$ | $N_{\text{trim}}$ ($\alpha=0{,}20$) | Mean (dBm) | **Truncated Mean (dBm)** | Median (dBm) | Std Dev $\sigma$ (dB) | Min / Max (dBm) | Status | Alasan / Catatan |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| `T_CARRY` | Pergeseran awal membawa palet/tag mendekati Antena 2 | `1.00` | `16:18:38–16:19:02` | `149` | `91` | `-65.39` | **`-66.18`** | `-68.00` | `8.91` | `-79.8` / `-44.5` | `TIDAK_DIGUNAKAN` | Segmen transisi awal saat membawa part/tag mendekati Antena 2 (lonjakan RSSI hingga -44,5 dBm). |
| `F1.0_SETTLING` | 1.00 m (settling awal) — penempatan tag di titik 1,00 m | `1.00` | `16:19:03–16:19:14` | `53` | `33` | `-75.60` | **`-77.21`** | `-77.60` | `5.17` | `-81.1` / `-59.8` | `TIDAK_DIGUNAKAN` | Masih mengandung lonjakan penempatan tangan/tubuh operator hingga -59,8 dBm sebelum stabil di F1.0. |
| `F1.0` | 1.00 m — Posisi atas part menghadap ke atas (window stabil) | `1.00` | `16:19:15–16:20:30` | `373` | `225` | `-77.74` | **`-77.79`** | `-77.80` | `1.35` | `-82.3` / `-73.7` | `FINAL_KALIBRASI` | Window stasioner bersih; masuk regresi OLS final Antena 2. |
| `F1.5` | 1.50 m — Posisi atas part menghadap ke atas | `1.50` | `16:22:48–16:23:16` | `101` | `61` | `-78.13` | **`-78.01`** | `-78.00` | `1.15` | `-81.3` / `-74.9` | `FINAL_KALIBRASI` | Masuk regresi OLS final Antena 2. |
| `F2.0` | 2.00 m — Posisi atas part menghadap ke atas | `2.00` | `16:26:18–16:27:47` | `272` | `164` | `-78.82` | **`-78.86`** | `-78.90` | `1.17` | `-81.8` / `-75.2` | `FINAL_KALIBRASI` | Masuk regresi OLS final Antena 2. |
| `F2.5` | 2.50 m — Posisi atas part menghadap ke atas | `2.50` | `16:29:32–16:31:16` | `103` | `63` | `-78.06` | **`-77.85`** | `-77.70` | `1.58` | `-81.8` / `-74.4` | `FINAL_KALIBRASI` | Masuk regresi OLS final Antena 2 (efek pantulan konstruktif lokal mengangkat tmean ke -77,85 dBm). |
| `F3.0_OUTAGE` | 3.00 m (pra-pemulihan) — Fase URA4 putus daya & drain outbox | `3.00` | `16:37:00–16:51:19` | `464` | `280` | `-78.98` | **`-78.97`** | `-78.90` | `1.61` | `-84.5` / `-67.2` | `TIDAK_DIGUNAKAN` | Fase URA4 mengalami putus daya (baris CSV aktual pada `16:37:08–16:51:18 WITA`); jam OS sempat reset ke `2026-03-17`, disinkronkan via `cmd alarm set-time` & drain outbox. |
| `F3.0` | 3.00 m — Posisi atas part menghadap ke atas (pasca-drain) | `3.00` | `16:51:20–16:54:23` | `101` | `61` | `-78.71` | **`-78.70`** | `-78.50` | `1.25` | `-81.9` / `-75.9` | `FINAL_KALIBRASI` | Data bersih pasca sinkronisasi jam & outbox; masuk regresi OLS final Antena 2. |
| `F4.0` | 4.00 m — Posisi atas part menghadap ke atas | `4.00` | `16:59:07–17:01:25` | `159` | `97` | `-79.36` | **`-79.35`** | `-79.30` | `1.55` | `-83.0` / `-76.0` | `FINAL_KALIBRASI` | Masuk regresi OLS final Antena 2. |

## 3. Hasil Pemrosesan Model LDPL Terkalibrasi (OLS) & Perbandingan Varian

Model Log-Distance Path Loss (LDPL) pada jarak acuan $d_0 = 1{,}00\text{ m}$ diformulasikan sebagai:

$$\overline{\text{RSSI}}_2(d) = \text{RSSI}_{0,2} - 10 \cdot n_2 \cdot \log_{10}\left(\frac{d}{d_0}\right)$$

dengan inversi estimasi jarak radial $\hat{d}_2 = 10^{(\text{RSSI}_{0,2} - \overline{\text{RSSI}}_2)/(10 \cdot n_2)}$. Berikut perbandingan seluruh kandidat model yang diproses dari data lapangan Antena 2:

| Varian Model | Sumber Titik | $\text{RSSI}_{0,2}$ (dBm) | Eksponen $n_2$ | $R^2$ | MAE Radial (m) | RMSE Radial (m) | Status Penggunaan |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Model Final (Atas *Part*, 6 titik bersih)** | `F1.0, F1.5, F2.0, F2.5, F3.0, F4.0` | **`-77.71`** | **`0.219`** | **`0.5562`** | **`0.772`** | **`1.006`** | **DIPAKAI (Final Antena 2)** |
| Model dengan Window Settling Awal `F1.0` | `F1.0 (16:19:03–16:19:32), F1.5..F4.0` | `-77.64` | `0.236` | `0.5965` | `0.687` | `0.911` | Tidak dipakai (`F1.0` awal masih memuat `-59,8 dBm`) |
| Model 5 Titik (Tanpa `2,50 m`) | `F1.0, F1.5, F2.0, F3.0, F4.0` | `-77.77` | `0.247` | `0.8591` | `0.395` | `0.475` | Pembanding sensitivitas pantulan konstruktif `2,50 m` |
| Model Memakai `F3.0_OUTAGE` | `F1.0..F2.5, F3.0_OUTAGE, F4.0` | `-77.70` | `0.237` | `0.5874` | `0.679` | `0.830` | Tidak dipakai (fase putus daya & drain outbox) |
| *Baseline* Ruang Bebas ($n = 2{,}0$) | Referensi $1{,}00\text{ m}$ (`F1.0`) + $n = 2{,}0$ | `-77.79` | `2.000` | — | `1.255` | `1.562` | Pembanding Rumusan Masalah #2 |

## 4. Implikasi Teknis untuk Tahap Selanjutnya (`calibrate_ldpl.py` & Antena 3)
1. **Penyesuaian Batas Validasi `src/config.py` / `calibration.py`**: Antena 2 menghasilkan $\text{RSSI}_{0,2} = -77{,}71\text{ dBm}$ (`-77.7144 dBm`) dan eksponen $n_2 = 0{,}219$ (`0.2193`, $R^2 = 0{,}5562$). Seperti Antena 1 ($\text{RSSI}_{0,1} = -71{,}91\text{ dBm}$, $n_1 = 0{,}788$), kedua parameter berada di luar rentang teoretis awal `src/config.py` (`n in [1.5, 4.0]`, `RSSI_0 in [-60.0, -25.0]`) akibat kabel koaksial $5\text{ m}$, elevasi tag rendah ($z_{\text{tag}} \approx 0{,}30\text{ m}$), serta pantulan logam bengkel.
2. **Ketahanan Pemulihan Power-Cycle**: Saat URA4 terputus daya pada persiapan `3,00 m`, jam sistem kembali ke `2026-03-17` dan Tailscale menolak sertifikat TLS hingga disinkronkan ulang dengan `adb shell cmd alarm set-time`, `SYNC_TIME`, dan `MQTT_CONNECT` tanpa kehilangan observasi outbox.
3. **Lanjut ke Antena 3**: Lanjutkan kalibrasi Antena 3 (`(3,60 m, 6,80 m)`, azimut $225^\circ$) dengan posisi dan orientasi tag yang identik pada 6 jarak (`1.00, 1.50, 2.00, 2.50, 3.00, 4.00 m`).

## 5. Dokumentasi Foto Lapangan (`../../photos/`)

| Tahap / Jarak | Foto Dokumentasi | Waktu Tangkap (`WITA`) | Keterangan Fisik |
| :--- | :--- | :---: | :--- |
| Setup Antena 2 | [antena-2-setup-01.jpg](../../photos/antena-2-setup-01.jpg), [02](../../photos/antena-2-setup-02.jpg), [03](../../photos/antena-2-setup-03.jpg) | `16 Nov 2026` | Pemasangan tripod Antena 2 ($z=0{,}60\text{ m}$, $-45^\circ$), perspektif frontal, dan marka kuning. |
| *Tag Carrier* | [part-tag-carrier-setup-01.jpg](../../photos/part-tag-carrier-setup-01.jpg) | `16 Nov 2026` | Posisi *part-associated tag carrier* di atas *part* baja menghadap ke atas. |
| Penandaan `1,00 m` | [antena-2-penandaan-1m.jpg](../../photos/antena-2-penandaan-1m.jpg) | `16:15:57` | Penandaan titik ukur lantai pada jarak radial $1{,}00\text{ m}$ dari Antena 2. |
| Penandaan `1,50 m` | [antena-2-penandaan-1-5m.jpg](../../photos/antena-2-penandaan-1-5m.jpg) | `16:16:08` | Penandaan titik ukur lantai pada jarak radial $1{,}50\text{ m}$ dari Antena 2. |
| Penandaan `2,00 m` | [antena-2-penandaan-2m.jpg](../../photos/antena-2-penandaan-2m.jpg) | `16:16:18` | Penandaan titik ukur lantai pada jarak radial $2{,}00\text{ m}$ dari Antena 2. |
| Penandaan `2,50 m` | [antena-2-penandaan-2-5m.jpg](../../photos/antena-2-penandaan-2-5m.jpg) | `16:16:28` | Penandaan titik ukur lantai pada jarak radial $2{,}50\text{ m}$ dari Antena 2. |
| Penandaan `3,00 m` | [antena-2-penandaan-3m.jpg](../../photos/antena-2-penandaan-3m.jpg) | `16:16:38` | Penandaan titik ukur lantai pada jarak radial $3{,}00\text{ m}$ dari Antena 2. |
| Penandaan `4,00 m` | [antena-2-penandaan-4m.jpg](../../photos/antena-2-penandaan-4m.jpg) | `16:16:52` | Penandaan titik ukur lantai pada jarak radial $4{,}00\text{ m}$ dari Antena 2. |
| Percobaan `1,00 m` | [antena-2-kalibrasi-1m.jpg](../../photos/antena-2-kalibrasi-1m.jpg) | `16:19:40` | Posisi palet & *tag* pada titik kalibrasi $1{,}00\text{ m}$ Antena 2. |
| Percobaan `1,50 m` | [antena-2-kalibrasi-1-5m.jpg](../../photos/antena-2-kalibrasi-1-5m.jpg) | `16:23:50` | Posisi palet & *tag* pada titik kalibrasi $1{,}50\text{ m}$ Antena 2. |
| Percobaan `2,00 m` | [antena-2-kalibrasi-2m.jpg](../../photos/antena-2-kalibrasi-2m.jpg) | `16:28:10` | Posisi palet & *tag* pada titik kalibrasi $2{,}00\text{ m}$ Antena 2. |
| Percobaan `2,50 m` | [antena-2-kalibrasi-2-5m.jpg](../../photos/antena-2-kalibrasi-2-5m.jpg) | `16:59:48` | Dokumentasi foto percobaan titik kalibrasi $2{,}50\text{ m}$ Antena 2. |
| Percobaan `3,00 m` | [antena-2-kalibrasi-3m.jpg](../../photos/antena-2-kalibrasi-3m.jpg) | `16:32:56` | Dokumentasi foto percobaan titik kalibrasi $3{,}00\text{ m}$ Antena 2. |
| Percobaan `4,00 m` | [antena-2-kalibrasi-4m.jpg](../../photos/antena-2-kalibrasi-4m.jpg) | `16:55:21` | Dokumentasi foto percobaan titik kalibrasi $4{,}00\text{ m}$ Antena 2. |

---

Kembali ke: [Indeks Laporan v1 (`reports/README.md`)](../README.md) | [Pengujian 01 Baseline v1](../../README.md) | [Dokumentasi Lapangan Utama](../../../../README.md)
