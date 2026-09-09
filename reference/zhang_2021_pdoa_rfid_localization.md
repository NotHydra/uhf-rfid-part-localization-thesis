# Reference: Zhang et al. (2021) — Phase Difference of Arrival (PDoA) RFID Localization

## 1. Bibliographic Metadata

| Field | Value |
|---|---|
| **Title** | Localization and Tracking of an Indoor Autonomous Vehicle Based on the Phase Difference of Passive UHF RFID Signals |
| **Authors** | Yunlei Zhang, Xiaolin Gong, Kaihua Liu, and Shuai Zhang |
| **Journal** | *Sensors* (MDPI) |
| **Volume / Issue / Article** | Vol. 21, No. 9, Article 3286 |
| **Year** | 2021 |
| **DOI** | [10.3390/s21093286](https://doi.org/10.3390/s21093286) |
| **Access Status** | Full Open Access (CC BY 4.0) |
| **Consultation Date** | 2026-09-09 |

---

## 2. Standard Citation (Harvard Style)

> Zhang, Y., Gong, X., Liu, K. and Zhang, S., 2021. Localization and Tracking of an Indoor Autonomous Vehicle Based on the Phase Difference of Passive UHF RFID Signals. *Sensors*, 21(9), p.3286. https://doi.org/10.3390/s21093286.

---

## 3. Core Methodology: Ranging Berbasis Phase Difference of Arrival (PDoA)

Artikel ini mengeksplorasi metode estimasi jarak dan penelusuran lokasi tanpa menggunakan *reference tags* dan tanpa model *Machine Learning*, melainkan murni memanfaatkan sifat fisik fasa gelombang elektromagnetik:

1. **Prinsip Fisika Fasa Gelombang (*Backscatter Phase Ranging*)**:
   - Gelombang kontinu yang dipancarkan oleh *reader* merambat menuju *tag* dan dipantulkan kembali (*two-way propagation*). Fasa total sinyal yang diterima antena ($\phi$) dimodelkan sebagai:
     $$\phi = \left( \frac{4\pi d}{\lambda} + \phi_{prop} + \phi_{tag} + \phi_{reader} \right) \bmod 2\pi$$
     di mana $d$ adalah jarak fisik, $\lambda$ adalah panjang gelombang pembawa, $\phi_{prop}$ adalah rotasi fasa propagasi, serta $\phi_{tag}$ dan $\phi_{reader}$ adalah pergeseran fasa konstan pada rangkaian *tag* dan *reader*.
2. **Eliminasi Konstanta Rangkaian melalui Frekuensi Ganda (*Dual-Frequency PDoA*)**:
   - Dengan mengukur fasa pada dua frekuensi pembawa yang berbeda ($f_1$ dan $f_2$) dalam rentang loncatan frekuensi (*frequency hopping*):
     $$\Delta \phi = \phi_1 - \phi_2 \approx \frac{4\pi d}{c} (f_1 - f_2) = \frac{4\pi d}{c} \Delta f$$
   - Dari relasi ini, jarak absolut $d$ dapat diestimasi secara langsung tanpa *reference tag*:
     $$d = \frac{c \cdot \Delta \phi}{4\pi \Delta f}$$
3. **Penyelesaian Masalah Ambiguitas Fasa (*Phase Unwrapping*)**:
   - Karena pengukuran fasa bersifat periodik pada interval $[0, 2\pi)$, rentang pengukuran jarak tanpa ambiguitas dibatasi oleh $d_{max} = \frac{c}{2\Delta f}$. Artikel ini mengusulkan teknik optimasi pencocokan fasa untuk mengatasi ambiguitas putaran (*phase wrapping*).

---

## 4. Key Takeaways & Evaluasi Kritis terhadap Konteks PT XYZ

1. **Keunggulan PDoA**:
   - Berbeda dari RSSI yang sangat sensitif terhadap atenuasi daya, fasa gelombang lebih tahan terhadap variasi daya transmisi dan atenuasi material, serta mampu mencapai akurasi sub-meter pada kondisi ideal garis pandang (*Line-of-Sight* / LOS).
2. **Keterbatasan Fatal pada Area Pre-Machining PT XYZ**:
   - **Rotasi Bebas Tag pada Gantungan (*Carrier Rotation*)**: Pada PT XYZ, tag RFID terpasang pada *part-associated carrier* yang tergantung bebas pada tali (`DEC-RFID-020`). Setiap putaran orientasi fisik tag ($\Delta \theta_{rot}$) menambahkan pergeseran fasa dinamis intrinsik pada $\phi_{tag}$, yang mendistorsi perhitungan $\Delta \phi$ secara drastis sehingga menghasilkan lonjakan galat jarak buatan.
   - **Refleksi Logam Berat (*Heavy Metal Multipath*)**: Pantulan gelombang pada benda kerja baja masif menciptakan vektor superposisi fasa (*phase constructive/destructive interference*), yang merusak linearitas hubungan antara beda fasa dan jarak.
3. **Penyusunan Proposal BAB 2**:
   - Memberikan dasar ilmiah yang kuat untuk menjelaskan mengapa metode pengukuran jarak berbasis fasa (PDoA) tidak diadopsi sebagai metode primer untuk part gantung di bengkel mesin, dan mengapa model *Machine Learning* berbasis fitur observasi gabungan (RSSI dan *read count*) lebih tahan terhadap dinamika rotasi part.
