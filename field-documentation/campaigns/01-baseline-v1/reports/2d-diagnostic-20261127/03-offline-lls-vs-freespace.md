# Subbab 03: Evaluasi LLS 2D *Offline*: LDPL (`17 Nov`) vs. Ruang Bebas ($n = 2{,}0$)

Subbab ini menyajikan evaluasi matematis *offline* atas seluruh **4 segmen stasioner dengan cakupan 3 *port* serempak** pada sesi `27 November 2026` (`T09`, `T08`, `T07` pada tripod `TAG #04` dan `T05a` pada *part* logam `TAG #05`) menggunakan kelas produksi [`LdplTrilaterationSolver`](../../../../../../kra-traceability-workspace/workspace/repository/traceability-inference-server/src/services/solver.py#L81) dan bundel [`calibration_bundle_field.json`](../../../../../../kra-traceability-workspace/workspace/repository/traceability-inference-server/data/calibration_bundle_field.json) (`CALIB-PREMACHINING-FIELD-20261117`, `default_tag_elevation_m = 0,75 m`, batas aktif `[0, 13] × [0, 7] m`).

Dua model dibandingkan identik terhadap **ambang toleransi kanonik $\epsilon_{\max} = 2{,}5\text{ m}$** dan **ambang eksperimental sementara `5,0 m`**:
- **Model A — LDPL Kalibrasi `CALIB-PREMACHINING-FIELD-20261117`**: `Port 1` ($\text{RSSI}_0 = -71{,}9053$, $n = 0{,}7885$), `Port 2` ($-77{,}7144$, $n = 0{,}2193$), `Port 3` ($-75{,}0928$, $n = 0{,}3151$).
- **Model B — *Baseline* Ruang Bebas ($n = 2{,}000$) Terjangkar `F1.0`**: `Port 1` ($-71{,}5395$), `Port 2` ($-77{,}7938$), `Port 3` ($-74{,}0291$).

---

## 1. Hasil Estimasi Koordinat, Jarak Inversi, & Residual Geometri Per Segmen

| Segmen & Sesi | Model Uji | Jarak Inversi $[\hat{d}_1, \hat{d}_2, \hat{d}_3]$ (`m`) | Estimasi $(\hat{x}, \hat{y})$ (`m`) | Galat Euclidean $e_k$ (`m`) | Residual $\sqrt{f}$ (`m`) | Status (`2,5 m`) / (`5,0 m`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`T09`** `(3,10; 3,90)` *(Tripod)* | **LDPL `17 Nov`** | `[2,270; 0,054; 1,124]` | `(1,715; 5,858)` | **`2,398`** | `2,083` | `SUCCESS` / `SUCCESS` |
| **`T09`** `(3,10; 3,90)` *(Tripod)* | **Ruang Bebas** | `[1,441; 0,720; 1,151]` | `(1,781; 5,329)` | **`1,945`** | `2,143` | `SUCCESS` / `SUCCESS` |
| **`T08`** `(1,90; 3,90)` *(Tripod)* | **LDPL `17 Nov`** | `[2,044; 0,050; 0,503]` | `(1,863; 5,714)` | **`1,814`** | `2,605` | `FAILED` / `SUCCESS` |
| **`T08`** `(1,90; 3,90)` *(Tripod)* | **Ruang Bebas** | `[1,383; 0,665; 1,014]` | `(1,814; 5,316)` | **`1,419`** | `2,303` | `SUCCESS` / `SUCCESS` |
| **`T07`** `(0,70; 3,90)` *(Tripod)* | **LDPL `17 Nov`** | `[0,270; 0,050; 0,050]` | `(1,900; 5,110)` | **`1,704`** | `3,950` | `FAILED` / `SUCCESS` |
| **`T07`** `(0,70; 3,90)` *(Tripod)* | **Ruang Bebas** | `[0,622; 0,322; 0,658]` | `(1,852; 5,142)` | **`1,694`** | `3,210` | `FAILED` / `SUCCESS` |
| **`T05a`** `(1,90; 5,10)` *(Part)* | **LDPL `17 Nov`** | `[9,813; 5,171; 16,329]` | `(-33,379; 15,330)` | **`36,732`** | `44,754` | `OUT_OF_BOUNDS` / `OUT_OF_BOUNDS` |
| **`T05a`** `(1,90; 5,10)` *(Part)* | **Ruang Bebas** | `[2,566; 1,187; 1,755]` | `(1,654; 5,862)` | **`0,800`** | `0,739` | **`SUCCESS` / `SUCCESS`** |

![Evaluasi LLS 2D Offline 27 Nov 2026: LDPL Kalibrasi 17 Nov vs Ruang Bebas](../../charts/eval2d_diagnostik_20261127_lls_vs_freespace_offline.png)

---

## 2. Rekapitulasi Metrik Agregat & Implikasi Teknis

| Kelompok Uji (`N`) | Model Uji | **MAE (`m`)** | **RMSE (`m`)** | Lolos Batas Ruang (`[0,13]×[0,7]`) | Valid Residual $\le 2{,}5\text{ m}$ | Valid Residual $\le 5{,}0\text{ m}$ |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **Tripod `TAG #04`** (`T09, T08, T07`, $N=3$) | **LDPL `17 Nov`** | `1,972` | `1,996` | `3 / 3` | `1 / 3` (`T09`) | `3 / 3` |
| **Tripod `TAG #04`** (`T09, T08, T07`, $N=3$) | **Ruang Bebas ($n = 2{,}0$)** | **`1,686`** | **`1,699`** | `3 / 3` | `2 / 3` (`T09, T08`) | `3 / 3` |
| ***Part* Logam `TAG #05`** (`T05a`, $N=1$) | **LDPL `17 Nov`** | `36,732` | `36,732` | `0 / 1` | `0 / 1` | `0 / 1` |
| ***Part* Logam `TAG #05`** (`T05a`, $N=1$) | **Ruang Bebas ($n = 2{,}0$)** | **`0,800`** | **`0,800`** | **`1 / 1`** | **`1 / 1`** | **`1 / 1`** |
| **Gabungan 27 Nov (`N = 4`)** | **LDPL `17 Nov`** | `10,662` | `18,447` | `3 / 4` | `1 / 4` (`25%`) | `3 / 4` (`75%`) |
| **Gabungan 27 Nov (`N = 4`)** | **Ruang Bebas ($n = 2{,}0$)** | **`1,464`** | **`1,525`** | **`4 / 4` (`100%`)** | **`3 / 4` (`75%`)** | **`4 / 4` (`100%`)** |

1. **Mengapa Tripod Meredam Ledakan LDPL, Sedangkan *Part* Meledak**: Sinyal tripod (`-74` s.d. `-67 dBm`) berada di sisi atas/kuat kurva datar kalibrasi `17 Nov`, sehingga `solver.py` menjepit jarak inversi $\hat{d}$ ke `0,05–2,27 m` dan menghasilkan estimasi di tengah grid (`MAE 1,972 m`), namun gagal konsistensi radius $\le 2{,}5\text{ m}$ pada `T08`/`T07`. Sebaliknya, pada *part* logam `T05a` (`-79,7 / -79,3 / -78,9 dBm`), eksponen datar `n_3 = 0,3151` meledakkan `d_3` menjadi **`16,33 m`** hingga koordinat terpental ke `(-33,38; 15,33) m`.
2. **Kegagalan Memenuhi $M_{\min} = 5$ pada *Sliding Window* `T05a` (*Part*)**: Meskipun secara agregat selama `175 detik` (`16:28:00–16:30:55`) ketiga *port* tercatat pada `T05a` (`51 / 145 / 302` *reads*), laju baca `Port 1` hanyalah **`~0,29 Hz`** sehingga **`0 / 173` jendela `2,5 detik`** mencapai $M_{\min} = 5$ secara serentak pada ketiga port.
3. **Justifikasi Final untuk Pengujian Lapangan Bersih `1–3 Desember 2026`**: Ruang Bebas membuktikan geometri `T05a` sebenarnya mampu mencapai galat **`0,800 m`** bila eksponen peluruhan tidak terdistorsi ($n \ge 1{,}0$). Karena itu, menaikkan antena ke `z_ant = 1,65 m` dengan *downtilt* `32°–35°`, kalibrasi 3D ($d_{3\text{D}}$), dan menjaga laju baca 3 port merata `≥ 2 Hz` adalah syarat mutlak agar validasi final TA mencapai `9/9` titik akurat.
