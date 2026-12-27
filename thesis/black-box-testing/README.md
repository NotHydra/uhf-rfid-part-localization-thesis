# Laporan Pengujian *Black Box* Subsistem Lokalisasi *Pre-Machining* (`FR-01`–`FR-07`)

Dokumen ini merangkum pelaksanaan dan hasil verifikasi fungsional *black box testing* untuk menjawab **Rumusan Masalah 1** pada Tugas Akhir mengenai rancang bangun sistem lokalisasi *part* alat berat berbasis UHF RFID di Area *Pre-Machining* ($13{,}00\text{ m} \times 7{,}00\text{ m}$) **PT Komatsu Remanufacturing Asia**. Pengujian difokuskan secara ketat pada **7 kebutuhan fungsional inti (`FR-01`–`FR-07`)** sesuai [`3.3.1_Analisis_Kebutuhan_Sistem.md`](../manuscript/3.3.1_Analisis_Kebutuhan_Sistem.md) dan [`3.3.3_Prosedur_Pengujian_dan_Evaluasi_Sistem.md`](../manuscript/3.3.3_Prosedur_Pengujian_dan_Evaluasi_Sistem.md).

---

## 1. Lingkungan Eksekusi Terintegrasi & Ketentuan Uji

Seluruh skenario dieksekusi langsung secara *non-destructive* melalui [`scripts/run_black_box_tests.py`](scripts/run_black_box_tests.py) terhadap *service stack* aktif (`Docker Compose traceability-workspace`) dengan proses *backup* dan *restore* otomatis PostgreSQL (`pre_blackbox_traceability.dump`) sehingga kondisi *database* kembali identik sebelum dan sesudah pengujian (`469.077` baris awal = `469.077` baris akhir):

- ***Application Server* (Laravel 13 + Inertia Vue)**: `http://127.0.0.1:8000` (`traceability-workspace-app-1`)
- ***Spatial Inference Server* (Python FastAPI + NumPy)**: `traceability-workspace-inference-server-1` (*port* internal `8000`, default *host* `8001` atau *override* `INFERENCE_PORT`), bundel aktif **`CALIB-PREMACHINING-V2-BEST-RAW-20261207`** (`LDPL_LLS`, $\epsilon_{\max} = 2{,}26\text{ m}$)
- ***Database* Relasional (PostgreSQL 18)**: `traceability-workspace-postgres-1` (`rfid_raw_observations`, `rfid_coordinates_current`, `rfid_coordinates_history`, `localization_configuration_versions`)
- **Verifikasi Antarmuka Web (*Headless Chromium / Playwright*)**: [`scripts/verify_ui_blackbox.mjs`](scripts/verify_ui_blackbox.mjs) pada resolusi `1440–1600 × 1180–1360` (`deviceScaleFactor = 2`), dikomposisikan oleh [`scripts/compose_validation_multipanel.py`](scripts/compose_validation_multipanel.py)

---

## 2. Matriks Skenario & Hasil Pengujian *Black Box* (`BB-01`–`BB-23`)

Eksekusi tanggal **23 Desember 2026 (`06:34:43–06:35:07 WITA`)** mencatat **23 dari 23 skenario atomik lulus (`PASS`, tingkat kelulusan `100%`)** sebagaimana terekam pada [`results/black_box_test_results.csv`](results/black_box_test_results.csv) dan [`results/black_box_execution_log.json`](results/black_box_execution_log.json).

