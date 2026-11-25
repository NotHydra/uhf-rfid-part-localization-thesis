# Evaluasi Diagnostik 2D Awal & Audit Perangkat Keras (`2026-11-24`)

Dokumen induk ini mengarsipkan rangkaian pengujian diagnostik lapangan pada **24 November 2026** di Area *Pre-Machining* PT Komatsu Remanufacturing Asia (`13,00 m × 7,00 m`). Sesi ini disepakati secara eksplisit sebagai **eksperimen diagnostik dan dataset *baseline*** terpisah—bukan validasi 2D final pasca-rekalibrasi—karena profil aktif `CALIB-PREMACHINING-FIELD-20261117` pada saat pengujian masih mencatat bendera `LOW_R2_WARNING` untuk Antena 2 ($R^2 = 0{,}5562$) dan Antena 3 ($R^2 = 0{,}1421$).

> [!IMPORTANT]
> **Status Arsip**: Seluruh data dan metrik di direktori ini mencerminkan kondisi fisik aktual lapangan per **24 November 2026 (`14:45–17:45 WITA`)** menggunakan konfigurasi *port* hasil perbaikan lapang (`Port 1–3`) serta kalibrasi `CALIB-PREMACHINING-FIELD-20261117`. Direktur proyek dan peneliti skripsi dilarang mengklaim angka galat sesi diagnostik ini sebagai performa akhir validasi 2D.

---

## 1. Struktur Laporan Modular

| Berkas | Judul Subbab | Ringkasan Cakupan Teknis |
| :--- | :--- | :--- |
| [`01-diagnostik-port-dan-tag04.md`](01-diagnostik-port-dan-tag04.md) | Diagnostik Port Koaksial, OOM *Ingress*, dan Uji Multi-Antena `TAG #04` | Tes isolasi 3-*tag* jarak `50 cm` yang mengungkap kabel `Port 1 ↔ Port 3` tertukar, pemulihan simetri baca `6,60–7,83 Hz`, analisis *off-boresight* tengah bay `(6,50; 3,50)`, remediasi *Telescope OOM 512 MB* pada `traceability-ingress`, serta pelacakan `TAG #04` (`128 CURRENT` / `388 FAILED`). |
| [`02-eksekusi-9-titik-3x3-dan-audit-db.md`](02-eksekusi-9-titik-3x3-dan-audit-db.md) | Desain Grid Simetris `3×3`, Eksekusi `T01–T09`, dan Audit PostgreSQL | Landasan literatur *Gold Open Access* (Schyga *et al.*, 2022 $b < g/2$; Shi *et al.*, 2020; Pereira, 2025) untuk grid `3×3` dalam zona `3,40 × 3,40 m`, audit konektivitas pasca-mati listrik (`17:21 WITA`), log kronologis `T01 → T04 → T07 → T08 → T09 → T02 → T05 → T03 → T06` pada `TAG #05` (`7.646` baris), dan audit PostgreSQL menit ke menit. |
| [`03-evaluasi-lls-vs-ruang-bebas-offline.md`](03-evaluasi-lls-vs-ruang-bebas-offline.md) | Rekap *Truncated Mean* & Evaluasi LLS Offline: LDPL vs. Ruang Bebas | Perhitungan ulang identik skema `solver.py` ($\alpha = 0{,}20$, `N_min = 5`) pada 9 segmen stasioner `TAG #05` dan komparasi LLS 2D *offline* pada 4 segmen 3-*port* (`T09, T05, T03, T06`): `CALIB-PREMACHINING-FIELD-20261117` (**MAE `64,045 m`**, **RMSE `108,661 m`**) vs. Ruang Bebas $n = 2{,}000$ (**MAE `1,481 m`**, **RMSE `1,615 m`**). |

---

## 2. Inventaris Dataset CSV Imutabel & Grafik Diagnostik

### Dataset Mentah PostgreSQL (`field-documentation/datasets/`)

