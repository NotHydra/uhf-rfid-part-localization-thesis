# Antena 2 — Regresi OLS Model Final, *Baseline* Ruang Bebas, & Evaluasi

> Kembali ke [Ringkasan Antena 2](README.md) | Sebelumnya: [Statistik Segmen](01-segment-statistics.md) | Selanjutnya: [Varian Model Pembanding](03-comparison-model-variants.md)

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

![Regresi Linier LDPL dan Kurva Peluruhan](../../charts/antena2_ldpl_regression_comparison.png)

### Penurunan Regresi OLS Model Final & *Baseline* Ruang Bebas (Step-by-Step)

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

![Perbandingan Jarak Prediksi vs Aktual dan Galat Radial](../../charts/antena2_distance_prediction_and_1d_tests.png)