| ID Uji | Kode `FR` | Skenario Pengujian | Keluaran Aktual Terverifikasi | Status |
| :---: | :---: | :--- | :--- | :---: |
| **`BB-01`** | `FR-01` | Akuisisi & Penyimpanan Imutabel Observasi 3 Antena URA4 | `30` baris tersimpan di `rfid_raw_observations` untuk *Port* `[1, 2, 3]` | **`PASS`** |
| **`BB-02`** | `FR-02` | Agregasi *Sliding Window* & Penyaringan `TM20` ($N \ge 5$) | `TM20 = [-76,5; -76,5; -76,5] dBm` (`n=[10, 10, 10]`, 4 lonjakan terbuang) | **`PASS`** |
| **`BB-03`** | `FR-02` | Mekanisme *Fallback* Rata-rata Langsung ($N < 5$) | *Fallback* `[-76,0; -76,0; -76,0] dBm` (`n=[3, 3, 3]`) | **`PASS`** |
| **`BB-04`** | `FR-03` | Inferensi Jarak `3D-LDPL` & Trilaterasi `LLS_2D` via HTTP REST | `HTTP 200 SUCCESS`: `(2,114; 4,066) m`, $\sqrt{f} = 0{,}255\text{ m}$, DB `CURRENT` | **`PASS`** |
| **`BB-05`** | `FR-04` | Penolakan Antena $< 3$ (`INSUFFICIENT_OBSERVATIONS`) | `is_valid=False`, `FAILED`, `INSUFFICIENT_OBSERVATIONS`, `coord=(None, None)` | **`PASS`** |
| **`BB-06`** | `FR-04` | Penolakan Residual Geometris $> 2{,}26\text{ m}$ | `EXCEEDED_RESIDUAL_TOLERANCE` ($\sqrt{f} = 2{,}444\text{ m}$); DB `STALE` pada `(2,114; 4,066) m` | **`PASS`** |
| **`BB-07`** | `FR-04` | Penolakan Luar Batas Area Tanpa *Clamping* (`OUT_OF_BOUNDS`) | FastAPI `OUT_OF_BOUNDS` `(175,36; 184,97) m`; posisi aktif tetap `(2,114; 4,066) m` | **`PASS`** |
| **`BB-08`** | `FR-04` | Penolakan API terhadap Versi Kalibrasi Asing (`HTTP 422`) | `HTTP 422` pada `calibration_version='UNKNOWN-VERSION-X'` | **`PASS`** |
| **`BB-09`** | `FR-04` | Validasi Independensi Fitur API (`HTTP 422`) | `HTTP 422` pada penyusupan atribut bisnis `part_name='Heavy Cylinder'` | **`PASS`** |
| **`BB-10`** | `FR-04` | Deteksi Matriks Geometri Kolinear (`SINGULAR_GEOMETRY`) | *Solver* mengembalikan `is_valid=False`, `reason=SINGULAR_GEOMETRY` | **`PASS`** |
| **`BB-11`** | `FR-05` | Penetapan *Fail-Closed* `BELUM_TERAMATI` bagi *Tag* Baru | `tag_baru_null=True` (`NULL`, tanpa koordinat awal `(0,0)`) | **`PASS`** |
| **`BB-12`** | `FR-05` | Pemulihan Status `TERTAHAN` $\to$ `TERKINI` | `recovered_status=CURRENT`, koordinat `(2,114; 4,066) m` | **`PASS`** |
| **`BB-13`** | `FR-05` | Transisi Kedaluwarsa $> 30\text{ s}$ $\to$ `TERTAHAN` | `status=STALE`, `timeout_cfg=30 s`, koordinat terakhir dipertahankan | **`PASS`** |
| **`BB-14`** | `FR-06` | Pencatatan Riwayat Jejak Spasial & Provenansi Kalibrasi | `4` entri riwayat (`CURRENT`, `FAILED`, `OUT_OF_BOUNDS`, `CURRENT`) dengan bundel aktif | **`PASS`** |
| **`BB-15`** | `FR-07` | Visualisasi Peta 2D, Filter Status, & Panel *Drawer* Detail | Pin terfilter, *badge* status, *drawer*, versi kalibrasi, & riwayat tampil valid | **`PASS`** |
| **`BB-16`** | `FR-07` | Antarmuka Pengelolaan Konfigurasi Model Spasial Aktif (`v2`) | `ONLINE=True`, `LDPL_LLS=True`, `interval_2500=True`, `bundle=True` | **`PASS`** |
| **`BB-17`** | `FR-07` | Validasi *Form* UI: Versi Kalibrasi JSON Tidak Terdaftar | *Error* merah `active_model_version` (`UNKNOWN-VERSION-X`), versi tidak bertambah | **`PASS`** |
| **`BB-18`** | `FR-07` | Validasi *Form* UI: Geometri 3 Antena Kolinear | *Error* merah kolinearitas pada geometri antena, versi tidak bertambah | **`PASS`** |
| **`BB-19`** | `FR-07` | Validasi *Form* UI: Koordinat Antena di Luar Batas Area | *Error* merah di luar batas `[0, 13] x [0, 7]` (`x_1=15 m`), versi tidak bertambah | **`PASS`** |
| **`BB-20`** | `FR-07` | Validasi *Form* UI: Posisi Koordinat `(X, Y)` Antena Duplikat | *Error* merah posisi koordinat harus saling berbeda, versi tidak bertambah | **`PASS`** |
| **`BB-21`** | `FR-07` | Validasi *Form* UI: Nomor *Port* Antena Duplikat | *Error* merah `Nomor port antena tidak boleh duplikat.`, versi tidak bertambah | **`PASS`** |
| **`BB-22`** | `FR-07` | Validasi *Form* UI: Interval Pembaruan di Luar `500–60000 ms` | *Error* merah `Interval pembaruan minimal adalah 500 ms.` (`300 ms`), versi tidak bertambah | **`PASS`** |
| **`BB-23`** | `FR-07` | Validasi *Form* UI: Dimensi *Bounding Box* di Luar `1,0–100,0 m` | *Error* merah `Lebar area kerja X minimal adalah 1,0 m.` (`X=0,5 m`), versi tidak bertambah | **`PASS`** |

