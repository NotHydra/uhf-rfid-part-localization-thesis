# Subbab 03: Rekap *Truncated Mean* & Evaluasi LLS *Offline*: LDPL vs. Ruang Bebas

Subbab ini menyajikan pemrosesan statistik per segmen stasioner dari [`raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv`](../../datasets/raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv) serta evaluasi *offline* algoritma trilaterasi *Linear Least Squares* (LLS) persis seperti implementasi `traceability-inference-server` ([`solver.py`](../../../../../../kra-traceability-workspace/workspace/repository/traceability-inference-server/src/services/solver.py)), membandingkan kurva kalibrasi aktif `CALIB-PREMACHINING-FIELD-20261117` terhadap model *baseline* Ruang Bebas ($n = 2{,}000$).

---

## 1. Rekap Statistik *Truncated Mean Filtering* Per Segmen (`T01–T09`)

Mengikuti aturan *Truncated Mean Filtering* ($\alpha = 0{,}20$, jumlah pangkas $k = \lfloor 0{,}20 \times N_{\text{raw}} \rfloor$ per sisi, dan *fallback* **median** apabila $N_{\text{raw}} < 5$ sebagaimana pada `solver.py`), diperoleh nilai RSSI representatif setiap segmen stasioner (dengan pemotongan margin transisi antarperpindahan titik):

| Titik | Jendela Stasioner (`WITA`) | `Port 1`: $N_{\text{raw}} \rightarrow N_{\text{trim}}$ / $\overline{\text{RSSI}}_{\text{trim}}$ (`dBm`) | `Port 2`: $N_{\text{raw}} \rightarrow N_{\text{trim}}$ / $\overline{\text{RSSI}}_{\text{trim}}$ (`dBm`) | `Port 3`: $N_{\text{raw}} \rightarrow N_{\text{trim}}$ / $\overline{\text{RSSI}}_{\text{trim}}$ (`dBm`) | Kelayakan LLS 3-*Port* |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **`T01`** | `17:23:10–17:27:19` | `0` (—) | `2.184 → 1.312` / **`-68,7859`** *(SD `0,96`)* | `0` (—) | Tidak (1 *port*) |
| **`T04`** | `17:27:30–17:29:29` | `541 → 325` / **`-76,8775`** *(SD `0,72`)* | `990 → 594` / **`-76,7646`** *(SD `0,85`)* | `0` (—) | Tidak (2 *port*) |
| **`T07`** | `17:30:00–17:31:29` | `0` (—) | `47 → 29` / **`-79,8034`** *(SD `1,23`)* | `0` (—) | Tidak (1 *port*) |
| **`T08`** | `17:31:50–17:33:29` | `725 → 435` / **`-78,3890`** *(SD `0,93`)* | `1` *(median `-78,8000`)* | `0` (—) | Tidak (2 *port*) |
| **`T09`** | `17:35:00–17:35:59` | `38 → 24` / **`-79,2792`** *(SD `1,06`)* | `4` *(median **`-79,5500`**; SD `1,06`)* | `3` *(median **`-80,1000`**; SD `0,51`)* | **Ya (3 *port*)** |
| **`T02`** | `17:36:40–17:38:59` | `0` (—) | `25 → 15` / **`-79,3467`** *(SD `1,22`)* | `447 → 269` / **`-77,8699`** *(SD `1,02`)* | Tidak (2 *port*) |
| **`T05`** | `17:39:00–17:40:59` | `55 → 33` / **`-78,7424`** *(SD `1,36`)* | `18 → 12` / **`-78,4333`** *(SD `1,57`)* | `27 → 17` / **`-78,3941`** *(SD `1,34`)* | **Ya (3 *port*)** |
| **`T03`** | `17:41:20–17:42:59` | `8 → 6` / **`-79,5833`** *(SD `1,61`)* | `370 → 222` / **`-78,4694`** *(SD `2,15`)* | `593 → 357` / **`-74,4073`** *(SD `2,78`)* | **Ya (3 *port*)** |
| **`T06`** | `17:43:00–17:43:59` | `25 → 15` / **`-80,3600`** *(SD `1,31`)* | `3` *(median **`-80,1000`**; SD `1,18`)* | `148 → 90` / **`-78,0433`** *(SD `1,35`)* | **Ya (3 *port*)** |

---

