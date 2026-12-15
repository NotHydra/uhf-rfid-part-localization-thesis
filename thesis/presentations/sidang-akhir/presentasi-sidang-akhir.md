---
marp: true
theme: academic-minimalist
paginate: true
size: 16:9
html: true
---

<!-- _class: cover -->

<div class="cover-top">
  <span class="cover-badge">Sidang Tugas Akhir</span>
  <span class="cover-date">15 Desember 2026</span>
</div>

<div class="cover-main">
  <h1 class="cover-title">
    Rancang Bangun Sistem Lokalisasi <i>Part</i> Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model <i>Log-Distance Path Loss</i> pada Area <span style="white-space:nowrap;"><i>Pre-Machining</i></span> PT Komatsu Remanufacturing Asia
  </h1>
  <div class="cover-author-bar">
    <div>
      <div class="cover-author-name">Rizky Irswanda Ramadhana · NIM 11231089</div>
    </div>
    <div class="cover-author-sub">
      Informatika - Institut Teknologi Kalimantan
    </div>
  </div>
</div>

<div class="cover-people">
  <div class="people-card">
    <div class="people-heading">Tim Pembimbing</div>
    <div class="person-row">
      <span class="person-role">Pembimbing Lapangan — PT Komatsu Remanufacturing Asia</span>
      <span class="person-name">PT Komatsu Remanufacturing Asia</span>
    </div>
    <div class="person-row">
      <span class="person-role">Pembimbing I</span>
      <span class="person-name">Boby Mugi Pratama, S.Si., M.Han.</span>
    </div>
    <div class="person-row">
      <span class="person-role">Pembimbing II</span>
      <span class="person-name">Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.</span>
    </div>
  </div>
  <div class="people-card">
    <div class="people-heading">Tim Penguji</div>
    <div class="person-row">
      <span class="person-role">Penguji I</span>
      <span class="person-name">Aninditya Anggari Nuryono, S.T., M.Eng.</span>
    </div>
    <div class="person-row">
      <span class="person-role">Penguji II</span>
      <span class="person-name">Bima Prihasto, S.Si., M.Si., Ph.D.</span>
    </div>
  </div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Pendahuluan</span>
    <h2 class="slide-title">Latar Belakang, Permasalahan &amp; Profil Mitra</h2>
  </div>
</div>

<div class="body">
<div class="grid-2 col-grow" style="grid-template-columns: 0.96fr 1.04fr;">
  <div style="display: flex; flex-direction: column; gap: 11px; min-height: 0;">
    <div class="fig-card" style="height: 248px;">
      <img src="../../assets/images/gambar-1.1-fasilitas-pt-komatsu-remanufacturing-asia.jpg" style="max-height: 232px;" alt="Fasilitas PT Komatsu Remanufacturing Asia">
    </div>
    <div class="card" style="border-top: 3px solid #0f294a; flex: 1; justify-content: flex-start; padding: 11px 15px; gap: 6px;">
      <div class="card-title">Profil Mitra — PT Komatsu Remanufacturing Asia (KRA)</div>
      <ul class="clean compact" style="gap: 5px;">
        <li><b>Identitas</b> <i>Joint venture</i> PT Komatsu Indonesia &amp; PT United Tractors Tbk (berdiri 1996, beroperasi 1997) pada jaringan global <i>Komatsu Remanufacturing</i>.</li>
        <li><b>Lokasi</b> Jl. Pulau Balang KM. 13, Kelurahan Karang Joang, Balikpapan Utara.</li>
        <li><b>Bisnis</b> Fokus rekondisi, <i>overhaul</i>, dan remanufaktur komponen utama alat berat.</li>
        <li><b>Peran Mitra</b> Penyedia lokasi studi kasus area <i>pre-machining</i> serta sampel <i>part</i> baja dan palet.</li>
      </ul>
    </div>
  </div>
  <div class="card" style="border-top: 3px solid #1d4e89; padding: 12px 14px; gap: 10px; min-height: 0;">
    <div class="card-title">Latar Belakang &amp; Permasalahan Area <i>Pre-Machining</i></div>
    <div class="bg-visual-grid">
      <div class="bg-visual-card">
        <div class="bg-visual-img">
          <img src="assets/ilustrasi-pencarian-part-grid.png" alt="Ilustrasi keberadaan part pada grid palet yang belum langsung diketahui">
        </div>
        <div class="bg-visual-title">Keberadaan <i>Part</i> Tidak Dapat Langsung Diketahui</div>
      </div>
      <div class="bg-visual-card">
        <div class="bg-visual-img">
          <img src="assets/ilustrasi-dampak-produktivitas-mesin.png" alt="Ilustrasi operator mencari part secara manual yang menurunkan produktivitas mesin">
        </div>
        <div class="bg-visual-title">Operator Membutuhkan Waktu untuk Mencari <i>Part</i>, Mengakibatkan Produktivitas Mesin Menurun</div>
      </div>
    </div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Pendahuluan</span>
    <h2 class="slide-title">Rumusan Masalah, Tujuan &amp; Batasan Proyek</h2>
  </div>
</div>

