# Dokumentasi Pengujian & Kalibrasi Empiris Lapangan UHF RFID
### Area Pre-Machining PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$)

Dokumentasi ini memuat seluruh data telemetri mentah, laporan analisis statistik, grafik peluruhan daya (*path loss*), foto instrumen fisik, dan model empiris Log-Distance Path Loss (LDPL) hasil pengujian langsung di bengkel *Pre-Machining* PT Komatsu Remanufacturing Asia (PT KRA).

---

## 1. Arsitektur & Parameter Fisik Lapangan

Pengujian lapangan ini mengimplementasikan **Profile A (Undergraduate Thesis / TA Scope)** untuk pelokalisasian koordinat kontinu 2D $(x,y)$ berbasis trilaterasi deterministik LDPL + *Linear Least Squares* (LLS) dengan *Truncated Mean Filtering* ($\alpha = 0{,}20$, $M_{\min} = 5$):

- **Dimensi Area Uji**: $13{,}00\text{ m} \times 7{,}00\text{ m}$ (luas $91{,}00\text{ m}^2$) dibatasi marka cat kuning lantai bengkel terbuka (*open workshop bay*).
- **Perangkat Pembaca (Reader)**: Chainway URA4 4-Port Fixed RFID Reader (Android 13, Qualcomm 8-Core, `device_identifier = 5c571638`).
  - Daya RF: $30{,}0\text{ dBm}$ (maksimum regulasi Indonesia / ETSI/FCC).
  - Parameter Gen2: Sesi S1, *Dynamic* Q-value = 4, *Inventory Scan Interval* = 100 ms.
  - Antarmuka Jaringan: Tailscale VPN (`ip-lokal-ura4`) via Wi-Fi internal, MQTT 5 mTLS ke Mosquitto (`mqtt-broker-internal:8883`).
- **Antena Pembaca**: 3 unit Chainway Ant-RC05 (5 dBi RHCP, *beamwidth* $\approx 70^\circ \times 70^\circ$) terpasang pada tiang perimeter/kolom baja barat laut:
  - Kabel: Koaksial *low-loss* $5\text{ m}$ ($L_{\text{cable}} = 5\text{ m}$) pada setiap port.
  - Elevasi Antena: $z_{\text{ant}} = 0{,}60\text{ m}$ seragam.
  - Segitiga Geometri Antena: Siku-siku sama kaki dengan panjang sisi siku-siku $L = 3{,}40\text{ m}$:
    - **Antena 1 (Port 1)**: $(0{,}20\text{ m}, 3{,}40\text{ m})$, sudut azimut $+45^\circ$.
    - **Antena 2 (Port 2)**: $(0{,}20\text{ m}, 6{,}80\text{ m})$, sudut azimut $-45^\circ$.
    - **Antena 3 (Port 3)**: $(3{,}60\text{ m}, 6{,}80\text{ m})$, sudut azimut $225^\circ$.
