# Evidence Note: Jiang et al. (2020) — LC-DFSA Anti-Collision Algorithm in UHF RFID Systems

## Citation Metadata
- **Author(s)**: Zhaozhe Jiang, Bo Li, Mao Yang, and Zhongjiang Yan
- **Year**: 2020
- **Title**: LC-DFSA: Low Complexity Dynamic Frame Slotted Aloha Anti-Collision Algorithm for RFID System
- **Journal**: *Sensors* (MDPI)
- **Volume / Issue / Pages**: Vol. 20, No. 1, Article 228 (pp. 1–17)
- **DOI**: [10.3390/s20010228](https://doi.org/10.3390/s20010228)
- **Document Access**: Open Access (CC BY 4.0), Full Text PDF consulted online
- **Consultation Date**: 2026-09-09

---

## Abstract & Key Focus
Penelitian ini mengkaji permasalahan tabrakan tag (*tag collision*) pada sistem UHF RFID skala masif (*massive/dense tag identification*). Algoritma anti-tabrakan standar EPCglobal Class-1 Generation-2 (EPC C1G2) mengadopsi *Dynamic Framed Slotted ALOHA* (DFSA) berbasis Algoritma Q, di mana *reader* mengatur ukuran bingkai waktu (*frame size* $L = 2^Q$) secara dinamis berdasarkan umpan balik slot (kosong, sukses, atau tabrakan). Makalah ini menganalisis performa identifikasi pada populasi tag padat ($100$ hingga $1.000$ tag) dan mengusulkan algoritma *Low Complexity DFSA* (LC-DFSA) untuk meminimalkan waktu identifikasi total (*total identification time*) dan memaksimalkan *throughput* sistem.

---

## Critical Empirical & Theoretical Evidence for 100+ Tag Densities

### 1. Throughput dan Karakteristik Slot pada DFSA Standar (EPC C1G2)
- Dalam protokol EPC C1G2 standar, ketika terdapat $N = 100\text{ tag}$ dalam zona interogasi:
  - Efisiensi teoretis sistem ALOHA berbingkai berbatas pada nilai $\approx 36{,}8\%$ ($1/e$), yang berarti rata-rata diperlukan sekitar $2{,}7\text{ slot}$ per tag untuk mengidentifikasi seluruh populasi tanpa efek tangkapan (*capture effect*).
  - Untuk $N = 100\text{ tag}$, total slot yang dibutuhkan untuk menyelesaikan satu putaran inventarisasi penuh (*complete inventory cycle*) berada pada rentang **$240$ hingga $270\text{ slot}$**.
  - Dengan durasi per slot rata-rata $\approx 1 - 2\text{ ms}$ (bergantung pada laju modulasi Miller/FM0 dan *Backscatter Link Frequency* / BLF), total waktu fisik transmisi untuk mengidentifikasi $100\text{ tag}$ secara tuntas adalah sekitar **$0{,}24 - 0{,}5\text{ detik}$**.

### 2. Mekanisme Adaptasi Algoritma Q
- Parameter $Q$ (rentang $0 \le Q \le 15$) menentukan jumlah slot per bingkai $L = 2^Q$.
- Untuk populasi $N \approx 100\text{ tag}$, nilai optimal $Q$ berada pada rentang **$Q = 5$ ($32\text{ slot}$) hingga $Q = 6$ ($64\text{ slot}$)**.
- Ketika reader mendeteksi tabrakan pada suatu slot (*collision slot*), reader menaikkan nilai $Q$ ($Q \leftarrow \min(15, Q + C)$ dengan tipikal nilai konvergensi $C \approx 0{,}1 - 0{,}5$).
- Sebaliknya, jika slot terdeteksi kosong (*idle slot*), reader menurunkan $Q$ ($Q \leftarrow \max(0, Q - C)$).
- Penyesuaian dinamis ini memastikan bahwa peluang terjadinya tabrakan berkurang secara eksponensial dalam setiap siklus inventarisasi.

### 3. Fenomena *Tag Quieting* (Mekanisme Persistensi Sesi EPC C1G2)
- Sesuai spesifikasi ISO/IEC 18000-63 dan EPC C1G2, sistem RFID memanfaatkan sesi inventarisasi (Session S1, S2, atau S3) dengan *Inventoried Flag* (A dan B).
- Setiap tag yang berhasil diidentifikasi dan menerima pengakuan (*acknowledgement* / `ACK`) dari *reader* akan secara otomatis mengalihkan benderanya dari A ke B (*quieting state*).
- Tag yang berada dalam bendera B **tidak lagi merespons interogasi slot pada putaran berikutnya** selama masa persistensi sesi ($t_{persist} \approx 2 - 5\text{ detik}$ pada Sesi S1, atau selama menerima daya RF pada Sesi S2/S3).
- **Dampak Kritis**: Populasi tag yang berkompetisi di udara berkurang secara progresif ($100 \to 50 \to 20 \to 0$), sehingga sisa tag yang belum terbaca mendapatkan probabilitas slot kosong yang jauh lebih besar dan teridentifikasi dengan sangat cepat tanpa mengalami kemacetan (*congestion*).

---

## Relevance to Area Pre-Machining PT XYZ

1. **Kelayakan Waktu Agregasi 2–3 Detik**:
   - Area Pre-Machining dirancang menampung kapasitas operasional hingga $\pm 100\text{ part}$ simultan pada palet berukuran $\pm 1 \times 1\text{ m}$.
   - Dengan laju penyelesaian $100\text{ tag}$ dalam tempo $\approx 0{,}25 - 0{,}5\text{ detik}$, jendela agregasi waktu $\pm 2 - 3\text{ detik}$ pada *worker* Laravel memberikan *safety headroom* sebesar **$400\% - 1000\%$**.
   - Dalam durasi $2 - 3\text{ detik}$, *reader* Chainway URA4 (berinti Impinj Indy R2000/E-Series) mampu melakukan pemindaian inventarisasi berulang (*multiple inventory sweeps*) sebanyak 4 hingga 8 kali putaran penuh terhadap seluruh 100 part.

2. **Bukti Keabsahan Multi-Antena**:
   - Agregasi observasi dari 3 antena panel terarah Ant-RC05 di perimeter area (yang terhubung ke porta 1, 2, dan 3 pada Chainway URA4) memastikan bahwa part yang sempat mengalami tabrakan sinyal atau oklusi parsial pada satu antena akan tertangkap oleh antena lain pada putaran berikutnya dalam jendela waktu yang sama.
