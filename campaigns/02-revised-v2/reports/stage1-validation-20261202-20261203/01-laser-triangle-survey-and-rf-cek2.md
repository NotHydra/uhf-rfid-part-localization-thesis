# 01 — Survei Laser Segitiga `L = 3,000 m`, Perbaikan *Coax Swap*, & Tuning RF Cek 2 (`2 Desember 2026`)

Subbab ini mendokumentasikan tahapan survei geometris lapangan, verifikasi pemetaan *port* koaksial, diagnostik *root cause* 5 lapis, serta eksperimen A/B konfigurasi RF Chainway URA4 (Cek 2) sepanjang **2 Desember 2026 (`08:41–16:47 WITA`)**.

---

## 1. Survei Laser & Penutupan Geometri Segitiga Antena (`08:41 – 10:08 WITA`)

### 1.1 Dasar Metodologis Penutupan 2D (Literatur *Gold Open Access*)
Pada pukul `08:41 WITA`, pengukuran laser 1D awal `(0,0) → A1` dan `A1 → T01` telah mencapai galat `< 1 cm`, namun `A3` belum ditarik. Berdasarkan **Bartoszek dkk. (2026)** ([`10.3390/app16042142`](https://doi.org/10.3390/app16042142)), kecocokan jarak 1D tunggal tidak mengunci sudut azimut $\theta$ pada bidang 2D sehingga berisiko menimbulkan bias koordinat jangkar dan degradasi GDOP. Oleh karena itu, `A2` dikunci sebagai datum pangkal dan penutupan sudut siku-siku `90°` wajib diverifikasi langsung lewat hipotenusa `A1 ↔ A3 = 4,243 m` (mentoleransi rotasi global terhadap garis cat kuning bengkel yang sedikit miring selama jarak aman tepi tetap `≥ 0,55 m`).

### 1.2 Log Pengukuran *Bosch GLM 40* & Koreksi Sudut `A3`

| Waktu (`WITA`) | Objek Pengukuran | Data Mentah Pengukuran | Analisis & Keputusan Koreksi |
| :--- | :--- | :--- | :--- |
| `08:54–08:55` | Penarikan ulang **`A1`** dari `A2` | Jarak tepi cat kuning Barat = **`74,2 cm`** (meteran); `4×` tembakan *Bosch GLM 40* `A2 ↔ A1` = **`3,009 m`**, **`2,976 m`**, **`3,010 m`**, **`3,007 m`**. | `2,976 m` diidentifikasi sebagai *outlier* kemiringan laser; rerata `3` tembakan konsisten = **`3,0087 m`** (`+0,9 cm`, masuk toleransi `3,000 m ± 1,0 cm`). **`A1` dikunci.** |
| `09:11–09:12` | Penarikan awal **`A3`** dari `A2` | `A2 ↔ A3 = 3,000 m` (meteran); `4×` tembakan `A1 ↔ A3` = **`4,202 / 4,202 / 4,205 / 4,205 m`** (rerata **`4,2035 m`**); tepi cat kuning Utara = **`67,2 cm`**. | Aturan Kosinus menghasilkan sudut internal $\angle\text{A1-A2-A3} = \mathbf{88{,}95^\circ}$ (`-1,05°` lancip). Instruksi koreksi: ayunkan `A3` sejauh **`5,5 cm` ke Utara** sepanjang busur `3,000 m` (proyeksi tepi Utara **`61,7 cm ≥ 55 cm`**). |
| **`09:44–10:08`** | Penutupan akhir **`A3`** | `A2 ↔ A3 = 3,000 m`; `4×` tembakan *Bosch GLM 40* **`A3 ↔ A1 = 4,241 m`** (`0 mm` sebaran). | Deviasi hanya **`-2 mm`** terhadap nominal Pythagoras `4,243 m` (sudut internal $\approx 89{,}96^\circ$). **Segitiga antena `A1–A2–A3` tertutup presisi dan dikunci.** |

---

## 2. Diagnostik Pra-Grid: *Coax Swap* `Port 1 ↔ Port 3` & Klaster Lantai (`10:56 – 14:54 WITA`)

1. **Verifikasi Awal URA4 (`10:56–11:28 WITA`)**: Tripod dibiarkan terpasang untuk uji cakupan awal sebelum menandai lantai grid; inspeksi *logcat* URA4 (`PID 8932`) mengonfirmasi `Port 1–3` aktif pada `+30,0 dBm`, `freq_mode = 8`, *time skew* `-21 ms`, dan aliran MQTT stabil ke `rfid_raw_observations`.
2. **Temuan & Perbaikan Kabel Tertukar `Port 1 ↔ Port 3` (`13:01–13:52 WITA`)**:
   - **Sebelum perbaikan**: `TAG #07` (`E280689400004035E345D8F2`) di depan `A1` justru masuk ke **`Port 3`** (`226×`, `-77,9 dBm`), sementara `TAG #01` (`E280689400005035E34178F1`) di depan `A3` masuk ke **`Port 1`** (`265×`, `-77,2 dBm`).
   - **Pasca-perbaikan (`13:50:50 WITA`)**: Pemetaan 1:1 terverifikasi langsung pada jendela `13:50:45–13:51:46 WITA` (`TAG #07 → Port 1`: `26×`, `-77,5 dBm`; `TAG #04 → Port 2`: `8×`, `-78,0 dBm`; `TAG #01 → Port 3`: `50×`, `-77,0 dBm`).
3. **Kegagalan Cakupan Multi-*Port* di Lantai Beton (`z = 0 cm`, `13:54–14:30 WITA`)**:
   - `TAG #04` di lantai `T01` (`13:53:49–13:54:23`): `25/25` bacaan hanya di `Port 2` (`-76,1` s.d. `-79,2 dBm`).
   - Klaster heksagonal 7 *tag* (`#01, #02, #03, #04, #06, #07` mengelilingi `#09`) di lantai (`14:05–14:20`): **`0/7` *tag* terbaca pada `> 1` *port*** baik pada orientasi acak maupun seragam akibat *detuning* dielektrik lantai beton dan *shadowing* antar-*tag*.
4. **Uji Elevasi Terisolasi `TAG #09` di `U05` (`d_2D = 2,12 m`, `14:32–14:54 WITA`)**:
   - Pada lantai (`z = 0 cm`, `14:33`): hanya `Port 2` (`81×`, `-77,6 dBm`).
   - Diangkat ke **`z = 35 cm`** (dudukan non-logam): tangkapan 3-*port* pertama terjadi pada `14:39:10–14:39:43` (`P1=1 / P2=46 / P3=78`); kemiringan `45°` ke atas membutakan `A1/A3` (`0 / 132 / 0`); putaran tegak menengah (`14:51:05–14:51:42` inklusif CSV) menghasilkan **`Port 1 = 64×` (`-77,54 dBm`)**, **`Port 2 = 5×` (`-77,70 dBm`)**, **`Port 3 = 180×` (`-77,39 dBm`)** — menunjukkan `Port 2` masih tercekik parah.

---

## 3. Audit Akar Masalah 5 Lapis & Eksperimen A/B Cek 2 (`15:00 – 16:47 WITA`)

Pada rentang `15:01–15:28 WITA`, `Port 2` konsisten tertinggal (`3–7 reads/mnt`, `-77,9` s.d. `-78,1 dBm`) jauh di bawah `Port 1` (`75–85/mnt`) dan `Port 3` (`325–329/mnt`). Audit lintas lapisan mengidentifikasi **5 faktor**:
1. **Pola Radiasi *Patch* Terarah vs. Geometri `180°`**: Tag `EL-UHF-MT05` memiliki satu *lobe* *broadside* dengan *null* tajam di `±90°`/`180°`, sementara pada `U05` posisi `A1` (`225°`) dan `A3` (`45°`) berhadapan `180°` dengan `A2` (`135°`) tegak lurus `90°`.
2. **Tebing Sensitivitas (`-77,5 dBm`)**: Margin terhadap batas putus (`-80` s.d. `-83 dBm`) hanya `2,5–5 dB`.
3. ***Detuning* Beton & Sudut Depresi `T01`**: Posisi lantai `z = 0 cm` pada jarak `0,57 m` (`T01`) jatuh di sudut depresi `68,7°` (di luar *beamwidth* vertikal `-3 dB` Ant-RC05 sebesar `±35°` di sekitar *downtilt* `30°`).
4. **Dua Celah Konfigurasi SDK URA4**: Inspeksi *bytecode* `DeviceAPI_ver20251103_release.aar` membuktikan `setFrequencyMode(8)` memilih pita **USA (`902–928 MHz`)** sedangkan `63` (`0x3F`) memilih **Indonesia (`920–923 MHz`)**, dan `ChainwayRfidAdapter` sebelumnya tidak memanggil `setGen2()`, `setRFLink()`, `setTagFocus()`, maupun `InventoryParameter` untuk sudut fase/frekuensi.
5. **Validitas *Pipeline* Backend**: Seluruh `48.633` observasi awal masuk bersih (`0–1 dtk` *skew*, `0` konflik Profile C); status `FAILED` pada `rfid_coordinates_history` semata akibat `Port 2` gagal memenuhi syarat $M_{\min} = 5$ dalam jendela `3 dtk`, sedangkan `OUT_OF_BOUNDS` akibat bundel kalibrasi lama `CALIB-PREMACHINING-FIELD-20261117`.

### 3.1 Hasil Uji A/B Langsung Cek 2 (`TAG #09` Stasioner, `PID 15114`)

| Varian Profil RF URA4 | Pita Frekuensi Teramati | Hasil Empiris 3-*Port* | Keputusan |
| :--- | :---: | :--- | :---: |
| `freq_mode = 63` + `Miller-4` / `Miller-8` | `923,75–924,75 MHz` | Membutakan **`Port 1` & `Port 2` (`0 reads`)**. | **Ditolak** |
| `freq_mode = 8` + `Miller-4` | `902–928 MHz` | Memulihkan `Port 1` (`56`), namun `Port 2` tetap lemah (`2`). | **Ditolak** |
| **`freq_mode = 8` + `Miller-8` (`rf_link = 0`) + `Gen2 S0` (`target = 0`, `tagFocus = false`) + `phaseFreq = true`** | **`902–928 MHz`** | **Ketiga *port* seimbang `5–7 Hz` (`346–384 reads/mnt/port`, `-77,71` s.d. `-78,07 dBm`, `15:59–16:01 WITA`) + `100% phase_angle` (`0–359°`)**. | **DIKUNCI** *(Batasan Riset Pra-Produksi)* |

> [!WARNING]
> **Catatan Kepatuhan Spektrum (KEPMEN KOMINFO No. 260 Tahun 2024)**: Profil `freq_mode = 8` (`902–928 MHz`, `+30,0 dBm` + `5 dBi` dikurangi rugi kabel) dipertahankan sementara untuk kontinuitas eksperimen pra-produksi `Tahap 2` karena profil `0x3F` pada *firmware* SDK Chainway URA4 secara empiris memancarkan `923,75–924,75 MHz` (rentan terhadap *multipath dead spot* sempit di atas beton dan membutakan `Port 1/2`), sedangkan regulasi resmi Indonesia **KEPMEN KOMINFO No. 260 Tahun 2024** membatasi RFID *Short Range Devices* pada pita **`920–923 MHz`** (izin kelas umum `≤ 26,02 dBm` EIRP). Selain itu, sebelum Hari-2 `Tahap 2` (`7 Des 2026`), kolom nullable `frequency_mhz` ditambahkan ke `rfid_raw_observations` agar kanal FHSS tiap bacaan terekam untuk audit selektivitas frekuensi (**Motroni, Buffi, & Nepa, 2021** `10.1109/ACCESS.2021.3052316`).

![Diagnostik RF Hari-1 Setup PROPOSED: Coax Swap, Cek 2 RF Tuning, dan Aktivasi Sudut Fase](../../charts/validasi_tahap1_20261202_cek2_rf_tuning_dan_fase.png)

![Full Timeline Kronologis RSSI Tahap 1 Hari-1 2 Des 2026 Seluruh EPC](../../charts/stage1-analytics/tahap1_20261202_full_timeline_rssi.png)

### 3.2 Ketidakstabilan Dudukan Non-Logam & Instrumen Pemantau *Real-Time* (`16:05 – 16:47 WITA`)
- Meski Cek 2 telah menyeimbangkan laju baca, pemutaran horizontal `TAG #09` di atas **dudukan non-logam** (`16:05–16:26 WITA`) tetap membuat salah satu *port* anjlok ke `0` (mis. `16:10`: `P1=2, P2=18, P3=35`; `16:12`: `P1=0, P2=0, P3=4` `-81,15 dBm`). Fenomena ini disebabkan anisotropi bidang-E/bidang-H *patch* linier pada sudut elevasi landai (`27,4°`) dan hilangnya bidang pantul logam yang diperlukan antena *on-metal* (ilustrasi 3-panel di bawah).
- Untuk mempercepat verifikasi lapangan, pemantau *real-time* berbasis WebSocket **`/pre-machining/antennas`** (`10 s` *sliding window* lintas 3 *port*) diaktifkan pada `16:47 WITA` dan digunakan langsung pada pengujian *part* baja serta `Tahap 1` Hari-2.

![Diagram 3-Panel Pola Radiasi Patch On-Metal, Sudut Elevasi 27,4 Derajat, dan Pengaruh Orientasi Tag](../../charts/validasi_tahap1_20261202_pola_radiasi_dan_orientasi_tag.png)

---
Dataset terkait: [`raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv`](../../datasets/raw_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv) | [`hist_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv`](../../datasets/hist_validasi_tahap1_20261202_1129_1741_wita_all_epcs.csv)  
Lanjut ke: [`02-steel-part-breakthrough-and-stage1-pass.md`](02-steel-part-breakthrough-and-stage1-pass.md) | Indeks: [`README.md`](README.md)
