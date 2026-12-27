# Subbab 02: Eksekusi 9 Titik *Part* Logam (`TAG #05`) & Tahan Statis 5 Menit

Subbab ini mendokumentasikan pengambilan data *baseline safety-net* menggunakan **`TAG #05`** (`E280689400004035E34544F1`) terpasang pada *part-associated tag carrier* komponen baja **`PART-V1-02`** melintasi seluruh 9 titik grid `3×3` (`16:03–16:39 WITA`), dengan total **`18.980` baris *raw*** di [`raw_eval2d_diagnostik_20261127_1440_1700_wita_tag05_part.csv`](../../datasets/raw_eval2d_diagnostik_20261127_1440_1700_wita_tag05_part.csv).

---

## 1. Pemulihan *Pipeline* & Pemetaan Konteks (`14:49–14:53 WITA`)

- **Kondisi Perangkat URA4 (`5c571638`)**: Sebelum pengujian dimulai, reader dipastikan daring melalui tautan jaringan lokal perangkat dalam kondisi sehat (`scanning = true`, `temp = 38,6°C`, `rf_power_dbm = 30,0`, `gen2_session = S1`, `gen2_q_value = 4`, `scan_interval_ms = 100`).
- **Pembukaan Blokir Ingestion Profile A**: Terdeteksi 1 baris `rfid_antenna_machine_mappings` residual Gedung *Machining* (`ST-WIP-MACH-02`, `is_active = true`) yang mengarahkan ingesti ke Profile C sejak `26 Nov 09:08 WITA`. Penonaktifan (`is_active = false` pukul `14:53:42 WITA`) langsung mengembalikan pencatatan kontinu `rfid_coordinates_history` (`LDPL_LLS`).
- **Pembaruan UI Pengawasan**: Sebelum sesi sore dimulai, kode di `traceability-application-server` diperbarui untuk memprioritaskan `tag_alias` pada `/admin/edge-devices` dan format `{part} - {tag}` pada `/location/pre-machining` (tervalidasi melalui *headless Chrome* sebelum turun lapangan).

---

## 2. Kronologi Eksekusi 9 Titik `T01–T09` & Variasi Orientasi `T05`

Urutan eksekusi aktual di lapangan berlangsung searah kontur lantai bengkel: **`T01 → T02 → T03 → T06 → T09 → T08 → T05 (Tahan Statis 5 Menit) → T07 → T04`**:

| Urutan | Titik (`m`) | Jendela Stasioner (`WITA`) | `Port 1` ($N_{\text{raw}}$ / Mean) | `Port 2` ($N_{\text{raw}}$ / Mean) | `Port 3` ($N_{\text{raw}}$ / Mean) | Estimasi *Live* & Catatan Lapangan |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| 1 | **`T01`** `(0,70; 6,30)` | `16:03:45–16:06:10` | `17` / **`-71,76`** | `1.291` / **`-71,10`** | `0` | `FAILED` (`TAG #10` muncul `7` reads `16:04` sebelum dipindah). |
| 2 | **`T02`** `(1,90; 6,30)` | `16:09:00–16:11:30` | `0` | `0` | `606` / **`-76,63`** | Transisi awal `16:08:54` sempat `CURRENT (1,899; 5,141)`; steady hanya `P3`. |
| 3 | **`T03`** `(3,10; 6,30)` | `16:13:15–16:15:30` | `62` / **`-78,58`** *(38 trim)* | `0` | `21` / **`-78,78`** *(13 trim)* | Bersih tanpa *stray*; `Port 2` terhalang massa baja *part*. |
| 4 | **`T06`** `(3,10; 5,10)` | `16:16:00–16:18:15` | `313` / **`-78,34`** | `22` / **`-78,44`** | `0` | `FAILED`; `TAG #10` sempat `1` read (`16:16:09`). |
| 5 | **`T09`** `(3,10; 3,90)` | `16:19:15–16:23:00` | `0` | `10` / **`-79,77`** | `59` / **`-79,66`** | Kontras vs tripod `T09` (`249/249/249`); `TAG #10` latar `5–6` reads `P2`. |
| 6 | **`T08`** `(1,90; 3,90)` | `16:24:45–16:26:45` | `504` / **`-78,07`** | `485` / **`-78,09`** | `0` | Transisi `16:24:42–43` sempat `CURRENT (1,877; 6,107)`; steady 2 port. |
| 7a | **`T05a`** `(1,90; 5,10)` | **`16:28:00–16:30:55`** | **`51` / `-79,73`** | **`145` / `-79,28`** | **`302` / `-78,91`** | **Tahan Statis 5 Menit (Awal)**: **3 port aktif**, tetapi laju `P1` ~`17/mnt` `< M_min = 5/2,5s`. |
| 7b | **`T05b`** `(1,90; 5,10)` | **`16:31:15–16:33:15`** | **`0`** | **`1.037` / `-75,12`** | **`425` / `-75,47`** | **Pasca-Putar Orientasi Tag (`~16:31`)**: Transisi terkunci `CURRENT (1,881; 5,809)` (`16:31:07`), lalu `P2/P3` naik `+4 dB` dan `P1` nol. |
| 8 | **`T07`** `(0,70; 3,90)` | `16:34:00–16:36:15` | `1.197` / **`-73,09`** | `0` | `0` | Persis di depan Antena 1; `TAG #10` `1+7` stray reads. |
| 9 | **`T04`** `(0,70; 5,10)` | `16:37:00–16:39:00` | `0` | `978` / **`-75,04`** | `1.035` / **`-74,97`** | Transisi `T07→T04` sempat `CURRENT (1,806; 6,844)` (`16:36:50`). |

