# Subbab 1 — Optimasi Tingkat 1: Kalibrasi 1D, Matriks RSSI (`336` Kombinasi), & *Sliding Window* (`216` Kombinasi)

Subbab ini menyajikan hasil optimasi **100% berbasis RSSI (`3D-LDPL + Trilaterasi`)** tanpa menggunakan data fase maupun *Machine Learning*, dengan seluruh parameter diturunkan secara ketat dari jendela pra-evaluasi (`A1`/`A2` Hari-1, `T05_RELOC` Hari-2 `13:30:20–13:31:59 WITA`, dan `A3` `1,00–2,50 m` Hari-2). Data mentah hasil lengkap tersimpan pada [`01_calibration_1d_matrix.csv`](../results/01_calibration_1d_matrix.csv), [`02_tier1_rssi_settled_matrix.csv`](../results/02_tier1_rssi_settled_matrix.csv), dan [`03_tier1_sliding_window_matrix.csv`](../results/03_tier1_sliding_window_matrix.csv).

---

## 1. Perbaikan Kalibrasi 1D: Eksklusi *Left-Censoring* & Penyelarasan Lintas-Hari `T05_RELOC`

### 1.1 Dampak Eksklusi *Left-Censoring* pada `A2` dan Pembobotan *WLS*
Pada sesi Hari-1 (`4 Des 2026`), titik `3,00 m A2` mengalami penurunan laju baca ekstrem sebesar **`-86,4%`** (`617` bacaan pada `1,00 m` menjadi `84` bacaan pada `3,00 m`) disertai pantulan balik RSSI `+0,95 dB` (`-77,27 → -76,32 dBm`) akibat *left-censoring* di ambang sensitivitas *reader*. Penyingkiran satu titik tersensor tersebut — sejalan dengan protokol *flagging dropout* `> 50%` pada kontrak Setup v2 — langsung memulihkan linearitas 3D-LDPL `A2` sehingga melampaui syarat penerimaan ($R^2 \ge 0{,}85$ dan $n_i \ge 1{,}10$):

