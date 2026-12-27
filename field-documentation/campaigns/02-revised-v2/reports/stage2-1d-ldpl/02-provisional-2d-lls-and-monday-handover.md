# Subbab 2 — Evaluasi 2D Provisional (`T05`/`T01'`) & Daftar Lanjutan Senin (`2026-12-07 WITA`)

Subbab ini mendokumentasikan penyelesaian penandaan lantai pra-`Tahap 2` (`3–4 Des 2026`), uji cepat evaluasi 2D provisional pasca-penguncian `A2` (`4 Des 16:42–16:56 WITA`) beserta catatan rekonsiliasi data *settled* vs. *mid-stream*, matriks lengkap pengujian Tugas Akhir, dan daftar eksekusi prioritas untuk sesi lanjutan **Senin `7 Desember 2026 WITA`**.

---

## 1. Catatan Penyelesaian Penandaan Lantai (`3–4 Des 2026 WITA`)

| Tanggal & Waktu (`WITA`) | Milestone Penandaan Lantai | Detail Geometris Terverifikasi |
| :--- | :--- | :--- |
| **`3 Des 14:16–15:39`** | Penandaan 4 sudut luar grid `3×3` | Sudut **`T01 (1,10; 5,90)`**, **`T03 (3,30; 5,90)`**, **`T07 (1,10; 3,70)`**, dan **`T09 (3,30; 3,70)`** ditandai di lantai bay (`inset 0,40 m`, sisi `2,20 m`). |
| **`3 Des 18:10–18:29`** | Stiker kalibrasi 1D **`A2`** & **`A3`** | `22` titik selesai (`1,00–3,50 m`, interval `0,25 m`); stiker `A3` ditempel di **sisi kanan** garis hipotenusa `A1 ↔ A3`. |
| **`4 Des 05:43–05:50`** | Klarifikasi Utara (`+Y`) & alat ukur sudut | Ditegaskan **Utara (`+Y`)** adalah tepi cat kuning `13,00 m` di `y = 7,00 m`; orientasi tag memakai aplikasi **Smart Protractor / Phyphox** (bebas distorsi magnetik baja) — lihat diagram di [`protocol/measurement-sop/README.md`](../../protocol/measurement-sop/README.md). |
| **`4 Des 11:11–12:59`** | Stiker kalibrasi 1D **`A1`** | `11` titik `A1` selesai di **sisi kiri** hipotenusa `A1 ↔ A3`, menuntaskan seluruh **`33` titik kalibrasi 1D** lintas `A1/A2/A3`. |

---

## 2. Evaluasi 2D Provisional (`16:42 – 16:56 WITA`, Orientasi Terkunci Menghadap `A2`)

Menjelang penutupan bengkel `17:00 WITA`, kalibrasi ulang `A3` dijadwalkan ke Senin (`7 Des`)—karena **`A1` (`4 Des`, `11` titik) telah konsisten menghadap `A2` (`VALID_LOCKED`)** dan tidak memerlukan kalibrasi ulang—sementara pada akhir sesi Hari-1 dilakukan uji 2D provisional di bawah orientasi terkunci menghadap `A2` ($\Delta h = 1{,}25\text{ m}$), membandingkan model **`A2Cal` seragam** (`RSSI₀ = -71,94 dBm, n = 1,021` diterapkan sementara ke ketiga antena) terhadap **`Baseline 1-Arah (n = 2,0)`** (`RSSI₀ = -71,94 dBm, n = 2,000`; catatan: untuk evaluasi final Hari-2 wajib disertai pembanding **Ruang Bebas *Backscatter* 2-Arah $\gamma = 4{,}0$**):

