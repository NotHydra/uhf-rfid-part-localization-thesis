# Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT Komatsu Remanufacturing Asia

> **Tugas Akhir (Proposal & Laporan Akhir) — Skema Proyek (ITK 2025)**
> **Program Studi Informatika, Jurusan Sains, Teknologi Pangan, dan Kemaritiman (JSTPK)**
> **Institut Teknologi Kalimantan (ITK)**

---

## Profil Penelitian

| Atribut | Detail |
| :--- | :--- |
| **Judul Tugas Akhir (ID)** | Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT Komatsu Remanufacturing Asia |
| **Thesis Title (EN)** | *Design and Construction of a UHF RFID-Based Heavy Equipment Part Localization System Using Trilateration and Log-Distance Path Loss Model in the PT Komatsu Remanufacturing Asia Pre-Machining Area* |
| **Penulis / NIM** | Rizky Irswanda Ramadhana / 11231089 |
| **Dosen Pembimbing Utama** | Boby Mugi Pratama, S.Si., M.Han. |
| **Dosen Pembimbing Pendamping** | Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D. |
| **Mitra Industri** | PT Komatsu Remanufacturing Asia (Balikpapan, Kalimantan Timur) |
| **Fokus Subsistem** | Estimasi Koordinat Spasial Dua Dimensi $(x, y)$ Berkelanjutan pada Area *Pre-Machining* ($13{,}00\text{ m} \times 7{,}00\text{ m}$) |

---

## Ringkasan Eksekutif

Repositori ini memuat naskah **Proposal dan Laporan Tugas Akhir**, pedoman akademik, pustaka referensi ilmiah *Gold Open Access*, serta perangkat verifikasi otomatis untuk perancangan dan pembangunan sistem lokalisasi komponen alat berat (*part*) berbasis **Ultra-High Frequency Radio Frequency Identification (UHF RFID)** di area *Pre-Machining* **PT Komatsu Remanufacturing Asia**.

Sistem mengintegrasikan **1 unit *fixed reader* Chainway URA4** (Android 13) dengan **3 unit antena direksional Ant-RC05** (5 dBi RHCP, kabel koaksial *low-loss* $5\text{ m}$) yang dipasang pada kolom baja struktural sudut barat laut membentuk segitiga sama sisi ($L = 3{,}40\text{ m}$). Alur komputasi spasial mencakup:
1. **Prapemrosesan Sinyal RSSI**: *Truncated Mean Filtering* dengan pemangkasan 20% ekor bawah dan 20% ekor atas ($\alpha = 0{,}20$) pada jendela waktu geser $\Delta t = 2\text{--}3\text{ s}$ (Tong *et al.*, 2018; Iannizzotto *et al.*, 2022).
2. **Pemodelan Propagasi & Inversi Jarak**: Model **Log-Distance Path Loss (LDPL)** terkalibrasi secara empiris ($\text{RSSI}_{0,i}, n_i$) dengan koreksi beda elevasi 3D ke bidang datar 2D (Pereira, 2025; Schyga *et al.*, 2022; Dahiya *et al.*, 2026).
3. **Trilaterasi Linear Least Squares (LLS) & Validasi Residual**: Penyelesaian sistem matriks terlinearisasi $\mathbf{A}\mathbf{p} = \mathbf{b}$ melalui persamaan normal $\hat{\mathbf{p}} = (\mathbf{A}^T\mathbf{A})^{-1}\mathbf{A}^T\mathbf{b}$ (Jo dan Kim, 2018) disertai uji fungsi biaya residual nonlinier $\sqrt{f(\hat{x},\hat{y})} \le \epsilon_{\max} = 2{,}5\text{ m}$ (Stefanoni *et al.*, 2025) dan mekanisme *fallback* ke `status tertahan` (`TERTAHAN`).

---

## Struktur Direktori & Navigasi Cepat

