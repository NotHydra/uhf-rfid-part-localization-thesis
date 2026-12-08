# Antena 3 — Regresi OLS Model A Final, *Baseline* Ruang Bebas, & Evaluasi

> Kembali ke [Ringkasan Antena 3](README.md) | Sebelumnya: [Statistik Segmen](01-segment-statistics.md) | Selanjutnya: [Varian Model Pembanding](03-comparison-model-variants.md)

## 3. Hasil Pemrosesan Model LDPL Terkalibrasi (OLS) & Perbandingan Varian

Model Log-Distance Path Loss (LDPL) pada jarak acuan $d_0 = 1{,}00\text{ m}$ diformulasikan sebagai:

$$\overline{\text{RSSI}}_3(d) = \text{RSSI}_{0,3} - 10 \cdot n_3 \cdot \log_{10}\left(\frac{d}{d_0}\right)$$

dengan inversi estimasi jarak radial $\hat{d}_3 = 10^{(\text{RSSI}_{0,3} - \overline{\text{RSSI}}_3)/(10 \cdot n_3)}$. Berikut perbandingan ringkas seluruh kandidat model:

| Varian Model | Sumber Titik | $\text{RSSI}_{0,3}$ (dBm) | Eksponen $n_3$ | $R^2$ | MAE Radial (m) | RMSE Radial (m) | Status Penggunaan |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Model A Final (Atas *Part*, 6 titik bersih)** | `F1.0, F1.5, F2.0, F2.5, F3.0 (bebas forklift), F4.0` | **`-75.09`** | **`0.315`** | **`0.1421`** | **`2.826`** | **`4.871`** | **DIPAKAI (Final Antena 3)** |
| Varian Memakai `F3.0_FORKLIFT` | `F1.0..F2.5, F3.0_FORKLIFT, F4.0` | `-75.04` | `0.391` | `0.2828` | `1.787` | `2.692` | Pembanding saat forklift melintas di 3,00 m |
| Varian Memakai `F4.0_PRE` | `F1.0..F3.0, F4.0_PRE` | `-75.39` | `0.155` | `0.0359` | `24.783` | `55.165` | Tidak dipakai (pra-penyesuaian orientasi Antena 3) |
| Varian 5 Titik (Tanpa `3,00 m`) | `F1.0, F1.5, F2.0, F2.5, F4.0` | `-74.94` | `0.539` | `0.5323` | `0.981` | `1.362` | Pembanding sensitivitas anomali *lobe* 3,00 m |
| Varian Zona Primer (`1,00–2,50 m`) | `F1.0, F1.5, F2.0, F2.5` | `-74.06` | `1.085` | `0.9442` | `0.137` | `0.164` | Analisis batas linearitas zona dekat (< 2,75 m) |
| *Baseline* Ruang Bebas ($n = 2{,}0$) | Referensi $1{,}00\text{ m}$ (`F1.0`) + $n = 2{,}0$ | `-74.03` | `2.000` | — | `1.038` | `1.405` | Pembanding Rumusan Masalah #2 |

![Regresi Linier LDPL dan Kurva Peluruhan](../../charts/antena3_ldpl_regression_comparison.png)

### Penurunan Regresi OLS Model A Final & *Baseline* Ruang Bebas (Step-by-Step)

#### 3.1 Model A Final (Atas *Part*, 6 Titik Bersih: `F1.0, F1.5, F2.0, F2.5, F3.0, F4.0`)
Ini merupakan model acuan utama yang diadopsi untuk `Port 3` Antena 3 dalam `CALIB-PREMACHINING-FIELD-20261117`.

**Langkah 1 — Tabel Transformasi Logaritmik ($x_i = \log_{10}(d_i)$) dan Komponen Kuadrat Terkecil:**

