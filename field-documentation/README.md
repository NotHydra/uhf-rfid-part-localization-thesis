# Dokumentasi Pengujian & Kalibrasi Empiris Lapangan UHF RFID
### Area Pre-Machining PT Komatsu Remanufacturing Asia ($13{,}00\text{ m} \times 7{,}00\text{ m}$)

Direktori ini menyimpan seluruh bukti empiris lapangan **Profile A (Undergraduate Thesis / TA Scope)** untuk lokalisasi koordinat kontinu 2D $(x,y)$ berbasis **LDPL + LLS Trilaterasi** dan *Truncated Mean Filtering* ($\alpha = 0{,}20$, $M_{\min} = 5$) di bengkel *Pre-Machining* PT Komatsu Remanufacturing Asia.

Untuk mencegah pencampuran data antar-konfigurasi perangkat keras, seluruh artefak dikelompokkan dalam **bundel pengujian mandiri** (`campaigns/`), terpisah dari ringkasan bimbingan (`briefings/`) dan uji meja kantor (`office-experiments/`).

---

## 1. Status Pengujian & Navigasi Cepat

| Rangkaian Pengujian / Domain | Status | Rentang Waktu | Ringkasan Cakupan & Kelayakan Skripsi | Titik Masuk |
| :--- | :---: | :---: | :--- | :--- |
| **`02-revised-v2`** | **AKTIF (`Tahap 1 LULUS`, `Tahap 2A & 2B TERARSIP`)** | `2 Des 2026 – sekarang` | Setup revisi tervalidasi (`L = 3,000 m`, `z_ant = 1,45 m`, *downtilt* `30°`, `Mode 8 / Miller-8 / S0`; Hari-1 `4 Des`: `A1`/`A2` valid; Hari-2 `7 Des`: `A3` `4-pt` vs. `6-pt`, cek `A2`, & grid `U01–U09` *offline*). **Input mentah generator paket `thesis/`; untuk keperluan TA gunakan eksklusif `field-documentation/thesis/`.** | [`campaigns/02-revised-v2/README.md`](campaigns/02-revised-v2/README.md) |
| **`01-baseline-v1`** | **DIGANTIKAN / DIAGNOSTIK** | `16–27 Nov 2026` | Setup awal (`L = 3,40 m`, `z_ant = 0,60 m`, `0°` datar, `S1`). Arsip kalibrasi *baseline* (`CALIB-PREMACHINING-FIELD-20261117`) & diagnostik akar masalah `24/27 Nov`. | [`campaigns/01-baseline-v1/README.md`](campaigns/01-baseline-v1/README.md) |
| **`optimization-experiments/`** | **LAB OPTIMASI *OFFLINE*** | `9 Des 2026` | Eksperimen terisolasi `1.138` kombinasi deterministik (*zero-ML*, *zero-leakage*) pada CSV final `02-revised-v2`: Tingkat 1 RSSI (`TERKINI 91,2%`), Tingkat 2B `Huber Bias-NLS` (`0,639 m` SAFE / `0,681 m` BAY), & Tingkat 3 `Joint 2D + 3D-LDPL` (`0,558 m` SAFE / `0,625 m` BAY, `8/9 < 1,00 m`). | [`optimization-experiments/README.md`](optimization-experiments/README.md) |
| **`thesis/`** | **SUMBER TUNGGAL RESMI SKRIPSI (BAB IV & LAMPIRAN)** | `10 Des 2026 – sekarang` | Paket terkurasi satu-satunya yang sah untuk seluruh keperluan TA (*read-only* dari `02-revised-v2`): `6` *timeline* kronologis RSSI mentah per antena, eksplorasi `2.065` kombinasi titik 3D-LDPL (`RAW_POOLED_OLS`, $k \ge 3$), evaluasi `LLS_2D` grid `U01–U09` lintas 3 model utama (`ALL_RAW`, `BEST_RAW`, & `FRIIS_METAL_2WAY` $1/d^4$) dengan inferensi seragam `TM20`, `5` CSV, `6` laporan (`00..05`), `19` grafik PNG, & `12` *screenshot* UI sistem terverifikasi. | [`thesis/README.md`](thesis/README.md) |
| **`briefings/`** | **ARSIP RINGKASAN** | `24 Nov 2026` | Ringkasan eksekutif & grafik asistensi dosen pembimbing (*snapshot* pasca-diagnostik `v1`). | [`briefings/README.md`](briefings/README.md) |
| **`field-instructor-report/`** | **LAPORAN EKSEKUTIF PDF** | `7 Des 2026` | Laporan ringkas non-teknis Bahasa Indonesia siap ekspor PDF (`Markdown PDF`) & `15` grafik sederhana `U01–U09` untuk Instruktur Lapangan *Pre-Machining*. | [`field-instructor-report/README.md`](field-instructor-report/README.md) |
| **`office-experiments/`** | **KARANTINA (`NOT_FOR_THESIS`)** | `24 Nov 2026` | Eksperimen meja kantor / *bench* di luar bengkel *Pre-Machining*. **Dilarang dikutip di naskah TA.** | [`office-experiments/README.md`](office-experiments/README.md) |

