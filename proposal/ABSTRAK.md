# RANCANG BANGUN SISTEM LOKALISASI _PART_ ALAT BERAT BERBASIS UHF RFID MENGGUNAKAN TRILATERASI DAN MODEL _LOG-DISTANCE PATH LOSS_ PADA AREA _PRE-MACHINING_ PT KOMATSU REMANUFACTURING ASIA

| | |
|---|---|
| Nama Mahasiswa | : Rizky Irswanda Ramadhana |
| NIM | : 11231089 |
| Pembimbing Utama | : Boby Mugi Pratama, S.Si., M.Han. |
| Pembimbing Pendamping | : Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D. |

## ABSTRAK

Tingginya dinamika logistik internal dan variasi penempatan *part* alat berat pada area *pre-machining* PT Komatsu Remanufacturing Asia menimbulkan kendala pelacakan manual serta inefisiensi waktu pencarian operasional. Karakteristik ruang kerja terbuka berukuran $13{,}00\text{ m} \times 7{,}00\text{ m}$ dengan keberadaan *part* berbahan logam masif seperti baja karbon dan besi cor menghasilkan gangguan *multipath* yang intens dan pelemahan sinyal. Kondisi tersebut memicu fluktuasi non-linier pada pengukuran *Received Signal Strength Indicator* (RSSI) dari *tag* *Ultra-High Frequency Radio Frequency Identification* (UHF RFID), sehingga mempersulit estimasi jarak yang akurat. Penelitian ini bertujuan merancang dan membangun sistem lokalisasi *part* otomatis berbasis UHF RFID untuk mengestimasi koordinat kontinu dua dimensi $(x, y)$ secara *real-time* tanpa mengubah tata letak fisik pabrik. Arsitektur sistem mengintegrasikan *tag* pasif anti-logam pada *part-associated tag carrier*, tiga antena perimeter terarah Chainway Ant-RC05, dan satu *fixed reader* Chainway URA4. Data telemetri RSSI diolah menggunakan *sliding window* dan filter *truncated mean* guna mereduksi fluktuasi sinyal. Estimasi jarak radial dihitung melalui model *Log-Distance Path Loss* (LDPL) yang dikalibrasi secara empiris pada setiap antena, kemudian diselesaikan secara deterministik menggunakan formulasi matriks *Linear Least Squares* (LLS) trilaterasi dua dimensi pada *server* inferensi spasial. Koordinat hasil estimasi disinkronkan ke *server* aplikasi untuk divisualisasikan pada dasbor pemantauan web interaktif. Kinerja sistem dievaluasi melalui verifikasi fungsional *black box testing*, akurasi posisi menggunakan *Mean Absolute Error* (MAE) dan *Root Mean Square Error* (RMSE) pada titik acuan evaluasi, presisi keterulangan estimasi posisi, ketahanan terhadap variasi kepadatan hingga 100 *tag* aktif simultan, serta responsivitas latensi pembaruan telemetri secara *end-to-end*.

**Kata kunci:** UHF RFID, RSSI, lokalisasi *part*, trilaterasi, *Log-Distance Path Loss*