| Segmen | $d_i$ (m) | $x_i = \log_{10}(d_i)$ | $y_i = \overline{\text{RSSI}}_i$ (dBm) | $x_i^2$ | $x_i y_i$ | $\hat{y}_i$ (dBm) | $y_i - \hat{y}_i$ | $(y_i - \hat{y}_i)^2$ | $(y_i - \bar{y})^2$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `0.0000` | `-74.0291` | `0.0000` | `-0.0000` | `-75.0928` | `+1.0637` | `1.1315` | `4.3678` |
| `F1.5` | `1.50` | `0.1761` | `-76.3004` | `0.0310` | `-13.4358` | `-75.6477` | `-0.6527` | `0.4260` | `0.0329` |
| `F2.0` | `2.00` | `0.3010` | `-76.6962` | `0.0906` | `-23.0878` | `-76.0413` | `-0.6549` | `0.4288` | `0.3331` |
| `F2.5` | `2.50` | `0.3979` | `-78.7082` | `0.1584` | `-31.3211` | `-76.3466` | `-2.3616` | `5.5771` | `6.7038` |
| `F3.0` | `3.00` | `0.4771` | `-74.0605` | `0.2276` | `-35.3358` | `-76.5961` | `+2.5356` | `6.4293` | `4.2376` |
| `F4.0` | `4.00` | `0.6021` | `-76.9199` | `0.3625` | `-46.3104` | `-76.9897` | `+0.0698` | `0.0049` | `0.6414` |
| **Total ($\sum$)** | — | **`1.9542`** | **`-456.7143`** | **`0.8701`** | **`-149.4911`** | — | **`+0.0000`** | **`13.9976`** | **`16.3164`** |

**Langkah 2 — Substitusi Persamaan Normal OLS ($m$, $n$, $\text{RSSI}_0$, $R^2$, dan $\sigma_{\text{shadow}}$):**

- Rata-rata koordinat ($N_d = 6$ titik): $\bar{x} = \frac{1.9542}{6} = 0.3257$, $\bar{y} = \frac{-456.7143}{6} = -76.1190\text{ dBm}$.
- Kemiringan (*slope*) garis regresi:
  $$m = \frac{N_d \sum x_i y_i - (\sum x_i)(\sum y_i)}{N_d \sum x_i^2 - (\sum x_i)^2} = \frac{(6)(-149.4911) - (1.9542)(-456.7143)}{(6)(0.8701) - (1.9542)^2} = \frac{-896.9463 - (-892.5305)}{5.2206 - 3.8191} = \frac{-4.4159}{1.4016} = -3.1507\text{ dB/dekade}$$
- Eksponen *path loss*: $n = -\frac{m}{10} = -\frac{-3.1507}{10} = 0.3151$ (**`0.315`**).
- Daya acuan pada $d_0 = 1{,}00\text{ m}$ (*intercept*): $\text{RSSI}_0 = \bar{y} - m\bar{x} = -76.1190 - (-3.1507)(0.3257) = -75.0928\text{ dBm}$ (**`-75.09 dBm`**).
- Koefisien determinasi & simpangan *shadowing*: $R^2 = 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}} = 1 - \frac{13.9976}{16.3164} = 0.1421$; $\sigma_{\text{shadow}} = \sqrt{\frac{13.9976}{6 - 2}} = 1.8707\text{ dB}$.

