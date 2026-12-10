# Bagian 5: Katalog Evaluasi Per Titik Grid $3 \times 3$ (`U01` s.d. `U09`)

Bagian ini mendokumentasikan peta trilaterasi 2D terpadu **satu titik satu grafik (`9` PNG)** untuk seluruh sembilan posisi referensi pada grid $3 \times 3$ (`U01–U09`) dengan model kanonis `LLS_2D` (inferensi `TM20`). Setiap grafik menampilkan koordinat aktual, lingkaran estimasi jarak $\hat{d}_{xy,1..3}$ dari model unggulan **`Kalibrasi Terbaik (RAW)`**, perbandingan vektor galat terhadap **`Kalibrasi Terbaik (TM20)`**, **`Kalibrasi Penuh (RAW)`**, **`Kalibrasi Penuh (TM20)`**, **`Ruang Bebas 1-Arah (n = 2,0)`**, dan ***`Backscatter` 2-Arah ($\gamma = 4{,}0$)***, beserta kartu metrik presisi *window* `2,5 dtk`.

---

## 1. Titik `U01` `(1,10 m; 5,90 m)` *(Zona Dalam Segitiga, Urutan Uji ke-7)*

- **Galat `LLS_2D` (`TM20`)**: `Terbaik (RAW)` = **`1,822 m`** `(2,08; 4,36)` | `Terbaik (TM20)` = `1,831 m` `(2,09; 4,36)` | `Penuh (RAW)` = `1,579 m` | `Penuh (TM20)` = `1,544 m` | `n = 2,0` = `1,594 m` | `γ = 4,0` = `1,543 m`.
- **Presisi `2,5 dtk` (`Terbaik RAW`)**: `TERKINI = 95,5%`, $s_{xy} = 0{,}103\text{ m}$ (`TM20`) vs. `0,097 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U01](../charts/grid-2d-per-point/u01_peta_trilaterasi_2d.png)

---

## 2. Titik `U02` `(2,20 m; 5,90 m)` *(Zona Dalam Segitiga, Urutan Uji ke-6)*

- **Galat `LLS_2D` (`TM20`)**: `Terbaik (RAW)` = **`1,448 m`** `(2,14; 4,45)` | `Terbaik (TM20)` = `1,444 m` `(2,15; 4,46)` | `Penuh (RAW)` = `1,558 m` | `Penuh (TM20)` = `1,510 m` | `n = 2,0` = `1,293 m` | `γ = 4,0` = `1,127 m`.
- **Presisi `2,5 dtk` (`Terbaik RAW`)**: `TERKINI = 95,3%`, $s_{xy} = 0{,}047\text{ m}$ (`TM20`) vs. `0,046 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U02](../charts/grid-2d-per-point/u02_peta_trilaterasi_2d.png)

---

## 3. Titik `U03` `(3,30 m; 5,90 m)` *(Zona Tepi Segitiga, Urutan Uji ke-5)*

- **Galat `LLS_2D` (`TM20`)**: `Terbaik (RAW)` = **`2,087 m`** `(2,09; 4,20)` | `Terbaik (TM20)` = `2,075 m` `(2,17; 4,16)` | `Penuh (RAW)` = **`17,281 m`** *(`(-13,88; 4,05)`, divergen)* | `Penuh (TM20)` = **`15,897 m`** *(`(-12,46; 3,81)`, divergen)* | `n = 2,0` = `2,007 m` | `γ = 4,0` = `1,671 m`.
- **Presisi `2,5 dtk` (`Terbaik RAW`)**: `TERKINI = 95,6%`, $s_{xy} = 0{,}089\text{ m}$ (`TM20`) vs. `0,086 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U03](../charts/grid-2d-per-point/u03_peta_trilaterasi_2d.png)

---

## 4. Titik `U04` `(1,10 m; 4,80 m)` *(Zona Dalam Segitiga, Urutan Uji ke-8)*

- **Galat `LLS_2D` (`TM20`)**: `Terbaik (RAW)` = **`0,973 m`** `(2,06; 4,65)` | `Terbaik (TM20)` = **`0,963 m`** `(2,05; 4,67)` | `Penuh (RAW)` = `1,130 m` | `Penuh (TM20)` = `1,128 m` | `n = 2,0` = `0,957 m` | `γ = 4,0` = `1,067 m`.
- **Presisi `2,5 dtk` (`Terbaik RAW`)**: `TERKINI = 30,6%` (`ANOMALOUS = 69,4%`), $s_{xy} = 0{,}030\text{ m}$ (`TM20`, lebih tenang dibanding `RAW_MEAN` `0,040 m`), `1/3` *clamping*.

![Peta Trilaterasi 2D Titik U04](../charts/grid-2d-per-point/u04_peta_trilaterasi_2d.png)

---

## 5. Titik `U05` `(2,20 m; 4,80 m)` *(Zona Tepi / Pusat Segitiga, Urutan Uji ke-9)*

- **Galat `LLS_2D` (`TM20`)**: `Terbaik (RAW)` = **`0,738 m`** `(2,12; 4,07)` *(sub-meter terbaik empiris)* | `Terbaik (TM20)` = **`0,787 m`** `(2,21; 4,01)` | `Penuh (RAW)` = **`21,879 m`** *(`(-19,66; 3,90)`, divergen)* | `Penuh (TM20)` = **`20,176 m`** *(`(-17,94; 3,60)`, divergen)* | `n = 2,0` = `0,498 m` | `γ = 4,0` = `0,126 m`.
- **Presisi `2,5 dtk` (`Terbaik RAW`)**: `TERKINI = 84,8%`, $s_{xy} = 0{,}118\text{ m}$ (`TM20`, lebih tenang dibanding `RAW_MEAN` `0,128 m`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U05](../charts/grid-2d-per-point/u05_peta_trilaterasi_2d.png)

---

## 6. Titik `U06` `(3,30 m; 4,80 m)` *(Zona Luar Segitiga, Urutan Uji ke-4)*

- **Galat `LLS_2D` (`TM20`)**: `Terbaik (RAW)` = **`1,362 m`** `(2,11; 4,13)` | `Terbaik (TM20)` = `1,334 m` `(2,16; 4,10)` | `Penuh (RAW)` = **`7,753 m`** *(`(-4,42; 4,04)`, divergen)* | `Penuh (TM20)` = **`6,962 m`** *(`(-3,61; 3,91)`, divergen)* | `n = 2,0` = `1,387 m` | `γ = 4,0` = `1,162 m`.
- **Presisi `2,5 dtk` (`Terbaik RAW`)**: `TERKINI = 77,1%`, $s_{xy} = 0{,}126\text{ m}$ (`TM20`) vs. `0,130 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U06](../charts/grid-2d-per-point/u06_peta_trilaterasi_2d.png)

