# SOP Sistematis Pengukuran, Penandaan Titik, Kalibrasi 1D, & Instalasi Setup *Pre-Machining* (`PROPOSED`)
### Panduan Lapangan 6 Langkah Area `3,00×3,00 m` (URA4 Lantai Bawah `A2`, `z_ant = 1,45 m`, *Downtilt* `30°`) (`27 Nov – 1 Des 2026 WITA`)

> [!IMPORTANT]
> **Status Provenansi (`PROPOSED`)**: SOP ini adalah panduan teknis lapangan untuk mengeksekusi rancangan revisi di [`../setup-design-spec.md`](../setup-design-spec.md) (area segitiga **`L = 3,00 m`**, **URA4 di lantai bawah `A2`**, rute kabel menyusur lantai + tiang, **`z_ant = 1,45 m`**, **`z_tag ≈ 0,30 m`**, $\Delta h = 1{,}15\text{ m}$, *downtilt* **`30°`**, Ant-RC05 resmi `HPBW 80° H / 70° E`). Seluruh penandaan memakai penutupan Pythagoras agar **bebas galat kumulatif meteran** pada lantai bengkel terbuka ($13{,}00\text{ m} \times 7{,}00\text{ m}$).

---

## 0. Persiapan di *Engineering Room* (Sebelum Turun ke *Pre-Machining*)

1. **Ukur Geometri Fisik Tripod**: Bentangkan kaki tripod hingga stabil pada tinggi seragam **`z_ant = 1,45 m`** *(tengah radome; `A1/A2` maks `145 cm` dengan $r_{\text{tripod}} = 0{,}50\text{ m}$, `A3` maks `150 cm` diturunkan ke `145 cm` dengan $r_{\text{tripod}} = 0{,}55\text{ m}$)*. Dengan pusat `A2` masuk `0,70 m` dari garis kuning Barat & Utara, kaki tripod menyisakan *buffer* **`15–20 cm`** aman dari *forklift*.
2. **Alat Ukur & Kode Warna Wajib**: **1 unit *Bosch GLM 40*** (*mode kontinu*, bidang acuan **tepi belakang**), **1 kotak/kardus target statis** (*muka depan tegak lurus lantai*), **1 meteran gulung** (minimal `5 m`), *unting-unting* (*plumb bob*), tongkat acuan (`U05`), *inclinometer* ponsel terkalibrasi (`0°` rata lantai), lakban pengaman kabel lantai, spidol permanen, dan **4 warna selotip/stiker berbeda** *(Kuning/Hitam = `U01–U09`; Biru = Kalibrasi `A1`; Merah = Kalibrasi `A2`; Hijau = Kalibrasi `A3`)*.
3. **Kesiapan RF & Isolasi Tag**: Labeli kedua ujung kabel koaksial `P1 (5m)`, `P2 (3m)`, `P3 (5m)`; pastikan URA4 aktif `Port 1–3` (`Port 4` mati), **`+30,0 dBm`**, profil RF tervalidasi Cek 2 (**`freq_mode = 8`**, **`Miller-8` (`rf_link = 0`)**, **`Gen2 Session S0` (`target = 0`, `tagFocus = false`)**, **`phase_angle = ON`** — jangan pakai `freq_mode = 63` karena membutakan `Port 1/2`), waktu **WITA** tersinkron, MQTT hijau; bawa hanya **`TAG #05`** (`E280689400004035E34544F1`) dan **3 tag cek terpisah** untuk isolasi `50 cm` *(singkirkan `TAG #10` jauh ke luar bay)*.

---

## Langkah 1 — Penetapan Titik Nol (*Datum*) `O_NW` & Titik URA4 (`A2` Lantai)

![Langkah 1: Penetapan Titik Nol O_NW dan Titik URA4 di Bawah A2](images/step_01_datum_dan_titik_ura4.png)

