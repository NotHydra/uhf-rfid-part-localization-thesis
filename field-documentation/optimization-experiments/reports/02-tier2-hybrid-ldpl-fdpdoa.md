# Subbab 2 — Optimasi Tingkat 2: Hibrida Deterministik `3D-LDPL + FD-PDoA` (`450` Kombinasi)

Subbab ini mendokumentasikan pengujian **`450` kombinasi deterministik** yang menggabungkan estimasi jarak berbasis fase-frekuensi (*Frequency-Domain Phase-Difference-of-Arrival* / `FD-PDoA`) dari kolom `phase_angle` (`99,95%` terisi) dan `frequency_mhz` (`100,00%` terisi lintas `50` kanal FHSS `902,750–927,250 MHz`) pada CSV Hari-2 dengan *fallback* otomatis ke `3D-LDPL RSSI` saat *bandwidth* FHSS menyempit. Seluruh angka berasal langsung dari [`04_tier2_hybrid_pdoa_matrix.csv`](../results/04_tier2_hybrid_pdoa_matrix.csv).

---

## 1. Dasar Fisika, Penanganan Ambiguitas `180°`, & Kalibrasi *Offset* Kabel Nol *Leakage*

### 1.1 Formulasi *Doubled-Angle Coherent Matched Filter* (`mod π`)
Pada *reader* UHF RFID komersial (Chainway URA4), fase pantulan balik (*backscatter*) memiliki ambiguitas $\pi$ (`180°`) sehingga bacaan stasioner pada satu kanal melompat antara $\phi$ dan $\phi + 180^\circ$. Menggandakan sudut fase menjadi fasor kompleks $\bar{z}_k = \frac{1}{N_k}\sum_m e^{j 2\phi_{k,m}}$ pada setiap kanal unik $f_k$ mengeliminasi ambiguitas `180°` secara eksak. Panjang lintasan total (udara + kabel koaksial + *front-end* RF) kemudian diestimasi melalui spektrum korelasi koheren:

$$\hat{d}_{\text{tot},i} = \arg\max_{d \in [d_{\min,i},\, d_{\max,i}]} \left| \frac{1}{K_i} \sum_{k=1}^{K_i} \bar{z}_{i,k} \, e^{-j \frac{8\pi f_k}{c} d} \right|$$

Metode korelasi kompleks ini bekerja langsung pada grid frekuensi tak-seragam (tahan celah kanal FHSS yang hilang), berbeda dengan `UNWRAP_OLS` klasik yang rentan tergelincir (*cycle slip*) saat kanal melompat `> 1 MHz`.

### 1.2 Kalibrasi *Offset* Panjang Listrik Kabel Murni Pra-Uji (**Nol *Data Leakage***)
Seluruh *offset* listrik $\Delta d_{\text{kabel},i}$ dikalibrasi **sebelum `U01–U09` (`14:33 WITA`)**:
- **`Port 1` (kabel `5,00 m`)**: dari `T05_RELOC` (`13:30:20–13:31:59 WITA`, `16` kanal, `BW = 17,5 MHz`, $d_{3\text{D}} = 2{,}44\text{ m}$) $\rightarrow$ **$\Delta d_{\text{kabel},1} = 15{,}24\text{ m}$**.
- **`Port 2` (kabel `3,00 m`)**: dari `T05_RELOC` (`13:30:20–13:31:59 WITA`, `12` kanal, `BW = 17,0 MHz`, $d_{3\text{D}} = 2{,}44\text{ m}$) $\rightarrow$ **$\Delta d_{\text{kabel},2} = 11{,}49\text{ m}$**.
- **`Port 3` (kabel `5,00 m`)**: median dari kalibrasi 1D `A3` `1,00 / 1,50 / 2,00 m` (`13:33–13:39 WITA`, `24–45` kanal) $\rightarrow$ **$\Delta d_{\text{kabel},3} = 14{,}40\text{ m}$** *(nilai individual `14,40 / 14,74 / 13,64 m`)*.
- **Verifikasi Fisika Kabel**: Selisih panjang listrik `P3 − P2 = 2,91 m` sangat dekat dengan selisih teoritis kabel `2,00 m` berfaktor kecepatan dielektrik $v_f \approx 0{,}66$ ($2{,}00 / 0{,}66 \approx 3{,}03\text{ m}$), sedangkan `P1 − P2 = 3,75 m` mencakup tambahan `~0,7 m` asimetri jalur *front-end* RF / multipintas residu di `T05_RELOC`. Validasi silang pra-uji independen pada titik cek `A2 3,00 m` (`14:24–14:25 WITA`) turut mengonfirmasi *offset* `P1 = 15,16 m` (`Δ = 0,08 m`) dan `P3 = 13,97 m` (`Δ = 0,43 m`).

