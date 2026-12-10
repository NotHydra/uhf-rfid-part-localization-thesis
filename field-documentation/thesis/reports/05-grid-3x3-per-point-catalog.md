# Bagian 5 — Katalog Evaluasi Per Titik Grid $3 \times 3$ (`U01` s.d. `U09`)

Bagian ini mendokumentasikan peta trilaterasi 2D terpadu **satu titik satu grafik (`9` PNG)** untuk seluruh sembilan posisi referensi pada grid $3 \times 3$ (`U01–U09`) dengan model kanonis `LLS_2D` (inferensi `TM20`). Setiap grafik menampilkan koordinat aktual, lingkaran estimasi jarak $\hat{d}_{xy,1..3}$ dari model unggulan **`LDPL Terbaik (Kombinasi k≥4, Re-Anchor T05 H2)`**, perbandingan vektor galat terhadap **`LDPL Nol-Eksklusi`** (dengan indikator panah tepi saat divergen ke luar peta), **`Ruang Bebas 1-Arah (n = 2,0)`**, dan ***`Backscatter` 2-Arah ($\gamma = 4{,}0$)***, beserta kartu metrik presisi jendela `2,5 dtk`.

---

## 1. Titik `U01` — `(1,10 m; 5,90 m)` *(Zona Dalam Segitiga, Urutan Uji ke-7)*

- **Galat `LLS_2D` (`TM20`)**: `LDPL Terbaik` = **`1,592 m`** `(2,15; 4,70)` | `Fisik Berurutan` = `1,608 m` | `A2Cal Mentah` = `1,702 m` | `Nol Eksklusi` = `1,579 m` | `n = 2,0` = `1,617 m` | `γ = 4,0` = `1,576 m`.
- **Presisi `2,5 dtk` (`LDPL Terbaik`)**: `TERKINI = 95,5%`, $s_{xy} = 0{,}106\text{ m}$ (`TM20`) vs. `0,104 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U01](../charts/grid-2d-per-point/u01_peta_trilaterasi_2d.png)

---

## 2. Titik `U02` — `(2,20 m; 5,90 m)` *(Zona Dalam Segitiga, Urutan Uji ke-6)*

- **Galat `LLS_2D` (`TM20`)**: `LDPL Terbaik` = **`0,971 m`** `(2,22; 4,93)` *(sub-meter)* | `Fisik Berurutan` = `1,063 m` | `A2Cal Mentah` = `1,116 m` | `Nol Eksklusi` = `1,558 m` | `n = 2,0` = `1,105 m` | `γ = 4,0` = `1,101 m`.
- **Presisi `2,5 dtk` (`LDPL Terbaik`)**: `TERKINI = 95,3%`, $s_{xy} = 0{,}094\text{ m}$ (`TM20` & `RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U02](../charts/grid-2d-per-point/u02_peta_trilaterasi_2d.png)

---

## 3. Titik `U03` — `(3,30 m; 5,90 m)` *(Zona Tepi Segitiga, Urutan Uji ke-5)*

- **Galat `LLS_2D` (`TM20`)**: `LDPL Terbaik` = **`1,221 m`** `(2,26; 5,27)` | `Fisik Berurutan` = `1,879 m` | `A2Cal Mentah` = `1,551 m` | `Nol Eksklusi` = **`17,281 m`** *(`(-13,88; 4,05)` — divergen akibat $n_3 = 0{,}397$)* | `n = 2,0` = `1,553 m` | `γ = 4,0` = `1,555 m`.
- **Presisi `2,5 dtk` (`LDPL Terbaik`)**: `TERKINI = 77,8%`, $s_{xy} = 0{,}137\text{ m}$ (`TM20`) vs. `0,133 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U03](../charts/grid-2d-per-point/u03_peta_trilaterasi_2d.png)

---

## 4. Titik `U04` — `(1,10 m; 4,80 m)` *(Zona Dalam Segitiga, Urutan Uji ke-8)*

- **Galat `LLS_2D` (`TM20`)**: `LDPL Terbaik` = **`0,969 m`** `(2,07; 4,77)` *(sub-meter)* | `Fisik Berurutan` = `0,974 m` | `A2Cal Mentah` = `1,125 m` | `Nol Eksklusi` = `1,130 m` | `n = 2,0` = `1,112 m` | `γ = 4,0` = `1,100 m`.
- **Presisi `2,5 dtk` (`LDPL Terbaik`)**: `TERKINI = 100,0%`, $s_{xy} = 0{,}074\text{ m}$ (`TM20`) vs. `0,075 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U04](../charts/grid-2d-per-point/u04_peta_trilaterasi_2d.png)

---

