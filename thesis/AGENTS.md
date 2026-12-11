# Thesis DOX

## Purpose

- Govern the drafting, synchronization, compilation, and verification of the undergraduate thesis (Tugas Akhir) manuscript—covering both the Seminar Proposal (Bab I–III) and the Final TA Report (Bab I–V, Lampiran, Riwayat Penulis)—along with its visual assets, presentations, submission snapshots, explainer media, and correspondence under `thesis/`.

## Ownership

- Own the modular front matter, navigation indices, 20 parent subchapter Markdown files, 28 standalone flat sub-subchapter Markdown files (`X.Y.Z_*.md`), bibliography, and upcoming Final TA Report chapters (Bab IV–V, Lampiran, Riwayat Penulis) inside `thesis/manuscript/`:
  - Front Matter & Navigation Indices: [`PERNYATAAN_ORISINALITAS.md`](manuscript/PERNYATAAN_ORISINALITAS.md), [`PERNYATAAN_PUBLIKASI.md`](manuscript/PERNYATAAN_PUBLIKASI.md), [`LEMBAR_PENGESAHAN.md`](manuscript/LEMBAR_PENGESAHAN.md), [`LEMBAR_PERSETUJUAN.md`](manuscript/LEMBAR_PERSETUJUAN.md), [`KATA_PENGANTAR.md`](manuscript/KATA_PENGANTAR.md), [`ABSTRAK.md`](manuscript/ABSTRAK.md), [`ABSTRACT.md`](manuscript/ABSTRACT.md), [`DAFTAR_ISI.md`](manuscript/DAFTAR_ISI.md), [`DAFTAR_GAMBAR.md`](manuscript/DAFTAR_GAMBAR.md), [`DAFTAR_TABEL.md`](manuscript/DAFTAR_TABEL.md), [`DAFTAR_NOTASI.md`](manuscript/DAFTAR_NOTASI.md), [`BAB_1.md`](manuscript/BAB_1.md), [`BAB_2.md`](manuscript/BAB_2.md), [`BAB_3.md`](manuscript/BAB_3.md)
  - Bab I Pendahuluan (8 subchapters + 2 sub-subchapters): [`1.1_Latar_Belakang.md`](manuscript/1.1_Latar_Belakang.md), [`1.2_Rumusan_Masalah.md`](manuscript/1.2_Rumusan_Masalah.md), [`1.3_Tujuan.md`](manuscript/1.3_Tujuan.md), [`1.4_Batasan_Proyek.md`](manuscript/1.4_Batasan_Proyek.md), [`1.5_Urgensi.md`](manuscript/1.5_Urgensi.md), [`1.6_Relevansi_dengan_Industri_atau_Akademik.md`](manuscript/1.6_Relevansi_dengan_Industri_atau_Akademik.md) (`1.6.1`–`1.6.2`), [`1.7_Kerangka_Penelitian.md`](manuscript/1.7_Kerangka_Penelitian.md), [`1.8_Mitra.md`](manuscript/1.8_Mitra.md)
  - Bab II Tinjauan Pustaka (6 subchapters + 15 sub-subchapters): [`2.1_Penelitian_Terdahulu.md`](manuscript/2.1_Penelitian_Terdahulu.md), [`2.2_Teknologi_UHF_RFID.md`](manuscript/2.2_Teknologi_UHF_RFID.md) (`2.2.1`–`2.2.4`), [`2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md`](manuscript/2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md) (`2.3.1`), [`2.4_Objek_dan_Lingkungan_Lokalisasi.md`](manuscript/2.4_Objek_dan_Lingkungan_Lokalisasi.md) (`2.4.1`–`2.4.2`), [`2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md`](manuscript/2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md) (`2.5.1`–`2.5.5`), [`2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`](manuscript/2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md) (`2.6.1`–`2.6.3`)
  - Bab III Metodologi Penelitian (6 subchapters + 11 sub-subchapters): [`3.1_Garis_Besar_Proyek.md`](manuscript/3.1_Garis_Besar_Proyek.md), [`3.2_Diagram_Alir_atau_Flowchart.md`](manuscript/3.2_Diagram_Alir_atau_Flowchart.md), [`3.3_Prosedur.md`](manuscript/3.3_Prosedur.md) (`3.3.1`–`3.3.3`), [`3.4_Desain.md`](manuscript/3.4_Desain.md) (`3.4.1`–`3.4.5`), [`3.5_Sumber_Daya.md`](manuscript/3.5_Sumber_Daya.md) (`3.5.1`–`3.5.3`), [`3.6_Rencana_Jadwal.md`](manuscript/3.6_Rencana_Jadwal.md)
  - Bibliography: [`DAFTAR_PUSTAKA.md`](manuscript/DAFTAR_PUSTAKA.md)
