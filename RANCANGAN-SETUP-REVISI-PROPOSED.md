# Rancangan Usulan Revisi Setup Pre-Machining (PROPOSED)
### Penyesuaian Area `3,00×3,00 m`, URA4 di Lantai Bawah `A2`, Rute Kabel Lantai–Tiang, Elevasi `1,65 m` & *Downtilt* `32°–35°` (`27 Nov 2026`)

> [!IMPORTANT]
> **Status Provenansi (`PROPOSED`)**: Dokumen ini merupakan **usulan rancangan eksperimen lapangan** pasca-bimbingan dosen pembimbing (**Pak Boby Mugi Pratama** dan **Pak Adi Mahmud Jaya Marindra**, `26 Nov 2026 WITA`) serta klarifikasi kendala fisik bengkel (`27 Nov 2026 WITA`). Rancangan ini **belum menggantikan** konfigurasi baseline `24 Nov 2026` di [`README.md`](README.md) sampai seluruh parameter berhasil divalidasi melalui pengujian empiris baru (`Tahap 1` dan `Tahap 2`) serta kalibrasi ulang LDPL di hari yang sama (atau berselang maksimal 1 hari).

![Usulan Revisi Setup Pre-Machining 27 Nov 2026: Denah 2D 3,00x3,00 m dan Tampak Samping Z](charts/setup_revisi_proposed_20261127.png)

---

## 1. Ringkasan Batasan Fisik & Arahan Pembimbing yang Diakomodasi