| Titik Uji & *Ground Truth* $(x, y)$ | Jendela *Settled* (`WITA`) | `Port 1 / 2 / 3` `reads` | `tmean20` `[P1; P2; P3]` (`dBm`) | `SD` `[P1; P2; P3]` (`dB`) | `A2Cal (n=1,021)` Est & Galat $e_k$ | `Baseline 1-Arah (n=2,0)` Est & Galat $e_k$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`T05` (`2,20; 4,80`)** tahan `2` mnt | `16:44:30–16:46:35` | **`803 / 803 / 803`** | `-78,21 / -78,34 / -78,23` | `0,50 / 0,59 / 0,54` | `(2,34; 4,63)`, **`0,22 m`** | `(2,22; 4,78)`, **`0,03 m`** *(Cat. 1)* |
| **`T01` nominal (`1,10; 5,90`)** | `16:49:00–16:49:30` | `1 / 230 / 0` | `-67,60 / -66,35 / —` | `0,00 / 0,96 / —` | *N/A (`P3 = 0`)* | *N/A (`P3 = 0`)* |
| **`T01` geser `~20–25 cm`** (`~1,26; 5,74`) | `16:50:32–16:50:57` | `3 / 176 / 94` | `-75,00 / -73,37 / -74,02` | `1,21 / 1,09 / 1,10` | `(2,09; 5,14)`, `1,02 m` | `(2,19; 4,88)`, `1,27 m` *(Cat. 2)* |
| **`T01` geser `~10–15 cm`** (`~1,35; 5,65`) | `16:52:34–16:52:54` | `81 / 138 / 69` | `-77,31 / -76,77 / -77,43` | `0,85 / 0,89 / 0,87` | `(1,68; 5,21)`, `0,55 m` | `(2,12; 4,87)`, `1,09 m` *(Cat. 2)* |
| **`T01'` = `1,50 m A2` (`1,761; 5,239`)** *(Settled)* | `16:52:45–16:56:26` | **`874 / 1321 / 333`** | **`-77,72 / -77,10 / -77,87`** | `0,97 / 1,00 / 1,40` | **`(1,49; 5,35)`**, **`0,29 m`** | `(2,09; 4,88)`, **`0,49 m`** *(Cat. 3)* |

![Evaluasi 2D Provisional Tahap 2 Hari-1 A2Cal vs Ruang Bebas di T05 dan T01 Aks](../../charts/eval2d_provisional_tahap2_hari1_20261204_t05_t01.png)

![Timeline Kronologis RSSI Pengujian Titik 2D Provisional](../../charts/stage2-day1/eval2d_provisional_timeline_rssi.png)

![Boxplot Distribusi RSSI 3-Port Pengujian Titik 2D Provisional](../../charts/stage2-day1/eval2d_provisional_rssi_boxplot.png)

![Peta Vektor Galat 2D Provisional A2Cal vs Dual Baseline](../../charts/stage2-day1/eval2d_provisional_2d_vector_map.png)

![Perbandingan Galat Euklidean 2D Provisional A2Cal vs Dual Baseline](../../charts/stage2-day1/eval2d_provisional_error_comparison.png)

- Katalog versi **`1 titik uji = 1 chart`** (lingkaran jarak $\hat{d}_{xy,i}$ `A2Cal`, vektor galat ketiga model, & kartu telemetri lengkap untuk seluruh `5` jendela uji): [`02c-day1-per-point-2d-charts-catalog.md`](02c-day1-per-point-2d-charts-catalog.md).
- Katalog versi **`1 model = 1 chart`** (`Terkalibrasi`, `Baseline 1-Arah n = 2,0`, & `Backscatter γ = 4,0` dipisah masing-masing menjadi grafik tersendiri untuk peta 2D per-titik, vektor agregat, galat bar, serta kurva 1D `A1`/`A2`, `33` PNG): [`02d-day1-per-model-charts-catalog.md`](02d-day1-per-model-charts-catalog.md).