- Own supporting subdirectories under `thesis/`:
  - `thesis/assets/` — active manuscript figures (`assets/images/`), lossless legacy/draft archive (`assets/images/archive/`), and editable `.drawio` diagram sources (`assets/diagrams/`).
  - `thesis/presentations/` — defense & seminar slide decks (`presentations/seminar-proposal/`, `presentations/supplementary/`, `presentations/sidang-akhir/`).
  - `thesis/submissions/` — dated compiled PDF/Turnitin submission snapshots (`submissions/proposal/`, `submissions/final-report/`).
  - `thesis/media/` — explainer videos (`.mp4`).
  - `thesis/black-box-testing/` — functional black-box test suite, execution logs (`FR-01`–`FR-07`), UI verification screenshots, and Markdown report covering Rumusan Masalah 1 against the live stack (`http://localhost:8000` & `http://localhost:8001`).
  - `thesis/correspondence/` — advisor/examiner correspondence ([`DRAFT_EMAIL_PAK_AAN.md`](correspondence/DRAFT_EMAIL_PAK_AAN.md), [`DRAFT_EMAIL_PAK_BIMA.md`](correspondence/DRAFT_EMAIL_PAK_BIMA.md)).

## Local Contracts

1. **Governing Authority & Rule Loading**:
   - Read and apply [root authority](../AGENTS.md#core-contract), [Git governance](../AGENTS.md#git-governance), [`guide/AGENTS.md`](../guide/AGENTS.md), and the three modular manuscript rule files before editing any file in `thesis/manuscript/`:
     - [`../.agents/rules/manuscript-prose-and-terminology.md`](../.agents/rules/manuscript-prose-and-terminology.md)
     - [`../.agents/rules/manuscript-math-and-citations.md`](../.agents/rules/manuscript-math-and-citations.md)
     - [`../.agents/rules/manuscript-visuals-and-tables.md`](../.agents/rules/manuscript-visuals-and-tables.md)
     - [`../.agents/rules/thesis-field-evidence-scope.md`](../.agents/rules/thesis-field-evidence-scope.md)
   - Use [`../.agents/skills/manuscript-drafting-ops/SKILL.md`](../.agents/skills/manuscript-drafting-ops/SKILL.md) for drafting, compilation, and verification workflows.
   - **Exclusive Empirical Field Source (`field-documentation/thesis/` Only)**: All empirical field data, calibration constants, 1D/2D calculations, statistical metrics, CSV results, charts, UI screenshots, and findings consumed from `field-documentation/` for any deliverable under `thesis/` must originate exclusively from [`../field-documentation/thesis/AGENTS.md`](../field-documentation/thesis/AGENTS.md); never pull empirical data or results directly from `campaigns/`, `optimization-experiments/`, `briefings/`, `field-instructor-report/`, or `office-experiments/`.

2. **Modular Subchapter & Sub-Subchapter Architecture (`thesis/manuscript/`) & Index Synchronization**:
   - Maintain all 20 parent subchapter files across Bab I (`1.1`–`1.8`), Bab II (`2.1`–`2.6`), and Bab III (`3.1`–`3.6`) together with 28 standalone flat sub-subchapter files (`1.6.1`–`1.6.2`, `2.2.1`–`2.2.4`, `2.3.1`, `2.4.1`–`2.4.2`, `2.5.1`–`2.5.5`, `2.6.1`–`2.6.3`, `3.3.1`–`3.3.3`, `3.4.1`–`3.4.5`, `3.5.1`–`3.5.3`)—as well as future Bab IV, Bab V, Lampiran, and Riwayat Penulis files—flat inside `thesis/manuscript/` so same-folder cross-links and uniform `../assets/images/...` figure paths remain intact.
   - The 9 parent subchapter files with split children retain strictly pure introductory prose (`## X.Y.` + overview paragraph); nested navigation links reside in `BAB_1.md`–`BAB_3.md` and direct links reside in `DAFTAR_ISI.md`.
   - Whenever equations, figures, tables, or section headings change in any subchapter or sub-subchapter, synchronize `ABSTRAK.md`, `ABSTRACT.md`, `BAB_1.md`–`BAB_3.md`, `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, `DAFTAR_NOTASI.md`, and `DAFTAR_PUSTAKA.md`.

3. **Front Matter Contracts (`PERNYATAAN_ORISINALITAS.md`, `PERNYATAAN_PUBLIKASI.md`, `LEMBAR_PENGESAHAN.md`, `LEMBAR_PERSETUJUAN.md`, `ABSTRAK.md`, `ABSTRACT.md`)**:
   - Title: `"Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT Komatsu Remanufacturing Asia"`.
   - Author: `Rizky Irswanda Ramadhana`, NIM `11231089`, Study Program `Informatika` (`S-1 Informatika`), Department `Jurusan Teknik Elektro, Informatika, dan Bisnis`, Faculty `Fakultas Sains dan Teknologi Informasi`, `Institut Teknologi Kalimantan`.
   - Approval place/date: `Balikpapan, 15 September 2026`.
   - Advisors: Primary Advisor `Boby Mugi Pratama, S.Si., M.Han.` (`[REDACTED-NIP]`); Secondary Advisor `Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.` (`[REDACTED-NIP]`).
   - Examiners (`LEMBAR_PENGESAHAN.md`): Penguji I `Aninditya Anggari Nuryono, S.T., M.Eng.`; Penguji II `Bima Prihasto, S.Si., M.Si., Ph.D.`.
   - Keywords: `UHF RFID, RSSI, lokalisasi part, trilaterasi, Log-Distance Path Loss` (Indonesian) and `UHF RFID, RSSI, part localization, trilateration, Log-Distance Path Loss` (English).

4. **Bab I Contracts (`1.1_Latar_Belakang.md` – `1.8_Mitra.md`)**:
   - `1.1_Latar_Belakang.md` — industrial remanufacturing context at PT Komatsu Remanufacturing Asia, *Pre-Machining* open workshop bay challenges ($13{,}00\text{ m} \times 7{,}00\text{ m}$, metallic reflections/NLOS, *part-associated tag carrier* attachment), literature synthesis motivating *Truncated Mean Filtering* + LDPL + LLS trilateration using 3 directional Ant-RC05 antennas connected to Chainway URA4.
   - `1.2_Rumusan_Masalah.md` & `1.3_Tujuan.md` — 1:1 aligned problem statements and objectives covering system design/construction, *Truncated Mean Filtering* + LDPL + LLS trilateration implementation, and empirical accuracy and repeatability evaluation.
   - `1.4_Batasan_Proyek.md` — explicit scope boundaries: $13{,}00\text{ m} \times 7{,}00\text{ m}$ Pre-Machining Area only; 3 Ant-RC05 antennas on portable tripods inset $\ge 0{,}50\text{ m}$ inside the northwestern border ($L = 3{,}00\text{ m}$, $z_{\text{ant}} = 1{,}45\text{ m}$, $30^\circ$ downtilt, $5{,}00\text{ m}$ Ports 1/3 & $3{,}00\text{ m}$ Port 2 coaxial cables) with Chainway URA4 running Android 13; no passive reference tags; no Machine Learning in thesis scope; localization based purely on RFID RSSI observations without part business metadata; stationary/quasistatic part evaluation only (no periodic movement test or continuous trajectory reconstruction); unavailable company operational statistics stated as `tidak disajikan dalam penelitian ini`; Machining Building and Main Gate checkpoint (`Electron HW-VX6346KL-V1`) bounded as external context outside thesis scope.
   - `1.5_Urgensi.md`, `1.6_Relevansi_dengan_Industri_atau_Akademik.md`, `1.7_Kerangka_Penelitian.md`, `1.8_Mitra.md` — project urgency, industrial/academic relevance, research framework, and partner profile (PT Komatsu Remanufacturing Asia).

5. **Bab II Contracts (`2.1_Penelitian_Terdahulu.md` – `2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`)**:
   - `2.1_Penelitian_Terdahulu.md` — synthesis of the 11 Gold Open Access primary references (`Tabel 2.1`).
   - `2.2_Teknologi_UHF_RFID.md` — UHF RFID backscatter physics, EPCglobal Gen2 DFSA Q-algorithm anti-collision & Sessions S1/S2/S3, Chainway URA4 fixed reader, Ant-RC05 5 dBi RHCP antenna, and *on-metal* tags (`Gambar 2.1`–`Gambar 2.4`).
   - `2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md` — four-layer IoT architecture and distributed HTTP REST spatial inference integration (`Gambar 2.5`).
   - `2.4_Objek_dan_Lingkungan_Lokalisasi.md` — physical characteristics of the PT Komatsu Remanufacturing Asia Pre-Machining Area ($13{,}00\text{ m} \times 7{,}00\text{ m}$) and the *part-associated tag carrier* (`Gambar 2.6`–`Gambar 2.7`).
   - `2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md` — mathematical formulations `(2.1)`–`(2.6)` covering sliding-window *Truncated Mean Filtering* ($\Delta t = 2\text{--}3\text{ s}$, $\alpha = 0{,}20$, Tong et al., 2018; Iannizzotto et al., 2022), 3D slant-distance LDPL propagation ($d_{3\text{D}}$) and Pythagorean 2D horizontal projection $\hat{d}_{xy,i}$ with non-negative domain clamping (Pereira, 2025; Kommey dkk., 2023; Tran dan Ryoo, 2025), linearized LLS matrix trilateration $\mathbf{A}_{2,2}\mathbf{X} = \mathbf{B}_{2,1}$ (Jo dan Kim, 2018), and nonlinear geometric residual check $\sqrt{f(x,y)} \le \epsilon_{\max} = 2{,}26\text{ m}$ ($\sigma_d \sqrt{\chi^2_{0,999,\,1}}$ at $\text{df}=1, \alpha=0{,}001$; Stefanoni et al., 2025; Olawoye dan Gross, 2026; Wang dkk., 2019; Jing dkk., 2019) (`Gambar 2.6`–`2.8`).
   - `2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md` — Euclidean error $e_k$, MAE, RMSE, and repeatability precision $s_x, s_y, s_{xy}$ formulations `(2.9)`–`(2.10)`.

6. **Bab III Contracts (`3.1_Garis_Besar_Proyek.md` – `3.6_Rencana_Jadwal.md`)**:
   - `3.1_Garis_Besar_Proyek.md` — project overview and end-to-end localization workflow.
   - `3.2_Diagram_Alir_atau_Flowchart.md` — research execution flowchart (`Gambar 3.1`) and system operational workflow.
   - `3.3_Prosedur.md` — functional requirements (`FR-01`–`FR-07`) and 1:1 aligned core localization black-box testing scenarios, empirical 3D-slant OLS LDPL calibration (`1,00–3,50 m`, `6–11` points `F1.00–F3.50`) of $\text{RSSI}_{0,i}$ and $n_i$, spatial inference implementation, and 2D evaluation scenarios (static accuracy on safe-zone `9`-point `3×3` grid `U01–U09` stratified into inside/boundary/outside convex hull zones per Nguyen *et al.* (2019) to evaluate GDOP and off-boresight attenuation vs. unfiltered raw-RSSI LLS baseline, repeatability precision, and fallback transition to `TERTAHAN`).
   - `3.4_Desain.md` — distributed system architecture (`Gambar 3.2`), Pre-Machining $13{,}00\text{ m} \times 7{,}00\text{ m}$ physical layout & Setup v2 tripod antenna triangle $L = 3{,}00\text{ m}$ ($z_{\text{ant}} = 1{,}45\text{ m}$, $30^\circ$ downtilt) with `U01–U09` grid (`Gambar 3.3`), database ERD & schema (`Gambar 3.4`), web UI mockups (`Gambar 3.5`–`3.6`), and JSON API payload contracts.
   - `3.5_Sumber_Daya.md` — software stack (`Tabel 3.4`) and hardware Bill of Materials (`Tabel 3.3`: 1 Chainway URA4, 3 Ant-RC05 antennas, 3 portable tripods, 2 $\times$ $5{,}00\text{ m}$ & 1 $\times$ $3{,}00\text{ m}$ coaxial cables, and 10 on-metal UHF RFID tags on *part-associated tag carriers*; strictly excludes Zebra TC21 + R6 handhelds, passive reference tags, and Main Gate `Electron HW-VX6346KL-V1`).
   - `3.6_Rencana_Jadwal.md` — research schedule (`Tabel 3.5`).

## Work Guidance

- Edit the modular subchapter and sub-subchapter files inside `thesis/manuscript/` (`1.1_...` through `3.6_...`, including `X.Y.Z_*.md`, plus future Bab IV–V and Lampiran files) directly and keep all index files (`BAB_1.md`–`BAB_3.md`, `DAFTAR_*.md`) synchronized.
- Keep advisor/examiner email drafts in `thesis/correspondence/` aligned with the current manuscript structure and partner nomenclature (`PT Komatsu Remanufacturing Asia`).
- Store active embedded figures in `thesis/assets/images/`, editable `.drawio` diagrams in `thesis/assets/diagrams/`, and legacy/unreferenced image drafts in `thesis/assets/images/archive/`.

## Verification

- Execute the automated manuscript integrity verifier from the repository root:
  ```bash
  python3 .agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py
  ```
- Confirm 0 errors across control characters, prohibited terms (including Bab II strict rules across both `2.X_*.md` and `2.X.Y_*.md`), `20 + 28` modular structure, 1:1 bidirectional citation parity with `DAFTAR_PUSTAKA.md`, single-source citation invariant, Mermaid syntax, sequential `Gambar 2.1`–`2.8` numbering, zero narrative semicolons, `< 24,000` byte DOX/rule/skill limits, relative Markdown/image links, and `git diff --check`.

## Deferred Post-Field Synchronization Backlog (After 1–3 Dec 2026)

By explicit author decision (`28 Nov` / `8 Dec 2026`), new `reference/citation/` literature additions, dual free-space baseline framing, and KEPMEN KOMINFO No. 260/2024 notes remain deferred until explicitly instructed (removals of the cancelled 20/50/100 multi-tag density stress test and periodic movement test plus synchronization of the safe-zone `9`-point `3×3` grid `U01–U09` and Setup v2 geometry/3D-LDPL were completed `8 Dec 2026`, while core `FR-01..FR-07` functional black-box verification was moved to `thesis/black-box-testing/`). Empirical Setup v2 archives for `Stage 1` (`2–3 Dec 2026`), `Stage 2 Day 1` (`4 Dec 2026`: `A1`/`A2` `VALID_LOCKED`, `z_tag ≈ 0.20 m`), and `Stage 2 Day 2` (`7 Dec 2026`: `A3` 4-pt pass vs. 6-pt metallic rebound, `A2` 2-pt check, full `9`-point `U01–U09` offline multi-model evaluation on replacement `z_tag ≈ 0.25 m` steel *part*, `50`-ch `frequency_mhz`, and verified PostgreSQL backup `backup_traceability_20261207_075610_manual.dump`; `.jpg` photo transfer remains pending; periodic movement test cancelled `8 Dec 2026`) are persisted under `../field-documentation/campaigns/02-revised-v2/` (following advisor directives recorded on `26–27 Nov 2026` in [`../kra-traceability-workspace/information/2026-11-26-17-45-00-pre-machining-supervision-notes-boby-and-adi.md`](../../kra-traceability-workspace/information/2026-11-26-17-45-00-pre-machining-supervision-notes-boby-and-adi.md)), while all TA-consumed empirical field findings reside exclusively in `../field-documentation/thesis/`. When instructed to synchronize the remaining thesis manuscript item, execute in a single pass across all affected files:

1. **Integrate Post-2018 Gold Open Access Literature, Dual Baseline Framing, & Re-Verify**:
   - Remove off-domain candidates (`Sun et al., 2026` `10.3390/s26010106`) and disambiguate `Motroni et al., 2021` to the verified *IEEE Access* UHF RFID localization survey (`10.1109/ACCESS.2021.3052316`); add verified Gold OA sources (`El-Absi et al., 2020/2023`; `Karttunen et al., 2021`; `Byondi & Chung, 2019`; `Althobaiti et al., 2020`; `Bartoszek et al., 2026` — strictly excluding pre-2018 sources such as Wang et al., 2016/2017), document the two-way backscatter free-space baseline ($\gamma = 4{,}0$) alongside $n = 2{,}0$ and the KEPMEN KOMINFO No. 260/2024 pre-production limitation (`freq_mode = 8`), create kebab-case folders under `reference/citation/`, update `DAFTAR_PUSTAKA.md`, align `thesis/correspondence/` if needed, and re-run `verify_manuscript.py`.

## Child DOX Index

- [`thesis/black-box-testing/AGENTS.md`](black-box-testing/AGENTS.md) — functional black-box test verification (`FR-01`–`FR-07`) for Rumusan Masalah 1 against the live system (`http://localhost:8000` & `http://localhost:8001`).
- Subdirectories `thesis/manuscript/`, `thesis/assets/`, `thesis/presentations/`, `thesis/submissions/`, `thesis/media/`, and `thesis/correspondence/` are governed directly by this contract.
