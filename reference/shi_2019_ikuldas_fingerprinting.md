# Reference: Shi et al. (2019) — IKULDAS: Pure ML Fingerprinting without Reference Tags

## 1. Bibliographic Metadata

| Field | Value |
|---|---|
| **Title** | IKULDAS: An Improved kNN-Based UHF RFID Indoor Localization Algorithm for Directional Radiation Scenario |
| **Authors** | Weiguang Shi, Jiangxia Du, Xiaowei Cao, Yang Yu, Yu Cao, Shuxia Yan, and Chunya Ni |
| **Journal** | *Sensors* (MDPI) |
| **Volume / Issue / Article** | Vol. 19, No. 4, Article 968 |
| **Year** | 2019 |
| **DOI** | [10.3390/s19040968](https://doi.org/10.3390/s19040968) |
| **Access Status** | Full Open Access (CC BY 4.0) |
| **Consultation Date** | 2026-09-09 |

---

## 2. Standard Citation (Harvard Style)

> Shi, W., Du, J., Cao, X., Yu, Y., Cao, Y., Yan, S. and Ni, C., 2019. IKULDAS: An Improved kNN-Based UHF RFID Indoor Localization Algorithm for Directional Radiation Scenario. *Sensors*, 19(4), p.968. https://doi.org/10.3390/s19040968.

---

## 3. Core Methodology: Machine Learning Fingerprinting Tanpa Reference Tag

Artikel ini meneliti metode lokalisasi dalam ruangan berbasis *Machine Learning* yang **sama sekali tidak menggunakan reference tags saat fase operasional (*online phase*)**, melainkan mengandalkan basis data sidik jari radio (*radio map*) yang dikumpulkan pada fase kalibrasi *offline*:

1. **Fase Kalibrasi Offline (*Offline Training & Radio Map Generation*)**:
   - Area pemantauan dibagi menjadi titik-titik koordinat grid acuan (*fingerprint reference points*).
   - Antena pembaca terarah (*directional antennas*) memindai tag uji pada setiap titik grid untuk mengumpulkan vektor fitur RSSI multi-antena: $\mathbf{F}_i = [RSSI_{i,1}, RSSI_{i,2}, \dots, RSSI_{i,m}]$ yang dipasangkan dengan label koordinat fisik $(x_i, y_i)$.
   - Fitur-fitur ini disimpan ke dalam basis data *Radio Map* sebagai data latih model Machine Learning.
2. **Kompensasi Pola Radiasi Antena Terarah (*Directional Radiation Weighting*)**:
   - Algoritma IKULDAS memperbaiki algoritma k-NN konvensional dengan memperhitungkan faktor sudut orientasi dan diagram radiasi antena panel terarah guna mengoreksi distorsi spasial pada tepi jangkauan antena.
3. **Fase Inferensi Online (*Online Phase*)**:
   - Saat part bergerak atau berada di area kerja, pembaca menangkap vektor RSSI aktual tag target $\mathbf{S}_{target}$.
   - Model ML (kNN terbobot / algoritma regresi) secara langsung memprediksi koordinat spasial $(x, y)$ target berdasarkan pencocokan pola terhadap *radio map* tanpa membutuhkan *reference tag* fisik yang terpasang di lantai.

---

## 4. Key Takeaways & Evaluasi Kritis terhadap Konteks PT XYZ

1. **Keunggulan Tanpa Reference Tag**:
   - Menghilangkan total biaya pengadaan dan kerumitan pemasangan *reference tags*.
   - Mencegah fenomena tabrakan sinyal radio (*tag collision*) antara tag target dan tag referensi di udara, sehingga kapasitas laju baca (*read rate*) *reader* dapat didedikasikan penuh untuk membaca $\pm 100\text{ part}$ simultan.
2. **Kelemahan Fatal di Bengkel Pabrik: Penuaan Peta Radio (*Radio Map Aging*)**:
   - Di lingkungan bengkel manufaktur berat PT XYZ, susunan material baja berat, tumpukan palet, dan posisi mesin perkakas bersifat dinamis.
   - Pergeseran material baja menyebabkan pola multipath berubah, sehingga peta sidik jari radio offline menjadi usang (*stale*). Tanpa adanya *reference tags* permanen untuk mendeteksi pergeseran (*drift*), sistem harus melakukan survei grid ulang secara manual yang sangat memakan waktu dan mengganggu operasional.
3. **Sintesis untuk Arsitektur Tugas Akhir PT XYZ**:
   - Menjadi dasar komparasi penting mengapa tugas akhir ini mengadopsi pendekatan jalan tengah (*hybrid compromise*): menggunakan model Machine Learning yang fleksibel, namun tetap memasang sejumlah kecil *reference tags* elevasi terukur (**12 hingga 16 tag pada tiang kolom**) khusus untuk kalibrasi lingkungan berkala (*environmental recalibration*, `DEC-LOC-005`), bukan untuk interpolasi LANDMARC klasik.
