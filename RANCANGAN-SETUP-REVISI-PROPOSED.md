# Rancangan Usulan Revisi Setup Pre-Machining (PROPOSED)
### Penyesuaian Geometri Aman Tripod, Reader di Luar Area, Elevasi & *Downtilt* Antena, serta Protokol Uji Jangkauan (`27 Nov 2026`)

> [!IMPORTANT]
> **Status Provenansi (`PROPOSED`)**: Dokumen ini merupakan **usulan rancangan eksperimen lapangan** pasca-bimbingan dosen pembimbing (**Pak Boby Mugi Pratama** dan **Pak Adi Mahmud Jaya Marindra**, `26 Nov 2026 WITA`) serta klarifikasi kendala fisik bengkel (`27 Nov 2026 WITA`). Rancangan ini **belum menggantikan** konfigurasi baseline `24 Nov 2026` di [`README.md`](README.md) sampai seluruh parameter berhasil divalidasi melalui pengujian empiris baru (`Tahap 1` dan `Tahap 2`) serta kalibrasi ulang LDPL di hari yang sama (atau berselang maksimal 1 hari).

![Usulan Revisi Setup Pre-Machining 27 Nov 2026: Denah 2D Aman dan Tampak Samping Z](charts/setup_revisi_proposed_20261127.png)

---

## 1. Ringkasan Batasan Fisik & Arahan Pembimbing yang Diakomodasi

| Sumber Batasan / Masukan | Kondisi Baseline `24 Nov 2026` | Penyesuaian pada Rancangan Usulan (`PROPOSED`) |
| :--- | :--- | :--- |
| **Keselamatan Kaki Tripod & Jalur *Forklift*** | Antena di `x = 0,20 m` / `y = 6,80 m` terlalu mepet garis kuning `9 cm`; kaki tripod tinggi rawan menjorok keluar batas area operasional & tersenggol *forklift*. | Titik pusat seluruh tripod digeser **masuk `0,50 m`** dari garis tepi Barat & Utara (`x_ant ≥ 0,70 m`, `y_ant ≤ 6,30 m`) sehingga kaki tripod (`r ≤ 0,48 m`) tetap aman di dalam area. |
| **Panjang Kabel Riil & Posisi Reader URA4** | Diasumsikan 3 kabel `5 m` seragam; faktanya **Antena 2 (`Port 2`) = `3,00 m`**, **Antena 1 & 3 = `5,00 m`**, dan **URA4 tidak boleh berada di dalam area observasi**. | **URA4** dipasang di luar kotak observasi pada **kolom pojok Barat Laut `(0,20; 6,80)` tinggi `z = 1,10 m`**; spasi segitiga disesuaikan ke **`L = 3,20 m`** dengan sisa kelonggaran kabel terkontrol. |
| **Ketinggian Antena (`z`), *Downtilt*, & Hub Baja** | `z_ant = 0,60 m` datar (`0°`), menyebabkan sinar menyusur lantai beton dan mudah terhalang badan/*gear hub* baja (*`T07`/`T08`*). | Antena dinaikkan ke **`z_ant = 1,75 m`** *(rentang uji `1,65–1,85 m`)* dengan ***downtilt* `θ = 30°–33°`** (menyesuaikan tinggi tag `z_tag ≈ 0,30 m`, $\Delta h = 1{,}45\text{ m}$), selaras pola gudang logam (**Motroni dkk., 2021**; *Sensors* **2026**). |
| **Arahan Pak Adi (`26 Nov 2026, 17:45 WITA`)** | Evaluasi awal terpusat pada `3,40×3,40 m` saja dengan kalibrasi LDPL berselang `7 hari` (`17 Nov` vs `24 Nov`). | **Jangan terburu-buru mengecilkan area**: lakukan tuning tinggi/*tilt*/posisi untuk memetakan **batas jangkauan riil** dulu, variasikan **orientasi tag di atas *part***, lalu kalibrasi LDPL + uji 2D di **hari sama (maks. jeda 1 hari)**. |
| **Kebijakan Penempatan Tag Target** | Tag sempat ditaruh di tepi/bibir *part* rendah di samping *gear hub* (`part-tag-carrier-setup-01.jpg`). | **Tag wajib selalu berada di bagian paling atas dan terbuka pada *part*** (`z_tag ≈ 0,30 m`), lalu diuji dalam variasi orientasi (`0° datar`, `30°–45° miring`, `90° berdiri`). |

---

## 2. Geometri Antena, Posisi URA4, dan Anggaran Panjang Kabel (`L = 3,20 m`)