<div class="body">
<div class="grid-2 col-grow" style="grid-template-columns: 1.48fr 0.92fr; gap: 14px;">
  <div style="display: flex; flex-direction: column; gap: 10px; min-height: 0;">
    <div class="card" style="border-top: 3px solid #0f294a; flex: 1; justify-content: flex-start; padding: 12px 15px; gap: 7px;">
      <div class="card-title" style="margin-bottom: 4px;">Rumusan Masalah</div>
      <ol class="verbatim" style="gap: 7px;">
        <li>Bagaimana mengimplementasikan sistem lokalisasi <i>part</i> alat berat berbasis UHF RFID yang mengintegrasikan <i>fixed reader</i>, tiga antena, dan pemrosesan komputasi spasial yang terverifikasi secara fungsional melalui pengujian <i>black box</i> pada area <i>pre-machining</i> PT Komatsu Remanufacturing Asia?</li>
        <li>Berapa nilai parameter empiris <i>n</i> dan RSSI<sub>0</sub> model <i>Log-Distance Path Loss</i> hasil kalibrasi di area <i>pre-machining</i> PT Komatsu Remanufacturing Asia, serta bagaimana perbandingan akurasi estimasi jarak radial antara model empiris terkalibrasi dengan model ruang bebas pada berbagai jarak aktual?</li>
        <li>Bagaimana akurasi posisi berdasarkan <i>Mean Absolute Error</i> dan <i>Root Mean Square Error</i> serta presisi keterulangan estimasi koordinat metode trilaterasi terkalibrasi dibandingkan model ruang bebas pada 9 titik evaluasi <i>grid</i> 3 × 3 di area <i>pre-machining</i> PT Komatsu Remanufacturing Asia?</li>
      </ol>
    </div>
    <div class="card" style="border-top: 3px solid #1d4e89; flex: 1; justify-content: flex-start; padding: 12px 15px; gap: 7px;">
      <div class="card-title" style="margin-bottom: 4px;">Tujuan</div>
      <ol class="verbatim" style="gap: 7px;">
        <li>Mengimplementasikan sistem lokalisasi <i>part</i> alat berat berbasis UHF RFID yang mengintegrasikan <i>fixed reader</i>, tiga antena, dan pemrosesan komputasi spasial yang terverifikasi secara fungsional melalui pengujian <i>black box</i> pada area <i>pre-machining</i> PT Komatsu Remanufacturing Asia.</li>
        <li>Menentukan nilai parameter empiris <i>n</i> dan RSSI<sub>0</sub> model <i>Log-Distance Path Loss</i> hasil kalibrasi di area <i>pre-machining</i> PT Komatsu Remanufacturing Asia, serta menganalisis perbandingan akurasi estimasi jarak radial antara model empiris terkalibrasi dengan model ruang bebas pada berbagai jarak aktual.</li>
        <li>Mengevaluasi akurasi posisi berdasarkan <i>Mean Absolute Error</i> dan <i>Root Mean Square Error</i> serta presisi keterulangan estimasi koordinat metode trilaterasi terkalibrasi dibandingkan model ruang bebas pada 9 titik evaluasi <i>grid</i> 3 × 3 di area <i>pre-machining</i> PT Komatsu Remanufacturing Asia.</li>
      </ol>
    </div>
  </div>
  <div class="card" style="border-top: 3px solid #334155; padding: 11px 13px; gap: 7px;">
    <div class="card-title">Batasan Proyek</div>
    <div class="scope-stack">
      <div class="scope-item"><b>1. Lokasi &amp; Lingkup</b> Khusus area <i>pre-machining</i> 13,00 × 7,00 m.</div>
      <div class="scope-item"><b>2. Geometri Antena</b> 3 antena Ant-RC05 tripod (<i>L</i> = 3,00 m, <i>z</i> = 1,45 m, 30° <i>downtilt</i>).</div>
      <div class="scope-item"><b>3. Luaran Spasial</b> Koordinat kontinu 2D (<i>x</i>, <i>y</i>) dalam satuan meter.</div>
      <div class="scope-item"><b>4. Metode Murni</b> Deterministik <i>truncated mean</i> + LDPL + LLS dari RSSI tersaring &amp; geometri antena (tanpa ML &amp; atribut <i>part</i>).</div>
      <div class="scope-item"><b>5. Skenario Uji</b> Zona 3,00 × 3,00 m mencakup 9 titik uji dalam kondisi <i>quasistatic</i> (diam di palet).</div>
      <div class="scope-item"><b>6. Batasan Data Mitra</b> Data rahasia internal &amp; metrik dampak pabrik PT KRA tidak diukur dalam penelitian ini.</div>
    </div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Perancangan Sistem</span>
    <h2 class="slide-title">Arsitektur Terdistribusi &amp; Tata Letak Antena</h2>
  </div>
</div>

<div class="body">
<div class="grid-2 col-grow" style="grid-template-columns: 0.78fr 1.22fr; gap: 12px;">
  <div class="fig-card" style="padding: 10px;">
    <img src="../../assets/images/gambar-3.2-diagram-arsitektur-sistem.png" style="max-height: 495px;" alt="Diagram Arsitektur Sistem">
  </div>
  <div style="display: flex; flex-direction: column; gap: 10px; min-height: 0;">
    <div class="fig-card" style="flex: 1; padding: 6px;">
      <img src="assets/tata-letak-antena-focus.png" style="max-height: 266px;" alt="Diagram Tata Letak Tiga Antena dan Grid Evaluasi">
    </div>
    <div class="fig-card" style="flex: 1; padding: 6px;">
      <img src="assets/penampang-vertikal-antena-focus.png" style="max-height: 266px;" alt="Penampang Vertikal Antena dan Tag">
    </div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Metode Komputasi</span>
    <h2 class="slide-title">Alur Estimasi Spasial Deterministik (LDPL + LLS)</h2>
  </div>
