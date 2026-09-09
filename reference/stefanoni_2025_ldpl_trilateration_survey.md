# Reference: Stefanoni et al. (2025) — Formulasi Matematis Trilaterasi LDPL sebagai Baseline Non-Machine Learning (100% Gold Open Access)

## 1. Metadata Bibliografi

| Parameter | Nilai / Keterangan |
|---|---|
| **Judul Artikel** | A Survey on the Main Techniques Adopted in Indoor and Outdoor Localization |
| **Penulis** | Massimo Stefanoni, Imre Kovács, Peter Sarcevic, dan Ákos Odry |
| **Nama Jurnal** | *Electronics* (MDPI) |
| **Volume / Nomor / Halaman** | Vol. 14, No. 10, Article 2069, pp. 1–32 |
| **Tahun Terbit** | 2025 (Dipublikasikan: 20 Mei 2025) |
| **DOI** | [10.3390/electronics14102069](https://doi.org/10.3390/electronics14102069) |
| **Tautan Full-Text HTML (Gratis)** | [https://www.mdpi.com/2079-9292/14/10/2069](https://www.mdpi.com/2079-9292/14/10/2069) |
| **Tautan Langsung Unduh PDF (Gratis)** | [https://www.mdpi.com/2079-9292/14/10/2069/pdf](https://www.mdpi.com/2079-9292/14/10/2069/pdf) |
| **Status Akses** | **100% Gold Open Access** (Bebas biaya, tanpa paywall, tanpa login) |
| **Lisensi** | Creative Commons Attribution (*CC BY 4.0*) |
| **Tanggal Konsultasi** | 2026-09-09 |

---

## 2. Sitasi Baku (Harvard Style)

> Stefanoni, M., Kovács, I., Sarcevic, P. dan Odry, Á., 2025. A Survey on the Main Techniques Adopted in Indoor and Outdoor Localization. *Electronics*, 14(10), 2069, pp.1–32. https://doi.org/10.3390/electronics14102069.

---

## 3. Formulasi Matematis Trilaterasi Log-Distance Path Loss (LDPL) dengan 3 Antena

Stefanoni et al. (2025, pp. 8–14) merinci taksonomi dan formulasi analitis deterministik untuk mengestimasi posisi koordinat dua dimensi $(x,y)$ berbasis daya sinyal terima (*Received Signal Strength Indicator* / RSSI) tanpa melibatkan algoritma *Machine Learning*:

### A. Model Perambatan Log-Distance Path Loss (LDPL)
Pelemahan daya sinyal radio antara antena pemancar/pembaca $i$ ($i \in \{1, 2, 3\}$) dan transponder dimodelkan menggunakan persamaan logaritmik:
$$\text{RSSI}_i = \text{RSSI}_0 - 10n \log_{10}\left(\frac{d_i}{d_0}\right) + X_\sigma$$

di mana:
- $\text{RSSI}_i$ = Nilai daya terima pada antena $i$ (dBm).
- $\text{RSSI}_0$ = Nilai daya terima referensi pada jarak acuan $d_0$ (standar $d_0 = 1\text{ meter}$).
- $n$ = Eksponen rugi lintasan (*path loss exponent*), bernilai $n \approx 2$ pada kondisi ruang bebas (*free-space*).
- $d_i$ = Jarak fisik Euclidean antara antena $i$ dan target (meter).
- $X_\sigma$ = Variabel acak Gaussian berkebisingan nol dengan deviasi standar $\sigma$ (dB) yang merepresentasikan efek *shadowing*.

Dari nilai observasi $\text{RSSI}_i$, estimasi jarak radius $\hat{d}_i$ dihitung secara analitis:
$$\hat{d}_i = d_0 \cdot 10^{\frac{\text{RSSI}_0 - \text{RSSI}_i}{10n}}$$

### B. Penyelesaian Geometris 2D via Linear Least Squares (LLS)
Dengan tersedianya **3 unit antena panel Ant-RC05** pada koordinat spasial tetap $(x_1, y_1)$, $(x_2, y_2)$, dan $(x_3, y_3)$, posisi target $(x, y)$ memenuhi sistem persamaan lingkaran:
$$(x - x_i)^2 + (y - y_i)^2 = \hat{d}_i^2, \quad \forall i \in \{1, 2, 3\}$$

Persamaan dijabarkan menjadi:
$$x^2 - 2x_i x + x_i^2 + y^2 - 2y_i y + y_i^2 = \hat{d}_i^2$$

Untuk mengeliminasi suku non-linear kuadratik $(x^2 + y^2)$, persamaan untuk $i = 2$ dan $i = 3$ dikurangkan terhadap persamaan $i = 1$:
$$2(x_2 - x_1)x + 2(y_2 - y_1)y = (\hat{d}_1^2 - \hat{d}_2^2) + (x_2^2 + y_2^2) - (x_1^2 + y_1^2)$$
$$2(x_3 - x_1)x + 2(y_3 - y_1)y = (\hat{d}_1^2 - \hat{d}_3^2) + (x_3^2 + y_3^2) - (x_1^2 + y_1^2)$$

Sistem persamaan linier dinyatakan dalam format matriks:
$$\mathbf{A} \mathbf{p} = \mathbf{b}$$

di mana:
$$\mathbf{A} = 2 \begin{bmatrix} (x_2 - x_1) & (y_2 - y_1) \\ (x_3 - x_1) & (y_3 - y_1) \end{bmatrix}, \quad \mathbf{p} = \begin{bmatrix} x \\ y \end{bmatrix}$$
$$\mathbf{b} = \begin{bmatrix} \hat{d}_1^2 - \hat{d}_2^2 + (x_2^2 + y_2^2) - (x_1^2 + y_1^2) \\ \hat{d}_1^2 - \hat{d}_3^2 + (x_3^2 + y_3^2) - (x_1^2 + y_1^2) \end{bmatrix}$$

Solusi analitis estimasi koordinat kontinu dua dimensi $(\hat{x}, \hat{y})$ diselesaikan menggunakan matriks inversi kuadrat terkecil linier (*Linear Least Squares*):
$$\hat{\mathbf{p}} = (\mathbf{A}^T \mathbf{A})^{-1} \mathbf{A}^T \mathbf{b}$$

---

## 4. Analisis Degradasi Fisis di Area Pre-Machining PT XYZ

Stefanoni et al. (2025, pp. 10–12) menggarisbawahi bahwa model analitis LDPL mengalami pelemahan kinerja yang signifikan pada lingkungan berstruktur logam:
1. **Fluktuasi Eksponen $n$ Akibat Multipatut Logam**: Nilai eksponen $n$ sangat tidak seragam di lantai bengkel karena interferensi konstruktif dan destruktif dari pantulan rangka baja, mesin perkakas, dan pelat lantai beton, berfluktuasi antara $n = 1{,}5$ hingga $4{,}8$.
2. **Ketidakcocokan Polarisasi akibat Rotasi Bebas Gantungan Part (`DEC-RFID-020`)**: Tag RFID yang terpasang pada *part-associated carrier* berputar bebas ($360^\circ$) pada gantungan tali, menimbulkan redaman orientasi yang secara keliru diterjemahkan oleh model LDPL sebagai pertambahan jarak fisik puluhan meter.
3. **Oklusi Logam Berat (*Metallic Shadowing*)**: Halangan tumpukan part baja pada palet $1 \times 1\text{ m}$ memutus garis pandang (*Line-of-Sight* / LOS), menyebabkan lingkaran jarak tidak saling berpotongan secara konsisten sehingga inversi matriks LLS menghasilkan lonjakan galat jarak Euclidean ($> 3 - 5\text{ meter}$).

---

## 5. Relevansi dan Peran dalam Tugas Akhir PT XYZ

1. **Baseline Benchmark Tunggal Non-Machine Learning**:
   - Ditetapkan sebagai satu-satunya metode non-ML yang diuji berdampingan dengan model Machine Learning pada Bab 3.
2. **Kesetaraan Metrik Evaluasi Kontinu**:
   - Trilaterasi LDPL menghasilkan koordinat spasial kontinu $(\hat{x}, \hat{y})$ dalam meter, sehingga dapat dinilai secara objektif menggunakan metrik yang identik dengan model Machine Learning (MAE, RMSE, CDF P50/P90/P95).
3. **Justifikasi Akademis Adopsi Machine Learning**:
   - Membuktikan secara ilmiah kepada dosen penguji bahwa Machine Learning adalah **kebutuhan rekayasa (*engineering necessity*)** untuk memetakan respon sinyal non-linear yang gagal dimodelkan oleh rumus fisika analitis LDPL.
