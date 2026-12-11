# Rancangan Usulan Revisi Setup Pre-Machining (PROPOSED)
### Penyesuaian Area `3,00×3,00 m`, URA4 di Lantai Bawah `A2`, Rute Kabel Lantai–Tiang, Elevasi `1,45 m` & *Downtilt* `30°` (`27 Nov – 1 Des 2026`)

> [!IMPORTANT]
> **Status Provenansi (`PROPOSED`)**: Dokumen ini merupakan **usulan rancangan eksperimen lapangan** pasca-bimbingan dosen pembimbing (**Pak Boby Mugi Pratama** dan **Pak Adi Mahmud Jaya Marindra**, `26 Nov 2026 WITA`) serta klarifikasi kendala fisik bengkel (`27 Nov 2026 WITA`). Rancangan ini **belum menggantikan** konfigurasi baseline `24 Nov 2026` di [`README.md`](../README.md) sampai seluruh parameter berhasil divalidasi melalui pengujian empiris baru (`Tahap 1` dan `Tahap 2`) serta kalibrasi ulang LDPL di hari yang sama (atau berselang maksimal 1 hari).

![Usulan Revisi Setup Pre-Machining 27 Nov 2026: Denah 2D 3,00x3,00 m dan Tampak Samping Z](../charts/setup_revisi_proposed_20261127.png)

---

## 1. Ringkasan Batasan Fisik & Arahan Pembimbing yang Diakomodasi