1. **Tentukan $O_{\text{NW}} = (0{,}00;\; 7{,}00)\text{ m}$**: Ambil perpotongan **tepi dalam** garis cat kuning `9 cm` sisi Barat (`x = 0,00`) dan Utara (`y = 7,00`). Tempel lakban `+` di pojok ini sebagai patokan awal *buffer* aman *forklift*.
2. **Tandai `A2` / Lokasi URA4 di Lantai (`(0,70; 6,30; z = 0,00 m)`)**: Ukur masuk `0,70 m` dari tepi dalam Barat dan `0,70 m` dari tepi dalam Utara, lalu verifikasi diagonal $O_{\text{NW}} \leftrightarrow \text{A2} = \mathbf{0{,}990\text{ m}}$ (`99,0 cm ± 0,5 cm`). Reader URA4 akan diletakkan rata di lantai tepat di bawah pusat tripod **`A2`** ini pada Langkah 2 *(validasi siku `90°` segitiga antena dilakukan langsung pada Langkah 2 melalui hipotenusa `A1 ↔ A3 = 4,243 m`, sehingga tidak perlu cek `3–4–5` terpisah di pojok cat)*.

---

## Langkah 2 — Penandaan Pusat Tripod (`A1, A2, A3`) & Validasi Penutupan Segitiga `L = 3,00 m`

![Langkah 2: Penandaan Pusat Tripod A1, A2, A3, Validasi Hipotenusa 4,243 m, dan Radius Kaki](images/step_02_pusat_tripod_dan_segitiga_antena.png)

### 2.1 Metode Solo (1 Orang): Triangulasi `1 Bosch GLM 40 + 1 Meteran + Kotak Target Statis`

![Teknik Solo Bosch GLM 40 dan Meteran Gulung](images/teknik_solo_glm40_dan_meteran.png)

