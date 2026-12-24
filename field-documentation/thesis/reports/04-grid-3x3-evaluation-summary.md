# Bagian 4: Ringkasan Evaluasi Grid $3 \times 3$ (`U01–U09`), Presisi, & *Fallback*

Bagian ini mengevaluasi kinerja spasial 2D ketiga model propagasi utama (**Kalibrasi Penuh**, **Kalibrasi Terbaik**, serta **Model Teoretis Friis *Backscatter* Dua Arah $1/d^4$ Tag Logam**) langsung tanpa penyesuaian ulang lintas hari pada sembilan titik independen grid $3 \times 3$ (`U01–U09`, *zero data leakage*). Seluruh estimasi koordinat memakai algoritma **trilaterasi tertutup kanonis `LLS_2D`** (Jo dan Kim, 2018) dengan validasi batas fisik area kerja $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$ dan gerbang residual geometris berbasis distribusi *chi-square* $\sqrt{f(\hat{x},\hat{y})} \le \epsilon_{\max} = 2{,}26\text{ m}$ ($\sigma_d \sqrt{\chi^2_{0,999,\,1}}$ dengan $\sigma_d = 0{,}6872\text{ m}$ dari `745` sub-*window* `2,5 s` pada `23` *window* kalibrasi 1D pada $\text{df} = 1$ dan $\alpha = 0{,}001$; Stefanoni dkk., 2025; Olawoye dan Gross, 2026). Data lengkap tercatat pada [`04_grid_u01_u09_2d_lls_settled.csv`](../results/04_grid_u01_u09_2d_lls_settled.csv) dan [`05_grid_u01_u09_sliding_window.csv`](../results/05_grid_u01_u09_sliding_window.csv).

---

## 1. Perbandingan Akurasi Spasial 2D Seluruh 6 Variasi (`Settled Window`, `LLS_2D`)

Tabel berikut membandingkan secara simetris seluruh **6 variasi faktorial** (`3` model propagasi $\times$ `2` metode agregasi inferensi **`TM20`** [$\alpha = 0{,}20$] dan **`RAW_MEAN`** tanpa penyaringan) pada *settled window*:

| Model Propagasi + `LLS_2D` | Inferensi | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | *Clamp* | `MAE` Dalam / Tepi / Luar (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kalibrasi Penuh (`ALL_RAW`)** | `TM20` | `8,680` | `12,679` | `24,496` | `0/9` | `8/27` | `1,422 / 13,502 / 11,117` |
| **Kalibrasi Penuh (`ALL_RAW`)** | `RAW_MEAN` | `8,318` | `12,168` | `22,926` | `0/9` | `7/27` | `1,430 / 13,358 / 10,167` |
| **Kalibrasi Terbaik (`BEST_RAW`)** *(Utama)* | `TM20` | **`1,397`** | **`1,455`** | `2,087` | **`2/9`** | `3/27` | `1,415 / 1,380 / 1,396` |
| **Kalibrasi Terbaik (`BEST_RAW`)** *(Utama)* | `RAW_MEAN` | `1,393` | `1,449` | `2,089` | `2/9` | `3/27` | `1,416 / 1,394 / 1,368` |
| **Friis *Backscatter* 2-Arah (`FRIIS_METAL_2WAY`)** | `TM20` | `1,686` | `1,770` | `2,800` | `2/9` | `0/27` | `2,194 / 1,764 / 1,100` |
| **Friis *Backscatter* 2-Arah (`FRIIS_METAL_2WAY`)** | `RAW_MEAN` | `1,694` | `1,781` | `2,811` | `2/9` | `0/27` | `2,194 / 1,795 / 1,093` |

![Peta Vektor Galat Lokalisasi 2D 6 Variasi Model Propagasi dan Agregasi](../charts/grid-2d-summary/01_grid_2d_peta_vektor_ringkasan.png)

![Galat Euclidean per Titik Uji 6 Variasi (TM20 vs. RAW_MEAN)](../charts/grid-2d-summary/02_grid_2d_galat_per_titik.png)

![Rata-Rata Galat per Zona Segitiga (TM20)](../charts/grid-2d-summary/03_grid_2d_galat_per_zona.png)

---

## 2. Presisi Pengulangan (`2,5 s` & `3,0 s`), *Truncated Mean*, & Tata Kelola `TERTAHAN`

Evaluasi *sliding window* yang tidak bertumpang tindih (**`600` *window* pada `2,5 s`** dan **`498` *window* pada `3,0 s`**) atas seluruh **6 variasi** dengan penegakan gerbang batas fisik $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$ serta residual $\epsilon_{\max} = 2{,}26\text{ m}$ merangkum kestabilan operasional ketiga model:

| Model (`LLS_2D`) | Inferensi | `2,5 s` `TERKINI` | `2,5 s` `INSUFF` | `2,5 s` `ANOM/OOB` | `2,5 s` $s_{xy}$ (`m`) | `2,5 s` `MAE` (`m`) | `3,0 s` `TERKINI` / $s_{xy}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Kalibrasi Penuh (`ALL_RAW`)** | `TM20` | `25,17%` | `15,50%` | `59,33%` | `0,318` | `1,398` | `25,10% / 0,314 m` |
| **Kalibrasi Penuh (`ALL_RAW`)** | `RAW_MEAN` | `25,33%` | `15,50%` | `59,17%` | `0,271` | `1,404` | `25,30% / 0,289 m` |
| **Kalibrasi Terbaik (`BEST_RAW`)** | `TM20` | **`60,17%`** | `15,50%` | **`24,33%`** | **`0,147`** | `1,509` | `61,85% / 0,092 m` |
| **Kalibrasi Terbaik (`BEST_RAW`)** | `RAW_MEAN` | `59,83%` | `15,50%` | `24,67%` | `0,129` | `1,514` | `61,85% / 0,093 m` |
| **Friis *Backscatter* 2-Arah (`FRIIS_METAL_2WAY`)** | `TM20` | **`0,17%`** | `15,50%` | **`84,33%`** | `-` | `3,058` | **`0,00% / -`** |
| **Friis *Backscatter* 2-Arah (`FRIIS_METAL_2WAY`)** | `RAW_MEAN` | **`0,00%`** | `15,50%` | **`84,50%`** | `-` | `-` | **`0,00% / -`** |

Catatan metodologi evaluasi *sliding window*: (a) Nilai rata-rata $s_{xy}$ pada `2,5 s` dihitung hanya atas titik uji yang memiliki $\ge 2$ *window* `TERKINI` (`9/9` titik untuk `BEST_RAW` di `2,5 s`, `8/9` di `3,0 s` karena `U08` turun di bawah `2` *window* valid; `5/9` untuk `ALL_RAW`; `0/9` untuk `FRIIS_METAL_2WAY`); (b) pada `ALL_RAW`, penegakan batas area $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$ menolak `36,33%` *window* berkoordinat negatif (`U01`, `U02`, `U06`) sebagai `TERTAHAN`, sedangkan `BEST_RAW` dan `FRIIS_METAL_2WAY` mencatat `0,00%` keluar batas; serta (c) kolom `received_at_wita` pada CSV sumber direkam beresolusi detik bulat (`1 s`), sehingga *window* `2,5 s` berurutan secara deterministik bergantian merangkum `3` dan `2` stempel detik bulat.

![Status TERKINI 6 Variasi pada *Window* `2,5 s`](../charts/grid-2d-summary/04_grid_2d_status_terkini_6_variasi.png)

![Presisi Pengulangan per Titik Uji BEST_RAW](../charts/grid-2d-summary/05_grid_2d_presisi_per_titik_best_raw.png)

![Distribusi Status Lokalisasi per Titik BEST_RAW TM20](../charts/grid-2d-summary/06_grid_2d_distribusi_status_best_raw.png)

---

## 3. Sintesis Temuan Utama untuk Pembahasan Bab IV

1. **Keunggulan Konsisten `Kalibrasi Terbaik` pada Evaluasi 1D dan 2D**: Pada evaluasi *settled window* 2D, `BEST_RAW` menghasilkan `MAE` terendah (`1,397 m` untuk `TM20` dan `1,393 m` untuk `RAW_MEAN`) dengan `2/9` titik sub-meter (`U05 = 0,738 m` dan `U04 = 0,973 m`) serta *clamping* `3/27`. Pada evaluasi operasional *sliding window* `2,5 s`, **`BEST_RAW + TM20`** meraih ketersediaan `TERKINI` tertinggi (`60,17%` vs. `59,83%` pada `RAW_MEAN`), *window MAE* lebih rendah (`1,509 m` vs. `1,514 m`), serta presisi `3,0 s` terbaik ($s_{xy} = 0{,}092\text{ m}$ vs. $0{,}093\text{ m}$), sementara `RAW_MEAN` mencatat rata-rata $s_{xy}$ `2,5 s` sedikit lebih rapat (`0,129 m` vs. `0,147 m`) pada cakupan penuh `9/9` titik.
2. **Keunggulan Pemilihan Titik 1D vs. Kalibrasi Penuh**: Membuang pantulan konstruktif `A3` `3,00–3,50 m` menurunkan `MAE` lebih dari 6 kali lipat dari `8,318–8,680 m` ke **`1,393–1,397 m`**. Pada `ALL_RAW`, baik inferensi `TM20` maupun `RAW_MEAN` sama-sama divergen pada zona tepi dan luar (`ANOM/OOB 59,17–59,33%`), membuktikan penyaringan `TM20` tidak dapat mengompensasi bias fisika kalibrasi penuh.
3. **Kegagalan Operasional Model Teoretis Friis *Backscatter* Dua Arah ($1/d^4$)**: Tanpa kalibrasi lapangan, model teoretis Friis *tag* logam mencatat `MAE` *settled* `1,686 m` (`TM20`) dan `1,694 m` (`RAW_MEAN`) dengan `0/27` *clamping*, tetapi menghasilkan jarak estimasi berlebih (`4–6 m`) sehingga lingkaran jarak ketiga antena gagal berpotongan konsisten di dalam segitiga $3{,}00\text{ m}$. Akibatnya, gerbang residual $\chi^2$ menolak **`84,33%`** *window* (`TM20`, `TERKINI = 0,17%`, hanya `1` *window* sah sehingga $s_{xy}$ tak terdefinisi) dan **`84,50%`** (`RAW_MEAN`, `TERKINI = 0,00%`). Kesamaan tingkat kegagalan antara `TM20` dan `RAW_MEAN` membuktikan kegagalan model teoretis bersumber dari ketidakcocokan fisika lingkungan logam, bukan dari pencilan sampel sesaat.
4. **Analisis Zona *Convex Hull* dan Degradasi Geometri**: Perbedaan ekstrem antara titik simetris `U01` (zona dalam, `93,9% TERKINI`, `1.053` sampel `A3`) dan `U09` (zona luar, `18,6% TERKINI`, `224` sampel `A3`) mengonfirmasi interaksi GDOP di luar *convex hull* segitiga antena serta pelemahan pola radiasi *off-boresight* sejalan dengan **Nguyen dkk. (2019)**.

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 3: Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md) | Lanjut ke: [Subbab 5: Model Terpilih & Integrasi Sistem](05-selected-model-and-system-integration.md)
