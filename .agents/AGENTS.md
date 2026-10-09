# Local Agent Operations

## Purpose

- Govern maintenance and execution of workspace-dependent skills and verification tooling under `.agents/`.

## Ownership

- Own `skills/*/SKILL.md` and their script resources. Manuscript policy remains root-owned in [MANUSCRIPT_RULES.md](../MANUSCRIPT_RULES.md).

## Local Contracts

- Read [root authority](../AGENTS.md#core-contract) and [Git governance](../AGENTS.md#git-governance) before local skill work, followed by the skill's declared prerequisites and target-path contracts.
- Missing declared dependencies block the dependent workflow. Follow dependency links to governing contracts; contracts do not require loading skills in return.
- Execute workspace-relative commands from `<repo-root>` unless a procedure explicitly specifies another working directory. Resolve document links from the referring file.
- Apply root authorization, Markdown-only semantic-input, quarantine, proposal-phase, and external-authority boundaries to every procedure.
- Binary, XML, JSONL, device, and archive procedures are operational mechanics. Semantic inspection of non-Markdown inputs requires an explicit task-specific user exception. A skill does not grant that exception.
- Cross-repository writes, remote comments/publication, device installation/configuration, and host-system changes require task authorization and applicable external contracts. Invoking a checker authorizes no remediation or publication.
- Read-only tasks use read-only commands and standard output, preserving persistent files and Git state, including temporary scripts and artifacts.

## Work Guidance

- Discover each skill's scripts under its adjacent `scripts/` directory; retain established interfaces and invocation paths.
- Maintain explicit prerequisite links in every skill and update this contract when dependency ownership or operating boundaries change.
- Consult [proposal contracts](../proposal/AGENTS.md) for manuscript changes and [reference contracts](../reference/AGENTS.md) plus [citation contracts](../reference/citation/AGENTS.md) for source work.

## Verification

- Run affected existing checker interfaces and root whitespace checks. Compare failures with the pre-change baseline and review semantic requirement preservation separately.
- Validate governing links, anchors, and acyclic dependency loading, and preserve the Git index.

## Child DOX Index

- None. The six skill directories remain owned here: `proposal-drafting-ops`, `citation-ops`, `traceability-audit`, `session-resume`, `tc21-edge-ops`, and `transcript-curation-ops`.
