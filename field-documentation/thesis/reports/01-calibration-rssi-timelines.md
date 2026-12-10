# Bagian 1 — Timeline Kronologis RSSI Mentah Kalibrasi Antena (`A1`, `A2`, & `A3`)

Bagian ini menyajikan rekaman kronologis penuh seluruh sampel RSSI mentah (`TAG #05`, EPC `E280689400004035E34544F1`) dalam waktu lokal bengkel **WITA (`UTC+8`)** khusus untuk tahapan **kalibrasi 1D masing-masing antena** pada eksperimen lapangan **Setup v2** (`A1` & `A2` pada `4 Desember 2026`; `A3` pada `7 Desember 2026`). Seluruh statistik per *window* bersih dirangkum pada [`01_calibration_windows_summary.csv`](../results/01_calibration_windows_summary.csv), sedangkan *timeline* kronologis sesi evaluasi grid $3 \times 3$ (`U01–U09`) dipisahkan pada [Bagian 3](03-grid-3x3-rssi-timelines.md).

---

## 1. Antena 1 (`4 Desember 2026`, `11` Titik, $\Delta h = 1{,}25\text{ m}$)

Total sampel RSSI mentah `Antena 1` pada rentang *timeline* `14:04:00–14:44:00 WITA` tercatat sebanyak **`13.511`** bacaan, dengan **`6.305`** sampel berada dalam `11` *window* kalibrasi bersih (`1,00–3,50 m`, langkah `0,25 m`, orientasi *tag* datar `+Z` menghadap `A2`):

| $d_{xy}$ (`m`) | $d_{3\text{D}}$ (`m`) | Window Bersih (`WITA`) | Durasi (`dtk`) | $N$ Sampel | Laju (`Hz`) | Rata-Rata Mentah (`dBm`) | `SD` (`dB`) | `[Min; Maks]` (`dBm`) | `TM20` (`dBm`) |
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

![Timeline Kronologis RSSI Mentah Antena 1 Kalibrasi 11 Titik Hari-1](../charts/timelines/01_timeline_kalibrasi_a1_hari1.png)

---

## 2. Antena 2 (`4 Desember 2026`, `6` Titik, $\Delta h = 1{,}25\text{ m}$)

Total sampel RSSI mentah `Antena 2` pada rentang *timeline* `16:18:30–16:42:30 WITA` mencapai **`6.785`** bacaan, dengan **`2.425`** sampel pada `6` *window* kalibrasi bersih (`1,00–3,00 m`; jarak `3,50 m` terhalang fisik *part* bengkel sehingga disubstitusi titik `2,75 m` tanpa melepas *tag*):

| $d_{xy}$ (`m`) | $d_{3\text{D}}$ (`m`) | Window Bersih (`WITA`) | Durasi (`dtk`) | $N$ Sampel | Laju (`Hz`) | Rata-Rata Mentah (`dBm`) | `SD` (`dB`) | `[Min; Maks]` (`dBm`) | `TM20` (`dBm`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1,00` | `1,6008` | `16:19:45–16:21:15` | `90` | `617` | `6,86` | `-73,54` | `1,18` | `[-76,80; -69,10]` | `-73,56` |
| `1,50` | `1,9526` | `16:23:15–16:24:30` | `75` | `545` | `7,27` | `-75,15` | `0,81` | `[-77,70; -72,60]` | `-75,12` |
| `2,00` | `2,3585` | `16:26:30–16:27:55` | `85` | `537` | `6,32` | `-76,27` | `0,56` | `[-78,80; -73,40]` | `-76,26` |
| `2,50` | `2,7951` | `16:33:15–16:34:30` | `75` | `479` | `6,39` | `-76,76` | `0,58` | `[-79,90; -75,30]` | `-76,64` |
| `2,75` | `3,0208` | `16:40:00–16:41:25` | `85` | `163` | `1,92` | `-77,60` | `1,68` | `[-82,80; -74,10]` | `-77,27` |
| `3,00` | `3,2500` | `16:36:15–16:37:30` | `75` | `84` | `1,12` | `-76,78` | `2,50` | `[-83,40; -73,00]` | `-76,32` |

![Timeline Kronologis RSSI Mentah Antena 2 Kalibrasi 6 Titik Hari-1](../charts/timelines/02_timeline_kalibrasi_a2_hari1.png)

---

## 3. Antena 3 (`7 Desember 2026`, `6` Titik, $\Delta h = 1{,}20\text{ m}$)

Total sampel RSSI mentah `Antena 3` pada rentang `13:32:30–14:13:30 WITA` mencapai **`13.443`** bacaan, dengan **`3.187`** sampel dalam `6` *window* bersih (`1,00–3,50 m`, *part* baja pengganti `z_tag ≈ 0,25 m`). Rentang `13:39:30–14:04:45 WITA` ditandai terpisah sebagai jeda *forklift*, pemulihan daya URA4, serta *Run-1* diagnostik yang dieksklusi dari kalibrasi bersih:

| $d_{xy}$ (`m`) | $d_{3\text{D}}$ (`m`) | Window Bersih (`WITA`) | Durasi (`dtk`) | $N$ Sampel | Laju (`Hz`) | Rata-Rata Mentah (`dBm`) | `SD` (`dB`) | `[Min; Maks]` (`dBm`) | `TM20` (`dBm`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `1,00` | `1,5620` | `13:33:30–13:34:55` | `85` | `633` | `7,45` | `-72,18` | `0,83` | `[-74,50; -69,40]` | `-72,19` |
| `1,50` | `1,9209` | `13:35:30–13:36:44` | `74` | `479` | `6,47` | `-73,89` | `0,59` | `[-75,40; -70,70]` | `-73,93` |
| `2,00` | `2,3324` | `13:38:00–13:39:25` | `85` | `552` | `6,49` | `-74,68` | `0,38` | `[-76,30; -72,10]` | `-74,70` |
| `2,50` | `2,7731` | `14:05:15–14:06:25` | `70` | `453` | `6,47` | `-76,77` | `0,37` | `[-77,70; -75,70]` | `-76,76` |
| `3,00` | `3,2311` | `14:08:50–14:10:05` | `75` | `486` | `6,48` | `-74,34` | `0,26` | `[-75,30; -73,50]` | `-74,32` |
| `3,50` | `3,7000` | `14:11:15–14:12:45` | `90` | `584` | `6,49` | `-73,20` | `0,23` | `[-74,40; -72,50]` | `-73,19` |

![Timeline Kronologis RSSI Mentah Antena 3 Kalibrasi 6 Titik Hari-2](../charts/timelines/03_timeline_kalibrasi_a3_hari2.png)

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Lanjut ke: [Bagian 2 — Kalibrasi 3D-LDPL & Pencarian Kombinasi Titik](02-ldpl-calibration-and-subset-search.md)
