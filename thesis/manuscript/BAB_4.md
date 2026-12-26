# BAB 4 HASIL PROYEK

Bab ini menyajikan hasil penyelesaian masalah melalui penerapan lokalisasi *part* berbasis UHF RFID dan trilaterasi *Log-Distance Path Loss* (LDPL) yang dirancang pada Bab 3, yang disusun mengikuti tiga rumusan masalah penelitian, yaitu realisasi beserta verifikasi fungsional sistem melalui pengujian *black box*, kalibrasi empiris model 3D-LDPL beserta akurasi estimasi jarak radial, serta evaluasi akurasi dan presisi koordinat dua dimensi pada 9 titik uji *grid* $3 \times 3$ dari pengujian lapangan Setup v2 di area *pre-machining* PT Komatsu Remanufacturing Asia. Pembahasan mencakup realisasi sistem, kalibrasi model, evaluasi lokalisasi dua dimensi, penetapan model final beserta verifikasi integrasinya, dan pembahasan hasil proyek dengan dukungan tabel serta gambar yang diperkenalkan secara eksplisit pada narasi, sedangkan *pseudocode* komponen algoritmik inti serta tautan repositori *online* yang memuat rekaman rinci pengujian dan skrip analisis ditempatkan pada bagian Lampiran.

## Daftar Subbab
- [4.1. Implementasi dan Verifikasi Fungsional Sistem](4.1_Implementasi_dan_Verifikasi_Fungsional_Sistem.md)
  - [4.1.1. Realisasi Sistem Lokalisasi](4.1.1_Realisasi_Sistem_Lokalisasi.md)
  - [4.1.2. Implementasi Pengolahan Spasial dan Antarmuka](4.1.2_Implementasi_Pengolahan_Spasial_dan_Antarmuka.md)
  - [4.1.3. Hasil Pengujian *Black Box*](4.1.3_Hasil_Pengujian_Black_Box.md)
- [4.2. Hasil Kalibrasi dan Evaluasi Model 3D-LDPL](4.2_Hasil_Kalibrasi_dan_Evaluasi_Model_3D_LDPL.md)
  - [4.2.1. Karakteristik Data RSSI Kalibrasi](4.2.1_Karakteristik_Data_RSSI_Kalibrasi.md)
  - [4.2.2. Pemodelan Teoretis Friis *Backscatter* Dua Arah](4.2.2_Pemodelan_Teoretis_Friis_Backscatter_Dua_Arah.md)
  - [4.2.3. Kalibrasi 3D-LDPL pada Seluruh Titik Kalibrasi](4.2.3_Kalibrasi_3D_LDPL_pada_Seluruh_Titik_Kalibrasi.md)
  - [4.2.4. Pemilihan Kombinasi Titik dan Kalibrasi Terbaik](4.2.4_Pemilihan_Kombinasi_Titik_dan_Kalibrasi_Terbaik.md)
  - [4.2.5. Perbandingan Akurasi Estimasi Jarak Radial](4.2.5_Perbandingan_Akurasi_Estimasi_Jarak_Radial.md)
- [4.3. Hasil Evaluasi Akurasi dan Presisi Lokalisasi 2D](4.3_Hasil_Evaluasi_Akurasi_dan_Presisi_Lokalisasi_2D.md)
  - [4.3.1. Akuisisi Data pada *Grid* `U01` hingga `U09`](4.3.1_Akuisisi_Data_pada_Grid_U01_U09.md)
  - [4.3.2. Evaluasi Akurasi pada *Settled Window*](4.3.2_Evaluasi_Akurasi_pada_Settled_Window.md)
  - [4.3.3. Evaluasi Presisi Keterulangan](4.3.3_Evaluasi_Presisi_Keterulangan.md)
  - [4.3.4. Ketersediaan Koordinat dan Mekanisme Status Tertahan](4.3.4_Ketersediaan_Koordinat_dan_Mekanisme_Status_Tertahan.md)
- [4.4. Penetapan Model Final dan Verifikasi Integrasi](4.4_Penetapan_Model_Final_dan_Verifikasi_Integrasi.md)
  - [4.4.1. Justifikasi Pemilihan Konfigurasi Final](4.4.1_Justifikasi_Pemilihan_Konfigurasi_Final.md)
  - [4.4.2. Parameter Konfigurasi Final](4.4.2_Parameter_Konfigurasi_Final.md)
  - [4.4.3. Verifikasi Re-Inferensi dan Antarmuka Sistem](4.4.3_Verifikasi_Re_Inferensi_dan_Antarmuka_Sistem.md)
- [4.5. Pembahasan Hasil Proyek](4.5_Pembahasan_Hasil_Proyek.md)
  - [4.5.1. Peran Penyaringan Sinyal dan Pemilihan Titik Kalibrasi](4.5.1_Peran_Penyaringan_Sinyal_dan_Pemilihan_Titik_Kalibrasi.md)
  - [4.5.2. Model Empiris versus Model Ruang Bebas](4.5.2_Model_Empiris_versus_Model_Ruang_Bebas.md)
  - [4.5.3. Pengaruh Lingkungan Logam dan Geometri Antena](4.5.3_Pengaruh_Lingkungan_Logam_dan_Geometri_Antena.md)
  - [4.5.4. Relevansi dan Keterbatasan untuk PT KRA](4.5.4_Relevansi_dan_Keterbatasan_untuk_PT_KRA.md)