1. **Aturan Dasar 1 Orang *(Target Diam di Pangkal, GLM 40 di Tangan)***: Letakkan **kotak/kardus target statis** dengan muka depan datar tegak lurus lantai tepat di atas silang `+` titik pangkal; sementara kamu berdiri di titik ukur sambil memegang pita meteran dan menempelkan **tepi belakang (*default reference*) `Bosch GLM 40`** tepat di angka meteran dengan **mode kontinu** aktif agar jarak terbaca langsung di tangan tanpa bolak-balik *(jangan pernah menaruh ujung depan bodi GLM 40 di titik ukur)*.
2. **Kunci `A2 (0,70; 6,30) m` sebagai Pangkal**: Pastikan kembali silang `+` `A2` berada `0,70 m` dari tepi dalam Barat dan Utara (`O_NW ↔ A2 = 0,990 m`).
3. **Tandai `A3 (3,70; 6,30) m` Sejajar Garis Lantai/*Bay* (Anti-Cat-Miring)**: Letakkan kotak target statis di `A2` menghadap ke Timur, lalu tarik **`Bosch GLM 40`** sejajar garis lantai/*bay* yang lurus sejauh **`L = 3,000 m`** sambil memastikan jarak tegak lurus dari `A3` ke tepi dalam garis cat kuning Utara tetap **`≥ 0,55 m`** *(wajib aman bagi radius kaki `r = 0,55 m` walau cat kuning bengkel agak melenceng)*; tempel lakban `+` **`A3`** tepat di tepi belakang GLM 40.
4. **Kunci `A1 (0,70; 3,30) m` Siku `90°` Secara Bersamaan (`3,000 m` $\cap$ `4,243 m`)**:
   - Pindahkan kotak target statis tepat ke tanda **`A3`** menghadap ke Barat Daya (`A1`), lalu lakban ujung **`0`** meteran gulung di **`A2`**.
   - Bentangkan pita meteran ke arah Selatan tepat pada angka **`3,000 m`** (`≥ 0,55 m` di dalam garis cat kuning Barat) dan buat tanda busur pendek di lantai, kemudian tahan **tepi belakang `Bosch GLM 40`** tepat di angka **`3,000 m`** pita mengarah ke kotak di `A3` hingga layar kontinu tepat terbaca **`4,243 m` (`±1,0 cm`)** → tempel `+` **`A1`**.
5. **Arah Kaki Tripod**: Pastikan kaki tripod `A1–A3` tetap di dalam garis kuning dan arahkan **1 kaki pojok tripod ke luar sudut segitiga (`NW`, `SW`, `NE`)** agar bagian dalam tetap lega bagi `U01`, `U03`, `U07`.

---

## Langkah 3 — Penandaan Grid Uji 2D `3×3` (`U01–U09`, *Inset* `0,40 m`, `g = 1,10 m`) & *Checksum* Diagonal

![Langkah 3: Penandaan Grid Uji 2D 3x3 U01-U09 dan Validasi Diagonal 3,111 m](images/step_03_grid_3x3_dan_checksum_diagonal.png)

![Teknik Solo Triangulasi Grid 3x3 Anti-Miring](images/teknik_solo_grid_3x3_glm40.png)

1. **Kunci 4 Sudut Kotak Grid (`2,20 × 2,20 m`) dengan Triangulasi (Bukan Garis Kira-Kira `40+40 cm`)** agar sisi kotak bebas melenceng (`220 cm` tepat, bukan `227 cm`):

| Urutan | Titik Target & Koordinat | Ujung `0` Meteran *(Lakban)* | Panjang Pita Meteran | Posisi Kotak Target Statis | Target Layar `Bosch GLM 40` | *Checksum* Instan |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | **`U01 (1,10; 5,90)`** | **`A2`** | **`0,566 m`** (`56,6 cm`) | **`A3`** | **`2,631 m`** | `A2↔U01 = 0,566 m` |
| **2** | **`U07 (1,10; 3,70)`** | **`A1`** | **`0,566 m`** (`56,6 cm`) | **`A2`** | **`2,631 m`** | **`U01↔U07 = 2,200 m`** |
| **3** | **`U03 (3,30; 5,90)`** | **`A3`** | **`0,566 m`** (`56,6 cm`) | **`A2`** | **`2,631 m`** | **`U01↔U03 = 2,200 m`** dan **`U03↔U07 = 3,111 m`** |
| **4** | **`U09 (3,30; 3,70)`** | **`U03`** | **`2,200 m`** | **`U07`** | **`2,200 m`** | **`U01↔U09 = 3,111 m`** |

2. **Validasi Kedua Diagonal Wajib**: Ukur ulang **`U01 ↔ U09`** dan **`U03 ↔ U07`** memakai `Bosch GLM 40` → keduanya wajib **`3,111 m`** (`±1,0 cm`), dan keempat sisi luar kotak tepat **`2,200 m`**.
3. **Kunci Pusat `U05 (2,20; 4,80)`**: Bentangkan pita meteran lurus di lantai pada diagonal `U01 ↔ U09` (`3,111 m`) dan tandai titik tengahnya tepat di **`1,556 m`**, lalu bentangkan pada `U03 ↔ U07` (`3,111 m`) untuk memastikan angka **`1,556 m`** tepat berimpit di tanda `U05` tersebut; verifikasi pula jarak **`A1–U05 = A2–U05 = A3–U05 = 2,121 m` (`±1,0 cm`)** menggunakan `Bosch GLM 40`.
4. **Isi 4 Titik Tengah Sisi (`g = 1,10 m`)**: Bentangkan meteran di sepanjang tiap sisi `2,20 m`, lalu tandai **`U02 (2,20; 5,90)`**, **`U04 (1,10; 4,80)`**, **`U06 (3,30; 4,80)`**, dan **`U08 (2,20; 3,70)`** tepat pada angka **`1,10 m`** dari sudut.

---

## Langkah 4 — Penandaan & Pengambilan 33 Titik Kalibrasi 1D LDPL per Antena (`F1.00–F3.50`, Interval `0,25 m`)

![Langkah 4: Penandaan Titik Kalibrasi 1D LDPL per Antena F1.00 hingga F3.50 Interval 0,25 m](images/step_04_titik_kalibrasi_ldpl_1d_per_antena.png)

### 4.1 Cara Menandai 33 Titik Kalibrasi (`11` Titik per Antena, Interval `0,25 m`) Bebas Benturan Tripod
Karena **`U05 (2,20; 4,80)`** sudah divalidasi berjarak **`2,121 m`** pada azimut tepat **`0,0°` relatif** terhadap ketiga antena (**`A1 +45°`**, **`A2 -45°`**, **`A3 225°`**), cukup tarik meteran dari tanda silang `+` antena `A_i` **lurus melewati pusat `U05`** dari **`1,00 m` hingga `3,50 m` setiap `0,25 m`** *(menyisakan **`0,743 m`** ruang aman di depan tripod lawan pada hipotenusa `4,243 m`; pada sumbu berbagi `A1 ↔ A3`, pasangan berlawanan `F1.00 A1 ↔ F3.25 A3` s.d. `F3.25 A1 ↔ F1.00 A3` hanya berjarak memanjang **`0,7 cm`**)* serta beri **label warna per antena**:

| Kode Kalibrasi | Jarak Horizontal di Meteran ($d_{xy}$) | Jarak Miring 3D $d_{3\text{D}}$ ($\Delta h = 1{,}15\text{ m}$) | Sudut Depresi ke Tag *(vs. tilt `30°`)* | Jalur `A1` *(Biru, `+45°`)* | Jalur `A2` *(Merah, `-45°`)* | Jalur `A3` *(Hijau, `225°`)* |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`F1.00`** | `1,00 m` | **`1,524 m`** | `49,0°` *(`+19,0°`)* | `(1,41; 4,01)` | `(1,41; 5,59)` | `(2,99; 5,59)` |
| **`F1.25`** | `1,25 m` | **`1,699 m`** | `42,6°` *(`+12,6°`)* | `(1,58; 4,18)` | `(1,58; 5,42)` | `(2,82; 5,42)` |
| **`F1.50`** | `1,50 m` | **`1,890 m`** | `37,5°` *(`+7,5°`)* | `(1,76; 4,36)` | `(1,76; 5,24)` | `(2,64; 5,24)` |
| **`F1.75`** | `1,75 m` | **`2,094 m`** | `33,3°` *(`+3,3°`)* | `(1,94; 4,54)` | `(1,94; 5,06)` | `(2,46; 5,06)` |
| **`F2.00`** | `2,00 m` | **`2,307 m`** | `29,9°` *(`-0,1°`)* | `(2,11; 4,71)` | `(2,11; 4,89)` | `(2,29; 4,89)` |
| **`F2.25`** | `2,25 m` | **`2,527 m`** | `27,1°` *(`-2,9°`)* | `(2,29; 4,89)` | `(2,29; 4,71)` | `(2,11; 4,71)` |
| **`F2.50`** | `2,50 m` | **`2,752 m`** | `24,7°` *(`-5,3°`)* | `(2,47; 5,07)` | `(2,47; 4,53)` | `(1,93; 4,53)` |
| **`F2.75`** | `2,75 m` | **`2,981 m`** | `22,7°` *(`-7,3°`)* | `(2,64; 5,24)` | `(2,64; 4,36)` | `(1,76; 4,36)` |
| **`F3.00`** | `3,00 m` | **`3,213 m`** | `21,0°` *(`-9,0°`)* | `(2,82; 5,42)` | `(2,82; 4,18)` | `(1,58; 4,18)` |
| **`F3.25`** | `3,25 m` | **`3,447 m`** | `19,5°` *(`-10,5°`)* | `(3,00; 5,60)` | `(3,00; 4,00)` | `(1,40; 4,00)` |
| **`F3.50`** | `3,50 m` | **`3,684 m`** | `18,2°` *(`-11,8°`)* | `(3,17; 5,77)` | `(3,17; 3,83)` | `(1,23; 3,83)` |

> [!TIP]
> **Kebersihan Tanda Diagonal `A1 ↔ A3` (`4,243 m`, Selisih `0,7 cm`)**: Dengan interval **`0,25 m`**, `10` pasang stiker `A1` dan `A3` (`F1.00 A1` vs `F3.25 A3`, `F1.25 A1` vs `F3.00 A3`, dst.) berjarak memanjang hanya **`0,7 cm` (`7,4 mm`)** sepanjang hipotenusa (`4,250 - 4,243 m`). **Wajib** tempel stiker **Biru (`A1-...`) di sisi KIRI (barat laut) garis** dan stiker **Hijau (`A3-...`) di sisi KANAN (tenggara) garis** agar tidak menumpuk maupun tertukar saat memindahkan palet, sementara pusat tag tetap diselaraskan tepat di garis tengah sumbu.

### 4.2 Protokol Pengambilan Data Kalibrasi 1D LDPL (`Tahap 2` — Hari Sama / Maks. `+1 Hari`)
1. **Jangan Ubah Posisi/Sudut Tripod Setelah `Tahap 1` Selesai**: Pastikan *downtilt* `30°`, tinggi `1,45 m`, dan orientasi `TAG #05` persis sama antara kalibrasi 1D dan uji 2D `U01–U09`.
2. **Rekam Berurutan per Antena (`A1 → A2 → A3`, Skema Bertahap `0,50 m` → `0,25 m`)**:
   - **Fase Inti (`6` Jarak × `3` Antena = `18` Titik)**: Letakkan palet + part baja ber-`TAG #05` pada **`F1.00 → F1.50 → F2.00 → F2.50 → F3.00 → F3.50`** terlebih dahulu. Diamkan minimal **`60–90 detik`** per titik (target **`≥ 100` sampel**, jauh di atas $M_{\min} = 5$), catat jam **WITA** awal–akhir tiap titik, lalu langsung cek cepat monotonitas, penandaan titik **penurunan laju baca `> 50%`** (*left-censoring*), **$R^2 \ge 0{,}85$**, dan **$n \ge 1{,}1$**.
   - **Fase Sela (`5` Jarak × `3` Antena = `15` Titik Konfirmatori → Total `33` Titik, Bila Waktu Bengkel Mencukupi)**: Lanjutkan mengambil **`F1.25 → F1.75 → F2.25 → F2.75 → F3.25`** untuk melengkapi seluruh `33` titik interval `0,25 m` (`df` lebih kuat, `~33–50 menit` total waktu diam di luar jeda geser palet) *(pastikan konfigurasi `activeAnts` identik antara kalibrasi 1D dan uji 2D agar *duty cycle* tetap seragam)*.
3. **Regresi 3D OLS + Evaluasi Syarat Terima**: Hitung *Truncated Mean* ($\alpha = 0{,}20$), lakukan OLS terhadap **$\log_{10}(d_{3\text{D}} / 1{,}00)$**, cek monotonitas penurunan RSSI, $n \ge 1{,}1$, dan $R^2 \ge 0{,}85$ sebelum lanjut ke pengambilan data `U01–U09` pada hari yang sama.

---

## Langkah 5 — Instalasi Tripod (`z_ant = 1,45 m`), *Downtilt* (`30°`), URA4 Lantai, & Rute Kabel

![Langkah 5: Instalasi Tripod Tinggi 1,45 m, Downtilt 30 Derajat, dan Rute Kabel Lantai + Tiang](images/step_05_instalasi_tripod_downtilt_dan_kabel.png)

1. **Sentralisasi Unting-Unting**: Gantung benang berbeban dari pusat belakang *radome* Ant-RC05 ke tanda silang `+` **`A1`**, **`A2`**, **`A3`** *(toleransi `±1,5 cm`)*.
2. **Atur Tinggi `1,45 m` & Azimut ke `U05`**: Ukur dari lantai (`z = 0`) ke **tengah radome putih = `1,45 m` (`±1,0 cm`)** pada seluruh tripod `A1–A3`; bidik muka radome tegak lurus ke tongkat acuan di **`U05`**.
3. **Atur *Downtilt* `30°`**: Tempel *inclinometer* ponsel di belakang/depan radome rata dan miringkan ke bawah hingga terbaca **`30°`** *(boresight jatuh di `1,99 m`, mendekati pusat `U05 = 2,121 m` dengan `z_tag ≈ 0,30 m`)*. Kunci baut *pan-tilt* dengan kuat.
4. **Pasang URA4 di Lantai Bawah `A2` & Rute Kabel Lantai + Tiang**:
   - Letakkan **Chainway URA4** aman di atas alas isolator kering di bawah tripod **`A2 (0,70; 6,30; z = 0,00 m)`**.
   - Sambungkan **`Port 2 (3,00 m)`** naik vertikal ke `A2` (`1,45 m`, **sisa `+1,55 m`**).
   - Sambungkan **`Port 1 (5,00 m)`** menyusur lurus tepi lantai `A2 → A1` (`3,00 m`) lalu naik tiang (`1,45 m`) = **`4,45 m` (sisa `+0,55 m`)**, serta **`Port 3 (5,00 m)`** menyusur lurus tepi lantai `A2 → A3` (`3,00 m`) lalu naik tiang (`1,45 m`) = **`4,45 m` (sisa `+0,55 m`)**. Lakban kabel rapi di lantai agar tidak tersandung dan **tidak ada kabel menggantung di udara**.

---

## Langkah 6 — Penempatan *Part* & `TAG #05` Alami di Kontur Atas (`z ≈ 0,30 m`), Uji Isolasi `50 cm`, & Urutan Eksekusi

![Langkah 6: Penempatan Alami Part dan Tag Carrier di Puncak Terbuka Part serta Uji Isolasi 50 cm](images/step_06_posisi_part_tag_dan_isolasi_50cm.png)

1. **Letakkan *Tag Carrier* Alami di Puncak Terbuka *Part* & Selaraskan di Atas `+`**: Pasang *tag carrier* berkawat pengikat di **bagian atas paling terbuka dan bebas bayangan punuk baja tengah** mengikuti kontur alami *part* (boleh **datar atau agak miring alami** tanpa dudukan artifisial, karena antena RHCP mendukung variasi kemiringan ringan). Pastikan **pusat fisik `TAG #05`** (bukan tepi palet) tepat vertikal di atas titik `+` yang diuji dan **catat `z_tag` aktual (`±1 cm`)**.
2. **Wajib Uji Isolasi `50 cm` 3-Tag (`Tahap 0`)**: Letakkan 3 tag cek `50 cm` di depan `A1, A2, A3`; pastikan *logcat*/DB membaca **1:1 `Tag #1→Port 1`, `Tag #2→Port 2`, `Tag #3→Port 3`** pada laju merata `~6,6–7,8 Hz`, lalu **singkirkan ketiga tag cek & `TAG #10` jauh ke luar bay** agar hanya `TAG #05` yang terbaca.
3. **Urutan Lapangan Final (*Gate-First* `Tahap 1` → `Tahap 2`)**:
   - **`Tahap 1` (*Cek Cepat & Kunci Posisi*)**: Di `U05` & `U07`, uji **2 kondisi pasang alami *part*** (`[A]` puncak paling terbuka datar/agak miring alami vs `[B]` variasi letak alami/putar hadap *part* di atas palet) hingga seluruh 3 antena tetap tembus tanpa *0 reads* dan **kunci satu posisi pasang paling stabil**. Selanjutnya, jalankan verifikasi cepat `U01, U03, U05, U07, U09` (`1–2 menit/titik`) untuk memastikan ketiga *port* membaca serempak dengan laju **`≥ 2–3 Hz`** (*agar $M_{\min} = 5$ terpenuhi di jendela `2,5 dtk`*) dan RSSI rata-rata **`> -79 dBm`** *(pada *downtilt* `30°`; bila sudut dekat `U01/U03/U07` melemah, cek sekilas `32°` atau geser sedikit inset grid ke `~0,55 m`)*.
   - **`Tahap 2` (*Hari Sama / Maks. `+1 Hari`*)**: Tanpa mengubah posisi tripod, sudut *downtilt*, maupun letak ikatan tag, konfirmasi perekaman **`frequency_mhz`** di `rfid_raw_observations`, ambil kalibrasi 1D **`F1.00–F3.50`** pada Langkah 4.2 (`6` jarak inti `0,50 m` dulu → lengkapi `5` titik sela `0,25 m` bila waktu cukup, sambil menandai *drop* bacaan `> 50%`), lanjutkan 9 titik grid 2D **`U01–U09`** yang independen dari titik kalibrasi masing-masing **`2,5–3 menit`**, lalu tutup dengan mini-uji sensitivitas ***yaw* acak (`0°, 45°, 90°, 135°` di `T05`), *offset* tinggi `+10 cm`, dan cek *off-azimuth* `±30°`** serta dokumentasi foto `.jpg`.

