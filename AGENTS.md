# DOX framework

- DOX is highly performant AGENTS.md hierarchy installed here
- Agent must follow DOX instructions across any edits

## Core Contract

- AGENTS.md files are binding work contracts for their subtrees
- Work products, source materials, instructions, records, assets, and durable docs must stay understandable from the nearest applicable AGENTS.md plus every parent AGENTS.md above it
- Only Markdown files may be used as informational or semantic inputs anywhere in this repository
- PDF, DOCX, and other binary files are archival or operational artifacts only; agents may retain or use them mechanically, but must not extract facts, requirements, policy, guidance, or other meaning from them
- The root-level duplicate guidance PDFs are subject to the same binary-file restriction
- Live Markdown under `../kra-traceability-workspace/repository/traceability-docs/` is the project-information authority for KRA Traceability; use it directly rather than copying it into this repository
- Before consuming KRA Traceability information, read `../kra-traceability-workspace/repository/traceability-docs/AGENTS.md`, every applicable child `AGENTS.md` on the path to the source, and any entrypoint those contracts require
- Use `../kra-traceability-workspace/repository/traceability-docs/requirement-analysis/ddd/` for business requirements, domain rules, terminology, statuses, gates, and canonical identifiers
- Use `../kra-traceability-workspace/repository/traceability-docs/architecture/system-design/` for technical architecture; use `architecture/api-contract/` as contract authority only after it contains substantive contract Markdown in addition to its `AGENTS.md`
- Preserve upstream identifiers, anchors, ownership, claim statuses, named gates, negative boundaries, and conflicts exactly; missing, gated, contradictory, or unresolved authority remains blocked and must not be inferred or promoted
- `guide/` Markdown governs academic TA rules, writing, and report structure; KRA Traceability Markdown governs project facts; `reference/` materials are supplementary and cannot override either owning authority

## Read Before Editing

1. Read the root AGENTS.md
2. Identify every file or folder you expect to touch
3. Walk from the repository root to each target path
4. Read every AGENTS.md found along each route
5. If a parent AGENTS.md lists a child AGENTS.md whose scope contains the path, read that child and continue from there
6. Use the nearest AGENTS.md as the local contract and parent docs for repo-wide rules
7. If docs conflict, the closer doc controls local work details, but no child doc may weaken DOX

Do not rely on memory. Re-read the applicable DOX chain in the current session before editing.

## Update After Editing

Every meaningful change requires a DOX pass before the task is done.

Update the closest owning AGENTS.md when a change affects:

- purpose, scope, ownership, or responsibilities
- durable structure, contracts, workflows, or operating rules
- required inputs, outputs, permissions, constraints, side effects, or artifacts
- user preferences about behavior, communication, process, organization, or quality
- AGENTS.md creation, deletion, move, rename, or index contents

Update parent docs when parent-level structure, ownership, workflow, or child index changes. Update child docs when parent changes alter local rules. Remove stale or contradictory text immediately. Small edits that do not change behavior or contracts may leave docs unchanged, but the DOX pass still must happen.

## Hierarchy

- Root AGENTS.md is the DOX rail: project-wide instructions, global preferences, durable workflow rules, and the top-level Child DOX Index
- Child AGENTS.md files own domain-specific instructions and their own Child DOX Index
- Each parent explains what its direct children cover and what stays owned by the parent
- The closer a doc is to the work, the more specific and practical it must be

## Child Doc Shape

- Create a child AGENTS.md when a folder becomes a durable boundary with its own purpose, rules, responsibilities, workflow, materials, or quality standards
- Work Guidance must reflect the current standards of the project or user instructions; if there are no specific standards or instructions yet, leave it empty
- Verification must reflect an existing check; if no verification framework exists yet, leave it empty and update it when one exists

Default section order:
- Purpose
- Ownership
- Local Contracts
- Work Guidance
- Verification
- Child DOX Index

## Style

- Keep docs concise, current, and operational
- Document stable contracts, not diary entries
- Put broad rules in parent docs and concrete details in child docs
- Prefer direct bullets with explicit names
- Do not duplicate rules across many files unless each scope needs a local version
- Delete stale notes instead of explaining history
- Trim obvious statements, repeated rules, misplaced detail, and warnings for risks that no longer exist

## Closeout

1. Re-check changed paths against the DOX chain
2. Update nearest owning docs and any affected parents or children
3. Refresh every affected Child DOX Index
4. Remove stale or contradictory text
5. Run existing verification when relevant
6. Report any docs intentionally left unchanged and why

When KRA Traceability information was consumed, also record the consulted upstream Git revision, working-tree state, and consultation date in the owning citation or provenance record.

## User Preferences

- **TA Project Topic & Scope**: Focus on "End-to-End IoT & Backend Tracking" using a custom Android native application on Chainway URA4 (via Chainway SDK) integrated with a Laravel backend (Edge Ingress API, PostgreSQL, Redis/Horizon, and Queue Location Tracking).
- **Proposal Phase Boundary**: The current phase is strictly limited to drafting the Proposal Tugas Akhir (Bab 1, Bab 2, and Bab 3) according to ITK 2025 Project Scheme guidelines (`guide/Template_Laporan_TA_2025_PROYEK_FIX.md`). Do not initiate software/hardware code implementation during this phase.
- **Structure-First Workflow**: Always discuss, review, and align on the structural blueprint and detailed outline of chapters/sections before drafting actual text content.
- **Hardware Availability**: The physical Chainway URA4 device is on order. Architectural designs, procedures, and early verification must incorporate mock/emulation ingress strategies while preserving formal commissioning gates.

## Child DOX Index

- `guide/AGENTS.md` — owns official TA guidance, Markdown transcriptions, and report templates under `guide/`
- `reference/AGENTS.md` — owns project research, evidence sources, provenance, and citation records under `reference/`
- Root-owned files include repository configuration, root-level project documentation, and root-level archival or operational artifacts
