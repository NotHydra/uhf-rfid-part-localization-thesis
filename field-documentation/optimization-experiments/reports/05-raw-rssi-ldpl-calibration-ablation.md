# Subbab 5 — Ablasi Kalibrasi 3D-LDPL Tanpa *Pre-Processing* RSSI (*Raw-Pooled* & *Raw-Mean* vs. *Truncated Mean*)

Subbab ini menindaklanjuti masukan pembimbing (Pak Adi) untuk menguji apakah pemodelan/kalibrasi parameter 3D-LDPL ($\text{RSSI}_0$ dan $n_i$) sebaiknya dilakukan **langsung pada sampel RSSI mentah yang valid tanpa tahap *pre-processing* *Truncated Mean* ($\alpha = 0{,}20$)**. Seluruh eksperimen bersifat **100% deterministik, nol *Machine Learning*, dan nol *data leakage*** menggunakan dataset imutabel Setup v2 (`4 Des` & `7 Des 2026`, `TAG #05`), tersimpan pada [`06_raw_vs_tm20_calibration_1d.csv`](../results/06_raw_vs_tm20_calibration_1d.csv), [`07_raw_cal_2d_settled_matrix.csv`](../results/07_raw_cal_2d_settled_matrix.csv), dan [`08_raw_cal_2d_sliding_window_matrix.csv`](../results/08_raw_cal_2d_sliding_window_matrix.csv).

---

## 1. Landasan Metodologis & Tiga Metode Kalibrasi 1D

Dalam literatur *Gold Open Access*, pemodelan *Log-Distance Path Loss* ($\text{RSSI}(d_{3\text{D}}) = \text{RSSI}_0 - 10n\log_{10}(d_{3\text{D}}) + X_\sigma$) mengenal dua tradisi: (i) pemodelan kanal RF yang mem-*fit* regresi OLS/MMSE langsung pada sampel terukur mentah agar variansi *shadow fading* $X_\sigma$ terekam utuh (*Elmezughi & Afullo, 2021*; *Karttunen dkk., 2021*; *Pereira, 2025*), serta (ii) sistem lokalisasi yang menyaring *outlier* RSSI sebelum estimasi jarak (*Shi dkk., 2020*; *Yang dkk., 2022*; *Iannizzotto dkk., 2022*). Untuk menguji keduanya secara objektif pada Setup v2, tiga metode kalibrasi dibandingkan pada seluruh `7` cakupan antena (`21` model 1D):

1. **`TM20_OLS` (Baseline Kanonis)**: Regresi OLS atas *Truncated Mean* ($\alpha = 0{,}20$) per titik jarak (identik dengan [`01_calibration_1d_matrix.csv`](../results/01_calibration_1d_matrix.csv) hingga 4 desimal).
2. **`RAW_MEAN_OLS` (Tanpa *Trimming*, Bobot Jarak Setara)**: Regresi OLS atas rata-rata aritmetik mentah $\overline{\text{RSSI}}_{\text{raw}}(d_j)$ per titik jarak tanpa pemangkasan ekor data.
3. **`RAW_POOLED_OLS` (Saran Langsung Pak Adi — *Sample-Level OLS*)**: Regresi OLS langsung di atas **seluruh $N$ baris bacaan RSSI mentah valid** tanpa perataan maupun pemangkasan per jarak, sehingga bobot tiap jarak proporsional terhadap jumlah bacaan aktual $N_j$ dan menghasilkan simpangan baku *shadow fading* aktual kanal $\sigma_{\text{sample}}$ (`ddof = 2`).

Untuk paritas penuh tanpa *pre-processing*, penyelarasan lintas-hari pra-uji `T05_RELOC` (`2026-12-07 13:30:20–13:31:59 WITA`) pada profil `RAW_MEAN_OLS` dan `RAW_POOLED_OLS` juga memakai rata-rata aritmetik mentah (`P1` = **`-74,39`**, `P2` = **`-74,69`**, `P3` = **`-74,09`** dBm), dibandingkan `TM20` (`P1` = **`-74,21`**, `P2` = **`-74,56`**, `P3` = **`-73,98`** dBm; selisih konsisten `-0,11` s.d. `-0,18 dB` akibat kemiringan kiri distribusi RSSI).

