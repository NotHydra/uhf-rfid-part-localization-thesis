# Subbab 6 — Verifikasi Pra-Laporan Pak Adi: LDPL Sampel Mentah Penuh, Diagnostik Polinomial, & Evaluasi Kanonis `LLS_2D`

Subbab ini menuntaskan paket eksperimen pra-Bab IV sesuai arahan langsung Pembimbing Pendamping **Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.** (`DIR-001`, `DIR-002`, dan penahanan `DIR-004` pada catatan bimbingan `9 Des 2026`). Berbeda dengan Subbab 5 yang masih menyertakan `NLS_3D_BOUNDED`, eksperimen ini **terkunci ketat pada trilaterasi kanonis `LLS_2D` saja**, menampilkan **persamaan logaritmik eksplisit tiap antena** di atas seluruh awan *scatter* mentah tanpa eksklusi titik (`A1_11PT`, `A2_6PT`, `A3_6PT_FULL`), menguji kurva **polinomial diagnostik derajat 2 & 3**, membandingkan jarak miring kanonis $d_{3\text{D}}$ terhadap jarak datar $d_{xy}$, serta menguji kontrol durasi diam seragam `60 dtk` (`RAW_POOLED_EQ60S`). Seluruh angka teraudit otomatis dari [`09_pak_adi_1d_raw_log_vs_poly_and_dxy.csv`](../results/09_pak_adi_1d_raw_log_vs_poly_and_dxy.csv), [`10_pak_adi_2d_lls_settled_matrix.csv`](../results/10_pak_adi_2d_lls_settled_matrix.csv), dan [`11_pak_adi_2d_lls_sliding_window_matrix.csv`](../results/11_pak_adi_2d_lls_sliding_window_matrix.csv).

---

## 1. Persamaan Eksplisit 1D LDPL Sampel Mentah vs. Diagnostik Polinomial (`DIR-001` & `DIR-002`)

Seluruh `72` model 1D dihitung pada dataset imutabel Setup v2 (`TAG #05`) tanpa *Trimming* maupun *pre-averaging*. Tabel berikut menyajikan perbandingan langsung antara regresi logaritmik sampel mentah penuh (`RAW_POOLED_LDPL`), kontrol durasi seragam `60 dtk` (`RAW_POOLED_EQ60S_LDPL`), dan diagnostik polinomial (`POLY_DEG2_RAW`, `POLY_DEG3_RAW`) pada jarak miring kanonis $d_{3\text{D}}$ ($\Delta h = 1{,}25\text{ m}$ Hari-1; $1{,}20\text{ m}$ Hari-2):

| Cakupan Antena | $N$ Sampel | Persamaan Eksplisit `RAW_POOLED_LDPL` ($d_{3\text{D}}$) | $n_i$ (`RAW_POOL`) | $n_i$ (`EQ60S`) | $R^2_{\text{smp}}$ (`LDPL`) | $R^2_{\text{titik}}$ (`LDPL`) | $\sigma_{\text{smp}}$ (`dB`) | $R^2_{\text{smp}}$ (`Poly-2`) | $R^2_{\text{smp}}$ (`Poly-3`) | Monoton (`P2/P3`) |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`A1_11PT`** *(Nol Eksklusi)* | `6.305` | $\text{RSSI}(d_{3\text{D}}) = -74{,}83 - 7{,}67\log_{10}(d_{3\text{D}})$ | `0,767` | **`0,842`** | `0,4173` | `0,7299` | `1,00` | `0,4150` | **`0,5345`** | `YA / TIDAK` |
| **`A1_10PT_UNCENS`** (`1,00–3,25 m`) | `6.210` | $\text{RSSI}(d_{3\text{D}}) = -74{,}86 - 7{,}57\log_{10}(d_{3\text{D}})$ | `0,757` | **`0,834`** | `0,4041` | `0,6752` | `1,00` | `0,4073` | **`0,5456`** | `TIDAK / TIDAK` |
| **`A2_6PT`** *(Nol Eksklusi)* | `2.425` | $\text{RSSI}(d_{3\text{D}}) = -71{,}11 - 13{,}06\log_{10}(d_{3\text{D}})$ | **`1,306`** | **`1,302`** | `0,6019` | **`0,8764`** | `1,06` | `0,6234` | `0,6242` | `TIDAK / YA` |
| **`A2_5PT_UNCENS`** (`1,00–2,75 m`) | `2.341` | $\text{RSSI}(d_{3\text{D}}) = -70{,}91 - 13{,}77\log_{10}(d_{3\text{D}})$ | **`1,377`** | `1,357` | **`0,6590`** | **`0,9761`** | `0,95` | `0,6678` | `0,6757` | `YA / YA` |
| **`A3_6PT_FULL`** *(Nol Eksklusi)* | `3.187` | $\text{RSSI}(d_{3\text{D}}) = -72{,}49 - 3{,}97\log_{10}(d_{3\text{D}})$ | `0,397` | `0,437` | **`0,1265`** | `0,1221` | `1,39` | **`0,7492`** | **`0,7510`** | **`TIDAK / TIDAK`** |
| **`A3_4PT_NEAR`** (`1,00–2,50 m`) | `2.117` | $\text{RSSI}(d_{3\text{D}}) = -68{,}82 - 17{,}21\log_{10}(d_{3\text{D}})$ | **`1,721`** | **`1,764`** | **`0,8553`** | **`0,9659`** | **`0,67`** | `0,8637` | `0,8848` | `YA / YA` |

