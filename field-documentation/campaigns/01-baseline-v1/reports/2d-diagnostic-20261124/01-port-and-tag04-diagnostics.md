# Subbab 01: Diagnostik Port Koaksial, Remediasi OOM *Ingress*, dan Uji Multi-Antena `TAG #04`

Subbab ini mendokumentasikan fase prapengujian di Area *Pre-Machining* pada **24 November 2026 (`14:45–17:21 WITA`)**, sebelum eksekusi grid 9 titik dijalankan. Seluruh pembacaan mentah fase ini tersimpan permanen di [`raw_eval2d_diagnostik_20261124_1445_1721_wita_pretest_all_epcs.csv`](../../datasets/raw_eval2d_diagnostik_20261124_1445_1721_wita_pretest_all_epcs.csv) sebanyak **`178.502` baris** (`80.238` baris `TAG #04`, `36.910` `TAG #07`, `31.038` `TAG #03`, `14.521` `TAG #05`, `6.652` `TAG #10`, dan `9.143` `TAG #09` sebelum pukul `17:22 WITA`; total gabungan seharian `14:45–17:45 WITA` untuk `TAG #05` `22.167` baris dan `TAG #10` `9.371` baris).

---

## 1. Verifikasi Awal & Deteksi Gejala Anomali (`14:45–14:53 WITA`)

1. **Konektivitas Perangkat**: `perangkat-ura4` (`jaringan-lokal-ura4`) dan `perangkat-tc21` (`jaringan-lokal-tc21`) terhubung daring melalui Tailscale dan ADB. Seluruh 8 kontainer Docker berjalan, namun `traceability-ingress` mencatat status `Up 10 minutes` pada pukul `14:51 WITA` sebagai indikasi awal *restart* berkala.
2. **Pembacaan Awal di Tengah Bay**: Dua *tag* aktif di `rfid_raw_observations`: **`TAG #05`** (`E280689400004035E34544F1`, terikat pada *part* `PART-V1-02`) dan **`TAG #10`** (`E280689400004035E344D0F1`, *available*). Antara `14:51:28–14:51:58 WITA`, ketiga *port* sempat membaca `TAG #05` (`Port 1`: `11` bacaan `-75,65 dBm`; `Port 2`: `3` bacaan `-78,27 dBm`; `Port 3`: `226` bacaan `-74,81 dBm`), namun pada `14:53:15–14:53:48 WITA` pembacaan menyusut ke `Port 3` (`186` bacaan), `Port 2` (`3`), dan `Port 1` (`0`), sehingga `rfid_coordinates_current` tertahan `STALE` di `(1,658; 6,771)` sejak `14:45:23 WITA`.

---

## 2. Tes Isolasi 3-*Tag* Jarak `50 cm` & Temuan Kabel `Port 1 ↔ Port 3` Tertukar (`14:56–15:02 WITA`)

Untuk memastikan kesesuaian fisik antena terhadap *port* *reader* Chainway URA4, peneliti meletakkan 3 *tag* uji khusus pada jarak ~`50 cm` di depan masing-masing panel Ant-RC05. Pemeriksaan langsung `logcat` URA4 dan tabel PostgreSQL dalam jendela `45 detik` hingga `14:57:10 WITA` membuktikan pemasangan kabel koaksial `Port 1` dan `Port 3` tertukar:

| Penempatan Fisik (`~50 cm`) | *Port* Seharusnya | *Port* Terbaca Sebelum Tukar (`14:57:10 WITA`) | *Port* Terbaca Sesudah Tukar (`15:01:44 WITA`) | Laju Baca Stabil Pasca-Tukar (`15:02:48 WITA`) |
| :--- | :---: | :--- | :--- | :--- |
| **`TAG #03`** (`E280689400005035E34904FB`) di **Antena 1** | `Port 1` | **`Port 3`** (`10` bacaan, `-75,33 dBm`; bersama `TAG #05` `338` bacaan) | **`Port 1`** (`3` bacaan, `-75,07 dBm`; bersama `TAG #05` `222` bacaan `-75,31 dBm`) | `Port 1` baca `TAG #05` `234` / `30 dtk` (**`7,80 Hz`**; `6,60 Hz` / `10 dtk`, `-75,04 dBm`) |
| **`TAG #07`** (`E280689400004035E345D8F2`) di **Antena 2** | `Port 2` | **`Port 2`** (`353` bacaan, `-74,64 dBm`) — *sesuai* | **`Port 2`** (`229` bacaan, `-74,47 dBm`) | `235` bacaan / `30 dtk` (**`7,83 Hz`**; `6,60 Hz` / `10 dtk`, `-74,29 dBm`) |
| **`TAG #09`** (`E280689400005035E3490CF3`) di **Antena 3** | `Port 3` | **`Port 1`** (`328` bacaan, `-75,21 dBm`) | **`Port 3`** (`227` bacaan, `-74,91 dBm`) | `234` bacaan / `30 dtk` (**`7,80 Hz`**; `6,60 Hz` / `10 dtk`, `-74,56 dBm`) |

