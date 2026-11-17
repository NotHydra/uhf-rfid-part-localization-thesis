# Antena 2 — Statistik Deskriptif & *Truncated Mean* Per Segmen

> Kembali ke [Ringkasan Antena 2](README.md) | Lanjut ke [Regresi OLS Final & Evaluasi](02-regresi-ols-final-dan-evaluasi.md) | Lihat [Indeks Data Mentah](raw-data/README.md)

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

![Timeline Kronologis Kalibrasi Antena 2](../../charts/antena2_full_timeline_rssi.png)

![Distribusi RSSI Mentah dan Truncated Mean](../../charts/antena2_raw_rssi_boxplot_and_trimming.png)

### Penurunan Perhitungan Statistik Deskriptif & *Truncated Mean* Per Segmen

Seluruh angka ringkasan pada tabel di atas dihitung langsung dari data observasi mentah (`rssi_dbm`) mengikuti prosedur di `src/services/calibration.py` (`alpha = 0.20`, pemangkasan simetris `math.floor`, dan standar deviasi sampel `ddof = 1`):

1. **Jumlah Pemangkasan & Sampel Inti**: $k = \lfloor N_{\text{raw}} \times 0.20 \rfloor$, sehingga $N_{\text{trim}} = N_{\text{raw}} - 2k$.
2. **Rata-rata Aritmetika**: $\bar{r} = \frac{1}{N_{\text{raw}}} \sum_{j=1}^{N_{\text{raw}}} r_j$.
3. ***Truncated Mean* ($\alpha = 0.20$)**: Mengurutkan seluruh sampel $r_{(1)} \le r_{(2)} \le \dots \le r_{(N_{\text{raw}})}$, membuang $k$ nilai terendah dan $k$ nilai tertinggi, lalu merata-ratakan $N_{\text{trim}}$ sampel inti: $\overline{\text{RSSI}} = \frac{1}{N_{\text{trim}}} \sum_{j=k+1}^{N_{\text{raw}}-k} r_{(j)}$.
4. **Standar Deviasi Sampel**: $\sigma = \sqrt{\frac{\sum_{j=1}^{N_{\text{raw}}} (r_j - \bar{r})^2}{N_{\text{raw}} - 1}}$ (untuk $N_{\text{raw}} > 1$).

Berikut penjabaran substitusi angka langkah demi langkah (nilai antara ditampilkan 4 desimal, hasil perhitungan menggunakan presisi penuh) untuk **seluruh segmen**:

