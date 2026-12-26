# DAFTAR NOTASI

| **Notasi** | **Keterangan** | **Satuan** |
|---|---|---|
| $\mathbf{A}_{2,2}$ | Matriks geometri koordinat antena acuan berukuran $2 \times 2$ pada Persamaan (2.7) | $\text{m}$ |
| $(a_i, b_i)$ | Koordinat antena acuan ke-$i$ dalam Persamaan (2.8), sama dengan $(x_i, y_i)$ pada Persamaan (2.6) dan (2.7) | $\text{m}$ |
| $\mathbf{B}_{2,1}$ | Vektor selisih kuadrat koordinat dan jarak antena acuan berukuran $2 \times 1$ pada Persamaan (2.7) | $\text{m}^2$ |
| $b$ | Setengah lebar dimensi fisik palet uji ($0{,}50\text{ m}$) pada syarat spasi *grid* evaluasi $b < g/2$ | $\text{m}$ |
| $c$ | Cepat rambat gelombang elektromagnetik di ruang hampa ($3 \times 10^8\text{ m/s}$) | $\text{m/s}$ |
| $D$ | Dimensi fisik *aperture* antena terbesar | $\text{m}$ |
| $d$ | Jarak fisik antara antena acuan *reader* dan *tag* RFID | $\text{m}$ |
| $d_0$ | Jarak acuan pengukuran daya terima sinyal ($1{,}00\text{ m}$) | $\text{m}$ |
| $d_{3\text{D}}$ | Jarak miring tiga dimensi antara antena acuan *reader* dan *tag* RFID ($d_{3\text{D}} = \sqrt{d_{xy}^2 + \Delta h^2}$) | $\text{m}$ |
| $\hat{d}_{3\text{D},i}$ | Estimasi jarak miring tiga dimensi dari antena acuan ke-$i$ menuju *tag* pada Subbab 2.5.4 | $\text{m}$ |
| $d_{\text{far}}$ | Batas jarak minimum medan jauh Fraunhofer (*Fraunhofer far-field distance*) | $\text{m}$ |
| $\text{df}$ | Derajat kebebasan pada uji konsistensi *chi-square* ($\text{df} = m - 2$) dan regresi *ordinary least squares* ($\text{df} = k - 2$) | - |
| $d_i$ | Jarak hasil estimasi model propagasi dari antena acuan ke-$i$ | $\text{m}$ |
| $d_t$ | Galat jarak Euclidean pada pengamatan evaluasi ke-$t$ dalam Persamaan (2.10) dan (2.11) | $\text{m}$ |
| $\hat{d}_i$ | Estimasi jarak terukur antara antena acuan ke-$i$ dan *tag* RFID pada Persamaan (2.5) | $\text{m}$ |
| $d_{xy}$ | Jarak horizontal dua dimensi antara antena acuan dan posisi *tag* pada bidang lantai | $\text{m}$ |
| $\hat{d}_{xy,i}$ | Estimasi jarak proyeksi horizontal dari antena acuan ke-$i$ pada Subbab 2.5.4 | $\text{m}$ |
| $E$ | Galat jarak posisi Euclidean antara koordinat estimasi dan koordinat acuan aktual | $\text{m}$ |
| $e_k$ | Galat lokalisasi Euclidean pada titik uji ke-$k$ | $\text{m}$ |
| $f$ | Frekuensi kerja operasional gelombang radio UHF RFID | $\text{MHz}$ |
| $f(q; \alpha)$ | Estimasi daya terima bersih hasil pemfilteran *truncated mean* pada Persamaan (2.2) | $\text{dBm}$ |
| $f(x, y)$ | Nilai fungsi galat nonlinier akumulasi kuadrat selisih jarak geometris pada Persamaan (2.8) | $\text{m}^2$ |
| $g$ | Spasi antartitik pada *grid* evaluasi spasial $3 \times 3$ ($1{,}10\text{ m}$) | $\text{m}$ |
| $G_R$ | *Gain* antena penerima pada *reader* dalam persamaan Friis *backscatter* dua arah Persamaan (2.3), dinyatakan dalam skala linier atau skala logaritmik $\text{dBi}$ pada Subbab 4.2.2 | - / $\text{dBi}$ |
| $G_T$ | *Gain* antena *tag* pada persamaan Friis *backscatter* dua arah Persamaan (2.3), dinyatakan dalam skala linier atau skala logaritmik $\text{dBi}$ pada Subbab 4.2.2 | - / $\text{dBi}$ |
| $i$ | Indeks penomoran antena acuan perimeter ($i \in \{1, 2, 3\}$) atau urutan observasi terurut pada Persamaan (2.2) | - |
| $k$ | Jumlah titik kalibrasi per antena pada regresi *ordinary least squares* satu dimensi | - |
| $L$ | Panjang sisi siku-siku segitiga sama kaki penempatan tiga antena acuan ($3{,}00\text{ m}$). Pada Persamaan (2.3), faktor rugi transmisi *backscatter* tak berdimensi | $\text{m}$ / - |
| $\text{MAE}$ | Rata-rata galat posisi absolut (*Mean Absolute Error*) | $\text{m}$ |
| $M_{\min}$ | Jumlah sampel minimum per antena sebelum *fallback* rata-rata langsung pada *truncated mean* ($5$) | - |
| $m$ | Jumlah pengulangan estimasi pada titik acuan tetap (Persamaan (2.12)) atau jumlah pengukuran jarak pada uji $\chi^2$ ($m = 3$) | - |
| $n$ | Eksponen pelemahan sinyal | - |
| $n_i$ | Eksponen pelemahan sinyal empiris terkalibrasi pada antena ke-$i$ | - |
| $N$ | Jumlah total titik pengujian evaluasi atau observasi | - |
| $\mathcal{N}(0, \sigma^2)$ | Distribusi normal Gaussian dengan rata-rata nol dan variansi $\sigma^2$ pada Persamaan (4.1) hingga (4.3) | - |
| $p$ | Nilai koordinat posisi hasil estimasi pengamatan pada Persamaan (2.12) | $\text{m}$ |
| $\bar{p}$ | Nilai rata-rata koordinat posisi dari seluruh pengulangan pengamatan pada Persamaan (2.12) | $\text{m}$ |
| $p_m$ | Faktor kopling polarisasi antara antena sirkular *reader* dan *tag* linier ($0{,}5$) | - |
| $P_{\mathrm{dBm}}$ | Tingkat daya sinyal pada skala logaritmik desibel-miliwatt pada Persamaan (2.1) | $\text{dBm}$ |
| $P_{\mathrm{mW}}$ | Daya sinyal radio linier dalam satuan miliwatt terhadap acuan $1\text{ mW}$ pada Persamaan (2.1) | $\text{mW}$ |
| $P_r$ | Daya sinyal *backscatter* yang diterima antena *reader* pada Persamaan (2.4) | $\text{dBm}$ |
| $P_{r,0}$ | Daya terima acuan teoretis model Friis *backscatter* dua arah pada jarak $d_0 = 1{,}00\text{ m}$ dalam Subbab 4.2.2 | $\text{dBm}$ |
| $P_{r,i}$ | Daya sinyal terima pada antena acuan ke-$i$ dalam Persamaan (2.5) dan Persamaan (4.1) hingga (4.3) | $\text{dBm}$ |
| $P_T$ | Daya pancar *reader* pada persamaan Friis *backscatter* dua arah Persamaan (2.3), dinyatakan dalam skala linier $\text{mW}$ atau skala logaritmik $\text{dBm}$ pada Subbab 4.2.2 | $\text{mW}$ / $\text{dBm}$ |
| $P_t$ | Daya acuan pada jarak referensi $d_0$ dalam model LDPL Persamaan (2.4) | $\text{dBm}$ |
| $P_{t,i}$ | Daya acuan terkalibrasi pada jarak $d_0$ untuk antena ke-$i$ dalam Persamaan (2.5) | $\text{dBm}$ |
| $q$ | Jumlah pembacaan observasi RSSI dalam satu *time window* | - |
| $q_{\min}$ | Ambang jumlah sampel observasi minimum per antena sebelum *fallback* rata-rata langsung ($q_{\min} = M_{\min} = 5$) | - |
| $Q$ | Parameter bilangan bulat pengatur ukuran *frame* slot pada algoritma Q Gen2 | - |
| $\text{RMSE}$ | Akar rata-rata kuadrat galat posisi (*Root Mean Square Error*) | $\text{m}$ |
| $R^2_{\text{smp}}$ | Koefisien determinasi regresi pada tingkat sampel | - |
| $R^2_{\text{titik}}$ | Koefisien determinasi regresi pada nilai agregat setiap titik jarak | - |
| $\text{RSSI}$ | Indikator kekuatan sinyal terima (*Received Signal Strength Indicator*), dalam skala linier $\text{mW}$ pada Persamaan (2.3) sebelum konversi ke $\text{dBm}$ | $\text{dBm}$ / $\text{mW}$ |
| $\text{RSSI}_0$ | Kekuatan sinyal rata-rata pada jarak acuan $d_0 = 1{,}00\text{ m}$ | $\text{dBm}$ |
| $\text{RSSI}_{0,i}$ | Kekuatan sinyal acuan terkalibrasi khusus pada antena ke-$i$ | $\text{dBm}$ |
| $\mathrm{RSSI}_i$ | Nilai RSSI ke-$i$ setelah pengurutan sampel secara monotonik naik pada Persamaan (2.2) | $\text{dBm}$ |
| $\overline{\text{RSSI}}_i$ | Nilai rata-rata RSSI hasil penyaringan *truncated mean* pada antena acuan ke-$i$ | $\text{dBm}$ |
| $s$ | Simpangan baku sampel presisi keterulangan estimasi posisi | $\text{m}$ |
| $s_x$ | Simpangan baku koordinat estimasi sepanjang sumbu $X$ pada pengulangan posisi tetap | $\text{m}$ |
| $s_y$ | Simpangan baku koordinat estimasi sepanjang sumbu $Y$ pada pengulangan posisi tetap | $\text{m}$ |
| $s_{xy}$ | Presisi keterulangan gabungan dua dimensi ($s_{xy} = \sqrt{s_x^2 + s_y^2}$) | $\text{m}$ |
| $t$ | Indeks urutan pengamatan evaluasi pada Persamaan (2.10) dan (2.11) | - |
| $T$ | Jumlah pengamatan evaluasi pada Persamaan (2.10) dan (2.11) | - |
| $(x, y)$ | Koordinat posisi *part* pada bidang dua dimensi. Pada Persamaan (2.9), koordinat acuan aktual | $\text{m}$ |
| $(\hat{x}, \hat{y})$ | Estimasi koordinat posisi *part* pada bidang dua dimensi | $\text{m}$ |
| $(\tilde{x}, \tilde{y})$ | Koordinat estimasi posisi dua dimensi pada Persamaan (2.9) | $\text{m}$ |
| $(x_i, y_i)$ | Koordinat spasial penempatan fisik antena acuan perimeter ke-$i$ | $\text{m}$ |
| $\mathbf{X}$ | Vektor koordinat posisi $[x, y]^T$ yang diestimasi pada Persamaan (2.7) | $\text{m}$ |
| $X_\sigma$ | Variabel acak distribusi normal Gaussian dengan deviasi standar $\sigma$ pada Persamaan (2.4) | $\text{dB}$ |
| $X_{\sigma_i}$ | Variabel acak distribusi normal Gaussian pada model 3D-LDPL antena ke-$i$ dalam Persamaan (4.1) hingga (4.3) | $\text{dB}$ |
| $z_{\text{ant}}$ | Ketinggian pemasangan antena acuan di atas permukaan lantai ($1{,}45\text{ m}$) | $\text{m}$ |
| $z_{\text{tag}}$ | Ketinggian posisi *tag* pada permukaan puncak *part* di atas palet ($0{,}20$ hingga $0{,}30\text{ m}$) | $\text{m}$ |
| $\alpha$ | Proporsi pemangkasan data ekstrem pada algoritma *truncated mean* ($\alpha = 0{,}20$) atau taraf signifikansi uji $\chi^2$ ($\alpha = 0{,}001$) | - |
| $\lceil \alpha q \rceil$ | Jumlah sampel nilai ekstrem yang dipangkas dengan pembulatan ke atas pada Persamaan (2.2) | - |
| $\lfloor \alpha q \rfloor$ | Jumlah sampel nilai ekstrem yang dipangkas dengan pembulatan ke bawah pada implementasi sistem | - |
| $\Delta h$ | Selisih elevasi vertikal antara antena acuan dan *tag* RFID ($\Delta h = z_{\text{ant}} - z_{\text{tag}}$) | $\text{m}$ |
| $\Delta t$ | Durasi *time window* pengelompokan data observasi | $\text{s}$ |
| $\epsilon_{\max}$ | Nilai ambang batas toleransi evaluasi konsistensi geometris berbasis distribusi *chi-square* ($\epsilon_{\max} = \sigma_d \sqrt{\chi^2_{0{,}999,\,1}} = 2{,}26\text{ m}$) | $\text{m}$ |
| $\theta$ | Sudut kemiringan mengarah ke bawah (*downtilt*) antena panel acuan ($30^\circ$) | $^\circ$ |
| $\lambda$ | Panjang gelombang elektromagnetik frekuensi radio UHF | $\text{m}$ |
| $\rho_{\mathrm{pol}}$ | Faktor kopling polarisasi antara antena *reader* dan antena *tag* pada Subbab 2.5.3 | - |
| $\sigma$ | Deviasi standar fluktuasi sinyal (*shadowing*) pada model LDPL | $\text{dB}$ |
| $\sigma_d$ | Simpangan baku galat jarak proyeksi horizontal pada *settled window* kalibrasi 1D ($0{,}6872\text{ m}$) | $\text{m}$ |
| $\sigma_{\text{smp}}$ | Simpangan baku residual regresi *ordinary least squares* pada tingkat sampel | $\text{dB}$ |
| $\chi^2_{0{,}999,\,1}$ | Nilai kritis distribusi *chi-square* pada derajat bebas $\text{df} = 1$ dan taraf $\alpha = 0{,}001$ ($10{,}828$) | - |
