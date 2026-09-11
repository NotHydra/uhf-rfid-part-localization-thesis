# Reference: Shi dkk. (2020) — RSSI Classification and Truncated Mean Filtering to Improve Trilateration (100% Gold Open Access)

## 1. Metadata Bibliografi

| Parameter | Nilai / Keterangan |
|---|---|
| **Kunci Sitasi** | `shi-dkk-2020` |
| **Judul Sumber** | An RSSI Classification and Tracing Algorithm to Improve Trilateration-Based Positioning |
| **Penulis / Penerbit** | Qinghua Shi, Chen Dong, Hong Zhang, dan Yuchen Zhou |
| **Publikasi / Jurnal** | *Sensors* (MDPI) |
| **Volume / Nomor / Halaman** | Vol. 20, No. 15, Article 4244, pp. 1–17 |
| **Tahun Terbit** | 2020 |
| **DOI / Pengidentifikasi** | [10.3390/s20154244](https://doi.org/10.3390/s20154244) |
| **Status Akses** | **100% Gold Open Access** |
| **Lisensi** | Creative Commons Attribution (*CC BY 4.0*) |
| **Tautan Akses Terbuka** | [https://www.mdpi.com/1424-8220/20/15/4244](https://www.mdpi.com/1424-8220/20/15/4244) |
| **Tanggal Akses** | 2026-09-12 |

---

## 2. Format Sitasi Baku (Harvard ITK)

> Shi, Q., Dong, C., Zhang, H. dan Zhou, Y., 2020. An RSSI Classification and Tracing Algorithm to Improve Trilateration-Based Positioning. *Sensors*, 20(15), 4244, pp.1–17. https://doi.org/10.3390/s20154244.

### In-Text Citation & Locator Formatting Invariant
- **Format Naratif**: `Shi dkk. (2020, p. 5)` atau `Shi dkk. (2020, pp. 7–10)`
- **Format Parentetikal**: `(Shi dkk., 2020, p. 5)` atau `(Shi dkk., 2020, pp. 7–10)`

---

## 3. Materi Pokok & Relevansi terhadap Tugas Akhir PT XYZ

1. **Penyaringan Rata-Rata Terpangkas (*Truncated Mean Filtering*)**:
   - Shi dkk. (2020, pp. 4–7) merumuskan teknik pemfilteran statistik *truncated mean* pada aliran data RSSI dalam jendela pengamatan.
   - Dengan membuang sebagian persentil tertinggi dan terendah (nilai-nilai pencilan akibat pantulan fasa multipath yang saling meniadakan atau memperkuat), nilai rata-rata sinyal yang dihasilkan merepresentasikan jarak fisis yang jauh lebih stabil dan tahan derau.
   - Hasil eksperimen membuktikan kestabilan nilai estimasi jarak meningkat hingga $4{,}45\text{ kali lipat}$ dibandingkan dengan rata-rata aritmatika sederhana.

2. **Peningkatan Performa Trilaterasi LDPL**:
   - Shi dkk. (2020, pp. 8–12) mengintegrasikan sinyal RSSI terfilter ke dalam model redaman lintasan logaritmik (*log-distance path loss*) dan sistem persamaan trilaterasi.
   - Penyaringan ini secara dramatis mengurangi frekuensi terjadinya lingkaran jarak yang saling menjauh atau tidak berpotongan, sehingga solusi koordinat planar menjadi jauh lebih konvergen.

3. **Relevansi dengan Tugas Akhir**:
   - Menjadi rujukan ilmiah primer untuk modul agregasi jendela waktu ($\Delta t = 2 - 3\text{ detik}$) dan pemfilteran sinyal pada backend aplikasi di Area Pre-Machining PT XYZ.
   - Memberikan fondasi statistik yang kokoh bahwa estimasi posisi deterministik non-ML dapat bekerja dengan presisi memadai di area berfluktuasi tinggi jika ditunjang pra-pemrosesan sinyal yang tepat.