| Berkas Dataset | Jumlah Baris Data | Jendela Waktu (`WITA`) | Isi & Kegunaan Utama |
| :--- | :---: | :---: | :--- |
| [`raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv`](../../datasets/raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv) | `7.646` *(+1 header)* | `17:22:09–17:45:30` | Seluruh pembacaan target `TAG #05` (`E280689400004035E34544F1`) selama eksekusi grid 9 titik `T01–T09`. |
| [`raw_eval2d_diagnostik_20261124_1722_1745_wita_all_epcs.csv`](../../datasets/raw_eval2d_diagnostik_20261124_1722_1745_wita_all_epcs.csv) | `10.365` *(+1 header)* | `17:22:09–17:45:30` | Gabungan `TAG #05` (`7.646` baris) + *background* `TAG #10` (`2.719` baris, mayoritas `Port 3`). |
| [`raw_eval2d_diagnostik_20261124_1445_1721_wita_pretest_all_epcs.csv`](../../datasets/raw_eval2d_diagnostik_20261124_1445_1721_wita_pretest_all_epcs.csv) | `178.502` *(+1 header)* | `14:45:00–17:21:59` | Telemetri lengkap prapengujian: isolasi `50 cm` (`TAG #03/#07/#09`), penukaran kabel `Port 1 ↔ Port 3`, diagnostik tengah bay, dan pelacakan `TAG #04`. |

### Visualisasi Lapangan (`field-documentation/charts/`)

| Berkas Grafik | Deskripsi Visual |
| :--- | :--- |
| [`eval2d_diagnostik_20261124_grid_3x3.png`](../../charts/eval2d_diagnostik_20261124_grid_3x3.png) | Peta tata letak final grid 9 titik simetris `3×3` ($g = 1{,}20\text{ m}$) di dalam zona observasi `3,40 m × 3,40 m` bebas jalur *forklift*. |
| [`eval2d_diagnostik_20261124_timeline_rssi.png`](../../charts/eval2d_diagnostik_20261124_timeline_rssi.png) | *Timeline* sebaran `7.646` observasi RSSI mentah `TAG #05` per `Port 1–3` terhadap jendela waktu `T01–T09`. |
| [`eval2d_diagnostik_20261124_lls_vs_freespace.png`](../../charts/eval2d_diagnostik_20261124_lls_vs_freespace.png) | Peta sebaran estimasi koordinat 2D LLS & grafik batang logaritmik galat posisi $e_k$ antara LDPL terkalibrasi vs. Ruang Bebas ($n = 2{,}000$). |

---

## 3. Ringkasan Eksekutif Temuan Kunci

1. **Pemulihan Mapping Port `1:1`**: Uji 3-*tag* jarak `50 cm` (`TAG #03`, `TAG #07`, `TAG #09`) mengungkap kabel koaksial `Port 1` dan `Port 3` terpasang terbalik di URA4; penukaran fisik segera memulihkan laju baca merata **`6,60–7,83 Hz`** per *port*.
2. **Stabilitas *Backend Ingress***: Menonaktifkan Laravel Telescope pada daemon antrean/ingesti (`TELESCOPE_ENABLED=false` di `AppServiceProvider` & *compose*) menurunkan memori `traceability-ingress` dari kondisi OOM `512 MB` (`287,4 MiB` menanjak) menjadi stabil **`59,25–70,48 MiB`** tanpa *restart* selama pengujian.
3. **Kesenjangan Baca Real-Time vs. Agregasi Menit**: Karena `TAG #05` terpasang datar rendah di atas komponen baja ($z_{\text{tag}} \approx 0{,}30\text{ m}$) disertai persaingan *background* `TAG #10` di `Port 3`, `0` jendela waktu nyata `2,5 detik` meraih `CURRENT` (`2.217 FAILED`), namun agregasi per segmen/menit tetap merekam data 3-*port* serempak pada **`T09`**, **`T05`**, **`T03`**, dan **`T06`**.
4. **Ketidakcocokan Kurva LDPL Datar (`n_2 = 0,219`, `n_3 = 0,315`) pada Trilaterasi 2D**: Eksponen peluruhan yang sangat landai meledakkan fluktuasi multipath `-5 dB` menjadi taksiran jarak **`11–39 m`** sehingga **3 dari 4** titik berstatus `OUT_OF_BOUNDS` (**MAE `64,045 m`**), sedangkan model Ruang Bebas ($n = 2{,}000$) menghasilkan estimasi di dalam ruang dengan **MAE `1,481 m`** (**RMSE `1,615 m`**).
