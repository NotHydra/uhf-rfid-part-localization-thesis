# Bagian 1 — Linimasa Kronologis RSSI Mentah per Antena (`A1`, `A2`, & `A3`)

Bagian ini menyajikan rekaman kronologis penuh seluruh sampel RSSI mentah (`TAG #05`, EPC `E280689400004035E34544F1`) dalam waktu lokal bengkel **WITA (`UTC+8`)** untuk setiap antena pada dua tahapan utama eksperimen lapangan **Setup v2**: (1) sesi kalibrasi 1D valid masing-masing antena (`A1` & `A2` pada `4 Desember 2026`, `A3` pada `7 Desember 2026`), dan (2) sesi pengujian evaluasi grid 2D $3 \times 3$ (`U01–U09` pada `7 Desember 2026`). Seluruh statistik per jendela bersih dirangkum pada [`01_calibration_windows_summary.csv`](../results/01_calibration_windows_summary.csv).

---

## 1. Statistik Jendela Bersih Kalibrasi 1D per Antena

### 1.1 Antena 1 (`Port 1`, `4 Desember 2026`, `11` Titik, $\Delta h = 1{,}25\text{ m}$)

Total sampel RSSI mentah `Port 1` pada rentang linimasa `14:04:00–14:44:00 WITA` tercatat sebanyak **`13.511`** bacaan, dengan **`6.305`** sampel berada dalam `11` jendela kalibrasi bersih (`1,00–3,50 m`, langkah `0,25 m`, orientasi *tag* datar `+Z` menghadap `A2`):