Setelah kabel koaksial `Port 1` dan `Port 3` dipertukarkan pada konektor URA4 (`15:01 WITA`), pemetaan fisik **1:1** pulih sepenuhnya dengan *throughput* sangat simetris pada kisaran **`6,60–7,83 Hz`** per *port*.

---

## 3. Analisis Akar Masalah Jarak Baca & Geometri *Off-Boresight* (`15:03–15:16 WITA`)

Peneliti sempat mengobservasi kesan jarak baca melemah pada `TAG #05` saat ditempatkan di tengah bay `(6,50 m; 3,50 m)` (`15:05:59–15:07:59 WITA`: hanya `Port 2` yang membaca `706` kali pada rata-rata `-78,38 dBm`, sedangkan `Port 1` dan `Port 3` bernilai `0`). Audit parameter dan vektor geometri membuktikan bahwa daya pancar *reader* tetap normal:

1. **Verifikasi Profil RF Intak (`15:04–15:05 WITA`)**: `edge_device_configuration_versions` memastikan `rf_power_dbm = 30.0`, `gen2_session = S1`, `gen2_q_value = 4`, dan `scan_interval_ms = 100`. Pembacaan `TAG #10` pada jarak dekat pukul `15:05:21 WITA` mencapai **`-50,10 dBm`** (`Port 2`) dan **`-52,20 dBm`** (`Port 1`), menyingkirkan dugaan degradasi modul RF *reader*.
2. **Redaman Orientasi Datar (*Grazing Angle*)**: Penempatan *on-metal tag* sejajar lantai pada komponen baja rendah ($z_{\text{tag}} \approx 0\text{–}0{,}30\text{ m}$) melemahkan penguatan radiasi efektif serta memicu interferensi pantulan dua jalur (*two-ray ground reflection*), selaras dengan temuan segmen `O1` pada kalibrasi Antena 1 (`-75,74 dBm` pada jarak `1,00 m`).
3. **Geometri *Off-Boresight* di Tengah Bay `(6,50; 3,50)` terhadap Lebar Berkas Ant-RC05 ($\pm 35^\circ$)**:
   - **Antena 1** `(0,20; 3,40)`, azimut `+45°`: jarak **`6,30 m`**, arah vektor `+0,9°` $\rightarrow$ simpangan **`-44,1°` *off-boresight*** (di luar batas utama $\pm 35^\circ$).
   - **Antena 2** `(0,20; 6,80)`, azimut `-45°`: jarak **`7,11 m`**, arah vektor `-27,6°` $\rightarrow$ simpangan **`+17,4°`** (berada di dalam lobus utama *boresight*).
   - **Antena 3** `(3,60; 6,80)`, azimut `225°`: jarak **`4,39 m`**, arah vektor `-48,7°` $\rightarrow$ simpangan **`+86,3°` *off-boresight*** (hampir tegak lurus/belakang lobus utama).
4. **Fluktuasi Intermiten Sesi Tengah Bay (`15:09–15:16 WITA`)**: Tabel *live* juga merekam *dropout* sesaat `Port 1` pada `15:09:43 WITA` (pulih ke `206–209` bacaan `TAG #03` pada `-70,92` hingga `-71,07 dBm`) serta jeda `Port 3` sebelum kembali aktif pada `15:18:31 WITA`.

---

## 4. Audit Kesehatan *Stack* & Remediasi OOM `512 MB` `traceability-ingress` (`15:18–15:21 WITA`)

