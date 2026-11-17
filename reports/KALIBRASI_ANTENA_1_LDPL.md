# Laporan Lengkap Kalibrasi Empiris LDPL — Antena 1 (`antenna_port = 1`)
- **Tanggal Pelaksanaan**: `16 November 2026` (`12:55–15:02 WITA`)
- **Lokasi**: Area *Pre-Machining* PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$)
- **Antena Acuan 1**: Chainway Ant-RC05 (5 dBi RHCP), koordinat $(0{,}20\text{ m}, 3{,}40\text{ m})$, azimut $+45^\circ$, elevasi aktual $z_{\text{ant}} = 0{,}60\text{ m}$
- **Reader & Konfigurasi**: Chainway URA4 (`device_identifier = 5c571638`), `rf_power_dbm = 30,0 dBm`, `gen2_session = S1`, `gen2_q_value = 4`, `scan_interval_ms = 100 ms`, kabel koaksial *low-loss* $5\text{ m}$
- **EPC Target**: `E280689400004035E34544F1` (`TAG #05`), $z_{\text{tag}} \approx 0{,}30\text{ m}$
- **Total Observasi Mentah Terekam (`12:55–15:02 WITA`)**: **38,447 baris** (`3,954` baris di 18 segmen eksperimen berisi data + 1 segmen `H6` bernilai 0 baris + `34,493` baris di segmen transisi/pergeseran palet)

> **Konvensi Numerik & Reproduksibilitas**: Seluruh langkah antara (*intermediate*) dalam penurunan matematis di bawah ditampilkan hingga **4 angka di belakang koma**, sedangkan perhitungan akhir tetap menggunakan presisi *floating-point* penuh agar cocok 100% dengan keluaran skrip `calibration.py`. Angka pada tabel menggunakan pemisah titik (`.`) selaras dengan dataset CSV, sedangkan teks narasi memakai koma (`,`).

## 1. Tautan Dataset Mentah Lengkap (CSV)
- [raw_antena1_full_timeline_1255_1502_wita.csv](../datasets/raw_antena1_full_timeline_1255_1502_wita.csv) — seluruh **38,447 baris** observasi mentah `Port 1` untuk `TAG #05` dari `12:55:00` hingga `15:02:20 WITA`.
- [raw_antena1_experiment_segments.csv](../datasets/raw_antena1_experiment_segments.csv) — **3,954 baris** berlabel `segment_id`, `status`, dan `distance_m` untuk seluruh segmen uji/kalibrasi.
- [raw_antena1_transition_only.csv](../datasets/raw_antena1_transition_only.csv) — **34,493 baris** selama jeda, pergeseran palet, dan diskusi antar-titik.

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

![Timeline Kronologis Kalibrasi Antena 1](../charts/antena1_full_timeline_rssi.png)

![Distribusi RSSI Mentah dan Truncated Mean](../charts/antena1_raw_rssi_boxplot_and_trimming.png)

### Penurunan Perhitungan Statistik Deskriptif & *Truncated Mean* Per Segmen

Seluruh angka ringkasan pada tabel di atas dihitung langsung dari data observasi mentah (`rssi_dbm`) mengikuti prosedur di `src/services/calibration.py` (`alpha = 0.20`, pemangkasan simetris `math.floor`, dan standar deviasi sampel `ddof = 1`):

1. **Jumlah Pemangkasan & Sampel Inti**: $k = \lfloor N_{\text{raw}} \times 0.20 \rfloor$, sehingga $N_{\text{trim}} = N_{\text{raw}} - 2k$.
2. **Rata-rata Aritmetika**: $\bar{r} = \frac{1}{N_{\text{raw}}} \sum_{j=1}^{N_{\text{raw}}} r_j$.
3. ***Truncated Mean* ($\alpha = 0.20$)**: Mengurutkan seluruh sampel $r_{(1)} \le r_{(2)} \le \dots \le r_{(N_{\text{raw}})}$, membuang $k$ nilai terendah dan $k$ nilai tertinggi, lalu merata-ratakan $N_{\text{trim}}$ sampel inti: $\overline{\text{RSSI}} = \frac{1}{N_{\text{trim}}} \sum_{j=k+1}^{N_{\text{raw}}-k} r_{(j)}$.
4. **Standar Deviasi Sampel**: $\sigma = \sqrt{\frac{\sum_{j=1}^{N_{\text{raw}}} (r_j - \bar{r})^2}{N_{\text{raw}} - 1}}$ (untuk $N_{\text{raw}} > 1$).

Berikut penjabaran substitusi angka langkah demi langkah (nilai antara ditampilkan 4 desimal, hasil perhitungan menggunakan presisi penuh) untuk **seluruh segmen**:

#### 1. Segmen `O1` (1.00 m — Rebah mendatar di atas flens part (13:00:00–13:01:00 WITA))
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 332 \times 0.20 \rfloor = \lfloor 66.40 \rfloor = 66$ sampel per ekor $\implies N_{\text{trim}} = 332 - 2(66) = 200$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -25314.2000\text{ dBm} \implies \bar{r} = \frac{-25314.2000}{332} = -76.2476\text{ dBm}$ (dibulatkan **`-76.25 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $66$ sampel terbawah ($\in [-81.3, -78.0]$) dan $66$ sampel teratas ($\in [-75.1, -74.3]$), rentang inti tersisa berada pada $[-78.0, -75.1]$ dBm dengan $\sum r_{\text{core}} = -15148.4000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-15148.4000}{200} = -75.7420\text{ dBm}$ (**`-75.74 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -75.60\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 843.0081\text{ dB}^2 \implies \sigma = \sqrt{\frac{843.0081}{332 - 1}} = \sqrt{2.5469} = 1.5959\text{ dB}$ (**`1.60 dB`**).

#### 2. Segmen `O2` (1.00 m — Dipegang vertikal bebas di udara (uji isolasi))
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 264 \times 0.20 \rfloor = \lfloor 52.80 \rfloor = 52$ sampel per ekor $\implies N_{\text{trim}} = 264 - 2(52) = 160$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -18115.3000\text{ dBm} \implies \bar{r} = \frac{-18115.3000}{264} = -68.6186\text{ dBm}$ (dibulatkan **`-68.62 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $52$ sampel terbawah ($\in [-82.4, -72.4]$) dan $52$ sampel teratas ($\in [-64.0, -57.7]$), rentang inti tersisa berada pada $[-72.4, -64.0]$ dBm dengan $\sum r_{\text{core}} = -10934.8000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-10934.8000}{160} = -68.3425\text{ dBm}$ (**`-68.34 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -68.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 5874.0191\text{ dB}^2 \implies \sigma = \sqrt{\frac{5874.0191}{264 - 1}} = \sqrt{22.3347} = 4.7260\text{ dB}$ (**`4.73 dB`**).

#### 3. Segmen `H1` (1.00 m — Gantung vertikal di sisi part)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 534 \times 0.20 \rfloor = \lfloor 106.80 \rfloor = 106$ sampel per ekor $\implies N_{\text{trim}} = 534 - 2(106) = 322$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -38236.5000\text{ dBm} \implies \bar{r} = \frac{-38236.5000}{534} = -71.6039\text{ dBm}$ (dibulatkan **`-71.60 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $106$ sampel terbawah ($\in [-79.7, -74.2]$) dan $106$ sampel teratas ($\in [-69.2, -65.2]$), rentang inti tersisa berada pada $[-74.2, -69.2]$ dBm dengan $\sum r_{\text{core}} = -23042.4000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-23042.4000}{322} = -71.5602\text{ dBm}$ (**`-71.56 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -71.40\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 3289.0617\text{ dB}^2 \implies \sigma = \sqrt{\frac{3289.0617}{534 - 1}} = \sqrt{6.1708} = 2.4841\text{ dB}$ (**`2.48 dB`**).

#### 4. Segmen `H2` (1.50 m — Gantung vertikal di sisi part)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 245 \times 0.20 \rfloor = \lfloor 49.00 \rfloor = 49$ sampel per ekor $\implies N_{\text{trim}} = 245 - 2(49) = 147$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -17767.8000\text{ dBm} \implies \bar{r} = \frac{-17767.8000}{245} = -72.5216\text{ dBm}$ (dibulatkan **`-72.52 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $49$ sampel terbawah ($\in [-76.4, -74.0]$) dan $49$ sampel teratas ($\in [-71.1, -68.2]$), rentang inti tersisa berada pada $[-74.0, -71.1]$ dBm dengan $\sum r_{\text{core}} = -10667.3000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-10667.3000}{147} = -72.5667\text{ dBm}$ (**`-72.57 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -72.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 706.2353\text{ dB}^2 \implies \sigma = \sqrt{\frac{706.2353}{245 - 1}} = \sqrt{2.8944} = 1.7013\text{ dB}$ (**`1.70 dB`**).

#### 5. Segmen `H3` (2.00 m — Gantung vertikal di sisi part)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 232 \times 0.20 \rfloor = \lfloor 46.40 \rfloor = 46$ sampel per ekor $\implies N_{\text{trim}} = 232 - 2(46) = 140$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -17617.5000\text{ dBm} \implies \bar{r} = \frac{-17617.5000}{232} = -75.9375\text{ dBm}$ (dibulatkan **`-75.94 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $46$ sampel terbawah ($\in [-80.0, -77.2]$) dan $46$ sampel teratas ($\in [-74.5, -71.0]$), rentang inti tersisa berada pada $[-77.2, -74.5]$ dBm dengan $\sum r_{\text{core}} = -10679.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-10679.0000}{140} = -76.2786\text{ dBm}$ (**`-76.28 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -76.40\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 722.7038\text{ dB}^2 \implies \sigma = \sqrt{\frac{722.7038}{232 - 1}} = \sqrt{3.1286} = 1.7688\text{ dB}$ (**`1.77 dB`**).

#### 6. Segmen `H4` (3.00 m — Gantung vertikal di sisi part (ganti part palet))
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 154 \times 0.20 \rfloor = \lfloor 30.80 \rfloor = 30$ sampel per ekor $\implies N_{\text{trim}} = 154 - 2(30) = 94$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -11899.9000\text{ dBm} \implies \bar{r} = \frac{-11899.9000}{154} = -77.2721\text{ dBm}$ (dibulatkan **`-77.27 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $30$ sampel terbawah ($\in [-82.5, -78.6]$) dan $30$ sampel teratas ($\in [-76.2, -71.7]$), rentang inti tersisa berada pada $[-78.6, -76.2]$ dBm dengan $\sum r_{\text{core}} = -7272.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-7272.0000}{94} = -77.3617\text{ dBm}$ (**`-77.36 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.40\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 394.6699\text{ dB}^2 \implies \sigma = \sqrt{\frac{394.6699}{154 - 1}} = \sqrt{2.5795} = 1.6061\text{ dB}$ (**`1.61 dB`**).

#### 7. Segmen `H5` (4.00 m — Gantung vertikal di sisi part)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 11 \times 0.20 \rfloor = \lfloor 2.20 \rfloor = 2$ sampel per ekor $\implies N_{\text{trim}} = 11 - 2(2) = 7$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -867.4000\text{ dBm} \implies \bar{r} = \frac{-867.4000}{11} = -78.8545\text{ dBm}$ (dibulatkan **`-78.85 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $2$ sampel terbawah ($\in [-81.0, -79.6]$) dan $2$ sampel teratas ($\in [-78.3, -77.0]$), rentang inti tersisa berada pada $[-79.6, -78.3]$ dBm dengan $\sum r_{\text{core}} = -551.5000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-551.5000}{7} = -78.7857\text{ dBm}$ (**`-78.79 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 11.5273\text{ dB}^2 \implies \sigma = \sqrt{\frac{11.5273}{11 - 1}} = \sqrt{1.1527} = 1.0737\text{ dB}$ (**`1.07 dB`**).

#### 8. Segmen `H5_RAISE` (4.00 m — Uji naik elevasi sedikit sambil vertikal)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 1 \times 0.20 \rfloor = \lfloor 0.20 \rfloor = 0$ sampel per ekor $\implies N_{\text{trim}} = 1 - 2(0) = 1$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -80.9000\text{ dBm} \implies \bar{r} = \frac{-80.9000}{1} = -80.9000\text{ dBm}$ (dibulatkan **`-80.90 dBm`**).
- ***Truncated Mean* Inti**: Karena $k = 0$, seluruh $1$ sampel dipertahankan ($\sum r_{\text{core}} = -80.9000\text{ dBm}$), sehingga $\overline{\text{RSSI}} = \frac{-80.9000}{1} = -80.9000\text{ dBm}$ (**`-80.90 dBm`**).
- **Median & Standar Deviasi Sampel**: Karena $N_{\text{raw}} = 1$, Median $= -80.90\text{ dBm}$ dan $\sigma = 0.00\text{ dB}$ (pembacaan tunggal).

#### 9. Segmen `H6` (6.00 m — Uji jangkauan maksimum gantung vertikal)
- Jumlah sampel $N_{\text{raw}} = 0$ (*out-of-range*, tidak ada pembacaan yang masuk ke basis data selama jendela `14:03:20–14:04:03 WITA`), sehingga seluruh statistik tidak terdefinisi (`—`).

#### 10. Segmen `F2.5_OLD` (2.50 m (awal) — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 257 \times 0.20 \rfloor = \lfloor 51.40 \rfloor = 51$ sampel per ekor $\implies N_{\text{trim}} = 257 - 2(51) = 155$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -18756.3000\text{ dBm} \implies \bar{r} = \frac{-18756.3000}{257} = -72.9817\text{ dBm}$ (dibulatkan **`-72.98 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $51$ sampel terbawah ($\in [-79.7, -73.9]$) dan $51$ sampel teratas ($\in [-71.8, -67.3]$), rentang inti tersisa berada pada $[-73.9, -71.8]$ dBm dengan $\sum r_{\text{core}} = -11292.4000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-11292.4000}{155} = -72.8542\text{ dBm}$ (**`-72.85 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -72.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 717.9040\text{ dB}^2 \implies \sigma = \sqrt{\frac{717.9040}{257 - 1}} = \sqrt{2.8043} = 1.6746\text{ dB}$ (**`1.67 dB`**).

#### 11. Segmen `F1.0` (1.00 m — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 286 \times 0.20 \rfloor = \lfloor 57.20 \rfloor = 57$ sampel per ekor $\implies N_{\text{trim}} = 286 - 2(57) = 172$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -20465.7000\text{ dBm} \implies \bar{r} = \frac{-20465.7000}{286} = -71.5584\text{ dBm}$ (dibulatkan **`-71.56 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $57$ sampel terbawah ($\in [-72.9, -71.9]$) dan $57$ sampel teratas ($\in [-71.1, -70.7]$), rentang inti tersisa berada pada $[-71.9, -71.1]$ dBm dengan $\sum r_{\text{core}} = -12304.8000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12304.8000}{172} = -71.5395\text{ dBm}$ (**`-71.54 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -71.50\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 58.1949\text{ dB}^2 \implies \sigma = \sqrt{\frac{58.1949}{286 - 1}} = \sqrt{0.2042} = 0.4519\text{ dB}$ (**`0.45 dB`**).

#### 12. Segmen `F1.5` (1.50 m — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 281 \times 0.20 \rfloor = \lfloor 56.20 \rfloor = 56$ sampel per ekor $\implies N_{\text{trim}} = 281 - 2(56) = 169$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -20882.2000\text{ dBm} \implies \bar{r} = \frac{-20882.2000}{281} = -74.3139\text{ dBm}$ (dibulatkan **`-74.31 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $56$ sampel terbawah ($\in [-75.9, -74.5]$) dan $56$ sampel teratas ($\in [-74.2, -71.4]$), rentang inti tersisa berada pada $[-74.5, -74.2]$ dBm dengan $\sum r_{\text{core}} = -12562.8000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12562.8000}{169} = -74.3361\text{ dBm}$ (**`-74.34 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.30\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 54.8559\text{ dB}^2 \implies \sigma = \sqrt{\frac{54.8559}{281 - 1}} = \sqrt{0.1959} = 0.4426\text{ dB}$ (**`0.44 dB`**).

#### 13. Segmen `F2.0` (2.00 m — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 259 \times 0.20 \rfloor = \lfloor 51.80 \rfloor = 51$ sampel per ekor $\implies N_{\text{trim}} = 259 - 2(51) = 157$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -19119.0000\text{ dBm} \implies \bar{r} = \frac{-19119.0000}{259} = -73.8185\text{ dBm}$ (dibulatkan **`-73.82 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $51$ sampel terbawah ($\in [-77.1, -75.4]$) dan $51$ sampel teratas ($\in [-72.4, -69.4]$), rentang inti tersisa berada pada $[-75.4, -72.4]$ dBm dengan $\sum r_{\text{core}} = -11617.3000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-11617.3000}{157} = -73.9955\text{ dBm}$ (**`-74.00 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.00\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 783.4110\text{ dB}^2 \implies \sigma = \sqrt{\frac{783.4110}{259 - 1}} = \sqrt{3.0365} = 1.7425\text{ dB}$ (**`1.74 dB`**).

#### 14. Segmen `F3.0` (3.00 m — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 273 \times 0.20 \rfloor = \lfloor 54.60 \rfloor = 54$ sampel per ekor $\implies N_{\text{trim}} = 273 - 2(54) = 165$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -20445.4000\text{ dBm} \implies \bar{r} = \frac{-20445.4000}{273} = -74.8916\text{ dBm}$ (dibulatkan **`-74.89 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $54$ sampel terbawah ($\in [-76.2, -75.1]$) dan $54$ sampel teratas ($\in [-74.7, -73.5]$), rentang inti tersisa berada pada $[-75.1, -74.7]$ dBm dengan $\sum r_{\text{core}} = -12358.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12358.0000}{165} = -74.8970\text{ dBm}$ (**`-74.90 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 31.8906\text{ dB}^2 \implies \sigma = \sqrt{\frac{31.8906}{273 - 1}} = \sqrt{0.1172} = 0.3424\text{ dB}$ (**`0.34 dB`**).

#### 15. Segmen `F4.0` (4.00 m — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 153 \times 0.20 \rfloor = \lfloor 30.60 \rfloor = 30$ sampel per ekor $\implies N_{\text{trim}} = 153 - 2(30) = 93$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -11832.3000\text{ dBm} \implies \bar{r} = \frac{-11832.3000}{153} = -77.3353\text{ dBm}$ (dibulatkan **`-77.34 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $30$ sampel terbawah ($\in [-81.2, -78.3]$) dan $30$ sampel teratas ($\in [-76.4, -75.0]$), rentang inti tersisa berada pada $[-78.3, -76.4]$ dBm dengan $\sum r_{\text{core}} = -7183.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-7183.0000}{93} = -77.2366\text{ dBm}$ (**`-77.24 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.30\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 208.6494\text{ dB}^2 \implies \sigma = \sqrt{\frac{208.6494}{153 - 1}} = \sqrt{1.3727} = 1.1716\text{ dB}$ (**`1.17 dB`**).

#### 16. Segmen `T1` (Uji Prediksi 1 (aktual ~1,75 m))
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 132 \times 0.20 \rfloor = \lfloor 26.40 \rfloor = 26$ sampel per ekor $\implies N_{\text{trim}} = 132 - 2(26) = 80$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -9833.3000\text{ dBm} \implies \bar{r} = \frac{-9833.3000}{132} = -74.4947\text{ dBm}$ (dibulatkan **`-74.49 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $26$ sampel terbawah ($\in [-75.5, -74.8]$) dan $26$ sampel teratas ($\in [-74.3, -72.6]$), rentang inti tersisa berada pada $[-74.8, -74.3]$ dBm dengan $\sum r_{\text{core}} = -5963.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-5963.6000}{80} = -74.5450\text{ dBm}$ (**`-74.55 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.50\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 27.0063\text{ dB}^2 \implies \sigma = \sqrt{\frac{27.0063}{132 - 1}} = \sqrt{0.2062} = 0.4540\text{ dB}$ (**`0.45 dB`**).

#### 17. Segmen `F2.5` (2.50 m (ulang) — Posisi atas part menghadap ke atas)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 276 \times 0.20 \rfloor = \lfloor 55.20 \rfloor = 55$ sampel per ekor $\implies N_{\text{trim}} = 276 - 2(55) = 166$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -20663.0000\text{ dBm} \implies \bar{r} = \frac{-20663.0000}{276} = -74.8659\text{ dBm}$ (dibulatkan **`-74.87 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $55$ sampel terbawah ($\in [-78.1, -75.5]$) dan $55$ sampel teratas ($\in [-74.0, -73.5]$), rentang inti tersisa berada pada $[-75.5, -74.0]$ dBm dengan $\sum r_{\text{core}} = -12422.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12422.7000}{166} = -74.8355\text{ dBm}$ (**`-74.84 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 154.7599\text{ dB}^2 \implies \sigma = \sqrt{\frac{154.7599}{276 - 1}} = \sqrt{0.5628} = 0.7502\text{ dB}$ (**`0.75 dB`**).

#### 18. Segmen `T2` (Uji Prediksi 2 (diam di 2,50 m))
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 130 \times 0.20 \rfloor = \lfloor 26.00 \rfloor = 26$ sampel per ekor $\implies N_{\text{trim}} = 130 - 2(26) = 78$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -9687.3000\text{ dBm} \implies \bar{r} = \frac{-9687.3000}{130} = -74.5177\text{ dBm}$ (dibulatkan **`-74.52 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $26$ sampel terbawah ($\in [-76.3, -75.5]$) dan $26$ sampel teratas ($\in [-73.8, -69.9]$), rentang inti tersisa berada pada $[-75.5, -73.8]$ dBm dengan $\sum r_{\text{core}} = -5810.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-5810.6000}{78} = -74.4949\text{ dBm}$ (**`-74.49 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.40\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 126.9293\text{ dB}^2 \implies \sigma = \sqrt{\frac{126.9293}{130 - 1}} = \sqrt{0.9839} = 0.9919\text{ dB}$ (**`0.99 dB`**).

#### 19. Segmen `T3` (Uji Prediksi 3 (aktual ~3,25 m))
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 134 \times 0.20 \rfloor = \lfloor 26.80 \rfloor = 26$ sampel per ekor $\implies N_{\text{trim}} = 134 - 2(26) = 82$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -9926.8000\text{ dBm} \implies \bar{r} = \frac{-9926.8000}{134} = -74.0806\text{ dBm}$ (dibulatkan **`-74.08 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $26$ sampel terbawah ($\in [-74.6, -74.2]$) dan $26$ sampel teratas ($\in [-74.0, -73.7]$), rentang inti tersisa berada pada $[-74.2, -74.0]$ dBm dengan $\sum r_{\text{core}} = -6074.4000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-6074.4000}{82} = -74.0780\text{ dBm}$ (**`-74.08 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.10\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 2.8696\text{ dB}^2 \implies \sigma = \sqrt{\frac{2.8696}{134 - 1}} = \sqrt{0.0216} = 0.1469\text{ dB}$ (**`0.15 dB`**).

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

![Regresi Linier LDPL dan Kurva Peluruhan](../charts/antena1_ldpl_regression_comparison.png)

### Penurunan Regresi OLS & Metrik Evaluasi Seluruh Varian Model (Step-by-Step)

#### 3.1 Model Final (Atas *Part*, 6 Titik: `F1.0, F1.5, F2.0, F2.5, F3.0, F4.0`)
Ini merupakan model acuan utama yang diadopsi untuk `Port 1` Antena 1.

**Langkah 1 — Tabel Transformasi Logaritmik ($x_i = \log_{10}(d_i)$) dan Komponen Kuadrat Terkecil:**

| Segmen | $d_i$ (m) | $x_i = \log_{10}(d_i)$ | $y_i = \overline{\text{RSSI}}_i$ (dBm) | $x_i^2$ | $x_i y_i$ | $\hat{y}_i$ (dBm) | $y_i - \hat{y}_i$ | $(y_i - \hat{y}_i)^2$ | $(y_i - \bar{y})^2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `0.0000` | `-71.5395` | `0.0000` | `-0.0000` | `-71.9053` | `+0.3657` | `0.1338` | `8.6074` |
| `F1.5` | `1.50` | `0.1761` | `-74.3361` | `0.0310` | `-13.0899` | `-73.2937` | `-1.0424` | `1.0866` | `0.0188` |
| `F2.0` | `2.00` | `0.3010` | `-73.9955` | `0.0906` | `-22.2749` | `-74.2788` | `+0.2833` | `0.0802` | `0.2283` |
| `F2.5` | `2.50` | `0.3979` | `-74.8355` | `0.1584` | `-29.7801` | `-75.0429` | `+0.2074` | `0.0430` | `0.1312` |
| `F3.0` | `3.00` | `0.4771` | `-74.8970` | `0.2276` | `-35.7349` | `-75.6672` | `+0.7703` | `0.5933` | `0.1794` |
| `F4.0` | `4.00` | `0.6021` | `-77.2366` | `0.3625` | `-46.5010` | `-76.6523` | `-0.5842` | `0.3413` | `7.6352` |
| **Total ($\sum$)** | — | **`1.9542`** | **`-446.8402`** | **`0.8701`** | **`-147.3808`** | — | **`+0.0000`** | **`2.2782`** | **`16.8004`** |

**Langkah 2 — Substitusi Persamaan Normal OLS ($m$, $n$, $\text{RSSI}_0$, $R^2$, dan $\sigma_{\text{shadow}}$):**

- Rata-rata koordinat ($N_d = 6$ titik): $\bar{x} = \frac{1.9542}{6} = 0.3257$, $\bar{y} = \frac{-446.8402}{6} = -74.4734\text{ dBm}$.
- Kemiringan (*slope*) garis regresi:
  $$m = \frac{N_d \sum x_i y_i - (\sum x_i)(\sum y_i)}{N_d \sum x_i^2 - (\sum x_i)^2} = \frac{(6)(-147.3808) - (1.9542)(-446.8402)}{(6)(0.8701) - (1.9542)^2} = \frac{-884.2851 - (-873.2342)}{5.2206 - 3.8191} = \frac{-11.0509}{1.4016} = -7.8847\text{ dB/dekade}$$
- Eksponen *path loss*: $n = -\frac{m}{10} = -\frac{-7.8847}{10} = 0.7885$ (**`0.788`**).
- Daya acuan pada $d_0 = 1{,}00\text{ m}$ (*intercept*): $\text{RSSI}_0 = \bar{y} - m\bar{x} = -74.4734 - (-7.8847)(0.3257) = -71.9053\text{ dBm}$ (**`-71.91 dBm`**).
- Koefisien determinasi & simpangan *shadowing*: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{2.2782}{16.8004} = 0.8644$; $\sigma_{\text{shadow}} = \sqrt{\frac{2.2782}{6 - 2}} = 0.7547\text{ dB}$.

**Langkah 3 — Rekonstruksi Jarak Inversi ($\hat{d}_i$), Galat Absolut, MAE, dan RMSE:**

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{10 n}$ | $\hat{d}_i = 10^{(\dots)}$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-71.5395` | $(-71.9053 - (-71.5395)) / (10 \times 0.7885) = -0.0464$ | **`0.8987`** (`0.90`) | **`0.1013`** (`0.10`) | `0.0103` |
| `F1.5` | `1.50` | `-74.3361` | $(-71.9053 - (-74.3361)) / (10 \times 0.7885) = 0.3083$ | **`2.0337`** (`2.03`) | **`0.5337`** (`0.53`) | `0.2849` |
| `F2.0` | `2.00` | `-73.9955` | $(-71.9053 - (-73.9955)) / (10 \times 0.7885) = 0.2651$ | **`1.8412`** (`1.84`) | **`0.1588`** (`0.16`) | `0.0252` |
| `F2.5` | `2.50` | `-74.8355` | $(-71.9053 - (-74.8355)) / (10 \times 0.7885) = 0.3716$ | **`2.3531`** (`2.35`) | **`0.1469`** (`0.15`) | `0.0216` |
| `F3.0` | `3.00` | `-74.8970` | $(-71.9053 - (-74.8970)) / (10 \times 0.7885) = 0.3794$ | **`2.3957`** (`2.40`) | **`0.6043`** (`0.60`) | `0.3652` |
| `F4.0` | `4.00` | `-77.2366` | $(-71.9053 - (-77.2366)) / (10 \times 0.7885) = 0.6762$ | **`4.7441`** (`4.74`) | **`0.7441`** (`0.74`) | `0.5537` |
| **Total ($\sum$)** | — | — | — | — | **`2.2892`** | **`1.2608`** |

- $\text{MAE} = \frac{\sum e_i}{N_d} = \frac{2.2892}{6} = 0.3815\text{ m}$ (**`0.382 m`**).
- $\text{RMSE} = \sqrt{\frac{\sum e_i^2}{N_d}} = \sqrt{\frac{1.2608}{6}} = \sqrt{0.2101} = 0.4584\text{ m}$ (**`0.458 m`**).

#### 3.2 Model Pembanding: Sebelum Pengambilan Ulang `2,50 m` (`F2.5_OLD`)
Menggantikan `F2.5` bersih dengan segmen awal `F2.5_OLD` yang menyimpang naik ke `-72,8542 dBm`.

**Langkah 1 — Tabel Transformasi Logaritmik ($x_i = \log_{10}(d_i)$) dan Komponen Kuadrat Terkecil:**

| Segmen | $d_i$ (m) | $x_i = \log_{10}(d_i)$ | $y_i = \overline{\text{RSSI}}_i$ (dBm) | $x_i^2$ | $x_i y_i$ | $\hat{y}_i$ (dBm) | $y_i - \hat{y}_i$ | $(y_i - \hat{y}_i)^2$ | $(y_i - \bar{y})^2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `0.0000` | `-71.5395` | `0.0000` | `-0.0000` | `-71.7746` | `+0.2351` | `0.0553` | `6.7788` |
| `F1.5` | `1.50` | `0.1761` | `-74.3361` | `0.0310` | `-13.0899` | `-73.0551` | `-1.2810` | `1.6408` | `0.0372` |
| `F2.0` | `2.00` | `0.3010` | `-73.9955` | `0.0906` | `-22.2749` | `-73.9637` | `-0.0318` | `0.0010` | `0.0218` |
| `F2.5_OLD` | `2.50` | `0.3979` | `-72.8542` | `0.1584` | `-28.9916` | `-74.6684` | `+1.8142` | `3.2914` | `1.6614` |
| `F3.0` | `3.00` | `0.4771` | `-74.8970` | `0.2276` | `-35.7349` | `-75.2442` | `+0.3473` | `0.1206` | `0.5682` |
| `F4.0` | `4.00` | `0.6021` | `-77.2366` | `0.3625` | `-46.5010` | `-76.1528` | `-1.0838` | `1.1746` | `9.5692` |
| **Total ($\sum$)** | — | **`1.9542`** | **`-444.8589`** | **`0.8701`** | **`-146.5924`** | — | **`-0.0000`** | **`6.2837`** | **`18.6367`** |

**Langkah 2 — Substitusi Persamaan Normal OLS ($m$, $n$, $\text{RSSI}_0$, $R^2$, dan $\sigma_{\text{shadow}}$):**

- Rata-rata koordinat ($N_d = 6$ titik): $\bar{x} = \frac{1.9542}{6} = 0.3257$, $\bar{y} = \frac{-444.8589}{6} = -74.1431\text{ dBm}$.
- Kemiringan (*slope*) garis regresi:
  $$m = \frac{N_d \sum x_i y_i - (\sum x_i)(\sum y_i)}{N_d \sum x_i^2 - (\sum x_i)^2} = \frac{(6)(-146.5924) - (1.9542)(-444.8589)}{(6)(0.8701) - (1.9542)^2} = \frac{-879.5543 - (-869.3622)}{5.2206 - 3.8191} = \frac{-10.1922}{1.4016} = -7.2720\text{ dB/dekade}$$
- Eksponen *path loss*: $n = -\frac{m}{10} = -\frac{-7.2720}{10} = 0.7272$ (**`0.727`**).
- Daya acuan pada $d_0 = 1{,}00\text{ m}$ (*intercept*): $\text{RSSI}_0 = \bar{y} - m\bar{x} = -74.1431 - (-7.2720)(0.3257) = -71.7746\text{ dBm}$ (**`-71.77 dBm`**).
- Koefisien determinasi & simpangan *shadowing*: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{6.2837}{18.6367} = 0.6628$; $\sigma_{\text{shadow}} = \sqrt{\frac{6.2837}{6 - 2}} = 1.2534\text{ dB}$.

**Langkah 3 — Rekonstruksi Jarak Inversi ($\hat{d}_i$), Galat Absolut, MAE, dan RMSE:**

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{10 n}$ | $\hat{d}_i = 10^{(\dots)}$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-71.5395` | $(-71.7746 - (-71.5395)) / (10 \times 0.7272) = -0.0323$ | **`0.9283`** (`0.93`) | **`0.0717`** (`0.07`) | `0.0051` |
| `F1.5` | `1.50` | `-74.3361` | $(-71.7746 - (-74.3361)) / (10 \times 0.7272) = 0.3522$ | **`2.2503`** (`2.25`) | **`0.7503`** (`0.75`) | `0.5629` |
| `F2.0` | `2.00` | `-73.9955` | $(-71.7746 - (-73.9955)) / (10 \times 0.7272) = 0.3054$ | **`2.0203`** (`2.02`) | **`0.0203`** (`0.02`) | `0.0004` |
| `F2.5_OLD` | `2.50` | `-72.8542` | $(-71.7746 - (-72.8542)) / (10 \times 0.7272) = 0.1485$ | **`1.4075`** (`1.41`) | **`1.0925`** (`1.09`) | `1.1935` |
| `F3.0` | `3.00` | `-74.8970` | $(-71.7746 - (-74.8970)) / (10 \times 0.7272) = 0.4294$ | **`2.6876`** (`2.69`) | **`0.3124`** (`0.31`) | `0.0976` |
| `F4.0` | `4.00` | `-77.2366` | $(-71.7746 - (-77.2366)) / (10 \times 0.7272) = 0.7511$ | **`5.6376`** (`5.64`) | **`1.6376`** (`1.64`) | `2.6817` |
| **Total ($\sum$)** | — | — | — | — | **`3.8847`** | **`4.5412`** |

- $\text{MAE} = \frac{\sum e_i}{N_d} = \frac{3.8847}{6} = 0.6475\text{ m}$ (**`0.647 m`**).
- $\text{RMSE} = \sqrt{\frac{\sum e_i^2}{N_d}} = \sqrt{\frac{4.5412}{6}} = \sqrt{0.7569} = 0.8700\text{ m}$ (**`0.870 m`**).

#### 3.3 Model Pembanding: 5 Titik Tanpa `2,50 m` (`F1.0, F1.5, F2.0, F3.0, F4.0`)
Digunakan sementara saat evaluasi lapangan awal sebelum titik ulang `F2.5` diambil.

**Langkah 1 — Tabel Transformasi Logaritmik ($x_i = \log_{10}(d_i)$) dan Komponen Kuadrat Terkecil:**

| Segmen | $d_i$ (m) | $x_i = \log_{10}(d_i)$ | $y_i = \overline{\text{RSSI}}_i$ (dBm) | $x_i^2$ | $x_i y_i$ | $\hat{y}_i$ (dBm) | $y_i - \hat{y}_i$ | $(y_i - \hat{y}_i)^2$ | $(y_i - \bar{y})^2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `0.0000` | `-71.5395` | `0.0000` | `-0.0000` | `-71.9221` | `+0.3826` | `0.1464` | `8.1876` |
| `F1.5` | `1.50` | `0.1761` | `-74.3361` | `0.0310` | `-13.0899` | `-73.3245` | `-1.0116` | `1.0234` | `0.0042` |
| `F2.0` | `2.00` | `0.3010` | `-73.9955` | `0.0906` | `-22.2749` | `-74.3195` | `+0.3239` | `0.1049` | `0.1643` |
| `F3.0` | `3.00` | `0.4771` | `-74.8970` | `0.2276` | `-35.7349` | `-75.7218` | `+0.8248` | `0.6804` | `0.2460` |
| `F4.0` | `4.00` | `0.6021` | `-77.2366` | `0.3625` | `-46.5010` | `-76.7168` | `-0.5198` | `0.2702` | `8.0407` |
| **Total ($\sum$)** | — | **`1.5563`** | **`-372.0047`** | **`0.7117`** | **`-117.6008`** | — | **`+0.0000`** | **`2.2252`** | **`16.6430`** |

**Langkah 2 — Substitusi Persamaan Normal OLS ($m$, $n$, $\text{RSSI}_0$, $R^2$, dan $\sigma_{\text{shadow}}$):**

- Rata-rata koordinat ($N_d = 5$ titik): $\bar{x} = \frac{1.5563}{5} = 0.3113$, $\bar{y} = \frac{-372.0047}{5} = -74.4009\text{ dBm}$.
- Kemiringan (*slope*) garis regresi:
  $$m = \frac{N_d \sum x_i y_i - (\sum x_i)(\sum y_i)}{N_d \sum x_i^2 - (\sum x_i)^2} = \frac{(5)(-117.6008) - (1.5563)(-372.0047)}{(5)(0.7117) - (1.5563)^2} = \frac{-588.0040 - (-578.9518)}{3.5587 - 2.4221} = \frac{-9.0521}{1.1367} = -7.9638\text{ dB/dekade}$$
- Eksponen *path loss*: $n = -\frac{m}{10} = -\frac{-7.9638}{10} = 0.7964$ (**`0.796`**).
- Daya acuan pada $d_0 = 1{,}00\text{ m}$ (*intercept*): $\text{RSSI}_0 = \bar{y} - m\bar{x} = -74.4009 - (-7.9638)(0.3113) = -71.9221\text{ dBm}$ (**`-71.92 dBm`**).
- Koefisien determinasi & simpangan *shadowing*: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{2.2252}{16.6430} = 0.8663$; $\sigma_{\text{shadow}} = \sqrt{\frac{2.2252}{5 - 2}} = 0.8612\text{ dB}$.

**Langkah 3 — Rekonstruksi Jarak Inversi ($\hat{d}_i$), Galat Absolut, MAE, dan RMSE:**

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{10 n}$ | $\hat{d}_i = 10^{(\dots)}$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-71.5395` | $(-71.9221 - (-71.5395)) / (10 \times 0.7964) = -0.0480$ | **`0.8953`** (`0.90`) | **`0.1047`** (`0.10`) | `0.0110` |
| `F1.5` | `1.50` | `-74.3361` | $(-71.9221 - (-74.3361)) / (10 \times 0.7964) = 0.3031$ | **`2.0096`** (`2.01`) | **`0.5096`** (`0.51`) | `0.2597` |
| `F2.0` | `2.00` | `-73.9955` | $(-71.9221 - (-73.9955)) / (10 \times 0.7964) = 0.2604$ | **`1.8212`** (`1.82`) | **`0.1788`** (`0.18`) | `0.0320` |
| `F3.0` | `3.00` | `-74.8970` | $(-71.9221 - (-74.8970)) / (10 \times 0.7964) = 0.3735$ | **`2.3634`** (`2.36`) | **`0.6366`** (`0.64`) | `0.4052` |
| `F4.0` | `4.00` | `-77.2366` | $(-71.9221 - (-77.2366)) / (10 \times 0.7964) = 0.6673$ | **`4.6486`** (`4.65`) | **`0.6486`** (`0.65`) | `0.4207` |
| **Total ($\sum$)** | — | — | — | — | **`2.0784`** | **`1.1286`** |

- $\text{MAE} = \frac{\sum e_i}{N_d} = \frac{2.0784}{5} = 0.4157\text{ m}$ (**`0.416 m`**).
- $\text{RMSE} = \sqrt{\frac{\sum e_i^2}{N_d}} = \sqrt{\frac{1.1286}{5}} = \sqrt{0.2257} = 0.4751\text{ m}$ (**`0.475 m`**).

#### 3.4 Model Seri 1: Gantung Vertikal di Sisi *Part* (`H1, H2, H3, H4, H5`)
Diperoleh dari seri orientasi vertikal samping *part* sebelum dipindah ke permukaan atas *part*.

**Langkah 1 — Tabel Transformasi Logaritmik ($x_i = \log_{10}(d_i)$) dan Komponen Kuadrat Terkecil:**

| Segmen | $d_i$ (m) | $x_i = \log_{10}(d_i)$ | $y_i = \overline{\text{RSSI}}_i$ (dBm) | $x_i^2$ | $x_i y_i$ | $\hat{y}_i$ (dBm) | $y_i - \hat{y}_i$ | $(y_i - \hat{y}_i)^2$ | $(y_i - \bar{y})^2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `H1` | `1.00` | `0.0000` | `-71.5602` | `0.0000` | `-0.0000` | `-71.3686` | `-0.1917` | `0.0367` | `14.0650` |
| `H2` | `1.50` | `0.1761` | `-72.5667` | `0.0310` | `-12.7784` | `-73.5987` | `+1.0320` | `1.0651` | `7.5291` |
| `H3` | `2.00` | `0.3010` | `-76.2786` | `0.0906` | `-22.9621` | `-75.1810` | `-1.0976` | `1.2046` | `0.9370` |
| `H4` | `3.00` | `0.4771` | `-77.3617` | `0.2276` | `-36.9109` | `-77.4111` | `+0.0494` | `0.0024` | `4.2071` |
| `H5` | `4.00` | `0.6021` | `-78.7857` | `0.3625` | `-47.4337` | `-78.9935` | `+0.2077` | `0.0432` | `12.0766` |
| **Total ($\sum$)** | — | **`1.5563`** | **`-376.5529`** | **`0.7117`** | **`-120.0851`** | — | **`+0.0000`** | **`2.3521`** | **`38.8147`** |

**Langkah 2 — Substitusi Persamaan Normal OLS ($m$, $n$, $\text{RSSI}_0$, $R^2$, dan $\sigma_{\text{shadow}}$):**

- Rata-rata koordinat ($N_d = 5$ titik): $\bar{x} = \frac{1.5563}{5} = 0.3113$, $\bar{y} = \frac{-376.5529}{5} = -75.3106\text{ dBm}$.
- Kemiringan (*slope*) garis regresi:
  $$m = \frac{N_d \sum x_i y_i - (\sum x_i)(\sum y_i)}{N_d \sum x_i^2 - (\sum x_i)^2} = \frac{(5)(-120.0851) - (1.5563)(-376.5529)}{(5)(0.7117) - (1.5563)^2} = \frac{-600.4257 - (-586.0302)}{3.5587 - 2.4221} = \frac{-14.3954}{1.1367} = -12.6646\text{ dB/dekade}$$
- Eksponen *path loss*: $n = -\frac{m}{10} = -\frac{-12.6646}{10} = 1.2665$ (**`1.266`**).
- Daya acuan pada $d_0 = 1{,}00\text{ m}$ (*intercept*): $\text{RSSI}_0 = \bar{y} - m\bar{x} = -75.3106 - (-12.6646)(0.3113) = -71.3686\text{ dBm}$ (**`-71.37 dBm`**).
- Koefisien determinasi & simpangan *shadowing*: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{2.3521}{38.8147} = 0.9394$; $\sigma_{\text{shadow}} = \sqrt{\frac{2.3521}{5 - 2}} = 0.8855\text{ dB}$.

**Langkah 3 — Rekonstruksi Jarak Inversi ($\hat{d}_i$), Galat Absolut, MAE, dan RMSE:**

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{10 n}$ | $\hat{d}_i = 10^{(\dots)}$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `H1` | `1.00` | `-71.5602` | $(-71.3686 - (-71.5602)) / (10 \times 1.2665) = 0.0151$ | **`1.0355`** (`1.04`) | **`0.0355`** (`0.04`) | `0.0013` |
| `H2` | `1.50` | `-72.5667` | $(-71.3686 - (-72.5667)) / (10 \times 1.2665) = 0.0946$ | **`1.2434`** (`1.24`) | **`0.2566`** (`0.26`) | `0.0659` |
| `H3` | `2.00` | `-76.2786` | $(-71.3686 - (-76.2786)) / (10 \times 1.2665) = 0.3877$ | **`2.4417`** (`2.44`) | **`0.4417`** (`0.44`) | `0.1951` |
| `H4` | `3.00` | `-77.3617` | $(-71.3686 - (-77.3617)) / (10 \times 1.2665) = 0.4732$ | **`2.9732`** (`2.97`) | **`0.0268`** (`0.03`) | `0.0007` |
| `H5` | `4.00` | `-78.7857` | $(-71.3686 - (-78.7857)) / (10 \times 1.2665) = 0.5857$ | **`3.8517`** (`3.85`) | **`0.1483`** (`0.15`) | `0.0220` |
| **Total ($\sum$)** | — | — | — | — | **`0.9089`** | **`0.2849`** |

- $\text{MAE} = \frac{\sum e_i}{N_d} = \frac{0.9089}{5} = 0.1818\text{ m}$ (**`0.182 m`**).
- $\text{RMSE} = \sqrt{\frac{\sum e_i^2}{N_d}} = \sqrt{\frac{0.2849}{5}} = \sqrt{0.0570} = 0.2387\text{ m}$ (**`0.239 m`**).

#### Model Pembanding *Baseline* Ruang Bebas ($n = 2{,}000$, Referensi $\text{RSSI}_0$ dari `F1.0`)
Model ruang bebas menggunakan eksponen teoretis $n = 2.000$ dan jangkar $\text{RSSI}_0 = \overline{\text{RSSI}}_{\text{F1.0}} = -71.5395\text{ dBm}$ (**`-71.54 dBm`**), sehingga $\hat{d}_i = 10^{(-71.5395 - y_i)/(20.0)}$:

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{20.0}$ | $\hat{d}_i$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-71.5395` | $(-71.5395 - (-71.5395)) / 20.0 = 0.0000$ | `1.0000` (`1.00`) | `0.0000` (`0.00`) | `0.0000` |
| `F1.5` | `1.50` | `-74.3361` | $(-71.5395 - (-74.3361)) / 20.0 = 0.1398$ | `1.3798` (`1.38`) | `0.1202` (`0.12`) | `0.0144` |
| `F2.0` | `2.00` | `-73.9955` | $(-71.5395 - (-73.9955)) / 20.0 = 0.1228$ | `1.3268` (`1.33`) | `0.6732` (`0.67`) | `0.4532` |
| `F2.5` | `2.50` | `-74.8355` | $(-71.5395 - (-74.8355)) / 20.0 = 0.1648$ | `1.4615` (`1.46`) | `1.0385` (`1.04`) | `1.0785` |
| `F3.0` | `3.00` | `-74.8970` | $(-71.5395 - (-74.8970)) / 20.0 = 0.1679$ | `1.4719` (`1.47`) | `1.5281` (`1.53`) | `2.3352` |
| `F4.0` | `4.00` | `-77.2366` | $(-71.5395 - (-77.2366)) / 20.0 = 0.2849$ | `1.9269` (`1.93`) | `2.0731` (`2.07`) | `4.2979` |
| **Total ($\sum$)** | — | — | — | — | **`5.4331`** | **`8.1792`** |

- $\text{MAE} = \frac{5.4331}{6} = 0.9055\text{ m}$ (**`0.906 m`**); $\text{RMSE} = \sqrt{\frac{8.1792}{6}} = \sqrt{1.3632} = 1.1676\text{ m}$ (**`1.168 m`**).

### Evaluasi Prediksi Jarak *In-Sample* Per Titik Kalibrasi (Model Final vs Ruang Bebas)

| ID Titik | Jarak Aktual $d$ (m) | *Truncated Mean* (dBm) | Prediksi LDPL Final (m) | Galat LDPL Final (m) | Prediksi Ruang Bebas $n=2{,}0$ (m) | Galat Ruang Bebas (m) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-71.54` | **`0.90`** | **`0.10`** | `1.00` | `0.00` |
| `F1.5` | `1.50` | `-74.34` | **`2.03`** | **`0.53`** | `1.38` | `0.12` |
| `F2.0` | `2.00` | `-74.00` | **`1.84`** | **`0.16`** | `1.33` | `0.67` |
| `F2.5` | `2.50` | `-74.84` | **`2.35`** | **`0.15`** | `1.46` | `1.04` |
| `F3.0` | `3.00` | `-74.90` | **`2.40`** | **`0.60`** | `1.47` | `1.53` |
| `F4.0` | `4.00` | `-77.24` | **`4.74`** | **`0.74`** | `1.93` | `2.07` |

### Evaluasi Prediksi Jarak 1D *Real-Time* (Out-of-Sample & Stabilitas) — Step-by-Step

| ID Uji | Kondisi Aktual | $N_{\text{raw}}$ | *Truncated Mean* (dBm) | Prediksi LDPL Final (m) | Galat LDPL Final (m) | Prediksi Ruang Bebas $n=2{,}0$ (m) | Galat Ruang Bebas (m) | Analisis Fisik |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `T1` | ~`1,75 m` (di antara `1,5–2,0 m`) | `132` | `-74.55` | **`2.16`** | **`0.41`** | `1.41` | `0.34` | Window tepat `14:42:09–14:42:24` memberi `tmean -74,55 dBm` → `2,16 m` (galat `0,41 m`); pada slice lanjutan `14:42:24–14:42:39` (`N=134`, `tmean = -74,43 dBm`) prediksi menjadi `2,09 m` (model final) atau `2,07 m` (model 5-titik). |
| `T2` | `2,50 m` (diam dari `F2.5`, 1 menit kemudian) | `130` | `-74.49` | **`2.13`** | **`0.37`** | `1.41` | `1.09` | Window `14:48:57–14:49:12` memberi `tmean -74,49 dBm` → `2,13 m` (galat `0,37 m`); pada slice drift `14:49:06–14:49:21` (`N=134`, `tmean = -75,63 dBm`) prediksi bergeser ke `2,97 m` karena kemiringan $n_1=0{,}788$ yang landai. |
| `T3` | ~`3,25 m` | `134` | `-74.08` | **`1.89`** | **`1.36`** | `1.34` | `1.91` | Efek pantulan dua-sinar lantai/logam (*two-ray reflection*) konstruktif pada elevasi rendah ($0{,}30\text{ m}$ vs $0{,}60\text{ m}$) memunculkan puncak RSSI lokal (`-74,08 dBm` pada `14:54:56–14:55:11`). |

**Substitusi Step-by-Step Uji 1D (`T1`, `T2`, `T3`):**

- **`T1` ($d = 1.75\text{ m}$, $\overline{\text{RSSI}} = -74.5450\text{ dBm}$)**:
  - *Model Final* ($\text{RSSI}_{0,1} = -71.9053$, $n_1 = 0.7885$): $\hat{d} = 10^{(-71.9053 - (-74.5450)) / (10 \times 0.7885)} = 10^{0.3348} = 2.1617\text{ m}$ (**`2.16 m`**), galat $e = |2.1617 - 1.75| = 0.4117\text{ m}$ (**`0.41 m`**).
  - *Ruang Bebas* ($\text{RSSI}_0 = -71.5395$, $n = 2.000$): $\hat{d} = 10^{(-71.5395 - (-74.5450)) / 20.0} = 10^{0.1503} = 1.4134\text{ m}$ (**`1.41 m`**), galat $e = |1.4134 - 1.75| = 0.3366\text{ m}$ (**`0.34 m`**).
- **`T2` ($d = 2.50\text{ m}$, $\overline{\text{RSSI}} = -74.4949\text{ dBm}$)**:
  - *Model Final* ($\text{RSSI}_{0,1} = -71.9053$, $n_1 = 0.7885$): $\hat{d} = 10^{(-71.9053 - (-74.4949)) / (10 \times 0.7885)} = 10^{0.3284} = 2.1303\text{ m}$ (**`2.13 m`**), galat $e = |2.1303 - 2.50| = 0.3697\text{ m}$ (**`0.37 m`**).
  - *Ruang Bebas* ($\text{RSSI}_0 = -71.5395$, $n = 2.000$): $\hat{d} = 10^{(-71.5395 - (-74.4949)) / 20.0} = 10^{0.1478} = 1.4053\text{ m}$ (**`1.41 m`**), galat $e = |1.4053 - 2.50| = 1.0947\text{ m}$ (**`1.09 m`**).
- **`T3` ($d = 3.25\text{ m}$, $\overline{\text{RSSI}} = -74.0780\text{ dBm}$)**:
  - *Model Final* ($\text{RSSI}_{0,1} = -71.9053$, $n_1 = 0.7885$): $\hat{d} = 10^{(-71.9053 - (-74.0780)) / (10 \times 0.7885)} = 10^{0.2756} = 1.8861\text{ m}$ (**`1.89 m`**), galat $e = |1.8861 - 3.25| = 1.3639\text{ m}$ (**`1.36 m`**).
  - *Ruang Bebas* ($\text{RSSI}_0 = -71.5395$, $n = 2.000$): $\hat{d} = 10^{(-71.5395 - (-74.0780)) / 20.0} = 10^{0.1269} = 1.3394\text{ m}$ (**`1.34 m`**), galat $e = |1.3394 - 3.25| = 1.9106\text{ m}$ (**`1.91 m`**).

![Perbandingan Jarak Prediksi vs Aktual dan Galat Radial](../charts/antena1_distance_prediction_and_1d_tests.png)

## 4. Implikasi Teknis untuk Tahap Selanjutnya (`calibrate_ldpl.py` & Antena 2–3)
1. **Penyesuaian Batas Validasi `src/config.py` / `calibration.py`**: Dengan kabel koaksial $5\text{ m}$, posisi *tag* di atas *part* baja ($z_{\text{tag}} \approx 0{,}30\text{ m}$), dan lingkungan bengkel berlogam (*waveguide effect*), parameter terukur Antena 1 adalah $\text{RSSI}_{0,1} = -71{,}91\text{ dBm}$ (`-71.9053 dBm`) dan $n_1 = 0{,}788$ (`0.7885`). Batas validasi keras di `src/config.py` (`n in [1.5, 4.0]`, `RSSI_0 in [-60.0, -25.0]`) perlu disesuaikan sebelum pembuatan bundle lapangan akhir.
2. **Konsistensi Antena 2 & 3**: Lanjutkan kalibrasi Antena 2 & Antena 3 menggunakan posisi *tag carrier* yang sama (di atas *part*, menghadap ke atas, $z_{\text{tag}} \approx 0{,}30\text{ m}$) pada 6 jarak (`1.00, 1.50, 2.00, 2.50, 3.00, 4.00 m`) setelah memastikan tripod Antena 3 kembali di `(3,60, 6,80)`.

## 5. Lampiran Data Mentah Lengkap Per Segmen Eksperimen & Kalibrasi

> Setiap blok lipat (`<details>`) di bawah memuat **100% baris observasi mentah** dari database PostgreSQL (`rfid_raw_observations`, `epc = E280689400004035E34544F1`, `antenna_port = 1`) untuk segmen terkait. Data di luar segmen (transisi pergeseran palet) tersimpan lengkap pada [raw_antena1_transition_only.csv](../datasets/raw_antena1_transition_only.csv) dan [raw_antena1_full_timeline_1255_1502_wita.csv](../datasets/raw_antena1_full_timeline_1255_1502_wita.csv).

<details>
<summary><b>O1</b> [TIDAK_DIGUNAKAN] — 1.00 m — Rebah mendatar di atas flens part (sampel representatif 13:00–13:01) | 13:00:00–13:01:00 WITA | N = 332 | tmean = -75.74 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 13:00:00` | `2026-11-16 05:00:00` | `-76.60` | `` | `1` |
| 2 | `2026-11-16 13:00:00` | `2026-11-16 05:00:00` | `-75.30` | `` | `1` |
| 3 | `2026-11-16 13:00:00` | `2026-11-16 05:00:00` | `-78.50` | `` | `1` |
| 4 | `2026-11-16 13:00:00` | `2026-11-16 05:00:00` | `-77.80` | `` | `1` |
| 5 | `2026-11-16 13:00:02` | `2026-11-16 05:00:02` | `-78.60` | `` | `1` |
| 6 | `2026-11-16 13:00:02` | `2026-11-16 05:00:02` | `-79.20` | `` | `1` |
| 7 | `2026-11-16 13:00:02` | `2026-11-16 05:00:02` | `-74.90` | `` | `1` |
| 8 | `2026-11-16 13:00:03` | `2026-11-16 05:00:03` | `-74.90` | `` | `1` |
| 9 | `2026-11-16 13:00:03` | `2026-11-16 05:00:03` | `-74.90` | `` | `1` |
| 10 | `2026-11-16 13:00:03` | `2026-11-16 05:00:03` | `-79.30` | `` | `1` |
| 11 | `2026-11-16 13:00:03` | `2026-11-16 05:00:03` | `-75.70` | `` | `1` |
| 12 | `2026-11-16 13:00:03` | `2026-11-16 05:00:03` | `-76.40` | `` | `1` |
| 13 | `2026-11-16 13:00:03` | `2026-11-16 05:00:03` | `-75.30` | `` | `1` |
| 14 | `2026-11-16 13:00:03` | `2026-11-16 05:00:03` | `-75.00` | `` | `1` |
| 15 | `2026-11-16 13:00:03` | `2026-11-16 05:00:03` | `-75.10` | `` | `1` |
| 16 | `2026-11-16 13:00:03` | `2026-11-16 05:00:03` | `-75.20` | `` | `1` |
| 17 | `2026-11-16 13:00:04` | `2026-11-16 05:00:04` | `-75.20` | `` | `1` |
| 18 | `2026-11-16 13:00:04` | `2026-11-16 05:00:04` | `-75.00` | `` | `1` |
| 19 | `2026-11-16 13:00:04` | `2026-11-16 05:00:04` | `-75.00` | `` | `1` |
| 20 | `2026-11-16 13:00:04` | `2026-11-16 05:00:04` | `-78.20` | `` | `1` |
| 21 | `2026-11-16 13:00:04` | `2026-11-16 05:00:04` | `-78.10` | `` | `1` |
| 22 | `2026-11-16 13:00:04` | `2026-11-16 05:00:04` | `-78.00` | `` | `1` |
| 23 | `2026-11-16 13:00:05` | `2026-11-16 05:00:05` | `-75.20` | `` | `1` |
| 24 | `2026-11-16 13:00:05` | `2026-11-16 05:00:05` | `-79.00` | `` | `1` |
| 25 | `2026-11-16 13:00:05` | `2026-11-16 05:00:05` | `-75.90` | `` | `1` |
| 26 | `2026-11-16 13:00:05` | `2026-11-16 05:00:05` | `-75.00` | `` | `1` |
| 27 | `2026-11-16 13:00:05` | `2026-11-16 05:00:05` | `-75.70` | `` | `1` |
| 28 | `2026-11-16 13:00:05` | `2026-11-16 05:00:05` | `-75.80` | `` | `1` |
| 29 | `2026-11-16 13:00:05` | `2026-11-16 05:00:05` | `-75.20` | `` | `1` |
| 30 | `2026-11-16 13:00:06` | `2026-11-16 05:00:06` | `-75.50` | `` | `1` |
| 31 | `2026-11-16 13:00:06` | `2026-11-16 05:00:06` | `-75.30` | `` | `1` |
| 32 | `2026-11-16 13:00:06` | `2026-11-16 05:00:06` | `-75.50` | `` | `1` |
| 33 | `2026-11-16 13:00:06` | `2026-11-16 05:00:06` | `-75.00` | `` | `1` |
| 34 | `2026-11-16 13:00:06` | `2026-11-16 05:00:06` | `-80.10` | `` | `1` |
| 35 | `2026-11-16 13:00:06` | `2026-11-16 05:00:06` | `-79.20` | `` | `1` |
| 36 | `2026-11-16 13:00:06` | `2026-11-16 05:00:06` | `-75.30` | `` | `1` |
| 37 | `2026-11-16 13:00:06` | `2026-11-16 05:00:06` | `-75.40` | `` | `1` |
| 38 | `2026-11-16 13:00:07` | `2026-11-16 05:00:07` | `-79.70` | `` | `1` |
| 39 | `2026-11-16 13:00:07` | `2026-11-16 05:00:07` | `-75.50` | `` | `1` |
| 40 | `2026-11-16 13:00:07` | `2026-11-16 05:00:07` | `-75.60` | `` | `1` |
| 41 | `2026-11-16 13:00:07` | `2026-11-16 05:00:07` | `-75.60` | `` | `1` |
| 42 | `2026-11-16 13:00:08` | `2026-11-16 05:00:08` | `-78.90` | `` | `1` |
| 43 | `2026-11-16 13:00:08` | `2026-11-16 05:00:08` | `-79.70` | `` | `1` |
| 44 | `2026-11-16 13:00:08` | `2026-11-16 05:00:08` | `-79.10` | `` | `1` |
| 45 | `2026-11-16 13:00:08` | `2026-11-16 05:00:08` | `-76.50` | `` | `1` |
| 46 | `2026-11-16 13:00:08` | `2026-11-16 05:00:08` | `-79.50` | `` | `1` |
| 47 | `2026-11-16 13:00:08` | `2026-11-16 05:00:08` | `-77.20` | `` | `1` |
| 48 | `2026-11-16 13:00:09` | `2026-11-16 05:00:09` | `-74.50` | `` | `1` |
| 49 | `2026-11-16 13:00:09` | `2026-11-16 05:00:09` | `-75.10` | `` | `1` |
| 50 | `2026-11-16 13:00:09` | `2026-11-16 05:00:09` | `-79.10` | `` | `1` |
| 51 | `2026-11-16 13:00:09` | `2026-11-16 05:00:09` | `-75.60` | `` | `1` |
| 52 | `2026-11-16 13:00:09` | `2026-11-16 05:00:09` | `-76.40` | `` | `1` |
| 53 | `2026-11-16 13:00:09` | `2026-11-16 05:00:09` | `-74.50` | `` | `1` |
| 54 | `2026-11-16 13:00:10` | `2026-11-16 05:00:10` | `-78.70` | `` | `1` |
| 55 | `2026-11-16 13:00:12` | `2026-11-16 05:00:12` | `-74.80` | `` | `1` |
| 56 | `2026-11-16 13:00:12` | `2026-11-16 05:00:12` | `-77.80` | `` | `1` |
| 57 | `2026-11-16 13:00:12` | `2026-11-16 05:00:12` | `-75.60` | `` | `1` |
| 58 | `2026-11-16 13:00:12` | `2026-11-16 05:00:12` | `-74.80` | `` | `1` |
| 59 | `2026-11-16 13:00:13` | `2026-11-16 05:00:13` | `-76.20` | `` | `1` |
| 60 | `2026-11-16 13:00:13` | `2026-11-16 05:00:13` | `-75.00` | `` | `1` |
| 61 | `2026-11-16 13:00:13` | `2026-11-16 05:00:13` | `-75.00` | `` | `1` |
| 62 | `2026-11-16 13:00:13` | `2026-11-16 05:00:13` | `-75.00` | `` | `1` |
| 63 | `2026-11-16 13:00:13` | `2026-11-16 05:00:13` | `-76.00` | `` | `1` |
| 64 | `2026-11-16 13:00:13` | `2026-11-16 05:00:13` | `-76.10` | `` | `1` |
| 65 | `2026-11-16 13:00:13` | `2026-11-16 05:00:13` | `-79.70` | `` | `1` |
| 66 | `2026-11-16 13:00:14` | `2026-11-16 05:00:14` | `-74.90` | `` | `1` |
| 67 | `2026-11-16 13:00:14` | `2026-11-16 05:00:14` | `-75.00` | `` | `1` |
| 68 | `2026-11-16 13:00:14` | `2026-11-16 05:00:14` | `-75.00` | `` | `1` |
| 69 | `2026-11-16 13:00:14` | `2026-11-16 05:00:14` | `-75.00` | `` | `1` |
| 70 | `2026-11-16 13:00:14` | `2026-11-16 05:00:14` | `-75.20` | `` | `1` |
| 71 | `2026-11-16 13:00:14` | `2026-11-16 05:00:14` | `-75.00` | `` | `1` |
| 72 | `2026-11-16 13:00:14` | `2026-11-16 05:00:14` | `-75.10` | `` | `1` |
| 73 | `2026-11-16 13:00:14` | `2026-11-16 05:00:14` | `-75.10` | `` | `1` |
| 74 | `2026-11-16 13:00:15` | `2026-11-16 05:00:15` | `-75.60` | `` | `1` |
| 75 | `2026-11-16 13:00:15` | `2026-11-16 05:00:15` | `-76.40` | `` | `1` |
| 76 | `2026-11-16 13:00:15` | `2026-11-16 05:00:15` | `-75.10` | `` | `1` |
| 77 | `2026-11-16 13:00:15` | `2026-11-16 05:00:15` | `-75.70` | `` | `1` |
| 78 | `2026-11-16 13:00:15` | `2026-11-16 05:00:15` | `-78.50` | `` | `1` |
| 79 | `2026-11-16 13:00:16` | `2026-11-16 05:00:16` | `-75.60` | `` | `1` |
| 80 | `2026-11-16 13:00:16` | `2026-11-16 05:00:16` | `-75.70` | `` | `1` |
| 81 | `2026-11-16 13:00:16` | `2026-11-16 05:00:16` | `-75.60` | `` | `1` |
| 82 | `2026-11-16 13:00:16` | `2026-11-16 05:00:16` | `-75.60` | `` | `1` |
| 83 | `2026-11-16 13:00:16` | `2026-11-16 05:00:16` | `-75.60` | `` | `1` |
| 84 | `2026-11-16 13:00:16` | `2026-11-16 05:00:16` | `-75.90` | `` | `1` |
| 85 | `2026-11-16 13:00:16` | `2026-11-16 05:00:16` | `-75.80` | `` | `1` |
| 86 | `2026-11-16 13:00:16` | `2026-11-16 05:00:16` | `-75.70` | `` | `1` |
| 87 | `2026-11-16 13:00:17` | `2026-11-16 05:00:17` | `-75.60` | `` | `1` |
| 88 | `2026-11-16 13:00:17` | `2026-11-16 05:00:17` | `-75.50` | `` | `1` |
| 89 | `2026-11-16 13:00:17` | `2026-11-16 05:00:17` | `-75.60` | `` | `1` |
| 90 | `2026-11-16 13:00:17` | `2026-11-16 05:00:17` | `-78.60` | `` | `1` |
| 91 | `2026-11-16 13:00:17` | `2026-11-16 05:00:17` | `-75.70` | `` | `1` |
| 92 | `2026-11-16 13:00:17` | `2026-11-16 05:00:17` | `-79.00` | `` | `1` |
| 93 | `2026-11-16 13:00:17` | `2026-11-16 05:00:17` | `-75.70` | `` | `1` |
| 94 | `2026-11-16 13:00:17` | `2026-11-16 05:00:17` | `-75.60` | `` | `1` |
| 95 | `2026-11-16 13:00:18` | `2026-11-16 05:00:18` | `-79.10` | `` | `1` |
| 96 | `2026-11-16 13:00:18` | `2026-11-16 05:00:18` | `-75.60` | `` | `1` |
| 97 | `2026-11-16 13:00:18` | `2026-11-16 05:00:18` | `-75.30` | `` | `1` |
| 98 | `2026-11-16 13:00:18` | `2026-11-16 05:00:18` | `-75.30` | `` | `1` |
| 99 | `2026-11-16 13:00:18` | `2026-11-16 05:00:18` | `-74.60` | `` | `1` |
| 100 | `2026-11-16 13:00:18` | `2026-11-16 05:00:18` | `-75.10` | `` | `1` |
| 101 | `2026-11-16 13:00:18` | `2026-11-16 05:00:18` | `-75.20` | `` | `1` |
| 102 | `2026-11-16 13:00:18` | `2026-11-16 05:00:18` | `-75.60` | `` | `1` |
| 103 | `2026-11-16 13:00:19` | `2026-11-16 05:00:19` | `-75.10` | `` | `1` |
| 104 | `2026-11-16 13:00:19` | `2026-11-16 05:00:19` | `-75.10` | `` | `1` |
| 105 | `2026-11-16 13:00:19` | `2026-11-16 05:00:19` | `-75.10` | `` | `1` |
| 106 | `2026-11-16 13:00:19` | `2026-11-16 05:00:19` | `-75.40` | `` | `1` |
| 107 | `2026-11-16 13:00:19` | `2026-11-16 05:00:19` | `-75.40` | `` | `1` |
| 108 | `2026-11-16 13:00:19` | `2026-11-16 05:00:19` | `-75.20` | `` | `1` |
| 109 | `2026-11-16 13:00:19` | `2026-11-16 05:00:19` | `-75.20` | `` | `1` |
| 110 | `2026-11-16 13:00:19` | `2026-11-16 05:00:19` | `-75.30` | `` | `1` |
| 111 | `2026-11-16 13:00:20` | `2026-11-16 05:00:20` | `-79.20` | `` | `1` |
| 112 | `2026-11-16 13:00:20` | `2026-11-16 05:00:20` | `-75.10` | `` | `1` |
| 113 | `2026-11-16 13:00:20` | `2026-11-16 05:00:20` | `-75.00` | `` | `1` |
| 114 | `2026-11-16 13:00:20` | `2026-11-16 05:00:20` | `-75.40` | `` | `1` |
| 115 | `2026-11-16 13:00:20` | `2026-11-16 05:00:20` | `-78.40` | `` | `1` |
| 116 | `2026-11-16 13:00:21` | `2026-11-16 05:00:21` | `-75.20` | `` | `1` |
| 117 | `2026-11-16 13:00:21` | `2026-11-16 05:00:21` | `-75.30` | `` | `1` |
| 118 | `2026-11-16 13:00:21` | `2026-11-16 05:00:21` | `-75.40` | `` | `1` |
| 119 | `2026-11-16 13:00:21` | `2026-11-16 05:00:21` | `-75.40` | `` | `1` |
| 120 | `2026-11-16 13:00:21` | `2026-11-16 05:00:21` | `-75.20` | `` | `1` |
| 121 | `2026-11-16 13:00:21` | `2026-11-16 05:00:21` | `-75.40` | `` | `1` |
| 122 | `2026-11-16 13:00:21` | `2026-11-16 05:00:21` | `-75.10` | `` | `1` |
| 123 | `2026-11-16 13:00:21` | `2026-11-16 05:00:21` | `-79.70` | `` | `1` |
| 124 | `2026-11-16 13:00:22` | `2026-11-16 05:00:22` | `-77.40` | `` | `1` |
| 125 | `2026-11-16 13:00:22` | `2026-11-16 05:00:22` | `-75.30` | `` | `1` |
| 126 | `2026-11-16 13:00:22` | `2026-11-16 05:00:22` | `-79.60` | `` | `1` |
| 127 | `2026-11-16 13:00:22` | `2026-11-16 05:00:22` | `-75.40` | `` | `1` |
| 128 | `2026-11-16 13:00:22` | `2026-11-16 05:00:22` | `-75.50` | `` | `1` |
| 129 | `2026-11-16 13:00:22` | `2026-11-16 05:00:22` | `-75.30` | `` | `1` |
| 130 | `2026-11-16 13:00:22` | `2026-11-16 05:00:22` | `-75.30` | `` | `1` |
| 131 | `2026-11-16 13:00:23` | `2026-11-16 05:00:23` | `-75.30` | `` | `1` |
| 132 | `2026-11-16 13:00:23` | `2026-11-16 05:00:23` | `-75.50` | `` | `1` |
| 133 | `2026-11-16 13:00:23` | `2026-11-16 05:00:23` | `-75.30` | `` | `1` |
| 134 | `2026-11-16 13:00:23` | `2026-11-16 05:00:23` | `-75.40` | `` | `1` |
| 135 | `2026-11-16 13:00:23` | `2026-11-16 05:00:23` | `-75.40` | `` | `1` |
| 136 | `2026-11-16 13:00:23` | `2026-11-16 05:00:23` | `-75.50` | `` | `1` |
| 137 | `2026-11-16 13:00:23` | `2026-11-16 05:00:23` | `-75.30` | `` | `1` |
| 138 | `2026-11-16 13:00:23` | `2026-11-16 05:00:23` | `-75.50` | `` | `1` |
| 139 | `2026-11-16 13:00:24` | `2026-11-16 05:00:24` | `-79.00` | `` | `1` |
| 140 | `2026-11-16 13:00:24` | `2026-11-16 05:00:24` | `-79.80` | `` | `1` |
| 141 | `2026-11-16 13:00:24` | `2026-11-16 05:00:24` | `-75.70` | `` | `1` |
| 142 | `2026-11-16 13:00:24` | `2026-11-16 05:00:24` | `-75.30` | `` | `1` |
| 143 | `2026-11-16 13:00:25` | `2026-11-16 05:00:25` | `-77.60` | `` | `1` |
| 144 | `2026-11-16 13:00:25` | `2026-11-16 05:00:25` | `-78.20` | `` | `1` |
| 145 | `2026-11-16 13:00:25` | `2026-11-16 05:00:25` | `-81.30` | `` | `1` |
| 146 | `2026-11-16 13:00:25` | `2026-11-16 05:00:25` | `-77.30` | `` | `1` |
| 147 | `2026-11-16 13:00:27` | `2026-11-16 05:00:27` | `-77.70` | `` | `1` |
| 148 | `2026-11-16 13:00:27` | `2026-11-16 05:00:27` | `-78.80` | `` | `1` |
| 149 | `2026-11-16 13:00:27` | `2026-11-16 05:00:27` | `-75.60` | `` | `1` |
| 150 | `2026-11-16 13:00:27` | `2026-11-16 05:00:27` | `-77.70` | `` | `1` |
| 151 | `2026-11-16 13:00:28` | `2026-11-16 05:00:28` | `-75.10` | `` | `1` |
| 152 | `2026-11-16 13:00:28` | `2026-11-16 05:00:28` | `-75.00` | `` | `1` |
| 153 | `2026-11-16 13:00:28` | `2026-11-16 05:00:28` | `-76.00` | `` | `1` |
| 154 | `2026-11-16 13:00:28` | `2026-11-16 05:00:28` | `-74.80` | `` | `1` |
| 155 | `2026-11-16 13:00:28` | `2026-11-16 05:00:28` | `-74.90` | `` | `1` |
| 156 | `2026-11-16 13:00:28` | `2026-11-16 05:00:28` | `-75.00` | `` | `1` |
| 157 | `2026-11-16 13:00:28` | `2026-11-16 05:00:28` | `-75.30` | `` | `1` |
| 158 | `2026-11-16 13:00:28` | `2026-11-16 05:00:28` | `-74.90` | `` | `1` |
| 159 | `2026-11-16 13:00:28` | `2026-11-16 05:00:28` | `-74.80` | `` | `1` |
| 160 | `2026-11-16 13:00:29` | `2026-11-16 05:00:29` | `-75.00` | `` | `1` |
| 161 | `2026-11-16 13:00:29` | `2026-11-16 05:00:29` | `-75.40` | `` | `1` |
| 162 | `2026-11-16 13:00:29` | `2026-11-16 05:00:29` | `-75.30` | `` | `1` |
| 163 | `2026-11-16 13:00:29` | `2026-11-16 05:00:29` | `-75.10` | `` | `1` |
| 164 | `2026-11-16 13:00:29` | `2026-11-16 05:00:29` | `-77.30` | `` | `1` |
| 165 | `2026-11-16 13:00:29` | `2026-11-16 05:00:29` | `-78.20` | `` | `1` |
| 166 | `2026-11-16 13:00:30` | `2026-11-16 05:00:30` | `-75.90` | `` | `1` |
| 167 | `2026-11-16 13:00:30` | `2026-11-16 05:00:30` | `-75.70` | `` | `1` |
| 168 | `2026-11-16 13:00:30` | `2026-11-16 05:00:30` | `-77.50` | `` | `1` |
| 169 | `2026-11-16 13:00:30` | `2026-11-16 05:00:30` | `-79.30` | `` | `1` |
| 170 | `2026-11-16 13:00:30` | `2026-11-16 05:00:30` | `-75.60` | `` | `1` |
| 171 | `2026-11-16 13:00:30` | `2026-11-16 05:00:30` | `-76.30` | `` | `1` |
| 172 | `2026-11-16 13:00:30` | `2026-11-16 05:00:30` | `-75.60` | `` | `1` |
| 173 | `2026-11-16 13:00:31` | `2026-11-16 05:00:31` | `-75.60` | `` | `1` |
| 174 | `2026-11-16 13:00:31` | `2026-11-16 05:00:31` | `-75.90` | `` | `1` |
| 175 | `2026-11-16 13:00:31` | `2026-11-16 05:00:31` | `-75.70` | `` | `1` |
| 176 | `2026-11-16 13:00:31` | `2026-11-16 05:00:31` | `-75.70` | `` | `1` |
| 177 | `2026-11-16 13:00:31` | `2026-11-16 05:00:31` | `-75.60` | `` | `1` |
| 178 | `2026-11-16 13:00:31` | `2026-11-16 05:00:31` | `-75.80` | `` | `1` |
| 179 | `2026-11-16 13:00:31` | `2026-11-16 05:00:31` | `-76.00` | `` | `1` |
| 180 | `2026-11-16 13:00:31` | `2026-11-16 05:00:31` | `-75.70` | `` | `1` |
| 181 | `2026-11-16 13:00:31` | `2026-11-16 05:00:31` | `-75.50` | `` | `1` |
| 182 | `2026-11-16 13:00:32` | `2026-11-16 05:00:32` | `-75.50` | `` | `1` |
| 183 | `2026-11-16 13:00:32` | `2026-11-16 05:00:32` | `-75.40` | `` | `1` |
| 184 | `2026-11-16 13:00:32` | `2026-11-16 05:00:32` | `-77.70` | `` | `1` |
| 185 | `2026-11-16 13:00:32` | `2026-11-16 05:00:32` | `-75.30` | `` | `1` |
| 186 | `2026-11-16 13:00:32` | `2026-11-16 05:00:32` | `-79.70` | `` | `1` |
| 187 | `2026-11-16 13:00:32` | `2026-11-16 05:00:32` | `-75.40` | `` | `1` |
| 188 | `2026-11-16 13:00:32` | `2026-11-16 05:00:32` | `-79.60` | `` | `1` |
| 189 | `2026-11-16 13:00:33` | `2026-11-16 05:00:33` | `-75.30` | `` | `1` |
| 190 | `2026-11-16 13:00:33` | `2026-11-16 05:00:33` | `-75.40` | `` | `1` |
| 191 | `2026-11-16 13:00:33` | `2026-11-16 05:00:33` | `-75.40` | `` | `1` |
| 192 | `2026-11-16 13:00:33` | `2026-11-16 05:00:33` | `-75.40` | `` | `1` |
| 193 | `2026-11-16 13:00:33` | `2026-11-16 05:00:33` | `-75.40` | `` | `1` |
| 194 | `2026-11-16 13:00:33` | `2026-11-16 05:00:33` | `-75.60` | `` | `1` |
| 195 | `2026-11-16 13:00:33` | `2026-11-16 05:00:33` | `-75.20` | `` | `1` |
| 196 | `2026-11-16 13:00:33` | `2026-11-16 05:00:33` | `-75.30` | `` | `1` |
| 197 | `2026-11-16 13:00:33` | `2026-11-16 05:00:33` | `-75.30` | `` | `1` |
| 198 | `2026-11-16 13:00:34` | `2026-11-16 05:00:34` | `-75.60` | `` | `1` |
| 199 | `2026-11-16 13:00:34` | `2026-11-16 05:00:34` | `-75.60` | `` | `1` |
| 200 | `2026-11-16 13:00:34` | `2026-11-16 05:00:34` | `-78.90` | `` | `1` |
| 201 | `2026-11-16 13:00:34` | `2026-11-16 05:00:34` | `-75.70` | `` | `1` |
| 202 | `2026-11-16 13:00:35` | `2026-11-16 05:00:35` | `-78.10` | `` | `1` |
| 203 | `2026-11-16 13:00:35` | `2026-11-16 05:00:35` | `-78.70` | `` | `1` |
| 204 | `2026-11-16 13:00:35` | `2026-11-16 05:00:35` | `-77.50` | `` | `1` |
| 205 | `2026-11-16 13:00:35` | `2026-11-16 05:00:35` | `-79.70` | `` | `1` |
| 206 | `2026-11-16 13:00:36` | `2026-11-16 05:00:36` | `-78.20` | `` | `1` |
| 207 | `2026-11-16 13:00:36` | `2026-11-16 05:00:36` | `-76.20` | `` | `1` |
| 208 | `2026-11-16 13:00:36` | `2026-11-16 05:00:36` | `-76.90` | `` | `1` |
| 209 | `2026-11-16 13:00:36` | `2026-11-16 05:00:36` | `-79.70` | `` | `1` |
| 210 | `2026-11-16 13:00:38` | `2026-11-16 05:00:38` | `-78.80` | `` | `1` |
| 211 | `2026-11-16 13:00:38` | `2026-11-16 05:00:38` | `-74.40` | `` | `1` |
| 212 | `2026-11-16 13:00:39` | `2026-11-16 05:00:39` | `-75.30` | `` | `1` |
| 213 | `2026-11-16 13:00:39` | `2026-11-16 05:00:39` | `-76.10` | `` | `1` |
| 214 | `2026-11-16 13:00:39` | `2026-11-16 05:00:39` | `-75.10` | `` | `1` |
| 215 | `2026-11-16 13:00:39` | `2026-11-16 05:00:39` | `-79.10` | `` | `1` |
| 216 | `2026-11-16 13:00:39` | `2026-11-16 05:00:39` | `-78.40` | `` | `1` |
| 217 | `2026-11-16 13:00:39` | `2026-11-16 05:00:39` | `-75.20` | `` | `1` |
| 218 | `2026-11-16 13:00:40` | `2026-11-16 05:00:40` | `-75.20` | `` | `1` |
| 219 | `2026-11-16 13:00:40` | `2026-11-16 05:00:40` | `-75.00` | `` | `1` |
| 220 | `2026-11-16 13:00:40` | `2026-11-16 05:00:40` | `-75.00` | `` | `1` |
| 221 | `2026-11-16 13:00:40` | `2026-11-16 05:00:40` | `-74.90` | `` | `1` |
| 222 | `2026-11-16 13:00:40` | `2026-11-16 05:00:40` | `-75.00` | `` | `1` |
| 223 | `2026-11-16 13:00:40` | `2026-11-16 05:00:40` | `-75.00` | `` | `1` |
| 224 | `2026-11-16 13:00:41` | `2026-11-16 05:00:41` | `-75.70` | `` | `1` |
| 225 | `2026-11-16 13:00:41` | `2026-11-16 05:00:41` | `-77.80` | `` | `1` |
| 226 | `2026-11-16 13:00:41` | `2026-11-16 05:00:41` | `-76.60` | `` | `1` |
| 227 | `2026-11-16 13:00:41` | `2026-11-16 05:00:41` | `-79.70` | `` | `1` |
| 228 | `2026-11-16 13:00:41` | `2026-11-16 05:00:41` | `-78.80` | `` | `1` |
| 229 | `2026-11-16 13:00:41` | `2026-11-16 05:00:41` | `-75.60` | `` | `1` |
| 230 | `2026-11-16 13:00:41` | `2026-11-16 05:00:41` | `-75.90` | `` | `1` |
| 231 | `2026-11-16 13:00:42` | `2026-11-16 05:00:42` | `-75.80` | `` | `1` |
| 232 | `2026-11-16 13:00:42` | `2026-11-16 05:00:42` | `-75.30` | `` | `1` |
| 233 | `2026-11-16 13:00:42` | `2026-11-16 05:00:42` | `-80.00` | `` | `1` |
| 234 | `2026-11-16 13:00:42` | `2026-11-16 05:00:42` | `-75.40` | `` | `1` |
| 235 | `2026-11-16 13:00:42` | `2026-11-16 05:00:42` | `-75.60` | `` | `1` |
| 236 | `2026-11-16 13:00:42` | `2026-11-16 05:00:42` | `-75.50` | `` | `1` |
| 237 | `2026-11-16 13:00:42` | `2026-11-16 05:00:42` | `-74.90` | `` | `1` |
| 238 | `2026-11-16 13:00:42` | `2026-11-16 05:00:42` | `-80.10` | `` | `1` |
| 239 | `2026-11-16 13:00:43` | `2026-11-16 05:00:43` | `-75.10` | `` | `1` |
| 240 | `2026-11-16 13:00:43` | `2026-11-16 05:00:43` | `-75.20` | `` | `1` |
| 241 | `2026-11-16 13:00:43` | `2026-11-16 05:00:43` | `-75.10` | `` | `1` |
| 242 | `2026-11-16 13:00:43` | `2026-11-16 05:00:43` | `-75.40` | `` | `1` |
| 243 | `2026-11-16 13:00:43` | `2026-11-16 05:00:43` | `-75.30` | `` | `1` |
| 244 | `2026-11-16 13:00:43` | `2026-11-16 05:00:43` | `-75.40` | `` | `1` |
| 245 | `2026-11-16 13:00:43` | `2026-11-16 05:00:43` | `-75.00` | `` | `1` |
| 246 | `2026-11-16 13:00:44` | `2026-11-16 05:00:44` | `-78.80` | `` | `1` |
| 247 | `2026-11-16 13:00:44` | `2026-11-16 05:00:44` | `-80.10` | `` | `1` |
| 248 | `2026-11-16 13:00:45` | `2026-11-16 05:00:45` | `-78.50` | `` | `1` |
| 249 | `2026-11-16 13:00:45` | `2026-11-16 05:00:45` | `-78.00` | `` | `1` |
| 250 | `2026-11-16 13:00:47` | `2026-11-16 05:00:47` | `-79.50` | `` | `1` |
| 251 | `2026-11-16 13:00:47` | `2026-11-16 05:00:47` | `-77.40` | `` | `1` |
| 252 | `2026-11-16 13:00:47` | `2026-11-16 05:00:47` | `-74.70` | `` | `1` |
| 253 | `2026-11-16 13:00:48` | `2026-11-16 05:00:48` | `-74.90` | `` | `1` |
| 254 | `2026-11-16 13:00:48` | `2026-11-16 05:00:48` | `-79.80` | `` | `1` |
| 255 | `2026-11-16 13:00:48` | `2026-11-16 05:00:48` | `-74.90` | `` | `1` |
| 256 | `2026-11-16 13:00:48` | `2026-11-16 05:00:48` | `-75.70` | `` | `1` |
| 257 | `2026-11-16 13:00:48` | `2026-11-16 05:00:48` | `-76.30` | `` | `1` |
| 258 | `2026-11-16 13:00:48` | `2026-11-16 05:00:48` | `-75.00` | `` | `1` |
| 259 | `2026-11-16 13:00:48` | `2026-11-16 05:00:48` | `-74.80` | `` | `1` |
| 260 | `2026-11-16 13:00:49` | `2026-11-16 05:00:49` | `-75.10` | `` | `1` |
| 261 | `2026-11-16 13:00:49` | `2026-11-16 05:00:49` | `-76.80` | `` | `1` |
| 262 | `2026-11-16 13:00:49` | `2026-11-16 05:00:49` | `-76.30` | `` | `1` |
| 263 | `2026-11-16 13:00:49` | `2026-11-16 05:00:49` | `-74.70` | `` | `1` |
| 264 | `2026-11-16 13:00:49` | `2026-11-16 05:00:49` | `-75.00` | `` | `1` |
| 265 | `2026-11-16 13:00:49` | `2026-11-16 05:00:49` | `-74.90` | `` | `1` |
| 266 | `2026-11-16 13:00:49` | `2026-11-16 05:00:49` | `-74.80` | `` | `1` |
| 267 | `2026-11-16 13:00:50` | `2026-11-16 05:00:50` | `-77.50` | `` | `1` |
| 268 | `2026-11-16 13:00:50` | `2026-11-16 05:00:50` | `-76.50` | `` | `1` |
| 269 | `2026-11-16 13:00:50` | `2026-11-16 05:00:50` | `-75.70` | `` | `1` |
| 270 | `2026-11-16 13:00:50` | `2026-11-16 05:00:50` | `-78.30` | `` | `1` |
| 271 | `2026-11-16 13:00:50` | `2026-11-16 05:00:50` | `-76.10` | `` | `1` |
| 272 | `2026-11-16 13:00:50` | `2026-11-16 05:00:50` | `-75.80` | `` | `1` |
| 273 | `2026-11-16 13:00:50` | `2026-11-16 05:00:50` | `-75.80` | `` | `1` |
| 274 | `2026-11-16 13:00:51` | `2026-11-16 05:00:51` | `-79.40` | `` | `1` |
| 275 | `2026-11-16 13:00:51` | `2026-11-16 05:00:51` | `-75.40` | `` | `1` |
| 276 | `2026-11-16 13:00:51` | `2026-11-16 05:00:51` | `-75.60` | `` | `1` |
| 277 | `2026-11-16 13:00:51` | `2026-11-16 05:00:51` | `-75.80` | `` | `1` |
| 278 | `2026-11-16 13:00:51` | `2026-11-16 05:00:51` | `-79.80` | `` | `1` |
| 279 | `2026-11-16 13:00:51` | `2026-11-16 05:00:51` | `-75.80` | `` | `1` |
| 280 | `2026-11-16 13:00:51` | `2026-11-16 05:00:51` | `-75.60` | `` | `1` |
| 281 | `2026-11-16 13:00:52` | `2026-11-16 05:00:52` | `-75.20` | `` | `1` |
| 282 | `2026-11-16 13:00:52` | `2026-11-16 05:00:52` | `-75.60` | `` | `1` |
| 283 | `2026-11-16 13:00:52` | `2026-11-16 05:00:52` | `-75.30` | `` | `1` |
| 284 | `2026-11-16 13:00:52` | `2026-11-16 05:00:52` | `-75.60` | `` | `1` |
| 285 | `2026-11-16 13:00:52` | `2026-11-16 05:00:52` | `-74.70` | `` | `1` |
| 286 | `2026-11-16 13:00:52` | `2026-11-16 05:00:52` | `-75.60` | `` | `1` |
| 287 | `2026-11-16 13:00:52` | `2026-11-16 05:00:52` | `-78.40` | `` | `1` |
| 288 | `2026-11-16 13:00:53` | `2026-11-16 05:00:53` | `-75.30` | `` | `1` |
| 289 | `2026-11-16 13:00:53` | `2026-11-16 05:00:53` | `-75.30` | `` | `1` |
| 290 | `2026-11-16 13:00:53` | `2026-11-16 05:00:53` | `-75.10` | `` | `1` |
| 291 | `2026-11-16 13:00:53` | `2026-11-16 05:00:53` | `-75.40` | `` | `1` |
| 292 | `2026-11-16 13:00:53` | `2026-11-16 05:00:53` | `-75.30` | `` | `1` |
| 293 | `2026-11-16 13:00:53` | `2026-11-16 05:00:53` | `-75.50` | `` | `1` |
| 294 | `2026-11-16 13:00:53` | `2026-11-16 05:00:53` | `-75.30` | `` | `1` |
| 295 | `2026-11-16 13:00:54` | `2026-11-16 05:00:54` | `-78.80` | `` | `1` |
| 296 | `2026-11-16 13:00:54` | `2026-11-16 05:00:54` | `-80.90` | `` | `1` |
| 297 | `2026-11-16 13:00:54` | `2026-11-16 05:00:54` | `-75.10` | `` | `1` |
| 298 | `2026-11-16 13:00:54` | `2026-11-16 05:00:54` | `-74.80` | `` | `1` |
| 299 | `2026-11-16 13:00:54` | `2026-11-16 05:00:54` | `-74.70` | `` | `1` |
| 300 | `2026-11-16 13:00:54` | `2026-11-16 05:00:54` | `-74.30` | `` | `1` |
| 301 | `2026-11-16 13:00:55` | `2026-11-16 05:00:55` | `-75.50` | `` | `1` |
| 302 | `2026-11-16 13:00:55` | `2026-11-16 05:00:55` | `-75.30` | `` | `1` |
| 303 | `2026-11-16 13:00:55` | `2026-11-16 05:00:55` | `-75.50` | `` | `1` |
| 304 | `2026-11-16 13:00:55` | `2026-11-16 05:00:55` | `-75.30` | `` | `1` |
| 305 | `2026-11-16 13:00:55` | `2026-11-16 05:00:55` | `-75.50` | `` | `1` |
| 306 | `2026-11-16 13:00:55` | `2026-11-16 05:00:55` | `-75.50` | `` | `1` |
| 307 | `2026-11-16 13:00:55` | `2026-11-16 05:00:55` | `-75.70` | `` | `1` |
| 308 | `2026-11-16 13:00:55` | `2026-11-16 05:00:55` | `-75.50` | `` | `1` |
| 309 | `2026-11-16 13:00:55` | `2026-11-16 05:00:55` | `-75.40` | `` | `1` |
| 310 | `2026-11-16 13:00:56` | `2026-11-16 05:00:56` | `-78.90` | `` | `1` |
| 311 | `2026-11-16 13:00:56` | `2026-11-16 05:00:56` | `-77.40` | `` | `1` |
| 312 | `2026-11-16 13:00:56` | `2026-11-16 05:00:56` | `-74.90` | `` | `1` |
| 313 | `2026-11-16 13:00:56` | `2026-11-16 05:00:56` | `-79.00` | `` | `1` |
| 314 | `2026-11-16 13:00:56` | `2026-11-16 05:00:56` | `-74.70` | `` | `1` |
| 315 | `2026-11-16 13:00:56` | `2026-11-16 05:00:56` | `-79.70` | `` | `1` |
| 316 | `2026-11-16 13:00:56` | `2026-11-16 05:00:56` | `-78.70` | `` | `1` |
| 317 | `2026-11-16 13:00:57` | `2026-11-16 05:00:57` | `-75.00` | `` | `1` |
| 318 | `2026-11-16 13:00:57` | `2026-11-16 05:00:57` | `-75.30` | `` | `1` |
| 319 | `2026-11-16 13:00:57` | `2026-11-16 05:00:57` | `-75.10` | `` | `1` |
| 320 | `2026-11-16 13:00:57` | `2026-11-16 05:00:57` | `-75.60` | `` | `1` |
| 321 | `2026-11-16 13:00:57` | `2026-11-16 05:00:57` | `-74.70` | `` | `1` |
| 322 | `2026-11-16 13:00:57` | `2026-11-16 05:00:57` | `-75.60` | `` | `1` |
| 323 | `2026-11-16 13:00:57` | `2026-11-16 05:00:57` | `-75.60` | `` | `1` |
| 324 | `2026-11-16 13:00:57` | `2026-11-16 05:00:57` | `-75.80` | `` | `1` |
| 325 | `2026-11-16 13:00:58` | `2026-11-16 05:00:58` | `-75.50` | `` | `1` |
| 326 | `2026-11-16 13:00:58` | `2026-11-16 05:00:58` | `-75.50` | `` | `1` |
| 327 | `2026-11-16 13:00:58` | `2026-11-16 05:00:58` | `-78.80` | `` | `1` |
| 328 | `2026-11-16 13:00:58` | `2026-11-16 05:00:58` | `-78.30` | `` | `1` |
| 329 | `2026-11-16 13:00:59` | `2026-11-16 05:00:59` | `-78.60` | `` | `1` |
| 330 | `2026-11-16 13:00:59` | `2026-11-16 05:00:59` | `-79.70` | `` | `1` |
| 331 | `2026-11-16 13:01:00` | `2026-11-16 05:01:00` | `-74.80` | `` | `1` |
| 332 | `2026-11-16 13:01:00` | `2026-11-16 05:01:00` | `-74.30` | `` | `1` |

</details>

<details>
<summary><b>O2</b> [TIDAK_DIGUNAKAN] — 1.00 m — Dipegang vertikal bebas di udara (uji isolasi) | 13:18:20–13:18:59 WITA | N = 264 | tmean = -68.34 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 13:18:20` | `2026-11-16 05:18:20` | `-76.90` | `` | `1` |
| 2 | `2026-11-16 13:18:20` | `2026-11-16 05:18:20` | `-77.60` | `` | `1` |
| 3 | `2026-11-16 13:18:20` | `2026-11-16 05:18:20` | `-76.00` | `` | `1` |
| 4 | `2026-11-16 13:18:20` | `2026-11-16 05:18:20` | `-77.80` | `` | `1` |
| 5 | `2026-11-16 13:18:21` | `2026-11-16 05:18:21` | `-79.00` | `` | `1` |
| 6 | `2026-11-16 13:18:21` | `2026-11-16 05:18:21` | `-76.50` | `` | `1` |
| 7 | `2026-11-16 13:18:21` | `2026-11-16 05:18:21` | `-80.00` | `` | `1` |
| 8 | `2026-11-16 13:18:21` | `2026-11-16 05:18:21` | `-80.30` | `` | `1` |
| 9 | `2026-11-16 13:18:21` | `2026-11-16 05:18:21` | `-77.60` | `` | `1` |
| 10 | `2026-11-16 13:18:21` | `2026-11-16 05:18:21` | `-77.00` | `` | `1` |
| 11 | `2026-11-16 13:18:22` | `2026-11-16 05:18:22` | `-64.10` | `` | `1` |
| 12 | `2026-11-16 13:18:22` | `2026-11-16 05:18:22` | `-69.00` | `` | `1` |
| 13 | `2026-11-16 13:18:22` | `2026-11-16 05:18:22` | `-71.80` | `` | `1` |
| 14 | `2026-11-16 13:18:22` | `2026-11-16 05:18:22` | `-75.60` | `` | `1` |
| 15 | `2026-11-16 13:18:22` | `2026-11-16 05:18:22` | `-64.50` | `` | `1` |
| 16 | `2026-11-16 13:18:23` | `2026-11-16 05:18:23` | `-62.20` | `` | `1` |
| 17 | `2026-11-16 13:18:23` | `2026-11-16 05:18:23` | `-62.70` | `` | `1` |
| 18 | `2026-11-16 13:18:23` | `2026-11-16 05:18:23` | `-63.70` | `` | `1` |
| 19 | `2026-11-16 13:18:23` | `2026-11-16 05:18:23` | `-63.00` | `` | `1` |
| 20 | `2026-11-16 13:18:23` | `2026-11-16 05:18:23` | `-67.00` | `` | `1` |
| 21 | `2026-11-16 13:18:23` | `2026-11-16 05:18:23` | `-61.40` | `` | `1` |
| 22 | `2026-11-16 13:18:23` | `2026-11-16 05:18:23` | `-62.10` | `` | `1` |
| 23 | `2026-11-16 13:18:24` | `2026-11-16 05:18:24` | `-63.00` | `` | `1` |
| 24 | `2026-11-16 13:18:24` | `2026-11-16 05:18:24` | `-62.10` | `` | `1` |
| 25 | `2026-11-16 13:18:24` | `2026-11-16 05:18:24` | `-59.80` | `` | `1` |
| 26 | `2026-11-16 13:18:24` | `2026-11-16 05:18:24` | `-60.80` | `` | `1` |
| 27 | `2026-11-16 13:18:24` | `2026-11-16 05:18:24` | `-61.50` | `` | `1` |
| 28 | `2026-11-16 13:18:24` | `2026-11-16 05:18:24` | `-62.60` | `` | `1` |
| 29 | `2026-11-16 13:18:24` | `2026-11-16 05:18:24` | `-59.20` | `` | `1` |
| 30 | `2026-11-16 13:18:25` | `2026-11-16 05:18:25` | `-64.80` | `` | `1` |
| 31 | `2026-11-16 13:18:25` | `2026-11-16 05:18:25` | `-64.00` | `` | `1` |
| 32 | `2026-11-16 13:18:25` | `2026-11-16 05:18:25` | `-63.60` | `` | `1` |
| 33 | `2026-11-16 13:18:25` | `2026-11-16 05:18:25` | `-64.10` | `` | `1` |
| 34 | `2026-11-16 13:18:25` | `2026-11-16 05:18:25` | `-63.80` | `` | `1` |
| 35 | `2026-11-16 13:18:25` | `2026-11-16 05:18:25` | `-63.20` | `` | `1` |
| 36 | `2026-11-16 13:18:25` | `2026-11-16 05:18:25` | `-65.70` | `` | `1` |
| 37 | `2026-11-16 13:18:26` | `2026-11-16 05:18:26` | `-62.80` | `` | `1` |
| 38 | `2026-11-16 13:18:26` | `2026-11-16 05:18:26` | `-62.20` | `` | `1` |
| 39 | `2026-11-16 13:18:26` | `2026-11-16 05:18:26` | `-64.10` | `` | `1` |
| 40 | `2026-11-16 13:18:26` | `2026-11-16 05:18:26` | `-63.00` | `` | `1` |
| 41 | `2026-11-16 13:18:26` | `2026-11-16 05:18:26` | `-63.10` | `` | `1` |
| 42 | `2026-11-16 13:18:26` | `2026-11-16 05:18:26` | `-63.30` | `` | `1` |
| 43 | `2026-11-16 13:18:26` | `2026-11-16 05:18:26` | `-63.10` | `` | `1` |
| 44 | `2026-11-16 13:18:27` | `2026-11-16 05:18:27` | `-64.10` | `` | `1` |
| 45 | `2026-11-16 13:18:27` | `2026-11-16 05:18:27` | `-63.30` | `` | `1` |
| 46 | `2026-11-16 13:18:27` | `2026-11-16 05:18:27` | `-65.30` | `` | `1` |
| 47 | `2026-11-16 13:18:27` | `2026-11-16 05:18:27` | `-64.30` | `` | `1` |
| 48 | `2026-11-16 13:18:27` | `2026-11-16 05:18:27` | `-63.10` | `` | `1` |
| 49 | `2026-11-16 13:18:27` | `2026-11-16 05:18:27` | `-63.80` | `` | `1` |
| 50 | `2026-11-16 13:18:27` | `2026-11-16 05:18:27` | `-64.10` | `` | `1` |
| 51 | `2026-11-16 13:18:28` | `2026-11-16 05:18:28` | `-68.20` | `` | `1` |
| 52 | `2026-11-16 13:18:28` | `2026-11-16 05:18:28` | `-66.40` | `` | `1` |
| 53 | `2026-11-16 13:18:28` | `2026-11-16 05:18:28` | `-66.30` | `` | `1` |
| 54 | `2026-11-16 13:18:28` | `2026-11-16 05:18:28` | `-64.80` | `` | `1` |
| 55 | `2026-11-16 13:18:28` | `2026-11-16 05:18:28` | `-66.80` | `` | `1` |
| 56 | `2026-11-16 13:18:28` | `2026-11-16 05:18:28` | `-65.80` | `` | `1` |
| 57 | `2026-11-16 13:18:28` | `2026-11-16 05:18:28` | `-62.50` | `` | `1` |
| 58 | `2026-11-16 13:18:29` | `2026-11-16 05:18:29` | `-65.10` | `` | `1` |
| 59 | `2026-11-16 13:18:29` | `2026-11-16 05:18:29` | `-65.10` | `` | `1` |
| 60 | `2026-11-16 13:18:29` | `2026-11-16 05:18:29` | `-65.30` | `` | `1` |
| 61 | `2026-11-16 13:18:29` | `2026-11-16 05:18:29` | `-63.50` | `` | `1` |
| 62 | `2026-11-16 13:18:29` | `2026-11-16 05:18:29` | `-63.10` | `` | `1` |
| 63 | `2026-11-16 13:18:29` | `2026-11-16 05:18:29` | `-64.50` | `` | `1` |
| 64 | `2026-11-16 13:18:29` | `2026-11-16 05:18:29` | `-64.20` | `` | `1` |
| 65 | `2026-11-16 13:18:30` | `2026-11-16 05:18:30` | `-66.80` | `` | `1` |
| 66 | `2026-11-16 13:18:30` | `2026-11-16 05:18:30` | `-64.70` | `` | `1` |
| 67 | `2026-11-16 13:18:30` | `2026-11-16 05:18:30` | `-67.10` | `` | `1` |
| 68 | `2026-11-16 13:18:30` | `2026-11-16 05:18:30` | `-69.10` | `` | `1` |
| 69 | `2026-11-16 13:18:30` | `2026-11-16 05:18:30` | `-69.90` | `` | `1` |
| 70 | `2026-11-16 13:18:30` | `2026-11-16 05:18:30` | `-68.60` | `` | `1` |
| 71 | `2026-11-16 13:18:30` | `2026-11-16 05:18:30` | `-65.10` | `` | `1` |
| 72 | `2026-11-16 13:18:31` | `2026-11-16 05:18:31` | `-70.30` | `` | `1` |
| 73 | `2026-11-16 13:18:31` | `2026-11-16 05:18:31` | `-67.10` | `` | `1` |
| 74 | `2026-11-16 13:18:31` | `2026-11-16 05:18:31` | `-63.20` | `` | `1` |
| 75 | `2026-11-16 13:18:31` | `2026-11-16 05:18:31` | `-69.20` | `` | `1` |
| 76 | `2026-11-16 13:18:31` | `2026-11-16 05:18:31` | `-64.00` | `` | `1` |
| 77 | `2026-11-16 13:18:31` | `2026-11-16 05:18:31` | `-64.40` | `` | `1` |
| 78 | `2026-11-16 13:18:31` | `2026-11-16 05:18:31` | `-63.10` | `` | `1` |
| 79 | `2026-11-16 13:18:32` | `2026-11-16 05:18:32` | `-66.30` | `` | `1` |
| 80 | `2026-11-16 13:18:32` | `2026-11-16 05:18:32` | `-69.60` | `` | `1` |
| 81 | `2026-11-16 13:18:32` | `2026-11-16 05:18:32` | `-63.30` | `` | `1` |
| 82 | `2026-11-16 13:18:32` | `2026-11-16 05:18:32` | `-70.30` | `` | `1` |
| 83 | `2026-11-16 13:18:32` | `2026-11-16 05:18:32` | `-72.40` | `` | `1` |
| 84 | `2026-11-16 13:18:32` | `2026-11-16 05:18:32` | `-63.90` | `` | `1` |
| 85 | `2026-11-16 13:18:32` | `2026-11-16 05:18:32` | `-70.90` | `` | `1` |
| 86 | `2026-11-16 13:18:33` | `2026-11-16 05:18:33` | `-68.20` | `` | `1` |
| 87 | `2026-11-16 13:18:33` | `2026-11-16 05:18:33` | `-64.90` | `` | `1` |
| 88 | `2026-11-16 13:18:33` | `2026-11-16 05:18:33` | `-64.50` | `` | `1` |
| 89 | `2026-11-16 13:18:33` | `2026-11-16 05:18:33` | `-70.90` | `` | `1` |
| 90 | `2026-11-16 13:18:34` | `2026-11-16 05:18:34` | `-69.60` | `` | `1` |
| 91 | `2026-11-16 13:18:34` | `2026-11-16 05:18:34` | `-71.00` | `` | `1` |
| 92 | `2026-11-16 13:18:34` | `2026-11-16 05:18:34` | `-70.70` | `` | `1` |
| 93 | `2026-11-16 13:18:34` | `2026-11-16 05:18:34` | `-82.40` | `` | `1` |
| 94 | `2026-11-16 13:18:34` | `2026-11-16 05:18:34` | `-64.80` | `` | `1` |
| 95 | `2026-11-16 13:18:34` | `2026-11-16 05:18:34` | `-68.40` | `` | `1` |
| 96 | `2026-11-16 13:18:34` | `2026-11-16 05:18:34` | `-69.10` | `` | `1` |
| 97 | `2026-11-16 13:18:35` | `2026-11-16 05:18:35` | `-70.20` | `` | `1` |
| 98 | `2026-11-16 13:18:35` | `2026-11-16 05:18:35` | `-71.40` | `` | `1` |
| 99 | `2026-11-16 13:18:35` | `2026-11-16 05:18:35` | `-71.30` | `` | `1` |
| 100 | `2026-11-16 13:18:35` | `2026-11-16 05:18:35` | `-70.10` | `` | `1` |
| 101 | `2026-11-16 13:18:35` | `2026-11-16 05:18:35` | `-78.80` | `` | `1` |
| 102 | `2026-11-16 13:18:35` | `2026-11-16 05:18:35` | `-74.50` | `` | `1` |
| 103 | `2026-11-16 13:18:36` | `2026-11-16 05:18:36` | `-70.60` | `` | `1` |
| 104 | `2026-11-16 13:18:36` | `2026-11-16 05:18:36` | `-73.00` | `` | `1` |
| 105 | `2026-11-16 13:18:36` | `2026-11-16 05:18:36` | `-72.50` | `` | `1` |
| 106 | `2026-11-16 13:18:36` | `2026-11-16 05:18:36` | `-72.50` | `` | `1` |
| 107 | `2026-11-16 13:18:36` | `2026-11-16 05:18:36` | `-73.00` | `` | `1` |
| 108 | `2026-11-16 13:18:36` | `2026-11-16 05:18:36` | `-70.00` | `` | `1` |
| 109 | `2026-11-16 13:18:36` | `2026-11-16 05:18:36` | `-77.60` | `` | `1` |
| 110 | `2026-11-16 13:18:37` | `2026-11-16 05:18:37` | `-72.00` | `` | `1` |
| 111 | `2026-11-16 13:18:37` | `2026-11-16 05:18:37` | `-73.10` | `` | `1` |
| 112 | `2026-11-16 13:18:37` | `2026-11-16 05:18:37` | `-75.60` | `` | `1` |
| 113 | `2026-11-16 13:18:37` | `2026-11-16 05:18:37` | `-73.40` | `` | `1` |
| 114 | `2026-11-16 13:18:37` | `2026-11-16 05:18:37` | `-73.90` | `` | `1` |
| 115 | `2026-11-16 13:18:37` | `2026-11-16 05:18:37` | `-73.10` | `` | `1` |
| 116 | `2026-11-16 13:18:37` | `2026-11-16 05:18:37` | `-73.40` | `` | `1` |
| 117 | `2026-11-16 13:18:38` | `2026-11-16 05:18:38` | `-74.90` | `` | `1` |
| 118 | `2026-11-16 13:18:38` | `2026-11-16 05:18:38` | `-79.00` | `` | `1` |
| 119 | `2026-11-16 13:18:39` | `2026-11-16 05:18:39` | `-71.40` | `` | `1` |
| 120 | `2026-11-16 13:18:39` | `2026-11-16 05:18:39` | `-74.10` | `` | `1` |
| 121 | `2026-11-16 13:18:39` | `2026-11-16 05:18:39` | `-72.20` | `` | `1` |
| 122 | `2026-11-16 13:18:39` | `2026-11-16 05:18:39` | `-72.20` | `` | `1` |
| 123 | `2026-11-16 13:18:39` | `2026-11-16 05:18:39` | `-71.80` | `` | `1` |
| 124 | `2026-11-16 13:18:39` | `2026-11-16 05:18:39` | `-74.80` | `` | `1` |
| 125 | `2026-11-16 13:18:40` | `2026-11-16 05:18:40` | `-70.60` | `` | `1` |
| 126 | `2026-11-16 13:18:40` | `2026-11-16 05:18:40` | `-70.20` | `` | `1` |
| 127 | `2026-11-16 13:18:40` | `2026-11-16 05:18:40` | `-71.70` | `` | `1` |
| 128 | `2026-11-16 13:18:40` | `2026-11-16 05:18:40` | `-70.70` | `` | `1` |
| 129 | `2026-11-16 13:18:40` | `2026-11-16 05:18:40` | `-71.80` | `` | `1` |
| 130 | `2026-11-16 13:18:40` | `2026-11-16 05:18:40` | `-71.20` | `` | `1` |
| 131 | `2026-11-16 13:18:40` | `2026-11-16 05:18:40` | `-71.90` | `` | `1` |
| 132 | `2026-11-16 13:18:40` | `2026-11-16 05:18:40` | `-71.20` | `` | `1` |
| 133 | `2026-11-16 13:18:41` | `2026-11-16 05:18:41` | `-69.90` | `` | `1` |
| 134 | `2026-11-16 13:18:41` | `2026-11-16 05:18:41` | `-68.00` | `` | `1` |
| 135 | `2026-11-16 13:18:41` | `2026-11-16 05:18:41` | `-70.10` | `` | `1` |
| 136 | `2026-11-16 13:18:41` | `2026-11-16 05:18:41` | `-71.60` | `` | `1` |
| 137 | `2026-11-16 13:18:41` | `2026-11-16 05:18:41` | `-70.00` | `` | `1` |
| 138 | `2026-11-16 13:18:41` | `2026-11-16 05:18:41` | `-71.80` | `` | `1` |
| 139 | `2026-11-16 13:18:41` | `2026-11-16 05:18:41` | `-71.40` | `` | `1` |
| 140 | `2026-11-16 13:18:42` | `2026-11-16 05:18:42` | `-71.40` | `` | `1` |
| 141 | `2026-11-16 13:18:42` | `2026-11-16 05:18:42` | `-71.30` | `` | `1` |
| 142 | `2026-11-16 13:18:42` | `2026-11-16 05:18:42` | `-72.50` | `` | `1` |
| 143 | `2026-11-16 13:18:42` | `2026-11-16 05:18:42` | `-71.50` | `` | `1` |
| 144 | `2026-11-16 13:18:42` | `2026-11-16 05:18:42` | `-72.20` | `` | `1` |
| 145 | `2026-11-16 13:18:42` | `2026-11-16 05:18:42` | `-72.10` | `` | `1` |
| 146 | `2026-11-16 13:18:42` | `2026-11-16 05:18:42` | `-71.60` | `` | `1` |
| 147 | `2026-11-16 13:18:43` | `2026-11-16 05:18:43` | `-67.20` | `` | `1` |
| 148 | `2026-11-16 13:18:43` | `2026-11-16 05:18:43` | `-64.00` | `` | `1` |
| 149 | `2026-11-16 13:18:43` | `2026-11-16 05:18:43` | `-66.40` | `` | `1` |
| 150 | `2026-11-16 13:18:43` | `2026-11-16 05:18:43` | `-66.00` | `` | `1` |
| 151 | `2026-11-16 13:18:43` | `2026-11-16 05:18:43` | `-65.00` | `` | `1` |
| 152 | `2026-11-16 13:18:43` | `2026-11-16 05:18:43` | `-68.00` | `` | `1` |
| 153 | `2026-11-16 13:18:43` | `2026-11-16 05:18:43` | `-68.00` | `` | `1` |
| 154 | `2026-11-16 13:18:44` | `2026-11-16 05:18:44` | `-68.40` | `` | `1` |
| 155 | `2026-11-16 13:18:44` | `2026-11-16 05:18:44` | `-63.20` | `` | `1` |
| 156 | `2026-11-16 13:18:44` | `2026-11-16 05:18:44` | `-73.20` | `` | `1` |
| 157 | `2026-11-16 13:18:44` | `2026-11-16 05:18:44` | `-67.70` | `` | `1` |
| 158 | `2026-11-16 13:18:44` | `2026-11-16 05:18:44` | `-67.10` | `` | `1` |
| 159 | `2026-11-16 13:18:44` | `2026-11-16 05:18:44` | `-65.70` | `` | `1` |
| 160 | `2026-11-16 13:18:44` | `2026-11-16 05:18:44` | `-65.10` | `` | `1` |
| 161 | `2026-11-16 13:18:45` | `2026-11-16 05:18:45` | `-63.40` | `` | `1` |
| 162 | `2026-11-16 13:18:45` | `2026-11-16 05:18:45` | `-64.50` | `` | `1` |
| 163 | `2026-11-16 13:18:45` | `2026-11-16 05:18:45` | `-64.00` | `` | `1` |
| 164 | `2026-11-16 13:18:45` | `2026-11-16 05:18:45` | `-68.30` | `` | `1` |
| 165 | `2026-11-16 13:18:45` | `2026-11-16 05:18:45` | `-63.30` | `` | `1` |
| 166 | `2026-11-16 13:18:45` | `2026-11-16 05:18:45` | `-72.20` | `` | `1` |
| 167 | `2026-11-16 13:18:45` | `2026-11-16 05:18:45` | `-65.50` | `` | `1` |
| 168 | `2026-11-16 13:18:46` | `2026-11-16 05:18:46` | `-64.60` | `` | `1` |
| 169 | `2026-11-16 13:18:46` | `2026-11-16 05:18:46` | `-61.80` | `` | `1` |
| 170 | `2026-11-16 13:18:46` | `2026-11-16 05:18:46` | `-70.00` | `` | `1` |
| 171 | `2026-11-16 13:18:46` | `2026-11-16 05:18:46` | `-60.50` | `` | `1` |
| 172 | `2026-11-16 13:18:46` | `2026-11-16 05:18:46` | `-72.70` | `` | `1` |
| 173 | `2026-11-16 13:18:46` | `2026-11-16 05:18:46` | `-64.50` | `` | `1` |
| 174 | `2026-11-16 13:18:46` | `2026-11-16 05:18:46` | `-73.00` | `` | `1` |
| 175 | `2026-11-16 13:18:47` | `2026-11-16 05:18:47` | `-67.30` | `` | `1` |
| 176 | `2026-11-16 13:18:47` | `2026-11-16 05:18:47` | `-67.30` | `` | `1` |
| 177 | `2026-11-16 13:18:47` | `2026-11-16 05:18:47` | `-70.50` | `` | `1` |
| 178 | `2026-11-16 13:18:47` | `2026-11-16 05:18:47` | `-72.50` | `` | `1` |
| 179 | `2026-11-16 13:18:47` | `2026-11-16 05:18:47` | `-73.10` | `` | `1` |
| 180 | `2026-11-16 13:18:47` | `2026-11-16 05:18:47` | `-57.70` | `` | `1` |
| 181 | `2026-11-16 13:18:47` | `2026-11-16 05:18:47` | `-58.60` | `` | `1` |
| 182 | `2026-11-16 13:18:48` | `2026-11-16 05:18:48` | `-63.50` | `` | `1` |
| 183 | `2026-11-16 13:18:48` | `2026-11-16 05:18:48` | `-64.10` | `` | `1` |
| 184 | `2026-11-16 13:18:48` | `2026-11-16 05:18:48` | `-64.00` | `` | `1` |
| 185 | `2026-11-16 13:18:48` | `2026-11-16 05:18:48` | `-62.60` | `` | `1` |
| 186 | `2026-11-16 13:18:48` | `2026-11-16 05:18:48` | `-65.10` | `` | `1` |
| 187 | `2026-11-16 13:18:48` | `2026-11-16 05:18:48` | `-65.50` | `` | `1` |
| 188 | `2026-11-16 13:18:48` | `2026-11-16 05:18:48` | `-63.70` | `` | `1` |
| 189 | `2026-11-16 13:18:49` | `2026-11-16 05:18:49` | `-69.50` | `` | `1` |
| 190 | `2026-11-16 13:18:49` | `2026-11-16 05:18:49` | `-64.70` | `` | `1` |
| 191 | `2026-11-16 13:18:49` | `2026-11-16 05:18:49` | `-81.70` | `` | `1` |
| 192 | `2026-11-16 13:18:49` | `2026-11-16 05:18:49` | `-67.30` | `` | `1` |
| 193 | `2026-11-16 13:18:49` | `2026-11-16 05:18:49` | `-65.20` | `` | `1` |
| 194 | `2026-11-16 13:18:49` | `2026-11-16 05:18:49` | `-66.40` | `` | `1` |
| 195 | `2026-11-16 13:18:49` | `2026-11-16 05:18:49` | `-65.90` | `` | `1` |
| 196 | `2026-11-16 13:18:49` | `2026-11-16 05:18:49` | `-65.70` | `` | `1` |
| 197 | `2026-11-16 13:18:50` | `2026-11-16 05:18:50` | `-75.20` | `` | `1` |
| 198 | `2026-11-16 13:18:50` | `2026-11-16 05:18:50` | `-67.30` | `` | `1` |
| 199 | `2026-11-16 13:18:50` | `2026-11-16 05:18:50` | `-70.10` | `` | `1` |
| 200 | `2026-11-16 13:18:50` | `2026-11-16 05:18:50` | `-72.50` | `` | `1` |
| 201 | `2026-11-16 13:18:50` | `2026-11-16 05:18:50` | `-71.50` | `` | `1` |
| 202 | `2026-11-16 13:18:50` | `2026-11-16 05:18:50` | `-68.50` | `` | `1` |
| 203 | `2026-11-16 13:18:50` | `2026-11-16 05:18:50` | `-70.20` | `` | `1` |
| 204 | `2026-11-16 13:18:51` | `2026-11-16 05:18:51` | `-69.60` | `` | `1` |
| 205 | `2026-11-16 13:18:51` | `2026-11-16 05:18:51` | `-69.90` | `` | `1` |
| 206 | `2026-11-16 13:18:51` | `2026-11-16 05:18:51` | `-70.70` | `` | `1` |
| 207 | `2026-11-16 13:18:51` | `2026-11-16 05:18:51` | `-67.50` | `` | `1` |
| 208 | `2026-11-16 13:18:51` | `2026-11-16 05:18:51` | `-68.80` | `` | `1` |
| 209 | `2026-11-16 13:18:51` | `2026-11-16 05:18:51` | `-65.70` | `` | `1` |
| 210 | `2026-11-16 13:18:51` | `2026-11-16 05:18:51` | `-68.80` | `` | `1` |
| 211 | `2026-11-16 13:18:52` | `2026-11-16 05:18:52` | `-66.00` | `` | `1` |
| 212 | `2026-11-16 13:18:52` | `2026-11-16 05:18:52` | `-68.80` | `` | `1` |
| 213 | `2026-11-16 13:18:52` | `2026-11-16 05:18:52` | `-68.30` | `` | `1` |
| 214 | `2026-11-16 13:18:52` | `2026-11-16 05:18:52` | `-70.50` | `` | `1` |
| 215 | `2026-11-16 13:18:52` | `2026-11-16 05:18:52` | `-64.70` | `` | `1` |
| 216 | `2026-11-16 13:18:52` | `2026-11-16 05:18:52` | `-69.60` | `` | `1` |
| 217 | `2026-11-16 13:18:52` | `2026-11-16 05:18:52` | `-69.90` | `` | `1` |
| 218 | `2026-11-16 13:18:53` | `2026-11-16 05:18:53` | `-72.30` | `` | `1` |
| 219 | `2026-11-16 13:18:53` | `2026-11-16 05:18:53` | `-73.40` | `` | `1` |
| 220 | `2026-11-16 13:18:53` | `2026-11-16 05:18:53` | `-77.70` | `` | `1` |
| 221 | `2026-11-16 13:18:53` | `2026-11-16 05:18:53` | `-76.40` | `` | `1` |
| 222 | `2026-11-16 13:18:53` | `2026-11-16 05:18:53` | `-73.90` | `` | `1` |
| 223 | `2026-11-16 13:18:53` | `2026-11-16 05:18:53` | `-73.70` | `` | `1` |
| 224 | `2026-11-16 13:18:53` | `2026-11-16 05:18:53` | `-66.20` | `` | `1` |
| 225 | `2026-11-16 13:18:54` | `2026-11-16 05:18:54` | `-71.10` | `` | `1` |
| 226 | `2026-11-16 13:18:54` | `2026-11-16 05:18:54` | `-70.00` | `` | `1` |
| 227 | `2026-11-16 13:18:54` | `2026-11-16 05:18:54` | `-69.80` | `` | `1` |
| 228 | `2026-11-16 13:18:54` | `2026-11-16 05:18:54` | `-75.90` | `` | `1` |
| 229 | `2026-11-16 13:18:54` | `2026-11-16 05:18:54` | `-65.10` | `` | `1` |
| 230 | `2026-11-16 13:18:54` | `2026-11-16 05:18:54` | `-77.50` | `` | `1` |
| 231 | `2026-11-16 13:18:54` | `2026-11-16 05:18:54` | `-70.50` | `` | `1` |
| 232 | `2026-11-16 13:18:55` | `2026-11-16 05:18:55` | `-69.90` | `` | `1` |
| 233 | `2026-11-16 13:18:55` | `2026-11-16 05:18:55` | `-72.50` | `` | `1` |
| 234 | `2026-11-16 13:18:55` | `2026-11-16 05:18:55` | `-74.70` | `` | `1` |
| 235 | `2026-11-16 13:18:55` | `2026-11-16 05:18:55` | `-70.10` | `` | `1` |
| 236 | `2026-11-16 13:18:55` | `2026-11-16 05:18:55` | `-68.90` | `` | `1` |
| 237 | `2026-11-16 13:18:56` | `2026-11-16 05:18:56` | `-68.10` | `` | `1` |
| 238 | `2026-11-16 13:18:56` | `2026-11-16 05:18:56` | `-64.00` | `` | `1` |
| 239 | `2026-11-16 13:18:56` | `2026-11-16 05:18:56` | `-74.00` | `` | `1` |
| 240 | `2026-11-16 13:18:56` | `2026-11-16 05:18:56` | `-72.10` | `` | `1` |
| 241 | `2026-11-16 13:18:56` | `2026-11-16 05:18:56` | `-72.40` | `` | `1` |
| 242 | `2026-11-16 13:18:56` | `2026-11-16 05:18:56` | `-72.30` | `` | `1` |
| 243 | `2026-11-16 13:18:56` | `2026-11-16 05:18:56` | `-66.80` | `` | `1` |
| 244 | `2026-11-16 13:18:57` | `2026-11-16 05:18:57` | `-78.70` | `` | `1` |
| 245 | `2026-11-16 13:18:57` | `2026-11-16 05:18:57` | `-71.50` | `` | `1` |
| 246 | `2026-11-16 13:18:57` | `2026-11-16 05:18:57` | `-63.40` | `` | `1` |
| 247 | `2026-11-16 13:18:57` | `2026-11-16 05:18:57` | `-72.10` | `` | `1` |
| 248 | `2026-11-16 13:18:57` | `2026-11-16 05:18:57` | `-67.10` | `` | `1` |
| 249 | `2026-11-16 13:18:57` | `2026-11-16 05:18:57` | `-69.90` | `` | `1` |
| 250 | `2026-11-16 13:18:57` | `2026-11-16 05:18:57` | `-70.30` | `` | `1` |
| 251 | `2026-11-16 13:18:58` | `2026-11-16 05:18:58` | `-63.90` | `` | `1` |
| 252 | `2026-11-16 13:18:58` | `2026-11-16 05:18:58` | `-66.40` | `` | `1` |
| 253 | `2026-11-16 13:18:58` | `2026-11-16 05:18:58` | `-69.60` | `` | `1` |
| 254 | `2026-11-16 13:18:58` | `2026-11-16 05:18:58` | `-65.60` | `` | `1` |
| 255 | `2026-11-16 13:18:58` | `2026-11-16 05:18:58` | `-62.20` | `` | `1` |
| 256 | `2026-11-16 13:18:58` | `2026-11-16 05:18:58` | `-61.50` | `` | `1` |
| 257 | `2026-11-16 13:18:58` | `2026-11-16 05:18:58` | `-69.10` | `` | `1` |
| 258 | `2026-11-16 13:18:58` | `2026-11-16 05:18:58` | `-76.50` | `` | `1` |
| 259 | `2026-11-16 13:18:59` | `2026-11-16 05:18:59` | `-63.40` | `` | `1` |
| 260 | `2026-11-16 13:18:59` | `2026-11-16 05:18:59` | `-72.20` | `` | `1` |
| 261 | `2026-11-16 13:18:59` | `2026-11-16 05:18:59` | `-67.70` | `` | `1` |
| 262 | `2026-11-16 13:18:59` | `2026-11-16 05:18:59` | `-63.70` | `` | `1` |
| 263 | `2026-11-16 13:18:59` | `2026-11-16 05:18:59` | `-72.30` | `` | `1` |
| 264 | `2026-11-16 13:18:59` | `2026-11-16 05:18:59` | `-75.50` | `` | `1` |

</details>

<details>
<summary><b>H1</b> [TIDAK_DIGUNAKAN] — 1.00 m — Gantung vertikal di sisi part | 13:21:20–13:22:30 WITA | N = 534 | tmean = -71.56 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 13:21:20` | `2026-11-16 05:21:20` | `-75.10` | `` | `1` |
| 2 | `2026-11-16 13:21:20` | `2026-11-16 05:21:20` | `-75.40` | `` | `1` |
| 3 | `2026-11-16 13:21:20` | `2026-11-16 05:21:20` | `-75.10` | `` | `1` |
| 4 | `2026-11-16 13:21:20` | `2026-11-16 05:21:20` | `-75.00` | `` | `1` |
| 5 | `2026-11-16 13:21:20` | `2026-11-16 05:21:20` | `-75.00` | `` | `1` |
| 6 | `2026-11-16 13:21:20` | `2026-11-16 05:21:20` | `-75.20` | `` | `1` |
| 7 | `2026-11-16 13:21:20` | `2026-11-16 05:21:20` | `-74.90` | `` | `1` |
| 8 | `2026-11-16 13:21:20` | `2026-11-16 05:21:20` | `-75.10` | `` | `1` |
| 9 | `2026-11-16 13:21:20` | `2026-11-16 05:21:20` | `-75.30` | `` | `1` |
| 10 | `2026-11-16 13:21:21` | `2026-11-16 05:21:21` | `-75.00` | `` | `1` |
| 11 | `2026-11-16 13:21:21` | `2026-11-16 05:21:21` | `-75.00` | `` | `1` |
| 12 | `2026-11-16 13:21:21` | `2026-11-16 05:21:21` | `-74.90` | `` | `1` |
| 13 | `2026-11-16 13:21:21` | `2026-11-16 05:21:21` | `-75.00` | `` | `1` |
| 14 | `2026-11-16 13:21:21` | `2026-11-16 05:21:21` | `-74.90` | `` | `1` |
| 15 | `2026-11-16 13:21:21` | `2026-11-16 05:21:21` | `-75.00` | `` | `1` |
| 16 | `2026-11-16 13:21:21` | `2026-11-16 05:21:21` | `-75.10` | `` | `1` |
| 17 | `2026-11-16 13:21:21` | `2026-11-16 05:21:21` | `-75.10` | `` | `1` |
| 18 | `2026-11-16 13:21:22` | `2026-11-16 05:21:22` | `-75.20` | `` | `1` |
| 19 | `2026-11-16 13:21:22` | `2026-11-16 05:21:22` | `-75.10` | `` | `1` |
| 20 | `2026-11-16 13:21:22` | `2026-11-16 05:21:22` | `-75.00` | `` | `1` |
| 21 | `2026-11-16 13:21:22` | `2026-11-16 05:21:22` | `-74.90` | `` | `1` |
| 22 | `2026-11-16 13:21:22` | `2026-11-16 05:21:22` | `-75.00` | `` | `1` |
| 23 | `2026-11-16 13:21:22` | `2026-11-16 05:21:22` | `-74.80` | `` | `1` |
| 24 | `2026-11-16 13:21:22` | `2026-11-16 05:21:22` | `-75.00` | `` | `1` |
| 25 | `2026-11-16 13:21:22` | `2026-11-16 05:21:22` | `-75.20` | `` | `1` |
| 26 | `2026-11-16 13:21:23` | `2026-11-16 05:21:23` | `-74.70` | `` | `1` |
| 27 | `2026-11-16 13:21:23` | `2026-11-16 05:21:23` | `-74.70` | `` | `1` |
| 28 | `2026-11-16 13:21:23` | `2026-11-16 05:21:23` | `-74.90` | `` | `1` |
| 29 | `2026-11-16 13:21:23` | `2026-11-16 05:21:23` | `-74.90` | `` | `1` |
| 30 | `2026-11-16 13:21:23` | `2026-11-16 05:21:23` | `-74.70` | `` | `1` |
| 31 | `2026-11-16 13:21:23` | `2026-11-16 05:21:23` | `-74.70` | `` | `1` |
| 32 | `2026-11-16 13:21:23` | `2026-11-16 05:21:23` | `-74.70` | `` | `1` |
| 33 | `2026-11-16 13:21:23` | `2026-11-16 05:21:23` | `-74.90` | `` | `1` |
| 34 | `2026-11-16 13:21:23` | `2026-11-16 05:21:23` | `-75.00` | `` | `1` |
| 35 | `2026-11-16 13:21:24` | `2026-11-16 05:21:24` | `-74.70` | `` | `1` |
| 36 | `2026-11-16 13:21:24` | `2026-11-16 05:21:24` | `-74.80` | `` | `1` |
| 37 | `2026-11-16 13:21:24` | `2026-11-16 05:21:24` | `-68.70` | `` | `1` |
| 38 | `2026-11-16 13:21:24` | `2026-11-16 05:21:24` | `-74.90` | `` | `1` |
| 39 | `2026-11-16 13:21:24` | `2026-11-16 05:21:24` | `-74.20` | `` | `1` |
| 40 | `2026-11-16 13:21:24` | `2026-11-16 05:21:24` | `-74.80` | `` | `1` |
| 41 | `2026-11-16 13:21:24` | `2026-11-16 05:21:24` | `-74.00` | `` | `1` |
| 42 | `2026-11-16 13:21:25` | `2026-11-16 05:21:25` | `-75.50` | `` | `1` |
| 43 | `2026-11-16 13:21:25` | `2026-11-16 05:21:25` | `-74.60` | `` | `1` |
| 44 | `2026-11-16 13:21:25` | `2026-11-16 05:21:25` | `-73.70` | `` | `1` |
| 45 | `2026-11-16 13:21:25` | `2026-11-16 05:21:25` | `-74.80` | `` | `1` |
| 46 | `2026-11-16 13:21:25` | `2026-11-16 05:21:25` | `-75.50` | `` | `1` |
| 47 | `2026-11-16 13:21:25` | `2026-11-16 05:21:25` | `-68.60` | `` | `1` |
| 48 | `2026-11-16 13:21:25` | `2026-11-16 05:21:25` | `-70.50` | `` | `1` |
| 49 | `2026-11-16 13:21:25` | `2026-11-16 05:21:25` | `-70.50` | `` | `1` |
| 50 | `2026-11-16 13:21:26` | `2026-11-16 05:21:26` | `-74.30` | `` | `1` |
| 51 | `2026-11-16 13:21:26` | `2026-11-16 05:21:26` | `-75.30` | `` | `1` |
| 52 | `2026-11-16 13:21:26` | `2026-11-16 05:21:26` | `-73.20` | `` | `1` |
| 53 | `2026-11-16 13:21:26` | `2026-11-16 05:21:26` | `-73.20` | `` | `1` |
| 54 | `2026-11-16 13:21:26` | `2026-11-16 05:21:26` | `-75.10` | `` | `1` |
| 55 | `2026-11-16 13:21:26` | `2026-11-16 05:21:26` | `-75.30` | `` | `1` |
| 56 | `2026-11-16 13:21:26` | `2026-11-16 05:21:26` | `-74.20` | `` | `1` |
| 57 | `2026-11-16 13:21:26` | `2026-11-16 05:21:26` | `-74.20` | `` | `1` |
| 58 | `2026-11-16 13:21:26` | `2026-11-16 05:21:26` | `-72.80` | `` | `1` |
| 59 | `2026-11-16 13:21:27` | `2026-11-16 05:21:27` | `-72.90` | `` | `1` |
| 60 | `2026-11-16 13:21:27` | `2026-11-16 05:21:27` | `-68.30` | `` | `1` |
| 61 | `2026-11-16 13:21:27` | `2026-11-16 05:21:27` | `-68.70` | `` | `1` |
| 62 | `2026-11-16 13:21:27` | `2026-11-16 05:21:27` | `-72.60` | `` | `1` |
| 63 | `2026-11-16 13:21:27` | `2026-11-16 05:21:27` | `-69.80` | `` | `1` |
| 64 | `2026-11-16 13:21:27` | `2026-11-16 05:21:27` | `-70.00` | `` | `1` |
| 65 | `2026-11-16 13:21:28` | `2026-11-16 05:21:28` | `-73.10` | `` | `1` |
| 66 | `2026-11-16 13:21:28` | `2026-11-16 05:21:28` | `-72.70` | `` | `1` |
| 67 | `2026-11-16 13:21:28` | `2026-11-16 05:21:28` | `-69.50` | `` | `1` |
| 68 | `2026-11-16 13:21:28` | `2026-11-16 05:21:28` | `-73.60` | `` | `1` |
| 69 | `2026-11-16 13:21:28` | `2026-11-16 05:21:28` | `-69.40` | `` | `1` |
| 70 | `2026-11-16 13:21:28` | `2026-11-16 05:21:28` | `-74.80` | `` | `1` |
| 71 | `2026-11-16 13:21:28` | `2026-11-16 05:21:28` | `-74.40` | `` | `1` |
| 72 | `2026-11-16 13:21:28` | `2026-11-16 05:21:28` | `-74.40` | `` | `1` |
| 73 | `2026-11-16 13:21:29` | `2026-11-16 05:21:29` | `-69.90` | `` | `1` |
| 74 | `2026-11-16 13:21:29` | `2026-11-16 05:21:29` | `-69.30` | `` | `1` |
| 75 | `2026-11-16 13:21:29` | `2026-11-16 05:21:29` | `-74.70` | `` | `1` |
| 76 | `2026-11-16 13:21:29` | `2026-11-16 05:21:29` | `-69.40` | `` | `1` |
| 77 | `2026-11-16 13:21:29` | `2026-11-16 05:21:29` | `-74.40` | `` | `1` |
| 78 | `2026-11-16 13:21:29` | `2026-11-16 05:21:29` | `-70.10` | `` | `1` |
| 79 | `2026-11-16 13:21:29` | `2026-11-16 05:21:29` | `-68.50` | `` | `1` |
| 80 | `2026-11-16 13:21:29` | `2026-11-16 05:21:29` | `-68.00` | `` | `1` |
| 81 | `2026-11-16 13:21:30` | `2026-11-16 05:21:30` | `-74.60` | `` | `1` |
| 82 | `2026-11-16 13:21:30` | `2026-11-16 05:21:30` | `-73.10` | `` | `1` |
| 83 | `2026-11-16 13:21:30` | `2026-11-16 05:21:30` | `-70.10` | `` | `1` |
| 84 | `2026-11-16 13:21:30` | `2026-11-16 05:21:30` | `-70.30` | `` | `1` |
| 85 | `2026-11-16 13:21:30` | `2026-11-16 05:21:30` | `-71.40` | `` | `1` |
| 86 | `2026-11-16 13:21:30` | `2026-11-16 05:21:30` | `-68.00` | `` | `1` |
| 87 | `2026-11-16 13:21:30` | `2026-11-16 05:21:30` | `-70.20` | `` | `1` |
| 88 | `2026-11-16 13:21:31` | `2026-11-16 05:21:31` | `-69.80` | `` | `1` |
| 89 | `2026-11-16 13:21:31` | `2026-11-16 05:21:31` | `-72.50` | `` | `1` |
| 90 | `2026-11-16 13:21:31` | `2026-11-16 05:21:31` | `-69.60` | `` | `1` |
| 91 | `2026-11-16 13:21:31` | `2026-11-16 05:21:31` | `-73.80` | `` | `1` |
| 92 | `2026-11-16 13:21:31` | `2026-11-16 05:21:31` | `-74.70` | `` | `1` |
| 93 | `2026-11-16 13:21:31` | `2026-11-16 05:21:31` | `-73.50` | `` | `1` |
| 94 | `2026-11-16 13:21:31` | `2026-11-16 05:21:31` | `-74.20` | `` | `1` |
| 95 | `2026-11-16 13:21:31` | `2026-11-16 05:21:31` | `-73.70` | `` | `1` |
| 96 | `2026-11-16 13:21:32` | `2026-11-16 05:21:32` | `-75.60` | `` | `1` |
| 97 | `2026-11-16 13:21:32` | `2026-11-16 05:21:32` | `-75.20` | `` | `1` |
| 98 | `2026-11-16 13:21:32` | `2026-11-16 05:21:32` | `-69.30` | `` | `1` |
| 99 | `2026-11-16 13:21:32` | `2026-11-16 05:21:32` | `-72.30` | `` | `1` |
| 100 | `2026-11-16 13:21:32` | `2026-11-16 05:21:32` | `-75.60` | `` | `1` |
| 101 | `2026-11-16 13:21:32` | `2026-11-16 05:21:32` | `-74.40` | `` | `1` |
| 102 | `2026-11-16 13:21:32` | `2026-11-16 05:21:32` | `-73.00` | `` | `1` |
| 103 | `2026-11-16 13:21:32` | `2026-11-16 05:21:32` | `-72.50` | `` | `1` |
| 104 | `2026-11-16 13:21:33` | `2026-11-16 05:21:33` | `-70.10` | `` | `1` |
| 105 | `2026-11-16 13:21:33` | `2026-11-16 05:21:33` | `-72.50` | `` | `1` |
| 106 | `2026-11-16 13:21:33` | `2026-11-16 05:21:33` | `-73.70` | `` | `1` |
| 107 | `2026-11-16 13:21:33` | `2026-11-16 05:21:33` | `-70.50` | `` | `1` |
| 108 | `2026-11-16 13:21:33` | `2026-11-16 05:21:33` | `-73.70` | `` | `1` |
| 109 | `2026-11-16 13:21:33` | `2026-11-16 05:21:33` | `-68.90` | `` | `1` |
| 110 | `2026-11-16 13:21:33` | `2026-11-16 05:21:33` | `-72.50` | `` | `1` |
| 111 | `2026-11-16 13:21:33` | `2026-11-16 05:21:33` | `-69.60` | `` | `1` |
| 112 | `2026-11-16 13:21:34` | `2026-11-16 05:21:34` | `-68.80` | `` | `1` |
| 113 | `2026-11-16 13:21:34` | `2026-11-16 05:21:34` | `-73.10` | `` | `1` |
| 114 | `2026-11-16 13:21:34` | `2026-11-16 05:21:34` | `-72.90` | `` | `1` |
| 115 | `2026-11-16 13:21:34` | `2026-11-16 05:21:34` | `-73.60` | `` | `1` |
| 116 | `2026-11-16 13:21:34` | `2026-11-16 05:21:34` | `-73.60` | `` | `1` |
| 117 | `2026-11-16 13:21:34` | `2026-11-16 05:21:34` | `-69.10` | `` | `1` |
| 118 | `2026-11-16 13:21:34` | `2026-11-16 05:21:34` | `-69.20` | `` | `1` |
| 119 | `2026-11-16 13:21:35` | `2026-11-16 05:21:35` | `-68.90` | `` | `1` |
| 120 | `2026-11-16 13:21:35` | `2026-11-16 05:21:35` | `-71.10` | `` | `1` |
| 121 | `2026-11-16 13:21:35` | `2026-11-16 05:21:35` | `-70.70` | `` | `1` |
| 122 | `2026-11-16 13:21:35` | `2026-11-16 05:21:35` | `-69.10` | `` | `1` |
| 123 | `2026-11-16 13:21:35` | `2026-11-16 05:21:35` | `-66.10` | `` | `1` |
| 124 | `2026-11-16 13:21:35` | `2026-11-16 05:21:35` | `-75.80` | `` | `1` |
| 125 | `2026-11-16 13:21:35` | `2026-11-16 05:21:35` | `-76.10` | `` | `1` |
| 126 | `2026-11-16 13:21:36` | `2026-11-16 05:21:36` | `-70.50` | `` | `1` |
| 127 | `2026-11-16 13:21:36` | `2026-11-16 05:21:36` | `-75.70` | `` | `1` |
| 128 | `2026-11-16 13:21:36` | `2026-11-16 05:21:36` | `-75.20` | `` | `1` |
| 129 | `2026-11-16 13:21:36` | `2026-11-16 05:21:36` | `-76.30` | `` | `1` |
| 130 | `2026-11-16 13:21:36` | `2026-11-16 05:21:36` | `-67.40` | `` | `1` |
| 131 | `2026-11-16 13:21:37` | `2026-11-16 05:21:37` | `-73.20` | `` | `1` |
| 132 | `2026-11-16 13:21:37` | `2026-11-16 05:21:37` | `-71.70` | `` | `1` |
| 133 | `2026-11-16 13:21:37` | `2026-11-16 05:21:37` | `-75.60` | `` | `1` |
| 134 | `2026-11-16 13:21:37` | `2026-11-16 05:21:37` | `-75.30` | `` | `1` |
| 135 | `2026-11-16 13:21:37` | `2026-11-16 05:21:37` | `-72.20` | `` | `1` |
| 136 | `2026-11-16 13:21:37` | `2026-11-16 05:21:37` | `-79.70` | `` | `1` |
| 137 | `2026-11-16 13:21:37` | `2026-11-16 05:21:37` | `-71.20` | `` | `1` |
| 138 | `2026-11-16 13:21:38` | `2026-11-16 05:21:38` | `-75.60` | `` | `1` |
| 139 | `2026-11-16 13:21:38` | `2026-11-16 05:21:38` | `-75.40` | `` | `1` |
| 140 | `2026-11-16 13:21:38` | `2026-11-16 05:21:38` | `-74.80` | `` | `1` |
| 141 | `2026-11-16 13:21:38` | `2026-11-16 05:21:38` | `-75.30` | `` | `1` |
| 142 | `2026-11-16 13:21:38` | `2026-11-16 05:21:38` | `-74.20` | `` | `1` |
| 143 | `2026-11-16 13:21:38` | `2026-11-16 05:21:38` | `-75.10` | `` | `1` |
| 144 | `2026-11-16 13:21:38` | `2026-11-16 05:21:38` | `-68.60` | `` | `1` |
| 145 | `2026-11-16 13:21:38` | `2026-11-16 05:21:38` | `-75.70` | `` | `1` |
| 146 | `2026-11-16 13:21:39` | `2026-11-16 05:21:39` | `-68.60` | `` | `1` |
| 147 | `2026-11-16 13:21:39` | `2026-11-16 05:21:39` | `-69.20` | `` | `1` |
| 148 | `2026-11-16 13:21:39` | `2026-11-16 05:21:39` | `-70.80` | `` | `1` |
| 149 | `2026-11-16 13:21:39` | `2026-11-16 05:21:39` | `-68.40` | `` | `1` |
| 150 | `2026-11-16 13:21:39` | `2026-11-16 05:21:39` | `-68.80` | `` | `1` |
| 151 | `2026-11-16 13:21:39` | `2026-11-16 05:21:39` | `-70.30` | `` | `1` |
| 152 | `2026-11-16 13:21:39` | `2026-11-16 05:21:39` | `-74.80` | `` | `1` |
| 153 | `2026-11-16 13:21:40` | `2026-11-16 05:21:40` | `-72.30` | `` | `1` |
| 154 | `2026-11-16 13:21:40` | `2026-11-16 05:21:40` | `-71.60` | `` | `1` |
| 155 | `2026-11-16 13:21:40` | `2026-11-16 05:21:40` | `-72.50` | `` | `1` |
| 156 | `2026-11-16 13:21:40` | `2026-11-16 05:21:40` | `-71.30` | `` | `1` |
| 157 | `2026-11-16 13:21:40` | `2026-11-16 05:21:40` | `-70.00` | `` | `1` |
| 158 | `2026-11-16 13:21:40` | `2026-11-16 05:21:40` | `-70.20` | `` | `1` |
| 159 | `2026-11-16 13:21:40` | `2026-11-16 05:21:40` | `-70.20` | `` | `1` |
| 160 | `2026-11-16 13:21:41` | `2026-11-16 05:21:41` | `-71.00` | `` | `1` |
| 161 | `2026-11-16 13:21:41` | `2026-11-16 05:21:41` | `-69.30` | `` | `1` |
| 162 | `2026-11-16 13:21:41` | `2026-11-16 05:21:41` | `-70.30` | `` | `1` |
| 163 | `2026-11-16 13:21:41` | `2026-11-16 05:21:41` | `-68.10` | `` | `1` |
| 164 | `2026-11-16 13:21:41` | `2026-11-16 05:21:41` | `-69.50` | `` | `1` |
| 165 | `2026-11-16 13:21:41` | `2026-11-16 05:21:41` | `-69.10` | `` | `1` |
| 166 | `2026-11-16 13:21:41` | `2026-11-16 05:21:41` | `-69.30` | `` | `1` |
| 167 | `2026-11-16 13:21:42` | `2026-11-16 05:21:42` | `-69.10` | `` | `1` |
| 168 | `2026-11-16 13:21:42` | `2026-11-16 05:21:42` | `-69.30` | `` | `1` |
| 169 | `2026-11-16 13:21:42` | `2026-11-16 05:21:42` | `-68.60` | `` | `1` |
| 170 | `2026-11-16 13:21:42` | `2026-11-16 05:21:42` | `-70.50` | `` | `1` |
| 171 | `2026-11-16 13:21:42` | `2026-11-16 05:21:42` | `-68.00` | `` | `1` |
| 172 | `2026-11-16 13:21:42` | `2026-11-16 05:21:42` | `-68.70` | `` | `1` |
| 173 | `2026-11-16 13:21:42` | `2026-11-16 05:21:42` | `-68.60` | `` | `1` |
| 174 | `2026-11-16 13:21:43` | `2026-11-16 05:21:43` | `-71.20` | `` | `1` |
| 175 | `2026-11-16 13:21:43` | `2026-11-16 05:21:43` | `-71.70` | `` | `1` |
| 176 | `2026-11-16 13:21:43` | `2026-11-16 05:21:43` | `-69.80` | `` | `1` |
| 177 | `2026-11-16 13:21:43` | `2026-11-16 05:21:43` | `-68.70` | `` | `1` |
| 178 | `2026-11-16 13:21:43` | `2026-11-16 05:21:43` | `-70.60` | `` | `1` |
| 179 | `2026-11-16 13:21:43` | `2026-11-16 05:21:43` | `-70.50` | `` | `1` |
| 180 | `2026-11-16 13:21:43` | `2026-11-16 05:21:43` | `-69.60` | `` | `1` |
| 181 | `2026-11-16 13:21:44` | `2026-11-16 05:21:44` | `-70.80` | `` | `1` |
| 182 | `2026-11-16 13:21:44` | `2026-11-16 05:21:44` | `-70.00` | `` | `1` |
| 183 | `2026-11-16 13:21:44` | `2026-11-16 05:21:44` | `-69.50` | `` | `1` |
| 184 | `2026-11-16 13:21:44` | `2026-11-16 05:21:44` | `-71.20` | `` | `1` |
| 185 | `2026-11-16 13:21:44` | `2026-11-16 05:21:44` | `-71.60` | `` | `1` |
| 186 | `2026-11-16 13:21:44` | `2026-11-16 05:21:44` | `-68.70` | `` | `1` |
| 187 | `2026-11-16 13:21:44` | `2026-11-16 05:21:44` | `-70.30` | `` | `1` |
| 188 | `2026-11-16 13:21:45` | `2026-11-16 05:21:45` | `-70.90` | `` | `1` |
| 189 | `2026-11-16 13:21:45` | `2026-11-16 05:21:45` | `-69.20` | `` | `1` |
| 190 | `2026-11-16 13:21:45` | `2026-11-16 05:21:45` | `-70.10` | `` | `1` |
| 191 | `2026-11-16 13:21:45` | `2026-11-16 05:21:45` | `-69.70` | `` | `1` |
| 192 | `2026-11-16 13:21:45` | `2026-11-16 05:21:45` | `-69.80` | `` | `1` |
| 193 | `2026-11-16 13:21:45` | `2026-11-16 05:21:45` | `-71.30` | `` | `1` |
| 194 | `2026-11-16 13:21:45` | `2026-11-16 05:21:45` | `-70.80` | `` | `1` |
| 195 | `2026-11-16 13:21:46` | `2026-11-16 05:21:46` | `-72.50` | `` | `1` |
| 196 | `2026-11-16 13:21:46` | `2026-11-16 05:21:46` | `-71.50` | `` | `1` |
| 197 | `2026-11-16 13:21:46` | `2026-11-16 05:21:46` | `-73.50` | `` | `1` |
| 198 | `2026-11-16 13:21:46` | `2026-11-16 05:21:46` | `-70.20` | `` | `1` |
| 199 | `2026-11-16 13:21:46` | `2026-11-16 05:21:46` | `-72.20` | `` | `1` |
| 200 | `2026-11-16 13:21:46` | `2026-11-16 05:21:46` | `-73.80` | `` | `1` |
| 201 | `2026-11-16 13:21:47` | `2026-11-16 05:21:47` | `-72.00` | `` | `1` |
| 202 | `2026-11-16 13:21:47` | `2026-11-16 05:21:47` | `-72.40` | `` | `1` |
| 203 | `2026-11-16 13:21:47` | `2026-11-16 05:21:47` | `-72.60` | `` | `1` |
| 204 | `2026-11-16 13:21:47` | `2026-11-16 05:21:47` | `-73.10` | `` | `1` |
| 205 | `2026-11-16 13:21:47` | `2026-11-16 05:21:47` | `-73.50` | `` | `1` |
| 206 | `2026-11-16 13:21:47` | `2026-11-16 05:21:47` | `-73.60` | `` | `1` |
| 207 | `2026-11-16 13:21:47` | `2026-11-16 05:21:47` | `-73.00` | `` | `1` |
| 208 | `2026-11-16 13:21:48` | `2026-11-16 05:21:48` | `-71.10` | `` | `1` |
| 209 | `2026-11-16 13:21:48` | `2026-11-16 05:21:48` | `-71.10` | `` | `1` |
| 210 | `2026-11-16 13:21:48` | `2026-11-16 05:21:48` | `-73.20` | `` | `1` |
| 211 | `2026-11-16 13:21:48` | `2026-11-16 05:21:48` | `-71.40` | `` | `1` |
| 212 | `2026-11-16 13:21:48` | `2026-11-16 05:21:48` | `-70.10` | `` | `1` |
| 213 | `2026-11-16 13:21:48` | `2026-11-16 05:21:48` | `-72.50` | `` | `1` |
| 214 | `2026-11-16 13:21:49` | `2026-11-16 05:21:49` | `-70.50` | `` | `1` |
| 215 | `2026-11-16 13:21:49` | `2026-11-16 05:21:49` | `-71.50` | `` | `1` |
| 216 | `2026-11-16 13:21:49` | `2026-11-16 05:21:49` | `-68.30` | `` | `1` |
| 217 | `2026-11-16 13:21:49` | `2026-11-16 05:21:49` | `-70.50` | `` | `1` |
| 218 | `2026-11-16 13:21:49` | `2026-11-16 05:21:49` | `-68.90` | `` | `1` |
| 219 | `2026-11-16 13:21:49` | `2026-11-16 05:21:49` | `-71.10` | `` | `1` |
| 220 | `2026-11-16 13:21:49` | `2026-11-16 05:21:49` | `-70.80` | `` | `1` |
| 221 | `2026-11-16 13:21:50` | `2026-11-16 05:21:50` | `-78.80` | `` | `1` |
| 222 | `2026-11-16 13:21:50` | `2026-11-16 05:21:50` | `-66.80` | `` | `1` |
| 223 | `2026-11-16 13:21:50` | `2026-11-16 05:21:50` | `-74.40` | `` | `1` |
| 224 | `2026-11-16 13:21:50` | `2026-11-16 05:21:50` | `-76.40` | `` | `1` |
| 225 | `2026-11-16 13:21:50` | `2026-11-16 05:21:50` | `-67.50` | `` | `1` |
| 226 | `2026-11-16 13:21:50` | `2026-11-16 05:21:50` | `-69.90` | `` | `1` |
| 227 | `2026-11-16 13:21:51` | `2026-11-16 05:21:51` | `-73.10` | `` | `1` |
| 228 | `2026-11-16 13:21:51` | `2026-11-16 05:21:51` | `-72.20` | `` | `1` |
| 229 | `2026-11-16 13:21:51` | `2026-11-16 05:21:51` | `-71.80` | `` | `1` |
| 230 | `2026-11-16 13:21:51` | `2026-11-16 05:21:51` | `-72.90` | `` | `1` |
| 231 | `2026-11-16 13:21:51` | `2026-11-16 05:21:51` | `-71.00` | `` | `1` |
| 232 | `2026-11-16 13:21:51` | `2026-11-16 05:21:51` | `-74.60` | `` | `1` |
| 233 | `2026-11-16 13:21:51` | `2026-11-16 05:21:51` | `-70.60` | `` | `1` |
| 234 | `2026-11-16 13:21:52` | `2026-11-16 05:21:52` | `-71.50` | `` | `1` |
| 235 | `2026-11-16 13:21:52` | `2026-11-16 05:21:52` | `-71.50` | `` | `1` |
| 236 | `2026-11-16 13:21:52` | `2026-11-16 05:21:52` | `-70.90` | `` | `1` |
| 237 | `2026-11-16 13:21:52` | `2026-11-16 05:21:52` | `-72.00` | `` | `1` |
| 238 | `2026-11-16 13:21:52` | `2026-11-16 05:21:52` | `-68.70` | `` | `1` |
| 239 | `2026-11-16 13:21:52` | `2026-11-16 05:21:52` | `-70.90` | `` | `1` |
| 240 | `2026-11-16 13:21:52` | `2026-11-16 05:21:52` | `-70.70` | `` | `1` |
| 241 | `2026-11-16 13:21:52` | `2026-11-16 05:21:52` | `-69.80` | `` | `1` |
| 242 | `2026-11-16 13:21:53` | `2026-11-16 05:21:53` | `-67.80` | `` | `1` |
| 243 | `2026-11-16 13:21:53` | `2026-11-16 05:21:53` | `-67.80` | `` | `1` |
| 244 | `2026-11-16 13:21:53` | `2026-11-16 05:21:53` | `-65.20` | `` | `1` |
| 245 | `2026-11-16 13:21:53` | `2026-11-16 05:21:53` | `-66.50` | `` | `1` |
| 246 | `2026-11-16 13:21:53` | `2026-11-16 05:21:53` | `-65.60` | `` | `1` |
| 247 | `2026-11-16 13:21:53` | `2026-11-16 05:21:53` | `-67.90` | `` | `1` |
| 248 | `2026-11-16 13:21:53` | `2026-11-16 05:21:53` | `-65.60` | `` | `1` |
| 249 | `2026-11-16 13:21:53` | `2026-11-16 05:21:53` | `-68.40` | `` | `1` |
| 250 | `2026-11-16 13:21:53` | `2026-11-16 05:21:53` | `-66.90` | `` | `1` |
| 251 | `2026-11-16 13:21:54` | `2026-11-16 05:21:54` | `-70.60` | `` | `1` |
| 252 | `2026-11-16 13:21:54` | `2026-11-16 05:21:54` | `-72.90` | `` | `1` |
| 253 | `2026-11-16 13:21:54` | `2026-11-16 05:21:54` | `-70.50` | `` | `1` |
| 254 | `2026-11-16 13:21:54` | `2026-11-16 05:21:54` | `-71.40` | `` | `1` |
| 255 | `2026-11-16 13:21:54` | `2026-11-16 05:21:54` | `-70.00` | `` | `1` |
| 256 | `2026-11-16 13:21:54` | `2026-11-16 05:21:54` | `-68.90` | `` | `1` |
| 257 | `2026-11-16 13:21:54` | `2026-11-16 05:21:54` | `-70.90` | `` | `1` |
| 258 | `2026-11-16 13:21:55` | `2026-11-16 05:21:55` | `-69.60` | `` | `1` |
| 259 | `2026-11-16 13:21:55` | `2026-11-16 05:21:55` | `-67.70` | `` | `1` |
| 260 | `2026-11-16 13:21:55` | `2026-11-16 05:21:55` | `-68.40` | `` | `1` |
| 261 | `2026-11-16 13:21:55` | `2026-11-16 05:21:55` | `-69.10` | `` | `1` |
| 262 | `2026-11-16 13:21:55` | `2026-11-16 05:21:55` | `-69.40` | `` | `1` |
| 263 | `2026-11-16 13:21:55` | `2026-11-16 05:21:55` | `-74.00` | `` | `1` |
| 264 | `2026-11-16 13:21:55` | `2026-11-16 05:21:55` | `-74.10` | `` | `1` |
| 265 | `2026-11-16 13:21:55` | `2026-11-16 05:21:55` | `-74.60` | `` | `1` |
| 266 | `2026-11-16 13:21:56` | `2026-11-16 05:21:56` | `-68.90` | `` | `1` |
| 267 | `2026-11-16 13:21:56` | `2026-11-16 05:21:56` | `-72.90` | `` | `1` |
| 268 | `2026-11-16 13:21:56` | `2026-11-16 05:21:56` | `-72.30` | `` | `1` |
| 269 | `2026-11-16 13:21:56` | `2026-11-16 05:21:56` | `-71.80` | `` | `1` |
| 270 | `2026-11-16 13:21:56` | `2026-11-16 05:21:56` | `-69.30` | `` | `1` |
| 271 | `2026-11-16 13:21:56` | `2026-11-16 05:21:56` | `-69.00` | `` | `1` |
| 272 | `2026-11-16 13:21:56` | `2026-11-16 05:21:56` | `-73.20` | `` | `1` |
| 273 | `2026-11-16 13:21:56` | `2026-11-16 05:21:56` | `-72.30` | `` | `1` |
| 274 | `2026-11-16 13:21:57` | `2026-11-16 05:21:57` | `-68.90` | `` | `1` |
| 275 | `2026-11-16 13:21:57` | `2026-11-16 05:21:57` | `-68.40` | `` | `1` |
| 276 | `2026-11-16 13:21:57` | `2026-11-16 05:21:57` | `-67.40` | `` | `1` |
| 277 | `2026-11-16 13:21:57` | `2026-11-16 05:21:57` | `-68.80` | `` | `1` |
| 278 | `2026-11-16 13:21:57` | `2026-11-16 05:21:57` | `-68.80` | `` | `1` |
| 279 | `2026-11-16 13:21:57` | `2026-11-16 05:21:57` | `-68.90` | `` | `1` |
| 280 | `2026-11-16 13:21:57` | `2026-11-16 05:21:57` | `-67.70` | `` | `1` |
| 281 | `2026-11-16 13:21:58` | `2026-11-16 05:21:58` | `-74.00` | `` | `1` |
| 282 | `2026-11-16 13:21:58` | `2026-11-16 05:21:58` | `-73.10` | `` | `1` |
| 283 | `2026-11-16 13:21:58` | `2026-11-16 05:21:58` | `-74.80` | `` | `1` |
| 284 | `2026-11-16 13:21:58` | `2026-11-16 05:21:58` | `-73.50` | `` | `1` |
| 285 | `2026-11-16 13:21:58` | `2026-11-16 05:21:58` | `-74.80` | `` | `1` |
| 286 | `2026-11-16 13:21:58` | `2026-11-16 05:21:58` | `-73.20` | `` | `1` |
| 287 | `2026-11-16 13:21:58` | `2026-11-16 05:21:58` | `-74.90` | `` | `1` |
| 288 | `2026-11-16 13:21:58` | `2026-11-16 05:21:58` | `-72.20` | `` | `1` |
| 289 | `2026-11-16 13:21:58` | `2026-11-16 05:21:58` | `-72.10` | `` | `1` |
| 290 | `2026-11-16 13:21:59` | `2026-11-16 05:21:59` | `-71.70` | `` | `1` |
| 291 | `2026-11-16 13:21:59` | `2026-11-16 05:21:59` | `-71.70` | `` | `1` |
| 292 | `2026-11-16 13:21:59` | `2026-11-16 05:21:59` | `-72.40` | `` | `1` |
| 293 | `2026-11-16 13:21:59` | `2026-11-16 05:21:59` | `-73.50` | `` | `1` |
| 294 | `2026-11-16 13:21:59` | `2026-11-16 05:21:59` | `-72.40` | `` | `1` |
| 295 | `2026-11-16 13:21:59` | `2026-11-16 05:21:59` | `-71.50` | `` | `1` |
| 296 | `2026-11-16 13:21:59` | `2026-11-16 05:21:59` | `-72.50` | `` | `1` |
| 297 | `2026-11-16 13:21:59` | `2026-11-16 05:21:59` | `-72.50` | `` | `1` |
| 298 | `2026-11-16 13:21:59` | `2026-11-16 05:21:59` | `-71.80` | `` | `1` |
| 299 | `2026-11-16 13:22:00` | `2026-11-16 05:22:00` | `-69.90` | `` | `1` |
| 300 | `2026-11-16 13:22:00` | `2026-11-16 05:22:00` | `-74.40` | `` | `1` |
| 301 | `2026-11-16 13:22:00` | `2026-11-16 05:22:00` | `-74.20` | `` | `1` |
| 302 | `2026-11-16 13:22:00` | `2026-11-16 05:22:00` | `-70.00` | `` | `1` |
| 303 | `2026-11-16 13:22:00` | `2026-11-16 05:22:00` | `-68.90` | `` | `1` |
| 304 | `2026-11-16 13:22:00` | `2026-11-16 05:22:00` | `-66.10` | `` | `1` |
| 305 | `2026-11-16 13:22:00` | `2026-11-16 05:22:00` | `-67.70` | `` | `1` |
| 306 | `2026-11-16 13:22:01` | `2026-11-16 05:22:01` | `-69.30` | `` | `1` |
| 307 | `2026-11-16 13:22:01` | `2026-11-16 05:22:01` | `-69.20` | `` | `1` |
| 308 | `2026-11-16 13:22:01` | `2026-11-16 05:22:01` | `-73.40` | `` | `1` |
| 309 | `2026-11-16 13:22:01` | `2026-11-16 05:22:01` | `-72.60` | `` | `1` |
| 310 | `2026-11-16 13:22:01` | `2026-11-16 05:22:01` | `-69.50` | `` | `1` |
| 311 | `2026-11-16 13:22:01` | `2026-11-16 05:22:01` | `-68.00` | `` | `1` |
| 312 | `2026-11-16 13:22:01` | `2026-11-16 05:22:01` | `-69.10` | `` | `1` |
| 313 | `2026-11-16 13:22:02` | `2026-11-16 05:22:02` | `-69.90` | `` | `1` |
| 314 | `2026-11-16 13:22:02` | `2026-11-16 05:22:02` | `-72.20` | `` | `1` |
| 315 | `2026-11-16 13:22:02` | `2026-11-16 05:22:02` | `-69.20` | `` | `1` |
| 316 | `2026-11-16 13:22:02` | `2026-11-16 05:22:02` | `-69.60` | `` | `1` |
| 317 | `2026-11-16 13:22:02` | `2026-11-16 05:22:02` | `-72.70` | `` | `1` |
| 318 | `2026-11-16 13:22:02` | `2026-11-16 05:22:02` | `-68.50` | `` | `1` |
| 319 | `2026-11-16 13:22:02` | `2026-11-16 05:22:02` | `-67.20` | `` | `1` |
| 320 | `2026-11-16 13:22:03` | `2026-11-16 05:22:03` | `-69.00` | `` | `1` |
| 321 | `2026-11-16 13:22:03` | `2026-11-16 05:22:03` | `-73.90` | `` | `1` |
| 322 | `2026-11-16 13:22:03` | `2026-11-16 05:22:03` | `-74.00` | `` | `1` |
| 323 | `2026-11-16 13:22:03` | `2026-11-16 05:22:03` | `-70.30` | `` | `1` |
| 324 | `2026-11-16 13:22:03` | `2026-11-16 05:22:03` | `-70.10` | `` | `1` |
| 325 | `2026-11-16 13:22:03` | `2026-11-16 05:22:03` | `-69.00` | `` | `1` |
| 326 | `2026-11-16 13:22:03` | `2026-11-16 05:22:03` | `-69.70` | `` | `1` |
| 327 | `2026-11-16 13:22:04` | `2026-11-16 05:22:04` | `-71.30` | `` | `1` |
| 328 | `2026-11-16 13:22:04` | `2026-11-16 05:22:04` | `-73.60` | `` | `1` |
| 329 | `2026-11-16 13:22:04` | `2026-11-16 05:22:04` | `-73.60` | `` | `1` |
| 330 | `2026-11-16 13:22:04` | `2026-11-16 05:22:04` | `-74.00` | `` | `1` |
| 331 | `2026-11-16 13:22:04` | `2026-11-16 05:22:04` | `-70.20` | `` | `1` |
| 332 | `2026-11-16 13:22:04` | `2026-11-16 05:22:04` | `-73.30` | `` | `1` |
| 333 | `2026-11-16 13:22:04` | `2026-11-16 05:22:04` | `-73.40` | `` | `1` |
| 334 | `2026-11-16 13:22:04` | `2026-11-16 05:22:04` | `-73.70` | `` | `1` |
| 335 | `2026-11-16 13:22:05` | `2026-11-16 05:22:05` | `-70.50` | `` | `1` |
| 336 | `2026-11-16 13:22:05` | `2026-11-16 05:22:05` | `-70.00` | `` | `1` |
| 337 | `2026-11-16 13:22:05` | `2026-11-16 05:22:05` | `-74.80` | `` | `1` |
| 338 | `2026-11-16 13:22:05` | `2026-11-16 05:22:05` | `-70.00` | `` | `1` |
| 339 | `2026-11-16 13:22:05` | `2026-11-16 05:22:05` | `-74.20` | `` | `1` |
| 340 | `2026-11-16 13:22:05` | `2026-11-16 05:22:05` | `-70.20` | `` | `1` |
| 341 | `2026-11-16 13:22:05` | `2026-11-16 05:22:05` | `-70.10` | `` | `1` |
| 342 | `2026-11-16 13:22:05` | `2026-11-16 05:22:05` | `-74.10` | `` | `1` |
| 343 | `2026-11-16 13:22:06` | `2026-11-16 05:22:06` | `-74.40` | `` | `1` |
| 344 | `2026-11-16 13:22:06` | `2026-11-16 05:22:06` | `-74.40` | `` | `1` |
| 345 | `2026-11-16 13:22:06` | `2026-11-16 05:22:06` | `-73.90` | `` | `1` |
| 346 | `2026-11-16 13:22:06` | `2026-11-16 05:22:06` | `-73.80` | `` | `1` |
| 347 | `2026-11-16 13:22:06` | `2026-11-16 05:22:06` | `-74.00` | `` | `1` |
| 348 | `2026-11-16 13:22:06` | `2026-11-16 05:22:06` | `-74.10` | `` | `1` |
| 349 | `2026-11-16 13:22:06` | `2026-11-16 05:22:06` | `-74.40` | `` | `1` |
| 350 | `2026-11-16 13:22:06` | `2026-11-16 05:22:06` | `-74.40` | `` | `1` |
| 351 | `2026-11-16 13:22:07` | `2026-11-16 05:22:07` | `-69.40` | `` | `1` |
| 352 | `2026-11-16 13:22:07` | `2026-11-16 05:22:07` | `-73.90` | `` | `1` |
| 353 | `2026-11-16 13:22:07` | `2026-11-16 05:22:07` | `-75.80` | `` | `1` |
| 354 | `2026-11-16 13:22:07` | `2026-11-16 05:22:07` | `-69.50` | `` | `1` |
| 355 | `2026-11-16 13:22:07` | `2026-11-16 05:22:07` | `-66.70` | `` | `1` |
| 356 | `2026-11-16 13:22:07` | `2026-11-16 05:22:07` | `-69.20` | `` | `1` |
| 357 | `2026-11-16 13:22:07` | `2026-11-16 05:22:07` | `-69.90` | `` | `1` |
| 358 | `2026-11-16 13:22:07` | `2026-11-16 05:22:07` | `-73.50` | `` | `1` |
| 359 | `2026-11-16 13:22:08` | `2026-11-16 05:22:08` | `-68.40` | `` | `1` |
| 360 | `2026-11-16 13:22:08` | `2026-11-16 05:22:08` | `-68.90` | `` | `1` |
| 361 | `2026-11-16 13:22:08` | `2026-11-16 05:22:08` | `-71.00` | `` | `1` |
| 362 | `2026-11-16 13:22:08` | `2026-11-16 05:22:08` | `-68.30` | `` | `1` |
| 363 | `2026-11-16 13:22:08` | `2026-11-16 05:22:08` | `-69.00` | `` | `1` |
| 364 | `2026-11-16 13:22:08` | `2026-11-16 05:22:08` | `-68.90` | `` | `1` |
| 365 | `2026-11-16 13:22:09` | `2026-11-16 05:22:09` | `-70.50` | `` | `1` |
| 366 | `2026-11-16 13:22:09` | `2026-11-16 05:22:09` | `-68.60` | `` | `1` |
| 367 | `2026-11-16 13:22:09` | `2026-11-16 05:22:09` | `-70.50` | `` | `1` |
| 368 | `2026-11-16 13:22:09` | `2026-11-16 05:22:09` | `-68.60` | `` | `1` |
| 369 | `2026-11-16 13:22:09` | `2026-11-16 05:22:09` | `-69.60` | `` | `1` |
| 370 | `2026-11-16 13:22:09` | `2026-11-16 05:22:09` | `-68.00` | `` | `1` |
| 371 | `2026-11-16 13:22:09` | `2026-11-16 05:22:09` | `-71.10` | `` | `1` |
| 372 | `2026-11-16 13:22:10` | `2026-11-16 05:22:10` | `-73.10` | `` | `1` |
| 373 | `2026-11-16 13:22:10` | `2026-11-16 05:22:10` | `-73.60` | `` | `1` |
| 374 | `2026-11-16 13:22:10` | `2026-11-16 05:22:10` | `-72.60` | `` | `1` |
| 375 | `2026-11-16 13:22:10` | `2026-11-16 05:22:10` | `-73.50` | `` | `1` |
| 376 | `2026-11-16 13:22:10` | `2026-11-16 05:22:10` | `-73.60` | `` | `1` |
| 377 | `2026-11-16 13:22:10` | `2026-11-16 05:22:10` | `-72.40` | `` | `1` |
| 378 | `2026-11-16 13:22:10` | `2026-11-16 05:22:10` | `-73.00` | `` | `1` |
| 379 | `2026-11-16 13:22:10` | `2026-11-16 05:22:10` | `-73.00` | `` | `1` |
| 380 | `2026-11-16 13:22:11` | `2026-11-16 05:22:11` | `-70.20` | `` | `1` |
| 381 | `2026-11-16 13:22:11` | `2026-11-16 05:22:11` | `-70.00` | `` | `1` |
| 382 | `2026-11-16 13:22:11` | `2026-11-16 05:22:11` | `-70.30` | `` | `1` |
| 383 | `2026-11-16 13:22:11` | `2026-11-16 05:22:11` | `-69.90` | `` | `1` |
| 384 | `2026-11-16 13:22:11` | `2026-11-16 05:22:11` | `-75.40` | `` | `1` |
| 385 | `2026-11-16 13:22:11` | `2026-11-16 05:22:11` | `-75.30` | `` | `1` |
| 386 | `2026-11-16 13:22:11` | `2026-11-16 05:22:11` | `-75.60` | `` | `1` |
| 387 | `2026-11-16 13:22:11` | `2026-11-16 05:22:11` | `-69.60` | `` | `1` |
| 388 | `2026-11-16 13:22:12` | `2026-11-16 05:22:12` | `-69.90` | `` | `1` |
| 389 | `2026-11-16 13:22:12` | `2026-11-16 05:22:12` | `-69.60` | `` | `1` |
| 390 | `2026-11-16 13:22:12` | `2026-11-16 05:22:12` | `-68.20` | `` | `1` |
| 391 | `2026-11-16 13:22:12` | `2026-11-16 05:22:12` | `-68.60` | `` | `1` |
| 392 | `2026-11-16 13:22:12` | `2026-11-16 05:22:12` | `-69.20` | `` | `1` |
| 393 | `2026-11-16 13:22:12` | `2026-11-16 05:22:12` | `-70.30` | `` | `1` |
| 394 | `2026-11-16 13:22:13` | `2026-11-16 05:22:13` | `-73.60` | `` | `1` |
| 395 | `2026-11-16 13:22:13` | `2026-11-16 05:22:13` | `-69.70` | `` | `1` |
| 396 | `2026-11-16 13:22:13` | `2026-11-16 05:22:13` | `-74.20` | `` | `1` |
| 397 | `2026-11-16 13:22:13` | `2026-11-16 05:22:13` | `-68.40` | `` | `1` |
| 398 | `2026-11-16 13:22:13` | `2026-11-16 05:22:13` | `-73.40` | `` | `1` |
| 399 | `2026-11-16 13:22:13` | `2026-11-16 05:22:13` | `-68.60` | `` | `1` |
| 400 | `2026-11-16 13:22:13` | `2026-11-16 05:22:13` | `-68.90` | `` | `1` |
| 401 | `2026-11-16 13:22:13` | `2026-11-16 05:22:13` | `-68.90` | `` | `1` |
| 402 | `2026-11-16 13:22:14` | `2026-11-16 05:22:14` | `-69.60` | `` | `1` |
| 403 | `2026-11-16 13:22:14` | `2026-11-16 05:22:14` | `-70.10` | `` | `1` |
| 404 | `2026-11-16 13:22:14` | `2026-11-16 05:22:14` | `-69.30` | `` | `1` |
| 405 | `2026-11-16 13:22:14` | `2026-11-16 05:22:14` | `-69.90` | `` | `1` |
| 406 | `2026-11-16 13:22:14` | `2026-11-16 05:22:14` | `-68.40` | `` | `1` |
| 407 | `2026-11-16 13:22:14` | `2026-11-16 05:22:14` | `-68.50` | `` | `1` |
| 408 | `2026-11-16 13:22:14` | `2026-11-16 05:22:14` | `-67.70` | `` | `1` |
| 409 | `2026-11-16 13:22:15` | `2026-11-16 05:22:15` | `-69.90` | `` | `1` |
| 410 | `2026-11-16 13:22:15` | `2026-11-16 05:22:15` | `-70.30` | `` | `1` |
| 411 | `2026-11-16 13:22:15` | `2026-11-16 05:22:15` | `-70.90` | `` | `1` |
| 412 | `2026-11-16 13:22:15` | `2026-11-16 05:22:15` | `-69.60` | `` | `1` |
| 413 | `2026-11-16 13:22:15` | `2026-11-16 05:22:15` | `-70.80` | `` | `1` |
| 414 | `2026-11-16 13:22:15` | `2026-11-16 05:22:15` | `-70.20` | `` | `1` |
| 415 | `2026-11-16 13:22:15` | `2026-11-16 05:22:15` | `-70.30` | `` | `1` |
| 416 | `2026-11-16 13:22:15` | `2026-11-16 05:22:15` | `-70.70` | `` | `1` |
| 417 | `2026-11-16 13:22:16` | `2026-11-16 05:22:16` | `-68.80` | `` | `1` |
| 418 | `2026-11-16 13:22:16` | `2026-11-16 05:22:16` | `-68.50` | `` | `1` |
| 419 | `2026-11-16 13:22:16` | `2026-11-16 05:22:16` | `-69.20` | `` | `1` |
| 420 | `2026-11-16 13:22:16` | `2026-11-16 05:22:16` | `-69.40` | `` | `1` |
| 421 | `2026-11-16 13:22:16` | `2026-11-16 05:22:16` | `-74.10` | `` | `1` |
| 422 | `2026-11-16 13:22:16` | `2026-11-16 05:22:16` | `-73.90` | `` | `1` |
| 423 | `2026-11-16 13:22:16` | `2026-11-16 05:22:16` | `-70.20` | `` | `1` |
| 424 | `2026-11-16 13:22:16` | `2026-11-16 05:22:16` | `-69.90` | `` | `1` |
| 425 | `2026-11-16 13:22:17` | `2026-11-16 05:22:17` | `-74.40` | `` | `1` |
| 426 | `2026-11-16 13:22:17` | `2026-11-16 05:22:17` | `-73.40` | `` | `1` |
| 427 | `2026-11-16 13:22:17` | `2026-11-16 05:22:17` | `-72.20` | `` | `1` |
| 428 | `2026-11-16 13:22:17` | `2026-11-16 05:22:17` | `-72.20` | `` | `1` |
| 429 | `2026-11-16 13:22:17` | `2026-11-16 05:22:17` | `-74.40` | `` | `1` |
| 430 | `2026-11-16 13:22:17` | `2026-11-16 05:22:17` | `-74.30` | `` | `1` |
| 431 | `2026-11-16 13:22:17` | `2026-11-16 05:22:17` | `-73.40` | `` | `1` |
| 432 | `2026-11-16 13:22:17` | `2026-11-16 05:22:17` | `-74.30` | `` | `1` |
| 433 | `2026-11-16 13:22:18` | `2026-11-16 05:22:18` | `-67.10` | `` | `1` |
| 434 | `2026-11-16 13:22:18` | `2026-11-16 05:22:18` | `-74.20` | `` | `1` |
| 435 | `2026-11-16 13:22:18` | `2026-11-16 05:22:18` | `-70.20` | `` | `1` |
| 436 | `2026-11-16 13:22:18` | `2026-11-16 05:22:18` | `-73.70` | `` | `1` |
| 437 | `2026-11-16 13:22:18` | `2026-11-16 05:22:18` | `-74.40` | `` | `1` |
| 438 | `2026-11-16 13:22:18` | `2026-11-16 05:22:18` | `-73.80` | `` | `1` |
| 439 | `2026-11-16 13:22:18` | `2026-11-16 05:22:18` | `-73.10` | `` | `1` |
| 440 | `2026-11-16 13:22:18` | `2026-11-16 05:22:18` | `-69.20` | `` | `1` |
| 441 | `2026-11-16 13:22:19` | `2026-11-16 05:22:19` | `-70.90` | `` | `1` |
| 442 | `2026-11-16 13:22:19` | `2026-11-16 05:22:19` | `-72.00` | `` | `1` |
| 443 | `2026-11-16 13:22:19` | `2026-11-16 05:22:19` | `-73.60` | `` | `1` |
| 444 | `2026-11-16 13:22:19` | `2026-11-16 05:22:19` | `-70.50` | `` | `1` |
| 445 | `2026-11-16 13:22:19` | `2026-11-16 05:22:19` | `-72.90` | `` | `1` |
| 446 | `2026-11-16 13:22:19` | `2026-11-16 05:22:19` | `-71.00` | `` | `1` |
| 447 | `2026-11-16 13:22:19` | `2026-11-16 05:22:19` | `-70.70` | `` | `1` |
| 448 | `2026-11-16 13:22:19` | `2026-11-16 05:22:19` | `-68.80` | `` | `1` |
| 449 | `2026-11-16 13:22:20` | `2026-11-16 05:22:20` | `-72.10` | `` | `1` |
| 450 | `2026-11-16 13:22:20` | `2026-11-16 05:22:20` | `-71.50` | `` | `1` |
| 451 | `2026-11-16 13:22:20` | `2026-11-16 05:22:20` | `-69.70` | `` | `1` |
| 452 | `2026-11-16 13:22:20` | `2026-11-16 05:22:20` | `-72.60` | `` | `1` |
| 453 | `2026-11-16 13:22:20` | `2026-11-16 05:22:20` | `-72.90` | `` | `1` |
| 454 | `2026-11-16 13:22:20` | `2026-11-16 05:22:20` | `-72.20` | `` | `1` |
| 455 | `2026-11-16 13:22:20` | `2026-11-16 05:22:20` | `-71.80` | `` | `1` |
| 456 | `2026-11-16 13:22:20` | `2026-11-16 05:22:20` | `-74.60` | `` | `1` |
| 457 | `2026-11-16 13:22:21` | `2026-11-16 05:22:21` | `-71.50` | `` | `1` |
| 458 | `2026-11-16 13:22:21` | `2026-11-16 05:22:21` | `-69.40` | `` | `1` |
| 459 | `2026-11-16 13:22:21` | `2026-11-16 05:22:21` | `-72.40` | `` | `1` |
| 460 | `2026-11-16 13:22:21` | `2026-11-16 05:22:21` | `-70.10` | `` | `1` |
| 461 | `2026-11-16 13:22:21` | `2026-11-16 05:22:21` | `-70.50` | `` | `1` |
| 462 | `2026-11-16 13:22:21` | `2026-11-16 05:22:21` | `-69.00` | `` | `1` |
| 463 | `2026-11-16 13:22:21` | `2026-11-16 05:22:21` | `-69.20` | `` | `1` |
| 464 | `2026-11-16 13:22:21` | `2026-11-16 05:22:21` | `-74.30` | `` | `1` |
| 465 | `2026-11-16 13:22:22` | `2026-11-16 05:22:22` | `-70.50` | `` | `1` |
| 466 | `2026-11-16 13:22:22` | `2026-11-16 05:22:22` | `-70.50` | `` | `1` |
| 467 | `2026-11-16 13:22:22` | `2026-11-16 05:22:22` | `-66.70` | `` | `1` |
| 468 | `2026-11-16 13:22:22` | `2026-11-16 05:22:22` | `-70.80` | `` | `1` |
| 469 | `2026-11-16 13:22:22` | `2026-11-16 05:22:22` | `-71.10` | `` | `1` |
| 470 | `2026-11-16 13:22:22` | `2026-11-16 05:22:22` | `-70.60` | `` | `1` |
| 471 | `2026-11-16 13:22:22` | `2026-11-16 05:22:22` | `-74.10` | `` | `1` |
| 472 | `2026-11-16 13:22:22` | `2026-11-16 05:22:22` | `-70.90` | `` | `1` |
| 473 | `2026-11-16 13:22:23` | `2026-11-16 05:22:23` | `-71.10` | `` | `1` |
| 474 | `2026-11-16 13:22:23` | `2026-11-16 05:22:23` | `-68.90` | `` | `1` |
| 475 | `2026-11-16 13:22:23` | `2026-11-16 05:22:23` | `-73.20` | `` | `1` |
| 476 | `2026-11-16 13:22:23` | `2026-11-16 05:22:23` | `-69.30` | `` | `1` |
| 477 | `2026-11-16 13:22:23` | `2026-11-16 05:22:23` | `-68.60` | `` | `1` |
| 478 | `2026-11-16 13:22:23` | `2026-11-16 05:22:23` | `-69.70` | `` | `1` |
| 479 | `2026-11-16 13:22:23` | `2026-11-16 05:22:23` | `-73.00` | `` | `1` |
| 480 | `2026-11-16 13:22:24` | `2026-11-16 05:22:24` | `-73.00` | `` | `1` |
| 481 | `2026-11-16 13:22:24` | `2026-11-16 05:22:24` | `-69.80` | `` | `1` |
| 482 | `2026-11-16 13:22:24` | `2026-11-16 05:22:24` | `-70.10` | `` | `1` |
| 483 | `2026-11-16 13:22:24` | `2026-11-16 05:22:24` | `-69.00` | `` | `1` |
| 484 | `2026-11-16 13:22:24` | `2026-11-16 05:22:24` | `-69.30` | `` | `1` |
| 485 | `2026-11-16 13:22:24` | `2026-11-16 05:22:24` | `-70.10` | `` | `1` |
| 486 | `2026-11-16 13:22:24` | `2026-11-16 05:22:24` | `-75.40` | `` | `1` |
| 487 | `2026-11-16 13:22:24` | `2026-11-16 05:22:24` | `-69.80` | `` | `1` |
| 488 | `2026-11-16 13:22:25` | `2026-11-16 05:22:25` | `-69.10` | `` | `1` |
| 489 | `2026-11-16 13:22:25` | `2026-11-16 05:22:25` | `-73.20` | `` | `1` |
| 490 | `2026-11-16 13:22:25` | `2026-11-16 05:22:25` | `-73.90` | `` | `1` |
| 491 | `2026-11-16 13:22:25` | `2026-11-16 05:22:25` | `-68.00` | `` | `1` |
| 492 | `2026-11-16 13:22:25` | `2026-11-16 05:22:25` | `-73.40` | `` | `1` |
| 493 | `2026-11-16 13:22:25` | `2026-11-16 05:22:25` | `-74.60` | `` | `1` |
| 494 | `2026-11-16 13:22:25` | `2026-11-16 05:22:25` | `-72.60` | `` | `1` |
| 495 | `2026-11-16 13:22:25` | `2026-11-16 05:22:25` | `-74.10` | `` | `1` |
| 496 | `2026-11-16 13:22:26` | `2026-11-16 05:22:26` | `-74.30` | `` | `1` |
| 497 | `2026-11-16 13:22:26` | `2026-11-16 05:22:26` | `-73.70` | `` | `1` |
| 498 | `2026-11-16 13:22:26` | `2026-11-16 05:22:26` | `-68.40` | `` | `1` |
| 499 | `2026-11-16 13:22:26` | `2026-11-16 05:22:26` | `-72.70` | `` | `1` |
| 500 | `2026-11-16 13:22:26` | `2026-11-16 05:22:26` | `-74.20` | `` | `1` |
| 501 | `2026-11-16 13:22:26` | `2026-11-16 05:22:26` | `-73.70` | `` | `1` |
| 502 | `2026-11-16 13:22:26` | `2026-11-16 05:22:26` | `-74.40` | `` | `1` |
| 503 | `2026-11-16 13:22:26` | `2026-11-16 05:22:26` | `-73.90` | `` | `1` |
| 504 | `2026-11-16 13:22:26` | `2026-11-16 05:22:26` | `-71.80` | `` | `1` |
| 505 | `2026-11-16 13:22:27` | `2026-11-16 05:22:27` | `-71.40` | `` | `1` |
| 506 | `2026-11-16 13:22:27` | `2026-11-16 05:22:27` | `-72.60` | `` | `1` |
| 507 | `2026-11-16 13:22:27` | `2026-11-16 05:22:27` | `-68.70` | `` | `1` |
| 508 | `2026-11-16 13:22:27` | `2026-11-16 05:22:27` | `-71.70` | `` | `1` |
| 509 | `2026-11-16 13:22:27` | `2026-11-16 05:22:27` | `-72.60` | `` | `1` |
| 510 | `2026-11-16 13:22:27` | `2026-11-16 05:22:27` | `-67.70` | `` | `1` |
| 511 | `2026-11-16 13:22:27` | `2026-11-16 05:22:27` | `-70.70` | `` | `1` |
| 512 | `2026-11-16 13:22:27` | `2026-11-16 05:22:27` | `-71.70` | `` | `1` |
| 513 | `2026-11-16 13:22:28` | `2026-11-16 05:22:28` | `-69.20` | `` | `1` |
| 514 | `2026-11-16 13:22:28` | `2026-11-16 05:22:28` | `-68.10` | `` | `1` |
| 515 | `2026-11-16 13:22:28` | `2026-11-16 05:22:28` | `-74.40` | `` | `1` |
| 516 | `2026-11-16 13:22:28` | `2026-11-16 05:22:28` | `-74.70` | `` | `1` |
| 517 | `2026-11-16 13:22:28` | `2026-11-16 05:22:28` | `-69.90` | `` | `1` |
| 518 | `2026-11-16 13:22:28` | `2026-11-16 05:22:28` | `-69.10` | `` | `1` |
| 519 | `2026-11-16 13:22:28` | `2026-11-16 05:22:28` | `-69.20` | `` | `1` |
| 520 | `2026-11-16 13:22:29` | `2026-11-16 05:22:29` | `-68.60` | `` | `1` |
| 521 | `2026-11-16 13:22:29` | `2026-11-16 05:22:29` | `-73.80` | `` | `1` |
| 522 | `2026-11-16 13:22:29` | `2026-11-16 05:22:29` | `-72.70` | `` | `1` |
| 523 | `2026-11-16 13:22:29` | `2026-11-16 05:22:29` | `-69.40` | `` | `1` |
| 524 | `2026-11-16 13:22:29` | `2026-11-16 05:22:29` | `-70.10` | `` | `1` |
| 525 | `2026-11-16 13:22:29` | `2026-11-16 05:22:29` | `-71.00` | `` | `1` |
| 526 | `2026-11-16 13:22:29` | `2026-11-16 05:22:29` | `-73.70` | `` | `1` |
| 527 | `2026-11-16 13:22:29` | `2026-11-16 05:22:29` | `-73.10` | `` | `1` |
| 528 | `2026-11-16 13:22:30` | `2026-11-16 05:22:30` | `-68.40` | `` | `1` |
| 529 | `2026-11-16 13:22:30` | `2026-11-16 05:22:30` | `-71.70` | `` | `1` |
| 530 | `2026-11-16 13:22:30` | `2026-11-16 05:22:30` | `-70.80` | `` | `1` |
| 531 | `2026-11-16 13:22:30` | `2026-11-16 05:22:30` | `-71.00` | `` | `1` |
| 532 | `2026-11-16 13:22:30` | `2026-11-16 05:22:30` | `-70.20` | `` | `1` |
| 533 | `2026-11-16 13:22:30` | `2026-11-16 05:22:30` | `-68.80` | `` | `1` |
| 534 | `2026-11-16 13:22:30` | `2026-11-16 05:22:30` | `-70.00` | `` | `1` |

</details>

<details>
<summary><b>H2</b> [TIDAK_DIGUNAKAN] — 1.50 m — Gantung vertikal di sisi part | 13:26:56–13:27:28 WITA | N = 245 | tmean = -72.57 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 13:26:56` | `2026-11-16 05:26:56` | `-69.40` | `` | `1` |
| 2 | `2026-11-16 13:26:56` | `2026-11-16 05:26:56` | `-73.40` | `` | `1` |
| 3 | `2026-11-16 13:26:56` | `2026-11-16 05:26:56` | `-70.70` | `` | `1` |
| 4 | `2026-11-16 13:26:56` | `2026-11-16 05:26:56` | `-70.40` | `` | `1` |
| 5 | `2026-11-16 13:26:56` | `2026-11-16 05:26:56` | `-70.80` | `` | `1` |
| 6 | `2026-11-16 13:26:56` | `2026-11-16 05:26:56` | `-70.80` | `` | `1` |
| 7 | `2026-11-16 13:26:56` | `2026-11-16 05:26:56` | `-71.10` | `` | `1` |
| 8 | `2026-11-16 13:26:57` | `2026-11-16 05:26:57` | `-73.30` | `` | `1` |
| 9 | `2026-11-16 13:26:57` | `2026-11-16 05:26:57` | `-71.50` | `` | `1` |
| 10 | `2026-11-16 13:26:57` | `2026-11-16 05:26:57` | `-74.70` | `` | `1` |
| 11 | `2026-11-16 13:26:57` | `2026-11-16 05:26:57` | `-72.50` | `` | `1` |
| 12 | `2026-11-16 13:26:57` | `2026-11-16 05:26:57` | `-73.70` | `` | `1` |
| 13 | `2026-11-16 13:26:57` | `2026-11-16 05:26:57` | `-74.50` | `` | `1` |
| 14 | `2026-11-16 13:26:57` | `2026-11-16 05:26:57` | `-72.30` | `` | `1` |
| 15 | `2026-11-16 13:26:58` | `2026-11-16 05:26:58` | `-71.30` | `` | `1` |
| 16 | `2026-11-16 13:26:58` | `2026-11-16 05:26:58` | `-68.80` | `` | `1` |
| 17 | `2026-11-16 13:26:58` | `2026-11-16 05:26:58` | `-73.70` | `` | `1` |
| 18 | `2026-11-16 13:26:58` | `2026-11-16 05:26:58` | `-74.10` | `` | `1` |
| 19 | `2026-11-16 13:26:58` | `2026-11-16 05:26:58` | `-73.90` | `` | `1` |
| 20 | `2026-11-16 13:26:58` | `2026-11-16 05:26:58` | `-71.50` | `` | `1` |
| 21 | `2026-11-16 13:26:58` | `2026-11-16 05:26:58` | `-73.30` | `` | `1` |
| 22 | `2026-11-16 13:26:59` | `2026-11-16 05:26:59` | `-73.50` | `` | `1` |
| 23 | `2026-11-16 13:26:59` | `2026-11-16 05:26:59` | `-74.80` | `` | `1` |
| 24 | `2026-11-16 13:26:59` | `2026-11-16 05:26:59` | `-72.10` | `` | `1` |
| 25 | `2026-11-16 13:26:59` | `2026-11-16 05:26:59` | `-74.80` | `` | `1` |
| 26 | `2026-11-16 13:26:59` | `2026-11-16 05:26:59` | `-74.30` | `` | `1` |
| 27 | `2026-11-16 13:26:59` | `2026-11-16 05:26:59` | `-72.20` | `` | `1` |
| 28 | `2026-11-16 13:26:59` | `2026-11-16 05:26:59` | `-75.30` | `` | `1` |
| 29 | `2026-11-16 13:26:59` | `2026-11-16 05:26:59` | `-74.50` | `` | `1` |
| 30 | `2026-11-16 13:27:00` | `2026-11-16 05:27:00` | `-74.30` | `` | `1` |
| 31 | `2026-11-16 13:27:00` | `2026-11-16 05:27:00` | `-74.10` | `` | `1` |
| 32 | `2026-11-16 13:27:00` | `2026-11-16 05:27:00` | `-73.90` | `` | `1` |
| 33 | `2026-11-16 13:27:00` | `2026-11-16 05:27:00` | `-74.60` | `` | `1` |
| 34 | `2026-11-16 13:27:00` | `2026-11-16 05:27:00` | `-74.70` | `` | `1` |
| 35 | `2026-11-16 13:27:00` | `2026-11-16 05:27:00` | `-74.70` | `` | `1` |
| 36 | `2026-11-16 13:27:00` | `2026-11-16 05:27:00` | `-73.90` | `` | `1` |
| 37 | `2026-11-16 13:27:00` | `2026-11-16 05:27:00` | `-74.90` | `` | `1` |
| 38 | `2026-11-16 13:27:00` | `2026-11-16 05:27:00` | `-74.80` | `` | `1` |
| 39 | `2026-11-16 13:27:01` | `2026-11-16 05:27:01` | `-72.40` | `` | `1` |
| 40 | `2026-11-16 13:27:01` | `2026-11-16 05:27:01` | `-74.80` | `` | `1` |
| 41 | `2026-11-16 13:27:01` | `2026-11-16 05:27:01` | `-75.10` | `` | `1` |
| 42 | `2026-11-16 13:27:01` | `2026-11-16 05:27:01` | `-72.50` | `` | `1` |
| 43 | `2026-11-16 13:27:01` | `2026-11-16 05:27:01` | `-71.70` | `` | `1` |
| 44 | `2026-11-16 13:27:01` | `2026-11-16 05:27:01` | `-75.20` | `` | `1` |
| 45 | `2026-11-16 13:27:01` | `2026-11-16 05:27:01` | `-74.80` | `` | `1` |
| 46 | `2026-11-16 13:27:02` | `2026-11-16 05:27:02` | `-70.30` | `` | `1` |
| 47 | `2026-11-16 13:27:02` | `2026-11-16 05:27:02` | `-70.20` | `` | `1` |
| 48 | `2026-11-16 13:27:02` | `2026-11-16 05:27:02` | `-71.60` | `` | `1` |
| 49 | `2026-11-16 13:27:02` | `2026-11-16 05:27:02` | `-73.40` | `` | `1` |
| 50 | `2026-11-16 13:27:02` | `2026-11-16 05:27:02` | `-72.30` | `` | `1` |
| 51 | `2026-11-16 13:27:02` | `2026-11-16 05:27:02` | `-71.80` | `` | `1` |
| 52 | `2026-11-16 13:27:03` | `2026-11-16 05:27:03` | `-69.40` | `` | `1` |
| 53 | `2026-11-16 13:27:03` | `2026-11-16 05:27:03` | `-69.80` | `` | `1` |
| 54 | `2026-11-16 13:27:03` | `2026-11-16 05:27:03` | `-70.60` | `` | `1` |
| 55 | `2026-11-16 13:27:03` | `2026-11-16 05:27:03` | `-72.00` | `` | `1` |
| 56 | `2026-11-16 13:27:03` | `2026-11-16 05:27:03` | `-71.00` | `` | `1` |
| 57 | `2026-11-16 13:27:03` | `2026-11-16 05:27:03` | `-71.30` | `` | `1` |
| 58 | `2026-11-16 13:27:04` | `2026-11-16 05:27:04` | `-73.50` | `` | `1` |
| 59 | `2026-11-16 13:27:04` | `2026-11-16 05:27:04` | `-68.80` | `` | `1` |
| 60 | `2026-11-16 13:27:04` | `2026-11-16 05:27:04` | `-73.20` | `` | `1` |
| 61 | `2026-11-16 13:27:04` | `2026-11-16 05:27:04` | `-70.30` | `` | `1` |
| 62 | `2026-11-16 13:27:04` | `2026-11-16 05:27:04` | `-68.90` | `` | `1` |
| 63 | `2026-11-16 13:27:04` | `2026-11-16 05:27:04` | `-71.00` | `` | `1` |
| 64 | `2026-11-16 13:27:04` | `2026-11-16 05:27:04` | `-72.20` | `` | `1` |
| 65 | `2026-11-16 13:27:05` | `2026-11-16 05:27:05` | `-72.70` | `` | `1` |
| 66 | `2026-11-16 13:27:05` | `2026-11-16 05:27:05` | `-71.80` | `` | `1` |
| 67 | `2026-11-16 13:27:05` | `2026-11-16 05:27:05` | `-71.40` | `` | `1` |
| 68 | `2026-11-16 13:27:05` | `2026-11-16 05:27:05` | `-75.20` | `` | `1` |
| 69 | `2026-11-16 13:27:05` | `2026-11-16 05:27:05` | `-74.60` | `` | `1` |
| 70 | `2026-11-16 13:27:05` | `2026-11-16 05:27:05` | `-71.20` | `` | `1` |
| 71 | `2026-11-16 13:27:05` | `2026-11-16 05:27:05` | `-74.00` | `` | `1` |
| 72 | `2026-11-16 13:27:06` | `2026-11-16 05:27:06` | `-71.40` | `` | `1` |
| 73 | `2026-11-16 13:27:06` | `2026-11-16 05:27:06` | `-72.50` | `` | `1` |
| 74 | `2026-11-16 13:27:06` | `2026-11-16 05:27:06` | `-69.00` | `` | `1` |
| 75 | `2026-11-16 13:27:06` | `2026-11-16 05:27:06` | `-73.50` | `` | `1` |
| 76 | `2026-11-16 13:27:06` | `2026-11-16 05:27:06` | `-72.20` | `` | `1` |
| 77 | `2026-11-16 13:27:06` | `2026-11-16 05:27:06` | `-71.20` | `` | `1` |
| 78 | `2026-11-16 13:27:06` | `2026-11-16 05:27:06` | `-69.20` | `` | `1` |
| 79 | `2026-11-16 13:27:07` | `2026-11-16 05:27:07` | `-70.30` | `` | `1` |
| 80 | `2026-11-16 13:27:07` | `2026-11-16 05:27:07` | `-71.00` | `` | `1` |
| 81 | `2026-11-16 13:27:07` | `2026-11-16 05:27:07` | `-71.00` | `` | `1` |
| 82 | `2026-11-16 13:27:07` | `2026-11-16 05:27:07` | `-69.60` | `` | `1` |
| 83 | `2026-11-16 13:27:07` | `2026-11-16 05:27:07` | `-71.00` | `` | `1` |
| 84 | `2026-11-16 13:27:07` | `2026-11-16 05:27:07` | `-70.70` | `` | `1` |
| 85 | `2026-11-16 13:27:08` | `2026-11-16 05:27:08` | `-71.90` | `` | `1` |
| 86 | `2026-11-16 13:27:08` | `2026-11-16 05:27:08` | `-71.40` | `` | `1` |
| 87 | `2026-11-16 13:27:08` | `2026-11-16 05:27:08` | `-70.00` | `` | `1` |
| 88 | `2026-11-16 13:27:08` | `2026-11-16 05:27:08` | `-73.60` | `` | `1` |
| 89 | `2026-11-16 13:27:08` | `2026-11-16 05:27:08` | `-76.40` | `` | `1` |
| 90 | `2026-11-16 13:27:08` | `2026-11-16 05:27:08` | `-69.40` | `` | `1` |
| 91 | `2026-11-16 13:27:08` | `2026-11-16 05:27:08` | `-75.70` | `` | `1` |
| 92 | `2026-11-16 13:27:08` | `2026-11-16 05:27:08` | `-72.30` | `` | `1` |
| 93 | `2026-11-16 13:27:09` | `2026-11-16 05:27:09` | `-75.50` | `` | `1` |
| 94 | `2026-11-16 13:27:09` | `2026-11-16 05:27:09` | `-75.70` | `` | `1` |
| 95 | `2026-11-16 13:27:09` | `2026-11-16 05:27:09` | `-70.80` | `` | `1` |
| 96 | `2026-11-16 13:27:09` | `2026-11-16 05:27:09` | `-71.70` | `` | `1` |
| 97 | `2026-11-16 13:27:09` | `2026-11-16 05:27:09` | `-72.50` | `` | `1` |
| 98 | `2026-11-16 13:27:09` | `2026-11-16 05:27:09` | `-70.80` | `` | `1` |
| 99 | `2026-11-16 13:27:09` | `2026-11-16 05:27:09` | `-72.80` | `` | `1` |
| 100 | `2026-11-16 13:27:10` | `2026-11-16 05:27:10` | `-71.50` | `` | `1` |
| 101 | `2026-11-16 13:27:10` | `2026-11-16 05:27:10` | `-71.90` | `` | `1` |
| 102 | `2026-11-16 13:27:10` | `2026-11-16 05:27:10` | `-72.60` | `` | `1` |
| 103 | `2026-11-16 13:27:10` | `2026-11-16 05:27:10` | `-71.90` | `` | `1` |
| 104 | `2026-11-16 13:27:10` | `2026-11-16 05:27:10` | `-71.00` | `` | `1` |
| 105 | `2026-11-16 13:27:10` | `2026-11-16 05:27:10` | `-71.10` | `` | `1` |
| 106 | `2026-11-16 13:27:11` | `2026-11-16 05:27:11` | `-71.40` | `` | `1` |
| 107 | `2026-11-16 13:27:11` | `2026-11-16 05:27:11` | `-70.70` | `` | `1` |
| 108 | `2026-11-16 13:27:11` | `2026-11-16 05:27:11` | `-71.70` | `` | `1` |
| 109 | `2026-11-16 13:27:11` | `2026-11-16 05:27:11` | `-71.50` | `` | `1` |
| 110 | `2026-11-16 13:27:11` | `2026-11-16 05:27:11` | `-73.50` | `` | `1` |
| 111 | `2026-11-16 13:27:11` | `2026-11-16 05:27:11` | `-69.80` | `` | `1` |
| 112 | `2026-11-16 13:27:12` | `2026-11-16 05:27:12` | `-71.00` | `` | `1` |
| 113 | `2026-11-16 13:27:12` | `2026-11-16 05:27:12` | `-72.70` | `` | `1` |
| 114 | `2026-11-16 13:27:12` | `2026-11-16 05:27:12` | `-69.60` | `` | `1` |
| 115 | `2026-11-16 13:27:12` | `2026-11-16 05:27:12` | `-73.10` | `` | `1` |
| 116 | `2026-11-16 13:27:12` | `2026-11-16 05:27:12` | `-74.00` | `` | `1` |
| 117 | `2026-11-16 13:27:12` | `2026-11-16 05:27:12` | `-69.80` | `` | `1` |
| 118 | `2026-11-16 13:27:12` | `2026-11-16 05:27:12` | `-73.00` | `` | `1` |
| 119 | `2026-11-16 13:27:13` | `2026-11-16 05:27:13` | `-71.50` | `` | `1` |
| 120 | `2026-11-16 13:27:13` | `2026-11-16 05:27:13` | `-71.10` | `` | `1` |
| 121 | `2026-11-16 13:27:13` | `2026-11-16 05:27:13` | `-73.20` | `` | `1` |
| 122 | `2026-11-16 13:27:13` | `2026-11-16 05:27:13` | `-71.80` | `` | `1` |
| 123 | `2026-11-16 13:27:13` | `2026-11-16 05:27:13` | `-72.30` | `` | `1` |
| 124 | `2026-11-16 13:27:13` | `2026-11-16 05:27:13` | `-71.50` | `` | `1` |
| 125 | `2026-11-16 13:27:14` | `2026-11-16 05:27:14` | `-69.60` | `` | `1` |
| 126 | `2026-11-16 13:27:14` | `2026-11-16 05:27:14` | `-70.70` | `` | `1` |
| 127 | `2026-11-16 13:27:14` | `2026-11-16 05:27:14` | `-71.10` | `` | `1` |
| 128 | `2026-11-16 13:27:14` | `2026-11-16 05:27:14` | `-71.20` | `` | `1` |
| 129 | `2026-11-16 13:27:14` | `2026-11-16 05:27:14` | `-72.60` | `` | `1` |
| 130 | `2026-11-16 13:27:14` | `2026-11-16 05:27:14` | `-71.80` | `` | `1` |
| 131 | `2026-11-16 13:27:14` | `2026-11-16 05:27:14` | `-71.10` | `` | `1` |
| 132 | `2026-11-16 13:27:14` | `2026-11-16 05:27:14` | `-74.20` | `` | `1` |
| 133 | `2026-11-16 13:27:15` | `2026-11-16 05:27:15` | `-68.70` | `` | `1` |
| 134 | `2026-11-16 13:27:15` | `2026-11-16 05:27:15` | `-72.50` | `` | `1` |
| 135 | `2026-11-16 13:27:15` | `2026-11-16 05:27:15` | `-70.10` | `` | `1` |
| 136 | `2026-11-16 13:27:15` | `2026-11-16 05:27:15` | `-71.30` | `` | `1` |
| 137 | `2026-11-16 13:27:15` | `2026-11-16 05:27:15` | `-69.00` | `` | `1` |
| 138 | `2026-11-16 13:27:15` | `2026-11-16 05:27:15` | `-70.60` | `` | `1` |
| 139 | `2026-11-16 13:27:15` | `2026-11-16 05:27:15` | `-72.20` | `` | `1` |
| 140 | `2026-11-16 13:27:16` | `2026-11-16 05:27:16` | `-74.70` | `` | `1` |
| 141 | `2026-11-16 13:27:16` | `2026-11-16 05:27:16` | `-68.20` | `` | `1` |
| 142 | `2026-11-16 13:27:16` | `2026-11-16 05:27:16` | `-74.50` | `` | `1` |
| 143 | `2026-11-16 13:27:16` | `2026-11-16 05:27:16` | `-72.00` | `` | `1` |
| 144 | `2026-11-16 13:27:16` | `2026-11-16 05:27:16` | `-73.80` | `` | `1` |
| 145 | `2026-11-16 13:27:16` | `2026-11-16 05:27:16` | `-72.20` | `` | `1` |
| 146 | `2026-11-16 13:27:16` | `2026-11-16 05:27:16` | `-70.00` | `` | `1` |
| 147 | `2026-11-16 13:27:17` | `2026-11-16 05:27:17` | `-71.20` | `` | `1` |
| 148 | `2026-11-16 13:27:17` | `2026-11-16 05:27:17` | `-71.60` | `` | `1` |
| 149 | `2026-11-16 13:27:17` | `2026-11-16 05:27:17` | `-71.10` | `` | `1` |
| 150 | `2026-11-16 13:27:17` | `2026-11-16 05:27:17` | `-71.60` | `` | `1` |
| 151 | `2026-11-16 13:27:17` | `2026-11-16 05:27:17` | `-71.00` | `` | `1` |
| 152 | `2026-11-16 13:27:17` | `2026-11-16 05:27:17` | `-72.30` | `` | `1` |
| 153 | `2026-11-16 13:27:17` | `2026-11-16 05:27:17` | `-71.50` | `` | `1` |
| 154 | `2026-11-16 13:27:18` | `2026-11-16 05:27:18` | `-70.50` | `` | `1` |
| 155 | `2026-11-16 13:27:18` | `2026-11-16 05:27:18` | `-71.10` | `` | `1` |
| 156 | `2026-11-16 13:27:18` | `2026-11-16 05:27:18` | `-72.00` | `` | `1` |
| 157 | `2026-11-16 13:27:18` | `2026-11-16 05:27:18` | `-71.40` | `` | `1` |
| 158 | `2026-11-16 13:27:18` | `2026-11-16 05:27:18` | `-72.50` | `` | `1` |
| 159 | `2026-11-16 13:27:18` | `2026-11-16 05:27:18` | `-70.20` | `` | `1` |
| 160 | `2026-11-16 13:27:18` | `2026-11-16 05:27:18` | `-71.00` | `` | `1` |
| 161 | `2026-11-16 13:27:19` | `2026-11-16 05:27:19` | `-75.90` | `` | `1` |
| 162 | `2026-11-16 13:27:19` | `2026-11-16 05:27:19` | `-76.40` | `` | `1` |
| 163 | `2026-11-16 13:27:19` | `2026-11-16 05:27:19` | `-72.80` | `` | `1` |
| 164 | `2026-11-16 13:27:19` | `2026-11-16 05:27:19` | `-73.30` | `` | `1` |
| 165 | `2026-11-16 13:27:19` | `2026-11-16 05:27:19` | `-76.30` | `` | `1` |
| 166 | `2026-11-16 13:27:19` | `2026-11-16 05:27:19` | `-75.80` | `` | `1` |
| 167 | `2026-11-16 13:27:19` | `2026-11-16 05:27:19` | `-75.40` | `` | `1` |
| 168 | `2026-11-16 13:27:19` | `2026-11-16 05:27:19` | `-73.60` | `` | `1` |
| 169 | `2026-11-16 13:27:20` | `2026-11-16 05:27:20` | `-74.70` | `` | `1` |
| 170 | `2026-11-16 13:27:20` | `2026-11-16 05:27:20` | `-73.60` | `` | `1` |
| 171 | `2026-11-16 13:27:20` | `2026-11-16 05:27:20` | `-75.70` | `` | `1` |
| 172 | `2026-11-16 13:27:20` | `2026-11-16 05:27:20` | `-75.20` | `` | `1` |
| 173 | `2026-11-16 13:27:20` | `2026-11-16 05:27:20` | `-74.30` | `` | `1` |
| 174 | `2026-11-16 13:27:20` | `2026-11-16 05:27:20` | `-74.50` | `` | `1` |
| 175 | `2026-11-16 13:27:20` | `2026-11-16 05:27:20` | `-74.20` | `` | `1` |
| 176 | `2026-11-16 13:27:20` | `2026-11-16 05:27:20` | `-74.30` | `` | `1` |
| 177 | `2026-11-16 13:27:21` | `2026-11-16 05:27:21` | `-73.30` | `` | `1` |
| 178 | `2026-11-16 13:27:21` | `2026-11-16 05:27:21` | `-73.10` | `` | `1` |
| 179 | `2026-11-16 13:27:21` | `2026-11-16 05:27:21` | `-73.10` | `` | `1` |
| 180 | `2026-11-16 13:27:21` | `2026-11-16 05:27:21` | `-73.20` | `` | `1` |
| 181 | `2026-11-16 13:27:21` | `2026-11-16 05:27:21` | `-72.90` | `` | `1` |
| 182 | `2026-11-16 13:27:21` | `2026-11-16 05:27:21` | `-73.10` | `` | `1` |
| 183 | `2026-11-16 13:27:21` | `2026-11-16 05:27:21` | `-73.10` | `` | `1` |
| 184 | `2026-11-16 13:27:21` | `2026-11-16 05:27:21` | `-73.10` | `` | `1` |
| 185 | `2026-11-16 13:27:21` | `2026-11-16 05:27:21` | `-73.50` | `` | `1` |
| 186 | `2026-11-16 13:27:22` | `2026-11-16 05:27:22` | `-73.40` | `` | `1` |
| 187 | `2026-11-16 13:27:22` | `2026-11-16 05:27:22` | `-74.10` | `` | `1` |
| 188 | `2026-11-16 13:27:22` | `2026-11-16 05:27:22` | `-74.90` | `` | `1` |
| 189 | `2026-11-16 13:27:22` | `2026-11-16 05:27:22` | `-68.90` | `` | `1` |
| 190 | `2026-11-16 13:27:22` | `2026-11-16 05:27:22` | `-70.60` | `` | `1` |
| 191 | `2026-11-16 13:27:22` | `2026-11-16 05:27:22` | `-73.10` | `` | `1` |
| 192 | `2026-11-16 13:27:22` | `2026-11-16 05:27:22` | `-74.00` | `` | `1` |
| 193 | `2026-11-16 13:27:22` | `2026-11-16 05:27:22` | `-74.20` | `` | `1` |
| 194 | `2026-11-16 13:27:23` | `2026-11-16 05:27:23` | `-72.80` | `` | `1` |
| 195 | `2026-11-16 13:27:23` | `2026-11-16 05:27:23` | `-74.70` | `` | `1` |
| 196 | `2026-11-16 13:27:23` | `2026-11-16 05:27:23` | `-74.00` | `` | `1` |
| 197 | `2026-11-16 13:27:23` | `2026-11-16 05:27:23` | `-73.10` | `` | `1` |
| 198 | `2026-11-16 13:27:23` | `2026-11-16 05:27:23` | `-69.40` | `` | `1` |
| 199 | `2026-11-16 13:27:23` | `2026-11-16 05:27:23` | `-71.50` | `` | `1` |
| 200 | `2026-11-16 13:27:23` | `2026-11-16 05:27:23` | `-73.40` | `` | `1` |
| 201 | `2026-11-16 13:27:23` | `2026-11-16 05:27:23` | `-73.20` | `` | `1` |
| 202 | `2026-11-16 13:27:23` | `2026-11-16 05:27:23` | `-73.50` | `` | `1` |
| 203 | `2026-11-16 13:27:24` | `2026-11-16 05:27:24` | `-73.90` | `` | `1` |
| 204 | `2026-11-16 13:27:24` | `2026-11-16 05:27:24` | `-73.90` | `` | `1` |
| 205 | `2026-11-16 13:27:24` | `2026-11-16 05:27:24` | `-73.90` | `` | `1` |
| 206 | `2026-11-16 13:27:24` | `2026-11-16 05:27:24` | `-72.90` | `` | `1` |
| 207 | `2026-11-16 13:27:24` | `2026-11-16 05:27:24` | `-73.70` | `` | `1` |
| 208 | `2026-11-16 13:27:24` | `2026-11-16 05:27:24` | `-74.00` | `` | `1` |
| 209 | `2026-11-16 13:27:24` | `2026-11-16 05:27:24` | `-73.30` | `` | `1` |
| 210 | `2026-11-16 13:27:24` | `2026-11-16 05:27:24` | `-74.00` | `` | `1` |
| 211 | `2026-11-16 13:27:24` | `2026-11-16 05:27:24` | `-73.10` | `` | `1` |
| 212 | `2026-11-16 13:27:25` | `2026-11-16 05:27:25` | `-72.70` | `` | `1` |
| 213 | `2026-11-16 13:27:25` | `2026-11-16 05:27:25` | `-71.80` | `` | `1` |
| 214 | `2026-11-16 13:27:25` | `2026-11-16 05:27:25` | `-72.80` | `` | `1` |
| 215 | `2026-11-16 13:27:25` | `2026-11-16 05:27:25` | `-72.70` | `` | `1` |
| 216 | `2026-11-16 13:27:25` | `2026-11-16 05:27:25` | `-71.80` | `` | `1` |
| 217 | `2026-11-16 13:27:25` | `2026-11-16 05:27:25` | `-72.50` | `` | `1` |
| 218 | `2026-11-16 13:27:25` | `2026-11-16 05:27:25` | `-71.90` | `` | `1` |
| 219 | `2026-11-16 13:27:25` | `2026-11-16 05:27:25` | `-72.50` | `` | `1` |
| 220 | `2026-11-16 13:27:26` | `2026-11-16 05:27:26` | `-73.20` | `` | `1` |
| 221 | `2026-11-16 13:27:26` | `2026-11-16 05:27:26` | `-71.90` | `` | `1` |
| 222 | `2026-11-16 13:27:26` | `2026-11-16 05:27:26` | `-74.00` | `` | `1` |
| 223 | `2026-11-16 13:27:26` | `2026-11-16 05:27:26` | `-73.40` | `` | `1` |
| 224 | `2026-11-16 13:27:26` | `2026-11-16 05:27:26` | `-73.20` | `` | `1` |
| 225 | `2026-11-16 13:27:26` | `2026-11-16 05:27:26` | `-73.00` | `` | `1` |
| 226 | `2026-11-16 13:27:26` | `2026-11-16 05:27:26` | `-73.40` | `` | `1` |
| 227 | `2026-11-16 13:27:26` | `2026-11-16 05:27:26` | `-73.00` | `` | `1` |
| 228 | `2026-11-16 13:27:26` | `2026-11-16 05:27:26` | `-72.70` | `` | `1` |
| 229 | `2026-11-16 13:27:27` | `2026-11-16 05:27:27` | `-73.10` | `` | `1` |
| 230 | `2026-11-16 13:27:27` | `2026-11-16 05:27:27` | `-72.90` | `` | `1` |
| 231 | `2026-11-16 13:27:27` | `2026-11-16 05:27:27` | `-73.00` | `` | `1` |
| 232 | `2026-11-16 13:27:27` | `2026-11-16 05:27:27` | `-73.10` | `` | `1` |
| 233 | `2026-11-16 13:27:27` | `2026-11-16 05:27:27` | `-73.10` | `` | `1` |
| 234 | `2026-11-16 13:27:27` | `2026-11-16 05:27:27` | `-72.80` | `` | `1` |
| 235 | `2026-11-16 13:27:27` | `2026-11-16 05:27:27` | `-73.00` | `` | `1` |
| 236 | `2026-11-16 13:27:27` | `2026-11-16 05:27:27` | `-72.80` | `` | `1` |
| 237 | `2026-11-16 13:27:27` | `2026-11-16 05:27:27` | `-73.70` | `` | `1` |
| 238 | `2026-11-16 13:27:28` | `2026-11-16 05:27:28` | `-73.60` | `` | `1` |
| 239 | `2026-11-16 13:27:28` | `2026-11-16 05:27:28` | `-73.60` | `` | `1` |
| 240 | `2026-11-16 13:27:28` | `2026-11-16 05:27:28` | `-73.60` | `` | `1` |
| 241 | `2026-11-16 13:27:28` | `2026-11-16 05:27:28` | `-73.90` | `` | `1` |
| 242 | `2026-11-16 13:27:28` | `2026-11-16 05:27:28` | `-72.70` | `` | `1` |
| 243 | `2026-11-16 13:27:28` | `2026-11-16 05:27:28` | `-73.20` | `` | `1` |
| 244 | `2026-11-16 13:27:28` | `2026-11-16 05:27:28` | `-71.80` | `` | `1` |
| 245 | `2026-11-16 13:27:28` | `2026-11-16 05:27:28` | `-72.00` | `` | `1` |

</details>

<details>
<summary><b>H3</b> [TIDAK_DIGUNAKAN] — 2.00 m — Gantung vertikal di sisi part | 13:31:53–13:32:25 WITA | N = 232 | tmean = -76.28 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 13:31:53` | `2026-11-16 05:31:53` | `-76.90` | `` | `1` |
| 2 | `2026-11-16 13:31:53` | `2026-11-16 05:31:53` | `-76.90` | `` | `1` |
| 3 | `2026-11-16 13:31:53` | `2026-11-16 05:31:53` | `-75.90` | `` | `1` |
| 4 | `2026-11-16 13:31:53` | `2026-11-16 05:31:53` | `-76.10` | `` | `1` |
| 5 | `2026-11-16 13:31:53` | `2026-11-16 05:31:53` | `-76.00` | `` | `1` |
| 6 | `2026-11-16 13:31:53` | `2026-11-16 05:31:53` | `-75.90` | `` | `1` |
| 7 | `2026-11-16 13:31:53` | `2026-11-16 05:31:53` | `-77.50` | `` | `1` |
| 8 | `2026-11-16 13:31:53` | `2026-11-16 05:31:53` | `-77.00` | `` | `1` |
| 9 | `2026-11-16 13:31:53` | `2026-11-16 05:31:53` | `-75.80` | `` | `1` |
| 10 | `2026-11-16 13:31:54` | `2026-11-16 05:31:54` | `-73.40` | `` | `1` |
| 11 | `2026-11-16 13:31:54` | `2026-11-16 05:31:54` | `-71.90` | `` | `1` |
| 12 | `2026-11-16 13:31:54` | `2026-11-16 05:31:54` | `-74.80` | `` | `1` |
| 13 | `2026-11-16 13:31:54` | `2026-11-16 05:31:54` | `-76.30` | `` | `1` |
| 14 | `2026-11-16 13:31:54` | `2026-11-16 05:31:54` | `-76.80` | `` | `1` |
| 15 | `2026-11-16 13:31:54` | `2026-11-16 05:31:54` | `-76.20` | `` | `1` |
| 16 | `2026-11-16 13:31:55` | `2026-11-16 05:31:55` | `-75.50` | `` | `1` |
| 17 | `2026-11-16 13:31:55` | `2026-11-16 05:31:55` | `-76.30` | `` | `1` |
| 18 | `2026-11-16 13:31:55` | `2026-11-16 05:31:55` | `-73.70` | `` | `1` |
| 19 | `2026-11-16 13:31:55` | `2026-11-16 05:31:55` | `-78.20` | `` | `1` |
| 20 | `2026-11-16 13:31:55` | `2026-11-16 05:31:55` | `-73.70` | `` | `1` |
| 21 | `2026-11-16 13:31:55` | `2026-11-16 05:31:55` | `-77.10` | `` | `1` |
| 22 | `2026-11-16 13:31:55` | `2026-11-16 05:31:55` | `-73.70` | `` | `1` |
| 23 | `2026-11-16 13:31:56` | `2026-11-16 05:31:56` | `-78.70` | `` | `1` |
| 24 | `2026-11-16 13:31:56` | `2026-11-16 05:31:56` | `-76.80` | `` | `1` |
| 25 | `2026-11-16 13:31:56` | `2026-11-16 05:31:56` | `-77.70` | `` | `1` |
| 26 | `2026-11-16 13:31:56` | `2026-11-16 05:31:56` | `-77.20` | `` | `1` |
| 27 | `2026-11-16 13:31:56` | `2026-11-16 05:31:56` | `-77.50` | `` | `1` |
| 28 | `2026-11-16 13:31:56` | `2026-11-16 05:31:56` | `-80.00` | `` | `1` |
| 29 | `2026-11-16 13:31:57` | `2026-11-16 05:31:57` | `-76.20` | `` | `1` |
| 30 | `2026-11-16 13:31:57` | `2026-11-16 05:31:57` | `-76.10` | `` | `1` |
| 31 | `2026-11-16 13:31:57` | `2026-11-16 05:31:57` | `-75.80` | `` | `1` |
| 32 | `2026-11-16 13:31:57` | `2026-11-16 05:31:57` | `-76.50` | `` | `1` |
| 33 | `2026-11-16 13:31:57` | `2026-11-16 05:31:57` | `-75.20` | `` | `1` |
| 34 | `2026-11-16 13:31:57` | `2026-11-16 05:31:57` | `-75.00` | `` | `1` |
| 35 | `2026-11-16 13:31:57` | `2026-11-16 05:31:57` | `-76.80` | `` | `1` |
| 36 | `2026-11-16 13:31:58` | `2026-11-16 05:31:58` | `-72.60` | `` | `1` |
| 37 | `2026-11-16 13:31:58` | `2026-11-16 05:31:58` | `-74.80` | `` | `1` |
| 38 | `2026-11-16 13:31:58` | `2026-11-16 05:31:58` | `-76.80` | `` | `1` |
| 39 | `2026-11-16 13:31:58` | `2026-11-16 05:31:58` | `-73.10` | `` | `1` |
| 40 | `2026-11-16 13:31:58` | `2026-11-16 05:31:58` | `-76.10` | `` | `1` |
| 41 | `2026-11-16 13:31:58` | `2026-11-16 05:31:58` | `-76.50` | `` | `1` |
| 42 | `2026-11-16 13:31:58` | `2026-11-16 05:31:58` | `-76.70` | `` | `1` |
| 43 | `2026-11-16 13:31:58` | `2026-11-16 05:31:58` | `-76.60` | `` | `1` |
| 44 | `2026-11-16 13:31:59` | `2026-11-16 05:31:59` | `-77.20` | `` | `1` |
| 45 | `2026-11-16 13:31:59` | `2026-11-16 05:31:59` | `-76.40` | `` | `1` |
| 46 | `2026-11-16 13:31:59` | `2026-11-16 05:31:59` | `-72.70` | `` | `1` |
| 47 | `2026-11-16 13:31:59` | `2026-11-16 05:31:59` | `-77.40` | `` | `1` |
| 48 | `2026-11-16 13:31:59` | `2026-11-16 05:31:59` | `-75.50` | `` | `1` |
| 49 | `2026-11-16 13:31:59` | `2026-11-16 05:31:59` | `-77.00` | `` | `1` |
| 50 | `2026-11-16 13:31:59` | `2026-11-16 05:31:59` | `-75.20` | `` | `1` |
| 51 | `2026-11-16 13:32:00` | `2026-11-16 05:32:00` | `-77.80` | `` | `1` |
| 52 | `2026-11-16 13:32:00` | `2026-11-16 05:32:00` | `-72.20` | `` | `1` |
| 53 | `2026-11-16 13:32:00` | `2026-11-16 05:32:00` | `-77.20` | `` | `1` |
| 54 | `2026-11-16 13:32:00` | `2026-11-16 05:32:00` | `-74.70` | `` | `1` |
| 55 | `2026-11-16 13:32:00` | `2026-11-16 05:32:00` | `-77.70` | `` | `1` |
| 56 | `2026-11-16 13:32:00` | `2026-11-16 05:32:00` | `-71.60` | `` | `1` |
| 57 | `2026-11-16 13:32:01` | `2026-11-16 05:32:01` | `-77.90` | `` | `1` |
| 58 | `2026-11-16 13:32:01` | `2026-11-16 05:32:01` | `-76.80` | `` | `1` |
| 59 | `2026-11-16 13:32:01` | `2026-11-16 05:32:01` | `-76.60` | `` | `1` |
| 60 | `2026-11-16 13:32:01` | `2026-11-16 05:32:01` | `-77.10` | `` | `1` |
| 61 | `2026-11-16 13:32:01` | `2026-11-16 05:32:01` | `-77.10` | `` | `1` |
| 62 | `2026-11-16 13:32:01` | `2026-11-16 05:32:01` | `-77.30` | `` | `1` |
| 63 | `2026-11-16 13:32:01` | `2026-11-16 05:32:01` | `-77.90` | `` | `1` |
| 64 | `2026-11-16 13:32:02` | `2026-11-16 05:32:02` | `-76.50` | `` | `1` |
| 65 | `2026-11-16 13:32:02` | `2026-11-16 05:32:02` | `-76.10` | `` | `1` |
| 66 | `2026-11-16 13:32:02` | `2026-11-16 05:32:02` | `-76.20` | `` | `1` |
| 67 | `2026-11-16 13:32:02` | `2026-11-16 05:32:02` | `-73.10` | `` | `1` |
| 68 | `2026-11-16 13:32:02` | `2026-11-16 05:32:02` | `-76.30` | `` | `1` |
| 69 | `2026-11-16 13:32:02` | `2026-11-16 05:32:02` | `-75.90` | `` | `1` |
| 70 | `2026-11-16 13:32:02` | `2026-11-16 05:32:02` | `-75.00` | `` | `1` |
| 71 | `2026-11-16 13:32:02` | `2026-11-16 05:32:02` | `-74.00` | `` | `1` |
| 72 | `2026-11-16 13:32:03` | `2026-11-16 05:32:03` | `-73.60` | `` | `1` |
| 73 | `2026-11-16 13:32:03` | `2026-11-16 05:32:03` | `-77.10` | `` | `1` |
| 74 | `2026-11-16 13:32:03` | `2026-11-16 05:32:03` | `-71.90` | `` | `1` |
| 75 | `2026-11-16 13:32:03` | `2026-11-16 05:32:03` | `-73.20` | `` | `1` |
| 76 | `2026-11-16 13:32:03` | `2026-11-16 05:32:03` | `-77.00` | `` | `1` |
| 77 | `2026-11-16 13:32:03` | `2026-11-16 05:32:03` | `-71.60` | `` | `1` |
| 78 | `2026-11-16 13:32:03` | `2026-11-16 05:32:03` | `-75.50` | `` | `1` |
| 79 | `2026-11-16 13:32:03` | `2026-11-16 05:32:03` | `-75.60` | `` | `1` |
| 80 | `2026-11-16 13:32:04` | `2026-11-16 05:32:04` | `-76.70` | `` | `1` |
| 81 | `2026-11-16 13:32:04` | `2026-11-16 05:32:04` | `-77.10` | `` | `1` |
| 82 | `2026-11-16 13:32:04` | `2026-11-16 05:32:04` | `-75.20` | `` | `1` |
| 83 | `2026-11-16 13:32:04` | `2026-11-16 05:32:04` | `-77.40` | `` | `1` |
| 84 | `2026-11-16 13:32:04` | `2026-11-16 05:32:04` | `-76.60` | `` | `1` |
| 85 | `2026-11-16 13:32:04` | `2026-11-16 05:32:04` | `-74.40` | `` | `1` |
| 86 | `2026-11-16 13:32:04` | `2026-11-16 05:32:04` | `-75.60` | `` | `1` |
| 87 | `2026-11-16 13:32:05` | `2026-11-16 05:32:05` | `-77.60` | `` | `1` |
| 88 | `2026-11-16 13:32:05` | `2026-11-16 05:32:05` | `-76.40` | `` | `1` |
| 89 | `2026-11-16 13:32:05` | `2026-11-16 05:32:05` | `-75.60` | `` | `1` |
| 90 | `2026-11-16 13:32:05` | `2026-11-16 05:32:05` | `-76.80` | `` | `1` |
| 91 | `2026-11-16 13:32:05` | `2026-11-16 05:32:05` | `-77.20` | `` | `1` |
| 92 | `2026-11-16 13:32:05` | `2026-11-16 05:32:05` | `-77.80` | `` | `1` |
| 93 | `2026-11-16 13:32:06` | `2026-11-16 05:32:06` | `-76.70` | `` | `1` |
| 94 | `2026-11-16 13:32:06` | `2026-11-16 05:32:06` | `-77.20` | `` | `1` |
| 95 | `2026-11-16 13:32:06` | `2026-11-16 05:32:06` | `-77.20` | `` | `1` |
| 96 | `2026-11-16 13:32:06` | `2026-11-16 05:32:06` | `-77.10` | `` | `1` |
| 97 | `2026-11-16 13:32:06` | `2026-11-16 05:32:06` | `-74.60` | `` | `1` |
| 98 | `2026-11-16 13:32:06` | `2026-11-16 05:32:06` | `-72.10` | `` | `1` |
| 99 | `2026-11-16 13:32:06` | `2026-11-16 05:32:06` | `-76.40` | `` | `1` |
| 100 | `2026-11-16 13:32:07` | `2026-11-16 05:32:07` | `-76.50` | `` | `1` |
| 101 | `2026-11-16 13:32:07` | `2026-11-16 05:32:07` | `-76.10` | `` | `1` |
| 102 | `2026-11-16 13:32:07` | `2026-11-16 05:32:07` | `-74.90` | `` | `1` |
| 103 | `2026-11-16 13:32:07` | `2026-11-16 05:32:07` | `-74.50` | `` | `1` |
| 104 | `2026-11-16 13:32:07` | `2026-11-16 05:32:07` | `-77.10` | `` | `1` |
| 105 | `2026-11-16 13:32:07` | `2026-11-16 05:32:07` | `-72.20` | `` | `1` |
| 106 | `2026-11-16 13:32:07` | `2026-11-16 05:32:07` | `-77.30` | `` | `1` |
| 107 | `2026-11-16 13:32:07` | `2026-11-16 05:32:07` | `-77.20` | `` | `1` |
| 108 | `2026-11-16 13:32:08` | `2026-11-16 05:32:08` | `-76.80` | `` | `1` |
| 109 | `2026-11-16 13:32:08` | `2026-11-16 05:32:08` | `-72.00` | `` | `1` |
| 110 | `2026-11-16 13:32:08` | `2026-11-16 05:32:08` | `-76.00` | `` | `1` |
| 111 | `2026-11-16 13:32:08` | `2026-11-16 05:32:08` | `-76.80` | `` | `1` |
| 112 | `2026-11-16 13:32:08` | `2026-11-16 05:32:08` | `-74.00` | `` | `1` |
| 113 | `2026-11-16 13:32:08` | `2026-11-16 05:32:08` | `-76.50` | `` | `1` |
| 114 | `2026-11-16 13:32:08` | `2026-11-16 05:32:08` | `-72.20` | `` | `1` |
| 115 | `2026-11-16 13:32:09` | `2026-11-16 05:32:09` | `-73.50` | `` | `1` |
| 116 | `2026-11-16 13:32:09` | `2026-11-16 05:32:09` | `-77.20` | `` | `1` |
| 117 | `2026-11-16 13:32:09` | `2026-11-16 05:32:09` | `-78.10` | `` | `1` |
| 118 | `2026-11-16 13:32:09` | `2026-11-16 05:32:09` | `-78.80` | `` | `1` |
| 119 | `2026-11-16 13:32:09` | `2026-11-16 05:32:09` | `-78.50` | `` | `1` |
| 120 | `2026-11-16 13:32:09` | `2026-11-16 05:32:09` | `-77.80` | `` | `1` |
| 121 | `2026-11-16 13:32:10` | `2026-11-16 05:32:10` | `-73.00` | `` | `1` |
| 122 | `2026-11-16 13:32:10` | `2026-11-16 05:32:10` | `-72.70` | `` | `1` |
| 123 | `2026-11-16 13:32:10` | `2026-11-16 05:32:10` | `-75.60` | `` | `1` |
| 124 | `2026-11-16 13:32:10` | `2026-11-16 05:32:10` | `-78.10` | `` | `1` |
| 125 | `2026-11-16 13:32:10` | `2026-11-16 05:32:10` | `-76.10` | `` | `1` |
| 126 | `2026-11-16 13:32:10` | `2026-11-16 05:32:10` | `-75.60` | `` | `1` |
| 127 | `2026-11-16 13:32:10` | `2026-11-16 05:32:10` | `-76.00` | `` | `1` |
| 128 | `2026-11-16 13:32:11` | `2026-11-16 05:32:11` | `-78.00` | `` | `1` |
| 129 | `2026-11-16 13:32:11` | `2026-11-16 05:32:11` | `-77.30` | `` | `1` |
| 130 | `2026-11-16 13:32:11` | `2026-11-16 05:32:11` | `-73.50` | `` | `1` |
| 131 | `2026-11-16 13:32:11` | `2026-11-16 05:32:11` | `-77.60` | `` | `1` |
| 132 | `2026-11-16 13:32:11` | `2026-11-16 05:32:11` | `-77.70` | `` | `1` |
| 133 | `2026-11-16 13:32:11` | `2026-11-16 05:32:11` | `-77.90` | `` | `1` |
| 134 | `2026-11-16 13:32:11` | `2026-11-16 05:32:11` | `-76.60` | `` | `1` |
| 135 | `2026-11-16 13:32:12` | `2026-11-16 05:32:12` | `-75.20` | `` | `1` |
| 136 | `2026-11-16 13:32:12` | `2026-11-16 05:32:12` | `-75.70` | `` | `1` |
| 137 | `2026-11-16 13:32:12` | `2026-11-16 05:32:12` | `-75.60` | `` | `1` |
| 138 | `2026-11-16 13:32:12` | `2026-11-16 05:32:12` | `-75.30` | `` | `1` |
| 139 | `2026-11-16 13:32:12` | `2026-11-16 05:32:12` | `-74.20` | `` | `1` |
| 140 | `2026-11-16 13:32:12` | `2026-11-16 05:32:12` | `-71.00` | `` | `1` |
| 141 | `2026-11-16 13:32:12` | `2026-11-16 05:32:12` | `-73.20` | `` | `1` |
| 142 | `2026-11-16 13:32:13` | `2026-11-16 05:32:13` | `-76.10` | `` | `1` |
| 143 | `2026-11-16 13:32:13` | `2026-11-16 05:32:13` | `-73.60` | `` | `1` |
| 144 | `2026-11-16 13:32:13` | `2026-11-16 05:32:13` | `-73.10` | `` | `1` |
| 145 | `2026-11-16 13:32:13` | `2026-11-16 05:32:13` | `-78.40` | `` | `1` |
| 146 | `2026-11-16 13:32:13` | `2026-11-16 05:32:13` | `-76.00` | `` | `1` |
| 147 | `2026-11-16 13:32:13` | `2026-11-16 05:32:13` | `-73.20` | `` | `1` |
| 148 | `2026-11-16 13:32:14` | `2026-11-16 05:32:14` | `-77.70` | `` | `1` |
| 149 | `2026-11-16 13:32:14` | `2026-11-16 05:32:14` | `-77.10` | `` | `1` |
| 150 | `2026-11-16 13:32:14` | `2026-11-16 05:32:14` | `-78.00` | `` | `1` |
| 151 | `2026-11-16 13:32:14` | `2026-11-16 05:32:14` | `-78.00` | `` | `1` |
| 152 | `2026-11-16 13:32:14` | `2026-11-16 05:32:14` | `-78.10` | `` | `1` |
| 153 | `2026-11-16 13:32:14` | `2026-11-16 05:32:14` | `-76.20` | `` | `1` |
| 154 | `2026-11-16 13:32:15` | `2026-11-16 05:32:15` | `-76.50` | `` | `1` |
| 155 | `2026-11-16 13:32:15` | `2026-11-16 05:32:15` | `-77.20` | `` | `1` |
| 156 | `2026-11-16 13:32:15` | `2026-11-16 05:32:15` | `-76.20` | `` | `1` |
| 157 | `2026-11-16 13:32:15` | `2026-11-16 05:32:15` | `-76.90` | `` | `1` |
| 158 | `2026-11-16 13:32:15` | `2026-11-16 05:32:15` | `-75.10` | `` | `1` |
| 159 | `2026-11-16 13:32:15` | `2026-11-16 05:32:15` | `-75.90` | `` | `1` |
| 160 | `2026-11-16 13:32:15` | `2026-11-16 05:32:15` | `-75.50` | `` | `1` |
| 161 | `2026-11-16 13:32:15` | `2026-11-16 05:32:15` | `-76.40` | `` | `1` |
| 162 | `2026-11-16 13:32:15` | `2026-11-16 05:32:15` | `-75.50` | `` | `1` |
| 163 | `2026-11-16 13:32:16` | `2026-11-16 05:32:16` | `-71.70` | `` | `1` |
| 164 | `2026-11-16 13:32:16` | `2026-11-16 05:32:16` | `-77.20` | `` | `1` |
| 165 | `2026-11-16 13:32:16` | `2026-11-16 05:32:16` | `-76.00` | `` | `1` |
| 166 | `2026-11-16 13:32:16` | `2026-11-16 05:32:16` | `-73.00` | `` | `1` |
| 167 | `2026-11-16 13:32:16` | `2026-11-16 05:32:16` | `-75.90` | `` | `1` |
| 168 | `2026-11-16 13:32:16` | `2026-11-16 05:32:16` | `-77.20` | `` | `1` |
| 169 | `2026-11-16 13:32:16` | `2026-11-16 05:32:16` | `-73.60` | `` | `1` |
| 170 | `2026-11-16 13:32:17` | `2026-11-16 05:32:17` | `-76.50` | `` | `1` |
| 171 | `2026-11-16 13:32:17` | `2026-11-16 05:32:17` | `-74.90` | `` | `1` |
| 172 | `2026-11-16 13:32:17` | `2026-11-16 05:32:17` | `-76.60` | `` | `1` |
| 173 | `2026-11-16 13:32:17` | `2026-11-16 05:32:17` | `-75.30` | `` | `1` |
| 174 | `2026-11-16 13:32:17` | `2026-11-16 05:32:17` | `-77.20` | `` | `1` |
| 175 | `2026-11-16 13:32:17` | `2026-11-16 05:32:17` | `-78.20` | `` | `1` |
| 176 | `2026-11-16 13:32:17` | `2026-11-16 05:32:17` | `-73.80` | `` | `1` |
| 177 | `2026-11-16 13:32:18` | `2026-11-16 05:32:18` | `-77.60` | `` | `1` |
| 178 | `2026-11-16 13:32:18` | `2026-11-16 05:32:18` | `-78.50` | `` | `1` |
| 179 | `2026-11-16 13:32:18` | `2026-11-16 05:32:18` | `-78.40` | `` | `1` |
| 180 | `2026-11-16 13:32:18` | `2026-11-16 05:32:18` | `-75.80` | `` | `1` |
| 181 | `2026-11-16 13:32:18` | `2026-11-16 05:32:18` | `-77.10` | `` | `1` |
| 182 | `2026-11-16 13:32:19` | `2026-11-16 05:32:19` | `-76.40` | `` | `1` |
| 183 | `2026-11-16 13:32:19` | `2026-11-16 05:32:19` | `-76.60` | `` | `1` |
| 184 | `2026-11-16 13:32:19` | `2026-11-16 05:32:19` | `-78.20` | `` | `1` |
| 185 | `2026-11-16 13:32:19` | `2026-11-16 05:32:19` | `-76.40` | `` | `1` |
| 186 | `2026-11-16 13:32:19` | `2026-11-16 05:32:19` | `-75.90` | `` | `1` |
| 187 | `2026-11-16 13:32:19` | `2026-11-16 05:32:19` | `-76.10` | `` | `1` |
| 188 | `2026-11-16 13:32:19` | `2026-11-16 05:32:19` | `-77.60` | `` | `1` |
| 189 | `2026-11-16 13:32:19` | `2026-11-16 05:32:19` | `-76.20` | `` | `1` |
| 190 | `2026-11-16 13:32:19` | `2026-11-16 05:32:19` | `-77.10` | `` | `1` |
| 191 | `2026-11-16 13:32:20` | `2026-11-16 05:32:20` | `-76.80` | `` | `1` |
| 192 | `2026-11-16 13:32:20` | `2026-11-16 05:32:20` | `-74.20` | `` | `1` |
| 193 | `2026-11-16 13:32:20` | `2026-11-16 05:32:20` | `-76.70` | `` | `1` |
| 194 | `2026-11-16 13:32:20` | `2026-11-16 05:32:20` | `-73.60` | `` | `1` |
| 195 | `2026-11-16 13:32:20` | `2026-11-16 05:32:20` | `-76.80` | `` | `1` |
| 196 | `2026-11-16 13:32:20` | `2026-11-16 05:32:20` | `-76.70` | `` | `1` |
| 197 | `2026-11-16 13:32:20` | `2026-11-16 05:32:20` | `-76.90` | `` | `1` |
| 198 | `2026-11-16 13:32:21` | `2026-11-16 05:32:21` | `-77.00` | `` | `1` |
| 199 | `2026-11-16 13:32:21` | `2026-11-16 05:32:21` | `-74.40` | `` | `1` |
| 200 | `2026-11-16 13:32:21` | `2026-11-16 05:32:21` | `-71.50` | `` | `1` |
| 201 | `2026-11-16 13:32:21` | `2026-11-16 05:32:21` | `-71.20` | `` | `1` |
| 202 | `2026-11-16 13:32:21` | `2026-11-16 05:32:21` | `-77.20` | `` | `1` |
| 203 | `2026-11-16 13:32:21` | `2026-11-16 05:32:21` | `-77.50` | `` | `1` |
| 204 | `2026-11-16 13:32:21` | `2026-11-16 05:32:21` | `-76.30` | `` | `1` |
| 205 | `2026-11-16 13:32:21` | `2026-11-16 05:32:21` | `-77.50` | `` | `1` |
| 206 | `2026-11-16 13:32:22` | `2026-11-16 05:32:22` | `-76.70` | `` | `1` |
| 207 | `2026-11-16 13:32:22` | `2026-11-16 05:32:22` | `-78.80` | `` | `1` |
| 208 | `2026-11-16 13:32:22` | `2026-11-16 05:32:22` | `-75.00` | `` | `1` |
| 209 | `2026-11-16 13:32:22` | `2026-11-16 05:32:22` | `-77.70` | `` | `1` |
| 210 | `2026-11-16 13:32:22` | `2026-11-16 05:32:22` | `-76.90` | `` | `1` |
| 211 | `2026-11-16 13:32:23` | `2026-11-16 05:32:23` | `-76.80` | `` | `1` |
| 212 | `2026-11-16 13:32:23` | `2026-11-16 05:32:23` | `-77.60` | `` | `1` |
| 213 | `2026-11-16 13:32:23` | `2026-11-16 05:32:23` | `-73.10` | `` | `1` |
| 214 | `2026-11-16 13:32:23` | `2026-11-16 05:32:23` | `-78.00` | `` | `1` |
| 215 | `2026-11-16 13:32:23` | `2026-11-16 05:32:23` | `-76.90` | `` | `1` |
| 216 | `2026-11-16 13:32:23` | `2026-11-16 05:32:23` | `-77.60` | `` | `1` |
| 217 | `2026-11-16 13:32:24` | `2026-11-16 05:32:24` | `-76.70` | `` | `1` |
| 218 | `2026-11-16 13:32:24` | `2026-11-16 05:32:24` | `-73.20` | `` | `1` |
| 219 | `2026-11-16 13:32:24` | `2026-11-16 05:32:24` | `-76.40` | `` | `1` |
| 220 | `2026-11-16 13:32:24` | `2026-11-16 05:32:24` | `-76.70` | `` | `1` |
| 221 | `2026-11-16 13:32:24` | `2026-11-16 05:32:24` | `-76.80` | `` | `1` |
| 222 | `2026-11-16 13:32:24` | `2026-11-16 05:32:24` | `-76.40` | `` | `1` |
| 223 | `2026-11-16 13:32:24` | `2026-11-16 05:32:24` | `-75.50` | `` | `1` |
| 224 | `2026-11-16 13:32:24` | `2026-11-16 05:32:24` | `-72.20` | `` | `1` |
| 225 | `2026-11-16 13:32:25` | `2026-11-16 05:32:25` | `-73.10` | `` | `1` |
| 226 | `2026-11-16 13:32:25` | `2026-11-16 05:32:25` | `-75.50` | `` | `1` |
| 227 | `2026-11-16 13:32:25` | `2026-11-16 05:32:25` | `-77.00` | `` | `1` |
| 228 | `2026-11-16 13:32:25` | `2026-11-16 05:32:25` | `-76.40` | `` | `1` |
| 229 | `2026-11-16 13:32:25` | `2026-11-16 05:32:25` | `-77.20` | `` | `1` |
| 230 | `2026-11-16 13:32:25` | `2026-11-16 05:32:25` | `-75.10` | `` | `1` |
| 231 | `2026-11-16 13:32:25` | `2026-11-16 05:32:25` | `-72.70` | `` | `1` |
| 232 | `2026-11-16 13:32:25` | `2026-11-16 05:32:25` | `-75.70` | `` | `1` |

</details>

<details>
<summary><b>H4</b> [TIDAK_DIGUNAKAN] — 3.00 m — Gantung vertikal di sisi part (ganti part palet) | 13:44:04–13:44:39 WITA | N = 154 | tmean = -77.36 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 13:44:04` | `2026-11-16 05:44:04` | `-80.00` | `` | `1` |
| 2 | `2026-11-16 13:44:04` | `2026-11-16 05:44:04` | `-76.60` | `` | `1` |
| 3 | `2026-11-16 13:44:04` | `2026-11-16 05:44:04` | `-79.20` | `` | `1` |
| 4 | `2026-11-16 13:44:06` | `2026-11-16 05:44:06` | `-77.50` | `` | `1` |
| 5 | `2026-11-16 13:44:06` | `2026-11-16 05:44:06` | `-77.30` | `` | `1` |
| 6 | `2026-11-16 13:44:06` | `2026-11-16 05:44:06` | `-78.50` | `` | `1` |
| 7 | `2026-11-16 13:44:06` | `2026-11-16 05:44:06` | `-78.50` | `` | `1` |
| 8 | `2026-11-16 13:44:06` | `2026-11-16 05:44:06` | `-77.20` | `` | `1` |
| 9 | `2026-11-16 13:44:07` | `2026-11-16 05:44:07` | `-77.60` | `` | `1` |
| 10 | `2026-11-16 13:44:07` | `2026-11-16 05:44:07` | `-77.60` | `` | `1` |
| 11 | `2026-11-16 13:44:07` | `2026-11-16 05:44:07` | `-77.80` | `` | `1` |
| 12 | `2026-11-16 13:44:07` | `2026-11-16 05:44:07` | `-77.40` | `` | `1` |
| 13 | `2026-11-16 13:44:07` | `2026-11-16 05:44:07` | `-77.20` | `` | `1` |
| 14 | `2026-11-16 13:44:07` | `2026-11-16 05:44:07` | `-77.60` | `` | `1` |
| 15 | `2026-11-16 13:44:07` | `2026-11-16 05:44:07` | `-77.10` | `` | `1` |
| 16 | `2026-11-16 13:44:07` | `2026-11-16 05:44:07` | `-77.00` | `` | `1` |
| 17 | `2026-11-16 13:44:08` | `2026-11-16 05:44:08` | `-77.50` | `` | `1` |
| 18 | `2026-11-16 13:44:08` | `2026-11-16 05:44:08` | `-77.40` | `` | `1` |
| 19 | `2026-11-16 13:44:08` | `2026-11-16 05:44:08` | `-77.60` | `` | `1` |
| 20 | `2026-11-16 13:44:09` | `2026-11-16 05:44:09` | `-78.00` | `` | `1` |
| 21 | `2026-11-16 13:44:09` | `2026-11-16 05:44:09` | `-78.20` | `` | `1` |
| 22 | `2026-11-16 13:44:09` | `2026-11-16 05:44:09` | `-77.60` | `` | `1` |
| 23 | `2026-11-16 13:44:09` | `2026-11-16 05:44:09` | `-77.60` | `` | `1` |
| 24 | `2026-11-16 13:44:09` | `2026-11-16 05:44:09` | `-77.30` | `` | `1` |
| 25 | `2026-11-16 13:44:09` | `2026-11-16 05:44:09` | `-77.60` | `` | `1` |
| 26 | `2026-11-16 13:44:10` | `2026-11-16 05:44:10` | `-77.10` | `` | `1` |
| 27 | `2026-11-16 13:44:10` | `2026-11-16 05:44:10` | `-77.70` | `` | `1` |
| 28 | `2026-11-16 13:44:10` | `2026-11-16 05:44:10` | `-78.00` | `` | `1` |
| 29 | `2026-11-16 13:44:10` | `2026-11-16 05:44:10` | `-77.20` | `` | `1` |
| 30 | `2026-11-16 13:44:10` | `2026-11-16 05:44:10` | `-78.40` | `` | `1` |
| 31 | `2026-11-16 13:44:10` | `2026-11-16 05:44:10` | `-78.70` | `` | `1` |
| 32 | `2026-11-16 13:44:11` | `2026-11-16 05:44:11` | `-76.80` | `` | `1` |
| 33 | `2026-11-16 13:44:11` | `2026-11-16 05:44:11` | `-75.80` | `` | `1` |
| 34 | `2026-11-16 13:44:11` | `2026-11-16 05:44:11` | `-77.80` | `` | `1` |
| 35 | `2026-11-16 13:44:11` | `2026-11-16 05:44:11` | `-76.50` | `` | `1` |
| 36 | `2026-11-16 13:44:11` | `2026-11-16 05:44:11` | `-77.40` | `` | `1` |
| 37 | `2026-11-16 13:44:11` | `2026-11-16 05:44:11` | `-76.80` | `` | `1` |
| 38 | `2026-11-16 13:44:12` | `2026-11-16 05:44:12` | `-77.60` | `` | `1` |
| 39 | `2026-11-16 13:44:12` | `2026-11-16 05:44:12` | `-76.50` | `` | `1` |
| 40 | `2026-11-16 13:44:12` | `2026-11-16 05:44:12` | `-77.10` | `` | `1` |
| 41 | `2026-11-16 13:44:12` | `2026-11-16 05:44:12` | `-71.90` | `` | `1` |
| 42 | `2026-11-16 13:44:12` | `2026-11-16 05:44:12` | `-71.70` | `` | `1` |
| 43 | `2026-11-16 13:44:13` | `2026-11-16 05:44:13` | `-80.50` | `` | `1` |
| 44 | `2026-11-16 13:44:13` | `2026-11-16 05:44:13` | `-77.30` | `` | `1` |
| 45 | `2026-11-16 13:44:13` | `2026-11-16 05:44:13` | `-75.00` | `` | `1` |
| 46 | `2026-11-16 13:44:13` | `2026-11-16 05:44:13` | `-76.60` | `` | `1` |
| 47 | `2026-11-16 13:44:13` | `2026-11-16 05:44:13` | `-77.10` | `` | `1` |
| 48 | `2026-11-16 13:44:13` | `2026-11-16 05:44:13` | `-75.70` | `` | `1` |
| 49 | `2026-11-16 13:44:14` | `2026-11-16 05:44:14` | `-78.60` | `` | `1` |
| 50 | `2026-11-16 13:44:14` | `2026-11-16 05:44:14` | `-74.40` | `` | `1` |
| 51 | `2026-11-16 13:44:14` | `2026-11-16 05:44:14` | `-75.60` | `` | `1` |
| 52 | `2026-11-16 13:44:14` | `2026-11-16 05:44:14` | `-77.80` | `` | `1` |
| 53 | `2026-11-16 13:44:14` | `2026-11-16 05:44:14` | `-80.50` | `` | `1` |
| 54 | `2026-11-16 13:44:15` | `2026-11-16 05:44:15` | `-77.60` | `` | `1` |
| 55 | `2026-11-16 13:44:15` | `2026-11-16 05:44:15` | `-77.10` | `` | `1` |
| 56 | `2026-11-16 13:44:15` | `2026-11-16 05:44:15` | `-78.70` | `` | `1` |
| 57 | `2026-11-16 13:44:15` | `2026-11-16 05:44:15` | `-73.20` | `` | `1` |
| 58 | `2026-11-16 13:44:16` | `2026-11-16 05:44:16` | `-77.10` | `` | `1` |
| 59 | `2026-11-16 13:44:16` | `2026-11-16 05:44:16` | `-77.50` | `` | `1` |
| 60 | `2026-11-16 13:44:16` | `2026-11-16 05:44:16` | `-78.90` | `` | `1` |
| 61 | `2026-11-16 13:44:16` | `2026-11-16 05:44:16` | `-77.20` | `` | `1` |
| 62 | `2026-11-16 13:44:16` | `2026-11-16 05:44:16` | `-78.60` | `` | `1` |
| 63 | `2026-11-16 13:44:17` | `2026-11-16 05:44:17` | `-79.70` | `` | `1` |
| 64 | `2026-11-16 13:44:17` | `2026-11-16 05:44:17` | `-79.70` | `` | `1` |
| 65 | `2026-11-16 13:44:17` | `2026-11-16 05:44:17` | `-77.50` | `` | `1` |
| 66 | `2026-11-16 13:44:19` | `2026-11-16 05:44:19` | `-77.20` | `` | `1` |
| 67 | `2026-11-16 13:44:19` | `2026-11-16 05:44:19` | `-74.30` | `` | `1` |
| 68 | `2026-11-16 13:44:19` | `2026-11-16 05:44:19` | `-74.60` | `` | `1` |
| 69 | `2026-11-16 13:44:19` | `2026-11-16 05:44:19` | `-76.00` | `` | `1` |
| 70 | `2026-11-16 13:44:20` | `2026-11-16 05:44:20` | `-74.20` | `` | `1` |
| 71 | `2026-11-16 13:44:20` | `2026-11-16 05:44:20` | `-73.90` | `` | `1` |
| 72 | `2026-11-16 13:44:20` | `2026-11-16 05:44:20` | `-74.40` | `` | `1` |
| 73 | `2026-11-16 13:44:20` | `2026-11-16 05:44:20` | `-75.30` | `` | `1` |
| 74 | `2026-11-16 13:44:21` | `2026-11-16 05:44:21` | `-76.50` | `` | `1` |
| 75 | `2026-11-16 13:44:21` | `2026-11-16 05:44:21` | `-79.60` | `` | `1` |
| 76 | `2026-11-16 13:44:21` | `2026-11-16 05:44:21` | `-78.10` | `` | `1` |
| 77 | `2026-11-16 13:44:21` | `2026-11-16 05:44:21` | `-78.00` | `` | `1` |
| 78 | `2026-11-16 13:44:21` | `2026-11-16 05:44:21` | `-78.90` | `` | `1` |
| 79 | `2026-11-16 13:44:22` | `2026-11-16 05:44:22` | `-76.10` | `` | `1` |
| 80 | `2026-11-16 13:44:22` | `2026-11-16 05:44:22` | `-78.30` | `` | `1` |
| 81 | `2026-11-16 13:44:22` | `2026-11-16 05:44:22` | `-76.60` | `` | `1` |
| 82 | `2026-11-16 13:44:22` | `2026-11-16 05:44:22` | `-75.20` | `` | `1` |
| 83 | `2026-11-16 13:44:22` | `2026-11-16 05:44:22` | `-79.50` | `` | `1` |
| 84 | `2026-11-16 13:44:22` | `2026-11-16 05:44:22` | `-78.10` | `` | `1` |
| 85 | `2026-11-16 13:44:22` | `2026-11-16 05:44:22` | `-77.60` | `` | `1` |
| 86 | `2026-11-16 13:44:23` | `2026-11-16 05:44:23` | `-77.10` | `` | `1` |
| 87 | `2026-11-16 13:44:23` | `2026-11-16 05:44:23` | `-74.40` | `` | `1` |
| 88 | `2026-11-16 13:44:23` | `2026-11-16 05:44:23` | `-77.00` | `` | `1` |
| 89 | `2026-11-16 13:44:23` | `2026-11-16 05:44:23` | `-74.50` | `` | `1` |
| 90 | `2026-11-16 13:44:23` | `2026-11-16 05:44:23` | `-76.90` | `` | `1` |
| 91 | `2026-11-16 13:44:23` | `2026-11-16 05:44:23` | `-76.30` | `` | `1` |
| 92 | `2026-11-16 13:44:23` | `2026-11-16 05:44:23` | `-76.00` | `` | `1` |
| 93 | `2026-11-16 13:44:24` | `2026-11-16 05:44:24` | `-76.40` | `` | `1` |
| 94 | `2026-11-16 13:44:24` | `2026-11-16 05:44:24` | `-79.30` | `` | `1` |
| 95 | `2026-11-16 13:44:24` | `2026-11-16 05:44:24` | `-76.60` | `` | `1` |
| 96 | `2026-11-16 13:44:24` | `2026-11-16 05:44:24` | `-73.80` | `` | `1` |
| 97 | `2026-11-16 13:44:24` | `2026-11-16 05:44:24` | `-76.50` | `` | `1` |
| 98 | `2026-11-16 13:44:24` | `2026-11-16 05:44:24` | `-76.10` | `` | `1` |
| 99 | `2026-11-16 13:44:25` | `2026-11-16 05:44:25` | `-79.10` | `` | `1` |
| 100 | `2026-11-16 13:44:25` | `2026-11-16 05:44:25` | `-78.00` | `` | `1` |
| 101 | `2026-11-16 13:44:25` | `2026-11-16 05:44:25` | `-79.10` | `` | `1` |
| 102 | `2026-11-16 13:44:25` | `2026-11-16 05:44:25` | `-78.50` | `` | `1` |
| 103 | `2026-11-16 13:44:25` | `2026-11-16 05:44:25` | `-78.40` | `` | `1` |
| 104 | `2026-11-16 13:44:25` | `2026-11-16 05:44:25` | `-79.60` | `` | `1` |
| 105 | `2026-11-16 13:44:25` | `2026-11-16 05:44:25` | `-79.20` | `` | `1` |
| 106 | `2026-11-16 13:44:25` | `2026-11-16 05:44:25` | `-77.50` | `` | `1` |
| 107 | `2026-11-16 13:44:26` | `2026-11-16 05:44:26` | `-79.20` | `` | `1` |
| 108 | `2026-11-16 13:44:26` | `2026-11-16 05:44:26` | `-82.50` | `` | `1` |
| 109 | `2026-11-16 13:44:26` | `2026-11-16 05:44:26` | `-77.40` | `` | `1` |
| 110 | `2026-11-16 13:44:26` | `2026-11-16 05:44:26` | `-77.00` | `` | `1` |
| 111 | `2026-11-16 13:44:26` | `2026-11-16 05:44:26` | `-76.30` | `` | `1` |
| 112 | `2026-11-16 13:44:26` | `2026-11-16 05:44:26` | `-76.10` | `` | `1` |
| 113 | `2026-11-16 13:44:26` | `2026-11-16 05:44:26` | `-76.50` | `` | `1` |
| 114 | `2026-11-16 13:44:27` | `2026-11-16 05:44:27` | `-77.60` | `` | `1` |
| 115 | `2026-11-16 13:44:27` | `2026-11-16 05:44:27` | `-77.50` | `` | `1` |
| 116 | `2026-11-16 13:44:27` | `2026-11-16 05:44:27` | `-78.30` | `` | `1` |
| 117 | `2026-11-16 13:44:27` | `2026-11-16 05:44:27` | `-75.60` | `` | `1` |
| 118 | `2026-11-16 13:44:27` | `2026-11-16 05:44:27` | `-77.50` | `` | `1` |
| 119 | `2026-11-16 13:44:28` | `2026-11-16 05:44:28` | `-76.90` | `` | `1` |
| 120 | `2026-11-16 13:44:28` | `2026-11-16 05:44:28` | `-76.30` | `` | `1` |
| 121 | `2026-11-16 13:44:28` | `2026-11-16 05:44:28` | `-79.00` | `` | `1` |
| 122 | `2026-11-16 13:44:29` | `2026-11-16 05:44:29` | `-78.80` | `` | `1` |
| 123 | `2026-11-16 13:44:29` | `2026-11-16 05:44:29` | `-79.30` | `` | `1` |
| 124 | `2026-11-16 13:44:29` | `2026-11-16 05:44:29` | `-76.30` | `` | `1` |
| 125 | `2026-11-16 13:44:29` | `2026-11-16 05:44:29` | `-78.90` | `` | `1` |
| 126 | `2026-11-16 13:44:29` | `2026-11-16 05:44:29` | `-74.70` | `` | `1` |
| 127 | `2026-11-16 13:44:30` | `2026-11-16 05:44:30` | `-77.20` | `` | `1` |
| 128 | `2026-11-16 13:44:30` | `2026-11-16 05:44:30` | `-78.60` | `` | `1` |
| 129 | `2026-11-16 13:44:30` | `2026-11-16 05:44:30` | `-78.00` | `` | `1` |
| 130 | `2026-11-16 13:44:31` | `2026-11-16 05:44:31` | `-76.60` | `` | `1` |
| 131 | `2026-11-16 13:44:31` | `2026-11-16 05:44:31` | `-76.80` | `` | `1` |
| 132 | `2026-11-16 13:44:31` | `2026-11-16 05:44:31` | `-76.00` | `` | `1` |
| 133 | `2026-11-16 13:44:31` | `2026-11-16 05:44:31` | `-74.80` | `` | `1` |
| 134 | `2026-11-16 13:44:32` | `2026-11-16 05:44:32` | `-75.50` | `` | `1` |
| 135 | `2026-11-16 13:44:32` | `2026-11-16 05:44:32` | `-75.60` | `` | `1` |
| 136 | `2026-11-16 13:44:32` | `2026-11-16 05:44:32` | `-77.30` | `` | `1` |
| 137 | `2026-11-16 13:44:32` | `2026-11-16 05:44:32` | `-76.10` | `` | `1` |
| 138 | `2026-11-16 13:44:33` | `2026-11-16 05:44:33` | `-77.70` | `` | `1` |
| 139 | `2026-11-16 13:44:33` | `2026-11-16 05:44:33` | `-77.50` | `` | `1` |
| 140 | `2026-11-16 13:44:33` | `2026-11-16 05:44:33` | `-77.70` | `` | `1` |
| 141 | `2026-11-16 13:44:34` | `2026-11-16 05:44:34` | `-77.50` | `` | `1` |
| 142 | `2026-11-16 13:44:34` | `2026-11-16 05:44:34` | `-77.20` | `` | `1` |
| 143 | `2026-11-16 13:44:34` | `2026-11-16 05:44:34` | `-79.30` | `` | `1` |
| 144 | `2026-11-16 13:44:35` | `2026-11-16 05:44:35` | `-79.70` | `` | `1` |
| 145 | `2026-11-16 13:44:36` | `2026-11-16 05:44:36` | `-76.70` | `` | `1` |
| 146 | `2026-11-16 13:44:36` | `2026-11-16 05:44:36` | `-77.90` | `` | `1` |
| 147 | `2026-11-16 13:44:36` | `2026-11-16 05:44:36` | `-76.20` | `` | `1` |
| 148 | `2026-11-16 13:44:36` | `2026-11-16 05:44:36` | `-76.70` | `` | `1` |
| 149 | `2026-11-16 13:44:36` | `2026-11-16 05:44:36` | `-77.70` | `` | `1` |
| 150 | `2026-11-16 13:44:37` | `2026-11-16 05:44:37` | `-78.30` | `` | `1` |
| 151 | `2026-11-16 13:44:38` | `2026-11-16 05:44:38` | `-78.70` | `` | `1` |
| 152 | `2026-11-16 13:44:39` | `2026-11-16 05:44:39` | `-79.10` | `` | `1` |
| 153 | `2026-11-16 13:44:39` | `2026-11-16 05:44:39` | `-77.80` | `` | `1` |
| 154 | `2026-11-16 13:44:39` | `2026-11-16 05:44:39` | `-79.50` | `` | `1` |

</details>

<details>
<summary><b>H5</b> [TIDAK_DIGUNAKAN] — 4.00 m — Gantung vertikal di sisi part | 13:51:13–13:53:20 WITA | N = 11 | tmean = -78.79 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 13:51:13` | `2026-11-16 05:51:13` | `-79.60` | `` | `1` |
| 2 | `2026-11-16 13:51:13` | `2026-11-16 05:51:13` | `-78.70` | `` | `1` |
| 3 | `2026-11-16 13:51:14` | `2026-11-16 05:51:14` | `-78.30` | `` | `1` |
| 4 | `2026-11-16 13:51:14` | `2026-11-16 05:51:14` | `-77.90` | `` | `1` |
| 5 | `2026-11-16 13:51:16` | `2026-11-16 05:51:16` | `-78.40` | `` | `1` |
| 6 | `2026-11-16 13:51:21` | `2026-11-16 05:51:21` | `-79.00` | `` | `1` |
| 7 | `2026-11-16 13:51:49` | `2026-11-16 05:51:49` | `-77.00` | `` | `1` |
| 8 | `2026-11-16 13:51:55` | `2026-11-16 05:51:55` | `-81.00` | `` | `1` |
| 9 | `2026-11-16 13:52:23` | `2026-11-16 05:52:23` | `-79.00` | `` | `1` |
| 10 | `2026-11-16 13:52:33` | `2026-11-16 05:52:33` | `-80.00` | `` | `1` |
| 11 | `2026-11-16 13:53:20` | `2026-11-16 05:53:20` | `-78.50` | `` | `1` |

</details>

<details>
<summary><b>H5_RAISE</b> [TIDAK_DIGUNAKAN] — 4.00 m — Uji naik elevasi sedikit sambil vertikal | 13:56:50–13:57:20 WITA | N = 1 | tmean = -80.90 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 13:57:10` | `2026-11-16 05:57:10` | `-80.90` | `` | `1` |

</details>

<details>
<summary><b>H6</b> [TIDAK_DIGUNAKAN] — 6.00 m — Uji jangkauan maksimum gantung vertikal | 14:03:20–14:04:03 WITA | N = 0 | tmean = N/A</summary>

_Tidak ada baris observasi (`0` bacaan / out-of-range)._

</details>

<details>
<summary><b>F2.5_OLD</b> [TIDAK_DIGUNAKAN] — 2.50 m (awal) — Posisi atas part menghadap ke atas | 14:11:13–14:12:46 WITA | N = 257 | tmean = -72.85 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:11:13` | `2026-11-16 06:11:13` | `-79.70` | `` | `1` |
| 2 | `2026-11-16 14:11:54` | `2026-11-16 06:11:54` | `-68.40` | `` | `1` |
| 3 | `2026-11-16 14:11:55` | `2026-11-16 06:11:55` | `-68.60` | `` | `1` |
| 4 | `2026-11-16 14:11:55` | `2026-11-16 06:11:55` | `-74.40` | `` | `1` |
| 5 | `2026-11-16 14:11:56` | `2026-11-16 06:11:56` | `-70.60` | `` | `1` |
| 6 | `2026-11-16 14:11:56` | `2026-11-16 06:11:56` | `-77.40` | `` | `1` |
| 7 | `2026-11-16 14:11:56` | `2026-11-16 06:11:56` | `-76.60` | `` | `1` |
| 8 | `2026-11-16 14:11:57` | `2026-11-16 06:11:57` | `-74.30` | `` | `1` |
| 9 | `2026-11-16 14:11:57` | `2026-11-16 06:11:57` | `-73.40` | `` | `1` |
| 10 | `2026-11-16 14:12:05` | `2026-11-16 06:12:05` | `-76.20` | `` | `1` |
| 11 | `2026-11-16 14:12:11` | `2026-11-16 06:12:11` | `-76.80` | `` | `1` |
| 12 | `2026-11-16 14:12:11` | `2026-11-16 06:12:11` | `-76.90` | `` | `1` |
| 13 | `2026-11-16 14:12:11` | `2026-11-16 06:12:11` | `-76.10` | `` | `1` |
| 14 | `2026-11-16 14:12:12` | `2026-11-16 06:12:12` | `-76.10` | `` | `1` |
| 15 | `2026-11-16 14:12:12` | `2026-11-16 06:12:12` | `-76.10` | `` | `1` |
| 16 | `2026-11-16 14:12:13` | `2026-11-16 06:12:13` | `-74.20` | `` | `1` |
| 17 | `2026-11-16 14:12:13` | `2026-11-16 06:12:13` | `-73.70` | `` | `1` |
| 18 | `2026-11-16 14:12:13` | `2026-11-16 06:12:13` | `-75.80` | `` | `1` |
| 19 | `2026-11-16 14:12:13` | `2026-11-16 06:12:13` | `-71.90` | `` | `1` |
| 20 | `2026-11-16 14:12:13` | `2026-11-16 06:12:13` | `-74.30` | `` | `1` |
| 21 | `2026-11-16 14:12:14` | `2026-11-16 06:12:14` | `-67.30` | `` | `1` |
| 22 | `2026-11-16 14:12:14` | `2026-11-16 06:12:14` | `-72.30` | `` | `1` |
| 23 | `2026-11-16 14:12:14` | `2026-11-16 06:12:14` | `-72.90` | `` | `1` |
| 24 | `2026-11-16 14:12:14` | `2026-11-16 06:12:14` | `-72.10` | `` | `1` |
| 25 | `2026-11-16 14:12:14` | `2026-11-16 06:12:14` | `-72.30` | `` | `1` |
| 26 | `2026-11-16 14:12:14` | `2026-11-16 06:12:14` | `-68.50` | `` | `1` |
| 27 | `2026-11-16 14:12:15` | `2026-11-16 06:12:15` | `-72.80` | `` | `1` |
| 28 | `2026-11-16 14:12:16` | `2026-11-16 06:12:16` | `-71.10` | `` | `1` |
| 29 | `2026-11-16 14:12:16` | `2026-11-16 06:12:16` | `-71.20` | `` | `1` |
| 30 | `2026-11-16 14:12:16` | `2026-11-16 06:12:16` | `-71.80` | `` | `1` |
| 31 | `2026-11-16 14:12:17` | `2026-11-16 06:12:17` | `-74.10` | `` | `1` |
| 32 | `2026-11-16 14:12:17` | `2026-11-16 06:12:17` | `-73.50` | `` | `1` |
| 33 | `2026-11-16 14:12:18` | `2026-11-16 06:12:18` | `-74.20` | `` | `1` |
| 34 | `2026-11-16 14:12:18` | `2026-11-16 06:12:18` | `-75.50` | `` | `1` |
| 35 | `2026-11-16 14:12:18` | `2026-11-16 06:12:18` | `-77.70` | `` | `1` |
| 36 | `2026-11-16 14:12:18` | `2026-11-16 06:12:18` | `-76.50` | `` | `1` |
| 37 | `2026-11-16 14:12:18` | `2026-11-16 06:12:18` | `-71.60` | `` | `1` |
| 38 | `2026-11-16 14:12:18` | `2026-11-16 06:12:18` | `-70.90` | `` | `1` |
| 39 | `2026-11-16 14:12:18` | `2026-11-16 06:12:18` | `-77.80` | `` | `1` |
| 40 | `2026-11-16 14:12:18` | `2026-11-16 06:12:18` | `-75.60` | `` | `1` |
| 41 | `2026-11-16 14:12:19` | `2026-11-16 06:12:19` | `-75.00` | `` | `1` |
| 42 | `2026-11-16 14:12:19` | `2026-11-16 06:12:19` | `-76.40` | `` | `1` |
| 43 | `2026-11-16 14:12:19` | `2026-11-16 06:12:19` | `-75.20` | `` | `1` |
| 44 | `2026-11-16 14:12:19` | `2026-11-16 06:12:19` | `-73.30` | `` | `1` |
| 45 | `2026-11-16 14:12:19` | `2026-11-16 06:12:19` | `-76.30` | `` | `1` |
| 46 | `2026-11-16 14:12:19` | `2026-11-16 06:12:19` | `-76.90` | `` | `1` |
| 47 | `2026-11-16 14:12:19` | `2026-11-16 06:12:19` | `-77.30` | `` | `1` |
| 48 | `2026-11-16 14:12:19` | `2026-11-16 06:12:19` | `-75.30` | `` | `1` |
| 49 | `2026-11-16 14:12:20` | `2026-11-16 06:12:20` | `-73.60` | `` | `1` |
| 50 | `2026-11-16 14:12:20` | `2026-11-16 06:12:20` | `-75.60` | `` | `1` |
| 51 | `2026-11-16 14:12:20` | `2026-11-16 06:12:20` | `-75.50` | `` | `1` |
| 52 | `2026-11-16 14:12:20` | `2026-11-16 06:12:20` | `-75.70` | `` | `1` |
| 53 | `2026-11-16 14:12:20` | `2026-11-16 06:12:20` | `-75.90` | `` | `1` |
| 54 | `2026-11-16 14:12:20` | `2026-11-16 06:12:20` | `-74.40` | `` | `1` |
| 55 | `2026-11-16 14:12:20` | `2026-11-16 06:12:20` | `-76.10` | `` | `1` |
| 56 | `2026-11-16 14:12:20` | `2026-11-16 06:12:20` | `-74.90` | `` | `1` |
| 57 | `2026-11-16 14:12:21` | `2026-11-16 06:12:21` | `-72.50` | `` | `1` |
| 58 | `2026-11-16 14:12:21` | `2026-11-16 06:12:21` | `-72.70` | `` | `1` |
| 59 | `2026-11-16 14:12:21` | `2026-11-16 06:12:21` | `-72.30` | `` | `1` |
| 60 | `2026-11-16 14:12:21` | `2026-11-16 06:12:21` | `-73.30` | `` | `1` |
| 61 | `2026-11-16 14:12:21` | `2026-11-16 06:12:21` | `-72.20` | `` | `1` |
| 62 | `2026-11-16 14:12:21` | `2026-11-16 06:12:21` | `-71.80` | `` | `1` |
| 63 | `2026-11-16 14:12:21` | `2026-11-16 06:12:21` | `-72.40` | `` | `1` |
| 64 | `2026-11-16 14:12:21` | `2026-11-16 06:12:21` | `-72.90` | `` | `1` |
| 65 | `2026-11-16 14:12:22` | `2026-11-16 06:12:22` | `-71.00` | `` | `1` |
| 66 | `2026-11-16 14:12:22` | `2026-11-16 06:12:22` | `-72.40` | `` | `1` |
| 67 | `2026-11-16 14:12:22` | `2026-11-16 06:12:22` | `-72.70` | `` | `1` |
| 68 | `2026-11-16 14:12:22` | `2026-11-16 06:12:22` | `-73.80` | `` | `1` |
| 69 | `2026-11-16 14:12:22` | `2026-11-16 06:12:22` | `-75.40` | `` | `1` |
| 70 | `2026-11-16 14:12:22` | `2026-11-16 06:12:22` | `-72.30` | `` | `1` |
| 71 | `2026-11-16 14:12:22` | `2026-11-16 06:12:22` | `-71.90` | `` | `1` |
| 72 | `2026-11-16 14:12:23` | `2026-11-16 06:12:23` | `-74.10` | `` | `1` |
| 73 | `2026-11-16 14:12:23` | `2026-11-16 06:12:23` | `-73.10` | `` | `1` |
| 74 | `2026-11-16 14:12:23` | `2026-11-16 06:12:23` | `-73.30` | `` | `1` |
| 75 | `2026-11-16 14:12:23` | `2026-11-16 06:12:23` | `-73.60` | `` | `1` |
| 76 | `2026-11-16 14:12:23` | `2026-11-16 06:12:23` | `-73.20` | `` | `1` |
| 77 | `2026-11-16 14:12:23` | `2026-11-16 06:12:23` | `-73.20` | `` | `1` |
| 78 | `2026-11-16 14:12:23` | `2026-11-16 06:12:23` | `-73.50` | `` | `1` |
| 79 | `2026-11-16 14:12:23` | `2026-11-16 06:12:23` | `-74.40` | `` | `1` |
| 80 | `2026-11-16 14:12:23` | `2026-11-16 06:12:23` | `-73.00` | `` | `1` |
| 81 | `2026-11-16 14:12:24` | `2026-11-16 06:12:24` | `-73.00` | `` | `1` |
| 82 | `2026-11-16 14:12:24` | `2026-11-16 06:12:24` | `-73.30` | `` | `1` |
| 83 | `2026-11-16 14:12:24` | `2026-11-16 06:12:24` | `-72.50` | `` | `1` |
| 84 | `2026-11-16 14:12:24` | `2026-11-16 06:12:24` | `-73.00` | `` | `1` |
| 85 | `2026-11-16 14:12:24` | `2026-11-16 06:12:24` | `-73.40` | `` | `1` |
| 86 | `2026-11-16 14:12:24` | `2026-11-16 06:12:24` | `-72.70` | `` | `1` |
| 87 | `2026-11-16 14:12:24` | `2026-11-16 06:12:24` | `-71.20` | `` | `1` |
| 88 | `2026-11-16 14:12:25` | `2026-11-16 06:12:25` | `-73.60` | `` | `1` |
| 89 | `2026-11-16 14:12:25` | `2026-11-16 06:12:25` | `-72.00` | `` | `1` |
| 90 | `2026-11-16 14:12:25` | `2026-11-16 06:12:25` | `-72.00` | `` | `1` |
| 91 | `2026-11-16 14:12:25` | `2026-11-16 06:12:25` | `-72.50` | `` | `1` |
| 92 | `2026-11-16 14:12:25` | `2026-11-16 06:12:25` | `-72.10` | `` | `1` |
| 93 | `2026-11-16 14:12:25` | `2026-11-16 06:12:25` | `-71.80` | `` | `1` |
| 94 | `2026-11-16 14:12:25` | `2026-11-16 06:12:25` | `-72.60` | `` | `1` |
| 95 | `2026-11-16 14:12:25` | `2026-11-16 06:12:25` | `-73.30` | `` | `1` |
| 96 | `2026-11-16 14:12:25` | `2026-11-16 06:12:25` | `-72.10` | `` | `1` |
| 97 | `2026-11-16 14:12:26` | `2026-11-16 06:12:26` | `-72.10` | `` | `1` |
| 98 | `2026-11-16 14:12:26` | `2026-11-16 06:12:26` | `-72.80` | `` | `1` |
| 99 | `2026-11-16 14:12:26` | `2026-11-16 06:12:26` | `-72.40` | `` | `1` |
| 100 | `2026-11-16 14:12:26` | `2026-11-16 06:12:26` | `-72.90` | `` | `1` |
| 101 | `2026-11-16 14:12:26` | `2026-11-16 06:12:26` | `-73.20` | `` | `1` |
| 102 | `2026-11-16 14:12:26` | `2026-11-16 06:12:26` | `-72.30` | `` | `1` |
| 103 | `2026-11-16 14:12:26` | `2026-11-16 06:12:26` | `-72.20` | `` | `1` |
| 104 | `2026-11-16 14:12:26` | `2026-11-16 06:12:26` | `-71.40` | `` | `1` |
| 105 | `2026-11-16 14:12:27` | `2026-11-16 06:12:27` | `-72.30` | `` | `1` |
| 106 | `2026-11-16 14:12:27` | `2026-11-16 06:12:27` | `-73.00` | `` | `1` |
| 107 | `2026-11-16 14:12:27` | `2026-11-16 06:12:27` | `-72.40` | `` | `1` |
| 108 | `2026-11-16 14:12:27` | `2026-11-16 06:12:27` | `-72.00` | `` | `1` |
| 109 | `2026-11-16 14:12:27` | `2026-11-16 06:12:27` | `-72.10` | `` | `1` |
| 110 | `2026-11-16 14:12:27` | `2026-11-16 06:12:27` | `-72.20` | `` | `1` |
| 111 | `2026-11-16 14:12:27` | `2026-11-16 06:12:27` | `-72.00` | `` | `1` |
| 112 | `2026-11-16 14:12:27` | `2026-11-16 06:12:27` | `-72.30` | `` | `1` |
| 113 | `2026-11-16 14:12:28` | `2026-11-16 06:12:28` | `-72.80` | `` | `1` |
| 114 | `2026-11-16 14:12:28` | `2026-11-16 06:12:28` | `-72.30` | `` | `1` |
| 115 | `2026-11-16 14:12:28` | `2026-11-16 06:12:28` | `-73.40` | `` | `1` |
| 116 | `2026-11-16 14:12:28` | `2026-11-16 06:12:28` | `-70.70` | `` | `1` |
| 117 | `2026-11-16 14:12:28` | `2026-11-16 06:12:28` | `-73.30` | `` | `1` |
| 118 | `2026-11-16 14:12:28` | `2026-11-16 06:12:28` | `-73.30` | `` | `1` |
| 119 | `2026-11-16 14:12:28` | `2026-11-16 06:12:28` | `-72.20` | `` | `1` |
| 120 | `2026-11-16 14:12:29` | `2026-11-16 06:12:29` | `-72.20` | `` | `1` |
| 121 | `2026-11-16 14:12:29` | `2026-11-16 06:12:29` | `-72.10` | `` | `1` |
| 122 | `2026-11-16 14:12:29` | `2026-11-16 06:12:29` | `-72.10` | `` | `1` |
| 123 | `2026-11-16 14:12:29` | `2026-11-16 06:12:29` | `-72.40` | `` | `1` |
| 124 | `2026-11-16 14:12:29` | `2026-11-16 06:12:29` | `-72.00` | `` | `1` |
| 125 | `2026-11-16 14:12:29` | `2026-11-16 06:12:29` | `-72.20` | `` | `1` |
| 126 | `2026-11-16 14:12:29` | `2026-11-16 06:12:29` | `-72.30` | `` | `1` |
| 127 | `2026-11-16 14:12:29` | `2026-11-16 06:12:29` | `-72.30` | `` | `1` |
| 128 | `2026-11-16 14:12:29` | `2026-11-16 06:12:29` | `-72.30` | `` | `1` |
| 129 | `2026-11-16 14:12:30` | `2026-11-16 06:12:30` | `-72.00` | `` | `1` |
| 130 | `2026-11-16 14:12:30` | `2026-11-16 06:12:30` | `-71.70` | `` | `1` |
| 131 | `2026-11-16 14:12:30` | `2026-11-16 06:12:30` | `-73.10` | `` | `1` |
| 132 | `2026-11-16 14:12:30` | `2026-11-16 06:12:30` | `-72.00` | `` | `1` |
| 133 | `2026-11-16 14:12:30` | `2026-11-16 06:12:30` | `-71.80` | `` | `1` |
| 134 | `2026-11-16 14:12:30` | `2026-11-16 06:12:30` | `-72.00` | `` | `1` |
| 135 | `2026-11-16 14:12:30` | `2026-11-16 06:12:30` | `-70.70` | `` | `1` |
| 136 | `2026-11-16 14:12:31` | `2026-11-16 06:12:31` | `-73.90` | `` | `1` |
| 137 | `2026-11-16 14:12:31` | `2026-11-16 06:12:31` | `-72.50` | `` | `1` |
| 138 | `2026-11-16 14:12:31` | `2026-11-16 06:12:31` | `-72.60` | `` | `1` |
| 139 | `2026-11-16 14:12:31` | `2026-11-16 06:12:31` | `-72.50` | `` | `1` |
| 140 | `2026-11-16 14:12:31` | `2026-11-16 06:12:31` | `-72.90` | `` | `1` |
| 141 | `2026-11-16 14:12:31` | `2026-11-16 06:12:31` | `-72.90` | `` | `1` |
| 142 | `2026-11-16 14:12:31` | `2026-11-16 06:12:31` | `-72.70` | `` | `1` |
| 143 | `2026-11-16 14:12:31` | `2026-11-16 06:12:31` | `-72.70` | `` | `1` |
| 144 | `2026-11-16 14:12:32` | `2026-11-16 06:12:32` | `-72.80` | `` | `1` |
| 145 | `2026-11-16 14:12:32` | `2026-11-16 06:12:32` | `-71.70` | `` | `1` |
| 146 | `2026-11-16 14:12:32` | `2026-11-16 06:12:32` | `-71.80` | `` | `1` |
| 147 | `2026-11-16 14:12:32` | `2026-11-16 06:12:32` | `-72.80` | `` | `1` |
| 148 | `2026-11-16 14:12:32` | `2026-11-16 06:12:32` | `-73.00` | `` | `1` |
| 149 | `2026-11-16 14:12:32` | `2026-11-16 06:12:32` | `-73.00` | `` | `1` |
| 150 | `2026-11-16 14:12:32` | `2026-11-16 06:12:32` | `-72.00` | `` | `1` |
| 151 | `2026-11-16 14:12:33` | `2026-11-16 06:12:33` | `-74.20` | `` | `1` |
| 152 | `2026-11-16 14:12:33` | `2026-11-16 06:12:33` | `-71.00` | `` | `1` |
| 153 | `2026-11-16 14:12:33` | `2026-11-16 06:12:33` | `-72.70` | `` | `1` |
| 154 | `2026-11-16 14:12:33` | `2026-11-16 06:12:33` | `-70.80` | `` | `1` |
| 155 | `2026-11-16 14:12:33` | `2026-11-16 06:12:33` | `-71.70` | `` | `1` |
| 156 | `2026-11-16 14:12:33` | `2026-11-16 06:12:33` | `-71.20` | `` | `1` |
| 157 | `2026-11-16 14:12:33` | `2026-11-16 06:12:33` | `-71.00` | `` | `1` |
| 158 | `2026-11-16 14:12:34` | `2026-11-16 06:12:34` | `-71.80` | `` | `1` |
| 159 | `2026-11-16 14:12:34` | `2026-11-16 06:12:34` | `-71.40` | `` | `1` |
| 160 | `2026-11-16 14:12:34` | `2026-11-16 06:12:34` | `-72.20` | `` | `1` |
| 161 | `2026-11-16 14:12:34` | `2026-11-16 06:12:34` | `-71.50` | `` | `1` |
| 162 | `2026-11-16 14:12:34` | `2026-11-16 06:12:34` | `-71.40` | `` | `1` |
| 163 | `2026-11-16 14:12:34` | `2026-11-16 06:12:34` | `-71.70` | `` | `1` |
| 164 | `2026-11-16 14:12:34` | `2026-11-16 06:12:34` | `-71.70` | `` | `1` |
| 165 | `2026-11-16 14:12:34` | `2026-11-16 06:12:34` | `-71.70` | `` | `1` |
| 166 | `2026-11-16 14:12:34` | `2026-11-16 06:12:34` | `-71.50` | `` | `1` |
| 167 | `2026-11-16 14:12:35` | `2026-11-16 06:12:35` | `-71.90` | `` | `1` |
| 168 | `2026-11-16 14:12:35` | `2026-11-16 06:12:35` | `-71.70` | `` | `1` |
| 169 | `2026-11-16 14:12:35` | `2026-11-16 06:12:35` | `-72.00` | `` | `1` |
| 170 | `2026-11-16 14:12:35` | `2026-11-16 06:12:35` | `-71.70` | `` | `1` |
| 171 | `2026-11-16 14:12:35` | `2026-11-16 06:12:35` | `-71.50` | `` | `1` |
| 172 | `2026-11-16 14:12:35` | `2026-11-16 06:12:35` | `-71.60` | `` | `1` |
| 173 | `2026-11-16 14:12:35` | `2026-11-16 06:12:35` | `-71.50` | `` | `1` |
| 174 | `2026-11-16 14:12:36` | `2026-11-16 06:12:36` | `-69.20` | `` | `1` |
| 175 | `2026-11-16 14:12:36` | `2026-11-16 06:12:36` | `-72.30` | `` | `1` |
| 176 | `2026-11-16 14:12:36` | `2026-11-16 06:12:36` | `-71.90` | `` | `1` |
| 177 | `2026-11-16 14:12:36` | `2026-11-16 06:12:36` | `-72.60` | `` | `1` |
| 178 | `2026-11-16 14:12:36` | `2026-11-16 06:12:36` | `-72.80` | `` | `1` |
| 179 | `2026-11-16 14:12:36` | `2026-11-16 06:12:36` | `-72.10` | `` | `1` |
| 180 | `2026-11-16 14:12:36` | `2026-11-16 06:12:36` | `-71.60` | `` | `1` |
| 181 | `2026-11-16 14:12:37` | `2026-11-16 06:12:37` | `-74.80` | `` | `1` |
| 182 | `2026-11-16 14:12:37` | `2026-11-16 06:12:37` | `-74.50` | `` | `1` |
| 183 | `2026-11-16 14:12:37` | `2026-11-16 06:12:37` | `-69.50` | `` | `1` |
| 184 | `2026-11-16 14:12:37` | `2026-11-16 06:12:37` | `-71.60` | `` | `1` |
| 185 | `2026-11-16 14:12:37` | `2026-11-16 06:12:37` | `-70.00` | `` | `1` |
| 186 | `2026-11-16 14:12:37` | `2026-11-16 06:12:37` | `-72.20` | `` | `1` |
| 187 | `2026-11-16 14:12:37` | `2026-11-16 06:12:37` | `-71.60` | `` | `1` |
| 188 | `2026-11-16 14:12:38` | `2026-11-16 06:12:38` | `-74.80` | `` | `1` |
| 189 | `2026-11-16 14:12:38` | `2026-11-16 06:12:38` | `-70.80` | `` | `1` |
| 190 | `2026-11-16 14:12:38` | `2026-11-16 06:12:38` | `-73.90` | `` | `1` |
| 191 | `2026-11-16 14:12:38` | `2026-11-16 06:12:38` | `-72.20` | `` | `1` |
| 192 | `2026-11-16 14:12:38` | `2026-11-16 06:12:38` | `-75.30` | `` | `1` |
| 193 | `2026-11-16 14:12:38` | `2026-11-16 06:12:38` | `-74.10` | `` | `1` |
| 194 | `2026-11-16 14:12:38` | `2026-11-16 06:12:38` | `-73.90` | `` | `1` |
| 195 | `2026-11-16 14:12:39` | `2026-11-16 06:12:39` | `-70.80` | `` | `1` |
| 196 | `2026-11-16 14:12:39` | `2026-11-16 06:12:39` | `-69.60` | `` | `1` |
| 197 | `2026-11-16 14:12:39` | `2026-11-16 06:12:39` | `-71.10` | `` | `1` |
| 198 | `2026-11-16 14:12:39` | `2026-11-16 06:12:39` | `-70.90` | `` | `1` |
| 199 | `2026-11-16 14:12:39` | `2026-11-16 06:12:39` | `-71.60` | `` | `1` |
| 200 | `2026-11-16 14:12:39` | `2026-11-16 06:12:39` | `-70.00` | `` | `1` |
| 201 | `2026-11-16 14:12:39` | `2026-11-16 06:12:39` | `-73.50` | `` | `1` |
| 202 | `2026-11-16 14:12:40` | `2026-11-16 06:12:40` | `-71.70` | `` | `1` |
| 203 | `2026-11-16 14:12:40` | `2026-11-16 06:12:40` | `-70.60` | `` | `1` |
| 204 | `2026-11-16 14:12:40` | `2026-11-16 06:12:40` | `-71.80` | `` | `1` |
| 205 | `2026-11-16 14:12:40` | `2026-11-16 06:12:40` | `-72.80` | `` | `1` |
| 206 | `2026-11-16 14:12:40` | `2026-11-16 06:12:40` | `-71.90` | `` | `1` |
| 207 | `2026-11-16 14:12:40` | `2026-11-16 06:12:40` | `-73.10` | `` | `1` |
| 208 | `2026-11-16 14:12:40` | `2026-11-16 06:12:40` | `-72.50` | `` | `1` |
| 209 | `2026-11-16 14:12:41` | `2026-11-16 06:12:41` | `-74.00` | `` | `1` |
| 210 | `2026-11-16 14:12:41` | `2026-11-16 06:12:41` | `-72.70` | `` | `1` |
| 211 | `2026-11-16 14:12:41` | `2026-11-16 06:12:41` | `-74.20` | `` | `1` |
| 212 | `2026-11-16 14:12:41` | `2026-11-16 06:12:41` | `-73.80` | `` | `1` |
| 213 | `2026-11-16 14:12:41` | `2026-11-16 06:12:41` | `-73.80` | `` | `1` |
| 214 | `2026-11-16 14:12:41` | `2026-11-16 06:12:41` | `-73.10` | `` | `1` |
| 215 | `2026-11-16 14:12:41` | `2026-11-16 06:12:41` | `-72.10` | `` | `1` |
| 216 | `2026-11-16 14:12:42` | `2026-11-16 06:12:42` | `-73.00` | `` | `1` |
| 217 | `2026-11-16 14:12:42` | `2026-11-16 06:12:42` | `-73.10` | `` | `1` |
| 218 | `2026-11-16 14:12:42` | `2026-11-16 06:12:42` | `-73.30` | `` | `1` |
| 219 | `2026-11-16 14:12:42` | `2026-11-16 06:12:42` | `-74.10` | `` | `1` |
| 220 | `2026-11-16 14:12:42` | `2026-11-16 06:12:42` | `-73.20` | `` | `1` |
| 221 | `2026-11-16 14:12:42` | `2026-11-16 06:12:42` | `-73.60` | `` | `1` |
| 222 | `2026-11-16 14:12:42` | `2026-11-16 06:12:42` | `-73.60` | `` | `1` |
| 223 | `2026-11-16 14:12:42` | `2026-11-16 06:12:42` | `-73.50` | `` | `1` |
| 224 | `2026-11-16 14:12:42` | `2026-11-16 06:12:42` | `-73.50` | `` | `1` |
| 225 | `2026-11-16 14:12:43` | `2026-11-16 06:12:43` | `-73.80` | `` | `1` |
| 226 | `2026-11-16 14:12:43` | `2026-11-16 06:12:43` | `-73.30` | `` | `1` |
| 227 | `2026-11-16 14:12:43` | `2026-11-16 06:12:43` | `-73.80` | `` | `1` |
| 228 | `2026-11-16 14:12:43` | `2026-11-16 06:12:43` | `-73.60` | `` | `1` |
| 229 | `2026-11-16 14:12:43` | `2026-11-16 06:12:43` | `-73.90` | `` | `1` |
| 230 | `2026-11-16 14:12:43` | `2026-11-16 06:12:43` | `-73.50` | `` | `1` |
| 231 | `2026-11-16 14:12:43` | `2026-11-16 06:12:43` | `-73.70` | `` | `1` |
| 232 | `2026-11-16 14:12:43` | `2026-11-16 06:12:43` | `-73.60` | `` | `1` |
| 233 | `2026-11-16 14:12:44` | `2026-11-16 06:12:44` | `-73.40` | `` | `1` |
| 234 | `2026-11-16 14:12:44` | `2026-11-16 06:12:44` | `-73.70` | `` | `1` |
| 235 | `2026-11-16 14:12:44` | `2026-11-16 06:12:44` | `-73.70` | `` | `1` |
| 236 | `2026-11-16 14:12:44` | `2026-11-16 06:12:44` | `-73.80` | `` | `1` |
| 237 | `2026-11-16 14:12:44` | `2026-11-16 06:12:44` | `-73.40` | `` | `1` |
| 238 | `2026-11-16 14:12:44` | `2026-11-16 06:12:44` | `-73.90` | `` | `1` |
| 239 | `2026-11-16 14:12:44` | `2026-11-16 06:12:44` | `-73.60` | `` | `1` |
| 240 | `2026-11-16 14:12:44` | `2026-11-16 06:12:44` | `-74.20` | `` | `1` |
| 241 | `2026-11-16 14:12:45` | `2026-11-16 06:12:45` | `-73.70` | `` | `1` |
| 242 | `2026-11-16 14:12:45` | `2026-11-16 06:12:45` | `-73.70` | `` | `1` |
| 243 | `2026-11-16 14:12:45` | `2026-11-16 06:12:45` | `-73.40` | `` | `1` |
| 244 | `2026-11-16 14:12:45` | `2026-11-16 06:12:45` | `-73.50` | `` | `1` |
| 245 | `2026-11-16 14:12:45` | `2026-11-16 06:12:45` | `-73.80` | `` | `1` |
| 246 | `2026-11-16 14:12:45` | `2026-11-16 06:12:45` | `-73.40` | `` | `1` |
| 247 | `2026-11-16 14:12:45` | `2026-11-16 06:12:45` | `-73.60` | `` | `1` |
| 248 | `2026-11-16 14:12:45` | `2026-11-16 06:12:45` | `-73.40` | `` | `1` |
| 249 | `2026-11-16 14:12:45` | `2026-11-16 06:12:45` | `-74.00` | `` | `1` |
| 250 | `2026-11-16 14:12:46` | `2026-11-16 06:12:46` | `-73.80` | `` | `1` |
| 251 | `2026-11-16 14:12:46` | `2026-11-16 06:12:46` | `-73.60` | `` | `1` |
| 252 | `2026-11-16 14:12:46` | `2026-11-16 06:12:46` | `-73.40` | `` | `1` |
| 253 | `2026-11-16 14:12:46` | `2026-11-16 06:12:46` | `-73.30` | `` | `1` |
| 254 | `2026-11-16 14:12:46` | `2026-11-16 06:12:46` | `-73.90` | `` | `1` |
| 255 | `2026-11-16 14:12:46` | `2026-11-16 06:12:46` | `-73.50` | `` | `1` |
| 256 | `2026-11-16 14:12:46` | `2026-11-16 06:12:46` | `-73.20` | `` | `1` |
| 257 | `2026-11-16 14:12:46` | `2026-11-16 06:12:46` | `-73.30` | `` | `1` |

</details>

<details>
<summary><b>F1.0</b> [FINAL_KALIBRASI] — 1.00 m — Posisi atas part menghadap ke atas | 14:18:45–14:19:18 WITA | N = 286 | tmean = -71.54 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:18:45` | `2026-11-16 06:18:45` | `-71.80` | `` | `1` |
| 2 | `2026-11-16 14:18:45` | `2026-11-16 06:18:45` | `-72.10` | `` | `1` |
| 3 | `2026-11-16 14:18:45` | `2026-11-16 06:18:45` | `-72.00` | `` | `1` |
| 4 | `2026-11-16 14:18:45` | `2026-11-16 06:18:45` | `-72.20` | `` | `1` |
| 5 | `2026-11-16 14:18:45` | `2026-11-16 06:18:45` | `-71.70` | `` | `1` |
| 6 | `2026-11-16 14:18:45` | `2026-11-16 06:18:45` | `-72.10` | `` | `1` |
| 7 | `2026-11-16 14:18:45` | `2026-11-16 06:18:45` | `-72.10` | `` | `1` |
| 8 | `2026-11-16 14:18:45` | `2026-11-16 06:18:45` | `-71.90` | `` | `1` |
| 9 | `2026-11-16 14:18:45` | `2026-11-16 06:18:45` | `-71.80` | `` | `1` |
| 10 | `2026-11-16 14:18:46` | `2026-11-16 06:18:46` | `-71.90` | `` | `1` |
| 11 | `2026-11-16 14:18:46` | `2026-11-16 06:18:46` | `-71.80` | `` | `1` |
| 12 | `2026-11-16 14:18:46` | `2026-11-16 06:18:46` | `-71.80` | `` | `1` |
| 13 | `2026-11-16 14:18:46` | `2026-11-16 06:18:46` | `-71.80` | `` | `1` |
| 14 | `2026-11-16 14:18:46` | `2026-11-16 06:18:46` | `-71.70` | `` | `1` |
| 15 | `2026-11-16 14:18:46` | `2026-11-16 06:18:46` | `-71.60` | `` | `1` |
| 16 | `2026-11-16 14:18:46` | `2026-11-16 06:18:46` | `-71.80` | `` | `1` |
| 17 | `2026-11-16 14:18:46` | `2026-11-16 06:18:46` | `-71.90` | `` | `1` |
| 18 | `2026-11-16 14:18:47` | `2026-11-16 06:18:47` | `-72.20` | `` | `1` |
| 19 | `2026-11-16 14:18:47` | `2026-11-16 06:18:47` | `-72.20` | `` | `1` |
| 20 | `2026-11-16 14:18:47` | `2026-11-16 06:18:47` | `-72.10` | `` | `1` |
| 21 | `2026-11-16 14:18:47` | `2026-11-16 06:18:47` | `-72.50` | `` | `1` |
| 22 | `2026-11-16 14:18:47` | `2026-11-16 06:18:47` | `-72.20` | `` | `1` |
| 23 | `2026-11-16 14:18:47` | `2026-11-16 06:18:47` | `-72.30` | `` | `1` |
| 24 | `2026-11-16 14:18:47` | `2026-11-16 06:18:47` | `-72.40` | `` | `1` |
| 25 | `2026-11-16 14:18:47` | `2026-11-16 06:18:47` | `-72.20` | `` | `1` |
| 26 | `2026-11-16 14:18:48` | `2026-11-16 06:18:48` | `-72.30` | `` | `1` |
| 27 | `2026-11-16 14:18:48` | `2026-11-16 06:18:48` | `-72.90` | `` | `1` |
| 28 | `2026-11-16 14:18:48` | `2026-11-16 06:18:48` | `-72.50` | `` | `1` |
| 29 | `2026-11-16 14:18:48` | `2026-11-16 06:18:48` | `-72.30` | `` | `1` |
| 30 | `2026-11-16 14:18:48` | `2026-11-16 06:18:48` | `-72.10` | `` | `1` |
| 31 | `2026-11-16 14:18:48` | `2026-11-16 06:18:48` | `-72.10` | `` | `1` |
| 32 | `2026-11-16 14:18:48` | `2026-11-16 06:18:48` | `-72.70` | `` | `1` |
| 33 | `2026-11-16 14:18:48` | `2026-11-16 06:18:48` | `-72.90` | `` | `1` |
| 34 | `2026-11-16 14:18:48` | `2026-11-16 06:18:48` | `-72.40` | `` | `1` |
| 35 | `2026-11-16 14:18:49` | `2026-11-16 06:18:49` | `-72.40` | `` | `1` |
| 36 | `2026-11-16 14:18:49` | `2026-11-16 06:18:49` | `-72.50` | `` | `1` |
| 37 | `2026-11-16 14:18:49` | `2026-11-16 06:18:49` | `-71.90` | `` | `1` |
| 38 | `2026-11-16 14:18:49` | `2026-11-16 06:18:49` | `-72.60` | `` | `1` |
| 39 | `2026-11-16 14:18:49` | `2026-11-16 06:18:49` | `-72.60` | `` | `1` |
| 40 | `2026-11-16 14:18:49` | `2026-11-16 06:18:49` | `-72.30` | `` | `1` |
| 41 | `2026-11-16 14:18:49` | `2026-11-16 06:18:49` | `-71.80` | `` | `1` |
| 42 | `2026-11-16 14:18:49` | `2026-11-16 06:18:49` | `-72.00` | `` | `1` |
| 43 | `2026-11-16 14:18:50` | `2026-11-16 06:18:50` | `-71.30` | `` | `1` |
| 44 | `2026-11-16 14:18:50` | `2026-11-16 06:18:50` | `-71.50` | `` | `1` |
| 45 | `2026-11-16 14:18:50` | `2026-11-16 06:18:50` | `-72.20` | `` | `1` |
| 46 | `2026-11-16 14:18:50` | `2026-11-16 06:18:50` | `-71.50` | `` | `1` |
| 47 | `2026-11-16 14:18:50` | `2026-11-16 06:18:50` | `-71.80` | `` | `1` |
| 48 | `2026-11-16 14:18:50` | `2026-11-16 06:18:50` | `-71.60` | `` | `1` |
| 49 | `2026-11-16 14:18:50` | `2026-11-16 06:18:50` | `-71.60` | `` | `1` |
| 50 | `2026-11-16 14:18:50` | `2026-11-16 06:18:50` | `-72.10` | `` | `1` |
| 51 | `2026-11-16 14:18:50` | `2026-11-16 06:18:50` | `-71.40` | `` | `1` |
| 52 | `2026-11-16 14:18:51` | `2026-11-16 06:18:51` | `-71.90` | `` | `1` |
| 53 | `2026-11-16 14:18:51` | `2026-11-16 06:18:51` | `-71.70` | `` | `1` |
| 54 | `2026-11-16 14:18:51` | `2026-11-16 06:18:51` | `-71.50` | `` | `1` |
| 55 | `2026-11-16 14:18:51` | `2026-11-16 06:18:51` | `-71.90` | `` | `1` |
| 56 | `2026-11-16 14:18:51` | `2026-11-16 06:18:51` | `-71.80` | `` | `1` |
| 57 | `2026-11-16 14:18:51` | `2026-11-16 06:18:51` | `-71.80` | `` | `1` |
| 58 | `2026-11-16 14:18:51` | `2026-11-16 06:18:51` | `-71.60` | `` | `1` |
| 59 | `2026-11-16 14:18:51` | `2026-11-16 06:18:51` | `-71.60` | `` | `1` |
| 60 | `2026-11-16 14:18:52` | `2026-11-16 06:18:52` | `-71.30` | `` | `1` |
| 61 | `2026-11-16 14:18:52` | `2026-11-16 06:18:52` | `-71.70` | `` | `1` |
| 62 | `2026-11-16 14:18:52` | `2026-11-16 06:18:52` | `-71.50` | `` | `1` |
| 63 | `2026-11-16 14:18:52` | `2026-11-16 06:18:52` | `-71.60` | `` | `1` |
| 64 | `2026-11-16 14:18:52` | `2026-11-16 06:18:52` | `-71.80` | `` | `1` |
| 65 | `2026-11-16 14:18:52` | `2026-11-16 06:18:52` | `-71.90` | `` | `1` |
| 66 | `2026-11-16 14:18:52` | `2026-11-16 06:18:52` | `-71.90` | `` | `1` |
| 67 | `2026-11-16 14:18:52` | `2026-11-16 06:18:52` | `-72.00` | `` | `1` |
| 68 | `2026-11-16 14:18:52` | `2026-11-16 06:18:52` | `-71.80` | `` | `1` |
| 69 | `2026-11-16 14:18:53` | `2026-11-16 06:18:53` | `-72.10` | `` | `1` |
| 70 | `2026-11-16 14:18:53` | `2026-11-16 06:18:53` | `-71.80` | `` | `1` |
| 71 | `2026-11-16 14:18:53` | `2026-11-16 06:18:53` | `-71.50` | `` | `1` |
| 72 | `2026-11-16 14:18:53` | `2026-11-16 06:18:53` | `-71.70` | `` | `1` |
| 73 | `2026-11-16 14:18:53` | `2026-11-16 06:18:53` | `-71.80` | `` | `1` |
| 74 | `2026-11-16 14:18:53` | `2026-11-16 06:18:53` | `-71.80` | `` | `1` |
| 75 | `2026-11-16 14:18:53` | `2026-11-16 06:18:53` | `-71.80` | `` | `1` |
| 76 | `2026-11-16 14:18:53` | `2026-11-16 06:18:53` | `-71.80` | `` | `1` |
| 77 | `2026-11-16 14:18:54` | `2026-11-16 06:18:54` | `-71.80` | `` | `1` |
| 78 | `2026-11-16 14:18:54` | `2026-11-16 06:18:54` | `-71.90` | `` | `1` |
| 79 | `2026-11-16 14:18:54` | `2026-11-16 06:18:54` | `-71.70` | `` | `1` |
| 80 | `2026-11-16 14:18:54` | `2026-11-16 06:18:54` | `-71.80` | `` | `1` |
| 81 | `2026-11-16 14:18:54` | `2026-11-16 06:18:54` | `-71.90` | `` | `1` |
| 82 | `2026-11-16 14:18:54` | `2026-11-16 06:18:54` | `-71.90` | `` | `1` |
| 83 | `2026-11-16 14:18:54` | `2026-11-16 06:18:54` | `-71.70` | `` | `1` |
| 84 | `2026-11-16 14:18:54` | `2026-11-16 06:18:54` | `-71.80` | `` | `1` |
| 85 | `2026-11-16 14:18:55` | `2026-11-16 06:18:55` | `-71.60` | `` | `1` |
| 86 | `2026-11-16 14:18:55` | `2026-11-16 06:18:55` | `-71.90` | `` | `1` |
| 87 | `2026-11-16 14:18:55` | `2026-11-16 06:18:55` | `-72.00` | `` | `1` |
| 88 | `2026-11-16 14:18:55` | `2026-11-16 06:18:55` | `-72.00` | `` | `1` |
| 89 | `2026-11-16 14:18:55` | `2026-11-16 06:18:55` | `-71.80` | `` | `1` |
| 90 | `2026-11-16 14:18:55` | `2026-11-16 06:18:55` | `-71.70` | `` | `1` |
| 91 | `2026-11-16 14:18:55` | `2026-11-16 06:18:55` | `-71.80` | `` | `1` |
| 92 | `2026-11-16 14:18:55` | `2026-11-16 06:18:55` | `-71.80` | `` | `1` |
| 93 | `2026-11-16 14:18:55` | `2026-11-16 06:18:55` | `-71.80` | `` | `1` |
| 94 | `2026-11-16 14:18:56` | `2026-11-16 06:18:56` | `-71.80` | `` | `1` |
| 95 | `2026-11-16 14:18:56` | `2026-11-16 06:18:56` | `-71.70` | `` | `1` |
| 96 | `2026-11-16 14:18:56` | `2026-11-16 06:18:56` | `-72.00` | `` | `1` |
| 97 | `2026-11-16 14:18:56` | `2026-11-16 06:18:56` | `-71.90` | `` | `1` |
| 98 | `2026-11-16 14:18:56` | `2026-11-16 06:18:56` | `-71.80` | `` | `1` |
| 99 | `2026-11-16 14:18:56` | `2026-11-16 06:18:56` | `-71.50` | `` | `1` |
| 100 | `2026-11-16 14:18:56` | `2026-11-16 06:18:56` | `-72.30` | `` | `1` |
| 101 | `2026-11-16 14:18:56` | `2026-11-16 06:18:56` | `-71.90` | `` | `1` |
| 102 | `2026-11-16 14:18:57` | `2026-11-16 06:18:57` | `-72.40` | `` | `1` |
| 103 | `2026-11-16 14:18:57` | `2026-11-16 06:18:57` | `-72.00` | `` | `1` |
| 104 | `2026-11-16 14:18:57` | `2026-11-16 06:18:57` | `-72.50` | `` | `1` |
| 105 | `2026-11-16 14:18:57` | `2026-11-16 06:18:57` | `-72.30` | `` | `1` |
| 106 | `2026-11-16 14:18:57` | `2026-11-16 06:18:57` | `-72.00` | `` | `1` |
| 107 | `2026-11-16 14:18:57` | `2026-11-16 06:18:57` | `-72.20` | `` | `1` |
| 108 | `2026-11-16 14:18:57` | `2026-11-16 06:18:57` | `-72.20` | `` | `1` |
| 109 | `2026-11-16 14:18:57` | `2026-11-16 06:18:57` | `-72.00` | `` | `1` |
| 110 | `2026-11-16 14:18:57` | `2026-11-16 06:18:57` | `-71.90` | `` | `1` |
| 111 | `2026-11-16 14:18:58` | `2026-11-16 06:18:58` | `-71.80` | `` | `1` |
| 112 | `2026-11-16 14:18:58` | `2026-11-16 06:18:58` | `-71.50` | `` | `1` |
| 113 | `2026-11-16 14:18:58` | `2026-11-16 06:18:58` | `-71.90` | `` | `1` |
| 114 | `2026-11-16 14:18:58` | `2026-11-16 06:18:58` | `-71.70` | `` | `1` |
| 115 | `2026-11-16 14:18:58` | `2026-11-16 06:18:58` | `-71.80` | `` | `1` |
| 116 | `2026-11-16 14:18:58` | `2026-11-16 06:18:58` | `-71.70` | `` | `1` |
| 117 | `2026-11-16 14:18:58` | `2026-11-16 06:18:58` | `-71.80` | `` | `1` |
| 118 | `2026-11-16 14:18:58` | `2026-11-16 06:18:58` | `-71.90` | `` | `1` |
| 119 | `2026-11-16 14:18:59` | `2026-11-16 06:18:59` | `-71.90` | `` | `1` |
| 120 | `2026-11-16 14:18:59` | `2026-11-16 06:18:59` | `-72.30` | `` | `1` |
| 121 | `2026-11-16 14:18:59` | `2026-11-16 06:18:59` | `-72.10` | `` | `1` |
| 122 | `2026-11-16 14:18:59` | `2026-11-16 06:18:59` | `-72.10` | `` | `1` |
| 123 | `2026-11-16 14:18:59` | `2026-11-16 06:18:59` | `-71.80` | `` | `1` |
| 124 | `2026-11-16 14:18:59` | `2026-11-16 06:18:59` | `-72.30` | `` | `1` |
| 125 | `2026-11-16 14:18:59` | `2026-11-16 06:18:59` | `-71.90` | `` | `1` |
| 126 | `2026-11-16 14:18:59` | `2026-11-16 06:18:59` | `-72.20` | `` | `1` |
| 127 | `2026-11-16 14:18:59` | `2026-11-16 06:18:59` | `-72.00` | `` | `1` |
| 128 | `2026-11-16 14:19:00` | `2026-11-16 06:19:00` | `-70.80` | `` | `1` |
| 129 | `2026-11-16 14:19:00` | `2026-11-16 06:19:00` | `-71.50` | `` | `1` |
| 130 | `2026-11-16 14:19:00` | `2026-11-16 06:19:00` | `-71.20` | `` | `1` |
| 131 | `2026-11-16 14:19:00` | `2026-11-16 06:19:00` | `-71.20` | `` | `1` |
| 132 | `2026-11-16 14:19:00` | `2026-11-16 06:19:00` | `-71.50` | `` | `1` |
| 133 | `2026-11-16 14:19:00` | `2026-11-16 06:19:00` | `-71.50` | `` | `1` |
| 134 | `2026-11-16 14:19:00` | `2026-11-16 06:19:00` | `-70.90` | `` | `1` |
| 135 | `2026-11-16 14:19:00` | `2026-11-16 06:19:00` | `-71.10` | `` | `1` |
| 136 | `2026-11-16 14:19:01` | `2026-11-16 06:19:01` | `-70.90` | `` | `1` |
| 137 | `2026-11-16 14:19:01` | `2026-11-16 06:19:01` | `-70.90` | `` | `1` |
| 138 | `2026-11-16 14:19:01` | `2026-11-16 06:19:01` | `-70.80` | `` | `1` |
| 139 | `2026-11-16 14:19:01` | `2026-11-16 06:19:01` | `-71.20` | `` | `1` |
| 140 | `2026-11-16 14:19:01` | `2026-11-16 06:19:01` | `-71.20` | `` | `1` |
| 141 | `2026-11-16 14:19:01` | `2026-11-16 06:19:01` | `-70.90` | `` | `1` |
| 142 | `2026-11-16 14:19:01` | `2026-11-16 06:19:01` | `-71.20` | `` | `1` |
| 143 | `2026-11-16 14:19:01` | `2026-11-16 06:19:01` | `-71.00` | `` | `1` |
| 144 | `2026-11-16 14:19:02` | `2026-11-16 06:19:02` | `-70.90` | `` | `1` |
| 145 | `2026-11-16 14:19:02` | `2026-11-16 06:19:02` | `-70.90` | `` | `1` |
| 146 | `2026-11-16 14:19:02` | `2026-11-16 06:19:02` | `-71.00` | `` | `1` |
| 147 | `2026-11-16 14:19:02` | `2026-11-16 06:19:02` | `-71.00` | `` | `1` |
| 148 | `2026-11-16 14:19:02` | `2026-11-16 06:19:02` | `-71.10` | `` | `1` |
| 149 | `2026-11-16 14:19:02` | `2026-11-16 06:19:02` | `-71.00` | `` | `1` |
| 150 | `2026-11-16 14:19:02` | `2026-11-16 06:19:02` | `-71.00` | `` | `1` |
| 151 | `2026-11-16 14:19:02` | `2026-11-16 06:19:02` | `-70.90` | `` | `1` |
| 152 | `2026-11-16 14:19:02` | `2026-11-16 06:19:02` | `-70.90` | `` | `1` |
| 153 | `2026-11-16 14:19:03` | `2026-11-16 06:19:03` | `-71.30` | `` | `1` |
| 154 | `2026-11-16 14:19:03` | `2026-11-16 06:19:03` | `-70.80` | `` | `1` |
| 155 | `2026-11-16 14:19:03` | `2026-11-16 06:19:03` | `-71.20` | `` | `1` |
| 156 | `2026-11-16 14:19:03` | `2026-11-16 06:19:03` | `-71.30` | `` | `1` |
| 157 | `2026-11-16 14:19:03` | `2026-11-16 06:19:03` | `-71.20` | `` | `1` |
| 158 | `2026-11-16 14:19:03` | `2026-11-16 06:19:03` | `-71.20` | `` | `1` |
| 159 | `2026-11-16 14:19:03` | `2026-11-16 06:19:03` | `-71.20` | `` | `1` |
| 160 | `2026-11-16 14:19:03` | `2026-11-16 06:19:03` | `-71.10` | `` | `1` |
| 161 | `2026-11-16 14:19:04` | `2026-11-16 06:19:04` | `-70.90` | `` | `1` |
| 162 | `2026-11-16 14:19:04` | `2026-11-16 06:19:04` | `-71.00` | `` | `1` |
| 163 | `2026-11-16 14:19:04` | `2026-11-16 06:19:04` | `-71.00` | `` | `1` |
| 164 | `2026-11-16 14:19:04` | `2026-11-16 06:19:04` | `-70.90` | `` | `1` |
| 165 | `2026-11-16 14:19:04` | `2026-11-16 06:19:04` | `-70.80` | `` | `1` |
| 166 | `2026-11-16 14:19:04` | `2026-11-16 06:19:04` | `-71.10` | `` | `1` |
| 167 | `2026-11-16 14:19:04` | `2026-11-16 06:19:04` | `-71.10` | `` | `1` |
| 168 | `2026-11-16 14:19:04` | `2026-11-16 06:19:04` | `-71.20` | `` | `1` |
| 169 | `2026-11-16 14:19:05` | `2026-11-16 06:19:05` | `-71.50` | `` | `1` |
| 170 | `2026-11-16 14:19:05` | `2026-11-16 06:19:05` | `-70.90` | `` | `1` |
| 171 | `2026-11-16 14:19:05` | `2026-11-16 06:19:05` | `-70.90` | `` | `1` |
| 172 | `2026-11-16 14:19:05` | `2026-11-16 06:19:05` | `-71.00` | `` | `1` |
| 173 | `2026-11-16 14:19:05` | `2026-11-16 06:19:05` | `-70.80` | `` | `1` |
| 174 | `2026-11-16 14:19:05` | `2026-11-16 06:19:05` | `-71.10` | `` | `1` |
| 175 | `2026-11-16 14:19:05` | `2026-11-16 06:19:05` | `-71.20` | `` | `1` |
| 176 | `2026-11-16 14:19:05` | `2026-11-16 06:19:05` | `-71.60` | `` | `1` |
| 177 | `2026-11-16 14:19:05` | `2026-11-16 06:19:05` | `-70.90` | `` | `1` |
| 178 | `2026-11-16 14:19:06` | `2026-11-16 06:19:06` | `-71.30` | `` | `1` |
| 179 | `2026-11-16 14:19:06` | `2026-11-16 06:19:06` | `-71.10` | `` | `1` |
| 180 | `2026-11-16 14:19:06` | `2026-11-16 06:19:06` | `-71.50` | `` | `1` |
| 181 | `2026-11-16 14:19:06` | `2026-11-16 06:19:06` | `-71.50` | `` | `1` |
| 182 | `2026-11-16 14:19:06` | `2026-11-16 06:19:06` | `-71.50` | `` | `1` |
| 183 | `2026-11-16 14:19:06` | `2026-11-16 06:19:06` | `-71.70` | `` | `1` |
| 184 | `2026-11-16 14:19:06` | `2026-11-16 06:19:06` | `-71.60` | `` | `1` |
| 185 | `2026-11-16 14:19:06` | `2026-11-16 06:19:06` | `-71.20` | `` | `1` |
| 186 | `2026-11-16 14:19:07` | `2026-11-16 06:19:07` | `-71.30` | `` | `1` |
| 187 | `2026-11-16 14:19:07` | `2026-11-16 06:19:07` | `-71.00` | `` | `1` |
| 188 | `2026-11-16 14:19:07` | `2026-11-16 06:19:07` | `-71.00` | `` | `1` |
| 189 | `2026-11-16 14:19:07` | `2026-11-16 06:19:07` | `-71.00` | `` | `1` |
| 190 | `2026-11-16 14:19:07` | `2026-11-16 06:19:07` | `-71.10` | `` | `1` |
| 191 | `2026-11-16 14:19:07` | `2026-11-16 06:19:07` | `-71.10` | `` | `1` |
| 192 | `2026-11-16 14:19:07` | `2026-11-16 06:19:07` | `-71.10` | `` | `1` |
| 193 | `2026-11-16 14:19:07` | `2026-11-16 06:19:07` | `-71.10` | `` | `1` |
| 194 | `2026-11-16 14:19:07` | `2026-11-16 06:19:07` | `-70.90` | `` | `1` |
| 195 | `2026-11-16 14:19:08` | `2026-11-16 06:19:08` | `-70.90` | `` | `1` |
| 196 | `2026-11-16 14:19:08` | `2026-11-16 06:19:08` | `-70.70` | `` | `1` |
| 197 | `2026-11-16 14:19:08` | `2026-11-16 06:19:08` | `-70.90` | `` | `1` |
| 198 | `2026-11-16 14:19:08` | `2026-11-16 06:19:08` | `-70.90` | `` | `1` |
| 199 | `2026-11-16 14:19:08` | `2026-11-16 06:19:08` | `-70.80` | `` | `1` |
| 200 | `2026-11-16 14:19:08` | `2026-11-16 06:19:08` | `-71.00` | `` | `1` |
| 201 | `2026-11-16 14:19:08` | `2026-11-16 06:19:08` | `-70.90` | `` | `1` |
| 202 | `2026-11-16 14:19:08` | `2026-11-16 06:19:08` | `-71.10` | `` | `1` |
| 203 | `2026-11-16 14:19:09` | `2026-11-16 06:19:09` | `-71.20` | `` | `1` |
| 204 | `2026-11-16 14:19:09` | `2026-11-16 06:19:09` | `-71.00` | `` | `1` |
| 205 | `2026-11-16 14:19:09` | `2026-11-16 06:19:09` | `-71.70` | `` | `1` |
| 206 | `2026-11-16 14:19:09` | `2026-11-16 06:19:09` | `-71.30` | `` | `1` |
| 207 | `2026-11-16 14:19:09` | `2026-11-16 06:19:09` | `-71.20` | `` | `1` |
| 208 | `2026-11-16 14:19:09` | `2026-11-16 06:19:09` | `-71.00` | `` | `1` |
| 209 | `2026-11-16 14:19:09` | `2026-11-16 06:19:09` | `-70.80` | `` | `1` |
| 210 | `2026-11-16 14:19:09` | `2026-11-16 06:19:09` | `-71.20` | `` | `1` |
| 211 | `2026-11-16 14:19:10` | `2026-11-16 06:19:10` | `-71.30` | `` | `1` |
| 212 | `2026-11-16 14:19:10` | `2026-11-16 06:19:10` | `-71.50` | `` | `1` |
| 213 | `2026-11-16 14:19:10` | `2026-11-16 06:19:10` | `-71.10` | `` | `1` |
| 214 | `2026-11-16 14:19:10` | `2026-11-16 06:19:10` | `-71.50` | `` | `1` |
| 215 | `2026-11-16 14:19:10` | `2026-11-16 06:19:10` | `-71.50` | `` | `1` |
| 216 | `2026-11-16 14:19:10` | `2026-11-16 06:19:10` | `-71.50` | `` | `1` |
| 217 | `2026-11-16 14:19:10` | `2026-11-16 06:19:10` | `-71.20` | `` | `1` |
| 218 | `2026-11-16 14:19:10` | `2026-11-16 06:19:10` | `-71.40` | `` | `1` |
| 219 | `2026-11-16 14:19:10` | `2026-11-16 06:19:10` | `-71.80` | `` | `1` |
| 220 | `2026-11-16 14:19:11` | `2026-11-16 06:19:11` | `-71.10` | `` | `1` |
| 221 | `2026-11-16 14:19:11` | `2026-11-16 06:19:11` | `-71.20` | `` | `1` |
| 222 | `2026-11-16 14:19:11` | `2026-11-16 06:19:11` | `-71.20` | `` | `1` |
| 223 | `2026-11-16 14:19:11` | `2026-11-16 06:19:11` | `-71.10` | `` | `1` |
| 224 | `2026-11-16 14:19:11` | `2026-11-16 06:19:11` | `-71.20` | `` | `1` |
| 225 | `2026-11-16 14:19:11` | `2026-11-16 06:19:11` | `-71.10` | `` | `1` |
| 226 | `2026-11-16 14:19:11` | `2026-11-16 06:19:11` | `-71.20` | `` | `1` |
| 227 | `2026-11-16 14:19:11` | `2026-11-16 06:19:11` | `-71.20` | `` | `1` |
| 228 | `2026-11-16 14:19:12` | `2026-11-16 06:19:12` | `-71.10` | `` | `1` |
| 229 | `2026-11-16 14:19:12` | `2026-11-16 06:19:12` | `-71.20` | `` | `1` |
| 230 | `2026-11-16 14:19:12` | `2026-11-16 06:19:12` | `-71.30` | `` | `1` |
| 231 | `2026-11-16 14:19:12` | `2026-11-16 06:19:12` | `-71.10` | `` | `1` |
| 232 | `2026-11-16 14:19:12` | `2026-11-16 06:19:12` | `-71.20` | `` | `1` |
| 233 | `2026-11-16 14:19:12` | `2026-11-16 06:19:12` | `-71.20` | `` | `1` |
| 234 | `2026-11-16 14:19:12` | `2026-11-16 06:19:12` | `-71.20` | `` | `1` |
| 235 | `2026-11-16 14:19:12` | `2026-11-16 06:19:12` | `-71.20` | `` | `1` |
| 236 | `2026-11-16 14:19:13` | `2026-11-16 06:19:13` | `-71.30` | `` | `1` |
| 237 | `2026-11-16 14:19:13` | `2026-11-16 06:19:13` | `-71.30` | `` | `1` |
| 238 | `2026-11-16 14:19:13` | `2026-11-16 06:19:13` | `-71.30` | `` | `1` |
| 239 | `2026-11-16 14:19:13` | `2026-11-16 06:19:13` | `-71.40` | `` | `1` |
| 240 | `2026-11-16 14:19:13` | `2026-11-16 06:19:13` | `-71.20` | `` | `1` |
| 241 | `2026-11-16 14:19:13` | `2026-11-16 06:19:13` | `-71.30` | `` | `1` |
| 242 | `2026-11-16 14:19:13` | `2026-11-16 06:19:13` | `-71.40` | `` | `1` |
| 243 | `2026-11-16 14:19:13` | `2026-11-16 06:19:13` | `-71.20` | `` | `1` |
| 244 | `2026-11-16 14:19:13` | `2026-11-16 06:19:13` | `-71.20` | `` | `1` |
| 245 | `2026-11-16 14:19:14` | `2026-11-16 06:19:14` | `-71.20` | `` | `1` |
| 246 | `2026-11-16 14:19:14` | `2026-11-16 06:19:14` | `-71.00` | `` | `1` |
| 247 | `2026-11-16 14:19:14` | `2026-11-16 06:19:14` | `-71.20` | `` | `1` |
| 248 | `2026-11-16 14:19:14` | `2026-11-16 06:19:14` | `-71.30` | `` | `1` |
| 249 | `2026-11-16 14:19:14` | `2026-11-16 06:19:14` | `-71.50` | `` | `1` |
| 250 | `2026-11-16 14:19:14` | `2026-11-16 06:19:14` | `-71.20` | `` | `1` |
| 251 | `2026-11-16 14:19:14` | `2026-11-16 06:19:14` | `-71.80` | `` | `1` |
| 252 | `2026-11-16 14:19:14` | `2026-11-16 06:19:14` | `-71.90` | `` | `1` |
| 253 | `2026-11-16 14:19:15` | `2026-11-16 06:19:15` | `-71.60` | `` | `1` |
| 254 | `2026-11-16 14:19:15` | `2026-11-16 06:19:15` | `-71.50` | `` | `1` |
| 255 | `2026-11-16 14:19:15` | `2026-11-16 06:19:15` | `-71.60` | `` | `1` |
| 256 | `2026-11-16 14:19:15` | `2026-11-16 06:19:15` | `-71.40` | `` | `1` |
| 257 | `2026-11-16 14:19:15` | `2026-11-16 06:19:15` | `-71.70` | `` | `1` |
| 258 | `2026-11-16 14:19:15` | `2026-11-16 06:19:15` | `-71.30` | `` | `1` |
| 259 | `2026-11-16 14:19:15` | `2026-11-16 06:19:15` | `-71.80` | `` | `1` |
| 260 | `2026-11-16 14:19:15` | `2026-11-16 06:19:15` | `-71.60` | `` | `1` |
| 261 | `2026-11-16 14:19:15` | `2026-11-16 06:19:15` | `-71.30` | `` | `1` |
| 262 | `2026-11-16 14:19:16` | `2026-11-16 06:19:16` | `-71.80` | `` | `1` |
| 263 | `2026-11-16 14:19:16` | `2026-11-16 06:19:16` | `-71.70` | `` | `1` |
| 264 | `2026-11-16 14:19:16` | `2026-11-16 06:19:16` | `-71.90` | `` | `1` |
| 265 | `2026-11-16 14:19:16` | `2026-11-16 06:19:16` | `-71.50` | `` | `1` |
| 266 | `2026-11-16 14:19:16` | `2026-11-16 06:19:16` | `-71.40` | `` | `1` |
| 267 | `2026-11-16 14:19:16` | `2026-11-16 06:19:16` | `-71.60` | `` | `1` |
| 268 | `2026-11-16 14:19:16` | `2026-11-16 06:19:16` | `-71.50` | `` | `1` |
| 269 | `2026-11-16 14:19:16` | `2026-11-16 06:19:16` | `-71.60` | `` | `1` |
| 270 | `2026-11-16 14:19:17` | `2026-11-16 06:19:17` | `-71.50` | `` | `1` |
| 271 | `2026-11-16 14:19:17` | `2026-11-16 06:19:17` | `-71.40` | `` | `1` |
| 272 | `2026-11-16 14:19:17` | `2026-11-16 06:19:17` | `-71.40` | `` | `1` |
| 273 | `2026-11-16 14:19:17` | `2026-11-16 06:19:17` | `-71.70` | `` | `1` |
| 274 | `2026-11-16 14:19:17` | `2026-11-16 06:19:17` | `-71.40` | `` | `1` |
| 275 | `2026-11-16 14:19:17` | `2026-11-16 06:19:17` | `-71.20` | `` | `1` |
| 276 | `2026-11-16 14:19:17` | `2026-11-16 06:19:17` | `-71.20` | `` | `1` |
| 277 | `2026-11-16 14:19:17` | `2026-11-16 06:19:17` | `-71.60` | `` | `1` |
| 278 | `2026-11-16 14:19:18` | `2026-11-16 06:19:18` | `-71.50` | `` | `1` |
| 279 | `2026-11-16 14:19:18` | `2026-11-16 06:19:18` | `-71.70` | `` | `1` |
| 280 | `2026-11-16 14:19:18` | `2026-11-16 06:19:18` | `-71.50` | `` | `1` |
| 281 | `2026-11-16 14:19:18` | `2026-11-16 06:19:18` | `-71.80` | `` | `1` |
| 282 | `2026-11-16 14:19:18` | `2026-11-16 06:19:18` | `-71.50` | `` | `1` |
| 283 | `2026-11-16 14:19:18` | `2026-11-16 06:19:18` | `-71.70` | `` | `1` |
| 284 | `2026-11-16 14:19:18` | `2026-11-16 06:19:18` | `-71.70` | `` | `1` |
| 285 | `2026-11-16 14:19:18` | `2026-11-16 06:19:18` | `-71.80` | `` | `1` |
| 286 | `2026-11-16 14:19:18` | `2026-11-16 06:19:18` | `-71.70` | `` | `1` |

</details>

<details>
<summary><b>F1.5</b> [FINAL_KALIBRASI] — 1.50 m — Posisi atas part menghadap ke atas | 14:23:03–14:23:36 WITA | N = 281 | tmean = -74.34 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:23:03` | `2026-11-16 06:23:03` | `-74.40` | `` | `1` |
| 2 | `2026-11-16 14:23:03` | `2026-11-16 06:23:03` | `-74.60` | `` | `1` |
| 3 | `2026-11-16 14:23:03` | `2026-11-16 06:23:03` | `-74.40` | `` | `1` |
| 4 | `2026-11-16 14:23:03` | `2026-11-16 06:23:03` | `-74.50` | `` | `1` |
| 5 | `2026-11-16 14:23:03` | `2026-11-16 06:23:03` | `-74.30` | `` | `1` |
| 6 | `2026-11-16 14:23:03` | `2026-11-16 06:23:03` | `-74.40` | `` | `1` |
| 7 | `2026-11-16 14:23:03` | `2026-11-16 06:23:03` | `-74.20` | `` | `1` |
| 8 | `2026-11-16 14:23:03` | `2026-11-16 06:23:03` | `-74.30` | `` | `1` |
| 9 | `2026-11-16 14:23:04` | `2026-11-16 06:23:04` | `-74.10` | `` | `1` |
| 10 | `2026-11-16 14:23:04` | `2026-11-16 06:23:04` | `-74.30` | `` | `1` |
| 11 | `2026-11-16 14:23:04` | `2026-11-16 06:23:04` | `-74.20` | `` | `1` |
| 12 | `2026-11-16 14:23:04` | `2026-11-16 06:23:04` | `-74.00` | `` | `1` |
| 13 | `2026-11-16 14:23:04` | `2026-11-16 06:23:04` | `-74.50` | `` | `1` |
| 14 | `2026-11-16 14:23:04` | `2026-11-16 06:23:04` | `-74.20` | `` | `1` |
| 15 | `2026-11-16 14:23:04` | `2026-11-16 06:23:04` | `-74.20` | `` | `1` |
| 16 | `2026-11-16 14:23:04` | `2026-11-16 06:23:04` | `-74.50` | `` | `1` |
| 17 | `2026-11-16 14:23:05` | `2026-11-16 06:23:05` | `-74.20` | `` | `1` |
| 18 | `2026-11-16 14:23:05` | `2026-11-16 06:23:05` | `-74.20` | `` | `1` |
| 19 | `2026-11-16 14:23:05` | `2026-11-16 06:23:05` | `-74.20` | `` | `1` |
| 20 | `2026-11-16 14:23:05` | `2026-11-16 06:23:05` | `-73.90` | `` | `1` |
| 21 | `2026-11-16 14:23:05` | `2026-11-16 06:23:05` | `-74.40` | `` | `1` |
| 22 | `2026-11-16 14:23:05` | `2026-11-16 06:23:05` | `-73.70` | `` | `1` |
| 23 | `2026-11-16 14:23:05` | `2026-11-16 06:23:05` | `-74.20` | `` | `1` |
| 24 | `2026-11-16 14:23:05` | `2026-11-16 06:23:05` | `-74.40` | `` | `1` |
| 25 | `2026-11-16 14:23:05` | `2026-11-16 06:23:05` | `-74.20` | `` | `1` |
| 26 | `2026-11-16 14:23:06` | `2026-11-16 06:23:06` | `-74.20` | `` | `1` |
| 27 | `2026-11-16 14:23:06` | `2026-11-16 06:23:06` | `-74.50` | `` | `1` |
| 28 | `2026-11-16 14:23:06` | `2026-11-16 06:23:06` | `-74.40` | `` | `1` |
| 29 | `2026-11-16 14:23:06` | `2026-11-16 06:23:06` | `-74.40` | `` | `1` |
| 30 | `2026-11-16 14:23:06` | `2026-11-16 06:23:06` | `-74.20` | `` | `1` |
| 31 | `2026-11-16 14:23:06` | `2026-11-16 06:23:06` | `-74.30` | `` | `1` |
| 32 | `2026-11-16 14:23:06` | `2026-11-16 06:23:06` | `-74.40` | `` | `1` |
| 33 | `2026-11-16 14:23:06` | `2026-11-16 06:23:06` | `-74.40` | `` | `1` |
| 34 | `2026-11-16 14:23:07` | `2026-11-16 06:23:07` | `-74.40` | `` | `1` |
| 35 | `2026-11-16 14:23:07` | `2026-11-16 06:23:07` | `-74.40` | `` | `1` |
| 36 | `2026-11-16 14:23:07` | `2026-11-16 06:23:07` | `-74.40` | `` | `1` |
| 37 | `2026-11-16 14:23:07` | `2026-11-16 06:23:07` | `-74.60` | `` | `1` |
| 38 | `2026-11-16 14:23:07` | `2026-11-16 06:23:07` | `-74.50` | `` | `1` |
| 39 | `2026-11-16 14:23:07` | `2026-11-16 06:23:07` | `-74.20` | `` | `1` |
| 40 | `2026-11-16 14:23:07` | `2026-11-16 06:23:07` | `-74.30` | `` | `1` |
| 41 | `2026-11-16 14:23:07` | `2026-11-16 06:23:07` | `-74.60` | `` | `1` |
| 42 | `2026-11-16 14:23:07` | `2026-11-16 06:23:07` | `-74.50` | `` | `1` |
| 43 | `2026-11-16 14:23:08` | `2026-11-16 06:23:08` | `-74.40` | `` | `1` |
| 44 | `2026-11-16 14:23:08` | `2026-11-16 06:23:08` | `-74.50` | `` | `1` |
| 45 | `2026-11-16 14:23:08` | `2026-11-16 06:23:08` | `-74.50` | `` | `1` |
| 46 | `2026-11-16 14:23:08` | `2026-11-16 06:23:08` | `-74.20` | `` | `1` |
| 47 | `2026-11-16 14:23:08` | `2026-11-16 06:23:08` | `-74.40` | `` | `1` |
| 48 | `2026-11-16 14:23:08` | `2026-11-16 06:23:08` | `-74.40` | `` | `1` |
| 49 | `2026-11-16 14:23:08` | `2026-11-16 06:23:08` | `-74.30` | `` | `1` |
| 50 | `2026-11-16 14:23:08` | `2026-11-16 06:23:08` | `-74.40` | `` | `1` |
| 51 | `2026-11-16 14:23:09` | `2026-11-16 06:23:09` | `-74.20` | `` | `1` |
| 52 | `2026-11-16 14:23:09` | `2026-11-16 06:23:09` | `-74.30` | `` | `1` |
| 53 | `2026-11-16 14:23:09` | `2026-11-16 06:23:09` | `-74.30` | `` | `1` |
| 54 | `2026-11-16 14:23:09` | `2026-11-16 06:23:09` | `-74.40` | `` | `1` |
| 55 | `2026-11-16 14:23:09` | `2026-11-16 06:23:09` | `-74.20` | `` | `1` |
| 56 | `2026-11-16 14:23:09` | `2026-11-16 06:23:09` | `-74.30` | `` | `1` |
| 57 | `2026-11-16 14:23:09` | `2026-11-16 06:23:09` | `-74.40` | `` | `1` |
| 58 | `2026-11-16 14:23:09` | `2026-11-16 06:23:09` | `-74.20` | `` | `1` |
| 59 | `2026-11-16 14:23:10` | `2026-11-16 06:23:10` | `-74.20` | `` | `1` |
| 60 | `2026-11-16 14:23:10` | `2026-11-16 06:23:10` | `-74.10` | `` | `1` |
| 61 | `2026-11-16 14:23:10` | `2026-11-16 06:23:10` | `-74.60` | `` | `1` |
| 62 | `2026-11-16 14:23:10` | `2026-11-16 06:23:10` | `-74.20` | `` | `1` |
| 63 | `2026-11-16 14:23:10` | `2026-11-16 06:23:10` | `-74.40` | `` | `1` |
| 64 | `2026-11-16 14:23:10` | `2026-11-16 06:23:10` | `-74.50` | `` | `1` |
| 65 | `2026-11-16 14:23:10` | `2026-11-16 06:23:10` | `-74.30` | `` | `1` |
| 66 | `2026-11-16 14:23:10` | `2026-11-16 06:23:10` | `-74.20` | `` | `1` |
| 67 | `2026-11-16 14:23:10` | `2026-11-16 06:23:10` | `-74.30` | `` | `1` |
| 68 | `2026-11-16 14:23:11` | `2026-11-16 06:23:11` | `-74.30` | `` | `1` |
| 69 | `2026-11-16 14:23:11` | `2026-11-16 06:23:11` | `-74.40` | `` | `1` |
| 70 | `2026-11-16 14:23:11` | `2026-11-16 06:23:11` | `-74.40` | `` | `1` |
| 71 | `2026-11-16 14:23:11` | `2026-11-16 06:23:11` | `-74.50` | `` | `1` |
| 72 | `2026-11-16 14:23:11` | `2026-11-16 06:23:11` | `-74.40` | `` | `1` |
| 73 | `2026-11-16 14:23:11` | `2026-11-16 06:23:11` | `-74.20` | `` | `1` |
| 74 | `2026-11-16 14:23:11` | `2026-11-16 06:23:11` | `-74.40` | `` | `1` |
| 75 | `2026-11-16 14:23:11` | `2026-11-16 06:23:11` | `-74.40` | `` | `1` |
| 76 | `2026-11-16 14:23:12` | `2026-11-16 06:23:12` | `-74.20` | `` | `1` |
| 77 | `2026-11-16 14:23:12` | `2026-11-16 06:23:12` | `-74.20` | `` | `1` |
| 78 | `2026-11-16 14:23:12` | `2026-11-16 06:23:12` | `-74.20` | `` | `1` |
| 79 | `2026-11-16 14:23:12` | `2026-11-16 06:23:12` | `-74.30` | `` | `1` |
| 80 | `2026-11-16 14:23:12` | `2026-11-16 06:23:12` | `-74.30` | `` | `1` |
| 81 | `2026-11-16 14:23:12` | `2026-11-16 06:23:12` | `-74.00` | `` | `1` |
| 82 | `2026-11-16 14:23:12` | `2026-11-16 06:23:12` | `-74.20` | `` | `1` |
| 83 | `2026-11-16 14:23:12` | `2026-11-16 06:23:12` | `-74.20` | `` | `1` |
| 84 | `2026-11-16 14:23:13` | `2026-11-16 06:23:13` | `-74.10` | `` | `1` |
| 85 | `2026-11-16 14:23:13` | `2026-11-16 06:23:13` | `-74.60` | `` | `1` |
| 86 | `2026-11-16 14:23:13` | `2026-11-16 06:23:13` | `-73.90` | `` | `1` |
| 87 | `2026-11-16 14:23:13` | `2026-11-16 06:23:13` | `-74.00` | `` | `1` |
| 88 | `2026-11-16 14:23:13` | `2026-11-16 06:23:13` | `-74.60` | `` | `1` |
| 89 | `2026-11-16 14:23:13` | `2026-11-16 06:23:13` | `-74.40` | `` | `1` |
| 90 | `2026-11-16 14:23:13` | `2026-11-16 06:23:13` | `-74.00` | `` | `1` |
| 91 | `2026-11-16 14:23:13` | `2026-11-16 06:23:13` | `-74.80` | `` | `1` |
| 92 | `2026-11-16 14:23:13` | `2026-11-16 06:23:13` | `-74.60` | `` | `1` |
| 93 | `2026-11-16 14:23:14` | `2026-11-16 06:23:14` | `-74.40` | `` | `1` |
| 94 | `2026-11-16 14:23:14` | `2026-11-16 06:23:14` | `-74.40` | `` | `1` |
| 95 | `2026-11-16 14:23:14` | `2026-11-16 06:23:14` | `-74.40` | `` | `1` |
| 96 | `2026-11-16 14:23:14` | `2026-11-16 06:23:14` | `-74.30` | `` | `1` |
| 97 | `2026-11-16 14:23:14` | `2026-11-16 06:23:14` | `-74.50` | `` | `1` |
| 98 | `2026-11-16 14:23:14` | `2026-11-16 06:23:14` | `-74.40` | `` | `1` |
| 99 | `2026-11-16 14:23:14` | `2026-11-16 06:23:14` | `-74.50` | `` | `1` |
| 100 | `2026-11-16 14:23:14` | `2026-11-16 06:23:14` | `-74.30` | `` | `1` |
| 101 | `2026-11-16 14:23:15` | `2026-11-16 06:23:15` | `-74.80` | `` | `1` |
| 102 | `2026-11-16 14:23:15` | `2026-11-16 06:23:15` | `-74.50` | `` | `1` |
| 103 | `2026-11-16 14:23:15` | `2026-11-16 06:23:15` | `-74.50` | `` | `1` |
| 104 | `2026-11-16 14:23:15` | `2026-11-16 06:23:15` | `-74.60` | `` | `1` |
| 105 | `2026-11-16 14:23:15` | `2026-11-16 06:23:15` | `-74.80` | `` | `1` |
| 106 | `2026-11-16 14:23:15` | `2026-11-16 06:23:15` | `-74.50` | `` | `1` |
| 107 | `2026-11-16 14:23:15` | `2026-11-16 06:23:15` | `-74.60` | `` | `1` |
| 108 | `2026-11-16 14:23:15` | `2026-11-16 06:23:15` | `-74.60` | `` | `1` |
| 109 | `2026-11-16 14:23:15` | `2026-11-16 06:23:15` | `-74.40` | `` | `1` |
| 110 | `2026-11-16 14:23:16` | `2026-11-16 06:23:16` | `-74.50` | `` | `1` |
| 111 | `2026-11-16 14:23:16` | `2026-11-16 06:23:16` | `-74.10` | `` | `1` |
| 112 | `2026-11-16 14:23:16` | `2026-11-16 06:23:16` | `-74.10` | `` | `1` |
| 113 | `2026-11-16 14:23:16` | `2026-11-16 06:23:16` | `-74.60` | `` | `1` |
| 114 | `2026-11-16 14:23:16` | `2026-11-16 06:23:16` | `-74.60` | `` | `1` |
| 115 | `2026-11-16 14:23:16` | `2026-11-16 06:23:16` | `-74.50` | `` | `1` |
| 116 | `2026-11-16 14:23:16` | `2026-11-16 06:23:16` | `-74.90` | `` | `1` |
| 117 | `2026-11-16 14:23:16` | `2026-11-16 06:23:16` | `-74.40` | `` | `1` |
| 118 | `2026-11-16 14:23:17` | `2026-11-16 06:23:17` | `-74.20` | `` | `1` |
| 119 | `2026-11-16 14:23:17` | `2026-11-16 06:23:17` | `-74.10` | `` | `1` |
| 120 | `2026-11-16 14:23:17` | `2026-11-16 06:23:17` | `-74.80` | `` | `1` |
| 121 | `2026-11-16 14:23:17` | `2026-11-16 06:23:17` | `-74.60` | `` | `1` |
| 122 | `2026-11-16 14:23:17` | `2026-11-16 06:23:17` | `-74.30` | `` | `1` |
| 123 | `2026-11-16 14:23:17` | `2026-11-16 06:23:17` | `-74.80` | `` | `1` |
| 124 | `2026-11-16 14:23:17` | `2026-11-16 06:23:17` | `-74.60` | `` | `1` |
| 125 | `2026-11-16 14:23:17` | `2026-11-16 06:23:17` | `-74.30` | `` | `1` |
| 126 | `2026-11-16 14:23:18` | `2026-11-16 06:23:18` | `-74.30` | `` | `1` |
| 127 | `2026-11-16 14:23:18` | `2026-11-16 06:23:18` | `-74.60` | `` | `1` |
| 128 | `2026-11-16 14:23:18` | `2026-11-16 06:23:18` | `-74.20` | `` | `1` |
| 129 | `2026-11-16 14:23:18` | `2026-11-16 06:23:18` | `-73.90` | `` | `1` |
| 130 | `2026-11-16 14:23:18` | `2026-11-16 06:23:18` | `-74.40` | `` | `1` |
| 131 | `2026-11-16 14:23:18` | `2026-11-16 06:23:18` | `-74.30` | `` | `1` |
| 132 | `2026-11-16 14:23:18` | `2026-11-16 06:23:18` | `-74.20` | `` | `1` |
| 133 | `2026-11-16 14:23:18` | `2026-11-16 06:23:18` | `-74.50` | `` | `1` |
| 134 | `2026-11-16 14:23:18` | `2026-11-16 06:23:18` | `-74.20` | `` | `1` |
| 135 | `2026-11-16 14:23:19` | `2026-11-16 06:23:19` | `-74.00` | `` | `1` |
| 136 | `2026-11-16 14:23:19` | `2026-11-16 06:23:19` | `-73.70` | `` | `1` |
| 137 | `2026-11-16 14:23:19` | `2026-11-16 06:23:19` | `-74.30` | `` | `1` |
| 138 | `2026-11-16 14:23:19` | `2026-11-16 06:23:19` | `-74.30` | `` | `1` |
| 139 | `2026-11-16 14:23:19` | `2026-11-16 06:23:19` | `-73.90` | `` | `1` |
| 140 | `2026-11-16 14:23:19` | `2026-11-16 06:23:19` | `-74.20` | `` | `1` |
| 141 | `2026-11-16 14:23:19` | `2026-11-16 06:23:19` | `-74.10` | `` | `1` |
| 142 | `2026-11-16 14:23:19` | `2026-11-16 06:23:19` | `-74.10` | `` | `1` |
| 143 | `2026-11-16 14:23:20` | `2026-11-16 06:23:20` | `-73.90` | `` | `1` |
| 144 | `2026-11-16 14:23:20` | `2026-11-16 06:23:20` | `-74.30` | `` | `1` |
| 145 | `2026-11-16 14:23:20` | `2026-11-16 06:23:20` | `-74.30` | `` | `1` |
| 146 | `2026-11-16 14:23:20` | `2026-11-16 06:23:20` | `-74.30` | `` | `1` |
| 147 | `2026-11-16 14:23:20` | `2026-11-16 06:23:20` | `-73.80` | `` | `1` |
| 148 | `2026-11-16 14:23:20` | `2026-11-16 06:23:20` | `-74.10` | `` | `1` |
| 149 | `2026-11-16 14:23:20` | `2026-11-16 06:23:20` | `-73.90` | `` | `1` |
| 150 | `2026-11-16 14:23:20` | `2026-11-16 06:23:20` | `-74.40` | `` | `1` |
| 151 | `2026-11-16 14:23:20` | `2026-11-16 06:23:20` | `-74.20` | `` | `1` |
| 152 | `2026-11-16 14:23:21` | `2026-11-16 06:23:21` | `-74.20` | `` | `1` |
| 153 | `2026-11-16 14:23:21` | `2026-11-16 06:23:21` | `-74.00` | `` | `1` |
| 154 | `2026-11-16 14:23:21` | `2026-11-16 06:23:21` | `-74.30` | `` | `1` |
| 155 | `2026-11-16 14:23:21` | `2026-11-16 06:23:21` | `-74.20` | `` | `1` |
| 156 | `2026-11-16 14:23:21` | `2026-11-16 06:23:21` | `-74.20` | `` | `1` |
| 157 | `2026-11-16 14:23:21` | `2026-11-16 06:23:21` | `-74.10` | `` | `1` |
| 158 | `2026-11-16 14:23:21` | `2026-11-16 06:23:21` | `-74.20` | `` | `1` |
| 159 | `2026-11-16 14:23:21` | `2026-11-16 06:23:21` | `-74.20` | `` | `1` |
| 160 | `2026-11-16 14:23:22` | `2026-11-16 06:23:22` | `-74.40` | `` | `1` |
| 161 | `2026-11-16 14:23:22` | `2026-11-16 06:23:22` | `-74.10` | `` | `1` |
| 162 | `2026-11-16 14:23:22` | `2026-11-16 06:23:22` | `-74.20` | `` | `1` |
| 163 | `2026-11-16 14:23:22` | `2026-11-16 06:23:22` | `-73.90` | `` | `1` |
| 164 | `2026-11-16 14:23:22` | `2026-11-16 06:23:22` | `-74.20` | `` | `1` |
| 165 | `2026-11-16 14:23:22` | `2026-11-16 06:23:22` | `-74.10` | `` | `1` |
| 166 | `2026-11-16 14:23:22` | `2026-11-16 06:23:22` | `-74.10` | `` | `1` |
| 167 | `2026-11-16 14:23:22` | `2026-11-16 06:23:22` | `-73.90` | `` | `1` |
| 168 | `2026-11-16 14:23:23` | `2026-11-16 06:23:23` | `-74.00` | `` | `1` |
| 169 | `2026-11-16 14:23:23` | `2026-11-16 06:23:23` | `-74.10` | `` | `1` |
| 170 | `2026-11-16 14:23:23` | `2026-11-16 06:23:23` | `-74.10` | `` | `1` |
| 171 | `2026-11-16 14:23:23` | `2026-11-16 06:23:23` | `-74.20` | `` | `1` |
| 172 | `2026-11-16 14:23:23` | `2026-11-16 06:23:23` | `-74.00` | `` | `1` |
| 173 | `2026-11-16 14:23:23` | `2026-11-16 06:23:23` | `-74.20` | `` | `1` |
| 174 | `2026-11-16 14:23:23` | `2026-11-16 06:23:23` | `-74.30` | `` | `1` |
| 175 | `2026-11-16 14:23:23` | `2026-11-16 06:23:23` | `-74.30` | `` | `1` |
| 176 | `2026-11-16 14:23:23` | `2026-11-16 06:23:23` | `-74.00` | `` | `1` |
| 177 | `2026-11-16 14:23:24` | `2026-11-16 06:23:24` | `-74.10` | `` | `1` |
| 178 | `2026-11-16 14:23:24` | `2026-11-16 06:23:24` | `-74.20` | `` | `1` |
| 179 | `2026-11-16 14:23:24` | `2026-11-16 06:23:24` | `-74.30` | `` | `1` |
| 180 | `2026-11-16 14:23:24` | `2026-11-16 06:23:24` | `-74.20` | `` | `1` |
| 181 | `2026-11-16 14:23:24` | `2026-11-16 06:23:24` | `-74.40` | `` | `1` |
| 182 | `2026-11-16 14:23:24` | `2026-11-16 06:23:24` | `-74.20` | `` | `1` |
| 183 | `2026-11-16 14:23:24` | `2026-11-16 06:23:24` | `-74.20` | `` | `1` |
| 184 | `2026-11-16 14:23:24` | `2026-11-16 06:23:24` | `-74.10` | `` | `1` |
| 185 | `2026-11-16 14:23:25` | `2026-11-16 06:23:25` | `-74.40` | `` | `1` |
| 186 | `2026-11-16 14:23:25` | `2026-11-16 06:23:25` | `-74.30` | `` | `1` |
| 187 | `2026-11-16 14:23:25` | `2026-11-16 06:23:25` | `-74.40` | `` | `1` |
| 188 | `2026-11-16 14:23:25` | `2026-11-16 06:23:25` | `-74.40` | `` | `1` |
| 189 | `2026-11-16 14:23:25` | `2026-11-16 06:23:25` | `-74.40` | `` | `1` |
| 190 | `2026-11-16 14:23:25` | `2026-11-16 06:23:25` | `-74.40` | `` | `1` |
| 191 | `2026-11-16 14:23:25` | `2026-11-16 06:23:25` | `-74.30` | `` | `1` |
| 192 | `2026-11-16 14:23:25` | `2026-11-16 06:23:25` | `-74.30` | `` | `1` |
| 193 | `2026-11-16 14:23:26` | `2026-11-16 06:23:26` | `-74.20` | `` | `1` |
| 194 | `2026-11-16 14:23:26` | `2026-11-16 06:23:26` | `-74.30` | `` | `1` |
| 195 | `2026-11-16 14:23:26` | `2026-11-16 06:23:26` | `-74.40` | `` | `1` |
| 196 | `2026-11-16 14:23:26` | `2026-11-16 06:23:26` | `-74.10` | `` | `1` |
| 197 | `2026-11-16 14:23:26` | `2026-11-16 06:23:26` | `-74.30` | `` | `1` |
| 198 | `2026-11-16 14:23:26` | `2026-11-16 06:23:26` | `-74.00` | `` | `1` |
| 199 | `2026-11-16 14:23:26` | `2026-11-16 06:23:26` | `-74.40` | `` | `1` |
| 200 | `2026-11-16 14:23:26` | `2026-11-16 06:23:26` | `-74.00` | `` | `1` |
| 201 | `2026-11-16 14:23:26` | `2026-11-16 06:23:26` | `-73.80` | `` | `1` |
| 202 | `2026-11-16 14:23:27` | `2026-11-16 06:23:27` | `-74.40` | `` | `1` |
| 203 | `2026-11-16 14:23:27` | `2026-11-16 06:23:27` | `-74.70` | `` | `1` |
| 204 | `2026-11-16 14:23:27` | `2026-11-16 06:23:27` | `-74.30` | `` | `1` |
| 205 | `2026-11-16 14:23:27` | `2026-11-16 06:23:27` | `-74.40` | `` | `1` |
| 206 | `2026-11-16 14:23:27` | `2026-11-16 06:23:27` | `-74.30` | `` | `1` |
| 207 | `2026-11-16 14:23:27` | `2026-11-16 06:23:27` | `-74.70` | `` | `1` |
| 208 | `2026-11-16 14:23:27` | `2026-11-16 06:23:27` | `-74.50` | `` | `1` |
| 209 | `2026-11-16 14:23:27` | `2026-11-16 06:23:27` | `-74.70` | `` | `1` |
| 210 | `2026-11-16 14:23:28` | `2026-11-16 06:23:28` | `-74.40` | `` | `1` |
| 211 | `2026-11-16 14:23:28` | `2026-11-16 06:23:28` | `-74.30` | `` | `1` |
| 212 | `2026-11-16 14:23:28` | `2026-11-16 06:23:28` | `-74.60` | `` | `1` |
| 213 | `2026-11-16 14:23:28` | `2026-11-16 06:23:28` | `-74.30` | `` | `1` |
| 214 | `2026-11-16 14:23:28` | `2026-11-16 06:23:28` | `-74.30` | `` | `1` |
| 215 | `2026-11-16 14:23:28` | `2026-11-16 06:23:28` | `-74.70` | `` | `1` |
| 216 | `2026-11-16 14:23:28` | `2026-11-16 06:23:28` | `-74.20` | `` | `1` |
| 217 | `2026-11-16 14:23:28` | `2026-11-16 06:23:28` | `-74.30` | `` | `1` |
| 218 | `2026-11-16 14:23:28` | `2026-11-16 06:23:28` | `-74.30` | `` | `1` |
| 219 | `2026-11-16 14:23:29` | `2026-11-16 06:23:29` | `-74.50` | `` | `1` |
| 220 | `2026-11-16 14:23:29` | `2026-11-16 06:23:29` | `-71.60` | `` | `1` |
| 221 | `2026-11-16 14:23:29` | `2026-11-16 06:23:29` | `-74.70` | `` | `1` |
| 222 | `2026-11-16 14:23:29` | `2026-11-16 06:23:29` | `-74.40` | `` | `1` |
| 223 | `2026-11-16 14:23:29` | `2026-11-16 06:23:29` | `-72.50` | `` | `1` |
| 224 | `2026-11-16 14:23:29` | `2026-11-16 06:23:29` | `-74.70` | `` | `1` |
| 225 | `2026-11-16 14:23:30` | `2026-11-16 06:23:30` | `-74.60` | `` | `1` |
| 226 | `2026-11-16 14:23:30` | `2026-11-16 06:23:30` | `-74.80` | `` | `1` |
| 227 | `2026-11-16 14:23:30` | `2026-11-16 06:23:30` | `-74.50` | `` | `1` |
| 228 | `2026-11-16 14:23:30` | `2026-11-16 06:23:30` | `-75.20` | `` | `1` |
| 229 | `2026-11-16 14:23:30` | `2026-11-16 06:23:30` | `-74.40` | `` | `1` |
| 230 | `2026-11-16 14:23:30` | `2026-11-16 06:23:30` | `-74.60` | `` | `1` |
| 231 | `2026-11-16 14:23:30` | `2026-11-16 06:23:30` | `-74.60` | `` | `1` |
| 232 | `2026-11-16 14:23:30` | `2026-11-16 06:23:30` | `-74.90` | `` | `1` |
| 233 | `2026-11-16 14:23:30` | `2026-11-16 06:23:30` | `-74.50` | `` | `1` |
| 234 | `2026-11-16 14:23:31` | `2026-11-16 06:23:31` | `-74.40` | `` | `1` |
| 235 | `2026-11-16 14:23:31` | `2026-11-16 06:23:31` | `-74.70` | `` | `1` |
| 236 | `2026-11-16 14:23:31` | `2026-11-16 06:23:31` | `-74.60` | `` | `1` |
| 237 | `2026-11-16 14:23:31` | `2026-11-16 06:23:31` | `-74.50` | `` | `1` |
| 238 | `2026-11-16 14:23:31` | `2026-11-16 06:23:31` | `-74.60` | `` | `1` |
| 239 | `2026-11-16 14:23:31` | `2026-11-16 06:23:31` | `-74.80` | `` | `1` |
| 240 | `2026-11-16 14:23:31` | `2026-11-16 06:23:31` | `-74.50` | `` | `1` |
| 241 | `2026-11-16 14:23:31` | `2026-11-16 06:23:31` | `-74.60` | `` | `1` |
| 242 | `2026-11-16 14:23:32` | `2026-11-16 06:23:32` | `-74.20` | `` | `1` |
| 243 | `2026-11-16 14:23:32` | `2026-11-16 06:23:32` | `-74.40` | `` | `1` |
| 244 | `2026-11-16 14:23:32` | `2026-11-16 06:23:32` | `-74.30` | `` | `1` |
| 245 | `2026-11-16 14:23:32` | `2026-11-16 06:23:32` | `-74.40` | `` | `1` |
| 246 | `2026-11-16 14:23:32` | `2026-11-16 06:23:32` | `-74.40` | `` | `1` |
| 247 | `2026-11-16 14:23:32` | `2026-11-16 06:23:32` | `-74.20` | `` | `1` |
| 248 | `2026-11-16 14:23:32` | `2026-11-16 06:23:32` | `-74.40` | `` | `1` |
| 249 | `2026-11-16 14:23:32` | `2026-11-16 06:23:32` | `-74.10` | `` | `1` |
| 250 | `2026-11-16 14:23:32` | `2026-11-16 06:23:32` | `-74.30` | `` | `1` |
| 251 | `2026-11-16 14:23:33` | `2026-11-16 06:23:33` | `-74.40` | `` | `1` |
| 252 | `2026-11-16 14:23:33` | `2026-11-16 06:23:33` | `-74.40` | `` | `1` |
| 253 | `2026-11-16 14:23:33` | `2026-11-16 06:23:33` | `-74.50` | `` | `1` |
| 254 | `2026-11-16 14:23:33` | `2026-11-16 06:23:33` | `-74.40` | `` | `1` |
| 255 | `2026-11-16 14:23:33` | `2026-11-16 06:23:33` | `-74.50` | `` | `1` |
| 256 | `2026-11-16 14:23:33` | `2026-11-16 06:23:33` | `-74.40` | `` | `1` |
| 257 | `2026-11-16 14:23:33` | `2026-11-16 06:23:33` | `-74.30` | `` | `1` |
| 258 | `2026-11-16 14:23:33` | `2026-11-16 06:23:33` | `-74.40` | `` | `1` |
| 259 | `2026-11-16 14:23:34` | `2026-11-16 06:23:34` | `-74.50` | `` | `1` |
| 260 | `2026-11-16 14:23:34` | `2026-11-16 06:23:34` | `-74.70` | `` | `1` |
| 261 | `2026-11-16 14:23:34` | `2026-11-16 06:23:34` | `-74.50` | `` | `1` |
| 262 | `2026-11-16 14:23:34` | `2026-11-16 06:23:34` | `-74.50` | `` | `1` |
| 263 | `2026-11-16 14:23:34` | `2026-11-16 06:23:34` | `-74.70` | `` | `1` |
| 264 | `2026-11-16 14:23:34` | `2026-11-16 06:23:34` | `-74.40` | `` | `1` |
| 265 | `2026-11-16 14:23:34` | `2026-11-16 06:23:34` | `-74.60` | `` | `1` |
| 266 | `2026-11-16 14:23:34` | `2026-11-16 06:23:34` | `-74.30` | `` | `1` |
| 267 | `2026-11-16 14:23:35` | `2026-11-16 06:23:35` | `-74.80` | `` | `1` |
| 268 | `2026-11-16 14:23:35` | `2026-11-16 06:23:35` | `-74.20` | `` | `1` |
| 269 | `2026-11-16 14:23:35` | `2026-11-16 06:23:35` | `-75.20` | `` | `1` |
| 270 | `2026-11-16 14:23:35` | `2026-11-16 06:23:35` | `-74.30` | `` | `1` |
| 271 | `2026-11-16 14:23:35` | `2026-11-16 06:23:35` | `-75.40` | `` | `1` |
| 272 | `2026-11-16 14:23:35` | `2026-11-16 06:23:35` | `-74.40` | `` | `1` |
| 273 | `2026-11-16 14:23:35` | `2026-11-16 06:23:35` | `-75.90` | `` | `1` |
| 274 | `2026-11-16 14:23:35` | `2026-11-16 06:23:35` | `-75.80` | `` | `1` |
| 275 | `2026-11-16 14:23:35` | `2026-11-16 06:23:35` | `-75.90` | `` | `1` |
| 276 | `2026-11-16 14:23:36` | `2026-11-16 06:23:36` | `-71.40` | `` | `1` |
| 277 | `2026-11-16 14:23:36` | `2026-11-16 06:23:36` | `-73.30` | `` | `1` |
| 278 | `2026-11-16 14:23:36` | `2026-11-16 06:23:36` | `-72.50` | `` | `1` |
| 279 | `2026-11-16 14:23:36` | `2026-11-16 06:23:36` | `-72.40` | `` | `1` |
| 280 | `2026-11-16 14:23:36` | `2026-11-16 06:23:36` | `-74.90` | `` | `1` |
| 281 | `2026-11-16 14:23:36` | `2026-11-16 06:23:36` | `-72.10` | `` | `1` |

</details>

<details>
<summary><b>F2.0</b> [FINAL_KALIBRASI] — 2.00 m — Posisi atas part menghadap ke atas | 14:27:48–14:28:20 WITA | N = 259 | tmean = -74.00 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:27:48` | `2026-11-16 06:27:48` | `-73.70` | `` | `1` |
| 2 | `2026-11-16 14:27:48` | `2026-11-16 06:27:48` | `-73.80` | `` | `1` |
| 3 | `2026-11-16 14:27:48` | `2026-11-16 06:27:48` | `-73.80` | `` | `1` |
| 4 | `2026-11-16 14:27:48` | `2026-11-16 06:27:48` | `-73.80` | `` | `1` |
| 5 | `2026-11-16 14:27:48` | `2026-11-16 06:27:48` | `-74.20` | `` | `1` |
| 6 | `2026-11-16 14:27:48` | `2026-11-16 06:27:48` | `-73.80` | `` | `1` |
| 7 | `2026-11-16 14:27:48` | `2026-11-16 06:27:48` | `-73.70` | `` | `1` |
| 8 | `2026-11-16 14:27:48` | `2026-11-16 06:27:48` | `-73.80` | `` | `1` |
| 9 | `2026-11-16 14:27:49` | `2026-11-16 06:27:49` | `-72.00` | `` | `1` |
| 10 | `2026-11-16 14:27:49` | `2026-11-16 06:27:49` | `-74.90` | `` | `1` |
| 11 | `2026-11-16 14:27:49` | `2026-11-16 06:27:49` | `-73.90` | `` | `1` |
| 12 | `2026-11-16 14:27:49` | `2026-11-16 06:27:49` | `-74.00` | `` | `1` |
| 13 | `2026-11-16 14:27:49` | `2026-11-16 06:27:49` | `-72.00` | `` | `1` |
| 14 | `2026-11-16 14:27:49` | `2026-11-16 06:27:49` | `-70.50` | `` | `1` |
| 15 | `2026-11-16 14:27:49` | `2026-11-16 06:27:49` | `-72.40` | `` | `1` |
| 16 | `2026-11-16 14:27:49` | `2026-11-16 06:27:49` | `-71.70` | `` | `1` |
| 17 | `2026-11-16 14:27:50` | `2026-11-16 06:27:50` | `-71.60` | `` | `1` |
| 18 | `2026-11-16 14:27:50` | `2026-11-16 06:27:50` | `-71.50` | `` | `1` |
| 19 | `2026-11-16 14:27:50` | `2026-11-16 06:27:50` | `-70.20` | `` | `1` |
| 20 | `2026-11-16 14:27:50` | `2026-11-16 06:27:50` | `-72.60` | `` | `1` |
| 21 | `2026-11-16 14:27:50` | `2026-11-16 06:27:50` | `-74.90` | `` | `1` |
| 22 | `2026-11-16 14:27:50` | `2026-11-16 06:27:50` | `-73.90` | `` | `1` |
| 23 | `2026-11-16 14:27:50` | `2026-11-16 06:27:50` | `-69.70` | `` | `1` |
| 24 | `2026-11-16 14:27:51` | `2026-11-16 06:27:51` | `-72.70` | `` | `1` |
| 25 | `2026-11-16 14:27:51` | `2026-11-16 06:27:51` | `-73.10` | `` | `1` |
| 26 | `2026-11-16 14:27:51` | `2026-11-16 06:27:51` | `-72.80` | `` | `1` |
| 27 | `2026-11-16 14:27:51` | `2026-11-16 06:27:51` | `-73.90` | `` | `1` |
| 28 | `2026-11-16 14:27:51` | `2026-11-16 06:27:51` | `-72.60` | `` | `1` |
| 29 | `2026-11-16 14:27:51` | `2026-11-16 06:27:51` | `-73.20` | `` | `1` |
| 30 | `2026-11-16 14:27:51` | `2026-11-16 06:27:51` | `-73.10` | `` | `1` |
| 31 | `2026-11-16 14:27:51` | `2026-11-16 06:27:51` | `-74.10` | `` | `1` |
| 32 | `2026-11-16 14:27:51` | `2026-11-16 06:27:51` | `-72.50` | `` | `1` |
| 33 | `2026-11-16 14:27:52` | `2026-11-16 06:27:52` | `-73.40` | `` | `1` |
| 34 | `2026-11-16 14:27:52` | `2026-11-16 06:27:52` | `-72.40` | `` | `1` |
| 35 | `2026-11-16 14:27:52` | `2026-11-16 06:27:52` | `-73.30` | `` | `1` |
| 36 | `2026-11-16 14:27:52` | `2026-11-16 06:27:52` | `-72.20` | `` | `1` |
| 37 | `2026-11-16 14:27:52` | `2026-11-16 06:27:52` | `-72.70` | `` | `1` |
| 38 | `2026-11-16 14:27:52` | `2026-11-16 06:27:52` | `-71.00` | `` | `1` |
| 39 | `2026-11-16 14:27:52` | `2026-11-16 06:27:52` | `-73.40` | `` | `1` |
| 40 | `2026-11-16 14:27:53` | `2026-11-16 06:27:53` | `-76.70` | `` | `1` |
| 41 | `2026-11-16 14:27:53` | `2026-11-16 06:27:53` | `-77.10` | `` | `1` |
| 42 | `2026-11-16 14:27:53` | `2026-11-16 06:27:53` | `-76.20` | `` | `1` |
| 43 | `2026-11-16 14:27:53` | `2026-11-16 06:27:53` | `-76.00` | `` | `1` |
| 44 | `2026-11-16 14:27:53` | `2026-11-16 06:27:53` | `-76.60` | `` | `1` |
| 45 | `2026-11-16 14:27:53` | `2026-11-16 06:27:53` | `-76.60` | `` | `1` |
| 46 | `2026-11-16 14:27:53` | `2026-11-16 06:27:53` | `-76.30` | `` | `1` |
| 47 | `2026-11-16 14:27:53` | `2026-11-16 06:27:53` | `-76.40` | `` | `1` |
| 48 | `2026-11-16 14:27:54` | `2026-11-16 06:27:54` | `-75.00` | `` | `1` |
| 49 | `2026-11-16 14:27:54` | `2026-11-16 06:27:54` | `-69.40` | `` | `1` |
| 50 | `2026-11-16 14:27:54` | `2026-11-16 06:27:54` | `-71.10` | `` | `1` |
| 51 | `2026-11-16 14:27:54` | `2026-11-16 06:27:54` | `-75.30` | `` | `1` |
| 52 | `2026-11-16 14:27:54` | `2026-11-16 06:27:54` | `-74.60` | `` | `1` |
| 53 | `2026-11-16 14:27:54` | `2026-11-16 06:27:54` | `-75.60` | `` | `1` |
| 54 | `2026-11-16 14:27:54` | `2026-11-16 06:27:54` | `-74.80` | `` | `1` |
| 55 | `2026-11-16 14:27:55` | `2026-11-16 06:27:55` | `-74.70` | `` | `1` |
| 56 | `2026-11-16 14:27:55` | `2026-11-16 06:27:55` | `-74.80` | `` | `1` |
| 57 | `2026-11-16 14:27:55` | `2026-11-16 06:27:55` | `-74.70` | `` | `1` |
| 58 | `2026-11-16 14:27:55` | `2026-11-16 06:27:55` | `-74.60` | `` | `1` |
| 59 | `2026-11-16 14:27:55` | `2026-11-16 06:27:55` | `-75.20` | `` | `1` |
| 60 | `2026-11-16 14:27:55` | `2026-11-16 06:27:55` | `-75.10` | `` | `1` |
| 61 | `2026-11-16 14:27:55` | `2026-11-16 06:27:55` | `-74.60` | `` | `1` |
| 62 | `2026-11-16 14:27:55` | `2026-11-16 06:27:55` | `-74.60` | `` | `1` |
| 63 | `2026-11-16 14:27:55` | `2026-11-16 06:27:55` | `-74.70` | `` | `1` |
| 64 | `2026-11-16 14:27:56` | `2026-11-16 06:27:56` | `-74.50` | `` | `1` |
| 65 | `2026-11-16 14:27:56` | `2026-11-16 06:27:56` | `-74.50` | `` | `1` |
| 66 | `2026-11-16 14:27:56` | `2026-11-16 06:27:56` | `-74.90` | `` | `1` |
| 67 | `2026-11-16 14:27:56` | `2026-11-16 06:27:56` | `-74.80` | `` | `1` |
| 68 | `2026-11-16 14:27:56` | `2026-11-16 06:27:56` | `-74.70` | `` | `1` |
| 69 | `2026-11-16 14:27:56` | `2026-11-16 06:27:56` | `-74.60` | `` | `1` |
| 70 | `2026-11-16 14:27:56` | `2026-11-16 06:27:56` | `-74.50` | `` | `1` |
| 71 | `2026-11-16 14:27:57` | `2026-11-16 06:27:57` | `-75.50` | `` | `1` |
| 72 | `2026-11-16 14:27:57` | `2026-11-16 06:27:57` | `-75.40` | `` | `1` |
| 73 | `2026-11-16 14:27:57` | `2026-11-16 06:27:57` | `-75.20` | `` | `1` |
| 74 | `2026-11-16 14:27:57` | `2026-11-16 06:27:57` | `-75.70` | `` | `1` |
| 75 | `2026-11-16 14:27:57` | `2026-11-16 06:27:57` | `-75.20` | `` | `1` |
| 76 | `2026-11-16 14:27:58` | `2026-11-16 06:27:58` | `-75.50` | `` | `1` |
| 77 | `2026-11-16 14:27:58` | `2026-11-16 06:27:58` | `-76.00` | `` | `1` |
| 78 | `2026-11-16 14:27:58` | `2026-11-16 06:27:58` | `-75.60` | `` | `1` |
| 79 | `2026-11-16 14:27:58` | `2026-11-16 06:27:58` | `-76.30` | `` | `1` |
| 80 | `2026-11-16 14:27:58` | `2026-11-16 06:27:58` | `-75.80` | `` | `1` |
| 81 | `2026-11-16 14:27:58` | `2026-11-16 06:27:58` | `-74.70` | `` | `1` |
| 82 | `2026-11-16 14:27:58` | `2026-11-16 06:27:58` | `-75.30` | `` | `1` |
| 83 | `2026-11-16 14:27:58` | `2026-11-16 06:27:58` | `-73.90` | `` | `1` |
| 84 | `2026-11-16 14:27:59` | `2026-11-16 06:27:59` | `-76.30` | `` | `1` |
| 85 | `2026-11-16 14:27:59` | `2026-11-16 06:27:59` | `-76.00` | `` | `1` |
| 86 | `2026-11-16 14:27:59` | `2026-11-16 06:27:59` | `-74.00` | `` | `1` |
| 87 | `2026-11-16 14:27:59` | `2026-11-16 06:27:59` | `-76.20` | `` | `1` |
| 88 | `2026-11-16 14:27:59` | `2026-11-16 06:27:59` | `-76.30` | `` | `1` |
| 89 | `2026-11-16 14:27:59` | `2026-11-16 06:27:59` | `-76.80` | `` | `1` |
| 90 | `2026-11-16 14:27:59` | `2026-11-16 06:27:59` | `-75.80` | `` | `1` |
| 91 | `2026-11-16 14:27:59` | `2026-11-16 06:27:59` | `-75.00` | `` | `1` |
| 92 | `2026-11-16 14:28:00` | `2026-11-16 06:28:00` | `-75.30` | `` | `1` |
| 93 | `2026-11-16 14:28:00` | `2026-11-16 06:28:00` | `-75.20` | `` | `1` |
| 94 | `2026-11-16 14:28:00` | `2026-11-16 06:28:00` | `-76.40` | `` | `1` |
| 95 | `2026-11-16 14:28:00` | `2026-11-16 06:28:00` | `-75.50` | `` | `1` |
| 96 | `2026-11-16 14:28:00` | `2026-11-16 06:28:00` | `-75.10` | `` | `1` |
| 97 | `2026-11-16 14:28:00` | `2026-11-16 06:28:00` | `-75.30` | `` | `1` |
| 98 | `2026-11-16 14:28:00` | `2026-11-16 06:28:00` | `-75.30` | `` | `1` |
| 99 | `2026-11-16 14:28:00` | `2026-11-16 06:28:00` | `-75.30` | `` | `1` |
| 100 | `2026-11-16 14:28:01` | `2026-11-16 06:28:01` | `-75.50` | `` | `1` |
| 101 | `2026-11-16 14:28:01` | `2026-11-16 06:28:01` | `-75.40` | `` | `1` |
| 102 | `2026-11-16 14:28:01` | `2026-11-16 06:28:01` | `-75.50` | `` | `1` |
| 103 | `2026-11-16 14:28:01` | `2026-11-16 06:28:01` | `-75.50` | `` | `1` |
| 104 | `2026-11-16 14:28:01` | `2026-11-16 06:28:01` | `-75.40` | `` | `1` |
| 105 | `2026-11-16 14:28:01` | `2026-11-16 06:28:01` | `-75.50` | `` | `1` |
| 106 | `2026-11-16 14:28:01` | `2026-11-16 06:28:01` | `-75.40` | `` | `1` |
| 107 | `2026-11-16 14:28:01` | `2026-11-16 06:28:01` | `-75.50` | `` | `1` |
| 108 | `2026-11-16 14:28:02` | `2026-11-16 06:28:02` | `-75.30` | `` | `1` |
| 109 | `2026-11-16 14:28:02` | `2026-11-16 06:28:02` | `-75.20` | `` | `1` |
| 110 | `2026-11-16 14:28:02` | `2026-11-16 06:28:02` | `-75.30` | `` | `1` |
| 111 | `2026-11-16 14:28:02` | `2026-11-16 06:28:02` | `-75.20` | `` | `1` |
| 112 | `2026-11-16 14:28:02` | `2026-11-16 06:28:02` | `-75.50` | `` | `1` |
| 113 | `2026-11-16 14:28:02` | `2026-11-16 06:28:02` | `-75.10` | `` | `1` |
| 114 | `2026-11-16 14:28:02` | `2026-11-16 06:28:02` | `-75.30` | `` | `1` |
| 115 | `2026-11-16 14:28:02` | `2026-11-16 06:28:02` | `-75.50` | `` | `1` |
| 116 | `2026-11-16 14:28:02` | `2026-11-16 06:28:02` | `-75.30` | `` | `1` |
| 117 | `2026-11-16 14:28:03` | `2026-11-16 06:28:03` | `-75.70` | `` | `1` |
| 118 | `2026-11-16 14:28:03` | `2026-11-16 06:28:03` | `-75.00` | `` | `1` |
| 119 | `2026-11-16 14:28:03` | `2026-11-16 06:28:03` | `-75.20` | `` | `1` |
| 120 | `2026-11-16 14:28:03` | `2026-11-16 06:28:03` | `-75.30` | `` | `1` |
| 121 | `2026-11-16 14:28:03` | `2026-11-16 06:28:03` | `-75.40` | `` | `1` |
| 122 | `2026-11-16 14:28:03` | `2026-11-16 06:28:03` | `-75.50` | `` | `1` |
| 123 | `2026-11-16 14:28:03` | `2026-11-16 06:28:03` | `-75.50` | `` | `1` |
| 124 | `2026-11-16 14:28:03` | `2026-11-16 06:28:03` | `-75.70` | `` | `1` |
| 125 | `2026-11-16 14:28:04` | `2026-11-16 06:28:04` | `-75.40` | `` | `1` |
| 126 | `2026-11-16 14:28:04` | `2026-11-16 06:28:04` | `-75.60` | `` | `1` |
| 127 | `2026-11-16 14:28:04` | `2026-11-16 06:28:04` | `-75.30` | `` | `1` |
| 128 | `2026-11-16 14:28:04` | `2026-11-16 06:28:04` | `-75.90` | `` | `1` |
| 129 | `2026-11-16 14:28:04` | `2026-11-16 06:28:04` | `-75.70` | `` | `1` |
| 130 | `2026-11-16 14:28:04` | `2026-11-16 06:28:04` | `-75.90` | `` | `1` |
| 131 | `2026-11-16 14:28:04` | `2026-11-16 06:28:04` | `-75.40` | `` | `1` |
| 132 | `2026-11-16 14:28:04` | `2026-11-16 06:28:04` | `-75.50` | `` | `1` |
| 133 | `2026-11-16 14:28:04` | `2026-11-16 06:28:04` | `-75.70` | `` | `1` |
| 134 | `2026-11-16 14:28:05` | `2026-11-16 06:28:05` | `-75.40` | `` | `1` |
| 135 | `2026-11-16 14:28:05` | `2026-11-16 06:28:05` | `-75.40` | `` | `1` |
| 136 | `2026-11-16 14:28:05` | `2026-11-16 06:28:05` | `-70.50` | `` | `1` |
| 137 | `2026-11-16 14:28:05` | `2026-11-16 06:28:05` | `-75.10` | `` | `1` |
| 138 | `2026-11-16 14:28:05` | `2026-11-16 06:28:05` | `-70.80` | `` | `1` |
| 139 | `2026-11-16 14:28:05` | `2026-11-16 06:28:05` | `-75.10` | `` | `1` |
| 140 | `2026-11-16 14:28:05` | `2026-11-16 06:28:05` | `-75.70` | `` | `1` |
| 141 | `2026-11-16 14:28:06` | `2026-11-16 06:28:06` | `-74.20` | `` | `1` |
| 142 | `2026-11-16 14:28:06` | `2026-11-16 06:28:06` | `-72.10` | `` | `1` |
| 143 | `2026-11-16 14:28:06` | `2026-11-16 06:28:06` | `-72.30` | `` | `1` |
| 144 | `2026-11-16 14:28:06` | `2026-11-16 06:28:06` | `-72.20` | `` | `1` |
| 145 | `2026-11-16 14:28:06` | `2026-11-16 06:28:06` | `-72.20` | `` | `1` |
| 146 | `2026-11-16 14:28:06` | `2026-11-16 06:28:06` | `-72.60` | `` | `1` |
| 147 | `2026-11-16 14:28:06` | `2026-11-16 06:28:06` | `-72.90` | `` | `1` |
| 148 | `2026-11-16 14:28:06` | `2026-11-16 06:28:06` | `-72.00` | `` | `1` |
| 149 | `2026-11-16 14:28:06` | `2026-11-16 06:28:06` | `-72.70` | `` | `1` |
| 150 | `2026-11-16 14:28:07` | `2026-11-16 06:28:07` | `-72.10` | `` | `1` |
| 151 | `2026-11-16 14:28:07` | `2026-11-16 06:28:07` | `-72.20` | `` | `1` |
| 152 | `2026-11-16 14:28:07` | `2026-11-16 06:28:07` | `-72.30` | `` | `1` |
| 153 | `2026-11-16 14:28:07` | `2026-11-16 06:28:07` | `-72.30` | `` | `1` |
| 154 | `2026-11-16 14:28:07` | `2026-11-16 06:28:07` | `-72.00` | `` | `1` |
| 155 | `2026-11-16 14:28:07` | `2026-11-16 06:28:07` | `-72.30` | `` | `1` |
| 156 | `2026-11-16 14:28:07` | `2026-11-16 06:28:07` | `-72.30` | `` | `1` |
| 157 | `2026-11-16 14:28:07` | `2026-11-16 06:28:07` | `-72.50` | `` | `1` |
| 158 | `2026-11-16 14:28:08` | `2026-11-16 06:28:08` | `-69.80` | `` | `1` |
| 159 | `2026-11-16 14:28:08` | `2026-11-16 06:28:08` | `-72.40` | `` | `1` |
| 160 | `2026-11-16 14:28:08` | `2026-11-16 06:28:08` | `-71.20` | `` | `1` |
| 161 | `2026-11-16 14:28:08` | `2026-11-16 06:28:08` | `-71.20` | `` | `1` |
| 162 | `2026-11-16 14:28:08` | `2026-11-16 06:28:08` | `-70.10` | `` | `1` |
| 163 | `2026-11-16 14:28:08` | `2026-11-16 06:28:08` | `-74.60` | `` | `1` |
| 164 | `2026-11-16 14:28:08` | `2026-11-16 06:28:08` | `-73.50` | `` | `1` |
| 165 | `2026-11-16 14:28:09` | `2026-11-16 06:28:09` | `-72.60` | `` | `1` |
| 166 | `2026-11-16 14:28:09` | `2026-11-16 06:28:09` | `-69.80` | `` | `1` |
| 167 | `2026-11-16 14:28:09` | `2026-11-16 06:28:09` | `-72.80` | `` | `1` |
| 168 | `2026-11-16 14:28:09` | `2026-11-16 06:28:09` | `-72.50` | `` | `1` |
| 169 | `2026-11-16 14:28:09` | `2026-11-16 06:28:09` | `-72.80` | `` | `1` |
| 170 | `2026-11-16 14:28:09` | `2026-11-16 06:28:09` | `-73.00` | `` | `1` |
| 171 | `2026-11-16 14:28:09` | `2026-11-16 06:28:09` | `-72.40` | `` | `1` |
| 172 | `2026-11-16 14:28:09` | `2026-11-16 06:28:09` | `-72.90` | `` | `1` |
| 173 | `2026-11-16 14:28:09` | `2026-11-16 06:28:09` | `-72.80` | `` | `1` |
| 174 | `2026-11-16 14:28:10` | `2026-11-16 06:28:10` | `-73.10` | `` | `1` |
| 175 | `2026-11-16 14:28:10` | `2026-11-16 06:28:10` | `-72.80` | `` | `1` |
| 176 | `2026-11-16 14:28:10` | `2026-11-16 06:28:10` | `-72.70` | `` | `1` |
| 177 | `2026-11-16 14:28:10` | `2026-11-16 06:28:10` | `-73.10` | `` | `1` |
| 178 | `2026-11-16 14:28:10` | `2026-11-16 06:28:10` | `-69.70` | `` | `1` |
| 179 | `2026-11-16 14:28:10` | `2026-11-16 06:28:10` | `-72.70` | `` | `1` |
| 180 | `2026-11-16 14:28:10` | `2026-11-16 06:28:10` | `-72.90` | `` | `1` |
| 181 | `2026-11-16 14:28:10` | `2026-11-16 06:28:10` | `-72.80` | `` | `1` |
| 182 | `2026-11-16 14:28:11` | `2026-11-16 06:28:11` | `-73.40` | `` | `1` |
| 183 | `2026-11-16 14:28:11` | `2026-11-16 06:28:11` | `-73.20` | `` | `1` |
| 184 | `2026-11-16 14:28:11` | `2026-11-16 06:28:11` | `-74.00` | `` | `1` |
| 185 | `2026-11-16 14:28:11` | `2026-11-16 06:28:11` | `-74.00` | `` | `1` |
| 186 | `2026-11-16 14:28:11` | `2026-11-16 06:28:11` | `-73.30` | `` | `1` |
| 187 | `2026-11-16 14:28:11` | `2026-11-16 06:28:11` | `-73.20` | `` | `1` |
| 188 | `2026-11-16 14:28:11` | `2026-11-16 06:28:11` | `-73.30` | `` | `1` |
| 189 | `2026-11-16 14:28:11` | `2026-11-16 06:28:11` | `-70.80` | `` | `1` |
| 190 | `2026-11-16 14:28:12` | `2026-11-16 06:28:12` | `-73.30` | `` | `1` |
| 191 | `2026-11-16 14:28:12` | `2026-11-16 06:28:12` | `-73.30` | `` | `1` |
| 192 | `2026-11-16 14:28:12` | `2026-11-16 06:28:12` | `-73.50` | `` | `1` |
| 193 | `2026-11-16 14:28:12` | `2026-11-16 06:28:12` | `-73.50` | `` | `1` |
| 194 | `2026-11-16 14:28:12` | `2026-11-16 06:28:12` | `-73.50` | `` | `1` |
| 195 | `2026-11-16 14:28:12` | `2026-11-16 06:28:12` | `-73.50` | `` | `1` |
| 196 | `2026-11-16 14:28:12` | `2026-11-16 06:28:12` | `-73.60` | `` | `1` |
| 197 | `2026-11-16 14:28:12` | `2026-11-16 06:28:12` | `-73.30` | `` | `1` |
| 198 | `2026-11-16 14:28:13` | `2026-11-16 06:28:13` | `-71.60` | `` | `1` |
| 199 | `2026-11-16 14:28:13` | `2026-11-16 06:28:13` | `-72.40` | `` | `1` |
| 200 | `2026-11-16 14:28:13` | `2026-11-16 06:28:13` | `-69.90` | `` | `1` |
| 201 | `2026-11-16 14:28:13` | `2026-11-16 06:28:13` | `-71.30` | `` | `1` |
| 202 | `2026-11-16 14:28:13` | `2026-11-16 06:28:13` | `-74.60` | `` | `1` |
| 203 | `2026-11-16 14:28:13` | `2026-11-16 06:28:13` | `-74.70` | `` | `1` |
| 204 | `2026-11-16 14:28:13` | `2026-11-16 06:28:13` | `-75.20` | `` | `1` |
| 205 | `2026-11-16 14:28:13` | `2026-11-16 06:28:13` | `-70.20` | `` | `1` |
| 206 | `2026-11-16 14:28:14` | `2026-11-16 06:28:14` | `-74.40` | `` | `1` |
| 207 | `2026-11-16 14:28:14` | `2026-11-16 06:28:14` | `-70.10` | `` | `1` |
| 208 | `2026-11-16 14:28:14` | `2026-11-16 06:28:14` | `-74.00` | `` | `1` |
| 209 | `2026-11-16 14:28:14` | `2026-11-16 06:28:14` | `-74.10` | `` | `1` |
| 210 | `2026-11-16 14:28:14` | `2026-11-16 06:28:14` | `-72.80` | `` | `1` |
| 211 | `2026-11-16 14:28:14` | `2026-11-16 06:28:14` | `-74.00` | `` | `1` |
| 212 | `2026-11-16 14:28:14` | `2026-11-16 06:28:14` | `-71.80` | `` | `1` |
| 213 | `2026-11-16 14:28:15` | `2026-11-16 06:28:15` | `-69.70` | `` | `1` |
| 214 | `2026-11-16 14:28:15` | `2026-11-16 06:28:15` | `-72.10` | `` | `1` |
| 215 | `2026-11-16 14:28:15` | `2026-11-16 06:28:15` | `-71.70` | `` | `1` |
| 216 | `2026-11-16 14:28:15` | `2026-11-16 06:28:15` | `-70.10` | `` | `1` |
| 217 | `2026-11-16 14:28:15` | `2026-11-16 06:28:15` | `-70.00` | `` | `1` |
| 218 | `2026-11-16 14:28:15` | `2026-11-16 06:28:15` | `-73.80` | `` | `1` |
| 219 | `2026-11-16 14:28:15` | `2026-11-16 06:28:15` | `-70.20` | `` | `1` |
| 220 | `2026-11-16 14:28:15` | `2026-11-16 06:28:15` | `-72.50` | `` | `1` |
| 221 | `2026-11-16 14:28:16` | `2026-11-16 06:28:16` | `-72.60` | `` | `1` |
| 222 | `2026-11-16 14:28:16` | `2026-11-16 06:28:16` | `-73.00` | `` | `1` |
| 223 | `2026-11-16 14:28:16` | `2026-11-16 06:28:16` | `-72.20` | `` | `1` |
| 224 | `2026-11-16 14:28:16` | `2026-11-16 06:28:16` | `-72.40` | `` | `1` |
| 225 | `2026-11-16 14:28:16` | `2026-11-16 06:28:16` | `-73.40` | `` | `1` |
| 226 | `2026-11-16 14:28:16` | `2026-11-16 06:28:16` | `-73.20` | `` | `1` |
| 227 | `2026-11-16 14:28:16` | `2026-11-16 06:28:16` | `-73.10` | `` | `1` |
| 228 | `2026-11-16 14:28:16` | `2026-11-16 06:28:16` | `-72.40` | `` | `1` |
| 229 | `2026-11-16 14:28:17` | `2026-11-16 06:28:17` | `-71.50` | `` | `1` |
| 230 | `2026-11-16 14:28:17` | `2026-11-16 06:28:17` | `-72.70` | `` | `1` |
| 231 | `2026-11-16 14:28:17` | `2026-11-16 06:28:17` | `-73.00` | `` | `1` |
| 232 | `2026-11-16 14:28:17` | `2026-11-16 06:28:17` | `-71.80` | `` | `1` |
| 233 | `2026-11-16 14:28:17` | `2026-11-16 06:28:17` | `-72.80` | `` | `1` |
| 234 | `2026-11-16 14:28:17` | `2026-11-16 06:28:17` | `-72.10` | `` | `1` |
| 235 | `2026-11-16 14:28:17` | `2026-11-16 06:28:17` | `-72.60` | `` | `1` |
| 236 | `2026-11-16 14:28:18` | `2026-11-16 06:28:18` | `-70.50` | `` | `1` |
| 237 | `2026-11-16 14:28:18` | `2026-11-16 06:28:18` | `-72.50` | `` | `1` |
| 238 | `2026-11-16 14:28:18` | `2026-11-16 06:28:18` | `-71.50` | `` | `1` |
| 239 | `2026-11-16 14:28:18` | `2026-11-16 06:28:18` | `-74.40` | `` | `1` |
| 240 | `2026-11-16 14:28:18` | `2026-11-16 06:28:18` | `-76.00` | `` | `1` |
| 241 | `2026-11-16 14:28:18` | `2026-11-16 06:28:18` | `-73.60` | `` | `1` |
| 242 | `2026-11-16 14:28:18` | `2026-11-16 06:28:18` | `-75.90` | `` | `1` |
| 243 | `2026-11-16 14:28:19` | `2026-11-16 06:28:19` | `-75.40` | `` | `1` |
| 244 | `2026-11-16 14:28:19` | `2026-11-16 06:28:19` | `-74.70` | `` | `1` |
| 245 | `2026-11-16 14:28:19` | `2026-11-16 06:28:19` | `-74.50` | `` | `1` |
| 246 | `2026-11-16 14:28:19` | `2026-11-16 06:28:19` | `-74.70` | `` | `1` |
| 247 | `2026-11-16 14:28:19` | `2026-11-16 06:28:19` | `-75.00` | `` | `1` |
| 248 | `2026-11-16 14:28:19` | `2026-11-16 06:28:19` | `-75.80` | `` | `1` |
| 249 | `2026-11-16 14:28:19` | `2026-11-16 06:28:19` | `-74.10` | `` | `1` |
| 250 | `2026-11-16 14:28:19` | `2026-11-16 06:28:19` | `-74.20` | `` | `1` |
| 251 | `2026-11-16 14:28:19` | `2026-11-16 06:28:19` | `-74.30` | `` | `1` |
| 252 | `2026-11-16 14:28:20` | `2026-11-16 06:28:20` | `-75.00` | `` | `1` |
| 253 | `2026-11-16 14:28:20` | `2026-11-16 06:28:20` | `-75.70` | `` | `1` |
| 254 | `2026-11-16 14:28:20` | `2026-11-16 06:28:20` | `-75.40` | `` | `1` |
| 255 | `2026-11-16 14:28:20` | `2026-11-16 06:28:20` | `-75.40` | `` | `1` |
| 256 | `2026-11-16 14:28:20` | `2026-11-16 06:28:20` | `-75.80` | `` | `1` |
| 257 | `2026-11-16 14:28:20` | `2026-11-16 06:28:20` | `-76.10` | `` | `1` |
| 258 | `2026-11-16 14:28:20` | `2026-11-16 06:28:20` | `-76.10` | `` | `1` |
| 259 | `2026-11-16 14:28:20` | `2026-11-16 06:28:20` | `-75.30` | `` | `1` |

</details>

<details>
<summary><b>F3.0</b> [FINAL_KALIBRASI] — 3.00 m — Posisi atas part menghadap ke atas | 14:30:58–14:31:30 WITA | N = 273 | tmean = -74.90 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:30:58` | `2026-11-16 06:30:58` | `-74.70` | `` | `1` |
| 2 | `2026-11-16 14:30:58` | `2026-11-16 06:30:58` | `-73.70` | `` | `1` |
| 3 | `2026-11-16 14:30:58` | `2026-11-16 06:30:58` | `-74.60` | `` | `1` |
| 4 | `2026-11-16 14:30:58` | `2026-11-16 06:30:58` | `-75.20` | `` | `1` |
| 5 | `2026-11-16 14:30:58` | `2026-11-16 06:30:58` | `-75.20` | `` | `1` |
| 6 | `2026-11-16 14:30:58` | `2026-11-16 06:30:58` | `-74.70` | `` | `1` |
| 7 | `2026-11-16 14:30:58` | `2026-11-16 06:30:58` | `-75.10` | `` | `1` |
| 8 | `2026-11-16 14:30:59` | `2026-11-16 06:30:59` | `-76.20` | `` | `1` |
| 9 | `2026-11-16 14:30:59` | `2026-11-16 06:30:59` | `-74.30` | `` | `1` |
| 10 | `2026-11-16 14:30:59` | `2026-11-16 06:30:59` | `-74.20` | `` | `1` |
| 11 | `2026-11-16 14:30:59` | `2026-11-16 06:30:59` | `-75.20` | `` | `1` |
| 12 | `2026-11-16 14:30:59` | `2026-11-16 06:30:59` | `-75.70` | `` | `1` |
| 13 | `2026-11-16 14:30:59` | `2026-11-16 06:30:59` | `-74.20` | `` | `1` |
| 14 | `2026-11-16 14:30:59` | `2026-11-16 06:30:59` | `-73.50` | `` | `1` |
| 15 | `2026-11-16 14:31:00` | `2026-11-16 06:31:00` | `-74.30` | `` | `1` |
| 16 | `2026-11-16 14:31:00` | `2026-11-16 06:31:00` | `-74.30` | `` | `1` |
| 17 | `2026-11-16 14:31:00` | `2026-11-16 06:31:00` | `-74.30` | `` | `1` |
| 18 | `2026-11-16 14:31:00` | `2026-11-16 06:31:00` | `-74.20` | `` | `1` |
| 19 | `2026-11-16 14:31:00` | `2026-11-16 06:31:00` | `-74.40` | `` | `1` |
| 20 | `2026-11-16 14:31:00` | `2026-11-16 06:31:00` | `-74.30` | `` | `1` |
| 21 | `2026-11-16 14:31:00` | `2026-11-16 06:31:00` | `-74.40` | `` | `1` |
| 22 | `2026-11-16 14:31:00` | `2026-11-16 06:31:00` | `-74.60` | `` | `1` |
| 23 | `2026-11-16 14:31:01` | `2026-11-16 06:31:01` | `-74.40` | `` | `1` |
| 24 | `2026-11-16 14:31:01` | `2026-11-16 06:31:01` | `-74.30` | `` | `1` |
| 25 | `2026-11-16 14:31:01` | `2026-11-16 06:31:01` | `-74.30` | `` | `1` |
| 26 | `2026-11-16 14:31:01` | `2026-11-16 06:31:01` | `-74.50` | `` | `1` |
| 27 | `2026-11-16 14:31:01` | `2026-11-16 06:31:01` | `-74.70` | `` | `1` |
| 28 | `2026-11-16 14:31:01` | `2026-11-16 06:31:01` | `-74.80` | `` | `1` |
| 29 | `2026-11-16 14:31:01` | `2026-11-16 06:31:01` | `-74.50` | `` | `1` |
| 30 | `2026-11-16 14:31:01` | `2026-11-16 06:31:01` | `-74.30` | `` | `1` |
| 31 | `2026-11-16 14:31:01` | `2026-11-16 06:31:01` | `-74.10` | `` | `1` |
| 32 | `2026-11-16 14:31:02` | `2026-11-16 06:31:02` | `-74.60` | `` | `1` |
| 33 | `2026-11-16 14:31:02` | `2026-11-16 06:31:02` | `-74.50` | `` | `1` |
| 34 | `2026-11-16 14:31:02` | `2026-11-16 06:31:02` | `-75.30` | `` | `1` |
| 35 | `2026-11-16 14:31:02` | `2026-11-16 06:31:02` | `-74.70` | `` | `1` |
| 36 | `2026-11-16 14:31:02` | `2026-11-16 06:31:02` | `-74.40` | `` | `1` |
| 37 | `2026-11-16 14:31:02` | `2026-11-16 06:31:02` | `-74.50` | `` | `1` |
| 38 | `2026-11-16 14:31:02` | `2026-11-16 06:31:02` | `-74.80` | `` | `1` |
| 39 | `2026-11-16 14:31:02` | `2026-11-16 06:31:02` | `-75.20` | `` | `1` |
| 40 | `2026-11-16 14:31:03` | `2026-11-16 06:31:03` | `-74.70` | `` | `1` |
| 41 | `2026-11-16 14:31:03` | `2026-11-16 06:31:03` | `-74.90` | `` | `1` |
| 42 | `2026-11-16 14:31:03` | `2026-11-16 06:31:03` | `-74.70` | `` | `1` |
| 43 | `2026-11-16 14:31:03` | `2026-11-16 06:31:03` | `-75.20` | `` | `1` |
| 44 | `2026-11-16 14:31:03` | `2026-11-16 06:31:03` | `-75.00` | `` | `1` |
| 45 | `2026-11-16 14:31:03` | `2026-11-16 06:31:03` | `-75.30` | `` | `1` |
| 46 | `2026-11-16 14:31:03` | `2026-11-16 06:31:03` | `-74.70` | `` | `1` |
| 47 | `2026-11-16 14:31:03` | `2026-11-16 06:31:03` | `-75.30` | `` | `1` |
| 48 | `2026-11-16 14:31:03` | `2026-11-16 06:31:03` | `-75.20` | `` | `1` |
| 49 | `2026-11-16 14:31:04` | `2026-11-16 06:31:04` | `-75.70` | `` | `1` |
| 50 | `2026-11-16 14:31:04` | `2026-11-16 06:31:04` | `-75.70` | `` | `1` |
| 51 | `2026-11-16 14:31:04` | `2026-11-16 06:31:04` | `-75.40` | `` | `1` |
| 52 | `2026-11-16 14:31:04` | `2026-11-16 06:31:04` | `-75.70` | `` | `1` |
| 53 | `2026-11-16 14:31:04` | `2026-11-16 06:31:04` | `-75.60` | `` | `1` |
| 54 | `2026-11-16 14:31:04` | `2026-11-16 06:31:04` | `-75.70` | `` | `1` |
| 55 | `2026-11-16 14:31:04` | `2026-11-16 06:31:04` | `-75.00` | `` | `1` |
| 56 | `2026-11-16 14:31:04` | `2026-11-16 06:31:04` | `-75.70` | `` | `1` |
| 57 | `2026-11-16 14:31:05` | `2026-11-16 06:31:05` | `-74.70` | `` | `1` |
| 58 | `2026-11-16 14:31:05` | `2026-11-16 06:31:05` | `-75.10` | `` | `1` |
| 59 | `2026-11-16 14:31:05` | `2026-11-16 06:31:05` | `-75.10` | `` | `1` |
| 60 | `2026-11-16 14:31:05` | `2026-11-16 06:31:05` | `-74.80` | `` | `1` |
| 61 | `2026-11-16 14:31:05` | `2026-11-16 06:31:05` | `-74.90` | `` | `1` |
| 62 | `2026-11-16 14:31:05` | `2026-11-16 06:31:05` | `-74.70` | `` | `1` |
| 63 | `2026-11-16 14:31:05` | `2026-11-16 06:31:05` | `-74.40` | `` | `1` |
| 64 | `2026-11-16 14:31:05` | `2026-11-16 06:31:05` | `-75.00` | `` | `1` |
| 65 | `2026-11-16 14:31:05` | `2026-11-16 06:31:05` | `-75.30` | `` | `1` |
| 66 | `2026-11-16 14:31:06` | `2026-11-16 06:31:06` | `-74.70` | `` | `1` |
| 67 | `2026-11-16 14:31:06` | `2026-11-16 06:31:06` | `-73.90` | `` | `1` |
| 68 | `2026-11-16 14:31:06` | `2026-11-16 06:31:06` | `-74.80` | `` | `1` |
| 69 | `2026-11-16 14:31:06` | `2026-11-16 06:31:06` | `-73.90` | `` | `1` |
| 70 | `2026-11-16 14:31:06` | `2026-11-16 06:31:06` | `-74.20` | `` | `1` |
| 71 | `2026-11-16 14:31:06` | `2026-11-16 06:31:06` | `-74.70` | `` | `1` |
| 72 | `2026-11-16 14:31:06` | `2026-11-16 06:31:06` | `-74.90` | `` | `1` |
| 73 | `2026-11-16 14:31:07` | `2026-11-16 06:31:07` | `-74.80` | `` | `1` |
| 74 | `2026-11-16 14:31:07` | `2026-11-16 06:31:07` | `-74.70` | `` | `1` |
| 75 | `2026-11-16 14:31:07` | `2026-11-16 06:31:07` | `-74.60` | `` | `1` |
| 76 | `2026-11-16 14:31:07` | `2026-11-16 06:31:07` | `-74.90` | `` | `1` |
| 77 | `2026-11-16 14:31:07` | `2026-11-16 06:31:07` | `-75.00` | `` | `1` |
| 78 | `2026-11-16 14:31:07` | `2026-11-16 06:31:07` | `-74.80` | `` | `1` |
| 79 | `2026-11-16 14:31:07` | `2026-11-16 06:31:07` | `-74.90` | `` | `1` |
| 80 | `2026-11-16 14:31:07` | `2026-11-16 06:31:07` | `-75.10` | `` | `1` |
| 81 | `2026-11-16 14:31:08` | `2026-11-16 06:31:08` | `-74.70` | `` | `1` |
| 82 | `2026-11-16 14:31:08` | `2026-11-16 06:31:08` | `-75.10` | `` | `1` |
| 83 | `2026-11-16 14:31:08` | `2026-11-16 06:31:08` | `-75.10` | `` | `1` |
| 84 | `2026-11-16 14:31:08` | `2026-11-16 06:31:08` | `-74.80` | `` | `1` |
| 85 | `2026-11-16 14:31:08` | `2026-11-16 06:31:08` | `-74.90` | `` | `1` |
| 86 | `2026-11-16 14:31:08` | `2026-11-16 06:31:08` | `-74.70` | `` | `1` |
| 87 | `2026-11-16 14:31:08` | `2026-11-16 06:31:08` | `-74.80` | `` | `1` |
| 88 | `2026-11-16 14:31:08` | `2026-11-16 06:31:08` | `-75.00` | `` | `1` |
| 89 | `2026-11-16 14:31:08` | `2026-11-16 06:31:08` | `-74.80` | `` | `1` |
| 90 | `2026-11-16 14:31:09` | `2026-11-16 06:31:09` | `-75.10` | `` | `1` |
| 91 | `2026-11-16 14:31:09` | `2026-11-16 06:31:09` | `-74.90` | `` | `1` |
| 92 | `2026-11-16 14:31:09` | `2026-11-16 06:31:09` | `-74.70` | `` | `1` |
| 93 | `2026-11-16 14:31:09` | `2026-11-16 06:31:09` | `-75.00` | `` | `1` |
| 94 | `2026-11-16 14:31:09` | `2026-11-16 06:31:09` | `-74.90` | `` | `1` |
| 95 | `2026-11-16 14:31:09` | `2026-11-16 06:31:09` | `-74.90` | `` | `1` |
| 96 | `2026-11-16 14:31:09` | `2026-11-16 06:31:09` | `-74.60` | `` | `1` |
| 97 | `2026-11-16 14:31:09` | `2026-11-16 06:31:09` | `-74.70` | `` | `1` |
| 98 | `2026-11-16 14:31:10` | `2026-11-16 06:31:10` | `-74.80` | `` | `1` |
| 99 | `2026-11-16 14:31:10` | `2026-11-16 06:31:10` | `-74.80` | `` | `1` |
| 100 | `2026-11-16 14:31:10` | `2026-11-16 06:31:10` | `-74.60` | `` | `1` |
| 101 | `2026-11-16 14:31:10` | `2026-11-16 06:31:10` | `-74.70` | `` | `1` |
| 102 | `2026-11-16 14:31:10` | `2026-11-16 06:31:10` | `-75.20` | `` | `1` |
| 103 | `2026-11-16 14:31:10` | `2026-11-16 06:31:10` | `-74.90` | `` | `1` |
| 104 | `2026-11-16 14:31:10` | `2026-11-16 06:31:10` | `-75.10` | `` | `1` |
| 105 | `2026-11-16 14:31:10` | `2026-11-16 06:31:10` | `-75.00` | `` | `1` |
| 106 | `2026-11-16 14:31:11` | `2026-11-16 06:31:11` | `-74.80` | `` | `1` |
| 107 | `2026-11-16 14:31:11` | `2026-11-16 06:31:11` | `-74.90` | `` | `1` |
| 108 | `2026-11-16 14:31:11` | `2026-11-16 06:31:11` | `-75.10` | `` | `1` |
| 109 | `2026-11-16 14:31:11` | `2026-11-16 06:31:11` | `-74.90` | `` | `1` |
| 110 | `2026-11-16 14:31:11` | `2026-11-16 06:31:11` | `-75.00` | `` | `1` |
| 111 | `2026-11-16 14:31:11` | `2026-11-16 06:31:11` | `-74.90` | `` | `1` |
| 112 | `2026-11-16 14:31:11` | `2026-11-16 06:31:11` | `-75.10` | `` | `1` |
| 113 | `2026-11-16 14:31:11` | `2026-11-16 06:31:11` | `-75.00` | `` | `1` |
| 114 | `2026-11-16 14:31:11` | `2026-11-16 06:31:11` | `-74.70` | `` | `1` |
| 115 | `2026-11-16 14:31:12` | `2026-11-16 06:31:12` | `-74.80` | `` | `1` |
| 116 | `2026-11-16 14:31:12` | `2026-11-16 06:31:12` | `-74.90` | `` | `1` |
| 117 | `2026-11-16 14:31:12` | `2026-11-16 06:31:12` | `-74.90` | `` | `1` |
| 118 | `2026-11-16 14:31:12` | `2026-11-16 06:31:12` | `-74.90` | `` | `1` |
| 119 | `2026-11-16 14:31:12` | `2026-11-16 06:31:12` | `-74.60` | `` | `1` |
| 120 | `2026-11-16 14:31:12` | `2026-11-16 06:31:12` | `-74.80` | `` | `1` |
| 121 | `2026-11-16 14:31:12` | `2026-11-16 06:31:12` | `-74.70` | `` | `1` |
| 122 | `2026-11-16 14:31:12` | `2026-11-16 06:31:12` | `-74.80` | `` | `1` |
| 123 | `2026-11-16 14:31:13` | `2026-11-16 06:31:13` | `-74.90` | `` | `1` |
| 124 | `2026-11-16 14:31:13` | `2026-11-16 06:31:13` | `-75.00` | `` | `1` |
| 125 | `2026-11-16 14:31:13` | `2026-11-16 06:31:13` | `-75.00` | `` | `1` |
| 126 | `2026-11-16 14:31:13` | `2026-11-16 06:31:13` | `-74.90` | `` | `1` |
| 127 | `2026-11-16 14:31:13` | `2026-11-16 06:31:13` | `-74.90` | `` | `1` |
| 128 | `2026-11-16 14:31:13` | `2026-11-16 06:31:13` | `-75.00` | `` | `1` |
| 129 | `2026-11-16 14:31:13` | `2026-11-16 06:31:13` | `-74.50` | `` | `1` |
| 130 | `2026-11-16 14:31:13` | `2026-11-16 06:31:13` | `-74.90` | `` | `1` |
| 131 | `2026-11-16 14:31:14` | `2026-11-16 06:31:14` | `-75.10` | `` | `1` |
| 132 | `2026-11-16 14:31:14` | `2026-11-16 06:31:14` | `-74.90` | `` | `1` |
| 133 | `2026-11-16 14:31:14` | `2026-11-16 06:31:14` | `-75.30` | `` | `1` |
| 134 | `2026-11-16 14:31:14` | `2026-11-16 06:31:14` | `-74.90` | `` | `1` |
| 135 | `2026-11-16 14:31:14` | `2026-11-16 06:31:14` | `-75.10` | `` | `1` |
| 136 | `2026-11-16 14:31:14` | `2026-11-16 06:31:14` | `-75.30` | `` | `1` |
| 137 | `2026-11-16 14:31:14` | `2026-11-16 06:31:14` | `-74.80` | `` | `1` |
| 138 | `2026-11-16 14:31:14` | `2026-11-16 06:31:14` | `-74.70` | `` | `1` |
| 139 | `2026-11-16 14:31:14` | `2026-11-16 06:31:14` | `-75.20` | `` | `1` |
| 140 | `2026-11-16 14:31:15` | `2026-11-16 06:31:15` | `-74.70` | `` | `1` |
| 141 | `2026-11-16 14:31:15` | `2026-11-16 06:31:15` | `-75.10` | `` | `1` |
| 142 | `2026-11-16 14:31:15` | `2026-11-16 06:31:15` | `-74.90` | `` | `1` |
| 143 | `2026-11-16 14:31:15` | `2026-11-16 06:31:15` | `-74.70` | `` | `1` |
| 144 | `2026-11-16 14:31:15` | `2026-11-16 06:31:15` | `-74.60` | `` | `1` |
| 145 | `2026-11-16 14:31:15` | `2026-11-16 06:31:15` | `-74.90` | `` | `1` |
| 146 | `2026-11-16 14:31:15` | `2026-11-16 06:31:15` | `-74.80` | `` | `1` |
| 147 | `2026-11-16 14:31:15` | `2026-11-16 06:31:15` | `-74.80` | `` | `1` |
| 148 | `2026-11-16 14:31:16` | `2026-11-16 06:31:16` | `-75.10` | `` | `1` |
| 149 | `2026-11-16 14:31:16` | `2026-11-16 06:31:16` | `-75.10` | `` | `1` |
| 150 | `2026-11-16 14:31:16` | `2026-11-16 06:31:16` | `-74.80` | `` | `1` |
| 151 | `2026-11-16 14:31:16` | `2026-11-16 06:31:16` | `-74.80` | `` | `1` |
| 152 | `2026-11-16 14:31:16` | `2026-11-16 06:31:16` | `-75.20` | `` | `1` |
| 153 | `2026-11-16 14:31:16` | `2026-11-16 06:31:16` | `-74.80` | `` | `1` |
| 154 | `2026-11-16 14:31:16` | `2026-11-16 06:31:16` | `-75.20` | `` | `1` |
| 155 | `2026-11-16 14:31:16` | `2026-11-16 06:31:16` | `-75.10` | `` | `1` |
| 156 | `2026-11-16 14:31:16` | `2026-11-16 06:31:16` | `-75.20` | `` | `1` |
| 157 | `2026-11-16 14:31:17` | `2026-11-16 06:31:17` | `-75.50` | `` | `1` |
| 158 | `2026-11-16 14:31:17` | `2026-11-16 06:31:17` | `-75.30` | `` | `1` |
| 159 | `2026-11-16 14:31:17` | `2026-11-16 06:31:17` | `-74.80` | `` | `1` |
| 160 | `2026-11-16 14:31:17` | `2026-11-16 06:31:17` | `-74.50` | `` | `1` |
| 161 | `2026-11-16 14:31:17` | `2026-11-16 06:31:17` | `-74.80` | `` | `1` |
| 162 | `2026-11-16 14:31:17` | `2026-11-16 06:31:17` | `-74.70` | `` | `1` |
| 163 | `2026-11-16 14:31:17` | `2026-11-16 06:31:17` | `-75.60` | `` | `1` |
| 164 | `2026-11-16 14:31:17` | `2026-11-16 06:31:17` | `-74.90` | `` | `1` |
| 165 | `2026-11-16 14:31:18` | `2026-11-16 06:31:18` | `-75.10` | `` | `1` |
| 166 | `2026-11-16 14:31:18` | `2026-11-16 06:31:18` | `-75.20` | `` | `1` |
| 167 | `2026-11-16 14:31:18` | `2026-11-16 06:31:18` | `-74.70` | `` | `1` |
| 168 | `2026-11-16 14:31:18` | `2026-11-16 06:31:18` | `-74.90` | `` | `1` |
| 169 | `2026-11-16 14:31:18` | `2026-11-16 06:31:18` | `-75.00` | `` | `1` |
| 170 | `2026-11-16 14:31:18` | `2026-11-16 06:31:18` | `-74.90` | `` | `1` |
| 171 | `2026-11-16 14:31:18` | `2026-11-16 06:31:18` | `-75.00` | `` | `1` |
| 172 | `2026-11-16 14:31:18` | `2026-11-16 06:31:18` | `-75.00` | `` | `1` |
| 173 | `2026-11-16 14:31:19` | `2026-11-16 06:31:19` | `-74.90` | `` | `1` |
| 174 | `2026-11-16 14:31:19` | `2026-11-16 06:31:19` | `-74.80` | `` | `1` |
| 175 | `2026-11-16 14:31:19` | `2026-11-16 06:31:19` | `-74.90` | `` | `1` |
| 176 | `2026-11-16 14:31:19` | `2026-11-16 06:31:19` | `-74.80` | `` | `1` |
| 177 | `2026-11-16 14:31:19` | `2026-11-16 06:31:19` | `-74.90` | `` | `1` |
| 178 | `2026-11-16 14:31:19` | `2026-11-16 06:31:19` | `-74.90` | `` | `1` |
| 179 | `2026-11-16 14:31:19` | `2026-11-16 06:31:19` | `-75.00` | `` | `1` |
| 180 | `2026-11-16 14:31:19` | `2026-11-16 06:31:19` | `-75.00` | `` | `1` |
| 181 | `2026-11-16 14:31:19` | `2026-11-16 06:31:19` | `-74.70` | `` | `1` |
| 182 | `2026-11-16 14:31:20` | `2026-11-16 06:31:20` | `-75.30` | `` | `1` |
| 183 | `2026-11-16 14:31:20` | `2026-11-16 06:31:20` | `-75.20` | `` | `1` |
| 184 | `2026-11-16 14:31:20` | `2026-11-16 06:31:20` | `-74.90` | `` | `1` |
| 185 | `2026-11-16 14:31:20` | `2026-11-16 06:31:20` | `-75.30` | `` | `1` |
| 186 | `2026-11-16 14:31:20` | `2026-11-16 06:31:20` | `-75.00` | `` | `1` |
| 187 | `2026-11-16 14:31:20` | `2026-11-16 06:31:20` | `-75.00` | `` | `1` |
| 188 | `2026-11-16 14:31:20` | `2026-11-16 06:31:20` | `-74.80` | `` | `1` |
| 189 | `2026-11-16 14:31:20` | `2026-11-16 06:31:20` | `-74.80` | `` | `1` |
| 190 | `2026-11-16 14:31:21` | `2026-11-16 06:31:21` | `-75.10` | `` | `1` |
| 191 | `2026-11-16 14:31:21` | `2026-11-16 06:31:21` | `-75.50` | `` | `1` |
| 192 | `2026-11-16 14:31:21` | `2026-11-16 06:31:21` | `-75.00` | `` | `1` |
| 193 | `2026-11-16 14:31:21` | `2026-11-16 06:31:21` | `-75.30` | `` | `1` |
| 194 | `2026-11-16 14:31:21` | `2026-11-16 06:31:21` | `-75.30` | `` | `1` |
| 195 | `2026-11-16 14:31:21` | `2026-11-16 06:31:21` | `-75.20` | `` | `1` |
| 196 | `2026-11-16 14:31:21` | `2026-11-16 06:31:21` | `-75.00` | `` | `1` |
| 197 | `2026-11-16 14:31:21` | `2026-11-16 06:31:21` | `-75.40` | `` | `1` |
| 198 | `2026-11-16 14:31:22` | `2026-11-16 06:31:22` | `-75.30` | `` | `1` |
| 199 | `2026-11-16 14:31:22` | `2026-11-16 06:31:22` | `-75.00` | `` | `1` |
| 200 | `2026-11-16 14:31:22` | `2026-11-16 06:31:22` | `-74.60` | `` | `1` |
| 201 | `2026-11-16 14:31:22` | `2026-11-16 06:31:22` | `-75.20` | `` | `1` |
| 202 | `2026-11-16 14:31:22` | `2026-11-16 06:31:22` | `-74.70` | `` | `1` |
| 203 | `2026-11-16 14:31:22` | `2026-11-16 06:31:22` | `-74.60` | `` | `1` |
| 204 | `2026-11-16 14:31:22` | `2026-11-16 06:31:22` | `-75.00` | `` | `1` |
| 205 | `2026-11-16 14:31:22` | `2026-11-16 06:31:22` | `-75.00` | `` | `1` |
| 206 | `2026-11-16 14:31:22` | `2026-11-16 06:31:22` | `-75.20` | `` | `1` |
| 207 | `2026-11-16 14:31:23` | `2026-11-16 06:31:23` | `-75.00` | `` | `1` |
| 208 | `2026-11-16 14:31:23` | `2026-11-16 06:31:23` | `-75.30` | `` | `1` |
| 209 | `2026-11-16 14:31:23` | `2026-11-16 06:31:23` | `-75.00` | `` | `1` |
| 210 | `2026-11-16 14:31:23` | `2026-11-16 06:31:23` | `-75.30` | `` | `1` |
| 211 | `2026-11-16 14:31:23` | `2026-11-16 06:31:23` | `-75.30` | `` | `1` |
| 212 | `2026-11-16 14:31:23` | `2026-11-16 06:31:23` | `-74.60` | `` | `1` |
| 213 | `2026-11-16 14:31:23` | `2026-11-16 06:31:23` | `-74.60` | `` | `1` |
| 214 | `2026-11-16 14:31:23` | `2026-11-16 06:31:23` | `-75.00` | `` | `1` |
| 215 | `2026-11-16 14:31:24` | `2026-11-16 06:31:24` | `-74.80` | `` | `1` |
| 216 | `2026-11-16 14:31:24` | `2026-11-16 06:31:24` | `-74.40` | `` | `1` |
| 217 | `2026-11-16 14:31:24` | `2026-11-16 06:31:24` | `-74.70` | `` | `1` |
| 218 | `2026-11-16 14:31:24` | `2026-11-16 06:31:24` | `-74.60` | `` | `1` |
| 219 | `2026-11-16 14:31:24` | `2026-11-16 06:31:24` | `-74.90` | `` | `1` |
| 220 | `2026-11-16 14:31:24` | `2026-11-16 06:31:24` | `-74.70` | `` | `1` |
| 221 | `2026-11-16 14:31:24` | `2026-11-16 06:31:24` | `-75.00` | `` | `1` |
| 222 | `2026-11-16 14:31:24` | `2026-11-16 06:31:24` | `-74.90` | `` | `1` |
| 223 | `2026-11-16 14:31:25` | `2026-11-16 06:31:25` | `-75.10` | `` | `1` |
| 224 | `2026-11-16 14:31:25` | `2026-11-16 06:31:25` | `-74.80` | `` | `1` |
| 225 | `2026-11-16 14:31:25` | `2026-11-16 06:31:25` | `-74.90` | `` | `1` |
| 226 | `2026-11-16 14:31:25` | `2026-11-16 06:31:25` | `-74.80` | `` | `1` |
| 227 | `2026-11-16 14:31:25` | `2026-11-16 06:31:25` | `-75.10` | `` | `1` |
| 228 | `2026-11-16 14:31:25` | `2026-11-16 06:31:25` | `-75.10` | `` | `1` |
| 229 | `2026-11-16 14:31:25` | `2026-11-16 06:31:25` | `-74.70` | `` | `1` |
| 230 | `2026-11-16 14:31:25` | `2026-11-16 06:31:25` | `-74.90` | `` | `1` |
| 231 | `2026-11-16 14:31:25` | `2026-11-16 06:31:25` | `-75.00` | `` | `1` |
| 232 | `2026-11-16 14:31:26` | `2026-11-16 06:31:26` | `-74.90` | `` | `1` |
| 233 | `2026-11-16 14:31:26` | `2026-11-16 06:31:26` | `-74.80` | `` | `1` |
| 234 | `2026-11-16 14:31:26` | `2026-11-16 06:31:26` | `-74.90` | `` | `1` |
| 235 | `2026-11-16 14:31:26` | `2026-11-16 06:31:26` | `-74.90` | `` | `1` |
| 236 | `2026-11-16 14:31:26` | `2026-11-16 06:31:26` | `-75.00` | `` | `1` |
| 237 | `2026-11-16 14:31:26` | `2026-11-16 06:31:26` | `-75.10` | `` | `1` |
| 238 | `2026-11-16 14:31:26` | `2026-11-16 06:31:26` | `-75.00` | `` | `1` |
| 239 | `2026-11-16 14:31:26` | `2026-11-16 06:31:26` | `-74.80` | `` | `1` |
| 240 | `2026-11-16 14:31:27` | `2026-11-16 06:31:27` | `-75.50` | `` | `1` |
| 241 | `2026-11-16 14:31:27` | `2026-11-16 06:31:27` | `-74.80` | `` | `1` |
| 242 | `2026-11-16 14:31:27` | `2026-11-16 06:31:27` | `-74.60` | `` | `1` |
| 243 | `2026-11-16 14:31:27` | `2026-11-16 06:31:27` | `-75.00` | `` | `1` |
| 244 | `2026-11-16 14:31:27` | `2026-11-16 06:31:27` | `-75.00` | `` | `1` |
| 245 | `2026-11-16 14:31:27` | `2026-11-16 06:31:27` | `-74.90` | `` | `1` |
| 246 | `2026-11-16 14:31:27` | `2026-11-16 06:31:27` | `-75.30` | `` | `1` |
| 247 | `2026-11-16 14:31:27` | `2026-11-16 06:31:27` | `-75.50` | `` | `1` |
| 248 | `2026-11-16 14:31:27` | `2026-11-16 06:31:27` | `-75.00` | `` | `1` |
| 249 | `2026-11-16 14:31:28` | `2026-11-16 06:31:28` | `-74.90` | `` | `1` |
| 250 | `2026-11-16 14:31:28` | `2026-11-16 06:31:28` | `-74.50` | `` | `1` |
| 251 | `2026-11-16 14:31:28` | `2026-11-16 06:31:28` | `-74.60` | `` | `1` |
| 252 | `2026-11-16 14:31:28` | `2026-11-16 06:31:28` | `-74.80` | `` | `1` |
| 253 | `2026-11-16 14:31:28` | `2026-11-16 06:31:28` | `-75.20` | `` | `1` |
| 254 | `2026-11-16 14:31:28` | `2026-11-16 06:31:28` | `-75.00` | `` | `1` |
| 255 | `2026-11-16 14:31:28` | `2026-11-16 06:31:28` | `-75.10` | `` | `1` |
| 256 | `2026-11-16 14:31:28` | `2026-11-16 06:31:28` | `-75.30` | `` | `1` |
| 257 | `2026-11-16 14:31:29` | `2026-11-16 06:31:29` | `-74.40` | `` | `1` |
| 258 | `2026-11-16 14:31:29` | `2026-11-16 06:31:29` | `-74.60` | `` | `1` |
| 259 | `2026-11-16 14:31:29` | `2026-11-16 06:31:29` | `-75.00` | `` | `1` |
| 260 | `2026-11-16 14:31:29` | `2026-11-16 06:31:29` | `-74.80` | `` | `1` |
| 261 | `2026-11-16 14:31:29` | `2026-11-16 06:31:29` | `-74.50` | `` | `1` |
| 262 | `2026-11-16 14:31:29` | `2026-11-16 06:31:29` | `-74.70` | `` | `1` |
| 263 | `2026-11-16 14:31:29` | `2026-11-16 06:31:29` | `-74.40` | `` | `1` |
| 264 | `2026-11-16 14:31:29` | `2026-11-16 06:31:29` | `-74.70` | `` | `1` |
| 265 | `2026-11-16 14:31:30` | `2026-11-16 06:31:30` | `-75.20` | `` | `1` |
| 266 | `2026-11-16 14:31:30` | `2026-11-16 06:31:30` | `-74.90` | `` | `1` |
| 267 | `2026-11-16 14:31:30` | `2026-11-16 06:31:30` | `-75.20` | `` | `1` |
| 268 | `2026-11-16 14:31:30` | `2026-11-16 06:31:30` | `-74.50` | `` | `1` |
| 269 | `2026-11-16 14:31:30` | `2026-11-16 06:31:30` | `-74.90` | `` | `1` |
| 270 | `2026-11-16 14:31:30` | `2026-11-16 06:31:30` | `-75.30` | `` | `1` |
| 271 | `2026-11-16 14:31:30` | `2026-11-16 06:31:30` | `-75.10` | `` | `1` |
| 272 | `2026-11-16 14:31:30` | `2026-11-16 06:31:30` | `-75.30` | `` | `1` |
| 273 | `2026-11-16 14:31:30` | `2026-11-16 06:31:30` | `-75.10` | `` | `1` |

</details>

<details>
<summary><b>F4.0</b> [FINAL_KALIBRASI] — 4.00 m — Posisi atas part menghadap ke atas | 14:34:24–14:34:56 WITA | N = 153 | tmean = -77.24 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:34:24` | `2026-11-16 06:34:24` | `-77.80` | `` | `1` |
| 2 | `2026-11-16 14:34:24` | `2026-11-16 06:34:24` | `-76.00` | `` | `1` |
| 3 | `2026-11-16 14:34:24` | `2026-11-16 06:34:24` | `-77.10` | `` | `1` |
| 4 | `2026-11-16 14:34:24` | `2026-11-16 06:34:24` | `-75.60` | `` | `1` |
| 5 | `2026-11-16 14:34:24` | `2026-11-16 06:34:24` | `-76.90` | `` | `1` |
| 6 | `2026-11-16 14:34:24` | `2026-11-16 06:34:24` | `-77.30` | `` | `1` |
| 7 | `2026-11-16 14:34:24` | `2026-11-16 06:34:24` | `-75.60` | `` | `1` |
| 8 | `2026-11-16 14:34:25` | `2026-11-16 06:34:25` | `-75.10` | `` | `1` |
| 9 | `2026-11-16 14:34:25` | `2026-11-16 06:34:25` | `-75.90` | `` | `1` |
| 10 | `2026-11-16 14:34:25` | `2026-11-16 06:34:25` | `-76.00` | `` | `1` |
| 11 | `2026-11-16 14:34:25` | `2026-11-16 06:34:25` | `-75.50` | `` | `1` |
| 12 | `2026-11-16 14:34:25` | `2026-11-16 06:34:25` | `-75.50` | `` | `1` |
| 13 | `2026-11-16 14:34:25` | `2026-11-16 06:34:25` | `-75.80` | `` | `1` |
| 14 | `2026-11-16 14:34:26` | `2026-11-16 06:34:26` | `-77.20` | `` | `1` |
| 15 | `2026-11-16 14:34:26` | `2026-11-16 06:34:26` | `-76.60` | `` | `1` |
| 16 | `2026-11-16 14:34:26` | `2026-11-16 06:34:26` | `-79.50` | `` | `1` |
| 17 | `2026-11-16 14:34:26` | `2026-11-16 06:34:26` | `-78.30` | `` | `1` |
| 18 | `2026-11-16 14:34:26` | `2026-11-16 06:34:26` | `-77.60` | `` | `1` |
| 19 | `2026-11-16 14:34:26` | `2026-11-16 06:34:26` | `-77.70` | `` | `1` |
| 20 | `2026-11-16 14:34:27` | `2026-11-16 06:34:27` | `-76.40` | `` | `1` |
| 21 | `2026-11-16 14:34:27` | `2026-11-16 06:34:27` | `-76.90` | `` | `1` |
| 22 | `2026-11-16 14:34:27` | `2026-11-16 06:34:27` | `-76.40` | `` | `1` |
| 23 | `2026-11-16 14:34:27` | `2026-11-16 06:34:27` | `-76.80` | `` | `1` |
| 24 | `2026-11-16 14:34:27` | `2026-11-16 06:34:27` | `-75.90` | `` | `1` |
| 25 | `2026-11-16 14:34:27` | `2026-11-16 06:34:27` | `-77.10` | `` | `1` |
| 26 | `2026-11-16 14:34:27` | `2026-11-16 06:34:27` | `-76.80` | `` | `1` |
| 27 | `2026-11-16 14:34:27` | `2026-11-16 06:34:27` | `-76.90` | `` | `1` |
| 28 | `2026-11-16 14:34:28` | `2026-11-16 06:34:28` | `-76.80` | `` | `1` |
| 29 | `2026-11-16 14:34:28` | `2026-11-16 06:34:28` | `-77.20` | `` | `1` |
| 30 | `2026-11-16 14:34:28` | `2026-11-16 06:34:28` | `-76.90` | `` | `1` |
| 31 | `2026-11-16 14:34:28` | `2026-11-16 06:34:28` | `-77.40` | `` | `1` |
| 32 | `2026-11-16 14:34:28` | `2026-11-16 06:34:28` | `-76.80` | `` | `1` |
| 33 | `2026-11-16 14:34:29` | `2026-11-16 06:34:29` | `-77.60` | `` | `1` |
| 34 | `2026-11-16 14:34:29` | `2026-11-16 06:34:29` | `-76.50` | `` | `1` |
| 35 | `2026-11-16 14:34:30` | `2026-11-16 06:34:30` | `-78.10` | `` | `1` |
| 36 | `2026-11-16 14:34:30` | `2026-11-16 06:34:30` | `-81.10` | `` | `1` |
| 37 | `2026-11-16 14:34:30` | `2026-11-16 06:34:30` | `-77.70` | `` | `1` |
| 38 | `2026-11-16 14:34:30` | `2026-11-16 06:34:30` | `-79.80` | `` | `1` |
| 39 | `2026-11-16 14:34:31` | `2026-11-16 06:34:31` | `-75.10` | `` | `1` |
| 40 | `2026-11-16 14:34:31` | `2026-11-16 06:34:31` | `-76.00` | `` | `1` |
| 41 | `2026-11-16 14:34:31` | `2026-11-16 06:34:31` | `-75.70` | `` | `1` |
| 42 | `2026-11-16 14:34:31` | `2026-11-16 06:34:31` | `-79.20` | `` | `1` |
| 43 | `2026-11-16 14:34:32` | `2026-11-16 06:34:32` | `-78.10` | `` | `1` |
| 44 | `2026-11-16 14:34:32` | `2026-11-16 06:34:32` | `-78.50` | `` | `1` |
| 45 | `2026-11-16 14:34:32` | `2026-11-16 06:34:32` | `-77.30` | `` | `1` |
| 46 | `2026-11-16 14:34:32` | `2026-11-16 06:34:32` | `-78.60` | `` | `1` |
| 47 | `2026-11-16 14:34:33` | `2026-11-16 06:34:33` | `-79.20` | `` | `1` |
| 48 | `2026-11-16 14:34:33` | `2026-11-16 06:34:33` | `-75.70` | `` | `1` |
| 49 | `2026-11-16 14:34:34` | `2026-11-16 06:34:34` | `-78.90` | `` | `1` |
| 50 | `2026-11-16 14:34:34` | `2026-11-16 06:34:34` | `-79.00` | `` | `1` |
| 51 | `2026-11-16 14:34:34` | `2026-11-16 06:34:34` | `-78.70` | `` | `1` |
| 52 | `2026-11-16 14:34:34` | `2026-11-16 06:34:34` | `-78.50` | `` | `1` |
| 53 | `2026-11-16 14:34:35` | `2026-11-16 06:34:35` | `-77.20` | `` | `1` |
| 54 | `2026-11-16 14:34:35` | `2026-11-16 06:34:35` | `-77.00` | `` | `1` |
| 55 | `2026-11-16 14:34:35` | `2026-11-16 06:34:35` | `-78.20` | `` | `1` |
| 56 | `2026-11-16 14:34:35` | `2026-11-16 06:34:35` | `-77.30` | `` | `1` |
| 57 | `2026-11-16 14:34:35` | `2026-11-16 06:34:35` | `-78.70` | `` | `1` |
| 58 | `2026-11-16 14:34:35` | `2026-11-16 06:34:35` | `-77.40` | `` | `1` |
| 59 | `2026-11-16 14:34:36` | `2026-11-16 06:34:36` | `-76.50` | `` | `1` |
| 60 | `2026-11-16 14:34:36` | `2026-11-16 06:34:36` | `-78.40` | `` | `1` |
| 61 | `2026-11-16 14:34:36` | `2026-11-16 06:34:36` | `-76.90` | `` | `1` |
| 62 | `2026-11-16 14:34:36` | `2026-11-16 06:34:36` | `-75.90` | `` | `1` |
| 63 | `2026-11-16 14:34:37` | `2026-11-16 06:34:37` | `-77.20` | `` | `1` |
| 64 | `2026-11-16 14:34:37` | `2026-11-16 06:34:37` | `-77.30` | `` | `1` |
| 65 | `2026-11-16 14:34:37` | `2026-11-16 06:34:37` | `-77.40` | `` | `1` |
| 66 | `2026-11-16 14:34:37` | `2026-11-16 06:34:37` | `-77.50` | `` | `1` |
| 67 | `2026-11-16 14:34:37` | `2026-11-16 06:34:37` | `-77.30` | `` | `1` |
| 68 | `2026-11-16 14:34:37` | `2026-11-16 06:34:37` | `-77.50` | `` | `1` |
| 69 | `2026-11-16 14:34:37` | `2026-11-16 06:34:37` | `-77.60` | `` | `1` |
| 70 | `2026-11-16 14:34:37` | `2026-11-16 06:34:37` | `-77.40` | `` | `1` |
| 71 | `2026-11-16 14:34:38` | `2026-11-16 06:34:38` | `-77.40` | `` | `1` |
| 72 | `2026-11-16 14:34:38` | `2026-11-16 06:34:38` | `-77.40` | `` | `1` |
| 73 | `2026-11-16 14:34:38` | `2026-11-16 06:34:38` | `-77.50` | `` | `1` |
| 74 | `2026-11-16 14:34:38` | `2026-11-16 06:34:38` | `-77.10` | `` | `1` |
| 75 | `2026-11-16 14:34:38` | `2026-11-16 06:34:38` | `-77.20` | `` | `1` |
| 76 | `2026-11-16 14:34:38` | `2026-11-16 06:34:38` | `-77.70` | `` | `1` |
| 77 | `2026-11-16 14:34:39` | `2026-11-16 06:34:39` | `-79.00` | `` | `1` |
| 78 | `2026-11-16 14:34:40` | `2026-11-16 06:34:40` | `-75.70` | `` | `1` |
| 79 | `2026-11-16 14:34:40` | `2026-11-16 06:34:40` | `-78.00` | `` | `1` |
| 80 | `2026-11-16 14:34:40` | `2026-11-16 06:34:40` | `-76.70` | `` | `1` |
| 81 | `2026-11-16 14:34:40` | `2026-11-16 06:34:40` | `-77.70` | `` | `1` |
| 82 | `2026-11-16 14:34:41` | `2026-11-16 06:34:41` | `-76.40` | `` | `1` |
| 83 | `2026-11-16 14:34:41` | `2026-11-16 06:34:41` | `-76.40` | `` | `1` |
| 84 | `2026-11-16 14:34:41` | `2026-11-16 06:34:41` | `-77.60` | `` | `1` |
| 85 | `2026-11-16 14:34:41` | `2026-11-16 06:34:41` | `-76.50` | `` | `1` |
| 86 | `2026-11-16 14:34:42` | `2026-11-16 06:34:42` | `-79.00` | `` | `1` |
| 87 | `2026-11-16 14:34:42` | `2026-11-16 06:34:42` | `-79.20` | `` | `1` |
| 88 | `2026-11-16 14:34:42` | `2026-11-16 06:34:42` | `-76.90` | `` | `1` |
| 89 | `2026-11-16 14:34:42` | `2026-11-16 06:34:42` | `-79.50` | `` | `1` |
| 90 | `2026-11-16 14:34:42` | `2026-11-16 06:34:42` | `-77.00` | `` | `1` |
| 91 | `2026-11-16 14:34:42` | `2026-11-16 06:34:42` | `-78.30` | `` | `1` |
| 92 | `2026-11-16 14:34:43` | `2026-11-16 06:34:43` | `-77.50` | `` | `1` |
| 93 | `2026-11-16 14:34:43` | `2026-11-16 06:34:43` | `-77.40` | `` | `1` |
| 94 | `2026-11-16 14:34:43` | `2026-11-16 06:34:43` | `-77.60` | `` | `1` |
| 95 | `2026-11-16 14:34:43` | `2026-11-16 06:34:43` | `-77.40` | `` | `1` |
| 96 | `2026-11-16 14:34:43` | `2026-11-16 06:34:43` | `-77.30` | `` | `1` |
| 97 | `2026-11-16 14:34:43` | `2026-11-16 06:34:43` | `-76.40` | `` | `1` |
| 98 | `2026-11-16 14:34:43` | `2026-11-16 06:34:43` | `-77.40` | `` | `1` |
| 99 | `2026-11-16 14:34:43` | `2026-11-16 06:34:43` | `-77.20` | `` | `1` |
| 100 | `2026-11-16 14:34:43` | `2026-11-16 06:34:43` | `-77.20` | `` | `1` |
| 101 | `2026-11-16 14:34:44` | `2026-11-16 06:34:44` | `-77.20` | `` | `1` |
| 102 | `2026-11-16 14:34:44` | `2026-11-16 06:34:44` | `-77.00` | `` | `1` |
| 103 | `2026-11-16 14:34:44` | `2026-11-16 06:34:44` | `-77.60` | `` | `1` |
| 104 | `2026-11-16 14:34:44` | `2026-11-16 06:34:44` | `-77.40` | `` | `1` |
| 105 | `2026-11-16 14:34:44` | `2026-11-16 06:34:44` | `-77.10` | `` | `1` |
| 106 | `2026-11-16 14:34:45` | `2026-11-16 06:34:45` | `-78.60` | `` | `1` |
| 107 | `2026-11-16 14:34:46` | `2026-11-16 06:34:46` | `-78.60` | `` | `1` |
| 108 | `2026-11-16 14:34:46` | `2026-11-16 06:34:46` | `-76.80` | `` | `1` |
| 109 | `2026-11-16 14:34:46` | `2026-11-16 06:34:46` | `-77.50` | `` | `1` |
| 110 | `2026-11-16 14:34:46` | `2026-11-16 06:34:46` | `-76.40` | `` | `1` |
| 111 | `2026-11-16 14:34:47` | `2026-11-16 06:34:47` | `-76.70` | `` | `1` |
| 112 | `2026-11-16 14:34:47` | `2026-11-16 06:34:47` | `-76.50` | `` | `1` |
| 113 | `2026-11-16 14:34:47` | `2026-11-16 06:34:47` | `-76.60` | `` | `1` |
| 114 | `2026-11-16 14:34:47` | `2026-11-16 06:34:47` | `-76.30` | `` | `1` |
| 115 | `2026-11-16 14:34:47` | `2026-11-16 06:34:47` | `-76.60` | `` | `1` |
| 116 | `2026-11-16 14:34:48` | `2026-11-16 06:34:48` | `-77.60` | `` | `1` |
| 117 | `2026-11-16 14:34:48` | `2026-11-16 06:34:48` | `-79.00` | `` | `1` |
| 118 | `2026-11-16 14:34:48` | `2026-11-16 06:34:48` | `-75.00` | `` | `1` |
| 119 | `2026-11-16 14:34:48` | `2026-11-16 06:34:48` | `-76.50` | `` | `1` |
| 120 | `2026-11-16 14:34:49` | `2026-11-16 06:34:49` | `-79.30` | `` | `1` |
| 121 | `2026-11-16 14:34:50` | `2026-11-16 06:34:50` | `-77.70` | `` | `1` |
| 122 | `2026-11-16 14:34:50` | `2026-11-16 06:34:50` | `-79.80` | `` | `1` |
| 123 | `2026-11-16 14:34:50` | `2026-11-16 06:34:50` | `-78.40` | `` | `1` |
| 124 | `2026-11-16 14:34:50` | `2026-11-16 06:34:50` | `-77.50` | `` | `1` |
| 125 | `2026-11-16 14:34:50` | `2026-11-16 06:34:50` | `-76.30` | `` | `1` |
| 126 | `2026-11-16 14:34:51` | `2026-11-16 06:34:51` | `-76.50` | `` | `1` |
| 127 | `2026-11-16 14:34:51` | `2026-11-16 06:34:51` | `-76.60` | `` | `1` |
| 128 | `2026-11-16 14:34:51` | `2026-11-16 06:34:51` | `-76.60` | `` | `1` |
| 129 | `2026-11-16 14:34:51` | `2026-11-16 06:34:51` | `-76.30` | `` | `1` |
| 130 | `2026-11-16 14:34:52` | `2026-11-16 06:34:52` | `-77.40` | `` | `1` |
| 131 | `2026-11-16 14:34:52` | `2026-11-16 06:34:52` | `-77.30` | `` | `1` |
| 132 | `2026-11-16 14:34:52` | `2026-11-16 06:34:52` | `-77.40` | `` | `1` |
| 133 | `2026-11-16 14:34:52` | `2026-11-16 06:34:52` | `-78.00` | `` | `1` |
| 134 | `2026-11-16 14:34:52` | `2026-11-16 06:34:52` | `-78.70` | `` | `1` |
| 135 | `2026-11-16 14:34:52` | `2026-11-16 06:34:52` | `-78.60` | `` | `1` |
| 136 | `2026-11-16 14:34:53` | `2026-11-16 06:34:53` | `-77.90` | `` | `1` |
| 137 | `2026-11-16 14:34:53` | `2026-11-16 06:34:53` | `-78.40` | `` | `1` |
| 138 | `2026-11-16 14:34:53` | `2026-11-16 06:34:53` | `-77.80` | `` | `1` |
| 139 | `2026-11-16 14:34:53` | `2026-11-16 06:34:53` | `-77.90` | `` | `1` |
| 140 | `2026-11-16 14:34:53` | `2026-11-16 06:34:53` | `-77.90` | `` | `1` |
| 141 | `2026-11-16 14:34:54` | `2026-11-16 06:34:54` | `-81.20` | `` | `1` |
| 142 | `2026-11-16 14:34:55` | `2026-11-16 06:34:55` | `-75.60` | `` | `1` |
| 143 | `2026-11-16 14:34:55` | `2026-11-16 06:34:55` | `-76.00` | `` | `1` |
| 144 | `2026-11-16 14:34:55` | `2026-11-16 06:34:55` | `-76.30` | `` | `1` |
| 145 | `2026-11-16 14:34:55` | `2026-11-16 06:34:55` | `-78.90` | `` | `1` |
| 146 | `2026-11-16 14:34:55` | `2026-11-16 06:34:55` | `-76.20` | `` | `1` |
| 147 | `2026-11-16 14:34:55` | `2026-11-16 06:34:55` | `-75.50` | `` | `1` |
| 148 | `2026-11-16 14:34:55` | `2026-11-16 06:34:55` | `-76.70` | `` | `1` |
| 149 | `2026-11-16 14:34:56` | `2026-11-16 06:34:56` | `-75.80` | `` | `1` |
| 150 | `2026-11-16 14:34:56` | `2026-11-16 06:34:56` | `-81.10` | `` | `1` |
| 151 | `2026-11-16 14:34:56` | `2026-11-16 06:34:56` | `-75.90` | `` | `1` |
| 152 | `2026-11-16 14:34:56` | `2026-11-16 06:34:56` | `-76.20` | `` | `1` |
| 153 | `2026-11-16 14:34:56` | `2026-11-16 06:34:56` | `-78.70` | `` | `1` |

</details>

<details>
<summary><b>T1</b> [UJI_PREDIKSI_1D] — Uji Prediksi 1 (aktual ~1,75 m) | 14:42:09–14:42:24 WITA | N = 132 | tmean = -74.55 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:42:09` | `2026-11-16 06:42:09` | `-75.10` | `` | `1` |
| 2 | `2026-11-16 14:42:09` | `2026-11-16 06:42:09` | `-75.20` | `` | `1` |
| 3 | `2026-11-16 14:42:09` | `2026-11-16 06:42:09` | `-72.60` | `` | `1` |
| 4 | `2026-11-16 14:42:09` | `2026-11-16 06:42:09` | `-75.00` | `` | `1` |
| 5 | `2026-11-16 14:42:09` | `2026-11-16 06:42:09` | `-74.70` | `` | `1` |
| 6 | `2026-11-16 14:42:09` | `2026-11-16 06:42:09` | `-75.10` | `` | `1` |
| 7 | `2026-11-16 14:42:09` | `2026-11-16 06:42:09` | `-72.60` | `` | `1` |
| 8 | `2026-11-16 14:42:09` | `2026-11-16 06:42:09` | `-74.40` | `` | `1` |
| 9 | `2026-11-16 14:42:10` | `2026-11-16 06:42:10` | `-74.50` | `` | `1` |
| 10 | `2026-11-16 14:42:10` | `2026-11-16 06:42:10` | `-74.70` | `` | `1` |
| 11 | `2026-11-16 14:42:10` | `2026-11-16 06:42:10` | `-74.40` | `` | `1` |
| 12 | `2026-11-16 14:42:10` | `2026-11-16 06:42:10` | `-74.80` | `` | `1` |
| 13 | `2026-11-16 14:42:10` | `2026-11-16 06:42:10` | `-74.40` | `` | `1` |
| 14 | `2026-11-16 14:42:10` | `2026-11-16 06:42:10` | `-75.00` | `` | `1` |
| 15 | `2026-11-16 14:42:10` | `2026-11-16 06:42:10` | `-74.60` | `` | `1` |
| 16 | `2026-11-16 14:42:10` | `2026-11-16 06:42:10` | `-74.50` | `` | `1` |
| 17 | `2026-11-16 14:42:10` | `2026-11-16 06:42:10` | `-74.40` | `` | `1` |
| 18 | `2026-11-16 14:42:11` | `2026-11-16 06:42:11` | `-74.10` | `` | `1` |
| 19 | `2026-11-16 14:42:11` | `2026-11-16 06:42:11` | `-74.90` | `` | `1` |
| 20 | `2026-11-16 14:42:11` | `2026-11-16 06:42:11` | `-75.00` | `` | `1` |
| 21 | `2026-11-16 14:42:11` | `2026-11-16 06:42:11` | `-75.10` | `` | `1` |
| 22 | `2026-11-16 14:42:11` | `2026-11-16 06:42:11` | `-74.70` | `` | `1` |
| 23 | `2026-11-16 14:42:11` | `2026-11-16 06:42:11` | `-74.90` | `` | `1` |
| 24 | `2026-11-16 14:42:11` | `2026-11-16 06:42:11` | `-74.80` | `` | `1` |
| 25 | `2026-11-16 14:42:11` | `2026-11-16 06:42:11` | `-74.80` | `` | `1` |
| 26 | `2026-11-16 14:42:12` | `2026-11-16 06:42:12` | `-73.40` | `` | `1` |
| 27 | `2026-11-16 14:42:12` | `2026-11-16 06:42:12` | `-75.20` | `` | `1` |
| 28 | `2026-11-16 14:42:12` | `2026-11-16 06:42:12` | `-74.70` | `` | `1` |
| 29 | `2026-11-16 14:42:12` | `2026-11-16 06:42:12` | `-74.90` | `` | `1` |
| 30 | `2026-11-16 14:42:12` | `2026-11-16 06:42:12` | `-75.50` | `` | `1` |
| 31 | `2026-11-16 14:42:12` | `2026-11-16 06:42:12` | `-74.80` | `` | `1` |
| 32 | `2026-11-16 14:42:12` | `2026-11-16 06:42:12` | `-73.20` | `` | `1` |
| 33 | `2026-11-16 14:42:12` | `2026-11-16 06:42:12` | `-75.00` | `` | `1` |
| 34 | `2026-11-16 14:42:13` | `2026-11-16 06:42:13` | `-74.30` | `` | `1` |
| 35 | `2026-11-16 14:42:13` | `2026-11-16 06:42:13` | `-74.50` | `` | `1` |
| 36 | `2026-11-16 14:42:13` | `2026-11-16 06:42:13` | `-74.60` | `` | `1` |
| 37 | `2026-11-16 14:42:13` | `2026-11-16 06:42:13` | `-74.70` | `` | `1` |
| 38 | `2026-11-16 14:42:13` | `2026-11-16 06:42:13` | `-74.70` | `` | `1` |
| 39 | `2026-11-16 14:42:13` | `2026-11-16 06:42:13` | `-74.70` | `` | `1` |
| 40 | `2026-11-16 14:42:13` | `2026-11-16 06:42:13` | `-74.80` | `` | `1` |
| 41 | `2026-11-16 14:42:13` | `2026-11-16 06:42:13` | `-74.80` | `` | `1` |
| 42 | `2026-11-16 14:42:14` | `2026-11-16 06:42:14` | `-74.30` | `` | `1` |
| 43 | `2026-11-16 14:42:14` | `2026-11-16 06:42:14` | `-74.90` | `` | `1` |
| 44 | `2026-11-16 14:42:14` | `2026-11-16 06:42:14` | `-74.80` | `` | `1` |
| 45 | `2026-11-16 14:42:14` | `2026-11-16 06:42:14` | `-74.10` | `` | `1` |
| 46 | `2026-11-16 14:42:14` | `2026-11-16 06:42:14` | `-74.20` | `` | `1` |
| 47 | `2026-11-16 14:42:14` | `2026-11-16 06:42:14` | `-74.70` | `` | `1` |
| 48 | `2026-11-16 14:42:14` | `2026-11-16 06:42:14` | `-74.50` | `` | `1` |
| 49 | `2026-11-16 14:42:14` | `2026-11-16 06:42:14` | `-74.60` | `` | `1` |
| 50 | `2026-11-16 14:42:14` | `2026-11-16 06:42:14` | `-75.00` | `` | `1` |
| 51 | `2026-11-16 14:42:15` | `2026-11-16 06:42:15` | `-74.80` | `` | `1` |
| 52 | `2026-11-16 14:42:15` | `2026-11-16 06:42:15` | `-74.90` | `` | `1` |
| 53 | `2026-11-16 14:42:15` | `2026-11-16 06:42:15` | `-74.70` | `` | `1` |
| 54 | `2026-11-16 14:42:15` | `2026-11-16 06:42:15` | `-74.60` | `` | `1` |
| 55 | `2026-11-16 14:42:15` | `2026-11-16 06:42:15` | `-74.50` | `` | `1` |
| 56 | `2026-11-16 14:42:15` | `2026-11-16 06:42:15` | `-74.70` | `` | `1` |
| 57 | `2026-11-16 14:42:15` | `2026-11-16 06:42:15` | `-74.60` | `` | `1` |
| 58 | `2026-11-16 14:42:15` | `2026-11-16 06:42:15` | `-74.20` | `` | `1` |
| 59 | `2026-11-16 14:42:16` | `2026-11-16 06:42:16` | `-74.10` | `` | `1` |
| 60 | `2026-11-16 14:42:16` | `2026-11-16 06:42:16` | `-74.00` | `` | `1` |
| 61 | `2026-11-16 14:42:16` | `2026-11-16 06:42:16` | `-74.20` | `` | `1` |
| 62 | `2026-11-16 14:42:16` | `2026-11-16 06:42:16` | `-74.30` | `` | `1` |
| 63 | `2026-11-16 14:42:16` | `2026-11-16 06:42:16` | `-74.10` | `` | `1` |
| 64 | `2026-11-16 14:42:16` | `2026-11-16 06:42:16` | `-74.20` | `` | `1` |
| 65 | `2026-11-16 14:42:16` | `2026-11-16 06:42:16` | `-74.20` | `` | `1` |
| 66 | `2026-11-16 14:42:16` | `2026-11-16 06:42:16` | `-74.00` | `` | `1` |
| 67 | `2026-11-16 14:42:17` | `2026-11-16 06:42:17` | `-74.70` | `` | `1` |
| 68 | `2026-11-16 14:42:17` | `2026-11-16 06:42:17` | `-74.60` | `` | `1` |
| 69 | `2026-11-16 14:42:17` | `2026-11-16 06:42:17` | `-74.70` | `` | `1` |
| 70 | `2026-11-16 14:42:17` | `2026-11-16 06:42:17` | `-74.50` | `` | `1` |
| 71 | `2026-11-16 14:42:17` | `2026-11-16 06:42:17` | `-74.60` | `` | `1` |
| 72 | `2026-11-16 14:42:17` | `2026-11-16 06:42:17` | `-74.50` | `` | `1` |
| 73 | `2026-11-16 14:42:17` | `2026-11-16 06:42:17` | `-74.60` | `` | `1` |
| 74 | `2026-11-16 14:42:17` | `2026-11-16 06:42:17` | `-74.60` | `` | `1` |
| 75 | `2026-11-16 14:42:17` | `2026-11-16 06:42:17` | `-74.60` | `` | `1` |
| 76 | `2026-11-16 14:42:18` | `2026-11-16 06:42:18` | `-74.60` | `` | `1` |
| 77 | `2026-11-16 14:42:18` | `2026-11-16 06:42:18` | `-74.60` | `` | `1` |
| 78 | `2026-11-16 14:42:18` | `2026-11-16 06:42:18` | `-74.40` | `` | `1` |
| 79 | `2026-11-16 14:42:18` | `2026-11-16 06:42:18` | `-74.30` | `` | `1` |
| 80 | `2026-11-16 14:42:18` | `2026-11-16 06:42:18` | `-74.70` | `` | `1` |
| 81 | `2026-11-16 14:42:18` | `2026-11-16 06:42:18` | `-74.50` | `` | `1` |
| 82 | `2026-11-16 14:42:18` | `2026-11-16 06:42:18` | `-74.70` | `` | `1` |
| 83 | `2026-11-16 14:42:18` | `2026-11-16 06:42:18` | `-74.50` | `` | `1` |
| 84 | `2026-11-16 14:42:19` | `2026-11-16 06:42:19` | `-74.50` | `` | `1` |
| 85 | `2026-11-16 14:42:19` | `2026-11-16 06:42:19` | `-74.50` | `` | `1` |
| 86 | `2026-11-16 14:42:19` | `2026-11-16 06:42:19` | `-74.60` | `` | `1` |
| 87 | `2026-11-16 14:42:19` | `2026-11-16 06:42:19` | `-74.30` | `` | `1` |
| 88 | `2026-11-16 14:42:19` | `2026-11-16 06:42:19` | `-74.30` | `` | `1` |
| 89 | `2026-11-16 14:42:19` | `2026-11-16 06:42:19` | `-74.50` | `` | `1` |
| 90 | `2026-11-16 14:42:19` | `2026-11-16 06:42:19` | `-74.40` | `` | `1` |
| 91 | `2026-11-16 14:42:19` | `2026-11-16 06:42:19` | `-74.60` | `` | `1` |
| 92 | `2026-11-16 14:42:20` | `2026-11-16 06:42:20` | `-74.40` | `` | `1` |
| 93 | `2026-11-16 14:42:20` | `2026-11-16 06:42:20` | `-74.50` | `` | `1` |
| 94 | `2026-11-16 14:42:20` | `2026-11-16 06:42:20` | `-74.50` | `` | `1` |
| 95 | `2026-11-16 14:42:20` | `2026-11-16 06:42:20` | `-74.50` | `` | `1` |
| 96 | `2026-11-16 14:42:20` | `2026-11-16 06:42:20` | `-74.30` | `` | `1` |
| 97 | `2026-11-16 14:42:20` | `2026-11-16 06:42:20` | `-75.00` | `` | `1` |
| 98 | `2026-11-16 14:42:20` | `2026-11-16 06:42:20` | `-74.80` | `` | `1` |
| 99 | `2026-11-16 14:42:20` | `2026-11-16 06:42:20` | `-74.60` | `` | `1` |
| 100 | `2026-11-16 14:42:20` | `2026-11-16 06:42:20` | `-74.40` | `` | `1` |
| 101 | `2026-11-16 14:42:21` | `2026-11-16 06:42:21` | `-74.00` | `` | `1` |
| 102 | `2026-11-16 14:42:21` | `2026-11-16 06:42:21` | `-74.20` | `` | `1` |
| 103 | `2026-11-16 14:42:21` | `2026-11-16 06:42:21` | `-74.10` | `` | `1` |
| 104 | `2026-11-16 14:42:21` | `2026-11-16 06:42:21` | `-74.80` | `` | `1` |
| 105 | `2026-11-16 14:42:21` | `2026-11-16 06:42:21` | `-74.50` | `` | `1` |
| 106 | `2026-11-16 14:42:21` | `2026-11-16 06:42:21` | `-74.40` | `` | `1` |
| 107 | `2026-11-16 14:42:21` | `2026-11-16 06:42:21` | `-74.30` | `` | `1` |
| 108 | `2026-11-16 14:42:21` | `2026-11-16 06:42:21` | `-74.20` | `` | `1` |
| 109 | `2026-11-16 14:42:22` | `2026-11-16 06:42:22` | `-74.30` | `` | `1` |
| 110 | `2026-11-16 14:42:22` | `2026-11-16 06:42:22` | `-74.80` | `` | `1` |
| 111 | `2026-11-16 14:42:22` | `2026-11-16 06:42:22` | `-74.70` | `` | `1` |
| 112 | `2026-11-16 14:42:22` | `2026-11-16 06:42:22` | `-75.00` | `` | `1` |
| 113 | `2026-11-16 14:42:22` | `2026-11-16 06:42:22` | `-74.60` | `` | `1` |
| 114 | `2026-11-16 14:42:22` | `2026-11-16 06:42:22` | `-74.50` | `` | `1` |
| 115 | `2026-11-16 14:42:22` | `2026-11-16 06:42:22` | `-74.50` | `` | `1` |
| 116 | `2026-11-16 14:42:23` | `2026-11-16 06:42:23` | `-72.60` | `` | `1` |
| 117 | `2026-11-16 14:42:23` | `2026-11-16 06:42:23` | `-74.30` | `` | `1` |
| 118 | `2026-11-16 14:42:23` | `2026-11-16 06:42:23` | `-74.70` | `` | `1` |
| 119 | `2026-11-16 14:42:23` | `2026-11-16 06:42:23` | `-74.70` | `` | `1` |
| 120 | `2026-11-16 14:42:23` | `2026-11-16 06:42:23` | `-74.80` | `` | `1` |
| 121 | `2026-11-16 14:42:23` | `2026-11-16 06:42:23` | `-74.40` | `` | `1` |
| 122 | `2026-11-16 14:42:23` | `2026-11-16 06:42:23` | `-72.80` | `` | `1` |
| 123 | `2026-11-16 14:42:23` | `2026-11-16 06:42:23` | `-74.30` | `` | `1` |
| 124 | `2026-11-16 14:42:24` | `2026-11-16 06:42:24` | `-74.40` | `` | `1` |
| 125 | `2026-11-16 14:42:24` | `2026-11-16 06:42:24` | `-74.40` | `` | `1` |
| 126 | `2026-11-16 14:42:24` | `2026-11-16 06:42:24` | `-74.40` | `` | `1` |
| 127 | `2026-11-16 14:42:24` | `2026-11-16 06:42:24` | `-74.50` | `` | `1` |
| 128 | `2026-11-16 14:42:24` | `2026-11-16 06:42:24` | `-74.70` | `` | `1` |
| 129 | `2026-11-16 14:42:24` | `2026-11-16 06:42:24` | `-74.30` | `` | `1` |
| 130 | `2026-11-16 14:42:24` | `2026-11-16 06:42:24` | `-74.40` | `` | `1` |
| 131 | `2026-11-16 14:42:24` | `2026-11-16 06:42:24` | `-74.40` | `` | `1` |
| 132 | `2026-11-16 14:42:24` | `2026-11-16 06:42:24` | `-74.60` | `` | `1` |

</details>

<details>
<summary><b>F2.5</b> [FINAL_KALIBRASI] — 2.50 m (ulang) — Posisi atas part menghadap ke atas | 14:47:22–14:47:55 WITA | N = 276 | tmean = -74.84 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:47:22` | `2026-11-16 06:47:22` | `-75.70` | `` | `1` |
| 2 | `2026-11-16 14:47:22` | `2026-11-16 06:47:22` | `-75.40` | `` | `1` |
| 3 | `2026-11-16 14:47:22` | `2026-11-16 06:47:22` | `-75.40` | `` | `1` |
| 4 | `2026-11-16 14:47:22` | `2026-11-16 06:47:22` | `-75.30` | `` | `1` |
| 5 | `2026-11-16 14:47:22` | `2026-11-16 06:47:22` | `-75.60` | `` | `1` |
| 6 | `2026-11-16 14:47:22` | `2026-11-16 06:47:22` | `-75.20` | `` | `1` |
| 7 | `2026-11-16 14:47:22` | `2026-11-16 06:47:22` | `-75.50` | `` | `1` |
| 8 | `2026-11-16 14:47:22` | `2026-11-16 06:47:22` | `-75.20` | `` | `1` |
| 9 | `2026-11-16 14:47:23` | `2026-11-16 06:47:23` | `-75.40` | `` | `1` |
| 10 | `2026-11-16 14:47:23` | `2026-11-16 06:47:23` | `-75.60` | `` | `1` |
| 11 | `2026-11-16 14:47:23` | `2026-11-16 06:47:23` | `-75.40` | `` | `1` |
| 12 | `2026-11-16 14:47:23` | `2026-11-16 06:47:23` | `-75.10` | `` | `1` |
| 13 | `2026-11-16 14:47:23` | `2026-11-16 06:47:23` | `-75.50` | `` | `1` |
| 14 | `2026-11-16 14:47:23` | `2026-11-16 06:47:23` | `-75.50` | `` | `1` |
| 15 | `2026-11-16 14:47:23` | `2026-11-16 06:47:23` | `-75.50` | `` | `1` |
| 16 | `2026-11-16 14:47:23` | `2026-11-16 06:47:23` | `-75.30` | `` | `1` |
| 17 | `2026-11-16 14:47:23` | `2026-11-16 06:47:23` | `-75.30` | `` | `1` |
| 18 | `2026-11-16 14:47:24` | `2026-11-16 06:47:24` | `-75.20` | `` | `1` |
| 19 | `2026-11-16 14:47:24` | `2026-11-16 06:47:24` | `-75.40` | `` | `1` |
| 20 | `2026-11-16 14:47:24` | `2026-11-16 06:47:24` | `-75.30` | `` | `1` |
| 21 | `2026-11-16 14:47:24` | `2026-11-16 06:47:24` | `-75.40` | `` | `1` |
| 22 | `2026-11-16 14:47:24` | `2026-11-16 06:47:24` | `-75.40` | `` | `1` |
| 23 | `2026-11-16 14:47:24` | `2026-11-16 06:47:24` | `-75.30` | `` | `1` |
| 24 | `2026-11-16 14:47:24` | `2026-11-16 06:47:24` | `-75.20` | `` | `1` |
| 25 | `2026-11-16 14:47:24` | `2026-11-16 06:47:24` | `-75.20` | `` | `1` |
| 26 | `2026-11-16 14:47:25` | `2026-11-16 06:47:25` | `-75.40` | `` | `1` |
| 27 | `2026-11-16 14:47:25` | `2026-11-16 06:47:25` | `-75.90` | `` | `1` |
| 28 | `2026-11-16 14:47:25` | `2026-11-16 06:47:25` | `-75.80` | `` | `1` |
| 29 | `2026-11-16 14:47:25` | `2026-11-16 06:47:25` | `-75.50` | `` | `1` |
| 30 | `2026-11-16 14:47:25` | `2026-11-16 06:47:25` | `-75.50` | `` | `1` |
| 31 | `2026-11-16 14:47:25` | `2026-11-16 06:47:25` | `-75.50` | `` | `1` |
| 32 | `2026-11-16 14:47:25` | `2026-11-16 06:47:25` | `-75.70` | `` | `1` |
| 33 | `2026-11-16 14:47:25` | `2026-11-16 06:47:25` | `-75.70` | `` | `1` |
| 34 | `2026-11-16 14:47:26` | `2026-11-16 06:47:26` | `-76.30` | `` | `1` |
| 35 | `2026-11-16 14:47:26` | `2026-11-16 06:47:26` | `-75.80` | `` | `1` |
| 36 | `2026-11-16 14:47:26` | `2026-11-16 06:47:26` | `-76.50` | `` | `1` |
| 37 | `2026-11-16 14:47:26` | `2026-11-16 06:47:26` | `-75.50` | `` | `1` |
| 38 | `2026-11-16 14:47:26` | `2026-11-16 06:47:26` | `-75.80` | `` | `1` |
| 39 | `2026-11-16 14:47:26` | `2026-11-16 06:47:26` | `-76.30` | `` | `1` |
| 40 | `2026-11-16 14:47:26` | `2026-11-16 06:47:26` | `-76.30` | `` | `1` |
| 41 | `2026-11-16 14:47:26` | `2026-11-16 06:47:26` | `-75.50` | `` | `1` |
| 42 | `2026-11-16 14:47:27` | `2026-11-16 06:47:27` | `-76.20` | `` | `1` |
| 43 | `2026-11-16 14:47:27` | `2026-11-16 06:47:27` | `-76.70` | `` | `1` |
| 44 | `2026-11-16 14:47:27` | `2026-11-16 06:47:27` | `-76.60` | `` | `1` |
| 45 | `2026-11-16 14:47:27` | `2026-11-16 06:47:27` | `-76.40` | `` | `1` |
| 46 | `2026-11-16 14:47:27` | `2026-11-16 06:47:27` | `-76.10` | `` | `1` |
| 47 | `2026-11-16 14:47:28` | `2026-11-16 06:47:28` | `-75.10` | `` | `1` |
| 48 | `2026-11-16 14:47:28` | `2026-11-16 06:47:28` | `-76.00` | `` | `1` |
| 49 | `2026-11-16 14:47:28` | `2026-11-16 06:47:28` | `-75.30` | `` | `1` |
| 50 | `2026-11-16 14:47:28` | `2026-11-16 06:47:28` | `-75.90` | `` | `1` |
| 51 | `2026-11-16 14:47:28` | `2026-11-16 06:47:28` | `-75.60` | `` | `1` |
| 52 | `2026-11-16 14:47:28` | `2026-11-16 06:47:28` | `-76.20` | `` | `1` |
| 53 | `2026-11-16 14:47:28` | `2026-11-16 06:47:28` | `-75.80` | `` | `1` |
| 54 | `2026-11-16 14:47:28` | `2026-11-16 06:47:28` | `-75.00` | `` | `1` |
| 55 | `2026-11-16 14:47:29` | `2026-11-16 06:47:29` | `-75.80` | `` | `1` |
| 56 | `2026-11-16 14:47:29` | `2026-11-16 06:47:29` | `-75.80` | `` | `1` |
| 57 | `2026-11-16 14:47:29` | `2026-11-16 06:47:29` | `-75.90` | `` | `1` |
| 58 | `2026-11-16 14:47:29` | `2026-11-16 06:47:29` | `-75.70` | `` | `1` |
| 59 | `2026-11-16 14:47:29` | `2026-11-16 06:47:29` | `-75.70` | `` | `1` |
| 60 | `2026-11-16 14:47:29` | `2026-11-16 06:47:29` | `-75.80` | `` | `1` |
| 61 | `2026-11-16 14:47:29` | `2026-11-16 06:47:29` | `-75.90` | `` | `1` |
| 62 | `2026-11-16 14:47:29` | `2026-11-16 06:47:29` | `-75.80` | `` | `1` |
| 63 | `2026-11-16 14:47:30` | `2026-11-16 06:47:30` | `-75.40` | `` | `1` |
| 64 | `2026-11-16 14:47:30` | `2026-11-16 06:47:30` | `-75.90` | `` | `1` |
| 65 | `2026-11-16 14:47:30` | `2026-11-16 06:47:30` | `-75.40` | `` | `1` |
| 66 | `2026-11-16 14:47:30` | `2026-11-16 06:47:30` | `-75.90` | `` | `1` |
| 67 | `2026-11-16 14:47:30` | `2026-11-16 06:47:30` | `-75.40` | `` | `1` |
| 68 | `2026-11-16 14:47:30` | `2026-11-16 06:47:30` | `-75.40` | `` | `1` |
| 69 | `2026-11-16 14:47:30` | `2026-11-16 06:47:30` | `-75.60` | `` | `1` |
| 70 | `2026-11-16 14:47:30` | `2026-11-16 06:47:30` | `-75.70` | `` | `1` |
| 71 | `2026-11-16 14:47:30` | `2026-11-16 06:47:30` | `-75.90` | `` | `1` |
| 72 | `2026-11-16 14:47:31` | `2026-11-16 06:47:31` | `-75.30` | `` | `1` |
| 73 | `2026-11-16 14:47:31` | `2026-11-16 06:47:31` | `-75.30` | `` | `1` |
| 74 | `2026-11-16 14:47:31` | `2026-11-16 06:47:31` | `-74.90` | `` | `1` |
| 75 | `2026-11-16 14:47:31` | `2026-11-16 06:47:31` | `-75.20` | `` | `1` |
| 76 | `2026-11-16 14:47:31` | `2026-11-16 06:47:31` | `-75.40` | `` | `1` |
| 77 | `2026-11-16 14:47:31` | `2026-11-16 06:47:31` | `-75.40` | `` | `1` |
| 78 | `2026-11-16 14:47:31` | `2026-11-16 06:47:31` | `-75.60` | `` | `1` |
| 79 | `2026-11-16 14:47:32` | `2026-11-16 06:47:32` | `-75.80` | `` | `1` |
| 80 | `2026-11-16 14:47:32` | `2026-11-16 06:47:32` | `-75.50` | `` | `1` |
| 81 | `2026-11-16 14:47:32` | `2026-11-16 06:47:32` | `-75.00` | `` | `1` |
| 82 | `2026-11-16 14:47:32` | `2026-11-16 06:47:32` | `-76.10` | `` | `1` |
| 83 | `2026-11-16 14:47:32` | `2026-11-16 06:47:32` | `-76.00` | `` | `1` |
| 84 | `2026-11-16 14:47:32` | `2026-11-16 06:47:32` | `-75.50` | `` | `1` |
| 85 | `2026-11-16 14:47:32` | `2026-11-16 06:47:32` | `-75.70` | `` | `1` |
| 86 | `2026-11-16 14:47:32` | `2026-11-16 06:47:32` | `-75.40` | `` | `1` |
| 87 | `2026-11-16 14:47:33` | `2026-11-16 06:47:33` | `-75.20` | `` | `1` |
| 88 | `2026-11-16 14:47:33` | `2026-11-16 06:47:33` | `-75.20` | `` | `1` |
| 89 | `2026-11-16 14:47:33` | `2026-11-16 06:47:33` | `-75.50` | `` | `1` |
| 90 | `2026-11-16 14:47:33` | `2026-11-16 06:47:33` | `-75.30` | `` | `1` |
| 91 | `2026-11-16 14:47:33` | `2026-11-16 06:47:33` | `-74.90` | `` | `1` |
| 92 | `2026-11-16 14:47:33` | `2026-11-16 06:47:33` | `-75.40` | `` | `1` |
| 93 | `2026-11-16 14:47:33` | `2026-11-16 06:47:33` | `-74.90` | `` | `1` |
| 94 | `2026-11-16 14:47:33` | `2026-11-16 06:47:33` | `-75.60` | `` | `1` |
| 95 | `2026-11-16 14:47:33` | `2026-11-16 06:47:33` | `-75.40` | `` | `1` |
| 96 | `2026-11-16 14:47:34` | `2026-11-16 06:47:34` | `-75.20` | `` | `1` |
| 97 | `2026-11-16 14:47:34` | `2026-11-16 06:47:34` | `-74.90` | `` | `1` |
| 98 | `2026-11-16 14:47:34` | `2026-11-16 06:47:34` | `-74.70` | `` | `1` |
| 99 | `2026-11-16 14:47:34` | `2026-11-16 06:47:34` | `-74.70` | `` | `1` |
| 100 | `2026-11-16 14:47:34` | `2026-11-16 06:47:34` | `-74.80` | `` | `1` |
| 101 | `2026-11-16 14:47:34` | `2026-11-16 06:47:34` | `-75.20` | `` | `1` |
| 102 | `2026-11-16 14:47:34` | `2026-11-16 06:47:34` | `-75.10` | `` | `1` |
| 103 | `2026-11-16 14:47:34` | `2026-11-16 06:47:34` | `-75.00` | `` | `1` |
| 104 | `2026-11-16 14:47:35` | `2026-11-16 06:47:35` | `-75.20` | `` | `1` |
| 105 | `2026-11-16 14:47:35` | `2026-11-16 06:47:35` | `-75.00` | `` | `1` |
| 106 | `2026-11-16 14:47:35` | `2026-11-16 06:47:35` | `-75.00` | `` | `1` |
| 107 | `2026-11-16 14:47:35` | `2026-11-16 06:47:35` | `-75.20` | `` | `1` |
| 108 | `2026-11-16 14:47:35` | `2026-11-16 06:47:35` | `-75.00` | `` | `1` |
| 109 | `2026-11-16 14:47:35` | `2026-11-16 06:47:35` | `-75.00` | `` | `1` |
| 110 | `2026-11-16 14:47:35` | `2026-11-16 06:47:35` | `-75.40` | `` | `1` |
| 111 | `2026-11-16 14:47:35` | `2026-11-16 06:47:35` | `-75.20` | `` | `1` |
| 112 | `2026-11-16 14:47:36` | `2026-11-16 06:47:36` | `-75.30` | `` | `1` |
| 113 | `2026-11-16 14:47:36` | `2026-11-16 06:47:36` | `-75.40` | `` | `1` |
| 114 | `2026-11-16 14:47:36` | `2026-11-16 06:47:36` | `-75.00` | `` | `1` |
| 115 | `2026-11-16 14:47:36` | `2026-11-16 06:47:36` | `-75.20` | `` | `1` |
| 116 | `2026-11-16 14:47:36` | `2026-11-16 06:47:36` | `-75.30` | `` | `1` |
| 117 | `2026-11-16 14:47:36` | `2026-11-16 06:47:36` | `-75.20` | `` | `1` |
| 118 | `2026-11-16 14:47:36` | `2026-11-16 06:47:36` | `-75.30` | `` | `1` |
| 119 | `2026-11-16 14:47:36` | `2026-11-16 06:47:36` | `-75.00` | `` | `1` |
| 120 | `2026-11-16 14:47:36` | `2026-11-16 06:47:36` | `-75.30` | `` | `1` |
| 121 | `2026-11-16 14:47:37` | `2026-11-16 06:47:37` | `-75.40` | `` | `1` |
| 122 | `2026-11-16 14:47:37` | `2026-11-16 06:47:37` | `-75.40` | `` | `1` |
| 123 | `2026-11-16 14:47:37` | `2026-11-16 06:47:37` | `-75.50` | `` | `1` |
| 124 | `2026-11-16 14:47:37` | `2026-11-16 06:47:37` | `-75.50` | `` | `1` |
| 125 | `2026-11-16 14:47:37` | `2026-11-16 06:47:37` | `-75.40` | `` | `1` |
| 126 | `2026-11-16 14:47:37` | `2026-11-16 06:47:37` | `-75.30` | `` | `1` |
| 127 | `2026-11-16 14:47:37` | `2026-11-16 06:47:37` | `-75.40` | `` | `1` |
| 128 | `2026-11-16 14:47:37` | `2026-11-16 06:47:37` | `-75.40` | `` | `1` |
| 129 | `2026-11-16 14:47:38` | `2026-11-16 06:47:38` | `-75.40` | `` | `1` |
| 130 | `2026-11-16 14:47:38` | `2026-11-16 06:47:38` | `-75.30` | `` | `1` |
| 131 | `2026-11-16 14:47:38` | `2026-11-16 06:47:38` | `-75.70` | `` | `1` |
| 132 | `2026-11-16 14:47:38` | `2026-11-16 06:47:38` | `-75.60` | `` | `1` |
| 133 | `2026-11-16 14:47:38` | `2026-11-16 06:47:38` | `-75.20` | `` | `1` |
| 134 | `2026-11-16 14:47:38` | `2026-11-16 06:47:38` | `-75.20` | `` | `1` |
| 135 | `2026-11-16 14:47:38` | `2026-11-16 06:47:38` | `-75.30` | `` | `1` |
| 136 | `2026-11-16 14:47:38` | `2026-11-16 06:47:38` | `-75.50` | `` | `1` |
| 137 | `2026-11-16 14:47:39` | `2026-11-16 06:47:39` | `-74.40` | `` | `1` |
| 138 | `2026-11-16 14:47:39` | `2026-11-16 06:47:39` | `-74.50` | `` | `1` |
| 139 | `2026-11-16 14:47:39` | `2026-11-16 06:47:39` | `-74.40` | `` | `1` |
| 140 | `2026-11-16 14:47:39` | `2026-11-16 06:47:39` | `-74.70` | `` | `1` |
| 141 | `2026-11-16 14:47:39` | `2026-11-16 06:47:39` | `-74.80` | `` | `1` |
| 142 | `2026-11-16 14:47:39` | `2026-11-16 06:47:39` | `-74.30` | `` | `1` |
| 143 | `2026-11-16 14:47:39` | `2026-11-16 06:47:39` | `-74.60` | `` | `1` |
| 144 | `2026-11-16 14:47:39` | `2026-11-16 06:47:39` | `-74.20` | `` | `1` |
| 145 | `2026-11-16 14:47:40` | `2026-11-16 06:47:40` | `-74.40` | `` | `1` |
| 146 | `2026-11-16 14:47:40` | `2026-11-16 06:47:40` | `-74.70` | `` | `1` |
| 147 | `2026-11-16 14:47:40` | `2026-11-16 06:47:40` | `-74.50` | `` | `1` |
| 148 | `2026-11-16 14:47:40` | `2026-11-16 06:47:40` | `-74.40` | `` | `1` |
| 149 | `2026-11-16 14:47:40` | `2026-11-16 06:47:40` | `-74.20` | `` | `1` |
| 150 | `2026-11-16 14:47:40` | `2026-11-16 06:47:40` | `-74.80` | `` | `1` |
| 151 | `2026-11-16 14:47:40` | `2026-11-16 06:47:40` | `-74.90` | `` | `1` |
| 152 | `2026-11-16 14:47:40` | `2026-11-16 06:47:40` | `-74.50` | `` | `1` |
| 153 | `2026-11-16 14:47:41` | `2026-11-16 06:47:41` | `-74.50` | `` | `1` |
| 154 | `2026-11-16 14:47:41` | `2026-11-16 06:47:41` | `-74.60` | `` | `1` |
| 155 | `2026-11-16 14:47:41` | `2026-11-16 06:47:41` | `-74.40` | `` | `1` |
| 156 | `2026-11-16 14:47:41` | `2026-11-16 06:47:41` | `-74.70` | `` | `1` |
| 157 | `2026-11-16 14:47:41` | `2026-11-16 06:47:41` | `-74.60` | `` | `1` |
| 158 | `2026-11-16 14:47:41` | `2026-11-16 06:47:41` | `-74.40` | `` | `1` |
| 159 | `2026-11-16 14:47:41` | `2026-11-16 06:47:41` | `-74.90` | `` | `1` |
| 160 | `2026-11-16 14:47:41` | `2026-11-16 06:47:41` | `-74.30` | `` | `1` |
| 161 | `2026-11-16 14:47:41` | `2026-11-16 06:47:41` | `-74.20` | `` | `1` |
| 162 | `2026-11-16 14:47:42` | `2026-11-16 06:47:42` | `-74.40` | `` | `1` |
| 163 | `2026-11-16 14:47:42` | `2026-11-16 06:47:42` | `-74.50` | `` | `1` |
| 164 | `2026-11-16 14:47:42` | `2026-11-16 06:47:42` | `-74.30` | `` | `1` |
| 165 | `2026-11-16 14:47:42` | `2026-11-16 06:47:42` | `-74.30` | `` | `1` |
| 166 | `2026-11-16 14:47:42` | `2026-11-16 06:47:42` | `-74.00` | `` | `1` |
| 167 | `2026-11-16 14:47:42` | `2026-11-16 06:47:42` | `-74.40` | `` | `1` |
| 168 | `2026-11-16 14:47:42` | `2026-11-16 06:47:42` | `-74.40` | `` | `1` |
| 169 | `2026-11-16 14:47:42` | `2026-11-16 06:47:42` | `-74.00` | `` | `1` |
| 170 | `2026-11-16 14:47:43` | `2026-11-16 06:47:43` | `-74.90` | `` | `1` |
| 171 | `2026-11-16 14:47:43` | `2026-11-16 06:47:43` | `-74.60` | `` | `1` |
| 172 | `2026-11-16 14:47:43` | `2026-11-16 06:47:43` | `-74.20` | `` | `1` |
| 173 | `2026-11-16 14:47:43` | `2026-11-16 06:47:43` | `-74.60` | `` | `1` |
| 174 | `2026-11-16 14:47:43` | `2026-11-16 06:47:43` | `-74.80` | `` | `1` |
| 175 | `2026-11-16 14:47:43` | `2026-11-16 06:47:43` | `-74.60` | `` | `1` |
| 176 | `2026-11-16 14:47:43` | `2026-11-16 06:47:43` | `-74.70` | `` | `1` |
| 177 | `2026-11-16 14:47:43` | `2026-11-16 06:47:43` | `-74.50` | `` | `1` |
| 178 | `2026-11-16 14:47:44` | `2026-11-16 06:47:44` | `-73.90` | `` | `1` |
| 179 | `2026-11-16 14:47:44` | `2026-11-16 06:47:44` | `-73.90` | `` | `1` |
| 180 | `2026-11-16 14:47:44` | `2026-11-16 06:47:44` | `-76.10` | `` | `1` |
| 181 | `2026-11-16 14:47:44` | `2026-11-16 06:47:44` | `-74.20` | `` | `1` |
| 182 | `2026-11-16 14:47:44` | `2026-11-16 06:47:44` | `-76.30` | `` | `1` |
| 183 | `2026-11-16 14:47:44` | `2026-11-16 06:47:44` | `-78.10` | `` | `1` |
| 184 | `2026-11-16 14:47:45` | `2026-11-16 06:47:45` | `-74.10` | `` | `1` |
| 185 | `2026-11-16 14:47:45` | `2026-11-16 06:47:45` | `-74.20` | `` | `1` |
| 186 | `2026-11-16 14:47:45` | `2026-11-16 06:47:45` | `-73.90` | `` | `1` |
| 187 | `2026-11-16 14:47:45` | `2026-11-16 06:47:45` | `-74.00` | `` | `1` |
| 188 | `2026-11-16 14:47:45` | `2026-11-16 06:47:45` | `-73.80` | `` | `1` |
| 189 | `2026-11-16 14:47:45` | `2026-11-16 06:47:45` | `-74.10` | `` | `1` |
| 190 | `2026-11-16 14:47:45` | `2026-11-16 06:47:45` | `-73.90` | `` | `1` |
| 191 | `2026-11-16 14:47:45` | `2026-11-16 06:47:45` | `-73.80` | `` | `1` |
| 192 | `2026-11-16 14:47:45` | `2026-11-16 06:47:45` | `-74.00` | `` | `1` |
| 193 | `2026-11-16 14:47:46` | `2026-11-16 06:47:46` | `-74.40` | `` | `1` |
| 194 | `2026-11-16 14:47:46` | `2026-11-16 06:47:46` | `-74.40` | `` | `1` |
| 195 | `2026-11-16 14:47:46` | `2026-11-16 06:47:46` | `-74.00` | `` | `1` |
| 196 | `2026-11-16 14:47:46` | `2026-11-16 06:47:46` | `-74.00` | `` | `1` |
| 197 | `2026-11-16 14:47:46` | `2026-11-16 06:47:46` | `-74.10` | `` | `1` |
| 198 | `2026-11-16 14:47:46` | `2026-11-16 06:47:46` | `-73.90` | `` | `1` |
| 199 | `2026-11-16 14:47:46` | `2026-11-16 06:47:46` | `-74.10` | `` | `1` |
| 200 | `2026-11-16 14:47:46` | `2026-11-16 06:47:46` | `-74.10` | `` | `1` |
| 201 | `2026-11-16 14:47:47` | `2026-11-16 06:47:47` | `-74.30` | `` | `1` |
| 202 | `2026-11-16 14:47:47` | `2026-11-16 06:47:47` | `-73.90` | `` | `1` |
| 203 | `2026-11-16 14:47:47` | `2026-11-16 06:47:47` | `-74.20` | `` | `1` |
| 204 | `2026-11-16 14:47:47` | `2026-11-16 06:47:47` | `-74.00` | `` | `1` |
| 205 | `2026-11-16 14:47:47` | `2026-11-16 06:47:47` | `-73.80` | `` | `1` |
| 206 | `2026-11-16 14:47:47` | `2026-11-16 06:47:47` | `-74.30` | `` | `1` |
| 207 | `2026-11-16 14:47:47` | `2026-11-16 06:47:47` | `-74.00` | `` | `1` |
| 208 | `2026-11-16 14:47:47` | `2026-11-16 06:47:47` | `-73.80` | `` | `1` |
| 209 | `2026-11-16 14:47:47` | `2026-11-16 06:47:47` | `-73.90` | `` | `1` |
| 210 | `2026-11-16 14:47:48` | `2026-11-16 06:47:48` | `-74.00` | `` | `1` |
| 211 | `2026-11-16 14:47:48` | `2026-11-16 06:47:48` | `-74.00` | `` | `1` |
| 212 | `2026-11-16 14:47:48` | `2026-11-16 06:47:48` | `-74.00` | `` | `1` |
| 213 | `2026-11-16 14:47:48` | `2026-11-16 06:47:48` | `-74.00` | `` | `1` |
| 214 | `2026-11-16 14:47:48` | `2026-11-16 06:47:48` | `-73.90` | `` | `1` |
| 215 | `2026-11-16 14:47:48` | `2026-11-16 06:47:48` | `-73.90` | `` | `1` |
| 216 | `2026-11-16 14:47:48` | `2026-11-16 06:47:48` | `-74.10` | `` | `1` |
| 217 | `2026-11-16 14:47:48` | `2026-11-16 06:47:48` | `-74.00` | `` | `1` |
| 218 | `2026-11-16 14:47:49` | `2026-11-16 06:47:49` | `-73.90` | `` | `1` |
| 219 | `2026-11-16 14:47:49` | `2026-11-16 06:47:49` | `-73.90` | `` | `1` |
| 220 | `2026-11-16 14:47:49` | `2026-11-16 06:47:49` | `-74.20` | `` | `1` |
| 221 | `2026-11-16 14:47:49` | `2026-11-16 06:47:49` | `-74.00` | `` | `1` |
| 222 | `2026-11-16 14:47:49` | `2026-11-16 06:47:49` | `-74.00` | `` | `1` |
| 223 | `2026-11-16 14:47:49` | `2026-11-16 06:47:49` | `-74.30` | `` | `1` |
| 224 | `2026-11-16 14:47:49` | `2026-11-16 06:47:49` | `-74.10` | `` | `1` |
| 225 | `2026-11-16 14:47:49` | `2026-11-16 06:47:49` | `-73.90` | `` | `1` |
| 226 | `2026-11-16 14:47:50` | `2026-11-16 06:47:50` | `-74.20` | `` | `1` |
| 227 | `2026-11-16 14:47:50` | `2026-11-16 06:47:50` | `-73.70` | `` | `1` |
| 228 | `2026-11-16 14:47:50` | `2026-11-16 06:47:50` | `-74.30` | `` | `1` |
| 229 | `2026-11-16 14:47:50` | `2026-11-16 06:47:50` | `-74.10` | `` | `1` |
| 230 | `2026-11-16 14:47:50` | `2026-11-16 06:47:50` | `-73.70` | `` | `1` |
| 231 | `2026-11-16 14:47:50` | `2026-11-16 06:47:50` | `-73.50` | `` | `1` |
| 232 | `2026-11-16 14:47:50` | `2026-11-16 06:47:50` | `-73.90` | `` | `1` |
| 233 | `2026-11-16 14:47:50` | `2026-11-16 06:47:50` | `-74.00` | `` | `1` |
| 234 | `2026-11-16 14:47:50` | `2026-11-16 06:47:50` | `-74.00` | `` | `1` |
| 235 | `2026-11-16 14:47:51` | `2026-11-16 06:47:51` | `-74.20` | `` | `1` |
| 236 | `2026-11-16 14:47:51` | `2026-11-16 06:47:51` | `-74.10` | `` | `1` |
| 237 | `2026-11-16 14:47:51` | `2026-11-16 06:47:51` | `-73.90` | `` | `1` |
| 238 | `2026-11-16 14:47:51` | `2026-11-16 06:47:51` | `-74.00` | `` | `1` |
| 239 | `2026-11-16 14:47:51` | `2026-11-16 06:47:51` | `-74.00` | `` | `1` |
| 240 | `2026-11-16 14:47:51` | `2026-11-16 06:47:51` | `-74.00` | `` | `1` |
| 241 | `2026-11-16 14:47:51` | `2026-11-16 06:47:51` | `-74.00` | `` | `1` |
| 242 | `2026-11-16 14:47:51` | `2026-11-16 06:47:51` | `-74.20` | `` | `1` |
| 243 | `2026-11-16 14:47:52` | `2026-11-16 06:47:52` | `-74.80` | `` | `1` |
| 244 | `2026-11-16 14:47:52` | `2026-11-16 06:47:52` | `-75.00` | `` | `1` |
| 245 | `2026-11-16 14:47:52` | `2026-11-16 06:47:52` | `-74.80` | `` | `1` |
| 246 | `2026-11-16 14:47:52` | `2026-11-16 06:47:52` | `-74.00` | `` | `1` |
| 247 | `2026-11-16 14:47:52` | `2026-11-16 06:47:52` | `-73.90` | `` | `1` |
| 248 | `2026-11-16 14:47:52` | `2026-11-16 06:47:52` | `-74.40` | `` | `1` |
| 249 | `2026-11-16 14:47:52` | `2026-11-16 06:47:52` | `-74.90` | `` | `1` |
| 250 | `2026-11-16 14:47:52` | `2026-11-16 06:47:52` | `-74.20` | `` | `1` |
| 251 | `2026-11-16 14:47:53` | `2026-11-16 06:47:53` | `-74.20` | `` | `1` |
| 252 | `2026-11-16 14:47:53` | `2026-11-16 06:47:53` | `-74.50` | `` | `1` |
| 253 | `2026-11-16 14:47:53` | `2026-11-16 06:47:53` | `-74.70` | `` | `1` |
| 254 | `2026-11-16 14:47:53` | `2026-11-16 06:47:53` | `-74.40` | `` | `1` |
| 255 | `2026-11-16 14:47:53` | `2026-11-16 06:47:53` | `-74.50` | `` | `1` |
| 256 | `2026-11-16 14:47:53` | `2026-11-16 06:47:53` | `-74.50` | `` | `1` |
| 257 | `2026-11-16 14:47:53` | `2026-11-16 06:47:53` | `-74.50` | `` | `1` |
| 258 | `2026-11-16 14:47:53` | `2026-11-16 06:47:53` | `-74.30` | `` | `1` |
| 259 | `2026-11-16 14:47:53` | `2026-11-16 06:47:53` | `-74.30` | `` | `1` |
| 260 | `2026-11-16 14:47:54` | `2026-11-16 06:47:54` | `-74.20` | `` | `1` |
| 261 | `2026-11-16 14:47:54` | `2026-11-16 06:47:54` | `-73.90` | `` | `1` |
| 262 | `2026-11-16 14:47:54` | `2026-11-16 06:47:54` | `-74.40` | `` | `1` |
| 263 | `2026-11-16 14:47:54` | `2026-11-16 06:47:54` | `-74.00` | `` | `1` |
| 264 | `2026-11-16 14:47:54` | `2026-11-16 06:47:54` | `-74.00` | `` | `1` |
| 265 | `2026-11-16 14:47:54` | `2026-11-16 06:47:54` | `-74.40` | `` | `1` |
| 266 | `2026-11-16 14:47:54` | `2026-11-16 06:47:54` | `-74.40` | `` | `1` |
| 267 | `2026-11-16 14:47:54` | `2026-11-16 06:47:54` | `-73.90` | `` | `1` |
| 268 | `2026-11-16 14:47:55` | `2026-11-16 06:47:55` | `-74.00` | `` | `1` |
| 269 | `2026-11-16 14:47:55` | `2026-11-16 06:47:55` | `-73.90` | `` | `1` |
| 270 | `2026-11-16 14:47:55` | `2026-11-16 06:47:55` | `-73.90` | `` | `1` |
| 271 | `2026-11-16 14:47:55` | `2026-11-16 06:47:55` | `-73.90` | `` | `1` |
| 272 | `2026-11-16 14:47:55` | `2026-11-16 06:47:55` | `-74.00` | `` | `1` |
| 273 | `2026-11-16 14:47:55` | `2026-11-16 06:47:55` | `-73.70` | `` | `1` |
| 274 | `2026-11-16 14:47:55` | `2026-11-16 06:47:55` | `-74.00` | `` | `1` |
| 275 | `2026-11-16 14:47:55` | `2026-11-16 06:47:55` | `-74.10` | `` | `1` |
| 276 | `2026-11-16 14:47:55` | `2026-11-16 06:47:55` | `-74.00` | `` | `1` |

</details>

<details>
<summary><b>T2</b> [UJI_PREDIKSI_1D] — Uji Prediksi 2 (diam di 2,50 m) | 14:48:57–14:49:12 WITA | N = 130 | tmean = -74.49 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:48:57` | `2026-11-16 06:48:57` | `-74.40` | `` | `1` |
| 2 | `2026-11-16 14:48:57` | `2026-11-16 06:48:57` | `-74.40` | `` | `1` |
| 3 | `2026-11-16 14:48:57` | `2026-11-16 06:48:57` | `-74.40` | `` | `1` |
| 4 | `2026-11-16 14:48:57` | `2026-11-16 06:48:57` | `-74.70` | `` | `1` |
| 5 | `2026-11-16 14:48:57` | `2026-11-16 06:48:57` | `-74.40` | `` | `1` |
| 6 | `2026-11-16 14:48:57` | `2026-11-16 06:48:57` | `-74.30` | `` | `1` |
| 7 | `2026-11-16 14:48:57` | `2026-11-16 06:48:57` | `-74.20` | `` | `1` |
| 8 | `2026-11-16 14:48:57` | `2026-11-16 06:48:57` | `-74.50` | `` | `1` |
| 9 | `2026-11-16 14:48:58` | `2026-11-16 06:48:58` | `-71.50` | `` | `1` |
| 10 | `2026-11-16 14:48:58` | `2026-11-16 06:48:58` | `-71.50` | `` | `1` |
| 11 | `2026-11-16 14:48:58` | `2026-11-16 06:48:58` | `-75.60` | `` | `1` |
| 12 | `2026-11-16 14:48:58` | `2026-11-16 06:48:58` | `-76.00` | `` | `1` |
| 13 | `2026-11-16 14:48:58` | `2026-11-16 06:48:58` | `-74.20` | `` | `1` |
| 14 | `2026-11-16 14:48:58` | `2026-11-16 06:48:58` | `-74.50` | `` | `1` |
| 15 | `2026-11-16 14:48:58` | `2026-11-16 06:48:58` | `-75.90` | `` | `1` |
| 16 | `2026-11-16 14:48:59` | `2026-11-16 06:48:59` | `-75.20` | `` | `1` |
| 17 | `2026-11-16 14:48:59` | `2026-11-16 06:48:59` | `-75.30` | `` | `1` |
| 18 | `2026-11-16 14:48:59` | `2026-11-16 06:48:59` | `-75.20` | `` | `1` |
| 19 | `2026-11-16 14:48:59` | `2026-11-16 06:48:59` | `-75.40` | `` | `1` |
| 20 | `2026-11-16 14:48:59` | `2026-11-16 06:48:59` | `-75.20` | `` | `1` |
| 21 | `2026-11-16 14:48:59` | `2026-11-16 06:48:59` | `-75.10` | `` | `1` |
| 22 | `2026-11-16 14:48:59` | `2026-11-16 06:48:59` | `-75.20` | `` | `1` |
| 23 | `2026-11-16 14:48:59` | `2026-11-16 06:48:59` | `-74.90` | `` | `1` |
| 24 | `2026-11-16 14:49:00` | `2026-11-16 06:49:00` | `-75.00` | `` | `1` |
| 25 | `2026-11-16 14:49:00` | `2026-11-16 06:49:00` | `-74.60` | `` | `1` |
| 26 | `2026-11-16 14:49:00` | `2026-11-16 06:49:00` | `-74.40` | `` | `1` |
| 27 | `2026-11-16 14:49:00` | `2026-11-16 06:49:00` | `-74.90` | `` | `1` |
| 28 | `2026-11-16 14:49:00` | `2026-11-16 06:49:00` | `-74.80` | `` | `1` |
| 29 | `2026-11-16 14:49:00` | `2026-11-16 06:49:00` | `-74.70` | `` | `1` |
| 30 | `2026-11-16 14:49:00` | `2026-11-16 06:49:00` | `-74.90` | `` | `1` |
| 31 | `2026-11-16 14:49:00` | `2026-11-16 06:49:00` | `-75.10` | `` | `1` |
| 32 | `2026-11-16 14:49:01` | `2026-11-16 06:49:01` | `-74.60` | `` | `1` |
| 33 | `2026-11-16 14:49:01` | `2026-11-16 06:49:01` | `-74.60` | `` | `1` |
| 34 | `2026-11-16 14:49:01` | `2026-11-16 06:49:01` | `-74.70` | `` | `1` |
| 35 | `2026-11-16 14:49:01` | `2026-11-16 06:49:01` | `-72.40` | `` | `1` |
| 36 | `2026-11-16 14:49:01` | `2026-11-16 06:49:01` | `-74.70` | `` | `1` |
| 37 | `2026-11-16 14:49:01` | `2026-11-16 06:49:01` | `-74.60` | `` | `1` |
| 38 | `2026-11-16 14:49:01` | `2026-11-16 06:49:01` | `-74.60` | `` | `1` |
| 39 | `2026-11-16 14:49:01` | `2026-11-16 06:49:01` | `-74.50` | `` | `1` |
| 40 | `2026-11-16 14:49:01` | `2026-11-16 06:49:01` | `-74.70` | `` | `1` |
| 41 | `2026-11-16 14:49:02` | `2026-11-16 06:49:02` | `-69.90` | `` | `1` |
| 42 | `2026-11-16 14:49:02` | `2026-11-16 06:49:02` | `-73.80` | `` | `1` |
| 43 | `2026-11-16 14:49:02` | `2026-11-16 06:49:02` | `-73.70` | `` | `1` |
| 44 | `2026-11-16 14:49:02` | `2026-11-16 06:49:02` | `-74.70` | `` | `1` |
| 45 | `2026-11-16 14:49:02` | `2026-11-16 06:49:02` | `-73.90` | `` | `1` |
| 46 | `2026-11-16 14:49:02` | `2026-11-16 06:49:02` | `-73.80` | `` | `1` |
| 47 | `2026-11-16 14:49:03` | `2026-11-16 06:49:03` | `-73.60` | `` | `1` |
| 48 | `2026-11-16 14:49:03` | `2026-11-16 06:49:03` | `-73.90` | `` | `1` |
| 49 | `2026-11-16 14:49:03` | `2026-11-16 06:49:03` | `-73.80` | `` | `1` |
| 50 | `2026-11-16 14:49:03` | `2026-11-16 06:49:03` | `-74.00` | `` | `1` |
| 51 | `2026-11-16 14:49:03` | `2026-11-16 06:49:03` | `-73.80` | `` | `1` |
| 52 | `2026-11-16 14:49:03` | `2026-11-16 06:49:03` | `-73.60` | `` | `1` |
| 53 | `2026-11-16 14:49:03` | `2026-11-16 06:49:03` | `-73.50` | `` | `1` |
| 54 | `2026-11-16 14:49:03` | `2026-11-16 06:49:03` | `-73.90` | `` | `1` |
| 55 | `2026-11-16 14:49:04` | `2026-11-16 06:49:04` | `-73.90` | `` | `1` |
| 56 | `2026-11-16 14:49:04` | `2026-11-16 06:49:04` | `-73.80` | `` | `1` |
| 57 | `2026-11-16 14:49:04` | `2026-11-16 06:49:04` | `-74.00` | `` | `1` |
| 58 | `2026-11-16 14:49:04` | `2026-11-16 06:49:04` | `-73.70` | `` | `1` |
| 59 | `2026-11-16 14:49:04` | `2026-11-16 06:49:04` | `-74.20` | `` | `1` |
| 60 | `2026-11-16 14:49:04` | `2026-11-16 06:49:04` | `-73.60` | `` | `1` |
| 61 | `2026-11-16 14:49:04` | `2026-11-16 06:49:04` | `-74.10` | `` | `1` |
| 62 | `2026-11-16 14:49:04` | `2026-11-16 06:49:04` | `-73.70` | `` | `1` |
| 63 | `2026-11-16 14:49:04` | `2026-11-16 06:49:04` | `-73.60` | `` | `1` |
| 64 | `2026-11-16 14:49:05` | `2026-11-16 06:49:05` | `-73.40` | `` | `1` |
| 65 | `2026-11-16 14:49:05` | `2026-11-16 06:49:05` | `-74.00` | `` | `1` |
| 66 | `2026-11-16 14:49:05` | `2026-11-16 06:49:05` | `-73.80` | `` | `1` |
| 67 | `2026-11-16 14:49:05` | `2026-11-16 06:49:05` | `-74.00` | `` | `1` |
| 68 | `2026-11-16 14:49:05` | `2026-11-16 06:49:05` | `-73.90` | `` | `1` |
| 69 | `2026-11-16 14:49:05` | `2026-11-16 06:49:05` | `-73.80` | `` | `1` |
| 70 | `2026-11-16 14:49:05` | `2026-11-16 06:49:05` | `-73.60` | `` | `1` |
| 71 | `2026-11-16 14:49:05` | `2026-11-16 06:49:05` | `-73.40` | `` | `1` |
| 72 | `2026-11-16 14:49:06` | `2026-11-16 06:49:06` | `-73.70` | `` | `1` |
| 73 | `2026-11-16 14:49:06` | `2026-11-16 06:49:06` | `-73.80` | `` | `1` |
| 74 | `2026-11-16 14:49:06` | `2026-11-16 06:49:06` | `-73.80` | `` | `1` |
| 75 | `2026-11-16 14:49:06` | `2026-11-16 06:49:06` | `-74.20` | `` | `1` |
| 76 | `2026-11-16 14:49:06` | `2026-11-16 06:49:06` | `-74.00` | `` | `1` |
| 77 | `2026-11-16 14:49:06` | `2026-11-16 06:49:06` | `-73.70` | `` | `1` |
| 78 | `2026-11-16 14:49:06` | `2026-11-16 06:49:06` | `-74.10` | `` | `1` |
| 79 | `2026-11-16 14:49:06` | `2026-11-16 06:49:06` | `-73.80` | `` | `1` |
| 80 | `2026-11-16 14:49:07` | `2026-11-16 06:49:07` | `-74.00` | `` | `1` |
| 81 | `2026-11-16 14:49:07` | `2026-11-16 06:49:07` | `-73.70` | `` | `1` |
| 82 | `2026-11-16 14:49:07` | `2026-11-16 06:49:07` | `-74.30` | `` | `1` |
| 83 | `2026-11-16 14:49:07` | `2026-11-16 06:49:07` | `-74.10` | `` | `1` |
| 84 | `2026-11-16 14:49:07` | `2026-11-16 06:49:07` | `-73.80` | `` | `1` |
| 85 | `2026-11-16 14:49:07` | `2026-11-16 06:49:07` | `-73.90` | `` | `1` |
| 86 | `2026-11-16 14:49:07` | `2026-11-16 06:49:07` | `-73.90` | `` | `1` |
| 87 | `2026-11-16 14:49:07` | `2026-11-16 06:49:07` | `-74.20` | `` | `1` |
| 88 | `2026-11-16 14:49:07` | `2026-11-16 06:49:07` | `-74.40` | `` | `1` |
| 89 | `2026-11-16 14:49:08` | `2026-11-16 06:49:08` | `-73.70` | `` | `1` |
| 90 | `2026-11-16 14:49:08` | `2026-11-16 06:49:08` | `-73.90` | `` | `1` |
| 91 | `2026-11-16 14:49:08` | `2026-11-16 06:49:08` | `-73.90` | `` | `1` |
| 92 | `2026-11-16 14:49:08` | `2026-11-16 06:49:08` | `-74.10` | `` | `1` |
| 93 | `2026-11-16 14:49:08` | `2026-11-16 06:49:08` | `-73.50` | `` | `1` |
| 94 | `2026-11-16 14:49:08` | `2026-11-16 06:49:08` | `-74.10` | `` | `1` |
| 95 | `2026-11-16 14:49:08` | `2026-11-16 06:49:08` | `-73.80` | `` | `1` |
| 96 | `2026-11-16 14:49:08` | `2026-11-16 06:49:08` | `-74.00` | `` | `1` |
| 97 | `2026-11-16 14:49:09` | `2026-11-16 06:49:09` | `-75.40` | `` | `1` |
| 98 | `2026-11-16 14:49:09` | `2026-11-16 06:49:09` | `-76.00` | `` | `1` |
| 99 | `2026-11-16 14:49:09` | `2026-11-16 06:49:09` | `-73.90` | `` | `1` |
| 100 | `2026-11-16 14:49:09` | `2026-11-16 06:49:09` | `-75.40` | `` | `1` |
| 101 | `2026-11-16 14:49:09` | `2026-11-16 06:49:09` | `-75.50` | `` | `1` |
| 102 | `2026-11-16 14:49:09` | `2026-11-16 06:49:09` | `-75.60` | `` | `1` |
| 103 | `2026-11-16 14:49:09` | `2026-11-16 06:49:09` | `-75.60` | `` | `1` |
| 104 | `2026-11-16 14:49:09` | `2026-11-16 06:49:09` | `-75.20` | `` | `1` |
| 105 | `2026-11-16 14:49:09` | `2026-11-16 06:49:09` | `-75.10` | `` | `1` |
| 106 | `2026-11-16 14:49:10` | `2026-11-16 06:49:10` | `-75.40` | `` | `1` |
| 107 | `2026-11-16 14:49:10` | `2026-11-16 06:49:10` | `-75.80` | `` | `1` |
| 108 | `2026-11-16 14:49:10` | `2026-11-16 06:49:10` | `-75.60` | `` | `1` |
| 109 | `2026-11-16 14:49:10` | `2026-11-16 06:49:10` | `-75.60` | `` | `1` |
| 110 | `2026-11-16 14:49:10` | `2026-11-16 06:49:10` | `-75.70` | `` | `1` |
| 111 | `2026-11-16 14:49:10` | `2026-11-16 06:49:10` | `-75.80` | `` | `1` |
| 112 | `2026-11-16 14:49:10` | `2026-11-16 06:49:10` | `-75.50` | `` | `1` |
| 113 | `2026-11-16 14:49:10` | `2026-11-16 06:49:10` | `-75.90` | `` | `1` |
| 114 | `2026-11-16 14:49:11` | `2026-11-16 06:49:11` | `-75.50` | `` | `1` |
| 115 | `2026-11-16 14:49:11` | `2026-11-16 06:49:11` | `-75.80` | `` | `1` |
| 116 | `2026-11-16 14:49:11` | `2026-11-16 06:49:11` | `-75.40` | `` | `1` |
| 117 | `2026-11-16 14:49:11` | `2026-11-16 06:49:11` | `-75.40` | `` | `1` |
| 118 | `2026-11-16 14:49:11` | `2026-11-16 06:49:11` | `-75.70` | `` | `1` |
| 119 | `2026-11-16 14:49:11` | `2026-11-16 06:49:11` | `-75.40` | `` | `1` |
| 120 | `2026-11-16 14:49:11` | `2026-11-16 06:49:11` | `-75.60` | `` | `1` |
| 121 | `2026-11-16 14:49:11` | `2026-11-16 06:49:11` | `-75.20` | `` | `1` |
| 122 | `2026-11-16 14:49:12` | `2026-11-16 06:49:12` | `-75.70` | `` | `1` |
| 123 | `2026-11-16 14:49:12` | `2026-11-16 06:49:12` | `-76.30` | `` | `1` |
| 124 | `2026-11-16 14:49:12` | `2026-11-16 06:49:12` | `-75.90` | `` | `1` |
| 125 | `2026-11-16 14:49:12` | `2026-11-16 06:49:12` | `-76.00` | `` | `1` |
| 126 | `2026-11-16 14:49:12` | `2026-11-16 06:49:12` | `-75.80` | `` | `1` |
| 127 | `2026-11-16 14:49:12` | `2026-11-16 06:49:12` | `-75.80` | `` | `1` |
| 128 | `2026-11-16 14:49:12` | `2026-11-16 06:49:12` | `-75.80` | `` | `1` |
| 129 | `2026-11-16 14:49:12` | `2026-11-16 06:49:12` | `-76.30` | `` | `1` |
| 130 | `2026-11-16 14:49:12` | `2026-11-16 06:49:12` | `-76.10` | `` | `1` |

</details>

<details>
<summary><b>T3</b> [UJI_PREDIKSI_1D] — Uji Prediksi 3 (aktual ~3,25 m) | 14:54:56–14:55:11 WITA | N = 134 | tmean = -74.08 dBm</summary>

| # | Waktu (WITA) | Timestamp UTC | RSSI (dBm) | Phase Angle | Read Count |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `2026-11-16 14:54:56` | `2026-11-16 06:54:56` | `-74.00` | `` | `1` |
| 2 | `2026-11-16 14:54:56` | `2026-11-16 06:54:56` | `-74.20` | `` | `1` |
| 3 | `2026-11-16 14:54:56` | `2026-11-16 06:54:56` | `-74.00` | `` | `1` |
| 4 | `2026-11-16 14:54:56` | `2026-11-16 06:54:56` | `-74.10` | `` | `1` |
| 5 | `2026-11-16 14:54:56` | `2026-11-16 06:54:56` | `-74.00` | `` | `1` |
| 6 | `2026-11-16 14:54:56` | `2026-11-16 06:54:56` | `-74.00` | `` | `1` |
| 7 | `2026-11-16 14:54:56` | `2026-11-16 06:54:56` | `-74.10` | `` | `1` |
| 8 | `2026-11-16 14:54:56` | `2026-11-16 06:54:56` | `-74.00` | `` | `1` |
| 9 | `2026-11-16 14:54:57` | `2026-11-16 06:54:57` | `-74.10` | `` | `1` |
| 10 | `2026-11-16 14:54:57` | `2026-11-16 06:54:57` | `-74.20` | `` | `1` |
| 11 | `2026-11-16 14:54:57` | `2026-11-16 06:54:57` | `-74.10` | `` | `1` |
| 12 | `2026-11-16 14:54:57` | `2026-11-16 06:54:57` | `-74.00` | `` | `1` |
| 13 | `2026-11-16 14:54:57` | `2026-11-16 06:54:57` | `-74.10` | `` | `1` |
| 14 | `2026-11-16 14:54:57` | `2026-11-16 06:54:57` | `-74.00` | `` | `1` |
| 15 | `2026-11-16 14:54:57` | `2026-11-16 06:54:57` | `-74.10` | `` | `1` |
| 16 | `2026-11-16 14:54:57` | `2026-11-16 06:54:57` | `-74.10` | `` | `1` |
| 17 | `2026-11-16 14:54:57` | `2026-11-16 06:54:57` | `-74.10` | `` | `1` |
| 18 | `2026-11-16 14:54:58` | `2026-11-16 06:54:58` | `-74.10` | `` | `1` |
| 19 | `2026-11-16 14:54:58` | `2026-11-16 06:54:58` | `-74.20` | `` | `1` |
| 20 | `2026-11-16 14:54:58` | `2026-11-16 06:54:58` | `-74.00` | `` | `1` |
| 21 | `2026-11-16 14:54:58` | `2026-11-16 06:54:58` | `-74.10` | `` | `1` |
| 22 | `2026-11-16 14:54:58` | `2026-11-16 06:54:58` | `-74.10` | `` | `1` |
| 23 | `2026-11-16 14:54:58` | `2026-11-16 06:54:58` | `-74.10` | `` | `1` |
| 24 | `2026-11-16 14:54:58` | `2026-11-16 06:54:58` | `-74.00` | `` | `1` |
| 25 | `2026-11-16 14:54:58` | `2026-11-16 06:54:58` | `-74.10` | `` | `1` |
| 26 | `2026-11-16 14:54:59` | `2026-11-16 06:54:59` | `-74.40` | `` | `1` |
| 27 | `2026-11-16 14:54:59` | `2026-11-16 06:54:59` | `-74.20` | `` | `1` |
| 28 | `2026-11-16 14:54:59` | `2026-11-16 06:54:59` | `-74.00` | `` | `1` |
| 29 | `2026-11-16 14:54:59` | `2026-11-16 06:54:59` | `-74.60` | `` | `1` |
| 30 | `2026-11-16 14:54:59` | `2026-11-16 06:54:59` | `-74.30` | `` | `1` |
| 31 | `2026-11-16 14:54:59` | `2026-11-16 06:54:59` | `-74.10` | `` | `1` |
| 32 | `2026-11-16 14:54:59` | `2026-11-16 06:54:59` | `-74.00` | `` | `1` |
| 33 | `2026-11-16 14:54:59` | `2026-11-16 06:54:59` | `-74.50` | `` | `1` |
| 34 | `2026-11-16 14:55:00` | `2026-11-16 06:55:00` | `-73.90` | `` | `1` |
| 35 | `2026-11-16 14:55:00` | `2026-11-16 06:55:00` | `-74.00` | `` | `1` |
| 36 | `2026-11-16 14:55:00` | `2026-11-16 06:55:00` | `-74.00` | `` | `1` |
| 37 | `2026-11-16 14:55:00` | `2026-11-16 06:55:00` | `-73.90` | `` | `1` |
| 38 | `2026-11-16 14:55:00` | `2026-11-16 06:55:00` | `-73.80` | `` | `1` |
| 39 | `2026-11-16 14:55:00` | `2026-11-16 06:55:00` | `-74.00` | `` | `1` |
| 40 | `2026-11-16 14:55:00` | `2026-11-16 06:55:00` | `-73.90` | `` | `1` |
| 41 | `2026-11-16 14:55:00` | `2026-11-16 06:55:00` | `-74.00` | `` | `1` |
| 42 | `2026-11-16 14:55:00` | `2026-11-16 06:55:00` | `-74.00` | `` | `1` |
| 43 | `2026-11-16 14:55:01` | `2026-11-16 06:55:01` | `-74.00` | `` | `1` |
| 44 | `2026-11-16 14:55:01` | `2026-11-16 06:55:01` | `-74.20` | `` | `1` |
| 45 | `2026-11-16 14:55:01` | `2026-11-16 06:55:01` | `-74.20` | `` | `1` |
| 46 | `2026-11-16 14:55:01` | `2026-11-16 06:55:01` | `-74.10` | `` | `1` |
| 47 | `2026-11-16 14:55:01` | `2026-11-16 06:55:01` | `-74.20` | `` | `1` |
| 48 | `2026-11-16 14:55:01` | `2026-11-16 06:55:01` | `-74.10` | `` | `1` |
| 49 | `2026-11-16 14:55:01` | `2026-11-16 06:55:01` | `-74.10` | `` | `1` |
| 50 | `2026-11-16 14:55:01` | `2026-11-16 06:55:01` | `-74.10` | `` | `1` |
| 51 | `2026-11-16 14:55:02` | `2026-11-16 06:55:02` | `-74.10` | `` | `1` |
| 52 | `2026-11-16 14:55:02` | `2026-11-16 06:55:02` | `-74.00` | `` | `1` |
| 53 | `2026-11-16 14:55:02` | `2026-11-16 06:55:02` | `-73.90` | `` | `1` |
| 54 | `2026-11-16 14:55:02` | `2026-11-16 06:55:02` | `-74.10` | `` | `1` |
| 55 | `2026-11-16 14:55:02` | `2026-11-16 06:55:02` | `-74.30` | `` | `1` |
| 56 | `2026-11-16 14:55:02` | `2026-11-16 06:55:02` | `-74.30` | `` | `1` |
| 57 | `2026-11-16 14:55:02` | `2026-11-16 06:55:02` | `-74.00` | `` | `1` |
| 58 | `2026-11-16 14:55:02` | `2026-11-16 06:55:02` | `-74.00` | `` | `1` |
| 59 | `2026-11-16 14:55:02` | `2026-11-16 06:55:02` | `-74.10` | `` | `1` |
| 60 | `2026-11-16 14:55:03` | `2026-11-16 06:55:03` | `-74.10` | `` | `1` |
| 61 | `2026-11-16 14:55:03` | `2026-11-16 06:55:03` | `-74.00` | `` | `1` |
| 62 | `2026-11-16 14:55:03` | `2026-11-16 06:55:03` | `-73.80` | `` | `1` |
| 63 | `2026-11-16 14:55:03` | `2026-11-16 06:55:03` | `-73.80` | `` | `1` |
| 64 | `2026-11-16 14:55:03` | `2026-11-16 06:55:03` | `-73.80` | `` | `1` |
| 65 | `2026-11-16 14:55:03` | `2026-11-16 06:55:03` | `-73.90` | `` | `1` |
| 66 | `2026-11-16 14:55:03` | `2026-11-16 06:55:03` | `-73.90` | `` | `1` |
| 67 | `2026-11-16 14:55:03` | `2026-11-16 06:55:03` | `-74.10` | `` | `1` |
| 68 | `2026-11-16 14:55:04` | `2026-11-16 06:55:04` | `-74.20` | `` | `1` |
| 69 | `2026-11-16 14:55:04` | `2026-11-16 06:55:04` | `-73.80` | `` | `1` |
| 70 | `2026-11-16 14:55:04` | `2026-11-16 06:55:04` | `-74.10` | `` | `1` |
| 71 | `2026-11-16 14:55:04` | `2026-11-16 06:55:04` | `-74.10` | `` | `1` |
| 72 | `2026-11-16 14:55:04` | `2026-11-16 06:55:04` | `-73.90` | `` | `1` |
| 73 | `2026-11-16 14:55:04` | `2026-11-16 06:55:04` | `-74.10` | `` | `1` |
| 74 | `2026-11-16 14:55:04` | `2026-11-16 06:55:04` | `-74.30` | `` | `1` |
| 75 | `2026-11-16 14:55:04` | `2026-11-16 06:55:04` | `-73.90` | `` | `1` |
| 76 | `2026-11-16 14:55:05` | `2026-11-16 06:55:05` | `-74.00` | `` | `1` |
| 77 | `2026-11-16 14:55:05` | `2026-11-16 06:55:05` | `-74.10` | `` | `1` |
| 78 | `2026-11-16 14:55:05` | `2026-11-16 06:55:05` | `-74.00` | `` | `1` |
| 79 | `2026-11-16 14:55:05` | `2026-11-16 06:55:05` | `-74.20` | `` | `1` |
| 80 | `2026-11-16 14:55:05` | `2026-11-16 06:55:05` | `-73.90` | `` | `1` |
| 81 | `2026-11-16 14:55:05` | `2026-11-16 06:55:05` | `-73.90` | `` | `1` |
| 82 | `2026-11-16 14:55:05` | `2026-11-16 06:55:05` | `-73.90` | `` | `1` |
| 83 | `2026-11-16 14:55:05` | `2026-11-16 06:55:05` | `-74.00` | `` | `1` |
| 84 | `2026-11-16 14:55:05` | `2026-11-16 06:55:05` | `-74.20` | `` | `1` |
| 85 | `2026-11-16 14:55:06` | `2026-11-16 06:55:06` | `-74.20` | `` | `1` |
| 86 | `2026-11-16 14:55:06` | `2026-11-16 06:55:06` | `-74.20` | `` | `1` |
| 87 | `2026-11-16 14:55:06` | `2026-11-16 06:55:06` | `-73.70` | `` | `1` |
| 88 | `2026-11-16 14:55:06` | `2026-11-16 06:55:06` | `-74.00` | `` | `1` |
| 89 | `2026-11-16 14:55:06` | `2026-11-16 06:55:06` | `-74.10` | `` | `1` |
| 90 | `2026-11-16 14:55:06` | `2026-11-16 06:55:06` | `-74.20` | `` | `1` |
| 91 | `2026-11-16 14:55:06` | `2026-11-16 06:55:06` | `-73.90` | `` | `1` |
| 92 | `2026-11-16 14:55:06` | `2026-11-16 06:55:06` | `-74.40` | `` | `1` |
| 93 | `2026-11-16 14:55:07` | `2026-11-16 06:55:07` | `-74.20` | `` | `1` |
| 94 | `2026-11-16 14:55:07` | `2026-11-16 06:55:07` | `-74.00` | `` | `1` |
| 95 | `2026-11-16 14:55:07` | `2026-11-16 06:55:07` | `-74.00` | `` | `1` |
| 96 | `2026-11-16 14:55:07` | `2026-11-16 06:55:07` | `-74.00` | `` | `1` |
| 97 | `2026-11-16 14:55:07` | `2026-11-16 06:55:07` | `-73.90` | `` | `1` |
| 98 | `2026-11-16 14:55:07` | `2026-11-16 06:55:07` | `-74.10` | `` | `1` |
| 99 | `2026-11-16 14:55:07` | `2026-11-16 06:55:07` | `-74.10` | `` | `1` |
| 100 | `2026-11-16 14:55:07` | `2026-11-16 06:55:07` | `-74.20` | `` | `1` |
| 101 | `2026-11-16 14:55:08` | `2026-11-16 06:55:08` | `-74.20` | `` | `1` |
| 102 | `2026-11-16 14:55:08` | `2026-11-16 06:55:08` | `-74.20` | `` | `1` |
| 103 | `2026-11-16 14:55:08` | `2026-11-16 06:55:08` | `-74.30` | `` | `1` |
| 104 | `2026-11-16 14:55:08` | `2026-11-16 06:55:08` | `-74.20` | `` | `1` |
| 105 | `2026-11-16 14:55:08` | `2026-11-16 06:55:08` | `-74.30` | `` | `1` |
| 106 | `2026-11-16 14:55:08` | `2026-11-16 06:55:08` | `-74.10` | `` | `1` |
| 107 | `2026-11-16 14:55:08` | `2026-11-16 06:55:08` | `-74.00` | `` | `1` |
| 108 | `2026-11-16 14:55:08` | `2026-11-16 06:55:08` | `-74.00` | `` | `1` |
| 109 | `2026-11-16 14:55:08` | `2026-11-16 06:55:08` | `-74.10` | `` | `1` |
| 110 | `2026-11-16 14:55:09` | `2026-11-16 06:55:09` | `-74.30` | `` | `1` |
| 111 | `2026-11-16 14:55:09` | `2026-11-16 06:55:09` | `-74.20` | `` | `1` |
| 112 | `2026-11-16 14:55:09` | `2026-11-16 06:55:09` | `-74.10` | `` | `1` |
| 113 | `2026-11-16 14:55:09` | `2026-11-16 06:55:09` | `-74.10` | `` | `1` |
| 114 | `2026-11-16 14:55:09` | `2026-11-16 06:55:09` | `-74.20` | `` | `1` |
| 115 | `2026-11-16 14:55:09` | `2026-11-16 06:55:09` | `-74.30` | `` | `1` |
| 116 | `2026-11-16 14:55:09` | `2026-11-16 06:55:09` | `-74.10` | `` | `1` |
| 117 | `2026-11-16 14:55:09` | `2026-11-16 06:55:09` | `-74.20` | `` | `1` |
| 118 | `2026-11-16 14:55:10` | `2026-11-16 06:55:10` | `-74.10` | `` | `1` |
| 119 | `2026-11-16 14:55:10` | `2026-11-16 06:55:10` | `-73.80` | `` | `1` |
| 120 | `2026-11-16 14:55:10` | `2026-11-16 06:55:10` | `-74.20` | `` | `1` |
| 121 | `2026-11-16 14:55:10` | `2026-11-16 06:55:10` | `-73.90` | `` | `1` |
| 122 | `2026-11-16 14:55:10` | `2026-11-16 06:55:10` | `-74.00` | `` | `1` |
| 123 | `2026-11-16 14:55:10` | `2026-11-16 06:55:10` | `-74.10` | `` | `1` |
| 124 | `2026-11-16 14:55:10` | `2026-11-16 06:55:10` | `-74.10` | `` | `1` |
| 125 | `2026-11-16 14:55:10` | `2026-11-16 06:55:10` | `-74.10` | `` | `1` |
| 126 | `2026-11-16 14:55:10` | `2026-11-16 06:55:10` | `-74.00` | `` | `1` |
| 127 | `2026-11-16 14:55:11` | `2026-11-16 06:55:11` | `-74.00` | `` | `1` |
| 128 | `2026-11-16 14:55:11` | `2026-11-16 06:55:11` | `-74.00` | `` | `1` |
| 129 | `2026-11-16 14:55:11` | `2026-11-16 06:55:11` | `-74.40` | `` | `1` |
| 130 | `2026-11-16 14:55:11` | `2026-11-16 06:55:11` | `-74.10` | `` | `1` |
| 131 | `2026-11-16 14:55:11` | `2026-11-16 06:55:11` | `-74.20` | `` | `1` |
| 132 | `2026-11-16 14:55:11` | `2026-11-16 06:55:11` | `-74.20` | `` | `1` |
| 133 | `2026-11-16 14:55:11` | `2026-11-16 06:55:11` | `-74.30` | `` | `1` |
| 134 | `2026-11-16 14:55:11` | `2026-11-16 06:55:11` | `-73.90` | `` | `1` |

</details>

