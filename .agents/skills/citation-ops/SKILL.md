---
name: citation-ops
description: >-
  Operational runbook and standards for searching, verifying, downloading, and structuring
  100% Gold Open Access academic literature and datasheets into reference/citation/<kebab-case-citation>/
  using ITK Harvard citation style. Use when looking up scientific references, writing citations,
  or saving source PDFs/datasheets.
---

# Citation Operations Runbook (`citation-ops`)

## Purpose
Enforce rigorous, verifiable academic literature management for the Tugas Akhir project, ensuring all cited sources adhere to:
1. **100% Gold Open Access / Full Direct Legal Access**
2. **Publication Recency Invariant ($\ge 2018$)**
3. **Kebab-case Harvard ITK directory naming** in `reference/citation/<kebab-case-citation>/`
4. **Preservation of source files and structured Markdown metadata**
5. **Visual & Mathematical Evidence Substantiation Preference**: When citing reference sources to support an assertion or theoretical claim, prioritize sources that explain the assertion through diagrams, figures, system architectures, or explicit mathematical formulations rather than purely textual claims.
6. **Single-Source Citation Invariant**: Every statement, assertion, theoretical claim, parameter definition, or adapted figure/table caption must cite **exactly 1 primary reference source**. Combining multiple references with semicolons (e.g., `(Sumber A; Sumber B)`) is strictly prohibited; select the single most authoritative, visual, or formula-substantiated source.
7. **Bi-Directional Citation Parity Invariant**: Every in-text citation in the manuscript must have a matching entry in `DAFTAR_PUSTAKA.md`, and every entry in `DAFTAR_PUSTAKA.md` must be cited at least once in the text (zero orphaned references). Archival literature not cited in the proposal may reside under `reference/citation/` for broader research, but must not be listed in `DAFTAR_PUSTAKA.md`.

---

## 1. Citation Key & Directory Naming Convention (Harvard ITK)

Directory path: `reference/citation/<kebab-case-key>/`

| Authorship Type | Pattern | Examples |
|---|---|---|
| **Single Author** | `<last-name>-<year>` | `stefanoni-2025/` |
| **Two Authors** | `<author1>-dan-<author2>-<year>` | `ahmed-dan-quanyuan-2019/`, `jo-dan-park-2025/` |
| **Three or More Authors** | `<primary-author>-dkk-<year>` | `baccinelli-dkk-2020/`, `jiang-dkk-2020/`, `stefanoni-dkk-2025/` |
| **Official Standards / Datasheets** | `<org/mfr>-<document-name>-<year>` | `chainway-ura4-datasheet-2025/`, `gs1-epc-gen2-standard-2024/` |

---

## 2. Standard Workflow for Adding a Reference

```mermaid
flowchart TD
    A["Search Scientific Literature (Gold OA / Standard / Datasheet)"] --> B{"Meets Invariants?\n1. Gold Open Access?\n2. Year >= 2018?\n3. Reputable / Official?\n4. Visual / Formula Evidence?"}
    B -- No --> C["Reject & Find Alternative Source"]
    B -- Yes --> D["Extract Harvard ITK Key"]
    D --> E["Create Directory: reference/citation/[key]/"]
    E --> F["Save Source File (.pdf / .xml / datasheet)"]
    E --> G["Create Metadata Markdown: reference/citation/[key]/[key].md"]
    F --> H["Cite in Manuscript with Exact Page/Section Locator"]
    G --> H
```

---

## 3. Metadata Markdown Template

Create `reference/citation/<key>/<key>.md` with the following structure:

```markdown
# Reference: <key>

## 1. Metadata Bibliografi

| Parameter | Nilai / Keterangan |
|---|---|
| **Kunci Sitasi** | `<key>` |
| **Judul Sumber** | <Judul Lengkap> |
| **Penulis / Penerbit** | <Daftar Lengkap Penulis> |
| **Publikasi / Jurnal** | <Nama Jurnal / Penerbit> |
| **Volume / Nomor / Halaman** | Vol. X, No. Y, pp. A–B |
| **Tahun Terbit** | <Tahun >= 2018> |
| **DOI / Pengidentifikasi** | <DOI / Standar ID> |
| **Status Akses** | **100% Gold Open Access (CC BY 4.0 / Public)** |
| **Lisensi** | <Lisensi> |
| **Tautan Akses Terbuka** | `<URL Open Access>` |

---

## 2. Format Sitasi Baku (Harvard ITK)

> <Penulis>, <Tahun>. <Judul>. *<Jurnal>*, <Vol>(<No>), pp.<Hal>. https://doi.org/<DOI>.

### In-Text Citation & Locator Formatting Invariant
Every citation in manuscript prose or comparison tables must include an explicit page or section locator. The locator must remain **inside the parentheses** with the publication year:
- **Narrative format**: `Tong dkk. (2018, p. 4)` or `Stefanoni dkk. (2025, p. 7)`
- **Parenthetical format**: `(Tong dkk., 2018, p. 4)` or `(Stefanoni dkk., 2025, p. 7)`
- **Prohibited format**: `Stefanoni dkk. (2025), p. 7` (closing parenthesis before the locator causes automated parsers and regex auditors to fail).

---

## 3. Materi Pokok & Relevansi terhadap Tugas Akhir PT XYZ

1. **<Poin Kontribusi 1>**:
   - <Penjelasan rinci dan formula matematis jika ada>
2. **<Poin Kontribusi 2>**:
   - <Kesesuaian dengan konteks operasional Area Pre-Machining PT XYZ>
```

---

## 4. Verification Checklist

Before finishing any task that adds or edits citations:
- [ ] Directory is in `reference/citation/<kebab-case-key>/` (never in root `reference/`).
- [ ] Source file (`.pdf` or datasheet) is saved in the directory when available.
- [ ] `<key>.md` exists and contains complete bibliographic metadata and Harvard citation.
- [ ] Year of publication is $\ge 2018$.
- [ ] Source is 100% Gold Open Access / free of paywalls.
- [ ] In-text citations include exact page or section locators enclosed with the year (e.g. `Stefanoni dkk. (2025, p. 7)`).
- [ ] Source substantiates theoretical assertions with figures, diagrams, architectural schematics, or mathematical formulations where available.
- [ ] Exactly 1 primary reference source is cited per statement, claim, or adapted caption (no combined citations with semicolons `(Sumber A; Sumber B)`).
- [ ] 100% cross-match between manuscript in-text citations and chapter bibliography.
- [ ] 100% Bi-Directional Citation Parity: 0 orphaned references in `DAFTAR_PUSTAKA.md`.
