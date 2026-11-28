# Evaluasi Diagnostik 2D Lanjutan: Tripod (`TAG #04`) & *Part* Logam `T01–T09` (`2026-11-27`)

Dokumen induk ini mengarsipkan pengujian lapangan sesi kedua pada **27 November 2026 (`14:40–17:00 WITA`)** di Area *Pre-Machining* PT Komatsu Remanufacturing Asia (`13,00 m × 7,00 m`) menggunakan setup terpasang *baseline* (`L = 3,40 m`, `z_ant = 0,60 m` datar, kabel `5 m` Port 1/3 vs. `3 m` Port 2, bundel `CALIB-PREMACHINING-FIELD-20261117`).

> [!IMPORTANT]
> **Status Arsip & Provenance Konfigurasi Sementara**:
> 1. Sesi ini dijalankan sebagai **diagnostik pemisah akar masalah (*tripod* `TAG #04`) dan *baseline safety-net* (`TAG #05`)** sebelum pembongkaran menuju konfigurasi revisi `1–3 Desember 2026` ([`sop-pengukuran-setup-proposed/README.md`](../../sop-pengukuran-setup-proposed/README.md)). Angka galat sesi ini **bukan klaim akurasi final pasca-rekalibrasi**.
> 2. Mulai pukul `15:39 WITA` selama sesi *live* berlangsung, kontainer `traceability-inference-server` sempat menjalankan nilai eksperimental sementara `DEFAULT_EPSILON_MAX_METERS = 5.0` m (sudah dikembalikan ke kanonik `2.5` m di `src/config.py`). Subbab `03` mengevaluasi ulang seluruh data secara *offline* pada kedua ambang (`2,5 m` dan `5,0 m`).
> 3. Dataset sesi sore (`14:40–17:00 WITA`) mengekspor `75.229` baris *raw*; `456` baris *idle* pagi (`07:35–14:39 WITA`, melengkapi total harian `75.685` baris) terekam sebelum penonaktifan *mapping* Profile C dan dikeluarkan dari dataset uji.

---

## 1. Struktur Laporan Modular

| Berkas | Judul Subbab | Cakupan Teknis Utama |
| :--- | :--- | :--- |
| [`01-diagnostik-tripod-tag04.md`](01-diagnostik-tripod-tag04.md) | Diagnostik Ketinggian Tripod (`TAG #04`, $z \approx 0{,}60\text{ m}$) | Uji 6 titik (`T09, T08, T07, T01, T04, T02`), pembuktian terselamatkannya `T07`/`T08` menjadi 3-*port*, pembuktian *blind spot* geometris tepi (`T01`, `T02`, `T04`) pada `z = 0,60 m` datar, serta temuan residual $\sqrt{f} = 2{,}752\text{ m}$. |
| [`02-eksekusi-part-logam-tag05-dan-tahan-5-menit.md`](02-eksekusi-part-logam-tag05-dan-tahan-5-menit.md) | Eksekusi 9 Titik *Part* Logam (`TAG #05`) & Tahan Statis 5 Menit | Pemulihan *mapping* `ST-WIP-MACH-02 = false`, kronologi `T01 → T02 → T03 → T06 → T09 → T08 → T05 (5 mnt) → T07 → T04`, dampak rotasi orientasi *tag* di `T05`, dan audit PostgreSQL (`13.307` riwayat). |
| [`03-evaluasi-lls-offline-vs-ruang-bebas.md`](03-evaluasi-lls-offline-vs-ruang-bebas.md) | Evaluasi LLS 2D *Offline*: LDPL (`17 Nov`) vs. Ruang Bebas ($n = 2{,}0$) | Komparasi `LdplTrilaterationSolver` pada $\epsilon_{\max} = 2{,}5\text{ m}$ dan `5,0 m`: Tripod `MAE 1,972 m` (LDPL) vs. `1,686 m` (RB); gabungan 4 segmen 3-*port* `MAE 10,662 m` (LDPL) vs. **`1,464 m`** (RB), plus analisis *sliding window*. |