![Timeline Telemetri RSSI Pengujian Lapangan 27 November 2026](../../charts/eval2d_diagnostik_20261127_timeline_rssi.png)

*(Penjadwalan: Pengujian **gerak periodik** disepakati bersama pengguna pada pukul `16:38 WITA` untuk ditunda ke sesi bersih **1–3 Desember 2026**.)*

---

## 3. Audit PostgreSQL Lintas Sesi (`2026-11-27`)

Ekspor tabel `rfid_raw_observations` (`14:40–17:00 WITA`: **`75.229` baris**; ditambah `456` baris latar pagi = **`75.685` baris harian**) dan `rfid_coordinates_history` (**`13.307` baris** tersimpan di [`hist_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv`](../../datasets/hist_eval2d_diagnostik_20261127_1440_1700_wita_all_epcs.csv)):

| EPC / Identitas | Sesi / Peran | Raw Reads (`14:40–17:00`) | `CURRENT` | `FAILED` | `OUT_OF_BOUNDS` |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **`TAG #04`** (`...E347D4F1`) | Uji diagnostik tripod ($z \approx 0{,}60\text{ m}$) | **`50.804`** | **`4.531`** | `2.162` | `0` |
| **`TAG #05`** (`...E34544F1`) | Uji grid `T01–T09` + tahan statis `T05` (*part*) | **`18.980`** | **`47`** | `5.166` | `6` |
| **`TAG #10`** (`...E344D0F1`) | *Stray background tag* di bengkel | `3.604` | `55` | `1.166` | `10` |
| 6 EPC latar lain (`#07, #06, #02, #03, #01, #09`) | Sisa tag sekitar workshop | `1.841` | `0` | `164` | `0` |
| **Total Sesi Sore (`14:40–17:00 WITA`)** | — | **`75.229`** | **`4.633`** | **`8.658`** | **`16`** |

1. **Bukti Empiris Pengaruh Orientasi Tag (`T05a → T05b`)**: Mengubah orientasi tag di atas *part* memicu lompatan kekuatan `Port 2/3` hingga **`+4 dB`** (`-79,3` $\rightarrow$ `-75,1 dBm`) sekaligus memutus total *Line-of-Sight* `Port 1`, menegaskan kewajiban memposisikan tag di puncak terbuka *part* (`z_ant = 1,65 m` *downtilt*) serta protokol uji variasi orientasi pada sesi `1–3 Desember`.
2. **Kebersihan *Stray Tag* Tetap Kritis**: Meskipun sebagian titik (`T02, T03, T08`) sudah bebas *stray*, `TAG #10` tetap menyumbang `3.604` *reads* (`55 CURRENT`) saat masih berada di dekat bengkel, memperkuat keharusan aturan *Tahap 0* SOP baru untuk menyingkirkan seluruh *tag* non-target sebelum kalibrasi/uji.