**Langkah 3 — Rekonstruksi Jarak Inversi ($\hat{d}_i$), Galat Absolut, MAE, dan RMSE:**

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{10 n}$ | $\hat{d}_i = 10^{(\dots)}$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-74.0291` | $(-75.0928 - (-74.0291)) / (10 \times 0.3151) = -0.3376$ | **`0.4596`** (`0.46`) | **`0.5404`** (`0.54`) | `0.2920` |
| `F1.5` | `1.50` | `-76.3004` | $(-75.0928 - (-76.3004)) / (10 \times 0.3151) = 0.3833$ | **`2.4169`** (`2.42`) | **`0.9169`** (`0.92`) | `0.8407` |
| `F2.0` | `2.00` | `-76.6962` | $(-75.0928 - (-76.6962)) / (10 \times 0.3151) = 0.5089$ | **`3.2276`** (`3.23`) | **`1.2276`** (`1.23`) | `1.5070` |
| `F2.5` | `2.50` | `-78.7082` | $(-75.0928 - (-78.7082)) / (10 \times 0.3151) = 1.1475$ | **`14.0438`** (`14.04`) | **`11.5438`** (`11.54`) | `133.2605` |
| `F3.0` | `3.00` | `-74.0605` | $(-75.0928 - (-74.0605)) / (10 \times 0.3151) = -0.3277$ | **`0.4703`** (`0.47`) | **`2.5297`** (`2.53`) | `6.3996` |
| `F4.0` | `4.00` | `-76.9199` | $(-75.0928 - (-76.9199)) / (10 \times 0.3151) = 0.5799$ | **`3.8010`** (`3.80`) | **`0.1990`** (`0.20`) | `0.0396` |
| **Total ($\sum$)** | — | — | — | — | **`16.9575`** | **`142.3394`** |

- $\text{MAE} = \frac{\sum e_i}{N_d} = \frac{16.9575}{6} = 2.8263\text{ m}$ (**`2.826 m`**).
- $\text{RMSE} = \sqrt{\frac{\sum e_i^2}{N_d}} = \sqrt{\frac{142.3394}{6}} = \sqrt{23.7232} = 4.8706\text{ m}$ (**`4.871 m`**).

#### Model Pembanding *Baseline* Ruang Bebas ($n = 2{,}000$, Referensi $\text{RSSI}_0$ dari `F1.0`)
Model ruang bebas menggunakan eksponen teoretis $n = 2.000$ dan jangkar $\text{RSSI}_0 = \overline{\text{RSSI}}_{\text{F1.0}} = -74.0291\text{ dBm}$ (**`-74.03 dBm`**), sehingga $\hat{d}_i = 10^{(-74.0291 - y_i)/(20.0)}$:

| Segmen | $d_i$ (m) | $y_i$ (dBm) | Substitusi Eksponen $\frac{\text{RSSI}_0 - y_i}{20.0}$ | $\hat{d}_i$ (m) | $e_i = \lvert \hat{d}_i - d_i \rvert$ (m) | $e_i^2$ (m$^2$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-74.0291` | $(-74.0291 - (-74.0291)) / 20.0 = 0.0000$ | `1.0000` (`1.00`) | `0.0000` (`0.00`) | `0.0000` |
| `F1.5` | `1.50` | `-76.3004` | $(-74.0291 - (-76.3004)) / 20.0 = 0.1136$ | `1.2989` (`1.30`) | `0.2011` (`0.20`) | `0.0405` |
| `F2.0` | `2.00` | `-76.6962` | $(-74.0291 - (-76.6962)) / 20.0 = 0.1334$ | `1.3594` (`1.36`) | `0.6406` (`0.64`) | `0.4104` |
| `F2.5` | `2.50` | `-78.7082` | $(-74.0291 - (-78.7082)) / 20.0 = 0.2340$ | `1.7138` (`1.71`) | `0.7862` (`0.79`) | `0.6181` |
| `F3.0` | `3.00` | `-74.0605` | $(-74.0291 - (-74.0605)) / 20.0 = 0.0016$ | `1.0036` (`1.00`) | `1.9964` (`2.00`) | `3.9855` |
| `F4.0` | `4.00` | `-76.9199` | $(-74.0291 - (-76.9199)) / 20.0 = 0.1445$ | `1.3949` (`1.39`) | `2.6051` (`2.61`) | `6.7866` |
| **Total ($\sum$)** | — | — | — | — | **`6.2294`** | **`11.8411`** |

- $\text{MAE} = \frac{6.2294}{6} = 1.0382\text{ m}$ (**`1.038 m`**); $\text{RMSE} = \sqrt{\frac{11.8411}{6}} = \sqrt{1.9735} = 1.4048\text{ m}$ (**`1.405 m`**).