> [!NOTE]
> **Catatan Rekonsiliasi Data *Settled* vs. *Mid-Stream* Lapangan (`4 Des 2026`)**:
> 1. **`T05` Awal `25 dtk` vs. *Settled* `125 dtk`**: Pengecekan *live* `25 dtk` terakhir saat *streaming* (`16:45:35 WITA`) sempat menunjukkan galat `0,01 m` (FS) / `0,07 m` (`A2Cal`), lalu konvergen ke **`0,22 m` (`A2Cal`)** vs. `0,03 m` (FS) pada jendela *settled* penuh `803/803/803` (`16:44:30–16:46:35 WITA`). Model `n = 2,0` tampak sangat dekat di `T05` semata-mata karena simetri geometris tepat di tengah segitiga (`d₁ = d₂ = d₃`), sedangkan pada titik asimetris **`T01'`**, `A2Cal` memangkas galat **`-41%`** (`0,49 m → 0,29 m`).
> 2. **Klarifikasi Posisi `T01'` & Irisan Jendela `9 dtk` (`16:54:05 WITA`)**: Posisi aktual *part* dikonfirmasi berada tepat di **stiker `1,50 m A2` (`1,761; 5,239`)** sejak `16:52:45 WITA`, menggantikan taksiran geser manual `~10–15 cm` (`16:52:34–16:52:54`, sehingga kedua jendela beririsan `9 dtk` secara sengaja untuk jejak audit).
> 3. **Potongan *Live* `16:54:17` vs. *Settled* `16:56:26 WITA`**: Kueri *live* hingga `16:54:17 WITA` menangkap `394 / 545 / 225` bacaan (`tmean20 -77,46 / -76,91 / -77,73 dBm`), menghasilkan `A2Cal = (1,50; 5,24)` (**`E = 0,26 m`**) vs. FS `(2,09; 4,87)` (`E = 0,50 m`). Aliran berlanjut hingga penutupan `16:56:26 WITA` menambah `+662` baris akhir `TAG #05` (`128.327 → 128.989` baris total hari itu), menggeser hasil *settled* `T01'` ke **`E = 0,29 m`** (`A2Cal`) vs. `0,49 m` (FS).

> [!WARNING]
> **Batas Generalisasi Uji 2D Provisional Hari-1 (Wajib Diselesaikan Hari-2)**:
> Angka `0,22 m` (`T05`) dan `0,29 m` (`T01'`) **belum boleh digeneralisasikan** sebagai performa 9 titik penuh karena enam keterbatasan teridentifikasi: (1) **`T05` diuntungkan simetri jarak** ($d_1 = d_2 = d_3 = 2{,}121\text{ m}$) sehingga nilai $n$ saling meniadakan saat RSSI berimbang; (2) **`T01' = 1,50 m A2` adalah titik kalibrasi *in-sample*** (`F1.50 A2`) dan pemindahannya dari `T01` mematahkan keseragaman spasi `g = 1,10 m` (**Schyga dkk., 2022**); (3) **`T05` dan `T01'` tepat di sumbu *boresight* ($\phi = 0^\circ$)** sehingga pelemahan pola horizontal *off-azimuth* $2\Delta G_R(\phi)$ (`-3,39` s.d. `-4,93 dB`) belum teruji (**Shi dkk., 2019**; **El-Absi dkk., 2020**); (4) **parameter `A2Cal` kabel `3 m` disubstitusi seragam ke `P1/P3` (`5 m`)**; (5) **`df = 4` dan tersensor di `3,00 m`**; serta (6) **`TAG #10` masih bocor `9.349` baris (`6,76%`)** dan `photos/` masih kosong (`0` foto).

---

## 3. Matriks Evaluasi Lengkap Tugas Akhir (Acuan Eksekusi Senin)

- **Kalibrasi 1D 3D-LDPL (`Tahap 2A`)**: Eksekusi bertahap khusus **`A3`** — rekam **`6` titik inti `0,50 m`** dahulu (`1,00–3,50 m`, `60–90 dtk/titik`) untuk `A3` menghadap `A2` ($\Delta h = 1{,}25\text{ m}$), lalu lengkapi ke **`11` titik (`0,25 m`)** bila waktu bengkel mencukupi (termasuk titik sela `A2` bila sempat; `A1` `11` titik dan `A2` `6` titik dari `4 Des` sudah `VALID_LOCKED`); tandai titik dengan penurunan laju baca **`> 50%`** untuk analisis sensitivitas *left-censoring* (**Karttunen dkk., 2021**).
- **Evaluasi 2D Grid `3×3` (`Tahap 2B` → `reports/stage2-2d-evaluation/`)**: Pertahankan **LDPL + LLS** sebagai metode utama *Profile A*, mengevaluasi `9` titik `U01–U09` yang **independen dari titik kalibrasi 1D** (`2,5–3 mnt/titik`). Hitung $e_k$, MAE, RMSE, dan presisi ($s_x, s_y, s_{xy}$) dengan pembandingan **dual *baseline*** (**Ruang Bebas *Backscatter* 2-Arah $\gamma = 4{,}0$** dan **Baseline 1-Arah $n = 2{,}0$**), LLS RSSI mentah tanpa *Truncated Mean*, segmentasi titik di dalam vs. luar *convex hull* (`U01/U02/U04` vs. `U03/U05/U07` vs. `U06/U08/U09`; **Bartoszek dkk., 2026**), serta laju *clamping* 3D-ke-2D.
- **Mini-Uji Sensitivitas Operasional & Kepatuhan Spektrum**: Tambahkan uji terarah pasca-`U01–U09` untuk variasi *yaw* acak (`0°, 45°, 90°, 135°` di `T05`), *offset* tinggi `+10 cm` (`z_tag ≈ 0,30 m`), dan cek *off-azimuth* `±30°`; lanjutkan tahan statis, pergerakan periodik, latensi, dan `FR-01..FR-11` (`freq_mode = 8` dicatat transparan sebagai batasan riset terhadap **KEPMEN KOMINFO No. 260/2024**).

