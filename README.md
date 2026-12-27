# Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT Komatsu Remanufacturing Asia

> **Tugas Akhir (Proposal & Laporan Akhir) — Skema Proyek (ITK 2025)**
> **Program Studi Informatika, Jurusan Teknik Elektro, Informatika, dan Bisnis (JTEIB)**
> **Fakultas Sains dan Teknologi Informasi (FSTI), Institut Teknologi Kalimantan (ITK)**

---

## Profil Penelitian

| Atribut | Detail |
| :--- | :--- |
| **Judul Tugas Akhir (ID)** | Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT Komatsu Remanufacturing Asia |
| **Thesis Title (EN)** | *Design and Construction of a UHF RFID-Based Heavy Equipment Part Localization System Using Trilateration and Log-Distance Path Loss Model in the PT Komatsu Remanufacturing Asia Pre-Machining Area* |
| **Penulis / NIM** | Rizky Irswanda Ramadhana / 11231089 |
| **Dosen Pembimbing Utama** | Boby Mugi Pratama, S.Si., M.Han. |
| **Dosen Pembimbing Pendamping** | Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D. |
| **Dosen Penguji** | Aninditya Anggari Nuryono, S.T., M.Eng. (Penguji I) & Bima Prihasto, S.Si., M.Si., Ph.D. (Penguji II) |
| **Mitra Industri** | PT Komatsu Remanufacturing Asia (Balikpapan, Kalimantan Timur) |
| **Fokus Subsistem** | Estimasi Koordinat Spasial Dua Dimensi $(x, y)$ Berkelanjutan pada Area *Pre-Machining* ($13{,}00\text{ m} \times 7{,}00\text{ m}$) |

---

## Akses Cepat Dokumen & Artefak Utama

- **Laporan Akhir PDF Final (`133` halaman, siap baca/unduh)**: [`thesis/submissions/final-report/2026-12-27-19-50-08/`](thesis/submissions/final-report/2026-12-27-19-50-08/) (`Draft Laporan TA_Rizky Irswanda Ramadhana_11231089.pdf`)
- **Naskah Modular Markdown (Bab I–V, Daftar Pustaka, & Lampiran)**: [`thesis/manuscript/DAFTAR_ISI.md`](thesis/manuscript/DAFTAR_ISI.md)
- **Paket Data, Analisis, & Grafik Empiris Lapangan (Sumber Tunggal Bab IV)**: [`field-documentation/thesis/README.md`](field-documentation/thesis/README.md)
- **Verifikasi Pengujian Fungsional *Black-Box* (`BB-01`–`BB-23`, `100% PASS`)**: [`thesis/black-box-testing/README.md`](thesis/black-box-testing/README.md)
- **Materi Presentasi Sidang Akhir**: [`thesis/presentations/sidang-akhir/README.md`](thesis/presentations/sidang-akhir/README.md)
- **Pustaka Referensi Ilmiah *Gold Open Access***: [`reference/citation/AGENTS.md`](reference/citation/AGENTS.md)

---

## Ringkasan Eksekutif & Hasil Empiris Utama

Repositori ini memuat naskah **Proposal dan Laporan Tugas Akhir**, dokumentasi pengujian fungsional *black-box*, dataset beserta skrip analisis pengujian empiris lapangan, pedoman akademik, serta pustaka referensi ilmiah *Gold Open Access* untuk perancangan dan pembangunan sistem lokalisasi komponen alat berat (*part*) berbasis **Ultra-High Frequency Radio Frequency Identification (UHF RFID)** di area *Pre-Machining* **PT Komatsu Remanufacturing Asia**.