| Sumber Batasan / Masukan | Kondisi Baseline `24 Nov 2026` | Penyesuaian pada Rancangan Usulan (`PROPOSED`) |
| :--- | :--- | :--- |
| **Keselamatan Kaki Tripod & Jalur *Forklift*** | Antena di `x = 0,20 m` / `y = 6,80 m` terlalu mepet garis kuning `9 cm`; kaki tripod tinggi rawan menjorok keluar batas area operasional & tersenggol *forklift*. | Titik pusat seluruh tripod digeser **masuk `0,50 m`** dari garis tepi Barat & Utara (`x_ant ≥ 0,70 m`, `y_ant ≤ 6,30 m`) sehingga kaki tripod aktual (**`r = 0,50 m`** pada `A1/A2`, **`r = 0,55 m`** pada `A3`) tetap aman di dalam area (`buffer 15–20 cm`). |
| **URA4 di Lantai Bawah `A2` & Kabel Menyusur Lantai** | Diasumsikan 3 kabel `5 m` di udara; faktanya **Antena 2 (`Port 2`) = `3,00 m`**, **Antena 1 & 3 = `5,00 m`**, **URA4 diletakkan di lantai tepat bawah `A2`**, dan **kabel wajib menyusur lantai lalu naik tiang**. | Area observasi diset **`L = 3,00 m` (`3,00×3,00 m`)** dan tinggi antena **`z_ant = 1,45 m`**: kabel `3 m` (`A2`) naik vertikal `1,45 m` (**sisa `+1,55 m`**), sedangkan kabel `5 m` (`A1/A3`) menyusur lantai `3,00 m` + tiang `1,45 m` = `4,45 m` (**sisa `+0,55 m`**). |
| **Ketinggian Antena (`z`), *Downtilt*, & Hub Baja** | `z_ant = 0,60 m` datar (`0°`), menyebabkan sinar menyusur lantai beton dan mudah terhalang badan/*gear hub* baja (*`T07`/`T08`*). | Antena diseragamkan pada tinggi maksimal tripod **`z_ant = 1,45 m`** *(145 cm, sesuai batas tripod `A1/A2`; `A3` maks `150 cm` diturunkan ke `145 cm`)* dengan ***downtilt* `θ = 30°` (rentang `28°–32°`)** untuk `z_tag ≈ 0,30 m` ($\Delta h = 1{,}15\text{ m}$), selaras pemodelan *path loss* *backscatter* dan pengaruh pola radiasi terarah (**El-Absi dkk., 2020**; **Motroni, Buffi, & Nepa, 2021**). |
| **Arahan Pak Adi (`26 Nov 2026, 17:45 WITA`)** | Evaluasi `3,40×3,40 m` dengan kalibrasi LDPL berselang `7 hari` (`17 Nov` vs `24 Nov`). | Pastikan setup 3 antena mendeteksi seluruh titik uji di **`3,00×3,00 m`** (*tanpa mengecilkan lagi di bawah `3 m`*), variasikan **orientasi tag di atas *part***, lalu kalibrasi 1D + uji 2D di **hari sama (maks. jeda 1 hari)**. |
| **Kebijakan Penempatan Tag Target** | Tag sempat ditaruh di bibir flensa rendah tepat di samping *gear hub* (`part-tag-carrier-setup-01.jpg`), dan *tag carrier* berkawat hanya mengikuti kontur nyata baja. | **Tag ditempatkan di bagian paling atas dan terbuka pada kontur *part*** (`z_tag ≈ 0,30 m`, bebas bayangan punuk tengah) secara **alami (datar atau agak miring)**; di `Tahap 1` cukup uji **letak alami puncak terbuka vs. variasi hadap/miring natural *part*** tanpa alat bantu sudut kaku. |

---

## 2. Geometri Antena, Posisi URA4, dan Anggaran Kabel Lantai + Tiang (`L = 3,00 m`)

Seluruh perhitungan diverifikasi secara geometris dengan reader **Chainway URA4** (`+30 dBm`, `920–923 MHz`) di lantai tepat di bawah `Antena 2` pada `(x, y, z) = (0,70 m; 6,30 m; 0,00 m)` dan tiga antena **Ant-RC05** (`5 dBi` RHCP, spesifikasi resmi *datasheet* `HPBW 80°` horizontal `±40°` & `70°` vertikal `±35°`, `F/B ≥ 17 dB`) pada ketinggian **`z_ant = 1,45 m`** dengan kemiringan ***downtilt* `30°` (rentang `28°–32°`)**:

| Perangkat / Port | Koordinat Usulan $(x, y, z)$ | Azimut (`CCW` dari `+X`) | *Downtilt* $(\theta)$ | Panjang Kabel Riil | Jalur Lantai dari URA4 | Naik Tiang ($\Delta z$) | Total Rute (`Lantai + Tiang`) & Sisa |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Reader URA4** *(Lantai Bawah `A2`)* | `(0,70; 6,30; 0,00) m` | — | — | — | `0,00 m` | — | `0,00 m` |
| **Antena 1 (`Port 1`)** | **`(0,70; 3,30; 1,45) m`** | **`+45°`** *(Timur Laut)* | `30°` | **`5,00 m`** | `3,00 m` *(Selatan)* | `1,45 m` | **`4,45 m` → Sisa `+0,55 m`** |
| **Antena 2 (`Port 2`)** | **`(0,70; 6,30; 1,45) m`** | **`-45°`** *(Tenggara)* | `30°` | **`3,00 m`** | `0,00 m` | `1,45 m` | **`1,45 m` → Sisa `+1,55 m`** |
| **Antena 3 (`Port 3`)** | **`(3,70; 6,30; 1,45) m`** | **`225°`** *(Barat Daya)* | `30°` | **`5,00 m`** | `3,00 m` *(Timur)* | `1,45 m` | **`4,45 m` → Sisa `+0,55 m`** |

> [!NOTE]
> **Aturan Rute Kabel Lantai–Tiang**: Seluruh kabel koaksial dilakban rata mengikuti sisi lurus segitiga (`A2 → A1` dan `A2 → A3`, **tidak menggantung di udara**). Pada `L = 3,00 m` dan `z_ant = 1,45 m`, rute lurus lantai + tiang memakan `4,45 m` (**sisa `+0,55 m`** untuk radius tekuk konektor). Perbedaan redaman fisik kabel **`3,00 m` (Port 2)** vs **`5,00 m` (Port 1 & 3)** terserap otomatis ke parameter `(RSSI₀,ᵢ, nᵢ)` saat kalibrasi LDPL mandiri per port pada `Tahap 2`.

---

## 3. Verifikasi Cakupan Berkas Vertikal, Variasi *Downtilt*, & Titik Uji (`U01–U09`, `F1.00–F3.50`)

### 3.1 Profil Vertikal, Perkiraan Jangkauan, & Sensitivitas Variasi *Downtilt*
Dengan `z_ant = 1,45 m`, **`z_tag ≈ 0,30 m`** ($\Delta h = 1{,}15\text{ m}$), serta lebar berkas resmi **Ant-RC05** (`HPBW E = 70°` / `±35°` vertikal, `HPBW H = 80°` / `±40°` horizontal), batas *forward-link* realistis *boresight* tag *on-metal* di bengkel diperkirakan **`4,3–5,8 m`** pada **Antena 2 (`Port 2`, kabel `3 m`)** dan **`3,8–5,4 m`** *(lebih pendek `~7–12%` akibat tambahan `2 m` kabel)* pada **Antena 1 & 3 (`Port 1/3`, kabel `5 m`)**:

| Variasi *Downtilt* ($\theta$) | Tepi Dekat `-3 dB` ($d_{xy}$) | Titik *Boresight* ($d_{xy}$) | Linearitas LDPL `1,0–3,5 m` ($n=3$) | Implikasi Keterbacaan & Validitas Kalibrasi LDPL (`L = 3,00 m`) |
| :---: | :---: | :---: | :---: | :--- |
| **`0°`** *(datar)* | `1,64 m` | $\infty$ *(sejajar lantai)* | Non-monoton | **Tidak valid pada `z_ant = 1,45 m`**: `1,00 m` (`49,0°`) dan `1,50 m` (`37,5°`) keluar dari kerucut `-3 dB` sehingga RSSI justru naik saat menjauh. |
| **`15°–20°`** | `0,81–0,96 m` | `3,16–4,29 m` | Kurang stabil di jarak dekat | Hanya cocok untuk jarak `> 4 m`; pada `3,00×3,00 m` membuang berkas atas & meninggalkan sudut dekat `U01/U03/U07` (`0,57 m`) di luar `-3 dB`. |
| **`28°–32°` (utama, target `30°`)** | **`0,49–0,59 m`** *(`0,54 m` @ `30°`)* | **`1,84–2,16 m`** *(`1,99 m` @ `30°`)* | **Monoton di seluruh `1,00–3,50 m`** | **Optimal & seimbang**: pada `30°`, seluruh `U01–U09` (`0,57–3,68 m`) dan `F1.00–F3.50` (`49,0°` s.d. `18,2°`) masuk penuh di kerucut `-3 dB`, dan *boresight* **`1,99 m`** tepat mendekati `U05` (`2,12 m`). |
| **`45°`** | `0,20 m` | `1,15 m` | Monoton | Terlalu menukik: melemahkan pembacaan diagonal pojok terjauh `3,68 m`. |

1. Pada kondisi **Ant-RC05 (`HPBW H = 80°` / `±40°`)** dan ***downtilt* `30°`**, seluruh sudut grid `U01–U09` (`inset 0,40 m`) berada pada *off-azimut* maksimum `36,3°` (`≤ 40° H-plane`) dan jarak terdekat `0,57 m` (`≥ 0,54 m`).
2. Literatur *Gold Open Access* (**Pereira, 2025** `10.3390/s25082542`; **El-Absi dkk., 2020** `10.3390/s20143933`; **El-Absi dkk., 2023** `10.1109/ACCESS.2023.3317892`; **Motroni, Buffi, & Nepa, 2021** `10.1109/ACCESS.2021.3052316`) menjelaskan dua batas fisika penting pada kalibrasi **LDPL antena terarah *downtilt* berbasis jarak miring 3D ($d_{3\text{D}}$)**:
   - **Fisika *Backscatter* Dua Arah ($1/d^4$)**: Pada UHF RFID pasif (*reader* $\to$ *tag* $\to$ *reader*), peluruhan ruang bebas teoretis bersifat dua arah (**$\gamma = 2 n_{\text{1-arah}} = 4{,}0$** atau **`40 dB/dekade`**), sehingga baseline konvensional $n = 2{,}0$ (`20 dB/dekade`) harus dibedakan sebagai **baseline 1-arah** dan dianalisis berdampingan dengan **$\gamma = 4{,}0$**.
   - **Pola Penguatan *Off-Azimuth* ($2\Delta G_R(\phi)$) & *Clamping* 3D-ke-2D**: Kalibrasi 1D sepanjang *boresight* ($\phi = 0^\circ$) hanya menyerap variasi pola **elevasi** $G_R(\theta(d), 0)$ ke dalam $(\text{RSSI}_{0,i}, n_i)$, namun **tidak menyerap** pelemahan horizontal *off-azimuth* $2\Delta G_R(\phi)$ (**Shi dkk., 2019** `10.3390/s19040968`; **El-Absi dkk., 2020** `10.3390/s20143933`) yang secara parabolik mencapai `~ -4,93 dB` bolak-balik di sudut `±36,25°` (`U01/U03/U07/U09`) dan `~ -3,39 dB` di `±30,07°` (`U02/U04/U06/U08`). Selain itu, proyeksi $\hat{d}_{xy} = \sqrt{\max(0, \hat{d}_{3\text{D}}^2 - \Delta h^2)}$ akan terjepit (*clamping*) ke nol apabila $\hat{d}_{3\text{D}} < \Delta h$.

### 3.2 Matriks Titik Eksplorasi Grid `3×3` Masuk (`U01–U09`, `inset = 0,40 m`, `g = 1,10 m`)
Dengan *inset* `0,40 m` di dalam kotak `3,00 × 3,00 m`, ukuran kotak grid tetap `2,20 × 2,20 m` sehingga spasi antartitik **`g = 1,10 m`** menjaga syarat **Schyga dkk. (2022)** ($b < g/2$ untuk palet $1{,}00\text{ m}$ dengan $b = 0{,}50\text{ m} < 0{,}55\text{ m}$). Ditinjau dari *convex hull* segitiga jangkar (`A1–A2–A3`, garis hipotenusa $y - x = 2{,}60$, luas `4,50 m²` atau `4,95%` dari total bay `91,00 m²`), hanya `3/9` titik berada murni di dalam segitiga (`U01, U02, U04`), `3/9` di garis hipotenusa (`U03, U05, U07`), dan **`3/9` berada di luar *convex hull*** (`U06, U08, U09`) yang memiliki GDOP lebih tinggi pada trilaterasi LLS (**Bartoszek dkk., 2026** `10.3390/app16042142`):

| Kode Titik | Koordinat $(x, y)$ | Jarak Horizontal $d_{xy}$ `[A1, A2, A3]` | Jarak 3D $d_{3\text{D}}$ ($\Delta h = 1{,}25\text{ m}$, `Tahap 2`) | Sudut *Off-Azimut* Maks | Catatan Tujuan Pengujian |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **`U01`** | `(1,10; 5,90) m` | `[2,63; 0,57; 2,63] m` | `[2,91; 1,37; 2,91] m` | `36,3°` *(≤ 40° H-plane)* | Uji tepi berkas dekat `Antena 2` *(aman di `T01' = 1,50 m A2` `(1,761; 5,239)`)* |
| **`U02`** | `(2,20; 5,90) m` | `[3,00; 1,55; 1,55] m` | `[3,25; 1,99; 1,99] m` | `30,1°` | Uji paruh Utara antara `A2–A3` |
| **`U03`** | `(3,30; 5,90) m` | `[3,68; 2,63; 0,57] m` | `[3,88; 2,91; 1,37] m` | `36,3°` *(≤ 40° H-plane)* | Uji tepi berkas dekat `Antena 3` *(inset efektif `10–15 cm`)* |
| **`U04`** | `(1,10; 4,80) m` | `[1,55; 1,55; 3,00] m` | `[1,99; 1,99; 3,25] m` | `30,1°` | Uji sisi Barat antara `A1–A2` |
| **`U05`** | `(2,20; 4,80) m` | **`[2,12; 2,12; 2,12] m`** | **`[2,46; 2,46; 2,46] m`** | **`0,0°`** *(Pusat)* | **Pusat simetri & titik kunci orientasi `A2`-facing** |
| **`U06`** | `(3,30; 4,80) m` | `[3,00; 3,00; 1,55] m` | `[3,25; 3,25; 1,99] m` | `30,1°` | Uji sisi Timur searah hipotenusa |
| **`U07`** | `(1,10; 3,70) m` | `[0,57; 2,63; 3,68] m` | `[1,37; 2,91; 3,88] m` | `36,3°` *(≤ 40° H-plane)* | Re-verifikasi titik kritis setara `T07` (`24 Nov`) |
| **`U08`** | `(2,20; 3,70) m` | `[1,55; 3,00; 3,00] m` | `[1,99; 3,25; 3,25] m` | `30,1°` | Re-verifikasi titik kritis setara `T08` (`24 Nov`) |
| **`U09`** | `(3,30; 3,70) m` | `[2,63; 3,68; 2,63] m` | `[2,91; 3,88; 2,91] m` | `36,3°` *(≤ 40° H-plane)* | Sudut terluar Tenggara zona `3,00×3,00 m` |

### 3.3 Titik Kalibrasi 1D LDPL (`F1.00–F3.50`, Interval `0,25 m`) Sepanjang Sumbu `A_i → U05`
Pada segitiga `L = 3,00 m` (hipotenusa `A1 ↔ A3 = 4,243 m`), ditetapkan **`11` titik kalibrasi per antena (`33` titik total)** setiap **`0,25 m`** dari `1,00 m` hingga **`F3.50` (`3,50 m`)** agar berhenti aman **`0,743 m` di depan tripod lawan** (`A1`/`A3`). Pada sumbu berbagi `A1 ↔ A3`, `10` pasang titik berlawanan (`F1.00 A1 ↔ F3.25 A3`, dst.) berjarak memanjang hanya **`0,7 cm`** sehingga stiker **Biru (`A1`) wajib ditempel di sisi kiri garis** dan **Hijau (`A3`) di sisi kanan garis** *(tabel di bawah memakai acuan awal `Tahap 1` $\Delta h = 1{,}15\text{ m}$; untuk `Tahap 2` aktif $\Delta h = 1{,}25\text{ m}$, $d_{3\text{D}}$ bergeser ke `1,601–3,717 m`)*:

| Kode | $d_{xy}$ (m) | $d_{3\text{D}}$ (`Tahap 1`: $\Delta h = 1{,}15\text{ m}$) | Jalur `A1` (`+45°`, Biru) | Jalur `A2` (`-45°`, Merah) | Jalur `A3` (`225°`, Hijau) | Catatan Teknis |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`F1.00`** | `1,00` | **`1,524 m`** | `(1,41; 4,01)` | `(1,41; 5,59)` | `(2,99; 5,59)` | Sudut depresi `49,0°` (`+19,0°`), dalam `-3 dB`. |
| **`F1.25`** | `1,25` | **`1,699 m`** | `(1,58; 4,18)` | `(1,58; 5,42)` | `(2,82; 5,42)` | Sudut depresi `42,6°` (`+12,6°`). |
| **`F1.50`** | `1,50` | **`1,890 m`** | `(1,76; 4,36)` | `(1,76; 5,24)` | `(2,64; 5,24)` | Sudut depresi `37,5°` (`+7,5°`). |
| **`F1.75`** | `1,75` | **`2,094 m`** | `(1,94; 4,54)` | `(1,94; 5,06)` | `(2,46; 5,06)` | Sudut depresi `33,3°` (`+3,3°`). |
| **`F2.00`** | `2,00` | **`2,307 m`** | `(2,11; 4,71)` | `(2,11; 4,89)` | `(2,29; 4,89)` | Tepat di *boresight* (`29,9°`), dekat `U05` (`2,12 m`). |
| **`F2.25`** | `2,25` | **`2,527 m`** | `(2,29; 4,89)` | `(2,29; 4,71)` | `(2,11; 4,71)` | Tepat setelah `U05` (`+12,9 cm`), depresi `27,1°`. |
| **`F2.50`** | `2,50` | **`2,752 m`** | `(2,47; 5,07)` | `(2,47; 4,53)` | `(1,93; 4,53)` | Zona tengah linier (`24,7°`). |
| **`F2.75`** | `2,75` | **`2,981 m`** | `(2,64; 5,24)` | `(2,64; 4,36)` | `(1,76; 4,36)` | Zona tengah linier (`22,7°`). |
| **`F3.00`** | `3,00` | **`3,213 m`** | `(2,82; 5,42)` | `(2,82; 4,18)` | `(1,58; 4,18)` | Mencakup tepi non-diagonal `U01–U09` (`21,0°`). |
| **`F3.25`** | `3,25` | **`3,447 m`** | `(3,00; 5,60)` | `(3,00; 4,00)` | `(1,40; 4,00)` | Zona jauh terkalibrasi (`19,5°`). |
| **`F3.50`** | `3,50` | **`3,684 m`** | `(3,17; 5,77)` | `(3,17; 3,83)` | `(1,23; 3,83)` | Aman `0,74 m` di depan tripod lawan (`18,2°`). |

---

## 4. Prosedur Eksekusi Bertahap di Bengkel *Pre-Machining*

1. **Tahap 0 — Kebersihan Spektrum & Cek Kabel Pra-Uji (`WITA`)**:
   - Singkirkan seluruh tag lain (`TAG #10` dan tag kantor) jauh dari jangkauan Pre-Machining sehingga **hanya `TAG #05`** (`E280689400004035E34544F1`) yang aktif.
   - Jalankan **isolasi 50 cm 3-tag** untuk memastikan pemetaan `Port 1 ↔ Antena 1`, `Port 2 (3 m) ↔ Antena 2`, dan `Port 3 ↔ Antena 3` akurat serta *read rate* stabil (`~6,6–7,8 Hz`).
2. **Tahap 1 — Tuning Fisik, Variasi Orientasi Tag di Atas *Part*, & Batas Jangkauan (`Arahan Pak Adi`)**:
   - Atur `z_ant = 1,45 m` (`145 cm`) dan *downtilt* `30°` *(rentang toleransi `28°–32°`)*; arahkan satu kaki tripod pojok ke arah luar segitiga (`NW`, `SW`, `NE`) agar akses palet di `U01`, `U03`, dan `U07` tetap lega.
   - Pada **`U05 (2,20; 4,80)`** dan **`U07 (1,10; 3,70)`**, uji **2 kondisi peletakan alami *tag carrier* di kontur atas *part*** (`60 detik` per kondisi, mengikuti polarisasi melingkar RHCP Ant-RC05 tanpa memaksakan dudukan sudut kaku `90°`):
     - **Kondisi A (Puncak Terbuka Alami)**: *Tag carrier* diikat di permukaan atas paling terbuka dan tertinggi pada *part* (datar `~0°` atau agak miring alami mengikuti kontur baja, bebas bayangan *gear hub* tengah).
     - **Kondisi B (Variasi Hadap/Miring Alami *Part*)**: *Tag carrier* agak miring alami atau arah hadap *part* di atas palet diputar untuk memastikan tidak ada port yang mendadak drop ke `0 reads` (*mengulang kontrol kasus `T05a→T05b`*), lalu **kunci satu posisi pasang paling stabil** sebelum masuk `Tahap 2`.
   - Pastikan seluruh 9 titik `U01–U09` dan 33 titik `F1.00–F3.50` terbaca oleh ketiga antena sebelum mengunci parameter ke `Tahap 2`.
3. **Tahap 2 — Kalibrasi LDPL 3D & Pengujian Grid 2D di Hari Sama / Maksimal `+1 Hari`**:
   - Tanpa mengubah posisi fisik tripod, tinggi `1,45 m`, atau sudut *downtilt* `30°`, jalankan kalibrasi 1D **`F1.00–F3.50`** (`11` titik per antena, interval `0,25 m`, `60–90 detik` per titik ≈ `33–50 menit` total waktu diam) masing-masing port **dan** pengujian grid 2D **`U01–U09`** (`2,5–3 menit` per titik) pada **hari yang sama** *(atau maksimal berselang `1 hari` sesuai arahan Pak Adi)*.
   - Wajib lakukan *fitting* regresi OLS LDPL terhadap **jarak miring 3D ($d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$)**, lalu proyeksikan hasil inversi kembali ke bidang horizontal via $\hat{d}_{xy} = \sqrt{\max(0,\, \hat{d}_{3\text{D}}^2 - \Delta h^2)}$ sebelum masuk ke LLS 2D pada `calibration_bundle_field.json`.

> [!NOTE]
> **Amandemen Empiris `Tahap 2` Hari-1 (`4 Des 2026 WITA`) & Kepatuhan Spektrum**: Pada *part* baja aktif `Tahap 2`, elevasi aktual `TAG #05` adalah **`z_tag ≈ 0,20 m`** ($\Delta h = 1{,}25\text{ m}$, proyeksi *boresight* `30°` $= 2{,}165\text{ m}$, menggantikan `z_tag ≈ 0,30 m / Δh = 1,15 m` saat `Tahap 1`). Orientasi terkunci ditetapkan **sisi lebar `86 mm` menghadap `A2` (`-45°` bisektor)**, *hand pallet mover* baja wajib keluar bay sebelum jendela ukur bersih (`SD` turun `1,77 → 0,81 dB`), `EL-UHF-MT05` dilarang dilepas dari *part* baja (substitusi `2,75 m` bila `3,50 m` terhalang fisik), dan kalibrasi 1D diverifikasi sah per jangkar sambil menjaga ketiga *port* tetap memindai — lihat [`reports/stage2-1d-ldpl/README.md`](../reports/stage2-1d-ldpl/README.md). Selain itu, penggunaan `freq_mode = 8` (`902–928 MHz`, `+30,0 dBm`) dipertahankan khusus untuk kesinambungan riset diagnostik pra-produksi karena `0x3F` pada *firmware* URA4 memancarkan `923,75–924,75 MHz` (membutakan `P1/P2`), dengan catatan eksplisit wajib penyesuaian regulasi **KEPMEN KOMINFO No. 260 Tahun 2024** (`920–923 MHz`, batas *class permit* `≤ 26,02 dBm` EIRP) sebelum operasi industri permanen.

---

## 5. Keterkaitan Dokumen

- SOP pengukuran, penandaan titik, & instalasi langkah demi langkah (`8` ilustrasi): [`measurement-sop/README.md`](measurement-sop/README.md).
- Rangkuman diagnostik kondisi lama (`24 Nov 2026`): [`briefings/advisor-briefing-20261124.md`](../../../briefings/advisor-briefing-20261124.md) dan [`01-baseline-v1/reports/2d-diagnostic-20261124/README.md`](../../01-baseline-v1/reports/2d-diagnostic-20261124/README.md).
- Indeks Pengujian 02 Revised v2: [`campaigns/02-revised-v2/README.md`](../README.md) | Indeks Utama: [`field-documentation/README.md`](../../../README.md).