Seluruh perhitungan diverifikasi secara geometris menggunakan reader **Chainway URA4** (`+30 dBm`, `920–923 MHz`) di tiang pojok luar area pada `(x, y, z) = (0,20 m; 6,80 m; 1,10 m)` dan tiga antena **Ant-RC05** (`5 dBi` RHCP, spesifikasi resmi *datasheet* `HPBW 80°` horizontal `±40°` & `70°` vertikal `±35°`, `F/B ≥ 17 dB`) pada ketinggian **`z_ant = 1,75 m`** dengan kemiringan ***downtilt* `30°–33°`**:

| Perangkat / Port | Koordinat Usulan $(x, y, z)$ | Azimut (`CCW` dari `+X`) | *Downtilt* $(\theta)$ | Panjang Kabel Riil | Jarak Lurus ke URA4 | Rute `Δxy + Δz` (Tinggi Penyangga) | Sisa Kelonggaran Kabel |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Reader URA4** *(Luar Area)* | `(0,20; 6,80; 1,10) m` | — | — | — | `0,00 m` | — | — |
| **Antena 1 (`Port 1`)** | **`(0,70; 3,10; 1,75) m`** | **`+45°`** *(Timur Laut)* | `30°–33°` | **`5,00 m`** | `3,79 m` | `4,38 m` | **`+0,62 m`** *(Rute udara/tiang)* |
| **Antena 2 (`Port 2`)** | **`(0,70; 6,30; 1,75) m`** | **`-45°`** *(Tenggara)* | `30°–33°` | **`3,00 m`** | `0,96 m` | `1,36 m` | **`+1,64 m`** *(Aman jauh)* |
| **Antena 3 (`Port 3`)** | **`(3,90; 6,30; 1,75) m`** | **`225°`** *(Barat Daya)* | `30°–33°` | **`5,00 m`** | `3,79 m` | `4,38 m` | **`+0,62 m`** *(Rute udara/tiang)* |

> [!WARNING]
> **Aturan Rute Kabel `5 m`**: Karena selisih panjang kabel dengan rute lurus `Δxy + Δz` tinggal `~0,62 m`, kabel koaksial **Antena 1** dan **Antena 3** harus diarahkan setinggi pinggang/tiang penyangga (`z ≈ 1,10–1,75 m`), **bukan diturunkan menyentuh lantai** (yang menambah `~2 × 1,10 m = 2,20 m` jalur vertikal dan akan melebihi batas `5,00 m`). Selain itu, perbedaan redaman fisik kabel **`3,00 m` (Port 2)** vs **`5,00 m` (Port 1 & 3)** tetap diserap secara otomatis melalui kalibrasi LDPL empiris per antena `(RSSI₀,ᵢ, nᵢ)` saat `Tahap 2`.

---

## 3. Verifikasi Cakupan Berkas Vertikal, Variasi *Downtilt*, & Titik Uji (`U01–U09`, `R1–R4`)

### 3.1 Profil Vertikal, Perkiraan Jangkauan, & Sensitivitas Variasi *Downtilt*
Dengan `z_ant = 1,75 m`, **`z_tag ≈ 0,30 m`** ($\Delta h = 1{,}45\text{ m}$), serta lebar berkas resmi **Ant-RC05** (`HPBW E = 70°` / `±35°` vertikal, `HPBW H = 80°` / `±40°` horizontal), batas *forward-link* realistis *boresight* tag *on-metal* di bengkel diperkirakan **`4,3–5,8 m`** pada **Antena 2 (`Port 2`, kabel `3 m`)** dan **`3,8–5,4 m`** *(lebih pendek `~7–12%` akibat tambahan `2 m` kabel)* pada **Antena 1 & 3 (`Port 1/3`, kabel `5 m`)**:

| Variasi *Downtilt* ($\theta$) | Tepi Dekat `-3 dB` ($d_{xy}$) | Titik *Boresight* ($d_{xy}$) | Est. Jangkauan Maks $d_{xy,\max}$ *(bila $R_0 = 4{,}5\text{--}5{,}5\text{ m}$)* | Implikasi Keterbacaan & Validitas Kalibrasi LDPL (`1,0–4,0 m`) |
| :---: | :---: | :---: | :---: | :--- |
| **`0°`** *(datar)* | `2,07 m` | $\infty$ *(sejajar lantai)* | `3,7–4,9 m` | **Tidak valid untuk LDPL tinggi `1,75 m`**: titik `1,0 m` (`55,4°`) & `1,5 m` jauh di luar kerucut `-3 dB` sehingga RSSI naik saat menjauh ($R^2 \approx 0{,}05$). |
| **`15°–20°`** | `1,02–1,22 m` | `3,98–5,41 m` | **`4,2–5,3 m`** *(terjauh)* | Paling baik bila `R1–R4` mengarah ke perluasan area `> 4,0 m`; titik `< 1,0 m` masih di tepi `-3 dB`. |
| **`28°`** | `0,74 m` | `2,73 m` | `4,15–5,07 m` | Sedikit terlalu landai untuk $\Delta h = 1{,}45\text{ m}$ karena tepi dekat `-3 dB` (`0,74 m`) tepat melewati sudut `0,71 m`. |
| **`30°–33°`** *(utama)* | **`0,59–0,68 m`** | **`2,23–2,51 m`** *(tepat di `U05`)* | **`4,0–5,0 m`** | **Optimal & seimbang**: `U01/U03/U07` (`0,71 m`) masuk penuh di kerucut `-3 dB`, *boresight* `32,7°` kena pusat `U05`, dan kurva LDPL `1,0–4,0 m` monoton ($R^2 \approx 0{,}94\text{--}0{,}96$). |
| **`45°`** | `0,26 m` | `1,45 m` | `3,6–4,3 m` | Terlalu menukik: memangkas jangkauan jarak jauh ke middle bay secara signifikan. |