### 1. Naskah Tugas Akhir Modular ([`thesis/`](thesis/AGENTS.md))
- **Halaman Awal & Indeks (`thesis/manuscript/`)**:
  - [`PERNYATAAN_ORISINALITAS.md`](thesis/manuscript/PERNYATAAN_ORISINALITAS.md) | [`PERNYATAAN_PUBLIKASI.md`](thesis/manuscript/PERNYATAAN_PUBLIKASI.md) | [`LEMBAR_PENGESAHAN.md`](thesis/manuscript/LEMBAR_PENGESAHAN.md) | [`KATA_PENGANTAR.md`](thesis/manuscript/KATA_PENGANTAR.md) | [`ABSTRAK.md`](thesis/manuscript/ABSTRAK.md) | [`ABSTRACT.md`](thesis/manuscript/ABSTRACT.md)
  - [`DAFTAR_ISI.md`](thesis/manuscript/DAFTAR_ISI.md) | [`DAFTAR_GAMBAR.md`](thesis/manuscript/DAFTAR_GAMBAR.md) | [`DAFTAR_TABEL.md`](thesis/manuscript/DAFTAR_TABEL.md) | [`DAFTAR_NOTASI.md`](thesis/manuscript/DAFTAR_NOTASI.md)
- **Bab I — Pendahuluan ([`BAB_1.md`](thesis/manuscript/BAB_1.md))**:
  - [`1.1_Latar_Belakang.md`](thesis/manuscript/1.1_Latar_Belakang.md) | [`1.2_Rumusan_Masalah.md`](thesis/manuscript/1.2_Rumusan_Masalah.md) | [`1.3_Tujuan.md`](thesis/manuscript/1.3_Tujuan.md) | [`1.4_Batasan_Proyek.md`](thesis/manuscript/1.4_Batasan_Proyek.md) | [`1.5_Urgensi.md`](thesis/manuscript/1.5_Urgensi.md) | [`1.6_Relevansi_dengan_Industri_atau_Akademik.md`](thesis/manuscript/1.6_Relevansi_dengan_Industri_atau_Akademik.md) (`1.6.1`–`1.6.2`) | [`1.7_Kerangka_Penelitian.md`](thesis/manuscript/1.7_Kerangka_Penelitian.md) | [`1.8_Mitra.md`](thesis/manuscript/1.8_Mitra.md)
- **Bab II — Tinjauan Pustaka ([`BAB_2.md`](thesis/manuscript/BAB_2.md))**:
  - [`2.1_Penelitian_Terdahulu.md`](thesis/manuscript/2.1_Penelitian_Terdahulu.md) | [`2.2_Teknologi_UHF_RFID.md`](thesis/manuscript/2.2_Teknologi_UHF_RFID.md) (`2.2.1`–`2.2.4`) | [`2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md`](thesis/manuscript/2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md) (`2.3.1`–`2.3.2`) | [`2.4_Objek_dan_Lingkungan_Lokalisasi.md`](thesis/manuscript/2.4_Objek_dan_Lingkungan_Lokalisasi.md) (`2.4.1`–`2.4.2`) | [`2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md`](thesis/manuscript/2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md) (`2.5.1`–`2.5.5`) | [`2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`](thesis/manuscript/2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md) (`2.6.1`–`2.6.3`)
- **Bab III — Metodologi Penelitian ([`BAB_3.md`](thesis/manuscript/BAB_3.md))**:
  - [`3.1_Garis_Besar_Proyek.md`](thesis/manuscript/3.1_Garis_Besar_Proyek.md) | [`3.2_Diagram_Alir_atau_Flowchart.md`](thesis/manuscript/3.2_Diagram_Alir_atau_Flowchart.md) | [`3.3_Prosedur.md`](thesis/manuscript/3.3_Prosedur.md) (`3.3.1`–`3.3.3`) | [`3.4_Desain.md`](thesis/manuscript/3.4_Desain.md) (`3.4.1`–`3.4.5`) | [`3.5_Sumber_Daya.md`](thesis/manuscript/3.5_Sumber_Daya.md) (`3.5.1`–`3.5.3`)
