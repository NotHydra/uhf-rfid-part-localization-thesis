# Laporan Pengujian *Black Box* Subsistem Lokalisasi *Pre-Machining* (`FR-01`–`FR-07`)

Dokumen ini merangkum pelaksanaan dan hasil verifikasi fungsional *black box testing* untuk menjawab **Rumusan Masalah 1** pada Tugas Akhir mengenai rancang bangun sistem lokalisasi *part* alat berat berbasis UHF RFID di Area *Pre-Machining* ($13{,}00\text{ m} \times 7{,}00\text{ m}$) **PT Komatsu Remanufacturing Asia**. Pengujian difokuskan secara ketat pada **7 kebutuhan fungsional inti (`FR-01`–`FR-07`)** sesuai [`3.3.1_Analisis_Kebutuhan_Sistem.md`](../manuscript/3.3.1_Analisis_Kebutuhan_Sistem.md) dan [`3.3.3_Prosedur_Pengujian_dan_Evaluasi_Sistem.md`](../manuscript/3.3.3_Prosedur_Pengujian_dan_Evaluasi_Sistem.md).

---

## 1. Lingkungan Eksekusi Terintegrasi & Ketentuan Uji

Seluruh skenario dieksekusi langsung secara *non-destructive* melalui [`scripts/run_black_box_tests.py`](scripts/run_black_box_tests.py) terhadap *service stack* aktif (`Docker Compose traceability-workspace`) dengan proses *backup* dan *restore* otomatis PostgreSQL (`pre_blackbox_traceability.dump`) sehingga kondisi *database* kembali identik sebelum dan sesudah pengujian (`469.077` baris awal = `469.077` baris akhir):

- ***Application Server* (Laravel 13 + Inertia Vue)**: `http://127.0.0.1:8000` (`traceability-workspace-app-1`)
- ***Spatial Inference Server* (Python FastAPI + NumPy)**: `http://127.0.0.1:8001` (`traceability-workspace-inference-server-1`), bundel aktif **`CALIB-PREMACHINING-V2-BEST-RAW-20261207`** (`LDPL_LLS`, $\epsilon_{\max} = 2{,}26\text{ m}$)
- ***Database* Relasional (PostgreSQL 18)**: `traceability-workspace-postgres-1` (`rfid_raw_observations`, `rfid_coordinates_current`, `rfid_coordinates_history`, `localization_configuration_versions`)
- **Verifikasi Antarmuka Web (*Headless Chromium / Playwright*)**: [`scripts/verify_ui_blackbox.mjs`](scripts/verify_ui_blackbox.mjs) pada resolusi `1600 × 1200+` (`deviceScaleFactor = 2`)

---

## 2. Matriks Skenario & Hasil Pengujian *Black Box* (`BB-01`–`BB-11`)

Eksekusi tanggal **19 Desember 2026 (`13:29:00–13:29:25 WITA`)** mencatat **11 dari 11 skenario lulus (`PASS`, tingkat kelulusan `100,0%`)** sebagaimana terekam pada [`results/black_box_test_results.csv`](results/black_box_test_results.csv) dan [`results/black_box_execution_log.json`](results/black_box_execution_log.json).

