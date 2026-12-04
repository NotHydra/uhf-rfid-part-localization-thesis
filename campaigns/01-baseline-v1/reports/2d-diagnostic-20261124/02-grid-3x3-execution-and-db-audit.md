# Subbab 02: Desain Grid Simetris `3×3`, Eksekusi `T01–T09`, dan Audit PostgreSQL

Subbab ini merangkum perancangan ulang tata letak titik uji 2D berbasis kendala keselamatan operasional *workshop* serta literatur *Gold Open Access*, verifikasi konektivitas pasca-mati listrik (*matlis*), eksekusi kronologis 9 titik `T01–T09` pada target **`TAG #05`**, serta audit baris per menit dari tabel PostgreSQL `rfid_raw_observations`.

---

## 1. Desain Ulang Grid Uji `3×3` di Dalam Zona Observasi `3,40 m × 3,40 m`

Rancangan awal 15 titik melintasi seluruh area `13,00 m × 7,00 m` tidak dapat dijalankan secara fisik karena menempati jalur lalu lintas aktif *forklift* ($x \ge 8{,}50\text{ m}$). Berdasarkan kebutuhan zona bebas gangguan operasional selebar **`3,40 m × 3,40 m`** (`x: 0,20–3,60 m`, `y: 3,40–6,80 m`) dan sintesis literatur ilmiah berlisensi terbuka ($\ge 2018$), ditetapkan grid bujur sangkar simetris **9 titik (`3×3`, jarak antartitik $g = 1{,}20\text{ m}$)**:

1. **Kepatuhan Kriteria Geometris Schyga *et al.* (2022) & ISO/IEC 18305**: Pedoman *T&E 4iLoc* (*Sensors*, 22(7), 2797) mensyaratkan penempatan titik pada grid rektangular berjarak $g$ seragam dengan toleransi spasial objek uji **$b < g/2$**. Untuk palet standar $1{,}00 \times 1{,}00\text{ m}$ ($b = 0{,}50\text{ m}$), spasi $g = 1{,}20\text{ m}$ ($g/2 = 0{,}60\text{ m} > 0{,}50\text{ m}$) menjamin nol tumpang tindih fisik antarposisi bersebelahan dan menekan autokorelasi *multipath* (sebaliknya, memaksakan 12 atau 15 titik dalam kotak `3,40 × 3,40 m` menyempitkan $g \le 0{,}90\text{ m}$ sehingga melanggar $b < g/2$).
2. **Jangkauan *Far-Field* & Liputan 3 Antena (Shi *et al.*, 2020; Pereira, 2025)**: Seluruh jarak radial terhadap ketiga antena berada dalam rentang **`0,71–4,10 m`**, melampaui batas medan jauh Fraunhofer ($d_{\text{far}} \approx 0{,}258\text{ m}$) sekaligus berada di dalam jangkauan tumpang tindih ketiga antena Ant-RC05.
3. **Simetri Pusat & Batas Berkas**: Titik tengah **`T05 (1,90; 5,10)`** berjarak identik **`2,40 m`** pada sudut tepat **`0°` *boresight*** dari Antena 1, 2, dan 3. Keempat sudut (`T01, T03, T07, T09`) menguji batas *half-power beamwidth* **`35°`**, sementara `T06, T08, T09` menguji paruh luar hipotenusa segitiga antena.

| Kode Titik | Koordinat Global $(x, y)$ | Jarak Meteran dari Pojok Antena 2 `(0,20; 6,80)` | Jarak Radial $[d_1, d_2, d_3]$ | Sudut *Off-Boresight* Maks | Zona Geometris |
| :---: | :---: | :--- | :---: | :---: | :--- |
| **`T01`** | `(0,70 m; 6,30 m)` | `0,50 m` kanan, `0,50 m` bawah *(diag `0,71 m`)* | `[2,94; 0,71; 2,94] m` | `35°` | Dalam Segitiga (Tepi Berkas) |
| **`T02`** | `(1,90 m; 6,30 m)` | `1,70 m` kanan, `0,50 m` bawah *(diag `1,77 m`)* | `[3,36; 1,77; 1,77] m` | `29°` | Dalam Segitiga |
| **`T03`** | `(3,10 m; 6,30 m)` | `2,90 m` kanan, `0,50 m` bawah *(diag `2,94 m`)* | `[4,10; 2,94; 0,71] m` | `35°` | Dalam Segitiga (Tepi Berkas) |
| **`T04`** | `(0,70 m; 5,10 m)` | `0,50 m` kanan, `1,70 m` bawah *(diag `1,77 m`)* | `[1,77; 1,77; 3,36] m` | `29°` | Dalam Segitiga |
| **`T05`** | `(1,90 m; 5,10 m)` | `1,70 m` kanan, `1,70 m` bawah *(diag `2,40 m`)* | `[2,40; 2,40; 2,40] m` | **`0°`** | **Pusat Simetri *Boresight*** |
| **`T06`** | `(3,10 m; 5,10 m)` | `2,90 m` kanan, `1,70 m` bawah *(diag `3,36 m`)* | `[3,36; 3,36; 1,77] m` | `29°` | Paruh Luar Hipotenusa |
| **`T07`** | `(0,70 m; 3,90 m)` | `0,50 m` kanan, `2,90 m` bawah *(diag `2,94 m`)* | `[0,71; 2,94; 4,10] m` | `35°` | Dalam Segitiga (Tepi Berkas) |
| **`T08`** | `(1,90 m; 3,90 m)` | `1,70 m` kanan, `2,90 m` bawah *(diag `3,36 m`)* | `[1,77; 3,36; 3,36] m` | `29°` | Paruh Luar Hipotenusa |
| **`T09`** | `(3,10 m; 3,90 m)` | `2,90 m` kanan, `2,90 m` bawah *(diag `4,10 m`)* | `[2,94; 4,10; 2,94] m` | `35°` | Paruh Luar (Tepi Berkas) |