- **Daftar Pustaka, Aset, Presentasi, Pengumpulan & Korespondensi**:
  - [`DAFTAR_PUSTAKA.md`](thesis/manuscript/DAFTAR_PUSTAKA.md) | `thesis/assets/` (`images/`, `diagrams/`) | `thesis/presentations/` | `thesis/submissions/` | `thesis/media/`
  - [`thesis/correspondence/DRAFT_EMAIL_PAK_AAN.md`](thesis/correspondence/DRAFT_EMAIL_PAK_AAN.md) | [`thesis/correspondence/DRAFT_EMAIL_PAK_BIMA.md`](thesis/correspondence/DRAFT_EMAIL_PAK_BIMA.md)

### 2. Pedoman Akademik, Pustaka & Panduan Teknis
- [`guide/AGENTS.md`](guide/AGENTS.md) — Pedoman resmi penulisan Tugas Akhir ITK 2025 ([`Template_Laporan_TA_2025_PROYEK_FIX.md`](guide/Template_Laporan_TA_2025_PROYEK_FIX.md))
- [`reference/AGENTS.md`](reference/AGENTS.md) & [`reference/citation/AGENTS.md`](reference/citation/AGENTS.md) — Direktori literatur ilmiah *Gold Open Access* dan lembar data perangkat keras
- **Panduan Perhitungan Teknis (`reference/guides/`)**:
  - [`reference/guides/KALIBRASI_PATH_LOSS_EXPONENT_LDPL.md`](reference/guides/KALIBRASI_PATH_LOSS_EXPONENT_LDPL.md) — Panduan kalibrasi empiris OLS parameter $\text{RSSI}_{0,i}$ dan eksponen *path loss* $n_i$
  - [`reference/guides/PRAKTIK_TRILATERASI_DAN_LLS.md`](reference/guides/PRAKTIK_TRILATERASI_DAN_LLS.md) — Panduan perhitungan *Truncated Mean Filtering*, inversi jarak LDPL, dan trilaterasi matriks LLS

### 3. Dokumentasi Pengujian Empiris Lapangan ([`field-documentation/`](field-documentation/AGENTS.md))
- [`field-documentation/README.md`](field-documentation/README.md) — Indeks rangkaian pengujian empiris lapangan UHF RFID Area *Pre-Machining* (`02-revised-v2` aktif, `01-baseline-v1` diagnostik, ringkasan bimbingan `briefings/`, dan `office-experiments/` karantina `NOT_FOR_THESIS`)
- [`field-documentation/campaigns/02-revised-v2/README.md`](field-documentation/campaigns/02-revised-v2/README.md) — Rangkaian pengujian aktif *Setup v2* (`Tahap 1` & `Tahap 2` kalibrasi 1D 3D-LDPL serta evaluasi grid 2D `U01–U09`)

### 4. Tata Kelola Kontrak DOX, Aturan & Verifikasi Otomatis ([`.agents/AGENTS.md`](.agents/AGENTS.md))
- **Kontrak Utama**: [`AGENTS.md`](AGENTS.md)
- **Aturan Penulisan Naskah Modular (`.agents/rules/`)**:
  - [`.agents/rules/manuscript-prose-and-terminology.md`](.agents/rules/manuscript-prose-and-terminology.md)
  - [`.agents/rules/manuscript-math-and-citations.md`](.agents/rules/manuscript-math-and-citations.md)
  - [`.agents/rules/manuscript-visuals-and-tables.md`](.agents/rules/manuscript-visuals-and-tables.md)
- **Keterampilan Operasional (`.agents/skills/`)**:
  - [`.agents/skills/manuscript-drafting-ops/SKILL.md`](.agents/skills/manuscript-drafting-ops/SKILL.md)
  - [`.agents/skills/citation-ops/SKILL.md`](.agents/skills/citation-ops/SKILL.md)

---

## Verifikasi Integritas Naskah

Jalankan skrip verifikasi otomatis berikut dari direktori akar repositori untuk memeriksa kepatuhan diksi akademik, struktur modular 19 subbab dan 28 sub-subbab, paritas sitasi-daftar pustaka 1:1, penomoran gambar, batas ukuran berkas `< 24.000` bita, dan kebersihan tautan Markdown:

```bash
python3 .agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py
python3 field-documentation/scripts/verify_field_docs.py
git diff --check
```