| ID Uji | Kode `FR` | Skenario Pengujian | Masukan Uji Utama | Keluaran yang Diharapkan | Keluaran Aktual Sistem | Status |
| :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| **`BB-01`** | `FR-01` | Akuisisi & Penyimpanan Imutabel Observasi 3 Antena URA4 | *Batch* `30` observasi (`10/port` pada *Port* 1, 2, 3 dari `CHAINWAY_URA4` `5c571638`, EPC uji `E280689400004035BB000001`) | Seluruh `30` baris tersimpan ke `rfid_raw_observations` mencakup *Port* `1, 2, 3` | `30` baris tersimpan di `rfid_raw_observations` untuk *Port* `[1, 2, 3]` | **`PASS`** |
| **`BB-02`** | `FR-02` | Agregasi *Sliding Window* & Penyaringan `TM20` ($\alpha = 0{,}20$) | (a) `10` bacaan/port dengan `4` lonjakan ekstrem (`-40..-105 dBm`); (b) `< 5` bacaan (`3` sampel) | (a) Pemangkasan `20%` ekor menghasilkan `-76,5 dBm`; (b) rataan *fallback* `-76,0 dBm` | `TM20 = [-76,5; -76,5; -76,5] dBm`; *fallback* `[-76,0; -76,0; -76,0] dBm` | **`PASS`** |
| **`BB-03`** | `FR-03` | Inferensi Jarak `3D-LDPL` & Trilaterasi `LLS_2D` via HTTP REST | Vektor RSSI `[-76,46; -77,03; -76,75] dBm` (`n=[10,10,10]`, profil `U05`) ke FastAPI & Laravel `InferContinuousCoordinatesAction` | `HTTP 200`, `is_valid=true`, `SUCCESS`, koordinat `(2,114; 4,066) m`, $\sqrt{f} \le 2{,}26\text{ m}$, DB `CURRENT` | `HTTP 200 SUCCESS`: `(2,114; 4,066) m`, $\sqrt{f} = 0{,}255\text{ m}$, DB `CURRENT` (`CALIB-PREMACHINING-V2-BEST-RAW-20261207`) | **`PASS`** |
| **`BB-04`** | `FR-04` | Penanganan Antena $< 3$ (`INSUFFICIENT_OBSERVATIONS`) | Permintaan inferensi `read_counts = [10, 10, 0]` (Antena 3 tidak membaca) | `is_valid=false`, `FAILED`, `INSUFFICIENT_OBSERVATIONS`, koordinat `null` | `is_valid=False`, `FAILED`, `INSUFFICIENT_OBSERVATIONS`, `coord=(None, None)` | **`PASS`** |
| **`BB-05`** | `FR-04` | Penolakan Anomali Residual $\sqrt{f} > 2{,}26\text{ m}$ | Vektor `[-73,19; -73,30; -73,10] dBm` (profil `U04`) pada *tag* berposisi `(2,114; 4,066) m` | `EXCEEDED_RESIDUAL_TOLERANCE`, posisi aktif ditahan di `(2,114; 4,066) m` status `STALE` (`TERTAHAN`) | `EXCEEDED_RESIDUAL_TOLERANCE` ($\sqrt{f} = 2{,}444\text{ m}$); DB status `STALE` pada `(2,114; 4,066) m` | **`PASS`** |
| **`BB-06`** | `FR-04` | Penolakan Luar Batas $[0{,}00, 13{,}00] \times [0{,}00, 7{,}00]\text{ m}$ Tanpa *Clamping* | Vektor `[-92,0; -92,0; -64,0] dBm` mendorong solusi mentah keluar area kerja | `OUT_OF_BOUNDS` (`is_valid=false`) tanpa memotong koordinat; posisi aktif tetap `(2,114; 4,066) m`, riwayat `OUT_OF_BOUNDS` tersimpan | FastAPI `OUT_OF_BOUNDS` `(175,36; 184,97) m`; posisi aktif tetap `(2,114; 4,066) m`; tercatat di riwayat | **`PASS`** |
| **`BB-07`** | `FR-04` | Validasi Skema Ketat (`HTTP 422`) & Deteksi Matriks Singular | Versi kalibrasi asing, atribut metadata `part_name`, & geometri 3 antena kolinear pada `LdplTrilaterationSolver` | `HTTP 422` untuk kalibrasi asing & metadata bisnis (`INV-LOC-003`); solver mengembalikan `SINGULAR_GEOMETRY` | `HTTP 422` (kalibrasi asing & metadata terlarang); solver mengembalikan `SINGULAR_GEOMETRY` | **`PASS`** |
| **`BB-08`** | `FR-05` | Siklus Status `TERKINI`, `TERTAHAN`, & *Fail-Closed* `BELUM_TERAMATI` | (a) *Tag* baru `BB000002` gagal gerbang (`<5` bacaan *Port* 3); (b) pemulihan `BB000001`; (c) *tag* melewati *timeout* | (a) *Tag* baru `NULL` (`BELUM_TERAMATI`, tanpa koordinat `(0,0)`); (b) pulih `CURRENT`; (c) kedaluwarsa `STALE` | `tag_baru_null=True`, `pemulihan=CURRENT`, `lewat_timeout=STALE` | **`PASS`** |
| **`BB-09`** | `FR-06` | Pencatatan Riwayat Jejak Spasial & Provenansi Kalibrasi | Inspeksi `rfid_coordinates_history` untuk `E280689400004035BB000001` | Riwayat kronologis merekam `CURRENT`, `FAILED`, `OUT_OF_BOUNDS` beserta `CALIB-PREMACHINING-V2-BEST-RAW-20261207` | `4` entri riwayat (`['CURRENT', 'FAILED', 'OUT_OF_BOUNDS', 'CURRENT']`), versi kalibrasi cocok 100% | **`PASS`** |
| **`BB-10`** | `FR-07` | Visualisasi Peta 2D, Pencarian/Filter Status, & Panel *Drawer* | Navigasi Playwright ke `/pre-machining/monitoring`, filter `BB000001`, buka panel *drawer* | Peta 2D & *sidebar* menampilkan pin terfilter; *drawer* memuat koordinat, RSSI antena, kalibrasi, & riwayat | Filter `BB000001`, *badge* `Terbaca Aktif`/`Posisi Ditahan`, *drawer*, kalibrasi, & riwayat tampil valid | **`PASS`** |
| **`BB-11`** | `FR-07` | Antarmuka Manajemen Konfigurasi Model Spasial (`v2`) & Notifikasi Validasi | Navigasi Playwright ke `/pre-machining/configuration` serta uji penolakan formulir `/create` (versi kalibrasi asing `UNKNOWN-VERSION-X`, 3 antena kolinear, & koordinat antena di luar batas) | Menampilkan status `ONLINE`, `LDPL_LLS`, interval `2500 ms`, `CALIB-PREMACHINING-V2-BEST-RAW-20261207`; formulir menolak seluruh masukan tidak valid dengan notifikasi *error* UI tanpa menerbitkan versi baru | `ONLINE=True`, `LDPL_LLS=True`, `interval_2500=True`, `bundle=True`, ketiga notifikasi *error* UI tampil valid, jumlah versi tetap | **`PASS`** |

