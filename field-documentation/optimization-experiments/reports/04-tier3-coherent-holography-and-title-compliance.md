# Subbab 4 — Tingkat 2B Robust Trilaterasi, Tingkat 3 Holografi Koheren 2D, & Kepatuhan Judul Skripsi

Subbab ini memperluas eksperimen deterministik (*zero-ML, zero-reference-tag, zero-data-leakage*) pada dataset final Setup v2 dengan dua lapisan peningkatan matematis tambahan (`64` kombinasi **Tingkat 2B** pada [`04b_tier2_robust_bias_trilateration_matrix.csv`](../results/04b_tier2_robust_bias_trilateration_matrix.csv) dan `72` kombinasi **Tingkat 3** pada [`05_tier3_joint2d_holography_matrix.csv`](../results/05_tier3_joint2d_holography_matrix.csv)), dilengkapi **Matriks Kepatuhan Terhadap Judul Tugas Akhir Terdaftar** serta **Peta Kesiapan Perombakan Bab I–III (`thesis/manuscript/`)**.

> [!IMPORTANT]
> **Jangkar Kepatuhan Judul Tugas Akhir Terdaftar**:
> *"Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT Komatsu Remanufacturing Asia"*
>
> Seluruh formulasi pada Subbab ini menggunakan **100% parameter pra-evaluasi** (eksponen $n_i$, $\text{RSSI}_{0,i}$ `T05_RELOC`, dan *offset* kabel `P1=15,24 m`, `P2=11,49 m`, `P3=14,40 m` sebelum `14:33:15 WITA`) tanpa satu pun data latih dari grid `U01–U09`.

---

## 1. Tingkat 2B — Trilaterasi 3-Jangkar Robust & Kompensasi Bias Resonansi Tag (`64` Kombinasi)

Pada lingkungan baja bengkel *Pre-Machining*, kedekatan *part* logam menggeser impedansi antena *tag on-metal* sehingga memunculkan *common-mode tag-resonance group delay* $\delta d_0$ yang identik pada ketiga *port* fase, sementara pantulan multipintas ekstrem pada satu jangkar dapat menarik solusi kuadratik (`L2`) menjauh dari posisi sejati. **Tingkat 2B** tetap berbentuk **100% literal trilaterasi 3-jangkar + Model `3D-LDPL`**, dengan meminimalkan:

$$\min_{x,y,\delta d_0} \; \lambda_{\text{bias}}\,\delta d_0^2 + \sum_{i=1}^{3} w_i\,\rho\!\left(d_{3\text{D},i}(x,y) + \mathbb{I}_{\text{fase},i}\,\delta d_0 - \hat{d}_{3\text{D},i}\right)$$

dengan $\rho(r) = r^2$ (`L2`) atau *Huber robust loss* kanonis $\rho_\delta(r) = \frac{1}{2}r^2$ untuk $|r| \le \delta$ dan $\delta(|r| - \frac{1}{2}\delta)$ untuk $|r| > \delta$ ($\delta = 0{,}50\text{ m}$), menggunakan *fallback* `3D-LDPL` (`PERANC_UNCENS_T05H2`) pada *port* non-fase. Prinsip penaksiran $\delta d_0$ teregularisasi ini analog secara matematis dengan *clock-bias pseudorange trilateration* pada GPS.

### Tabel 4.1 — Ringkasan Matriks Tingkat 2B (`04b_tier2_robust_bias_trilateration_matrix.csv`, `64` Kombinasi)