| ID Kalibrasi | Antena & Cakupan | $\text{RSSI}_0$ (`dBm`) | $n_i$ | $R^2$ | `RMSE` (`dB`) | Status Syarat ($R^2 \ge 0{,}85,\; n_i \ge 1{,}1$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| `A1_11PT_OLS` | `A1` (`1,00–3,50 m`, `11` titik, awal) | `-74,68` | `0,823` | `0,7048` | `0,620` | GAGAL *(kabel `5 m` + sisi sempit `90°`)* |
| `A1_10PT_UNCENSORED` | `A1` (`1,00–3,25 m`, drop `3,50 m` `-80,7%` bacaan) | `-74,73` | `0,806` | `0,6445` | `0,649` | GAGAL *(aturan seragam dropout `> 50%`)* |
| `A1_6PT_CORE` | `A1` (`6` titik inti `0,50 m`) | `-74,80` | `0,816` | `0,8145` | `0,489` | GAGAL *(mendekati ambang $R^2$)* |
| `A1_11PT_WLS_N` | `A1` (`11` titik, *WLS* bobot jumlah bacaan) | `-74,91` | `0,748` | `0,6954` | `0,630` | GAGAL *(WLS; $R^2$/RMSE dievaluasi tak-berbobot)* |
| `A2_6PT_OLS_BASE` | `A2` (`1,00–3,00 m`, `6` titik, awal) | `-71,94` | `1,021` | `0,8346` | `0,493` | **GAGAL** *(tertarik `3,00 m` tersensor)* |
| **`A2_5PT_UNCENSORED`** | **`A2` (`1,00–2,75 m`, `5` titik bersih)** | **`-71,19`** | **`1,276`** | **`0,9691`** | **`0,230`** | **LULUS KUAT** *(`RMSE` turun `-53,3%`)* |
| `A2_6PT_WLS_N` | `A2` (`6` titik, *WLS* bobot jumlah bacaan) | `-71,35` | `1,217` | `0,7856` | `0,562` | GAGAL *($n_2$ pulih, $R^2$ tak-berbobot tertekan)* |
| `A2_6PT_WLS_INVVAR` | `A2` (`6` titik, *WLS* bobot `1/var`) | `-71,81` | `1,116` | `0,7878` | `0,559` | GAGAL *(WLS; $R^2$/RMSE dievaluasi tak-berbobot)* |
| **`A3_4PT_NEAR`** | **`A3` (`1,00–2,50 m`, `4` titik Hari-2)** | **`-68,82`** | **`1,733`** | **`0,9674`** | **`0,296`** | **LULUS KUAT** |
| `A3_6PT_FULL_FAIL` | `A3` (`1,00–3,50 m`, `6` titik Hari-2) | `-72,66` | `0,386` | `0,1235` | `1,321` | GAGAL *(pantulan logam `3,00–3,50 m`)* |

*(Catatan metodologis: seluruh metrik $R^2$ dan `RMSE` pada baris *WLS* dihitung pada titik 1D tak-berbobot agar sebanding langsung dengan *OLS*. Profil `PERANC_UNCENS_T05H2` menerapkan aturan eksklusi *dropout* bacaan `> 50%` secara konsisten tanpa pemilihan parsial pada `A1` [`3,50 m`: `492 → 95` bacaan, `-80,7%`] dan `A2` [`3,00 m`: `617 → 84` bacaan, `-86,4%`].)*

### 1.2 Eliminasi Bias Lintas-Hari `+1,88` s.d. `+2,95 dB` via `T05_RELOC` Pra-Uji
Perbandingan jendela paritas pusat `T05 (2,20; 4,80)` antara *part* baja Hari-1 (`z_tag ≈ 0,20 m`: `-76,96 / -76,43 / -76,93 dBm`) dan *part* baja pengganti Hari-2 (`z_tag ≈ 0,25 m`, `T05_RELOC 13:30:20–13:31:59 WITA`: `-74,21 / -74,56 / -73,98 dBm`) menunjukkan pergeseran daya acuan sistematis **`+2,75 dB` (`P1`), `+1,88 dB` (`P2`), dan `+2,95 dB` (`P3`)**. Karena model `Per-Jangkar` awal mencampur $\text{RSSI}_0$ Hari-1 (`A1`, `A2`) dengan $\text{RSSI}_0$ Hari-2 (`A3`), `Port 3` mengalami bias sistematik `+2,5 dB` yang memperburuk galat hingga `1,454 m`. Penyelarasan ulang $\text{RSSI}_{0,i}^{\text{H2}} = \overline{\text{RSSI}}_{i}(\text{T05}_{\text{RELOC}}) + 10 n_i \log_{10}(2{,}437)$ (dengan $d_{3\text{D}}(\text{T05}) = \sqrt{1{,}50^2 + 1{,}50^2 + 1{,}20^2} = \sqrt{5{,}94} \approx 2{,}4372\text{ m}$) pada jendela pra-uji menghilangkan bias lintas-hari tersebut dengan **nol *data leakage***.

![Perbaikan Kalibrasi 1D Antena 2 dan Pergeseran Offset T05 Hari-1 vs Hari-2](../charts/01_cal1d_a2_left_censoring_and_t05_offset.png)

---

## 2. Evaluasi Matriks Penuh Tingkat 1 (`8` Kalibrasi × `7` Agregator × `6` *Solver* = `336` Kombinasi)

Seluruh `336` kombinasi dievaluasi pada *settled window* `U01–U09` (`2026-12-07 14:33–15:28 WITA`). Ringkasan konfigurasi kunci (`TM20` kanonis dan pemenang agregator) disajikan di bawah ini:

| Profil Kalibrasi | Agregator | *Solver* | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | *Inside* / *Boundary* / *Outside* (`m`) | *Clamping* (`27`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `BASE_PERANC_MIX` *(awal)* | `TM20` | `LLS_2D` | `1,454` | `1,505` | `2,284` | `1,395 / 1,615 / 1,353` | `7` (`25,9%`) |
| `BASE_A2CAL_H1` *(awal)* | `TM20` | `LLS_2D` | `1,288` | `1,358` | `1,907` | `1,330 / 1,191 / 1,343` | `3` (`11,1%`) |
| **`PERANC_UNCENS_T05H2`** | **`TM20`** | **`LLS_2D`** | **`1,265`** | **`1,342`** | `2,315` | **`1,123`** `/ 1,229 / 1,444` | **`0` (`0,0%`)** |
| **`PERANC_UNCENS_T05H2`** | **`TM20`** | **`DRSS_ML_BOUNDED`** | **`1,264`** | `1,359` | `1,895` | `1,188 / 1,124 / 1,481` | **`0` (`0,0%`)** |
| **`A2_5PT_H1`** | **`TM20`** | **`NLS_3D_BOUNDED`** | **`1,258`** | **`1,325`** | **`1,778`** | **`0,965`** `/ 1,283 / 1,527` | **`0` (`0,0%`)** |
| `PERANC_UNCENS_T05H2` | `CH_P75_ENV` | `LLS_2D` | `1,244` | **`1,280`** | `1,807` | `1,134 / 1,177 / 1,421` | **`0` (`0,0%`)** |
| `FS_1WAY_N2_T05H2` | `TM20` | `DRSS_ML_BOUNDED` | `1,237` | `1,329` | `1,833` | `1,204 / 1,086 / 1,420` | **`0` (`0,0%`)** |
| **`FS_BACKSCAT_G4_T05H2`** | **`TM20`** | **`DRSS_ML_BOUNDED`** | **`1,207`** | **`1,297`** | **`1,690`** | `1,228 / 1,060 / 1,333` | **`0` (`0,0%`)** |
| **`FS_BACKSCAT_G4_T05H2`** | **`RAW_MEAN`** | **`DRSS_ML_BOUNDED`** | **`1,205`** | **`1,294`** | **`1,669`** | `1,227 / 1,062 / 1,325` | **`0` (`0,0%`)** |

*(Catatan paritas baseline: `BASE_PERANC_MIX` mencatat `MAE = 1,454 m` [`1,4544 m`] menggunakan parameter OLS Hari-1 tak-dibulatkan langsung dari CSV, berbeda `0,001 m` terhadap `1,455 m` pada laporan `stage2-2d-evaluation` yang memakai `A1` terbulatkan `-74,68 dBm / n = 0,823`.)*

![Peta Panas Matriks Kombinasi Tingkat 1 RSSI-Only](../charts/02_tier1_rssi_matrix_heatmap.png)

**Tiga temuan utama matriks `336` kombinasi RSSI-Only:**
1. **Penyelarasan `T05_RELOC` menyelamatkan `Per-Jangkar` dan menghapus *clamping* total**: MAE `Per-Jangkar + LLS` turun **`-13,0%`** (`1,454 → 1,265 m`), mengungguli `A2Cal` (`1,288 m`), dan memangkas *clamping* 3D→2D dari `25,9%` menjadi **`0,0%` (`0/27`)**.
2. **Kombinasi `A2_5PT_H1 + NLS_3D_BOUNDED` menurunkan galat zona *Inside Hull* ke sub-meter (`0,965 m`)**, sedangkan `Backscatter γ = 4,0 + T05 + DRSS-ML` mencatat batas bawah RSSI-only terbaik **`MAE = 1,205 m` (`RMSE = 1,294 m`)** karena eksponen tinggi meredam amplifikasi derau dan *differential RSSI* membuang pergeseran daya *common-mode* antar-titik.
3. **Batas bawah fisika RSSI-Only (`~1,20 m`)**: Perbedaan antar-agregator (`TM20`, `TM10`, `MEDIAN`, `CH_P75_ENV`, `CH_BAL_TM20`) maupun antar-*solver* linier (`LLS_2D`, `SYM_LLS_2D`, `WLS_2D`) berada dalam rentang sempit `1,20–1,35 m`. Hal ini membuktikan secara objektif bahwa batas akurasi RSSI-only pada dataset Hari-2 bersumber dari kompresi fisika $\Delta\text{RSSI} < 0{,}7\text{ dB}$ akibat rotasi *yaw* per titik dan penalti pola elevasi `2·ΔG_R`, bukan dari kegagalan *Truncated Mean* atau matriks LLS.

---

## 3. Optimasi *Sliding Window*: Ketersediaan `TERKINI` & Presisi Pengulangan ($s_{xy}$) (`216` Kombinasi)

Evaluasi pada jendela non-tumpang-tindih menguji durasi `2,5 s` (`600` jendela total), `3,0 s` (`498` jendela, masih di dalam rentang proposal $\Delta t = 2\text{--}3\text{ s}$), dan `5,0 s` (`300` jendela), ambang $M_{\min} \in \{5, 3\}$, serta `6` *filter* temporal kausal (`NONE`, `EMA 0,20/0,30/0,40`, `MEDIAN3`, `KALMAN_1D`). Seluruh jendela `ANOMALOUS_GEOMETRY` ($\sqrt{f} > 2{,}5\text{ m}$) dieksklusi ketat dari status `TERKINI` serta perhitungan $s_{xy}$ dan `Win MAE / RMSE` (berbeda dengan laporan diagnostik `stage2-2d-evaluation` yang memakai `596` jendela mulai cap waktu bacaan pertama dan mempertahankan jendela anomali dalam `win_valid` untuk tujuan diagnostik):

| Konfigurasi *Sliding Window* | `TERKINI %` | `INSUF %` | `ANOM %` | `U09 OK %` | $s_x$ / $s_y$ (`m`) | $s_{xy}$ (`m`) | `Win MAE / RMSE` (`m`)\* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Baseline: `A2Cal + LLS` (`2,5 s`, `M≥5`, `NONE`)** | `63,7%` | `15,5%` | **`20,8%`** | `18,6%` | `0,109 / 0,085` | `0,144` | `1,261 / 1,326` |
| `A2Cal + LLS` (`2,5 s`, `M≥5`, `EMA 0,20`) | `63,7%` | `15,5%` | `20,8%` | `18,6%` | `0,050 / 0,033` | **`0,064`** | `1,264 / 1,325` |
| `Per-Jangkar T05 + LLS` (`2,5 s`, `M≥5`, `EMA 0,20`) | `63,2%` | `15,5%` | `21,3%` | `7,1%` | `0,049 / 0,113` | `0,126` | **`1,207 / 1,273`** |
| `Per-Jangkar T05 + LLS` (`5,0 s`, `M≥5`, `EMA 0,20`) | `68,3%` | `8,0%` | `23,7%` | `37,1%` | `0,034 / 0,089` | `0,099` | **`1,165 / 1,242`** |
| `A2 5-pt T05 + 3D-NLS` (`3,0 s`, `M≥5`, `NONE`) | **`86,3%`** | `13,7%` | **`0,0%`** | `22,4%` | `0,190 / 0,163` | `0,253` | `1,501 / 1,624` |
| **`A2 5-pt T05 + 3D-NLS` (`3,0 s`, `M≥5`, `KALMAN_1D`)** | **`86,3%`** | `13,7%` | **`0,0%`** | `22,4%` | `0,083 / 0,068` | **`0,108`** | `1,467 / 1,596` |
| **`Per-Jangkar T05 + 3D-NLS` (`3,0 s`, `M≥3`, `KALMAN_1D`)** | **`90,0%`** | `8,8%` | **`1,2%`** | `53,4%` | `0,106 / 0,082` | `0,147` | `1,347 / 1,474` |
| **`Backscatter T05 + 3D-NLS` (`3,0 s`, `M≥5`, `KALMAN_1D`)** | **`86,3%`** | `13,7%` | **`0,0%`** | `22,4%` | `0,036 / 0,035` | **`0,051`** | **`1,221 / 1,269`** |
| **`Backscatter T05 + 3D-NLS` (`3,0 s`, `M≥3`, `KALMAN_1D`)** | **`91,2%`** | `8,8%` | **`0,0%`** | `53,4%` | `0,038 / 0,037` | **`0,054`** | `1,236 / 1,283` |
| **`Backscatter T05 + 3D-NLS` (`5,0 s`, `M≥3`, `KALMAN_1D`)** | **`97,0%`** | **`3,0%`** | **`0,0%`** | **`80,0%`** | **`0,033 / 0,032`** | **`0,047`** | `1,239 / 1,286` |

*\*`Win RMSE` (`win_rmse_m`) = $\sqrt{\frac{1}{9}\sum_{p=1}^{9} \overline{e_p^2}}$ (akar rata-rata MSE berbobot titik setara lintas `U01–U09`).*

![Ketersediaan TERKINI dan Peningkatan Presisi Pengulangan Sliding Window](../charts/03_tier1_window_availability_and_precision.png)

**Dampak praktis pada operasi waktu nyata (`2,5–3,0 s`):**
- Mengganti `LLS 2D` ber-*clamping* menjadi `3D-NLS` berbatas area langsung **menghapus `ANOMALOUS_GEOMETRY` dari `20,8%` → `0,0%`** dan menaikkan ketersediaan `TERKINI` dari **`63,7%` → `86,3%`** (`M_min = 5`) atau **`91,2%`** (`M_min = 3` pada `3,0 s`, hingga **`97,0%`** pada `5,0 s` dengan pemulihan `U09` dari `18,6%` → `80,0%`).
- Penambahan *filter* temporal kausal (`KALMAN_1D` atau `EMA 0,20`) menekan dispersi pengulangan $s_{xy}$ sebesar **`-55%` hingga `-65%`** (`0,144 m → 0,051–0,064 m`) tanpa kebocoran masa depan (*strictly causal*).

---
Kembali ke: [Hub Eksperimen Optimasi](../README.md) | Lanjut ke: [Subbab 2 — Hibrida Deterministik `3D-LDPL + FD-PDoA`](02-tier2-hybrid-ldpl-fdpdoa.md)
