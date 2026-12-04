# Antena 1 — Penurunan Step-by-Step Varian Model Pembanding (Non-Final)

> Kembali ke [Ringkasan Antena 1](README.md) | Lihat juga: [Regresi OLS Model Final & Evaluasi](02-final-ols-regression-and-evaluation.md)

Dokumen ini memuat penjabaran lengkap langkah demi langkah (transformasi $\log_{10}(d_i)$, persamaan normal OLS, $R^2$, inversi jarak, MAE, dan RMSE) untuk seluruh varian kandidat non-final yang diuji selama eksperimen lapangan.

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