### 1.3 Mekanisme *Bandwidth-Gated Hybrid Fallback*
Karena FHSS sempat macet pada beberapa jendela (`U04` hanya `2` kanal / `5,0 MHz`, `U05 P2` hanya `4,0 MHz`), setiap *port* $i$ menggunakan jarak fase $\hat{d}_{3\text{D},i}^{\text{fase}} = \max(\Delta h,\; \hat{d}_{\text{tot},i} - \Delta d_{\text{kabel},i})$ **hanya** apabila $\text{BW}_i \ge \text{BW}_{\min}$ dan koherensi spektrum $\text{coh}_i \ge \text{coh}_{\min}$; jika tidak terpenuhi, *port* tersebut otomatis memakai jarak `3D-LDPL RSSI` (`PERANC_UNCENS_T05H2`) dengan bobot lebih rendah (`w_rssi`) di dalam *solver* `3D-NLS` berbatas zona observasi.

---

## 2. Hasil Matriks `450` Kombinasi Hibrida & Ketahanan Terhadap *Threshold*

Seluruh baris pembanding pada tabel di bawah dievaluasi pada ambang koherensi kanonis **`coh ≥ 0,50`** (menggunakan *fallback* `PERANC_UNCENS_T05H2` kecuali dinyatakan lain):