</div>

<div class="body">
<div class="method-grid">
  <div class="method-card">
    <div class="card-title"><span class="num-badge">1</span><span>Prapemrosesan Sinyal (<i>Truncated Mean</i>)</span></div>
    <div class="method-img-wrap">
      <img src="assets/ilustrasi-truncated-mean.png" alt="Ilustrasi Truncated Mean memangkas 20 persen data bawah dan atas">
    </div>
    <div class="method-desc">Kumpulkan RSSI tiap 2,5 s lalu pangkas 20% pencilan bawah &amp; atas per antena.</div>
  </div>
  <div class="method-card">
    <div class="card-title"><span class="num-badge">2</span>Kalibrasi &amp; Inversi 3D-LDPL</div>
    <div class="method-img-wrap">
      <img src="assets/ilustrasi-kalibrasi-ldpl.png" alt="Ilustrasi kurva kalibrasi LDPL masing-masing antena">
    </div>
    <div class="method-desc">Ubah RSSI tersaring tiap antena menjadi jarak horizontal (<i>d̂<sub>xy</sub></i>) dengan kompensasi tinggi.</div>
  </div>
  <div class="method-card">
    <div class="card-title"><span class="num-badge">3</span><span>Trilaterasi <i>Linear Least Squares</i> (LLS)</span></div>
    <div class="method-img-wrap">
      <img src="assets/ilustrasi-trilaterasi-lls.png" alt="Ilustrasi perpotongan garis linier trilaterasi tiga antena pada posisi part">
    </div>
    <div class="method-desc">Potongkan jarak dari tiga antena secara linier menjadi koordinat 2D kontinu (<i>x̂</i>, <i>ŷ</i>).</div>
  </div>
  <div class="method-card">
    <div class="card-title"><span class="num-badge">4</span><span>Gerbang <i>Fail-Closed</i> &amp; Status Lokalisasi</span></div>
    <div class="method-img-wrap">
      <img src="assets/ilustrasi-gerbang-fail-closed.png" alt="Ilustrasi gerbang fail-closed dan transisi status lokalisasi">
    </div>
    <div class="method-desc">Saring estimasi anomali agar posisi pada peta tetap stabil dan status lokalisasi terjaga.</div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Implementasi &amp; Verifikasi · Menjawab Rumusan Masalah 1</span>
    <h2 class="slide-title">Realisasi Fisik Setup v2 &amp; Verifikasi <i>Black Box</i></h2>
  </div>
</div>

<div class="body">
<div class="grid-2 col-grow" style="grid-template-columns: 0.90fr 1.10fr; gap: 12px;">
  <div style="display: flex; flex-direction: column; gap: 10px; min-height: 0;">
    <div class="fig-card" style="flex: 1; padding: 0;">
      <img src="../../assets/images/gambar-4.1-realisasi-instalasi-fisik-setup-v2.jpg" style="width: 100%; height: 100%; max-height: none; object-fit: cover; border-radius: 9px;" alt="Realisasi Instalasi Fisik Setup v2">
    </div>
    <div class="fig-card" style="flex: 1; padding: 2px;">
      <img src="assets/implementasi-peta-2d-crop.png" style="width: 100%; height: 100%; max-height: none; object-fit: contain; border-radius: 7px;" alt="Peta 2D Implementasi Sistem Monitoring Pre-Machining">
    </div>
  </div>
  <div class="card" style="border-top: 3px solid #0f294a; padding: 10px 12px; gap: 8px; min-height: 0;">
    <div class="card-title" style="justify-content: space-between;">
      <span>Pengujian Fungsional <i>Black Box</i></span>
      <span class="tag-ok" style="font-size: 11px;">11 / 11 PASS (100,0%)</span>
    </div>
    <table class="mini" style="font-size: 10.6px; flex: 1;">
      <thead>
        <tr>
          <th style="width: 12%; padding: 5px 6px;">ID</th>
          <th style="width: 11%; padding: 5px 6px;">FR</th>
          <th style="padding: 5px 6px;">Skenario &amp; Verifikasi Utama</th>
          <th class="ctr" style="width: 11%; padding: 5px 6px;">Hasil</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-01</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-01</span></td>
          <td style="padding: 4.5px 6px;">Akuisisi &amp; simpan observasi 3 antena</td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-02</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-02</span></td>
          <td style="padding: 4.5px 6px;"><i>Sliding window</i> &amp; <i>truncated mean</i> 20%</td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-03</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-03</span></td>
          <td style="padding: 4.5px 6px;">Inferensi 3D-LDPL + LLS via HTTP REST</td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-04</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-04</span></td>
          <td style="padding: 4.5px 6px;">Penanganan antena teramati &lt; 3 (koordinat kosong)</td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-05</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-04</span></td>
          <td style="padding: 4.5px 6px;">Tolak residual &gt; 2,26 m; posisi aktif dipertahankan</td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-06</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-04</span></td>
          <td style="padding: 4.5px 6px;">Tolak estimasi luar area kerja tanpa <i>clamping</i></td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-07</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-04</span></td>
          <td style="padding: 4.5px 6px;">Validasi skema ketat (<span class="code-inline">HTTP 422</span>) &amp; deteksi geometri singular</td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-08</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-05</span></td>
          <td style="padding: 4.5px 6px;">Siklus status <span class="code-inline">BELUM_TERAMATI</span> → <span class="code-inline">TERKINI</span> → <span class="code-inline">TERTAHAN</span></td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-09</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-06</span></td>
          <td style="padding: 4.5px 6px;">Pencatatan 4 riwayat jejak spasial &amp; versi kalibrasi</td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-10</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-07</span></td>
          <td style="padding: 4.5px 6px;">Visualisasi peta 2D, filter status, &amp; panel detail <i>part</i></td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
        <tr>
          <td style="padding: 4.5px 6px;"><span class="code-inline">BB-11</span></td>
          <td style="padding: 4.5px 6px;"><span class="code-inline">FR-07</span></td>
          <td style="padding: 4.5px 6px;">Antarmuka konfigurasi model</td>
          <td class="ctr" style="padding: 4.5px 6px;"><span class="tag-ok">PASS</span></td>
        </tr>
      </tbody>
    </table>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Kalibrasi 3D-LDPL · Menjawab Rumusan Masalah 2</span>
    <h2 class="slide-title">Kalibrasi Penuh vs. Seleksi 2.065 Subset 3D-LDPL</h2>
  </div>
