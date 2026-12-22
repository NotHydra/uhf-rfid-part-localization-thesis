# Bagian 4: Ringkasan Evaluasi Grid $3 \times 3$ (`U01–U09`), Presisi, & *Fallback*

Bagian ini mengevaluasi kinerja spasial 2D keempat model kalibrasi 1D utama (**Kalibrasi Penuh** dan **Kalibrasi Terbaik**, masing-masing **Tanpa *Pre-Processing* `RAW`** dan **Dengan *Pre-Processing* `TM20`**) serta model pembanding fisik/teoretis (**1-Arah $n = 2{,}0$** dan ***Backscatter* $\gamma = 4{,}0$**) langsung tanpa penyesuaian ulang lintas hari pada sembilan titik independen grid $3 \times 3$ (`U01–U09`, *zero data leakage*). Seluruh estimasi koordinat memakai algoritma **trilaterasi tertutup kanonis `LLS_2D`** (Jo dan Kim, 2018) dengan validasi batas fisik area kerja $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$ dan gerbang residual geometris berbasis distribusi *chi-square* $\sqrt{f(\hat{x},\hat{y})} \le \epsilon_{\max} = 2{,}26\text{ m}$ ($\sigma_d \sqrt{\chi^2_{0,999,\,1}}$ dengan $\sigma_d = 0{,}6872\text{ m}$ dari `745` sub-*window* `2,5 s` pada `23` *window* kalibrasi 1D pada $\text{df} = 1$ dan $\alpha = 0{,}001$; Stefanoni dkk., 2025; Olawoye dan Gross, 2026). Data lengkap tercatat pada [`04_grid_u01_u09_2d_lls_settled.csv`](../results/04_grid_u01_u09_2d_lls_settled.csv) dan [`05_grid_u01_u09_sliding_window.csv`](../results/05_grid_u01_u09_sliding_window.csv).

---

## 1. Perbandingan Akurasi Spasial 2D Seluruh 12 Variasi (`Settled Window`, `LLS_2D`)

Tabel berikut membandingkan secara simetris seluruh **12 variasi faktorial** (`6` model 3D-LDPL $\times$ `2` metode agregasi inferensi **`TM20`** [$\alpha = 0{,}20$] dan **`RAW_MEAN`** tanpa penyaringan) pada *settled window*:

| Model 3D-LDPL + `LLS_2D` | Inferensi | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Clamp* | `MAE` Dalam / Tepi / Luar (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `TM20` | `8,680` | `12,679` | `24,496` | `0/9` | `8/27` | `1,422 / 13,502 / 11,117` |
| **Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `RAW_MEAN` | `8,318` | `12,168` | `22,926` | `0/9` | `7/27` | `1,430 / 13,358 / 10,167` |
| **Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `TM20` | `8,077` | `11,762` | `22,972` | `0/9` | `8/27` | `1,394 / 12,493 / 10,345` |
| **Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `RAW_MEAN` | `7,730` | `11,265` | `21,441` | `0/9` | `8/27` | `1,397 / 12,347 / 9,446` |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** *(Utama)* | `TM20` | **`1,397`** | **`1,455`** | `2,087` | **`2/9`** | `3/27` | `1,415 / 1,380 / 1,396` |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** *(Utama)* | `RAW_MEAN` | `1,393` | `1,449` | `2,089` | `2/9` | `3/27` | `1,416 / 1,394 / 1,368` |
| **Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `TM20` | **`1,394`** | **`1,449`** | `2,075` | **`2/9`** | `3/27` | `1,413 / 1,393 / 1,377` |
| **Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `RAW_MEAN` | `1,391` | `1,444` | `2,077` | `2/9` | `3/27` | `1,415 / 1,410 / 1,349` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | `1,337` | `1,403` | `2,007` | `2/9` | `7/27` | `1,281 / 1,296 / 1,433` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `RAW_MEAN` | `1,332` | `1,398` | `2,009` | `2/9` | `7/27` | `1,281 / 1,298 / 1,417` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | `1,214` | `1,293` | `1,671` | `1/9` | `13/27` | `1,246 / 1,107 / 1,288` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `RAW_MEAN` | `1,212` | `1,292` | `1,672` | `1/9` | `13/27` | `1,245 / 1,107 / 1,284` |

![Peta Vektor Galat Lokalisasi 2D 12 Variasi Model Kalibrasi & Ruang Bebas](../charts/grid-2d-summary/01_grid_2d_peta_vektor_ringkasan.png)

![Galat Euclidean per Titik Uji 12 Variasi (TM20 vs. RAW_MEAN)](../charts/grid-2d-summary/02_grid_2d_galat_per_titik.png)

![Rata-Rata Galat per Zona Segitiga (TM20)](../charts/grid-2d-summary/03_grid_2d_galat_per_zona.png)

---

## 2. Presisi Pengulangan (`2,5 s` & `3,0 s`), *Truncated Mean*, & Tata Kelola `TERTAHAN`

Evaluasi *sliding window* yang tidak bertumpang tindih (**`600` *window* pada `2,5 s`** dan **`498` *window* pada `3,0 s`**) atas seluruh **12 variasi** dengan penegakan gerbang batas fisik $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$ serta residual $\epsilon_{\max} = 2{,}26\text{ m}$ mengungkap kestabilan operasional keempat model utama serta batas kelayakan model teoretis:

| Model (`LLS_2D`) | Inferensi | `2,5 s` `TERKINI` | `2,5 s` `INSUFF` | `2,5 s` `ANOM/OOB` | `2,5 s` $s_{xy}$ (`m`) | `2,5 s` `MAE` (`m`) | `3,0 s` `TERKINI` / $s_{xy}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `TM20` | `25,17%` | `15,50%` | `59,33%` | `0,318` | `1,398` | `25,10% / 0,314 m` |
| **Kalibrasi Penuh Tanpa *Pre-Proc* (`ALL_RAW`)** | `RAW_MEAN` | `25,33%` | `15,50%` | `59,17%` | `0,271` | `1,404` | `25,30% / 0,289 m` |
| **Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `TM20` | `24,17%` | `15,50%` | `60,33%` | `0,307` | `1,410` | `24,10% / 0,284 m` |
| **Kalibrasi Penuh Dengan *Pre-Proc* (`ALL_TM20`)** | `RAW_MEAN` | `24,17%` | `15,50%` | `60,33%` | `0,266` | `1,419` | `24,90% / 0,289 m` |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** | `TM20` | **`60,17%`** | `15,50%` | **`24,33%`** | **`0,147`** | `1,509` | `61,85% / 0,092 m` |
| **Kalibrasi Terbaik Tanpa *Pre-Proc* (`BEST_RAW`)** | `RAW_MEAN` | `59,83%` | `15,50%` | `24,67%` | `0,129` | `1,514` | `61,85% / 0,093 m` |
| **Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `TM20` | `59,00%` | `15,50%` | `25,50%` | `0,162` | `1,513` | `60,84% / 0,105 m` |
| **Kalibrasi Terbaik Dengan *Pre-Proc* (`BEST_TM20`)** | `RAW_MEAN` | `59,17%` | `15,50%` | `25,33%` | `0,142` | `1,517` | `61,45% / 0,106 m` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | `40,00%` | `15,50%` | `44,50%` | `0,064` | `1,448` | `41,57% / 0,067 m` |
| **Ruang Bebas 1-Arah ($n = 2{,}0$, $\text{RSSI}_0$ Per-Antena)** | `RAW_MEAN` | `40,00%` | `15,50%` | `44,50%` | `0,062` | `1,449` | `41,57% / 0,066 m` |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `TM20` | **`0,17%`** | `15,50%` | **`84,33%`** | `-` | `0,148` | **`0,20% / -`** |
| ***Backscatter* 2-Arah ($\gamma = 4{,}0$, $\text{RSSI}_0$ Per-Antena)** | `RAW_MEAN` | `0,17%` | `15,50%` | `84,33%` | `-` | `0,149` | `0,20% / -` |

Catatan metodologi evaluasi *sliding window*: (a) Nilai rata-rata $s_{xy}$ pada `2,5 s` dihitung hanya atas titik uji yang memiliki $\ge 2$ *window* `TERKINI` (`9/9` titik untuk `BEST_RAW` & `BEST_TM20` di `2,5 s`, `8/9` di `3,0 s` karena `U08` turun di bawah `2` *window* valid; `5/9` untuk `ALL_RAW`/`ALL_TM20`; `6/9` untuk `n = 2,0`; `0/9` untuk $\gamma = 4{,}0$); (b) pada `ALL_RAW` dan `ALL_TM20`, penegakan batas area $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$ menolak `35,67%–38,15%` *window* berkoordinat negatif (`U01`, `U02`, `U06`) sebagai `TERTAHAN`, sedangkan `BEST_RAW`, `BEST_TM20`, `n = 2,0`, dan $\gamma = 4{,}0$ mencatat `0,00%` keluar batas; serta (c) kolom `received_at_wita` pada CSV sumber direkam beresolusi detik bulat (`1 s`), sehingga *window* `2,5 s` berurutan secara deterministik bergantian merangkum `3` dan `2` stempel detik bulat.

![Status TERKINI 12 Variasi pada *Window* `2,5 s`](../charts/grid-2d-summary/04_grid_2d_status_terkini_12_variasi.png)

![Presisi Pengulangan per Titik Uji BEST_RAW](../charts/grid-2d-summary/05_grid_2d_presisi_per_titik_best_raw.png)

![Distribusi Status Lokalisasi per Titik BEST_RAW TM20](../charts/grid-2d-summary/06_grid_2d_distribusi_status_best_raw.png)

---

## 3. Sintesis Temuan Utama untuk Pembahasan Bab IV

1. **Komparasi Faktorial Penuh `TM20` vs. `RAW_MEAN` pada Seluruh `12` Variasi**: Baik pada tahap kalibrasi (`RAW_POOLED_OLS` vs. `TM20_POINT_OLS`) maupun inferensi (`TM20` vs. `RAW_MEAN`), pasangan **Kalibrasi Terbaik** menunjukkan konsistensi tinggi: `BEST_RAW` menghasilkan `MAE` *settled* `1,397 m` (`TM20`) vs. `1,393 m` (`RAW_MEAN`), sedangkan `BEST_TM20` mencatat `1,394 m` (`TM20`) vs. `1,391 m` (`RAW_MEAN`) dengan jumlah titik sub-meter identik (`2/9`) dan *clamping* identik (`3/27`). Pada evaluasi operasional *sliding window* `2,5 s`, kombinasi **`BEST_RAW` + `TM20`** meraih ketersediaan `TERKINI` tertinggi (`60,17%` vs. `59,83%` pada `RAW_MEAN`), *window MAE* lebih rendah (`1,509 m` vs. `1,514 m`), serta presisi `3,0 s` terbaik ($s_{xy} = 0{,}092\text{ m}$ vs. $0{,}093\text{ m}$), sementara `RAW_MEAN` mencatat rata-rata $s_{xy}$ `2,5 s` sedikit lebih rapat (`0,129 m` vs. `0,147 m`) pada cakupan penuh `9/9` titik.
2. **Keunggulan Pemilihan Titik 1D vs. Kalibrasi Penuh**: Membuang pantulan konstruktif `A3` `3,00–3,50 m` menurunkan `MAE` dari `7,730–8,680 m` ke **`1,391–1,397 m`** (`2/9` titik sub-meter: `U05 = 0,738 m` / `0,787 m` dan `U04 = 0,973 m` / `0,963 m`). Pada `ALL_RAW` dan `ALL_TM20`, baik inferensi `TM20` maupun `RAW_MEAN` sama-sama divergen di `U03`, `U05`, `U06`, dan `U09` (`ANOM/OOB 59,17–60,33%`), membuktikan penyaringan `TM20` tidak dapat mengompensasi bias fisika kalibrasi penuh.
3. **Mengapa `n = 2,0` dan `γ = 4,0` Gagal Secara Operasional**: Dengan mengacu pada $\text{RSSI}_{0,i}$ per antena, `Backscatter γ = 4,0` mencatat `MAE` *settled* `1,212–1,214 m` akibat `13/27` (`48,1%`) *clamping* ke radius nol dan ditolak **`84,33%`** oleh gerbang residual $\chi^2$ `2,5 s` baik pada `TM20` maupun `RAW_MEAN` (`TERKINI = 0,17%`, hanya `1` *window* valid sehingga $s_{xy}$ tak terdefinisi), sementara `n = 2,0` mengalami `7/27` *clamping* (`TERKINI = 40,00%`, `ANOM/OOB = 44,50%` identik pada `TM20` dan `RAW_MEAN`). Kesamaan persentase antara `TM20` dan `RAW_MEAN` membuktikan kegagalan model teoretis bersumber dari ketidakcocokan fisika lingkungan logam, bukan dari pencilan sampel sesaat.
4. **Analisis Zona *Convex Hull* dan Degradasi Geometri**: Perbedaan ekstrem antara titik simetris `U01` (zona dalam, `93,9% TERKINI`, `1.053` sampel `A3`) dan `U09` (zona luar, `18,6% TERKINI`, `224` sampel `A3`) mengonfirmasi interaksi GDOP di luar *convex hull* segitiga antena serta pelemahan pola radiasi *off-boresight* sejalan dengan **Nguyen dkk. (2019)**.

---
Kembali ke: [Subbab 3: Timeline RSSI Grid 3×3](03-grid-3x3-rssi-timelines.md) | [Hub Paket Skripsi](../README.md) | Lanjut ke: [Subbab 5: Model Terpilih & Integrasi Sistem](05-selected-model-and-system-integration.md)

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 3: Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md)