### Evaluasi Prediksi Jarak *In-Sample* Per Titik Kalibrasi (Model A Final vs Ruang Bebas)

| ID Titik | Jarak Aktual $d$ (m) | *Truncated Mean* (dBm) | Prediksi Model A Final (m) | Galat Model A (m) | Prediksi Ruang Bebas $n=2{,}0$ (m) | Galat Ruang Bebas (m) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `F1.0` | `1.00` | `-74.03` | **`0.46`** | **`0.54`** | `1.00` | `0.00` |
| `F1.5` | `1.50` | `-76.30` | **`2.42`** | **`0.92`** | `1.30` | `0.20` |
| `F2.0` | `2.00` | `-76.70` | **`3.23`** | **`1.23`** | `1.36` | `0.64` |
| `F2.5` | `2.50` | `-78.71` | **`14.04`** | **`11.54`** | `1.71` | `0.79` |
| `F3.0` | `3.00` | `-74.06` | **`0.47`** | **`2.53`** | `1.00` | `2.00` |
| `F4.0` | `4.00` | `-76.92` | **`3.80`** | **`0.20`** | `1.39` | `2.61` |

### Evaluasi Prediksi Jarak 1D *Out-of-Sample* (`T1–T3`) — Step-by-Step

| ID Uji | Jarak Aktual | $N_{\text{raw}}$ | *Truncated Mean* (dBm) | Prediksi Model A (m) | Galat Model A (m) | Zona Dekat 1,0–2,5m (Galat) | Prediksi Ruang Bebas $n=2{,}0$ (m) | Galat Ruang Bebas (m) | Analisis Fisik |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `T1` | `3.25 m` | `2,713` | `-75.73` | **`1.59`** | **`1.66`** | `1.42` (`1.83`) | `1.22` | `2.03` | Lereng turun puncak pantulan konstruktif `3,00 -> 4,00 m`; Model A lebih baik dari Ruang Bebas (`1,66 m` vs `2,03 m`). |
| `T2` | `2.75 m` | `4,191` | `-73.80` | **`0.39`** | **`2.36`** | `0.95` (`1.80`) | `0.97` | `1.78` | Puncak *constructive standing wave* (`-73,80 dBm` > `F1.0 -74,03 dBm`); non-invertibel bagi kurva *single-slope*. |
| `T3` | `1.75 m` | `2,163` | `-75.77` | **`1.64`** | **`0.11`** | `1.44` (`0.31`) | `1.22` | `0.53` | Berada di zona linear normal (`< 2,50 m`); Model A paling akurat (**`0,11 m`** vs Zona Dekat `0,31 m` vs Ruang Bebas `0,53 m`). |

**Substitusi Step-by-Step Uji 1D (`T1`, `T2`, `T3`):**

- **`T1` ($d = 3.25\text{ m}$, $\overline{\text{RSSI}} = -75.7252\text{ dBm}$)**:
  - *Model A Final* ($\text{RSSI}_{0,3} = -75.0928$, $n_3 = 0.3151$): $\hat{d} = 10^{(-75.0928 - (-75.7252)) / (10 \times 0.3151)} = 10^{0.2007} = 1.5874\text{ m}$ (**`1.59 m`**), galat $e = |1.5874 - 3.25| = 1.6626\text{ m}$ (**`1.66 m`**).
  - *Zona Primer 1,0–2,5m* ($\text{RSSI}_0 = -74.0597$, $n = 1.0851$): $\hat{d} = 10^{(-74.0597 - (-75.7252)) / (10 \times 1.0851)} = 10^{0.1535} = 1.4239\text{ m}$ (**`1.42 m`**), galat $e = 1.8261\text{ m}$ (**`1.83 m`**).
  - *Ruang Bebas* ($\text{RSSI}_0 = -74.0291$, $n = 2.000$): $\hat{d} = 10^{(-74.0291 - (-75.7252)) / 20.0} = 10^{0.0848} = 1.2156\text{ m}$ (**`1.22 m`**), galat $e = 2.0344\text{ m}$ (**`2.03 m`**).