## 2. Evaluasi Trilaterasi LLS 2D *Offline* pada 4 Segmen 3-*Port* (`T09`, `T05`, `T03`, `T06`)

Dua himpunan parameter dievaluasi identik di luar jam pengujian menggunakan persamaan linearisasi $\mathbf{A}\mathbf{p} = \mathbf{b}$ (*referensi jangkar Antena 3 / Port 3* identik dengan `LdplTrilaterationSolver`, batas area aktif $[0{,}00; 13{,}00] \times [0{,}00; 7{,}00]\text{ m}$, serta ambang konsistensi non-linear $\epsilon_{\max} = 2{,}50\text{ m}$):

- **Model A — Bundel Lapangan `CALIB-PREMACHINING-FIELD-20261117`**:
  - Antena 1 (`0,20; 3,40`): $\text{RSSI}_{0,1} = -71{,}9053\text{ dBm}$, $n_1 = 0{,}7885$
  - Antena 2 (`0,20; 6,80`): $\text{RSSI}_{0,2} = -77{,}7144\text{ dBm}$, $n_2 = 0{,}2193$
  - Antena 3 (`3,60; 6,80`): $\text{RSSI}_{0,3} = -75{,}0928\text{ dBm}$, $n_3 = 0{,}3151$
  - *(Catatan: Batas penjepitan eksponen jarak $(\text{RSSI}_0 - \text{RSSI})/(10n) \in [-2{,}0; +2{,}0]$ atau rentang radial `0,01–100,0 m` pada `solver.py` menghasilkan keluaran identik dengan model tanpa penjepitan pada 4 titik ini karena seluruh eksponen uji masih $< 2{,}0$).*
- **Model B — *Baseline* Ruang Bebas ($n = 2{,}000$) Terjangkar di `F1.0` Empiris**:
  - Antena 1: $\text{RSSI}_{0,1} = -71{,}5395\text{ dBm}$; Antena 2: $\text{RSSI}_{0,2} = -77{,}7938\text{ dBm}$; Antena 3: $\text{RSSI}_{0,3} = -74{,}0291\text{ dBm}$ ($n = 2{,}000$).

### Tabel Hasil Estimasi Posisi, Jarak Radial $\hat{d}$, Galat Euclidean $e_k$, dan Residual Non-Linear

| Titik $(x, y)$ | Model Uji | Taksiran Jarak $[\hat{d}_1, \hat{d}_2, \hat{d}_3]$ (`m`) | Koordinat Estimasi $(\hat{x}, \hat{y})$ (`m`) | Galat Euclidean $e_k$ (`m`) | Residual $\sqrt{f}$ (`m`) | Status Batas (`[0,13]×[0,7]`) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **`T09`** `(3,10; 3,90)` | **LDPL Kalibrasi** | `[8,613; 6,871; 38,822]` | `(-212,801; 9,068)` | **`215,963`** | `340,351` | `OUT_OF_BOUNDS` |
| **`T09`** `(3,10; 3,90)` | **Ruang Bebas** ($n=2$) | `[2,438; 1,224; 2,012]` | `(1,525; 5,754)` | **`2,432`** | `0,619` | *Valid (`in_bounds`)* |
| **`T05`** `(1,90; 5,10)` | **LDPL Kalibrasi** | `[7,364; 2,127; 11,161]` | `(-15,753; 12,409)` | **`19,107`** | `20,480` | `OUT_OF_BOUNDS` |
| **`T05`** `(1,90; 5,10)` | **Ruang Bebas** ($n=2$) | `[2,292; 1,076; 1,653]` | `(1,669; 5,702)` | **`0,645`** | `1,044` | *Valid (`in_bounds`)* |
| **`T03`** `(3,10; 6,30)` | **LDPL Kalibrasi** | `[9,414; 2,209; 0,606]` | `(2,564; 17,414)` | **`11,127`** | `14,116` | `OUT_OF_BOUNDS` |
| **`T03`** `(3,10; 6,30)` | **Ruang Bebas** ($n=2$) | `[2,525; 1,081; 1,045]` | `(1,911; 5,866)` | **`1,266`** | `1,329` | *Valid (`in_bounds`)* |
| **`T06`** `(3,10; 5,10)` | **LDPL Kalibrasi** | `[11,810; 12,241; 8,637]` | `(12,965; 3,575)` | **`9,983`** | **`1,838`** | *Lolos (`in_bounds` & `≤ 2,5 m`)* |
| **`T06`** `(3,10; 5,10)` | **Ruang Bebas** ($n=2$) | `[2,761; 1,304; 1,588]` | `(1,780; 5,971)` | **`1,582`** | `0,683` | *Valid (`in_bounds`)* |

