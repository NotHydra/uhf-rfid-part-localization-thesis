# Proposal DOX

## Purpose

- Govern the drafting, synchronization, compilation, and verification of the undergraduate thesis (Tugas Akhir) Proposal manuscript under `proposal/`.

## Ownership

- Own the modular front matter, navigation indices, 20 subchapter Markdown files, and bibliography in `proposal/`:
  - Front Matter & Navigation Indices: [`PERNYATAAN_ORISINALITAS.md`](PERNYATAAN_ORISINALITAS.md), [`PERNYATAAN_PUBLIKASI.md`](PERNYATAAN_PUBLIKASI.md), [`LEMBAR_PENGESAHAN.md`](LEMBAR_PENGESAHAN.md), [`LEMBAR_PERSETUJUAN.md`](LEMBAR_PERSETUJUAN.md), [`KATA_PENGANTAR.md`](KATA_PENGANTAR.md), [`ABSTRAK.md`](ABSTRAK.md), [`ABSTRACT.md`](ABSTRACT.md), [`DAFTAR_ISI.md`](DAFTAR_ISI.md), [`DAFTAR_GAMBAR.md`](DAFTAR_GAMBAR.md), [`DAFTAR_TABEL.md`](DAFTAR_TABEL.md), [`DAFTAR_NOTASI.md`](DAFTAR_NOTASI.md), [`BAB_1.md`](BAB_1.md), [`BAB_2.md`](BAB_2.md), [`BAB_3.md`](BAB_3.md)
  - Bab I Pendahuluan (8 subchapters): [`1.1_Latar_Belakang.md`](1.1_Latar_Belakang.md), [`1.2_Rumusan_Masalah.md`](1.2_Rumusan_Masalah.md), [`1.3_Tujuan.md`](1.3_Tujuan.md), [`1.4_Batasan_Proyek.md`](1.4_Batasan_Proyek.md), [`1.5_Urgensi.md`](1.5_Urgensi.md), [`1.6_Relevansi_dengan_Industri_atau_Akademik.md`](1.6_Relevansi_dengan_Industri_atau_Akademik.md), [`1.7_Kerangka_Penelitian.md`](1.7_Kerangka_Penelitian.md), [`1.8_Mitra.md`](1.8_Mitra.md)
  - Bab II Tinjauan Pustaka (6 subchapters): [`2.1_Penelitian_Terdahulu.md`](2.1_Penelitian_Terdahulu.md), [`2.2_Teknologi_UHF_RFID.md`](2.2_Teknologi_UHF_RFID.md), [`2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md`](2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md), [`2.4_Objek_dan_Lingkungan_Lokalisasi.md`](2.4_Objek_dan_Lingkungan_Lokalisasi.md), [`2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md`](2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md), [`2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`](2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md)
  - Bab III Metodologi Penelitian (6 subchapters): [`3.1_Garis_Besar_Proyek.md`](3.1_Garis_Besar_Proyek.md), [`3.2_Diagram_Alir_atau_Flowchart.md`](3.2_Diagram_Alir_atau_Flowchart.md), [`3.3_Prosedur.md`](3.3_Prosedur.md), [`3.4_Desain.md`](3.4_Desain.md), [`3.5_Sumber_Daya.md`](3.5_Sumber_Daya.md), [`3.6_Rencana_Jadwal.md`](3.6_Rencana_Jadwal.md)
  - Bibliography: [`DAFTAR_PUSTAKA.md`](DAFTAR_PUSTAKA.md)
- Own visual and archival subdirectories: `proposal/images/`, `proposal/diagrams/`, `proposal/ppt/`, `proposal/explanation/`, `proposal/submit/`, and advisor/examiner correspondence in `proposal/correspondence/` ([`DRAFT_EMAIL_PAK_AAN.md`](correspondence/DRAFT_EMAIL_PAK_AAN.md), [`DRAFT_EMAIL_PAK_BIMA.md`](correspondence/DRAFT_EMAIL_PAK_BIMA.md)).

## Local Contracts