</div>

<div class="body">
<div class="grid-3 col-grow" style="grid-template-columns: 0.62fr 1.26fr 1.12fr; gap: 11px;">
  <div class="fig-card" style="padding: 4px;">
    <img src="assets/kalibrasi-penuh-vertical.png" style="max-height: 534px;" alt="Kurva Kalibrasi Penuh 3D-LDPL Antena 1 sampai 3 Vertikal">
  </div>
  <div class="fig-card" style="padding: 4px;">
    <img src="assets/sebaran-subset-grid-2x3.png" style="max-height: 534px;" alt="Sebaran 2065 Kombinasi Titik Kalibrasi 3D-LDPL Grid 2x3">
  </div>
  <div class="card" style="border-top: 3px solid #0f294a; justify-content: space-between; padding: 13px 15px;">
    <div style="display: flex; flex-direction: column; gap: 10px;">
      <div class="card-title">Seleksi Subset 3D-LDPL</div>
      <ul class="clean compact" style="gap: 10px; font-size: 12.4px;">
        <li><b>2.065 Subset Terpisah</b> 1.981 (A1), 42 (A2), &amp; 42 (A3) dievaluasi terpisah dari <i>grid</i> 2D.</li>
        <li><b>Kriteria Seleksi</b> <i>n<sub>i</sub></i> &gt; 0, <i>df</i> ≥ 2, serta <i>R</i><sup>2</sup><sub>smp</sub> tertinggi &amp; <i>σ</i><sub>smp</sub> terendah.</li>
        <li><b>Konvergensi 4 Titik</b> Jalur RAW &amp; TM20 memilih <b>4 titik identik</b> pada tiap antena.</li>
      </ul>
    </div>
    <div class="card-accent" style="font-size: 12px; padding: 10px 12px;">
      <b>Dampak Utama (Antena 3)</b> Eliminasi titik pantulan 3,00 &amp; 3,50 m memulihkan <i>n</i><sub>3</sub> dari <b>0,3965 → 1,7208</b> dan <i>R</i><sup>2</sup><sub>titik</sub> dari <b>0,1221 → 0,9659</b>.
    </div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Kalibrasi 3D-LDPL · Menjawab Rumusan Masalah 2</span>
    <h2 class="slide-title">Parameter 3D-LDPL Terbaik &amp; Akurasi Jarak Radial</h2>
  </div>
</div>

<div class="body">
<div class="fig-card" style="height: 252px;">
  <img src="../../assets/images/gambar-4.10-model-empiris-versus-ruang-bebas.png" style="max-height: 234px;" alt="Perbandingan Kurva 3D-LDPL Empiris vs Ruang Bebas">