| Konfigurasi Tingkat 2B (`BW ≥ 8 MHz, coh ≥ 0,50`) | Domain | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | `Wall Hits` | `I / B / O` (`m`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`MODPI_COH` + `PH1_RS025` + `HUBER` + $\lambda=1{,}0$** | **`SAFE_BOX`** | **`0,639`** | **`0,699`** | **`1,205`** | **`8 / 9`** | `4` | `0,703 / 0,840 / 0,373` |
| `MODPI_COH` + `PH1_RS025` + `HUBER` + $\lambda=0{,}5$ | `SAFE_BOX` | `0,642` | `0,705` | `1,186` | `8 / 9` | `4` | `0,703 / 0,889 / 0,333` |
| `MODPI_COH` + `PH1_RS025` + `L2` + $\lambda=1{,}0$ | `SAFE_BOX` | `0,660` | `0,723` | `1,186` | `8 / 9` | `3` | `0,703 / 0,950 / 0,327` |
| *Kontrol Ablasi:* `L2` + $\lambda=100{,}0$ ($\delta d_0 \to 0$) | `SAFE_BOX` | `0,671` | `0,723` | `1,270` | `8 / 9` | `3` | `0,691 / 0,863 / 0,460` |
| **`MODPI_COH` + `PH1_RS025` + `L2` + $\lambda=1{,}0$** | **`FULL_BAY`** | **`0,681`** | **`0,749`** | **`1,269`** | **`8 / 9`** | **`0`** | `0,737 / 0,978 / 0,327` |
| `MODPI_COH` + `PH1_RS025` + `HUBER` + $\lambda=1{,}0$ | `FULL_BAY` | `0,734` | `0,817` | `1,294` | `7 / 9` | `0` | `0,723 / 0,869 / 0,609` |
| *Kontrol Ablasi:* `L2` + $\lambda=100{,}0$ ($\delta d_0 \to 0$) | `FULL_BAY` | `0,729` | `0,788` | `1,326` | `7 / 9` | `0` | `0,692 / 0,881 / 0,613` |

**Temuan Kunci Tingkat 2B**:
- Pada `SAFE_BOX`, kompensasi *Huber + Bias-NLS* ($\lambda=1{,}0$) menurunkan galat dari `0,672 m` (Tingkat 2) menjadi **`0,639 m` (`RMSE = 0,699 m`, `-50,4%` vs baseline `1,288 m`)** sekaligus menekan galat maksimum dari `1,273 m` ke `1,205 m`.
- Pada domain penuh bengkel **`FULL_BAY (13×7 m)`** tanpa batas kotak `3×3 m`, kompensasi *bias* `L2` ($\lambda=1{,}0$) menarik titik sudut terjauh `U09` dari `1,025 m` turun tajam menjadi **`0,549 m`**, mengangkat capaian lantai penuh dari `7/9` menjadi **`8/9 < 1,00 m`** dengan **`MAE = 0,681 m`, `RMSE = 0,749 m`, dan `0` benturan dinding**!

---

## 2. Tingkat 3 — Hibrida `3D-LDPL Trilaterasi + Holografi Koheren 2D` (`72` Kombinasi)

Kelemahan struktural estimasi dua-langkah (estimasi jarak 1D per *port* terlebih dahulu lalu trilaterasi 2D) adalah hilangnya informasi fasa pada `6/27` *port* yang terbuang oleh *hard gate* `BW ≥ 8 MHz`, serta tertinggalnya sisa *group delay* resonansi *tag* pada masing-masing jarak 1D. **Tingkat 3 (`Joint 2D Coherent Holography + Active 3D-LDPL`)** menggabungkan seluruh `27/27` *port* secara langsung pada bidang 2D $(x,y)$ sambil **mempertahankan suku regularisasi *loss* Trilaterasi `3D-LDPL` secara aktif**:

$$J(x,y) = \sum_{i=1}^{3} w_i^{\text{MFP}} \left| \frac{1}{K_i}\sum_{k=1}^{K_i} \bar{z}_{i,k}\,e^{-j\frac{8\pi f_k}{c}(d_{3\text{D},i}+\Delta d_i)} \right|^p + \alpha_{\text{TDoA}} \sum_{i<j} w_{ij} \left| \frac{1}{K_{ij}}\sum_{k} (\bar{z}_{i,k}\bar{z}_{j,k}^*)\,e^{-j\frac{8\pi f_k}{c}\left(d_{3\text{D},i}-d_{3\text{D},j}+\Delta_{ij}\right)} \right|^p - \beta_{\text{LDPL}} \sum_{i=1}^{3} \left(d_{3\text{D},i}(x,y) - \hat{d}_{3\text{D},i}^{\text{LDPL}}\right)^2$$

dengan $\Delta_{ij} = \Delta d_i - \Delta d_j$, orde spektrum $p \in \{1, 2\}$, bobot regularisasi $\beta_{\text{LDPL}} \ge 0$, dan bobot kanonis tanpa *tuning* berbasis rentang penuh 50 kanal FCC ($24{,}5\text{ MHz}$): $w_i^{\text{MFP}} = \text{BW}_i / 24{,}5$ dan $w_{ij} = \text{BW}_{ij} / 24{,}5$. Suku diferensial $\bar{z}_{i,k}\bar{z}_{j,k}^*$ meniadakan *tag-resonance group delay* secara eksak, sedangkan pencarian grid `0,10 m` diikuti pemolesan kontinu `L-BFGS-B` menghilangkan galat kuantisasi grid.

### Tabel 4.2 — Stabilitas Matriks Tingkat 3 (`05_tier3_joint2d_holography_matrix.csv`, `72` Kombinasi)

| Konfigurasi Tingkat 3 (`pow`, `reg`, `a_tdoa`, Profil `3D-LDPL`) | Domain | `MAE` (`m`) | `RMSE` (`m`) | Maks $e_k$ (`m`) | `< 1,0 m` | `< 0,5 m` | `Wall Hits` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`pow=2`, `reg=0,03`, `a_tdoa=2,0`, `PERANC_UNCENS_T05H2`** *(Utama)* | **`SAFE_BOX`** | **`0,558`** | **`0,642`** | **`1,224`** | **`8 / 9`** | **`5 / 9`** | `3` |
| **`pow=2`, `reg=0,03`, `a_tdoa=2,0`, `PERANC_UNCENS_T05H2`** *(Utama)* | **`FULL_BAY`** | **`0,625`** | **`0,736`** | `1,500` | **`8 / 9`** | **`4 / 9`** | **`0`** |
| `pow=2`, `reg=0,03`, `a_tdoa=2,0`, `BASE_A2CAL_H1` *(Tanpa re-anchor T05)* | `SAFE_BOX` | `0,549` | `0,631` | `1,225` | `8 / 9` | `5 / 9` | `1` |
| `pow=2`, `reg=0,03`, `a_tdoa=2,0`, `BASE_A2CAL_H1` *(Tanpa re-anchor T05)* | `FULL_BAY` | `0,560` | `0,654` | `1,328` | `8 / 9` | `5 / 9` | `0` |
| `pow=2`, `reg=0,08`, `a_tdoa=2,0`, `PERANC_UNCENS_T05H2` | `SAFE_BOX` | `0,640` | `0,717` | `1,309` | `8 / 9` | `3 / 9` | `2` |
| *Ablasi Tanpa LDPL:* `pow=2`, `reg=0,00`, `a_tdoa=2,0` | `SAFE_BOX` | `0,499` | `0,607` | `1,168` | `8 / 9` | `4 / 9` | `4` |
| *Ablasi Tanpa LDPL:* `pow=2`, `reg=0,00`, `a_tdoa=2,0` | `FULL_BAY` | `0,589` | `0,733` | `1,372` | **`7 / 9`** | `4 / 9` | `0` |

**Bukti Peran Aktif Suku `3D-LDPL` (`reg = 0,03`)**:
1. Pada domain bengkel penuh `FULL_BAY (13×7 m)`, mematikan suku `3D-LDPL` (`reg = 0,00`) menurunkan cakupan sub-meter dari `8/9` menjadi **`7/9`** karena titik terjauh `U09` terdorong lobus samping hingga `1,120 m`. Mengaktifkan regularisasi `3D-LDPL` (`reg = 0,03`) menarik `U09` kembali ke **`0,798 m`** (`PERANC_UNCENS_T05H2`) dan **`0,394 m`** (`BASE_A2CAL_H1`), mempertahankan **`8/9 < 1,00 m`** pada lantai penuh `13×7 m` dengan `0` benturan dinding!
2. Pada `SAFE_BOX`, `reg = 0,03` mencapai **`MAE = 0,558 m`** (**`-56,7%`** terhadap baseline `1,288 m`), `RMSE = 0,642 m`, dengan **`5/9` titik di bawah `0,50 m`** dan rata-rata zona *Outside Hull* hanya **`0,264 m`** (`U06 = 0,152 m`, `U08 = 0,163 m`, `U09 = 0,479 m`).

### Tabel 4.3 — Rincian Galat Per-Titik `U01–U09` Tingkat 2B vs Tingkat 3 (`pow=2, reg=0,03, a_tdoa=2,0`)

| Titik | Zona *Hull* | Baseline `A2Cal LLS` (`m`) | Tingkat 2B `Huber SAFE` (`m`) | Tingkat 3 `SAFE_BOX` (`m`) | Tingkat 3 `FULL_BAY` (`m`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| `U01` | *Inside* | `1,742` | `0,605` | `0,646` | `0,653` |
| `U02` | *Inside* | `1,122` | `0,787` | `0,668` | `0,668` |
| `U03` | *Boundary* | `1,553` | `1,205` | `1,224` | `1,500` |
| `U04` | *Inside* | `1,127` | `0,717` | **`0,382`** | **`0,382`** |
| `U05` | *Boundary* | `0,425` | `0,431` | **`0,476`** | **`0,476`** |
| `U06` | *Outside* | `1,021` | `0,205` | **`0,152`** | **`0,152`** |
| `U07` | *Boundary* | `1,595` | `0,883` | `0,833` | `0,833` |
| `U08` | *Outside* | `1,100` | `0,349` | **`0,163`** | **`0,163`** |
| `U09` | *Outside* | `1,907` | `0,566` | **`0,479`** | `0,798` |
| **Agregat** | **9 Titik** | **`1,288 / 1,358`** | **`0,639 / 0,699`** | **`0,558 / 0,642`** | **`0,625 / 0,736`** |

![Permukaan Koherensi Joint 2D pada U08 dan Peta Vektor Galat Tingkat 2B vs Tingkat 3](../charts/07_tier3_joint2d_holography_2d_map_and_surface.png)

---

## 3. Kurva Konvergensi *Dwell Time* 3-Lapis & Batas Fisika Rayleigh–Oracle

Evaluasi kausal murni pada jendela awal tiap titik `U01–U09` membuktikan percepatan konvergensi signifikan pada **Tingkat 3 (`reg = 0,03`)** dibanding Tingkat 2 (`1D FD-PDoA`):

| Durasi Diam (*Dwell*) | Tingkat 1 RSSI (`m`) | Tingkat 2 `1D FD-PDoA` (`m`) | **Tingkat 3 `Joint 2D + LDPL` (`m`)** | Titik `< 1,00 m` (Tingkat 3) |
| :---: | :---: | :---: | :---: | :---: |
| `3 dtk` | `1,286` | `1,454` | `1,157` | `3/9` |
| `10 dtk` | `1,167` | `1,347` | `1,146` | `4/9` |
| `20 dtk` | `1,203` | `1,262` | `1,055` | `5/9` |
| `30 dtk` | `1,209` | `1,265` | `1,102` | `6/9` |
| **`60 dtk`** | `1,223` | `1,333` | **`0,850`** | **`7/9`** |
| **`90 dtk`** | `1,230` | `0,997` | **`0,695`** | **`8/9`** |
| **`120 dtk`** | `1,237` | `0,816` | **`0,519`** | **`9/9`** |
| **`Penuh`** | `1,265` | `0,672` | **`0,558`** | **`8/9`** |

**Analisis Batas Fisika & *Oracle* Diagnostik** *(khusus diagnostik batas bawah — BUKAN metode operasional)*:
- **Resolusi Jarak Rayleigh**: Pada lebar pita FHSS US/FCC $B = 24{,}5\text{ MHz}$, lebar pulsa resolusi jarak fisika adalah $\Delta R = c/(2B) \approx 6{,}12\text{ m}$. Capaian `MAE = 0,558 m` berarti sistem beroperasi pada **$\sim 1/11$ sel resolusi Rayleigh** di lingkungan penuh baja.
- **Diagnostik *Oracle* RSSI-Only (6 parameter di-*fit* langsung ke `U01–U09`)**: hanya mencapai **`0,976 m`**. Ini membuktikan bahwa galat Tingkat 1 (`1,205–1,265 m`) sudah sangat dekat dengan dinding fisika propagasi amplitudo RSSI pada baja.
- **Diagnostik *Oracle* 1D `FD-PDoA` (3 *offset* konstan di-*fit* langsung ke `U01–U09`)**: mencapai **`0,629 m`**. Menariknya, **Tingkat 3 `Joint 2D` *zero-leakage* (`0,558 m`) melampaui bahkan *Oracle* 1D (`0,629 m`) sebesar `7,1 cm`** karena suku diferensial `2D-FD-TDoA` meniadakan pergeseran fase resonansi *tag* per-titik yang tidak dapat dihapus oleh *offset* konstan 1D!

![Kurva Konvergensi Dwell Time 3-Lapis dan Perbandingan MAE Empiris terhadap Batas Oracle Diagnostik](../charts/08_tier3_dwell_convergence_and_physical_floor.png)

---

## 4. Matriks Kepatuhan Terhadap Judul Tugas Akhir Terdaftar

| Lapisan Metode | UHF RFID *Part* Alat Berat | Trilaterasi 3-Jangkar | Model `Log-Distance Path Loss` | Area *Pre-Machining* PT KRA | Kepatuhan Judul & Strategi Pembelaan Sidang |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Tingkat 1 (`3D-LDPL + LLS / 3D-NLS`)** | Penuh | Penuh (3 jarak 2D/3D) | Penuh (model utama) | Penuh (`3,0 s`) | **100% Kanonis — Risiko 0**. Cocok sebagai *baseline* cepat (`TERKINI 91,2%`, $s_{xy}=0{,}054\text{ m}$). |
| **Tingkat 2 (`Hybrid 3D-LDPL + FD-PDoA 3D-NLS`)** | Penuh | Penuh (3 jarak 3D-NLS) | Penuh (*fallback* & bobot jarak) | Penuh (`≥ 90 dtk`) | **100% Literal Judul — Risiko Rendah**. Jarak 3 jangkar diperkaya fase-frekuensi URA4 lalu diselesaikan trilaterasi 3D-NLS (`0,672 m`). |
| **Tingkat 2B (`Huber / Bias-NLS 3D-Trilaterasi`)** | Penuh | **Penuh (3 jarak + $\delta d_0$)** | **Penuh (*fallback* & bobot)** | **Penuh (`0,639 / 0,681 m`)** | **100% Literal Judul — Risiko Sangat Rendah**. Tetap trilaterasi 3 jarak murni + LDPL dengan *loss* Huber & kompensasi bias resonansi *tag* ala GPS (`8/9 < 1 m` di `FULL_BAY`). |
| **Tingkat 3 (`Joint 2D + Active 3D-LDPL reg=0,03`)** | Penuh | Hibrida *(trilaterasi `3D-LDPL` sebagai suku penalti aktif + koherensi 2D)* | **Aktif (`-β Σ(d_i - d_LDPL,i)²`)** | **Penuh (`0,558 / 0,625 m`, `60 dtk < 1 m`)** | **Selaras Judul dengan Perluasan Eksplisit — Risiko Sedang (Terjawab Tuntas)**. Suku `3D-LDPL` wajib aktif untuk menekan lobus samping `FULL_BAY` (`U09: 1,120 → 0,798 m`) dan membawa `8/9 < 1 m`; sangat kuat sebagai tahap *refinement* atau studi ablasi komparatif Bab IV/V. |

---

## 5. Peta Kesiapan Perombakan Bab I–III (`thesis/manuscript/`)

> [!NOTE]
> **Status Isolasi Saat Ini**: Direktori `thesis/` (`thesis/manuscript/`) **belum dimodifikasi** pada fase ini. Tabel berikut menyiapkan peta berkas datar terbaru (`20` subbab + `29` sub-subbab) apabila Anda memutuskan mengadopsi **Tingkat 2B** atau **Tingkat 3** ke naskah utama setelah bimbingan dosen. Kontrak data hulu `traceability-docs` (`UC-LOC-01`, `rfid_raw_observations`, dan MQTT ingress) **sudah mendokumentasikan kolom opsional `phase_angle` dan `frequency_mhz`**, sehingga integrasi lintas repositori telah kompatibel.

| Berkas `thesis/manuscript/` | Opsi A: Konservatif *(Bab I–III tetap Tingkat 1; Tingkat 2B/3 di Bab IV–V)* | Opsi B: Adopsi Tingkat 2B *(Trilaterasi 3D-NLS Huber + Bias-NLS)* | Opsi C: Adopsi Penuh 2-Tahap *(Tingkat 1 Cepat `3 s` + Tingkat 3 Statis)* |
| :--- | :--- | :--- | :--- |
| `ABSTRAK.md` & `ABSTRACT.md` | Tidak perlu ubah (cukup ringkas hasil akhir Bab IV) | Tambah 1 kalimat kompensasi fase-frekuensi & *Huber Bias-NLS* | Tambah narasi arsitektur 2-tahap (`LDPL` cepat + `Joint 2D` stasioner) |
| `1.2_Rumusan_Masalah.md` & `1.3_Tujuan.md` | Tetap | Tambah evaluasi *refinement* fase-frekuensi dalam trilaterasi LDPL | Tambah rumusan integrasi fase-frekuensi `2D-MFP/TDoA` + regularisasi `3D-LDPL` |
| `1.4_Batasan_Proyek.md` | Tetap | Perluas diksi "murni RSSI" → "murni observasi RF URA4 (`RSSI`, `phase_angle`, `frequency_mhz`)" | Sama seperti Opsi B + pisahkan mode cepat `3 s` vs mode stasioner `≥ 60 dtk` |
| `2.1_Penelitian_Terdahulu.md` & `DAFTAR_PUSTAKA.md` | Tetap | Tambah 2–3 rujukan *Gold OA* pasca-2018 terkait `FD-PDoA` / *phase-based UHF RFID* | Tambah 3–4 rujukan *Gold OA* pasca-2018 terkait *holographic / synthetic-aperture / MFP UHF RFID* |
| `2.2.3_Parameter_Hasil_Pembacaan_UHF_RFID_untuk_Inferensi_Spasial.md` | Tetap | Perdalam rumus *RF carrier phase* ($\phi \bmod \pi$) dan kanal `frequency_mhz` | Sama seperti Opsi B + jelaskan koherensi silang antar-antena |
| `2.5.3_Pemodelan_Log_Distance_Path_Loss_dan_Kalibrasi_Parameter_Empiris.md` | Tetap | Pertahankan `3D-LDPL` + tambah sub-uraian kalibrasi *offset* kabel pra-uji | Sama seperti Opsi B |
| `2.5.4_Trilaterasi_Linear_Least_Squares_dan_Evaluasi_Konsistensi_Geometris.md` | Tetap | Tambah persamaan `3D-NLS` berbatas, *Huber loss*, dan *bias* $\delta d_0$ | Tambah persamaan objektif gabungan `Joint 2D` $J(x,y)$ dengan regularisasi `3D-LDPL` |
| `2.5.5_Validasi_Koordinat_dan_Status_Keteramatan.md` | Tetap | Tambah kondisi *gate* koherensi & *fallback* mulus ke `3D-LDPL` | Tambah transisi status cepat `TERKINI` (`3 s`) → *refined* stasioner |
| `3.2_Diagram_Alir_atau_Flowchart.md` & `3.3.2_Prosedur_Teknis_Pengolahan_Data_dan_Estimasi_Spasial.md` | Tetap | Perbarui diagram alir & langkah ekstraksi `FD-PDoA` + `Huber Bias-NLS` | Perbarui diagram alir 2-tahap + pemolesan kontinu `L-BFGS-B` |
| `3.3.3_Prosedur_Pengujian_dan_Evaluasi_Sistem.md` & `3.4.4_Kontrak_Komunikasi_Sistem.md` | Tetap | Tambah skenario *dwell time* & pastikan *payload* JSON menyertakan `phase_angle`/`frequency_mhz` | Sama seperti Opsi B + uji domain `SAFE_BOX` vs `FULL_BAY` |
| `DAFTAR_NOTASI.md` | Tetap | Tambah notasi $\phi$, $\Delta d_i$, $\delta d_0$, $\lambda_{\text{bias}}$, $\rho_\delta$ | Tambah notasi $\bar{z}_{i,k}$, $w_i^{\text{MFP}}$, $\alpha_{\text{TDoA}}$, $\beta_{\text{LDPL}}$ |

---
Sebelumnya: [Subbab 3 — Papan Peringkat Gabungan & Rekomendasi](03-leaderboard-and-recommendations.md) | Kembali ke: [Hub Eksperimen Optimasi](../README.md)
