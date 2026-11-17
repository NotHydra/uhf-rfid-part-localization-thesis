# Antena 1 — Statistik Deskriptif & *Truncated Mean* Per Segmen

> Kembali ke [Ringkasan Antena 1](README.md) | Lanjut ke [Regresi OLS Final & Evaluasi](02-regresi-ols-final-dan-evaluasi.md) | Lihat [Indeks Data Mentah](raw-data/README.md)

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

![Timeline Kronologis Kalibrasi Antena 1](../../charts/antena1_full_timeline_rssi.png)

![Distribusi RSSI Mentah dan Truncated Mean](../../charts/antena1_raw_rssi_boxplot_and_trimming.png)

### Penurunan Perhitungan Statistik Deskriptif & *Truncated Mean* Per Segmen

Seluruh angka ringkasan pada tabel di atas dihitung langsung dari data observasi mentah (`rssi_dbm`) mengikuti prosedur di `src/services/calibration.py` (`alpha = 0.20`, pemangkasan simetris `math.floor`, dan standar deviasi sampel `ddof = 1`):

1. **Jumlah Pemangkasan & Sampel Inti**: $k = \lfloor N_{\text{raw}} \times 0.20 \rfloor$, sehingga $N_{\text{trim}} = N_{\text{raw}} - 2k$.
2. **Rata-rata Aritmetika**: $\bar{r} = \frac{1}{N_{\text{raw}}} \sum_{j=1}^{N_{\text{raw}}} r_j$.
3. ***Truncated Mean* ($\alpha = 0.20$)**: Mengurutkan seluruh sampel $r_{(1)} \le r_{(2)} \le \dots \le r_{(N_{\text{raw}})}$, membuang $k$ nilai terendah dan $k$ nilai tertinggi, lalu merata-ratakan $N_{\text{trim}}$ sampel inti: $\overline{\text{RSSI}} = \frac{1}{N_{\text{trim}}} \sum_{j=k+1}^{N_{\text{raw}}-k} r_{(j)}$.
4. **Standar Deviasi Sampel**: $\sigma = \sqrt{\frac{\sum_{j=1}^{N_{\text{raw}}} (r_j - \bar{r})^2}{N_{\text{raw}} - 1}}$ (untuk $N_{\text{raw}} > 1$).

Berikut penjabaran substitusi angka langkah demi langkah (nilai antara ditampilkan 4 desimal, hasil perhitungan menggunakan presisi penuh) untuk **seluruh segmen**:

#### 1. Segmen `O1` (1.00 m — Rebah mendatar di atas flens part (13:00:00–13:01:00 WITA))
> Data mentah observasi segmen ini: [`raw-data/O1.md`](raw-data/O1.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 332 \times 0.20 \rfloor = \lfloor 66.40 \rfloor = 66$ sampel per ekor $\implies N_{\text{trim}} = 332 - 2(66) = 200$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -25314.2000\text{ dBm} \implies \bar{r} = \frac{-25314.2000}{332} = -76.2476\text{ dBm}$ (dibulatkan **`-76.25 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $66$ sampel terbawah ($\in [-81.3, -78.0]$) dan $66$ sampel teratas ($\in [-75.1, -74.3]$), rentang inti tersisa berada pada $[-78.0, -75.1]$ dBm dengan $\sum r_{\text{core}} = -15148.4000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-15148.4000}{200} = -75.7420\text{ dBm}$ (**`-75.74 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -75.60\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 843.0081\text{ dB}^2 \implies \sigma = \sqrt{\frac{843.0081}{332 - 1}} = \sqrt{2.5469} = 1.5959\text{ dB}$ (**`1.60 dB`**).

#### 2. Segmen `O2` (1.00 m — Dipegang vertikal bebas di udara (uji isolasi))
> Data mentah observasi segmen ini: [`raw-data/O2.md`](raw-data/O2.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 264 \times 0.20 \rfloor = \lfloor 52.80 \rfloor = 52$ sampel per ekor $\implies N_{\text{trim}} = 264 - 2(52) = 160$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -18115.3000\text{ dBm} \implies \bar{r} = \frac{-18115.3000}{264} = -68.6186\text{ dBm}$ (dibulatkan **`-68.62 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $52$ sampel terbawah ($\in [-82.4, -72.4]$) dan $52$ sampel teratas ($\in [-64.0, -57.7]$), rentang inti tersisa berada pada $[-72.4, -64.0]$ dBm dengan $\sum r_{\text{core}} = -10934.8000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-10934.8000}{160} = -68.3425\text{ dBm}$ (**`-68.34 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -68.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 5874.0191\text{ dB}^2 \implies \sigma = \sqrt{\frac{5874.0191}{264 - 1}} = \sqrt{22.3347} = 4.7260\text{ dB}$ (**`4.73 dB`**).

#### 3. Segmen `H1` (1.00 m — Gantung vertikal di sisi part)
> Data mentah observasi segmen ini: [`raw-data/H1.md`](raw-data/H1.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 534 \times 0.20 \rfloor = \lfloor 106.80 \rfloor = 106$ sampel per ekor $\implies N_{\text{trim}} = 534 - 2(106) = 322$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -38236.5000\text{ dBm} \implies \bar{r} = \frac{-38236.5000}{534} = -71.6039\text{ dBm}$ (dibulatkan **`-71.60 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $106$ sampel terbawah ($\in [-79.7, -74.2]$) dan $106$ sampel teratas ($\in [-69.2, -65.2]$), rentang inti tersisa berada pada $[-74.2, -69.2]$ dBm dengan $\sum r_{\text{core}} = -23042.4000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-23042.4000}{322} = -71.5602\text{ dBm}$ (**`-71.56 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -71.40\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 3289.0617\text{ dB}^2 \implies \sigma = \sqrt{\frac{3289.0617}{534 - 1}} = \sqrt{6.1708} = 2.4841\text{ dB}$ (**`2.48 dB`**).

#### 4. Segmen `H2` (1.50 m — Gantung vertikal di sisi part)
> Data mentah observasi segmen ini: [`raw-data/H2.md`](raw-data/H2.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 245 \times 0.20 \rfloor = \lfloor 49.00 \rfloor = 49$ sampel per ekor $\implies N_{\text{trim}} = 245 - 2(49) = 147$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -17767.8000\text{ dBm} \implies \bar{r} = \frac{-17767.8000}{245} = -72.5216\text{ dBm}$ (dibulatkan **`-72.52 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $49$ sampel terbawah ($\in [-76.4, -74.0]$) dan $49$ sampel teratas ($\in [-71.1, -68.2]$), rentang inti tersisa berada pada $[-74.0, -71.1]$ dBm dengan $\sum r_{\text{core}} = -10667.3000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-10667.3000}{147} = -72.5667\text{ dBm}$ (**`-72.57 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -72.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 706.2353\text{ dB}^2 \implies \sigma = \sqrt{\frac{706.2353}{245 - 1}} = \sqrt{2.8944} = 1.7013\text{ dB}$ (**`1.70 dB`**).

#### 5. Segmen `H3` (2.00 m — Gantung vertikal di sisi part)
> Data mentah observasi segmen ini: [`raw-data/H3.md`](raw-data/H3.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 232 \times 0.20 \rfloor = \lfloor 46.40 \rfloor = 46$ sampel per ekor $\implies N_{\text{trim}} = 232 - 2(46) = 140$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -17617.5000\text{ dBm} \implies \bar{r} = \frac{-17617.5000}{232} = -75.9375\text{ dBm}$ (dibulatkan **`-75.94 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $46$ sampel terbawah ($\in [-80.0, -77.2]$) dan $46$ sampel teratas ($\in [-74.5, -71.0]$), rentang inti tersisa berada pada $[-77.2, -74.5]$ dBm dengan $\sum r_{\text{core}} = -10679.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-10679.0000}{140} = -76.2786\text{ dBm}$ (**`-76.28 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -76.40\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 722.7038\text{ dB}^2 \implies \sigma = \sqrt{\frac{722.7038}{232 - 1}} = \sqrt{3.1286} = 1.7688\text{ dB}$ (**`1.77 dB`**).

#### 6. Segmen `H4` (3.00 m — Gantung vertikal di sisi part (ganti part palet))
> Data mentah observasi segmen ini: [`raw-data/H4.md`](raw-data/H4.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 154 \times 0.20 \rfloor = \lfloor 30.80 \rfloor = 30$ sampel per ekor $\implies N_{\text{trim}} = 154 - 2(30) = 94$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -11899.9000\text{ dBm} \implies \bar{r} = \frac{-11899.9000}{154} = -77.2721\text{ dBm}$ (dibulatkan **`-77.27 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $30$ sampel terbawah ($\in [-82.5, -78.6]$) dan $30$ sampel teratas ($\in [-76.2, -71.7]$), rentang inti tersisa berada pada $[-78.6, -76.2]$ dBm dengan $\sum r_{\text{core}} = -7272.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-7272.0000}{94} = -77.3617\text{ dBm}$ (**`-77.36 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.40\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 394.6699\text{ dB}^2 \implies \sigma = \sqrt{\frac{394.6699}{154 - 1}} = \sqrt{2.5795} = 1.6061\text{ dB}$ (**`1.61 dB`**).

#### 7. Segmen `H5` (4.00 m — Gantung vertikal di sisi part)
> Data mentah observasi segmen ini: [`raw-data/H5.md`](raw-data/H5.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 11 \times 0.20 \rfloor = \lfloor 2.20 \rfloor = 2$ sampel per ekor $\implies N_{\text{trim}} = 11 - 2(2) = 7$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -867.4000\text{ dBm} \implies \bar{r} = \frac{-867.4000}{11} = -78.8545\text{ dBm}$ (dibulatkan **`-78.85 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $2$ sampel terbawah ($\in [-81.0, -79.6]$) dan $2$ sampel teratas ($\in [-78.3, -77.0]$), rentang inti tersisa berada pada $[-79.6, -78.3]$ dBm dengan $\sum r_{\text{core}} = -551.5000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-551.5000}{7} = -78.7857\text{ dBm}$ (**`-78.79 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 11.5273\text{ dB}^2 \implies \sigma = \sqrt{\frac{11.5273}{11 - 1}} = \sqrt{1.1527} = 1.0737\text{ dB}$ (**`1.07 dB`**).

#### 8. Segmen `H5_RAISE` (4.00 m — Uji naik elevasi sedikit sambil vertikal)
> Data mentah observasi segmen ini: [`raw-data/H5_RAISE.md`](raw-data/H5_RAISE.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 1 \times 0.20 \rfloor = \lfloor 0.20 \rfloor = 0$ sampel per ekor $\implies N_{\text{trim}} = 1 - 2(0) = 1$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -80.9000\text{ dBm} \implies \bar{r} = \frac{-80.9000}{1} = -80.9000\text{ dBm}$ (dibulatkan **`-80.90 dBm`**).
- ***Truncated Mean* Inti**: Karena $k = 0$, seluruh $1$ sampel dipertahankan ($\sum r_{\text{core}} = -80.9000\text{ dBm}$), sehingga $\overline{\text{RSSI}} = \frac{-80.9000}{1} = -80.9000\text{ dBm}$ (**`-80.90 dBm`**).
- **Median & Standar Deviasi Sampel**: Karena $N_{\text{raw}} = 1$, Median $= -80.90\text{ dBm}$ dan $\sigma = 0.00\text{ dB}$ (pembacaan tunggal).

#### 9. Segmen `H6` (6.00 m — Uji jangkauan maksimum gantung vertikal)
> Data mentah observasi segmen ini: [`raw-data/H6.md`](raw-data/H6.md)
- Jumlah sampel $N_{\text{raw}} = 0$ (*out-of-range*, tidak ada pembacaan yang masuk ke basis data selama jendela `14:03:20–14:04:03 WITA`), sehingga seluruh statistik tidak terdefinisi (`—`).

#### 10. Segmen `F2.5_OLD` (2.50 m (awal) — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F2.5_OLD.md`](raw-data/F2.5_OLD.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 257 \times 0.20 \rfloor = \lfloor 51.40 \rfloor = 51$ sampel per ekor $\implies N_{\text{trim}} = 257 - 2(51) = 155$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -18756.3000\text{ dBm} \implies \bar{r} = \frac{-18756.3000}{257} = -72.9817\text{ dBm}$ (dibulatkan **`-72.98 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $51$ sampel terbawah ($\in [-79.7, -73.9]$) dan $51$ sampel teratas ($\in [-71.8, -67.3]$), rentang inti tersisa berada pada $[-73.9, -71.8]$ dBm dengan $\sum r_{\text{core}} = -11292.4000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-11292.4000}{155} = -72.8542\text{ dBm}$ (**`-72.85 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -72.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 717.9040\text{ dB}^2 \implies \sigma = \sqrt{\frac{717.9040}{257 - 1}} = \sqrt{2.8043} = 1.6746\text{ dB}$ (**`1.67 dB`**).

#### 11. Segmen `F1.0` (1.00 m — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F1.0.md`](raw-data/F1.0.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 286 \times 0.20 \rfloor = \lfloor 57.20 \rfloor = 57$ sampel per ekor $\implies N_{\text{trim}} = 286 - 2(57) = 172$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -20465.7000\text{ dBm} \implies \bar{r} = \frac{-20465.7000}{286} = -71.5584\text{ dBm}$ (dibulatkan **`-71.56 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $57$ sampel terbawah ($\in [-72.9, -71.9]$) dan $57$ sampel teratas ($\in [-71.1, -70.7]$), rentang inti tersisa berada pada $[-71.9, -71.1]$ dBm dengan $\sum r_{\text{core}} = -12304.8000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12304.8000}{172} = -71.5395\text{ dBm}$ (**`-71.54 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -71.50\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 58.1949\text{ dB}^2 \implies \sigma = \sqrt{\frac{58.1949}{286 - 1}} = \sqrt{0.2042} = 0.4519\text{ dB}$ (**`0.45 dB`**).

#### 12. Segmen `F1.5` (1.50 m — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F1.5.md`](raw-data/F1.5.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 281 \times 0.20 \rfloor = \lfloor 56.20 \rfloor = 56$ sampel per ekor $\implies N_{\text{trim}} = 281 - 2(56) = 169$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -20882.2000\text{ dBm} \implies \bar{r} = \frac{-20882.2000}{281} = -74.3139\text{ dBm}$ (dibulatkan **`-74.31 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $56$ sampel terbawah ($\in [-75.9, -74.5]$) dan $56$ sampel teratas ($\in [-74.2, -71.4]$), rentang inti tersisa berada pada $[-74.5, -74.2]$ dBm dengan $\sum r_{\text{core}} = -12562.8000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12562.8000}{169} = -74.3361\text{ dBm}$ (**`-74.34 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.30\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 54.8559\text{ dB}^2 \implies \sigma = \sqrt{\frac{54.8559}{281 - 1}} = \sqrt{0.1959} = 0.4426\text{ dB}$ (**`0.44 dB`**).

#### 13. Segmen `F2.0` (2.00 m — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F2.0.md`](raw-data/F2.0.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 259 \times 0.20 \rfloor = \lfloor 51.80 \rfloor = 51$ sampel per ekor $\implies N_{\text{trim}} = 259 - 2(51) = 157$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -19119.0000\text{ dBm} \implies \bar{r} = \frac{-19119.0000}{259} = -73.8185\text{ dBm}$ (dibulatkan **`-73.82 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $51$ sampel terbawah ($\in [-77.1, -75.4]$) dan $51$ sampel teratas ($\in [-72.4, -69.4]$), rentang inti tersisa berada pada $[-75.4, -72.4]$ dBm dengan $\sum r_{\text{core}} = -11617.3000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-11617.3000}{157} = -73.9955\text{ dBm}$ (**`-74.00 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.00\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 783.4110\text{ dB}^2 \implies \sigma = \sqrt{\frac{783.4110}{259 - 1}} = \sqrt{3.0365} = 1.7425\text{ dB}$ (**`1.74 dB`**).

#### 14. Segmen `F3.0` (3.00 m — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F3.0.md`](raw-data/F3.0.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 273 \times 0.20 \rfloor = \lfloor 54.60 \rfloor = 54$ sampel per ekor $\implies N_{\text{trim}} = 273 - 2(54) = 165$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -20445.4000\text{ dBm} \implies \bar{r} = \frac{-20445.4000}{273} = -74.8916\text{ dBm}$ (dibulatkan **`-74.89 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $54$ sampel terbawah ($\in [-76.2, -75.1]$) dan $54$ sampel teratas ($\in [-74.7, -73.5]$), rentang inti tersisa berada pada $[-75.1, -74.7]$ dBm dengan $\sum r_{\text{core}} = -12358.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12358.0000}{165} = -74.8970\text{ dBm}$ (**`-74.90 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 31.8906\text{ dB}^2 \implies \sigma = \sqrt{\frac{31.8906}{273 - 1}} = \sqrt{0.1172} = 0.3424\text{ dB}$ (**`0.34 dB`**).

#### 15. Segmen `F4.0` (4.00 m — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F4.0.md`](raw-data/F4.0.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 153 \times 0.20 \rfloor = \lfloor 30.60 \rfloor = 30$ sampel per ekor $\implies N_{\text{trim}} = 153 - 2(30) = 93$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -11832.3000\text{ dBm} \implies \bar{r} = \frac{-11832.3000}{153} = -77.3353\text{ dBm}$ (dibulatkan **`-77.34 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $30$ sampel terbawah ($\in [-81.2, -78.3]$) dan $30$ sampel teratas ($\in [-76.4, -75.0]$), rentang inti tersisa berada pada $[-78.3, -76.4]$ dBm dengan $\sum r_{\text{core}} = -7183.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-7183.0000}{93} = -77.2366\text{ dBm}$ (**`-77.24 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.30\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 208.6494\text{ dB}^2 \implies \sigma = \sqrt{\frac{208.6494}{153 - 1}} = \sqrt{1.3727} = 1.1716\text{ dB}$ (**`1.17 dB`**).

#### 16. Segmen `T1` (Uji Prediksi 1 (aktual ~1,75 m))
> Data mentah observasi segmen ini: [`raw-data/T1.md`](raw-data/T1.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 132 \times 0.20 \rfloor = \lfloor 26.40 \rfloor = 26$ sampel per ekor $\implies N_{\text{trim}} = 132 - 2(26) = 80$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -9833.3000\text{ dBm} \implies \bar{r} = \frac{-9833.3000}{132} = -74.4947\text{ dBm}$ (dibulatkan **`-74.49 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $26$ sampel terbawah ($\in [-75.5, -74.8]$) dan $26$ sampel teratas ($\in [-74.3, -72.6]$), rentang inti tersisa berada pada $[-74.8, -74.3]$ dBm dengan $\sum r_{\text{core}} = -5963.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-5963.6000}{80} = -74.5450\text{ dBm}$ (**`-74.55 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.50\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 27.0063\text{ dB}^2 \implies \sigma = \sqrt{\frac{27.0063}{132 - 1}} = \sqrt{0.2062} = 0.4540\text{ dB}$ (**`0.45 dB`**).

#### 17. Segmen `F2.5` (2.50 m (ulang) — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F2.5.md`](raw-data/F2.5.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 276 \times 0.20 \rfloor = \lfloor 55.20 \rfloor = 55$ sampel per ekor $\implies N_{\text{trim}} = 276 - 2(55) = 166$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -20663.0000\text{ dBm} \implies \bar{r} = \frac{-20663.0000}{276} = -74.8659\text{ dBm}$ (dibulatkan **`-74.87 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $55$ sampel terbawah ($\in [-78.1, -75.5]$) dan $55$ sampel teratas ($\in [-74.0, -73.5]$), rentang inti tersisa berada pada $[-75.5, -74.0]$ dBm dengan $\sum r_{\text{core}} = -12422.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12422.7000}{166} = -74.8355\text{ dBm}$ (**`-74.84 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 154.7599\text{ dB}^2 \implies \sigma = \sqrt{\frac{154.7599}{276 - 1}} = \sqrt{0.5628} = 0.7502\text{ dB}$ (**`0.75 dB`**).

#### 18. Segmen `T2` (Uji Prediksi 2 (diam di 2,50 m))
> Data mentah observasi segmen ini: [`raw-data/T2.md`](raw-data/T2.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 130 \times 0.20 \rfloor = \lfloor 26.00 \rfloor = 26$ sampel per ekor $\implies N_{\text{trim}} = 130 - 2(26) = 78$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -9687.3000\text{ dBm} \implies \bar{r} = \frac{-9687.3000}{130} = -74.5177\text{ dBm}$ (dibulatkan **`-74.52 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $26$ sampel terbawah ($\in [-76.3, -75.5]$) dan $26$ sampel teratas ($\in [-73.8, -69.9]$), rentang inti tersisa berada pada $[-75.5, -73.8]$ dBm dengan $\sum r_{\text{core}} = -5810.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-5810.6000}{78} = -74.4949\text{ dBm}$ (**`-74.49 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.40\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 126.9293\text{ dB}^2 \implies \sigma = \sqrt{\frac{126.9293}{130 - 1}} = \sqrt{0.9839} = 0.9919\text{ dB}$ (**`0.99 dB`**).

#### 19. Segmen `T3` (Uji Prediksi 3 (aktual ~3,25 m))
> Data mentah observasi segmen ini: [`raw-data/T3.md`](raw-data/T3.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 134 \times 0.20 \rfloor = \lfloor 26.80 \rfloor = 26$ sampel per ekor $\implies N_{\text{trim}} = 134 - 2(26) = 82$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -9926.8000\text{ dBm} \implies \bar{r} = \frac{-9926.8000}{134} = -74.0806\text{ dBm}$ (dibulatkan **`-74.08 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $26$ sampel terbawah ($\in [-74.6, -74.2]$) dan $26$ sampel teratas ($\in [-74.0, -73.7]$), rentang inti tersisa berada pada $[-74.2, -74.0]$ dBm dengan $\sum r_{\text{core}} = -6074.4000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-6074.4000}{82} = -74.0780\text{ dBm}$ (**`-74.08 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.10\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 2.8696\text{ dB}^2 \implies \sigma = \sqrt{\frac{2.8696}{134 - 1}} = \sqrt{0.0216} = 0.1469\text{ dB}$ (**`0.15 dB`**).