1. Pada kondisi **Ant-RC05 (`HPBW H = 80°` / `±40°`)** dan ***downtilt* `30°–33°`** *(dengan sudut `U05` tepat `32,65°`)*, seluruh sudut terdalam grid `U01–U09` berada pada off-azimut maksimum `34,5°` (`≤ 40°`) dan jarak terdekat `0,71 m` (`≥ 0,59–0,68 m`), bebas *blind spot* utama.
2. Literatur *Gold Open Access* (**Shi dkk., 2019** `10.3390/s19040968`; **Motroni dkk., 2021** `10.3390/s21155183`; **Pereira, 2025** `10.3390/s25082542`; **Sun dkk., 2025/2026** `10.3390/s26010106`) menegaskan bahwa kalibrasi **LDPL pada antena terarah *downtilt* tetap valid** bila dilakukan pada sudut operasionalnya memakai **jarak miring 3D ($d_{3\text{D}}$)** agar faktor penguatan pola antena $2 G_R(\theta, \phi)$ di dalam kerucut `-3 dB` tetap monoton dan terserap ke `(RSSI₀,ᵢ, nᵢ)`.

### 3.2 Matriks Titik Eksplorasi Grid `3×3` Masuk (`U01–U09`, `g = 1,10 m`) & Transek Jangkauan (`R1–R4`)
Jarak antartitik grid **`g = 1,10 m`** menjaga syarat **Schyga dkk. (2022)** ($b < g/2$ untuk palet $1{,}00\text{ m}$ dengan $b = 0{,}50\text{ m} < 0{,}55\text{ m}$):

| Kode Titik | Koordinat $(x, y)$ | Jarak Horizontal $d_{xy}$ `[A1, A2, A3]` | Jarak 3D $d_{3\text{D}}$ ($\Delta h = 1{,}45\text{ m}$) | Sudut *Off-Azimut* Maks | Catatan Tujuan Pengujian |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **`U01`** | `(1,20; 5,80) m` | `[2,75; 0,71; 2,75] m` | `[3,11; 1,61; 3,11] m` | `34,5°` *(≤ 40° H-plane)* | Uji tepi berkas dekat `Antena 2` |
| **`U02`** | `(2,30; 5,80) m` | `[3,14; 1,68; 1,68] m` | `[3,46; 2,22; 2,22] m` | `27,6°` | Uji paruh Utara antara `A2–A3` |
| **`U03`** | `(3,40; 5,80) m` | `[3,82; 2,75; 0,71] m` | `[4,08; 3,11; 1,61] m` | `34,5°` *(≤ 40° H-plane)* | Uji tepi berkas dekat `Antena 3` |
| **`U04`** | `(1,20; 4,70) m` | `[1,68; 1,68; 3,14] m` | `[2,22; 2,22; 3,46] m` | `27,6°` | Uji sisi Barat antara `A1–A2` |
| **`U05`** | `(2,30; 4,70) m` | **`[2,26; 2,26; 2,26] m`** | **`[2,69; 2,69; 2,69] m`** | **`0,0°`** *(Pusat)* | **Pusat simetri & titik uji variasi orientasi tag** |
| **`U06`** | `(3,40; 4,70) m` | `[3,14; 3,14; 1,68] m` | `[3,46; 3,46; 2,22] m` | `27,6°` | Uji sisi Timur searah hipotenusa |
| **`U07`** | `(1,20; 3,60) m` | `[0,71; 2,75; 3,82] m` | `[1,61; 3,11; 4,08] m` | `34,5°` *(≤ 40° H-plane)* | Re-verifikasi titik kritis setara `T07` (`24 Nov`) |
| **`U08`** | `(2,30; 3,60) m` | `[1,68; 3,14; 3,14] m` | `[2,22; 3,46; 3,46] m` | `27,6°` | Re-verifikasi titik kritis setara `T08` (`24 Nov`) |
| **`U09`** | `(3,40; 3,60) m` | `[2,75; 3,82; 2,75] m` | `[3,11; 4,08; 3,11] m` | `34,5°` *(≤ 40° H-plane)* | Sudut terluar Tenggara zona `3,20×3,20 m` |
| **`R1–R4`** | `(4,50 / 5,50 / 6,50 / 7,50; 4,70) m` | `A1 & A2: 4,12–6,99 m` | `A1 & A2: 4,37–7,13 m` | `A1/A2 ≤ 31,8°` | Pemetaan batas jangkauan ke tengah bay *(tetap aman di sebelah kiri zona forklift `x ≥ 8,50 m`)*; untuk `R1–R4`, uji juga pemutaran arah `A3` ke Timur apabila ingin memperluas grid keluar `3,90 m`. |

