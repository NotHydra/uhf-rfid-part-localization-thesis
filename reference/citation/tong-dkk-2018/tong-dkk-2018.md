# Reference: Tong dkk. (2018) — Distance-Filtering-Based Localization Algorithm for Log-Distance Path Loss Model in Harsh Environments (100% Gold Open Access)

## 1. Metadata Bibliografi

| Parameter | Nilai / Keterangan |
|---|---|
| **Kunci Sitasi** | `tong-dkk-2018` |
| **Judul Sumber** | A low-cost indoor localization system based on received signal strength indicator by modifying trilateration for harsh environments |
| **Penulis / Penerbit** | Haibin Tong, Qingxu Deng, Tianyu Zhang, dan Yuanguo Bi |
| **Publikasi / Jurnal** | *International Journal of Distributed Sensor Networks* (SAGE Publishing) |
| **Volume / Nomor / Halaman** | Vol. 14, No. 6, pp. 1–11 |
| **Tahun Terbit** | 2018 |
| **DOI / Pengidentifikasi** | [10.1177/1550147718779680](https://doi.org/10.1177/1550147718779680) |
| **Status Akses** | **100% Gold Open Access** |
| **Lisensi** | Creative Commons Attribution (*CC BY 4.0*) |
| **Tautan Akses Terbuka** | [https://journals.sagepub.com/doi/pdf/10.1177/1550147718779680](https://journals.sagepub.com/doi/pdf/10.1177/1550147718779680) |
| **Tanggal Akses** | 2026-09-12 |

---

## 2. Format Sitasi Baku (Harvard ITK)

> Tong, H., Deng, Q., Zhang, T. dan Bi, Y., 2018. A low-cost indoor localization system based on received signal strength indicator by modifying trilateration for harsh environments. *International Journal of Distributed Sensor Networks*, 14(6), pp.1–11. https://doi.org/10.1177/1550147718779680.

### In-Text Citation & Locator Formatting Invariant
- **Format Naratif**: `Tong dkk. (2018, p. 4)` atau `Tong dkk. (2018, pp. 6–8)`
- **Format Parentetikal**: `(Tong dkk., 2018, p. 4)` atau `(Tong dkk., 2018, pp. 6–8)`

---

## 3. Materi Pokok & Relevansi terhadap Tugas Akhir PT XYZ

1. **Kegagalan Trilaterasi Standar di Lingkungan Ekstrem (*Harsh Environments*)**:
   - Tong dkk. (2018, pp. 2–4) membuktikan secara empiris bahwa pada lingkungan dengan interferensi elektromagnetik dan halangan fisik yang rapat, rumus trilaterasi konvensional berbasis LDPL menghasilkan galat posisi yang sangat besar (mencapai $13{,}27\text{ meter}$).
   - Penyebab utamanya adalah lingkaran jarak estimasi ($\hat{d}_i$) dari simpul acuan sering kali tidak berpotongan pada satu titik persekutuan akibat pembesaran nilai galat non-linier pada jarak jauh.

2. **Algoritma Penyaringan Jarak dan Modifikasi Trilaterasi**:
   - Tong dkk. (2018, pp. 5–7) mengusulkan mekanisme penyaringan jarak (*distance filtering*) dan pembobotan berbasis deviasi sinyal untuk mengeliminasi pembacaan jarak anomali sebelum diselesaikan ke dalam sistem persamaan matriks.
   - Penerapan penyaringan dan optimasi geometris ini berhasil memangkas galat lokalisasi secara masif dari $13{,}27\text{ meter}$ menjadi $2{,}16\text{ meter}$ tanpa memerlukan penambahan perangkat keras baru.

3. **Relevansi dengan Tugas Akhir**:
   - Menjadi rujukan akademik primer untuk menjustifikasi penerapan tahapan pra-pemrosesan (*filtering*) pada observasi RSSI di Area Pre-Machining PT XYZ yang sarat pantulan pelat baja.
   - Menunjukkan bahwa trilaterasi LDPL deterministik tetap dapat ditingkatkan akurasinya secara signifikan melalui rekayasa penyaringan derau dan pembobotan geometris.