#### 1. Segmen `T_CARRY` (Pergeseran awal membawa palet/tag mendekati Antena 2)
> Data mentah observasi segmen ini: [`raw-data/T_CARRY.md`](raw-data/T_CARRY.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 149 \times 0.20 \rfloor = \lfloor 29.80 \rfloor = 29$ sampel per ekor $\implies N_{\text{trim}} = 149 - 2(29) = 91$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -9743.8000\text{ dBm} \implies \bar{r} = \frac{-9743.8000}{149} = -65.3946\text{ dBm}$ (dibulatkan **`-65.39 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $29$ sampel terbawah ($\in [-79.8, -73.1]$) dan $29$ sampel teratas ($\in [-55.9, -44.5]$), rentang inti tersisa berada pada $[-73.1, -55.9]$ dBm dengan $\sum r_{\text{core}} = -6022.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-6022.7000}{91} = -66.1835\text{ dBm}$ (**`-66.18 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -68.00\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 11761.1757\text{ dB}^2 \implies \sigma = \sqrt{\frac{11761.1757}{149 - 1}} = \sqrt{79.4674} = 8.9144\text{ dB}$ (**`8.91 dB`**).

#### 2. Segmen `F1.0_SETTLING` (1.00 m (settling awal) — penempatan tag di titik 1,00 m)
> Data mentah observasi segmen ini: [`raw-data/F1.0_SETTLING.md`](raw-data/F1.0_SETTLING.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 53 \times 0.20 \rfloor = \lfloor 10.60 \rfloor = 10$ sampel per ekor $\implies N_{\text{trim}} = 53 - 2(10) = 33$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -4006.7000\text{ dBm} \implies \bar{r} = \frac{-4006.7000}{53} = -75.5981\text{ dBm}$ (dibulatkan **`-75.60 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $10$ sampel terbawah ($\in [-81.1, -78.6]$) dan $10$ sampel teratas ($\in [-75.1, -59.8]$), rentang inti tersisa berada pada $[-78.6, -75.1]$ dBm dengan $\sum r_{\text{core}} = -2547.9000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-2547.9000}{33} = -77.2091\text{ dBm}$ (**`-77.21 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.60\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 1388.6898\text{ dB}^2 \implies \sigma = \sqrt{\frac{1388.6898}{53 - 1}} = \sqrt{26.7056} = 5.1677\text{ dB}$ (**`5.17 dB`**).

#### 3. Segmen `F1.0` (1.00 m — Posisi atas part menghadap ke atas (window stabil))
> Data mentah observasi segmen ini: [`raw-data/F1.0.md`](raw-data/F1.0.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 373 \times 0.20 \rfloor = \lfloor 74.60 \rfloor = 74$ sampel per ekor $\implies N_{\text{trim}} = 373 - 2(74) = 225$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -28995.5000\text{ dBm} \implies \bar{r} = \frac{-28995.5000}{373} = -77.7359\text{ dBm}$ (dibulatkan **`-77.74 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $74$ sampel terbawah ($\in [-82.3, -78.9]$) dan $74$ sampel teratas ($\in [-76.5, -73.7]$), rentang inti tersisa berada pada $[-78.9, -76.5]$ dBm dengan $\sum r_{\text{core}} = -17503.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-17503.6000}{225} = -77.7938\text{ dBm}$ (**`-77.79 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.80\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 677.8986\text{ dB}^2 \implies \sigma = \sqrt{\frac{677.8986}{373 - 1}} = \sqrt{1.8223} = 1.3499\text{ dB}$ (**`1.35 dB`**).

#### 4. Segmen `F1.5` (1.50 m — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F1.5.md`](raw-data/F1.5.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 101 \times 0.20 \rfloor = \lfloor 20.20 \rfloor = 20$ sampel per ekor $\implies N_{\text{trim}} = 101 - 2(20) = 61$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -7891.5000\text{ dBm} \implies \bar{r} = \frac{-7891.5000}{101} = -78.1337\text{ dBm}$ (dibulatkan **`-78.13 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $20$ sampel terbawah ($\in [-81.3, -78.7]$) dan $20$ sampel teratas ($\in [-77.4, -74.9]$), rentang inti tersisa berada pada $[-78.7, -77.4]$ dBm dengan $\sum r_{\text{core}} = -4758.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-4758.7000}{61} = -78.0115\text{ dBm}$ (**`-78.01 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.00\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 132.6055\text{ dB}^2 \implies \sigma = \sqrt{\frac{132.6055}{101 - 1}} = \sqrt{1.3261} = 1.1515\text{ dB}$ (**`1.15 dB`**).

#### 5. Segmen `F2.0` (2.00 m — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F2.0.md`](raw-data/F2.0.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 272 \times 0.20 \rfloor = \lfloor 54.40 \rfloor = 54$ sampel per ekor $\implies N_{\text{trim}} = 272 - 2(54) = 164$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -21439.1000\text{ dBm} \implies \bar{r} = \frac{-21439.1000}{272} = -78.8202\text{ dBm}$ (dibulatkan **`-78.82 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $54$ sampel terbawah ($\in [-81.8, -79.8]$) dan $54$ sampel teratas ($\in [-77.7, -75.2]$), rentang inti tersisa berada pada $[-79.8, -77.7]$ dBm dengan $\sum r_{\text{core}} = -12933.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-12933.7000}{164} = -78.8640\text{ dBm}$ (**`-78.86 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 370.2988\text{ dB}^2 \implies \sigma = \sqrt{\frac{370.2988}{272 - 1}} = \sqrt{1.3664} = 1.1689\text{ dB}$ (**`1.17 dB`**).

#### 6. Segmen `F2.5` (2.50 m — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F2.5.md`](raw-data/F2.5.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 103 \times 0.20 \rfloor = \lfloor 20.60 \rfloor = 20$ sampel per ekor $\implies N_{\text{trim}} = 103 - 2(20) = 63$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -8040.2000\text{ dBm} \implies \bar{r} = \frac{-8040.2000}{103} = -78.0602\text{ dBm}$ (dibulatkan **`-78.06 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $20$ sampel terbawah ($\in [-81.8, -79.4]$) dan $20$ sampel teratas ($\in [-76.7, -74.4]$), rentang inti tersisa berada pada $[-79.4, -76.7]$ dBm dengan $\sum r_{\text{core}} = -4904.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-4904.6000}{63} = -77.8508\text{ dBm}$ (**`-77.85 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 255.0068\text{ dB}^2 \implies \sigma = \sqrt{\frac{255.0068}{103 - 1}} = \sqrt{2.5001} = 1.5812\text{ dB}$ (**`1.58 dB`**).

#### 7. Segmen `F3.0_OUTAGE` (3.00 m (pra-pemulihan) — Fase URA4 putus daya & drain outbox)
> Data mentah observasi segmen ini: [`raw-data/F3.0_OUTAGE.md`](raw-data/F3.0_OUTAGE.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 464 \times 0.20 \rfloor = \lfloor 92.80 \rfloor = 92$ sampel per ekor $\implies N_{\text{trim}} = 464 - 2(92) = 280$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -36647.2000\text{ dBm} \implies \bar{r} = \frac{-36647.2000}{464} = -78.9810\text{ dBm}$ (dibulatkan **`-78.98 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $92$ sampel terbawah ($\in [-84.5, -80.3]$) dan $92$ sampel teratas ($\in [-77.6, -67.2]$), rentang inti tersisa berada pada $[-80.3, -77.6]$ dBm dengan $\sum r_{\text{core}} = -22112.9000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-22112.9000}{280} = -78.9746\text{ dBm}$ (**`-78.97 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.90\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 1201.3331\text{ dB}^2 \implies \sigma = \sqrt{\frac{1201.3331}{464 - 1}} = \sqrt{2.5947} = 1.6108\text{ dB}$ (**`1.61 dB`**).

#### 8. Segmen `F3.0` (3.00 m — Posisi atas part menghadap ke atas (pasca-drain))
> Data mentah observasi segmen ini: [`raw-data/F3.0.md`](raw-data/F3.0.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 101 \times 0.20 \rfloor = \lfloor 20.20 \rfloor = 20$ sampel per ekor $\implies N_{\text{trim}} = 101 - 2(20) = 61$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -7949.6000\text{ dBm} \implies \bar{r} = \frac{-7949.6000}{101} = -78.7089\text{ dBm}$ (dibulatkan **`-78.71 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $20$ sampel terbawah ($\in [-81.9, -79.8]$) dan $20$ sampel teratas ($\in [-77.6, -75.9]$), rentang inti tersisa berada pada $[-79.8, -77.6]$ dBm dengan $\sum r_{\text{core}} = -4801.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-4801.0000}{61} = -78.7049\text{ dBm}$ (**`-78.70 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.50\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 157.5020\text{ dB}^2 \implies \sigma = \sqrt{\frac{157.5020}{101 - 1}} = \sqrt{1.5750} = 1.2550\text{ dB}$ (**`1.25 dB`**).

#### 9. Segmen `F4.0` (4.00 m — Posisi atas part menghadap ke atas)
> Data mentah observasi segmen ini: [`raw-data/F4.0.md`](raw-data/F4.0.md)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 159 \times 0.20 \rfloor = \lfloor 31.80 \rfloor = 31$ sampel per ekor $\implies N_{\text{trim}} = 159 - 2(31) = 97$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -12618.0000\text{ dBm} \implies \bar{r} = \frac{-12618.0000}{159} = -79.3585\text{ dBm}$ (dibulatkan **`-79.36 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $31$ sampel terbawah ($\in [-83.0, -80.8]$) dan $31$ sampel teratas ($\in [-78.0, -76.0]$), rentang inti tersisa berada pada $[-80.8, -78.0]$ dBm dengan $\sum r_{\text{core}} = -7696.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-7696.6000}{97} = -79.3464\text{ dBm}$ (**`-79.35 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -79.30\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 377.4460\text{ dB}^2 \implies \sigma = \sqrt{\frac{377.4460}{159 - 1}} = \sqrt{2.3889} = 1.5456\text{ dB}$ (**`1.55 dB`**).
