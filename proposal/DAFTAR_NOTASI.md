# DAFTAR NOTASI

| **Notasi** | **Keterangan** | **Satuan** |
|---|---|---|
| $\mathbf{A}$ | Matriks koefisien koordinat antena acuan hasil linearisasi LLS | $\text{m}$ |
| $\mathbf{a}_i$ | Vektor posisi koordinat antena acuan perimeter ke-$i$ | $\text{m}$ |
| $\mathbf{b}$ | Vektor konstanta linearisasi jarak dan posisi antena acuan | $\text{m}^2$ |
| $c$ | Cepat rambat gelombang elektromagnetik di ruang hampa ($3 \times 10^8\text{ m/s}$) | $\text{m/s}$ |
| $d$ | Jarak fisik antara antena acuan *reader* dan *tag* RFID | $\text{m}$ |
| $d_0$ | Jarak acuan pengukuran daya terima sinyal ($1\text{ m}$) | $\text{m}$ |
| $d_i$ | Jarak hasil estimasi model propagasi dari antena acuan ke-$i$ | $\text{m}$ |
| $\hat{d}_i$ | Estimasi jarak terukur antara antena acuan ke-$i$ dan *tag* RFID | $\text{m}$ |
| $E$ | Galat jarak posisi Euclidean antara koordinat estimasi dan koordinat acuan aktual | $\text{m}$ |
| $f$ | Frekuensi kerja operasional gelombang radio UHF RFID | $\text{MHz}$ |
| $G_r$ | Penguatan (*gain*) antena penerima pada *tag* RFID | $\text{dBi}$ |
| $G_t$ | Penguatan (*gain*) antena pemancar pada *reader* RFID | $\text{dBi}$ |
| $i$ | Indeks penomoran antena acuan perimeter ($i \in \{1, 2, 3\}$) | - |
| $j$ | Indeks urutan data observasi atau nomor sampel pengujian | - |
| $k$ | Jumlah sampel nilai ekstrem yang dipangkas pada masing-masing sisi ekor distribusi | - |
| $\text{MAE}$ | Rata-rata galat posisi absolut (*Mean Absolute Error*) | $\text{m}$ |
| $n$ | Eksponen rugi lintasan propagasi (*path loss exponent*) | - |
| $n_i$ | Eksponen rugi lintasan empiris terkalibrasi khusus pada antena ke-$i$ | - |
| $N$ | Jumlah total titik pengujian evaluasi atau observasi | - |
| $\mathbf{p}$ | Vektor posisi koordinat dua dimensi aktual $[x, y]^T$ | $\text{m}$ |
| $\hat{\mathbf{p}}$ | Vektor estimasi posisi koordinat dua dimensi $[\hat{x}, \hat{y}]^T$ | $\text{m}$ |
| $P_r$ | Daya sinyal pantulan balik (*backscatter*) yang diterima antena *reader* | $\text{dBm}$ |
| $P_t$ | Daya pancar sinyal radio dari antena *reader* | $\text{dBm}$ |
| $Q$ | Parameter bilangan bulat pengatur ukuran *frame* slot pada algoritma Q Gen2 | - |
| $\text{RMSE}$ | Akar rata-rata kuadrat galat posisi (*Root Mean Square Error*) | $\text{m}$ |
| $\text{RSSI}$ | Indikator kekuatan sinyal terima (*Received Signal Strength Indicator*) | $\text{dBm}$ |
| $\text{RSSI}_0$ | Kekuatan sinyal rata-rata pada jarak acuan $d_0 = 1\text{ m}$ | $\text{dBm}$ |
| $\text{RSSI}_{0,i}$ | Kekuatan sinyal acuan terkalibrasi khusus pada antena ke-$i$ | $\text{dBm}$ |
| $\text{RSSI}_{(j)}$ | Nilai RSSI pada urutan ke-$j$ setelah pengurutan sampel secara monotonik naik | $\text{dBm}$ |
| $\overline{\text{RSSI}}_k$ | Nilai rata-rata RSSI hasil penyaringan *truncated mean* | $\text{dBm}$ |
| $s_{\mathrm{rep}}$ | Dispersi presisi keterulangan estimasi posisi berulang pada titik tetap | $\text{m}$ |
| $(x, y)$ | Koordinat posisi *part* pada sumbu horizontal dan vertikal bidang dua dimensi | $\text{m}$ |
| $(\hat{x}, \hat{y})$ | Estimasi koordinat posisi *part* pada bidang dua dimensi | $\text{m}$ |
| $(x_i, y_i)$ | Koordinat spasial penempatan fisik antena acuan perimeter ke-$i$ | $\text{m}$ |
| $(x_{\text{aktual}}, y_{\text{aktual}})$ | Koordinat posisi acuan aktual pada titik uji evaluasi | $\text{m}$ |
| $X_\sigma$ | Variabel acak distribusi normal Gaussian dengan deviasi standar $\sigma$ | $\text{dBm}$ |
| $\alpha$ | Proporsi pemangkasan data ekstrem pada algoritma *truncated mean* ($\alpha = 0{,}20$) | - |
| $\delta_{\mathrm{geom}}$ | Nilai akar rata-rata kuadrat penyimpangan jarak geometris (*geometric range residual*) | $\text{m}$ |
| $\Delta t$ | Durasi interval jendela waktu pengelompokan data observasi (*sliding window*) | $\text{s}$ |
| $\lambda$ | Panjang gelombang elektromagnetik frekuensi radio UHF | $\text{m}$ |
| $\sigma$ | Deviasi standar efek bayangan (*shadowing*) pada model LDPL | $\text{dB}$ |