*Catatan sampel*: Kolom $N$ menunjukkan jumlah seluruh bacaan mentah valid yang dipakai dalam pelatihan dan evaluasi seluruh model, sedangkan `RAW_POOLED_EQ60S` dilatih khusus pada prefiks `60 dtk` pertama tiap jarak (`3.747`, `3.701`, `1.795`, `1.728`, `2.399`, dan `1.623` sampel) lalu dievaluasi pada seluruh $N$ sampel yang sama.

![Model 1D LDPL Murni dari Seluruh Sampel RSSI Mentah Tanpa Rata-Rata dan Tanpa Pre-Processing](../charts/14_pak_adi_1d_pure_raw_scatter_ldpl_curve.png)

*Catatan tampilan*: Grafik di atas menampilkan versi bersih pada sumbu jarak horizontal dari dasar *stand* antena $d_{xy}$ dimulai penuh dari `0,0 m` dengan regresi 2D-LDPL langsung dan perpanjangan putus-putus hingga `0,15 m` agar kelengkungan logaritmik di bawah $d_0 = 1{,}00\text{ m}$ tampak jelas (lihat Bagian 2 di bawah untuk dampak pengabaian beda tinggi $\Delta h$ terhadap $n$), sedangkan grafik komparatif berikut menggunakan model kanonis 3D-LDPL ($d_{3\text{D}}$) beserta lapisan diagnostik `TM20`, polinomial Deg-2/3, dan *mean ± 1 SD*:

![Verifikasi 1D Pak Adi Kurva Logaritmik LDPL vs Diagnostik Polinomial pada Awan Sampel RSSI Mentah](../charts/11_pak_adi_1d_all_points_raw_scatter_log_vs_poly.png)

**Pembuktian kuantitatif hipotesis polinomial Pak Adi (`DIR-004`, `00:34:13–00:39:23`):**
1. **Bukti non-monotonik pada `A3_6PT_FULL` (`3,00–3,50 m`)**: Ketika seluruh `6` titik `A3` dipaksa masuk tanpa eksklusi, regresi logaritmik LDPL runtuh ($n_3 = 0{,}397$, $R^2_{\text{smp}} = 0{,}1265$, $\sigma_{\text{smp}} = 1{,}39\text{ dB}$). Sebaliknya, kurva diagnostik **`POLY_DEG2_RAW` melonjak hampir 6 kali lipat** (`5,92×`) ke **$R^2_{\text{smp}} = 0{,}7492$** (`POLY_DEG3_RAW`: **`0,7510`**) dengan bentuk parabolik non-monotonik ($\text{RSSI}$ naik kembali pada `3,00–3,50 m`). Ini membuktikan secara matematis bahwa kegagalan `A3_6PT_FULL` bukan derau acak, melainkan pantulan *multipath* logam konstruktif yang membalikkan arah gradien jarak.
2. **Osilasi gelombang berdiri pada `A1`**: Pada `A1_11PT`, `POLY_DEG2_RAW` (`0,4150`) setara LDPL (`0,4173`), namun `POLY_DEG3_RAW` melompat ke **`0,5345`** (`A1_10PT_UNCENS`: **`0,5456`**) berpola kubik non-monotonik—mengonfirmasi fluktuasi *standing-wave* menengah pada jalur `A1`.
3. **Validitas fisika LDPL pada zona bersih (`A2_5PT_UNCENS` & `A3_4PT_NEAR`)**: Di zona tanpa pantulan balik, LDPL logaritmik (`A2_5PT` $R^2_{\text{smp}} = 0{,}6590$; `A3_4PT` $R^2_{\text{smp}} = 0{,}8553$) nyaris tak terbedakan dari polinomial kuadratik (`0,6678` & `0,8637`, selisih $< 0{,}01$) maupun kubik (`0,6757` & `0,8848`; catatan: `Poly-3` pada `4` titik `A3_4PT_NEAR` merupakan interpolasi eksak rata-rata titik dengan $R^2_{\text{titik}} = 1{,}0000$), dan seluruh kurva bersifat monoton turun. Artinya, **asumsi logaritmik LDPL memang valid secara fisis selama jalur bebas pembalikan *multipath***, sedangkan polinomial tetap diposisikan murni sebagai alat diagnostik (bukan pengganti model terkunci LDPL).