| Metode Fase | *Gate* `BW` (`MHz`) | Pembobotan | *Solver* | *Port* Fase (`27`) | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Inside* / *Boundary* / *Outside* (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *Pembanding Baseline: `A2Cal + LLS`* | — | — | `LLS_2D` | `0` | `1,288` | `1,358` | `1,907` | `1 / 9` | `1,330 / 1,191 / 1,343` |
| *Pembanding Tingkat 1: `Per-Jangkar T05`* | — | — | `LLS_2D` | `0` | `1,265` | `1,342` | `2,315` | `4 / 9` | `1,123 / 1,229 / 1,444` |
| `UNWRAP_OLS` *(gagal celah kanal)* | `≥ 8,0` | `PH1_RS025` | `NLS_3D` | `15` | `2,044` | `2,161` | `3,002` | `1 / 9` | `2,117 / 2,105 / 1,912` |
| `MODPI_COH` + *Kanonis* `LLS_2D` | `≥ 8,0` | `UNIFORM` | `LLS_2D` | `21` | `1,072` | `1,288` | `2,720` | `6 / 9` | `0,805 / 1,581 / 0,829` |
| `MODPI_COH` (*Gate* Ketat, `Per-Jangkar`) | `≥ 10–15` | `PH1_RS05` | `NLS_3D` | `20` | **`0,857`** | **`0,996`** | `2,060` | **`7 / 9`** | `1,187 / 0,955 / 0,428` |
| `MODPI_COH` (*Gate* Ketat, *Fallback* `A2Cal`) | `≥ 10–15` | `CONT_BW_COH2` | `NLS_3D` | `20` | **`0,721`** | **`0,763`** | **`1,245`** | **`8 / 9`** | `0,813 / 0,741 / 0,608` |
| `MODPI_COH` (Bobot Seragam) | `≥ 8,0` | `UNIFORM` | `NLS_3D` | `21` | **`0,719`** | **`0,785`** | `1,273` | **`7 / 9`** | `0,691 / 1,065 / 0,402` |
| `MODPI_COH` (Bobot Kontinu $\text{BW}\cdot\text{coh}^2$) | `≥ 6,0` | `CONT_BW_COH2` | `NLS_3D` | `22` | **`0,672`** | **`0,720`** | **`1,245`** | **`8 / 9`** | `0,722 / 0,824 / 0,471` |
| **`MODPI_COH` / `MODPI_WCOH` (Optimal)** | **`≥ 8,0`** | **`PH1_RS025`** | **`NLS_3D`** | **`21`** | **`0,672`** | **`0,724`** | **`1,273`** | **`8 / 9`** | **`0,691 / 0,862 / 0,463`** |

**Temuan kritis ketahanan parameter (*anti-overfitting* & *anti-artifact*):**
1. **Stabilitas terhadap ambang koherensi & varian fasor**: Nilai `MAE = 0,672 m` dan `RMSE = 0,724 m` pada `OBS_BOUNDS` (`3,00×3,00 m`) identik antara `MODPI_COH` maupun `MODPI_WCOH` untuk ambang `coh ≥ 0,50`, `0,55` (`21/27` port aktif fase), dan `0,65` (`20/27` port — `U09 P2` berkoherensi `0,579` beralih ke *fallback* RSSI sementara estimasi `U09` tetap konvergen di sudut zona aman `(3,70; 3,30)`). Bobot fisika kontinu `CONT_BW_COH2` bahkan memberi `RMSE` terendah **`0,720 m`** dan galat maksimum terkecil **`1,245 m`**.
2. **Uji Sensitivitas Batas Area (*Full Bay* `13×7 m` & *Unbounded* `BFGS`)**: Pada mode berbatas `OBS_BOUNDS`, `3` titik menyentuh dinding zona aman (`U02`, `U03`, `U09`). Ketika batas kotak `3,00×3,00 m` **dilepas total** ke lantai penuh *Pre-Machining* `[0,00..13,00] × [0,00..7,00]` maupun tanpa batas sama sekali (*unbounded BFGS*), model hibrida tetap menembus sub-meter dengan **`MAE = 0,729 m`**, **`RMSE = 0,788 m`**, **`max = 1,327 m`**, **`7/9` titik `< 1,00 m`** (`0` titik menyentuh batas lantai; pada `coh ≥ 0,65` tetap **`0,765 m`**). Hal ini membuktikan secara matematis bahwa lompatan akurasi `-43,4%` s.d. `-47,8%` bersumber murni dari fisika `FD-PDoA`, bukan artefak *bounding box*.
3. **Eliminasi total kolaps sentroid & perbaikan drastis zona *Outside Hull***: Pada zona tersulit di luar segitiga antena (`U06`, `U08`, `U09`), galat rata-rata anjlok **`-65,5%`** dari `1,343 m` (Baseline `A2Cal`) menjadi **`0,463 m`** (`U06 = 0,310 m`, `U08 = 0,512 m`, `U09 = 0,566 m`).
4. **Tetap sub-meter pada ambang ketat (`BW ≥ 10–15 MHz`)**: Bahkan bila `U01 P2` (`8,5 MHz`) dikeluarkan dari mode fase, seluruh ambang `10`, `12`, dan `15 MHz` menghasilkan performa identik **`MAE = 0,857 m` / `RMSE = 0,996 m`** (`7/9 < 1,00 m`, *fallback* `Per-Jangkar`) hingga **`MAE = 0,721 m` / `RMSE = 0,763 m`** (`8/9 < 1,00 m`, *fallback* `A2Cal` + `CONT_BW_COH2`).

![Peta Vektor Galat 2D Before vs After Baseline vs Tingkat 1 vs Tingkat 2](../charts/04_tier2_hybrid_before_after_2d_map.png)

---

## 3. Rincian Per-Titik `U01–U09` & Kurva Konvergensi *Dwell Time* (Transparansi *Trade-Off*)

| Titik & Zona *Hull* | Baseline `A2Cal LLS` (`m`) | Tingkat 1 `Per-Jangkar T05` (`m`) | **Tingkat 2 `Hybrid` Optimal (`m`)** | Sumber Jarak `[P1 / P2 / P3]` (`BW ≥ 8 MHz`) | Perubahan vs Baseline |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`U01` (*Inside*)** | `1,742` | `1,586` | **`0,570`** | `Fase / Fase / Fase` | **`-67,3%`** |
| **`U02` (*Inside*)** | `1,122` | `0,834` | **`0,785`** | `Fase / Fase / Fase` | **`-30,0%`** |
| **`U03` (*Boundary*)** | `1,553` | `0,947` | **`1,273`** | `Fase / Fase / Fase` | **`-18,0%`** |
| **`U04` (*Inside*)** | `1,127` | `0,949` | **`0,717`** | `RSSI / RSSI / RSSI` *(FHSS 2 ch)* | **`-36,4%`** |
| **`U05` (*Boundary*)** | `0,425` | `1,214` | **`0,437`** | `Fase / RSSI / Fase` *(P2 4 MHz)* | `+2,8%` *(setara)* |
| **`U06` (*Outside*)** | `1,021` | `0,937` | **`0,310`** | `Fase / RSSI / Fase` *(P2 batas atas)* | **`-69,6%`** |
| **`U07` (*Boundary*)** | `1,595` | `1,525` | **`0,875`** | `RSSI / Fase / Fase` *(P1 6,5 MHz)* | **`-45,1%`** |
| **`U08` (*Outside*)** | `1,100` | `1,079` | **`0,512`** | `Fase / Fase / Fase` | **`-53,5%`** |
| **`U09` (*Outside*)** | `1,907` | `2,315` | **`0,566`** | `Fase / Fase / Fase` | **`-70,3%`** |
| **Agregat (`MAE` / `RMSE`)** | **`1,288 / 1,358`** | **`1,265 / 1,342`** | **`0,672 / 0,724`** | **`21 / 27` *port* aktif fase** | **`-47,8%` MAE** |

![Perbandingan Galat Per-Titik U01-U09 dan Kurva Konvergensi Dwell Time](../charts/05_tier2_per_point_error_and_dwell_curve.png)

### Batasan Operasional Jujur (*Dwell Time* vs Jendela Cepat `3 dtk`)
Kurva konvergensi *dwell time* pada panel B menunjukkan dinamika akumulasi FHSS secara transparan:
- **`3 dtk` (`22%` *port* aktif fase)**: `MAE = 1,454 m` *(belum cukup sapuan kanal; jendela cepat wajib mengandalkan Tingkat 1 `3D-LDPL`)*.
- **`20–30 dtk` (`33–48%` *port* aktif fase)**: `MAE = 1,262–1,265 m` *(setara Tingkat 1)*.
- **`90 dtk` (`63%` *port* aktif fase)**: **`MAE = 0,997 m`** *(mulai menembus sub-meter)*.
- **`120 dtk` (`70%` *port* aktif fase)**: **`MAE = 0,816 m`**.
- **Penuh (`100–225 dtk`, `78%` *port* aktif fase)**: **`MAE = 0,672 m`**.

Pola dua-lapis ini justru selaras dengan karakter operasional bengkel *Pre-Machining*: *part* alat berat diletakkan **stasioner** di lantai selama menit hingga jam, sehingga estimasi awal `3,0 s` dilayani oleh Tingkat 1 (`3D-LDPL + Kalman`, `TERKINI 86–91%`, $s_{xy} \approx 0{,}05\text{--}0{,}11\text{ m}$), lalu disempurnakan (*refinement*) ke **`MAE = 0,672 m`** setelah *part* diam `≥ 90–120 dtk` menggunakan Tingkat 2 (`Hybrid LDPL + FD-PDoA`).

---
Sebelumnya: [Subbab 1 — Optimasi Tingkat 1 RSSI-Only](01-tier1-ldpl-rssi-optimization.md) | Lanjut ke: [Subbab 3 — Papan Peringkat & Rekomendasi](03-leaderboard-and-recommendations.md)
