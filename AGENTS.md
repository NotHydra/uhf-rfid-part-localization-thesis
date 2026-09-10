# DOX framework

- DOX is highly performant AGENTS.md hierarchy installed here
- Agent must follow DOX instructions across any edits

## Core Contract

- AGENTS.md files are binding work contracts for their subtrees
- Work products, source materials, instructions, records, assets, and durable docs must stay understandable from the nearest applicable AGENTS.md plus every parent AGENTS.md above it
- Only Markdown files may be used as informational or semantic inputs anywhere in this repository
- PDF, DOCX, and other binary files are archival or operational artifacts only; agents may retain or use them mechanically, but must not extract facts, requirements, policy, guidance, or other meaning from them
- The root-level duplicate guidance PDFs are subject to the same binary-file restriction
- Live Markdown under `../kra-traceability-workspace/repository/traceability-docs/` is the project-information authority for KRA Traceability; use it directly rather than copying it into this repository
- Before consuming KRA Traceability information, read `../kra-traceability-workspace/repository/traceability-docs/AGENTS.md`, every applicable child `AGENTS.md` on the path to the source, and any entrypoint those contracts require
- Use `../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/` for business requirements, domain rules, terminology, statuses, gates, and canonical identifiers
- Use `../kra-traceability-workspace/repository/traceability-docs/architecture/system-design/` for technical architecture; use `architecture/api-contract/` as contract authority only after it contains substantive contract Markdown in addition to its `AGENTS.md`
- Preserve upstream identifiers, anchors, ownership, claim statuses, named gates, negative boundaries, and conflicts exactly; missing, gated, contradictory, or unresolved authority remains blocked and must not be inferred or promoted
- `guide/` Markdown governs academic TA rules, writing, and report structure; KRA Traceability Markdown governs project facts; `reference/` materials are supplementary and cannot override either owning authority
- Materials in `reference/temp/`, `reference/itk-students/`, and `reference/other-students/` are strictly excluded and quarantined; agents must not extract facts, requirements, methodology, structure, or citations from them


## Read Before Editing

1. Read the root AGENTS.md
2. Identify every file or folder you expect to touch
3. Walk from the repository root to each target path
4. Read every AGENTS.md found along each route
5. If a parent AGENTS.md lists a child AGENTS.md whose scope contains the path, read that child and continue from there
6. Use the nearest AGENTS.md as the local contract and parent docs for repo-wide rules
7. If docs conflict, the closer doc controls local work details, but no child doc may weaken DOX

Do not rely on memory. Re-read the applicable DOX chain in the current session before editing.

## Update After Editing

Every meaningful change requires a DOX pass before the task is done.

Update the closest owning AGENTS.md when a change affects:

- purpose, scope, ownership, or responsibilities
- durable structure, contracts, workflows, or operating rules
- required inputs, outputs, permissions, constraints, side effects, or artifacts
- user preferences about behavior, communication, process, organization, or quality
- AGENTS.md creation, deletion, move, rename, or index contents

Update parent docs when parent-level structure, ownership, workflow, or child index changes. Update child docs when parent changes alter local rules. Remove stale or contradictory text immediately. Small edits that do not change behavior or contracts may leave docs unchanged, but the DOX pass still must happen.

## Hierarchy

- Root AGENTS.md is the DOX rail: project-wide instructions, global preferences, durable workflow rules, and the top-level Child DOX Index
- Child AGENTS.md files own domain-specific instructions and their own Child DOX Index
- Each parent explains what its direct children cover and what stays owned by the parent
- The closer a doc is to the work, the more specific and practical it must be

## Child Doc Shape

- Create a child AGENTS.md when a folder becomes a durable boundary with its own purpose, rules, responsibilities, workflow, materials, or quality standards
- Work Guidance must reflect the current standards of the project or user instructions; if there are no specific standards or instructions yet, leave it empty
- Verification must reflect an existing check; if no verification framework exists yet, leave it empty and update it when one exists

Default section order:
- Purpose
- Ownership
- Local Contracts
- Work Guidance
- Verification
- Child DOX Index

## Style

- Keep docs concise, current, and operational
- Document stable contracts, not diary entries
- Put broad rules in parent docs and concrete details in child docs
- Prefer direct bullets with explicit names
- Do not duplicate rules across many files unless each scope needs a local version
- Delete stale notes instead of explaining history
- Trim obvious statements, repeated rules, misplaced detail, and warnings for risks that no longer exist
- State contracts and specifications positively and definitively (*Positive Canonical Specification*); never resurrect, contrast with, or explain historical superseded terms or fabricate synthetic negative warnings

## Closeout

