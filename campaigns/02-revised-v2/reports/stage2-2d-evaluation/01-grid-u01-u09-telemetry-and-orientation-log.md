# Subbab 1 — Telemetri Penuh Grid `U01–U09` & Log Orientasi (`2026-12-07 WITA`)

Subbab ini menyajikan log eksekusi lapangan dan statistik telemetri *settled* untuk seluruh **`9` titik grid `3×3` (`U01–U09`)** pada **7 Desember 2026 (`14:33:15–15:28:45 WITA`)**, dihitung langsung dari [`raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv`](../../datasets/raw_kalibrasi_dan_eval_tahap2_hari2_20261207_1302_1533_wita_tag05_part.csv) (`received_at_wita`, `TAG #05`, *Truncated Mean* $\alpha = 0{,}20$).

---

## 1. Urutan Eksekusi & Ringkasan Telemetri `U01–U09`

Untuk meminimalkan jarak geser *hand pallet mover* di lantai bengkel, pengambilan data dilakukan mengikuti jalur ular **`U07 → U08 → U09 → U06 → U03 → U02 → U01 → U04 → U05`** (`100–225 dtk` per titik). Seluruh titik memakai *part* baja pengganti `z_tag ≈ 0,25 m` ($\Delta h = 1{,}20\text{ m}$), *hand pallet mover* dikeluarkan sebelum jendela bersih dimulai, dan ketiga *port* dipastikan terbaca aktif sebelum menahan posisi.

| Titik & *Ground Truth* $(x, y)$ | Urutan & Zona *Hull* | Jendela Bersih (`WITA`) | `Reads` (`P1 / P2 / P3`) | `tmean20` `[P1 / P2 / P3]` (`dBm`) | `SD` `[P1 / P2 / P3]` (`dB`) | `TAG #10` (`P1/P2/P3`) | Orientasi Permukaan Lebar `TAG #05` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`U01` (`1,10; 5,90`)** | `#7` · *Inside* | `15:15:30–15:18:15` | `1.065 / 934 / 1.053` | `-74,44 / -75,05 / -74,70` | `0,59 / 0,63 / 0,63` | `0/0/0` | **Tetap** *(sama seperti `U02`)* |
| **`U02` (`2,20; 5,90`)** | `#6` · *Inside* | `15:10:45–15:13:25` | `917 / 980 / 998` | `-74,75 / -74,79 / -74,14` | `0,45 / 0,53 / 0,55` | `0/0/0` | Diubah: antara `A2–A3`, condong `A3` |
| **`U03` (`3,30; 5,90`)** | `#5` · *Boundary* | `15:02:45–15:06:30` | `1.412 / 1.342 / 1.389` | `-76,53 / -76,75 / -76,49` | `0,48 / 0,46 / 0,48` | `0/0/0` | Diubah: ke `A1`, miring `15–20°` kiri |
| **`U04` (`1,10; 4,80`)** | `#8` · *Inside* | `15:20:15–15:23:15` | `1.166 / 1.166 / 1.167` | `-73,19 / -73,30 / -73,10` | `0,60 / 0,49 / 0,63` | `1/0/0` | Diubah: antara `A1–A2`, condong `A2` |
| **`U05` (`2,20; 4,80`)** | `#9` · *Boundary* | `15:26:00–15:28:45` | `1.064 / 891 / 1.059` | `-76,46 / -77,03 / -76,75` | `0,82 / 0,61 / 0,79` | `13/3/1` | **Tetap** *(sama seperti `U04`)* |
| **`U06` (`3,30; 4,80`)** | `#4` · *Outside* | `14:56:15–14:59:10` | `1.155 / 756 / 948` | `-75,05 / -76,18 / -75,79` | `1,25 / 0,82 / 0,95` | `4/2/20` | Diubah: antara `A2–A3`, condong `A2` |
| **`U07` (`1,10; 3,70`)** | `#1` · *Boundary* | `14:33:15–14:34:55` | `631 / 646 / 645` | `-73,83 / -73,35 / -73,50` | `0,60 / 0,66 / 0,64` | `0/1/0` | Diubah: *flip* `180°` (belakang ke `A1–A2`, condong `A1`) |
| **`U08` (`2,20; 3,70`)** | `#2` · *Outside* | `14:39:15–14:41:50` | `962 / 988 / 981` | `-72,52 / -72,11 / -71,88` | `1,21 / 1,09 / 0,94` | `17/1/2` | **Tetap** *(sama seperti `U07`)* |
| **`U09` (`3,30; 3,70`)** | `#3` · *Outside* | `14:49:00–14:51:55` | `948 / 550 / 224` | `-75,53 / -75,80 / -76,78` | `1,01 / 1,14 / 1,14` | `2/18/3` | **Tetap** *(sama seperti `U07`)* |