Sistem mengintegrasikan **1 unit *fixed reader* Chainway URA4** (Android 13, ditempatkan di lantai bawah Antena 2) dengan **3 unit antena direksional Ant-RC05** (5 dBi RHCP; kabel koaksial *low-loss* $5{,}00\text{ m}$ pada *Port* 1 dan 3 serta $3{,}00\text{ m}$ pada *Port* 2) yang dipasang pada tripod portabel tergeser masuk $\ge 0{,}50\text{ m}$ di kuadran barat laut membentuk segitiga siku-siku sama kaki ($L = 3{,}00\text{ m}$, $z_{\text{ant}} = 1{,}45\text{ m}$, *downtilt* $30^\circ$). Alur komputasi spasial mencakup:
1. **Prapemrosesan Sinyal RSSI**: *Truncated Mean Filtering* dengan pemangkasan 20% ekor bawah dan 20% ekor atas ($\alpha = 0{,}20$, $M_{\min} = 5$, dengan *fallback* rata-rata langsung untuk $1 \le q < 5$) pada *sliding window* $\Delta t = 2\text{--}3\text{ s}$ (aktif $2{,}5\text{ s}$; Tong dkk., 2018; Iannizzotto dkk., 2022).
2. **Pemodelan Propagasi & Inversi Jarak**: Model **3D Log-Distance Path Loss (3D-LDPL)** terkalibrasi secara empiris ($\text{RSSI}_{0,i}, n_i$) dengan koreksi beda elevasi 3D ke bidang datar 2D dibandingkan terhadap model teoretis Friis *backscatter* dua arah ($1/d^4$) (Pereira, 2025; Khan dkk., 2024; Tran dan Ryoo, 2025).
3. **Trilaterasi Linear Least Squares (LLS) & Validasi Residual**: Penyelesaian sistem matriks terlinearisasi $\mathbf{A}_{2,2}\mathbf{X} = \mathbf{B}_{2,1}$ secara tertutup (Jo dan Kim, 2018) disertai uji fungsi biaya residual nonlinier $\sqrt{f(\hat{x},\hat{y})} \le \epsilon_{\max} = 2{,}26\text{ m}$ berbasis distribusi $\chi^2$ ($\text{df} = 1, \alpha = 0{,}001$; Stefanoni dkk., 2025; Olawoye dan Gross, 2026), validasi batas fisik $[0{,}00, 13{,}00]\text{ m} \times [0{,}00, 7{,}00]\text{ m}$, dan mekanisme *fail-closed* ke status tertahan (`TERTAHAN`).

### Ringkasan Evaluasi Lokalisasi 2D Grid $3 \times 3$ (`U01`–`U09`, `LLS_2D`, Inferensi `TM20`)