## 5. Titik `U05` — `(2,20 m; 4,80 m)` *(Zona Tepi / Pusat Segitiga, Urutan Uji ke-9)*

- **Galat `LLS_2D` (`TM20`)**: `LDPL Terbaik` = **`0,241 m`** `(2,31; 5,01)` *(sub-meter terbaik empiris)* | `Fisik Berurutan` = `0,725 m` | `A2Cal Mentah` = `0,276 m` | `Nol Eksklusi` = **`21,879 m`** *(`(-19,66; 3,90)` — divergen)* | `n = 2,0` = `0,090 m` | `γ = 4,0` = `0,023 m`.
- **Presisi `2,5 dtk` (`LDPL Terbaik`)**: `TERKINI = 57,6%`, $s_{xy} = 0{,}206\text{ m}$ (`TM20`, `-23,1%` lebih tenang dibanding `RAW_MEAN` `0,268 m`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U05](../charts/grid-2d-per-point/u05_peta_trilaterasi_2d.png)

---

## 6. Titik `U06` — `(3,30 m; 4,80 m)` *(Zona Luar Segitiga, Urutan Uji ke-4)*

- **Galat `LLS_2D` (`TM20`)**: `LDPL Terbaik` = **`1,093 m`** `(2,25; 4,50)` | `Fisik Berurutan` = `1,144 m` | `A2Cal Mentah` = `1,024 m` | `Nol Eksklusi` = **`7,753 m`** *(`(-4,42; 4,04)` — divergen)* | `n = 2,0` = `1,061 m` | `γ = 4,0` = `1,087 m`.
- **Presisi `2,5 dtk` (`LDPL Terbaik`)**: `TERKINI = 77,1%`, $s_{xy} = 0{,}226\text{ m}$ (`TM20`) vs. `0,194 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U06](../charts/grid-2d-per-point/u06_peta_trilaterasi_2d.png)

---

## 7. Titik `U07` — `(1,10 m; 3,70 m)` *(Zona Tepi Segitiga, Urutan Uji ke-1)*

- **Galat `LLS_2D` (`TM20`)**: `LDPL Terbaik` = **`1,534 m`** `(1,99; 4,95)` | `Fisik Berurutan` = `1,622 m` | `A2Cal Mentah` = `1,590 m` | `Nol Eksklusi` = `1,347 m` | `n = 2,0` = `1,572 m` | `γ = 4,0` = `1,556 m`.
- **Presisi `2,5 dtk` (`LDPL Terbaik`)**: `TERKINI = 100,0%`, $s_{xy} = 0{,}066\text{ m}$ (`TM20`) vs. `0,070 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U07](../charts/grid-2d-per-point/u07_peta_trilaterasi_2d.png)

---

## 8. Titik `U08` — `(2,20 m; 3,70 m)` *(Zona Luar Segitiga, Urutan Uji ke-2)*

- **Galat `LLS_2D` (`TM20`)**: `LDPL Terbaik` = **`1,139 m`** `(2,08; 4,83)` | `Fisik Berurutan` = `1,386 m` | `A2Cal Mentah` = `1,134 m` | `Nol Eksklusi` = `1,100 m` | `n = 2,0` = `1,100 m` | `γ = 4,0` = `1,100 m`.
- **Presisi `2,5 dtk` (`LDPL Terbaik`)**: `TERKINI = 100,0%`, $s_{xy} = 0{,}198\text{ m}$ (`TM20`, `-22,5%` lebih tenang dibanding `RAW_MEAN` `0,256 m`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U08](../charts/grid-2d-per-point/u08_peta_trilaterasi_2d.png)

---

## 9. Titik `U09` — `(3,30 m; 3,70 m)` *(Zona Luar Segitiga Terjauh, Urutan Uji ke-3)*

- **Galat `LLS_2D` (`TM20`)**: `LDPL Terbaik` = **`2,130 m`** `(1,59; 4,96)` | `Fisik Berurutan` = `1,917 m` | `A2Cal Mentah` = `1,781 m` | `Nol Eksklusi` = **`24,496 m`** *(`(-21,19; 4,18)` — galat puncak)* | `n = 2,0` = `1,626 m` | `γ = 4,0` = `1,574 m`.
- **Presisi `2,5 dtk` (`LDPL Terbaik`)**: `TERKINI = 14,3%` (`INSUFFICIENT = 81,4%` karena laju baca `Antena 3` turun menjadi `1,28 Hz`), $s_{xy} = 0{,}225\text{ m}$ (`TM20`) vs. `0,241 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U09](../charts/grid-2d-per-point/u09_peta_trilaterasi_2d.png)

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 4 — Ringkasan Evaluasi Grid 3×3](04-grid-3x3-evaluation-summary.md)
