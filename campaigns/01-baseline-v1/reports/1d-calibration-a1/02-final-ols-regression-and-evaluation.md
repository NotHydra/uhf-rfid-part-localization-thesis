# Antena 1 — Regresi OLS Model Final, *Baseline* Ruang Bebas, & Evaluasi

> Kembali ke [Ringkasan Antena 1](README.md) | Sebelumnya: [Statistik Segmen](01-segment-statistics.md) | Selanjutnya: [Varian Model Pembanding](03-comparison-model-variants.md)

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

![Regresi Linier LDPL dan Kurva Peluruhan](../../charts/antena1_ldpl_regression_comparison.png)

### Penurunan Regresi OLS Model Final & *Baseline* Ruang Bebas (Step-by-Step)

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

### 4.1. Ringkasan Agregat Uji 1D Out-of-Sample (`T1–T3`) vs. Ruang Bebas

- **Model Final (OLS LDPL)**: $\text{MAE} = \mathbf{0{,}715\text{ m}}$, $\text{RMSE} = \mathbf{0{,}850\text{ m}}$ *(galat per titik: `0,41 m`, `0,37 m`, `1,36 m`)*.
- **Baseline Ruang Bebas ($n = 2{,}000$, *anchor* `F1.0`)**: $\text{MAE} = 1{,}114\text{ m}$, $\text{RMSE} = 1{,}286\text{ m}$ *(galat per titik: `0,34 m`, `1,09 m`, `1,91 m`)*.
- **Status Evaluasi *Offline* vs. *Live***: Perbandingan ruang bebas dijalankan secara **analitik *offline*** pada dataset RSSI mentah yang identik; pengujian *live* hanya menggunakan kurva LDPL terkalibrasi (`CALIB-PREMACHINING-FIELD-20261117`).

![Perbandingan Jarak Prediksi vs Aktual dan Galat Radial](../../charts/antena1_distance_prediction_and_1d_tests.png)