- **Transponder Target**: *On-metal* UHF RFID Tag terpasang pada *part-associated tag carrier* (laminasi berbingkai kuning) di atas *part* baja berat:
  - EPC Target: `E280689400004035E34544F1` (**TAG #05**).
  - Elevasi Tag: $z_{\text{tag}} \approx 0{,}30\text{ m}$ (menghadap ke atas untuk visibilitas omnidirectional $360^\circ$ ke ketiga antena).

---

## 2. Struktur Direktori

Direktori `field-documentation/` dikelompokkan secara terstruktur ke dalam 4 subfolder fungsional:

```
field-documentation/
├── AGENTS.md                               <- Kontrak kerja DOX lokal & integritas data
├── README.md                               <- Panduan utama & indeks navigasi ini
├── reports/                                <- Laporan analisis modular per antena & tahap
│   ├── README.md
│   ├── antena-1/                           <- Hub & 3 modul analisis (<26 KB); raw data eksklusif di datasets/
│   ├── antena-2/                           <- Hub & 3 modul analisis (<15 KB); raw data eksklusif di datasets/
│   └── antena-3/                           <- Hub & 3 modul analisis (<21 KB); raw data eksklusif di datasets/
├── datasets/                               <- Dataset mentah telemetri RFID (*.csv)
│   ├── raw_antena1_full_timeline_1255_1502_wita.csv
│   ├── raw_antena1_experiment_segments.csv
│   ├── raw_antena1_transition_only.csv
│   ├── raw_antena2_full_timeline_1618_1702_wita.csv
│   ├── raw_antena2_experiment_segments.csv
│   ├── raw_antena2_transition_only.csv
│   ├── raw_antena3_full_timeline_1436_1632_wita.csv
│   ├── raw_antena3_experiment_segments.csv
│   └── raw_antena3_transition_only.csv
├── charts/                                 <- Grafik visualisasi analitis resolusi tinggi (*.png)
│   ├── antena1_full_timeline_rssi.png
│   ├── antena1_raw_rssi_boxplot_and_trimming.png
│   ├── antena1_ldpl_regression_comparison.png
│   ├── antena1_distance_prediction_and_1d_tests.png
│   ├── antena2_full_timeline_rssi.png
│   ├── antena2_raw_rssi_boxplot_and_trimming.png
│   ├── antena2_ldpl_regression_comparison.png
│   ├── antena2_distance_prediction_and_1d_tests.png
│   ├── antena3_full_timeline_rssi.png
│   ├── antena3_raw_rssi_boxplot_and_trimming.png
│   ├── antena3_ldpl_regression_comparison.png
│   └── antena3_distance_prediction_and_1d_tests.png
└── photos/                                 <- Foto instrumen, penandaan titik, & dokumentasi kalibrasi (49 file *.jpg)
    ├── antena-1-setup-01..03.jpg           <- Setup fisik Antena 1 (Port 1)
    ├── antena-1-penandaan-*.jpg            <- Penandaan meteran lantai Antena 1 (1; 1,5; 2; 3; 4; 6 m)
    ├── antena-1-kalibrasi-*.jpg            <- Percobaan kalibrasi Antena 1 (1; 1,5; 2; 2,5; 3; 4 m)
    ├── antena-2-setup-01..03.jpg           <- Setup fisik Antena 2 (Port 2)
    ├── antena-2-penandaan-*.jpg            <- Penandaan meteran lantai Antena 2 (1; 1,5; 2; 2,5; 3; 4 m)
    ├── antena-2-kalibrasi-*.jpg            <- Percobaan kalibrasi Antena 2 (1; 1,5; 2; 2,5; 3; 4 m)
    ├── antena-3-setup-01..03.jpg           <- Setup fisik Antena 3 (Port 3)
    ├── antena-3-penandaan-*.jpg            <- Penandaan meteran lantai Antena 3 (1; 1,5; 2; 2,5; 3; 4 m)
    ├── antena-3-kalibrasi-*.jpg            <- Percobaan kalibrasi Antena 3 (1; 1,5; 2; 2,5; 3; 4 m)
    ├── part-tag-carrier-setup-01.jpg       <- Pemasangan tag carrier di atas part baja
    └── uji-baca-4-tag-lantai-01..03.jpg    <- Uji sensitivitas pembacaan awal 4 tag di lantai
office-experiments/                         <- Eksperimen meja kantor/bench (DIKECUALIKAN DARI SKRIPSI)
├── AGENTS.md                               <- Guardrail eksklusi tesis (`NOT_FOR_THESIS`)
├── README.md                               <- Indeks pengujian ad-hoc non-Pre-Machining
├── 2026-11-24-ura4-port2-tag07-read-range.md
└── datasets/                               <- Snapshot CSV telemetri uji meja kantor
```

---

## 3. Indeks Laporan Eksperimen & Kalibrasi (`reports/`)

| Dokumen Laporan | Objek Pengujian | Titik Jarak | Sampel Bersih | Parameter Terkalibrasi | Metrik Evaluasi | Status |
| :--- | :--- | :---: | :---: | :--- | :--- | :---: |
| [antena-1/README.md](reports/antena-1/README.md) | Antena 1 (`Port 1`) | 6 titik (`1,00–4,00 m`) | 1.528 sampel (dari 38.447 total) | $\text{RSSI}_{0,1} = -71{,}91\text{ dBm}$<br>$n_1 = 0{,}788$ | $R^2 = 0{,}8644$<br>$\text{MAE} = 0{,}382\text{ m}$<br>$\text{RMSE} = 0{,}458\text{ m}$ | **FINAL** |
| [antena-2/README.md](reports/antena-2/README.md) | Antena 2 (`Port 2`) | 6 titik (`1,00–4,00 m`) | 1.109 sampel (dari 3.122 total) | $\text{RSSI}_{0,2} = -77{,}71\text{ dBm}$<br>$n_2 = 0{,}219$ | $R^2 = 0{,}5562$<br>$\text{MAE} = 0{,}772\text{ m}$<br>$\text{RMSE} = 1{,}006\text{ m}$ | **FINAL** |
| [antena-3/README.md](reports/antena-3/README.md) | Antena 3 (`Port 3`) | 6 titik (`1,00–4,00 m`) + 3 uji 1D (`T1–T3`) | 23.091 sampel bersih (dari 94.968 total) | $\text{RSSI}_{0,3} = -75{,}09\text{ dBm}$<br>$n_3 = 0{,}315$ *(Model A)* | $R^2 = 0{,}1421$<br>$\text{MAE} = 2{,}826\text{ m}$<br>$\text{RMSE} = 4{,}871\text{ m}$ | **FINAL** |
| *(Mendatang)* `evaluasi-2d/README.md` | Trilaterasi 2D (`T01–T15`) | 15 titik evaluasi | 2,5–3 mnt / titik | *Bundle 3-Antena Terkalibrasi* | Galat Euklides ($e_k$), MAE, RMSE, Presisi ($s_x, s_y$) | *Direncanakan* |

---

## 4. Katalog Dataset Mentah Telemetri (`datasets/`)

Seluruh data diekspor langsung dari tabel `rfid_raw_observations` basis data PostgreSQL (`traceability-postgres`).

| Nama File Dataset | Ukuran | Jumlah Baris | Rentang Waktu (WITA) | Cakupan & Keterangan |
| :--- | :---: | :---: | :---: | :--- |
| [raw_antena1_full_timeline_1255_1502_wita.csv](datasets/raw_antena1_full_timeline_1255_1502_wita.csv) | 4,54 MB | 38.447 baris | `12:55:00–15:02:54` | Rekaman lengkap tanpa filter Port 1 TAG #05 sepanjang sesi kalibrasi siang. |
| [raw_antena1_experiment_segments.csv](datasets/raw_antena1_experiment_segments.csv) | 538 KB | 3.954 baris | `13:00:00–14:55:11` | Data observasi yang telah dilabeli 19 `segment_id`, `status`, dan `distance_m`. |
| [raw_antena1_transition_only.csv](datasets/raw_antena1_transition_only.csv) | 3,80 MB | 34.493 baris | `12:55:00–15:02:54` | Data observasi saat transisi, diskusi, dan pergeseran palet antar-titik ukur. |
| [raw_antena2_full_timeline_1618_1702_wita.csv](datasets/raw_antena2_full_timeline_1618_1702_wita.csv) | 368 KB | 3.122 baris | `16:18:38–17:02:00` | Rekaman lengkap Port 2 TAG #05 sepanjang sesi kalibrasi sore (termasuk insiden URA4). |
| [raw_antena2_experiment_segments.csv](datasets/raw_antena2_experiment_segments.csv) | 215 KB | 1.775 baris | `16:18:38–17:01:25` | Observasi Port 2 berlabel 9 segmen uji (`FINAL_KALIBRASI` dan `TIDAK_DIGUNAKAN`). |
| [raw_antena2_transition_only.csv](datasets/raw_antena2_transition_only.csv) | 153 KB | 1.347 baris | `16:20:31–16:59:06` | Observasi Port 2 selama masa pemindahan part dan jeda antar-titik kalibrasi. |
| [raw_antena3_full_timeline_1436_1632_wita.csv](datasets/raw_antena3_full_timeline_1436_1632_wita.csv) | 10,83 MB | 94.968 baris | `14:36:12–16:32:48` | Rekaman lengkap Port 3 TAG #05 sepanjang sesi kalibrasi & uji 1D (`17 Nov 2026`). |
| [raw_antena3_experiment_segments.csv](datasets/raw_antena3_experiment_segments.csv) | 8,96 MB | 62.762 baris | `14:36:12–16:32:29` | Observasi Port 3 berlabel 12 segmen (`FINAL_KALIBRASI`, `TIDAK_DIGUNAKAN`, `UJI_PREDIKSI_1D`). |
| [raw_antena3_transition_only.csv](datasets/raw_antena3_transition_only.csv) | 3,67 MB | 32.206 baris | `15:26:41–16:32:48` | Observasi Port 3 selama perpindahan palet, jeda pengukuran, dan pasca-*pickup* akhir `T3`. |

---

## 5. Katalog Grafik Analitis (`charts/`)

| File Grafik | Ukuran | Antena | Tipe Visualisasi & Analisis |
| :--- | :---: | :---: | :--- |
| [antena1_full_timeline_rssi.png](charts/antena1_full_timeline_rssi.png) | 186 KB | Antena 1 | *Scatter plot* & *shading timeline* kontinu 38.447 baris telemetri Port 1 (`12:55–15:02 WITA`). |
| [antena1_raw_rssi_boxplot_and_trimming.png](charts/antena1_raw_rssi_boxplot_and_trimming.png) | 105 KB | Antena 1 | *Boxplot* sebaran RSSI mentah, batas pemotongan $\alpha=0{,}20$, dan *truncated mean* 19 segmen. |
| [antena1_ldpl_regression_comparison.png](charts/antena1_ldpl_regression_comparison.png) | 198 KB | Antena 1 | Fitting OLS LDPL vs $\log_{10}(d/d_0)$ serta perbandingan kurva peluruhan fisik terhadap ruang bebas. |
| [antena1_distance_prediction_and_1d_tests.png](charts/antena1_distance_prediction_and_1d_tests.png) | 147 KB | Antena 1 | Evaluasi galat prediksi jarak in-sample 6 titik dan uji validasi 1D out-of-sample (`T1–T3`). |
| [antena2_full_timeline_rssi.png](charts/antena2_full_timeline_rssi.png) | 141 KB | Antena 2 | *Scatter plot* & *shading timeline* kontinu 3.122 baris telemetri Port 2 (`16:18–17:02 WITA`). |
| [antena2_raw_rssi_boxplot_and_trimming.png](charts/antena2_raw_rssi_boxplot_and_trimming.png) | 75 KB | Antena 2 | *Boxplot* sebaran RSSI mentah, fase settling, insiden putus daya URA4, dan *truncated mean*. |
| [antena2_ldpl_regression_comparison.png](charts/antena2_ldpl_regression_comparison.png) | 155 KB | Antena 2 | Fitting OLS LDPL Antena 2, visualisasi anomali pantulan konstruktif $2{,}50\text{ m}$, dan model komparasi. |
| [antena2_distance_prediction_and_1d_tests.png](charts/antena2_distance_prediction_and_1d_tests.png) | 120 KB | Antena 2 | Rekonstruksi jarak prediksi in-sample 6 titik dan perbandingan galat absolut vs ruang bebas. |
| [antena3_full_timeline_rssi.png](charts/antena3_full_timeline_rssi.png) | 263 KB | Antena 3 | Timeline kontinu 10-detik 94.968 baris Port 3 (`14:36–16:32 WITA`) mencakup `PRE_OUTAGE`, `F1.0–F4.0`, dan `T1–T3`. |
| [antena3_raw_rssi_boxplot_and_trimming.png](charts/antena3_raw_rssi_boxplot_and_trimming.png) | 159 KB | Antena 3 | *Boxplot* sebaran RSSI mentah dan *truncated mean* ($\alpha=0{,}20$) seluruh 12 segmen Antena 3. |
| [antena3_ldpl_regression_comparison.png](charts/antena3_ldpl_regression_comparison.png) | 224 KB | Antena 3 | Regresi Model A Final ($n=0{,}315$), 4 varian pembanding (`1,0–2,5m` $n=1{,}085$), Ruang Bebas, dan overlay `T1–T3`. |
| [antena3_distance_prediction_and_1d_tests.png](charts/antena3_distance_prediction_and_1d_tests.png) | 150 KB | Antena 3 | Rekonstruksi jarak in-sample & uji buta 1D (`T1=3,25m`, `T2=2,75m`, `T3=1,75m`) serta galat absolut antar model. |

---

## 6. Katalog Foto Dokumentasi Fisik (`photos/`)

### 6.1 Setup Instrumen, *Tag Carrier*, & Uji Baca Awal (`13 Foto`)

| File Foto | Ukuran | Objek & Perspektif | Keterangan Fisik |
| :--- | :---: | :--- | :--- |
| [antena-1-setup-01.jpg](photos/antena-1-setup-01.jpg) | 74 KB | Antena 1 pada tiang perimeter | Ketinggian $z = 0{,}60\text{ m}$, sudut elevasi datar, kabel koaksial $5\text{ m}$. |
| [antena-1-setup-02.jpg](photos/antena-1-setup-02.jpg) | 92 KB | Antena 1 sudut diagonal | Orientasi azimut $+45^\circ$ mengarah ke tengah area kerja *Pre-Machining*. |
| [antena-1-setup-03.jpg](photos/antena-1-setup-03.jpg) | 60 KB | Detail konektor Antena 1 | Konektor TNC/SMA berpelindung dan klem dudukan tiang. |
| [antena-2-setup-01.jpg](photos/antena-2-setup-01.jpg) | 83 KB | Antena 2 pada tiang perimeter | Ketinggian $z = 0{,}60\text{ m}$, sudut azimut $-45^\circ$ di koordinat $(0{,}20, 6{,}80)$. |
| [antena-2-setup-02.jpg](photos/antena-2-setup-02.jpg) | 100 KB | Antena 2 perspektif frontal | Menghadap ke arah tenggara melintasi zona uji. |
| [antena-2-setup-03.jpg](photos/antena-2-setup-03.jpg) | 65 KB | Antena 2 terhadap lantai kerja | Menunjukkan batas marka garis kuning $9\text{ cm}$ di lantai bengkel. |
| [antena-3-setup-01.jpg](photos/antena-3-setup-01.jpg) | 85 KB | Antena 3 pada tiang perimeter | Koordinat $(3{,}60, 6{,}80)$, azimut $225^\circ$ (menghadap barat daya). |
| [antena-3-setup-02.jpg](photos/antena-3-setup-02.jpg) | 117 KB | Antena 3 sudut samping | Memperlihatkan formasi segitiga siku-siku terhadap Antena 2 ($L = 3{,}40\text{ m}$). |
| [antena-3-setup-03.jpg](photos/antena-3-setup-03.jpg) | 108 KB | Antena 3 detail kabel URA4 | Rute kabel koaksial terlindung menuju reader Chainway URA4. |
| [part-tag-carrier-setup-01.jpg](photos/part-tag-carrier-setup-01.jpg) | 99 KB | Pembawa Tag Terkait *Part* | Kartu laminasi berbingkai kuning diikat kawat pada part baja, tag menghadap ke atas. |
| [uji-baca-4-tag-lantai-01.jpg](photos/uji-baca-4-tag-lantai-01.jpg) | 151 KB | Uji baca 4 tag di lantai (jarak jauh) | Verifikasi pembacaan awal multi-tag di atas permukaan lantai beton. |
| [uji-baca-4-tag-lantai-02.jpg](photos/uji-baca-4-tag-lantai-02.jpg) | 108 KB | Uji baca 4 tag di lantai (jarak sedang) | Distribusi spasial 4 tag uji saat pengujian sensitivitas reader URA4. |
| [uji-baca-4-tag-lantai-03.jpg](photos/uji-baca-4-tag-lantai-03.jpg) | 69 KB | Uji baca 4 tag di lantai (jarak dekat) | Identifikasi EPC tag uji dan orientasi polarisasi antena. |

### 6.2 Foto Penandaan & Percobaan Kalibrasi LDPL (`36 Foto`, `720×1280` Auto-Oriented)

| Antena & Tahap | Titik 1 (`1,0 m`) | Titik 2 (`1,5 m`) | Titik 3 (`2,0 m`) | Titik 4 (`2,5 m` / `6,0 m`) | Titik 5 (`3,0 m`) | Titik 6 (`4,0 m`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Antena 1 — Penandaan** | [1 m](photos/antena-1-penandaan-1m.jpg) | [1,5 m](photos/antena-1-penandaan-1-5m.jpg) | [2 m](photos/antena-1-penandaan-2m.jpg) | [6 m](photos/antena-1-penandaan-6m.jpg) | [3 m](photos/antena-1-penandaan-3m.jpg) | [4 m](photos/antena-1-penandaan-4m.jpg) |
| **Antena 1 — Percobaan** | [1 m](photos/antena-1-kalibrasi-1m.jpg) | [1,5 m](photos/antena-1-kalibrasi-1-5m.jpg) | [2 m](photos/antena-1-kalibrasi-2m.jpg) | [2,5 m](photos/antena-1-kalibrasi-2-5m.jpg) | [3 m](photos/antena-1-kalibrasi-3m.jpg) | [4 m](photos/antena-1-kalibrasi-4m.jpg) |
| **Antena 2 — Penandaan** | [1 m](photos/antena-2-penandaan-1m.jpg) | [1,5 m](photos/antena-2-penandaan-1-5m.jpg) | [2 m](photos/antena-2-penandaan-2m.jpg) | [2,5 m](photos/antena-2-penandaan-2-5m.jpg) | [3 m](photos/antena-2-penandaan-3m.jpg) | [4 m](photos/antena-2-penandaan-4m.jpg) |
| **Antena 2 — Percobaan** | [1 m](photos/antena-2-kalibrasi-1m.jpg) | [1,5 m](photos/antena-2-kalibrasi-1-5m.jpg) | [2 m](photos/antena-2-kalibrasi-2m.jpg) | [2,5 m](photos/antena-2-kalibrasi-2-5m.jpg) | [3 m](photos/antena-2-kalibrasi-3m.jpg) | [4 m](photos/antena-2-kalibrasi-4m.jpg) |
| **Antena 3 — Penandaan** | [1 m](photos/antena-3-penandaan-1m.jpg) | [1,5 m](photos/antena-3-penandaan-1-5m.jpg) | [2 m](photos/antena-3-penandaan-2m.jpg) | [2,5 m](photos/antena-3-penandaan-2-5m.jpg) | [3 m](photos/antena-3-penandaan-3m.jpg) | [4 m](photos/antena-3-penandaan-4m.jpg) |
| **Antena 3 — Percobaan** | [1 m](photos/antena-3-kalibrasi-1m.jpg) | [1,5 m](photos/antena-3-kalibrasi-1-5m.jpg) | [2 m](photos/antena-3-kalibrasi-2m.jpg) | [2,5 m](photos/antena-3-kalibrasi-2-5m.jpg) | [3 m](photos/antena-3-kalibrasi-3m.jpg) | [4 m](photos/antena-3-kalibrasi-4m.jpg) |

---

## 7. Ringkasan Parameter Model LDPL Terkalibrasi

Model Log-Distance Path Loss (LDPL) pada jarak referensi $d_0 = 1{,}00\text{ m}$:

$$\overline{\text{RSSI}}_i(d) = \text{RSSI}_{0,i} - 10 \cdot n_i \cdot \log_{10}\left(\frac{d}{d_0}\right)$$

Estimasi jarak radial inversi:

$$\hat{d}_i = d_0 \cdot 10^{\frac{\text{RSSI}_{0,i} - \overline{\text{RSSI}}_i}{10 \cdot n_i}}$$

### Tabel Rekapitulasi Parameter OLS:

| Antena Pembaca | Jarak Acuan $d_0$ | $\text{RSSI}_0$ Empiris | Eksponen $n$ | $R^2$ | MAE Radial | RMSE Radial | Karakteristik Lingkungan |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Antena 1 (Port 1)** | $1{,}00\text{ m}$ | **`-71,91 dBm`** | **`0,788`** | `0,8644` | `0,382 m` | `0,458 m` | Efek *waveguide* logam moderat, peluruhan stabil. |
| **Antena 2 (Port 2)** | $1{,}00\text{ m}$ | **`-77,71 dBm`** | **`0,219`** | `0,5562` | `0,772 m` | `1,006 m` | Interferensi konstruktif pantulan lantai di $2{,}50\text{ m}$. |
| **Antena 3 (Port 3)** | $1{,}00\text{ m}$ | **`-75,09 dBm`** | **`0,315`** | `0,1421` | `2,826 m` | `4,871 m` | Model A (6 titik bersih); pantulan konstruktif kuat pada $2{,}75\text{–}4{,}00\text{ m}$ *(zona dekat `1,0–2,5m`: $n=1{,}085, R^2=0{,}9442$)*. |
| *Baseline* Ruang Bebas | $1{,}00\text{ m}$ | `-71,54 s.d. -77,79` | `2,000` | — | `0,906–1,255 m` | `1,168–1,562 m` | Pembanding teoritis (under-predict akibat atenuasi non-bebas). |

---

## 8. Eksperimen Meja Kantor / Non-Workshop (`office-experiments/`)

Pengujian *ad-hoc* yang dilakukan di luar bengkel *Pre-Machining* (seperti uji jarak baca di area meja kantor) diarsipkan secara terpisah di [`office-experiments/README.md`](office-experiments/README.md) dan **dikecualikan secara ketat dari naskah Tugas Akhir (`NOT_FOR_THESIS`)** sehingga tidak tercampur dengan dataset maupun parameter kalibrasi *Pre-Machining*.