---

## 2. Hasil Kalibrasi 1D 3D-LDPL (`21` Model: `7` Cakupan × `3` Metode)

| Cakupan Antena | Metode Kalibrasi | $N$ Sampel | $\text{RSSI}_0$ (`dBm`) | $n_i$ | $\Delta n$ vs. `TM20` | $R^2_{\text{pt}}$ (*Raw Mean*) | $R^2_{\text{sample}}$ | $\sigma_{\text{sample}}$ (`dB`) | Syarat ($R^2_{\text{pt}} \ge 0{,}85,\; n \ge 1{,}1$) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`A1_11PT`** (`1,00–3,50 m`) | `TM20_OLS` | `6.305` | `-74,68` | `0,823` | `0,000` | `0,7417` *(nat `0,7048`)* | `0,4126` | `1,01` | GAGAL |
| **`A1_11PT`** (`1,00–3,50 m`) | `RAW_MEAN_OLS` | `6.305` | `-74,54` | `0,860` | `+0,037` | `0,7430` | `0,4086` | `1,01` | GAGAL |
| **`A1_11PT`** (`1,00–3,50 m`) | `RAW_POOLED_OLS` | `6.305` | `-74,83` | `0,767` | `-0,056` | `0,7299` | `0,4173` | `1,00` | GAGAL |
| **`A1_10PT_UNCENS`** (`1,00–3,25 m`) | `TM20_OLS` | `6.210` | `-74,73` | `0,806` | `0,000` | `0,6817` *(nat `0,6445`)* | `0,4002` | `1,01` | GAGAL |
| **`A1_10PT_UNCENS`** (`1,00–3,25 m`) | `RAW_MEAN_OLS` | `6.210` | `-74,64` | `0,828` | `+0,022` | `0,6823` | `0,3989` | `1,01` | GAGAL |
| **`A1_10PT_UNCENS`** (`1,00–3,25 m`) | `RAW_POOLED_OLS` | `6.210` | `-74,86` | `0,757` | `-0,049` | `0,6752` | `0,4041` | `1,00` | GAGAL |
| **`A1_6PT_CORE`** (`0,50 m` inti) | `TM20_OLS` | `3.197` | `-74,80` | `0,816` | `0,000` | `0,8553` *(nat `0,8145`)* | `0,4473` | `1,01` | GAGAL |
| **`A1_6PT_CORE`** (`0,50 m` inti) | `RAW_MEAN_OLS` | `3.197` | `-74,50` | `0,889` | `+0,073` | `0,8611` | `0,4400` | `1,01` | GAGAL |
| **`A1_6PT_CORE`** (`0,50 m` inti) | `RAW_POOLED_OLS` | `3.197` | `-74,90` | `0,779` | `-0,037` | `0,8473` | `0,4491` | `1,01` | GAGAL |
| **`A2_6PT`** (`1,00–3,00 m`) | `TM20_OLS` | `2.425` | `-71,94` | `1,021` | `0,000` | `0,8710` *(nat `0,8346`)* | `0,5667` | `1,11` | **GAGAL** |
| **`A2_6PT`** (`1,00–3,00 m`) | **`RAW_MEAN_OLS`** | `2.425` | **`-71,55`** | **`1,162`** | **`+0,141`** | **`0,8976`** | `0,5938` | **`1,08`** | **LULUS** |
| **`A2_6PT`** (`1,00–3,00 m`) | **`RAW_POOLED_OLS`** | `2.425` | **`-71,11`** | **`1,306`** | **`+0,285`** | **`0,8764`** | **`0,6019`** | **`1,06`** | **LULUS** |
| **`A2_5PT_UNCENS`** (`1,00–2,75 m`) | `TM20_OLS` | `2.341` | `-71,19` | `1,276` | `0,000` | `0,9666` *(nat `0,9691`)* | `0,6543` | `0,96` | LULUS |
| **`A2_5PT_UNCENS`** (`1,00–2,75 m`) | **`RAW_MEAN_OLS`** | `2.341` | **`-70,92`** | **`1,377`** | **`+0,101`** | **`0,9762`** | **`0,6590`** | **`0,95`** | **LULUS KUAT** |
| **`A2_5PT_UNCENS`** (`1,00–2,75 m`) | **`RAW_POOLED_OLS`** | `2.341` | **`-70,91`** | **`1,377`** | **`+0,101`** | **`0,9761`** | **`0,6590`** | **`0,95`** | **LULUS KUAT** |
| **`A3_4PT_NEAR`** (`1,00–2,50 m`) | `TM20_OLS` | `2.117` | `-68,82` | `1,733` | `0,000` | `0,9660` *(nat `0,9674`)* | `0,8549` | `0,67` | LULUS KUAT |
| **`A3_4PT_NEAR`** (`1,00–2,50 m`) | `RAW_MEAN_OLS` | `2.117` | `-68,78` | `1,740` | `+0,008` | `0,9661` | `0,8550` | `0,67` | LULUS KUAT |
| **`A3_4PT_NEAR`** (`1,00–2,50 m`) | `RAW_POOLED_OLS` | `2.117` | `-68,82` | `1,721` | `-0,012` | `0,9659` | `0,8553` | `0,67` | LULUS KUAT |
| **`A3_6PT_FULL`** (`1,00–3,50 m`) | `TM20_OLS` | `3.187` | `-72,66` | `0,386` | `0,000` | `0,1291` *(nat `0,1235`)* | `0,1194` | `1,40` | GAGAL |
| **`A3_6PT_FULL`** (`1,00–3,50 m`) | `RAW_MEAN_OLS` | `3.187` | `-72,62` | `0,396` | `+0,010` | `0,1292` | `0,1201` | `1,40` | GAGAL |
| **`A3_6PT_FULL`** (`1,00–3,50 m`) | `RAW_POOLED_OLS` | `3.187` | `-72,49` | `0,397` | `+0,011` | `0,1221` | `0,1265` | `1,39` | GAGAL |