> [!NOTE]
> **Status Validasi `Tahap 1` (`2–3 Des 2026 WITA` — LULUS)**: Segitiga antena `L = 3,000 m` sudah tertutup presisi (`A2↔A1 = 3,0087 m`, `A2↔A3 = 3,000 m`, `A1↔A3 = 4,241 m`), kabel `Port 1 ↔ Port 3` sudah dibenahi 1:1, dan `TAG #05` datar (`+Z`) di atas *part* baja nyata (`z ≈ 0,30 m`) telah lulus uji cakupan 3-*port* (`5,40–6,50 Hz`, `> -78 dBm`, `SD 0,19–0,87 dB`). Temuan kritis `Tahap 1`: tepat di `U01` (*inset* `0,40 m`) `Port 1/3` sempat `0` hingga digeser masuk `~20–25 cm` (*inset* efektif `~0,55–0,60 m` → `129/130/130`) dan `U03` digeser masuk `~10–15 cm` (`128/127/126`), selaras opsi *fallback* di atas (laporan & `18` ilustrasi langkah: [`03-step-schematics-catalog.md`](../../reports/stage1-validation-20261202-20261203/03-step-schematics-catalog.md)).

> [!IMPORTANT]
> **Pembaruan Invarian Operasional `Tahap 2` Hari-1 (`4 Des 2026 WITA` — WAJIB UNTUK LANJUTAN SENIN `7 DES`)**:
> 1. **Kunci Orientasi Menghadap `A2` (`-45°` Bisektor)**: Baik pengukuran **`A1` (`14:04–14:43`)** maupun **`A2` (`16:19–16:41`)** pada `4 Des` sama-sama menempatkan **sisi lebar `86 mm` `TAG #05` datar (`+Z`) menghadap `A2` (`-45°` bisektor)**, sedangkan hanya `A3` (`14:48–15:25`) yang sempat bergeser sebelum penguncian paritas resmi di `T05` (`618/641/620` → `803/803/803`) dan konfirmasi kurva `A2` (`RSSI₀ = -71,94 dBm, n₂ = 1,021`). Untuk mengecek sudut di bengkel baja, gunakan **Smart Protractor** atau **Phyphox** (giroskop), **bukan kompas magnetik**.
> 2. **Elevasi Aktual *Part* Baja `Tahap 2` (`z_tag ≈ 0,20 m`, $\Delta h = 1{,}25\text{ m}$)**: Seluruh regresi 3D-LDPL dan LLS `Tahap 2` memakai $\Delta h = 1{,}25\text{ m}$ ($d_{3\text{D}} = 1{,}601\text{–}3{,}717\text{ m}$ untuk `1,00–3,50 m`).
> 4. **Status Spektrum Pra-Produksi (`freq_mode = 8`)**: Profil `freq_mode = 8` (`902–928 MHz`) dipertahankan untuk kesinambungan riset `Tahap 2` karena `0x3F` pada *firmware* URA4 memancarkan `923,75–924,75 MHz`, dengan catatan wajib penyesuaian regulasi **KEPMEN KOMINFO No. 260 Tahun 2024** (`920–923 MHz`, `≤ 26,02 dBm` EIRP) sebelum operasi permanen; kolom `frequency_mhz` wajib dipastikan terekam aktif di `rfid_raw_observations` sejak awal Hari-2.

