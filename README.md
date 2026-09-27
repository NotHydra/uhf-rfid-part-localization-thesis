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
  - Spatial bounding box: $13.00\text{ m} \times 7.00\text{ m}$ (area $91.00\text{ m}^2$) delimited by $9\text{ cm}$ inward painted floor markings.
- **Spatial Characteristics**: Open workshop bay without enclosing walls, delimited by painted floor markings, accessible from all perimeters for forklift circulation, with overhead vertical clearance beneath an active gantry crane.
- **Target Output**: Continuous local 2D spatial coordinate $(x, y)$ in meters within $[0, 13.00\text{ m}] \times [0, 7.00\text{ m}]$. Discrete pallet cell classification and discrete zone categorization are strictly out of scope.
- **Error & Precision Metrics**: Position accuracy is evaluated using continuous Euclidean distance error, Mean Absolute Error (MAE), and Root Mean Square Error (RMSE). Repeatability precision is evaluated separately through the dispersion of repeated estimates at fixed reference positions (CDF excluded per advisor alignment).

---

## 2. Localization Methodology & Sensing Architecture

The sensing and localization subsystem operates through deterministic radio-frequency modeling optimized for harsh multipath environments:

```mermaid
flowchart LR
    A["Raw RFID Telemetry\n(Chainway URA4\n3 Ant-RC05 Ports)"] -->|"MQTT 1883\nQoS 1"| B["Laravel 13 Ingress\n& Redis Storage"]
    B -->|"Sliding Window\nDelta t = 2-3 s"| C["Truncated Mean Filter\n(Discard 20% Extreme RSSI)"]
    C -->|"HTTP REST\nPOST /api/v1/spatial/infer-coordinate"| D["Python Spatial Server\n(LDPL Distance & Trilateration Solver)"]
    D -->|"Continuous (x,y)\nResidual Error"| E["PostgreSQL 18\n(State: TERKINI / TERTAHAN)"]
    E -->|"Web Telemetry"| F["Monitoring Dashboard\n(Inertia.js + Vue.js 3)"]
```

1. **Sole Anchor Nodes**: The 3 physical directional antennas (**Chainway Ant-RC05**, 145×145 mm, 5 dBi circular polarized) mounted at structural bay perimeter columns serve as the sole anchor nodes. Passive reference tags are strictly purged from the thesis manuscript and physical bill of materials.
2. **Tag Attachment & Load Profile**: Steel parts are tagged using passive UHF on-metal RFID tags integrated into a *part-associated tag carrier* attached via a wire tie (`DEC-RFID-020`). Accommodates parts up to full operational capacity with heterogeneous pallet distributions.
3. **Truncated Mean Filtering**: Aggregates raw observations within sliding time windows ($\Delta t = 2 - 3\text{ s}$) and discards 20% extreme multipath outliers before distance conversion (Shi et al., 2020; Tong et al., 2018).
4. **Log-Distance Path Loss (LDPL)**: Computes distance estimates from filtered RSSI values using calibrated empirical parameters ($n, \text{RSSI}_0$):
   $$d_i = d_0 \cdot 10^{\left(\frac{\text{RSSI}_0 - \text{RSSI}_i}{10 \cdot n}\right)}$$
5. **Trilateration Linear Least Squares (LLS)**: Solves the linear system $\mathbf{A}\mathbf{p} = \mathbf{b}$ to yield a closed-form coordinate solution $(\hat{x}, \hat{y})$ based on 3-antenna range circle intersection (Stefanoni et al., 2025).
6. **State Lifecycle**: Coordinate validation and retained-status behavior follow the [proposal coordinate-validation contract](proposal/AGENTS.md#coordinate-validation).

---

## 3. Scope Delineation: Industrial Project vs. Undergraduate Thesis

| Dimension | Broader Industrial Project (`kra-traceability-workspace`) | Undergraduate Thesis (`2026-tugas-akhir`) |
| :--- | :--- | :--- |
| **Primary Scope** | Full 7-repository end-to-end industrial traceability platform | Part localization subsystem in PT XYZ Pre-Machining Area |
| **Inference Engine** | Machine Learning models (MLP, SVR, Random Forest) + deterministic LDPL baseline | Deterministic Log-Distance Path Loss (LDPL) Trilateration with empirical calibration and Truncated Mean Filtering |
| **Anchor Nodes** | 3 reader antennas + periodic reference tag recalibration (`DEC-LOC-005`) | Strictly the 3 Ant-RC05 reader antennas (reference tags strictly purged) |
| **Inference Server** | Dedicated Python FastAPI service (`traceability-inference-server`) hosting ML models and baseline | Dedicated Python FastAPI service executing deterministic LDPL trilateration solver |
| **Academic Defense** | Not defended as a single thesis (broader production engineering) | Defended strictly within IoT sensing, RF propagation, and deterministic LDPL trilateration solver bounds |

---

## 4. Workspace Navigation

| Work | Owning entrypoint |
|---|---|
| Project scope, authority, authorization, and pending conflicts | [Root contract](AGENTS.md) |
| Shared manuscript/report presentation | [Manuscript rules](MANUSCRIPT_RULES.md) |
| Modular Chapters 1–3, front matter, bibliography, and artifacts | [Proposal contract](proposal/AGENTS.md) |
| Official academic guidance and transcription fidelity | [Guide contract](guide/AGENTS.md) |
| Supplementary sources and live upstream provenance | [Reference contract](reference/AGENTS.md) |
| Citation directories and source-only metadata | [Citation contract](reference/citation/AGENTS.md) |
| Local skills, prerequisites, and checker resources | [Local operations](.agents/AGENTS.md) |

## 5. Verification Workflows

Run workspace-relative commands from this repository root after reading each workflow's prerequisites:

- [Proposal verification](.agents/skills/proposal-drafting-ops/SKILL.md#5-automated-proposal-verification-suite): modular content, citations, equations, and basic Mermaid checks.
- [Traceability verification](.agents/skills/traceability-audit/SKILL.md#verification-steps): cross-repository counts, links, gates, syntax, and workspace checks.
- Whitespace: `git diff --check` and `git diff --cached --check`.

Checker success is evidence for the checks performed; semantic requirement preservation requires a separate scoped review. [Pending conflicts](AGENTS.md#pending-conflicts) remain visible regardless of checker output.

## 6. Authority and Governance

Start with [root authority](AGENTS.md#core-contract), then follow the owners above. [Git governance](AGENTS.md#git-governance) defines staging/commit authorization and index preservation. Skills apply those contracts within the task's authorized scope.

Verification provenance for this instruction consolidation: consulted live `traceability-docs` at Git revision `0bfb0ceccb70684fd6f6e08aac4e496ed225bd73`, with a clean working tree, on 27 September 2026 (+08:00). Consultation covered governing contracts and the existing automated verification interfaces; it established no device commissioning or runtime behavior.