---

## 7. Titik `U07` `(1,10 m; 3,70 m)` *(Zona Tepi Segitiga, Urutan Uji ke-1)*

- **Galat `LLS_2D` (`TM20`)**: `Terbaik (RAW)` = **`1,313 m`** `(2,01; 4,65)` | `Terbaik (TM20)` = `1,317 m` `(2,00; 4,66)` | `Penuh (RAW)` = `1,347 m` | `Penuh (TM20)` = `1,405 m` | `n = 2,0` = `1,382 m` | `γ = 4,0` = `1,524 m`.
- **Presisi `2,5 dtk` (`Terbaik RAW`)**: `TERKINI = 67,5%` (`ANOMALOUS = 32,5%`), $s_{xy} = 0{,}048\text{ m}$ (`TM20`) vs. `0,054 m` (`RAW_MEAN`), `1/3` *clamping*.

![Peta Trilaterasi 2D Titik U07](../charts/grid-2d-per-point/u07_peta_trilaterasi_2d.png)

---

## 8. Titik `U08` `(2,20 m; 3,70 m)` *(Zona Luar Segitiga, Urutan Uji ke-2)*

- **Galat `LLS_2D` (`TM20`)**: `Terbaik (RAW)` = **`1,085 m`** `(2,08; 4,78)` | `Terbaik (TM20)` = `1,101 m` `(2,07; 4,79)` | `Penuh (RAW)` = `1,100 m` | `Penuh (TM20)` = `1,100 m` | `n = 2,0` = `1,104 m` | `γ = 4,0` = `1,100 m`.
- **Presisi `2,5 dtk` (`Terbaik RAW`)**: `TERKINI = 12,9%` (`ANOMALOUS = 87,1%`), $s_{xy} = 0{,}303\text{ m}$ (`TM20`) vs. `0,202 m` (`RAW_MEAN`), `1/3` *clamping*.

![Peta Trilaterasi 2D Titik U08](../charts/grid-2d-per-point/u08_peta_trilaterasi_2d.png)

---

## 9. Titik `U09` `(3,30 m; 3,70 m)` *(Zona Luar Segitiga Terjauh, Urutan Uji ke-3)*

- **Galat `LLS_2D` (`TM20`)**: `Terbaik (RAW)` = **`1,742 m`** `(1,67; 4,31)` | `Terbaik (TM20)` = `1,697 m` `(1,71; 4,30)` | `Penuh (RAW)` = **`24,496 m`** *(`(-21,19; 4,18)`, galat puncak)* | `Penuh (TM20)` = **`22,972 m`** *(`(-19,67; 4,12)`, divergen)* | `n = 2,0` = `1,808 m` | `γ = 4,0` = `1,602 m`.
- **Presisi `2,5 dtk` (`Terbaik RAW`)**: `TERKINI = 18,6%` (`INSUFFICIENT = 81,4%` karena laju baca `Antena 3` turun menjadi `1,28 Hz`), $s_{xy} = 0{,}229\text{ m}$ (`TM20`) vs. `0,215 m` (`RAW_MEAN`), `0/3` *clamping*.

![Peta Trilaterasi 2D Titik U09](../charts/grid-2d-per-point/u09_peta_trilaterasi_2d.png)

---
Kembali ke: [Hub Paket Skripsi](../README.md) | Sebelumnya: [Bagian 4: Ringkasan Evaluasi Grid 3×3](04-grid-3x3-evaluation-summary.md)
