# Local Agent Operations

## Purpose

- Govern maintenance and execution of workspace-scoped rules (`.agents/rules/`), skill discovery (`.agents/skills.json`), and thesis drafting/citation skills (`.agents/skills/`) in `uhf-rfid-part-localization-thesis`.

## Ownership

- Own the modular manuscript rules in `.agents/rules/`:
  - [`rules/manuscript-prose-and-terminology.md`](rules/manuscript-prose-and-terminology.md)
  - [`rules/manuscript-math-and-citations.md`](rules/manuscript-math-and-citations.md)
  - [`rules/manuscript-visuals-and-tables.md`](rules/manuscript-visuals-and-tables.md)
  - [`rules/thesis-field-evidence-scope.md`](rules/thesis-field-evidence-scope.md)
  - [`rules/submission-build-standards.md`](rules/submission-build-standards.md)
- Own the skill discovery manifest [`.agents/skills.json`](skills.json) and the three thesis-scoped skill directories under `.agents/skills/`:
  - [`skills/manuscript-drafting-ops/SKILL.md`](skills/manuscript-drafting-ops/SKILL.md) (and `scripts/verify_manuscript.py`)
  - [`skills/thesis-submission-build/SKILL.md`](skills/thesis-submission-build/SKILL.md) (and `scripts/build_*.py`, `extract_page_map.py`, `merge_submission_pdf.py`)
  - [`skills/citation-ops/SKILL.md`](skills/citation-ops/SKILL.md)

## Local Contracts

- Read [root authority](../AGENTS.md#core-contract) and [Git governance](../AGENTS.md#git-governance) before local rule or skill work, followed by the target-path contracts ([`../thesis/AGENTS.md`](../thesis/AGENTS.md) or [`../reference/AGENTS.md`](../reference/AGENTS.md)).
- Every `AGENTS.md`, `.agents/rules/*.md`, and `.agents/skills/*/SKILL.md` file must include valid YAML frontmatter (for rules and skills) and remain strictly under **24,000 bytes**.
- Execute workspace-relative commands from `<home>/Downloads/uhf-rfid-part-localization-thesis` unless a procedure explicitly specifies another working directory.
- Apply root authorization, Markdown-only semantic-input, Gold Open Access exclusion boundaries, and thesis lifecycle boundaries to every procedure.
- When executing TA drafting, analysis, or verification drawing from `field-documentation/`, strictly source empirical data, calculations, charts, UI screenshots, and reports exclusively from [`../field-documentation/thesis/AGENTS.md`](../field-documentation/thesis/AGENTS.md) per [`rules/thesis-field-evidence-scope.md`](rules/thesis-field-evidence-scope.md).
- Software engineering, hardware bench-testing, transcript curation, session resumption, and `traceability-docs` RTM/DDD auditing skills belong strictly in `<external-workspace>/` and its child repositories—never duplicate them inside `uhf-rfid-part-localization-thesis/.agents/`.

## Work Guidance

- Discover each skill's scripts under its adjacent `scripts/` directory; retain established interfaces and invocation paths.
- Consult [`../thesis/AGENTS.md`](../thesis/AGENTS.md) for manuscript structure changes and [`../reference/AGENTS.md`](../reference/AGENTS.md) plus [`../reference/citation/AGENTS.md`](../reference/citation/AGENTS.md) for literature curation.

## Verification

- Run `python3 .agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py` and `git diff --check` from `<home>/Downloads/uhf-rfid-part-localization-thesis`.
- Confirm all `.agents/**/*.md` files have valid YAML frontmatter, 0 broken relative Markdown links, and file sizes `< 24,000` bytes.

## Child DOX Index

- None. The rule directory `.agents/rules/` and skill directories `manuscript-drafting-ops`, `thesis-submission-build`, and `citation-ops` are owned directly here.
