# Subbab 01: Diagnostik Ketinggian Tripod (`TAG #04`, $z \approx 0{,}60\text{ m}$)

Subbab ini mendokumentasikan sesi diagnostik bebas-logam menggunakan **`TAG #04`** (`E280689400005035E347D4F1`, terikat pada *part* administratif `PART-V1-05`) yang dipasang tegak pada tripod di ketinggian **$z_{\text{tag}} \approx 0{,}60\text{ m}$**—hampir sejajar bidang pancar mendatar Ant-RC05 (`z_ant = 0,60 m`, *downtilt* `0°`). Tujuannya adalah memisahkan pengaruh halangan massa baja terhadap kegagalan `T07`/`T08` (`24 Nov`) dari *blind spot* alami geometri `L = 3,40 m`. Total pembacaan sesi sore mencapai **`50.804` baris *raw*** dalam [`raw_eval2d_diagnostik_20261127_1440_1700_wita_tag04_tripod.csv`](../../datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_tag04_tripod.csv).

---

## 1. Statistik Segmen Stasioner Tripod (`T09`, `T08`, `T07`, `T01`, `T04`, `T02`)

Pemrosesan statistik per segmen stasioner menggunakan *Truncated Mean Filtering* ($\alpha = 0{,}20$, $M_{\min} = 5$) identik dengan `solver.py`:

| Titik (Koordinat Asli) | Rentang Stasioner (`WITA`) | `Port 1` ($N_{\text{raw}} \rightarrow N_{\text{trim}}$ / Mean dBm) | `Port 2` ($N_{\text{raw}} \rightarrow N_{\text{trim}}$ / Mean dBm) | `Port 3` ($N_{\text{raw}} \rightarrow N_{\text{trim}}$ / Mean dBm) | Keterbacaan & Status Diagnostik |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **`T09`** `(3,10; 3,90)` | `15:18:45–15:29:00` | `5.109 → 3.067` / **`-74,713`** *(SD `0,13`)* | `5.162 → 3.098` / **`-74,943`** *(SD `0,15`)* | `4.832 → 2.900` / **`-75,252`** *(SD `0,14`)* | **3 *Port* Penuh** (`591/613` jendela `CURRENT` kontinu) |
| **`T08`** `(1,90; 3,90)` | `15:30:45–15:46:30` | `7.840 → 4.704` / **`-74,353`** *(SD `0,29`)* | `7.928 → 4.758` / **`-74,247`** *(SD `0,25`)* | `7.778 → 4.668` / **`-74,153`** *(SD `0,30`)* | **3 *Port* Penuh — Terselamatkan** *(24 Nov hanya 2 port)* |
| **`T07`** `(0,70; 3,90)` | `15:47:30–15:49:10` | `859 → 517` / **`-67,422`** *(SD `1,18`)* | `842 → 506` / **`-67,943`** *(SD `1,58`)* | `415 → 249` / **`-70,387`** *(SD `0,12`)* | **3 *Port* Penuh — Terselamatkan** *(24 Nov hanya 1 port)* |
| **`T01`** `(0,70; 6,30)` | `15:51:00–15:54:00` | `0` (—) | `1.589 → 955` / **`-60,325`** *(SD `0,34`)* | `103 → 63` / **`-62,273`** *(SD `1,76`)* | **2 *Port*** (*transisi `15:50:15` sempat `3` bacaan P1; steady `P1 = 0`*) |
| **`T04`** `(0,70; 5,10)` | `15:54:30–15:55:00` | `87 → 53` / **`-76,009`** *(SD `0,59`)* | `76 → 46` / **`-76,324`** *(SD `0,43`)* | `0` (—) | **2 *Port*** (*cek cepat `30 dtk`; `Port 3 = 0`*) |
| **`T02`** `(1,90; 6,30)` | `15:55:15–15:57:00` | `58 → 36` / **`-77,594`** *(SD `0,73`)* | `0` (—) | `14 → 10` / **`-76,950`** *(SD `1,01`)* | **2 *Port*** (*cek *off-axis*; `Port 2 = 0` pada steady*) |

*(Catatan: Selama orientasi tripod di `T08` sekitar `15:35:30–15:43:00 WITA`, ketiga port sempat menguat `~0,7 dB` ke kisaran `-74,05 / -73,96 / -73,82 dBm` sebelum kembali ke `-74,7 dBm` hingga `15:46:45 WITA`.)*

---

## 2. Temuan Kritis *Tolerance* Geometri (`epsilon_max`) & Presisi Jendela Geser Tripod

