# Subbab 2 — Akurasi 2D Multi-Model, Presisi Pengulangan, & *Fallback* (`2026-12-07 WITA`)

Subbab ini mengevaluasi kinerja algoritma kanonis **3D-LDPL + LLS Trilaterasi** (**Jo & Kim, 2018**) dengan *Truncated Mean Filtering* ($\alpha = 0{,}20$, $\Delta h = 1{,}20\text{ m}$) pada seluruh `9` titik `U01–U09` terhadap *dual free-space baseline* (**1-Arah $n = 2{,}0$** dan ***Backscatter* 2-Arah $\gamma = 4{,}0$**), **Raw-RSSI LLS** tanpa filter, segmentasi *convex hull*, laju *clamping* 3D→2D, serta mekanisme *fallback* `TERTAHAN` ($\epsilon_{\max} = 2{,}5\text{ m}$, $M_{\min} = 5$).

---

## 1. Akurasi Koordinat 2D Per-Titik Lintas Lima Model (`Settled Window`)

| Titik & *Ground Truth* | `A2Cal` Seragam (`n=1,021`) Est & $e_k$ | `Per-Jangkar` (`A3 4-pt`) Est & $e_k$ | `Per-Jangkar` (`A3 6-pt`) $e_k$ | `1-Arah` (`n=2,0`) $e_k$ | `Backscatter` (`γ=4,0`) $e_k$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`U01` `(1,10; 5,90)`** (*Inside*) | `(2,30; 4,64)`, `1,74 m` | `(2,08; 4,36)`, `1,83 m` | `1,54 m` | `1,61 m` | `1,56 m` |
| **`U02` `(2,20; 5,90)`** (*Inside*) | `(2,35; 4,79)`, `1,12 m` | `(2,12; 4,44)`, `1,47 m` | `1,51 m` | `1,10 m` | `1,10 m` |
| **`U03` `(3,30; 5,90)`** (*Boundary*) | `(2,36; 4,66)`, `1,55 m` | `(2,38; 3,81)`, `2,29 m` | **`15,90 m`** | `1,55 m` | `1,55 m` |
| **`U04` `(1,10; 4,80)`** (*Inside*) | `(2,23; 4,78)`, `1,13 m` | `(1,99; 4,73)`, **`0,89 m`** | `1,13 m` | `1,10 m` | `1,10 m` |
| **`U05` `(2,20; 4,80)`** (*Boundary*) | `(2,40; 4,43)`, **`0,42 m`** | `(2,49; 3,59)`, `1,24 m` | **`20,18 m`** | `0,07 m` | `0,02 m` |
| **`U06` `(3,30; 4,80)`** (*Outside*) | `(2,38; 4,35)`, `1,02 m` | `(2,27; 3,91)`, `1,36 m` | `6,96 m` | `1,07 m` | `1,09 m` |
| **`U07` `(1,10; 3,70)`** (*Boundary*) | `(2,18; 4,88)`, `1,59 m` | `(1,94; 4,72)`, `1,32 m` | `1,41 m` | `1,57 m` | `1,56 m` |
| **`U08` `(2,20; 3,70)`** (*Outside*) | `(2,20; 4,80)`, `1,10 m` | `(2,06; 4,80)`, `1,11 m` | `1,10 m` | `1,10 m` | `1,10 m` |
| **`U09` `(3,30; 3,70)`** (*Outside*) | `(1,67; 4,69)`, `1,91 m` | `(1,77; 4,12)`, `1,59 m` | **`22,97 m`** | `1,61 m` | `1,57 m` |
| **Agregat (`MAE` / `RMSE`)** | **`1,288` / `1,358 m`** | **`1,455` / `1,505 m`** | **`8,077` / `11,762 m`** | **`1,198` / `1,284 m`** | **`1,183` / `1,271 m`** |

![Peta Vektor Galat 2D Agregat U01-U09](../../charts/stage2-day2/eval2d_grid_2d_vector_map.png)

![Perbandingan Galat Euklidean 2D U01-U09 Across Model](../../charts/stage2-day2/eval2d_grid_error_comparison.png)

- Katalog peta trilaterasi **`1 titik = 1 chart`** (`U01–U09`): [`02c-day2-per-point-2d-charts-catalog.md`](02c-day2-per-point-2d-charts-catalog.md).
- Katalog pemisahan **`1 model = 1 chart`** (`52` PNG): [`02d-day2-per-model-charts-catalog.md`](02d-day2-per-model-charts-catalog.md).

---

## 2. Presisi Pengulangan (`2,5 dtk`), Raw-RSSI LLS, & Tata Kelola *Fallback* `TERTAHAN`

Evaluasi jendela geser non-tumpang-tindih **`2,5 detik`** ($M_{\min} = 5$ bacaan per *port*, model `A2Cal`):

