# BAB 2 METODOLOGI

Bagian ini memaparkan landasan teori, metodologi rekayasa, dan kajian literatur ilmiah yang mendasari perancangan dan pembangunan sistem lokalisasi *part* berbasis teknologi *Ultra-High Frequency Radio Frequency Identification* (UHF RFID) dan trilaterasi *Log-Distance Path Loss* (LDPL). Pembahasan dalam bab ini mencakup kajian penelitian terdahulu mengenai teknologi penentuan posisi frekuensi radio, prinsip kerja teknologi UHF RFID dan komunikasi *modulated backscatter*, integrasi sistem berbasis empat lapisan *Internet of Things* (IoT), analisis karakteristik *part* logam dan tata letak terbuka area *pre-machining* PT Komatsu Remanufacturing Asia, metode estimasi koordinat kontinu dua dimensi $(x, y)$ terpadu yang memadukan prapemrosesan sinyal, pemodelan pelemahan daya LDPL terkalibrasi empiris, dan penyelesaian matriks trilaterasi, serta metodologi verifikasi fungsional dan evaluasi kuantitatif performa sistem.

## Daftar Subbab
- [2.1. Penelitian Terdahulu](2.1_Penelitian_Terdahulu.md)
- [2.2. Teknologi UHF RFID](2.2_Teknologi_UHF_RFID.md)
  - [2.2.1. Konsep Dasar UHF RFID dan Komunikasi *Modulated Backscatter*](2.2.1_Konsep_Dasar_UHF_RFID_dan_Komunikasi_Modulated_Backscatter.md)
  - [2.2.2. Protokol Anti-Kolisi EPCglobal Gen2 dan Algoritma Q](2.2.2_Protokol_Anti_Kolisi_EPCglobal_Gen2_dan_Algoritma_Q.md)
  - [2.2.3. Parameter Hasil Pembacaan UHF RFID untuk Inferensi Spasial](2.2.3_Parameter_Hasil_Pembacaan_UHF_RFID_untuk_Inferensi_Spasial.md)
  - [2.2.4. Konversi Daya Sinyal Radio ke Skala Logaritmik dBm](2.2.4_Konversi_Daya_Sinyal_Radio_ke_Skala_Logaritmik_dBm.md)
  - [2.2.5. Spesifikasi dan Karakteristik Perangkat Keras Penginderaan](2.2.5_Spesifikasi_dan_Karakteristik_Perangkat_Keras_Penginderaan.md)
- [2.3. *Internet of Things* dan Integrasi Sistem Lokalisasi](2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md)
  - [2.3.1. Arsitektur Empat Lapisan *Internet of Things*](2.3.1_Arsitektur_Empat_Lapisan_Internet_of_Things.md)
- [2.4. Objek dan Lingkungan Lokalisasi](2.4_Objek_dan_Lingkungan_Lokalisasi.md)
  - [2.4.1. Karakteristik *Part* dan *Part-Associated Tag Carrier*](2.4.1_Karakteristik_Part_dan_Part_Associated_Tag_Carrier.md)
  - [2.4.2. Karakteristik Tata Letak Terbuka dan Penataan Beban Palet](2.4.2_Karakteristik_Tata_Letak_Terbuka_dan_Penataan_Beban_Palet.md)
- [2.5. Lokalisasi *Part* Berbasis UHF RFID dan Trilaterasi *Log-Distance Path Loss*](2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md)
  - [2.5.1. Ketidakpastian Observasi UHF RFID di Lingkungan Logam](2.5.1_Ketidakpastian_Observasi_UHF_RFID_di_Lingkungan_Logam.md)
  - [2.5.2. *Sliding Window* dan *Truncated Mean*](2.5.2_Sliding_Window_dan_Truncated_Mean.md)
  - [2.5.3. Model Propagasi Ruang Bebas dan Friis *Backscatter* Dua Arah](2.5.3_Model_Propagasi_Ruang_Bebas_dan_Friis_Backscatter_Dua_Arah.md)
  - [2.5.4. Pemodelan *Log-Distance Path Loss* dan Kalibrasi Parameter Empiris](2.5.4_Pemodelan_Log_Distance_Path_Loss_dan_Kalibrasi_Parameter_Empiris.md)
  - [2.5.5. Trilaterasi *Linear Least Squares* dan Evaluasi Konsistensi Geometris](2.5.5_Trilaterasi_Linear_Least_Squares_dan_Evaluasi_Konsistensi_Geometris.md)
  - [2.5.6. Validasi Koordinat dan Status Keteramatan](2.5.6_Validasi_Koordinat_dan_Status_Keteramatan.md)
- [2.6. Pengujian dan Evaluasi Sistem Lokalisasi](2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md)
  - [2.6.1. *Black Box Testing*](2.6.1_Black_Box_Testing.md)
  - [2.6.2. Evaluasi Akurasi dan Presisi Sistem Lokalisasi](2.6.2_Evaluasi_Akurasi_dan_Presisi_Sistem_Lokalisasi.md)
  - [2.6.3. Parameter Kinerja dan Indikator Keberhasilan Sistem](2.6.3_Parameter_Kinerja_dan_Indikator_Keberhasilan_Sistem.md)