1. **Pemicu Penolakan `2,752 m > 2,50 m` (`15:36 WITA`)**: Pada `T08` ketika sinyal tripod menguat ke `-74,10 / -74,01 / -73,87 dBm`, bundel kalibrasi `17 Nov` menghitung jarak inversi $\hat{d}_2 = 0{,}05\text{ m}$ (*terjepit batas minimum `solver.py`*) dan diskrepansi geometri Persamaan `(2.6)` sebesar $\sqrt{f(\hat{x},\hat{y})} = 2{,}752\text{ m}$ (`> \epsilon_{\max} = 2{,}50\text{ m}`), memicu `EXCEEDED_RESIDUAL_TOLERANCE`. Untuk kebutuhan inspeksi langsung tampilan `/location/pre-machining`, **`DEFAULT_EPSILON_MAX_METERS`** dinaikkan sementara menjadi **`5.0` m** pada pukul `15:39 WITA`, memulihkan status `CURRENT` kontinu hingga `T07` berakhir. Nilai ini telah dikembalikan ke **`2.5` m** pasca-sesi.
2. **Stabilitas *Sliding Window* Tripod (2,5 detik, langkah 1 detik, $M_{\min} = 5$)**:

| Segmen | Total / 3-*Port* Window | Model & Ambang | Window `SUCCESS` | MAE (`m`) | RMSE (`m`) | Presisi $s_x$ / $s_y$ / $s_{xy}$ (`m`) |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| **`T09`** | `613 / 591` | **LDPL** (`2,5 m`) / (`5,0 m`) | `586` (`99,2%`) / `591` (`100%`) | `2,409` / `2,406` | `2,411` / `2,408` | `0,058 / 0,076 / 0,096` / `0,059 / 0,080 / 0,099` |
| **`T09`** | `613 / 591` | **Ruang Bebas** (`2,5 m` & `5,0 m`) | **`591` (`100%`)** | **`1,945`** | **`1,945`** | **`0,006 / 0,009 / 0,010`** |
| **`T08`** | `943 / 933` | **LDPL** (`2,5 m`) / (`5,0 m`) | `423` (`45,3%`) / `933` (`100%`) | `2,001` / `1,838` | `2,002` / `1,845` | `0,023 / 0,075 / 0,078` / `0,031 / 0,160 / 0,163` |
| **`T08`** | `943 / 933` | **Ruang Bebas** (`2,5 m` & `5,0 m`) | **`933` (`100%`)** | **`1,421`** | **`1,421`** | **`0,010 / 0,022 / 0,024`** |
| **`T07`** | `98 / 57` | **LDPL** (`2,5 m`) / (`5,0 m`) | `0` / `57` (`100%`) | `—` / `1,710` | `—` / `1,710` | `—` / `0,000 / 0,007 / 0,007` |
| **`T07`** | `98 / 57` | **Ruang Bebas** (`2,5 m`) / (`5,0 m`) | `0` / `57` (`100%`) | `—` / `1,704` | `—` / `1,704` | `—` / `0,003 / 0,007 / 0,008` |

---

## 3. Kesimpulan Diagnostik Tripod

![Perbandingan Keterbacaan Antena Grid 3x3: Baseline 24 Nov vs Tripod & Part 27 Nov](../../charts/eval2d_diagnostik_20261127_tag04_tripod_vs_tag05_coverage.png)

1. **Membebaskan Tag dari Bayangan Baja Memulihkan `T07` & `T08`**: Kedua titik interior bawah (`T07`, `T08`) langsung mencapai bacaan penuh 3 antena ketika *tag* dinaikkan ke `z ≈ 0,60 m` bebas halangan logam—mengonfirmasi bahwa kegagalan `24 Nov` pada `T07`/`T08` bersumber dari *metal self-shadowing* dan penempatan *tag* rendah ($z \approx 0{,}30\text{ m}$) di samping tonjolan *gear hub*.
2. **Validasi Geometris Rancangan Revisi `1–3 Desember`**: Meskipun bebas logam, tepi dekat sisi antena (`T01`, `T02`, `T04`) tetap kehilangan 1 port saat *tag* sejajar datar (`0°`) dengan antena `z_ant = 0,60 m`. Temuan ini memberikan justifikasi empiris langsung bagi revisi `PROPOSED` (`L = 3,00 m`, *inset* `0,40 m`, `z_ant = 1,65 m`, *downtilt* `32°–35°`, dan peletakan *tag* di puncak *part*).