---

## 4. Prosedur Eksekusi Bertahap di Bengkel *Pre-Machining*

1. **Tahap 0 — Kebersihan Spektrum & Cek Kabel Pra-Uji (`WITA`)**:
   - Singkirkan seluruh tag lain (`TAG #10` dan tag kantor) jauh dari jangkauan Pre-Machining sehingga **hanya `TAG #05`** (`E280689400004035E34544F1`) yang aktif.
   - Jalankan **isolasi 50 cm 3-tag** untuk memastikan pemetaan `Port 1 ↔ Antena 1`, `Port 2 (3 m) ↔ Antena 2`, dan `Port 3 ↔ Antena 3` akurat serta *read rate* stabil (`~6,6–7,8 Hz`).
2. **Tahap 1 — Tuning Fisik, Variasi Orientasi Tag di Atas *Part*, & Peta Jangkauan (`Arahan Pak Adi`)**:
   - Atur `z_ant = 1,75 m` dan *downtilt* `30°–33°`; uji variasi dalam rentang `z_ant = 1,65–1,85 m` dan ***downtilt* `15°–33°`** (`30°–33°` untuk zona `3,20×3,20 m` dengan `z_tag ≈ 0,30 m`, atau `15°–20°` bila target grid hendak diperluas mengikuti hasil `R1–R4`).
   - Pada **`U05 (2,30; 4,70)`** dan **`U07 (1,20; 3,60)`**, uji **3 orientasi tag tetap di bagian paling atas *part*** (`60 detik` per posisi):
     - **Orientasi A**: Datar (`0°`) menghadap lurus ke langit-langit di titik tertinggi *part*.
     - **Orientasi B**: Miring (`~30°–45°`) bersandar pada kontur atas *part* menghadap pusat area.
     - **Orientasi C**: Berdiri tegak (`90°`) pada dudukan non-konduktif/*tag carrier* di puncak *part*.
   - Ukur **`R1–R4` (`4,50–7,50 m`)** untuk memetakan jarak batas baca riil `A1`, `A2`, dan `A3` sebelum mengunci ukuran grid final (`U01–U09` tetap `3,20×3,20 m` atau diperlebar jika `A3` ikut mengarah ke area tengah).
3. **Tahap 2 — Kalibrasi LDPL 3D & Pengujian Grid 2D di Hari Sama / Maksimal `+1 Hari`**:
   - Setelah konfigurasi ketinggian, *downtilt*, orientasi tag terbaik, dan ukuran grid dikunci **tanpa mengubah posisi/sudut fisik antena lagi**, lakukan kalibrasi LDPL masing-masing port (`1,00–4,00 m` atau sesuai batas jangkauan Tahap 1, langsung pada *downtilt* operasional—jangan diluruskan ke `0°`) **dan** pengujian grid 2D (`2,5–3 menit` per titik) pada **hari yang sama** *(atau maksimal berselang `1 hari` sesuai arahan Pak Adi)* agar parameter `(RSSI₀,ᵢ, nᵢ)` dan kondisi bengkel identik.
   - Wajib lakukan *fitting* regresi OLS LDPL terhadap **jarak miring 3D ($d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$)**, lalu proyeksikan setiap hasil inversi jarak kembali ke bidang horizontal *tag* via $\hat{d}_{xy} = \sqrt{\max(0,\, \hat{d}_{3\text{D}}^2 - \Delta h^2)}$ sebelum masuk ke perhitungan LLS 2D pada `calibration_bundle_field.json`.

---

## 5. Keterkaitan Dokumen

- Rangkuman diagnostik kondisi lama (`24 Nov 2026`): [`RINGKASAN-ASISTENSI-DOSEN.md`](RINGKASAN-ASISTENSI-DOSEN.md) dan [`reports/evaluasi-2d-diagnostik-20261124/README.md`](reports/evaluasi-2d-diagnostik-20261124/README.md).
- Indeks utama dokumentasi lapangan: [`README.md`](README.md).
