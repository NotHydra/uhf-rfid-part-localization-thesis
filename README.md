# UHF RFID Part Localization System (Pre-Machining Area PT XYZ)

Undergraduate Thesis (*Tugas Akhir S1*) Project Repository — Program Studi Informatika, Institut Teknologi Kalimantan (ITK).

- **Official Indonesian Title**: *"Rancang Bangun Sistem Lokalisasi Part Berbasis UHF RFID Menggunakan Trilaterasi dan Model Log-Distance Path Loss pada Area Pre-Machining PT XYZ"*
- **Official English Translation**: *"Design and Construction of a UHF RFID-Based Part Localization System Using Trilateration and Log-Distance Path Loss Model in the PT XYZ Pre-Machining Area"*
- **Academic Scheme**: ITK 2025/2026 Project Scheme (*Skema Proyek*)
- **Phase**: Proposal Phase (Chapters 1–3)

---

## 1. Executive Summary & Research Scope

This undergraduate thesis investigates physical radio-frequency sensing, signal attenuation modeling, and deterministic continuous 2D coordinate localization in an open industrial metalworking environment.

- **Target Facility**: Pre-Machining Area, PT XYZ.
- **Physical Geometry**:
  - Gross outer perimeter: $13.249\text{ m} \times 7.176\text{ m}$ ($\approx 95.08\text{ m}^2$).
  - Inward border paint stroke: $9\text{ cm}$ ($0.09\text{ m}$).
  - Net effective localization area: $13.069\text{ m} \times 6.996\text{ m}$ ($\approx 91.43\text{ m}^2$).
- **Spatial Characteristics**: Open workshop bay without enclosing walls, delimited by painted floor markings, accessible from all perimeters for forklift circulation, with overhead vertical clearance beneath an active gantry crane.
- **Target Output**: Continuous local 2D spatial coordinate $(x, y)$ in meters within $[0, 13.069\text{ m}] \times [0, 6.996\text{ m}]$. Discrete pallet cell classification and discrete zone categorization are strictly out of scope.
- **Error Metrics**: Evaluated purely using continuous Euclidean distance metrics: Mean Absolute Error (MAE), Root Mean Square Error (RMSE), and Cumulative Distribution Function (CDF percentiles P50, P90, P95).

---

## 2. Localization Methodology & Sensing Architecture

The sensing and localization subsystem operates through deterministic radio-frequency modeling optimized for harsh multipath environments:

```mermaid
flowchart LR
    A["Raw RFID Telemetry\n(Chainway URA4\n3 Ant-RC05 Ports)"] -->|"MQTT 1883\nQoS 1"| B["Laravel 12 Ingress\n& Redis Storage"]
    B -->|"Sliding Window\nDelta t = 2-3 s"| C["Truncated Mean Filter\n(Discard 20% Extreme RSSI)"]
    C -->|"HTTP REST\nPOST /api/v1/spatial/infer-coordinate"| D["Python Spatial Server\n(LDPL Distance & WLLS Solver)"]
    D -->|"Continuous (x,y)\nResidual Error"| E["PostgreSQL 18\n(State: CURRENT / STALE)"]
    E -->|"Web Telemetry"| F["Monitoring Dashboard\n(Inertia.js + Vue.js 3)"]
```

1. **Sole Anchor Nodes**: The 3 physical directional antennas (**Chainway Ant-RC05**, 145×145 mm, 6 dBi circular polarized) mounted at structural bay perimeter columns serve as the sole anchor nodes. Passive reference tags are strictly purged from the thesis manuscript and physical bill of materials.
2. **Tag Attachment & Load Profile**: Steel parts are tagged using passive UHF on-metal RFID tags integrated into a part-associated carrier attached via lanyard (`DEC-RFID-020`). Accommodates up to $\pm 100\text{ parts}$ concurrently with heterogeneous pallet distributions.
3. **Truncated Mean Filtering**: Aggregates raw observations within sliding time windows ($\Delta t = 2 - 3\text{ s}$) and discards 20% extreme multipath outliers before distance conversion (Shi et al., 2020; Tong et al., 2018).
4. **Log-Distance Path Loss (LDPL)**: Computes distance estimates from filtered RSSI values using calibrated empirical parameters ($n, \text{RSSI}_0$):
   $$d_i = d_0 \cdot 10^{\left(\frac{\text{RSSI}_0 - \text{RSSI}_i}{10 \cdot n}\right)}$$
5. **Weighted Linear Least Squares (WLLS)**: Solves the linear system $\mathbf{A}\mathbf{p} = \mathbf{b}$ using inverse-squared distance weighting matrix $\mathbf{W} = \text{diag}(1/d_1^2, 1/d_2^2)$ to yield a closed-form coordinate solution $(\hat{x}, \hat{y})$ robust to multipath fluctuations (Stefanoni et al., 2025; Cannizzaro et al., 2020).
6. **State Lifecycle**: Coordinates are clamped to the net working area boundaries. When fewer than 3 antennas report observations or residual error exceeds validity gates, the coordinate is preserved and flagged with `STALE` lifecycle status (`BR-LOC-004`).

