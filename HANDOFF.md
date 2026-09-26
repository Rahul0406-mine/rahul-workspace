---
created: 2026-08-02T17:11
updated: 2026-09-24T00:00
---
# HANDOFF

Local, project-scoped handoff doc. Read this at the start of a session. Current state only, overwritten each time. Session detail lives in `handovers/`.

## What Was Just Done (2026-09-24, workspace reset and GitHub)

Judged the workspace against the 6 HARNESS pillars (before: 5 FAIL, 1 UNKNOWN), reset it into two sections, closed the loose ends, and put it on a private GitHub repo so it is reachable from the phone. Plan: `.claude/plans/workspace-reset-two-section-layout.md`.

- Knowledge: `Second Brain/` is `study/`, `dream100-research/`, `reference/` plus `index.md` and `log.md`.
- Execution: `Work/` (`posts/`, `playbooks/`), skills `study` and `draft-post`, project command `/week-check`. `anti-ai` and `de-slop` both show in the skill list now.
- Repos: the 6 worth studying are snapshotted in `repos/` (verdicts in `repos/README.md`, 14 MB, no `.git`, lead-list zips excluded; GTM Strategist added by Rahul's call). All 14 full clones stay at `E:\Reference\gtm-repos\`.
- Weight: repo clones moved out of the workspace first, then the 5 worthwhile ones came back as snapshots. Scraped pages, retired-company files, old plans, templates archived to `Old/Old (24th September 2026)/` (local only, gitignored).
- Context: `CLAUDE.md` is the rulebook, tool setup is in `.claude/TOOLS-REGISTRY.md`. Posting cadence set: LinkedIn 3/week, X 5/week.
- Loop test: 3 post angles written from `study/gtm-repo-landscape.md`. Angle A1 has a spine waiting for Rahul's rough draft: `Work/posts/drafts/2026-09-24-readme-skim-vs-full-read.md`.
- GitHub: private repo `Rahul0406-mine/rahul-workspace`. `CLAUDE.md` has a "Running from GitHub" section for phone and web sessions.

**Goal contribution:** infrastructure for objectives 1 and 2, plus first study-to-post output (angles and one spine). No post shipped yet.

## Key Decisions

- Layout: Second Brain = knowledge only, `Work/` = things that ship. Test: does it produce an output someone else sees.
- Live threads: BENCH playbook, Carousel Creator, Video Editor. Apify sourcing pipeline archived as an active thread (output stays in `dream100-research/posting-machine-ai-2026-08-28/`).
- `draft-post` is two passes because `anti-ai` only passes a human-authored base draft. Claude writes the fact spine, Rahul writes the rough sentences, Claude interleaves. A fully AI-written post scores as AI on detectors.
- Command renamed `/week-check` so it never collides with the global `/weekly`.
- Old files are archived, never deleted. `Old/`, `.env`, `.mcp.json` never go to GitHub.
- Global `E:\.claude\` untouched.

## Learnings

- `Move-Item` into an existing empty directory replaces it with the source's contents instead of nesting. Use explicit full target paths.
- In PowerShell, `@(@('a','b'))` flattens to one array. A single-pair replace list silently corrupted two files (repaired by hand).
- The audit claim "index says 14 repos, 7 exist" was wrong: 7 owner folders hold 12 clones, 14 listed.
- `gh` was not logged in on this machine, but the stored git credential (gho_ token, repo scope) worked for repo creation and push.

## Open Items (Issues Ledger per `HARNESS.md`)

- **Rahul's rough draft for A1** is the blocker for the first real post. Write 2 minutes from the spine, then run `draft-post` pass 2.
- **Global layer conflicts (Rahul to decide):** `E:\.claude\CLAUDE.md` read-order (7 files) vs this project's 3-file rule; `E:\.claude\MEMORY.md` still describes Carousel and Agency-vertical work; `E:\.claude\context-inject.md` is 55 KB; global `/weekly`, `/daily`, `/status` assume revenue and pipeline; global session-start hooks still inject the global handoff.
- **Provenance (pillar 5 UNKNOWN):** only `study/gtm-repo-landscape.md` carries `source` and `last-verified`. `dream100-research/` notes do not. `gtm-job-source-stack.md` was reconstructed from an unsaved session.
- **Not audited:** the 30 BENCH Phase docs and `handovers/` (Miro/Notion/repo comparison docs 07, 07b, 07c may be deliberate duplicates).
- **Phone sessions have no MCP tools or API keys** (by design, secrets stay off GitHub). Anything needing them waits for the laptop.
- **Failing MCP servers unrelated to this work:** `penpot`, `magic` (API key reset), `google-workspace`.

## Next

- Rahul writes the A1 rough draft, then `draft-post` pass 2 (interleave, anti-ai, de-slop, save).
- Run `study` on a new source to feed angles A4 onward.
- BENCH outreach artifact (Phase 3 completion) into `Work/playbooks/`.
- Run `/week-check` at the end of the first full week and record the after-scores.
- Resume video editor or carousel work only after one post has shipped through the loop.