![Peta Tata Letak Final Grid 9 Titik Simetris 3x3 Area Observasi Pre-Machining](../../charts/eval2d_diagnostik_20261124_grid_3x3.png)

---

## 2. Audit Konektivitas Pasca-Mati Listrik & Eksekusi Kronologis (`17:21–17:45 WITA`)

Pada pemeriksaan ulang pasca-pemadaman listrik (*matlis*) pukul `17:21–17:22 WITA`, **URA4 (`jaringan-lokal-ura4`)**, **Zebra TC21 (`jaringan-lokal-tc21`)**, dan **seluruh 8 kontainer Docker** terverifikasi sehat (`ingress`, `horizon`, `scheduler` bertahan `Up 2 hours` tanpa *crash* OOM; ingesti MQTT QoS 1 berjalan normal). Sebaliknya, komputer tepi eksternal `komputer-tepi-eksternal` (`jaringan-lokal-edge`) berada dalam keadaan *offline* karena menunggu tombol daya fisik pasca-matlis.

Pemindahan komponen baja pembawa **`TAG #05`** (`E280689400004035E34544F1`) dilakukan berurutan **`T01 → T04 → T07 → T08 → T09 → T02 → T05 → T03 → T06`**, sedangkan **`TAG #10`** (`E280689400004035E344D0F1`) tetap terpantau sebagai *background interference* terutama di `Port 3`:

| Urutan | Titik | Pemeriksaan *Live* (`WITA`) | `Port 1` (`TAG #05`, `30 dtk`) | `Port 2` (`TAG #05`, `30 dtk`) | `Port 3` (`TAG #05`, `30 dtk`) | *Background* `TAG #10` (`30 dtk`) | Status *Live* |
| :---: | :---: | :---: | :--- | :--- | :--- | :--- | :---: |
| 1 | **`T01`** | `17:23:56` / `17:24:37` | `0` | **`249–253`** (`8,30 Hz`, `-68,64` s.d. `-68,78 dBm`) | `0` | `P3`: `27–32` (`-69,90` s.d. `-70,15 dBm`) | `FAILED` |
| 2 | **`T04`** | `17:28:34` | **`139`** (`4,63 Hz`, `-76,86 dBm`) | **`236`** (`7,87 Hz`, `-76,75 dBm`) | `0` | `P3`: `76` (`2,53 Hz`, `-77,16 dBm`) | `FAILED` |
| 3 | **`T07`** | `17:30:41` | `0` *(meski `d₁ = 0,71 m`)* | **`15`** (`0,50 Hz`, `-80,59 dBm`) | `0` | `P3`: `41` (`1,37 Hz`, `-78,50 dBm`) | `FAILED` |
| 4 | **`T08`** | `17:32:32` | **`206`** (`6,87 Hz`, `-78,48 dBm`) | `0` | `0` | `P1`: `2`; `P3`: `31` (`-78,19 dBm`) | `FAILED` |
| 5 | **`T09`** | `17:35:40` | **`7`** (`0,23 Hz`, `-79,14 dBm`) | **`3`** (`0,10 Hz`, `-79,30 dBm`) | **`3`** (`0,10 Hz`, `-79,97 dBm`) | `P3`: `40` (`1,33 Hz`, `-78,24 dBm`) | `FAILED` |
| 6 | **`T02`** | `17:38:07` | `0` | **`8`** (`0,27 Hz`, `-80,00 dBm`) | **`84`** (`2,80 Hz`, `-78,11 dBm`) | `P3`: `33` (`1,10 Hz`, `-77,53 dBm`) | `FAILED` |
| 7 | **`T05`** | `17:39:37` | **`10`** (`0,33 Hz`, `-79,77 dBm`) | `0` *(dalam 30 dtk)* | **`4`** (`0,13 Hz`, `-77,45 dBm`) | `P3`: `79` (`2,63 Hz`, `-77,83 dBm`) | `FAILED` |
| 8 | **`T03`** | `17:41:42` | **`2`** (`0,07 Hz`, `-81,30 dBm`) | **`105`** (`3,50 Hz`, `-78,18 dBm`) | **`162`** (`5,40 Hz`, `-73,68 dBm`) | `P3`: `61` (`2,03 Hz`, `-76,83 dBm`) | `FAILED` |
| 9 | **`T06`** | `17:43:33` | **`10`** (`0,33 Hz`, `-80,12 dBm`) | **`3`** (`0,10 Hz`, `-80,73 dBm`) | **`67`** (`2,23 Hz`, `-77,96 dBm`) | `P1`: `1`; `P3`: `79` (`-77,38 dBm`) | `FAILED` |

