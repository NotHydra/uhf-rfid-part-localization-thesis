# LAMPIRAN

Lampiran ini menyajikan *pseudocode* untuk tiga komponen algoritmik inti sistem lokalisasi *part* berbasis UHF RFID pada area *pre-machining* PT Komatsu Remanufacturing Asia, meliputi penyaringan *truncated mean*, *solver* trilaterasi 3D-LDPL dan *Linear Least Squares*, serta pengaturan siklus status koordinat, disertai tautan repositori naskah dan dokumentasi pengujian tugas akhir.

## Lampiran 1. *Pseudocode* Penyaringan *Truncated Mean* pada *Sliding Window*

*Pseudocode* berikut merepresentasikan agregasi observasi mentah RSSI per *port* antena dalam satu *time window* sebelum dikirim ke *server* inferensi spasial.

```text
ALGORITMA AgregasiTruncatedMean(epc, daftar_observasi)
  kelompok_rssi[1..3] <- daftar kosong
  waktu_terbaru <- NULL

  UNTUK SETIAP obs DALAM daftar_observasi
    JIKA obs.epc == epc DAN obs.antenna_port DALAM {1, 2, 3} MAKA
      TAMBAHKAN obs.rssi KE kelompok_rssi[obs.antenna_port]
      waktu_obs <- obs.source_timestamp JIKA obs.is_time_skew_valid DAN obs.source_timestamp != NULL SELAIN ITU obs.received_at
      JIKA waktu_terbaru == NULL ATAU waktu_obs > waktu_terbaru MAKA
        waktu_terbaru <- waktu_obs
      AKHIR JIKA
    AKHIR JIKA
  AKHIR UNTUK

  rssi_tersaring <- []
  jumlah_baca <- []

  UNTUK port DARI 1 HINGGA 3
    sampel <- URUTKAN_MENAIK(kelompok_rssi[port])
    q <- PANJANG(sampel)
    TAMBAHKAN q KE jumlah_baca

    JIKA q == 0 MAKA
      TAMBAHKAN NULL KE rssi_tersaring
      LANJUTKAN
    AKHIR JIKA

    JIKA q >= 5 MAKA
      k_pangkas <- FLOOR(0.20 * q)
      sampel_inti <- IRISAN(sampel, k_pangkas, q - k_pangkas)
      rata_rata <- RATA_RATA(sampel_inti)
    SELAIN ITU
      rata_rata <- RATA_RATA(sampel)
    AKHIR JIKA

    TAMBAHKAN BULATKAN(rata_rata, 2) KE rssi_tersaring
  AKHIR UNTUK

  KEMBALIKAN (rssi_tersaring, jumlah_baca, waktu_terbaru)
AKHIR ALGORITMA
```

## Lampiran 2. *Pseudocode Solver* Trilaterasi 3D-LDPL dan *Linear Least Squares*

*Pseudocode* berikut merepresentasikan inversi RSSI menjadi jarak horizontal 2D dengan batas bawah numerik $0{,}05\text{ m}$ pada implementasi *solver* produksi, penyelesaian sistem persamaan linier yang ekuivalen dengan $\mathbf{A}_{2,2}\mathbf{X} = \mathbf{B}_{2,1}$ pada Persamaan (2.7) menggunakan Antena 3 sebagai acuan eliminasi, serta validasi gerbang *fail-closed* terhadap batas area dan ambang residual $\epsilon_{\max} = 2{,}26\text{ m}$.