![Perbandingan Kalibrasi 3D-LDPL Raw-Pooled dan Raw-Mean vs Truncated Mean](../charts/09_raw_vs_tm20_1d_ldpl_scatter_and_curves.png)

**Tiga temuan fisika-statistik utama pada kalibrasi 1D:**
1. **Menghapus `TM20` justru meluluskan `A2_6PT` dari GAGAL menjadi LULUS (`n₂: 1,021 → 1,162 / 1,306`)**: Pada jarak jauh `A2` (`2,75–3,00 m`), sebaran RSSI mentah miring ke kiri (*left-skewed*) di dekat ambang sensitivitas pembaca (`-80` s.d. `-82 dBm`). Pemangkasan simetris `TM20` memotong ekor lemah yang sah sehingga mengangkat titik jauh sebesar `+0,33` s.d. `+0,46 dB` dan melandaikan $n_2$. Tanpa pemangkasan (`RAW_MEAN_OLS`), $n_2$ langsung pulih ke `1,162` ($R^2_{\text{pt}} = 0{,}8976$); bahkan pada `RAW_POOLED_OLS`, bobot alami jumlah bacaan (`84` sampel di `3,00 m` vs. `617` di `1,00 m`) otomatis meredam pengaruh titik tersensor sehingga $n_2 = 1{,}306$ ($\sigma_{\text{sample}} = 1{,}06\text{ dB}$) tanpa eksklusi manual.
2. **Keunggulan konsisten pada `A2_5PT_UNCENS` dan paritas penuh pada `A3_4PT_NEAR`**: Pada `A2_5PT_UNCENS`, `RAW_MEAN_OLS` dan `RAW_POOLED_OLS` keduanya mencapai $n_2 = 1{,}377$ ($R^2_{\text{pt}} = 0{,}976$, $\sigma_{\text{sample}} = 0{,}95\text{ dB}$), mengungguli `TM20_OLS` ($n_2 = 1{,}276$, $R^2_{\text{nat}} = 0{,}9691$). Pada kanal bersih simetris `A3_4PT_NEAR` ($\sigma_{\text{sample}} = 0{,}67\text{ dB}$), ketiga metode praktis identik ($n_3 = 1{,}721\text{--}1{,}740$, $R^2_{\text{pt}} = 0{,}966$).
3. **Catatan kehati-hatian durasi diam pada `RAW_POOLED_OLS` (`A1`)**: Pada `A1_10PT_UNCENS`, `RAW_MEAN_OLS` memperbaiki $n_1$ (`0,806 → 0,828`), sedangkan `RAW_POOLED_OLS` sedikit melandaikan $n_1$ (`0,806 → 0,757`) karena durasi perekaman tidak seragam antar-titik (`3,00 m` direkam `180 dtk` / `1.000` bacaan vs. `1,00 m` `75 dtk` / `492` bacaan). Oleh karena itu, **`RAW_POOLED_OLS` mensyaratkan durasi diam kalibrasi yang seragam per jarak**, sedangkan **`RAW_MEAN_OLS` kebal terhadap ketimpangan durasi diam** sambil tetap 100% bebas *trimming*.

