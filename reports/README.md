# Indeks Laporan Pengujian & Kalibrasi Lapangan (`reports/`)

Direktori ini menyimpan laporan analisis empiris yang terstruktur secara modular per antena/tahapan untuk menjaga ringkasnya tiap berkas Markdown dan mencegah pemotongan konteks.

| Direktori Laporan | Objek Pengujian | Parameter Terkalibrasi | Berkas Hub Utama |
| :--- | :--- | :--- | :--- |
| [`antena-1/`](antena-1/README.md) | Kalibrasi LDPL Antena 1 (`Port 1`) | $\text{RSSI}_{0,1} = -71{,}91\text{ dBm}$, $n_1 = 0{,}788$ ($R^2 = 0{,}8644$) | [antena-1/README.md](antena-1/README.md) |
| [`antena-2/`](antena-2/README.md) | Kalibrasi LDPL Antena 2 (`Port 2`) | $\text{RSSI}_{0,2} = -77{,}71\text{ dBm}$, $n_2 = 0{,}219$ ($R^2 = 0{,}5562$) | [antena-2/README.md](antena-2/README.md) |
| [`antena-3/`](antena-3/README.md) | Kalibrasi LDPL Antena 3 (`Port 3`) | $\text{RSSI}_{0,3} = -75{,}09\text{ dBm}$, $n_3 = 0{,}315$ ($R^2 = 0{,}1421$) | [antena-3/README.md](antena-3/README.md) |
| [`evaluasi-2d-diagnostik-20261124/`](evaluasi-2d-diagnostik-20261124/README.md) | Diagnostik Port & Grid 2D `3×3` (`2026-11-24`) | Arsip *baseline* (bukan validasi final): LDPL **MAE `64,045 m`** vs. Ruang Bebas **`1,481 m`** (`4` segmen 3-*port*) | [evaluasi-2d-diagnostik-20261124/README.md](evaluasi-2d-diagnostik-20261124/README.md) |
| [`evaluasi-2d-diagnostik-20261127/`](evaluasi-2d-diagnostik-20261127/README.md) | Diagnostik Tripod (`TAG #04`) & *Safety-Net* `T01–T09` (`2026-11-27`) | Arsip diagnostik & *safety-net* (`75.229` sesi sore): LDPL **MAE `10,662 m`** vs. Ruang Bebas **`1,464 m`** (`4` segmen 3-*port*) | [evaluasi-2d-diagnostik-20261127/README.md](evaluasi-2d-diagnostik-20261127/README.md) |
| [`validasi-tahap1-setup-proposed-20261202-20261203/`](validasi-tahap1-setup-proposed-20261202-20261203/README.md) | Survei Segitiga `L=3,00 m`, RF Cek 2, & `Tahap 1` (`2–3 Des 2026`) | **LULUS `Tahap 1`** (`A1↔A3 = 4,241 m`, `Mode 8/Miller-8/S0` + fase, `TAG #05` *part* baja `5,40–6,50 Hz/port`, `SD 0,19–0,87 dB`) | [validasi-tahap1-setup-proposed-20261202-20261203/README.md](validasi-tahap1-setup-proposed-20261202-20261203/README.md) |
| *(Direncanakan)* `evaluasi-2d/` | Validasi Final Akurasi & Presisi 2D | *Bundle 3-Antena Terkalibrasi Ulang* | — |

---
Kembali ke: [Dokumentasi Lapangan Utama (`field-documentation/README.md`)](../README.md)