---

## Ringkasan Cepat Tabel *Checksum* Lapangan

| Pemeriksaan Geometri & Kalibrasi | Titik / Objek yang Diukur | Nilai Target Wajib | Toleransi | Cek |
| :--- | :--- | :---: | :---: | :---: |
| Offset Pojok `A2` & URA4 | `O_NW (0,00; 7,00)` ↔ `A2 (0,70; 6,30)` | **`0,990 m`** | `±0,5 cm` | `[ ]` |
| Segitiga Antena (`L`, Hipotenusa, & Batas Kuning) | `A1↔A2 = A2↔A3`, `A1↔A3`, & jarak tepi dalam kuning | **`3,000 m` / `4,243 m` / `≥ 0,55 m`** *(aktual: `3,0087 / 3,000 / 4,241 m`)* | `±1,0 / ±1,5 cm` | `[x]` |
| Sisi Luar & Diagonal Grid `3×3` | `U01↔U07`, `U01↔U03`, `U03↔U09`, `U07↔U09` & diagonal | **`2,200 m` / `3,111 m`** *(sudut `U01/U03/U07/U09` ditandai `3 Des`)* | `±1,0 cm` | `[x]` |
| Simetri Pusat `U05` | `A1–U05`, `A2–U05`, `A3–U05` | **`2,121 m`** | `±1,0 cm` | `[x]` |
| Stiker Kalibrasi 1D (`F1.00–F3.50`, Δ `0,25 m`) | Sumbu `A_i → U05` (`33` titik, Biru kiri / Hijau kanan) | **`1,00–3,50 m`** (`33/33` selesai `3–4 Des`; `d_3D 1,601–3,717 m` @ `Δh=1,25 m`) | `±0,5–1,0 cm` | `[x]` |
| Tinggi, *Downtilt*, & `z_tag` (`Tahap 2`) | Tengah radome `A1–A3` / puncak *part* baja aktif | **`1,45 m` / `30°` / `0,20 m` (`Δh = 1,25 m`, hadap `A2`)** | `±1 cm / ±1°` | `[x]` |
| Kabel Lantai + Tiang (`0` Udara) | `A2→A1` & `A2→A3` (`5 m`), `A2` (`3 m`) | **`4,45 m (+0,55 m)` / `1,45 m (+1,55 m)`** | Bebas tegang | `[ ]` |
| Isolasi 3-Tag `50 cm`, Profil RF Cek 2, & `Tahap 1` | `P1 ↔ A1`, `P2 ↔ A2`, `P3 ↔ A3`, `Mode 8 / Miller-8 / S0` | **1:1 (`5,40–6,50 Hz`), lulus `Tahap 1` (`2–3 Des`)** | `0` *swap* | `[x]` |
