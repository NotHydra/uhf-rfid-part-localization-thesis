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

Menjelang penutupan bengkel `17:00 WITA`, kalibrasi ulang `A3`/`A1` dijadwalkan ulang ke Senin (`7 Des`) dan dilakukan dua uji 2D provisional di bawah orientasi terkunci menghadap `A2` ($\Delta h = 1{,}25\text{ m}$), membandingkan model **`A2Cal` seragam** (`RSSI₀ = -71,94 dBm, n = 1,021` diterapkan ke ketiga antena) terhadap *baseline* **Ruang Bebas** (`RSSI₀ = -71,94 dBm, n = 2,000`):

| Titik Uji & *Ground Truth* $(x, y)$ | Jendela *Settled* (`WITA`) | `Port 1 / 2 / 3` `reads` | `tmean20` `[P1; P2; P3]` (`dBm`) | `SD` `[P1; P2; P3]` (`dB`) | `A2Cal (n=1,021)` Est & Galat $e_k$ | Ruang Bebas `(n=2,0)` Est & Galat $e_k$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **`T05` (`2,20; 4,80`)** tahan `2` mnt | `16:44:30–16:46:35` | **`803 / 803 / 803`** | `-78,21 / -78,34 / -78,23` | `0,50 / 0,59 / 0,54` | `(2,34; 4,63)`, **`0,22 m`** | `(2,22; 4,78)`, **`0,03 m`** *(Cat. 1)* |
| **`T01` nominal (`1,10; 5,90`)** | `16:49:00–16:49:30` | `1 / 230 / 0` | `-67,60 / -66,35 / —` | `0,00 / 0,96 / —` | *N/A (`P3 = 0`)* | *N/A (`P3 = 0`)* |
| **`T01` geser `~20–25 cm`** (`~1,26; 5,74`) | `16:50:32–16:50:57` | `3 / 176 / 94` | `-75,00 / -73,37 / -74,02` | `1,21 / 1,09 / 1,10` | `(2,09; 5,14)`, `1,02 m` | `(2,19; 4,88)`, `1,27 m` *(Cat. 2)* |
| **`T01` geser `~10–15 cm`** (`~1,35; 5,65`) | `16:52:34–16:52:54` | `81 / 138 / 69` | `-77,31 / -76,77 / -77,43` | `0,85 / 0,89 / 0,87` | `(1,68; 5,21)`, `0,55 m` | `(2,12; 4,87)`, `1,09 m` *(Cat. 2)* |
| **`T01'` = `1,50 m A2` (`1,761; 5,239`)** *(Settled)* | `16:52:45–16:56:26` | **`874 / 1321 / 333`** | **`-77,72 / -77,10 / -77,87`** | `0,97 / 1,00 / 1,40` | **`(1,49; 5,35)`**, **`0,29 m`** | `(2,09; 4,88)`, **`0,49 m`** *(Cat. 3)* |

![Evaluasi 2D Provisional Tahap 2 Hari-1 A2Cal vs Ruang Bebas di T05 dan T01 Aks](../../charts/eval2d_provisional_tahap2_hari1_20261204_t05_t01.png)

> [!NOTE]
> **Catatan Rekonsiliasi Data *Settled* vs. *Mid-Stream* Lapangan (`4 Des 2026`)**:
> 1. **`T05` Awal `25 dtk` vs. *Settled* `125 dtk`**: Pengecekan *live* `25 dtk` terakhir saat *streaming* (`16:45:35 WITA`) sempat menunjukkan galat `0,01 m` (FS) / `0,07 m` (`A2Cal`), lalu konvergen ke **`0,22 m` (`A2Cal`)** vs. `0,03 m` (FS) pada jendela *settled* penuh `803/803/803` (`16:44:30–16:46:35 WITA`). Model `n = 2,0` tampak sangat dekat di `T05` semata-mata karena simetri geometris tepat di tengah segitiga (`d₁ = d₂ = d₃`), sedangkan pada titik asimetris **`T01'`**, `A2Cal` memangkas galat **`-41%`** (`0,49 m → 0,29 m`).
> 2. **Klarifikasi Posisi `T01'` & Irisan Jendela `9 dtk` (`16:54:05 WITA`)**: Posisi aktual *part* dikonfirmasi berada tepat di **stiker `1,50 m A2` (`1,761; 5,239`)** sejak `16:52:45 WITA`, menggantikan taksiran geser manual `~10–15 cm` (`16:52:34–16:52:54`, sehingga kedua jendela beririsan `9 dtk` secara sengaja untuk jejak audit).
> 3. **Potongan *Live* `16:54:17` vs. *Settled* `16:56:26 WITA`**: Kueri *live* hingga `16:54:17 WITA` menangkap `394 / 545 / 225` bacaan (`tmean20 -77,46 / -76,91 / -77,73 dBm`), menghasilkan `A2Cal = (1,50; 5,24)` (**`E = 0,26 m`**) vs. FS `(2,09; 4,87)` (`E = 0,50 m`). Aliran berlanjut hingga penutupan `16:56:26 WITA` menambah `+662` baris akhir `TAG #05` (`128.327 → 128.989` baris total hari itu), menggeser hasil *settled* `T01'` ke **`E = 0,29 m`** (`A2Cal`) vs. `0,49 m` (FS).

