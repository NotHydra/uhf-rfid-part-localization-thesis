---
description: Mandatory standards for figures, tables, Mermaid diagrams, spatial layout coordinates, and visual asset attribution in the Tugas Akhir manuscript
globs: "thesis/manuscript/**/*.md"
---

# Manuscript Visuals, Diagrams, Tables & Spatial Layout Rules

## 1. Figure & Table Numbering, Captions, and Cross-Reference Discipline

1. **Sequential Chapter-Prefixed Numbering**:
   - Figures use **`Gambar X.Y`** (e.g., `Gambar 2.1` through `Gambar 2.10` in Chapter 2; `Gambar 3.1` through `Gambar 3.7` in Chapter 3; `Gambar 4.1` through `Gambar 4.32` in Chapter 4).
   - Tables use **`Tabel X.Y`** (e.g., `Tabel 2.1` through `Tabel 2.4` in Chapter 2; `Tabel 3.1` through `Tabel 3.5` in Chapter 3; `Tabel 4.1` through `Tabel 4.15` in Chapter 4).
   - **Caption Placement**:
     - **Table captions (`Tabel X.Y ...`)** are placed **above** the table.
     - **Figure captions (`Gambar X.Y ...`)** are placed **below** the figure or Mermaid diagram block.

2. **Mandatory Narrative Introduction Before Every Visual/Table**:
   - Every `Gambar X.Y` and `Tabel X.Y` must be explicitly referenced by number in the preceding narrative paragraph before the visual or table appears (e.g., *" sebagaimana ditunjukkan pada Gambar 2.1..."* or *"...dirangkum pada Tabel 3.1."*).
   - Never drop an unintroduced figure or table into a subchapter, and never use vague relative pointers (*"pada gambar di bawah ini"*, *"tabel berikut"* without its explicit `Gambar X.Y` / `Tabel X.Y` identifier).

3. **Authentic Literature Figures & Field Documentation Provenance**:
   - **No Synthetic Theoretical Mock Diagrams**: In Chapter 2, never fabricate custom Mermaid flowcharts or synthetic mock graphics for theoretical physics/RF concepts (such as Fresnel zones, dipole radiation patterns, or generic OSI layers). Every figure in Chapter 2 (`Gambar 2.1` to `Gambar 2.10`) must be an authentic, properly cited visual extracted from the Gold Open Access literature (`reference/citation/*/`) or an authentic field/datasheet photograph stored in `thesis/assets/images/` with explicit source attribution in the caption.
   - **No False Field-Photo Claims**: Never label an AI-generated or synthetic diagram as a field photograph (*"Dokumentasi lapangan"*). Only genuine field photographs captured at PT Komatsu Remanufacturing Asia (such as `Gambar 2.7` showing the *part-associated tag carrier*) may be credited as field documentation.
   - **No Arbitrary 1-Meter Accuracy Target Indicators**: In alignment with Root Guardrail #12, never render horizontal `1,00 m` target lines or `"Target 1,00 m"` legends on error charts (`Gambar 4.17`–`4.18`), never include `Titik < 1 m` / `< 1 m` count columns in evaluation tables (`Tabel 4.10`, `Tabel 4.13`, `field-documentation/thesis/`), and never frame empirical errors against an unreferenced `1 m` / `sub-meter` cutoff in prose. Report actual MAE, RMSE, per-point error ranges, and repeatability precision directly.

---

## 2. Engineering Diagram Standards (Chapter 3 `.drawio`, Mockups & Mermaid)

System architecture, flowchart, spatial layout, vertical elevation, and database ERD diagrams in Chapter 3 (`Gambar 3.1` to `Gambar 3.5`) are maintained as editable Draw.io sources (`thesis/assets/diagrams/<name>/<name>.drawio`) exported to high-resolution PNGs (`--scale 2 --border 12`) in `thesis/assets/images/`, while `Gambar 3.6` and `Gambar 3.7` store UI mockups. Any fenced `mermaid` code blocks authored in manuscript or documentation files must obey the following syntax and terminology rules:

1. **Supported Mermaid Diagram Types & Syntax Safety**:
   - Use only `flowchart TD` / `flowchart LR` or `sequenceDiagram`. Never use ASCII art, PlantUML, or unsupported Mermaid beta types.
   - Always enclose node labels containing parentheses, brackets, colons, commas, or mathematical symbols in double quotes: `id["Label (Detail)"]`.
   - Avoid HTML tags (`<br/>`, `<b>`, `<i>`, `<sub>`) inside Mermaid labels; use newline escapes or clean concise Indonesian text so `mmdc` (Mermaid CLI) renders cleanly without raw HTML artifacts.

2. **Clean Indonesian Labels & Canonical Identifiers**:
   - All diagram node descriptions and edge labels must use formal Indonesian technical terms alongside canonical uppercase status identifiers (`TERKINI`, `TERTAHAN`, `BELUM_TERAMATI`, `INSUFFICIENT_OBSERVATIONS`, `ANOMALOUS_GEOMETRY`).
   - Never expose raw English database enum literals (`CURRENT`, `STALE`, `UNOBSERVED`) or internal traceability requirement codes (`BR-*`, `DEC-*`, `INV-*`, `UC-*`) inside manuscript diagrams.

---

## 3. Locked Pre-Machining Spatial Layout & Hardware Parameters

All text, equations, tables, and diagrams across Chapters 1, 2, and 3 must maintain 100% numerical consistency with the locked physical configuration of the **PT Komatsu Remanufacturing Asia Pre-Machining Area**:

1. **Coordinate Reference Frame & Open Workshop Bay**:
   - **Active Pre-Machining Floor Bounding Box**: $13{,}00\text{ m} \times 7{,}00\text{ m}$ (total area $91{,}00\text{ m}^2$), with local 2D coordinates $(x,y)$ spanning $x \in [0{,}00\text{ m}, 13{,}00\text{ m}]$ and $y \in [0{,}00\text{ m}, 7{,}00\text{ m}]$.
   - **Open Workshop Bay (*Area Bengkel Terbuka*)**: Bounded by $9\text{ cm}$ inward painted yellow floor lines without enclosing room walls, with open perimeter access for forklift/pallet-mover circulation and overhead clearance beneath an active gantry crane.

2. **Northwestern Tripod Antenna Triangle ($L = 3{,}00\text{ m}$)**:
   - Because the open workshop bay has no room walls, the **3 directional Ant-RC05 antennas** (5 dBi RHCP) are mounted on portable tripods inset $\ge 0{,}50\text{ m}$ inside the western and northern yellow floor lines, forming a right-angled isosceles triangle with baseline spacing **$L = 3{,}00\text{ m}$** (hypotenuse $4{,}24\text{ m}$) yielding an optimal condition number $\kappa(\mathbf{A}) = 1{,}00$:
     - **Antena 1 ($\text{Ant}_1$, Port 1, Barat)**: $(x_1, y_1) = (0{,}70\text{ m}, \, 3{,}30\text{ m})$, elevation $z_{\text{ant}} = 1{,}45\text{ m}$, azimuth $+45^\circ$ (Northeast), downtilt $30^\circ$
     - **Antena 2 ($\text{Ant}_2$, Port 2, Barat Laut / Titik Acuan)**: $(x_2, y_2) = (0{,}70\text{ m}, \, 6{,}30\text{ m})$, elevation $z_{\text{ant}} = 1{,}45\text{ m}$, azimuth $-45^\circ$ ($315^\circ$, Southeast), downtilt $30^\circ$
     - **Antena 3 ($\text{Ant}_3$, Port 3, Utara)**: $(x_3, y_3) = (3{,}70\text{ m}, \, 6{,}30\text{ m})$, elevation $z_{\text{ant}} = 1{,}45\text{ m}$, azimuth $225^\circ$ (Southwest), downtilt $30^\circ$
   - **Boresight Radiation Pattern & $30^\circ$ Downtilt**: Antennas are tilted downward by $\theta = 30^\circ$ from $z_{\text{ant}} = 1{,}45\text{ m}$ so their $80^\circ\text{ H} / 70^\circ\text{ E}$ HPBW main lobes cover all 9 evaluation points `U01`–`U09` ($g = 1{,}10\text{ m}$, inset $0{,}40\text{ m}$, max off-azimuth $36{,}3^\circ \le 40^\circ$) atop steel *parts* ($z_{\text{tag}} \approx 0{,}20\text{--}0{,}30\text{ m}$).
   - **Coaxial Feeder Cable Lengths**: The **Chainway URA4** fixed reader sits on the floor directly beneath Antena 2 at $(0{,}70, 6{,}30, 0{,}00)\text{ m}$, connected via **$5{,}00\text{ m}$ coaxial cables on Ports 1 and 3** (floor+pole route $4{,}45\text{ m}$, slack $0{,}55\text{ m}$) and a **$3{,}00\text{ m}$ coaxial cable on Port 2** (pole route $1{,}45\text{ m}$, slack $1{,}55\text{ m}$); per-port cable attenuation differences are absorbed automatically by independent per-antenna LDPL calibration.