### Ringkasan Metrik Agregat ($N = 4$ Segmen 3-*Port*)

| Model Parameter | **MAE (`m`)** | **RMSE (`m`)** | Titik `in_bounds` (`[0,13]×[0,7]`) | Titik Lolos Residual (`≤ 2,50 m`) |
| :--- | :---: | :---: | :---: | :---: |
| **`CALIB-PREMACHINING-FIELD-20261117` (LDPL OLS)** | **`64,045 m`** *(64,0448)* | **`108,661 m`** *(108,6608)* | `1 / 4` (`T06` saja) | `1 / 4` (`T06` pada galat `9,98 m`) |
| **Ruang Bebas ($n = 2{,}000$, *anchor* `F1.0`)** | **`1,481 m`** *(1,4811)* | **`1,615 m`** *(1,6151)* | **`4 / 4`** (`100%`) | **`4 / 4`** (`100%`) |

![Perbandingan Estimasi Koordinat 2D Offline dan Galat Posisi LDPL vs Ruang Bebas](../../charts/eval2d_diagnostik_20261124_lls_vs_freespace.png)

---

## 3. Analisis Akar Masalah Matematis & Rekomendasi Perbaikan

1. **Ledakan Eksponensial oleh Kemiringan Kurva Datar ($n_2 = 0{,}2193$, $n_3 = 0{,}3151$)**: Dalam rumus inversi $\hat{d}_i = 10^{(\text{RSSI}_{0,i} - \overline{\text{RSSI}}_i)/(10 n_i)}$, pembagi $10 n_i$ bernilai hanya **`2,193`** untuk Antena 2 dan **`3,151`** untuk Antena 3. Akibatnya, redaman multipath `-5 dB` di `T09` (`-80,10 dBm` terhadap $\text{RSSI}_{0,3} = -75{,}09\text{ dBm}$) meledak menjadi $\hat{d}_3 = 10^{5{,}0072 / 3{,}151} = \mathbf{38{,}82\text{ m}}$! Ketika selisih kuadrat jarak $\hat{d}_1^2 - \hat{d}_3^2 \approx 74{,}2 - 1.507{,}2 = -1.433\text{ m}^2$ dimasukkan ke sistem LLS dengan baseline $L = 3{,}40\text{ m}$, koordinat $\hat{x}$ terlempar hingga **`-212,80 m`**.
2. **Stabilitas Numerik Ruang Bebas ($n = 2{,}000$) Namun Bias ke Kuadran Antena 2**: Dengan pembagi $20{,}0$, fluktuasi `-5 dB` tetap teredam pada skala radius realistis `1,0–2,8 m` (**MAE `1,481 m`**). Kendati demikian, nilai $\text{RSSI}_{0,2} = -77{,}79\text{ dBm}$ yang jauh lebih lemah `-6,25 dB` dibanding Antena 1 (`-71,54 dBm`) menyusutkan $\hat{d}_2$ (`1,08–1,30 m`) dan menarik seluruh gugus estimasi ke kisaran `(1,53–1,91; 5,70–5,97) m` di dekat Antena 2.
3. **Daftar Tindak Lanjut Wajib Sebelum Uji Validasi 2D Final**:
   - **Fisik & RF**: Keluarkan *background tag* (`TAG #10`) dari area pembacaan; tegakkan atau naikkan posisi *part-associated tag carrier* (serupa profil baca `TAG #04` dibanding `TAG #05` datar); dan verifikasi panjang riil kabel koaksial Antena 2 (`3 m` vs. `5 m`).
   - **Kalibrasi Ulang**: Rekalibrasi 1D wajib mengulang pengukuran Antena 2 dan Antena 3 pada konfigurasi fisik terstandar hingga mencapai **$R^2 \ge 0{,}85$** dan eksponen peluruhan $n \ge 1{,}0$ yang stabil secara fisik sebelum mengaktifkan kembali validasi 2D final.
   - **Pemetaan URA4**: Selalu jalankan SOP verifikasi isolasi 3-*tag* jarak `50 cm` di awal setiap sesi lapangan sebelum merekam dataset apa pun.