| Titik | Jendela Valid / Total | `INSUFFICIENT` (`M < 5`) | `ANOMALOUS` ($\sqrt{f} > 2{,}5\text{ m}$) | `TM MAE` vs. `Raw MAE` (`m`) | `TM` $s_x$ / $s_y$ (`m`) | `TM` $s_{xy}$ vs. `Raw` $s_{xy}$ (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`U01`** | `63 / 66` | `3` (`4,5%`) | `0` (`0,0%`) | `1,761` vs. `1,759` | `0,066 / 0,081` | `0,105` vs. `0,098` |
| **`U02`** | `60 / 62` | `2` (`3,2%`) | `0` (`0,0%`) | `1,118` vs. `1,118` | `0,043 / 0,035` | **`0,055`** vs. `0,057` |
| **`U03`** | `86 / 90` | `4` (`4,4%`) | `0` (`0,0%`) | `1,564` vs. `1,565` | `0,091 / 0,094` | `0,131` vs. `0,125` |
| **`U04`** | `72 / 72` | `0` (`0,0%`) | **`51`** (`70,8%`) | `1,115` vs. `1,116` | `0,024 / 0,018` | **`0,030`** vs. `0,030` |
| **`U05`** | `56 / 66` | `10` (`15,2%`) | `0` (`0,0%`) | **`0,407`** vs. `0,430` | `0,105 / 0,141` | **`0,175`** vs. `0,210` |
| **`U06`** | `54 / 70` | `16` (`22,9%`) | `0` (`0,0%`) | `1,035` vs. `1,034` | `0,139 / 0,113` | `0,179` vs. `0,172` |
| **`U07`** | `39 / 39` | `0` (`0,0%`) | **`17`** (`43,6%`) | `1,594` vs. `1,593` | `0,016 / 0,029` | **`0,033`** vs. `0,034` |
| **`U08`** | `61 / 61` | `0` (`0,0%`) | **`54`** (`88,5%`) | **`1,132`** vs. `1,150` | `0,107 / 0,042` | **`0,115`** vs. `0,133` |
| **`U09`** | `13 / 70` | **`57`** (`81,4%`) | `0` (`0,0%`) | `1,570` vs. `1,571` | `0,228 / 0,225` | `0,321` vs. `0,305` |

![Presisi Pengulangan dan Laju Fallback Grid U01-U09](../../charts/stage2-day2/eval2d_grid_repeatability_and_fallback.png)

![Segmentasi Convex Hull dan Laju Clamping 3D-ke-2D](../../charts/stage2-day2/eval2d_grid_convex_hull_and_clamping.png)

---

## 3. Analisis Akar Masalah Empiris & Implikasi Bab IV

1. **Fenomena Kolaps Sentroid (`(2,20; 4,80)`)**: Pada seluruh `9` titik, estimasi `Backscatter γ = 4,0` (`16/27 = 59,3%` *clamping*), `1-Arah n = 2,0` (`8/27 = 29,6%`), dan `A2Cal` (`3/27 = 11,1%`) berkumpul di sekitar pusat segitiga `(2,20; 4,80)` — sehingga galat `U05` tampak sangat kecil (`0,02–0,42 m`) semata-mata karena *ground truth* `U05` tepat berada di sentroid, sementara delapan titik lainnya menghasilkan galat sebesar jarak titik tersebut dari pusat (`~1,10 m` untuk sisi `U02/04/06/08` dan `~1,55–1,91 m` untuk pojok `U01/03/07/09`). Akar fisik langsungnya adalah **kompresi $\Delta\text{RSSI}$ antar-*port* (`< 0,7 dB`)** akibat pemutaran orientasi tag per-titik demi menjaga bacaan 3-*port* pada *part* baja `0,25 m` yang menjorok keluar segitiga.
2. **Bukti Empiris Amplifikasi Eksponensial pada $n_3 = 0{,}386$**: Ketika `A3_6PT` ($n_3 = 0{,}386$, gagal syarat $n \ge 1{,}1$) dimasukkan ke model `Per-Jangkar`, penyimpangan kecil RSSI pada `U03`, `U05`, `U06`, dan `U09` meledakkan jarak $\hat{d}_{xy,3}$ hingga menggeser koordinat ke `x = -19,67 m` (`e = 22,97 m`, `RMSE = 11,762 m`). Sebaliknya, ketika memakai `A3_4PT` ($n_3 = 1{,}733$), seluruh estimasi tetap terkendali (`MAE = 1,455 m`), memvalidasi langsung pentingnya syarat terima $n_i \ge 1{,}1$ dan $R^2 \ge 0{,}85$.
3. **Verifikasi Fungsi *Truncated Mean* & *Fallback* `TERTAHAN`**: Pada titik dengan fluktuasi dinamis lebih lebar (`U05` & `U08`), *Truncated Mean* ($\alpha = 0{,}20$) menurunkan dispersi presisi ($s_{xy}$ `0,210 → 0,175 m` di `U05`; `0,133 → 0,115 m` di `U08`) dan menurunkan MAE jendela (`0,430 → 0,407 m` di `U05`). Sementara itu, mekanisme `TERTAHAN` bekerja sesuai desain: `INSUFFICIENT_OBSERVATION` aktif dominan di pojok terjauh `U09` (`81,4%` karena `Port 3` hanya `1,28 Hz`), sedangkan `ANOMALOUS_GEOMETRY` ($\sqrt{f} > 2{,}5\text{ m}$) aktif pada `U04` (`70,8%`), `U07` (`43,6%`), dan `U08` (`88,5%`) saat sinyal kuat (`-71,9` s.d. `-73,8 dBm`) menghasilkan lingkaran $\hat{d}_{xy}$ terlalu kecil/terjepit untuk berpotongan pada segitiga `3,00 m`.

---
Kembali ke: [Hub Laporan Tahap 2B](README.md) | Sebelumnya: [Subbab 1 — Telemetri & Orientasi `U01–U09`](01-grid-u01-u09-telemetry-and-orientation-log.md) | Lanjut ke: [Katalog `02b` Per-Port](02b-day2-per-port-charts-catalog.md) · [Katalog `02c` Per-Titik](02c-day2-per-point-2d-charts-catalog.md) · [Katalog `02d` Per-Model](02d-day2-per-model-charts-catalog.md)