| $d_{xy}$ (`m`) | $d_{3\text{D}}$ (`m`) | Jendela Bersih (`WITA`) | Durasi (`dtk`) | $N$ Sampel | Laju (`Hz`) | Rerata Mentah (`dBm`) | `SD` (`dB`) | `[Min; Maks]` (`dBm`) | `TM20` (`dBm`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1,00` | `1,6008` | `14:10:45–14:12:00` | `75` | `492` | `6,56` | `-75,69` | `1,28` | `[-78,40; -70,20]` | `-75,78` |
| `1,25` | `1,7678` | `14:06:30–14:08:30` | `120` | `773` | `6,44` | `-76,22` | `0,93` | `[-80,10; -72,20]` | `-76,09` |
| `1,50` | `1,9526` | `14:13:30–14:15:20` | `110` | `713` | `6,48` | `-77,87` | `1,03` | `[-79,40; -71,30]` | `-78,08` |
| `1,75` | `2,1506` | `14:16:45–14:18:15` | `90` | `576` | `6,40` | `-78,49` | `0,80` | `[-81,50; -74,90]` | `-78,53` |
| `2,00` | `2,3585` | `14:22:00–14:23:10` | `70` | `448` | `6,40` | `-77,94` | `0,76` | `[-79,90; -73,40]` | `-77,89` |
| `2,25` | `2,5739` | `14:24:15–14:25:30` | `75` | `510` | `6,80` | `-77,37` | `0,53` | `[-79,00; -75,90]` | `-77,37` |
| `2,50` | `2,7951` | `14:27:45–14:28:55` | `70` | `449` | `6,41` | `-78,50` | `0,78` | `[-81,20; -76,40]` | `-78,47` |
| `2,75` | `3,0208` | `14:31:00–14:33:15` | `135` | `874` | `6,47` | `-77,91` | `0,52` | `[-79,30; -76,50]` | `-77,91` |
| `3,00` | `3,2500` | `14:34:30–14:37:30` | `180` | `1.000` | `5,56` | `-78,64` | `0,56` | `[-80,70; -77,10]` | `-78,63` |
| `3,25` | `3,4821` | `14:38:15–14:39:40` | `85` | `375` | `4,41` | `-79,53` | `0,53` | `[-82,40; -78,10]` | `-79,50` |
| `3,50` | `3,7165` | `14:40:45–14:43:00` | `135` | `95` | `0,70` | `-79,63` | `0,84` | `[-83,20; -78,20]` | `-79,48` |

![Linimasa Kronologis RSSI Mentah Antena 1 Kalibrasi 11 Titik Hari-1](../charts/timelines/01_timeline_kalibrasi_a1_hari1.png)

### 1.2 Antena 2 (`Port 2`, `4 Desember 2026`, `6` Titik, $\Delta h = 1{,}25\text{ m}$)

Total sampel RSSI mentah `Port 2` pada rentang linimasa `16:18:30–16:42:30 WITA` mencapai **`6.785`** bacaan, dengan **`2.425`** sampel pada `6` jendela kalibrasi bersih (`1,00–3,00 m`; jarak `3,50 m` terhalang fisik *part* bengkel sehingga disubstitusi titik `2,75 m` tanpa melepas *tag*):

| $d_{xy}$ (`m`) | $d_{3\text{D}}$ (`m`) | Jendela Bersih (`WITA`) | Durasi (`dtk`) | $N$ Sampel | Laju (`Hz`) | Rerata Mentah (`dBm`) | `SD` (`dB`) | `[Min; Maks]` (`dBm`) | `TM20` (`dBm`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1,00` | `1,6008` | `16:19:45–16:21:15` | `90` | `617` | `6,86` | `-73,54` | `1,18` | `[-76,80; -69,10]` | `-73,56` |
| `1,50` | `1,9526` | `16:23:15–16:24:30` | `75` | `545` | `7,27` | `-75,15` | `0,81` | `[-77,70; -72,60]` | `-75,12` |
| `2,00` | `2,3585` | `16:26:30–16:27:55` | `85` | `537` | `6,32` | `-76,27` | `0,56` | `[-78,80; -73,40]` | `-76,26` |
| `2,50` | `2,7951` | `16:33:15–16:34:30` | `75` | `479` | `6,39` | `-76,76` | `0,58` | `[-79,90; -75,30]` | `-76,64` |
| `2,75` | `3,0208` | `16:40:00–16:41:25` | `85` | `163` | `1,92` | `-77,60` | `1,68` | `[-82,80; -74,10]` | `-77,27` |
| `3,00` | `3,2500` | `16:36:15–16:37:30` | `75` | `84` | `1,12` | `-76,78` | `2,50` | `[-83,40; -73,00]` | `-76,32` |

![Linimasa Kronologis RSSI Mentah Antena 2 Kalibrasi 6 Titik Hari-1](../charts/timelines/02_timeline_kalibrasi_a2_hari1.png)

### 1.3 Antena 3 (`Port 3`, `7 Desember 2026`, `6` Titik, $\Delta h = 1{,}20\text{ m}$)

Total sampel RSSI mentah `Port 3` pada rentang `13:32:30–14:13:30 WITA` mencapai **`13.443`** bacaan, dengan **`3.187`** sampel dalam `6` jendela bersih (`1,00–3,50 m`, *part* baja pengganti `z_tag ≈ 0,25 m`). Rentang `13:39:30–14:04:45 WITA` ditandai terpisah sebagai jeda *forklift*, pemulihan daya URA4, serta *Run-1* diagnostik yang dieksklusi dari kalibrasi bersih:

| $d_{xy}$ (`m`) | $d_{3\text{D}}$ (`m`) | Jendela Bersih (`WITA`) | Durasi (`dtk`) | $N$ Sampel | Laju (`Hz`) | Rerata Mentah (`dBm`) | `SD` (`dB`) | `[Min; Maks]` (`dBm`) | `TM20` (`dBm`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1,00` | `1,5620` | `13:33:30–13:34:55` | `85` | `633` | `7,45` | `-72,18` | `0,83` | `[-74,50; -69,40]` | `-72,19` |
| `1,50` | `1,9209` | `13:35:30–13:36:44` | `74` | `479` | `6,47` | `-73,89` | `0,59` | `[-75,40; -70,70]` | `-73,93` |
| `2,00` | `2,3324` | `13:38:00–13:39:25` | `85` | `552` | `6,49` | `-74,68` | `0,38` | `[-76,30; -72,10]` | `-74,70` |
| `2,50` | `2,7731` | `14:05:15–14:06:25` | `70` | `453` | `6,47` | `-76,77` | `0,37` | `[-77,70; -75,70]` | `-76,76` |
| `3,00` | `3,2311` | `14:08:50–14:10:05` | `75` | `486` | `6,48` | `-74,34` | `0,26` | `[-75,30; -73,50]` | `-74,32` |
| `3,50` | `3,7000` | `14:11:15–14:12:45` | `90` | `584` | `6,49` | `-73,20` | `0,23` | `[-74,40; -72,50]` | `-73,19` |

![Linimasa Kronologis RSSI Mentah Antena 3 Kalibrasi 6 Titik Hari-2](../charts/timelines/03_timeline_kalibrasi_a3_hari2.png)

---

## 2. Linimasa Kronologis Evaluasi Grid 2D $3 \times 3$ (`U01–U09`, `7 Desember 2026`)

Pengujian 2D dilaksanakan secara berurutan pada `14:32:00–15:30:00 WITA` mengikuti lintasan **`U07 → U08 → U09 → U06 → U03 → U02 → U01 → U04 → U05`** dengan total sampel mentah `TAG #05` sebesar **`18.261`** (`Port 1`), **`16.866`** (`Port 2`), dan **`18.244`** (`Port 3`). Ketiga grafik berikut memperlihatkan dinamika RSSI mentah setiap antena sepanjang transisi dan fase diam sembilan titik uji:

| Urutan | Titik & Zona | Jendela Bersih (`WITA`) | Sampel (`P1 / P2 / P3`) | Rerata Mentah (`P1 / P2 / P3`, `dBm`) | `TM20` (`P1 / P2 / P3`, `dBm`) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| `1` | **`U07`** *(Tepi)* | `14:33:15–14:34:55` | `631 / 646 / 645` | `-73,78 / -73,29 / -73,46` | `-73,83 / -73,35 / -73,50` |
| `2` | **`U08`** *(Luar)* | `14:39:15–14:41:50` | `962 / 988 / 981` | `-72,71 / -72,28 / -71,96` | `-72,52 / -72,11 / -71,88` |
| `3` | **`U09`** *(Luar)* | `14:49:00–14:51:55` | `948 / 550 / 224` | `-75,51 / -75,91 / -76,73` | `-75,53 / -75,80 / -76,78` |
| `4` | **`U06`** *(Luar)* | `14:56:15–14:59:10` | `1.155 / 756 / 948` | `-74,77 / -76,07 / -75,62` | `-75,05 / -76,18 / -75,79` |
| `5` | **`U03`** *(Tepi)* | `15:02:45–15:06:30` | `1.412 / 1.342 / 1.389` | `-76,55 / -76,77 / -76,51` | `-76,53 / -76,75 / -76,49` |
| `6` | **`U02`** *(Dalam)* | `15:10:45–15:13:25` | `917 / 980 / 998` | `-74,77 / -74,82 / -74,18` | `-74,75 / -74,79 / -74,14` |
| `7` | **`U01`** *(Dalam)* | `15:15:30–15:18:15` | `1.065 / 934 / 1.053` | `-74,48 / -75,10 / -74,75` | `-74,44 / -75,05 / -74,70` |
| `8` | **`U04`** *(Dalam)* | `15:20:15–15:23:15` | `1.166 / 1.166 / 1.167` | `-73,31 / -73,39 / -73,24` | `-73,19 / -73,30 / -73,10` |
| `9` | **`U05`** *(Tepi)* | `15:26:00–15:28:45` | `1.064 / 891 / 1.059` | `-76,39 / -77,09 / -76,72` | `-76,46 / -77,03 / -76,75` |

![Linimasa Kronologis RSSI Mentah Antena 1 Evaluasi Grid 2D U01-U09](../charts/timelines/04_timeline_grid_2d_a1_hari2.png)

![Linimasa Kronologis RSSI Mentah Antena 2 Evaluasi Grid 2D U01-U09](../charts/timelines/05_timeline_grid_2d_a2_hari2.png)

![Linimasa Kronologis RSSI Mentah Antena 3 Evaluasi Grid 2D U01-U09](../charts/timelines/06_timeline_grid_2d_a3_hari2.png)

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Lanjut ke: [Bagian 2 — Kalibrasi 3D-LDPL & Pencarian Kombinasi Titik](02-ldpl-calibration-and-subset-search.md)
