# DAFTAR NOTASI

| **Notasi** | **Keterangan** | **Satuan** |
|---|---|---|
| $\mathbf{A}_{2,2}$ | Matriks geometri koordinat antena acuan berukuran $2 \times 2$ pada Persamaan (2.5) | $\text{m}$ |
| $\mathbf{a}_i$ | Vektor posisi koordinat antena acuan perimeter ke-$i$ | $\text{m}$ |
| $(a_i, b_i)$ | Koordinat antena acuan ke-$i$ dalam Persamaan (2.6), sama dengan $(x_i, y_i)$ pada Persamaan (2.4) dan (2.5) | $\text{m}$ |
| $\mathbf{B}_{2,1}$ | Vektor selisih kuadrat koordinat dan jarak antena acuan berukuran $2 \times 1$ pada Persamaan (2.5) | $\text{m}^2$ |
| $b$ | Setengah lebar dimensi fisik palet uji ($0{,}50\text{ m}$) pada syarat spasi *grid* evaluasi $b < g/2$ | $\text{m}$ |
| $c$ | Cepat rambat gelombang elektromagnetik di ruang hampa ($3 \times 10^8\text{ m/s}$) | $\text{m/s}$ |
| $D$ | Dimensi fisik aperture antena terbesar | $\text{m}$ |
| $d$ | Jarak fisik antara antena acuan *reader* dan *tag* RFID | $\text{m}$ |
| $d_0$ | Jarak acuan pengukuran daya terima sinyal ($1\text{ m}$) | $\text{m}$ |
| $d_{3\text{D}}$ | Jarak miring tiga dimensi antara antena acuan *reader* dan *tag* RFID ($d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$) | $\text{m}$ |
| $\hat{d}_{3\text{D},i}$ | Estimasi jarak miring tiga dimensi dari antena acuan ke-$i$ menuju *tag* pada Persamaan (2.3) | $\text{m}$ |
| $d_{\text{far}}$ | Batas jarak minimum medan jauh Fraunhofer (*Fraunhofer far-field distance*) | $\text{m}$ |
| $d_i$ | Jarak hasil estimasi model propagasi dari antena acuan ke-$i$ | $\text{m}$ |
| $d_t$ | Galat jarak Euclidean pada pengamatan evaluasi ke-$t$ dalam Persamaan (2.8) dan (2.9) | $\text{m}$ |
| $\hat{d}_i$ | Estimasi jarak terukur antara antena acuan ke-$i$ dan *tag* RFID | $\text{m}$ |
| $d_{xy}$ | Jarak horizontal dua dimensi antara antena acuan dan posisi *tag* pada bidang lantai | $\text{m}$ |
| $\hat{d}_{xy,i}$ | Estimasi jarak proyeksi horizontal dari antena acuan ke-$i$ pada Persamaan (2.3) | $\text{m}$ |
| $E$ | Galat jarak posisi Euclidean antara koordinat estimasi dan koordinat acuan aktual | $\text{m}$ |
| $f$ | Frekuensi kerja operasional gelombang radio UHF RFID | $\text{MHz}$ |
| $f(q; \alpha)$ | Estimasi daya terima bersih hasil pemfilteran *truncated mean* pada Persamaan (2.1) | $\text{dBm}$ |
| $f(x, y)$ | Nilai fungsi galat nonlinier akumulasi kuadrat selisih jarak geometris | $\text{m}^2$ |
| $g$ | Spasi antartitik pada *grid* evaluasi spasial $3 \times 3$ ($1{,}10\text{ m}$) | $\text{m}$ |
| $G_r$ | Penguatan (*gain*) antena penerima pada *tag* RFID | $\text{dBi}$ |
| $G_t$ | Penguatan (*gain*) antena pemancar pada *reader* RFID | $\text{dBi}$ |
| $i$ | Indeks penomoran antena acuan perimeter ($i \in \{1, 2, 3\}$) | - |
| $j$ | Indeks urutan data observasi atau nomor sampel pengujian | - |
| $L$ | Panjang sisi siku-siku segitiga sama kaki penempatan tiga antena acuan ($3{,}00\text{ m}$) | $\text{m}$ |
| $\text{MAE}$ | Rata-rata galat posisi absolut (*Mean Absolute Error*) | $\text{m}$ |
| $m$ | Jumlah pengulangan estimasi pada titik acuan tetap | - |
| $n$ | Eksponen pelemahan sinyal | - |
| $n_i$ | Eksponen pelemahan sinyal empiris terkalibrasi pada antena ke-$i$ | - |
| $N$ | Jumlah total titik pengujian evaluasi atau observasi | - |
| $p$ | Nilai koordinat posisi hasil estimasi pengamatan | $\text{m}$ |
| $\mathbf{p}$ | Vektor posisi koordinat dua dimensi aktual $[x, y]^T$ | $\text{m}$ |
| $\bar{p}$ | Nilai rata-rata koordinat posisi dari seluruh pengulangan pengamatan | $\text{m}$ |
| $\hat{\mathbf{p}}$ | Vektor estimasi posisi koordinat dua dimensi $[\hat{x}, \hat{y}]^T$ | $\text{m}$ |
| $P_r$ | Daya sinyal pantulan balik (*backscatter*) yang diterima antena *reader* | $\text{dBm}$ |
| $P_t$ | Daya pancar sinyal radio dari antena *reader* | $\text{dBm}$ |
| $q$ | Jumlah pembacaan observasi RSSI dalam satu interval jendela waktu | - |
| $Q$ | Parameter bilangan bulat pengatur ukuran *frame* slot pada algoritma Q Gen2 | - |
| $\text{RMSE}$ | Akar rata-rata kuadrat galat posisi (*Root Mean Square Error*) | $\text{m}$ |
| $\text{RSSI}$ | Indikator kekuatan sinyal terima (*Received Signal Strength Indicator*) | $\text{dBm}$ |
| $\text{RSSI}_0$ | Kekuatan sinyal rata-rata pada jarak acuan $d_0 = 1\text{ m}$ | $\text{dBm}$ |
| $\text{RSSI}_{0,i}$ | Kekuatan sinyal acuan terkalibrasi khusus pada antena ke-$i$ | $\text{dBm}$ |
| $\text{RSSI}_{(j)}$ | Nilai RSSI pada urutan ke-$j$ setelah pengurutan sampel secara monotonik naik | $\text{dBm}$ |
| $\overline{\text{RSSI}}_i$ | Nilai rata-rata RSSI hasil penyaringan *truncated mean* pada antena acuan ke-$i$ | $\text{dBm}$ |
| $s$ | Simpangan baku sampel presisi keterulangan estimasi posisi | $\text{m}$ |
| $T$ | Jumlah pengamatan evaluasi pada Persamaan (2.8) dan (2.9) | - |
| $(x, y)$ | Koordinat posisi *part* pada bidang dua dimensi. Pada Persamaan (2.7), koordinat acuan aktual | $\text{m}$ |
| $(\hat{x}, \hat{y})$ | Estimasi koordinat posisi *part* pada bidang dua dimensi | $\text{m}$ |
| $(\tilde{x}, \tilde{y})$ | Koordinat estimasi posisi dua dimensi pada Persamaan (2.7) | $\text{m}$ |
| $(x_i, y_i)$ | Koordinat spasial penempatan fisik antena acuan perimeter ke-$i$ | $\text{m}$ |
| $\mathbf{X}$ | Vektor koordinat posisi $[x, y]^T$ yang diestimasi pada Persamaan (2.5) | $\text{m}$ |
| $X_\sigma$ | Variabel acak distribusi normal Gaussian dengan deviasi standar $\sigma$ | $\text{dBm}$ |
| $z_{\text{ant}}$ | Ketinggian pemasangan antena acuan di atas permukaan lantai ($1{,}45\text{ m}$) | $\text{m}$ |
| $z_{\text{tag}}$ | Ketinggian posisi *tag* pada permukaan puncak *part* di atas palet ($0{,}20\text{--}0{,}30\text{ m}$) | $\text{m}$ |
| $\alpha$ | Proporsi pemangkasan data ekstrem pada algoritma *truncated mean* ($\alpha = 0{,}20$) | - |
| $\lceil \alpha q \rceil$ | Jumlah sampel nilai ekstrem yang dipangkas pada masing-masing batas atas dan batas bawah distribusi | - |
| $\Delta h$ | Selisih elevasi vertikal antara antena acuan dan *tag* RFID ($\Delta h = z_{\text{ant}} - z_{\text{tag}}$) | $\text{m}$ |
| $\Delta t$ | Durasi interval jendela waktu pengelompokan data observasi (*sliding window*) | $\text{s}$ |
| $\epsilon_{\max}$ | Nilai ambang batas toleransi evaluasi konsistensi geometris berbasis distribusi *chi-square* ($\epsilon_{\max} = \sigma_d \sqrt{\chi^2_{0,999,\,1}} = 2{,}26\text{ m}$) | $\text{m}$ |
| $\theta$ | Sudut kemiringan mengarah ke bawah (*downtilt*) antena panel acuan ($30^\circ$) | $^\circ$ |
| $\lambda$ | Panjang gelombang elektromagnetik frekuensi radio UHF | $\text{m}$ |
| $\sigma$ | Deviasi standar fluktuasi sinyal (*shadowing*) pada model LDPL | $\text{dB}$ |
| $\sigma_d$ | Simpangan baku galat jarak proyeksi horizontal pada jendela kalibrasi 1D ($0{,}687\text{ m}$) | $\text{m}$ |
| $\chi^2_{0,999,\,1}$ | Nilai kritis distribusi *chi-square* pada derajat bebas $\text{df} = 1$ dan taraf $\alpha = 0{,}001$ ($10{,}828$) | - |