---

## 2. Perbandingan Konfigurasi Setup Aktif (`v2`) vs. Baseline (`v1`)

| Parameter Fisik / RF | Setup Baseline `v1` (`SUPERSEDED`) | Setup Revisi `v2` (`AKTIF — TAHAP 1 LULUS, TAHAP 2A & 2B TERARSIP`) |
| :--- | :--- | :--- |
| **Geometri Segitiga Antena** | Siku-siku `L = 3,40 m` di tepi cat (`0,20 m`) | Siku-siku **`L = 3,000 m`** geser masuk `≥ 0,55 m` (`A1↔A3 = 4,241 m`) |
| **Elevasi & *Downtilt* Antena** | `z_ant = 0,60 m`, elevasi `0°` datar | **`z_ant = 1,45 m`**, ***downtilt* `30°`** (`Ant-RC05` `80° H / 70° E`) |
| **Posisi URA4 & Kabel Koaksial** | Tiang/sisi perimeter (`5 m` A1/A3, indikasi `3 m` A2) | **Lantai di bawah `A2`** (`5 m` Port 1 & 3, **`3 m` Port 2** terverifikasi 1:1) |
| **Profil RF Chainway URA4** | `Gen2 S1`, *Dynamic Q=4*, `+30,0 dBm`, tanpa fase | **`freq_mode = 8`, `Miller-8 (rf_link=0)`, `Gen2 S0`, `+30,0 dBm`, `phase_angle ON`** |
| **Penempatan Target `TAG #05`** | Di samping *hub* baja (`z ≈ 0,30 m`, *self-shadowing*) | **Datar `+Z` di atas *part* baja** (`Tahap 1`: `0,30 m`; `Hari-1`: `0,20 m, Δh = 1,25 m`, hadap `A2`; `Hari-2`: *part* pengganti `0,25 m, Δh = 1,20 m`, `50` kanal `frequency_mhz`) |
| **Kinerja Pembacaan 3-Port** | Hanya `4/9` titik terbaca 3 antena; `SD` tinggi | **`5,40–6,50 Hz/port`**, `SD 0,19–0,87 dB` di seluruh sudut aman `Tahap 1` |

---

## 3. Struktur Direktori

