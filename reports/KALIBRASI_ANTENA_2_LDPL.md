# Laporan Lengkap Kalibrasi Empiris LDPL — Antena 2 (`antenna_port = 2`)
- **Tanggal Pelaksanaan**: `16 November 2026` (`16:18–17:02 WITA`)
- **Lokasi**: Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$)
- **Antena Acuan 2**: Chainway Ant-RC05 (5 dBi RHCP), koordinat $(0{,}20\text{ m}, 6{,}80\text{ m})$, azimut $-45^\circ$, elevasi aktual $z_{\text{ant}} = 0{,}60\text{ m}$
- **Reader & Konfigurasi**: Chainway URA4 (`device_identifier = 5c571638`), `rf_power_dbm = 30,0 dBm`, `gen2_session = S1`, `gen2_q_value = 4`, `scan_interval_ms = 100 ms`, kabel koaksial *low-loss* $5\text{ m}$
- **EPC Target**: `E280689400004035E34544F1` (`TAG #05`), $z_{\text{tag}} \approx 0{,}30\text{ m}$
- **Total Observasi Mentah Terekam (`16:18–17:02 WITA`)**: **3,122 baris** (`1,775` baris di 9 segmen eksperimen terstruktur + `1,347` baris di segmen transisi/pergeseran palet)

> **Konvensi Numerik & Reproduksibilitas**: Seluruh langkah antara (*intermediate*) dalam penurunan matematis di bawah ditampilkan hingga **4 angka di belakang koma**, sedangkan perhitungan akhir tetap menggunakan presisi *floating-point* penuh agar cocok 100% dengan keluaran skrip `calibration.py`. Angka pada tabel menggunakan pemisah titik (`.`) selaras dengan dataset CSV, sedangkan teks narasi memakai koma (`,`).

## 1. Tautan Dataset Mentah Lengkap (CSV)
- [raw_antena2_full_timeline_1618_1702_wita.csv](../datasets/raw_antena2_full_timeline_1618_1702_wita.csv) — seluruh **3,122 baris** observasi mentah `Port 2` untuk `TAG #05` dari `16:18:38` hingga `17:02:00 WITA`.
- [raw_antena2_experiment_segments.csv](../datasets/raw_antena2_experiment_segments.csv) — **1,775 baris** berlabel `segment_id`, `status`, dan `distance_m` untuk seluruh segmen kalibrasi & non-final.
- [raw_antena2_transition_only.csv](../datasets/raw_antena2_transition_only.csv) — **1,347 baris** selama jeda, pergeseran palet, dan persiapan antar-titik.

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

![Timeline Kronologis Kalibrasi Antena 2](../charts/antena2_full_timeline_rssi.png)

![Distribusi RSSI Mentah dan Truncated Mean](../charts/antena2_raw_rssi_boxplot_and_trimming.png)

### Penurunan Perhitungan Statistik Deskriptif & *Truncated Mean* Per Segmen

Seluruh angka ringkasan pada tabel di atas dihitung langsung dari data observasi mentah (`rssi_dbm`) mengikuti prosedur di `src/services/calibration.py` (`alpha = 0.20`, pemangkasan simetris `math.floor`, dan standar deviasi sampel `ddof = 1`):

1. **Jumlah Pemangkasan & Sampel Inti**: $k = \lfloor N_{\text{raw}} \times 0.20 \rfloor$, sehingga $N_{\text{trim}} = N_{\text{raw}} - 2k$.
2. **Rata-rata Aritmetika**: $\bar{r} = \frac{1}{N_{\text{raw}}} \sum_{j=1}^{N_{\text{raw}}} r_j$.
3. ***Truncated Mean* ($\alpha = 0.20$)**: Mengurutkan seluruh sampel $r_{(1)} \le r_{(2)} \le \dots \le r_{(N_{\text{raw}})}$, membuang $k$ nilai terendah dan $k$ nilai tertinggi, lalu merata-ratakan $N_{\text{trim}}$ sampel inti: $\overline{\text{RSSI}} = \frac{1}{N_{\text{trim}}} \sum_{j=k+1}^{N_{\text{raw}}-k} r_{(j)}$.
4. **Standar Deviasi Sampel**: $\sigma = \sqrt{\frac{\sum_{j=1}^{N_{\text{raw}}} (r_j - \bar{r})^2}{N_{\text{raw}} - 1}}$ (untuk $N_{\text{raw}} > 1$).

Berikut penjabaran substitusi angka langkah demi langkah (nilai antara ditampilkan 4 desimal, hasil perhitungan menggunakan presisi penuh) untuk **seluruh segmen**:

#### 1. Segmen `T_CARRY` (Pergeseran awal membawa palet/tag mendekati Antena 2)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 149 \times 0.20 \rfloor = \lfloor 29.80 \rfloor = 29$ sampel per ekor $\implies N_{\text{trim}} = 149 - 2(29) = 91$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -9743.8000\text{ dBm} \implies \bar{r} = \frac{-9743.8000}{149} = -65.3946\text{ dBm}$ (dibulatkan **`-65.39 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $29$ sampel terbawah ($\in [-79.8, -73.1]$) dan $29$ sampel teratas ($\in [-55.9, -44.5]$), rentang inti tersisa berada pada $[-73.1, -55.9]$ dBm dengan $\sum r_{\text{core}} = -6022.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-6022.7000}{91} = -66.1835\text{ dBm}$ (**`-66.18 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -68.00\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 11761.1757\text{ dB}^2 \implies \sigma = \sqrt{\frac{11761.1757}{149 - 1}} = \sqrt{79.4674} = 8.9144\text{ dB}$ (**`8.91 dB`**).

#### 2. Segmen `F1.0_SETTLING` (1.00 m (settling awal) — penempatan tag di titik 1,00 m)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 53 \times 0.20 \rfloor = \lfloor 10.60 \rfloor = 10$ sampel per ekor $\implies N_{\text{trim}} = 53 - 2(10) = 33$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -4006.7000\text{ dBm} \implies \bar{r} = \frac{-4006.7000}{53} = -75.5981\text{ dBm}$ (dibulatkan **`-75.60 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $10$ sampel terbawah ($\in [-81.1, -78.6]$) dan $10$ sampel teratas ($\in [-75.1, -59.8]$), rentang inti tersisa berada pada $[-78.6, -75.1]$ dBm dengan $\sum r_{\text{core}} = -2547.9000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-2547.9000}{33} = -77.2091\text{ dBm}$ (**`-77.21 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.60\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 1388.6898\text{ dB}^2 \implies \sigma = \sqrt{\frac{1388.6898}{53 - 1}} = \sqrt{26.7056} = 5.1677\text{ dB}$ (**`5.17 dB`**).