</div>
<div class="grid-2 col-grow" style="grid-template-columns: 1.03fr 0.97fr;">
  <div style="display: flex; flex-direction: column; gap: 7px;">
    <div class="card-title">Parameter Kalibrasi Terbaik (Jalur Sampel Mentah, <i>k</i> = 4)</div>
    <table class="mini">
      <thead>
        <tr>
          <th>Antena</th>
          <th>Titik <i>d<sub>xy</sub></i> Terpilih</th>
          <th class="num">RSSI<sub>0</sub> (dBm)</th>
          <th class="num"><i>n<sub>i</sub></i></th>
          <th class="num"><i>R</i><sup>2</sup><sub>titik</sub></th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><b>Antena 1</b></td>
          <td>1,25 / 2,50 / 3,25 / 3,50 m</td>
          <td class="num">−73,4807</td>
          <td class="num"><b>1,1134</b></td>
          <td class="num">0,9946</td>
        </tr>
        <tr>
          <td><b>Antena 2</b></td>
          <td>1,00 / 2,00 / 2,50 / 2,75 m</td>
          <td class="num">−70,7273</td>
          <td class="num"><b>1,4101</b></td>
          <td class="num">0,9820</td>
        </tr>
        <tr>
          <td><b>Antena 3</b></td>
          <td>1,00 / 1,50 / 2,00 / 2,50 m</td>
          <td class="num">−68,8215</td>
          <td class="num"><b>1,7208</b></td>
          <td class="num">0,9659</td>
        </tr>
      </tbody>
    </table>
    <div class="card-accent" style="font-size: 11.8px; padding: 8px 11px;">
      <b>Pentingnya Model 3D</b> Mengabaikan beda elevasi <i>Δh</i> menyusutkan eksponen <i>n</i> secara sistematis sebesar <b>15,84%–39,15%</b>.
    </div>
  </div>
  <div style="display: flex; flex-direction: column; gap: 7px;">
    <div class="card-title">Akurasi Estimasi Jarak Radial (23 Titik Kalibrasi)</div>
    <table class="mini">
      <thead>
        <tr>
          <th>Model Perambatan</th>
          <th class="num">MAE <i>d<sub>xy</sub></i></th>
          <th class="num">RMSE <i>d<sub>xy</sub></i></th>
          <th class="ctr"><i>Clamping</i></th>
        </tr>
      </thead>
      <tbody>
        <tr class="hl">
          <td>Terbaik tanpa pemrosesan awal</td>
          <td class="num">0,380 m</td>
          <td class="num">0,632 m</td>
          <td class="ctr">0/23</td>
        </tr>
        <tr>
          <td>Terbaik + <i>truncated mean</i></td>
          <td class="num">0,378 m</td>
          <td class="num">0,633 m</td>
          <td class="ctr">0/23</td>
        </tr>
        <tr>
          <td>Kalibrasi penuh (mentah)</td>
          <td class="num">0,957 m</td>
          <td class="num">2,104 m</td>
          <td class="ctr">1/23</td>
        </tr>
        <tr>
          <td>Ruang bebas satu arah (<i>n</i> = 2,0)</td>
          <td class="num">0,980 m</td>
          <td class="num">1,161 m</td>
          <td class="ctr">0/23</td>
        </tr>
        <tr class="warn">
          <td><i>Backscatter</i> dua arah (<i>γ</i> = 4,0)</td>
          <td class="num">1,768 m</td>
          <td class="num">1,887 m</td>
          <td class="ctr">3/23</td>
        </tr>
      </tbody>
    </table>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Evaluasi Lokalisasi 2D · Menjawab Rumusan Masalah 3</span>
    <h2 class="slide-title">Evaluasi Akurasi Posisi 2D pada <i>Grid</i> <span class="code-inline">U01</span>–<span class="code-inline">U09</span></h2>
  </div>
</div>

<div class="body">
<div class="grid-2 col-grow" style="grid-template-columns: 1.16fr 0.84fr;">
  <div class="fig-card">
    <img src="../../assets/images/gambar-4.14-peta-vektor-galat-12-variasi.png" style="max-height: 540px;" alt="Peta Vektor Galat 12 Variasi">
  </div>
  <div style="display: flex; flex-direction: column; gap: 10px; justify-content: space-between;">
    <div class="kpi-strip" style="grid-template-columns: 1fr 1fr;">
      <div class="kpi-box navy">
        <div class="kpi-val">1,397 m</div>
        <div class="kpi-lbl">MAE Konfigurasi Final (&gt;6× lebih kecil vs. kalibrasi penuh)</div>
      </div>
      <div class="kpi-box">
        <div class="kpi-val">1,455 m</div>
        <div class="kpi-lbl">RMSE Posisi · 2/9 titik &lt; 1,0 m · 3/27 <i>clamping</i></div>
      </div>
    </div>
    <table class="mini">
      <thead>
        <tr>
          <th>Model (Agregasi TM20)</th>
          <th class="num">MAE</th>
          <th class="num">RMSE</th>
          <th class="ctr"><i>Clamping</i></th>
        </tr>
      </thead>
      <tbody>
        <tr class="hl">
          <td>Terbaik (RAW) — Final</td>
          <td class="num">1,397 m</td>
          <td class="num">1,455 m</td>
          <td class="ctr">3/27</td>
        </tr>
        <tr>
          <td>Terbaik (TM20)</td>
          <td class="num">1,394 m</td>
          <td class="num">1,449 m</td>
          <td class="ctr">3/27</td>
        </tr>
        <tr class="warn">
          <td>Kalibrasi Penuh (RAW)</td>
          <td class="num">8,680 m</td>
          <td class="num">12,679 m</td>
          <td class="ctr">8/27</td>
        </tr>
        <tr>
          <td>Ruang Bebas <i>n</i> = 2,0</td>
          <td class="num">1,337 m</td>
          <td class="num">1,403 m</td>
          <td class="ctr">7/27</td>
        </tr>
        <tr>
          <td><i>Backscatter</i> <i>γ</i> = 4,0</td>
          <td class="num">1,214 m</td>
          <td class="num">1,293 m</td>
          <td class="ctr">13/27</td>
        </tr>
      </tbody>
    </table>
    <div class="card-accent" style="font-size: 12px; line-height: 1.36;">
      <b>Mengapa MAE <i>n</i> = 2,0 &amp; <i>γ</i> = 4,0 Bersifat Semu?</b> Kurva terlalu curam memaksa <b>7/27</b> hingga <b>13/27</b> estimasi jarak terpotong (<i>clamping</i>), mendorong hasil mengumpul di tengah segitiga dan memicu penolakan gerbang residual hingga <b>84,33%</b>.
    </div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Analisis Spasial · Evaluasi &amp; Pembahasan</span>
    <h2 class="slide-title">Sebaran Galat per Titik Uji &amp; Pengaruh Zona Geometri</h2>
  </div>
