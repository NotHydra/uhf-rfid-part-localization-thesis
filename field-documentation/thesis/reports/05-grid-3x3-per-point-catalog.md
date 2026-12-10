# Bagian 5: Katalog Evaluasi Per Titik Grid $3 \times 3$ (`U01` s.d. `U09`)

Bagian ini mendokumentasikan peta trilaterasi 2D terpadu **satu titik satu grafik (`9` PNG)** untuk seluruh sembilan posisi referensi pada grid $3 \times 3$ (`U01–U09`) dengan model kanonis `LLS_2D` (inferensi `TM20`). Setiap grafik menampilkan koordinat aktual, lingkaran estimasi jarak $\hat{d}_{xy,1..3}$ dari model unggulan **`Kalibrasi Terbaik` (`Kombinasi 4 Titik`, langsung tanpa penyesuaian ulang)**, perbandingan vektor galat terhadap **`LDPL Kalibrasi Penuh`** (dengan indikator panah tepi saat divergen ke luar peta), **`Ruang Bebas 1-Arah (n = 2,0)`**, dan ***`Backscatter` 2-Arah ($\gamma = 4{,}0$)***, beserta kartu metrik presisi *window* `2,5 dtk`.

---

## 1. Titik `U01` `(1,10 m; 5,90 m)` *(Zona Dalam Segitiga, Urutan Uji ke-7)*

- **Galat `LLS_2D` (`TM20`)**: `Kalibrasi Terbaik` = **`1,822 m`** `(2,08; 4,36)` | `Fisik Berurutan` = `1,713 m` | `Kalibrasi Penuh` = `1,579 m` | `n = 2,0` = `1,594 m` | `γ = 4,0` = `1,543 m`.
- **Presisi `2,5 dtk` (`Kalibrasi Terbaik`)**: `TERKINI = 95,5%`, $s_{xy} = 0{,}103\text{ m}$ (`TM20`) vs. `0,097 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U01](../charts/grid-2d-per-point/u01_peta_trilaterasi_2d.png)

---

## 2. Titik `U02` `(2,20 m; 5,90 m)` *(Zona Dalam Segitiga, Urutan Uji ke-6)*

- **Galat `LLS_2D` (`TM20`)**: `Kalibrasi Terbaik` = **`1,448 m`** `(2,14; 4,45)` | `Fisik Berurutan` = `1,343 m` | `Kalibrasi Penuh` = `1,558 m` | `n = 2,0` = `1,293 m` | `γ = 4,0` = `1,127 m`.
- **Presisi `2,5 dtk` (`Kalibrasi Terbaik`)**: `TERKINI = 95,3%`, $s_{xy} = 0{,}047\text{ m}$ (`TM20`) vs. `0,046 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U02](../charts/grid-2d-per-point/u02_peta_trilaterasi_2d.png)

---

## 3. Titik `U03` `(3,30 m; 5,90 m)` *(Zona Tepi Segitiga, Urutan Uji ke-5)*

- **Galat `LLS_2D` (`TM20`)**: `Kalibrasi Terbaik` = **`2,087 m`** `(2,09; 4,20)` | `Fisik Berurutan` = `2,141 m` | `Kalibrasi Penuh` = **`17,281 m`** *(`(-13,88; 4,05)`, divergen akibat $n_3 = 0{,}397$)* | `n = 2,0` = `2,007 m` | `γ = 4,0` = `1,671 m`.
- **Presisi `2,5 dtk` (`Kalibrasi Terbaik`)**: `TERKINI = 95,6%`, $s_{xy} = 0{,}089\text{ m}$ (`TM20`) vs. `0,086 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U03](../charts/grid-2d-per-point/u03_peta_trilaterasi_2d.png)

---

## 4. Titik `U04` `(1,10 m; 4,80 m)` *(Zona Dalam Segitiga, Urutan Uji ke-8)*

- **Galat `LLS_2D` (`TM20`)**: `Kalibrasi Terbaik` = **`0,973 m`** `(2,06; 4,65)` *(sub-meter)* | `Fisik Berurutan` = `0,950 m` | `Kalibrasi Penuh` = `1,130 m` | `n = 2,0` = `0,957 m` | `γ = 4,0` = `1,067 m`.
- **Presisi `2,5 dtk` (`Kalibrasi Terbaik`)**: `TERKINI = 30,6%` (`ANOMALOUS = 69,4%`), $s_{xy} = 0{,}030\text{ m}$ (`TM20`, lebih tenang dibanding `RAW_MEAN` `0,040 m`), `1/3` *clamping*.

![Peta Trilaterasi 2D Titik U04](../charts/grid-2d-per-point/u04_peta_trilaterasi_2d.png)

---

## 5. Titik `U05` `(2,20 m; 4,80 m)` *(Zona Tepi / Pusat Segitiga, Urutan Uji ke-9)*

- **Galat `LLS_2D` (`TM20`)**: `Kalibrasi Terbaik` = **`0,738 m`** `(2,12; 4,07)` *(sub-meter terbaik empiris)* | `Fisik Berurutan` = `0,791 m` | `Kalibrasi Penuh` = **`21,879 m`** *(`(-19,66; 3,90)`, divergen)* | `n = 2,0` = `0,498 m` | `γ = 4,0` = `0,126 m`.
- **Presisi `2,5 dtk` (`Kalibrasi Terbaik`)**: `TERKINI = 84,8%`, $s_{xy} = 0{,}118\text{ m}$ (`TM20`, lebih tenang dibanding `RAW_MEAN` `0,128 m`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U05](../charts/grid-2d-per-point/u05_peta_trilaterasi_2d.png)

---

## 6. Titik `U06` `(3,30 m; 4,80 m)` *(Zona Luar Segitiga, Urutan Uji ke-4)*

- **Galat `LLS_2D` (`TM20`)**: `Kalibrasi Terbaik` = **`1,362 m`** `(2,11; 4,13)` | `Fisik Berurutan` = `1,334 m` | `Kalibrasi Penuh` = **`7,753 m`** *(`(-4,42; 4,04)`, divergen)* | `n = 2,0` = `1,387 m` | `γ = 4,0` = `1,162 m`.
- **Presisi `2,5 dtk` (`Kalibrasi Terbaik`)**: `TERKINI = 77,1%`, $s_{xy} = 0{,}126\text{ m}$ (`TM20`) vs. `0,130 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U06](../charts/grid-2d-per-point/u06_peta_trilaterasi_2d.png)