#### 3. Segmen `F1.0` (1.00 m — Posisi atas part menghadap ke atas (window stabil))
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 373 \times 0.20 \rfloor = \lfloor 74.60 \rfloor = 74$ sampel per ekor $\implies N_{\text{trim}} = 373 - 2(74) = 225$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -28995.5000\text{ dBm} \implies \bar{r} = \frac{-28995.5000}{373} = -77.7359\text{ dBm}$ (dibulatkan **`-77.74 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $74$ sampel terbawah ($\in [-82.3, -78.9]$) dan $74$ sampel teratas ($\in [-76.5, -73.7]$), rentang inti tersisa berada pada $[-78.9, -76.5]$ dBm dengan $\sum r_{\text{core}} = -17503.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-17503.6000}{225} = -77.7938\text{ dBm}$ (**`-77.79 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.80\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 677.8986\text{ dB}^2 \implies \sigma = \sqrt{\frac{677.8986}{373 - 1}} = \sqrt{1.8223} = 1.3499\text{ dB}$ (**`1.35 dB`**).

#### 4. Segmen `F1.5` (1.50 m — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 101 \times 0.20 \rfloor = \lfloor 20.20 \rfloor = 20$ sampel per ekor $\implies N_{\text{trim}} = 101 - 2(20) = 61$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -7891.5000\text{ dBm} \implies \bar{r} = \frac{-7891.5000}{101} = -78.1337\text{ dBm}$ (dibulatkan **`-78.13 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $20$ sampel terbawah ($\in [-81.3, -78.7]$) dan $20$ sampel teratas ($\in [-77.4, -74.9]$), rentang inti tersisa berada pada $[-78.7, -77.4]$ dBm dengan $\sum r_{\text{core}} = -4758.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-4758.7000}{61} = -78.0115\text{ dBm}$ (**`-78.01 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.00\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 132.6055\text{ dB}^2 \implies \sigma = \sqrt{\frac{132.6055}{101 - 1}} = \sqrt{1.3261} = 1.1515\text{ dB}$ (**`1.15 dB`**).

#### 5. Segmen `F2.0` (2.00 m — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 272 \times 0.20 \rfloor = \lfloor 54.40 \rfloor = 54$ sampel per ekor $\implies N_{\text{trim}} = 272 - 2(54) = 164$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -21439.1000\text{ dBm} \implies \bar{r} = \frac{-21439.1000}{272} = -78.8202\text{ dBm}$ (dibulatkan **`-78.82 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $54$ sampel terbawah ($\in [-81.8, -79.8]$) dan $54$ sampel teratas ($\in [-77.7, -75.2]$), rentang inti tersisa berada pada $[-79.8, -77.7]$ dBm dengan $\sum r_{\text{core}} = -12933.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12933.7000}{164} = -78.8640\text{ dBm}$ (**`-78.86 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 370.2988\text{ dB}^2 \implies \sigma = \sqrt{\frac{370.2988}{272 - 1}} = \sqrt{1.3664} = 1.1689\text{ dB}$ (**`1.17 dB`**).

#### 6. Segmen `F2.5` (2.50 m — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 103 \times 0.20 \rfloor = \lfloor 20.60 \rfloor = 20$ sampel per ekor $\implies N_{\text{trim}} = 103 - 2(20) = 63$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -8040.2000\text{ dBm} \implies \bar{r} = \frac{-8040.2000}{103} = -78.0602\text{ dBm}$ (dibulatkan **`-78.06 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $20$ sampel terbawah ($\in [-81.8, -79.4]$) dan $20$ sampel teratas ($\in [-76.7, -74.4]$), rentang inti tersisa berada pada $[-79.4, -76.7]$ dBm dengan $\sum r_{\text{core}} = -4904.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-4904.6000}{63} = -77.8508\text{ dBm}$ (**`-77.85 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 255.0068\text{ dB}^2 \implies \sigma = \sqrt{\frac{255.0068}{103 - 1}} = \sqrt{2.5001} = 1.5812\text{ dB}$ (**`1.58 dB`**).

#### 7. Segmen `F3.0_OUTAGE` (3.00 m (pra-pemulihan) — Fase URA4 putus daya & drain outbox)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 464 \times 0.20 \rfloor = \lfloor 92.80 \rfloor = 92$ sampel per ekor $\implies N_{\text{trim}} = 464 - 2(92) = 280$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -36647.2000\text{ dBm} \implies \bar{r} = \frac{-36647.2000}{464} = -78.9810\text{ dBm}$ (dibulatkan **`-78.98 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $92$ sampel terbawah ($\in [-84.5, -80.3]$) dan $92$ sampel teratas ($\in [-77.6, -67.2]$), rentang inti tersisa berada pada $[-80.3, -77.6]$ dBm dengan $\sum r_{\text{core}} = -22112.9000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-22112.9000}{280} = -78.9746\text{ dBm}$ (**`-78.97 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 1201.3331\text{ dB}^2 \implies \sigma = \sqrt{\frac{1201.3331}{464 - 1}} = \sqrt{2.5947} = 1.6108\text{ dB}$ (**`1.61 dB`**).

#### 8. Segmen `F3.0` (3.00 m — Posisi atas part menghadap ke atas (pasca-drain))
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 101 \times 0.20 \rfloor = \lfloor 20.20 \rfloor = 20$ sampel per ekor $\implies N_{\text{trim}} = 101 - 2(20) = 61$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -7949.6000\text{ dBm} \implies \bar{r} = \frac{-7949.6000}{101} = -78.7089\text{ dBm}$ (dibulatkan **`-78.71 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $20$ sampel terbawah ($\in [-81.9, -79.8]$) dan $20$ sampel teratas ($\in [-77.6, -75.9]$), rentang inti tersisa berada pada $[-79.8, -77.6]$ dBm dengan $\sum r_{\text{core}} = -4801.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-4801.0000}{61} = -78.7049\text{ dBm}$ (**`-78.70 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.50\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 157.5020\text{ dB}^2 \implies \sigma = \sqrt{\frac{157.5020}{101 - 1}} = \sqrt{1.5750} = 1.2550\text{ dB}$ (**`1.25 dB`**).

#### 9. Segmen `F4.0` (4.00 m — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 159 \times 0.20 \rfloor = \lfloor 31.80 \rfloor = 31$ sampel per ekor $\implies N_{\text{trim}} = 159 - 2(31) = 97$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -12618.0000\text{ dBm} \implies \bar{r} = \frac{-12618.0000}{159} = -79.3585\text{ dBm}$ (dibulatkan **`-79.36 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $31$ sampel terbawah ($\in [-83.0, -80.8]$) dan $31$ sampel teratas ($\in [-78.0, -76.0]$), rentang inti tersisa berada pada $[-80.8, -78.0]$ dBm dengan $\sum r_{\text{core}} = -7696.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-7696.6000}{97} = -79.3464\text{ dBm}$ (**`-79.35 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -79.30\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 377.4460\text{ dB}^2 \implies \sigma = \sqrt{\frac{377.4460}{159 - 1}} = \sqrt{2.3889} = 1.5456\text{ dB}$ (**`1.55 dB`**).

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

![Regresi Linier LDPL dan Kurva Peluruhan](../charts/antena2_ldpl_regression_comparison.png)

### Penurunan Regresi OLS & Metrik Evaluasi Seluruh Varian Model (Step-by-Step)

#### 3.1 Model Final (Atas *Part*, 6 Titik Bersih: `F1.0, F1.5, F2.0, F2.5, F3.0, F4.0`)
Ini merupakan model acuan utama yang diadopsi untuk `Port 2` Antena 2.

**Langkah 1 — Tabel Transformasi Logaritmik ($x_i = \log_{10}(d_i)$) dan Komponen Kuadrat Terkecil:**

| Segmen | $d_i$ (m) | $x_i = \log_{10}(d_i)$ | $y_i = \overline{\text{RSSI}}_i$ (dBm) | $x_i^2$ | $x_i y_i$ | $\hat{y}_i$ (dBm) | $y_i - \hat{y}_i$ | $(y_i - \hat{y}_i)^2$ | $(y_i - \bar{y})^2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `0.0000` | `-77.7938` | `0.0000` | `-0.0000` | `-77.7144` | `-0.0793` | `0.0063` | `0.4030` |
| `F1.5` | `1.50` | `0.1761` | `-78.0115` | `0.0310` | `-13.7371` | `-78.1005` | `+0.0890` | `0.0079` | `0.1740` |
| `F2.0` | `2.00` | `0.3010` | `-78.8640` | `0.0906` | `-23.7404` | `-78.3745` | `-0.4896` | `0.2397` | `0.1896` |
| `F2.5` | `2.50` | `0.3979` | `-77.8508` | `0.1584` | `-30.9799` | `-78.5869` | `+0.7361` | `0.5419` | `0.3338` |
| `F3.0` | `3.00` | `0.4771` | `-78.7049` | `0.2276` | `-37.5518` | `-78.7605` | `+0.0556` | `0.0031` | `0.0764` |
| `F4.0` | `4.00` | `0.6021` | `-79.3464` | `0.3625` | `-47.7713` | `-79.0345` | `-0.3119` | `0.0973` | `0.8424` |
| **Total ($\sum$)** | — | **`1.9542`** | **`-470.5714`** | **`0.8701`** | **`-153.7806`** | — | **`+0.0000`** | **`0.8962`** | **`2.0191`** |

**Langkah 2 — Substitusi Persamaan Normal OLS ($m$, $n$, $\text{RSSI}_0$, $R^2$, dan $\sigma_{\text{shadow}}$):**

- Rata-rata koordinat ($N_d = 6$ titik): $\bar{x} = \frac{1.9542}{6} = 0.3257$, $\bar{y} = \frac{-470.5714}{6} = -78.4286\text{ dBm}$.
- Kemiringan (*slope*) garis regresi:
  $$m = \frac{N_d \sum x_i y_i - (\sum x_i)(\sum y_i)}{N_d \sum x_i^2 - (\sum x_i)^2} = \frac{(6)(-153.7806) - (1.9542)(-470.5714)}{(6)(0.8701) - (1.9542)^2} = \frac{-922.6836 - (-919.6106)}{5.2206 - 3.8191} = \frac{-3.0730}{1.4016} = -2.1925\text{ dB/dekade}$$
- Eksponen *path loss*: $n = -\frac{m}{10} = -\frac{-2.1925}{10} = 0.2193$ (**`0.219`**).
- Daya acuan pada $d_0 = 1{,}00\text{ m}$ (*intercept*): $\text{RSSI}_0 = \bar{y} - m\bar{x} = -78.4286 - (-2.1925)(0.3257) = -77.7144\text{ dBm}$ (**`-77.71 dBm`**).
- Koefisien determinasi & simpangan *shadowing*: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{0.8962}{2.0191} = 0.5562$; $\sigma_{\text{shadow}} = \sqrt{\frac{0.8962}{6 - 2}} = 0.4733\text{ dB}$.

**Langkah 3 — Rekonstruksi Jarak Inversi ($\hat{d}_i$), Galat Absolut, MAE, dan RMSE:**

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{10 n}$ | $\hat{d}_i = 10^{(\dots)}$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-77.7938` | $(-77.7144 - (-77.7938)) / (10 \times 0.2193) = 0.0362$ | **`1.0869`** (`1.09`) | **`0.0869`** (`0.09`) | `0.0076` |
| `F1.5` | `1.50` | `-78.0115` | $(-77.7144 - (-78.0115)) / (10 \times 0.2193) = 0.1355$ | **`1.3661`** (`1.37`) | **`0.1339`** (`0.13`) | `0.0179` |
| `F2.0` | `2.00` | `-78.8640` | $(-77.7144 - (-78.8640)) / (10 \times 0.2193) = 0.5243$ | **`3.3444`** (`3.34`) | **`1.3444`** (`1.34`) | `1.8074` |
| `F2.5` | `2.50` | `-77.8508` | $(-77.7144 - (-77.8508)) / (10 \times 0.2193) = 0.0622$ | **`1.1540`** (`1.15`) | **`1.3460`** (`1.35`) | `1.8118` |
| `F3.0` | `3.00` | `-78.7049` | $(-77.7144 - (-78.7049)) / (10 \times 0.2193) = 0.4517$ | **`2.8298`** (`2.83`) | **`0.1702`** (`0.17`) | `0.0290` |
| `F4.0` | `4.00` | `-79.3464` | $(-77.7144 - (-79.3464)) / (10 \times 0.2193) = 0.7443$ | **`5.5503`** (`5.55`) | **`1.5503`** (`1.55`) | `2.4035` |
| **Total ($\sum$)** | — | — | — | — | **`4.6318`** | **`6.0772`** |

- $\text{MAE} = \frac{\sum e_i}{N_d} = \frac{4.6318}{6} = 0.7720\text{ m}$ (**`0.772 m`**).
- $\text{RMSE} = \sqrt{\frac{\sum e_i^2}{N_d}} = \sqrt{\frac{6.0772}{6}} = \sqrt{1.0129} = 1.0064\text{ m}$ (**`1.006 m`**).

#### 3.2 Model Pembanding: Window Settling Awal `F1.0` (`16:19:03–16:19:32 WITA`)
Pada varian ini, titik $1{,}00\text{ m}$ diambil dari irisan mentah `16:19:03–16:19:32 WITA` di `raw_antena2_full_timeline_1618_1702_wita.csv` ($N = 138$, $k = 27$, $N_{\text{trim}} = 84$, $\bar{r} = -76.9377\text{ dBm}$, $\overline{\text{RSSI}} = -77.6714\text{ dBm}$, $\sigma = 3.4584\text{ dB}$) yang masih mengandung gangguan tangan operator pada 12 detik pertama.

**Langkah 1 — Tabel Transformasi Logaritmik ($x_i = \log_{10}(d_i)$) dan Komponen Kuadrat Terkecil:**

| Segmen | $d_i$ (m) | $x_i = \log_{10}(d_i)$ | $y_i = \overline{\text{RSSI}}_i$ (dBm) | $x_i^2$ | $x_i y_i$ | $\hat{y}_i$ (dBm) | $y_i - \hat{y}_i$ | $(y_i - \hat{y}_i)^2$ | $(y_i - \bar{y})^2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0_INIT` | `1.00` | `0.0000` | `-77.6714` | `0.0000` | `-0.0000` | `-77.6385` | `-0.0329` | `0.0011` | `0.5428` |
| `F1.5` | `1.50` | `0.1761` | `-78.0115` | `0.0310` | `-13.7371` | `-78.0546` | `+0.0431` | `0.0019` | `0.1574` |
| `F2.0` | `2.00` | `0.3010` | `-78.8640` | `0.0906` | `-23.7404` | `-78.3499` | `-0.5142` | `0.2644` | `0.2078` |
| `F2.5` | `2.50` | `0.3979` | `-77.8508` | `0.1584` | `-30.9799` | `-78.5789` | `+0.7281` | `0.5301` | `0.3107` |
| `F3.0` | `3.00` | `0.4771` | `-78.7049` | `0.2276` | `-37.5518` | `-78.7660` | `+0.0611` | `0.0037` | `0.0881` |
| `F4.0` | `4.00` | `0.6021` | `-79.3464` | `0.3625` | `-47.7713` | `-79.0612` | `-0.2852` | `0.0813` | `0.8803` |
| **Total ($\sum$)** | — | **`1.9542`** | **`-470.4490`** | **`0.8701`** | **`-153.7806`** | — | **`+0.0000`** | **`0.8825`** | **`2.1869`** |

**Langkah 2 — Substitusi Persamaan Normal OLS ($m$, $n$, $\text{RSSI}_0$, $R^2$, dan $\sigma_{\text{shadow}}$):**

- Rata-rata koordinat ($N_d = 6$ titik): $\bar{x} = \frac{1.9542}{6} = 0.3257$, $\bar{y} = \frac{-470.4490}{6} = -78.4082\text{ dBm}$.
- Kemiringan (*slope*) garis regresi:
  $$m = \frac{N_d \sum x_i y_i - (\sum x_i)(\sum y_i)}{N_d \sum x_i^2 - (\sum x_i)^2} = \frac{(6)(-153.7806) - (1.9542)(-470.4490)}{(6)(0.8701) - (1.9542)^2} = \frac{-922.6836 - (-919.3715)}{5.2206 - 3.8191} = \frac{-3.3121}{1.4016} = -2.3631\text{ dB/dekade}$$
- Eksponen *path loss*: $n = -\frac{m}{10} = -\frac{-2.3631}{10} = 0.2363$ (**`0.236`**).
- Daya acuan pada $d_0 = 1{,}00\text{ m}$ (*intercept*): $\text{RSSI}_0 = \bar{y} - m\bar{x} = -78.4082 - (-2.3631)(0.3257) = -77.6385\text{ dBm}$ (**`-77.64 dBm`**).
- Koefisien determinasi & simpangan *shadowing*: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{0.8825}{2.1869} = 0.5965$; $\sigma_{\text{shadow}} = \sqrt{\frac{0.8825}{6 - 2}} = 0.4697\text{ dB}$.

**Langkah 3 — Rekonstruksi Jarak Inversi ($\hat{d}_i$), Galat Absolut, MAE, dan RMSE:**

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{10 n}$ | $\hat{d}_i = 10^{(\dots)}$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0_INIT` | `1.00` | `-77.6714` | $(-77.6385 - (-77.6714)) / (10 \times 0.2363) = 0.0139$ | **`1.0326`** (`1.03`) | **`0.0326`** (`0.03`) | `0.0011` |
| `F1.5` | `1.50` | `-78.0115` | $(-77.6385 - (-78.0115)) / (10 \times 0.2363) = 0.1578$ | **`1.4383`** (`1.44`) | **`0.0617`** (`0.06`) | `0.0038` |
| `F2.0` | `2.00` | `-78.8640` | $(-77.6385 - (-78.8640)) / (10 \times 0.2363) = 0.5186$ | **`3.3007`** (`3.30`) | **`1.3007`** (`1.30`) | `1.6919` |
| `F2.5` | `2.50` | `-77.8508` | $(-77.6385 - (-77.8508)) / (10 \times 0.2363) = 0.0898$ | **`1.2298`** (`1.23`) | **`1.2702`** (`1.27`) | `1.6133` |
| `F3.0` | `3.00` | `-78.7049` | $(-77.6385 - (-78.7049)) / (10 \times 0.2363) = 0.4513$ | **`2.8267`** (`2.83`) | **`0.1733`** (`0.17`) | `0.0300` |
| `F4.0` | `4.00` | `-79.3464` | $(-77.6385 - (-79.3464)) / (10 \times 0.2363) = 0.7227$ | **`5.2812`** (`5.28`) | **`1.2812`** (`1.28`) | `1.6414` |
| **Total ($\sum$)** | — | — | — | — | **`4.1197`** | **`4.9815`** |

- $\text{MAE} = \frac{\sum e_i}{N_d} = \frac{4.1197}{6} = 0.6866\text{ m}$ (**`0.687 m`**).
- $\text{RMSE} = \sqrt{\frac{\sum e_i^2}{N_d}} = \sqrt{\frac{4.9815}{6}} = \sqrt{0.8302} = 0.9112\text{ m}$ (**`0.911 m`**).

#### 3.3 Model Pembanding: 5 Titik Tanpa `2,50 m` (`F1.0, F1.5, F2.0, F3.0, F4.0`)
Mengisolasi dampak pantulan konstruktif lantai pada titik `2,50 m` (`-77,8508 dBm`).

**Langkah 1 — Tabel Transformasi Logaritmik ($x_i = \log_{10}(d_i)$) dan Komponen Kuadrat Terkecil:**

| Segmen | $d_i$ (m) | $x_i = \log_{10}(d_i)$ | $y_i = \overline{\text{RSSI}}_i$ (dBm) | $x_i^2$ | $x_i y_i$ | $\hat{y}_i$ (dBm) | $y_i - \hat{y}_i$ | $(y_i - \hat{y}_i)^2$ | $(y_i - \bar{y})^2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `0.0000` | `-77.7938` | `0.0000` | `-0.0000` | `-77.7743` | `-0.0195` | `0.0004` | `0.5630` |
| `F1.5` | `1.50` | `0.1761` | `-78.0115` | `0.0310` | `-13.7371` | `-78.2098` | `+0.1983` | `0.0393` | `0.2837` |
| `F2.0` | `2.00` | `0.3010` | `-78.8640` | `0.0906` | `-23.7404` | `-78.5188` | `-0.3452` | `0.1192` | `0.1023` |
| `F3.0` | `3.00` | `0.4771` | `-78.7049` | `0.2276` | `-37.5518` | `-78.9543` | `+0.2494` | `0.0622` | `0.0259` |
| `F4.0` | `4.00` | `0.6021` | `-79.3464` | `0.3625` | `-47.7713` | `-79.2633` | `-0.0831` | `0.0069` | `0.6436` |
| **Total ($\sum$)** | — | **`1.5563`** | **`-392.7206`** | **`0.7117`** | **`-122.8007`** | — | **`-0.0000`** | **`0.2280`** | **`1.6186`** |

**Langkah 2 — Substitusi Persamaan Normal OLS ($m$, $n$, $\text{RSSI}_0$, $R^2$, dan $\sigma_{\text{shadow}}$):**

- Rata-rata koordinat ($N_d = 5$ titik): $\bar{x} = \frac{1.5563}{5} = 0.3113$, $\bar{y} = \frac{-392.7206}{5} = -78.5441\text{ dBm}$.
- Kemiringan (*slope*) garis regresi:
  $$m = \frac{N_d \sum x_i y_i - (\sum x_i)(\sum y_i)}{N_d \sum x_i^2 - (\sum x_i)^2} = \frac{(5)(-122.8007) - (1.5563)(-392.7206)}{(5)(0.7117) - (1.5563)^2} = \frac{-614.0033 - (-611.1920)}{3.5587 - 2.4221} = \frac{-2.8112}{1.1367} = -2.4732\text{ dB/dekade}$$
- Eksponen *path loss*: $n = -\frac{m}{10} = -\frac{-2.4732}{10} = 0.2473$ (**`0.247`**).
- Daya acuan pada $d_0 = 1{,}00\text{ m}$ (*intercept*): $\text{RSSI}_0 = \bar{y} - m\bar{x} = -78.5441 - (-2.4732)(0.3113) = -77.7743\text{ dBm}$ (**`-77.77 dBm`**).
- Koefisien determinasi & simpangan *shadowing*: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{0.2280}{1.6186} = 0.8591$; $\sigma_{\text{shadow}} = \sqrt{\frac{0.2280}{5 - 2}} = 0.2757\text{ dB}$.

**Langkah 3 — Rekonstruksi Jarak Inversi ($\hat{d}_i$), Galat Absolut, MAE, dan RMSE:**

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{10 n}$ | $\hat{d}_i = 10^{(\dots)}$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-77.7938` | $(-77.7743 - (-77.7938)) / (10 \times 0.2473) = 0.0079$ | **`1.0183`** (`1.02`) | **`0.0183`** (`0.02`) | `0.0003` |
| `F1.5` | `1.50` | `-78.0115` | $(-77.7743 - (-78.0115)) / (10 \times 0.2473) = 0.0959$ | **`1.2471`** (`1.25`) | **`0.2529`** (`0.25`) | `0.0640` |
| `F2.0` | `2.00` | `-78.8640` | $(-77.7743 - (-78.8640)) / (10 \times 0.2473) = 0.4406$ | **`2.7581`** (`2.76`) | **`0.7581`** (`0.76`) | `0.5747` |
| `F3.0` | `3.00` | `-78.7049` | $(-77.7743 - (-78.7049)) / (10 \times 0.2473) = 0.3763$ | **`2.3784`** (`2.38`) | **`0.6216`** (`0.62`) | `0.3864` |
| `F4.0` | `4.00` | `-79.3464` | $(-77.7743 - (-79.3464)) / (10 \times 0.2473) = 0.6356$ | **`4.3216`** (`4.32`) | **`0.3216`** (`0.32`) | `0.1034` |
| **Total ($\sum$)** | — | — | — | — | **`1.9725`** | **`1.1289`** |

- $\text{MAE} = \frac{\sum e_i}{N_d} = \frac{1.9725}{5} = 0.3945\text{ m}$ (**`0.395 m`**).
- $\text{RMSE} = \sqrt{\frac{\sum e_i^2}{N_d}} = \sqrt{\frac{1.1289}{5}} = \sqrt{0.2258} = 0.4752\text{ m}$ (**`0.475 m`**).

#### 3.4 Model Pembanding: Memakai `F3.0_OUTAGE`
Menggunakan data pra-pemulihan `3,00 m` saat reader mengalami *power-cycle* sebelum jam disinkronkan.

**Langkah 1 — Tabel Transformasi Logaritmik ($x_i = \log_{10}(d_i)$) dan Komponen Kuadrat Terkecil:**

| Segmen | $d_i$ (m) | $x_i = \log_{10}(d_i)$ | $y_i = \overline{\text{RSSI}}_i$ (dBm) | $x_i^2$ | $x_i y_i$ | $\hat{y}_i$ (dBm) | $y_i - \hat{y}_i$ | $(y_i - \hat{y}_i)^2$ | $(y_i - \bar{y})^2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `0.0000` | `-77.7938` | `0.0000` | `-0.0000` | `-77.7024` | `-0.0913` | `0.0083` | `0.4620` |
| `F1.5` | `1.50` | `0.1761` | `-78.0115` | `0.0310` | `-13.7371` | `-78.1193` | `+0.1078` | `0.0116` | `0.2135` |
| `F2.0` | `2.00` | `0.3010` | `-78.8640` | `0.0906` | `-23.7404` | `-78.4151` | `-0.4489` | `0.2015` | `0.1525` |
| `F2.5` | `2.50` | `0.3979` | `-77.8508` | `0.1584` | `-30.9799` | `-78.6445` | `+0.7937` | `0.6300` | `0.3878` |
| `F3.0_OUTAGE` | `3.00` | `0.4771` | `-78.9746` | `0.2276` | `-37.6805` | `-78.8320` | `-0.1427` | `0.0204` | `0.2511` |
| `F4.0` | `4.00` | `0.6021` | `-79.3464` | `0.3625` | `-47.7713` | `-79.1278` | `-0.2186` | `0.0478` | `0.7619` |
| **Total ($\sum$)** | — | **`1.9542`** | **`-470.8411`** | **`0.8701`** | **`-153.9093`** | — | **`-0.0000`** | **`0.9197`** | **`2.2288`** |

**Langkah 2 — Substitusi Persamaan Normal OLS ($m$, $n$, $\text{RSSI}_0$, $R^2$, dan $\sigma_{\text{shadow}}$):**

- Rata-rata koordinat ($N_d = 6$ titik): $\bar{x} = \frac{1.9542}{6} = 0.3257$, $\bar{y} = \frac{-470.8411}{6} = -78.4735\text{ dBm}$.
- Kemiringan (*slope*) garis regresi:
  $$m = \frac{N_d \sum x_i y_i - (\sum x_i)(\sum y_i)}{N_d \sum x_i^2 - (\sum x_i)^2} = \frac{(6)(-153.9093) - (1.9542)(-470.8411)}{(6)(0.8701) - (1.9542)^2} = \frac{-923.4557 - (-920.1377)}{5.2206 - 3.8191} = \frac{-3.3180}{1.4016} = -2.3674\text{ dB/dekade}$$
- Eksponen *path loss*: $n = -\frac{m}{10} = -\frac{-2.3674}{10} = 0.2367$ (**`0.237`**).
- Daya acuan pada $d_0 = 1{,}00\text{ m}$ (*intercept*): $\text{RSSI}_0 = \bar{y} - m\bar{x} = -78.4735 - (-2.3674)(0.3257) = -77.7024\text{ dBm}$ (**`-77.70 dBm`**).
- Koefisien determinasi & simpangan *shadowing*: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{0.9197}{2.2288} = 0.5874$; $\sigma_{\text{shadow}} = \sqrt{\frac{0.9197}{6 - 2}} = 0.4795\text{ dB}$.

**Langkah 3 — Rekonstruksi Jarak Inversi ($\hat{d}_i$), Galat Absolut, MAE, dan RMSE:**

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{10 n}$ | $\hat{d}_i = 10^{(\dots)}$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-77.7938` | $(-77.7024 - (-77.7938)) / (10 \times 0.2367) = 0.0386$ | **`1.0929`** (`1.09`) | **`0.0929`** (`0.09`) | `0.0086` |
| `F1.5` | `1.50` | `-78.0115` | $(-77.7024 - (-78.0115)) / (10 \times 0.2367) = 0.1305$ | **`1.3506`** (`1.35`) | **`0.1494`** (`0.15`) | `0.0223` |
| `F2.0` | `2.00` | `-78.8640` | $(-77.7024 - (-78.8640)) / (10 \times 0.2367) = 0.4907$ | **`3.0950`** (`3.09`) | **`1.0950`** (`1.09`) | `1.1990` |
| `F2.5` | `2.50` | `-77.8508` | $(-77.7024 - (-77.8508)) / (10 \times 0.2367) = 0.0627$ | **`1.1552`** (`1.16`) | **`1.3448`** (`1.34`) | `1.8084` |
| `F3.0_OUTAGE` | `3.00` | `-78.9746` | $(-77.7024 - (-78.9746)) / (10 \times 0.2367) = 0.5374$ | **`3.4466`** (`3.45`) | **`0.4466`** (`0.45`) | `0.1994` |
| `F4.0` | `4.00` | `-79.3464` | $(-77.7024 - (-79.3464)) / (10 \times 0.2367) = 0.6944$ | **`4.9478`** (`4.95`) | **`0.9478`** (`0.95`) | `0.8984` |
| **Total ($\sum$)** | — | — | — | — | **`4.0764`** | **`4.1362`** |

- $\text{MAE} = \frac{\sum e_i}{N_d} = \frac{4.0764}{6} = 0.6794\text{ m}$ (**`0.679 m`**).
- $\text{RMSE} = \sqrt{\frac{\sum e_i^2}{N_d}} = \sqrt{\frac{4.1362}{6}} = \sqrt{0.6894} = 0.8303\text{ m}$ (**`0.830 m`**).

#### Model Pembanding *Baseline* Ruang Bebas ($n = 2{,}000$, Referensi $\text{RSSI}_0$ dari `F1.0`)
Model ruang bebas menggunakan eksponen teoretis $n = 2.000$ dan jangkar $\text{RSSI}_0 = \overline{\text{RSSI}}_{\text{F1.0}} = -77.7938\text{ dBm}$ (**`-77.79 dBm`**), sehingga $\hat{d}_i = 10^{(-77.7938 - y_i)/(20.0)}$:

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{20.0}$ | $\hat{d}_i$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-77.7938` | $(-77.7938 - (-77.7938)) / 20.0 = 0.0000$ | `1.0000` (`1.00`) | `0.0000` (`0.00`) | `0.0000` |
| `F1.5` | `1.50` | `-78.0115` | $(-77.7938 - (-78.0115)) / 20.0 = 0.0109$ | `1.0254` (`1.03`) | `0.4746` (`0.47`) | `0.2253` |
| `F2.0` | `2.00` | `-78.8640` | $(-77.7938 - (-78.8640)) / 20.0 = 0.0535$ | `1.1311` (`1.13`) | `0.8689` (`0.87`) | `0.7549` |
| `F2.5` | `2.50` | `-77.8508` | $(-77.7938 - (-77.8508)) / 20.0 = 0.0029$ | `1.0066` (`1.01`) | `1.4934` (`1.49`) | `2.2303` |
| `F3.0` | `3.00` | `-78.7049` | $(-77.7938 - (-78.7049)) / 20.0 = 0.0456$ | `1.1106` (`1.11`) | `1.8894` (`1.89`) | `3.5698` |
| `F4.0` | `4.00` | `-79.3464` | $(-77.7938 - (-79.3464)) / 20.0 = 0.0776$ | `1.1957` (`1.20`) | `2.8043` (`2.80`) | `7.8640` |
| **Total ($\sum$)** | — | — | — | — | **`7.5306`** | **`14.6443`** |

- $\text{MAE} = \frac{7.5306}{6} = 1.2551\text{ m}$ (**`1.255 m`**); $\text{RMSE} = \sqrt{\frac{14.6443}{6}} = \sqrt{2.4407} = 1.5623\text{ m}$ (**`1.562 m`**).

### Evaluasi Prediksi Jarak In-Sample Per Titik Kalibrasi

| ID Titik | Jarak Aktual $d$ (m) | *Truncated Mean* (dBm) | Prediksi LDPL Final (m) | Galat LDPL Final (m) | Prediksi Ruang Bebas $n=2{,}0$ (m) | Galat Ruang Bebas (m) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-77.79` | **`1.09`** | **`0.09`** | `1.00` | `0.00` |
| `F1.5` | `1.50` | `-78.01` | **`1.37`** | **`0.13`** | `1.03` | `0.47` |
| `F2.0` | `2.00` | `-78.86` | **`3.34`** | **`1.34`** | `1.13` | `0.87` |
| `F2.5` | `2.50` | `-77.85` | **`1.15`** | **`1.35`** | `1.01` | `1.49` |
| `F3.0` | `3.00` | `-78.70` | **`2.83`** | **`0.17`** | `1.11` | `1.89` |
| `F4.0` | `4.00` | `-79.35` | **`5.55`** | **`1.55`** | `1.20` | `2.80` |

![Perbandingan Jarak Prediksi vs Aktual dan Galat Radial](../charts/antena2_distance_prediction_and_1d_tests.png)

## 4. Implikasi Teknis untuk Tahap Selanjutnya (`calibrate_ldpl.py` & Antena 3)
1. **Penyesuaian Batas Validasi `src/config.py` / `calibration.py`**: Antena 2 menghasilkan $\text{RSSI}_{0,2} = -77{,}71\text{ dBm}$ (`-77.7144 dBm`) dan eksponen $n_2 = 0{,}219$ (`0.2193`, $R^2 = 0{,}5562$). Seperti Antena 1 ($\text{RSSI}_{0,1} = -71{,}91\text{ dBm}$, $n_1 = 0{,}788$), kedua parameter berada di luar rentang teoretis awal `src/config.py` (`n in [1.5, 4.0]`, `RSSI_0 in [-60.0, -25.0]`) akibat kabel koaksial $5\text{ m}$, elevasi tag rendah ($z_{\text{tag}} \approx 0{,}30\text{ m}$), serta pantulan logam bengkel.
2. **Ketahanan Pemulihan Power-Cycle**: Saat URA4 terputus daya pada persiapan `3,00 m`, jam sistem kembali ke `2026-03-17` dan Tailscale menolak sertifikat TLS hingga disinkronkan ulang dengan `adb shell cmd alarm set-time`, `SYNC_TIME`, dan `MQTT_CONNECT` tanpa kehilangan observasi outbox.
3. **Lanjut ke Antena 3**: Lanjutkan kalibrasi Antena 3 (`(3,60 m, 6,80 m)`, azimut $225^\circ$) dengan posisi dan orientasi tag yang identik pada 6 jarak (`1.00, 1.50, 2.00, 2.50, 3.00, 4.00 m`).

## 5. Lampiran Data Mentah Lengkap Per Segmen Eksperimen & Kalibrasi

> Setiap blok lipat (`<details>`) di bawah memuat **100% baris observasi mentah** dari database PostgreSQL (`rfid_raw_observations`, `epc = E280689400004035E34544F1`, `antenna_port = 2`) untuk segmen terkait. Data di luar segmen tersimpan lengkap pada [raw_antena2_transition_only.csv](../datasets/raw_antena2_transition_only.csv) dan [raw_antena2_full_timeline_1618_1702_wita.csv](../datasets/raw_antena2_full_timeline_1618_1702_wita.csv).

<details>
<summary><b>T_CARRY</b> [TIDAK_DIGUNAKAN] — Pergeseran awal membawa palet/tag mendekati Antena 2 | 16:18:38–16:19:02 WITA | N = 149 | tmean = -66.18 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 16:18:38` | `2026-11-16 08:18:38` | `-78.30` | `` | `1` |
| 2 | `2026-11-16 16:18:38` | `2026-11-16 08:18:38` | `-77.10` | `` | `1` |
| 3 | `2026-11-16 16:18:38` | `2026-11-16 08:18:38` | `-78.90` | `` | `1` |
| 4 | `2026-11-16 16:18:38` | `2026-11-16 08:18:38` | `-77.30` | `` | `1` |
| 5 | `2026-11-16 16:18:38` | `2026-11-16 08:18:38` | `-78.50` | `` | `1` |
| 6 | `2026-11-16 16:18:39` | `2026-11-16 08:18:39` | `-60.10` | `` | `1` |
| 7 | `2026-11-16 16:18:39` | `2026-11-16 08:18:39` | `-53.20` | `` | `1` |
| 8 | `2026-11-16 16:18:39` | `2026-11-16 08:18:39` | `-68.40` | `` | `1` |
| 9 | `2026-11-16 16:18:39` | `2026-11-16 08:18:39` | `-62.60` | `` | `1` |
| 10 | `2026-11-16 16:18:39` | `2026-11-16 08:18:39` | `-71.10` | `` | `1` |
| 11 | `2026-11-16 16:18:39` | `2026-11-16 08:18:39` | `-58.10` | `` | `1` |
| 12 | `2026-11-16 16:18:40` | `2026-11-16 08:18:40` | `-63.20` | `` | `1` |
| 13 | `2026-11-16 16:18:40` | `2026-11-16 08:18:40` | `-72.30` | `` | `1` |
| 14 | `2026-11-16 16:18:40` | `2026-11-16 08:18:40` | `-45.50` | `` | `1` |
| 15 | `2026-11-16 16:18:40` | `2026-11-16 08:18:40` | `-72.40` | `` | `1` |
| 16 | `2026-11-16 16:18:40` | `2026-11-16 08:18:40` | `-59.40` | `` | `1` |
| 17 | `2026-11-16 16:18:40` | `2026-11-16 08:18:40` | `-70.70` | `` | `1` |
| 18 | `2026-11-16 16:18:40` | `2026-11-16 08:18:40` | `-59.80` | `` | `1` |
| 19 | `2026-11-16 16:18:41` | `2026-11-16 08:18:41` | `-51.20` | `` | `1` |
| 20 | `2026-11-16 16:18:41` | `2026-11-16 08:18:41` | `-52.00` | `` | `1` |
| 21 | `2026-11-16 16:18:41` | `2026-11-16 08:18:41` | `-45.60` | `` | `1` |
| 22 | `2026-11-16 16:18:41` | `2026-11-16 08:18:41` | `-49.90` | `` | `1` |
| 23 | `2026-11-16 16:18:41` | `2026-11-16 08:18:41` | `-53.80` | `` | `1` |
| 24 | `2026-11-16 16:18:41` | `2026-11-16 08:18:41` | `-52.70` | `` | `1` |
| 25 | `2026-11-16 16:18:41` | `2026-11-16 08:18:41` | `-54.10` | `` | `1` |
| 26 | `2026-11-16 16:18:42` | `2026-11-16 08:18:42` | `-44.50` | `` | `1` |
| 27 | `2026-11-16 16:18:42` | `2026-11-16 08:18:42` | `-53.90` | `` | `1` |
| 28 | `2026-11-16 16:18:42` | `2026-11-16 08:18:42` | `-59.20` | `` | `1` |
| 29 | `2026-11-16 16:18:42` | `2026-11-16 08:18:42` | `-55.90` | `` | `1` |
| 30 | `2026-11-16 16:18:42` | `2026-11-16 08:18:42` | `-52.50` | `` | `1` |
| 31 | `2026-11-16 16:18:42` | `2026-11-16 08:18:42` | `-54.80` | `` | `1` |
| 32 | `2026-11-16 16:18:43` | `2026-11-16 08:18:43` | `-54.40` | `` | `1` |
| 33 | `2026-11-16 16:18:43` | `2026-11-16 08:18:43` | `-59.30` | `` | `1` |
| 34 | `2026-11-16 16:18:43` | `2026-11-16 08:18:43` | `-58.90` | `` | `1` |
| 35 | `2026-11-16 16:18:43` | `2026-11-16 08:18:43` | `-56.20` | `` | `1` |
| 36 | `2026-11-16 16:18:43` | `2026-11-16 08:18:43` | `-53.40` | `` | `1` |
| 37 | `2026-11-16 16:18:43` | `2026-11-16 08:18:43` | `-58.80` | `` | `1` |
| 38 | `2026-11-16 16:18:43` | `2026-11-16 08:18:43` | `-55.80` | `` | `1` |
| 39 | `2026-11-16 16:18:44` | `2026-11-16 08:18:44` | `-53.00` | `` | `1` |
| 40 | `2026-11-16 16:18:44` | `2026-11-16 08:18:44` | `-52.30` | `` | `1` |
| 41 | `2026-11-16 16:18:44` | `2026-11-16 08:18:44` | `-52.20` | `` | `1` |
| 42 | `2026-11-16 16:18:44` | `2026-11-16 08:18:44` | `-51.30` | `` | `1` |
| 43 | `2026-11-16 16:18:44` | `2026-11-16 08:18:44` | `-52.50` | `` | `1` |
| 44 | `2026-11-16 16:18:44` | `2026-11-16 08:18:44` | `-53.50` | `` | `1` |
| 45 | `2026-11-16 16:18:45` | `2026-11-16 08:18:45` | `-48.60` | `` | `1` |
| 46 | `2026-11-16 16:18:45` | `2026-11-16 08:18:45` | `-53.10` | `` | `1` |
| 47 | `2026-11-16 16:18:45` | `2026-11-16 08:18:45` | `-56.70` | `` | `1` |
| 48 | `2026-11-16 16:18:45` | `2026-11-16 08:18:45` | `-61.10` | `` | `1` |
| 49 | `2026-11-16 16:18:45` | `2026-11-16 08:18:45` | `-61.20` | `` | `1` |
| 50 | `2026-11-16 16:18:45` | `2026-11-16 08:18:45` | `-58.40` | `` | `1` |
| 51 | `2026-11-16 16:18:45` | `2026-11-16 08:18:45` | `-49.40` | `` | `1` |
| 52 | `2026-11-16 16:18:46` | `2026-11-16 08:18:46` | `-63.80` | `` | `1` |
| 53 | `2026-11-16 16:18:46` | `2026-11-16 08:18:46` | `-62.70` | `` | `1` |
| 54 | `2026-11-16 16:18:46` | `2026-11-16 08:18:46` | `-61.70` | `` | `1` |
| 55 | `2026-11-16 16:18:46` | `2026-11-16 08:18:46` | `-59.70` | `` | `1` |
| 56 | `2026-11-16 16:18:46` | `2026-11-16 08:18:46` | `-61.20` | `` | `1` |
| 57 | `2026-11-16 16:18:46` | `2026-11-16 08:18:46` | `-62.50` | `` | `1` |
| 58 | `2026-11-16 16:18:47` | `2026-11-16 08:18:47` | `-59.90` | `` | `1` |
| 59 | `2026-11-16 16:18:47` | `2026-11-16 08:18:47` | `-58.90` | `` | `1` |
| 60 | `2026-11-16 16:18:47` | `2026-11-16 08:18:47` | `-57.30` | `` | `1` |
| 61 | `2026-11-16 16:18:47` | `2026-11-16 08:18:47` | `-62.50` | `` | `1` |
| 62 | `2026-11-16 16:18:47` | `2026-11-16 08:18:47` | `-51.60` | `` | `1` |
| 63 | `2026-11-16 16:18:47` | `2026-11-16 08:18:47` | `-53.20` | `` | `1` |
| 64 | `2026-11-16 16:18:47` | `2026-11-16 08:18:47` | `-68.00` | `` | `1` |
| 65 | `2026-11-16 16:18:48` | `2026-11-16 08:18:48` | `-46.00` | `` | `1` |
| 66 | `2026-11-16 16:18:48` | `2026-11-16 08:18:48` | `-59.30` | `` | `1` |
| 67 | `2026-11-16 16:18:48` | `2026-11-16 08:18:48` | `-58.00` | `` | `1` |
| 68 | `2026-11-16 16:18:48` | `2026-11-16 08:18:48` | `-59.80` | `` | `1` |
| 69 | `2026-11-16 16:18:48` | `2026-11-16 08:18:48` | `-55.80` | `` | `1` |
| 70 | `2026-11-16 16:18:48` | `2026-11-16 08:18:48` | `-58.70` | `` | `1` |
| 71 | `2026-11-16 16:18:49` | `2026-11-16 08:18:49` | `-65.10` | `` | `1` |
| 72 | `2026-11-16 16:18:49` | `2026-11-16 08:18:49` | `-65.90` | `` | `1` |
| 73 | `2026-11-16 16:18:49` | `2026-11-16 08:18:49` | `-75.50` | `` | `1` |
| 74 | `2026-11-16 16:18:49` | `2026-11-16 08:18:49` | `-66.40` | `` | `1` |
| 75 | `2026-11-16 16:18:49` | `2026-11-16 08:18:49` | `-64.30` | `` | `1` |
| 76 | `2026-11-16 16:18:49` | `2026-11-16 08:18:49` | `-72.30` | `` | `1` |
| 77 | `2026-11-16 16:18:49` | `2026-11-16 08:18:49` | `-68.10` | `` | `1` |
| 78 | `2026-11-16 16:18:50` | `2026-11-16 08:18:50` | `-74.00` | `` | `1` |
| 79 | `2026-11-16 16:18:50` | `2026-11-16 08:18:50` | `-76.90` | `` | `1` |
| 80 | `2026-11-16 16:18:50` | `2026-11-16 08:18:50` | `-68.20` | `` | `1` |
| 81 | `2026-11-16 16:18:50` | `2026-11-16 08:18:50` | `-71.80` | `` | `1` |
| 82 | `2026-11-16 16:18:50` | `2026-11-16 08:18:50` | `-68.80` | `` | `1` |
| 83 | `2026-11-16 16:18:50` | `2026-11-16 08:18:50` | `-68.70` | `` | `1` |
| 84 | `2026-11-16 16:18:51` | `2026-11-16 08:18:51` | `-73.80` | `` | `1` |
| 85 | `2026-11-16 16:18:51` | `2026-11-16 08:18:51` | `-75.70` | `` | `1` |
| 86 | `2026-11-16 16:18:51` | `2026-11-16 08:18:51` | `-67.60` | `` | `1` |
| 87 | `2026-11-16 16:18:51` | `2026-11-16 08:18:51` | `-66.50` | `` | `1` |
| 88 | `2026-11-16 16:18:51` | `2026-11-16 08:18:51` | `-64.20` | `` | `1` |
| 89 | `2026-11-16 16:18:51` | `2026-11-16 08:18:51` | `-65.10` | `` | `1` |
| 90 | `2026-11-16 16:18:51` | `2026-11-16 08:18:51` | `-68.50` | `` | `1` |
| 91 | `2026-11-16 16:18:52` | `2026-11-16 08:18:52` | `-79.00` | `` | `1` |
| 92 | `2026-11-16 16:18:52` | `2026-11-16 08:18:52` | `-69.60` | `` | `1` |
| 93 | `2026-11-16 16:18:52` | `2026-11-16 08:18:52` | `-79.80` | `` | `1` |
| 94 | `2026-11-16 16:18:52` | `2026-11-16 08:18:52` | `-68.20` | `` | `1` |
| 95 | `2026-11-16 16:18:53` | `2026-11-16 08:18:53` | `-61.90` | `` | `1` |
| 96 | `2026-11-16 16:18:53` | `2026-11-16 08:18:53` | `-70.10` | `` | `1` |
| 97 | `2026-11-16 16:18:53` | `2026-11-16 08:18:53` | `-71.10` | `` | `1` |
| 98 | `2026-11-16 16:18:53` | `2026-11-16 08:18:53` | `-71.60` | `` | `1` |
| 99 | `2026-11-16 16:18:53` | `2026-11-16 08:18:53` | `-67.60` | `` | `1` |
| 100 | `2026-11-16 16:18:53` | `2026-11-16 08:18:53` | `-68.80` | `` | `1` |
| 101 | `2026-11-16 16:18:53` | `2026-11-16 08:18:53` | `-72.30` | `` | `1` |
| 102 | `2026-11-16 16:18:54` | `2026-11-16 08:18:54` | `-70.90` | `` | `1` |
| 103 | `2026-11-16 16:18:54` | `2026-11-16 08:18:54` | `-66.90` | `` | `1` |
| 104 | `2026-11-16 16:18:54` | `2026-11-16 08:18:54` | `-72.50` | `` | `1` |
| 105 | `2026-11-16 16:18:54` | `2026-11-16 08:18:54` | `-75.90` | `` | `1` |
| 106 | `2026-11-16 16:18:54` | `2026-11-16 08:18:54` | `-67.70` | `` | `1` |
| 107 | `2026-11-16 16:18:54` | `2026-11-16 08:18:54` | `-66.60` | `` | `1` |
| 108 | `2026-11-16 16:18:55` | `2026-11-16 08:18:55` | `-70.60` | `` | `1` |
| 109 | `2026-11-16 16:18:55` | `2026-11-16 08:18:55` | `-75.80` | `` | `1` |
| 110 | `2026-11-16 16:18:55` | `2026-11-16 08:18:55` | `-70.00` | `` | `1` |
| 111 | `2026-11-16 16:18:55` | `2026-11-16 08:18:55` | `-73.10` | `` | `1` |
| 112 | `2026-11-16 16:18:55` | `2026-11-16 08:18:55` | `-72.60` | `` | `1` |
| 113 | `2026-11-16 16:18:55` | `2026-11-16 08:18:55` | `-72.40` | `` | `1` |
| 114 | `2026-11-16 16:18:56` | `2026-11-16 08:18:56` | `-71.00` | `` | `1` |
| 115 | `2026-11-16 16:18:56` | `2026-11-16 08:18:56` | `-75.10` | `` | `1` |
| 116 | `2026-11-16 16:18:56` | `2026-11-16 08:18:56` | `-69.10` | `` | `1` |
| 117 | `2026-11-16 16:18:56` | `2026-11-16 08:18:56` | `-69.60` | `` | `1` |
| 118 | `2026-11-16 16:18:57` | `2026-11-16 08:18:57` | `-76.80` | `` | `1` |
| 119 | `2026-11-16 16:18:57` | `2026-11-16 08:18:57` | `-78.20` | `` | `1` |
| 120 | `2026-11-16 16:18:57` | `2026-11-16 08:18:57` | `-73.70` | `` | `1` |
| 121 | `2026-11-16 16:18:57` | `2026-11-16 08:18:57` | `-67.50` | `` | `1` |
| 122 | `2026-11-16 16:18:57` | `2026-11-16 08:18:57` | `-68.10` | `` | `1` |
| 123 | `2026-11-16 16:18:58` | `2026-11-16 08:18:58` | `-76.00` | `` | `1` |
| 124 | `2026-11-16 16:18:58` | `2026-11-16 08:18:58` | `-69.30` | `` | `1` |
| 125 | `2026-11-16 16:18:58` | `2026-11-16 08:18:58` | `-69.30` | `` | `1` |
| 126 | `2026-11-16 16:18:58` | `2026-11-16 08:18:58` | `-71.20` | `` | `1` |
| 127 | `2026-11-16 16:18:58` | `2026-11-16 08:18:58` | `-71.00` | `` | `1` |
| 128 | `2026-11-16 16:18:58` | `2026-11-16 08:18:58` | `-72.30` | `` | `1` |
| 129 | `2026-11-16 16:18:59` | `2026-11-16 08:18:59` | `-78.40` | `` | `1` |
| 130 | `2026-11-16 16:18:59` | `2026-11-16 08:18:59` | `-69.80` | `` | `1` |
| 131 | `2026-11-16 16:18:59` | `2026-11-16 08:18:59` | `-68.40` | `` | `1` |
| 132 | `2026-11-16 16:18:59` | `2026-11-16 08:18:59` | `-70.10` | `` | `1` |
| 133 | `2026-11-16 16:18:59` | `2026-11-16 08:18:59` | `-69.60` | `` | `1` |
| 134 | `2026-11-16 16:18:59` | `2026-11-16 08:18:59` | `-68.30` | `` | `1` |
| 135 | `2026-11-16 16:19:00` | `2026-11-16 08:19:00` | `-71.60` | `` | `1` |
| 136 | `2026-11-16 16:19:00` | `2026-11-16 08:19:00` | `-75.10` | `` | `1` |
| 137 | `2026-11-16 16:19:00` | `2026-11-16 08:19:00` | `-67.60` | `` | `1` |
| 138 | `2026-11-16 16:19:00` | `2026-11-16 08:19:00` | `-70.90` | `` | `1` |
| 139 | `2026-11-16 16:19:00` | `2026-11-16 08:19:00` | `-77.10` | `` | `1` |
| 140 | `2026-11-16 16:19:00` | `2026-11-16 08:19:00` | `-77.40` | `` | `1` |
| 141 | `2026-11-16 16:19:00` | `2026-11-16 08:19:00` | `-71.50` | `` | `1` |
| 142 | `2026-11-16 16:19:01` | `2026-11-16 08:19:01` | `-71.00` | `` | `1` |
| 143 | `2026-11-16 16:19:01` | `2026-11-16 08:19:01` | `-73.90` | `` | `1` |
| 144 | `2026-11-16 16:19:01` | `2026-11-16 08:19:01` | `-75.30` | `` | `1` |
| 145 | `2026-11-16 16:19:01` | `2026-11-16 08:19:01` | `-71.70` | `` | `1` |
| 146 | `2026-11-16 16:19:01` | `2026-11-16 08:19:01` | `-75.30` | `` | `1` |
| 147 | `2026-11-16 16:19:02` | `2026-11-16 08:19:02` | `-74.60` | `` | `1` |
| 148 | `2026-11-16 16:19:02` | `2026-11-16 08:19:02` | `-78.60` | `` | `1` |
| 149 | `2026-11-16 16:19:02` | `2026-11-16 08:19:02` | `-79.30` | `` | `1` |

</details>

<details>
<summary><b>F1.0_SETTLING</b> [TIDAK_DIGUNAKAN] — 1.00 m (settling awal) — penempatan tag di titik 1,00 m | 16:19:03–16:19:14 WITA | N = 53 | tmean = -77.21 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 16:19:03` | `2026-11-16 08:19:03` | `-78.40` | `` | `1` |
| 2 | `2026-11-16 16:19:04` | `2026-11-16 08:19:04` | `-78.60` | `` | `1` |
| 3 | `2026-11-16 16:19:05` | `2026-11-16 08:19:05` | `-61.60` | `` | `1` |
| 4 | `2026-11-16 16:19:05` | `2026-11-16 08:19:05` | `-63.10` | `` | `1` |
| 5 | `2026-11-16 16:19:05` | `2026-11-16 08:19:05` | `-72.00` | `` | `1` |
| 6 | `2026-11-16 16:19:05` | `2026-11-16 08:19:05` | `-64.60` | `` | `1` |
| 7 | `2026-11-16 16:19:05` | `2026-11-16 08:19:05` | `-62.00` | `` | `1` |
| 8 | `2026-11-16 16:19:05` | `2026-11-16 08:19:05` | `-62.70` | `` | `1` |
| 9 | `2026-11-16 16:19:05` | `2026-11-16 08:19:05` | `-59.80` | `` | `1` |
| 10 | `2026-11-16 16:19:06` | `2026-11-16 08:19:06` | `-75.10` | `` | `1` |
| 11 | `2026-11-16 16:19:06` | `2026-11-16 08:19:06` | `-70.50` | `` | `1` |
| 12 | `2026-11-16 16:19:06` | `2026-11-16 08:19:06` | `-78.30` | `` | `1` |
| 13 | `2026-11-16 16:19:06` | `2026-11-16 08:19:06` | `-75.50` | `` | `1` |
| 14 | `2026-11-16 16:19:06` | `2026-11-16 08:19:06` | `-74.10` | `` | `1` |
| 15 | `2026-11-16 16:19:07` | `2026-11-16 08:19:07` | `-77.10` | `` | `1` |
| 16 | `2026-11-16 16:19:07` | `2026-11-16 08:19:07` | `-78.60` | `` | `1` |
| 17 | `2026-11-16 16:19:07` | `2026-11-16 08:19:07` | `-78.90` | `` | `1` |
| 18 | `2026-11-16 16:19:07` | `2026-11-16 08:19:07` | `-77.40` | `` | `1` |
| 19 | `2026-11-16 16:19:08` | `2026-11-16 08:19:08` | `-74.80` | `` | `1` |
| 20 | `2026-11-16 16:19:08` | `2026-11-16 08:19:08` | `-78.60` | `` | `1` |
| 21 | `2026-11-16 16:19:08` | `2026-11-16 08:19:08` | `-77.60` | `` | `1` |
| 22 | `2026-11-16 16:19:08` | `2026-11-16 08:19:08` | `-78.20` | `` | `1` |
| 23 | `2026-11-16 16:19:08` | `2026-11-16 08:19:08` | `-75.80` | `` | `1` |
| 24 | `2026-11-16 16:19:09` | `2026-11-16 08:19:09` | `-78.70` | `` | `1` |
| 25 | `2026-11-16 16:19:09` | `2026-11-16 08:19:09` | `-79.50` | `` | `1` |
| 26 | `2026-11-16 16:19:09` | `2026-11-16 08:19:09` | `-76.10` | `` | `1` |
| 27 | `2026-11-16 16:19:09` | `2026-11-16 08:19:09` | `-75.20` | `` | `1` |
| 28 | `2026-11-16 16:19:09` | `2026-11-16 08:19:09` | `-75.50` | `` | `1` |
| 29 | `2026-11-16 16:19:09` | `2026-11-16 08:19:09` | `-78.50` | `` | `1` |
| 30 | `2026-11-16 16:19:10` | `2026-11-16 08:19:10` | `-75.50` | `` | `1` |
| 31 | `2026-11-16 16:19:10` | `2026-11-16 08:19:10` | `-77.70` | `` | `1` |
| 32 | `2026-11-16 16:19:10` | `2026-11-16 08:19:10` | `-77.60` | `` | `1` |
| 33 | `2026-11-16 16:19:10` | `2026-11-16 08:19:10` | `-78.80` | `` | `1` |
| 34 | `2026-11-16 16:19:10` | `2026-11-16 08:19:10` | `-76.00` | `` | `1` |
| 35 | `2026-11-16 16:19:11` | `2026-11-16 08:19:11` | `-78.10` | `` | `1` |
| 36 | `2026-11-16 16:19:11` | `2026-11-16 08:19:11` | `-79.40` | `` | `1` |
| 37 | `2026-11-16 16:19:11` | `2026-11-16 08:19:11` | `-78.10` | `` | `1` |
| 38 | `2026-11-16 16:19:11` | `2026-11-16 08:19:11` | `-77.00` | `` | `1` |
| 39 | `2026-11-16 16:19:11` | `2026-11-16 08:19:11` | `-81.10` | `` | `1` |
| 40 | `2026-11-16 16:19:12` | `2026-11-16 08:19:12` | `-76.80` | `` | `1` |
| 41 | `2026-11-16 16:19:12` | `2026-11-16 08:19:12` | `-80.00` | `` | `1` |
| 42 | `2026-11-16 16:19:12` | `2026-11-16 08:19:12` | `-78.30` | `` | `1` |
| 43 | `2026-11-16 16:19:12` | `2026-11-16 08:19:12` | `-77.60` | `` | `1` |
| 44 | `2026-11-16 16:19:13` | `2026-11-16 08:19:13` | `-78.10` | `` | `1` |
| 45 | `2026-11-16 16:19:13` | `2026-11-16 08:19:13` | `-76.50` | `` | `1` |
| 46 | `2026-11-16 16:19:13` | `2026-11-16 08:19:13` | `-77.60` | `` | `1` |
| 47 | `2026-11-16 16:19:13` | `2026-11-16 08:19:13` | `-76.80` | `` | `1` |
| 48 | `2026-11-16 16:19:13` | `2026-11-16 08:19:13` | `-78.10` | `` | `1` |
| 49 | `2026-11-16 16:19:13` | `2026-11-16 08:19:13` | `-77.60` | `` | `1` |
| 50 | `2026-11-16 16:19:14` | `2026-11-16 08:19:14` | `-76.10` | `` | `1` |
| 51 | `2026-11-16 16:19:14` | `2026-11-16 08:19:14` | `-78.80` | `` | `1` |
| 52 | `2026-11-16 16:19:14` | `2026-11-16 08:19:14` | `-79.80` | `` | `1` |
| 53 | `2026-11-16 16:19:14` | `2026-11-16 08:19:14` | `-78.50` | `` | `1` |

</details>

<details>
<summary><b>F1.0</b> [FINAL_KALIBRASI] — 1.00 m — Posisi atas part menghadap ke atas (window stabil) | 16:19:15–16:20:30 WITA | N = 373 | tmean = -77.79 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 16:19:15` | `2026-11-16 08:19:15` | `-77.10` | `` | `1` |
| 2 | `2026-11-16 16:19:15` | `2026-11-16 08:19:15` | `-79.00` | `` | `1` |
| 3 | `2026-11-16 16:19:15` | `2026-11-16 08:19:15` | `-75.10` | `` | `1` |
| 4 | `2026-11-16 16:19:15` | `2026-11-16 08:19:15` | `-78.60` | `` | `1` |
| 5 | `2026-11-16 16:19:16` | `2026-11-16 08:19:16` | `-76.30` | `` | `1` |
| 6 | `2026-11-16 16:19:16` | `2026-11-16 08:19:16` | `-76.90` | `` | `1` |
| 7 | `2026-11-16 16:19:16` | `2026-11-16 08:19:16` | `-77.10` | `` | `1` |
| 8 | `2026-11-16 16:19:16` | `2026-11-16 08:19:16` | `-78.60` | `` | `1` |
| 9 | `2026-11-16 16:19:16` | `2026-11-16 08:19:16` | `-77.10` | `` | `1` |
| 10 | `2026-11-16 16:19:17` | `2026-11-16 08:19:17` | `-77.10` | `` | `1` |
| 11 | `2026-11-16 16:19:17` | `2026-11-16 08:19:17` | `-78.50` | `` | `1` |
| 12 | `2026-11-16 16:19:17` | `2026-11-16 08:19:17` | `-77.80` | `` | `1` |
| 13 | `2026-11-16 16:19:17` | `2026-11-16 08:19:17` | `-75.80` | `` | `1` |
| 14 | `2026-11-16 16:19:17` | `2026-11-16 08:19:17` | `-78.00` | `` | `1` |
| 15 | `2026-11-16 16:19:18` | `2026-11-16 08:19:18` | `-78.60` | `` | `1` |
| 16 | `2026-11-16 16:19:18` | `2026-11-16 08:19:18` | `-79.40` | `` | `1` |
| 17 | `2026-11-16 16:19:18` | `2026-11-16 08:19:18` | `-77.40` | `` | `1` |
| 18 | `2026-11-16 16:19:18` | `2026-11-16 08:19:18` | `-79.20` | `` | `1` |
| 19 | `2026-11-16 16:19:19` | `2026-11-16 08:19:19` | `-77.40` | `` | `1` |
| 20 | `2026-11-16 16:19:19` | `2026-11-16 08:19:19` | `-78.60` | `` | `1` |
| 21 | `2026-11-16 16:19:19` | `2026-11-16 08:19:19` | `-80.50` | `` | `1` |
| 22 | `2026-11-16 16:19:19` | `2026-11-16 08:19:19` | `-77.30` | `` | `1` |
| 23 | `2026-11-16 16:19:20` | `2026-11-16 08:19:20` | `-77.10` | `` | `1` |
| 24 | `2026-11-16 16:19:20` | `2026-11-16 08:19:20` | `-78.70` | `` | `1` |
| 25 | `2026-11-16 16:19:20` | `2026-11-16 08:19:20` | `-77.40` | `` | `1` |
| 26 | `2026-11-16 16:19:20` | `2026-11-16 08:19:20` | `-78.00` | `` | `1` |
| 27 | `2026-11-16 16:19:20` | `2026-11-16 08:19:20` | `-78.20` | `` | `1` |
| 28 | `2026-11-16 16:19:20` | `2026-11-16 08:19:20` | `-77.10` | `` | `1` |
| 29 | `2026-11-16 16:19:20` | `2026-11-16 08:19:20` | `-78.00` | `` | `1` |
| 30 | `2026-11-16 16:19:21` | `2026-11-16 08:19:21` | `-78.30` | `` | `1` |
| 31 | `2026-11-16 16:19:21` | `2026-11-16 08:19:21` | `-77.60` | `` | `1` |
| 32 | `2026-11-16 16:19:21` | `2026-11-16 08:19:21` | `-76.50` | `` | `1` |
| 33 | `2026-11-16 16:19:22` | `2026-11-16 08:19:22` | `-78.30` | `` | `1` |
| 34 | `2026-11-16 16:19:22` | `2026-11-16 08:19:22` | `-76.80` | `` | `1` |
| 35 | `2026-11-16 16:19:22` | `2026-11-16 08:19:22` | `-79.40` | `` | `1` |
| 36 | `2026-11-16 16:19:22` | `2026-11-16 08:19:22` | `-78.70` | `` | `1` |
| 37 | `2026-11-16 16:19:22` | `2026-11-16 08:19:22` | `-77.10` | `` | `1` |
| 38 | `2026-11-16 16:19:22` | `2026-11-16 08:19:22` | `-78.60` | `` | `1` |
| 39 | `2026-11-16 16:19:23` | `2026-11-16 08:19:23` | `-76.00` | `` | `1` |
| 40 | `2026-11-16 16:19:23` | `2026-11-16 08:19:23` | `-79.60` | `` | `1` |
| 41 | `2026-11-16 16:19:23` | `2026-11-16 08:19:23` | `-77.40` | `` | `1` |
| 42 | `2026-11-16 16:19:23` | `2026-11-16 08:19:23` | `-75.90` | `` | `1` |
| 43 | `2026-11-16 16:19:24` | `2026-11-16 08:19:24` | `-78.80` | `` | `1` |
| 44 | `2026-11-16 16:19:24` | `2026-11-16 08:19:24` | `-76.80` | `` | `1` |
| 45 | `2026-11-16 16:19:24` | `2026-11-16 08:19:24` | `-78.00` | `` | `1` |
| 46 | `2026-11-16 16:19:24` | `2026-11-16 08:19:24` | `-78.20` | `` | `1` |
| 47 | `2026-11-16 16:19:24` | `2026-11-16 08:19:24` | `-76.30` | `` | `1` |
| 48 | `2026-11-16 16:19:25` | `2026-11-16 08:19:25` | `-78.50` | `` | `1` |
| 49 | `2026-11-16 16:19:25` | `2026-11-16 08:19:25` | `-78.60` | `` | `1` |
| 50 | `2026-11-16 16:19:25` | `2026-11-16 08:19:25` | `-78.50` | `` | `1` |
| 51 | `2026-11-16 16:19:25` | `2026-11-16 08:19:25` | `-77.10` | `` | `1` |
| 52 | `2026-11-16 16:19:26` | `2026-11-16 08:19:26` | `-78.20` | `` | `1` |
| 53 | `2026-11-16 16:19:26` | `2026-11-16 08:19:26` | `-78.70` | `` | `1` |
| 54 | `2026-11-16 16:19:26` | `2026-11-16 08:19:26` | `-79.80` | `` | `1` |
| 55 | `2026-11-16 16:19:26` | `2026-11-16 08:19:26` | `-76.30` | `` | `1` |
| 56 | `2026-11-16 16:19:27` | `2026-11-16 08:19:27` | `-77.20` | `` | `1` |
| 57 | `2026-11-16 16:19:27` | `2026-11-16 08:19:27` | `-77.30` | `` | `1` |
| 58 | `2026-11-16 16:19:27` | `2026-11-16 08:19:27` | `-77.80` | `` | `1` |
| 59 | `2026-11-16 16:19:27` | `2026-11-16 08:19:27` | `-76.80` | `` | `1` |
| 60 | `2026-11-16 16:19:27` | `2026-11-16 08:19:27` | `-78.40` | `` | `1` |
| 61 | `2026-11-16 16:19:27` | `2026-11-16 08:19:27` | `-77.80` | `` | `1` |
| 62 | `2026-11-16 16:19:28` | `2026-11-16 08:19:28` | `-76.30` | `` | `1` |
| 63 | `2026-11-16 16:19:28` | `2026-11-16 08:19:28` | `-77.70` | `` | `1` |
| 64 | `2026-11-16 16:19:28` | `2026-11-16 08:19:28` | `-78.00` | `` | `1` |
| 65 | `2026-11-16 16:19:28` | `2026-11-16 08:19:28` | `-78.20` | `` | `1` |
| 66 | `2026-11-16 16:19:28` | `2026-11-16 08:19:28` | `-79.30` | `` | `1` |
| 67 | `2026-11-16 16:19:29` | `2026-11-16 08:19:29` | `-77.30` | `` | `1` |
| 68 | `2026-11-16 16:19:29` | `2026-11-16 08:19:29` | `-76.80` | `` | `1` |
| 69 | `2026-11-16 16:19:29` | `2026-11-16 08:19:29` | `-78.90` | `` | `1` |
| 70 | `2026-11-16 16:19:29` | `2026-11-16 08:19:29` | `-78.40` | `` | `1` |
| 71 | `2026-11-16 16:19:30` | `2026-11-16 08:19:30` | `-77.30` | `` | `1` |
| 72 | `2026-11-16 16:19:30` | `2026-11-16 08:19:30` | `-79.40` | `` | `1` |
| 73 | `2026-11-16 16:19:30` | `2026-11-16 08:19:30` | `-78.60` | `` | `1` |
| 74 | `2026-11-16 16:19:30` | `2026-11-16 08:19:30` | `-76.40` | `` | `1` |
| 75 | `2026-11-16 16:19:30` | `2026-11-16 08:19:30` | `-77.40` | `` | `1` |
| 76 | `2026-11-16 16:19:31` | `2026-11-16 08:19:31` | `-78.30` | `` | `1` |
| 77 | `2026-11-16 16:19:31` | `2026-11-16 08:19:31` | `-78.20` | `` | `1` |
| 78 | `2026-11-16 16:19:31` | `2026-11-16 08:19:31` | `-76.70` | `` | `1` |
| 79 | `2026-11-16 16:19:31` | `2026-11-16 08:19:31` | `-78.30` | `` | `1` |
| 80 | `2026-11-16 16:19:31` | `2026-11-16 08:19:31` | `-77.30` | `` | `1` |
| 81 | `2026-11-16 16:19:32` | `2026-11-16 08:19:32` | `-75.50` | `` | `1` |
| 82 | `2026-11-16 16:19:32` | `2026-11-16 08:19:32` | `-76.30` | `` | `1` |
| 83 | `2026-11-16 16:19:32` | `2026-11-16 08:19:32` | `-77.20` | `` | `1` |
| 84 | `2026-11-16 16:19:32` | `2026-11-16 08:19:32` | `-79.60` | `` | `1` |
| 85 | `2026-11-16 16:19:32` | `2026-11-16 08:19:32` | `-78.10` | `` | `1` |
| 86 | `2026-11-16 16:19:33` | `2026-11-16 08:19:33` | `-78.40` | `` | `1` |
| 87 | `2026-11-16 16:19:33` | `2026-11-16 08:19:33` | `-77.60` | `` | `1` |
| 88 | `2026-11-16 16:19:33` | `2026-11-16 08:19:33` | `-79.50` | `` | `1` |
| 89 | `2026-11-16 16:19:33` | `2026-11-16 08:19:33` | `-75.20` | `` | `1` |
| 90 | `2026-11-16 16:19:33` | `2026-11-16 08:19:33` | `-79.20` | `` | `1` |
| 91 | `2026-11-16 16:19:34` | `2026-11-16 08:19:34` | `-75.00` | `` | `1` |
| 92 | `2026-11-16 16:19:34` | `2026-11-16 08:19:34` | `-78.00` | `` | `1` |
| 93 | `2026-11-16 16:19:34` | `2026-11-16 08:19:34` | `-75.50` | `` | `1` |
| 94 | `2026-11-16 16:19:34` | `2026-11-16 08:19:34` | `-79.20` | `` | `1` |
| 95 | `2026-11-16 16:19:34` | `2026-11-16 08:19:34` | `-78.60` | `` | `1` |
| 96 | `2026-11-16 16:19:34` | `2026-11-16 08:19:34` | `-77.30` | `` | `1` |
| 97 | `2026-11-16 16:19:35` | `2026-11-16 08:19:35` | `-78.20` | `` | `1` |
| 98 | `2026-11-16 16:19:35` | `2026-11-16 08:19:35` | `-76.70` | `` | `1` |
| 99 | `2026-11-16 16:19:35` | `2026-11-16 08:19:35` | `-76.60` | `` | `1` |
| 100 | `2026-11-16 16:19:35` | `2026-11-16 08:19:35` | `-77.50` | `` | `1` |
| 101 | `2026-11-16 16:19:35` | `2026-11-16 08:19:35` | `-78.00` | `` | `1` |
| 102 | `2026-11-16 16:19:36` | `2026-11-16 08:19:36` | `-78.90` | `` | `1` |
| 103 | `2026-11-16 16:19:36` | `2026-11-16 08:19:36` | `-76.10` | `` | `1` |
| 104 | `2026-11-16 16:19:36` | `2026-11-16 08:19:36` | `-79.30` | `` | `1` |
| 105 | `2026-11-16 16:19:36` | `2026-11-16 08:19:36` | `-79.80` | `` | `1` |
| 106 | `2026-11-16 16:19:36` | `2026-11-16 08:19:36` | `-79.80` | `` | `1` |
| 107 | `2026-11-16 16:19:37` | `2026-11-16 08:19:37` | `-77.40` | `` | `1` |
| 108 | `2026-11-16 16:19:37` | `2026-11-16 08:19:37` | `-77.60` | `` | `1` |
| 109 | `2026-11-16 16:19:37` | `2026-11-16 08:19:37` | `-80.70` | `` | `1` |
| 110 | `2026-11-16 16:19:37` | `2026-11-16 08:19:37` | `-76.80` | `` | `1` |
| 111 | `2026-11-16 16:19:37` | `2026-11-16 08:19:37` | `-73.70` | `` | `1` |
| 112 | `2026-11-16 16:19:38` | `2026-11-16 08:19:38` | `-77.50` | `` | `1` |
| 113 | `2026-11-16 16:19:38` | `2026-11-16 08:19:38` | `-76.60` | `` | `1` |
| 114 | `2026-11-16 16:19:38` | `2026-11-16 08:19:38` | `-77.60` | `` | `1` |
| 115 | `2026-11-16 16:19:38` | `2026-11-16 08:19:38` | `-76.30` | `` | `1` |
| 116 | `2026-11-16 16:19:38` | `2026-11-16 08:19:38` | `-77.70` | `` | `1` |
| 117 | `2026-11-16 16:19:38` | `2026-11-16 08:19:38` | `-78.20` | `` | `1` |
| 118 | `2026-11-16 16:19:39` | `2026-11-16 08:19:39` | `-78.00` | `` | `1` |
| 119 | `2026-11-16 16:19:39` | `2026-11-16 08:19:39` | `-76.00` | `` | `1` |
| 120 | `2026-11-16 16:19:39` | `2026-11-16 08:19:39` | `-73.70` | `` | `1` |
| 121 | `2026-11-16 16:19:39` | `2026-11-16 08:19:39` | `-78.60` | `` | `1` |
| 122 | `2026-11-16 16:19:39` | `2026-11-16 08:19:39` | `-78.80` | `` | `1` |
| 123 | `2026-11-16 16:19:39` | `2026-11-16 08:19:39` | `-76.50` | `` | `1` |
| 124 | `2026-11-16 16:19:40` | `2026-11-16 08:19:40` | `-77.00` | `` | `1` |
| 125 | `2026-11-16 16:19:40` | `2026-11-16 08:19:40` | `-75.50` | `` | `1` |
| 126 | `2026-11-16 16:19:40` | `2026-11-16 08:19:40` | `-78.20` | `` | `1` |
| 127 | `2026-11-16 16:19:40` | `2026-11-16 08:19:40` | `-77.10` | `` | `1` |
| 128 | `2026-11-16 16:19:40` | `2026-11-16 08:19:40` | `-79.60` | `` | `1` |
| 129 | `2026-11-16 16:19:40` | `2026-11-16 08:19:40` | `-78.30` | `` | `1` |
| 130 | `2026-11-16 16:19:41` | `2026-11-16 08:19:41` | `-79.10` | `` | `1` |
| 131 | `2026-11-16 16:19:41` | `2026-11-16 08:19:41` | `-76.50` | `` | `1` |
| 132 | `2026-11-16 16:19:41` | `2026-11-16 08:19:41` | `-79.00` | `` | `1` |
| 133 | `2026-11-16 16:19:41` | `2026-11-16 08:19:41` | `-79.50` | `` | `1` |
| 134 | `2026-11-16 16:19:41` | `2026-11-16 08:19:41` | `-75.30` | `` | `1` |
| 135 | `2026-11-16 16:19:41` | `2026-11-16 08:19:41` | `-77.10` | `` | `1` |
| 136 | `2026-11-16 16:19:42` | `2026-11-16 08:19:42` | `-76.70` | `` | `1` |
| 137 | `2026-11-16 16:19:42` | `2026-11-16 08:19:42` | `-78.60` | `` | `1` |
| 138 | `2026-11-16 16:19:42` | `2026-11-16 08:19:42` | `-74.10` | `` | `1` |
| 139 | `2026-11-16 16:19:42` | `2026-11-16 08:19:42` | `-76.00` | `` | `1` |
| 140 | `2026-11-16 16:19:42` | `2026-11-16 08:19:42` | `-78.30` | `` | `1` |
| 141 | `2026-11-16 16:19:42` | `2026-11-16 08:19:42` | `-80.10` | `` | `1` |
| 142 | `2026-11-16 16:19:42` | `2026-11-16 08:19:42` | `-76.50` | `` | `1` |
| 143 | `2026-11-16 16:19:43` | `2026-11-16 08:19:43` | `-78.40` | `` | `1` |
| 144 | `2026-11-16 16:19:43` | `2026-11-16 08:19:43` | `-76.20` | `` | `1` |
| 145 | `2026-11-16 16:19:43` | `2026-11-16 08:19:43` | `-78.30` | `` | `1` |
| 146 | `2026-11-16 16:19:43` | `2026-11-16 08:19:43` | `-77.60` | `` | `1` |
| 147 | `2026-11-16 16:19:43` | `2026-11-16 08:19:43` | `-76.40` | `` | `1` |
| 148 | `2026-11-16 16:19:44` | `2026-11-16 08:19:44` | `-78.50` | `` | `1` |
| 149 | `2026-11-16 16:19:44` | `2026-11-16 08:19:44` | `-79.50` | `` | `1` |
| 150 | `2026-11-16 16:19:44` | `2026-11-16 08:19:44` | `-79.10` | `` | `1` |
| 151 | `2026-11-16 16:19:44` | `2026-11-16 08:19:44` | `-75.90` | `` | `1` |
| 152 | `2026-11-16 16:19:45` | `2026-11-16 08:19:45` | `-78.30` | `` | `1` |
| 153 | `2026-11-16 16:19:45` | `2026-11-16 08:19:45` | `-79.50` | `` | `1` |
| 154 | `2026-11-16 16:19:45` | `2026-11-16 08:19:45` | `-77.20` | `` | `1` |
| 155 | `2026-11-16 16:19:45` | `2026-11-16 08:19:45` | `-77.50` | `` | `1` |
| 156 | `2026-11-16 16:19:45` | `2026-11-16 08:19:45` | `-78.90` | `` | `1` |
| 157 | `2026-11-16 16:19:46` | `2026-11-16 08:19:46` | `-77.80` | `` | `1` |
| 158 | `2026-11-16 16:19:46` | `2026-11-16 08:19:46` | `-78.10` | `` | `1` |
| 159 | `2026-11-16 16:19:46` | `2026-11-16 08:19:46` | `-76.70` | `` | `1` |
| 160 | `2026-11-16 16:19:46` | `2026-11-16 08:19:46` | `-78.50` | `` | `1` |
| 161 | `2026-11-16 16:19:46` | `2026-11-16 08:19:46` | `-77.50` | `` | `1` |
| 162 | `2026-11-16 16:19:47` | `2026-11-16 08:19:47` | `-77.20` | `` | `1` |
| 163 | `2026-11-16 16:19:47` | `2026-11-16 08:19:47` | `-77.10` | `` | `1` |
| 164 | `2026-11-16 16:19:47` | `2026-11-16 08:19:47` | `-77.00` | `` | `1` |
| 165 | `2026-11-16 16:19:47` | `2026-11-16 08:19:47` | `-78.20` | `` | `1` |
| 166 | `2026-11-16 16:19:47` | `2026-11-16 08:19:47` | `-78.00` | `` | `1` |
| 167 | `2026-11-16 16:19:48` | `2026-11-16 08:19:48` | `-77.40` | `` | `1` |
| 168 | `2026-11-16 16:19:48` | `2026-11-16 08:19:48` | `-78.80` | `` | `1` |
| 169 | `2026-11-16 16:19:48` | `2026-11-16 08:19:48` | `-75.60` | `` | `1` |
| 170 | `2026-11-16 16:19:48` | `2026-11-16 08:19:48` | `-78.90` | `` | `1` |
| 171 | `2026-11-16 16:19:49` | `2026-11-16 08:19:49` | `-77.20` | `` | `1` |
| 172 | `2026-11-16 16:19:49` | `2026-11-16 08:19:49` | `-76.50` | `` | `1` |
| 173 | `2026-11-16 16:19:49` | `2026-11-16 08:19:49` | `-76.60` | `` | `1` |
| 174 | `2026-11-16 16:19:49` | `2026-11-16 08:19:49` | `-77.50` | `` | `1` |
| 175 | `2026-11-16 16:19:49` | `2026-11-16 08:19:49` | `-80.10` | `` | `1` |
| 176 | `2026-11-16 16:19:50` | `2026-11-16 08:19:50` | `-77.70` | `` | `1` |
| 177 | `2026-11-16 16:19:50` | `2026-11-16 08:19:50` | `-77.60` | `` | `1` |
| 178 | `2026-11-16 16:19:50` | `2026-11-16 08:19:50` | `-76.70` | `` | `1` |
| 179 | `2026-11-16 16:19:50` | `2026-11-16 08:19:50` | `-78.80` | `` | `1` |
| 180 | `2026-11-16 16:19:50` | `2026-11-16 08:19:50` | `-78.00` | `` | `1` |
| 181 | `2026-11-16 16:19:51` | `2026-11-16 08:19:51` | `-79.20` | `` | `1` |
| 182 | `2026-11-16 16:19:51` | `2026-11-16 08:19:51` | `-79.50` | `` | `1` |
| 183 | `2026-11-16 16:19:51` | `2026-11-16 08:19:51` | `-77.10` | `` | `1` |
| 184 | `2026-11-16 16:19:51` | `2026-11-16 08:19:51` | `-78.10` | `` | `1` |
| 185 | `2026-11-16 16:19:52` | `2026-11-16 08:19:52` | `-74.90` | `` | `1` |
| 186 | `2026-11-16 16:19:52` | `2026-11-16 08:19:52` | `-78.60` | `` | `1` |
| 187 | `2026-11-16 16:19:52` | `2026-11-16 08:19:52` | `-78.80` | `` | `1` |
| 188 | `2026-11-16 16:19:52` | `2026-11-16 08:19:52` | `-76.40` | `` | `1` |
| 189 | `2026-11-16 16:19:52` | `2026-11-16 08:19:52` | `-79.40` | `` | `1` |
| 190 | `2026-11-16 16:19:53` | `2026-11-16 08:19:53` | `-77.20` | `` | `1` |
| 191 | `2026-11-16 16:19:53` | `2026-11-16 08:19:53` | `-77.70` | `` | `1` |
| 192 | `2026-11-16 16:19:53` | `2026-11-16 08:19:53` | `-78.20` | `` | `1` |
| 193 | `2026-11-16 16:19:53` | `2026-11-16 08:19:53` | `-76.20` | `` | `1` |
| 194 | `2026-11-16 16:19:53` | `2026-11-16 08:19:53` | `-77.40` | `` | `1` |
| 195 | `2026-11-16 16:19:53` | `2026-11-16 08:19:53` | `-77.20` | `` | `1` |
| 196 | `2026-11-16 16:19:54` | `2026-11-16 08:19:54` | `-78.90` | `` | `1` |
| 197 | `2026-11-16 16:19:54` | `2026-11-16 08:19:54` | `-79.40` | `` | `1` |
| 198 | `2026-11-16 16:19:54` | `2026-11-16 08:19:54` | `-76.30` | `` | `1` |
| 199 | `2026-11-16 16:19:54` | `2026-11-16 08:19:54` | `-76.30` | `` | `1` |
| 200 | `2026-11-16 16:19:55` | `2026-11-16 08:19:55` | `-74.10` | `` | `1` |
| 201 | `2026-11-16 16:19:55` | `2026-11-16 08:19:55` | `-79.30` | `` | `1` |
| 202 | `2026-11-16 16:19:55` | `2026-11-16 08:19:55` | `-79.50` | `` | `1` |
| 203 | `2026-11-16 16:19:55` | `2026-11-16 08:19:55` | `-77.00` | `` | `1` |
| 204 | `2026-11-16 16:19:55` | `2026-11-16 08:19:55` | `-79.00` | `` | `1` |
| 205 | `2026-11-16 16:19:56` | `2026-11-16 08:19:56` | `-78.50` | `` | `1` |
| 206 | `2026-11-16 16:19:56` | `2026-11-16 08:19:56` | `-75.20` | `` | `1` |
| 207 | `2026-11-16 16:19:56` | `2026-11-16 08:19:56` | `-77.60` | `` | `1` |
| 208 | `2026-11-16 16:19:56` | `2026-11-16 08:19:56` | `-77.00` | `` | `1` |
| 209 | `2026-11-16 16:19:57` | `2026-11-16 08:19:57` | `-76.40` | `` | `1` |
| 210 | `2026-11-16 16:19:57` | `2026-11-16 08:19:57` | `-79.20` | `` | `1` |
| 211 | `2026-11-16 16:19:57` | `2026-11-16 08:19:57` | `-78.10` | `` | `1` |
| 212 | `2026-11-16 16:19:57` | `2026-11-16 08:19:57` | `-78.30` | `` | `1` |
| 213 | `2026-11-16 16:19:57` | `2026-11-16 08:19:57` | `-77.30` | `` | `1` |
| 214 | `2026-11-16 16:19:58` | `2026-11-16 08:19:58` | `-75.80` | `` | `1` |
| 215 | `2026-11-16 16:19:58` | `2026-11-16 08:19:58` | `-78.20` | `` | `1` |
| 216 | `2026-11-16 16:19:58` | `2026-11-16 08:19:58` | `-79.60` | `` | `1` |
| 217 | `2026-11-16 16:19:58` | `2026-11-16 08:19:58` | `-79.20` | `` | `1` |
| 218 | `2026-11-16 16:19:59` | `2026-11-16 08:19:59` | `-78.60` | `` | `1` |
| 219 | `2026-11-16 16:19:59` | `2026-11-16 08:19:59` | `-78.60` | `` | `1` |
| 220 | `2026-11-16 16:19:59` | `2026-11-16 08:19:59` | `-75.00` | `` | `1` |
| 221 | `2026-11-16 16:19:59` | `2026-11-16 08:19:59` | `-79.20` | `` | `1` |
| 222 | `2026-11-16 16:20:00` | `2026-11-16 08:20:00` | `-77.40` | `` | `1` |
| 223 | `2026-11-16 16:20:00` | `2026-11-16 08:20:00` | `-78.10` | `` | `1` |
| 224 | `2026-11-16 16:20:00` | `2026-11-16 08:20:00` | `-77.30` | `` | `1` |
| 225 | `2026-11-16 16:20:00` | `2026-11-16 08:20:00` | `-77.80` | `` | `1` |
| 226 | `2026-11-16 16:20:00` | `2026-11-16 08:20:00` | `-76.10` | `` | `1` |
| 227 | `2026-11-16 16:20:00` | `2026-11-16 08:20:00` | `-78.20` | `` | `1` |
| 228 | `2026-11-16 16:20:00` | `2026-11-16 08:20:00` | `-75.90` | `` | `1` |
| 229 | `2026-11-16 16:20:01` | `2026-11-16 08:20:01` | `-77.60` | `` | `1` |
| 230 | `2026-11-16 16:20:01` | `2026-11-16 08:20:01` | `-78.50` | `` | `1` |
| 231 | `2026-11-16 16:20:01` | `2026-11-16 08:20:01` | `-79.40` | `` | `1` |
| 232 | `2026-11-16 16:20:01` | `2026-11-16 08:20:01` | `-76.30` | `` | `1` |
| 233 | `2026-11-16 16:20:02` | `2026-11-16 08:20:02` | `-78.00` | `` | `1` |
| 234 | `2026-11-16 16:20:02` | `2026-11-16 08:20:02` | `-78.70` | `` | `1` |
| 235 | `2026-11-16 16:20:02` | `2026-11-16 08:20:02` | `-75.80` | `` | `1` |
| 236 | `2026-11-16 16:20:02` | `2026-11-16 08:20:02` | `-78.30` | `` | `1` |
| 237 | `2026-11-16 16:20:02` | `2026-11-16 08:20:02` | `-79.70` | `` | `1` |
| 238 | `2026-11-16 16:20:03` | `2026-11-16 08:20:03` | `-77.30` | `` | `1` |
| 239 | `2026-11-16 16:20:03` | `2026-11-16 08:20:03` | `-77.60` | `` | `1` |
| 240 | `2026-11-16 16:20:03` | `2026-11-16 08:20:03` | `-77.40` | `` | `1` |
| 241 | `2026-11-16 16:20:03` | `2026-11-16 08:20:03` | `-76.50` | `` | `1` |
| 242 | `2026-11-16 16:20:04` | `2026-11-16 08:20:04` | `-78.70` | `` | `1` |
| 243 | `2026-11-16 16:20:04` | `2026-11-16 08:20:04` | `-77.00` | `` | `1` |
| 244 | `2026-11-16 16:20:04` | `2026-11-16 08:20:04` | `-77.50` | `` | `1` |
| 245 | `2026-11-16 16:20:04` | `2026-11-16 08:20:04` | `-78.60` | `` | `1` |
| 246 | `2026-11-16 16:20:04` | `2026-11-16 08:20:04` | `-76.50` | `` | `1` |
| 247 | `2026-11-16 16:20:04` | `2026-11-16 08:20:04` | `-78.20` | `` | `1` |
| 248 | `2026-11-16 16:20:05` | `2026-11-16 08:20:05` | `-78.70` | `` | `1` |
| 249 | `2026-11-16 16:20:05` | `2026-11-16 08:20:05` | `-76.50` | `` | `1` |
| 250 | `2026-11-16 16:20:05` | `2026-11-16 08:20:05` | `-76.50` | `` | `1` |
| 251 | `2026-11-16 16:20:05` | `2026-11-16 08:20:05` | `-77.70` | `` | `1` |
| 252 | `2026-11-16 16:20:06` | `2026-11-16 08:20:06` | `-75.20` | `` | `1` |
| 253 | `2026-11-16 16:20:06` | `2026-11-16 08:20:06` | `-78.50` | `` | `1` |
| 254 | `2026-11-16 16:20:06` | `2026-11-16 08:20:06` | `-78.50` | `` | `1` |
| 255 | `2026-11-16 16:20:06` | `2026-11-16 08:20:06` | `-80.50` | `` | `1` |
| 256 | `2026-11-16 16:20:07` | `2026-11-16 08:20:07` | `-75.50` | `` | `1` |
| 257 | `2026-11-16 16:20:07` | `2026-11-16 08:20:07` | `-79.10` | `` | `1` |
| 258 | `2026-11-16 16:20:07` | `2026-11-16 08:20:07` | `-75.60` | `` | `1` |
| 259 | `2026-11-16 16:20:07` | `2026-11-16 08:20:07` | `-77.50` | `` | `1` |
| 260 | `2026-11-16 16:20:07` | `2026-11-16 08:20:07` | `-77.20` | `` | `1` |
| 261 | `2026-11-16 16:20:08` | `2026-11-16 08:20:08` | `-77.80` | `` | `1` |
| 262 | `2026-11-16 16:20:08` | `2026-11-16 08:20:08` | `-76.90` | `` | `1` |
| 263 | `2026-11-16 16:20:08` | `2026-11-16 08:20:08` | `-75.90` | `` | `1` |
| 264 | `2026-11-16 16:20:08` | `2026-11-16 08:20:08` | `-78.90` | `` | `1` |
| 265 | `2026-11-16 16:20:08` | `2026-11-16 08:20:08` | `-77.60` | `` | `1` |
| 266 | `2026-11-16 16:20:08` | `2026-11-16 08:20:08` | `-77.50` | `` | `1` |
| 267 | `2026-11-16 16:20:09` | `2026-11-16 08:20:09` | `-78.70` | `` | `1` |
| 268 | `2026-11-16 16:20:09` | `2026-11-16 08:20:09` | `-79.70` | `` | `1` |
| 269 | `2026-11-16 16:20:09` | `2026-11-16 08:20:09` | `-78.30` | `` | `1` |
| 270 | `2026-11-16 16:20:09` | `2026-11-16 08:20:09` | `-78.90` | `` | `1` |
| 271 | `2026-11-16 16:20:10` | `2026-11-16 08:20:10` | `-77.50` | `` | `1` |
| 272 | `2026-11-16 16:20:10` | `2026-11-16 08:20:10` | `-80.30` | `` | `1` |
| 273 | `2026-11-16 16:20:10` | `2026-11-16 08:20:10` | `-78.00` | `` | `1` |
| 274 | `2026-11-16 16:20:10` | `2026-11-16 08:20:10` | `-77.10` | `` | `1` |
| 275 | `2026-11-16 16:20:11` | `2026-11-16 08:20:11` | `-77.60` | `` | `1` |
| 276 | `2026-11-16 16:20:11` | `2026-11-16 08:20:11` | `-75.30` | `` | `1` |
| 277 | `2026-11-16 16:20:11` | `2026-11-16 08:20:11` | `-78.50` | `` | `1` |
| 278 | `2026-11-16 16:20:11` | `2026-11-16 08:20:11` | `-76.80` | `` | `1` |
| 279 | `2026-11-16 16:20:11` | `2026-11-16 08:20:11` | `-78.90` | `` | `1` |
| 280 | `2026-11-16 16:20:11` | `2026-11-16 08:20:11` | `-77.50` | `` | `1` |
| 281 | `2026-11-16 16:20:11` | `2026-11-16 08:20:11` | `-77.10` | `` | `1` |
| 282 | `2026-11-16 16:20:12` | `2026-11-16 08:20:12` | `-79.80` | `` | `1` |
| 283 | `2026-11-16 16:20:12` | `2026-11-16 08:20:12` | `-78.20` | `` | `1` |
| 284 | `2026-11-16 16:20:12` | `2026-11-16 08:20:12` | `-75.60` | `` | `1` |
| 285 | `2026-11-16 16:20:13` | `2026-11-16 08:20:13` | `-78.00` | `` | `1` |
| 286 | `2026-11-16 16:20:13` | `2026-11-16 08:20:13` | `-78.30` | `` | `1` |
| 287 | `2026-11-16 16:20:13` | `2026-11-16 08:20:13` | `-75.20` | `` | `1` |
| 288 | `2026-11-16 16:20:13` | `2026-11-16 08:20:13` | `-79.20` | `` | `1` |
| 289 | `2026-11-16 16:20:13` | `2026-11-16 08:20:13` | `-78.20` | `` | `1` |
| 290 | `2026-11-16 16:20:14` | `2026-11-16 08:20:14` | `-79.20` | `` | `1` |
| 291 | `2026-11-16 16:20:14` | `2026-11-16 08:20:14` | `-78.30` | `` | `1` |
| 292 | `2026-11-16 16:20:14` | `2026-11-16 08:20:14` | `-77.30` | `` | `1` |
| 293 | `2026-11-16 16:20:14` | `2026-11-16 08:20:14` | `-79.80` | `` | `1` |
| 294 | `2026-11-16 16:20:15` | `2026-11-16 08:20:15` | `-76.70` | `` | `1` |
| 295 | `2026-11-16 16:20:15` | `2026-11-16 08:20:15` | `-76.10` | `` | `1` |
| 296 | `2026-11-16 16:20:15` | `2026-11-16 08:20:15` | `-76.60` | `` | `1` |
| 297 | `2026-11-16 16:20:15` | `2026-11-16 08:20:15` | `-77.40` | `` | `1` |
| 298 | `2026-11-16 16:20:15` | `2026-11-16 08:20:15` | `-76.60` | `` | `1` |
| 299 | `2026-11-16 16:20:15` | `2026-11-16 08:20:15` | `-78.30` | `` | `1` |
| 300 | `2026-11-16 16:20:16` | `2026-11-16 08:20:16` | `-79.80` | `` | `1` |
| 301 | `2026-11-16 16:20:16` | `2026-11-16 08:20:16` | `-75.20` | `` | `1` |
| 302 | `2026-11-16 16:20:16` | `2026-11-16 08:20:16` | `-78.80` | `` | `1` |
| 303 | `2026-11-16 16:20:16` | `2026-11-16 08:20:16` | `-80.00` | `` | `1` |
| 304 | `2026-11-16 16:20:17` | `2026-11-16 08:20:17` | `-78.60` | `` | `1` |
| 305 | `2026-11-16 16:20:17` | `2026-11-16 08:20:17` | `-79.70` | `` | `1` |
| 306 | `2026-11-16 16:20:17` | `2026-11-16 08:20:17` | `-76.10` | `` | `1` |
| 307 | `2026-11-16 16:20:17` | `2026-11-16 08:20:17` | `-79.40` | `` | `1` |
| 308 | `2026-11-16 16:20:18` | `2026-11-16 08:20:18` | `-77.50` | `` | `1` |
| 309 | `2026-11-16 16:20:18` | `2026-11-16 08:20:18` | `-79.20` | `` | `1` |
| 310 | `2026-11-16 16:20:18` | `2026-11-16 08:20:18` | `-78.30` | `` | `1` |
| 311 | `2026-11-16 16:20:18` | `2026-11-16 08:20:18` | `-77.80` | `` | `1` |
| 312 | `2026-11-16 16:20:18` | `2026-11-16 08:20:18` | `-76.50` | `` | `1` |
| 313 | `2026-11-16 16:20:18` | `2026-11-16 08:20:18` | `-76.20` | `` | `1` |
| 314 | `2026-11-16 16:20:19` | `2026-11-16 08:20:19` | `-77.60` | `` | `1` |
| 315 | `2026-11-16 16:20:19` | `2026-11-16 08:20:19` | `-78.10` | `` | `1` |
| 316 | `2026-11-16 16:20:19` | `2026-11-16 08:20:19` | `-79.00` | `` | `1` |
| 317 | `2026-11-16 16:20:19` | `2026-11-16 08:20:19` | `-75.70` | `` | `1` |
| 318 | `2026-11-16 16:20:20` | `2026-11-16 08:20:20` | `-78.00` | `` | `1` |
| 319 | `2026-11-16 16:20:20` | `2026-11-16 08:20:20` | `-75.20` | `` | `1` |
| 320 | `2026-11-16 16:20:20` | `2026-11-16 08:20:20` | `-78.30` | `` | `1` |
| 321 | `2026-11-16 16:20:20` | `2026-11-16 08:20:20` | `-76.90` | `` | `1` |
| 322 | `2026-11-16 16:20:20` | `2026-11-16 08:20:20` | `-78.10` | `` | `1` |
| 323 | `2026-11-16 16:20:21` | `2026-11-16 08:20:21` | `-77.80` | `` | `1` |
| 324 | `2026-11-16 16:20:21` | `2026-11-16 08:20:21` | `-80.00` | `` | `1` |
| 325 | `2026-11-16 16:20:21` | `2026-11-16 08:20:21` | `-82.30` | `` | `1` |
| 326 | `2026-11-16 16:20:21` | `2026-11-16 08:20:21` | `-79.80` | `` | `1` |
| 327 | `2026-11-16 16:20:22` | `2026-11-16 08:20:22` | `-76.70` | `` | `1` |
| 328 | `2026-11-16 16:20:22` | `2026-11-16 08:20:22` | `-78.90` | `` | `1` |
| 329 | `2026-11-16 16:20:22` | `2026-11-16 08:20:22` | `-78.90` | `` | `1` |
| 330 | `2026-11-16 16:20:22` | `2026-11-16 08:20:22` | `-78.40` | `` | `1` |
| 331 | `2026-11-16 16:20:22` | `2026-11-16 08:20:22` | `-79.30` | `` | `1` |
| 332 | `2026-11-16 16:20:22` | `2026-11-16 08:20:22` | `-77.70` | `` | `1` |
| 333 | `2026-11-16 16:20:23` | `2026-11-16 08:20:23` | `-78.80` | `` | `1` |
| 334 | `2026-11-16 16:20:23` | `2026-11-16 08:20:23` | `-76.30` | `` | `1` |
| 335 | `2026-11-16 16:20:23` | `2026-11-16 08:20:23` | `-78.10` | `` | `1` |
| 336 | `2026-11-16 16:20:23` | `2026-11-16 08:20:23` | `-76.00` | `` | `1` |
| 337 | `2026-11-16 16:20:24` | `2026-11-16 08:20:24` | `-78.80` | `` | `1` |
| 338 | `2026-11-16 16:20:24` | `2026-11-16 08:20:24` | `-78.60` | `` | `1` |
| 339 | `2026-11-16 16:20:24` | `2026-11-16 08:20:24` | `-78.70` | `` | `1` |
| 340 | `2026-11-16 16:20:24` | `2026-11-16 08:20:24` | `-76.80` | `` | `1` |
| 341 | `2026-11-16 16:20:24` | `2026-11-16 08:20:24` | `-77.50` | `` | `1` |
| 342 | `2026-11-16 16:20:25` | `2026-11-16 08:20:25` | `-75.90` | `` | `1` |
| 343 | `2026-11-16 16:20:25` | `2026-11-16 08:20:25` | `-78.30` | `` | `1` |
| 344 | `2026-11-16 16:20:25` | `2026-11-16 08:20:25` | `-77.60` | `` | `1` |
| 345 | `2026-11-16 16:20:25` | `2026-11-16 08:20:25` | `-78.30` | `` | `1` |
| 346 | `2026-11-16 16:20:25` | `2026-11-16 08:20:25` | `-75.00` | `` | `1` |
| 347 | `2026-11-16 16:20:26` | `2026-11-16 08:20:26` | `-76.70` | `` | `1` |
| 348 | `2026-11-16 16:20:26` | `2026-11-16 08:20:26` | `-78.80` | `` | `1` |
| 349 | `2026-11-16 16:20:26` | `2026-11-16 08:20:26` | `-76.80` | `` | `1` |
| 350 | `2026-11-16 16:20:26` | `2026-11-16 08:20:26` | `-74.40` | `` | `1` |
| 351 | `2026-11-16 16:20:26` | `2026-11-16 08:20:26` | `-79.00` | `` | `1` |
| 352 | `2026-11-16 16:20:26` | `2026-11-16 08:20:26` | `-75.10` | `` | `1` |
| 353 | `2026-11-16 16:20:26` | `2026-11-16 08:20:26` | `-79.20` | `` | `1` |
| 354 | `2026-11-16 16:20:27` | `2026-11-16 08:20:27` | `-75.50` | `` | `1` |
| 355 | `2026-11-16 16:20:27` | `2026-11-16 08:20:27` | `-78.00` | `` | `1` |
| 356 | `2026-11-16 16:20:27` | `2026-11-16 08:20:27` | `-77.30` | `` | `1` |
| 357 | `2026-11-16 16:20:27` | `2026-11-16 08:20:27` | `-80.10` | `` | `1` |
| 358 | `2026-11-16 16:20:27` | `2026-11-16 08:20:27` | `-81.00` | `` | `1` |
| 359 | `2026-11-16 16:20:28` | `2026-11-16 08:20:28` | `-76.40` | `` | `1` |
| 360 | `2026-11-16 16:20:28` | `2026-11-16 08:20:28` | `-74.80` | `` | `1` |
| 361 | `2026-11-16 16:20:28` | `2026-11-16 08:20:28` | `-79.30` | `` | `1` |
| 362 | `2026-11-16 16:20:28` | `2026-11-16 08:20:28` | `-79.40` | `` | `1` |
| 363 | `2026-11-16 16:20:28` | `2026-11-16 08:20:28` | `-81.20` | `` | `1` |
| 364 | `2026-11-16 16:20:28` | `2026-11-16 08:20:28` | `-78.00` | `` | `1` |
| 365 | `2026-11-16 16:20:29` | `2026-11-16 08:20:29` | `-76.70` | `` | `1` |
| 366 | `2026-11-16 16:20:29` | `2026-11-16 08:20:29` | `-79.80` | `` | `1` |
| 367 | `2026-11-16 16:20:29` | `2026-11-16 08:20:29` | `-76.50` | `` | `1` |
| 368 | `2026-11-16 16:20:29` | `2026-11-16 08:20:29` | `-76.30` | `` | `1` |
| 369 | `2026-11-16 16:20:29` | `2026-11-16 08:20:29` | `-77.80` | `` | `1` |
| 370 | `2026-11-16 16:20:30` | `2026-11-16 08:20:30` | `-78.30` | `` | `1` |
| 371 | `2026-11-16 16:20:30` | `2026-11-16 08:20:30` | `-77.60` | `` | `1` |
| 372 | `2026-11-16 16:20:30` | `2026-11-16 08:20:30` | `-77.50` | `` | `1` |
| 373 | `2026-11-16 16:20:30` | `2026-11-16 08:20:30` | `-78.90` | `` | `1` |

</details>

<details>
<summary><b>F1.5</b> [FINAL_KALIBRASI] — 1.50 m — Posisi atas part menghadap ke atas | 16:22:48–16:23:16 WITA | N = 101 | tmean = -78.01 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 16:22:48` | `2026-11-16 08:22:48` | `-78.00` | `` | `1` |
| 2 | `2026-11-16 16:22:48` | `2026-11-16 08:22:48` | `-79.30` | `` | `1` |
| 3 | `2026-11-16 16:22:48` | `2026-11-16 08:22:48` | `-77.50` | `` | `1` |
| 4 | `2026-11-16 16:22:48` | `2026-11-16 08:22:48` | `-78.90` | `` | `1` |
| 5 | `2026-11-16 16:22:48` | `2026-11-16 08:22:48` | `-77.50` | `` | `1` |
| 6 | `2026-11-16 16:22:48` | `2026-11-16 08:22:48` | `-77.70` | `` | `1` |
| 7 | `2026-11-16 16:22:48` | `2026-11-16 08:22:48` | `-77.50` | `` | `1` |
| 8 | `2026-11-16 16:22:49` | `2026-11-16 08:22:49` | `-77.70` | `` | `1` |
| 9 | `2026-11-16 16:22:49` | `2026-11-16 08:22:49` | `-78.10` | `` | `1` |
| 10 | `2026-11-16 16:22:50` | `2026-11-16 08:22:50` | `-78.70` | `` | `1` |
| 11 | `2026-11-16 16:22:50` | `2026-11-16 08:22:50` | `-80.80` | `` | `1` |
| 12 | `2026-11-16 16:22:50` | `2026-11-16 08:22:50` | `-78.40` | `` | `1` |
| 13 | `2026-11-16 16:22:51` | `2026-11-16 08:22:51` | `-77.50` | `` | `1` |
| 14 | `2026-11-16 16:22:52` | `2026-11-16 08:22:52` | `-77.60` | `` | `1` |
| 15 | `2026-11-16 16:22:52` | `2026-11-16 08:22:52` | `-77.40` | `` | `1` |
| 16 | `2026-11-16 16:22:52` | `2026-11-16 08:22:52` | `-78.00` | `` | `1` |
| 17 | `2026-11-16 16:22:53` | `2026-11-16 08:22:53` | `-76.50` | `` | `1` |
| 18 | `2026-11-16 16:22:53` | `2026-11-16 08:22:53` | `-76.60` | `` | `1` |
| 19 | `2026-11-16 16:22:53` | `2026-11-16 08:22:53` | `-77.70` | `` | `1` |
| 20 | `2026-11-16 16:22:53` | `2026-11-16 08:22:53` | `-78.60` | `` | `1` |
| 21 | `2026-11-16 16:22:53` | `2026-11-16 08:22:53` | `-79.10` | `` | `1` |
| 22 | `2026-11-16 16:22:53` | `2026-11-16 08:22:53` | `-78.20` | `` | `1` |
| 23 | `2026-11-16 16:22:53` | `2026-11-16 08:22:53` | `-78.80` | `` | `1` |
| 24 | `2026-11-16 16:22:54` | `2026-11-16 08:22:54` | `-78.80` | `` | `1` |
| 25 | `2026-11-16 16:22:55` | `2026-11-16 08:22:55` | `-79.90` | `` | `1` |
| 26 | `2026-11-16 16:22:55` | `2026-11-16 08:22:55` | `-77.10` | `` | `1` |
| 27 | `2026-11-16 16:22:55` | `2026-11-16 08:22:55` | `-81.10` | `` | `1` |
| 28 | `2026-11-16 16:22:55` | `2026-11-16 08:22:55` | `-76.60` | `` | `1` |
| 29 | `2026-11-16 16:22:56` | `2026-11-16 08:22:56` | `-81.30` | `` | `1` |
| 30 | `2026-11-16 16:22:56` | `2026-11-16 08:22:56` | `-77.60` | `` | `1` |
| 31 | `2026-11-16 16:22:57` | `2026-11-16 08:22:57` | `-78.50` | `` | `1` |
| 32 | `2026-11-16 16:22:57` | `2026-11-16 08:22:57` | `-77.50` | `` | `1` |
| 33 | `2026-11-16 16:22:57` | `2026-11-16 08:22:57` | `-78.70` | `` | `1` |
| 34 | `2026-11-16 16:22:57` | `2026-11-16 08:22:57` | `-77.60` | `` | `1` |
| 35 | `2026-11-16 16:22:58` | `2026-11-16 08:22:58` | `-77.60` | `` | `1` |
| 36 | `2026-11-16 16:22:58` | `2026-11-16 08:22:58` | `-78.10` | `` | `1` |
| 37 | `2026-11-16 16:22:58` | `2026-11-16 08:22:58` | `-78.00` | `` | `1` |
| 38 | `2026-11-16 16:22:58` | `2026-11-16 08:22:58` | `-76.20` | `` | `1` |
| 39 | `2026-11-16 16:22:58` | `2026-11-16 08:22:58` | `-78.30` | `` | `1` |
| 40 | `2026-11-16 16:22:58` | `2026-11-16 08:22:58` | `-78.40` | `` | `1` |
| 41 | `2026-11-16 16:22:59` | `2026-11-16 08:22:59` | `-80.00` | `` | `1` |
| 42 | `2026-11-16 16:22:59` | `2026-11-16 08:22:59` | `-77.60` | `` | `1` |
| 43 | `2026-11-16 16:23:00` | `2026-11-16 08:23:00` | `-78.40` | `` | `1` |
| 44 | `2026-11-16 16:23:00` | `2026-11-16 08:23:00` | `-77.30` | `` | `1` |
| 45 | `2026-11-16 16:23:00` | `2026-11-16 08:23:00` | `-76.70` | `` | `1` |
| 46 | `2026-11-16 16:23:00` | `2026-11-16 08:23:00` | `-78.60` | `` | `1` |
| 47 | `2026-11-16 16:23:00` | `2026-11-16 08:23:00` | `-78.10` | `` | `1` |
| 48 | `2026-11-16 16:23:01` | `2026-11-16 08:23:01` | `-78.30` | `` | `1` |
| 49 | `2026-11-16 16:23:01` | `2026-11-16 08:23:01` | `-81.10` | `` | `1` |
| 50 | `2026-11-16 16:23:02` | `2026-11-16 08:23:02` | `-78.10` | `` | `1` |
| 51 | `2026-11-16 16:23:02` | `2026-11-16 08:23:02` | `-77.80` | `` | `1` |
| 52 | `2026-11-16 16:23:02` | `2026-11-16 08:23:02` | `-78.50` | `` | `1` |
| 53 | `2026-11-16 16:23:03` | `2026-11-16 08:23:03` | `-78.00` | `` | `1` |
| 54 | `2026-11-16 16:23:03` | `2026-11-16 08:23:03` | `-78.80` | `` | `1` |
| 55 | `2026-11-16 16:23:03` | `2026-11-16 08:23:03` | `-77.00` | `` | `1` |
| 56 | `2026-11-16 16:23:03` | `2026-11-16 08:23:03` | `-78.00` | `` | `1` |
| 57 | `2026-11-16 16:23:03` | `2026-11-16 08:23:03` | `-78.40` | `` | `1` |
| 58 | `2026-11-16 16:23:03` | `2026-11-16 08:23:03` | `-77.60` | `` | `1` |
| 59 | `2026-11-16 16:23:04` | `2026-11-16 08:23:04` | `-77.80` | `` | `1` |
| 60 | `2026-11-16 16:23:04` | `2026-11-16 08:23:04` | `-77.40` | `` | `1` |
| 61 | `2026-11-16 16:23:05` | `2026-11-16 08:23:05` | `-77.20` | `` | `1` |
| 62 | `2026-11-16 16:23:05` | `2026-11-16 08:23:05` | `-78.40` | `` | `1` |
| 63 | `2026-11-16 16:23:05` | `2026-11-16 08:23:05` | `-81.30` | `` | `1` |
| 64 | `2026-11-16 16:23:05` | `2026-11-16 08:23:05` | `-77.20` | `` | `1` |
| 65 | `2026-11-16 16:23:06` | `2026-11-16 08:23:06` | `-78.40` | `` | `1` |
| 66 | `2026-11-16 16:23:06` | `2026-11-16 08:23:06` | `-77.40` | `` | `1` |
| 67 | `2026-11-16 16:23:06` | `2026-11-16 08:23:06` | `-78.40` | `` | `1` |
| 68 | `2026-11-16 16:23:07` | `2026-11-16 08:23:07` | `-77.80` | `` | `1` |
| 69 | `2026-11-16 16:23:07` | `2026-11-16 08:23:07` | `-78.10` | `` | `1` |
| 70 | `2026-11-16 16:23:07` | `2026-11-16 08:23:07` | `-78.30` | `` | `1` |
| 71 | `2026-11-16 16:23:08` | `2026-11-16 08:23:08` | `-77.40` | `` | `1` |
| 72 | `2026-11-16 16:23:08` | `2026-11-16 08:23:08` | `-77.60` | `` | `1` |
| 73 | `2026-11-16 16:23:08` | `2026-11-16 08:23:08` | `-78.40` | `` | `1` |
| 74 | `2026-11-16 16:23:08` | `2026-11-16 08:23:08` | `-79.70` | `` | `1` |
| 75 | `2026-11-16 16:23:08` | `2026-11-16 08:23:08` | `-76.40` | `` | `1` |
| 76 | `2026-11-16 16:23:08` | `2026-11-16 08:23:08` | `-77.80` | `` | `1` |
| 77 | `2026-11-16 16:23:08` | `2026-11-16 08:23:08` | `-78.20` | `` | `1` |
| 78 | `2026-11-16 16:23:09` | `2026-11-16 08:23:09` | `-78.90` | `` | `1` |
| 79 | `2026-11-16 16:23:09` | `2026-11-16 08:23:09` | `-77.70` | `` | `1` |
| 80 | `2026-11-16 16:23:10` | `2026-11-16 08:23:10` | `-76.80` | `` | `1` |
| 81 | `2026-11-16 16:23:10` | `2026-11-16 08:23:10` | `-78.30` | `` | `1` |
| 82 | `2026-11-16 16:23:10` | `2026-11-16 08:23:10` | `-76.30` | `` | `1` |
| 83 | `2026-11-16 16:23:10` | `2026-11-16 08:23:10` | `-77.50` | `` | `1` |
| 84 | `2026-11-16 16:23:11` | `2026-11-16 08:23:11` | `-77.50` | `` | `1` |
| 85 | `2026-11-16 16:23:12` | `2026-11-16 08:23:12` | `-78.20` | `` | `1` |
| 86 | `2026-11-16 16:23:12` | `2026-11-16 08:23:12` | `-80.70` | `` | `1` |
| 87 | `2026-11-16 16:23:12` | `2026-11-16 08:23:12` | `-77.80` | `` | `1` |
| 88 | `2026-11-16 16:23:12` | `2026-11-16 08:23:12` | `-78.20` | `` | `1` |
| 89 | `2026-11-16 16:23:13` | `2026-11-16 08:23:13` | `-79.40` | `` | `1` |
| 90 | `2026-11-16 16:23:13` | `2026-11-16 08:23:13` | `-77.20` | `` | `1` |
| 91 | `2026-11-16 16:23:13` | `2026-11-16 08:23:13` | `-77.00` | `` | `1` |
| 92 | `2026-11-16 16:23:13` | `2026-11-16 08:23:13` | `-78.60` | `` | `1` |
| 93 | `2026-11-16 16:23:13` | `2026-11-16 08:23:13` | `-79.60` | `` | `1` |
| 94 | `2026-11-16 16:23:13` | `2026-11-16 08:23:13` | `-78.50` | `` | `1` |
| 95 | `2026-11-16 16:23:14` | `2026-11-16 08:23:14` | `-78.70` | `` | `1` |
| 96 | `2026-11-16 16:23:14` | `2026-11-16 08:23:14` | `-77.60` | `` | `1` |
| 97 | `2026-11-16 16:23:15` | `2026-11-16 08:23:15` | `-81.20` | `` | `1` |
| 98 | `2026-11-16 16:23:15` | `2026-11-16 08:23:15` | `-77.50` | `` | `1` |
| 99 | `2026-11-16 16:23:15` | `2026-11-16 08:23:15` | `-76.20` | `` | `1` |
| 100 | `2026-11-16 16:23:15` | `2026-11-16 08:23:15` | `-78.30` | `` | `1` |
| 101 | `2026-11-16 16:23:16` | `2026-11-16 08:23:16` | `-74.90` | `` | `1` |

</details>

<details>
<summary><b>F2.0</b> [FINAL_KALIBRASI] — 2.00 m — Posisi atas part menghadap ke atas | 16:26:18–16:27:47 WITA | N = 272 | tmean = -78.86 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 16:26:18` | `2026-11-16 08:26:18` | `-78.80` | `` | `1` |
| 2 | `2026-11-16 16:26:18` | `2026-11-16 08:26:18` | `-78.50` | `` | `1` |
| 3 | `2026-11-16 16:26:18` | `2026-11-16 08:26:18` | `-78.70` | `` | `1` |
| 4 | `2026-11-16 16:26:19` | `2026-11-16 08:26:19` | `-75.90` | `` | `1` |
| 5 | `2026-11-16 16:26:19` | `2026-11-16 08:26:19` | `-79.80` | `` | `1` |
| 6 | `2026-11-16 16:26:19` | `2026-11-16 08:26:19` | `-79.00` | `` | `1` |
| 7 | `2026-11-16 16:26:20` | `2026-11-16 08:26:20` | `-79.40` | `` | `1` |
| 8 | `2026-11-16 16:26:20` | `2026-11-16 08:26:20` | `-75.20` | `` | `1` |
| 9 | `2026-11-16 16:26:20` | `2026-11-16 08:26:20` | `-78.40` | `` | `1` |
| 10 | `2026-11-16 16:26:20` | `2026-11-16 08:26:20` | `-76.10` | `` | `1` |
| 11 | `2026-11-16 16:26:21` | `2026-11-16 08:26:21` | `-75.60` | `` | `1` |
| 12 | `2026-11-16 16:26:21` | `2026-11-16 08:26:21` | `-76.70` | `` | `1` |
| 13 | `2026-11-16 16:26:21` | `2026-11-16 08:26:21` | `-76.20` | `` | `1` |
| 14 | `2026-11-16 16:26:21` | `2026-11-16 08:26:21` | `-75.90` | `` | `1` |
| 15 | `2026-11-16 16:26:22` | `2026-11-16 08:26:22` | `-80.10` | `` | `1` |
| 16 | `2026-11-16 16:26:22` | `2026-11-16 08:26:22` | `-79.80` | `` | `1` |
| 17 | `2026-11-16 16:26:23` | `2026-11-16 08:26:23` | `-79.80` | `` | `1` |
| 18 | `2026-11-16 16:26:23` | `2026-11-16 08:26:23` | `-77.60` | `` | `1` |
| 19 | `2026-11-16 16:26:23` | `2026-11-16 08:26:23` | `-77.80` | `` | `1` |
| 20 | `2026-11-16 16:26:24` | `2026-11-16 08:26:24` | `-79.10` | `` | `1` |
| 21 | `2026-11-16 16:26:24` | `2026-11-16 08:26:24` | `-79.80` | `` | `1` |
| 22 | `2026-11-16 16:26:24` | `2026-11-16 08:26:24` | `-79.30` | `` | `1` |
| 23 | `2026-11-16 16:26:24` | `2026-11-16 08:26:24` | `-77.30` | `` | `1` |
| 24 | `2026-11-16 16:26:25` | `2026-11-16 08:26:25` | `-79.00` | `` | `1` |
| 25 | `2026-11-16 16:26:25` | `2026-11-16 08:26:25` | `-80.00` | `` | `1` |
| 26 | `2026-11-16 16:26:26` | `2026-11-16 08:26:26` | `-79.60` | `` | `1` |
| 27 | `2026-11-16 16:26:26` | `2026-11-16 08:26:26` | `-79.80` | `` | `1` |
| 28 | `2026-11-16 16:26:26` | `2026-11-16 08:26:26` | `-81.80` | `` | `1` |
| 29 | `2026-11-16 16:26:27` | `2026-11-16 08:26:27` | `-78.60` | `` | `1` |
| 30 | `2026-11-16 16:26:27` | `2026-11-16 08:26:27` | `-80.10` | `` | `1` |
| 31 | `2026-11-16 16:26:27` | `2026-11-16 08:26:27` | `-78.20` | `` | `1` |
| 32 | `2026-11-16 16:26:27` | `2026-11-16 08:26:27` | `-77.10` | `` | `1` |
| 33 | `2026-11-16 16:26:28` | `2026-11-16 08:26:28` | `-79.50` | `` | `1` |
| 34 | `2026-11-16 16:26:28` | `2026-11-16 08:26:28` | `-78.50` | `` | `1` |
| 35 | `2026-11-16 16:26:29` | `2026-11-16 08:26:29` | `-79.80` | `` | `1` |
| 36 | `2026-11-16 16:26:29` | `2026-11-16 08:26:29` | `-78.60` | `` | `1` |
| 37 | `2026-11-16 16:26:30` | `2026-11-16 08:26:30` | `-77.50` | `` | `1` |
| 38 | `2026-11-16 16:26:30` | `2026-11-16 08:26:30` | `-77.70` | `` | `1` |
| 39 | `2026-11-16 16:26:30` | `2026-11-16 08:26:30` | `-79.20` | `` | `1` |
| 40 | `2026-11-16 16:26:30` | `2026-11-16 08:26:30` | `-78.10` | `` | `1` |
| 41 | `2026-11-16 16:26:30` | `2026-11-16 08:26:30` | `-76.80` | `` | `1` |
| 42 | `2026-11-16 16:26:31` | `2026-11-16 08:26:31` | `-77.60` | `` | `1` |
| 43 | `2026-11-16 16:26:31` | `2026-11-16 08:26:31` | `-80.50` | `` | `1` |
| 44 | `2026-11-16 16:26:31` | `2026-11-16 08:26:31` | `-80.50` | `` | `1` |
| 45 | `2026-11-16 16:26:32` | `2026-11-16 08:26:32` | `-80.30` | `` | `1` |
| 46 | `2026-11-16 16:26:33` | `2026-11-16 08:26:33` | `-79.00` | `` | `1` |
| 47 | `2026-11-16 16:26:33` | `2026-11-16 08:26:33` | `-79.80` | `` | `1` |
| 48 | `2026-11-16 16:26:33` | `2026-11-16 08:26:33` | `-77.50` | `` | `1` |
| 49 | `2026-11-16 16:26:33` | `2026-11-16 08:26:33` | `-79.40` | `` | `1` |
| 50 | `2026-11-16 16:26:33` | `2026-11-16 08:26:33` | `-77.80` | `` | `1` |
| 51 | `2026-11-16 16:26:34` | `2026-11-16 08:26:34` | `-77.50` | `` | `1` |
| 52 | `2026-11-16 16:26:34` | `2026-11-16 08:26:34` | `-79.80` | `` | `1` |
| 53 | `2026-11-16 16:26:35` | `2026-11-16 08:26:35` | `-78.80` | `` | `1` |
| 54 | `2026-11-16 16:26:35` | `2026-11-16 08:26:35` | `-81.00` | `` | `1` |
| 55 | `2026-11-16 16:26:35` | `2026-11-16 08:26:35` | `-79.00` | `` | `1` |
| 56 | `2026-11-16 16:26:36` | `2026-11-16 08:26:36` | `-78.20` | `` | `1` |
| 57 | `2026-11-16 16:26:36` | `2026-11-16 08:26:36` | `-79.40` | `` | `1` |
| 58 | `2026-11-16 16:26:36` | `2026-11-16 08:26:36` | `-79.50` | `` | `1` |
| 59 | `2026-11-16 16:26:37` | `2026-11-16 08:26:37` | `-79.50` | `` | `1` |
| 60 | `2026-11-16 16:26:37` | `2026-11-16 08:26:37` | `-77.20` | `` | `1` |
| 61 | `2026-11-16 16:26:37` | `2026-11-16 08:26:37` | `-77.50` | `` | `1` |
| 62 | `2026-11-16 16:26:37` | `2026-11-16 08:26:37` | `-78.20` | `` | `1` |
| 63 | `2026-11-16 16:26:38` | `2026-11-16 08:26:38` | `-78.00` | `` | `1` |
| 64 | `2026-11-16 16:26:38` | `2026-11-16 08:26:38` | `-78.50` | `` | `1` |
| 65 | `2026-11-16 16:26:39` | `2026-11-16 08:26:39` | `-78.20` | `` | `1` |
| 66 | `2026-11-16 16:26:39` | `2026-11-16 08:26:39` | `-79.50` | `` | `1` |
| 67 | `2026-11-16 16:26:40` | `2026-11-16 08:26:40` | `-79.70` | `` | `1` |
| 68 | `2026-11-16 16:26:40` | `2026-11-16 08:26:40` | `-78.40` | `` | `1` |
| 69 | `2026-11-16 16:26:40` | `2026-11-16 08:26:40` | `-77.60` | `` | `1` |
| 70 | `2026-11-16 16:26:40` | `2026-11-16 08:26:40` | `-80.20` | `` | `1` |
| 71 | `2026-11-16 16:26:40` | `2026-11-16 08:26:40` | `-77.60` | `` | `1` |
| 72 | `2026-11-16 16:26:41` | `2026-11-16 08:26:41` | `-79.80` | `` | `1` |
| 73 | `2026-11-16 16:26:41` | `2026-11-16 08:26:41` | `-80.30` | `` | `1` |
| 74 | `2026-11-16 16:26:42` | `2026-11-16 08:26:42` | `-79.80` | `` | `1` |
| 75 | `2026-11-16 16:26:42` | `2026-11-16 08:26:42` | `-78.40` | `` | `1` |
| 76 | `2026-11-16 16:26:43` | `2026-11-16 08:26:43` | `-77.50` | `` | `1` |
| 77 | `2026-11-16 16:26:43` | `2026-11-16 08:26:43` | `-79.40` | `` | `1` |
| 78 | `2026-11-16 16:26:43` | `2026-11-16 08:26:43` | `-79.00` | `` | `1` |
| 79 | `2026-11-16 16:26:43` | `2026-11-16 08:26:43` | `-79.20` | `` | `1` |
| 80 | `2026-11-16 16:26:44` | `2026-11-16 08:26:44` | `-78.60` | `` | `1` |
| 81 | `2026-11-16 16:26:44` | `2026-11-16 08:26:44` | `-78.10` | `` | `1` |
| 82 | `2026-11-16 16:26:44` | `2026-11-16 08:26:44` | `-79.70` | `` | `1` |
| 83 | `2026-11-16 16:26:45` | `2026-11-16 08:26:45` | `-79.00` | `` | `1` |
| 84 | `2026-11-16 16:26:45` | `2026-11-16 08:26:45` | `-78.80` | `` | `1` |
| 85 | `2026-11-16 16:26:45` | `2026-11-16 08:26:45` | `-78.70` | `` | `1` |
| 86 | `2026-11-16 16:26:45` | `2026-11-16 08:26:45` | `-78.60` | `` | `1` |
| 87 | `2026-11-16 16:26:46` | `2026-11-16 08:26:46` | `-77.60` | `` | `1` |
| 88 | `2026-11-16 16:26:46` | `2026-11-16 08:26:46` | `-80.50` | `` | `1` |
| 89 | `2026-11-16 16:26:47` | `2026-11-16 08:26:47` | `-78.50` | `` | `1` |
| 90 | `2026-11-16 16:26:47` | `2026-11-16 08:26:47` | `-77.10` | `` | `1` |
| 91 | `2026-11-16 16:26:47` | `2026-11-16 08:26:47` | `-77.40` | `` | `1` |
| 92 | `2026-11-16 16:26:47` | `2026-11-16 08:26:47` | `-77.40` | `` | `1` |
| 93 | `2026-11-16 16:26:47` | `2026-11-16 08:26:47` | `-80.60` | `` | `1` |
| 94 | `2026-11-16 16:26:48` | `2026-11-16 08:26:48` | `-79.20` | `` | `1` |
| 95 | `2026-11-16 16:26:48` | `2026-11-16 08:26:48` | `-79.80` | `` | `1` |
| 96 | `2026-11-16 16:26:49` | `2026-11-16 08:26:49` | `-79.60` | `` | `1` |
| 97 | `2026-11-16 16:26:49` | `2026-11-16 08:26:49` | `-80.10` | `` | `1` |
| 98 | `2026-11-16 16:26:50` | `2026-11-16 08:26:50` | `-78.90` | `` | `1` |
| 99 | `2026-11-16 16:26:50` | `2026-11-16 08:26:50` | `-79.80` | `` | `1` |
| 100 | `2026-11-16 16:26:50` | `2026-11-16 08:26:50` | `-80.00` | `` | `1` |
| 101 | `2026-11-16 16:26:50` | `2026-11-16 08:26:50` | `-79.20` | `` | `1` |
| 102 | `2026-11-16 16:26:51` | `2026-11-16 08:26:51` | `-79.80` | `` | `1` |
| 103 | `2026-11-16 16:26:51` | `2026-11-16 08:26:51` | `-79.80` | `` | `1` |
| 104 | `2026-11-16 16:26:51` | `2026-11-16 08:26:51` | `-78.70` | `` | `1` |
| 105 | `2026-11-16 16:26:52` | `2026-11-16 08:26:52` | `-79.30` | `` | `1` |
| 106 | `2026-11-16 16:26:52` | `2026-11-16 08:26:52` | `-78.10` | `` | `1` |
| 107 | `2026-11-16 16:26:53` | `2026-11-16 08:26:53` | `-80.30` | `` | `1` |
| 108 | `2026-11-16 16:26:53` | `2026-11-16 08:26:53` | `-77.10` | `` | `1` |
| 109 | `2026-11-16 16:26:54` | `2026-11-16 08:26:54` | `-77.70` | `` | `1` |
| 110 | `2026-11-16 16:26:54` | `2026-11-16 08:26:54` | `-78.40` | `` | `1` |
| 111 | `2026-11-16 16:26:54` | `2026-11-16 08:26:54` | `-78.70` | `` | `1` |
| 112 | `2026-11-16 16:26:54` | `2026-11-16 08:26:54` | `-80.10` | `` | `1` |
| 113 | `2026-11-16 16:26:54` | `2026-11-16 08:26:54` | `-79.50` | `` | `1` |
| 114 | `2026-11-16 16:26:54` | `2026-11-16 08:26:54` | `-77.60` | `` | `1` |
| 115 | `2026-11-16 16:26:55` | `2026-11-16 08:26:55` | `-78.50` | `` | `1` |
| 116 | `2026-11-16 16:26:55` | `2026-11-16 08:26:55` | `-79.70` | `` | `1` |
| 117 | `2026-11-16 16:26:56` | `2026-11-16 08:26:56` | `-77.60` | `` | `1` |
| 118 | `2026-11-16 16:26:56` | `2026-11-16 08:26:56` | `-80.30` | `` | `1` |
| 119 | `2026-11-16 16:26:57` | `2026-11-16 08:26:57` | `-77.30` | `` | `1` |
| 120 | `2026-11-16 16:26:57` | `2026-11-16 08:26:57` | `-79.00` | `` | `1` |
| 121 | `2026-11-16 16:26:57` | `2026-11-16 08:26:57` | `-77.80` | `` | `1` |
| 122 | `2026-11-16 16:26:57` | `2026-11-16 08:26:57` | `-79.60` | `` | `1` |
| 123 | `2026-11-16 16:26:58` | `2026-11-16 08:26:58` | `-76.80` | `` | `1` |
| 124 | `2026-11-16 16:26:58` | `2026-11-16 08:26:58` | `-78.90` | `` | `1` |
| 125 | `2026-11-16 16:26:58` | `2026-11-16 08:26:58` | `-80.30` | `` | `1` |
| 126 | `2026-11-16 16:26:59` | `2026-11-16 08:26:59` | `-79.00` | `` | `1` |
| 127 | `2026-11-16 16:26:59` | `2026-11-16 08:26:59` | `-81.00` | `` | `1` |
| 128 | `2026-11-16 16:27:00` | `2026-11-16 08:27:00` | `-78.70` | `` | `1` |
| 129 | `2026-11-16 16:27:00` | `2026-11-16 08:27:00` | `-79.20` | `` | `1` |
| 130 | `2026-11-16 16:27:00` | `2026-11-16 08:27:00` | `-77.30` | `` | `1` |
| 131 | `2026-11-16 16:27:01` | `2026-11-16 08:27:01` | `-78.70` | `` | `1` |
| 132 | `2026-11-16 16:27:01` | `2026-11-16 08:27:01` | `-79.00` | `` | `1` |
| 133 | `2026-11-16 16:27:01` | `2026-11-16 08:27:01` | `-78.30` | `` | `1` |
| 134 | `2026-11-16 16:27:01` | `2026-11-16 08:27:01` | `-78.00` | `` | `1` |
| 135 | `2026-11-16 16:27:02` | `2026-11-16 08:27:02` | `-79.10` | `` | `1` |
| 136 | `2026-11-16 16:27:02` | `2026-11-16 08:27:02` | `-78.20` | `` | `1` |
| 137 | `2026-11-16 16:27:03` | `2026-11-16 08:27:03` | `-79.00` | `` | `1` |
| 138 | `2026-11-16 16:27:03` | `2026-11-16 08:27:03` | `-80.60` | `` | `1` |
| 139 | `2026-11-16 16:27:03` | `2026-11-16 08:27:03` | `-78.40` | `` | `1` |
| 140 | `2026-11-16 16:27:04` | `2026-11-16 08:27:04` | `-77.10` | `` | `1` |
| 141 | `2026-11-16 16:27:04` | `2026-11-16 08:27:04` | `-78.00` | `` | `1` |
| 142 | `2026-11-16 16:27:04` | `2026-11-16 08:27:04` | `-78.20` | `` | `1` |
| 143 | `2026-11-16 16:27:04` | `2026-11-16 08:27:04` | `-80.90` | `` | `1` |
| 144 | `2026-11-16 16:27:04` | `2026-11-16 08:27:04` | `-79.20` | `` | `1` |
| 145 | `2026-11-16 16:27:05` | `2026-11-16 08:27:05` | `-77.20` | `` | `1` |
| 146 | `2026-11-16 16:27:05` | `2026-11-16 08:27:05` | `-79.50` | `` | `1` |
| 147 | `2026-11-16 16:27:06` | `2026-11-16 08:27:06` | `-80.10` | `` | `1` |
| 148 | `2026-11-16 16:27:06` | `2026-11-16 08:27:06` | `-79.50` | `` | `1` |
| 149 | `2026-11-16 16:27:07` | `2026-11-16 08:27:07` | `-78.90` | `` | `1` |
| 150 | `2026-11-16 16:27:07` | `2026-11-16 08:27:07` | `-81.20` | `` | `1` |
| 151 | `2026-11-16 16:27:07` | `2026-11-16 08:27:07` | `-78.10` | `` | `1` |
| 152 | `2026-11-16 16:27:08` | `2026-11-16 08:27:08` | `-79.70` | `` | `1` |
| 153 | `2026-11-16 16:27:08` | `2026-11-16 08:27:08` | `-79.40` | `` | `1` |
| 154 | `2026-11-16 16:27:08` | `2026-11-16 08:27:08` | `-76.50` | `` | `1` |
| 155 | `2026-11-16 16:27:08` | `2026-11-16 08:27:08` | `-79.70` | `` | `1` |
| 156 | `2026-11-16 16:27:09` | `2026-11-16 08:27:09` | `-78.20` | `` | `1` |
| 157 | `2026-11-16 16:27:09` | `2026-11-16 08:27:09` | `-79.00` | `` | `1` |
| 158 | `2026-11-16 16:27:10` | `2026-11-16 08:27:10` | `-78.00` | `` | `1` |
| 159 | `2026-11-16 16:27:10` | `2026-11-16 08:27:10` | `-81.10` | `` | `1` |
| 160 | `2026-11-16 16:27:11` | `2026-11-16 08:27:11` | `-79.40` | `` | `1` |
| 161 | `2026-11-16 16:27:11` | `2026-11-16 08:27:11` | `-80.00` | `` | `1` |
| 162 | `2026-11-16 16:27:11` | `2026-11-16 08:27:11` | `-79.40` | `` | `1` |
| 163 | `2026-11-16 16:27:11` | `2026-11-16 08:27:11` | `-77.30` | `` | `1` |
| 164 | `2026-11-16 16:27:11` | `2026-11-16 08:27:11` | `-78.80` | `` | `1` |
| 165 | `2026-11-16 16:27:12` | `2026-11-16 08:27:12` | `-78.50` | `` | `1` |
| 166 | `2026-11-16 16:27:12` | `2026-11-16 08:27:12` | `-79.80` | `` | `1` |
| 167 | `2026-11-16 16:27:13` | `2026-11-16 08:27:13` | `-77.70` | `` | `1` |
| 168 | `2026-11-16 16:27:14` | `2026-11-16 08:27:14` | `-79.30` | `` | `1` |
| 169 | `2026-11-16 16:27:14` | `2026-11-16 08:27:14` | `-79.30` | `` | `1` |
| 170 | `2026-11-16 16:27:14` | `2026-11-16 08:27:14` | `-77.80` | `` | `1` |
| 171 | `2026-11-16 16:27:15` | `2026-11-16 08:27:15` | `-79.50` | `` | `1` |
| 172 | `2026-11-16 16:27:15` | `2026-11-16 08:27:15` | `-77.80` | `` | `1` |
| 173 | `2026-11-16 16:27:16` | `2026-11-16 08:27:16` | `-78.30` | `` | `1` |
| 174 | `2026-11-16 16:27:16` | `2026-11-16 08:27:16` | `-78.90` | `` | `1` |
| 175 | `2026-11-16 16:27:17` | `2026-11-16 08:27:17` | `-80.70` | `` | `1` |
| 176 | `2026-11-16 16:27:17` | `2026-11-16 08:27:17` | `-78.70` | `` | `1` |
| 177 | `2026-11-16 16:27:17` | `2026-11-16 08:27:17` | `-78.70` | `` | `1` |
| 178 | `2026-11-16 16:27:18` | `2026-11-16 08:27:18` | `-77.50` | `` | `1` |
| 179 | `2026-11-16 16:27:18` | `2026-11-16 08:27:18` | `-78.70` | `` | `1` |
| 180 | `2026-11-16 16:27:18` | `2026-11-16 08:27:18` | `-79.90` | `` | `1` |
| 181 | `2026-11-16 16:27:18` | `2026-11-16 08:27:18` | `-78.20` | `` | `1` |
| 182 | `2026-11-16 16:27:19` | `2026-11-16 08:27:19` | `-78.60` | `` | `1` |
| 183 | `2026-11-16 16:27:19` | `2026-11-16 08:27:19` | `-77.80` | `` | `1` |
| 184 | `2026-11-16 16:27:20` | `2026-11-16 08:27:20` | `-77.10` | `` | `1` |
| 185 | `2026-11-16 16:27:20` | `2026-11-16 08:27:20` | `-80.30` | `` | `1` |
| 186 | `2026-11-16 16:27:21` | `2026-11-16 08:27:21` | `-79.80` | `` | `1` |
| 187 | `2026-11-16 16:27:21` | `2026-11-16 08:27:21` | `-78.60` | `` | `1` |
| 188 | `2026-11-16 16:27:21` | `2026-11-16 08:27:21` | `-77.60` | `` | `1` |
| 189 | `2026-11-16 16:27:21` | `2026-11-16 08:27:21` | `-80.70` | `` | `1` |
| 190 | `2026-11-16 16:27:21` | `2026-11-16 08:27:21` | `-77.50` | `` | `1` |
| 191 | `2026-11-16 16:27:21` | `2026-11-16 08:27:21` | `-76.80` | `` | `1` |
| 192 | `2026-11-16 16:27:22` | `2026-11-16 08:27:22` | `-80.10` | `` | `1` |
| 193 | `2026-11-16 16:27:23` | `2026-11-16 08:27:23` | `-79.60` | `` | `1` |
| 194 | `2026-11-16 16:27:23` | `2026-11-16 08:27:23` | `-77.10` | `` | `1` |
| 195 | `2026-11-16 16:27:23` | `2026-11-16 08:27:23` | `-78.70` | `` | `1` |
| 196 | `2026-11-16 16:27:23` | `2026-11-16 08:27:23` | `-80.90` | `` | `1` |
| 197 | `2026-11-16 16:27:23` | `2026-11-16 08:27:23` | `-81.70` | `` | `1` |
| 198 | `2026-11-16 16:27:24` | `2026-11-16 08:27:24` | `-79.20` | `` | `1` |
| 199 | `2026-11-16 16:27:24` | `2026-11-16 08:27:24` | `-80.10` | `` | `1` |
| 200 | `2026-11-16 16:27:24` | `2026-11-16 08:27:24` | `-77.40` | `` | `1` |
| 201 | `2026-11-16 16:27:24` | `2026-11-16 08:27:24` | `-78.50` | `` | `1` |
| 202 | `2026-11-16 16:27:24` | `2026-11-16 08:27:24` | `-79.00` | `` | `1` |
| 203 | `2026-11-16 16:27:25` | `2026-11-16 08:27:25` | `-78.20` | `` | `1` |
| 204 | `2026-11-16 16:27:25` | `2026-11-16 08:27:25` | `-78.70` | `` | `1` |
| 205 | `2026-11-16 16:27:25` | `2026-11-16 08:27:25` | `-78.10` | `` | `1` |
| 206 | `2026-11-16 16:27:25` | `2026-11-16 08:27:25` | `-79.40` | `` | `1` |
| 207 | `2026-11-16 16:27:26` | `2026-11-16 08:27:26` | `-78.70` | `` | `1` |
| 208 | `2026-11-16 16:27:26` | `2026-11-16 08:27:26` | `-77.80` | `` | `1` |
| 209 | `2026-11-16 16:27:27` | `2026-11-16 08:27:27` | `-79.20` | `` | `1` |
| 210 | `2026-11-16 16:27:27` | `2026-11-16 08:27:27` | `-78.90` | `` | `1` |
| 211 | `2026-11-16 16:27:27` | `2026-11-16 08:27:27` | `-79.30` | `` | `1` |
| 212 | `2026-11-16 16:27:27` | `2026-11-16 08:27:27` | `-78.80` | `` | `1` |
| 213 | `2026-11-16 16:27:28` | `2026-11-16 08:27:28` | `-78.00` | `` | `1` |
| 214 | `2026-11-16 16:27:28` | `2026-11-16 08:27:28` | `-80.30` | `` | `1` |
| 215 | `2026-11-16 16:27:28` | `2026-11-16 08:27:28` | `-76.50` | `` | `1` |
| 216 | `2026-11-16 16:27:28` | `2026-11-16 08:27:28` | `-80.10` | `` | `1` |
| 217 | `2026-11-16 16:27:29` | `2026-11-16 08:27:29` | `-79.20` | `` | `1` |
| 218 | `2026-11-16 16:27:29` | `2026-11-16 08:27:29` | `-78.40` | `` | `1` |
| 219 | `2026-11-16 16:27:29` | `2026-11-16 08:27:29` | `-79.10` | `` | `1` |
| 220 | `2026-11-16 16:27:30` | `2026-11-16 08:27:30` | `-77.60` | `` | `1` |
| 221 | `2026-11-16 16:27:30` | `2026-11-16 08:27:30` | `-79.80` | `` | `1` |
| 222 | `2026-11-16 16:27:31` | `2026-11-16 08:27:31` | `-78.50` | `` | `1` |
| 223 | `2026-11-16 16:27:31` | `2026-11-16 08:27:31` | `-78.60` | `` | `1` |
| 224 | `2026-11-16 16:27:31` | `2026-11-16 08:27:31` | `-78.90` | `` | `1` |
| 225 | `2026-11-16 16:27:32` | `2026-11-16 08:27:32` | `-78.90` | `` | `1` |
| 226 | `2026-11-16 16:27:32` | `2026-11-16 08:27:32` | `-78.00` | `` | `1` |
| 227 | `2026-11-16 16:27:32` | `2026-11-16 08:27:32` | `-78.10` | `` | `1` |
| 228 | `2026-11-16 16:27:32` | `2026-11-16 08:27:32` | `-79.00` | `` | `1` |
| 229 | `2026-11-16 16:27:32` | `2026-11-16 08:27:32` | `-79.30` | `` | `1` |
| 230 | `2026-11-16 16:27:33` | `2026-11-16 08:27:33` | `-80.00` | `` | `1` |
| 231 | `2026-11-16 16:27:33` | `2026-11-16 08:27:33` | `-77.00` | `` | `1` |
| 232 | `2026-11-16 16:27:34` | `2026-11-16 08:27:34` | `-80.70` | `` | `1` |
| 233 | `2026-11-16 16:27:34` | `2026-11-16 08:27:34` | `-80.00` | `` | `1` |
| 234 | `2026-11-16 16:27:35` | `2026-11-16 08:27:35` | `-77.70` | `` | `1` |
| 235 | `2026-11-16 16:27:35` | `2026-11-16 08:27:35` | `-80.10` | `` | `1` |
| 236 | `2026-11-16 16:27:35` | `2026-11-16 08:27:35` | `-77.70` | `` | `1` |
| 237 | `2026-11-16 16:27:35` | `2026-11-16 08:27:35` | `-77.70` | `` | `1` |
| 238 | `2026-11-16 16:27:36` | `2026-11-16 08:27:36` | `-79.40` | `` | `1` |
| 239 | `2026-11-16 16:27:36` | `2026-11-16 08:27:36` | `-79.30` | `` | `1` |
| 240 | `2026-11-16 16:27:37` | `2026-11-16 08:27:37` | `-79.90` | `` | `1` |
| 241 | `2026-11-16 16:27:37` | `2026-11-16 08:27:37` | `-77.40` | `` | `1` |
| 242 | `2026-11-16 16:27:38` | `2026-11-16 08:27:38` | `-78.00` | `` | `1` |
| 243 | `2026-11-16 16:27:38` | `2026-11-16 08:27:38` | `-76.70` | `` | `1` |
| 244 | `2026-11-16 16:27:38` | `2026-11-16 08:27:38` | `-81.10` | `` | `1` |
| 245 | `2026-11-16 16:27:39` | `2026-11-16 08:27:39` | `-77.50` | `` | `1` |
| 246 | `2026-11-16 16:27:39` | `2026-11-16 08:27:39` | `-78.60` | `` | `1` |
| 247 | `2026-11-16 16:27:39` | `2026-11-16 08:27:39` | `-80.50` | `` | `1` |
| 248 | `2026-11-16 16:27:39` | `2026-11-16 08:27:39` | `-81.70` | `` | `1` |
| 249 | `2026-11-16 16:27:40` | `2026-11-16 08:27:40` | `-79.20` | `` | `1` |
| 250 | `2026-11-16 16:27:40` | `2026-11-16 08:27:40` | `-80.30` | `` | `1` |
| 251 | `2026-11-16 16:27:40` | `2026-11-16 08:27:40` | `-78.80` | `` | `1` |
| 252 | `2026-11-16 16:27:41` | `2026-11-16 08:27:41` | `-78.80` | `` | `1` |
| 253 | `2026-11-16 16:27:41` | `2026-11-16 08:27:41` | `-77.50` | `` | `1` |
| 254 | `2026-11-16 16:27:42` | `2026-11-16 08:27:42` | `-79.70` | `` | `1` |
| 255 | `2026-11-16 16:27:42` | `2026-11-16 08:27:42` | `-79.10` | `` | `1` |
| 256 | `2026-11-16 16:27:42` | `2026-11-16 08:27:42` | `-76.70` | `` | `1` |
| 257 | `2026-11-16 16:27:42` | `2026-11-16 08:27:42` | `-79.60` | `` | `1` |
| 258 | `2026-11-16 16:27:43` | `2026-11-16 08:27:43` | `-79.00` | `` | `1` |
| 259 | `2026-11-16 16:27:43` | `2026-11-16 08:27:43` | `-79.50` | `` | `1` |
| 260 | `2026-11-16 16:27:43` | `2026-11-16 08:27:43` | `-79.00` | `` | `1` |
| 261 | `2026-11-16 16:27:44` | `2026-11-16 08:27:44` | `-78.60` | `` | `1` |
| 262 | `2026-11-16 16:27:44` | `2026-11-16 08:27:44` | `-79.10` | `` | `1` |
| 263 | `2026-11-16 16:27:45` | `2026-11-16 08:27:45` | `-78.30` | `` | `1` |
| 264 | `2026-11-16 16:27:45` | `2026-11-16 08:27:45` | `-77.10` | `` | `1` |
| 265 | `2026-11-16 16:27:45` | `2026-11-16 08:27:45` | `-79.10` | `` | `1` |
| 266 | `2026-11-16 16:27:46` | `2026-11-16 08:27:46` | `-80.20` | `` | `1` |
| 267 | `2026-11-16 16:27:46` | `2026-11-16 08:27:46` | `-79.50` | `` | `1` |
| 268 | `2026-11-16 16:27:46` | `2026-11-16 08:27:46` | `-78.30` | `` | `1` |
| 269 | `2026-11-16 16:27:46` | `2026-11-16 08:27:46` | `-80.00` | `` | `1` |
| 270 | `2026-11-16 16:27:47` | `2026-11-16 08:27:47` | `-78.50` | `` | `1` |
| 271 | `2026-11-16 16:27:47` | `2026-11-16 08:27:47` | `-80.60` | `` | `1` |
| 272 | `2026-11-16 16:27:47` | `2026-11-16 08:27:47` | `-79.00` | `` | `1` |

</details>

<details>
<summary><b>F2.5</b> [FINAL_KALIBRASI] — 2.50 m — Posisi atas part menghadap ke atas | 16:29:32–16:31:16 WITA | N = 103 | tmean = -77.85 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 16:29:32` | `2026-11-16 08:29:32` | `-80.50` | `` | `1` |
| 2 | `2026-11-16 16:29:37` | `2026-11-16 08:29:37` | `-81.70` | `` | `1` |
| 3 | `2026-11-16 16:29:38` | `2026-11-16 08:29:38` | `-79.40` | `` | `1` |
| 4 | `2026-11-16 16:29:39` | `2026-11-16 08:29:39` | `-78.30` | `` | `1` |
| 5 | `2026-11-16 16:29:40` | `2026-11-16 08:29:40` | `-76.00` | `` | `1` |
| 6 | `2026-11-16 16:29:40` | `2026-11-16 08:29:40` | `-77.70` | `` | `1` |
| 7 | `2026-11-16 16:29:41` | `2026-11-16 08:29:41` | `-80.60` | `` | `1` |
| 8 | `2026-11-16 16:29:43` | `2026-11-16 08:29:43` | `-77.00` | `` | `1` |
| 9 | `2026-11-16 16:29:44` | `2026-11-16 08:29:44` | `-76.30` | `` | `1` |
| 10 | `2026-11-16 16:29:44` | `2026-11-16 08:29:44` | `-78.10` | `` | `1` |
| 11 | `2026-11-16 16:29:47` | `2026-11-16 08:29:47` | `-79.70` | `` | `1` |
| 12 | `2026-11-16 16:29:48` | `2026-11-16 08:29:48` | `-77.80` | `` | `1` |
| 13 | `2026-11-16 16:29:48` | `2026-11-16 08:29:48` | `-77.30` | `` | `1` |
| 14 | `2026-11-16 16:29:48` | `2026-11-16 08:29:48` | `-77.70` | `` | `1` |
| 15 | `2026-11-16 16:29:50` | `2026-11-16 08:29:50` | `-79.80` | `` | `1` |
| 16 | `2026-11-16 16:29:52` | `2026-11-16 08:29:52` | `-77.60` | `` | `1` |
| 17 | `2026-11-16 16:29:52` | `2026-11-16 08:29:52` | `-78.50` | `` | `1` |
| 18 | `2026-11-16 16:29:52` | `2026-11-16 08:29:52` | `-76.20` | `` | `1` |
| 19 | `2026-11-16 16:29:54` | `2026-11-16 08:29:54` | `-78.90` | `` | `1` |
| 20 | `2026-11-16 16:29:56` | `2026-11-16 08:29:56` | `-76.80` | `` | `1` |
| 21 | `2026-11-16 16:29:56` | `2026-11-16 08:29:56` | `-76.60` | `` | `1` |
| 22 | `2026-11-16 16:29:57` | `2026-11-16 08:29:57` | `-76.80` | `` | `1` |
| 23 | `2026-11-16 16:29:58` | `2026-11-16 08:29:58` | `-78.50` | `` | `1` |
| 24 | `2026-11-16 16:30:00` | `2026-11-16 08:30:00` | `-76.90` | `` | `1` |
| 25 | `2026-11-16 16:30:00` | `2026-11-16 08:30:00` | `-76.40` | `` | `1` |
| 26 | `2026-11-16 16:30:01` | `2026-11-16 08:30:01` | `-78.50` | `` | `1` |
| 27 | `2026-11-16 16:30:02` | `2026-11-16 08:30:02` | `-80.70` | `` | `1` |
| 28 | `2026-11-16 16:30:04` | `2026-11-16 08:30:04` | `-78.20` | `` | `1` |
| 29 | `2026-11-16 16:30:05` | `2026-11-16 08:30:05` | `-77.70` | `` | `1` |
| 30 | `2026-11-16 16:30:05` | `2026-11-16 08:30:05` | `-76.80` | `` | `1` |
| 31 | `2026-11-16 16:30:07` | `2026-11-16 08:30:07` | `-81.80` | `` | `1` |
| 32 | `2026-11-16 16:30:09` | `2026-11-16 08:30:09` | `-77.40` | `` | `1` |
| 33 | `2026-11-16 16:30:09` | `2026-11-16 08:30:09` | `-78.40` | `` | `1` |
| 34 | `2026-11-16 16:30:09` | `2026-11-16 08:30:09` | `-75.90` | `` | `1` |
| 35 | `2026-11-16 16:30:11` | `2026-11-16 08:30:11` | `-76.30` | `` | `1` |
| 36 | `2026-11-16 16:30:13` | `2026-11-16 08:30:13` | `-76.70` | `` | `1` |
| 37 | `2026-11-16 16:30:13` | `2026-11-16 08:30:13` | `-76.80` | `` | `1` |
| 38 | `2026-11-16 16:30:13` | `2026-11-16 08:30:13` | `-76.80` | `` | `1` |
| 39 | `2026-11-16 16:30:15` | `2026-11-16 08:30:15` | `-80.10` | `` | `1` |
| 40 | `2026-11-16 16:30:17` | `2026-11-16 08:30:17` | `-77.70` | `` | `1` |
| 41 | `2026-11-16 16:30:17` | `2026-11-16 08:30:17` | `-79.00` | `` | `1` |
| 42 | `2026-11-16 16:30:18` | `2026-11-16 08:30:18` | `-76.90` | `` | `1` |
| 43 | `2026-11-16 16:30:19` | `2026-11-16 08:30:19` | `-80.70` | `` | `1` |
| 44 | `2026-11-16 16:30:19` | `2026-11-16 08:30:19` | `-81.00` | `` | `1` |
| 45 | `2026-11-16 16:30:20` | `2026-11-16 08:30:20` | `-81.60` | `` | `1` |
| 46 | `2026-11-16 16:30:21` | `2026-11-16 08:30:21` | `-76.50` | `` | `1` |
| 47 | `2026-11-16 16:30:22` | `2026-11-16 08:30:22` | `-74.40` | `` | `1` |
| 48 | `2026-11-16 16:30:22` | `2026-11-16 08:30:22` | `-77.40` | `` | `1` |
| 49 | `2026-11-16 16:30:23` | `2026-11-16 08:30:23` | `-78.70` | `` | `1` |
| 50 | `2026-11-16 16:30:25` | `2026-11-16 08:30:25` | `-78.40` | `` | `1` |
| 51 | `2026-11-16 16:30:26` | `2026-11-16 08:30:26` | `-76.50` | `` | `1` |
| 52 | `2026-11-16 16:30:26` | `2026-11-16 08:30:26` | `-77.10` | `` | `1` |
| 53 | `2026-11-16 16:30:28` | `2026-11-16 08:30:28` | `-78.50` | `` | `1` |
| 54 | `2026-11-16 16:30:28` | `2026-11-16 08:30:28` | `-81.30` | `` | `1` |
| 55 | `2026-11-16 16:30:29` | `2026-11-16 08:30:29` | `-78.50` | `` | `1` |
| 56 | `2026-11-16 16:30:30` | `2026-11-16 08:30:30` | `-76.80` | `` | `1` |
| 57 | `2026-11-16 16:30:30` | `2026-11-16 08:30:30` | `-77.10` | `` | `1` |
| 58 | `2026-11-16 16:30:30` | `2026-11-16 08:30:30` | `-77.50` | `` | `1` |
| 59 | `2026-11-16 16:30:32` | `2026-11-16 08:30:32` | `-79.40` | `` | `1` |
| 60 | `2026-11-16 16:30:34` | `2026-11-16 08:30:34` | `-76.60` | `` | `1` |
| 61 | `2026-11-16 16:30:34` | `2026-11-16 08:30:34` | `-77.70` | `` | `1` |
| 62 | `2026-11-16 16:30:35` | `2026-11-16 08:30:35` | `-77.50` | `` | `1` |
| 63 | `2026-11-16 16:30:36` | `2026-11-16 08:30:36` | `-78.60` | `` | `1` |
| 64 | `2026-11-16 16:30:36` | `2026-11-16 08:30:36` | `-81.50` | `` | `1` |
| 65 | `2026-11-16 16:30:37` | `2026-11-16 08:30:37` | `-78.60` | `` | `1` |
| 66 | `2026-11-16 16:30:38` | `2026-11-16 08:30:38` | `-78.90` | `` | `1` |
| 67 | `2026-11-16 16:30:39` | `2026-11-16 08:30:39` | `-76.20` | `` | `1` |
| 68 | `2026-11-16 16:30:39` | `2026-11-16 08:30:39` | `-77.50` | `` | `1` |
| 69 | `2026-11-16 16:30:40` | `2026-11-16 08:30:40` | `-79.90` | `` | `1` |
| 70 | `2026-11-16 16:30:42` | `2026-11-16 08:30:42` | `-78.20` | `` | `1` |
| 71 | `2026-11-16 16:30:43` | `2026-11-16 08:30:43` | `-77.20` | `` | `1` |
| 72 | `2026-11-16 16:30:43` | `2026-11-16 08:30:43` | `-77.00` | `` | `1` |
| 73 | `2026-11-16 16:30:45` | `2026-11-16 08:30:45` | `-78.70` | `` | `1` |
| 74 | `2026-11-16 16:30:47` | `2026-11-16 08:30:47` | `-78.70` | `` | `1` |
| 75 | `2026-11-16 16:30:47` | `2026-11-16 08:30:47` | `-77.00` | `` | `1` |
| 76 | `2026-11-16 16:30:47` | `2026-11-16 08:30:47` | `-77.00` | `` | `1` |
| 77 | `2026-11-16 16:30:49` | `2026-11-16 08:30:49` | `-81.30` | `` | `1` |
| 78 | `2026-11-16 16:30:51` | `2026-11-16 08:30:51` | `-76.30` | `` | `1` |
| 79 | `2026-11-16 16:30:51` | `2026-11-16 08:30:51` | `-75.90` | `` | `1` |
| 80 | `2026-11-16 16:30:51` | `2026-11-16 08:30:51` | `-79.40` | `` | `1` |
| 81 | `2026-11-16 16:30:53` | `2026-11-16 08:30:53` | `-78.10` | `` | `1` |
| 82 | `2026-11-16 16:30:55` | `2026-11-16 08:30:55` | `-76.30` | `` | `1` |
| 83 | `2026-11-16 16:30:55` | `2026-11-16 08:30:55` | `-75.80` | `` | `1` |
| 84 | `2026-11-16 16:30:56` | `2026-11-16 08:30:56` | `-76.40` | `` | `1` |
| 85 | `2026-11-16 16:30:57` | `2026-11-16 08:30:57` | `-78.10` | `` | `1` |
| 86 | `2026-11-16 16:30:58` | `2026-11-16 08:30:58` | `-80.10` | `` | `1` |
| 87 | `2026-11-16 16:30:59` | `2026-11-16 08:30:59` | `-79.00` | `` | `1` |
| 88 | `2026-11-16 16:31:00` | `2026-11-16 08:31:00` | `-77.00` | `` | `1` |
| 89 | `2026-11-16 16:31:00` | `2026-11-16 08:31:00` | `-76.50` | `` | `1` |
| 90 | `2026-11-16 16:31:02` | `2026-11-16 08:31:02` | `-80.30` | `` | `1` |
| 91 | `2026-11-16 16:31:04` | `2026-11-16 08:31:04` | `-79.30` | `` | `1` |
| 92 | `2026-11-16 16:31:04` | `2026-11-16 08:31:04` | `-76.10` | `` | `1` |
| 93 | `2026-11-16 16:31:04` | `2026-11-16 08:31:04` | `-77.80` | `` | `1` |
| 94 | `2026-11-16 16:31:06` | `2026-11-16 08:31:06` | `-79.00` | `` | `1` |
| 95 | `2026-11-16 16:31:08` | `2026-11-16 08:31:08` | `-77.10` | `` | `1` |
| 96 | `2026-11-16 16:31:08` | `2026-11-16 08:31:08` | `-79.20` | `` | `1` |
| 97 | `2026-11-16 16:31:09` | `2026-11-16 08:31:09` | `-76.90` | `` | `1` |
| 98 | `2026-11-16 16:31:10` | `2026-11-16 08:31:10` | `-80.50` | `` | `1` |
| 99 | `2026-11-16 16:31:12` | `2026-11-16 08:31:12` | `-76.50` | `` | `1` |
| 100 | `2026-11-16 16:31:12` | `2026-11-16 08:31:12` | `-77.30` | `` | `1` |
| 101 | `2026-11-16 16:31:13` | `2026-11-16 08:31:13` | `-78.00` | `` | `1` |
| 102 | `2026-11-16 16:31:14` | `2026-11-16 08:31:14` | `-78.50` | `` | `1` |
| 103 | `2026-11-16 16:31:16` | `2026-11-16 08:31:16` | `-78.50` | `` | `1` |

</details>

<details>
<summary><b>F3.0_OUTAGE</b> [TIDAK_DIGUNAKAN] — 3.00 m (pra-pemulihan) — Fase URA4 putus daya & drain outbox | 16:37:00–16:51:19 WITA | N = 464 | tmean = -78.97 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 16:37:08` | `2026-11-16 08:37:08` | `-77.70` | `` | `1` |
| 2 | `2026-11-16 16:37:08` | `2026-11-16 08:37:08` | `-77.30` | `` | `1` |
| 3 | `2026-11-16 16:37:08` | `2026-11-16 08:37:08` | `-78.30` | `` | `1` |
| 4 | `2026-11-16 16:37:09` | `2026-11-16 08:37:09` | `-78.10` | `` | `1` |
| 5 | `2026-11-16 16:37:15` | `2026-11-16 08:37:15` | `-77.50` | `` | `1` |
| 6 | `2026-11-16 16:37:18` | `2026-11-16 08:37:18` | `-77.70` | `` | `1` |
| 7 | `2026-11-16 16:37:20` | `2026-11-16 08:37:20` | `-79.80` | `` | `1` |
| 8 | `2026-11-16 16:37:23` | `2026-11-16 08:37:23` | `-76.50` | `` | `1` |
| 9 | `2026-11-16 16:37:26` | `2026-11-16 08:37:26` | `-75.60` | `` | `1` |
| 10 | `2026-11-16 16:37:29` | `2026-11-16 08:37:29` | `-77.60` | `` | `1` |
| 11 | `2026-11-16 16:37:32` | `2026-11-16 08:37:32` | `-78.70` | `` | `1` |
| 12 | `2026-11-16 16:37:34` | `2026-11-16 08:37:34` | `-76.90` | `` | `1` |
| 13 | `2026-11-16 16:37:40` | `2026-11-16 08:37:40` | `-78.50` | `` | `1` |
| 14 | `2026-11-16 16:37:42` | `2026-11-16 08:37:42` | `-78.30` | `` | `1` |
| 15 | `2026-11-16 16:37:51` | `2026-11-16 08:37:51` | `-81.30` | `` | `1` |
| 16 | `2026-11-16 16:37:56` | `2026-11-16 08:37:56` | `-80.30` | `` | `1` |
| 17 | `2026-11-16 16:38:12` | `2026-11-16 08:38:12` | `-79.40` | `` | `1` |
| 18 | `2026-11-16 16:38:15` | `2026-11-16 08:38:15` | `-81.50` | `` | `1` |
| 19 | `2026-11-16 16:38:18` | `2026-11-16 08:38:18` | `-77.80` | `` | `1` |
| 20 | `2026-11-16 16:38:21` | `2026-11-16 08:38:21` | `-78.20` | `` | `1` |
| 21 | `2026-11-16 16:38:23` | `2026-11-16 08:38:23` | `-81.20` | `` | `1` |
| 22 | `2026-11-16 16:38:26` | `2026-11-16 08:38:26` | `-81.10` | `` | `1` |
| 23 | `2026-11-16 16:38:29` | `2026-11-16 08:38:29` | `-81.10` | `` | `1` |
| 24 | `2026-11-16 16:38:32` | `2026-11-16 08:38:32` | `-80.30` | `` | `1` |
| 25 | `2026-11-16 16:38:35` | `2026-11-16 08:38:35` | `-81.50` | `` | `1` |
| 26 | `2026-11-16 16:38:38` | `2026-11-16 08:38:38` | `-81.70` | `` | `1` |
| 27 | `2026-11-16 16:38:40` | `2026-11-16 08:38:40` | `-80.10` | `` | `1` |
| 28 | `2026-11-16 16:38:45` | `2026-11-16 08:38:45` | `-82.20` | `` | `1` |
| 29 | `2026-11-16 16:38:49` | `2026-11-16 08:38:49` | `-77.20` | `` | `1` |
| 30 | `2026-11-16 16:38:52` | `2026-11-16 08:38:52` | `-81.30` | `` | `1` |
| 31 | `2026-11-16 16:38:52` | `2026-11-16 08:38:52` | `-79.80` | `` | `1` |
| 32 | `2026-11-16 16:38:52` | `2026-11-16 08:38:52` | `-77.50` | `` | `1` |
| 33 | `2026-11-16 16:38:53` | `2026-11-16 08:38:53` | `-81.50` | `` | `1` |
| 34 | `2026-11-16 16:38:53` | `2026-11-16 08:38:53` | `-76.30` | `` | `1` |
| 35 | `2026-11-16 16:38:53` | `2026-11-16 08:38:53` | `-79.00` | `` | `1` |
| 36 | `2026-11-16 16:38:54` | `2026-11-16 08:38:54` | `-78.10` | `` | `1` |
| 37 | `2026-11-16 16:38:56` | `2026-11-16 08:38:56` | `-78.80` | `` | `1` |
| 38 | `2026-11-16 16:38:56` | `2026-11-16 08:38:56` | `-78.60` | `` | `1` |
| 39 | `2026-11-16 16:38:57` | `2026-11-16 08:38:57` | `-80.10` | `` | `1` |
| 40 | `2026-11-16 16:38:59` | `2026-11-16 08:38:59` | `-77.10` | `` | `1` |
| 41 | `2026-11-16 16:38:59` | `2026-11-16 08:38:59` | `-81.30` | `` | `1` |
| 42 | `2026-11-16 16:39:02` | `2026-11-16 08:39:02` | `-81.90` | `` | `1` |
| 43 | `2026-11-16 16:39:02` | `2026-11-16 08:39:02` | `-76.30` | `` | `1` |
| 44 | `2026-11-16 16:39:03` | `2026-11-16 08:39:03` | `-80.10` | `` | `1` |
| 45 | `2026-11-16 16:39:03` | `2026-11-16 08:39:03` | `-77.60` | `` | `1` |
| 46 | `2026-11-16 16:39:05` | `2026-11-16 08:39:05` | `-80.70` | `` | `1` |
| 47 | `2026-11-16 16:39:06` | `2026-11-16 08:39:06` | `-76.30` | `` | `1` |
| 48 | `2026-11-16 16:39:06` | `2026-11-16 08:39:06` | `-81.20` | `` | `1` |
| 49 | `2026-11-16 16:39:08` | `2026-11-16 08:39:08` | `-80.30` | `` | `1` |
| 50 | `2026-11-16 16:39:08` | `2026-11-16 08:39:08` | `-81.00` | `` | `1` |
| 51 | `2026-11-16 16:39:08` | `2026-11-16 08:39:08` | `-77.80` | `` | `1` |
| 52 | `2026-11-16 16:39:11` | `2026-11-16 08:39:11` | `-79.20` | `` | `1` |
| 53 | `2026-11-16 16:39:15` | `2026-11-16 08:39:15` | `-77.30` | `` | `1` |
| 54 | `2026-11-16 16:39:17` | `2026-11-16 08:39:17` | `-80.90` | `` | `1` |
| 55 | `2026-11-16 16:39:20` | `2026-11-16 08:39:20` | `-79.00` | `` | `1` |
| 56 | `2026-11-16 16:39:21` | `2026-11-16 08:39:21` | `-80.70` | `` | `1` |
| 57 | `2026-11-16 16:39:24` | `2026-11-16 08:39:24` | `-80.20` | `` | `1` |
| 58 | `2026-11-16 16:39:24` | `2026-11-16 08:39:24` | `-80.10` | `` | `1` |
| 59 | `2026-11-16 16:39:24` | `2026-11-16 08:39:24` | `-76.80` | `` | `1` |
| 60 | `2026-11-16 16:39:25` | `2026-11-16 08:39:25` | `-75.60` | `` | `1` |
| 61 | `2026-11-16 16:39:25` | `2026-11-16 08:39:25` | `-79.00` | `` | `1` |
| 62 | `2026-11-16 16:39:26` | `2026-11-16 08:39:26` | `-78.90` | `` | `1` |
| 63 | `2026-11-16 16:39:27` | `2026-11-16 08:39:27` | `-75.30` | `` | `1` |
| 64 | `2026-11-16 16:39:27` | `2026-11-16 08:39:27` | `-80.90` | `` | `1` |
| 65 | `2026-11-16 16:39:28` | `2026-11-16 08:39:28` | `-74.90` | `` | `1` |
| 66 | `2026-11-16 16:39:30` | `2026-11-16 08:39:30` | `-79.80` | `` | `1` |
| 67 | `2026-11-16 16:39:30` | `2026-11-16 08:39:30` | `-76.10` | `` | `1` |
| 68 | `2026-11-16 16:39:31` | `2026-11-16 08:39:31` | `-78.90` | `` | `1` |
| 69 | `2026-11-16 16:39:32` | `2026-11-16 08:39:32` | `-79.80` | `` | `1` |
| 70 | `2026-11-16 16:39:32` | `2026-11-16 08:39:32` | `-80.50` | `` | `1` |
| 71 | `2026-11-16 16:39:32` | `2026-11-16 08:39:32` | `-78.80` | `` | `1` |
| 72 | `2026-11-16 16:39:34` | `2026-11-16 08:39:34` | `-75.70` | `` | `1` |
| 73 | `2026-11-16 16:39:34` | `2026-11-16 08:39:34` | `-80.10` | `` | `1` |
| 74 | `2026-11-16 16:39:35` | `2026-11-16 08:39:35` | `-78.60` | `` | `1` |
| 75 | `2026-11-16 16:39:36` | `2026-11-16 08:39:36` | `-78.60` | `` | `1` |
| 76 | `2026-11-16 16:39:37` | `2026-11-16 08:39:37` | `-79.50` | `` | `1` |
| 77 | `2026-11-16 16:39:38` | `2026-11-16 08:39:38` | `-78.60` | `` | `1` |
| 78 | `2026-11-16 16:39:41` | `2026-11-16 08:39:41` | `-80.50` | `` | `1` |
| 79 | `2026-11-16 16:39:42` | `2026-11-16 08:39:42` | `-79.20` | `` | `1` |
| 80 | `2026-11-16 16:39:43` | `2026-11-16 08:39:43` | `-77.20` | `` | `1` |
| 81 | `2026-11-16 16:39:44` | `2026-11-16 08:39:44` | `-77.30` | `` | `1` |
| 82 | `2026-11-16 16:39:44` | `2026-11-16 08:39:44` | `-77.10` | `` | `1` |
| 83 | `2026-11-16 16:39:47` | `2026-11-16 08:39:47` | `-78.60` | `` | `1` |
| 84 | `2026-11-16 16:39:48` | `2026-11-16 08:39:48` | `-77.10` | `` | `1` |
| 85 | `2026-11-16 16:39:48` | `2026-11-16 08:39:48` | `-79.20` | `` | `1` |
| 86 | `2026-11-16 16:39:49` | `2026-11-16 08:39:49` | `-77.20` | `` | `1` |
| 87 | `2026-11-16 16:39:50` | `2026-11-16 08:39:50` | `-76.80` | `` | `1` |
| 88 | `2026-11-16 16:39:51` | `2026-11-16 08:39:51` | `-79.70` | `` | `1` |
| 89 | `2026-11-16 16:39:52` | `2026-11-16 08:39:52` | `-77.40` | `` | `1` |
| 90 | `2026-11-16 16:39:52` | `2026-11-16 08:39:52` | `-80.10` | `` | `1` |
| 91 | `2026-11-16 16:39:53` | `2026-11-16 08:39:53` | `-79.30` | `` | `1` |
| 92 | `2026-11-16 16:39:54` | `2026-11-16 08:39:54` | `-79.30` | `` | `1` |
| 93 | `2026-11-16 16:39:54` | `2026-11-16 08:39:54` | `-76.80` | `` | `1` |
| 94 | `2026-11-16 16:39:55` | `2026-11-16 08:39:55` | `-78.00` | `` | `1` |
| 95 | `2026-11-16 16:39:59` | `2026-11-16 08:39:59` | `-79.70` | `` | `1` |
| 96 | `2026-11-16 16:40:00` | `2026-11-16 08:40:00` | `-78.10` | `` | `1` |
| 97 | `2026-11-16 16:40:00` | `2026-11-16 08:40:00` | `-78.10` | `` | `1` |
| 98 | `2026-11-16 16:40:00` | `2026-11-16 08:40:00` | `-79.20` | `` | `1` |
| 99 | `2026-11-16 16:40:03` | `2026-11-16 08:40:03` | `-78.70` | `` | `1` |
| 100 | `2026-11-16 16:40:03` | `2026-11-16 08:40:03` | `-76.70` | `` | `1` |
| 101 | `2026-11-16 16:40:03` | `2026-11-16 08:40:03` | `-76.20` | `` | `1` |
| 102 | `2026-11-16 16:40:03` | `2026-11-16 08:40:03` | `-80.50` | `` | `1` |
| 103 | `2026-11-16 16:40:03` | `2026-11-16 08:40:03` | `-79.20` | `` | `1` |
| 104 | `2026-11-16 16:40:04` | `2026-11-16 08:40:04` | `-81.90` | `` | `1` |
| 105 | `2026-11-16 16:40:06` | `2026-11-16 08:40:06` | `-78.30` | `` | `1` |
| 106 | `2026-11-16 16:40:06` | `2026-11-16 08:40:06` | `-79.40` | `` | `1` |
| 107 | `2026-11-16 16:40:06` | `2026-11-16 08:40:06` | `-79.90` | `` | `1` |
| 108 | `2026-11-16 16:40:07` | `2026-11-16 08:40:07` | `-78.30` | `` | `1` |
| 109 | `2026-11-16 16:40:09` | `2026-11-16 08:40:09` | `-79.40` | `` | `1` |
| 110 | `2026-11-16 16:40:13` | `2026-11-16 08:40:13` | `-77.70` | `` | `1` |
| 111 | `2026-11-16 16:40:15` | `2026-11-16 08:40:15` | `-78.40` | `` | `1` |
| 112 | `2026-11-16 16:40:16` | `2026-11-16 08:40:16` | `-76.90` | `` | `1` |
| 113 | `2026-11-16 16:40:16` | `2026-11-16 08:40:16` | `-77.60` | `` | `1` |
| 114 | `2026-11-16 16:40:17` | `2026-11-16 08:40:17` | `-80.00` | `` | `1` |
| 115 | `2026-11-16 16:40:17` | `2026-11-16 08:40:17` | `-78.70` | `` | `1` |
| 116 | `2026-11-16 16:40:18` | `2026-11-16 08:40:18` | `-79.20` | `` | `1` |
| 117 | `2026-11-16 16:40:18` | `2026-11-16 08:40:18` | `-80.60` | `` | `1` |
| 118 | `2026-11-16 16:40:19` | `2026-11-16 08:40:19` | `-78.70` | `` | `1` |
| 119 | `2026-11-16 16:40:22` | `2026-11-16 08:40:22` | `-77.40` | `` | `1` |
| 120 | `2026-11-16 16:40:23` | `2026-11-16 08:40:23` | `-78.80` | `` | `1` |
| 121 | `2026-11-16 16:40:25` | `2026-11-16 08:40:25` | `-79.60` | `` | `1` |
| 122 | `2026-11-16 16:40:25` | `2026-11-16 08:40:25` | `-79.50` | `` | `1` |
| 123 | `2026-11-16 16:40:26` | `2026-11-16 08:40:26` | `-81.10` | `` | `1` |
| 124 | `2026-11-16 16:40:28` | `2026-11-16 08:40:28` | `-79.30` | `` | `1` |
| 125 | `2026-11-16 16:40:29` | `2026-11-16 08:40:29` | `-78.90` | `` | `1` |
| 126 | `2026-11-16 16:40:29` | `2026-11-16 08:40:29` | `-80.20` | `` | `1` |
| 127 | `2026-11-16 16:40:30` | `2026-11-16 08:40:30` | `-78.50` | `` | `1` |
| 128 | `2026-11-16 16:40:32` | `2026-11-16 08:40:32` | `-79.60` | `` | `1` |
| 129 | `2026-11-16 16:40:32` | `2026-11-16 08:40:32` | `-76.80` | `` | `1` |
| 130 | `2026-11-16 16:40:33` | `2026-11-16 08:40:33` | `-81.10` | `` | `1` |
| 131 | `2026-11-16 16:40:34` | `2026-11-16 08:40:34` | `-78.90` | `` | `1` |
| 132 | `2026-11-16 16:40:35` | `2026-11-16 08:40:35` | `-75.30` | `` | `1` |
| 133 | `2026-11-16 16:40:36` | `2026-11-16 08:40:36` | `-79.80` | `` | `1` |
| 134 | `2026-11-16 16:40:38` | `2026-11-16 08:40:38` | `-76.80` | `` | `1` |
| 135 | `2026-11-16 16:40:39` | `2026-11-16 08:40:39` | `-78.10` | `` | `1` |
| 136 | `2026-11-16 16:40:42` | `2026-11-16 08:40:42` | `-81.10` | `` | `1` |
| 137 | `2026-11-16 16:40:42` | `2026-11-16 08:40:42` | `-80.90` | `` | `1` |
| 138 | `2026-11-16 16:40:44` | `2026-11-16 08:40:44` | `-82.30` | `` | `1` |
| 139 | `2026-11-16 16:40:45` | `2026-11-16 08:40:45` | `-77.50` | `` | `1` |
| 140 | `2026-11-16 16:40:45` | `2026-11-16 08:40:45` | `-78.10` | `` | `1` |
| 141 | `2026-11-16 16:40:47` | `2026-11-16 08:40:47` | `-79.10` | `` | `1` |
| 142 | `2026-11-16 16:40:48` | `2026-11-16 08:40:48` | `-79.30` | `` | `1` |
| 143 | `2026-11-16 16:40:51` | `2026-11-16 08:40:51` | `-78.00` | `` | `1` |
| 144 | `2026-11-16 16:40:53` | `2026-11-16 08:40:53` | `-81.00` | `` | `1` |
| 145 | `2026-11-16 16:40:55` | `2026-11-16 08:40:55` | `-79.50` | `` | `1` |
| 146 | `2026-11-16 16:40:56` | `2026-11-16 08:40:56` | `-77.50` | `` | `1` |
| 147 | `2026-11-16 16:40:57` | `2026-11-16 08:40:57` | `-78.00` | `` | `1` |
| 148 | `2026-11-16 16:40:58` | `2026-11-16 08:40:58` | `-78.70` | `` | `1` |
| 149 | `2026-11-16 16:41:01` | `2026-11-16 08:41:01` | `-79.90` | `` | `1` |
| 150 | `2026-11-16 16:41:04` | `2026-11-16 08:41:04` | `-79.00` | `` | `1` |
| 151 | `2026-11-16 16:41:07` | `2026-11-16 08:41:07` | `-80.30` | `` | `1` |
| 152 | `2026-11-16 16:41:10` | `2026-11-16 08:41:10` | `-79.40` | `` | `1` |
| 153 | `2026-11-16 16:41:10` | `2026-11-16 08:41:10` | `-78.30` | `` | `1` |
| 154 | `2026-11-16 16:41:11` | `2026-11-16 08:41:11` | `-81.70` | `` | `1` |
| 155 | `2026-11-16 16:41:14` | `2026-11-16 08:41:14` | `-78.50` | `` | `1` |
| 156 | `2026-11-16 16:41:17` | `2026-11-16 08:41:17` | `-75.50` | `` | `1` |
| 157 | `2026-11-16 16:41:17` | `2026-11-16 08:41:17` | `-80.70` | `` | `1` |
| 158 | `2026-11-16 16:41:20` | `2026-11-16 08:41:20` | `-76.50` | `` | `1` |
| 159 | `2026-11-16 16:41:21` | `2026-11-16 08:41:21` | `-79.40` | `` | `1` |
| 160 | `2026-11-16 16:41:22` | `2026-11-16 08:41:22` | `-80.10` | `` | `1` |
| 161 | `2026-11-16 16:41:22` | `2026-11-16 08:41:22` | `-81.50` | `` | `1` |
| 162 | `2026-11-16 16:41:23` | `2026-11-16 08:41:23` | `-79.60` | `` | `1` |
| 163 | `2026-11-16 16:41:23` | `2026-11-16 08:41:23` | `-80.90` | `` | `1` |
| 164 | `2026-11-16 16:41:23` | `2026-11-16 08:41:23` | `-79.20` | `` | `1` |
| 165 | `2026-11-16 16:41:24` | `2026-11-16 08:41:24` | `-78.30` | `` | `1` |
| 166 | `2026-11-16 16:41:26` | `2026-11-16 08:41:26` | `-79.90` | `` | `1` |
| 167 | `2026-11-16 16:41:27` | `2026-11-16 08:41:27` | `-79.00` | `` | `1` |
| 168 | `2026-11-16 16:41:27` | `2026-11-16 08:41:27` | `-78.40` | `` | `1` |
| 169 | `2026-11-16 16:41:27` | `2026-11-16 08:41:27` | `-76.00` | `` | `1` |
| 170 | `2026-11-16 16:41:29` | `2026-11-16 08:41:29` | `-78.10` | `` | `1` |
| 171 | `2026-11-16 16:41:30` | `2026-11-16 08:41:30` | `-79.90` | `` | `1` |
| 172 | `2026-11-16 16:41:30` | `2026-11-16 08:41:30` | `-80.30` | `` | `1` |
| 173 | `2026-11-16 16:41:31` | `2026-11-16 08:41:31` | `-79.90` | `` | `1` |
| 174 | `2026-11-16 16:41:31` | `2026-11-16 08:41:31` | `-79.10` | `` | `1` |
| 175 | `2026-11-16 16:41:34` | `2026-11-16 08:41:34` | `-80.90` | `` | `1` |
| 176 | `2026-11-16 16:41:37` | `2026-11-16 08:41:37` | `-78.40` | `` | `1` |
| 177 | `2026-11-16 16:41:38` | `2026-11-16 08:41:38` | `-78.90` | `` | `1` |
| 178 | `2026-11-16 16:41:38` | `2026-11-16 08:41:38` | `-78.40` | `` | `1` |
| 179 | `2026-11-16 16:41:39` | `2026-11-16 08:41:39` | `-79.60` | `` | `1` |
| 180 | `2026-11-16 16:41:40` | `2026-11-16 08:41:40` | `-81.80` | `` | `1` |
| 181 | `2026-11-16 16:41:41` | `2026-11-16 08:41:41` | `-77.10` | `` | `1` |
| 182 | `2026-11-16 16:41:42` | `2026-11-16 08:41:42` | `-81.50` | `` | `1` |
| 183 | `2026-11-16 16:41:44` | `2026-11-16 08:41:44` | `-78.50` | `` | `1` |
| 184 | `2026-11-16 16:41:44` | `2026-11-16 08:41:44` | `-79.50` | `` | `1` |
| 185 | `2026-11-16 16:41:47` | `2026-11-16 08:41:47` | `-79.80` | `` | `1` |
| 186 | `2026-11-16 16:41:47` | `2026-11-16 08:41:47` | `-76.80` | `` | `1` |
| 187 | `2026-11-16 16:41:50` | `2026-11-16 08:41:50` | `-81.80` | `` | `1` |
| 188 | `2026-11-16 16:41:51` | `2026-11-16 08:41:51` | `-78.90` | `` | `1` |
| 189 | `2026-11-16 16:41:51` | `2026-11-16 08:41:51` | `-79.40` | `` | `1` |
| 190 | `2026-11-16 16:41:53` | `2026-11-16 08:41:53` | `-78.60` | `` | `1` |
| 191 | `2026-11-16 16:41:57` | `2026-11-16 08:41:57` | `-77.60` | `` | `1` |
| 192 | `2026-11-16 16:42:02` | `2026-11-16 08:42:02` | `-81.70` | `` | `1` |
| 193 | `2026-11-16 16:42:03` | `2026-11-16 08:42:03` | `-77.50` | `` | `1` |
| 194 | `2026-11-16 16:42:03` | `2026-11-16 08:42:03` | `-79.20` | `` | `1` |
| 195 | `2026-11-16 16:42:03` | `2026-11-16 08:42:03` | `-79.10` | `` | `1` |
| 196 | `2026-11-16 16:42:06` | `2026-11-16 08:42:06` | `-78.10` | `` | `1` |
| 197 | `2026-11-16 16:42:07` | `2026-11-16 08:42:07` | `-76.90` | `` | `1` |
| 198 | `2026-11-16 16:42:09` | `2026-11-16 08:42:09` | `-76.80` | `` | `1` |
| 199 | `2026-11-16 16:42:11` | `2026-11-16 08:42:11` | `-79.70` | `` | `1` |
| 200 | `2026-11-16 16:42:12` | `2026-11-16 08:42:12` | `-78.40` | `` | `1` |
| 201 | `2026-11-16 16:42:13` | `2026-11-16 08:42:13` | `-80.60` | `` | `1` |
| 202 | `2026-11-16 16:42:16` | `2026-11-16 08:42:16` | `-78.40` | `` | `1` |
| 203 | `2026-11-16 16:42:18` | `2026-11-16 08:42:18` | `-79.30` | `` | `1` |
| 204 | `2026-11-16 16:42:19` | `2026-11-16 08:42:19` | `-78.60` | `` | `1` |
| 205 | `2026-11-16 16:42:19` | `2026-11-16 08:42:19` | `-81.30` | `` | `1` |
| 206 | `2026-11-16 16:42:22` | `2026-11-16 08:42:22` | `-77.60` | `` | `1` |
| 207 | `2026-11-16 16:42:23` | `2026-11-16 08:42:23` | `-76.20` | `` | `1` |
| 208 | `2026-11-16 16:42:28` | `2026-11-16 08:42:28` | `-78.60` | `` | `1` |
| 209 | `2026-11-16 16:42:29` | `2026-11-16 08:42:29` | `-78.10` | `` | `1` |
| 210 | `2026-11-16 16:42:31` | `2026-11-16 08:42:31` | `-76.90` | `` | `1` |
| 211 | `2026-11-16 16:42:32` | `2026-11-16 08:42:32` | `-78.60` | `` | `1` |
| 212 | `2026-11-16 16:42:35` | `2026-11-16 08:42:35` | `-78.00` | `` | `1` |
| 213 | `2026-11-16 16:42:35` | `2026-11-16 08:42:35` | `-78.30` | `` | `1` |
| 214 | `2026-11-16 16:42:35` | `2026-11-16 08:42:35` | `-80.70` | `` | `1` |
| 215 | `2026-11-16 16:42:36` | `2026-11-16 08:42:36` | `-80.20` | `` | `1` |
| 216 | `2026-11-16 16:42:38` | `2026-11-16 08:42:38` | `-79.20` | `` | `1` |
| 217 | `2026-11-16 16:42:38` | `2026-11-16 08:42:38` | `-80.10` | `` | `1` |
| 218 | `2026-11-16 16:42:41` | `2026-11-16 08:42:41` | `-77.40` | `` | `1` |
| 219 | `2026-11-16 16:42:42` | `2026-11-16 08:42:42` | `-77.70` | `` | `1` |
| 220 | `2026-11-16 16:42:44` | `2026-11-16 08:42:44` | `-79.80` | `` | `1` |
| 221 | `2026-11-16 16:42:48` | `2026-11-16 08:42:48` | `-79.40` | `` | `1` |
| 222 | `2026-11-16 16:42:50` | `2026-11-16 08:42:50` | `-80.00` | `` | `1` |
| 223 | `2026-11-16 16:42:51` | `2026-11-16 08:42:51` | `-80.60` | `` | `1` |
| 224 | `2026-11-16 16:42:51` | `2026-11-16 08:42:51` | `-79.70` | `` | `1` |
| 225 | `2026-11-16 16:42:51` | `2026-11-16 08:42:51` | `-78.30` | `` | `1` |
| 226 | `2026-11-16 16:42:52` | `2026-11-16 08:42:52` | `-78.00` | `` | `1` |
| 227 | `2026-11-16 16:42:55` | `2026-11-16 08:42:55` | `-80.00` | `` | `1` |
| 228 | `2026-11-16 16:42:57` | `2026-11-16 08:42:57` | `-81.10` | `` | `1` |
| 229 | `2026-11-16 16:42:57` | `2026-11-16 08:42:57` | `-78.70` | `` | `1` |
| 230 | `2026-11-16 16:42:58` | `2026-11-16 08:42:58` | `-78.70` | `` | `1` |
| 231 | `2026-11-16 16:43:01` | `2026-11-16 08:43:01` | `-80.50` | `` | `1` |
| 232 | `2026-11-16 16:43:03` | `2026-11-16 08:43:03` | `-78.70` | `` | `1` |
| 233 | `2026-11-16 16:43:07` | `2026-11-16 08:43:07` | `-81.40` | `` | `1` |
| 234 | `2026-11-16 16:43:08` | `2026-11-16 08:43:08` | `-77.50` | `` | `1` |
| 235 | `2026-11-16 16:43:10` | `2026-11-16 08:43:10` | `-80.60` | `` | `1` |
| 236 | `2026-11-16 16:43:10` | `2026-11-16 08:43:10` | `-80.00` | `` | `1` |
| 237 | `2026-11-16 16:43:11` | `2026-11-16 08:43:11` | `-78.10` | `` | `1` |
| 238 | `2026-11-16 16:43:13` | `2026-11-16 08:43:13` | `-81.00` | `` | `1` |
| 239 | `2026-11-16 16:43:14` | `2026-11-16 08:43:14` | `-78.90` | `` | `1` |
| 240 | `2026-11-16 16:43:16` | `2026-11-16 08:43:16` | `-76.90` | `` | `1` |
| 241 | `2026-11-16 16:43:19` | `2026-11-16 08:43:19` | `-79.30` | `` | `1` |
| 242 | `2026-11-16 16:43:20` | `2026-11-16 08:43:20` | `-79.70` | `` | `1` |
| 243 | `2026-11-16 16:43:22` | `2026-11-16 08:43:22` | `-76.50` | `` | `1` |
| 244 | `2026-11-16 16:43:23` | `2026-11-16 08:43:23` | `-78.30` | `` | `1` |
| 245 | `2026-11-16 16:43:23` | `2026-11-16 08:43:23` | `-79.80` | `` | `1` |
| 246 | `2026-11-16 16:43:25` | `2026-11-16 08:43:25` | `-78.00` | `` | `1` |
| 247 | `2026-11-16 16:43:26` | `2026-11-16 08:43:26` | `-79.40` | `` | `1` |
| 248 | `2026-11-16 16:43:26` | `2026-11-16 08:43:26` | `-77.40` | `` | `1` |
| 249 | `2026-11-16 16:43:28` | `2026-11-16 08:43:28` | `-78.30` | `` | `1` |
| 250 | `2026-11-16 16:43:29` | `2026-11-16 08:43:29` | `-81.30` | `` | `1` |
| 251 | `2026-11-16 16:43:29` | `2026-11-16 08:43:29` | `-79.80` | `` | `1` |
| 252 | `2026-11-16 16:43:32` | `2026-11-16 08:43:32` | `-81.30` | `` | `1` |
| 253 | `2026-11-16 16:43:33` | `2026-11-16 08:43:33` | `-79.00` | `` | `1` |
| 254 | `2026-11-16 16:43:34` | `2026-11-16 08:43:34` | `-78.60` | `` | `1` |
| 255 | `2026-11-16 16:43:35` | `2026-11-16 08:43:35` | `-79.20` | `` | `1` |
| 256 | `2026-11-16 16:43:36` | `2026-11-16 08:43:36` | `-76.80` | `` | `1` |
| 257 | `2026-11-16 16:43:37` | `2026-11-16 08:43:37` | `-78.30` | `` | `1` |
| 258 | `2026-11-16 16:43:38` | `2026-11-16 08:43:38` | `-80.30` | `` | `1` |
| 259 | `2026-11-16 16:43:39` | `2026-11-16 08:43:39` | `-77.60` | `` | `1` |
| 260 | `2026-11-16 16:43:41` | `2026-11-16 08:43:41` | `-78.80` | `` | `1` |
| 261 | `2026-11-16 16:43:41` | `2026-11-16 08:43:41` | `-78.40` | `` | `1` |
| 262 | `2026-11-16 16:43:42` | `2026-11-16 08:43:42` | `-77.60` | `` | `1` |
| 263 | `2026-11-16 16:43:44` | `2026-11-16 08:43:44` | `-79.70` | `` | `1` |
| 264 | `2026-11-16 16:43:45` | `2026-11-16 08:43:45` | `-79.40` | `` | `1` |
| 265 | `2026-11-16 16:43:47` | `2026-11-16 08:43:47` | `-79.00` | `` | `1` |
| 266 | `2026-11-16 16:43:48` | `2026-11-16 08:43:48` | `-79.70` | `` | `1` |
| 267 | `2026-11-16 16:43:48` | `2026-11-16 08:43:48` | `-79.30` | `` | `1` |
| 268 | `2026-11-16 16:43:48` | `2026-11-16 08:43:48` | `-83.10` | `` | `1` |
| 269 | `2026-11-16 16:43:49` | `2026-11-16 08:43:49` | `-77.00` | `` | `1` |
| 270 | `2026-11-16 16:43:51` | `2026-11-16 08:43:51` | `-78.60` | `` | `1` |
| 271 | `2026-11-16 16:43:51` | `2026-11-16 08:43:51` | `-80.60` | `` | `1` |
| 272 | `2026-11-16 16:43:52` | `2026-11-16 08:43:52` | `-80.50` | `` | `1` |
| 273 | `2026-11-16 16:43:54` | `2026-11-16 08:43:54` | `-78.40` | `` | `1` |
| 274 | `2026-11-16 16:43:54` | `2026-11-16 08:43:54` | `-80.20` | `` | `1` |
| 275 | `2026-11-16 16:43:55` | `2026-11-16 08:43:55` | `-82.80` | `` | `1` |
| 276 | `2026-11-16 16:44:01` | `2026-11-16 08:44:01` | `-80.60` | `` | `1` |
| 277 | `2026-11-16 16:44:02` | `2026-11-16 08:44:02` | `-80.90` | `` | `1` |
| 278 | `2026-11-16 16:44:04` | `2026-11-16 08:44:04` | `-80.30` | `` | `1` |
| 279 | `2026-11-16 16:44:04` | `2026-11-16 08:44:04` | `-79.40` | `` | `1` |
| 280 | `2026-11-16 16:44:04` | `2026-11-16 08:44:04` | `-78.70` | `` | `1` |
| 281 | `2026-11-16 16:44:05` | `2026-11-16 08:44:05` | `-79.90` | `` | `1` |
| 282 | `2026-11-16 16:44:06` | `2026-11-16 08:44:06` | `-79.80` | `` | `1` |
| 283 | `2026-11-16 16:44:07` | `2026-11-16 08:44:07` | `-81.10` | `` | `1` |
| 284 | `2026-11-16 16:44:07` | `2026-11-16 08:44:07` | `-67.20` | `` | `1` |
| 285 | `2026-11-16 16:44:10` | `2026-11-16 08:44:10` | `-79.50` | `` | `1` |
| 286 | `2026-11-16 16:44:13` | `2026-11-16 08:44:13` | `-78.40` | `` | `1` |
| 287 | `2026-11-16 16:44:16` | `2026-11-16 08:44:16` | `-78.50` | `` | `1` |
| 288 | `2026-11-16 16:44:17` | `2026-11-16 08:44:17` | `-78.50` | `` | `1` |
| 289 | `2026-11-16 16:44:19` | `2026-11-16 08:44:19` | `-80.80` | `` | `1` |
| 290 | `2026-11-16 16:44:21` | `2026-11-16 08:44:21` | `-82.40` | `` | `1` |
| 291 | `2026-11-16 16:44:23` | `2026-11-16 08:44:23` | `-78.90` | `` | `1` |
| 292 | `2026-11-16 16:44:29` | `2026-11-16 08:44:29` | `-77.70` | `` | `1` |
| 293 | `2026-11-16 16:44:32` | `2026-11-16 08:44:32` | `-78.40` | `` | `1` |
| 294 | `2026-11-16 16:44:34` | `2026-11-16 08:44:34` | `-79.80` | `` | `1` |
| 295 | `2026-11-16 16:44:35` | `2026-11-16 08:44:35` | `-76.50` | `` | `1` |
| 296 | `2026-11-16 16:44:38` | `2026-11-16 08:44:38` | `-78.90` | `` | `1` |
| 297 | `2026-11-16 16:44:47` | `2026-11-16 08:44:47` | `-78.90` | `` | `1` |
| 298 | `2026-11-16 16:44:47` | `2026-11-16 08:44:47` | `-78.10` | `` | `1` |
| 299 | `2026-11-16 16:44:47` | `2026-11-16 08:44:47` | `-78.90` | `` | `1` |
| 300 | `2026-11-16 16:44:51` | `2026-11-16 08:44:51` | `-78.50` | `` | `1` |
| 301 | `2026-11-16 16:44:54` | `2026-11-16 08:44:54` | `-78.40` | `` | `1` |
| 302 | `2026-11-16 16:44:54` | `2026-11-16 08:44:54` | `-80.30` | `` | `1` |
| 303 | `2026-11-16 16:44:55` | `2026-11-16 08:44:55` | `-79.80` | `` | `1` |
| 304 | `2026-11-16 16:44:57` | `2026-11-16 08:44:57` | `-80.10` | `` | `1` |
| 305 | `2026-11-16 16:45:00` | `2026-11-16 08:45:00` | `-76.90` | `` | `1` |
| 306 | `2026-11-16 16:45:03` | `2026-11-16 08:45:03` | `-78.10` | `` | `1` |
| 307 | `2026-11-16 16:45:05` | `2026-11-16 08:45:05` | `-80.50` | `` | `1` |
| 308 | `2026-11-16 16:45:06` | `2026-11-16 08:45:06` | `-80.50` | `` | `1` |
| 309 | `2026-11-16 16:45:06` | `2026-11-16 08:45:06` | `-76.40` | `` | `1` |
| 310 | `2026-11-16 16:45:09` | `2026-11-16 08:45:09` | `-76.50` | `` | `1` |
| 311 | `2026-11-16 16:45:12` | `2026-11-16 08:45:12` | `-80.70` | `` | `1` |
| 312 | `2026-11-16 16:45:15` | `2026-11-16 08:45:15` | `-79.30` | `` | `1` |
| 313 | `2026-11-16 16:45:18` | `2026-11-16 08:45:18` | `-80.30` | `` | `1` |
| 314 | `2026-11-16 16:45:19` | `2026-11-16 08:45:19` | `-79.40` | `` | `1` |
| 315 | `2026-11-16 16:45:22` | `2026-11-16 08:45:22` | `-79.50` | `` | `1` |
| 316 | `2026-11-16 16:45:24` | `2026-11-16 08:45:24` | `-77.30` | `` | `1` |
| 317 | `2026-11-16 16:45:25` | `2026-11-16 08:45:25` | `-81.50` | `` | `1` |
| 318 | `2026-11-16 16:45:26` | `2026-11-16 08:45:26` | `-80.80` | `` | `1` |
| 319 | `2026-11-16 16:45:27` | `2026-11-16 08:45:27` | `-81.20` | `` | `1` |
| 320 | `2026-11-16 16:45:34` | `2026-11-16 08:45:34` | `-78.40` | `` | `1` |
| 321 | `2026-11-16 16:45:40` | `2026-11-16 08:45:40` | `-78.60` | `` | `1` |
| 322 | `2026-11-16 16:45:43` | `2026-11-16 08:45:43` | `-78.50` | `` | `1` |
| 323 | `2026-11-16 16:45:46` | `2026-11-16 08:45:46` | `-80.60` | `` | `1` |
| 324 | `2026-11-16 16:45:47` | `2026-11-16 08:45:47` | `-78.90` | `` | `1` |
| 325 | `2026-11-16 16:45:52` | `2026-11-16 08:45:52` | `-79.80` | `` | `1` |
| 326 | `2026-11-16 16:45:52` | `2026-11-16 08:45:52` | `-79.20` | `` | `1` |
| 327 | `2026-11-16 16:46:01` | `2026-11-16 08:46:01` | `-79.40` | `` | `1` |
| 328 | `2026-11-16 16:46:04` | `2026-11-16 08:46:04` | `-79.90` | `` | `1` |
| 329 | `2026-11-16 16:46:07` | `2026-11-16 08:46:07` | `-77.50` | `` | `1` |
| 330 | `2026-11-16 16:46:09` | `2026-11-16 08:46:09` | `-77.70` | `` | `1` |
| 331 | `2026-11-16 16:46:16` | `2026-11-16 08:46:16` | `-78.30` | `` | `1` |
| 332 | `2026-11-16 16:46:19` | `2026-11-16 08:46:19` | `-79.50` | `` | `1` |
| 333 | `2026-11-16 16:46:22` | `2026-11-16 08:46:22` | `-78.40` | `` | `1` |
| 334 | `2026-11-16 16:46:26` | `2026-11-16 08:46:26` | `-78.20` | `` | `1` |
| 335 | `2026-11-16 16:46:29` | `2026-11-16 08:46:29` | `-78.50` | `` | `1` |
| 336 | `2026-11-16 16:46:35` | `2026-11-16 08:46:35` | `-79.80` | `` | `1` |
| 337 | `2026-11-16 16:46:35` | `2026-11-16 08:46:35` | `-80.10` | `` | `1` |
| 338 | `2026-11-16 16:46:38` | `2026-11-16 08:46:38` | `-78.60` | `` | `1` |
| 339 | `2026-11-16 16:46:41` | `2026-11-16 08:46:41` | `-78.00` | `` | `1` |
| 340 | `2026-11-16 16:46:44` | `2026-11-16 08:46:44` | `-80.50` | `` | `1` |
| 341 | `2026-11-16 16:46:46` | `2026-11-16 08:46:46` | `-80.90` | `` | `1` |
| 342 | `2026-11-16 16:46:47` | `2026-11-16 08:46:47` | `-79.70` | `` | `1` |
| 343 | `2026-11-16 16:46:48` | `2026-11-16 08:46:48` | `-81.40` | `` | `1` |
| 344 | `2026-11-16 16:46:51` | `2026-11-16 08:46:51` | `-81.90` | `` | `1` |
| 345 | `2026-11-16 16:46:54` | `2026-11-16 08:46:54` | `-78.60` | `` | `1` |
| 346 | `2026-11-16 16:46:57` | `2026-11-16 08:46:57` | `-79.80` | `` | `1` |
| 347 | `2026-11-16 16:47:00` | `2026-11-16 08:47:00` | `-77.60` | `` | `1` |
| 348 | `2026-11-16 16:47:05` | `2026-11-16 08:47:05` | `-79.00` | `` | `1` |
| 349 | `2026-11-16 16:47:06` | `2026-11-16 08:47:06` | `-78.50` | `` | `1` |
| 350 | `2026-11-16 16:47:07` | `2026-11-16 08:47:07` | `-81.30` | `` | `1` |
| 351 | `2026-11-16 16:47:07` | `2026-11-16 08:47:07` | `-78.80` | `` | `1` |
| 352 | `2026-11-16 16:47:10` | `2026-11-16 08:47:10` | `-76.40` | `` | `1` |
| 353 | `2026-11-16 16:47:13` | `2026-11-16 08:47:13` | `-76.70` | `` | `1` |
| 354 | `2026-11-16 16:47:16` | `2026-11-16 08:47:16` | `-78.60` | `` | `1` |
| 355 | `2026-11-16 16:47:19` | `2026-11-16 08:47:19` | `-76.60` | `` | `1` |
| 356 | `2026-11-16 16:47:23` | `2026-11-16 08:47:23` | `-78.50` | `` | `1` |
| 357 | `2026-11-16 16:47:26` | `2026-11-16 08:47:26` | `-77.50` | `` | `1` |
| 358 | `2026-11-16 16:47:29` | `2026-11-16 08:47:29` | `-77.00` | `` | `1` |
| 359 | `2026-11-16 16:47:32` | `2026-11-16 08:47:32` | `-78.90` | `` | `1` |
| 360 | `2026-11-16 16:47:34` | `2026-11-16 08:47:34` | `-84.50` | `` | `1` |
| 361 | `2026-11-16 16:47:37` | `2026-11-16 08:47:37` | `-80.50` | `` | `1` |
| 362 | `2026-11-16 16:47:38` | `2026-11-16 08:47:38` | `-78.40` | `` | `1` |
| 363 | `2026-11-16 16:47:41` | `2026-11-16 08:47:41` | `-77.30` | `` | `1` |
| 364 | `2026-11-16 16:47:43` | `2026-11-16 08:47:43` | `-78.10` | `` | `1` |
| 365 | `2026-11-16 16:47:44` | `2026-11-16 08:47:44` | `-77.60` | `` | `1` |
| 366 | `2026-11-16 16:47:45` | `2026-11-16 08:47:45` | `-80.20` | `` | `1` |
| 367 | `2026-11-16 16:47:46` | `2026-11-16 08:47:46` | `-79.00` | `` | `1` |
| 368 | `2026-11-16 16:47:46` | `2026-11-16 08:47:46` | `-83.80` | `` | `1` |
| 369 | `2026-11-16 16:47:48` | `2026-11-16 08:47:48` | `-76.70` | `` | `1` |
| 370 | `2026-11-16 16:47:51` | `2026-11-16 08:47:51` | `-78.40` | `` | `1` |
| 371 | `2026-11-16 16:47:54` | `2026-11-16 08:47:54` | `-77.20` | `` | `1` |
| 372 | `2026-11-16 16:48:01` | `2026-11-16 08:48:01` | `-78.30` | `` | `1` |
| 373 | `2026-11-16 16:48:02` | `2026-11-16 08:48:02` | `-77.60` | `` | `1` |
| 374 | `2026-11-16 16:48:04` | `2026-11-16 08:48:04` | `-79.30` | `` | `1` |
| 375 | `2026-11-16 16:48:05` | `2026-11-16 08:48:05` | `-79.30` | `` | `1` |
| 376 | `2026-11-16 16:48:08` | `2026-11-16 08:48:08` | `-78.70` | `` | `1` |
| 377 | `2026-11-16 16:48:11` | `2026-11-16 08:48:11` | `-80.60` | `` | `1` |
| 378 | `2026-11-16 16:48:14` | `2026-11-16 08:48:14` | `-81.60` | `` | `1` |
| 379 | `2026-11-16 16:48:17` | `2026-11-16 08:48:17` | `-76.80` | `` | `1` |
| 380 | `2026-11-16 16:48:20` | `2026-11-16 08:48:20` | `-81.30` | `` | `1` |
| 381 | `2026-11-16 16:48:20` | `2026-11-16 08:48:20` | `-79.20` | `` | `1` |
| 382 | `2026-11-16 16:48:24` | `2026-11-16 08:48:24` | `-78.40` | `` | `1` |
| 383 | `2026-11-16 16:48:27` | `2026-11-16 08:48:27` | `-79.30` | `` | `1` |
| 384 | `2026-11-16 16:48:33` | `2026-11-16 08:48:33` | `-80.60` | `` | `1` |
| 385 | `2026-11-16 16:48:34` | `2026-11-16 08:48:34` | `-78.40` | `` | `1` |
| 386 | `2026-11-16 16:48:36` | `2026-11-16 08:48:36` | `-79.50` | `` | `1` |
| 387 | `2026-11-16 16:48:36` | `2026-11-16 08:48:36` | `-79.30` | `` | `1` |
| 388 | `2026-11-16 16:48:42` | `2026-11-16 08:48:42` | `-78.50` | `` | `1` |
| 389 | `2026-11-16 16:48:43` | `2026-11-16 08:48:43` | `-81.50` | `` | `1` |
| 390 | `2026-11-16 16:48:44` | `2026-11-16 08:48:44` | `-80.80` | `` | `1` |
| 391 | `2026-11-16 16:48:46` | `2026-11-16 08:48:46` | `-76.90` | `` | `1` |
| 392 | `2026-11-16 16:48:49` | `2026-11-16 08:48:49` | `-78.10` | `` | `1` |
| 393 | `2026-11-16 16:48:52` | `2026-11-16 08:48:52` | `-79.00` | `` | `1` |
| 394 | `2026-11-16 16:48:52` | `2026-11-16 08:48:52` | `-77.00` | `` | `1` |
| 395 | `2026-11-16 16:48:53` | `2026-11-16 08:48:53` | `-76.70` | `` | `1` |
| 396 | `2026-11-16 16:48:55` | `2026-11-16 08:48:55` | `-79.20` | `` | `1` |
| 397 | `2026-11-16 16:48:58` | `2026-11-16 08:48:58` | `-79.20` | `` | `1` |
| 398 | `2026-11-16 16:48:58` | `2026-11-16 08:48:58` | `-79.60` | `` | `1` |
| 399 | `2026-11-16 16:49:01` | `2026-11-16 08:49:01` | `-78.60` | `` | `1` |
| 400 | `2026-11-16 16:49:01` | `2026-11-16 08:49:01` | `-80.90` | `` | `1` |
| 401 | `2026-11-16 16:49:02` | `2026-11-16 08:49:02` | `-79.50` | `` | `1` |
| 402 | `2026-11-16 16:49:05` | `2026-11-16 08:49:05` | `-78.30` | `` | `1` |
| 403 | `2026-11-16 16:49:08` | `2026-11-16 08:49:08` | `-79.70` | `` | `1` |
| 404 | `2026-11-16 16:49:08` | `2026-11-16 08:49:08` | `-80.50` | `` | `1` |
| 405 | `2026-11-16 16:49:11` | `2026-11-16 08:49:11` | `-80.30` | `` | `1` |
| 406 | `2026-11-16 16:49:14` | `2026-11-16 08:49:14` | `-78.20` | `` | `1` |
| 407 | `2026-11-16 16:49:15` | `2026-11-16 08:49:15` | `-77.10` | `` | `1` |
| 408 | `2026-11-16 16:49:17` | `2026-11-16 08:49:17` | `-81.20` | `` | `1` |
| 409 | `2026-11-16 16:49:18` | `2026-11-16 08:49:18` | `-77.50` | `` | `1` |
| 410 | `2026-11-16 16:49:20` | `2026-11-16 08:49:20` | `-77.00` | `` | `1` |
| 411 | `2026-11-16 16:49:21` | `2026-11-16 08:49:21` | `-80.70` | `` | `1` |
| 412 | `2026-11-16 16:49:23` | `2026-11-16 08:49:23` | `-77.80` | `` | `1` |
| 413 | `2026-11-16 16:49:24` | `2026-11-16 08:49:24` | `-80.70` | `` | `1` |
| 414 | `2026-11-16 16:49:27` | `2026-11-16 08:49:27` | `-77.20` | `` | `1` |
| 415 | `2026-11-16 16:49:30` | `2026-11-16 08:49:30` | `-77.70` | `` | `1` |
| 416 | `2026-11-16 16:49:33` | `2026-11-16 08:49:33` | `-78.70` | `` | `1` |
| 417 | `2026-11-16 16:49:34` | `2026-11-16 08:49:34` | `-78.10` | `` | `1` |
| 418 | `2026-11-16 16:49:37` | `2026-11-16 08:49:37` | `-78.40` | `` | `1` |
| 419 | `2026-11-16 16:49:38` | `2026-11-16 08:49:38` | `-80.70` | `` | `1` |
| 420 | `2026-11-16 16:49:38` | `2026-11-16 08:49:38` | `-79.20` | `` | `1` |
| 421 | `2026-11-16 16:49:40` | `2026-11-16 08:49:40` | `-77.20` | `` | `1` |
| 422 | `2026-11-16 16:49:43` | `2026-11-16 08:49:43` | `-77.60` | `` | `1` |
| 423 | `2026-11-16 16:49:45` | `2026-11-16 08:49:45` | `-78.50` | `` | `1` |
| 424 | `2026-11-16 16:49:50` | `2026-11-16 08:49:50` | `-77.00` | `` | `1` |
| 425 | `2026-11-16 16:49:51` | `2026-11-16 08:49:51` | `-83.20` | `` | `1` |
| 426 | `2026-11-16 16:49:51` | `2026-11-16 08:49:51` | `-78.70` | `` | `1` |
| 427 | `2026-11-16 16:49:53` | `2026-11-16 08:49:53` | `-76.60` | `` | `1` |
| 428 | `2026-11-16 16:49:56` | `2026-11-16 08:49:56` | `-77.70` | `` | `1` |
| 429 | `2026-11-16 16:49:59` | `2026-11-16 08:49:59` | `-78.50` | `` | `1` |
| 430 | `2026-11-16 16:50:00` | `2026-11-16 08:50:00` | `-80.10` | `` | `1` |
| 431 | `2026-11-16 16:50:02` | `2026-11-16 08:50:02` | `-77.30` | `` | `1` |
| 432 | `2026-11-16 16:50:04` | `2026-11-16 08:50:04` | `-79.50` | `` | `1` |
| 433 | `2026-11-16 16:50:06` | `2026-11-16 08:50:06` | `-79.00` | `` | `1` |
| 434 | `2026-11-16 16:50:09` | `2026-11-16 08:50:09` | `-80.70` | `` | `1` |
| 435 | `2026-11-16 16:50:12` | `2026-11-16 08:50:12` | `-77.30` | `` | `1` |
| 436 | `2026-11-16 16:50:12` | `2026-11-16 08:50:12` | `-79.70` | `` | `1` |
| 437 | `2026-11-16 16:50:12` | `2026-11-16 08:50:12` | `-80.30` | `` | `1` |
| 438 | `2026-11-16 16:50:15` | `2026-11-16 08:50:15` | `-78.30` | `` | `1` |
| 439 | `2026-11-16 16:50:21` | `2026-11-16 08:50:21` | `-77.20` | `` | `1` |
| 440 | `2026-11-16 16:50:25` | `2026-11-16 08:50:25` | `-77.60` | `` | `1` |
| 441 | `2026-11-16 16:50:25` | `2026-11-16 08:50:25` | `-80.70` | `` | `1` |
| 442 | `2026-11-16 16:50:28` | `2026-11-16 08:50:28` | `-78.20` | `` | `1` |
| 443 | `2026-11-16 16:50:28` | `2026-11-16 08:50:28` | `-78.70` | `` | `1` |
| 444 | `2026-11-16 16:50:31` | `2026-11-16 08:50:31` | `-79.00` | `` | `1` |
| 445 | `2026-11-16 16:50:31` | `2026-11-16 08:50:31` | `-79.00` | `` | `1` |
| 446 | `2026-11-16 16:50:34` | `2026-11-16 08:50:34` | `-78.40` | `` | `1` |
| 447 | `2026-11-16 16:50:37` | `2026-11-16 08:50:37` | `-79.40` | `` | `1` |
| 448 | `2026-11-16 16:50:40` | `2026-11-16 08:50:40` | `-78.90` | `` | `1` |
| 449 | `2026-11-16 16:50:41` | `2026-11-16 08:50:41` | `-79.50` | `` | `1` |
| 450 | `2026-11-16 16:50:43` | `2026-11-16 08:50:43` | `-78.70` | `` | `1` |
| 451 | `2026-11-16 16:50:47` | `2026-11-16 08:50:47` | `-77.60` | `` | `1` |
| 452 | `2026-11-16 16:50:50` | `2026-11-16 08:50:50` | `-78.00` | `` | `1` |
| 453 | `2026-11-16 16:50:53` | `2026-11-16 08:50:53` | `-79.20` | `` | `1` |
| 454 | `2026-11-16 16:50:53` | `2026-11-16 08:50:53` | `-80.80` | `` | `1` |
| 455 | `2026-11-16 16:50:57` | `2026-11-16 08:50:57` | `-78.20` | `` | `1` |
| 456 | `2026-11-16 16:50:58` | `2026-11-16 08:50:58` | `-80.10` | `` | `1` |
| 457 | `2026-11-16 16:51:00` | `2026-11-16 08:51:00` | `-77.70` | `` | `1` |
| 458 | `2026-11-16 16:51:01` | `2026-11-16 08:51:01` | `-78.40` | `` | `1` |
| 459 | `2026-11-16 16:51:03` | `2026-11-16 08:51:03` | `-79.60` | `` | `1` |
| 460 | `2026-11-16 16:51:06` | `2026-11-16 08:51:06` | `-77.80` | `` | `1` |
| 461 | `2026-11-16 16:51:09` | `2026-11-16 08:51:09` | `-77.30` | `` | `1` |
| 462 | `2026-11-16 16:51:09` | `2026-11-16 08:51:09` | `-80.70` | `` | `1` |
| 463 | `2026-11-16 16:51:12` | `2026-11-16 08:51:12` | `-80.00` | `` | `1` |
| 464 | `2026-11-16 16:51:18` | `2026-11-16 08:51:18` | `-78.00` | `` | `1` |

</details>

<details>
<summary><b>F3.0</b> [FINAL_KALIBRASI] — 3.00 m — Posisi atas part menghadap ke atas (pasca-drain) | 16:51:20–16:54:23 WITA | N = 101 | tmean = -78.70 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 16:51:20` | `2026-11-16 08:51:20` | `-77.10` | `` | `1` |
| 2 | `2026-11-16 16:51:21` | `2026-11-16 08:51:21` | `-77.40` | `` | `1` |
| 3 | `2026-11-16 16:51:25` | `2026-11-16 08:51:25` | `-79.40` | `` | `1` |
| 4 | `2026-11-16 16:51:25` | `2026-11-16 08:51:25` | `-79.20` | `` | `1` |
| 5 | `2026-11-16 16:51:26` | `2026-11-16 08:51:26` | `-77.70` | `` | `1` |
| 6 | `2026-11-16 16:51:26` | `2026-11-16 08:51:26` | `-80.90` | `` | `1` |
| 7 | `2026-11-16 16:51:27` | `2026-11-16 08:51:27` | `-78.60` | `` | `1` |
| 8 | `2026-11-16 16:51:28` | `2026-11-16 08:51:28` | `-79.70` | `` | `1` |
| 9 | `2026-11-16 16:51:30` | `2026-11-16 08:51:30` | `-79.30` | `` | `1` |
| 10 | `2026-11-16 16:51:31` | `2026-11-16 08:51:31` | `-78.50` | `` | `1` |
| 11 | `2026-11-16 16:51:31` | `2026-11-16 08:51:31` | `-79.80` | `` | `1` |
| 12 | `2026-11-16 16:51:35` | `2026-11-16 08:51:35` | `-79.20` | `` | `1` |
| 13 | `2026-11-16 16:51:37` | `2026-11-16 08:51:37` | `-79.90` | `` | `1` |
| 14 | `2026-11-16 16:51:39` | `2026-11-16 08:51:39` | `-79.80` | `` | `1` |
| 15 | `2026-11-16 16:51:42` | `2026-11-16 08:51:42` | `-77.00` | `` | `1` |
| 16 | `2026-11-16 16:51:44` | `2026-11-16 08:51:44` | `-78.60` | `` | `1` |
| 17 | `2026-11-16 16:51:45` | `2026-11-16 08:51:45` | `-80.00` | `` | `1` |
| 18 | `2026-11-16 16:51:46` | `2026-11-16 08:51:46` | `-80.90` | `` | `1` |
| 19 | `2026-11-16 16:51:47` | `2026-11-16 08:51:47` | `-80.30` | `` | `1` |
| 20 | `2026-11-16 16:51:47` | `2026-11-16 08:51:47` | `-76.60` | `` | `1` |
| 21 | `2026-11-16 16:51:53` | `2026-11-16 08:51:53` | `-77.70` | `` | `1` |
| 22 | `2026-11-16 16:51:54` | `2026-11-16 08:51:54` | `-80.80` | `` | `1` |
| 23 | `2026-11-16 16:51:56` | `2026-11-16 08:51:56` | `-80.10` | `` | `1` |
| 24 | `2026-11-16 16:51:59` | `2026-11-16 08:51:59` | `-77.80` | `` | `1` |
| 25 | `2026-11-16 16:52:02` | `2026-11-16 08:52:02` | `-79.70` | `` | `1` |
| 26 | `2026-11-16 16:52:03` | `2026-11-16 08:52:03` | `-78.20` | `` | `1` |
| 27 | `2026-11-16 16:52:05` | `2026-11-16 08:52:05` | `-78.50` | `` | `1` |
| 28 | `2026-11-16 16:52:05` | `2026-11-16 08:52:05` | `-79.60` | `` | `1` |
| 29 | `2026-11-16 16:52:08` | `2026-11-16 08:52:08` | `-79.40` | `` | `1` |
| 30 | `2026-11-16 16:52:09` | `2026-11-16 08:52:09` | `-79.80` | `` | `1` |
| 31 | `2026-11-16 16:52:12` | `2026-11-16 08:52:12` | `-78.30` | `` | `1` |
| 32 | `2026-11-16 16:52:12` | `2026-11-16 08:52:12` | `-80.00` | `` | `1` |
| 33 | `2026-11-16 16:52:15` | `2026-11-16 08:52:15` | `-78.20` | `` | `1` |
| 34 | `2026-11-16 16:52:16` | `2026-11-16 08:52:16` | `-78.10` | `` | `1` |
| 35 | `2026-11-16 16:52:18` | `2026-11-16 08:52:18` | `-77.30` | `` | `1` |
| 36 | `2026-11-16 16:52:18` | `2026-11-16 08:52:18` | `-80.60` | `` | `1` |
| 37 | `2026-11-16 16:52:21` | `2026-11-16 08:52:21` | `-78.80` | `` | `1` |
| 38 | `2026-11-16 16:52:24` | `2026-11-16 08:52:24` | `-78.40` | `` | `1` |
| 39 | `2026-11-16 16:52:27` | `2026-11-16 08:52:27` | `-77.30` | `` | `1` |
| 40 | `2026-11-16 16:52:29` | `2026-11-16 08:52:29` | `-79.80` | `` | `1` |
| 41 | `2026-11-16 16:52:31` | `2026-11-16 08:52:31` | `-78.50` | `` | `1` |
| 42 | `2026-11-16 16:52:31` | `2026-11-16 08:52:31` | `-78.80` | `` | `1` |
| 43 | `2026-11-16 16:52:34` | `2026-11-16 08:52:34` | `-76.70` | `` | `1` |
| 44 | `2026-11-16 16:52:35` | `2026-11-16 08:52:35` | `-78.00` | `` | `1` |
| 45 | `2026-11-16 16:52:36` | `2026-11-16 08:52:36` | `-78.00` | `` | `1` |
| 46 | `2026-11-16 16:52:37` | `2026-11-16 08:52:37` | `-79.20` | `` | `1` |
| 47 | `2026-11-16 16:52:40` | `2026-11-16 08:52:40` | `-79.60` | `` | `1` |
| 48 | `2026-11-16 16:52:40` | `2026-11-16 08:52:40` | `-79.80` | `` | `1` |
| 49 | `2026-11-16 16:52:43` | `2026-11-16 08:52:43` | `-78.40` | `` | `1` |
| 50 | `2026-11-16 16:52:43` | `2026-11-16 08:52:43` | `-78.90` | `` | `1` |
| 51 | `2026-11-16 16:52:44` | `2026-11-16 08:52:44` | `-77.60` | `` | `1` |
| 52 | `2026-11-16 16:52:49` | `2026-11-16 08:52:49` | `-80.20` | `` | `1` |
| 53 | `2026-11-16 16:52:49` | `2026-11-16 08:52:49` | `-77.80` | `` | `1` |
| 54 | `2026-11-16 16:52:50` | `2026-11-16 08:52:50` | `-79.90` | `` | `1` |
| 55 | `2026-11-16 16:52:50` | `2026-11-16 08:52:50` | `-77.70` | `` | `1` |
| 56 | `2026-11-16 16:52:53` | `2026-11-16 08:52:53` | `-76.70` | `` | `1` |
| 57 | `2026-11-16 16:52:53` | `2026-11-16 08:52:53` | `-79.90` | `` | `1` |
| 58 | `2026-11-16 16:52:53` | `2026-11-16 08:52:53` | `-79.70` | `` | `1` |
| 59 | `2026-11-16 16:52:56` | `2026-11-16 08:52:56` | `-79.00` | `` | `1` |
| 60 | `2026-11-16 16:52:59` | `2026-11-16 08:52:59` | `-80.10` | `` | `1` |
| 61 | `2026-11-16 16:52:59` | `2026-11-16 08:52:59` | `-80.00` | `` | `1` |
| 62 | `2026-11-16 16:53:00` | `2026-11-16 08:53:00` | `-78.80` | `` | `1` |
| 63 | `2026-11-16 16:53:02` | `2026-11-16 08:53:02` | `-79.40` | `` | `1` |
| 64 | `2026-11-16 16:53:05` | `2026-11-16 08:53:05` | `-77.30` | `` | `1` |
| 65 | `2026-11-16 16:53:06` | `2026-11-16 08:53:06` | `-80.70` | `` | `1` |
| 66 | `2026-11-16 16:53:07` | `2026-11-16 08:53:07` | `-77.60` | `` | `1` |
| 67 | `2026-11-16 16:53:09` | `2026-11-16 08:53:09` | `-78.00` | `` | `1` |
| 68 | `2026-11-16 16:53:12` | `2026-11-16 08:53:12` | `-78.30` | `` | `1` |
| 69 | `2026-11-16 16:53:13` | `2026-11-16 08:53:13` | `-76.70` | `` | `1` |
| 70 | `2026-11-16 16:53:15` | `2026-11-16 08:53:15` | `-77.60` | `` | `1` |
| 71 | `2026-11-16 16:53:18` | `2026-11-16 08:53:18` | `-76.80` | `` | `1` |
| 72 | `2026-11-16 16:53:19` | `2026-11-16 08:53:19` | `-77.10` | `` | `1` |
| 73 | `2026-11-16 16:53:21` | `2026-11-16 08:53:21` | `-77.10` | `` | `1` |
| 74 | `2026-11-16 16:53:22` | `2026-11-16 08:53:22` | `-79.70` | `` | `1` |
| 75 | `2026-11-16 16:53:28` | `2026-11-16 08:53:28` | `-77.60` | `` | `1` |
| 76 | `2026-11-16 16:53:29` | `2026-11-16 08:53:29` | `-78.50` | `` | `1` |
| 77 | `2026-11-16 16:53:31` | `2026-11-16 08:53:31` | `-80.70` | `` | `1` |
| 78 | `2026-11-16 16:53:32` | `2026-11-16 08:53:32` | `-78.60` | `` | `1` |
| 79 | `2026-11-16 16:53:34` | `2026-11-16 08:53:34` | `-80.10` | `` | `1` |
| 80 | `2026-11-16 16:53:34` | `2026-11-16 08:53:34` | `-80.50` | `` | `1` |
| 81 | `2026-11-16 16:53:34` | `2026-11-16 08:53:34` | `-77.10` | `` | `1` |
| 82 | `2026-11-16 16:53:37` | `2026-11-16 08:53:37` | `-77.40` | `` | `1` |
| 83 | `2026-11-16 16:53:41` | `2026-11-16 08:53:41` | `-78.30` | `` | `1` |
| 84 | `2026-11-16 16:53:42` | `2026-11-16 08:53:42` | `-77.20` | `` | `1` |
| 85 | `2026-11-16 16:53:44` | `2026-11-16 08:53:44` | `-78.50` | `` | `1` |
| 86 | `2026-11-16 16:53:47` | `2026-11-16 08:53:47` | `-77.30` | `` | `1` |
| 87 | `2026-11-16 16:53:50` | `2026-11-16 08:53:50` | `-76.60` | `` | `1` |
| 88 | `2026-11-16 16:53:53` | `2026-11-16 08:53:53` | `-78.40` | `` | `1` |
| 89 | `2026-11-16 16:53:55` | `2026-11-16 08:53:55` | `-78.80` | `` | `1` |
| 90 | `2026-11-16 16:53:56` | `2026-11-16 08:53:56` | `-78.10` | `` | `1` |
| 91 | `2026-11-16 16:54:00` | `2026-11-16 08:54:00` | `-81.10` | `` | `1` |
| 92 | `2026-11-16 16:54:01` | `2026-11-16 08:54:01` | `-78.30` | `` | `1` |
| 93 | `2026-11-16 16:54:03` | `2026-11-16 08:54:03` | `-77.40` | `` | `1` |
| 94 | `2026-11-16 16:54:06` | `2026-11-16 08:54:06` | `-79.70` | `` | `1` |
| 95 | `2026-11-16 16:54:06` | `2026-11-16 08:54:06` | `-81.90` | `` | `1` |
| 96 | `2026-11-16 16:54:09` | `2026-11-16 08:54:09` | `-75.90` | `` | `1` |
| 97 | `2026-11-16 16:54:13` | `2026-11-16 08:54:13` | `-77.80` | `` | `1` |
| 98 | `2026-11-16 16:54:16` | `2026-11-16 08:54:16` | `-79.70` | `` | `1` |
| 99 | `2026-11-16 16:54:18` | `2026-11-16 08:54:18` | `-79.70` | `` | `1` |
| 100 | `2026-11-16 16:54:21` | `2026-11-16 08:54:21` | `-78.20` | `` | `1` |
| 101 | `2026-11-16 16:54:23` | `2026-11-16 08:54:23` | `-78.30` | `` | `1` |

</details>

<details>
<summary><b>F4.0</b> [FINAL_KALIBRASI] — 4.00 m — Posisi atas part menghadap ke atas | 16:59:07–17:01:25 WITA | N = 159 | tmean = -79.35 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 16:59:07` | `2026-11-16 08:59:07` | `-76.90` | `` | `1` |
| 2 | `2026-11-16 16:59:07` | `2026-11-16 08:59:07` | `-76.50` | `` | `1` |
| 3 | `2026-11-16 16:59:07` | `2026-11-16 08:59:07` | `-77.10` | `` | `1` |
| 4 | `2026-11-16 16:59:08` | `2026-11-16 08:59:08` | `-81.10` | `` | `1` |
| 5 | `2026-11-16 16:59:09` | `2026-11-16 08:59:09` | `-79.20` | `` | `1` |
| 6 | `2026-11-16 16:59:09` | `2026-11-16 08:59:09` | `-76.60` | `` | `1` |
| 7 | `2026-11-16 16:59:10` | `2026-11-16 08:59:10` | `-77.50` | `` | `1` |
| 8 | `2026-11-16 16:59:10` | `2026-11-16 08:59:10` | `-78.50` | `` | `1` |
| 9 | `2026-11-16 16:59:10` | `2026-11-16 08:59:10` | `-78.30` | `` | `1` |
| 10 | `2026-11-16 16:59:13` | `2026-11-16 08:59:13` | `-80.90` | `` | `1` |
| 11 | `2026-11-16 16:59:13` | `2026-11-16 08:59:13` | `-79.50` | `` | `1` |
| 12 | `2026-11-16 16:59:13` | `2026-11-16 08:59:13` | `-80.30` | `` | `1` |
| 13 | `2026-11-16 16:59:14` | `2026-11-16 08:59:14` | `-78.30` | `` | `1` |
| 14 | `2026-11-16 16:59:14` | `2026-11-16 08:59:14` | `-78.80` | `` | `1` |
| 15 | `2026-11-16 16:59:19` | `2026-11-16 08:59:19` | `-78.60` | `` | `1` |
| 16 | `2026-11-16 16:59:19` | `2026-11-16 08:59:19` | `-81.40` | `` | `1` |
| 17 | `2026-11-16 16:59:20` | `2026-11-16 08:59:20` | `-76.10` | `` | `1` |
| 18 | `2026-11-16 16:59:22` | `2026-11-16 08:59:22` | `-77.10` | `` | `1` |
| 19 | `2026-11-16 16:59:23` | `2026-11-16 08:59:23` | `-79.80` | `` | `1` |
| 20 | `2026-11-16 16:59:23` | `2026-11-16 08:59:23` | `-80.70` | `` | `1` |
| 21 | `2026-11-16 16:59:24` | `2026-11-16 08:59:24` | `-78.10` | `` | `1` |
| 22 | `2026-11-16 16:59:24` | `2026-11-16 08:59:24` | `-80.50` | `` | `1` |
| 23 | `2026-11-16 16:59:24` | `2026-11-16 08:59:24` | `-78.80` | `` | `1` |
| 24 | `2026-11-16 16:59:27` | `2026-11-16 08:59:27` | `-79.40` | `` | `1` |
| 25 | `2026-11-16 16:59:27` | `2026-11-16 08:59:27` | `-80.50` | `` | `1` |
| 26 | `2026-11-16 16:59:28` | `2026-11-16 08:59:28` | `-79.10` | `` | `1` |
| 27 | `2026-11-16 16:59:28` | `2026-11-16 08:59:28` | `-80.90` | `` | `1` |
| 28 | `2026-11-16 16:59:29` | `2026-11-16 08:59:29` | `-77.10` | `` | `1` |
| 29 | `2026-11-16 16:59:29` | `2026-11-16 08:59:29` | `-79.30` | `` | `1` |
| 30 | `2026-11-16 16:59:30` | `2026-11-16 08:59:30` | `-76.70` | `` | `1` |
| 31 | `2026-11-16 16:59:31` | `2026-11-16 08:59:31` | `-79.30` | `` | `1` |
| 32 | `2026-11-16 16:59:33` | `2026-11-16 08:59:33` | `-79.10` | `` | `1` |
| 33 | `2026-11-16 16:59:33` | `2026-11-16 08:59:33` | `-78.30` | `` | `1` |
| 34 | `2026-11-16 16:59:33` | `2026-11-16 08:59:33` | `-77.70` | `` | `1` |
| 35 | `2026-11-16 16:59:33` | `2026-11-16 08:59:33` | `-78.20` | `` | `1` |
| 36 | `2026-11-16 16:59:35` | `2026-11-16 08:59:35` | `-78.70` | `` | `1` |
| 37 | `2026-11-16 16:59:37` | `2026-11-16 08:59:37` | `-81.20` | `` | `1` |
| 38 | `2026-11-16 16:59:38` | `2026-11-16 08:59:38` | `-79.30` | `` | `1` |
| 39 | `2026-11-16 16:59:38` | `2026-11-16 08:59:38` | `-78.10` | `` | `1` |
| 40 | `2026-11-16 16:59:39` | `2026-11-16 08:59:39` | `-80.50` | `` | `1` |
| 41 | `2026-11-16 16:59:41` | `2026-11-16 08:59:41` | `-80.30` | `` | `1` |
| 42 | `2026-11-16 16:59:42` | `2026-11-16 08:59:42` | `-77.50` | `` | `1` |
| 43 | `2026-11-16 16:59:42` | `2026-11-16 08:59:42` | `-77.80` | `` | `1` |
| 44 | `2026-11-16 16:59:43` | `2026-11-16 08:59:43` | `-78.30` | `` | `1` |
| 45 | `2026-11-16 16:59:43` | `2026-11-16 08:59:43` | `-81.70` | `` | `1` |
| 46 | `2026-11-16 16:59:44` | `2026-11-16 08:59:44` | `-81.10` | `` | `1` |
| 47 | `2026-11-16 16:59:46` | `2026-11-16 08:59:46` | `-80.90` | `` | `1` |
| 48 | `2026-11-16 16:59:47` | `2026-11-16 08:59:47` | `-78.00` | `` | `1` |
| 49 | `2026-11-16 16:59:47` | `2026-11-16 08:59:47` | `-77.60` | `` | `1` |
| 50 | `2026-11-16 16:59:48` | `2026-11-16 08:59:48` | `-79.90` | `` | `1` |
| 51 | `2026-11-16 16:59:51` | `2026-11-16 08:59:51` | `-79.60` | `` | `1` |
| 52 | `2026-11-16 16:59:51` | `2026-11-16 08:59:51` | `-79.10` | `` | `1` |
| 53 | `2026-11-16 16:59:51` | `2026-11-16 08:59:51` | `-79.20` | `` | `1` |
| 54 | `2026-11-16 16:59:54` | `2026-11-16 08:59:54` | `-79.40` | `` | `1` |
| 55 | `2026-11-16 16:59:55` | `2026-11-16 08:59:55` | `-78.60` | `` | `1` |
| 56 | `2026-11-16 16:59:55` | `2026-11-16 08:59:55` | `-81.30` | `` | `1` |
| 57 | `2026-11-16 16:59:56` | `2026-11-16 08:59:56` | `-79.70` | `` | `1` |
| 58 | `2026-11-16 16:59:58` | `2026-11-16 08:59:58` | `-80.00` | `` | `1` |
| 59 | `2026-11-16 16:59:59` | `2026-11-16 08:59:59` | `-80.30` | `` | `1` |
| 60 | `2026-11-16 17:00:00` | `2026-11-16 09:00:00` | `-80.10` | `` | `1` |
| 61 | `2026-11-16 17:00:00` | `2026-11-16 09:00:00` | `-77.20` | `` | `1` |
| 62 | `2026-11-16 17:00:00` | `2026-11-16 09:00:00` | `-80.50` | `` | `1` |
| 63 | `2026-11-16 17:00:02` | `2026-11-16 09:00:02` | `-77.10` | `` | `1` |
| 64 | `2026-11-16 17:00:03` | `2026-11-16 09:00:03` | `-82.00` | `` | `1` |
| 65 | `2026-11-16 17:00:04` | `2026-11-16 09:00:04` | `-81.00` | `` | `1` |
| 66 | `2026-11-16 17:00:05` | `2026-11-16 09:00:05` | `-78.30` | `` | `1` |
| 67 | `2026-11-16 17:00:05` | `2026-11-16 09:00:05` | `-77.80` | `` | `1` |
| 68 | `2026-11-16 17:00:06` | `2026-11-16 09:00:06` | `-80.30` | `` | `1` |
| 69 | `2026-11-16 17:00:09` | `2026-11-16 09:00:09` | `-79.50` | `` | `1` |
| 70 | `2026-11-16 17:00:09` | `2026-11-16 09:00:09` | `-83.00` | `` | `1` |
| 71 | `2026-11-16 17:00:10` | `2026-11-16 09:00:10` | `-78.40` | `` | `1` |
| 72 | `2026-11-16 17:00:11` | `2026-11-16 09:00:11` | `-80.20` | `` | `1` |
| 73 | `2026-11-16 17:00:12` | `2026-11-16 09:00:12` | `-78.00` | `` | `1` |
| 74 | `2026-11-16 17:00:12` | `2026-11-16 09:00:12` | `-77.80` | `` | `1` |
| 75 | `2026-11-16 17:00:13` | `2026-11-16 09:00:13` | `-80.10` | `` | `1` |
| 76 | `2026-11-16 17:00:13` | `2026-11-16 09:00:13` | `-78.40` | `` | `1` |
| 77 | `2026-11-16 17:00:14` | `2026-11-16 09:00:14` | `-77.50` | `` | `1` |
| 78 | `2026-11-16 17:00:16` | `2026-11-16 09:00:16` | `-80.00` | `` | `1` |
| 79 | `2026-11-16 17:00:17` | `2026-11-16 09:00:17` | `-76.00` | `` | `1` |
| 80 | `2026-11-16 17:00:18` | `2026-11-16 09:00:18` | `-82.10` | `` | `1` |
| 81 | `2026-11-16 17:00:18` | `2026-11-16 09:00:18` | `-80.00` | `` | `1` |
| 82 | `2026-11-16 17:00:19` | `2026-11-16 09:00:19` | `-78.10` | `` | `1` |
| 83 | `2026-11-16 17:00:19` | `2026-11-16 09:00:19` | `-78.80` | `` | `1` |
| 84 | `2026-11-16 17:00:20` | `2026-11-16 09:00:20` | `-78.20` | `` | `1` |
| 85 | `2026-11-16 17:00:21` | `2026-11-16 09:00:21` | `-81.00` | `` | `1` |
| 86 | `2026-11-16 17:00:22` | `2026-11-16 09:00:22` | `-80.70` | `` | `1` |
| 87 | `2026-11-16 17:00:23` | `2026-11-16 09:00:23` | `-78.90` | `` | `1` |
| 88 | `2026-11-16 17:00:25` | `2026-11-16 09:00:25` | `-80.00` | `` | `1` |
| 89 | `2026-11-16 17:00:26` | `2026-11-16 09:00:26` | `-80.90` | `` | `1` |
| 90 | `2026-11-16 17:00:27` | `2026-11-16 09:00:27` | `-77.60` | `` | `1` |
| 91 | `2026-11-16 17:00:27` | `2026-11-16 09:00:27` | `-79.30` | `` | `1` |
| 92 | `2026-11-16 17:00:27` | `2026-11-16 09:00:27` | `-78.30` | `` | `1` |
| 93 | `2026-11-16 17:00:28` | `2026-11-16 09:00:28` | `-79.70` | `` | `1` |
| 94 | `2026-11-16 17:00:30` | `2026-11-16 09:00:30` | `-80.80` | `` | `1` |
| 95 | `2026-11-16 17:00:31` | `2026-11-16 09:00:31` | `-82.20` | `` | `1` |
| 96 | `2026-11-16 17:00:31` | `2026-11-16 09:00:31` | `-79.40` | `` | `1` |
| 97 | `2026-11-16 17:00:32` | `2026-11-16 09:00:32` | `-79.50` | `` | `1` |
| 98 | `2026-11-16 17:00:33` | `2026-11-16 09:00:33` | `-77.30` | `` | `1` |
| 99 | `2026-11-16 17:00:33` | `2026-11-16 09:00:33` | `-78.90` | `` | `1` |
| 100 | `2026-11-16 17:00:34` | `2026-11-16 09:00:34` | `-80.30` | `` | `1` |
| 101 | `2026-11-16 17:00:35` | `2026-11-16 09:00:35` | `-77.30` | `` | `1` |
| 102 | `2026-11-16 17:00:36` | `2026-11-16 09:00:36` | `-81.20` | `` | `1` |
| 103 | `2026-11-16 17:00:36` | `2026-11-16 09:00:36` | `-81.20` | `` | `1` |
| 104 | `2026-11-16 17:00:37` | `2026-11-16 09:00:37` | `-78.60` | `` | `1` |
| 105 | `2026-11-16 17:00:37` | `2026-11-16 09:00:37` | `-77.60` | `` | `1` |
| 106 | `2026-11-16 17:00:38` | `2026-11-16 09:00:38` | `-80.70` | `` | `1` |
| 107 | `2026-11-16 17:00:39` | `2026-11-16 09:00:39` | `-77.50` | `` | `1` |
| 108 | `2026-11-16 17:00:41` | `2026-11-16 09:00:41` | `-77.10` | `` | `1` |
| 109 | `2026-11-16 17:00:41` | `2026-11-16 09:00:41` | `-80.10` | `` | `1` |
| 110 | `2026-11-16 17:00:41` | `2026-11-16 09:00:41` | `-78.20` | `` | `1` |
| 111 | `2026-11-16 17:00:41` | `2026-11-16 09:00:41` | `-80.70` | `` | `1` |
| 112 | `2026-11-16 17:00:42` | `2026-11-16 09:00:42` | `-80.50` | `` | `1` |
| 113 | `2026-11-16 17:00:43` | `2026-11-16 09:00:43` | `-81.50` | `` | `1` |
| 114 | `2026-11-16 17:00:43` | `2026-11-16 09:00:43` | `-78.50` | `` | `1` |
| 115 | `2026-11-16 17:00:45` | `2026-11-16 09:00:45` | `-79.40` | `` | `1` |
| 116 | `2026-11-16 17:00:45` | `2026-11-16 09:00:45` | `-81.30` | `` | `1` |
| 117 | `2026-11-16 17:00:46` | `2026-11-16 09:00:46` | `-80.10` | `` | `1` |
| 118 | `2026-11-16 17:00:47` | `2026-11-16 09:00:47` | `-81.10` | `` | `1` |
| 119 | `2026-11-16 17:00:48` | `2026-11-16 09:00:48` | `-78.20` | `` | `1` |
| 120 | `2026-11-16 17:00:48` | `2026-11-16 09:00:48` | `-80.50` | `` | `1` |
| 121 | `2026-11-16 17:00:49` | `2026-11-16 09:00:49` | `-81.50` | `` | `1` |
| 122 | `2026-11-16 17:00:50` | `2026-11-16 09:00:50` | `-78.80` | `` | `1` |
| 123 | `2026-11-16 17:00:50` | `2026-11-16 09:00:50` | `-77.10` | `` | `1` |
| 124 | `2026-11-16 17:00:50` | `2026-11-16 09:00:50` | `-82.40` | `` | `1` |
| 125 | `2026-11-16 17:00:50` | `2026-11-16 09:00:50` | `-79.70` | `` | `1` |
| 126 | `2026-11-16 17:00:51` | `2026-11-16 09:00:51` | `-78.80` | `` | `1` |
| 127 | `2026-11-16 17:00:53` | `2026-11-16 09:00:53` | `-81.90` | `` | `1` |
| 128 | `2026-11-16 17:00:54` | `2026-11-16 09:00:54` | `-79.00` | `` | `1` |
| 129 | `2026-11-16 17:00:54` | `2026-11-16 09:00:54` | `-79.10` | `` | `1` |
| 130 | `2026-11-16 17:00:55` | `2026-11-16 09:00:55` | `-77.00` | `` | `1` |
| 131 | `2026-11-16 17:00:55` | `2026-11-16 09:00:55` | `-78.20` | `` | `1` |
| 132 | `2026-11-16 17:00:57` | `2026-11-16 09:00:57` | `-81.80` | `` | `1` |
| 133 | `2026-11-16 17:00:58` | `2026-11-16 09:00:58` | `-78.70` | `` | `1` |
| 134 | `2026-11-16 17:00:58` | `2026-11-16 09:00:58` | `-80.50` | `` | `1` |
| 135 | `2026-11-16 17:00:59` | `2026-11-16 09:00:59` | `-78.70` | `` | `1` |
| 136 | `2026-11-16 17:00:59` | `2026-11-16 09:00:59` | `-81.90` | `` | `1` |
| 137 | `2026-11-16 17:01:00` | `2026-11-16 09:01:00` | `-79.50` | `` | `1` |
| 138 | `2026-11-16 17:01:02` | `2026-11-16 09:01:02` | `-81.70` | `` | `1` |
| 139 | `2026-11-16 17:01:04` | `2026-11-16 09:01:04` | `-78.40` | `` | `1` |
| 140 | `2026-11-16 17:01:04` | `2026-11-16 09:01:04` | `-79.90` | `` | `1` |
| 141 | `2026-11-16 17:01:04` | `2026-11-16 09:01:04` | `-79.30` | `` | `1` |
| 142 | `2026-11-16 17:01:08` | `2026-11-16 09:01:08` | `-76.40` | `` | `1` |
| 143 | `2026-11-16 17:01:08` | `2026-11-16 09:01:08` | `-79.50` | `` | `1` |
| 144 | `2026-11-16 17:01:08` | `2026-11-16 09:01:08` | `-77.10` | `` | `1` |
| 145 | `2026-11-16 17:01:12` | `2026-11-16 09:01:12` | `-78.80` | `` | `1` |
| 146 | `2026-11-16 17:01:12` | `2026-11-16 09:01:12` | `-79.90` | `` | `1` |
| 147 | `2026-11-16 17:01:13` | `2026-11-16 09:01:13` | `-80.80` | `` | `1` |
| 148 | `2026-11-16 17:01:15` | `2026-11-16 09:01:15` | `-78.30` | `` | `1` |
| 149 | `2026-11-16 17:01:16` | `2026-11-16 09:01:16` | `-81.90` | `` | `1` |
| 150 | `2026-11-16 17:01:16` | `2026-11-16 09:01:16` | `-78.60` | `` | `1` |
| 151 | `2026-11-16 17:01:18` | `2026-11-16 09:01:18` | `-79.60` | `` | `1` |
| 152 | `2026-11-16 17:01:19` | `2026-11-16 09:01:19` | `-82.50` | `` | `1` |
| 153 | `2026-11-16 17:01:20` | `2026-11-16 09:01:20` | `-80.10` | `` | `1` |
| 154 | `2026-11-16 17:01:20` | `2026-11-16 09:01:20` | `-81.20` | `` | `1` |
| 155 | `2026-11-16 17:01:21` | `2026-11-16 09:01:21` | `-78.90` | `` | `1` |
| 156 | `2026-11-16 17:01:24` | `2026-11-16 09:01:24` | `-80.30` | `` | `1` |
| 157 | `2026-11-16 17:01:25` | `2026-11-16 09:01:25` | `-82.60` | `` | `1` |
| 158 | `2026-11-16 17:01:25` | `2026-11-16 09:01:25` | `-79.40` | `` | `1` |
| 159 | `2026-11-16 17:01:25` | `2026-11-16 09:01:25` | `-77.40` | `` | `1` |

</details>

