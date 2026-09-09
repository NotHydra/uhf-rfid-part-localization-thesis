# Reference: Li, Mo, & Zhang (2019) — Review on UHF RFID Localization Methods

## 1. Bibliographic Metadata

| Field | Value |
|---|---|
| **Title** | Review on UHF RFID Localization Methods |
| **Authors** | Chenyang Li, Lingfei Mo, and Dongkai Zhang |
| **Journal** | *IEEE Journal of Radio Frequency Identification* |
| **Volume / Issue / Pages** | Vol. 3, No. 4, pp. 205–215 |
| **Year** | 2019 |
| **DOI** | [10.1109/JRFID.2019.2924346](https://doi.org/10.1109/JRFID.2019.2924346) |
| **Access Status** | Full Access / IEEE Xplore |
| **Consultation Date** | 2026-09-09 |

---

## 2. Standard Citation (Harvard Style)

> Li, C., Mo, L. and Zhang, D., 2019. Review on UHF RFID Localization Methods. *IEEE Journal of Radio Frequency Identification*, 3(4), pp.205–215. https://doi.org/10.1109/JRFID.2019.2924346.

---

## 3. Taxonomy of Alternative Distance & Localization Methods

Artikel ini menyajikan taksonomi komprehensif mengenai metode estimasi jarak (*ranging*) dan lokalisasi berbasis UHF RFID pasif, yang mencakup pendekatan analitis tanpa *Machine Learning* dan tanpa *reference tags*:

### A. Metode Berbasis Jarak (*Range-Based Methods*) — Tanpa Machine Learning & Tanpa Reference Tag
1. **Model Redaman Sinyal (*Received Signal Strength Indicator* / RSSI)**:
   - Menggunakan model pelemahan daya logaritmik (*Log-Distance Path Loss* / LDPL):
     $$RSSI(d) = RSSI(d_0) - 10n \log_{10}\left(\frac{d}{d_0}\right) + X_\sigma$$
     di mana $n$ adalah eksponen redaman jalur (*path loss exponent*), $d_0$ adalah jarak acuan, dan $X_\sigma$ adalah variabel acak *shadowing* (berdistribusi normal dengan standar deviasi $\sigma$).
   - Estimasi jarak $d$ ditransformasikan secara analitis:
     $$d = d_0 \cdot 10^{\frac{RSSI(d_0) - RSSI}{10n}}$$
   - Posisi koordinat $(x, y)$ dihitung melalui **trilaterasi geometris** (perpotongan 3 lingkaran jarak antena) atau optimasi *Non-Linear Least Squares* (NLLS).
   - *Kelemahan*: Di lingkungan dalam ruangan yang padat logam, fenomena *multipath fading* menyebabkan eksponen $n$ sangat tidak seragam dan berfluktuasi drastis, sehingga galat estimasi posisi mencapai beberapa meter.

2. **Metode Berbasis Fasa (*Phase-Based Methods* / PDoA)**:
   - Memanfaatkan fasa sinyal pantulan balik (*backscatter phase*) yang diterima antena:
     $$\theta = \left( \frac{4\pi d}{\lambda} + \theta_0 \right) \bmod 2\pi$$
   - Dengan memanfaatkan loncatan frekuensi (*frequency hopping*) pada protokol EPC Gen2, selisih fasa antara dua frekuensi pembawa ($\Delta f$) dapat digunakan untuk menghitung jarak absolut (*Phase Difference of Arrival* / PDoA) tanpa memerlukan tag referensi:
     $$d = \frac{c \cdot \Delta \theta}{4\pi \Delta f}$$
   - *Kelemahan*: Rentan terhadap ambiguitas fasa putaran penuh ($2\pi$ *wrapping ambiguity*) dan perubahan fasa akibat dinamika polarisasi antena *tag* yang berputar bebas.

3. **Metode Sudut Kedatangan (*Angle of Arrival* / AoA)**:
   - Memanfaatkan larik antena (*antenna array*) untuk mengukur beda fasa spasial antar-elemen antena guna mengekstrak sudut datang sinyal $\alpha$, lalu menentukan posisi melalui triangulasi.
   - *Kelemahan*: Membutuhkan perangkat keras antena khusus (*phased array* / kemudi berkas) yang mahal dan kompleks.

4. **Metode Waktu Tempuh (*Time of Flight* / ToF / TDoA)**:
   - Menghitung waktu rambat gelombang bolak-balik: $d = c \cdot \Delta t / 2$.
   - *Kelemahan*: Tidak fisibel untuk sistem UHF RFID pasif komersial karena keterbatasan lebar pita kanal frekuensi (hanya $\pm 250 - 500\text{ kHz}$), sehingga resolusi waktu berada pada skala mikrodetik (menghasilkan ketidakpastian jarak ratusan meter).

---

## 4. Key Takeaways & Relevance to Tugas Akhir PT XYZ

1. **Justifikasi Ketidaklayakan Model Analitis Murni (LDPL Trilaterasi)**:
   - Pada Area Pre-Machining PT XYZ yang sarat dengan struktur baja, palet logam, dan mesin perkakas, model redaman log-distance deterministik tidak dapat diandalkan karena fluktuasi multipatut yang masif membuat nilai eksponen $n$ tidak stabil.
2. **Kebutuhan Pendekatan Machine Learning**:
   - Menegaskan bahwa pendekatan berbasis *Machine Learning* dan pengolahan fitur multi-antena menjadi kebutuhan esensial untuk memetakan keterkaitan non-linear antara respon sinyal RFID dan koordinat fisik spasial $(x,y)$.
3. **Penyusunan Proposal BAB 2**:
   - Menjadi rujukan taksonomi utama untuk **Subbab 2.1 (Penelitian Terdahulu)** dan **Subbab 2.4 (Lokalisasi Part Berbasis UHF RFID dan Machine Learning)** dalam membandingkan metode *range-based* analitis vs *fingerprinting* Machine Learning.
