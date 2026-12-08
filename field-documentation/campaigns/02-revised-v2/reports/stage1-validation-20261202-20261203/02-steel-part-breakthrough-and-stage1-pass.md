# 02 — Terobosan *Ground-Plane* Baja & Validasi Cakupan Sudut `Tahap 1` (`2–3 Desember 2026`)

Subbab ini mendokumentasikan pembuktian *ground-plane* *part* baja pada sore **2 Desember 2026 (`17:24–17:36 WITA`)** serta matriks lengkap uji cepat cakupan sudut dan sensitivitas *yaw* `Tahap 1` pada **3 Desember 2026 (`11:26–12:03 WITA`)** menggunakan **`TAG #05`** (`E280689400004035E34544F1`) datar (`+Z` menghadap ke atas) pada *part* baja nyata (`z_tag ≈ 0,30 m`, $\Delta h = 1{,}15\text{ m}$).

---

## 1. Terobosan *Ground-Plane* *Part* Baja (`2 Desember 2026, 17:24 – 17:36 WITA`)

Mengembalikan *tag* *on-metal* ke atas bidang pantul *part* baja nyata (menggantikan lantai beton dan dudukan non-logam) langsung menghilangkan ketimpangan 3-*port* dan menurunkan standar deviasi RSSI hingga `0,32–0,34 dB`, konsisten dengan prinsip elektromagnetik antena *patch*/*PIFA* *on-metal* yang memanfaatkan bidang logam sebagai *ground plane* pemulih resonansi (**Byondi & Chung, 2019** `10.3390/s19245460`):

| Rentang Waktu (`WITA`, Inklusif) | Kondisi Penempatan `TAG #05` (`z ≈ 30 cm`) | `Port 1 (A1)` | `Port 2 (A2)` | `Port 3 (A3)` | Temuan Empiris (Audit CSV Penuh) |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `17:27:10–17:27:39`<br>(`30 dtk`) | Datar `+Z` di puncak tengah *part* baja (sisi panjang ke `A2`) | `192` (`64/64/64`)<br>(`-76,02 dBm`, `SD 0,29`) | `192` (`64/64/64`)<br>(`-76,71 dBm`, `SD 0,28`) | `193` (`64/64/65`)<br>(`-76,54 dBm`, `SD 0,29`) | **Paritas instan `6,4 Hz/port`** serempak di ketiga antena. |
| `17:27:10–17:29:35`<br>(`146 dtk`) | Uji statis berkelanjutan pada titik yang sama | **`935`**<br>(`-75,90 dBm`, `SD 0,50`) | **`935`**<br>(`-76,45 dBm`, `SD 0,76`) | **`937`**<br>(`-76,30 dBm`, `SD 0,71`) | Sebaran antar-antena **`< 0,6 dB`** dan `SD 0,50–0,76 dB` selama `2,4` menit. |
| `17:33:20–17:33:57`<br>(`38 dtk`) | Digeser ke titik lain di permukaan *part* baja | **`241`**<br>(`-75,21 dBm`, `SD 0,32`) | **`240`**<br>(`-75,86 dBm`, `SD 0,34`) | **`240`**<br>(`-75,24 dBm`, `SD 0,34`) | RSSI menguat dan fluktuasi menyempit menjadi **`SD 0,32–0,34 dB`**. |
| `17:34:25–17:34:46`<br>(`22 dtk`) | Orientasi *yaw* diputar sengaja pada bidang horizontal | `137`<br>(`-73,33 dBm`, `SD 1,15`) | `28`<br>(`-74,86 dBm`, `SD 2,52`) | `3` → **`0`**<br>(`-76,47 dBm`, `SD 1,39`) | Membuktikan rotasi *yaw* menggeser penguatan ke `A1` dan memutus `A3` pasca `17:34:31`. |
| `17:35:40–17:35:52`<br>(`13 dtk`) | Orientasi *yaw* dikembalikan ke posisi seimbang | **`84`**<br>(`-75,79 dBm`, `SD 0,29`) | **`83`**<br>(`-76,47 dBm`, `SD 0,31`) | **`84`**<br>(`-76,01 dBm`, `SD 0,32`) | **Pemulihan 100% reproduksibel** kembali ke paritas penuh `64/64/65` per `10 dtk`. |

![Terobosan Ground-Plane Part Baja TAG #05: Paritas 6,4 Hz per Port dan Pemulihan Yaw 100%](../../charts/validasi_tahap1_20261202_terobosan_part_baja_tag05.png)

![Timeline Kronologis Terobosan Part Baja TAG #05 2 Des 2026](../../charts/stage1-analytics/tahap1_20261202_steel_part_timeline_rssi.png)

![Boxplot Distribusi RSSI 3-Port Part Baja TAG #05 2 Des 2026](../../charts/stage1-analytics/tahap1_20261202_steel_part_rssi_boxplot.png)

---

## 2. Validasi Cakupan Sudut & Sensitivitas *Yaw* `Tahap 1` (`3 Desember 2026, 11:26 – 12:03 WITA`)

Seluruh metrik pada `3 Desember 2026` dihitung ulang secara reproduksibel langsung dari berkas CSV lengkap [`raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv`](../../datasets/raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv) pada jendela inklusif `20 dtk` (`30 dtk` untuk uji tengah awal) bebas jeda *batch* MQTT, lalu dievaluasi terhadap ambang kelulusan `Tahap 1` (`≥ 2–3 Hz` dan rata-rata `> -79 dBm` serempak pada 3 *port*). Seluruh uji mengacu pada titik grid **`PROPOSED` `U01–U09`** (disebut verbal `T01/T03/T05/T07/T09` saat uji lapangan) dengan permukaan atas tag `+Z` selalu datar menghadap ke atas di atas *part* baja (`sisi lebar = ~86 mm`, `sisi gak lebar/sempit = ~25 mm`; lihat skematik visual per langkah di [`03-step-schematics-catalog.md`](03-step-schematics-catalog.md)):

| Jendela (`WITA`, Inklusif) | Lokasi `PROPOSED` & Orientasi *Yaw* `TAG #05` (`+Z` ke Atas) | `Port 1 (A1)`<br>`reads / Hz / dBm (SD)` | `Port 2 (A2)`<br>`reads / Hz / dBm (SD)` | `Port 3 (A3)`<br>`reads / Hz / dBm (SD)` | Status `Tahap 1` & Catatan |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `11:26:00–11:26:29` (`30 dtk`) | **Tengah area `U05 (2,20; 4,80)`** | `168 / 5,60 / -73,73 (0,93)` | `132 / 4,40 / -74,60 (0,52)` | `191 / 6,37 / -73,03 (1,35)` | **LULUS** (`TAG #10`: `8` baris). |
| `11:28:47–11:29:06` (`20 dtk`) | **Pojok tanpa antena `U09 (3,30; 3,70)`** (sisi lebar ke `A2`) | **`108 / 5,40 / -75,84 (0,71)`** | **`122 / 6,10 / -75,74 (0,51)`** | **`109 / 5,45 / -75,61 (0,42)`** | **LULUS** (`TAG #10`: `1`; `SD ≤ 0,71 dB`). |
| `11:30:41–11:31:00` (`20 dtk`) | Titik `U09` sama; **sisi sempit (`25 mm`) ke `A2`** | `34 / 1,70 / -79,12 (0,71)` | **`0 / 0,00 / —`** | `44 / 2,20 / -79,27 (0,67)` | **Uji *Null***: sisi sempit memutus `Port 2` total. |
| `11:32:48–11:33:07` (`20 dtk`) | **Dekat `U09` (`T09` verbal)** sebelum penyesuaian *yaw* | `129 / 6,45 / -78,44 (0,86)` | **`0 / 0,00 / —`** | `27 / 1,35 / -78,78 (0,73)` | **Sensitif *Yaw***: `Port 2` putus saat salah *yaw* di pojok jauh. |
| `11:35:56–11:36:15` (`20 dtk`) | **`U09` (`~10–15 cm` dari `U09`)** pasca-main *yaw* | `108 / 5,40 / -77,28 (1,35)` | `9 / 0,45 / -78,17 (1,96)` | `7 / 0,35 / -79,09 (1,63)` | **Tebing Sensitivitas**: `3/3` terdeteksi di batas `-78/-79 dBm`. |
| `11:39:22–11:39:41` (`20 dtk`) | **`U07 (1,10; 3,70)` (`T07` verbal)**: sisi sempit ke `A1` | `116 / 5,80 / -70,92 (2,53)` | `107 / 5,35 / -75,67 (2,52)` | `29 / 1,45 / -76,00 (1,94)` | **Parsial**: `SD` tinggi (`1,94–2,53 dB`), `Port 3 < 2 Hz`. |
| **`11:41:15–11:41:34`** (`20 dtk`) | **`U07` (`T07` verbal)**: **sisi lebar (`86 mm`) ke `A1`** | **`125 / 6,25 / -72,19 (1,23)`** | **`124 / 6,20 / -72,71 (0,63)`** | **`124 / 6,20 / -73,59 (1,45)`** | **LULUS**: simetri penuh **`125/124/124`** (`+2,4–3,0 dB`). |
| `11:43:19–11:43:38` (`20 dtk`) | **`U07` dikembalikan** sisi sempit ke `A1` (A-B-A) | `126 / 6,30 / -67,18 (2,98)` | `38 / 1,90 / -73,55 (3,54)` | `25 / 1,25 / -72,77 (0,63)` | **Konfirmasi A-B-A**: `P2/P3` langsung anjlok kembali. |
| `11:44:58–11:45:17` (`20 dtk`) | **`U07` lanjutan** sisi sempit ke `A1` | `144 / 7,20 / -67,51 (1,10)` | `12 / 0,60 / -70,59 (4,41)` | **`3 / 0,15 / -69,20 (0,78)`** | **Konfirmasi *Dropout***: `Port 3` mati pasca `11:45:04`. |
| `11:47:41–11:48:00` (`20 dtk`) | **`U01 (1,10; 5,90)` (`T01` verbal, *inset* `0,40 m`)** | **`0 / 0,00 / —`** | `93 / 4,65 / -76,89 (0,52)` | **`0 / 0,00 / —`** | ***Blind Spot***: `inset 0,40 m` (`36,3°`) di tepi berkas `A1/A3`. |
| `11:48:15–11:48:34` (`20 dtk`) | **`U01` (`T01` verbal)**, sisi lebar (`86 mm`) ke Utara | **`0 / 0,00 / —`** | `83 / 4,15 / -76,04 (0,36)` | **`0 / 0,00 / —`** | ***Blind Spot*** tetap terjadi tepat di `U01` (`inset 0,40 m`). |
| `11:53:30–11:53:49` (`20 dtk`) | **Geser `~20–25 cm` dari `U01` ke arah `U05`** | `89 / 4,45 / -73,54 (1,60)` | `88 / 4,40 / -69,01 (1,93)` | `58 / 2,90 / -77,27 (2,45)` | **LULUS**: *inset* efektif `~0,55–0,60 m` masuk irisan 3 berkas. |
| `11:54:17–11:54:36` (`20 dtk`) | Posisi masuk `U01`, **sisi lebar (`86 mm`) ke Utara** | `98 / 4,90 / -74,20 (1,75)` | `98 / 4,90 / -68,80 (2,46)` | `75 / 3,75 / -75,21 (2,06)` | **LULUS**: keseimbangan menguat di semua *port*. |
| **`11:55:57–11:56:16`** (`20 dtk`) | Posisi masuk `U01` tenang (tanpa gerak, lebar ke Utara) | **`129 / 6,45 / -72,72 (0,22)`** | **`130 / 6,50 / -72,33 (0,19)`** | **`130 / 6,50 / -73,13 (0,20)`** | **LULUS OPTIMAL**: **`129/130/130`** (`0` `TAG #10`), `SD 0,19–0,22 dB`. |
| **`12:01:23–12:01:42`** (`20 dtk`) | **Geser `~10–15 cm` dari `U03 (3,30; 5,90)` ke arah `U05`** | **`128 / 6,40 / -76,74 (0,36)`** | **`127 / 6,35 / -76,95 (0,35)`** | **`126 / 6,30 / -77,06 (0,37)`** | **LULUS**: `0` `TAG #10`, `SD 0,35–0,37 dB`. |
| **`12:02:20–12:02:39`** (`20 dtk`) | **Posisi masuk `U03`** (sempit `~247°` kiri `A1`, lebar `~157°` kiri `A2`) | **`128 / 6,40 / -77,73 (0,84)`** | **`126 / 6,30 / -77,92 (0,87)`** | **`112 / 5,60 / -78,00 (0,79)`** | **LULUS FINAL**: sudut ortogonal `90°`, seluruh sudut `≥ 5,40 Hz`. |

![Validasi Tahap 1 Setup PROPOSED 3 Des 2026: Laju Baca dan RSSI per Port pada Seluruh Sudut Uji](../../charts/validasi_tahap1_20261203_cakupan_sudut_dan_orientasi.png)

![Full Timeline Kronologis RSSI Uji Cakupan Sudut Tahap 1 3 Des 2026](../../charts/stage1-analytics/tahap1_20261203_full_timeline_rssi.png)

![Boxplot Distribusi RSSI 3-Port Kondisi Uji Sudut Kunci Tahap 1 3 Des 2026](../../charts/stage1-analytics/tahap1_20261203_corner_tests_rssi_boxplot.png)

![Pengujian Titik Sudut Tahap 1: Laju Baca 3-Port pada 16 Kondisi Uji](../../charts/stage1-analytics/tahap1_20261203_corner_tests_read_rate.png)

---

## 3. Empat Aturan Operasional Terkunci untuk Eksekusi `Tahap 2`

1. **Wajib *Ground-Plane* *Part* Baja Nyata (`z ≈ 0,30 m`)**: Kalibrasi 1D (`F1.00–F3.50`) dan evaluasi 2D (`U01–U09`) wajib menggunakan `TAG #05` datar (`+Z`) di atas *part* baja operasional—tidak boleh di lantai beton (`0/7` multi-*port*) maupun dudukan non-logam (rentan putus `Port 2`).
2. **Disiplin Orientasi *Yaw* Konstan (Bukti Eksperimental Terkendali Orientasi)**: Pertahankan permukaan lebar *tag* menghadap arah array antena/Utara pada uji terstandar (hindari menghadapkan sisi sempit `25 mm` ke `A1` atau `A2`, yang terbukti menurunkan laju baca menjadi `0–0,15 Hz` akibat anisotropi pola E-plane/H-plane *patch* linier ditambah rugi ketidaksesuaian polarisasi bolak-balik `~6 dB` terhadap `Ant-RC05` RHCP; **Althobaiti dkk., 2020** `10.1109/ACCESS.2020.2999256`). Karena pengiriman forklift nyata menghasilkan sudut acak, sesi Senin (`7 Des`) wajib menyertakan mini-uji sensitivitas *yaw* acak (`0°/45°/90°/135°`) untuk membatasi klaim validitas bengkel secara jujur.
3. **Batas *Inset* Efektif Sudut Dekat (`U01` & `U03`)**: Tepat di `U01` (*inset* `0,40 m`, `36,3°` *off-azimut*), `Port 1` dan `Port 3` masih `0` *reads* sampai *part* digeser masuk `~20–25 cm` (*inset* efektif `~0,55–0,60 m` → `129/130/130`, `SD 0,19–0,22 dB`), dan `U03` memerlukan geser masuk `~10–15 cm` (`128/127/126`) — memvalidasi secara empiris opsi *fallback* SOP `Langkah 6` (*geser inset grid ke ~0,55 m*).
4. **Sterilisasi *Stray Tag* (`TAG #10`)**: Sepanjang `3 Desember 2026` (`11:04–12:04 WITA`), `TAG #10` (`E280689400004035E344D0F1`) masih terekam `6.532` baris (`20,9%` total `31.294` observasi) dan wajib disingkirkan jauh ke luar bay sebelum perekaman dataset `Tahap 2` dimulai.

---
Dataset terkait: [`raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv`](../../datasets/raw_validasi_tahap1_20261202_1129_1741_wita_tag05_part.csv) | [`raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv`](../../datasets/raw_validasi_tahap1_20261203_1104_1204_wita_tag05_part.csv) | [`raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv`](../../datasets/raw_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv) | [`hist_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv`](../../datasets/hist_validasi_tahap1_20261203_1104_1204_wita_all_epcs.csv)  
Sebelumnya: [`01-laser-triangle-survey-and-rf-cek2.md`](01-laser-triangle-survey-and-rf-cek2.md) | Lanjut ke: [`03-step-schematics-catalog.md`](03-step-schematics-catalog.md) | Indeks: [`README.md`](README.md)