| Model Propagasi | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `TERKINI` (`2,5 s`) | `Anomali` (`2,5 s`) | `Luar Batas` (`2,5 s`) | Presisi $s_{xy}$ (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Friis *Backscatter* 2-Arah ($1/d^4$)** | `1,686` | `1,770` | `2,800` | `0,2%` | `84,3%` | `0%` | `-` |
| **Kalibrasi Penuh (Seluruh Titik)** | `8,680` | `12,679` | `24,496` | `25,2%` | `23%` | `36,3%` | `0,318` |
| **Kalibrasi Terbaik (4 Titik)** *(Model Final)* | **`1,397`** | **`1,455`** | **`2,087`** | **`60,2%`** | **`24,3%`** | **`0%`** | **`0,147`** |

---

## Struktur Direktori & Navigasi Cepat

### 1. Naskah Tugas Akhir Modular ([`thesis/`](thesis/AGENTS.md))
- **Halaman Awal & Indeks (`thesis/manuscript/`)**:
  - [`PERNYATAAN_ORISINALITAS.md`](thesis/manuscript/PERNYATAAN_ORISINALITAS.md) | [`PERNYATAAN_PUBLIKASI.md`](thesis/manuscript/PERNYATAAN_PUBLIKASI.md) | [`LEMBAR_PENGESAHAN.md`](thesis/manuscript/LEMBAR_PENGESAHAN.md) | [`KATA_PENGANTAR.md`](thesis/manuscript/KATA_PENGANTAR.md) | [`ABSTRAK.md`](thesis/manuscript/ABSTRAK.md) | [`ABSTRACT.md`](thesis/manuscript/ABSTRACT.md)
  - [`DAFTAR_ISI.md`](thesis/manuscript/DAFTAR_ISI.md) | [`DAFTAR_GAMBAR.md`](thesis/manuscript/DAFTAR_GAMBAR.md) | [`DAFTAR_TABEL.md`](thesis/manuscript/DAFTAR_TABEL.md) | [`DAFTAR_NOTASI.md`](thesis/manuscript/DAFTAR_NOTASI.md)
- **Bab I — Pendahuluan ([`BAB_1.md`](thesis/manuscript/BAB_1.md))**:
  - [`1.1_Latar_Belakang.md`](thesis/manuscript/1.1_Latar_Belakang.md) | [`1.2_Rumusan_Masalah.md`](thesis/manuscript/1.2_Rumusan_Masalah.md) | [`1.3_Tujuan.md`](thesis/manuscript/1.3_Tujuan.md) | [`1.4_Batasan_Proyek.md`](thesis/manuscript/1.4_Batasan_Proyek.md) | [`1.5_Urgensi.md`](thesis/manuscript/1.5_Urgensi.md) | [`1.6_Relevansi_dengan_Industri_atau_Akademik.md`](thesis/manuscript/1.6_Relevansi_dengan_Industri_atau_Akademik.md) (`1.6.1`–`1.6.2`) | [`1.7_Kerangka_Penelitian.md`](thesis/manuscript/1.7_Kerangka_Penelitian.md) | [`1.8_Mitra.md`](thesis/manuscript/1.8_Mitra.md)
- **Bab II — Tinjauan Pustaka ([`BAB_2.md`](thesis/manuscript/BAB_2.md))**:
  - [`2.1_Penelitian_Terdahulu.md`](thesis/manuscript/2.1_Penelitian_Terdahulu.md) | [`2.2_Teknologi_UHF_RFID.md`](thesis/manuscript/2.2_Teknologi_UHF_RFID.md) (`2.2.1`–`2.2.5`) | [`2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md`](thesis/manuscript/2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md) (`2.3.1`) | [`2.4_Objek_dan_Lingkungan_Lokalisasi.md`](thesis/manuscript/2.4_Objek_dan_Lingkungan_Lokalisasi.md) (`2.4.1`–`2.4.2`) | [`2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md`](thesis/manuscript/2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md) (`2.5.1`–`2.5.6`) | [`2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`](thesis/manuscript/2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md) (`2.6.1`–`2.6.3`)
- **Bab III — Rancangan Proyek ([`BAB_3.md`](thesis/manuscript/BAB_3.md))**:
  - [`3.1_Garis_Besar_Proyek.md`](thesis/manuscript/3.1_Garis_Besar_Proyek.md) | [`3.2_Diagram_Alir_atau_Flowchart.md`](thesis/manuscript/3.2_Diagram_Alir_atau_Flowchart.md) | [`3.3_Prosedur.md`](thesis/manuscript/3.3_Prosedur.md) (`3.3.1`–`3.3.3`) | [`3.4_Desain.md`](thesis/manuscript/3.4_Desain.md) (`3.4.1`–`3.4.5`) | [`3.5_Sumber_Daya.md`](thesis/manuscript/3.5_Sumber_Daya.md) (`3.5.1`–`3.5.3`)
- **Bab IV — Hasil Proyek ([`BAB_4.md`](thesis/manuscript/BAB_4.md))**:
  - [`4.1_Implementasi_dan_Verifikasi_Fungsional_Sistem.md`](thesis/manuscript/4.1_Implementasi_dan_Verifikasi_Fungsional_Sistem.md) (`4.1.1`–`4.1.3`) | [`4.2_Hasil_Kalibrasi_dan_Evaluasi_Model_3D_LDPL.md`](thesis/manuscript/4.2_Hasil_Kalibrasi_dan_Evaluasi_Model_3D_LDPL.md) (`4.2.1`–`4.2.5`) | [`4.3_Hasil_Evaluasi_Akurasi_dan_Presisi_Lokalisasi_2D.md`](thesis/manuscript/4.3_Hasil_Evaluasi_Akurasi_dan_Presisi_Lokalisasi_2D.md) (`4.3.1`–`4.3.4`) | [`4.4_Penetapan_Model_Final_dan_Verifikasi_Integrasi.md`](thesis/manuscript/4.4_Penetapan_Model_Final_dan_Verifikasi_Integrasi.md) (`4.4.1`–`4.4.3`) | [`4.5_Pembahasan_Hasil_Proyek.md`](thesis/manuscript/4.5_Pembahasan_Hasil_Proyek.md) (`4.5.1`–`4.5.4`)
- **Bab V — Penutup ([`BAB_5.md`](thesis/manuscript/BAB_5.md))**:
  - [`5.1_Kesimpulan.md`](thesis/manuscript/5.1_Kesimpulan.md) | [`5.2_Rekomendasi.md`](thesis/manuscript/5.2_Rekomendasi.md)
- **Daftar Pustaka, Lampiran, Pengujian Fungsional, Aset, Presentasi, & Pengumpulan**:
  - [`DAFTAR_PUSTAKA.md`](thesis/manuscript/DAFTAR_PUSTAKA.md) | [`LAMPIRAN.md`](thesis/manuscript/LAMPIRAN.md) | [`RIWAYAT_PENULIS.md`](thesis/manuscript/RIWAYAT_PENULIS.md) | [`thesis/black-box-testing/README.md`](thesis/black-box-testing/README.md) (`BB-01`–`BB-23`, `100% PASS`)
  - `thesis/assets/` (`images/`, `diagrams/`) | `thesis/presentations/` | `thesis/submissions/` | `thesis/media/` | [`thesis/sidang-akhir/AGENTS.md`](thesis/sidang-akhir/AGENTS.md)

### 2. Pedoman Akademik, Pustaka & Panduan Teknis
- [`guide/AGENTS.md`](guide/AGENTS.md) — Pedoman resmi penulisan Tugas Akhir ITK 2025 ([`Template_Laporan_TA_2025_PROYEK_FIX.md`](guide/Template_Laporan_TA_2025_PROYEK_FIX.md))
- [`reference/AGENTS.md`](reference/AGENTS.md) & [`reference/citation/AGENTS.md`](reference/citation/AGENTS.md) — Direktori literatur ilmiah *Gold Open Access* dan lembar data perangkat keras
- **Panduan Perhitungan Teknis (`reference/guides/`)**:
  - [`reference/guides/KALIBRASI_PATH_LOSS_EXPONENT_LDPL.md`](reference/guides/KALIBRASI_PATH_LOSS_EXPONENT_LDPL.md) — Panduan kalibrasi empiris OLS parameter $\text{RSSI}_{0,i}$ dan eksponen *path loss* $n_i$
  - [`reference/guides/PRAKTIK_TRILATERASI_DAN_LLS.md`](reference/guides/PRAKTIK_TRILATERASI_DAN_LLS.md) — Panduan perhitungan *Truncated Mean Filtering*, inversi jarak LDPL, dan trilaterasi matriks LLS

### 3. Dokumentasi Pengujian Empiris Lapangan ([`field-documentation/`](field-documentation/AGENTS.md))
- [`field-documentation/thesis/README.md`](field-documentation/thesis/README.md) — **Sumber tunggal resmi data empiris TA (Bab IV & Lampiran)**: `5` CSV teraudit, `6` laporan modular (`00..05`), `38` grafik PNG (`20` utama + `18` modular), `12` *screenshot* UI sistem terverifikasi, dan skrip reproduksi `generate_thesis_package.py`
- [`field-documentation/README.md`](field-documentation/README.md) — Indeks rangkaian pengujian empiris lapangan (`campaigns/02-revised-v2`, `campaigns/01-baseline-v1`, dan `optimization-experiments/`)

### 4. Tata Kelola Kontrak DOX, Aturan & Verifikasi Otomatis ([`.agents/AGENTS.md`](.agents/AGENTS.md))
- **Kontrak Utama**: [`AGENTS.md`](AGENTS.md)
- **Aturan Penulisan Naskah & Kompilasi (`.agents/rules/`)**:
  - [`.agents/rules/manuscript-prose-and-terminology.md`](.agents/rules/manuscript-prose-and-terminology.md)
  - [`.agents/rules/manuscript-math-and-citations.md`](.agents/rules/manuscript-math-and-citations.md)
  - [`.agents/rules/manuscript-visuals-and-tables.md`](.agents/rules/manuscript-visuals-and-tables.md)
  - [`.agents/rules/thesis-field-evidence-scope.md`](.agents/rules/thesis-field-evidence-scope.md)
  - [`.agents/rules/submission-build-standards.md`](.agents/rules/submission-build-standards.md)
- **Keterampilan Operasional (`.agents/skills/`)**:
  - [`.agents/skills/manuscript-drafting-ops/SKILL.md`](.agents/skills/manuscript-drafting-ops/SKILL.md)
  - [`.agents/skills/thesis-submission-build/SKILL.md`](.agents/skills/thesis-submission-build/SKILL.md)
  - [`.agents/skills/citation-ops/SKILL.md`](.agents/skills/citation-ops/SKILL.md)

---

## Verifikasi Integritas Naskah & Paket Data

Jalankan skrip verifikasi otomatis berikut dari direktori akar repositori untuk memeriksa kepatuhan diksi akademik, struktur modular Bab I–V dan Lampiran, paritas sitasi-daftar pustaka 1:1, penomoran gambar dan tabel, paritas hash aset `Gambar 4.x`, paritas CSV/laporan empiris, batas ukuran berkas `< 24.000` bita, dan kebersihan tautan Markdown:

```bash
python3 .agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py
python3 field-documentation/scripts/verify_field_docs.py
python3 -B field-documentation/thesis/scripts/generate_thesis_package.py --verify-stats --audit-reports
git diff --check
```