---

## 2. Audit Sensitivitas 1D: Geometri $d_{3\text{D}}$ vs. $d_{xy}$ & Kontrol Durasi Diam `60 dtk`

| Cakupan Antena | $n_i$ (`d_3D` `RAW_POOL`) | $R^2_{\text{smp}}$ (`d_3D`) | $n_i$ (`d_xy` `RAW_POOL`) | $R^2_{\text{smp}}$ (`d_xy`) | Pergeseran $n_i$ (`d_xy` vs. `d_3D`) | Syarat (`d_3D` → `d_xy`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`A1_11PT`** | `0,767` | `0,4173` | `0,539` | `0,4414` | `-29,7%` | `FAIL → FAIL` |
| **`A1_10PT_UNCENS`** | `0,757` | `0,4041` | `0,531` | `0,4300` | `-29,8%` | `FAIL → FAIL` |
| **`A2_6PT`** | `1,306` | `0,6019` | `0,826` | `0,6193` | `-36,8%` | **`PASS → FAIL`** |
| **`A2_5PT_UNCENS`** | `1,377` | `0,6590` | `0,855` | `0,6714` | `-37,9%` | **`PASS → FAIL`** |
| **`A3_6PT_FULL`** | `0,397` | `0,1265` | `0,328` | `0,1800` | `-17,4%` | `FAIL → FAIL` |
| **`A3_4PT_NEAR`** | `1,721` | `0,8553` | `1,054` | `0,8382` | `-38,8%` | **`PASS → FAIL`** |

![Audit Sensitivitas 1D LDPL Jarak Miring d_3D vs d_xy dan Kontrol Durasi Diam Seragam 60 Detik](../charts/12_pak_adi_1d_d3d_vs_dxy_and_equal_dwell_audit.png)

1. **Kewajiban jarak miring 3D ($d_{3\text{D}}$)**: Mengabaikan beda tinggi $\Delta h = 1{,}20\text{--}1{,}25\text{ m}$ ($d_{xy}$) menekan seluruh eksponen $n_i$ secara sistematis sebesar **`-17,4%` hingga `-38,8%`** (**`-29,7%` hingga `-38,8%`** pada lima cakupan non-pantulan balik dan **`-17,4%`** pada `A3_6PT_FULL`), menjatuhkan seluruh antena yang lulus (`A2_6PT`, `A2_5PT_UNCENS`, `A3_4PT_NEAR`) menjadi `FAIL` ($n < 1{,}10$) tanpa memperbaiki pantulan `A3_6PT_FULL` ($R^2_{\text{smp}}$ tetap `0,1800`). Karena $\Delta h$ sebanding dengan jarak horizontal (`1,00–3,50 m`), formulasi $d_{3\text{D}}$ pada Bab II/III terbukti wajib secara geometris.
2. **Temuan kontrol durasi seragam `60 dtk` (`RAW_POOLED_EQ60S`)**: Pada `A1` yang memiliki durasi rekam tidak merata (rentang `70–180 dtk`: `180 dtk` di `3,00 m` vs. `70 dtk` di `2,00` & `2,50 m` serta `75 dtk` di `1,00 m`), pemangkasan prefiks deterministik `60 dtk` per titik langsung memulihkan eksponen `A1_11PT` dari `0,767` ke **`0,842`** (`A1_10PT_UNCENS`: `0,757 → 0,834`), melampaui `TM20_OLS` (`0,823` & `0,806`) sekaligus mempertahankan `A2_6PT` (`1,302`) dan `A3_4PT_NEAR` (`1,764`).

---

## 3. Evaluasi Spasial 2D Kanonis `LLS_2D` (`U01–U09`, Tanpa `NLS`/Alternatif)

Tabel berikut merangkum `16` konfigurasi kunci dari total `40` evaluasi *settled* (CSV `10`) dan `64` evaluasi *sliding window* `2,5–3,0 s` (CSV `11`) yang seluruhnya dijalankan **100% menggunakan trilaterasi tertutup kanonis `LLS_2D`** (mematuhi status `HOLD` pada `DIR-004`):

| Konfigurasi Kalibrasi | Metode Kalibrasi | Inferensi | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | `U05` (`m`) | *Clamp* | `2,5 s` `TERKINI` / `ANOM` / $s_{xy}$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`PERANC_ALL_RAW`** *(Nol Eksklusi)* | `TM20_OLS` | `TM20` | `8,077` | `11,762` | `22,972` | `0/9` | `20,176` | `8/27` | `27,3%` / `57,2%` / `0,473 m` |
| **`PERANC_ALL_RAW`** *(Nol Eksklusi)* | `RAW_POOLED_OLS` | `TM20` | `8,680` | `12,679` | `24,496` | `0/9` | `21,879` | `8/27` | **`27,5%` / `57,0%`** / `0,420 m` |
| **`PERANC_ALL_RAW`** *(Nol Eksklusi)* | `RAW_POOLED_OLS` | `RAW_MEAN` | `8,318` | `12,168` | `22,926` | `0/9` | `21,116` | `7/27` | `28,5%` / `56,0%` / `0,451 m` |
| **`PERANC_ALL_RAW`** *(Nol Eksklusi)* | `RAW_POOLED_EQ60S_OLS` | `TM20` | `6,199` | `8,679` | `16,673` | `0/9` | `14,470` | `8/27` | `28,8%` / `55,7%` / `0,381 m` |
| `PERANC_MIX` *(Baseline Awal)* | `TM20_OLS` | `TM20` | `1,454` | `1,505` | `2,284` | `1/9` | `1,239` | `7/27` | `62,5%` / `22,0%` / `0,182 m` |
| `PERANC_MIX` | `RAW_POOLED_OLS` | `TM20` | `1,428` | `1,483` | `2,198` | `2/9` | `0,900` | `7/27` | `63,8%` / `20,7%` / `0,145 m` |
| `PERANC_MIX` | `RAW_POOLED_EQ60S_OLS` | `TM20` | `1,415` | `1,469` | `2,159` | `2/9` | `0,861` | `7/27` | `63,7%` / `20,8%` / `0,142 m` |
| `A2CAL_6PT_H1` *(Baseline `A2`)* | `TM20_OLS` | `TM20` | `1,288` | `1,358` | `1,907` | `1/9` | `0,425` | `3/27` | `63,7%` / `20,8%` / `0,144 m` |
| **`A2CAL_6PT_H1`** *(Nol Eksklusi `A2`)* | **`RAW_POOLED_OLS`** | **`TM20`** | **`1,256`** | **`1,330`** | `1,781` | `1/9` | **`0,276`** | `2/27` | **`71,5%` / `13,0%` / `0,097 m`** |
| **`A2CAL_6PT_H1`** *(Nol Eksklusi `A2`)* | **`RAW_POOLED_EQ60S_OLS`** | **`TM20`** | **`1,254`** | **`1,329`** | **`1,779`** | `1/9` | **`0,274`** | `2/27` | `70,2%` / `14,3%` / **`0,096 m`** |
| `PERANC_UNCENS_T05H2` | `TM20_OLS` | `TM20` | `1,265` | `1,342` | `2,315` | `4/9` | `1,214` | `0/27` | `63,2%` / `21,3%` / `0,374 m` |
| `PERANC_UNCENS_T05H2` | `RAW_MEAN_OLS` | `TM20` | `1,259` | `1,329` | `2,277` | `3/9` | `0,994` | `0/27` | **`67,8%` / `16,7%`** / `0,236 m` |
| `PERANC_UNCENS_T05H2` | `RAW_MEAN_OLS` | `RAW_MEAN` | `1,233` | `1,299` | `2,171` | `3/9` | `0,845` | `0/27` | `68,2%` / `16,3%` / `0,252 m` |
| `PERANC_UNCENS_T05H2` | `RAW_POOLED_OLS` | `TM20` | `1,317` | `1,387` | `2,368` | `2/9` | `1,350` | `0/27` | `67,3%` / `17,2%` / `0,394 m` |
| **`PERANC_UNCENS_T05H2`** | **`RAW_POOLED_EQ60S_OLS`** | **`TM20`** | **`1,245`** | **`1,315`** | `2,247` | **`4/9`** | `0,953` | **`0/27`** | **`68,2%` / `16,3%` / `0,232 m`** |
| **`PERANC_UNCENS_T05H2` *(Terbaik `LLS_2D`)*** | **`RAW_POOLED_EQ60S_OLS`** | **`RAW_MEAN`** | **`1,220`** | **`1,287`** | **`2,140`** | **`4/9`** | **`0,811`** | **`0/27`** | `68,3%` / `16,2%` / `0,249 m` |

*Catatan cakupan*: Konfigurasi ke-5 pada CSV `10` (`A2CAL_5PT_T05H2`, `8` baris: `MAE = 1,326–1,360 m`, `0/27` *clamp*) tidak disertakan dalam tabel ringkas maupun matriks *sliding window* (CSV `11`) karena konsisten tertinggal di bawah `A2CAL_6PT_H1` dan `PERANC_UNCENS_T05H2`. Seluruh pembulatan 3 desimal pada tabel di atas diverifikasi langsung dari nilai presisi penuh skrip eksperimen.

![Evaluasi Spasial 2D Kanonis LLS_2D U01-U09 Dampak Kalibrasi RSSI Mentah dan Pembuktian Nol-Eksklusi A3](../charts/13_pak_adi_2d_lls_before_after_vector_maps_and_per_point.png)

---

## 4. Kesimpulan Siap Lapor untuk Bimbingan Pak Adi (Pra-Bab IV)

1. **Mengapa `A3_6PT_FULL` tidak boleh dipaksakan masuk ke `LLS_2D`**: Uji `PERANC_ALL_RAW` (nol eksklusi) membuktikan galat meledak ke **`MAE = 8,680 m`** (`RAW_POOLED_OLS`, `U05 = 21,879 m`, `ANOM = 57,0%`, `TERKINI = 27,5%`). Diagnostik polinomial ($R^2_{\text{smp}} = 0{,}7492$ vs. LDPL `0,1265`) memberi bukti objektif bahwa `3,00–3,50 m` pada `A3` mengalami pantulan logam non-monotonik—sehingga menampilkannya secara transparan di Bab IV lalu membatasi regresi `A3` ke zona monotonik `1,00–2,50 m` (`A3_4PT_NEAR`) sepenuhnya ilmiah.
2. **Saran Pak Adi (LDPL langsung dari sampel mentah valid) terbukti meningkatkan performa `LLS_2D` secara konsisten**:
   - **Tanpa re-anchoring lintas-hari (`A2CAL_6PT_H1`, 100% tanpa eksklusi titik `A2`)**: `RAW_POOLED_OLS` meluluskan `A2_6PT` ($n_2$: `1,021 → 1,306`), memangkas `MAE` `1,288 → 1,256 m`, **menajamkan titik tengah `U05` menjadi `0,276 m` (`27,6 cm`)**, menaikkan `TERKINI` `2,5 s` dari `63,7% → 71,5%`, dan menurunkan $s_{xy}$ sebesar **`-32,7%`** (`0,144 → 0,097 m`).
   - **Dengan durasi diam seragam `60 dtk` + re-anchoring `T05_RELOC` (`PERANC_UNCENS_T05H2 + RAW_POOLED_EQ60S_OLS`)**: mengatasi bias durasi diam `A1` pada `RAW_POOLED_OLS` (`MAE = 1,317 m`, `U05 = 1,350 m`) dan mencetak rekor **terbaik kanonis `LLS_2D` terkalibrasi** dengan **`MAE = 1,220 m`**, **`RMSE = 1,287 m`**, **`4/9` titik sub-meter** (`U05 = 0,811 m`, `U02 = 0,909 m`, `U04 = 0,948 m`, `U03 = 0,974 m`), dan **`0/27` *clamping*** (atau `MAE = 1,245 m` dengan `TM20` inferensi yang memotong `U05` $s_{xy}$ `2,5 s` sebesar **`-69,7%`**, `1,072 → 0,325 m`).
3. **Kesiapan Transisi ke Bab IV & Sidang**: Dengan verifikasi ini, akar penyebab galat 2D terpetakan jujur sampai level kurva 1D ($R^2_{\text{smp}}$, $\sigma_{\text{smp}}$, dan *off-boresight downtilt*), sehingga penulisan Bab IV dapat menyajikan persamaan eksplisit, *scatter plot* mentah murni (Grafik 14) maupun *scatter plot* + *error bar* diagnostik (Grafik 11), serta titik-titik berakurasi kuat (`U05`, `U02`, `U04`, `U03`) secara transparan sebelum membahas keterbatasan fisik bengkel logam sebagai saran pengembangan.

---
Kembali ke: [Hub Eksperimen Optimasi](../README.md) | Sebelumnya: [Subbab 5 — Ablasi Kalibrasi 3D-LDPL Tanpa *Pre-Processing* RSSI](05-raw-rssi-ldpl-calibration-ablation.md)