3. **Canonical Chapter 3 Visuals (`Gambar 3.1` to `Gambar 3.7`) & Tables (`Tabel 3.1` to `Tabel 3.5`)**:
   - **`Gambar 3.1`**: Diagram Alir Tahapan Penelitian (*Research Methodology Flowchart*).
   - **`Gambar 3.2`**: Arsitektur Sistem Lokalisasi *Part* Berbasis UHF RFID (*End-to-End System Architecture* showing URA4 Edge $\leftrightarrow$ MQTT Broker / Laravel 13 Application Server $\leftrightarrow$ Python FastAPI Spatial Inference Server via `POST /api/v1/spatial/infer-coordinate` $\leftrightarrow$ PostgreSQL 18; excludes Zebra TC21 + R6).
   - **`Gambar 3.3`**: Denah Tata Letak Fisik Area *Pre-Machining* ($13{,}00\text{ m} \times 7{,}00\text{ m}$), Geometri Segitiga Antena ($L = 3{,}00\text{ m}$), dan *Grid* Evaluasi $3 \times 3$ (`U01`–`U09`).
   - **`Gambar 3.4`**: Diagram Tampak Samping Penampang Vertikal Antena dan Ketinggian *Tag* ($z_{\text{ant}} = 1{,}45\text{ m}$, *downtilt* $30^\circ$, $\text{HPBW } 80^\circ\text{ H} / 70^\circ\text{ E}$, $z_{\text{tag}} \approx 0{,}20\text{--}0{,}30\text{ m}$).
   - **`Gambar 3.5`**: *Entity Relationship Diagram* (ERD *Database* Relasional PostgreSQL).
   - **`Gambar 3.6`**: *Mockup* Dasbor Pemantauan Spasial 2D.
   - **`Gambar 3.7`**: *Mockup* Riwayat dan Pelacakan Spasial *Part*.
   - **`Tabel 3.1`**: *Functional Requirements* (`FR-01`–`FR-07` core localization aligned 1:1 with black-box scenarios).
   - **`Tabel 3.2`**: *Non-Functional Requirements* (`NFR-01`–`NFR-04`).
   - **`Tabel 3.3`**: Rancangan Skenario Pengujian *Black Box* `BB-01`–`BB-23` terhadap Kebutuhan Fungsional Inti (5-column test design matrix in `3.3.3` with explicit synthetic/boundary inputs and specification-class RSSI conditions).
   - **`Tabel 3.4`**: Daftar Kebutuhan Perangkat Keras dan Bahan Penelitian (*Bill of Materials* — strictly excludes Zebra TC21 + Chainway R6, passive reference tags, and Main Gate `Electron HW-VX6346KL-V1` reader).
   - **`Tabel 3.5`**: Daftar Kebutuhan Perangkat Lunak.

---

## 4. Markdown Artifact Image Rendering & Embedding Discipline

When embedding images or engineering figures in markdown artifacts or documentation:
1. **No Unsupported Carousel Extensions**: Never enclose images inside ````carousel blocks in artifacts intended for general markdown viewing, as previewers and IDE webviews render them as raw code blocks without displaying images.
2. **Absolute Brain Directory Embedding**: Always embed images using standard markdown syntax pointing directly to the file within the artifact directory `![alt](<absolute-image-path>)` without `file://` URL schemes (which are blocked by webview Content Security Policies). Provide relative path `./image.ext` or clickable text links as resilient fallbacks.
