---
name: citation-ops
description: >-
  Operational runbook and standards for searching, verifying, downloading, and structuring
  100% Gold Open Access academic literature and datasheets into reference/citation/<kebab-case-citation>/
  using ITK Harvard citation style. Use when looking up scientific references, writing citations,
  or saving source PDFs/datasheets.
---

# Citation Operations Runbook (`citation-ops`)

## Governing Prerequisites

Before this workflow, read [root authority](../../../AGENTS.md#core-contract), [Git governance](../../../AGENTS.md#git-governance), and [local operations](../../AGENTS.md), [reference contracts](../../../reference/AGENTS.md), [citation contracts](../../../reference/citation/AGENTS.md), [citation rules](../../../MANUSCRIPT_RULES.md#citations), and [visual attribution rules](../../../MANUSCRIPT_RULES.md#visuals). Missing dependencies block dependent work. Read target-path and external contracts before their operations. Apply root Markdown-only, authorization, quarantine, and proposal-phase boundaries; semantic non-Markdown inspection requires an explicit task-specific user exception. Commands use the workspace root unless the procedure specifies otherwise.


## Purpose

Manage source acquisition, Harvard ITK keys, source files, and structured Markdown metadata under the declared governing prerequisites. Apply [shared citation requirements](../../../MANUSCRIPT_RULES.md#citations) and [source-only metadata contracts](../../../reference/citation/AGENTS.md#local-contracts).

Official datasheets use official document keys, such as `chainway-ura4-datasheet-2026` and `chainway-ant-rc05-datasheet-2020`, and exact manufacturer specifications, including Android 13 and 5 dBi. Never fabricate synthetic variant codes such as `(A13)` in narrative titles or text.

---

## 1. Citation Key & Directory Naming Convention (Harvard ITK)

Directory path: `reference/citation/<kebab-case-key>/`

| Authorship Type | Pattern | Examples |
|---|---|---|
| **Single Author** | `<last-name>-<year>` | `family-name-2025/` |
| **Two Authors** | `<author1>-dan-<author2>-<year>` | `ahmed-dan-quanyuan-2019/`, `jo-dan-park-2025/` |
| **Three or More Authors** | `<primary-author>-dkk-<year>` | `baccinelli-dkk-2020/`, `jiang-dkk-2020/`, `stefanoni-dkk-2025/` |
| **Official Standards / Datasheets** | `<org/mfr>-<document-name>-<year>` | `chainway-ura4-datasheet-2026/`, `gs1-epc-gen2-standard-2018/` |
| **AI-Generated Images (Leeds Harvard)** | `<company-software>-<year[suffix]>` | `openai-gpt-sol-5-6-2026a/`, `openai-gpt-sol-5-6-2026b/` |

### 1.1. AI-Generated Visual Assets (Leeds Harvard Standard & 1-to-1 Mapping Invariant)

Apply the [shared AI visual attribution rules](../../../MANUSCRIPT_RULES.md#visuals), including one image per bibliography entry, lowercase year suffixes, and narrative/caption attribution.

- Bibliography format: `Company and software name, Year[suffix]. *AI generated image of [description]*. [Online]. [Accessed Date]. Available from: URL.`
- Caption format: `**Gambar X.Y.** [Judul Gambar] (Company and software name, Year[suffix])`.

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

## 1. Bibliographic Metadata

| Parameter | Source-Grounded Value |
|---|---|
| **Citation Key** | `<key>` |
| **Source Title** | <Full title and source locator> |
| **Authors or Organization** | <Names stated by the source and source locator> |
| **Publication** | <Journal, standard, or datasheet identification and source locator> |
| **Publication Date** | <Date stated by the source and source locator> |
| **PDF Length** | <Page count> |
| **DOI or Identifier** | <DOI or document identifier and source locator> |
| **Access and License Statement** | <Exact access status or license stated by the source and source locator> |

---

## 2. Standard Citation (Harvard Style)

> <Authors or organization>, <year>. <Title>. *<Publication>*, <volume and issue>, <pages or article number>. <DOI or identifier>.

### In-Text Citation & Locator Formatting Invariant
Every citation in manuscript prose or comparison tables must include an explicit page or section locator. The locator must remain **inside the parentheses** with the publication year:
- **Narrative format**: `Tong dkk. (2018, p. 4)` or `Stefanoni dkk. (2025, p. 7)`
- **Parenthetical format**: `(Tong dkk., 2018, p. 4)` or `(Stefanoni dkk., 2025, p. 7)`
- **Prohibited format**: `Stefanoni dkk. (2025), p. 7` (closing parenthesis before the locator causes automated parsers and regex auditors to fail).

---

## 3. Source-Supported Summary

- <Fact or claim explicitly stated by the source> (<precise page or section locator>).
- <Additional fact or claim explicitly stated by the source> (<precise page or section locator>).
```

---

## 4. Verification Checklist

Before finishing any task that adds or edits citations:
- [ ] Directory is in `reference/citation/<kebab-case-key>/` (never in root `reference/`).
- [ ] Source file (`.pdf` or datasheet) is saved in the directory when available.
- [ ] `<key>.md` exists and contains complete bibliographic metadata and Harvard citation.
- [ ] Every factual statement in `<key>.md` is explicitly supported by the paired source at the recorded page or section locator.
- [ ] The metadata file contains no project-specific interpretation, applicability analysis, recommendation, or inferred claim.
- [ ] Year of publication is $\ge 2018$.
- [ ] Source is 100% Gold Open Access / free of paywalls.
- [ ] In-text citations include exact page or section locators enclosed with the year (e.g. `Stefanoni dkk. (2025, p. 7)`).
- [ ] Source substantiates theoretical assertions with figures, diagrams, architectural schematics, or mathematical formulations where available.
- [ ] Exactly 1 primary reference source is cited per statement, claim, or adapted caption (no combined citations with semicolons `(Source A; Source B)`).
- [ ] 100% cross-match between manuscript in-text citations and chapter bibliography.
- [ ] 100% Bi-Directional Citation Parity: 0 orphaned references in `DAFTAR_PUSTAKA.md`.
- [ ] AI-generated visual assets adhere to Leeds Harvard 1-image-to-1-source mapping with alphabetical year suffixes (`2026a`, `2026b`) and dual narrative/caption attribution.