---

## 3. Scope Delineation: Industrial Project vs. Undergraduate Thesis

| Dimension | Broader Industrial Project (`kra-traceability-workspace`) | Undergraduate Thesis (`2026-tugas-akhir`) |
| :--- | :--- | :--- |
| **Primary Scope** | Full 7-repository end-to-end industrial traceability platform | Part localization subsystem in PT XYZ Pre-Machining Area |
| **Inference Engine** | Machine Learning models (MLP, SVR, Random Forest) + deterministic LDPL baseline | Deterministic Log-Distance Path Loss (LDPL) Trilateration enhanced with WLLS and Truncated Mean Filtering |
| **Anchor Nodes** | 3 reader antennas + periodic reference tag recalibration (`DEC-LOC-005`) | Strictly the 3 Ant-RC05 reader antennas (reference tags strictly purged) |
| **Inference Server** | Dedicated Python FastAPI service (`traceability-inference-server`) hosting ML models and baseline | Dedicated Python FastAPI service executing closed-form WLLS matrix solver |
| **Academic Defense** | Not defended as a single thesis (broader production engineering) | Defended strictly within IoT sensing, RF propagation, and deterministic WLLS solver bounds |

---

## 4. Repository Directory Structure

```text
2026-tugas-akhir/
├── AGENTS.md                          # Root DOX contract & project guardrails
├── README.md                          # Repository overview and quick start guide
├── 2026-tugas-akhir.code-workspace    # Multi-repository VS Code workspace config
├── proposal/                          # Modular Proposal Manuscript (SSOT)
│   ├── AGENTS.md                      # Proposal drafting DOX contract
│   ├── BAB_1.md                       # Chapter 1 overview & navigation index
│   ├── 1.1_Latar_Belakang.md ... 1.8_Mitra.md   # Chapter 1 subchapters (8 files)
│   ├── BAB_2.md                       # Chapter 2 overview & navigation index
│   ├── 2.1_Penelitian_Terdahulu.md ... 2.7_Pengujian_...md # Chapter 2 subchapters (7 files)
│   ├── BAB_3.md                       # Chapter 3 overview & navigation index
│   ├── 3.1_Garis_Besar_Proyek.md ... 3.6_Rencana_Jadwal.md # Chapter 3 subchapters (6 files)
│   └── DAFTAR_PUSTAKA.md              # 100% Gold Open Access bibliography (1:1 parity)
├── guide/                             # Official Academic Guidance (Read-Only Authority)
│   ├── AGENTS.md                      # Academic guide DOX contract
│   ├── Template_Laporan_TA_2025_PROYEK_FIX.md   # ITK 2025 Project template
│   └── [2025] A PEDOMAN PELAKSANAAN TUGAS AKHIR ITK.md
├── reference/                         # Research Reference & Citation Authority
│   ├── AGENTS.md                      # Reference DOX contract
│   └── citation/                      # Kebab-case Harvard citation archives (PDF + MD)
└── .agents/                           # DOX Skills & Automated Verification Tooling
    └── skills/
        ├── citation-ops/              # Gold Open Access citation management runbook
        ├── proposal-drafting-ops/     # Manuscript drafting guidelines & verification
        ├── traceability-audit/        # Cross-repository audit & RTM parity tooling
        ├── session-resume/            # External session resumption runbook
        └── tc21-edge-ops/             # Handheld Zebra TC21 Android deployment runbook
```

---

## 5. Automated Verification Suite

The manuscript and architectural integrity are audited using automated scripts located in `.agents/skills/`:

```bash
# 1. Verify proposal modular structure (21 subchapters), 1:1 citation parity, control characters, and Mermaid syntax
python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py

# 2. Audit Mermaid diagrams syntax across workspace, check for ASCII art, and verify cross-repo relative links
python3 .agents/skills/traceability-audit/scripts/audit_mermaid_diagrams.py

# 3. Check workspace consistency, prohibited terms, and canonical domain definition counts (236 IDs)
python3 .agents/skills/traceability-audit/scripts/check_workspace_consistency.py

# 4. Verify canonical requirement mapping in RTM and internal markdown anchor targets
python3 .agents/skills/traceability-audit/scripts/verify_traceability.py

# 5. Verify git diff cleanliness (zero trailing whitespace)
git diff --check
```

---

## 6. Authority & Governance

- **Project Fact Authority**: Live Markdown under `../kra-traceability-workspace/repository/traceability-docs/` is the sole project-information authority.
- **Academic Rule Authority**: Documents under `guide/` govern academic TA rules, formatting, and chapter structure.
- **Literature Integrity**: All cited scientific sources must be **100% Gold Open Access** published in **$\ge 2018$** with full PDF and structured metadata archived in `reference/citation/<kebab-case-key>/`.
- **Single-Source Citation Invariant**: Every factual statement or citation in the proposal text cites exactly 1 primary source (no combined semicolons).