---

## 3. Audit PostgreSQL Menit ke Menit (`17:22–17:45 WITA`)

Ekspor PostgreSQL [`raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv`](../../datasets/raw_eval2d_diagnostik_20261124_1722_1745_wita_tag05.csv) (`7.646` baris `TAG #05`: `P1 = 1.803`, `P2 = 4.341`, `P3 = 1.502`) dan [`raw_eval2d_diagnostik_20261124_1722_1745_wita_all_epcs.csv`](../../datasets/raw_eval2d_diagnostik_20261124_1722_1745_wita_all_epcs.csv) (`10.365` baris gabungan termasuk `2.719` baris `TAG #10`) membuktikan nol kehilangan data ingesti sepanjang sesi (`2.217` baris `FAILED` dan `0` `CURRENT` pada `rfid_coordinates_history` untuk `TAG #05`, plus `1.399 FAILED` untuk `TAG #10`):

| Menit (`WITA`) | `Port 1` | `Port 2` | `Port 3` | Rerata `P1` (`dBm`) | Rerata `P2` (`dBm`) | Rerata `P3` (`dBm`) | Konteks Titik Uji |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `17:22` | `75` | `373` | `5` | `-75,82` | `-75,17` | `-78,20` | Pra-penempatan / transisi ke `T01` |
| `17:23` | `8` | `521` | `0` | `-74,18` | `-69,35` | — | **`T01`** `(0,70; 6,30)` |
| `17:24` | `0` | `527` | `0` | — | `-68,92` | — | **`T01`** |
| `17:25` | `0` | `525` | `0` | — | `-68,66` | — | **`T01`** |
| `17:26` | `0` | `524` | `0` | — | `-68,91` | — | **`T01`** $\rightarrow$ pindah |
| `17:27` | `149` | `498` | `1` | `-76,85` | `-73,41` | `-70,90` | Pindah $\rightarrow$ **`T04`** `(0,70; 5,10)` |
| `17:28` | `299` | `499` | `0` | `-76,84` | `-76,72` | — | **`T04`** |
| `17:29` | `195` | `341` | `2` | `-77,52` | `-77,13` | `-78,10` | **`T04`** $\rightarrow$ pindah |
| `17:30` | `0` | `31` | `0` | — | `-80,16` | — | **`T07`** `(0,70; 3,90)` |
| `17:31` | `130` | `22` | `0` | `-77,72` | `-79,30` | — | **`T07`** $\rightarrow$ transisi **`T08`** |
| `17:32` | `433` | `0` | `0` | `-78,46` | — | — | **`T08`** `(1,90; 3,90)` |
| `17:33` | `274` | `22` | `1` | `-78,24` | `-79,20` | `-79,00` | **`T08`** $\rightarrow$ pindah |
| `17:34` | `67` | `13` | `1` | `-78,46` | `-79,64` | `-78,50` | Pindah $\rightarrow$ **`T09`** `(3,10; 3,90)` |
| `17:35` | `38` | `4` | `3` | `-79,31` | `-79,80` | `-79,97` | **`T09`** *(ketiga port aktif dalam 1 menit)* |
| `17:36` | `15` | `22` | `112` | `-79,09` | `-79,16` | `-77,76` | **`T09`** $\rightarrow$ transisi **`T02`** |
| `17:37` | `0` | `15` | `189` | — | `-80,15` | `-77,98` | **`T02`** `(1,90; 6,30)` |
| `17:38` | `0` | `10` | `193` | — | `-78,80` | `-77,84` | **`T02`** |
| `17:39` | `26` | `8` | `10` | `-79,30` | `-77,76` | `-78,61` | **`T05`** `(1,90; 5,10)` *(3 port serempak per menit)* |
| `17:40` | `29` | `10` | `17` | `-78,61` | `-79,03` | `-78,45` | **`T05`** *(3 port serempak per menit)* |
| `17:41` | `2` | `214` | `311` | `-81,30` | `-78,14` | `-74,31` | **`T03`** `(3,10; 6,30)` *(3 port serempak per menit)* |
| `17:42` | `6` | `159` | `300` | `-79,20` | `-78,66` | `-74,47` | **`T03`** *(3 port serempak per menit)* |
| `17:43` | `25` | `3` | `148` | `-80,55` | `-80,73` | `-78,15` | **`T06`** `(3,10; 5,10)` *(3 port serempak per menit)* |
| `17:44` | `24` | `0` | `135` | `-81,35` | — | `-78,11` | **`T06`** / pembongkaran |
| `17:45` | `8` | `0` | `74` | `-79,10` | — | `-77,91` | Ekor sesi (`17:45:30 WITA`) |

![Timeline RSSI Mentah TAG #05 pada Eksekusi Diagnostik 9 Titik Grid 3x3](../../charts/eval2d_diagnostik_20261124_timeline_rssi.png)