</div>

<div class="body">
<div class="fig-card" style="height: 248px;">
  <img src="../../assets/images/gambar-4.15-galat-per-titik-uji.png" style="max-height: 230px;" alt="Galat Euclidean per Titik Uji">
</div>
<div class="grid-2 col-grow" style="grid-template-columns: 1.02fr 0.98fr;">
  <div class="fig-card">
    <img src="../../assets/images/gambar-4.16-rata-rata-galat-per-zona.png" style="max-height: 290px;" alt="Rata-Rata Galat per Zona Geometri">
  </div>
  <div class="card" style="justify-content: space-between;">
    <div>
      <div class="card-title" style="margin-bottom: 8px;">Temuan Kunci Sebaran Galat</div>
      <ul class="clean compact">
        <li><b>Terbaik di pusat <i>grid</i></b> Galat terendah di <span class="code-inline">U05</span> (<b>0,738 m</b>) dan <span class="code-inline">U04</span> (<b>0,973 m</b>); terbesar di tepi jauh <span class="code-inline">U03</span> (<b>2,087 m</b>) dan <span class="code-inline">U01</span> (<b>1,822 m</b>).</li>
        <li><b>Stabilitas antarzona</b> Pada kalibrasi terbaik, MAE zona Dalam (<b>1,415 m</b>), Tepi (<b>1,380 m</b>), dan Luar (<b>1,396 m</b>) relatif seimbang.</li>
        <li><b>Pemusatan estimasi</b> Seluruh estimasi berkumpul pada <i>x</i> ∈ [1,67; 2,14] m dan <i>y</i> ∈ [4,07; 4,78] m akibat rentang dinamis RSSI sempit di lingkungan logam.</li>
      </ul>
    </div>
    <div class="card-accent" style="font-size: 11.6px; padding: 8px 11px;">
      <b>Anomali Arah Hadap</b> <span class="code-inline">U08</span> (zona luar) justru mencatat RSSI terkuat (−71,88 dBm) dibanding <span class="code-inline">U05</span> (−77,03 dBm) karena interaksi orientasi <i>tag</i> dan pantulan struktur baja.
    </div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Evaluasi Lokalisasi 2D · Menjawab Rumusan Masalah 3</span>
    <h2 class="slide-title">Presisi Keterulangan &amp; Ketersediaan Status <span class="code-inline">TERKINI</span></h2>
  </div>
</div>

<div class="body">
<div class="grid-2" style="height: 368px;">
  <div class="fig-card">
    <img src="../../assets/images/gambar-4.19-status-terkini-12-variasi.png" style="max-height: 350px;" alt="Proporsi Status TERKINI 12 Variasi">
  </div>
  <div class="fig-card">
    <img src="../../assets/images/gambar-4.17-presisi-per-titik-uji.png" style="max-height: 350px;" alt="Presisi Keterulangan per Titik Uji">
  </div>
</div>
<div class="kpi-strip" style="grid-template-columns: repeat(4, 1fr);">
  <div class="kpi-box ok">
    <div class="kpi-val">60,17%</div>
    <div class="kpi-lbl">Status <span class="code-inline">TERKINI</span> tertinggi (&gt;2× vs. penuh 25,17%; jauh di atas <i>n</i>=2,0 40,00% &amp; <i>γ</i>=4,0 0,17%)</div>
  </div>
  <div class="kpi-box navy">
    <div class="kpi-val">0,147 m</div>
    <div class="kpi-lbl">Presisi <i>s<sub>xy</sub></i> (2,5 s, 9/9 titik) · menajam ke <b>0,092 m</b> pada 3,0 s (8/9 titik)</div>
  </div>
  <div class="kpi-box">
    <div class="kpi-val">0,00%</div>
    <div class="kpi-lbl">Penolakan <span class="code-inline">OUT_OF_BOUNDS</span> (hilang total dari 36,33% pada kalibrasi penuh)</div>
  </div>
  <div class="kpi-box">
    <div class="kpi-val">24,33%</div>
    <div class="kpi-lbl">Anomali residual terendah (vs. 44,50% pada <i>n</i>=2,0 &amp; 84,33% pada <i>γ</i>=4,0; &lt;3 ant. tetap 15,50%)</div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Tata Kelola &amp; Seleksi Model Final</span>
    <h2 class="slide-title">Efek GDOP, Status <span class="code-inline">TERTAHAN</span> &amp; Penetapan Model Final</h2>
  </div>
