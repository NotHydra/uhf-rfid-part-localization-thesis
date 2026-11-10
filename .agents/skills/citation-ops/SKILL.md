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

Before this workflow, read [root authority](../../../AGENTS.md#core-contract), [Git governance](../../../AGENTS.md#git-governance), [local operations](../../AGENTS.md), [reference contracts](../../../reference/AGENTS.md), [citation contracts](../../../reference/citation/AGENTS.md), [citation & math rules](../../rules/manuscript-math-and-citations.md), and [visual attribution rules](../../rules/manuscript-visuals-and-tables.md). Missing dependencies block dependent work. Read target-path and external contracts before their operations. Apply root Markdown-only, authorization, quarantine, and proposal-phase boundaries; semantic non-Markdown inspection requires an explicit task-specific user exception. Commands use the workspace root unless the procedure specifies otherwise.

## Purpose

Manage source acquisition, Harvard ITK keys, source files, and structured Markdown metadata under the declared governing prerequisites. Apply [shared citation requirements](../../rules/manuscript-math-and-citations.md) and [source-only metadata contracts](../../../reference/citation/AGENTS.md#local-contracts).

Official datasheets use official document keys, such as `chainway-ura4-datasheet-2026` and `chainway-ant-rc05-datasheet-2020`, and exact manufacturer specifications, including Android 13 and 5 dBi. Never fabricate synthetic variant codes such as `(A13)` in narrative titles or text.

---

## 1. Citation Key & Directory Naming Convention (Harvard ITK)

Directory path: `reference/citation/<kebab-case-key>/`

| Authorship Type | Pattern | Examples |
|---|---|---|
| **Single Author** | `<last-name>-<year>` | `pereira-2025/` |
| **Two Authors** | `<author1>-dan-<author2>-<year>` | `jo-dan-kim-2018/` |
| **Three or More Authors** | `<primary-author>-dkk-<year>` | `iannizzotto-dkk-2022/`, `jiang-dkk-2020/`, `stefanoni-dkk-2025/` |
| **Official Standards / Datasheets** | `<org/mfr>-<document-name>-<year>` | `chainway-ura4-datasheet-2026/`, `gs1-epc-gen2-standard-2018/` |
| **AI-Generated Images (Leeds Harvard)** | `<company-software>-<year[suffix]>` | `openai-gpt-sol-5-6-2026a/`, `openai-gpt-sol-5-6-2026b/` |

### 1.1. AI-Generated Visual Assets (Leeds Harvard Standard & 1-to-1 Mapping Invariant)

Apply the [shared visual attribution rules](../../rules/manuscript-visuals-and-tables.md), including one image per bibliography entry, lowercase year suffixes, and narrative/caption attribution.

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

Create `reference/citation/<key>/<key>.md` (or `README.md`) with the following structure:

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
- [ ] `<key>.md` or `README.md` exists and contains complete bibliographic metadata and Harvard citation in 100% formal English.
- [ ] Every factual statement in the metadata file is explicitly supported by the paired source at the recorded page or section locator, with no project-specific interpretation or inferred claims.
- [ ] Year of publication is $\ge 2018$ and source is 100% Gold Open Access / free of paywalls.
- [ ] 100% bidirectional citation parity between in-text citations in `proposal/1.1_Latar_Belakang.md`–`3.6_Rencana_Jadwal.md` and `proposal/DAFTAR_PUSTAKA.md` (verified via `python3 .agents/skills/proposal-drafting-ops/scripts/verify_proposal.py`).