1. Re-check changed paths against the DOX chain
2. Update nearest owning docs and any affected parents or children
3. Refresh every affected Child DOX Index
4. Remove stale or contradictory text
5. Run existing verification when relevant
6. Report any docs intentionally left unchanged and why

When KRA Traceability information was consumed, also record the consulted upstream Git revision, working-tree state, and consultation date in the owning citation or provenance record.

## User Preferences

- **TA Working Title**: "Rancang Bangun Sistem Lokalisasi Part Berbasis UHF RFID dan Machine Learning untuk Estimasi Koordinat Dua Dimensi pada Area Pre-Machining PT XYZ" (Confirmed working title, locked without modification from non-ML baseline additions).
- **TA Project Topic & Scope**: Fokus strictly pada **subsistem lokalisasi part** di **Area Pre-Machining PT XYZ**. Gedung Machining berada di luar scope pengerjaan TA (hanya sebagai future project context). Target output utama adalah **continuous local 2D coordinate $(x,y)$**, bukan klasifikasi sel palet diskrit dan bukan machine queue atau antrean mesin. Evaluasi kinerja model murni menggunakan metrik galat jarak Euclidean kontinu (MAE, RMSE, CDF/persentil P50/P90/P95).
  - **Dimensi Fisik Area Pre-Machining**: Panjang terluar $\pm 13{,}249\text{ m}$ dan lebar terluar $7{,}176\text{ m}$ (luas kotor $\approx 95{,}08\text{ m}^2$). Garis batas keliling (*border stroke*) memiliki ketebalan $9\text{ cm}$ ($0{,}09\text{ m}$) ke arah dalam area, menghasilkan area kerja efektif bersih $13{,}069\text{ m} \times 6{,}996\text{ m}$ ($\approx 91{,}43\text{ m}^2$). Parameter ini menjadi batasan spasial (*bounding box*) dan acuan kerangka koordinat lokal $(x,y)$.
  - **Karakteristik Tata Letak Terbuka Tanpa Dinding (*Open Bay Layout*)**: Area Pre-Machining adalah zona terbuka di lantai bengkel (*open workshop bay*) tanpa dinding pembatas masif (*no enclosing walls*). Batas area sepenuhnya ditentukan oleh marka garis cat lantai ($9\text{ cm}$), dengan akses perimeter terbuka untuk sirkulasi forklift / *pallet mover* dan ruang vertikal terbuka di bawah lintasan aktif *overhead gantry crane*. Pemasangan antena dan reference tags dilarang mengasumsikan adanya dinding ruangan.