---

## 2. Inventaris Dataset Imutabel & Grafik Analitis

### Dataset PostgreSQL (`14:40–17:00 WITA`)
| Berkas CSV | Baris | Cakupan |
| :--- | :---: | :--- |
| [`raw_eval2d_diagnostik_20261127_1440_1700_wita_tag04_tripod.csv`](../../datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_tag04_tripod.csv) | `50.804` | Pembacaan *raw* `TAG #04` (`E280689400005035E347D4F1`) sesi diagnostik tripod. |
| [`raw_eval2d_diagnostik_20261127_1440_1700_wita_tag05_part.csv`](../../datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_tag05_part.csv) | `18.980` | Pembacaan *raw* `TAG #05` (`E280689400004035E34544F1`) grid `T01–T09` + tahan statis `T05`. |
| [`raw_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv`](../../datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv) | `75.229` | Seluruh 9 EPC aktif sesi sore (termasuk `3.604` *stray reads* `TAG #10` & 6 *tag* latar). |
| [`hist_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv`](../../datasets/hist_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv) | `13.307` | Rekaman `rfid_coordinates_history` (`4.633 CURRENT`, `8.658 FAILED`, `16 OUT_OF_BOUNDS`). |

### Visualisasi (`field-documentation/charts/`)
- [`eval2d_diagnostik_20261127_tag04_tripod_vs_tag05_coverage.png`](../../charts/eval2d_diagnostik_20261127_tag04_tripod_vs_tag05_coverage.png)
- [`eval2d_diagnostik_20261127_timeline_rssi.png`](../../charts/eval2d_diagnostik_20261127_timeline_rssi.png)
- [`eval2d_diagnostik_20261127_lls_vs_freespace_offline.png`](../../charts/eval2d_diagnostik_20261127_lls_vs_freespace_offline.png)

---

## 3. Ringkasan Eksekutif Temuan Kunci

1. **Pemulihan *Pipeline* Profile A (`14:53:42 WITA`)**: Menonaktifkan *mapping* residu Gedung *Machining* (`ST-WIP-MACH-02`, `is_active = false`) langsung mengembalikan inferensi koordinat kontinu 2D `LDPL_LLS` setelah terhenti sejak `26 Nov 09:08 WITA`.
2. **Pemisahan Faktor Baja vs. Geometri Antena (`TAG #04` Tripod)**: Menaikkan tag ke `z ≈ 0,60 m` di atas tripod memulihkan `T07` (`859/842/415` *reads*) dan `T08` (`7.840/7.928/7.778` *reads*) menjadi 3 *port* penuh (total `6/9` titik tercakup), sementara tepi `T01`, `T04`, dan `T02` tetap *blind spot* secara geometris pada antena datar `z_ant = 0,60 m`.
3. **Sensitivitas Orientasi *Part* Logam (`TAG #05`)**: Seluruh 9 titik `T01–T09` beserta tahan statis 5 menit di `T05` (`16:28–16:33 WITA`) berhasil direkam. Pada `T05`, konfigurasi awal (`T05a`) terbaca 3 *port* serempak, tetapi pemutaran orientasi *tag* (`16:31`) memperkuat `Port 2/3` (`-75 dBm`) sambil memutus total `Port 1` menjadi `0` *reads* (`T05b`).
4. **Ketidakstabilan Parameter LDPL `17 Nov` vs. Ruang Bebas**: Pada 4 segmen stasioner 3-*port*, Ruang Bebas ($n = 2{,}0$) memberi **MAE `1,464 m`** (**RMSE `1,525 m`**, `4/4 in_bounds`), sedangkan bundel `17 Nov` (`n_2 = 0,219`, `n_3 = 0,315`) memicu **MAE `10,662 m`** (`T05a` melesat ke `(-33,38; 15,33) m`) dan melebihi $\epsilon_{\max} = 2{,}5\text{ m}$ pada `T08`/`T07`.
