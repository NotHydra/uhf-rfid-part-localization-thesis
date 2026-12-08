# Antena 3 — Statistik Deskriptif & *Truncated Mean* Per Segmen

> Kembali ke [Ringkasan Antena 3](README.md) | Lanjut ke [Regresi OLS Final & Evaluasi](02-final-ols-regression-and-evaluation.md) | Sumber Data Mentah: [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)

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

![Timeline Kronologis Kalibrasi Antena 3](../../charts/antena3_full_timeline_rssi.png)

![Distribusi RSSI Mentah dan Truncated Mean](../../charts/antena3_raw_rssi_boxplot_and_trimming.png)

### Penurunan Perhitungan Statistik Deskriptif & *Truncated Mean* Per Segmen

Seluruh angka ringkasan pada tabel di atas dihitung langsung dari data observasi mentah (`rssi_dbm`) mengikuti prosedur di `src/services/calibration.py` (`alpha = 0.20`, pemangkasan simetris `math.floor`, dan standar deviasi sampel `ddof = 1`):

1. **Jumlah Pemangkasan & Sampel Inti**: $k = \lfloor N_{\text{raw}} \times 0.20 \rfloor$, sehingga $N_{\text{trim}} = N_{\text{raw}} - 2k$.
2. **Rata-rata Aritmetika**: $\bar{r} = \frac{1}{N_{\text{raw}}} \sum_{j=1}^{N_{\text{raw}}} r_j$.
3. ***Truncated Mean* ($\alpha = 0.20$)**: Mengurutkan seluruh sampel $r_{(1)} \le r_{(2)} \le \dots \le r_{(N_{\text{raw}})} $, membuang $k$ nilai terendah dan $k$ nilai tertinggi, lalu merata-ratakan $N_{\text{trim}}$ sampel inti: $\overline{\text{RSSI}} = \frac{1}{N_{\text{trim}}} \sum_{j=k+1}^{N_{\text{raw}}-k} r_{(j)}$.
4. **Standar Deviasi Sampel**: $\sigma = \sqrt{\frac{\sum_{j=1}^{N_{\text{raw}}} (r_j - \bar{r})^2}{N_{\text{raw}} - 1}}$ (untuk $N_{\text{raw}} > 1$).

Berikut penjabaran substitusi angka langkah demi langkah untuk seluruh **`12` segmen**:

#### 1. Segmen `PRE_OUTAGE` (1.00 m (pra-pemulihan) — Inisialisasi awal, reset jam OS, 2x putus daya, & drain outbox)
> Sumber data mentah observasi (`14:36:12–15:24:48 WITA`, status `TIDAK_DIGUNAKAN`, $d = 1.00\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 10423 \times 0.20 \rfloor = \lfloor 2084.60 \rfloor = 2084$ sampel per ekor $\implies N_{\text{trim}} = 10423 - 2(2084) = 6255$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -783886.3000\text{ dBm} \implies \bar{r} = \frac{-783886.3000}{10423} = -75.2074\text{ dBm}$ (dibulatkan **`-75.21 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $2084$ sampel terbawah ($\in [-82.3, -77.3]$) dan $2084$ sampel teratas ($\in [-73.5, -68.8]$), rentang inti tersisa berada pada $[-77.3, -73.5]$ dBm dengan $\sum r_{\text{core}} = -468011.0000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-468011.0000}{6255} = -74.8219\text{ dBm}$ (**`-74.82 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.30\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 40638.0456\text{ dB}^2 \implies \sigma = \sqrt{\frac{40638.0456}{10423 - 1}} = \sqrt{3.8993} = 1.9747\text{ dB}$ (**`1.97 dB`**).

#### 2. Segmen `F1.0` (1.00 m — Posisi atas part menghadap ke atas (window stabil))
> Sumber data mentah observasi (`15:24:49–15:26:40 WITA`, status `FINAL_KALIBRASI`, $d = 1.00\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 2815 \times 0.20 \rfloor = \lfloor 563.00 \rfloor = 563$ sampel per ekor $\implies N_{\text{trim}} = 2815 - 2(563) = 1689$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -208385.5000\text{ dBm} \implies \bar{r} = \frac{-208385.5000}{2815} = -74.0268\text{ dBm}$ (dibulatkan **`-74.03 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $563$ sampel terbawah ($\in [-74.7, -74.2]$) dan $563$ sampel teratas ($\in [-73.8, -73.1]$), rentang inti tersisa berada pada $[-74.2, -73.8]$ dBm dengan $\sum r_{\text{core}} = -125035.2000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-125035.2000}{1689} = -74.0291\text{ dBm}$ (**`-74.03 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.00\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 145.1050\text{ dB}^2 \implies \sigma = \sqrt{\frac{145.1050}{2815 - 1}} = \sqrt{0.0516} = 0.2271\text{ dB}$ (**`0.23 dB`**).

#### 3. Segmen `F1.5` (1.50 m — Posisi atas part menghadap ke atas)
> Sumber data mentah observasi (`15:33:50–15:34:50 WITA`, status `FINAL_KALIBRASI`, $d = 1.50\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 1338 \times 0.20 \rfloor = \lfloor 267.60 \rfloor = 267$ sampel per ekor $\implies N_{\text{trim}} = 1338 - 2(267) = 804$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -102391.7000\text{ dBm} \implies \bar{r} = \frac{-102391.7000}{1338} = -76.5259\text{ dBm}$ (dibulatkan **`-76.53 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $267$ sampel terbawah ($\in [-81.1, -78.0]$) dan $267$ sampel teratas ($\in [-75.3, -72.5]$), rentang inti tersisa berada pada $[-78.0, -75.3]$ dBm dengan $\sum r_{\text{core}} = -61345.5000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-61345.5000}{804} = -76.3004\text{ dBm}$ (**`-76.30 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -76.00\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 2610.9501\text{ dB}^2 \implies \sigma = \sqrt{\frac{2610.9501}{1338 - 1}} = \sqrt{1.9528} = 1.3974\text{ dB}$ (**`1.40 dB`**).

#### 4. Segmen `F2.0` (2.00 m — Posisi atas part menghadap ke atas)
> Sumber data mentah observasi (`15:38:25–15:38:58 WITA`, status `FINAL_KALIBRASI`, $d = 2.00\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 823 \times 0.20 \rfloor = \lfloor 164.60 \rfloor = 164$ sampel per ekor $\implies N_{\text{trim}} = 823 - 2(164) = 495$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -63176.8000\text{ dBm} \implies \bar{r} = \frac{-63176.8000}{823} = -76.7640\text{ dBm}$ (dibulatkan **`-76.76 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $164$ sampel terbawah ($\in [-78.8, -77.8]$) dan $164$ sampel teratas ($\in [-76.1, -74.2]$), rentang inti tersisa berada pada $[-77.7, -76.1]$ dBm dengan $\sum r_{\text{core}} = -37964.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-37964.6000}{495} = -76.6962\text{ dBm}$ (**`-76.70 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -76.50\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 724.7754\text{ dB}^2 \implies \sigma = \sqrt{\frac{724.7754}{823 - 1}} = \sqrt{0.8817} = 0.9390\text{ dB}$ (**`0.94 dB`**).

#### 5. Segmen `F2.5` (2.50 m — Posisi atas part menghadap ke atas)
> Sumber data mentah observasi (`15:46:13–15:46:50 WITA`, status `FINAL_KALIBRASI`, $d = 2.50\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 222 \times 0.20 \rfloor = \lfloor 44.40 \rfloor = 44$ sampel per ekor $\implies N_{\text{trim}} = 222 - 2(44) = 134$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -17467.0000\text{ dBm} \implies \bar{r} = \frac{-17467.0000}{222} = -78.6802\text{ dBm}$ (dibulatkan **`-78.68 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $44$ sampel terbawah ($\in [-81.9, -79.5]$) dan $44$ sampel teratas ($\in [-77.9, -74.9]$), rentang inti tersisa berada pada $[-79.4, -77.9]$ dBm dengan $\sum r_{\text{core}} = -10546.9000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-10546.9000}{134} = -78.7082\text{ dBm}$ (**`-78.71 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -78.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 192.3928\text{ dB}^2 \implies \sigma = \sqrt{\frac{192.3928}{222 - 1}} = \sqrt{0.8706} = 0.9330\text{ dB}$ (**`0.93 dB`**).

#### 6. Segmen `F3.0_FORKLIFT` (3.00 m (gangguan forklift) — Forklift membawa part melintas ~0,5 m)
> Sumber data mentah observasi (`15:50:35–15:56:29 WITA`, status `TIDAK_DIGUNAKAN`, $d = 3.00\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 8772 \times 0.20 \rfloor = \lfloor 1754.40 \rfloor = 1754$ sampel per ekor $\implies N_{\text{trim}} = 8772 - 2(1754) = 5264$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -662395.9000\text{ dBm} \implies \bar{r} = \frac{-662395.9000}{8772} = -75.5125\text{ dBm}$ (dibulatkan **`-75.51 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $1754$ sampel terbawah ($\in [-81.5, -78.0]$) dan $1754$ sampel teratas ($\in [-73.9, -70.9]$), rentang inti tersisa berada pada $[-78.0, -73.9]$ dBm dengan $\sum r_{\text{core}} = -396028.1000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-396028.1000}{5264} = -75.2333\text{ dBm}$ (**`-75.23 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.80\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 38274.6931\text{ dB}^2 \implies \sigma = \sqrt{\frac{38274.6931}{8772 - 1}} = \sqrt{4.3638} = 2.0890\text{ dB}$ (**`2.09 dB`**).

#### 7. Segmen `F3.0` (3.00 m — Posisi atas part menghadap ke atas (window tenang bebas forklift))
> Sumber data mentah observasi (`15:56:30–15:57:59 WITA`, status `FINAL_KALIBRASI`, $d = 3.00\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 2261 \times 0.20 \rfloor = \lfloor 452.20 \rfloor = 452$ sampel per ekor $\implies N_{\text{trim}} = 2261 - 2(452) = 1357$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -167505.3000\text{ dBm} \implies \bar{r} = \frac{-167505.3000}{2261} = -74.0846\text{ dBm}$ (dibulatkan **`-74.08 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $452$ sampel terbawah ($\in [-76.6, -74.4]$) dan $452$ sampel teratas ($\in [-73.8, -72.9]$), rentang inti tersisa berada pada $[-74.4, -73.8]$ dBm dengan $\sum r_{\text{core}} = -100500.1000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-100500.1000}{1357} = -74.0605\text{ dBm}$ (**`-74.06 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -74.10\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 378.6444\text{ dB}^2 \implies \sigma = \sqrt{\frac{378.6444}{2261 - 1}} = \sqrt{0.1675} = 0.4093\text{ dB}$ (**`0.41 dB`**).

#### 8. Segmen `F4.0_PRE` (4.00 m (pra-penyesuaian) — Sebelum penyesuaian orientasi Antena 3)
> Sumber data mentah observasi (`16:01:25–16:09:59 WITA`, status `TIDAK_DIGUNAKAN`, $d = 4.00\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 11409 \times 0.20 \rfloor = \lfloor 2281.80 \rfloor = 2281$ sampel per ekor $\implies N_{\text{trim}} = 11409 - 2(2281) = 6847$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -865757.5000\text{ dBm} \implies \bar{r} = \frac{-865757.5000}{11409} = -75.8837\text{ dBm}$ (dibulatkan **`-75.88 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $2281$ sampel terbawah ($\in [-83.2, -76.7]$) dan $2281$ sampel teratas ($\in [-75.1, -72.8]$), rentang inti tersisa berada pada $[-76.7, -75.1]$ dBm dengan $\sum r_{\text{core}} = -517422.4000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-517422.4000}{6847} = -75.5692\text{ dBm}$ (**`-75.57 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -75.40\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 16524.1407\text{ dB}^2 \implies \sigma = \sqrt{\frac{16524.1407}{11409 - 1}} = \sqrt{1.4485} = 1.2035\text{ dB}$ (**`1.20 dB`**).

#### 9. Segmen `F4.0` (4.00 m — Posisi atas part menghadap ke atas (pasca-orientasi s/d sebelum diangkat))
> Sumber data mentah observasi (`16:10:00–16:21:30 WITA`, status `FINAL_KALIBRASI`, $d = 4.00\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 15632 \times 0.20 \rfloor = \lfloor 3126.40 \rfloor = 3126$ sampel per ekor $\implies N_{\text{trim}} = 15632 - 2(3126) = 9380$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -1203741.3000\text{ dBm} \implies \bar{r} = \frac{-1203741.3000}{15632} = -77.0049\text{ dBm}$ (dibulatkan **`-77.00 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $3126$ sampel terbawah ($\in [-82.1, -77.7]$) dan $3126$ sampel teratas ($\in [-76.0, -74.2]$), rentang inti tersisa berada pada $[-77.7, -76.0]$ dBm dengan $\sum r_{\text{core}} = -721508.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-721508.7000}{9380} = -76.9199\text{ dBm}$ (**`-76.92 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -77.00\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 20987.0278\text{ dB}^2 \implies \sigma = \sqrt{\frac{20987.0278}{15632 - 1}} = \sqrt{1.3427} = 1.1587\text{ dB}$ (**`1.16 dB`**).

#### 10. Segmen `T1` (Uji Prediksi Buta 1 (aktual 3,25 m))
> Sumber data mentah observasi (`16:22:35–16:24:25 WITA`, status `UJI_PREDIKSI_1D`, $d = 3.25\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 2713 \times 0.20 \rfloor = \lfloor 542.60 \rfloor = 542$ sampel per ekor $\implies N_{\text{trim}} = 2713 - 2(542) = 1629$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -205279.1000\text{ dBm} \implies \bar{r} = \frac{-205279.1000}{2713} = -75.6650\text{ dBm}$ (dibulatkan **`-75.66 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $542$ sampel terbawah ($\in [-80.3, -76.4]$) dan $542$ sampel teratas ($\in [-75.0, -71.8]$), rentang inti tersisa berada pada $[-76.4, -75.0]$ dBm dengan $\sum r_{\text{core}} = -123356.3000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-123356.3000}{1629} = -75.7252\text{ dBm}$ (**`-75.73 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -75.70\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 2665.1734\text{ dB}^2 \implies \sigma = \sqrt{\frac{2665.1734}{2713 - 1}} = \sqrt{0.9827} = 0.9913\text{ dB}$ (**`0.99 dB`**).

#### 11. Segmen `T2` (Uji Prediksi Buta 2 (aktual 2,75 m))
> Sumber data mentah observasi (`16:27:05–16:29:59 WITA`, status `UJI_PREDIKSI_1D`, $d = 2.75\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 4191 \times 0.20 \rfloor = \lfloor 838.20 \rfloor = 838$ sampel per ekor $\implies N_{\text{trim}} = 4191 - 2(838) = 2515$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -309852.9000\text{ dBm} \implies \bar{r} = \frac{-309852.9000}{4191} = -73.9329\text{ dBm}$ (dibulatkan **`-73.93 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $838$ sampel terbawah ($\in [-79.5, -74.4]$) dan $838$ sampel teratas ($\in [-73.3, -69.6]$), rentang inti tersisa berada pada $[-74.4, -73.3]$ dBm dengan $\sum r_{\text{core}} = -185613.7000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-185613.7000}{2515} = -73.8027\text{ dBm}$ (**`-73.80 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -73.80\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 4290.6360\text{ dB}^2 \implies \sigma = \sqrt{\frac{4290.6360}{4191 - 1}} = \sqrt{1.0240} = 1.0119\text{ dB}$ (**`1.01 dB`**).

#### 12. Segmen `T3` (Uji Prediksi Buta 3 (aktual 1,75 m, sebelum pickup 16:32:30))
> Sumber data mentah observasi (`16:31:00–16:32:29 WITA`, status `UJI_PREDIKSI_1D`, $d = 1.75\text{ m}$): [`raw_antena3_experiment_segments.csv`](../../datasets/raw_antena3_experiment_segments.csv)
- **Pemangkasan ($\alpha = 0.20$)**: $k = \lfloor 2163 \times 0.20 \rfloor = \lfloor 432.60 \rfloor = 432$ sampel per ekor $\implies N_{\text{trim}} = 2163 - 2(432) = 1299$ sampel inti.
- **Rata-rata Aritmetika**: $\sum r_j = -164196.4000\text{ dBm} \implies \bar{r} = \frac{-164196.4000}{2163} = -75.9114\text{ dBm}$ (dibulatkan **`-75.91 dBm`**).
- ***Truncated Mean* Inti**: Setelah membuang $432$ sampel terbawah ($\in [-79.7, -77.0]$) dan $432$ sampel teratas ($\in [-75.3, -71.3]$), rentang inti tersisa berada pada $[-77.0, -75.3]$ dBm dengan $\sum r_{\text{core}} = -98420.6000\text{ dBm}$, sehingga $\overline{\text{RSSI}} = \frac{-98420.6000}{1299} = -75.7664\text{ dBm}$ (**`-75.77 dBm`**).
- **Median & Standar Deviasi Sampel**: Median $= -75.60\text{ dBm}$; $\sum (r_j - \bar{r})^2 = 3027.1279\text{ dB}^2 \implies \sigma = \sqrt{\frac{3027.1279}{2163 - 1}} = \sqrt{1.4002} = 1.1833\text{ dB}$ (**`1.18 dB`**).