- **Methodology & Inference Architecture**:
  - Machine Learning adalah komponen wajib dalam estimasi koordinat $(x,y)$ (algoritma final TBD / benchmark PoC).
  - *Non-Machine Learning Baseline Benchmark*: Sesuai prinsip riset objektif (Guardrail #27), sistem mengikutsertakan **satu metode non-ML tunggal** sebagai baseline pembanding pada pengujian Bab 3, yaitu **Trilaterasi Log-Distance Path Loss (LDPL)** berbasis *Linear Least Squares* (LLS) menggunakan observasi 3 antena Ant-RC05 (merujuk formulasi Stefanoni et al., 2025 dan Shi et al., 2019). Alternatif non-ML lain seperti Weighted Centroid Localization (WCL) atau Fingerprinting k-NN non-ML resmi ditolak karena kelemahan bias penyusutan centroid (*centroid shrinkage*) dan disparitas resolusi spasial. Pembanding ini bertujuan membuktikan secara empiris kegagalan model perambatan teoritis ruang bebas di lingkungan industri padat logam, sekaligus mengukur peningkatan akurasi (*accuracy gain*) yang dihasilkan oleh Machine Learning.
  - Model inferensi lokalisasi direncanakan berjalan pada **server inference Python terpisah** dari backend utama Laravel, berkomunikasi melalui batas adapter **HTTP REST API**.
  - Fitur inferensi model murni berasal dari observasi RFID tanpa bergantung pada metadata bisnis part (material, dimensi, nama part).
  - Wajib menguji generalisasi part heterogen (*unseen-part generalization*) dengan pemisahan identitas fisik part ($Part_{train} \cap Part_{test} = \emptyset$).
  - Pengujian mencakup kondisi part statis (*stationary*) dan bergerak (*periodic moving estimation*, bukan continuous trajectory reconstruction).
  - Jika bukti observasi tidak mencukupi, sistem mempertahankan *last known coordinate* dan menandainya berstatus `STALE` (tidak memaksakan estimasi baru).
  - *Environmental Recalibration*: Reference tags tetap dipasang permanen untuk kalibrasi lingkungan secara berkala/manual; kandidat divalidasi sebelum aktivasi; model lama tetap aktif jika kandidat ditolak; pendekatan *auxiliary features* (menggabungkan RSSI target + reference) resmi dibatalkan (*discarded*).
  - *Reference Tag Deployment & Operational Constraints*: Mempertimbangkan part diletakkan di atas palet berukuran $\pm 1 \times 1\text{ m}$ dan dipindahkan menggunakan forklift / *pallet mover*, reference tags dilarang keras dipasang di lantai terbuka yang rawan terlindas roda alat berat atau tertutup pelat/palet logam. Rekomendasi baseline penataan fisik adalah **12 hingga 16 buah reference tags bertipe on-metal** dengan metode pemasangan vertikal (*elevated mounting* $\pm 0{,}8 - 1{,}2\text{ m}$ dari lantai) pada tiang kolom baja struktural gedung di perimeter dan/atau patok penyangga perimeter / pembatas blok palet (bukan pada dinding ruangan karena area terbuka). Skema ini menjamin koridor lalu lintas forklift tetap steril, sekaligus menyeimbangkan resolusi spasial lingkungan bengkel (merujuk skala area uji pada Xu et al., 2018 dan Shi et al., 2019) dan pencegahan *computational overhead* serta tabrakan sinyal RFID (merujuk Jiang et al., 2020).
  - *Dense Part Capacity & Pallet Load Profile*: Area Pre-Machining dirancang menampung kapasitas operasional hingga **$\pm 100\text{ part}$ secara simultan**, dengan variasi beban palet yang sangat heterogen (mulai dari 1 part baja besar per palet hingga belasan part kecil dalam 1 palet berukuran $\pm 1 \times 1\text{ m}$). Konsekuensi teknis dan jaminan keandalannya:
    1. Pembacaan multi-tag padat ditopang oleh protokol anti-tabrakan standar EPCglobal Gen2 / ISO/IEC 18000-63 berbasis *Dynamic Framed Slotted ALOHA* (DFSA) dan Algoritma Q ($Q \approx 5 - 6$ dengan durasi siklus teoritis $\approx 0{,}25 - 0{,}5\text{ detik}$) serta mekanisme *tag quieting* (Sesi S1/S2/S3 dengan transisi *Inventoried Flag* $A \to B$) yang mencegah kemacetan kanal RF (merujuk bukti riset Jiang et al., 2020);
    2. Jarak fisis antar-gantungan tag pada part berpalet secara alami berjarak $> 10 - 20\text{ cm}$, berada jauh di atas ambang batas kritis *near-field mutual coupling* ($< 12{,}7\text{ mm}$), sehingga fenomena pergeseran frekuensi (*detuning*) antar-tag dapat diabaikan;
    3. Laju baca efektif reader Chainway URA4 (Impinj Indy R2000, 100–300 tag/detik di lingkungan industri) dengan mekanisme agregasi jendela waktu (*time-window aggregation* $\pm 2 - 3\text{ detik}$) pada worker Laravel menyediakan margin keamanan waktu (*headroom*) $400\% - 1000\%$ (4–8 siklus pemindaian berulang) sebelum pengiriman bukti observasi ke server inferensi spasial Python;
    4. Oklusi logam berat (*metallic shadowing*) dimitigasi melalui keragaman spasial (*spatial diversity*) 3 antena terarah Ant-RC05 di perimeter (memanfaatkan 3 porta aktif pada fixed reader 4-porta Chainway URA4, dengan porta ke-4 dinonaktifkan secara perangkat lunak dan/atau diterminasi beban tiruan $50\ \Omega$);
    5. Part kecil pada palet yang sama secara alami menghasilkan klaster koordinat setingkat palet, dan part yang terhalang sementara ditangani secara konsisten melalui status `CURRENT` vs `STALE` (`BR-LOC-004`);
    6. Protokol pengujian Bab 3 mencakup uji stres kepadatan tag (*tag density stress-test* pada rentang 20, 50, hingga $\pm 100$ part).
  - *Part-Associated Carrier Attachment*: Sesuai keputusan arsitektur kanonikal `DEC-RFID-020`, tag RFID tidak ditempel atau dibaut langsung pada permukaan logam part, melainkan disatukan ke dalam *part-associated carrier* (berisi label Disassembly ber-`NO/IDEN`, label WO, dan tag RFID) yang dikaitkan ke part menggunakan tali/strap. Konsekuensi fisisnya: tag mengalami rotasi dinamis bebas pada gantungan tali serta berada pada jarak rapat (*proximity*) dengan permukaan baja part, sehingga penggunaan antena reader berpolarisasi melingkar (RHCP) dan tag tipe on-metal (anti-metal) menjadi syarat mutlak keandalan pembacaan.
- **Supporting System Engineering**:
  - Rancang bangun sistem end-to-end pendukung mencakup 7 repositori kanonikal:
    1. `traceability-docs`: Otoritas spesifikasi arsitektur sistem, DDD, model domain, kontrak API, dan matriks ketertelusuran (RTM).
    2. `traceability-application-server`: Backend modular monolith Laravel 12 (PHP 8.4, PostgreSQL 18, Redis 8.8 / Horizon, Ingress broker MQTT Mosquitto).
    3. `traceability-inference-server`: Layanan inferensi spasial Python (FastAPI, UV, containerized) untuk estimasi koordinat kontinu $(x,y)$ via HTTP REST.
    4. `traceability-model`: Lingkungan riset Machine Learning, pipeline data observasi, eksperimen baseline non-ML (Trilaterasi LDPL-LLS) vs model ML, serta recalibration.
    5. `perangkat-ura4-edge`: Layanan latar belakang Android Kotlin native pada fixed reader Chainway URA4 (via Chainway SDK) untuk agregasi observasi RFID Area Pre-Machining.
    6. `traceability-hw-vx6346kl-v1-edge`: Daemon edge Python pada Mini-PC terpisah yang mengendalikan integrated reader Electron HW-VX6346KL-V1 di Main Gate via TCP socket / serial RS-232.
    7. `perangkat-tc21-r6-edge`: Aplikasi Android Kotlin native pada mobile computer Zebra TC21 yang terhubung ke BLE RFID sled Chainway R6 untuk registrasi part di lapangan.
    *(Catatan: repositori `traceability-prototype-registration` dipertahankan sebagai sandbox eksplorasi purwarupa awal yang terisolasi).*
  - *Handheld Registration Device Specification*: Perangkat komputer genggam (*handheld mobile computer*) resmi yang digunakan untuk registrasi dan *linking* part di lapangan adalah **Zebra TC21** (TC21), yang berpasangan secara nirkabel melalui Bluetooth Low Energy (BLE) dengan *companion reader sled* **Chainway R6** UHF RFID (`perangkat-tc21-r6-edge`). Terminal komputasi handheld diproduksi oleh Zebra Technologies, sedangkan Chainway memproduksi unit sled RFID (R6). Terapkan *Positive Canonical Specification*: nyatakan fakta perangkat aktif secara langsung tanpa mengungkit istilah lama atau membuat kombinasi nama sintetis.
  - *BLE RFID Companion Lifecycle & Wake-on-Trigger Invariant*: Pada aplikasi Android edge yang terhubung ke BLE RFID sled (Zebra TC21 / Chainway R6), koneksi BLE GATT wajib dipertahankan secara persisten di latar belakang menggunakan Android Foreground Service bertipe `connectedDevice` (patuh Android 14+ / API 34). Sistem wajib menerapkan perutean pemicu ganda (*dual-listener trigger routing*):
    1. *Active Activity Listener*: Ditangani oleh Activity yang sedang aktif di foreground (`onResume`/`onPause`) untuk eksekusi operasional (misal: pembacaan tag RFID).
    2. *Global Background Listener*: Ditangani oleh Foreground Service ketika aplikasi berada di latar belakang atau layar terkunci. Saat pelatuk (*gun trigger*) ditarik, service wajib menyalakan layar (`PowerManager.SCREEN_BRIGHT_WAKE_LOCK or ACQUIRE_CAUSES_WAKEUP`), mengaktifkan `setShowWhenLocked(true)` dan `setTurnScreenOn(true)` pada Activity utama, meluncurkan task dengan `FLAG_ACTIVITY_NEW_TASK or FLAG_ACTIVITY_CLEAR_TOP`, memanfaatkan izin `SYSTEM_ALERT_WINDOW` (*Display over other apps*) untuk peluncuran langsung tanpa jeda, serta menyediakan fallback notifikasi berprioritas maksimal dengan `fullScreenIntent` guna mengatasi restriksi Background Activity Launch (BAL) Android 10–15.
  - *Action Verification Policy Invariant (`DEC-AUTH-010`, `BR-AUTH-001`, `BR-AUTH-002`)*:
    Pada arsitektur dan konfigurasi modul Action Verification:
    1. Kebijakan verifikasi wajib dapat dikonfigurasi secara independen untuk setiap *action context* yang didukung (`LOGIN`, `RFID_LINK`).
    2. Pada *action context* `LOGIN`, verifikasi wajah biometrik berkedudukan sebagai metode standar/utama (*always used / primary* pada operasional baku terminal) guna menjamin kehadiran fisik operator saat awal giliran kerja (*shift start*), dengan opsi fallback kata sandi IAM. `LOGIN` wajib mempertahankan minimal satu metode aktif (`login_face_enabled` atau `login_password_enabled`); penonaktifan kedua metode (`NONE`) dilarang keras dan wajib ditolak oleh validasi sistem.
    3. Pada *action context* operasional lantai bengkel (`RFID_LINK` untuk registrasi part baru dan penggantian tag rusak), verifikasi wajah biometrik bersifat **opsional** guna mencegah hambatan laju kerja (*throughput bottleneck*) penautan tag fisik. Sistem secara independen dapat mengonfigurasi Face Biometrics, Password Fallback, Keduanya, atau Keduanya Dinonaktifkan (`method_path: NONE` / `METHODLESS_SESSION_ONLY`). Ketika kedua metode dinonaktifkan, otorisasi part registration langsung diberikan seketika berdasarkan sesi terotentikasi operator dan kapabilitas `RFID_LINK` tanpa memicu penangkapan kamera selfie (CameraX) maupun prompt kata sandi, dengan token hasil verifikasi (`attempt_token`) tetap diterbitkan dan dicatat dalam audit trail.
  - *UI Parity & Action Policy Guard Invariant*:
    Pada antarmuka administrasi kebijakan (seperti `Policy.vue`):
    1. Seluruh *action context* yang didukung (`LOGIN`, `RFID_LINK`) wajib memiliki paritas visual yang setara, meliputi kontrol *toggle* independen dan kartu indikator status reaktif (*Effective Mode Indicator*) yang menjelaskan dampak operasional secara *real-time*.
    2. Sistem antarmuka wajib menerapkan *proactive client guard* yang menonaktifkan tombol publikasi dan menyajikan pesan peringatan kontekstual apabila administrator memilih konfigurasi yang melanggar aturan bisnis (misal: menonaktifkan kedua metode pada `LOGIN`).
  - Arsitektur perangkat-ke-server ini dijelaskan secara ringkas fungsional sebagai penopang alur data observasi RFID agar porsi terbesar metodologi ilmiah tetap berpusat pada ML localization dan recalibration.
- **Academic Proposal Phase Boundary & Guidelines**:
  - Proposal Tugas Akhir mengikuti skema ITK 2025 Proyek (`guide/Template_Laporan_TA_2025_PROYEK_FIX.md`). Fase saat ini terbatas pada penulisan naskah Proposal (BAB 1, BAB 2, dan BAB 3); jangan memulai implementasi kode software/hardware sebelum fase ini disetujui.
  - Struktur BAB 2 Final (User Approved): 2.1 Penelitian Terdahulu; 2.2 Teknologi UHF RFID; 2.3 Internet of Things dan Integrasi Sistem Lokalisasi; 2.4 Lokalisasi Part Berbasis UHF RFID dan Machine Learning; 2.5 Objek dan Lingkungan Lokalisasi; 2.6 Pengolahan Observasi RFID untuk Estimasi Lokasi; 2.7 Recalibration Sistem Lokalisasi Berbasis Reference Tag; 2.8 Pengujian dan Evaluasi Sistem Lokalisasi.
  - Jadwal Kegiatan Proyek: Menggunakan tahun **2026** (Phase 1–5: 13 Juli 2026 s.d. 17 November 2026).
  - Identitas mitra disamarkan menjadi **PT XYZ** pada judul dan isi tugas akhir; jangan mengarang data/statistik bisnis kuantitatif yang tidak tersedia.
- **Hardware Availability**: Perangkat fisik Chainway URA4 sedang dalam pemesanan. Desain arsitektur, prosedur eksperimen, dan verifikasi awal menggunakan strategi mock/emulasi ingress sambil mempertahankan commissioning gates formal.
- **Academic Drafting & Citation Standards**:
  - *Publication Recency Invariant (>= 2018)*: Seluruh sumber referensi ilmiah (jurnal internasional bereputasi, prosiding terindeks, standar resmi GS1/ISO, datasheet perangkat keras) wajib merupakan terbitan **minimal tahun 2018 (rentang 2018 s.d. 2026)**. Pustaka terbitan sebelum tahun 2018 dilarang keras dikutip (*in-text citation*) maupun dicantumkan dalam daftar pustaka proposal dan laporan akhir TA.
  - *Modular Drafting*: Tulis naskah subbab proposal secara modular pada folder `proposal/` (contoh: `proposal/2.2_Teknologi_UHF_RFID.md`) sebelum dikompilasi menjadi bab utuh.
  - *Credible Full-Access & Gold Open Access Citation Invariant*: Setiap klaim ilmiah/teoritis wajib menyertakan sitasi *Harvard style* dari jurnal/prosiding bereputasi yang berstatus **100% Gold Open Access** (bebas akses penuh HTML/PDF legal langsung dari situs penerbit tanpa akun kampus/berbayar) atau standar teknis resmi (GS1, ISO/IEC) serta datasheet resmi pabrikan. Dilarang keras mengutip pustaka yang berada di balik *paywall* langganan berbayar (seperti artikel IEEE Xplore tertutup). Setiap kutipan wajib dilengkapi penunjuk halaman/bagian spesifik (contoh: `Stefanoni et al., 2025, p. 7`) serta DOI/URL aktif di Daftar Pustaka.
  - *Old Draft Purging Protocol*: Saat mengadaptasi draf lama, bersihkan total seluruh istilah *antrean mesin* atau *machine queue*; ganti justifikasi hardware dengan kendala fisik riil bengkel (overhead crane, vibrasi industri) dan pertahankan target estimasi koordinat kontinu $(x,y)$ pada Area Pre-Machining PT XYZ.
  - *100% Citation Cross-Match*: Seluruh kutipan dalam teks (*in-text*) wajib memiliki entri di Daftar Pustaka subbab, dan seluruh entri Daftar Pustaka wajib dikutip dalam teks.
  - *Diagrams Invariant (Mermaid.js Mandatory)*: Seluruh diagram arsitektur, alur data, topologi sistem, sekuens interaksi, dan diagram konseptual di seluruh repositori (naskah proposal, laporan TA, dokumentasi arsitektur sistem desain, dan berkas README) wajib dibuat menggunakan blok kode native **Mermaid.js** (` ```mermaid `). Penggunaan diagram berbasis teks/ASCII art, PlantUML, atau format grafis non-kode dilarang keras. Setiap diagram Mermaid wajib mematuhi aturan kebersihan sintaks (bebas tabrakan kata kunci reserved, tanpa titik koma atau operator panah dalam teks label pesan, dan menggunakan tipe diagram standar yang didukung).

### Anti-Assumption List (DOX Guardrails)
Agent/LLM dilarang keras melanggar 34 butir guardrail berikut:
1. Mengembalikan machine queue sebagai primary location state.
2. Menggunakan istilah antrean mesin sebagai current localization state.
3. Menganggap Gedung Machining termasuk ke dalam scope TA.
4. Menganggap project-wide scope identik dengan scope TA.
5. Menggunakan nama perusahaan asli (gunakan `PT XYZ` pada judul dan isi naskah TA).
6. Mengarang data atau statistik bisnis kuantitatif yang tidak tersedia.
7. Menganggap reference tag menentukan koordinat target secara langsung (bukan LANDMARC).
8. Menghidupkan kembali auxiliary reference features tanpa instruksi eksplisit pengguna.
9. Menganggap recalibration otomatis identik dengan full model retraining.
10. Mengunci algoritma ML final sebelum PoC / eksperimen.
11. Mengunci preprocessing / skema fitur final sebelum PoC.
12. Mengunci jumlah atau posisi antena sebelum site survey dan PoC.
13. Mengunci jumlah atau susunan reference tags sebelum site survey dan PoC.
14. Menjadikan hipotesis jarak reference tag ~1 meter sebagai requirement final.
15. Mengunci interval update periodik atau interval recalibration default.
16. Mengasumsikan orientasi tag fixed/tetap.
17. Memasukkan metadata part ke dalam fitur input inferensi model.
18. Menggunakan random sample split sebagai satu-satunya bukti generalisasi model.
19. Mengklaim status implementasi/deployment dari desain yang masih berstatus planned/gated.
20. Membuat claimed target accuracy/error tanpa bukti empiris aktual.
21. Menganggap lokalisasi part bergerak sebagai continuous trajectory reconstruction.
22. Menghapus bahasan server/IoT/application seluruhnya dari naskah TA.
23. Mendominasi BAB 2 dengan teori IoT generik yang tidak mendukung lokalisasi.
24. Menyebut Pre-Machining sebagai istilah informal (Pre-Machining adalah official term).
25. Mengasumsikan Area Pre-Machining memiliki dinding pembatas ruangan masif (area adalah open workshop bay yang dibatasi marka cat lantai 9 cm; pemasangan perangkat memanfaatkan tiang kolom baja struktural gedung atau patok perimeter).
26. Menjalankan perintah `git add` maupun `git commit` secara otomatis atau tanpa instruksi eksplisit dari pengguna (seluruh modifikasi berkas wajib dibiarkan pada working tree dalam kondisi unstaged / untracked hingga pengguna secara spesifik meminta penyiapan atau commit), serta **dilarang keras membatalkan perubahan yang sudah di-stage oleh pengguna** (`git restore --staged` atau `git reset`). Jika terdapat *staged changes*, pertahankan sepenuhnya.
27. Mengklaim metode lokalisasi yang dipilih sebagai solusi mutlak tanpa cela / bias konfirmasi (wajib menyertakan analisis kompromi fisis, titik lemah spatial decoupling tiang perimeter, dan kewajiban pengujian pembanding baseline non-kompleks pada Bab 3).
28. Menggunakan sumber referensi terbitan sebelum tahun 2018 (seluruh pustaka wajib memenuhi syarat kebaruan minimal tahun 2018 / rentang 2018–2026).
29. Mengubah formulasi estimasi koordinat kontinu (x,y) menjadi klasifikasi sel/grid palet diskrit (seperti Pallet-Level Hit Rate), atau menetapkan model k-NN/Bayesian sebelum evaluasi empiris PoC.
30. Mengutip, menggunakan, atau mencantumkan sumber literatur yang terhalang paywall atau sistem langganan berbayar (seperti artikel IEEE Xplore non-Open Access, jurnal Elsevier/ScienceDirect tertutup, SpringerLink tertutup, dll.). Seluruh sumber literatur ilmiah dan teknis wajib berstatus 100% Gold Open Access (berlisensi Creative Commons / CC-BY atau setara, yang dapat diakses dan diunduh naskah lengkap HTML/PDF resminya secara cuma-cuma dan legal langsung dari situs penerbit tanpa membutuhkan akun institusi kampus atau pembayaran).
31. Menggunakan diagram berbasis teks/ASCII art, PlantUML, atau format grafis non-kode (seluruh diagram arsitektur, sekuens, topologi, dan alur kerja wajib menggunakan blok kode native Mermaid.js ` ```mermaid `).
32. Menampilkan atau mencantumkan kode pengidentifikasi aturan bisnis atau arsitektur internal (seperti `BR-*`, `UC-*`, `DEC-*`, `ADR-*`, `FR-*`, `NFR-*`) pada antarmuka pengguna (UI/UX) aplikasi (mobile client Android maupun web frontend). Seluruh label, judul alur kerja, dialog peringatan, pesan validasi, dan toast wajib disajikan dalam terminologi pengguna operasional yang bersih dan kontekstual tanpa mengekspos notasi ketertelusuran internal.
33. Menganggap Action Verification untuk `RFID_LINK` wajib selalu memicu penangkapan biometrik wajah atau masukan kata sandi (verifikasi wajah biometrik merupakan standar/utama pada `LOGIN`, namun bersifat opsional pada aksi operasional `RFID_LINK` demi kecepatan penautan part di lantai bengkel; kebijakan seluruh aksi wajib dapat dikonfigurasi secara independen via versi kebijakan, di mana `RFID_LINK` mendukung seluruh 4 kombinasi termasuk `method_path: NONE` / `METHODLESS_SESSION_ONLY`, sedangkan `LOGIN` wajib mempertahankan minimal 1 metode aktif sesuai `DEC-AUTH-010` dan `BR-AUTH-001`).
34. Menggunakan, mengekstrak, mengutip, atau memanfaatkan informasi, data, struktur, maupun teks dari direktori `reference/temp/`, `reference/itk-students/`, dan `reference/other-students/` (seluruh berkas di dalam direktori-direktori tersebut berstatus dilarang dan diabaikan dari sumber input semantik maupun penelitian).


### Tool Execution & Cross-Repo Operations
1. **Cross-Repository Execution**: Saat menjalankan `run_command` yang membaca atau memverifikasi sibling repo `../kra-traceability-workspace/repository/traceability-docs/`, selalu gunakan `BypassSandbox: true` untuk menghindari isolasi sandbox, namun selalu pastikan `Cwd` tetap berada di dalam workspace `<repo-root>`.
2. **Script Execution Best Practice**: Hindari inline `python3 -c "..."` dengan tanda petik ganda untuk parsing teks atau regex yang memuat backtick atau dollar signs karena rentan bash expansion error. Gunakan file skrip pada `scratch/` atau panggil skrip dari skill `.agents/skills/traceability-audit/`.
3. **Link & Canonical Integrity Verification**: Setiap perubahan pada domain map atau arsitektur harus divalidasi silang terhadap 236 item kanonikal dan 236 baris RTM (`23_requirement_traceability_matrix.md`) serta 0 broken links.
4. **Tool ArtifactMetadata Boundary**: Jangan menyertakan parameter `ArtifactMetadata` pada tool `write_to_file` ketika membuat berkas kode/naskah di direktori proyek workspace (`proposal/`, `.agents/`, dll.). `ArtifactMetadata` hanya valid untuk artefak yang disimpan di direktori brain (`<appDataDir>/brain/<conversation-id>/`).
5. **Strict No Unprompted Git Add or Commit & No Un-staging**: Dilarang mengeksekusi `git add` maupun `git commit` kecuali jika pengguna secara eksplisit memberikan instruksi. Seluruh berkas yang dibuat atau dimodifikasi wajib dibiarkan pada *working tree* (berstatus *unstaged* atau *untracked*) agar kendali penuh atas area *staging* dan riwayat *commit* berada di tangan pengguna. Jika terdapat berkas yang telah berada di area *staging* (*staged changes*), dilarang keras membatalkannya (`git restore --staged` / `git reset`). Pertahankan status *staged* tersebut seutuhnya. Jika pengguna secara eksplisit telah melakukan staging (*staged changes*) dan memberikan instruksi commit (contoh: "Commit the staged changes for me!"), eksekusi `git commit` dengan pesan conventional commit yang jelas dan presisi untuk masing-masing repositori terkait tanpa melakukan git add otomatis pada berkas unstaged lainnya.
6. **LaTeX Escape & Control Character Safety**: Saat menulis atau mengubah berkas Markdown yang memuat rumus matematika LaTeX (`$...$`), dilarang keras membiarkan karakter escape terurai menjadi kontrol karakter ASCII (`\t`, `\x07`, dll.). Skrip manipulasi teks wajib menggunakan raw string (`r"..."`) atau double escape (`\\text`). Seluruh berkas Markdown wajib bebas dari kontrol karakter `ord(c) < 32` kecuali newline (`\n`).
7. **Prohibited & Ubiquitous Language Invariant**: Dilarang keras menggunakan istilah `machine queue` atau `antrean mesin` sebagai status lokasi fisik, antrean kerja mesin, atau batas operasional pada seluruh dokumen (proposal, laporan akhir, use case, dan system design). Gunakan terminologi kanonikal: `destination machine`, `allocated destination list`, atau `machine staging area` / `bay`. Kata `queue` hanya diizinkan untuk antrean software teknis (`consumer queue`, `signal queue`, `task queue`) atau ketika secara spesifik membahas proyeksi semantik sekunder yang ter-gated di bawah `OI-AREA-001`.
8. **Cross-Repository Link Path Depth Invariant**: Saat membuat atau memperbarui pranala Markdown relatif dari subdirektori `2026-tugas-akhir` (seperti `reference/`, `proposal/`, `.agents/`) yang merujuk ke repositori sibling di `../kra-traceability-workspace/`, perhitungkan kedalaman path secara tepat terhadap direktori berkas pemanggil (contoh: berkas di dalam `reference/` wajib menggunakan `../../kra-traceability-workspace/...`, sedangkan berkas di root menggunakan `../kra-traceability-workspace/...`). Dilarang mengasumsikan seluruh pranala relatif dihitung dari root direktori kerja.
9. **Hardware Datasheet Environmental Contextualization Invariant**: Saat mengutip opsi atau kapabilitas braket/pemasangan perangkat keras dari datasheet pabrikan (seperti opsi *wall mount* pada antena Ant-RC05), wajib menyertakan keterangan implementasi fisis riil di Area Pre-Machining PT XYZ (pemasangan pada tiang kolom baja perimeter / patok pembatas) guna menegakkan **Guardrail #25** (*open bay layout without enclosing walls*).
10. **Punctuation & Em-Dash Anchor Compatibility Invariant**: When creating Markdown headings that contain em-dashes (`—`), en-dashes (`–`), or punctuation, standard Markdown slugifiers differ in whether dashes collapse into single `-` or `--`. Always declare explicit anchor tags (e.g., `<a id="topic-slug"></a>` and `<a id="topic--slug"></a>`) directly above the heading to guarantee 100% cross-platform link resolution across all linters, IDEs, and GitHub renderers.
11. **Atomic DDD Conflict Reconciliation Invariant**: When an authoritative DDD conflict is reconciled, all downstream documentation tiers must be synchronized atomically: (1) Domain-Driven Design semantic matrices and gate specifications, (2) Master Use Case Catalog and individual use case files (unblocking `CONFLICT_BLOCKED` to `CONFIRMED`), and (3) System Design technical modules, backend/frontend contracts, E2E testing specifications, and all affected RTM rows. No stale conflict references, skipped-test markers, or obsolete status tags may remain.

## Child DOX Index

- `guide/AGENTS.md` — owns official TA guidance, Markdown transcriptions, and report templates under `guide/`
- `reference/AGENTS.md` — owns project research, evidence sources, provenance, and citation records under `reference/` (excluding quarantined `temp/`, `itk-students/`, and `other-students/`)
- Root-owned files include repository configuration, root-level project documentation, and root-level archival or operational artifacts