1. **Governing Authority & Rule Loading**:
   - Read and apply [root authority](../AGENTS.md#core-contract), [Git governance](../AGENTS.md#git-governance), [`guide/AGENTS.md`](../guide/AGENTS.md), and the three modular manuscript rule files before editing any file in `proposal/`:
     - [`../.agents/rules/manuscript-prose-and-terminology.md`](../.agents/rules/manuscript-prose-and-terminology.md)
     - [`../.agents/rules/manuscript-math-and-citations.md`](../.agents/rules/manuscript-math-and-citations.md)
     - [`../.agents/rules/manuscript-visuals-and-tables.md`](../.agents/rules/manuscript-visuals-and-tables.md)
   - Use [`../.agents/skills/proposal-drafting-ops/SKILL.md`](../.agents/skills/proposal-drafting-ops/SKILL.md) for drafting, compilation, and verification workflows.

2. **20-Subchapter Modular Architecture & Index Synchronization**:
   - Maintain the exact 20 modular subchapter files across Bab I (`1.1`–`1.8`), Bab II (`2.1`–`2.6`), and Bab III (`3.1`–`3.6`) along with chapter index files (`BAB_1.md`, `BAB_2.md`, `BAB_3.md`) and front-matter indices (`DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, `DAFTAR_NOTASI.md`).
   - Whenever equations, figures, tables, or section headings change in any subchapter, synchronize `ABSTRAK.md`, `ABSTRACT.md`, `DAFTAR_ISI.md`, `DAFTAR_GAMBAR.md`, `DAFTAR_TABEL.md`, `DAFTAR_NOTASI.md`, and `DAFTAR_PUSTAKA.md`.

3. **Front Matter Contracts (`PERNYATAAN_ORISINALITAS.md`, `PERNYATAAN_PUBLIKASI.md`, `LEMBAR_PENGESAHAN.md`, `LEMBAR_PERSETUJUAN.md`, `ABSTRAK.md`, `ABSTRACT.md`)**:
   - Title: `"Rancang Bangun Sistem Lokalisasi Part Alat Berat Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT Komatsu Remanufacturing Asia"`.
   - Author: `Rizky Irswanda Ramadhana`, NIM `11231089`, Study Program `Informatika` (`S-1 Informatika`), Department `Jurusan Teknik Elektro, Informatika, dan Bisnis`, Faculty `Fakultas Sains dan Teknologi Informasi`, `Institut Teknologi Kalimantan`.
   - Approval place/date: `Balikpapan, 15 September 2026`.
   - Advisors: Primary Advisor `Boby Mugi Pratama, S.Si., M.Han.` (`[REDACTED-NIP]`); Secondary Advisor `Adi Mahmud Jaya Marindra, S.T., M.Eng., Ph.D.` (`[REDACTED-NIP]`).
   - Examiners (`LEMBAR_PENGESAHAN.md`): Penguji I `Aninditya Anggari Nuryono, S.T., M.Eng.`; Penguji II `Bima Prihasto, S.Si., M.Si., Ph.D.`.
   - Keywords: `UHF RFID, RSSI, lokalisasi part, trilaterasi, Log-Distance Path Loss` (Indonesian) and `UHF RFID, RSSI, part localization, trilateration, Log-Distance Path Loss` (English).

4. **Bab I Contracts (`1.1_Latar_Belakang.md` – `1.8_Mitra.md`)**:
   - `1.1_Latar_Belakang.md` — industrial remanufacturing context at PT Komatsu Remanufacturing Asia, *Pre-Machining* open workshop bay challenges ($13{,}00\text{ m} \times 7{,}00\text{ m}$, metallic reflections/NLOS, dense $1 \times 1\text{ m}$ pallets up to 100 active tags, *part-associated tag carrier* attachment), literature synthesis motivating *Truncated Mean Filtering* + LDPL + LLS trilateration using 3 directional Ant-RC05 antennas connected to Chainway URA4.
   - `1.2_Rumusan_Masalah.md` & `1.3_Tujuan.md` — 1:1 aligned problem statements and objectives covering system design/construction, *Truncated Mean Filtering* + LDPL + LLS trilateration implementation, and empirical accuracy/repeatability/density evaluation.
   - `1.4_Batasan_Proyek.md` — explicit scope boundaries: $13{,}00\text{ m} \times 7{,}00\text{ m}$ Pre-Machining Area only; 3 Ant-RC05 antennas on northwestern structural columns ($L = 3{,}40\text{ m}$, $5\text{ m}$ coaxial cables) with Chainway URA4 running Android 13; no passive reference tags; no Machine Learning in thesis scope; localization based purely on RFID RSSI observations without part business metadata; periodic moving estimation rather than continuous trajectory reconstruction; unavailable company operational statistics stated as `tidak disajikan dalam penelitian ini`; Machining Building and Main Gate checkpoint (`Electron HW-VX6346KL-V1`) bounded as external context outside thesis scope.
   - `1.5_Urgensi.md`, `1.6_Relevansi_dengan_Industri_atau_Akademik.md`, `1.7_Kerangka_Penelitian.md`, `1.8_Mitra.md` — project urgency, industrial/academic relevance, research framework, and partner profile (PT Komatsu Remanufacturing Asia).

5. **Bab II Contracts (`2.1_Penelitian_Terdahulu.md` – `2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`)**:
   - `2.1_Penelitian_Terdahulu.md` — synthesis of the 11 Gold Open Access primary references (`Tabel 2.1`).
   - `2.2_Teknologi_UHF_RFID.md` — UHF RFID backscatter physics, EPCglobal Gen2 DFSA Q-algorithm anti-collision & Sessions S1/S2/S3, Chainway URA4 fixed reader, Ant-RC05 5 dBi RHCP antenna, and *on-metal* tags (`Gambar 2.1`–`Gambar 2.4`).
   - `2.3_Internet_of_Things_dan_Integrasi_Sistem_Lokalisasi.md` — four-layer IoT architecture and distributed HTTP REST spatial inference integration (`Gambar 2.5`).
   - `2.4_Objek_dan_Lingkungan_Lokalisasi.md` — physical characteristics of the PT Komatsu Remanufacturing Asia Pre-Machining Area ($13{,}00\text{ m} \times 7{,}00\text{ m}$) and the *part-associated tag carrier* (`Gambar 2.6`–`Gambar 2.7`).
   - `2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md` — mathematical formulations `(2.1)`–`(2.8)` covering sliding-window *Truncated Mean Filtering* ($\Delta t = 2\text{--}3\text{ s}$, $\alpha = 0{,}20$, Tong et al., 2018; Iannizzotto et al., 2022), LDPL propagation and distance inversion (Pereira, 2025; Schyga et al., 2022; Dahiya et al., 2026), linearized LLS matrix trilateration $\mathbf{A}\mathbf{p} = \mathbf{b}$ (Jo dan Kim, 2018), and nonlinear geometric residual check $\sqrt{f(\hat{x},\hat{y})} \le \epsilon_{\max} = 2{,}5\text{ m}$ (Stefanoni et al., 2025) (`Gambar 2.8`).
   - `2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md` — Euclidean error $e_k$, MAE, RMSE, and repeatability precision $s_x, s_y, s_{xy}$ formulations `(2.9)`–`(2.10)`.

6. **Bab III Contracts (`3.1_Garis_Besar_Proyek.md` – `3.6_Rencana_Jadwal.md`)**:
   - `3.1_Garis_Besar_Proyek.md` — project overview and end-to-end localization workflow.
   - `3.2_Diagram_Alir_atau_Flowchart.md` — research execution flowchart (`Gambar 3.1`) and system operational workflow.
   - `3.3_Prosedur.md` — empirical OLS LDPL calibration of $\text{RSSI}_{0,i}$ and $n_i$, spatial inference implementation, and testing scenarios (static accuracy vs. unfiltered raw-RSSI LLS baseline, repeatability precision, periodic movement, fallback transition to `TERTAHAN`, and multi-tag density stress testing at 20, 50, and 100 active tags on $1 \times 1\text{ m}$ pallets).
   - `3.4_Desain.md` — distributed system architecture (`Gambar 3.2`), Pre-Machining $13{,}00\text{ m} \times 7{,}00\text{ m}$ physical layout & northwestern structural column antenna triangle $L = 3{,}40\text{ m}$ (`Gambar 3.3`), database ERD & schema (`Gambar 3.4`–`3.5`), and JSON API payload contracts.
   - `3.5_Sumber_Daya.md` — software stack (`Tabel 3.2`) and hardware Bill of Materials (`Tabel 3.3`: 1 Chainway URA4, 3 Ant-RC05 antennas, 3 $\times$ $5\text{ m}$ coaxial cables, Zebra TC21 + Chainway R6 sled, and on-metal UHF RFID tags on *part-associated tag carriers*; strictly excludes passive reference tags and Main Gate `Electron HW-VX6346KL-V1`).
   - `3.6_Rencana_Jadwal.md` — research schedule (`Tabel 3.1`).

## Work Guidance

- Edit the modular subchapter files (`1.1_...` through `3.6_...`) directly and keep all index files (`BAB_1.md`–`BAB_3.md`, `DAFTAR_*.md`) synchronized.
- Keep advisor/examiner email drafts in `proposal/correspondence/` aligned with the current manuscript structure and partner nomenclature (`PT Komatsu Remanufacturing Asia`).

## Verification

- Execute the automated proposal integrity verifier from the repository root:
  ```bash
  python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py
  ```
- Confirm 0 errors across control characters, prohibited terms, 20-subchapter structure, 1:1 bidirectional citation parity with `DAFTAR_PUSTAKA.md`, single-source citation invariant, Mermaid syntax, sequential `Gambar 2.1`–`2.8` numbering, zero narrative semicolons, `< 24,000` byte DOX/rule/skill limits, relative Markdown links, and `git diff --check`.

## Deferred Post-Field Synchronization Backlog (After 1–3 Dec 2026)

By explicit author decision (`28 Nov` / `8 Dec 2026`), all `proposal/` Bab I–III manuscript edits and new `reference/citation/` entries remain deferred until explicitly instructed. Empirical Setup v2 archives for `Stage 1` (`2–3 Dec 2026`), `Stage 2 Day 1` (`4 Dec 2026`: `A1`/`A2` `VALID_LOCKED`, `z_tag ≈ 0.20 m`), and `Stage 2 Day 2` (`7 Dec 2026`: `A3` 4-pt pass vs. 6-pt metallic rebound, `A2` 2-pt check, full `9`-point `U01–U09` offline multi-model evaluation on replacement `z_tag ≈ 0.25 m` steel *part*, `50`-ch `frequency_mhz`, and verified PostgreSQL backup `backup_traceability_20261207_075610_manual.dump`; periodic movement, `FR-01..FR-11`, and `.jpg` photo transfer remain pending) are now persisted under `../../kra-traceability-workspace/field-documentation/campaigns/02-revised-v2/` (following advisor directives recorded on `26–27 Nov 2026` in [`../kra-traceability-workspace/information/2026-11-26-17-45-00-pre-machining-supervision-notes-boby-and-adi.md`](../../kra-traceability-workspace/information/2026-11-26-17-45-00-pre-machining-supervision-notes-boby-and-adi.md)). When instructed to synchronize the thesis manuscript, execute in a single pass across all affected files:

1. **Remove Cancelled `20, 50, and 100` Multi-Tag Density Stress Test**:
   - Update [`1.1_Latar_Belakang.md`](1.1_Latar_Belakang.md), [`1.2_Rumusan_Masalah.md`](1.2_Rumusan_Masalah.md), [`1.3_Tujuan.md`](1.3_Tujuan.md), [`1.4_Batasan_Proyek.md`](1.4_Batasan_Proyek.md), [`1.7_Kerangka_Penelitian.md`](1.7_Kerangka_Penelitian.md), [`2.2_Teknologi_UHF_RFID.md`](2.2_Teknologi_UHF_RFID.md), [`2.4_Objek_dan_Lingkungan_Lokalisasi.md`](2.4_Objek_dan_Lingkungan_Lokalisasi.md), [`2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`](2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md), [`3.2_Diagram_Alir_atau_Flowchart.md`](3.2_Diagram_Alir_atau_Flowchart.md), [`3.3_Prosedur.md`](3.3_Prosedur.md), [`ABSTRAK.md`](ABSTRAK.md), [`ABSTRACT.md`](ABSTRACT.md), and the root/`proposal/` DOX contracts while retaining `FR-01..FR-11` black-box testing and DFSA Q-algorithm background context.
2. **Replace `15` Full-Bay Test Points with Safe-Zone `9`-Point `3×3` Grid**:
   - Update [`1.2_Rumusan_Masalah.md`](1.2_Rumusan_Masalah.md), [`1.3_Tujuan.md`](1.3_Tujuan.md), [`2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md`](2.6_Pengujian_dan_Evaluasi_Sistem_Lokalisasi.md), [`3.2_Diagram_Alir_atau_Flowchart.md`](3.2_Diagram_Alir_atau_Flowchart.md), [`3.3_Prosedur.md`](3.3_Prosedur.md), and [`3.4_Desain.md`](3.4_Desain.md) (`Gambar 3.3` & layout prose) to document the forklift-safe `3×3` evaluation grid ($x < 8{,}50\text{ m}$) satisfying `b < g/2` (Schyga et al., 2022).
3. **Reconcile Physical Antenna Geometry, Coaxial Cables, 3D Slant LDPL, & Tag Placement After `1–3 Dec 2026`**:
   - Promote empirically validated setup parameters (exact verified $L$ triangle spacing, antenna mounting elevation $z_{\text{ant}}$ and downtilt angle $\theta$, URA4 placement, `3 m` Port 2 vs. `5 m` Port 1/3 coaxial lengths, 3D slant-distance LDPL regression $d_{3\text{D}}$ with horizontal projection $\hat{d}_{xy}$, top-of-part tag orientation tests, and static/periodic hold durations) across [`1.4_Batasan_Proyek.md`](1.4_Batasan_Proyek.md), [`2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md`](2.5_Lokalisasi_Part_Berbasis_UHF_RFID_dan_Trilaterasi_Log_Distance_Path_Loss.md), [`3.1_Garis_Besar_Proyek.md`](3.1_Garis_Besar_Proyek.md), [`3.3_Prosedur.md`](3.3_Prosedur.md), [`3.4_Desain.md`](3.4_Desain.md), [`3.5_Sumber_Daya.md`](3.5_Sumber_Daya.md), and [`DAFTAR_NOTASI.md`](DAFTAR_NOTASI.md), keeping canonical $\epsilon_{\max} = 2{,}5\text{ m}$.
4. **Integrate Post-2018 Gold Open Access Literature, Dual Baseline Framing, & Re-Verify**:
   - Remove off-domain candidates (`Sun et al., 2026` `10.3390/s26010106`) and disambiguate `Motroni et al., 2021` to the verified *IEEE Access* UHF RFID localization survey (`10.1109/ACCESS.2021.3052316`); add verified Gold OA sources (`El-Absi et al., 2020/2023`; `Karttunen et al., 2021`; `Byondi & Chung, 2019`; `Althobaiti et al., 2020`; `Bartoszek et al., 2026` — strictly excluding pre-2018 sources such as Wang et al., 2016/2017), document the two-way backscatter free-space baseline ($\gamma = 4{,}0$) alongside $n = 2{,}0$ and the KEPMEN KOMINFO No. 260/2024 pre-production limitation (`freq_mode = 8`), create kebab-case folders under `reference/citation/`, update `DAFTAR_PUSTAKA.md`, align `proposal/correspondence/` if needed, and re-run `verify_proposal.py`.

## Child DOX Index

- None. `proposal/images/`, `proposal/diagrams/`, `proposal/ppt/`, `proposal/explanation/`, `proposal/submit/`, and `proposal/correspondence/` are governed directly by this contract.