</div>

<div class="body">
<div class="grid-2 col-grow" style="grid-template-columns: 1.14fr 0.86fr;">
  <div class="fig-card">
    <img src="../../assets/images/gambar-4.20-distribusi-status-konfigurasi-final.png" style="max-height: 540px;" alt="Distribusi Status Lokalisasi per Titik Uji">
  </div>
  <div style="display: flex; flex-direction: column; gap: 9px; justify-content: space-between;">
    <div class="card" style="padding: 10px 13px; gap: 5px;">
      <div class="card-title">Kesenjangan Zona Akibat GDOP</div>
      <ul class="clean compact" style="gap: 4px;">
        <li><b>Dalam / Tepi <i>convex hull</i></b> Ketersediaan sangat tinggi pada <span class="code-inline">U03</span> (<b>95,56%</b>) dan <span class="code-inline">U01</span> (<b>93,94%</b>).</li>
        <li><b>Luar <i>convex hull</i></b> Anomali residual meningkat tajam sehingga <span class="code-inline">TERKINI</span> turun di <span class="code-inline">U08</span> (<b>3,23%</b>) dan <span class="code-inline">U09</span> (<b>18,57%</b>).</li>
      </ul>
    </div>
    <div class="card" style="border-top: 3px solid #0f294a; flex: 1; padding: 10px 13px; gap: 5px;">
      <div class="card-title">4 Alasan Penetapan Model Final (RAW + TM20)</div>
      <ul class="clean compact" style="gap: 4px;">
        <li><b>Ketersediaan tertinggi</b> 60,17% <span class="code-inline">TERKINI</span> dan 24,33% anomali (terbaik dari 12 variasi).</li>
        <li><b>Selisih MAE tak signifikan</b> Hanya <b>6 mm</b> dari kandidat empiris terendah (jauh di bawah <i>s<sub>xy</sub></i> = 0,147 m).</li>
        <li><b>Pemisahan peran tepat</b> Regresi sampel mentah menjaga sebaran kalibrasi; <i>truncated mean</i> 2,5 s meredam lonjakan <i>real-time</i>.</li>
        <li><b>Konsistensi fisis</b> Ketiga antena memiliki <i>n</i> = 1,1134–1,7208 dan <i>R</i><sup>2</sup><sub>titik</sub> ≥ 0,9659.</li>
      </ul>
    </div>
    <div class="card-accent" style="font-size: 11.4px; padding: 7px 11px;">
      <b>Catatan <i>Fail-Closed</i></b> Menahan posisi mencegah pin melompat liar, namun pada perpindahan aktif dapat menimbulkan jeda posisi di zona GDOP tinggi.
    </div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Verifikasi Integrasi Sistem</span>
    <h2 class="slide-title">Re-Inferensi Lapangan &amp; Bukti Antarmuka Aktual</h2>
  </div>
</div>

<div class="body">
<div class="grid-3" style="height: 398px;">
  <div class="fig-card">
    <img src="../../assets/images/gambar-4.21-konfigurasi-model-spasial-aktif.png" style="max-height: 380px;" alt="Halaman Konfigurasi Model Spasial Aktif">
  </div>
  <div class="fig-card">
    <img src="../../assets/images/gambar-4.25-antarmuka-re-inferensi-u04.png" style="max-height: 380px;" alt="Antarmuka Penahanan Posisi pada U04">
  </div>
  <div class="fig-card">
    <img src="../../assets/images/gambar-4.26-antarmuka-re-inferensi-u05.png" style="max-height: 380px;" alt="Pemulihan Status Terkini pada U05">
  </div>
</div>
<div class="grid-3" style="flex: 1;">
  <div class="card-white" style="border-left: 3px solid #166534; justify-content: center;">
    <div class="card-title">6/9 Titik Berstatus <span class="tag-ok">TERKINI</span></div>
    <div style="font-size: 12.2px; color: #475569;"><span class="code-inline">U09</span>, <span class="code-inline">U06</span>, <span class="code-inline">U03</span>, <span class="code-inline">U02</span>, <span class="code-inline">U01</span>, dan <span class="code-inline">U05</span> memperbarui posisi pada peta 2D secara deterministik.</div>
  </div>
  <div class="card-white" style="border-left: 3px solid #0f294a; justify-content: center;">
    <div class="card-title">Transisi Pulih Terbukti</div>
    <div style="font-size: 12.2px; color: #475569;"><span class="code-inline">U07</span>–<span class="code-inline">U08</span> ditolak tanpa pin awal; <span class="code-inline">U04</span> menahan posisi <span class="code-inline">U01</span> (2,080; 4,364) m, lalu pulih penuh di <span class="code-inline">U05</span>.</div>
  </div>
  <div class="card-white" style="border-left: 3px solid #1d4e89; justify-content: center;">
    <div class="card-title">Paritas Perhitungan ≤ 3 mm</div>
    <div style="font-size: 12.2px; color: #475569;">Re-inferensi FastAPI identik dengan evaluasi analitik; setiap entri membawa ID versi konfigurasi aktif.</div>
  </div>
</div>
</div>

---

<div class="slide-head">
  <div class="slide-head-left">
    <span class="eyebrow">Penutup</span>
    <h2 class="slide-title">Kesimpulan</h2>
  </div>
