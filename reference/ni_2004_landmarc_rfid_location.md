# Reference: Ni et al. (2004) — LANDMARC: Deterministic Reference Tag Localization (Non-ML)

> [!CAUTION]
> **STATUS: HISTORICAL ARCHIVE ONLY / DISALLOWED FOR TA CITATION**  
> Berdasarkan aturan kebaruan pustaka Tugas Akhir (*Publication Recency Invariant* $\ge 2018$ / Anti-Assumption #28), makalah ini (terbitan 2004) **dilarang dikutip dalam naskah proposal maupun laporan akhir TA**. Berkas ini disimpan murni sebagai arsip kajian latar belakang komparatif metode terdahulu.

## 1. Bibliographic Metadata

| Field | Value |
|---|---|
| **Title** | LANDMARC: Indoor Location Sensing Using Active RFID |
| **Authors** | Lionel M. Ni, Yunhao Liu, Yiu Cho Lau, and Abhishek P. Patil |
| **Journal** | *Wireless Networks* (Springer) |
| **Volume / Issue / Pages** | Vol. 10, No. 6, pp. 701–710 |
| **Year** | 2004 |
| **DOI** | [10.1023/B:WINE.0000044029.06344.dd](https://doi.org/10.1023/B:WINE.0000044029.06344.dd) |
| **Access Status** | Foundational Open Citation / Research Repository |
| **Consultation Date** | 2026-09-09 |

---

## 2. Standard Citation (Harvard Style)

> Ni, L.M., Liu, Y., Lau, Y.C. and Patil, A.P., 2004. LANDMARC: indoor location sensing using active RFID. *Wireless Networks*, 10(6), pp.701–710. https://doi.org/10.1023/B:WINE.0000044029.06344.dd.

---

## 3. Core Methodology: Algoritma LANDMARC Klasik (Menggunakan Reference Tag, Tanpa Machine Learning)

LANDMARC (*Location Identification based on Dynamic Active RFID Calibration*) merupakan algoritma pionir yang memanfaatkan *reference tags* untuk mengompensasi fluktuasi lingkungan dalam ruangan secara murni geometris-deterministik tanpa melibatkan pelatihan model *Machine Learning*:

1. **Vektor Kedekatan Kekuatan Sinyal (*Signal Strength Distance Vector*)**:
   - Sistem menempatkan sejumlah $n$ *reference tags* pada koordinat fisik yang telah diketahui $(x_j, y_j)$ dan membaca vektor RSSI target $\mathbf{S} = (S_1, S_2, \dots, S_m)$ dari $m$ pembaca/antena.
   - Untuk setiap *reference tag* $j$, dihitung jarak selisih kekuatan sinyal terhadap tag target dalam ruang sinyal:
     $$E_j = \sqrt{\sum_{i=1}^m \left( S_i - \theta_{i,j} \right)^2}$$
     di mana $\theta_{i,j}$ adalah nilai RSSI dari *reference tag* ke-$j$ yang diterima oleh antena ke-$i$.
2. **Seleksi $k$-Nearest Reference Tags**:
   - Nilai $E_j$ diurutkan secara menaik, kemudian dipilih sejumlah $k$ *reference tags* dengan nilai $E_j$ terkecil (merepresentasikan tag referensi dengan respon sinyal paling mirip dengan tag target).
3. **Interpolasi Koordinat Terbobot (*Weighted Coordinate Interpolation*)**:
   - Bobot kedekatan $w_j$ dihitung berbanding terbalik dengan kuadrat jarak ruang sinyal:
     $$w_j = \frac{1/E_j^2}{\sum_{i=1}^k 1/E_i^2}$$
   - Koordinat spasial akhir $(x, y)$ dihitung murni melalui rata-rata terbobot koordinat fisik $k$ tag referensi tersebut:
     $$(x, y) = \sum_{j=1}^k w_j (x_j, y_j)$$

---

## 4. Key Takeaways & Evaluasi Kritis terhadap Konteks PT XYZ

1. **Batasan Kerapatan Tag Fisik (*Tag Density Dilemma*)**:
   - Keberhasilan LANDMARC menuntut kisi-kisi (*grid*) tag referensi yang sangat rapat di seluruh permukaan lantai ruangan (jarak antar-tag disarankan $1 - 2\text{ meter}$).
   - Pada Area Pre-Machining PT XYZ berukuran $13{,}25 \times 7{,}18\text{ m}$, penempatan kisi-kisi tag di lantai terbukti **tidak dapat diterapkan** karena tertutup palet baja $\pm 1 \times 1\text{ m}$ dan rawan hancur terlindas roda forklift.
2. **Tabrakan Sinyal dan Overhead Inventarisasi**:
   - Menempatkan puluhan tag referensi aktif/pasif di lantai terbuka memicu interferensi dan tabrakan respon sinyal (*tag collisions*) yang parah saat sistem harus melacak $\pm 100\text{ part}$ sekaligus di bengkel.
3. **Penegasan Kontrak Arsitektur DOX (*Anti-Assumption Rule #7*)**:
   - Keputusan arsitektur sistem lokalisasi tugas akhir PT XYZ secara tegas melarang adopsi prinsip interpolasi LANDMARC langsung (*Anti-Assumption Guardrail #7: Menganggap reference tag menentukan koordinat target secara langsung*).
   - Di PT XYZ, fungsi *reference tags* (12–16 unit elevasi pada tiang kolom) murni sebagai jangkar kompensasi pergeseran lingkungan (*baseline RF drift calibration*) untuk model Machine Learning, bukan sebagai interpolator penentu koordinat langsung.