- **`T2` ($d = 2.75\text{ m}$, $\overline{\text{RSSI}} = -73.8027\text{ dBm}$)**:
  - *Model A Final* ($\text{RSSI}_{0,3} = -75.0928$, $n_3 = 0.3151$): $\hat{d} = 10^{(-75.0928 - (-73.8027)) / (10 \times 0.3151)} = 10^{-0.4095} = 0.3895\text{ m}$ (**`0.39 m`**), galat $e = |0.3895 - 2.75| = 2.3605\text{ m}$ (**`2.36 m`**).
  - *Zona Primer 1,0–2,5m* ($\text{RSSI}_0 = -74.0597$, $n = 1.0851$): $\hat{d} = 10^{(-74.0597 - (-73.8027)) / (10 \times 1.0851)} = 10^{-0.0237} = 0.9469\text{ m}$ (**`0.95 m`**), galat $e = 1.8031\text{ m}$ (**`1.80 m`**).
  - *Ruang Bebas* ($\text{RSSI}_0 = -74.0291$, $n = 2.000$): $\hat{d} = 10^{(-74.0291 - (-73.8027)) / 20.0} = 10^{-0.0113} = 0.9743\text{ m}$ (**`0.97 m`**), galat $e = 1.7757\text{ m}$ (**`1.78 m`**).
- **`T3` ($d = 1.75\text{ m}$, $\overline{\text{RSSI}} = -75.7664\text{ dBm}$)**:
  - *Model A Final* ($\text{RSSI}_{0,3} = -75.0928$, $n_3 = 0.3151$): $\hat{d} = 10^{(-75.0928 - (-75.7664)) / (10 \times 0.3151)} = 10^{0.2138} = 1.6360\text{ m}$ (**`1.64 m`**), galat $e = |1.6360 - 1.75| = 0.1140\text{ m}$ (**`0.11 m`**).
  - *Zona Primer 1,0–2,5m* ($\text{RSSI}_0 = -74.0597$, $n = 1.0851$): $\hat{d} = 10^{(-74.0597 - (-75.7664)) / (10 \times 1.0851)} = 10^{0.1573} = 1.4365\text{ m}$ (**`1.44 m`**), galat $e = 0.3135\text{ m}$ (**`0.31 m`**).
  - *Ruang Bebas* ($\text{RSSI}_0 = -74.0291$, $n = 2.000$): $\hat{d} = 10^{(-74.0291 - (-75.7664)) / 20.0} = 10^{0.0869} = 1.2214\text{ m}$ (**`1.22 m`**), galat $e = 0.5286\text{ m}$ (**`0.53 m`**).

### 4.1. Ringkasan Agregat Uji 1D Out-of-Sample (`T1–T3`) vs. Ruang Bebas

- **Model A Final ($R^2 = 0{,}1421$, $n_3 = 0{,}3151$)**: $\text{MAE} = 1{,}379\text{ m}$, $\text{RMSE} = 1{,}668\text{ m}$ *(karena inversi ekstrem pada `T2 = 2,75 m` menghasilkan galat `2,36 m`, RMSE lebih buruk dibanding ruang bebas)*.
- **Zona Dekat (`1,0–2,5 m`, $n = 1{,}0851$)**: $\text{MAE} = \mathbf{1{,}314\text{ m}}$, $\text{RMSE} = \mathbf{1{,}493\text{ m}}$.
- **Baseline Ruang Bebas ($n = 2{,}000$, *anchor* `F1.0`)**: $\text{MAE} = 1{,}446\text{ m}$, $\text{RMSE} = 1{,}589\text{ m}$ *(galat per titik: `2,03 m`, `1,78 m`, `0,53 m`; evaluasi analitik **offline** pada dataset RSSI identik)*.

![Perbandingan Jarak Prediksi vs Aktual dan Galat Radial](../../charts/antena3_distance_prediction_and_1d_tests.png)