```text
ALGORITMA TrilaterasiLDPL_LLS(rssi_tersaring, posisi_antena, parameter_kalibrasi, epsilon_max = 2.26)
  port_valid <- [p UNTUK p DALAM {1, 2, 3} JIKA rssi_tersaring[p] != NULL]
  JIKA PANJANG(port_valid) < 3 MAKA
    KEMBALIKAN Hasil(valid=SALAH, status="FAILED", alasan="INSUFFICIENT_OBSERVATIONS")
  AKHIR JIKA

  UNTUK p DALAM {1, 2, 3}
    rssi_0, n, d_0 <- parameter_kalibrasi[p]
    selisih <- BATASI((rssi_0 - rssi_tersaring[p]) / (10.0 * n), -2.0, 2.0)
    d_miring <- d_0 * (10 ^ selisih)
    delta_z <- posisi_antena[p].z - z_tag_default
    d_xy[p] <- AKAR(MAKS(d_miring^2 - delta_z^2, 0.05^2))
  AKHIR UNTUK

  A <- 2.0 * [[x1 - x3, y1 - y3], [x2 - x3, y2 - y3]]
  JIKA ABS(DETERMINAN(A)) < 1e-6 MAKA
    KEMBALIKAN Hasil(valid=SALAH, status="FAILED", alasan="SINGULAR_GEOMETRY")
  AKHIR JIKA

  b1 <- x1^2 - x3^2 + y1^2 - y3^2 + d_xy[3]^2 - d_xy[1]^2
  b2 <- x2^2 - x3^2 + y2^2 - y3^2 + d_xy[3]^2 - d_xy[2]^2
  (x_est, y_est) <- SELESAIKAN_LINIER(A, [b1, b2])

  kuadrat_sisa <- 0.0
  UNTUK p DALAM {1, 2, 3}
    jarak_geom <- AKAR((x_est - posisi_antena[p].x)^2 + (y_est - posisi_antena[p].y)^2)
    kuadrat_sisa <- kuadrat_sisa + (jarak_geom - d_xy[p])^2
  AKHIR UNTUK
  akar_f <- AKAR(kuadrat_sisa)

  JIKA BUKAN (0.0 <= x_est <= 13.00 DAN 0.0 <= y_est <= 7.00) MAKA
    KEMBALIKAN Hasil(x=x_est, y=y_est, residual=akar_f, valid=SALAH, status="OUT_OF_BOUNDS")
  AKHIR JIKA

  JIKA akar_f > epsilon_max MAKA
    KEMBALIKAN Hasil(x=x_est, y=y_est, residual=akar_f, valid=SALAH, status="FAILED", alasan="EXCEEDED_RESIDUAL_TOLERANCE")
  AKHIR JIKA

  KEMBALIKAN Hasil(x=x_est, y=y_est, residual=akar_f, valid=BENAR, status="SUCCESS")
AKHIR ALGORITMA
```

## Lampiran 3. *Pseudocode* Pengaturan Siklus Status `TERKINI` dan `TERTAHAN`

*Pseudocode* berikut merepresentasikan pembaruan status aktif serta riwayat koordinat setelah inferensi, dan transisi kedaluwarsa oleh penjadwal setiap menit dengan batas kedaluwarsa 30 detik.

```text
ALGORITMA PerbaruiStatusKoordinat(epc, hasil_inferensi, waktu_observasi)
  JIKA hasil_inferensi.valid == BENAR MAKA
    SIMPAN_ATAU_PERBARUI_TERKINI(epc, hasil_inferensi.x, hasil_inferensi.y, status="TERKINI", observed_at=waktu_observasi)
    TAMBAH_RIWAYAT(epc, hasil_inferensi.x, hasil_inferensi.y, status="TERKINI", observed_at=waktu_observasi)
  SELAIN ITU
    TAMBAH_RIWAYAT(epc, hasil_inferensi.x, hasil_inferensi.y, status=hasil_inferensi.status, alasan=hasil_inferensi.alasan, observed_at=waktu_observasi)
    koordinat_lama <- AMBIL_TERKINI(epc)
    JIKA koordinat_lama != NULL MAKA
      UBAH_STATUS(koordinat_lama, status="TERTAHAN")
    AKHIR JIKA
  AKHIR JIKA
AKHIR ALGORITMA

ALGORITMA PenjadwalKedaluwarsaKoordinat(batas_detik = 30, waktu_sekarang)
  batas_waktu <- waktu_sekarang - batas_detik
  daftar_kedaluwarsa <- CARI_KOORDINAT_TERKINI(status="TERKINI", observed_at < batas_waktu)

  UNTUK SETIAP koordinat DALAM daftar_kedaluwarsa
    UBAH_STATUS(koordinat, status="TERTAHAN")
    TAMBAH_RIWAYAT(koordinat.epc, koordinat.x, koordinat.y, status="TERTAHAN", observed_at=koordinat.observed_at)
  AKHIR UNTUK
AKHIR ALGORITMA
```

## Lampiran 4. Repositori Naskah dan Dokumentasi Tugas Akhir

Seluruh berkas naskah tugas akhir, dokumentasi pengujian fungsional, data beserta skrip analisis pengujian lapangan, dan pustaka referensi ilmiah tersedia secara terbuka pada tautan repositori *online* berikut.

https://github.com/NotHydra/uhf-rfid-part-localization-thesis