</div>

<div class="body" style="gap: 14px;">
<div style="display: flex; flex-direction: column; gap: 14px; flex: 1;">
  <div class="card" style="border-left: 5px solid #0f294a; flex: 1; flex-direction: row; align-items: center; gap: 20px; padding: 16px 22px;">
    <div style="width: 235px; flex-shrink: 0; border-right: 1px solid #e2e8f0; padding-right: 18px; display: flex; flex-direction: column; gap: 4px;">
      <div style="font-size: 11px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #1d4e89;">Rumusan Masalah 1</div>
      <div style="font-size: 28px; font-weight: 800; color: #166534; line-height: 1.1;">11 / 11 PASS</div>
      <div style="font-size: 11.8px; color: #475569;">100,0% lulus uji <i>black box</i></div>
    </div>
    <div style="flex: 1; display: flex; flex-direction: column; gap: 6px;">
      <div class="card-title" style="font-size: 15.5px;"><span class="num-badge">1</span><span>Implementasi &amp; Verifikasi Fungsional</span></div>
      <div style="font-size: 14px; line-height: 1.48; color: #334155;">Sistem lokalisasi terdistribusi (URA4 + 3 Ant-RC05, Laravel 13, FastAPI, PostgreSQL 18) terwujud utuh pada area <i>pre-machining</i> PT KRA dan lulus <b>11/11 skenario uji <i>black box</i> (100,0%)</b>.</div>
    </div>
  </div>
  <div class="card" style="border-left: 5px solid #1d4e89; flex: 1; flex-direction: row; align-items: center; gap: 20px; padding: 14px 22px;">
    <div style="width: 235px; flex-shrink: 0; border-right: 1px solid #e2e8f0; padding-right: 18px; display: flex; flex-direction: column; gap: 4px;">
      <div style="font-size: 11px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #1d4e89;">Rumusan Masalah 2</div>
      <div style="font-size: 28px; font-weight: 800; color: #0f294a; line-height: 1.1;">0,380 m</div>
      <div style="font-size: 11.8px; color: #475569;">MAE jarak radial · 0/23 <i>clamping</i></div>
    </div>
    <div style="flex: 1; display: flex; flex-direction: column; gap: 5px;">
      <div class="card-title" style="font-size: 15.5px;"><span class="num-badge">2</span><span>Kalibrasi Empiris 3D-LDPL</span></div>
      <div style="font-size: 13.4px; line-height: 1.44; color: #334155;">Seleksi 2.065 subset menghasilkan <b>Antena 1:</b> <i>n</i><sub>1</sub> = <b>1,1134</b> (<i>R</i><sup>2</sup><sub>titik</sub> = 0,9946), <b>Antena 2:</b> <i>n</i><sub>2</sub> = <b>1,4101</b> (<i>R</i><sup>2</sup><sub>titik</sub> = 0,9820), dan <b>Antena 3:</b> <i>n</i><sub>3</sub> = <b>1,7208</b> (<i>R</i><sup>2</sup><sub>titik</sub> = 0,9659) dengan <b>MAE jarak 0,380 m</b> (RMSE 0,632 m; 0/23 <i>clamping</i>), unggul jauh dibandingkan kalibrasi penuh (0,957 m), ruang bebas satu arah (<i>n</i> = 2,0: <b>0,980 m</b>), serta <i>backscatter</i> dua arah (<i>γ</i> = 4,0: <b>1,768 m</b>).</div>
    </div>
  </div>
  <div class="card" style="border-left: 5px solid #334155; flex: 1; flex-direction: row; align-items: center; gap: 20px; padding: 16px 22px;">
    <div style="width: 235px; flex-shrink: 0; border-right: 1px solid #e2e8f0; padding-right: 18px; display: flex; flex-direction: column; gap: 4px;">
      <div style="font-size: 11px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; color: #1d4e89;">Rumusan Masalah 3</div>
      <div style="font-size: 28px; font-weight: 800; color: #0f294a; line-height: 1.1;">1,397 m</div>
      <div style="font-size: 11.8px; color: #475569;">MAE posisi 2D · <i>s<sub>xy</sub></i> = 0,147 m · 60,17%</div>
    </div>
    <div style="flex: 1; display: flex; flex-direction: column; gap: 6px;">
      <div class="card-title" style="font-size: 15.5px;"><span class="num-badge">3</span><span>Evaluasi Akurasi &amp; Presisi 2D</span></div>
      <div style="font-size: 14px; line-height: 1.48; color: #334155;">Konfigurasi final mencapai <b>MAE 1,397 m</b> dan <b>RMSE 1,455 m</b> (&gt;6× lebih akurat dibandingkan kalibrasi penuh), <b>presisi keterulangan <i>s<sub>xy</sub></i> = 0,147 m</b> (9/9 titik; 0,092 m pada 3,0 s), serta ketersediaan <span class="code-inline">TERKINI</span> tertinggi <b>60,17%</b> dengan 0,00% luar batas.</div>
    </div>
  </div>
</div>
</div>

---

<!-- _class: closing -->

<div class="closing-wrap">
  <h1 class="closing-title" style="font-size: 64px;">Terima Kasih</h1>
</div>