| Sumber Batasan / Masukan | Kondisi Baseline `24 Nov 2026` | Penyesuaian pada Rancangan Usulan (`PROPOSED`) |
| :--- | :--- | :--- |
| **Keselamatan Kaki Tripod & Jalur *Forklift*** | Antena di `x = 0,20 m` / `y = 6,80 m` terlalu mepet garis kuning `9 cm`; kaki tripod tinggi rawan menjorok keluar batas area operasional & tersenggol *forklift*. | Titik pusat seluruh tripod digeser **masuk `0,50 m`** dari garis tepi Barat & Utara (`x_ant ≥ 0,70 m`, `y_ant ≤ 6,30 m`) sehingga kaki tripod (`r ≤ 0,48 m`) tetap aman di dalam area. |
| **URA4 di Lantai Bawah `A2` & Kabel Menyusur Lantai** | Diasumsikan 3 kabel `5 m` di udara; faktanya **Antena 2 (`Port 2`) = `3,00 m`**, **Antena 1 & 3 = `5,00 m`**, **URA4 diletakkan di lantai tepat bawah `A2`**, dan **kabel wajib menyusur lantai lalu naik tiang**. | Area observasi diset **`L = 3,00 m` (`3,00×3,00 m`)** dan tinggi antena **`z_ant = 1,65 m`**: kabel `3 m` (`A2`) naik vertikal `1,65 m` (**sisa `+1,35 m`**), sedangkan kabel `5 m` (`A1/A3`) menyusur lantai `3,00 m` + tiang `1,65 m` = `4,65 m` (**sisa `+0,35 m`**). |
| **Ketinggian Antena (`z`), *Downtilt*, & Hub Baja** | `z_ant = 0,60 m` datar (`0°`), menyebabkan sinar menyusur lantai beton dan mudah terhalang badan/*gear hub* baja (*`T07`/`T08`*). | Antena dinaikkan ke **`z_ant = 1,65 m`** *(rentang eksplorasi `1,60–1,75 m`)* dengan ***downtilt* `θ = 32°–35°` (target `32°–33°`)** untuk `z_tag ≈ 0,30 m` ($\Delta h = 1{,}35\text{ m}$), selaras pola gudang logam (**Motroni dkk., 2021**; *Sensors* **2026**). |
| **Arahan Pak Adi (`26 Nov 2026, 17:45 WITA`)** | Evaluasi `3,40×3,40 m` dengan kalibrasi LDPL berselang `7 hari` (`17 Nov` vs `24 Nov`). | Pastikan setup 3 antena mendeteksi seluruh titik uji di **`3,00×3,00 m`** (*tanpa mengecilkan lagi di bawah `3 m`*), variasikan **orientasi tag di atas *part***, lalu kalibrasi 1D + uji 2D di **hari sama (maks. jeda 1 hari)**. |
| **Kebijakan Penempatan Tag Target** | Tag sempat ditaruh di bibir flensa rendah tepat di samping *gear hub* (`part-tag-carrier-setup-01.jpg`), dan *tag carrier* berkawat hanya mengikuti kontur nyata baja. | **Tag ditempatkan di bagian paling atas dan terbuka pada kontur *part*** (`z_tag ≈ 0,30 m`, bebas bayangan punuk tengah) secara **alami (datar atau agak miring)**; di `Tahap 1` cukup uji **letak alami puncak terbuka vs. variasi hadap/miring natural *part*** tanpa alat bantu sudut kaku. |

---

## 2. Geometri Antena, Posisi URA4, dan Anggaran Kabel Lantai + Tiang (`L = 3,00 m`)

Seluruh perhitungan diverifikasi secara geometris dengan reader **Chainway URA4** (`+30 dBm`, `920–923 MHz`) di lantai tepat di bawah `Antena 2` pada `(x, y, z) = (0,70 m; 6,30 m; 0,00 m)` dan tiga antena **Ant-RC05** (`5 dBi` RHCP, spesifikasi resmi *datasheet* `HPBW 80°` horizontal `±40°` & `70°` vertikal `±35°`, `F/B ≥ 17 dB`) pada ketinggian **`z_ant = 1,65 m`** dengan kemiringan ***downtilt* `32°–35°` (target `32°–33°`)**:

| Perangkat / Port | Koordinat Usulan $(x, y, z)$ | Azimut (`CCW` dari `+X`) | *Downtilt* $(\theta)$ | Panjang Kabel Riil | Jalur Lantai dari URA4 | Naik Tiang ($\Delta z$) | Total Rute (`Lantai + Tiang`) & Sisa |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Reader URA4** *(Lantai Bawah `A2`)* | `(0,70; 6,30; 0,00) m` | — | — | — | `0,00 m` | — | `0,00 m` |
| **Antena 1 (`Port 1`)** | **`(0,70; 3,30; 1,65) m`** | **`+45°`** *(Timur Laut)* | `32°–35°` | **`5,00 m`** | `3,00 m` *(Selatan)* | `1,65 m` | **`4,65 m` → Sisa `+0,35 m`** |
| **Antena 2 (`Port 2`)** | **`(0,70; 6,30; 1,65) m`** | **`-45°`** *(Tenggara)* | `32°–35°` | **`3,00 m`** | `0,00 m` | `1,65 m` | **`1,65 m` → Sisa `+1,35 m`** |
| **Antena 3 (`Port 3`)** | **`(3,70; 6,30; 1,65) m`** | **`225°`** *(Barat Daya)* | `32°–35°` | **`5,00 m`** | `3,00 m` *(Timur)* | `1,65 m` | **`4,65 m` → Sisa `+0,35 m`** |

> [!NOTE]
> **Aturan Rute Kabel Lantai–Tiang**: Seluruh kabel koaksial dilakban rata mengikuti sisi lurus segitiga (`A2 → A1` dan `A2 → A3`, **tidak menggantung di udara**). Pada `L = 3,00 m` dan `z_ant = 1,65 m`, rute lurus lantai + tiang memakan `4,65 m` (**sisa `+0,35 m`** untuk radius tekuk konektor; dapat diperlonggar ke `+0,40 m` bila `z_ant` diset `1,60 m`). Perbedaan redaman fisik kabel **`3,00 m` (Port 2)** vs **`5,00 m` (Port 1 & 3)** terserap otomatis ke parameter `(RSSI₀,ᵢ, nᵢ)` saat kalibrasi LDPL mandiri per port pada `Tahap 2`.

---

## 3. Verifikasi Cakupan Berkas Vertikal, Variasi *Downtilt*, & Titik Uji (`U01–U09`, `F1.00–F3.50`)

### 3.1 Profil Vertikal, Perkiraan Jangkauan, & Sensitivitas Variasi *Downtilt*
Dengan `z_ant = 1,65 m`, **`z_tag ≈ 0,30 m`** ($\Delta h = 1{,}35\text{ m}$), serta lebar berkas resmi **Ant-RC05** (`HPBW E = 70°` / `±35°` vertikal, `HPBW H = 80°` / `±40°` horizontal), batas *forward-link* realistis *boresight* tag *on-metal* di bengkel diperkirakan **`4,3–5,8 m`** pada **Antena 2 (`Port 2`, kabel `3 m`)** dan **`3,8–5,4 m`** *(lebih pendek `~7–12%` akibat tambahan `2 m` kabel)* pada **Antena 1 & 3 (`Port 1/3`, kabel `5 m`)**:

| Variasi *Downtilt* ($\theta$) | Tepi Dekat `-3 dB` ($d_{xy}$) | Titik *Boresight* ($d_{xy}$) | Linearitas LDPL `1,0–3,5 m` ($n=3$) | Implikasi Keterbacaan & Validitas Kalibrasi LDPL (`L = 3,00 m`) |
| :---: | :---: | :---: | :---: | :--- |
| **`0°`** *(datar)* | `1,93 m` | $\infty$ *(sejajar lantai)* | Non-monoton ($R^2 = 0{,}056$) | **Tidak valid pada `z_ant = 1,65 m`**: `1,0 m` (`53,5°`) dan `1,5 m` keluar jauh dari kerucut `-3 dB` sehingga RSSI justru naik saat menjauh. |
| **`15°–20°`** | `0,95–1,13 m` | `3,71–5,04 m` | Non-monoton ($R^2 = 0{,}67\text{--}0{,}83$) | Hanya cocok untuk jarak `> 4 m`; pada `3,00×3,00 m` membuang berkas atas & meninggalkan sudut dekat `U01/U03/U07` (`0,57 m`) di luar `-3 dB`. |
| **`28°–30°`** | `0,63–0,69 m` | `2,34–2,54 m` | Monoton ($R^2 = 0{,}94\text{--}0{,}95$) | Mendekati target, namun tepi dekat `-3 dB` (`0,63–0,69 m`) masih sedikit melewati sudut terdekat `0,57 m`. |
| **`32°–35°`** *(utama, target `32°–33°`)* | **`0,49–0,57 m`** | **`1,93–2,16 m`** *(tepat di `U05`)* | **Monoton ($R^2 = 0{,}965\text{--}0{,}976$)** | **Optimal & seimbang**: seluruh `U01–U09` (`0,57–3,68 m`) dan `F1.00–F3.50` masuk penuh di kerucut utama `-3 dB`, dan *boresight* **`32,47°`** tepat mengenai pusat `U05` (`2,12 m`). |
| **`45°`** | `0,24 m` | `1,35 m` | Monoton ($R^2 = 0{,}994$) | Terlalu menukik: melemahkan pembacaan diagonal pojok terjauh `3,68 m`. |

1. Pada kondisi **Ant-RC05 (`HPBW H = 80°` / `±40°`)** dan ***downtilt* `32°–35°`**, seluruh sudut grid `U01–U09` (`inset 0,40 m`) berada pada off-azimut maksimum `36,3°` (`≤ 40° H-plane`) dan jarak terdekat `0,57 m` (`≥ 0,49–0,57 m`).
2. Literatur *Gold Open Access* (**Shi dkk., 2019** `10.3390/s19040968`; **Motroni dkk., 2021** `10.3390/s21155183`; **Pereira, 2025** `10.3390/s25082542`; **Sun dkk., 2025/2026** `10.3390/s26010106`) menegaskan bahwa kalibrasi **LDPL pada antena terarah *downtilt* tetap valid** bila dilakukan pada sudut operasionalnya memakai **jarak miring 3D ($d_{3\text{D}}$)** agar penguatan pola antena $2 G_R(\theta, \phi)$ di dalam kerucut `-3 dB` tetap monoton dan terserap ke `(RSSI₀,ᵢ, nᵢ)`.

### 3.2 Matriks Titik Eksplorasi Grid `3×3` Masuk (`U01–U09`, `inset = 0,40 m`, `g = 1,10 m`)
Dengan *inset* `0,40 m` di dalam kotak `3,00 × 3,00 m`, ukuran kotak grid tetap `2,20 × 2,20 m` sehingga spasi antartitik **`g = 1,10 m`** menjaga syarat **Schyga dkk. (2022)** ($b < g/2$ untuk palet $1{,}00\text{ m}$ dengan $b = 0{,}50\text{ m} < 0{,}55\text{ m}$):

| Kode Titik | Koordinat $(x, y)$ | Jarak Horizontal $d_{xy}$ `[A1, A2, A3]` | Jarak 3D $d_{3\text{D}}$ ($\Delta h = 1{,}35\text{ m}$) | Sudut *Off-Azimut* Maks | Catatan Tujuan Pengujian |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **`U01`** | `(1,10; 5,90) m` | `[2,63; 0,57; 2,63] m` | `[2,96; 1,46; 2,96] m` | `36,3°` *(≤ 40° H-plane)* | Uji tepi berkas dekat `Antena 2` *(arah kaki A2 ke pojok NW)* |
| **`U02`** | `(2,20; 5,90) m` | `[3,00; 1,55; 1,55] m` | `[3,29; 2,06; 2,06] m` | `30,1°` | Uji paruh Utara antara `A2–A3` |
| **`U03`** | `(3,30; 5,90) m` | `[3,68; 2,63; 0,57] m` | `[3,92; 2,96; 1,46] m` | `36,3°` *(≤ 40° H-plane)* | Uji tepi berkas dekat `Antena 3` |
| **`U04`** | `(1,10; 4,80) m` | `[1,55; 1,55; 3,00] m` | `[2,06; 2,06; 3,29] m` | `30,1°` | Uji sisi Barat antara `A1–A2` |
| **`U05`** | `(2,20; 4,80) m` | **`[2,12; 2,12; 2,12] m`** | **`[2,51; 2,51; 2,51] m`** | **`0,0°`** *(Pusat)* | **Pusat simetri (`32,5°`) & titik uji variasi orientasi tag** |
| **`U06`** | `(3,30; 4,80) m` | `[3,00; 3,00; 1,55] m` | `[3,29; 3,29; 2,06] m` | `30,1°` | Uji sisi Timur searah hipotenusa |
| **`U07`** | `(1,10; 3,70) m` | `[0,57; 2,63; 3,68] m` | `[1,46; 2,96; 3,92] m` | `36,3°` *(≤ 40° H-plane)* | Re-verifikasi titik kritis setara `T07` (`24 Nov`) |
| **`U08`** | `(2,20; 3,70) m` | `[1,55; 3,00; 3,00] m` | `[2,06; 3,29; 3,29] m` | `30,1°` | Re-verifikasi titik kritis setara `T08` (`24 Nov`) |
| **`U09`** | `(3,30; 3,70) m` | `[2,63; 3,68; 2,63] m` | `[2,96; 3,92; 2,96] m` | `36,3°` *(≤ 40° H-plane)* | Sudut terluar Tenggara zona `3,00×3,00 m` |

### 3.3 Titik Kalibrasi 1D LDPL (`F1.00–F3.50`, Interval `0,25 m`) Sepanjang Sumbu `A_i → U05`
Pada segitiga `L = 3,00 m` (hipotenusa `A1 ↔ A3 = 4,243 m`), ditetapkan **`11` titik kalibrasi per antena (`33` titik total)** setiap **`0,25 m`** dari `1,00 m` hingga **`F3.50` (`3,50 m`)** agar berhenti aman **`0,743 m` di depan tripod lawan** (`A1`/`A3`). Pada sumbu berbagi `A1 ↔ A3`, `10` pasang titik berlawanan (`F1.00 A1 ↔ F3.25 A3`, dst.) berjarak memanjang hanya **`0,7 cm`** sehingga stiker **Biru (`A1`) wajib ditempel di sisi kiri garis** dan **Hijau (`A3`) di sisi kanan garis**:

| Kode | $d_{xy}$ (m) | $d_{3\text{D}}$ ($\Delta h = 1{,}35\text{ m}$) | Jalur `A1` (`+45°`, Biru) | Jalur `A2` (`-45°`, Merah) | Jalur `A3` (`225°`, Hijau) | Catatan Teknis |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`F1.00`** | `1,00` | **`1,680 m`** | `(1,41; 4,01)` | `(1,41; 5,59)` | `(2,99; 5,59)` | Sudut depresi `53,5°`, batas dekat `-3 dB`. |
| **`F1.25`** | `1,25` | **`1,840 m`** | `(1,58; 4,18)` | `(1,58; 5,42)` | `(2,82; 5,42)` | Sudut depresi `47,2°` (`+15,2°`). |
| **`F1.50`** | `1,50` | **`2,018 m`** | `(1,76; 4,36)` | `(1,76; 5,24)` | `(2,64; 5,24)` | Sudut depresi `42,0°` (`+10,0°`). |
| **`F1.75`** | `1,75` | **`2,210 m`** | `(1,94; 4,54)` | `(1,94; 5,06)` | `(2,46; 5,06)` | Sudut depresi `37,6°` (`+5,6°`). |
| **`F2.00`** | `2,00` | **`2,413 m`** | `(2,11; 4,71)` | `(2,11; 4,89)` | `(2,29; 4,89)` | Mendekati `U05` (`2,12 m`, berjarak `12,1 cm`). |
| **`F2.25`** | `2,25` | **`2,624 m`** | `(2,29; 4,89)` | `(2,29; 4,71)` | `(2,11; 4,71)` | Tepat setelah `U05` (`+12,9 cm`), depresi `31,0°`. |
| **`F2.50`** | `2,50` | **`2,841 m`** | `(2,47; 5,07)` | `(2,47; 4,53)` | `(1,93; 4,53)` | Zona tengah linier (`28,4°`). |
| **`F2.75`** | `2,75` | **`3,063 m`** | `(2,64; 5,24)` | `(2,64; 4,36)` | `(1,76; 4,36)` | Zona tengah linier (`26,1°`). |
| **`F3.00`** | `3,00` | **`3,290 m`** | `(2,82; 5,42)` | `(2,82; 4,18)` | `(1,58; 4,18)` | Mencakup seluruh tepi non-diagonal `U01–U09` (`3,29 m`). |
| **`F3.25`** | `3,25` | **`3,519 m`** | `(3,00; 5,60)` | `(3,00; 4,00)` | `(1,40; 4,00)` | Zona jauh terkalibrasi (`22,6°`). |
| **`F3.50`** | `3,50` | **`3,751 m`** | `(3,17; 5,77)` | `(3,17; 3,83)` | `(1,23; 3,83)` | Aman `0,74 m` di depan tripod lawan; mendekati `3,92 m`. |

---

## 4. Prosedur Eksekusi Bertahap di Bengkel *Pre-Machining*

1. **Tahap 0 — Kebersihan Spektrum & Cek Kabel Pra-Uji (`WITA`)**:
   - Singkirkan seluruh tag lain (`TAG #10` dan tag kantor) jauh dari jangkauan Pre-Machining sehingga **hanya `TAG #05`** (`E280689400004035E34544F1`) yang aktif.
   - Jalankan **isolasi 50 cm 3-tag** untuk memastikan pemetaan `Port 1 ↔ Antena 1`, `Port 2 (3 m) ↔ Antena 2`, dan `Port 3 ↔ Antena 3` akurat serta *read rate* stabil (`~6,6–7,8 Hz`).
2. **Tahap 1 — Tuning Fisik, Variasi Orientasi Tag di Atas *Part*, & Batas Jangkauan (`Arahan Pak Adi`)**:
   - Atur `z_ant = 1,65 m` dan *downtilt* `32°–35°` *(target `32°–33°`; rentang eksplorasi `z_ant = 1,60–1,75 m`)*; arahkan satu kaki tripod pojok ke arah luar segitiga (`NW`, `SW`, `NE`) agar akses palet di `U01`, `U03`, dan `U07` tetap lega.
   - Pada **`U05 (2,20; 4,80)`** dan **`U07 (1,10; 3,70)`**, uji **2 kondisi peletakan alami *tag carrier* di kontur atas *part*** (`60 detik` per kondisi, mengikuti polarisasi melingkar RHCP Ant-RC05 tanpa memaksakan dudukan sudut kaku `90°`):
     - **Kondisi A (Puncak Terbuka Alami)**: *Tag carrier* diikat di permukaan atas paling terbuka dan tertinggi pada *part* (datar `~0°` atau agak miring alami mengikuti kontur baja, bebas bayangan *gear hub* tengah).
     - **Kondisi B (Variasi Hadap/Miring Alami *Part*)**: *Tag carrier* agak miring alami atau arah hadap *part* di atas palet diputar untuk memastikan tidak ada port yang mendadak drop ke `0 reads` (*mengulang kontrol kasus `T05a→T05b`*), lalu **kunci satu posisi pasang paling stabil** sebelum masuk `Tahap 2`.
   - Pastikan seluruh 9 titik `U01–U09` dan 33 titik `F1.00–F3.50` terbaca oleh ketiga antena sebelum mengunci parameter ke `Tahap 2`.
3. **Tahap 2 — Kalibrasi LDPL 3D & Pengujian Grid 2D di Hari Sama / Maksimal `+1 Hari`**:
   - Tanpa mengubah posisi fisik tripod, tinggi `1,65 m`, atau sudut *downtilt*, jalankan kalibrasi 1D **`F1.00–F3.50`** (`11` titik per antena, interval `0,25 m`, `60–90 detik` per titik ≈ `33–50 menit` total waktu diam) masing-masing port **dan** pengujian grid 2D **`U01–U09`** (`2,5–3 menit` per titik) pada **hari yang sama** *(atau maksimal berselang `1 hari` sesuai arahan Pak Adi)*.
   - Wajib lakukan *fitting* regresi OLS LDPL terhadap **jarak miring 3D ($d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$)**, lalu proyeksikan hasil inversi kembali ke bidang horizontal via $\hat{d}_{xy} = \sqrt{\max(0,\, \hat{d}_{3\text{D}}^2 - \Delta h^2)}$ sebelum masuk ke LLS 2D pada `calibration_bundle_field.json`.

---

## 5. Keterkaitan Dokumen

- SOP pengukuran, penandaan titik, & instalasi langkah demi langkah (6 ilustrasi): [`sop-pengukuran-setup-proposed/README.md`](sop-pengukuran-setup-proposed/README.md).
- Rangkuman diagnostik kondisi lama (`24 Nov 2026`): [`RINGKASAN-ASISTENSI-DOSEN.md`](RINGKASAN-ASISTENSI-DOSEN.md) dan [`reports/evaluasi-2d-diagnostik-20261124/README.md`](reports/evaluasi-2d-diagnostik-20261124/README.md).
- Indeks utama dokumentasi lapangan: [`README.md`](README.md).