---

## 7. Titik `U07` `(1,10 m; 3,70 m)` *(Zona Tepi Segitiga, Urutan Uji ke-1)*

- **Galat `LLS_2D` (`TM20`)**: `Kalibrasi Terbaik` = **`1,313 m`** `(2,01; 4,65)` | `Fisik Berurutan` = `1,367 m` | `Kalibrasi Penuh` = `1,347 m` | `n = 2,0` = `1,382 m` | `γ = 4,0` = `1,524 m`.
- **Presisi `2,5 dtk` (`Kalibrasi Terbaik`)**: `TERKINI = 67,5%` (`ANOMALOUS = 32,5%`), $s_{xy} = 0{,}048\text{ m}$ (`TM20`) vs. `0,054 m` (`RAW_MEAN`), `1/3` *clamping*.

![Peta Trilaterasi 2D Titik U07](../charts/grid-2d-per-point/u07_peta_trilaterasi_2d.png)

---

## 8. Titik `U08` `(2,20 m; 3,70 m)` *(Zona Luar Segitiga, Urutan Uji ke-2)*

- **Galat `LLS_2D` (`TM20`)**: `Kalibrasi Terbaik` = **`1,085 m`** `(2,08; 4,78)` | `Fisik Berurutan` = `1,103 m` | `Kalibrasi Penuh` = `1,100 m` | `n = 2,0` = `1,104 m` | `γ = 4,0` = `1,100 m`.
- **Presisi `2,5 dtk` (`Kalibrasi Terbaik`)**: `TERKINI = 12,9%` (`ANOMALOUS = 87,1%`), $s_{xy} = 0{,}303\text{ m}$ (`TM20`) vs. `0,202 m` (`RAW_MEAN`), `1/3` *clamping*.

![Peta Trilaterasi 2D Titik U08](../charts/grid-2d-per-point/u08_peta_trilaterasi_2d.png)

---

## 9. Titik `U09` `(3,30 m; 3,70 m)` *(Zona Luar Segitiga Terjauh, Urutan Uji ke-3)*

- **Galat `LLS_2D` (`TM20`)**: `Kalibrasi Terbaik` = **`1,742 m`** `(1,67; 4,31)` | `Fisik Berurutan` = `1,777 m` | `Kalibrasi Penuh` = **`24,496 m`** *(`(-21,19; 4,18)`, galat puncak)* | `n = 2,0` = `1,808 m` | `γ = 4,0` = `1,602 m`.
- **Presisi `2,5 dtk` (`Kalibrasi Terbaik`)**: `TERKINI = 18,6%` (`INSUFFICIENT = 81,4%` karena laju baca `Antena 3` turun menjadi `1,28 Hz`), $s_{xy} = 0{,}229\text{ m}$ (`TM20`) vs. `0,215 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U09](../charts/grid-2d-per-point/u09_peta_trilaterasi_2d.png)

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 4: Ringkasan Evaluasi Grid 3×3](04-grid-3x3-evaluation-summary.md)
