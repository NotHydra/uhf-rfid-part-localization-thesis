# Reference: Baccinelli et al. (2020) — Industrial RFID Traceability in Manufacturing Shop Floor

## 1. Bibliographic Metadata

| Field | Value |
|---|---|
| **Title** | Radio-Frequency Identification Traceability System Implementation in the Packaging Section of an Industrial Company |
| **Authors** | Valerio Baccinelli, et al. |
| **Journal** | *Journal of Manufacturing Systems* (Elsevier) |
| **Volume / Pages** | Vol. 57, pp. 297–311 |
| **Year** | 2020 |
| **DOI** | [10.1016/j.jmsy.2020.06.012](https://doi.org/10.1016/j.jmsy.2020.06.012) |
| **Access Status** | Full Open Access / ScienceDirect |
| **Consultation Date** | 2026-09-09 |

---

## 2. Standard Citation (Harvard Style)

> Baccinelli, V., et al., 2020. Radio-Frequency Identification Traceability System Implementation in the Packaging Section of an Industrial Company. *Journal of Manufacturing Systems*, 57, pp.297–311. https://doi.org/10.1016/j.jmsy.2020.06.012.

---

## 3. Industrial Environment & Multi-Tag Context

- **Shop Floor Environment**: Mengkaji implementasi penelusuran UHF RFID pasif pada area produksi manufaktur nyata yang padat material dan peralatan logam.
- **Dense Tag Population & Pallet Movement**: Menguji pembacaan multi-tag dalam skala besar pada boks dan palet material yang bergerak dan tertumpuk di lantai kerja.
- **Hardware Integration & Spatial Diversity**: Membuktikan keandalan pembaca industri multi-antena dalam mengatasi atenuasi sinyal, pantulan multipath, dan pemblokiran garis pandang (NLOS) pada tumpukan palet material.

---

## 4. Key Takeaways & Relevance to Tugas Akhir PT XYZ

1. **Validasi Populasi Tag Padat ($\pm 100$ Part)**:
   - Menjadi rujukan ilmiah industri bahwa pembacaan populasi tag dalam jumlah besar (ratusan tag pada palet material) dapat dicapai secara andal menggunakan pembaca UHF RFID berdaya industri melalui strategi agregasi jendela waktu (*time-window aggregation* $\pm 2 - 3\text{ detik}$).
2. **Mitigasi Oklusi Logam**:
   - Menegaskan bahwa penataan antena terarah berpolarisasi melingkar (RHCP) di perimeter dan penetapan status siklus hidup deteksi (`CURRENT` vs `STALE`) merupakan kunci utama mengatasi fenomena *shadowing* logam pada tumpukan part di atas palet.
3. **Penyusunan Proposal BAB 2**:
   - Menjadi rujukan primer yang valid untuk Subbab 2.3 (*Internet of Things dan Integrasi Sistem Lokalisasi*) dan Subbab 2.5 (*Objek dan Lingkungan Lokalisasi*) guna memperkuat justifikasi ketahanan sistem di lantai bengkel manufaktur berat.