---

## 3. Matriks Evaluasi Lengkap Tugas Akhir (Acuan Eksekusi Senin)

- **Kalibrasi 1D 3D-LDPL (`Tahap 2A`)**: `6` titik inti `0,50 m` (`1,00–3,50 m`, `60–90 dtk/titik`, target $R^2 \ge 0{,}85$, $n_i \ge 1{,}1$) untuk `A3` dan `A1` di bawah orientasi `A2`-facing ($\Delta h = 1{,}25\text{ m}$), melengkapi `A2` (`-71,94 dBm, n₂ = 1,021`).
- **Evaluasi 2D Grid `3×3` (`Tahap 2B` → `reports/stage2-2d-evaluation/`)**: Pengambilan penuh `U01–U09` (`T01'` di `1,50 m A2` + `T02–T09`, `2,5–3 mnt/titik`) untuk mengukur galat Euklidean $e_k$, MAE, RMSE, dan presisi keterulangan ($s_x, s_y, s_{xy}$) dibandingkan *baseline* Ruang Bebas (`n = 2,0`) dan LLS RSSI mentah tanpa *Truncated Mean*.
- **Pengujian Fungsional & Dinamis (`FR-01..FR-11`)**: Uji tahan statis, pergerakan periodik, latensi *end-to-end*, dan transisi status `TERKINI` / `TERTAHAN` / `BELUM_TERAMATI` (uji kepadatan multi-tag `20/50/100` telah dibatalkan sesuai arahan pembimbing `26 Nov 2026`).

---

## 4. Daftar Eksekusi Prioritas Senin (`2026-12-07 WITA`)

1. **Restorasi Setup & Cek Paritas *Live***: Pasang kembali tripod identik (`L = 3,000 m`, `z_ant = 1,45 m`, *downtilt* `30°`, kabel `5 m / 3 m / 5 m`), tempatkan `TAG #05` datar `+Z` di **`z_tag ≈ 0,20 m`** dengan **sisi lebar `86 mm` menghadap `A2`**, pastikan `TAG #10` benar-benar di luar bay dan *hand pallet mover* di luar zona ukur, lalu konfirmasi paritas 3-*port* di `T05 (2,20; 4,80)` (`~ -78,2` s.d. `-76,9 dBm`, `SD < 1,0 dB`).
2. **Kalibrasi 1D Terkunci (`A3` lalu `A1`)**: Rekam **`6` titik inti `0,50 m`** (`1,00; 1,50; 2,00; 2,50; 3,00; 3,50 m`, `60–90 dtk/titik`) sepanjang sumbu `A3` (`Port 3`) kemudian `A1` (`Port 1`) tanpa memutar orientasi `A2`-facing; pastikan $n_1, n_3$ positif ($\ge 1{,}1$) dan $R^2 \ge 0{,}85$.
3. **Evaluasi 2D Penuh & Uji Fungsional**: Rekam `T02–T04, T06–T09` serta ulang `T05` & `T01'` (`2,5–3 mnt/titik`), tahan statis, pergerakan periodik, latensi, dan `FR-01..FR-11`.
4. **Pengambilan Foto Fisik (`Gap 0 Foto`) & Pengarsipan Final**: Ambil foto `.jpg` setup tripod, `33` marka lantai, posisi *part* baja `z_tag ≈ 0,20 m` menghadap `A2`, dan grid `U01–U09` ke [`photos/README.md`](../../photos/README.md); ekspor CSV Hari-2, lengkapi `stage2-1d-ldpl/` & `stage2-2d-evaluation/`, jalankan `verify_field_docs.py`, lalu jalankan sinkronisasi tertunda pada `2026-tugas-akhir/proposal/`.

---
Kembali ke: [Subbab 1 — Diagnostik Orientasi & A2 Terkunci](01-day1-orientation-diagnostics-and-a2-lock.md) | [Hub Laporan Tahap 2A](README.md)