```text
field-documentation/
├── AGENTS.md                                <- Kontrak DOX utama & status ground-truth untuk AI agent
├── README.md                                <- Panduan eksekutif & peta navigasi ini
├── campaigns/
│   ├── 01-baseline-v1/                      <- ARSIP DIAGNOSTIK (16–27 Nov 2026, L=3,40 m, z=0,60 m)
│   │   ├── AGENTS.md & README.md            <- Kontrak & katalog lengkap 16 CSV, 18 grafik, 49 foto
│   │   ├── reports/                         <- 1d-calibration-a1..a3/, 2d-diagnostic-20261124/, 2d-diagnostic-20261127/
│   │   ├── datasets/                        <- 16 CSV telemetri imutabel Nov 2026
│   │   ├── charts/                          <- 18 PNG grafik analitis Nov 2026
│   │   └── photos/                          <- 49 JPG terkurasi (16-17 Nov) + 25 JPG diagnostik (24 & 26 Nov)
│   └── 02-revised-v2/                       <- PENGUJIAN AKTIF (Des 2026+, L=3,000 m, z=1,45 m, 30° downtilt)
│       ├── AGENTS.md & README.md            <- Kontrak operasional Tahap 2 & katalog aktif
│       ├── protocol/                        <- setup-design-spec.md & measurement-sop/ (SOP 6 langkah + 8 ilustrasi)
│       ├── reports/                         <- stage1-validation-20261202-20261203/, stage2-1d-ldpl/, & stage2-2d-evaluation/
│       ├── datasets/                        <- 12 CSV imutabel (6 Tahap 1 + 3 Hari-1 + 3 Hari-2)
│       ├── charts/                          <- 8 PNG ringkasan + stage1-steps/ (18) + stage1-analytics/ (24) + stage2-day1/ (64) + stage2-day2/ (83)
│       └── photos/                          <- 120 JPG dokumentasi fisik setup v2 (1-7 Des 2026, diabaikan .gitignore)
├── optimization-experiments/                <- LAB OPTIMASI OFFLINE TERISOLASI (1.138 utama + 144 raw-cal + 104 Pak Adi LLS_2D pada CSV v2)
│   ├── AGENTS.md & README.md                <- Kontrak zero-leakage & papan peringkat before-vs-after
│   ├── scripts/                             <- Generator optimasi deterministik (reproduksibel, nol pandas)
│   ├── results/                             <- 12 tabel CSV matriks lengkap (Tier 1/2/2B/3, raw-cal, & verifikasi Pak Adi)
│   ├── reports/                             <- 6 laporan modular akademis (01..06)
│   └── charts/                              <- 14 grafik PNG perbandingan before-vs-after
├── thesis/                                  <- SUMBER TUNGGAL RESMI DATA, ANALISIS, & GRAFIK TA (BAB IV & LAMPIRAN)
│   ├── AGENTS.md & README.md                <- Kontrak zero-leakage & pemetaan Bab IV / Lampiran
│   ├── scripts/                             <- generate_thesis_package.py + thesis_package/ + tests/ (3 model utama, TM20, Friis 1/d^4)
│   ├── results/                             <- 5 tabel CSV teraudit (kalibrasi, 2.065 kombinasi, d_3D vs d_xy, U01-U09, window)
│   ├── reports/                             <- 6 laporan modular akademis (00..05 incl. ringkasan v1, model terpilih, & integrasi sistem)
│   ├── charts/                              <- 19 grafik PNG + 12 screenshot UI (timelines, ldpl-1d, grid-2d-summary, system-ui)
│   └── photos/                              <- 7 foto fisik terkurasi Setup v2 siap Bab IV & Lampiran (diabaikan .gitignore)
├── briefings/                               <- Ringkasan asistensi dosen (advisor-briefing-20261124.md + 3 grafik)
├── field-instructor-report/                 <- Laporan eksekutif PDF Bahasa Indonesia U01–U09 + 15 grafik sederhana
├── office-experiments/                      <- KARANTINA NOT_FOR_THESIS (uji meja kantor / non-workshop)
└── scripts/
    ├── verify_field_docs.py                 <- Verifikator otomatis tautan, batas ukuran DOX, katalog aset, & isolasi
    ├── generate_v2_separated_charts.py      <- Generator reproduksibel 88 grafik Tahap 1 & Tahap 2 Hari-1 (nol pandas)
    ├── generate_v2_day2_charts.py           <- Generator reproduksibel 83 grafik Tahap 2 Hari-2 7 Des 2026 (nol pandas)
    └── generate_field_instructor_charts.py  <- Generator reproduksibel 15 grafik non-teknis Instruktur Lapangan (nol pandas)
```

---

## 4. Verifikasi Integritas Dokumentasi

Jalankan perintah berikut setiap selesai menambah laporan, dataset, atau grafik baru:

```bash
python3 <repo-root>/field-documentation/scripts/verify_field_docs.py
```

Pemeriksaan otomatis memastikan `0` tautan rusak, seluruh `AGENTS.md < 24 KB` dan laporan `< 26 KB`, tidak ada CSV/PNG/JPG yatim (*uncataloged*), serta isolasi penuh terhadap `office-experiments/` dan dataset antar-rangkaian pengujian.
