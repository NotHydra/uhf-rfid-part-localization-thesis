# Bagian 0: Ringkasan Diagnostik Percobaan Lapangan Awal (Motivasi Perancangan Konfigurasi Utama)

Dokumen ringkas ini merangkum temuan kegagalan deteksi pada konfigurasi fisik **percobaan lapangan awal** di Area *Pre-Machining* ($13{,}00\text{ m} \times 7{,}00\text{ m}$) **PT Komatsu Remanufacturing Asia** yang menjadi dasar rekayasa perancangan **konfigurasi instalasi utama** Tugas Akhir. Seluruh evaluasi akurasi 1D dan 2D Tugas Akhir tetap menggunakan data empiris konfigurasi utama pada [`01-calibration-rssi-timelines.md`](01-calibration-rssi-timelines.md) hingga [`05-selected-model-and-system-integration.md`](05-selected-model-and-system-integration.md) tanpa mencampurkan observasi mentah kedua konfigurasi.

---

## 1. Profil Fisik Percobaan Awal dan Kendala Deteksi Lapangan

Pada tahap awal, 3 unit antena panel direksional **Ant-RC05** dipasang pada ketinggian rendah $z_{\text{ant}} = 0{,}60\text{ m}$ dengan kemiringan datar $0^\circ$ membentuk segitiga siku-siku berbentang $L = 3{,}40\text{ m}$ di sudut barat laut area kerja. *Tag* sasaran (`TAG #05`, `Electron EL-UHF-MT05` pada *part-associated tag carrier*) diletakkan pada permukaan atas *part* baja di atas palet pada elevasi rendah $z_{\text{tag}} \approx 0{,}30\text{ m}$.

Hasil pengujian diagnostik memperlihatkan 3 gejala kegagalan fisik yang saling berkaitan:

1. **Eksponen Kalibrasi 1D Terlalu Landai dan Tidak Stabil**: Regresi 1D pada rentang $1{,}00$ hingga $4{,}00\text{ m}$ menghasilkan eksponen sangat kecil pada Antena 2 ($n_2 = 0{,}219$, $R^2 = 0{,}5562$) dan Antena 3 ($n_3 = 0{,}315$, $R^2 = 0{,}1421$) dibandingkan Antena 1 ($n_1 = 0{,}788$, $R^2 = 0{,}8644$). Eksponen landai tersebut membuat fluktuasi *multipath* beberapa desibel langsung melesatkan estimasi jarak hingga puluhan meter.
2. **Cakupan Serempak 3 Antena Gagal pada Mayoritas Titik Grid 2D**: Pada evaluasi diagnostik 9 titik grid $3 \times 3$, hanya **4 dari 9 titik** yang berhasil menerima pembacaan serempak dari ketiga antena pada kedua sesi diagnostik, sedangkan 5 titik lainnya gagal memenuhi syarat minimal 3 antena (`INSUFFICIENT_OBSERVATIONS`). Pada sesi diagnostik pertama, tidak ada satu pun *window* $2{,}5$ detik yang berstatus `TERKINI`, sementara evaluasi *offline* menghasilkan galat `MAE` sebesar `64,045 m` (sesi pertama) dan `10,662 m` (sesi kedua) akibat lonjakan estimasi ke luar batas area kerja (`OUT_OF_BOUNDS`).
3. **Pembuktian Akar Masalah *Blockage* Logam dan *Blind Spot* Tepi**: Pengujian isolasi dengan mengangkat *tag* pembanding ke ketinggian tripod $z \approx 0{,}60\text{ m}$ memulihkan pembacaan 3 antena pada 2 titik bagian dalam yang sebelumnya terhalang massa baja, sehingga membuktikan bahwa ketinggian antena datar $0{,}60\text{ m}$ mengalami *blockage* langsung oleh badan *part* baja sekaligus menimbulkan *blind spot* geometris pada titik tepi segitiga.

---

## 2. Implikasi Rekayasa Menuju Konfigurasi Instalasi Utama

Temuan kegagalan percobaan awal secara langsung memotivasi 3 perubahan fisik terukur pada **konfigurasi instalasi utama**:

- **Peningkatan Elevasi dan Sudut Kemiringan Antena**: Ketinggian antena dinaikkan dari $0{,}60\text{ m}$ datar ($0^\circ$) menjadi $z_{\text{ant}} = 1{,}45\text{ m}$ dengan *downtilt* $30^\circ$ agar berkas radiasi utama $80^\circ\text{ H} / 70^\circ\text{ E}$ menyapu permukaan atas *part* dari atas dan menghindari halangan badan baja di ketinggian palet.
- **Pemadatan Segitiga Antena ke Zona Aman**: Bentang sisi segitiga dipadatkan dari $L = 3{,}40\text{ m}$ menjadi $L = 3{,}00\text{ m}$ dengan *inset* minimal $0{,}50\text{ m}$ dari marka tepi untuk mempertahankan geometri segitiga siku-siku ($\kappa(\mathbf{A}) = 1{,}00$) sekaligus meniadakan *blind spot* tepi.
- **Pemodelan Jarak Miring 3D-LDPL dan Pengamanan Lonjakan**: Selisih elevasi $\Delta h = z_{\text{ant}} - z_{\text{tag}} \approx 1{,}20\text{--}1{,}25\text{ m}$ dimodelkan secara eksplisit dalam 3D-LDPL disertai gerbang residual $\chi^2$ ($\epsilon_{\max} = 2{,}26\text{ m}$) dan penolakan `OUT_OF_BOUNDS` berstatus `TERTAHAN` agar lonjakan koordinat mendadak seperti yang terjadi pada percobaan awal tidak pernah menimpa koordinat aktif.

---

Kembali ke: [Hub Paket Skripsi](../README.md) | Lanjut ke: [Bagian 1: Timeline Kronologis Kalibrasi Antena](01-calibration-rssi-timelines.md)