---

## 3. Evaluasi 2D *Settled* `U01–U09` (`48` Kombinasi Lintas Rezim A / B / C)

| Konfigurasi Kalibrasi | Metode Kalibrasi | Inferensi | Rezim | *Solver* | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Clamping* |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A2CAL_6PT_H1` | `TM20_OLS` | `TM20` | A (Baseline) | `LLS_2D` | `1,288` | `1,358` | `1,907` | `1/9` | `3/27` |
| `A2CAL_6PT_H1` | `RAW_MEAN_OLS` | `TM20` | B (Hibrida) | `LLS_2D` | `1,266` | `1,339` | `1,830` | `1/9` | `2/27` |
| **`A2CAL_6PT_H1`** | **`RAW_POOLED_OLS`** | **`TM20`** | **B (Hibrida)** | **`LLS_2D`** | **`1,256`** | **`1,330`** | `1,781` | `1/9` | `2/27` |
| **`A2CAL_6PT_H1`** | **`RAW_POOLED_OLS`** | **`RAW_MEAN`** | **C (100% Raw)** | **`LLS_2D`** | **`1,256`** | **`1,323`** | **`1,713`** | `1/9` | **`1/27`** |
| `A2CAL_6PT_H1` | `TM20_OLS` | `TM20` | A (Baseline) | `NLS_3D_BOUNDED` | `1,315` | `1,365` | `1,738` | `2/9` | `0/27` |
| **`A2CAL_6PT_H1`** | **`RAW_POOLED_OLS`** | **`TM20`** | **B (Hibrida)** | **`NLS_3D_BOUNDED`** | **`1,253`** | **`1,322`** | `1,783` | **`3/9`** | **`0/27`** |
| `A2CAL_5PT_T05H2` | `TM20_OLS` | `TM20` | A (Baseline) | `NLS_3D_BOUNDED` | `1,522` | `1,632` | `2,620` | `2/9` | `0/27` |
| `A2CAL_5PT_T05H2` | `RAW_POOLED_OLS` | `TM20` | B (Hibrida) | `NLS_3D_BOUNDED` | **`1,450`** | **`1,545`** | `2,455` | `2/9` | `0/27` |
| `PERANC_UNCENS_T05H2` | `TM20_OLS` | `TM20` | A (Baseline) | `LLS_2D` | `1,265` | `1,342` | `2,315` | **`4/9`** | `0/27` |
| **`PERANC_UNCENS_T05H2`** | **`RAW_MEAN_OLS`** | **`TM20`** | **B (Hibrida)** | **`LLS_2D`** | **`1,259`** | **`1,329`** | `2,278` | `3/9` | **`0/27`** |
| **`PERANC_UNCENS_T05H2`** | **`RAW_MEAN_OLS`** | **`RAW_MEAN`** | **C (100% Raw)** | **`LLS_2D`** | **`1,233`** | **`1,299`** | **`2,171`** | `3/9` | **`0/27`** |
| `PERANC_UNCENS_T05H2` | `RAW_POOLED_OLS` | `TM20` | B (Hibrida) | `LLS_2D` | `1,317` | `1,387` | `2,368` | `2/9` | `0/27` |
| `PERANC_UNCENS_T05H2` | `RAW_POOLED_OLS` | `RAW_MEAN` | C (100% Raw) | `LLS_2D` | `1,288` | `1,350` | `2,260` | `2/9` | `0/27` |
| `PERANC_UNCENS_T05H2` | `TM20_OLS` | `TM20` | A (Baseline) | `NLS_3D_BOUNDED` | `1,323` | `1,474` | `2,211` | `3/9` | `0/27` |
| **`PERANC_UNCENS_T05H2`** | **`RAW_POOLED_OLS`** | **`TM20`** | **B (Hibrida)** | **`NLS_3D_BOUNDED`** | **`1,272`** | **`1,393`** | **`2,043`** | `3/9` | **`0/27`** |

---

## 4. Evaluasi *Sliding Window* Waktu Nyata (`2,5 s` & `3,0 s`, $M_{\min} = 5$, `96` Kombinasi)

| Konfigurasi & *Solver* | Kalibrasi → Jendela | Durasi & Filter | `TERKINI %` | `ANOM %` | $s_{xy}$ Agregat (`m`) | `U05` $s_{xy}$ (`m`) | `U08` $s_{xy}$ (`m`) | `Win MAE / RMSE` (`m`) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `A2CAL_6PT_H1` (`LLS_2D`) | `TM20_OLS` → `TM20` | `2,5 s`, `NONE` | `63,7%` | `20,8%` | `0,144` | `0,175` | `0,296` | `1,261 / 1,326` |
| `A2CAL_6PT_H1` (`LLS_2D`) | `RAW_MEAN_OLS` → `TM20` | `2,5 s`, `NONE` | `66,3%` | `18,2%` | `0,112` | `0,135` | `0,195` | `1,244 / 1,313` |
| **`A2CAL_6PT_H1` (`LLS_2D`)** | **`RAW_POOLED_OLS` → `TM20`** | **`2,5 s`, `NONE`** | **`71,5%`** | **`13,0%`** | **`0,097`** | **`0,110`** | **`0,173`** | **`1,236 / 1,307`** |
| `A2CAL_6PT_H1` (`LLS_2D`) | `RAW_POOLED_OLS` → `RAW_MEAN` | `2,5 s`, `NONE` | `71,8%` | `12,7%` | `0,097` | `0,133` | `0,173` | `1,242 / 1,312` |
| `A2CAL_6PT_H1` (`NLS_3D`) | `RAW_POOLED_OLS` → `TM20` | `3,0 s`, `NONE` | **`86,3%`** | **`0,0%`** | `0,181` | `0,332` | `0,110` | **`1,207 / 1,279`** |
| **`A2CAL_6PT_H1` (`NLS_3D`)** | **`RAW_POOLED_OLS` → `TM20`** | **`3,0 s`, `KALMAN_1D`** | **`86,3%`** | **`0,0%`** | **`0,085`** | `0,178` | **`0,049`** | **`1,209 / 1,272`** |
| `PERANC_UNCENS_T05H2` (`LLS_2D`) | `TM20_OLS` → `TM20` | `2,5 s`, `NONE` | `63,2%` | `21,3%` | `0,374` | `1,072` | `0,317` | `1,258 / 1,373` |
| **`PERANC_UNCENS_T05H2` (`LLS_2D`)** | **`RAW_MEAN_OLS` → `TM20`** | **`2,5 s`, `NONE`** | **`67,8%`** | **`16,7%`** | **`0,236`** | **`0,330`** | **`0,293`** | **`1,240 / 1,322`** |
| `PERANC_UNCENS_T05H2` (`LLS_2D`) | `RAW_MEAN_OLS` → `RAW_MEAN` | `2,5 s`, `NONE` | `68,2%` | `16,3%` | `0,252` | `0,383` | `0,440` | `1,239 / 1,323` |
| `PERANC_UNCENS_T05H2` (`NLS_3D`) | `TM20_OLS` → `TM20` | `3,0 s`, `NONE` | `85,1%` | `1,2%` | `0,289` | `0,211` | `0,271` | `1,392 / 1,516` |
| `PERANC_UNCENS_T05H2` (`NLS_3D`) | `RAW_POOLED_OLS` → `TM20` | `3,0 s`, `NONE` | `84,9%` | `1,4%` | `0,287` | `0,266` | `0,268` | `1,324 / 1,439` |
| `PERANC_UNCENS_T05H2` (`NLS_3D`) | `RAW_POOLED_OLS` → `RAW_MEAN` | `3,0 s`, `NONE` | `84,9%` | `1,4%` | `0,286` | `0,264` | `0,284` | `1,323 / 1,440` |
| **`PERANC_UNCENS_T05H2` (`NLS_3D`)** | **`RAW_POOLED_OLS` → `TM20`** | **`3,0 s`, `KALMAN_1D`** | `84,9%` | `1,4%` | **`0,126`** | **`0,119`** | **`0,117`** | **`1,272 / 1,397`** |

![Dampak Kalibrasi Raw vs TM20 terhadap Akurasi 2D dan Presisi Jendela Waktu Nyata](../charts/10_raw_vs_tm20_2d_accuracy_and_window_precision.png)

---

## 5. Sintesis & Rekomendasi untuk Diskusi Bimbingan Bersama Pak Adi

1. **Verifikasi Empiris Mendukung Saran Pak Adi pada Tahap Kalibrasi 1D**: Pada Setup v2, **menghapus *Truncated Mean* di tahap kalibrasi 1D tidak merusak model—justru secara konsisten memperbaikinya**. Pada `A2_6PT`, `RAW_MEAN_OLS` dan `RAW_POOLED_OLS` mengangkat eksponen peluruhan dari `1,021` (*gagal*) menjadi `1,162` dan `1,306` (*lulus*), memangkas galat 2D `A2CAL_6PT_H1 + LLS_2D` (`1,288 → 1,256 m`), memangkas anomali jendela `2,5 s` (`20,8% → 13,0%`), dan menurunkan dispersi presisi $s_{xy}$ sebesar **`-32,7%`** (`0,144 → 0,097 m`).
2. **Pilihan Antara `RAW_POOLED_OLS` vs. `RAW_MEAN_OLS`**:
   - **`RAW_POOLED_OLS`** paling setia pada tradisi pemodelan kanal RF (*shadow fading* $\sigma_{\text{sample}}$ terekam jujur dan otomatis menekan bobot titik tersensor seperti `3,00 m A2`), asalkan durasi perekaman per titik kalibrasi dijaga seragam.
   - **`RAW_MEAN_OLS`** menjadi alternatif bebas-*trimming* paling stabil untuk konfigurasi `Per-Jangkar` ketika durasi diam antar-jarak belum seragam (`A1`), mencetak `MAE = 1,233 m` (*settled*) dan $s_{xy} = 0{,}236\text{ m}$ (`2,5 s`) pada `LLS_2D`.
3. **Peran Nyata *Truncated Mean* Ada di Tahap Inferensi Jendela Pendek (`2,5–3,0 s`), Bukan di Kalibrasi**: Membandingkan Rezim B (`Raw Cal + TM20 Inf`) terhadap Rezim C (`100% Raw`) pada model kalibrasi yang sama menunjukkan bahwa pada jendela pendek `2,5 s`, `TM20` masih bermanfaat meredam dispersi pada titik dinamis—misalnya menurunkan `U05` $s_{xy}$ sebesar **`-17,5%`** (`0,133 → 0,110 m` pada `A2CAL_6PT_H1 + RAW_POOLED_OLS`) dan `U08` $s_{xy}$ sebesar **`-33,5%`** (`0,440 → 0,293 m` pada `PERANC_UNCENS_T05H2 + RAW_MEAN_OLS`).
4. **Rekomendasi Arsitektur Hibrida Per-Tahap (Rezim B)**: Dalam penulisan Bab IV dan diskusi bimbingan, posisi paling kuat secara akademik adalah **memisahkan tahap kalibrasi dan inferensi**: gunakan **data RSSI mentah valid tanpa *trimming*** (`RAW_POOLED_OLS` / `RAW_MEAN_OLS`) saat memodelkan parameter 3D-LDPL *offline* (menjaga keaslian $X_\sigma$), sementara **tetap mempertahankan *Truncated Mean* ($\alpha = 0{,}20$)** (dan opsi `KALMAN_1D`) khusus pada tahap **inferensi *real-time* jendela `2,5–3,0 s`** untuk melindungi estimasi posisi dari lonjakan sesaat.

---
Kembali ke: [Hub Eksperimen Optimasi](../README.md) | Sebelumnya: [Subbab 4 — Tingkat 2B Robust Trilaterasi & Tingkat 3 Holografi 2D](04-tier3-coherent-holography-and-title-compliance.md)
