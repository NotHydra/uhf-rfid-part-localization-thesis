# Sidang Akhir Archive DOX

## Purpose

- Govern the local archival Final Undergraduate Thesis Defense (*Sidang Akhir Tugas Akhir*, 15 December 2026) media (audio recording, photos, videos) and Dual-VTT speech-to-text transcripts under `thesis/sidang-akhir/`, linking to the curated, author-adjudicated synthesis record housed in `../../../kra-traceability-workspace/information/`.

## Ownership

- Own the local-only (gitignored) unmodified defense source artifacts:
  - `recording/` — unmodified master audio `Standard recording 113.aac` (`02:23:42.70`, 48 kHz stereo AAC) and Faster-Whisper Large-v3 Dual-VTT transcripts (`Standard recording 113 (transcribed on 17-Dec-2026 20-03-24).vtt` and `Standard recording 113 (transcribed on 17-Dec-2026 20-03-24 word-by-word).vtt`).
  - `photos/` — `55` unmodified archival defense photos (`40` `.jpg`, `15` `.HEIC`).
  - `videos/` — `3` unmodified archival defense video clips (`.mp4`).
- External Curated Synthesis Authority (housed alongside preceding defense & supervision records in `../../../kra-traceability-workspace/information/`):
  - [`2026-12-15-00-00-00-extracted-conversation-113-summary.md`](../../../kra-traceability-workspace/information/2026-12-15-00-00-00-extracted-conversation-113-summary.md) — adjudicated Final Thesis Defense synthesis (`8 Accepted`: `DIR-002`–`DIR-009`; `1 Rejected/Eliminated`: `DIR-001`), chronological traceability matrix, negative-scope register, and Section 7 Examiner Q&A Register covering all 6 participants (`Rizky`, `Pak Aan`, `Pak Bima`, `Pak Boby`, `Pak Adi`, and the PT KRA Field Instructor).

## Local Contracts

1. **Governing Authority & Isolation**:
   - Read [root authority](../../AGENTS.md#core-contract), [Git governance](../../AGENTS.md#git-governance), and [`../AGENTS.md`](../AGENTS.md) before modifying files here.
   - Binary media (`*.jpg`, `*.HEIC`, `*.mp4`, `*.aac`) and raw STT transcripts (`*.vtt`) are excluded from Git via `.gitignore` and kept strictly local; only `AGENTS.md` is tracked under `thesis/sidang-akhir/`, while the curated synthesis Markdown record is tracked in `../../../kra-traceability-workspace/information/`.
   - Keep archival defense photos and videos strictly inside `thesis/sidang-akhir/{photos,videos}/`—never place them inside `thesis/assets/images/` (monitored for 1:1 manuscript figure reference coverage) or `field-documentation/thesis/` (restricted exclusively to Setup v2 empirical RF field evidence).
2. **Source Evidence Immutability**:
   - Never overwrite, recompress, crop, transcode, strip metadata from, or rename existing files inside `recording/`, `photos/`, or `videos/`.
3. **Markdown-Only Semantic Input & Media Notation**:
   - Agents consume facts, examiner questions, and adjudicated directives strictly from [`2026-12-15-00-00-00-extracted-conversation-113-summary.md`](../../../kra-traceability-workspace/information/2026-12-15-00-00-00-extracted-conversation-113-summary.md).
   - Reference parenthesized audio/VTT filenames strictly as inline code spans (e.g., `` `Standard recording 113 (transcribed on 17-Dec-2026 20-03-24).vtt` ``) rather than Markdown links so CommonMark link verifiers remain clean.
   - Maintain real partner naming (**PT Komatsu Remanufacturing Asia**) consistent with root `AGENTS.md`.
4. **Manuscript Freeze Boundary**:
   - Updating or referencing directives in this archive or its linked synthesis record does not automatically authorize edits to `../manuscript/*.md`; apply `ACCEPTED` directives (`DIR-002`–`DIR-009`) to the manuscript only when explicitly instructed by the author.

## Work Guidance

- Keep bidirectional links synchronized with the curated synthesis and preceding milestone records in `../../../kra-traceability-workspace/information/` (`2026-10-07-00-00-00-extracted-conversation-93-summary.md`, `2026-12-09-17-00-00-supervision-notes-adi-mahmud-jaya-marindra.md`, and `2026-12-15-00-00-00-extracted-conversation-113-summary.md`) whenever follow-up post-defense revision records are added.
- If examiners deliver companion written revision notes after the defense, triangulate them against `DIR-001`–`DIR-009` in a new dated addendum or revision pass rather than overwriting historical Q&A provenance.
- Track post-defense SIDATA FSTI grade/ACC approvals, final TA submission (`FormTA-07`), Yudisium, SKL, and Wisuda milestones in [`../../graduation/POST_DEFENSE_CHECKLIST.md`](../../graduation/POST_DEFENSE_CHECKLIST.md) (governed by [`../../graduation/AGENTS.md`](../../graduation/AGENTS.md)).

## Verification

- Run `python3 .agents/skills/manuscript-drafting-ops/scripts/verify_manuscript.py` and `git diff --check` from `<repo-root>`.
- Confirm `thesis/sidang-akhir/AGENTS.md` remains `< 24,000` bytes with `0` broken relative Markdown links and `0` untracked binary media or `.vtt` files in `git status --short`.

## Child DOX Index

- None. Subdirectories `recording/`, `photos/`, and `videos/` are local archival source collections governed directly by this contract.
