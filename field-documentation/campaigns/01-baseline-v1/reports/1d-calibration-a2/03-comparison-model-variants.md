# Antena 2 — Penurunan Step-by-Step Varian Model Pembanding (Non-Final)

> Kembali ke [Ringkasan Antena 2](README.md) | Lihat juga: [Regresi OLS Model Final & Evaluasi](02-final-ols-regression-and-evaluation.md)

Dokumen ini memuat penjabaran lengkap langkah demi langkah (transformasi $\log_{10}(d_i)$, persamaan normal OLS, $R^2$, inversi jarak, MAE, dan RMSE) untuk seluruh varian kandidat non-final yang diuji selama eksperimen lapangan.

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
