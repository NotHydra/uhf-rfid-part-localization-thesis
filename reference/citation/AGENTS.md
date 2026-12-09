# Citation DOX

## Purpose

- Manage and preserve open-access source files, technical standards, manufacturer datasheets, and bibliographic Markdown representations for all literature cited in the undergraduate thesis manuscript.

## Ownership

- Own all citation subdirectories under `reference/citation/`
- Maintain 100% Gold Open Access provenance, official standards, and datasheets
- Provide structured Markdown metadata and archival source files for verification

<a id="local-contracts"></a>

## Local Contracts

- Read [root authority](../../AGENTS.md#core-contract), [reference provenance contracts](../AGENTS.md), and [shared citation policy](../../.agents/rules/manuscript-math-and-citations.md) before source work.
- Each cited source must have a dedicated directory named in **kebab-case** matching the ITK Harvard citation style:
  - Single author: `<author-last-name>-<year>` (e.g., `pereira-2025`)
  - Two authors: `<author1>-dan-<author2>-<year>` (e.g., `jo-dan-kim-2018`)
  - Three or more authors: `<primary-author>-dkk-<year>` (e.g., `iannizzotto-dkk-2022`, `jiang-dkk-2020`, `stefanoni-dkk-2025`)
  - Official standards / datasheets: `<organization/manufacturer>-<document-name>-<year>` (e.g., `chainway-ura4-datasheet-2026`, `gs1-epc-gen2-standard-2018`)
- Inside each citation directory:
  - An archival copy of the source document (`.pdf`, `.xml`, or official document format) must be preserved when available.
  - A structured Markdown metadata file (`README.md` or `<citation-key>.md`) must be provided containing bibliographic parameters, Gold Open Access DOI/URL, a source-supported summary, and precise page/section locators.
  - Every factual statement in the metadata file must be stated explicitly by its paired archival source. Repository-specific interpretation, applicability analysis, recommendations, and inferred claims are excluded from citation metadata files.
  - Citation keys and the standard metadata structure may be derived mechanically from source authorship, organization, title, and publication year.
- Apply [publication recency and legal-access requirements](../../.agents/rules/manuscript-math-and-citations.md).

## Work Guidance

- Whenever a new reference is searched and approved for citation in the proposal or thesis report:
  1. Create the kebab-case folder in `reference/citation/<citation-key>/`.
  2. Save the source document.
  3. Create the Markdown metadata file.
  4. Ensure 100% cross-match between in-text citations and `thesis/manuscript/DAFTAR_PUSTAKA.md`.

## Verification

- Confirm every citation directory follows the kebab-case ITK Harvard convention.
- Confirm each citation directory contains its Markdown metadata representation and an archival source file when available.
- Confirm all cited references have publication years $\ge 2018$ and Gold Open Access / public status.
- Confirm metadata Markdown files are authored strictly in 100% formal, technical English and bibliographic parameters (authors, titles, page counts) match the underlying source documents exactly.
- Confirm every factual statement and summary item is directly traceable to the paired archival source at its recorded page or section locator.
- Confirm citation metadata files contain no repository-specific interpretation, applicability analysis, recommendations, or inferred claims.

## Child DOX Index

- None