---

## 2. Observasi Operasional & Temuan Kritis Telemetri

1. **Cakupan 3-*Port* Penuh (`9/9` Titik) & Titik Terlemah `U09`**: Berbeda dengan *baseline* v1 (`4/9` titik), seluruh **`9/9` titik grid `U01–U09`** terbaca oleh ketiga antena secara simultan dengan total sampel jauh di atas $M_{\min} = 5$ (`224–1.412` bacaan/port). Titik terjauh di luar *convex hull*, **`U09 (3,30; 3,70)`**, mencatat laju baca terendah pada `Port 3` (`224` bacaan / `175 dtk` $\approx 1{,}28\text{ Hz}$) dan `Port 2` (`550` bacaan $\approx 3{,}14\text{ Hz}$).
2. **Dampak Penyesuaian Orientasi Per-Titik**: Karena *part* baja pengganti `0,25 m` menghasilkan bayangan logam kuat pada sudut sempit `U07`, `U06`, `U03`, `U02`, dan `U04`, orientasi horizontal `TAG #05` harus diputar agar ketiga *port* sama-sama membaca stabil. Konsekuensi fisik langsungnya adalah **kompresi beda RSSI antar-*port* ($\max|\Delta\text{RSSI}| \le 0{,}65\text{ dB}$ pada `U01`, `U02`, `U03`, `U04`, `U05`, `U07`, `U08`)**, bahkan pada titik pojok `U07` (`0,57 m` dari `A1`, `P1 = -73,83 < P2 = -73,35 dBm`) dan `U01` (`0,57 m` dari `A2`, `P2 = -75,05 < P1 = -74,44 dBm`).
3. **Kontrol Kebocoran `TAG #10`**: Insiden kebocoran sementara `TAG #10` terjadi sebelum jendela bersih `U02` (`15:10:15–15:10:30`: `81` bacaan di `Port 3`, `SD` melompat ke `2,78 dB`) dan pra-`U05` (`15:25:45`: `1 / 9 / 9` bacaan); segera setelah `TAG #10` dijauhkan, `SD` turun drastis ke `0,22–0,45 dB`. Di dalam jendela bersih, sisa kebocoran `TAG #10` sangat minor (`0–26` baris total vs. `1.722–4.143` baris `TAG #05` per titik) dan terfilter ketat oleh EPC.

![Timeline Kronologis Evaluasi Grid 2D U01-U09](../../charts/stage2-day2/eval2d_grid_timeline_rssi.png)

![Boxplot Distribusi RSSI 3-Port Grid 2D U01-U09](../../charts/stage2-day2/eval2d_grid_rssi_boxplot.png)

- Versi **`1 chart = 1 antena/port`** untuk *timeline* dan *boxplot* di atas tersedia pada [`02b-day2-per-port-charts-catalog.md`](02b-day2-per-port-charts-catalog.md).

---
Kembali ke: [Hub Laporan Tahap 2B](README.md) | Lanjut ke: [Subbab 2 — Akurasi Multi-Model, Presisi, & *Fallback*](02-multi-model-lls-accuracy-repeatability-and-fallback.md)