---

## 3. Bukti *Screenshot* Verifikasi Antarmuka Web (`BB-10` & `BB-11`)

Empat tangkapan layar berikut memverifikasi fungsi visualisasi pemantauan peta 2D terfilter, rincian telemetri serta riwayat pada panel *drawer*, tampilan konfigurasi model spasial aktif versi `v2`, serta notifikasi *error* validasi formulir saat versi kalibrasi tidak tersedia di server inferensi secara langsung pada *browser* *headless Chromium*:

![Verifikasi Peta 2D dan Filter Pencarian Tag Uji BB000001](screenshots/bb10a_monitoring_peta_terkini_filter.png)

![Verifikasi Panel Drawer Detail Part dan Riwayat Koordinat BB000001](screenshots/bb10b_monitoring_drawer_riwayat.png)

![Verifikasi Halaman Konfigurasi Model Spasial v2](screenshots/bb11_konfigurasi_model_v2.png)

![Verifikasi Notifikasi Error Validasi Form Konfigurasi Versi Kalibrasi Asing](screenshots/bb11b_konfigurasi_validasi_error.png)

---

## 4. Perintah Reproduksi Uji *Black Box*

```bash
python3 <repo-root>/thesis/black-box-testing/scripts/run_black_box_tests.py
```

---

## 5. Tangkapan Antarmuka Tambahan untuk Bab IV (`11 Desember 2026`)

Dua tangkapan layar tambahan direkam langsung dari *service stack* aktif menggunakan *browser* Chromium *headless* pada 11 Desember 2026 pukul 20:08 WITA, dengan *viewport* `1600 × 1200` dan `deviceScaleFactor = 2`. *Browser* dijalankan mandiri melalui Playwright tanpa *port* *remote debugging* bersama, dan sesi masuk menggunakan akun administrator lokal yang tersedia pada lingkungan pengujian.

| Berkas | Halaman yang Direkam | Kegunaan dalam Bab IV |
| :--- | :--- | :--- |
| [`screenshots/ui_20261211_peta_premachining.png`](screenshots/ui_20261211_peta_premachining.png) | `/pre-machining/monitoring` (panel peta) | Membuktikan realisasi visualisasi denah $13{,}00\text{ m} \times 7{,}00\text{ m}$, segitiga antena, berkas radiasi $80^\circ$ HPBW, legenda status, dan pin posisi |
| [`screenshots/ui_20261211_monitoring_status.png`](screenshots/ui_20261211_monitoring_status.png) | `/pre-machining/monitoring` (halaman penuh) | Membuktikan kartu ketersediaan koordinat, *badge* `TERTAHAN`, selang waktu pembacaan terakhir, dan jumlah antena aktif per *part* |

Kedua tangkapan layar menggunakan data telemetri historis tanggal 7 Desember 2026, sehingga seluruh *tag* tampil berstatus `TERTAHAN` akibat aturan kedaluwarsa $30$ detik. Tampilan tersebut merupakan perilaku sistem yang dirancang dan bukan kegagalan inferensi.

---
Kembali ke: [Kontrak DOX Pengujian Black Box](AGENTS.md) | [Kontrak DOX Utama Tugas Akhir](../AGENTS.md)
