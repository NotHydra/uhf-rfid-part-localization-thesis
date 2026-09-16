# RANCANG BANGUN SISTEM LOKALISASI PART BERBASIS UHF RFID MENGGUNAKAN TRILATERASI DAN MODEL LOG-DISTANCE PATH LOSS PADA AREA PRE-MACHINING PT XYZ

| | |
|---|---|
| Nama Mahasiswa | : [Nama Mahasiswa] |
| NIM | : [NIM] |
| Pembimbing Utama | : Boby Mugi Pratama, S.Si., M.Han. |
| Pembimbing Pendamping | : Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D. |

## ABSTRAK

Tingginya dinamika logistik internal dan heterogenitas penempatan *part* baja berat pada area *pre-machining* PT XYZ menimbulkan kendala pelacakan manual serta inefisiensi waktu pencarian operasional. Karakteristik tata letak terbuka pada fasilitas manufaktur seluas $13{,}069\text{ m} \times 6{,}996\text{ m}$ menghasilkan fenomena pantulan multi-lintasan (*multipath*) yang tinggi dan pelemahan sinyal akibat interaksi medan elektromagnetik dengan material logam di sekitarnya, sehingga pengukuran *Received Signal Strength Indicator* (RSSI) dari *tag* *Ultra-High Frequency Radio Frequency Identification* (UHF RFID) mengalami fluktuasi non-linier yang signifikan. Penelitian ini bertujuan merancang dan membangun sistem lokalisasi *part* otomatis berbasis UHF RFID untuk mengestimasi posisi koordinat kontinu dua dimensi $(x, y)$ secara *real-time* tanpa mengubah tata letak fisik pabrik. Arsitektur sistem mengintegrasikan lapisan penginderaan berupa *tag* pasif anti-logam yang terpasang pada *part-associated tag carrier*, tiga unit antena perimeter sirkular Chainway Ant-RC05 (5 dBi), dan satu unit *fixed reader* Chainway URA4 berbasis sistem operasi Android 13. Data telemetri observasi dikelompokkan menggunakan interval *sliding window* ($2\text{--}3\text{ detik}$) dan disaring menggunakan *truncated mean* dengan pemotongan 20% nilai ekstrem guna mereduksi fluktuasi sinyal. Estimasi jarak dihitung melalui model *Log-Distance Path Loss* (LDPL) yang dikalibrasi secara empiris pada setiap antena, kemudian diselesaikan secara deterministik menggunakan formulasi inversi matriks tertutup *Linear Least Squares* (LLS) trilaterasi dua dimensi pada layanan inferensi spasial Python FastAPI. Layanan ini terhubung dengan *server* aplikasi Laravel 13 melalui protokol telemetri MQTT dan antarmuka HTTP REST API, serta memvisualisasikan posisi *part* pada dasbor pemantauan web interaktif. Pengujian sistem mencakup verifikasi fungsional *black box testing*, evaluasi akurasi posisi menggunakan metrik *Mean Absolute Error* (MAE) dan *Root Mean Square Error* (RMSE) pada 15 titik acuan evaluasi, presisi keterulangan (*repeatability*) dispersi standar deviasi pengulangan, uji ketahanan terhadap densitas hingga kapasitas 100 *part*, serta responsivitas latensi pembaruan telemetri secara *end-to-end*.

**Kata kunci** : UHF RFID, lokalisasi part, trilaterasi, log-distance path loss, area pre-machining
