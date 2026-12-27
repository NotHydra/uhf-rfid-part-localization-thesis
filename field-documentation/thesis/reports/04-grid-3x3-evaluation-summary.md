# Bagian 4: Ringkasan Evaluasi Grid $3 \times 3$ (`U01–U09`), Presisi, & *Fallback*

Bagian ini mengevaluasi kinerja spasial 2D ketiga model propagasi utama (**Kalibrasi Penuh**, **Kalibrasi Terbaik**, serta **Model Teoretis Friis *Backscatter* Dua Arah ($1/d^4$)**) langsung tanpa penyesuaian ulang lintas hari pada sembilan titik independen grid $3 \times 3$ (`U01–U09`, *zero data leakage*). Seluruh estimasi koordinat memakai algoritma **trilaterasi tertutup kanonis `LLS_2D`** (Jo dan Kim, 2018) dengan validasi batas fisik area kerja $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$ dan gerbang residual geometris berbasis distribusi *chi-square* $\sqrt{f(\hat{x},\hat{y})} \le \epsilon_{\max} = 2{,}26\text{ m}$ ($\sigma_d \sqrt{\chi^2_{0,999,\,1}}$ dengan $\sigma_d = 0{,}6872\text{ m}$ dari `745` sub-*window* `2,5 s` pada `23` *window* kalibrasi 1D pada $\text{df} = 1$ dan $\alpha = 0{,}001$; Stefanoni dkk., 2025; Olawoye dan Gross, 2026). Data lengkap tercatat pada [`04_grid_u01_u09_2d_lls_settled.csv`](../results/04_grid_u01_u09_2d_lls_settled.csv) dan [`05_grid_u01_u09_sliding_window.csv`](../results/05_grid_u01_u09_sliding_window.csv).

---

## 1. Perbandingan Akurasi Spasial 2D pada 3 Model Propagasi (`Settled Window`, `LLS_2D`, Inferensi `TM20`)

Berbeda dari tahap kalibrasi luring yang meregresi seluruh sampel mentah agar varians *shadowing* lingkungan tetap utuh (Pereira, 2025), seluruh evaluasi inferensi 1D dan 2D dijalankan seragam menggunakan penyaringan *truncated mean* 20% (**`TM20`**, $\alpha = 0{,}20$, $M_{\min} = 5$) sesuai *pipeline* operasional terverifikasi (`FR-02`) guna meredam pencilan *multipath* sesaat sebelum inversi jarak eksponensial LDPL (Iannizzotto dkk., 2022). Tabel berikut membandingkan ketiga model propagasi utama pada *settled window*:

| Model Propagasi + `LLS_2D` | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1 m` | *Clamp* | `MAE` Dalam / Tepi / Luar (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Friis *Backscatter* 2-Arah (`FRIIS_METAL_2WAY`)** | `1,686` | `1,770` | `2,800` | `2/9` | `0/27` | `2,194 / 1,764 / 1,100` |
| **Kalibrasi Penuh (`ALL_RAW`)** | `8,680` | `12,679` | `24,496` | `0/9` | `8/27` | `1,422 / 13,502 / 11,117` |
| **Kalibrasi Terbaik (`BEST_RAW`)** *(Utama)* | **`1,397`** | **`1,455`** | `2,087` | **`2/9`** | `3/27` | `1,415 / 1,380 / 1,396` |

![Peta Vektor Galat Lokalisasi 2D pada 3 Model Propagasi](../charts/grid-2d-summary/01_grid_2d_peta_vektor_ringkasan.png)

Aset modular per model: [`peta_vektor_friis.png`](../charts/grid-2d-summary/per-model/peta_vektor_friis.png) | [`peta_vektor_kalibrasi_penuh.png`](../charts/grid-2d-summary/per-model/peta_vektor_kalibrasi_penuh.png) | [`peta_vektor_kalibrasi_terbaik.png`](../charts/grid-2d-summary/per-model/peta_vektor_kalibrasi_terbaik.png).

![Galat Euclidean per Titik Uji pada 3 Model Propagasi](../charts/grid-2d-summary/02_grid_2d_galat_per_titik.png)

![Rata-Rata Galat per Zona Segitiga](../charts/grid-2d-summary/03_grid_2d_galat_per_zona.png)

---

## 2. Presisi Pengulangan (`2,5 s` & `3 s`), *Truncated Mean*, & Tata Kelola `TERTAHAN`

Evaluasi *sliding window* yang tidak bertumpang tindih (**`600` *window* pada `2,5 s`** dan **`498` *window* pada `3 s`**) atas ketiga model propagasi menggunakan agregasi inferensi `TM20` dengan penegakan gerbang batas fisik $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$ serta residual $\epsilon_{\max} = 2{,}26\text{ m}$ merangkum kestabilan operasional ketiga model:

| Model (`LLS_2D`, `TM20`) | `2,5 s` `TERKINI` | `2,5 s` `INSUFF` | `2,5 s` `Anomali` | `2,5 s` `Luar Batas` | `2,5 s` $s_{xy}$ (`m`) | `2,5 s` `MAE` (`m`) | `3 s` `TERKINI` / $s_{xy}$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Friis *Backscatter* 2-Arah (`FRIIS_METAL_2WAY`)** | **`0,17%`** | `15,50%` | **`84,33%`** | `0%` | `-` | `3,058` | **`0% / -`** |
| **Kalibrasi Penuh (`ALL_RAW`)** | `25,17%` | `15,50%` | `23%` | `36,33%` | `0,318` | `1,398` | `25,10% / 0,314 m` |
| **Kalibrasi Terbaik (`BEST_RAW`)** | **`60,17%`** | `15,50%` | **`24,33%`** | **`0%`** | **`0,147`** | `1,509` | `61,85% / 0,092 m` |

Catatan metodologi evaluasi *sliding window*: (a) Nilai rata-rata $s_{xy}$ pada `2,5 s` dihitung hanya atas titik uji yang memiliki $\ge 2$ *window* `TERKINI` (`9/9` titik untuk `BEST_RAW` di `2,5 s`, `8/9` di `3 s` karena `U08` turun di bawah `2` *window* valid; `5/9` untuk `ALL_RAW`; `0/9` untuk `FRIIS_METAL_2WAY`); (b) pada `ALL_RAW`, penegakan batas area $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$ menolak `36,33%` *window* berkoordinat negatif (`U03`, `U05`, `U06`, `U09`) sebagai `TERTAHAN`, sedangkan `BEST_RAW` dan `FRIIS_METAL_2WAY` mencatat `0%` keluar batas; serta (c) kolom `received_at_wita` pada CSV sumber direkam beresolusi detik bulat (`1 s`), sehingga *window* `2,5 s` berurutan secara deterministik bergantian merangkum `3` dan `2` stempel detik bulat.

![Status TERKINI 3 Model Propagasi pada *Window* `2,5 s`](../charts/grid-2d-summary/04_grid_2d_status_terkini_3_model.png)

![Presisi Pengulangan per Titik Uji BEST_RAW](../charts/grid-2d-summary/05_grid_2d_presisi_per_titik_best_raw.png)

![Distribusi Status Lokalisasi per Titik BEST_RAW](../charts/grid-2d-summary/06_grid_2d_distribusi_status_best_raw.png)

---

## 3. Sintesis Temuan Utama untuk Pembahasan Bab IV

1. **Keunggulan Konsisten `Kalibrasi Terbaik` pada Evaluasi 1D dan 2D**: Pada evaluasi *settled window* 2D dengan inferensi `TM20`, `BEST_RAW` menghasilkan `MAE` terendah (`1,397 m`) dan `RMSE` `1,455 m` dengan `2/9` titik sub-meter (`U05 = 0,738 m` dan `U04 = 0,973 m`) serta *clamping* `3/27`. Pada evaluasi operasional *sliding window* `2,5 s`, **`BEST_RAW + TM20`** meraih ketersediaan `TERKINI` tertinggi (`60,17%`), *window MAE* `1,509 m`, serta presisi keterulangan rapat $s_{xy} = 0{,}147\text{ m}$ pada cakupan penuh `9/9` titik (`0,092 m` pada `8/9` titik di `3 s`).
2. **Dominasi Pemilihan Titik 1D vs. Kalibrasi Penuh**: Membuang pantulan konstruktif `A3` `3,00–3,50 m` menurunkan `MAE` lebih dari 6 kali lipat dari `8,680 m` ke **`1,397 m`**, menekan *clamping* dari `8/27` menjadi `3/27`, serta menaikkan `TERKINI` dari `25,17%` ke `60,17%`. Pada `ALL_RAW`, *window* tetap mengalami penolakan tinggi (total `59,33%`, terdiri atas `23%` anomali dan `36,33%` di luar batas), membuktikan penyaringan `TM20` tidak dapat mengompensasi bias kemiringan kalibrasi penuh.
3. **Kegagalan Operasional Model Teoretis Friis *Backscatter* Dua Arah ($1/d^4$)**: Tanpa kalibrasi lapangan, model teoretis Friis *tag* logam mencatat `MAE` *settled* `1,686 m` (`RMSE 1,770 m`, maks `2,800 m`) dengan `0/27` *clamping*, tetapi menghasilkan jarak estimasi berlebih (`4–6 m`) sehingga lingkaran jarak ketiga antena gagal berpotongan konsisten di dalam segitiga $3{,}00\text{ m}$. Akibatnya, gerbang residual $\chi^2$ menolak **`84,33%`** *window* (`TERKINI = 0,17%`, hanya `1` *window* sah sehingga $s_{xy}$ tak terdefinisi). Kegagalan tersebut terjadi meskipun penyaringan `TM20` sudah aktif, membuktikan akar kegagalan berada pada ketidakcocokan kurva perambatan teoretis terhadap lingkungan logam dan bukan pada pencilan sampel sesaat.
4. **Analisis Zona *Convex Hull* dan Degradasi Geometri**: Perbedaan ekstrem antara titik simetris `U01` (zona dalam, `93,9% TERKINI`, `1.053` sampel `A3`) dan `U09` (zona luar, `18,6% TERKINI`, `224` sampel `A3`) mengonfirmasi interaksi GDOP di luar *convex hull* segitiga antena serta pelemahan pola radiasi *off-boresight* sejalan dengan **Nguyen dkk. (2019)**.

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 3: Timeline Kronologis Evaluasi Grid 3×3](03-grid-3x3-rssi-timelines.md) | Lanjut ke: [Subbab 5: Model Terpilih & Integrasi Sistem](05-selected-model-and-system-integration.md)