---

## 3. Bukti *Screenshot* Verifikasi Antarmuka Web (`BB-15`–`BB-23`)

Komposit `2×2` (`bb_validasi_form_multipanel.png`, disalin identik ke `Gambar 4.4`) merangkum 4 kategori utama validasi *form* UI (`(a) BB-17`, `(b) BB-22`, `(c) BB-18`, `(d) BB-19`), sedangkan seluruh *screenshot* penuh per skenario tersimpan di direktori `screenshots/`:

- **Pemantauan & Konfigurasi (*Happy Path*)**: [`bb15a_monitoring_peta_terkini_filter.png`](screenshots/bb15a_monitoring_peta_terkini_filter.png) (`Gambar 4.3`), [`bb15b_monitoring_drawer_riwayat.png`](screenshots/bb15b_monitoring_drawer_riwayat.png), [`bb16_konfigurasi_model_v2.png`](screenshots/bb16_konfigurasi_model_v2.png)
- **Validasi *Form* Konfigurasi (*Bad Path*, `BB-17`–`BB-23`)**: [`bb_validasi_form_multipanel.png`](screenshots/bb_validasi_form_multipanel.png) (`Gambar 4.4`), [`bb17_validasi_kalibrasi_asing.png`](screenshots/bb17_validasi_kalibrasi_asing.png), [`bb18_validasi_kolinear.png`](screenshots/bb18_validasi_kolinear.png), [`bb19_validasi_antena_oob.png`](screenshots/bb19_validasi_antena_oob.png), [`bb20_validasi_posisi_duplikat.png`](screenshots/bb20_validasi_posisi_duplikat.png), [`bb21_validasi_port_duplikat.png`](screenshots/bb21_validasi_port_duplikat.png), [`bb22_validasi_interval_batas.png`](screenshots/bb22_validasi_interval_batas.png), [`bb23_validasi_bounding_box.png`](screenshots/bb23_validasi_bounding_box.png)

![Verifikasi Peta 2D dan Filter Pencarian Tag Uji BB000001](screenshots/bb15a_monitoring_peta_terkini_filter.png)

![Verifikasi Komposit 2x2 Notifikasi Error Validasi Form Konfigurasi](screenshots/bb_validasi_form_multipanel.png)

---

## 4. Perintah Reproduksi Uji *Black Box*

```bash
python3 <home>/Downloads/uhf-rfid-part-localization-thesis/thesis/black-box-testing/scripts/run_black_box_tests.py
```

---

## 5. Tangkapan Antarmuka Tambahan untuk Bab IV (`11 Desember 2026`)

Dua *screenshot* tambahan direkam langsung dari *service stack* aktif menggunakan *browser* Chromium *headless* pada 11 Desember 2026 pukul 20:08 WITA (`viewport` `1600 × 1200`, `deviceScaleFactor = 2`):

| Berkas | Halaman yang Direkam | Kegunaan dalam Bab IV |
| :--- | :--- | :--- |
| [`screenshots/ui_20261211_peta_premachining.png`](screenshots/ui_20261211_peta_premachining.png) | `/pre-machining/monitoring` (panel peta) | Membuktikan realisasi visualisasi denah $13{,}00\text{ m} \times 7{,}00\text{ m}$, segitiga antena, berkas radiasi $80^\circ$ HPBW, legenda status, dan pin posisi (`Gambar 4.2`) |
| [`screenshots/ui_20261211_monitoring_status.png`](screenshots/ui_20261211_monitoring_status.png) | `/pre-machining/monitoring` (halaman penuh) | Membuktikan kartu ketersediaan koordinat, *badge* `TERTAHAN`, selang waktu pembacaan terakhir, dan jumlah antena aktif per *part* (`Gambar 4.20`) |

---
Kembali ke: [Kontrak DOX Pengujian Black Box](AGENTS.md) | [Kontrak DOX Utama Tugas Akhir](../AGENTS.md)