---

## 4. Daftar Eksekusi Prioritas Senin (`2026-12-07 WITA`)

1. **Restorasi Setup, Verifikasi `frequency_mhz`, & Cek Paritas *Live***: Pasang kembali tripod identik (`L = 3,000 m`, `z_ant = 1,45 m`, *downtilt* `30°`, kabel `5 m / 3 m / 5 m`), tempatkan `TAG #05` datar `+Z` di **`z_tag ≈ 0,20 m`** dengan **sisi lebar `86 mm` menghadap `A2`**, pastikan `TAG #10` **`0` baris** dan *hand pallet mover* di luar zona ukur, pastikan kolom `frequency_mhz` terisi pada `rfid_raw_observations`, lalu konfirmasi paritas 3-*port* di `T05 (2,20; 4,80)` (`~ -78,2` s.d. `-76,9 dBm`, `SD < 1,0 dB`).
2. **Kalibrasi 1D Bertahap Terkunci (`A3`, `6 → 11` Titik)**: Karena `A1` (`11` titik) dan `A2` (`6` titik) Hari-1 sudah konsisten menghadap `A2` (`VALID_LOCKED`), hari ini cukup rekam **`6` titik inti `0,50 m`** (`1,00–3,50 m`, `60–90 dtk/titik`) untuk **`A3`** menghadap `A2`, tandai tiap titik dengan *drop* laju baca `> 50%` (*left-censoring*), dan bila waktu bengkel mencukupi lengkapi ke **`11` titik (`0,25 m`)** (+ sela `A2`).
3. **Evaluasi 2D Penuh `U01–U09` + Mini-Uji Sensitivitas & Fungsional**: Rekam `U01–U09` penuh yang independen dari titik kalibrasi (`2,5–3 mnt/titik`), diikuti mini-uji **variasi *yaw* `0°/45°/90°/135°`**, ***offset* tinggi `+10 cm`**, **cek *off-azimuth* `±30°`**, tahan statis, pergerakan periodik, latensi, dan `FR-01..FR-11`.
4. **Pengambilan Foto Fisik (`Gap 0 Foto`), Ekspor CSV, Backup DB, & Sinkronisasi TA**: Ambil foto `.jpg` tripod, `33` marka lantai, *part* baja `z_tag ≈ 0,20 m` menghadap `A2`, dan grid `U01–U09` ke [`photos/README.md`](../../photos/README.md); ekspor CSV Hari-2 (termasuk `phase_angle` & `frequency_mhz`), lengkapi `stage2-1d-ldpl/` & `stage2-2d-evaluation/`, jalankan `verify_field_docs.py`, ambil *backup* PostgreSQL via `traceability-postgres`, lalu jalankan sinkronisasi tertunda pada `uhf-rfid-part-localization-thesis/thesis/manuscript/`.

---
Kembali ke: [Subbab 1 — Diagnostik Orientasi & A2 Terkunci](01-day1-orientation-diagnostics-and-a2-lock.md) | Lanjut ke: [Subbab 2b — Katalog Grafik Per-Port Hari-1](02b-day1-per-port-charts-catalog.md) · [Subbab 2c — Katalog Grafik Per-Titik 2D](02c-day1-per-point-2d-charts-catalog.md) · [Subbab 2d — Katalog Grafik Per-Model](02d-day1-per-model-charts-catalog.md) | [Hub Laporan Tahap 2A](README.md)
