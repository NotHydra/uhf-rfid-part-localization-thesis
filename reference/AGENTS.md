# Reference DOX

## Purpose

- Define the project research and evidence-source boundary for `reference/`
- Keep usable evidence reviewable, traceable, and available in Markdown
- Preserve provenance for direct consultation of the live KRA Traceability authority without creating local snapshots

## Ownership

- Own research notes, evidence sources, Markdown representations, provenance, and citation metadata in `reference/`
- Keep research authority separate from official TA guidance owned by `guide/`
- Treat local research notes and external research as supplementary to the live KRA Traceability Markdown routed by the root contract

## Local Contracts

- Use only Markdown files as informational or semantic inputs
- Every usable supplementary source must have a Markdown representation with sufficient provenance and citation metadata to identify and cite the source
- Use live KRA Traceability Markdown directly; it does not require a copied or locally transcribed representation in `reference/`
- Record the source title, creator or publisher when known, publication date when known, source locator, and access or conversion date when applicable
- For every material KRA Traceability citation, record the exact upstream path, canonical identifier or Markdown anchor, claim status and any named gate or conflict, consulted Git revision, working-tree state, and consultation date
- Preserve upstream identifiers, anchors, statuses, gates, and conflicts exactly; supplementary research cannot fill, resolve, promote, or override missing, gated, contradictory, or unresolved KRA authority
- A binary-only source is not an informational input and cannot support project facts, claims, requirements, or decisions
- PDF, DOCX, and other binary files may be retained or handled mechanically only as archival or operational artifacts
- Every scientific source cited in the Tugas Akhir manuscript must have a dedicated directory in `reference/citation/<kebab-case-citation>/` named in kebab-case based on the ITK Harvard citation style, containing the archival source document and its Markdown metadata representation
- Directories `temp/`, `itk-students/`, and `other-students/` are strictly quarantined and blacklisted; agents are prohibited from reading, extracting information, citing, referencing, or using any files within them as informational, semantic, methodological, or research inputs

## Work Guidance

- Keep evidence, interpretation, and project conclusions distinguishable in Markdown
- Cite the Markdown representation used for each material factual claim or research decision
- When a KRA Traceability claim is material, cite the live owning Markdown instead of treating a local note as its authority
- Mark missing provenance, incomplete representations, and unresolved source discrepancies explicitly
- For every newly cited scientific reference, create its dedicated folder in `reference/citation/<kebab-case-citation>/` and store the source file and Markdown metadata before citing in manuscript subchapters
- Strictly ignore all contents of `temp/`, `itk-students/`, and `other-students/` during literature review, methodology drafting, architecture design, and citation management

## Verification

- Confirm each used supplementary source has a Markdown representation with provenance and citation metadata
- Trace material research claims to their supporting Markdown sources
- Confirm each material KRA Traceability claim resolves to the applicable live owning Markdown and includes the required revision, working-tree, status, gate or conflict, anchor or identifier, and date metadata
- Confirm every cited source in the proposal/thesis has a corresponding directory in `reference/citation/`
- Confirm no supplementary source overrides or promotes the KRA Traceability authority
- Confirm no binary-only source was used as evidence or authority
- Confirm no claim, requirement, fact, thesis structure, or citation is derived from `temp/`, `itk-students/`, or `other-students/`

## Child DOX Index

- `reference/citation/AGENTS.md`