Pada audit menyeluruh pukul `15:18:30 WITA`, perangkat URA4 (`temp = 45,4°C`, `pending = 20`, `scanning = true`, `storage = 27%`), `failed_jobs = 0`, serta 7 kontainer lainnya (`Up 8 hours`) tercatat sehat. Sebaliknya, `traceability-ingress` baru saja mengalami *restart* (`Up 4 minutes`) dengan pemakaian RAM mencapai **`287,4 MiB`** dan galat fatal pada log:

```text
PHP Fatal error: Allowed memory size of 536870912 bytes exhausted (tried to allocate 2097152 bytes) in /var/www/html/vendor/laravel/telescope/src/Watchers/FetchesStackTrace.php on line 17
```

- **Akar Masalah**: `AppServiceProvider.php` sebelumnya mendaftarkan Laravel Telescope secara paksa pada kondisi `$this->app->environment('local') || config('telescope.enabled')` sehingga mengabaikan `TELESCOPE_ENABLED=false`, sementara kontainer daemon jangka panjang (`ingress`, `horizon`, `scheduler`) mewarisi `TELESCOPE_ENABLED=true` dan menumpuk *stack trace* PHP hingga menembus batas memori `512 MB`.
- **Perbaikan yang Diterapkan**:
  1. Memperbarui [`AppServiceProvider.php`](../../../../../../kra-traceability-workspace/workspace/repository/traceability-application-server/app/Providers/AppServiceProvider.php) (komit `2863723`) agar `$shouldRegisterTelescope` menghormati `(bool) config('telescope.enabled', false) && ! $this->app->environment('testing')`.
  2. Menambahkan `TELESCOPE_ENABLED: "false"` untuk layanan daemon `horizon`, `scheduler`, dan `ingress` di [`docker-compose.dev.yml`](../../../../../../kra-traceability-workspace/workspace/repository/traceability-application-server/docker-compose.dev.yml) (komit `2c3e36d`) serta `ingress` di [`docker-compose.prod.yml`](../../../../../../kra-traceability-workspace/workspace/repository/traceability-application-server/docker-compose.prod.yml) (komit `bb363d0`).
- **Hasil Verifikasi**: Konfigurasi `docker compose config -q` (dev/prod), `vendor/bin/pint --test`, `vendor/bin/pest tests/Feature/FrameworkBootTest.php` (`2 passed, 9 assertions`), dan `git diff --check` seluruhnya lolos. Konsumsi RAM `traceability-ingress` turun drastis ke rentang stabil **`59,25–70,48 MiB`** dengan ingesti 3-*port* aktif (`123 / 125 / 11` baris dalam `15 dtk` pada `15:21:41 WITA`) dan nol *restart* lanjutan (`Up 2 hours` terpantau hingga pukul `17:21 WITA`).

---

## 5. Verifikasi Pelacakan Multi-Antena `TAG #04` (`15:21–15:44 WITA`)

Setelah remediasi *ingress*, pengamatan langsung terhadap **`TAG #04`** (`E280689400005035E347D4F1`) menunjukkan keterbacaan serempak oleh ketiga *port* selama beberapa menit berturut-turut (`15:40–15:44 WITA`: `Port 1` `51–84` bacaan/menit [`1,57 Hz`, `-74,15 dBm`], `Port 2` `409–421` bacaan/menit [`6,60 Hz`, `-69,56 dBm`], `Port 3` `303–419` bacaan/menit [`6,33 Hz`, `-74,58 dBm`]).

- **Keluaran Koordinat Real-Time**: `TAG #04` berhasil memicu pembaruan `rfid_coordinates_current` secara nyata pada `(1,667; 5,793)` [`15:21:55`], `(1,854; 5,809)` [`15:22:36`], `(1,601; 5,340)` [`15:30:00`], `(1,710; 5,534)` [`15:41:22`], `(1,796; 5,731)` [`15:41:55`], serta `(1,899; 6,357)` [`16:57:25 WITA`].
- **Rasio Siklus Inferensi**: Pada jendela `15:41–15:44 WITA`, `rfid_coordinates_history` mencatat **`128` siklus `CURRENT`** berbanding **`388` siklus `FAILED`**, terutama karena laju baca `Port 1` (`1,57 Hz` akibat berbagi *time-slot* dengan *tag* lantai `TAG #03`) sering berada di bawah ambang minimum `M_min = 5` sampel dalam jendela geser `2,5 detik`.
