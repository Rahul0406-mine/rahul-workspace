# 2026-09-29: Harness redesign

## Where it got to

Rebuilt the workspace's harness across a multi-turn conversation (started from two X captures on "harness engineering" for coding agents, plus a loops-and-graphs article). Landed on a harness built for human-facing GTM work, not software: evidence tiers, a two-seat rule, and a small root `CLAUDE.md` that points out to `.claude/docs/`.

Concrete changes made:
- Pulled the two missing repos from Suprva02's playbook (`LeadMagic/gtm-skills`, `marketinguys/awesome-gtm-engineering`) into `repos/`, upstream instruction files neutralized, verdicts marked pending in `repos/README.md`.
- Ran a leak test: confirmed a fresh subagent inherits nothing from this session unless put directly in the prompt. Basis for the human-truth panel design.
- Reworded the 6 raw X captures in `Second Brain/study/` from "not yet studied" to "resource, studied when a task uses it"; updated the `study` skill to match.
- Closed BENCH (`Second Brain/dream100-research/bench-job-application/`): kept in place as a reference sample, no further work, marked in `Second Brain/index.md`.
- Fixed global `E:\.claude\IDENTITY.md` and `USER.md`: dropped stale "building a business" framing, wrote in the actual current focus (GTM Engineer job hunt) and the new approval model. These files are shared across all of Rahul's projects, not just this one.
- Rewrote root `CLAUDE.md` from 11.5 KB to 3.8 KB (58 lines). New `.claude/docs/`: `git.md`, `handoff.md`, `layout.md`, `human-truth.md`, `session-pipeline.md`, `job-hunt.md`, `cloud-sessions.md`. Folded the tool-discovery protocol and the exa MCP setup guide into `.claude/TOOLS-REGISTRY.md`, deleted `.claude/rules/exa-ai-setup-guide.md` (it was auto-loading as project instructions every session).
- `.claude/HARNESS.md` v2: added pillar 7 (reality contact), the rule that a PASS must cite evidence or score UNKNOWN, and a stop rule (same failure twice, stop and ask). `/week-check` updated to match, now reports job-hunt progress instead of a generic content-cadence check.
- Git gate simplified: old three-stage Working/Staging/Committing replaced with two zones (autonomous workspace writes, Rahul-only git actions and deletes).

## What I tried and ruled out

- A pre-built playbook skeleton/template: proposed, explicitly rejected by Rahul ("we don't know it yet"). Corrected the approach mid-session: `job-hunt.md` and `session-pipeline.md` stay deliberately minimal, with undecided items marked TBD rather than filled with plausible-looking structure.
- Pulling anything forward from BENCH's process into the new work: proposed, rejected ("it is bad, leave it"). Nothing carried over.
- A parallel review-panel design (cold reader, buyer seat, seller seat) was discussed and the roles are named in `human-truth.md`, but deliberately not scripted in detail yet, same reasoning.

## What is still open

- Objective ordering/wording for posting cadence (LinkedIn 3/week, X 5/week) carried forward unchanged; not reconfirmed this session.
- Playbook format, submission ownership (draft vs Rahul submits), and whether a target company must be currently hiring: all explicitly TBD per `job-hunt.md`, decided per company as we go.
- `repos/README.md`'s two new snapshots (`LeadMagic/gtm-skills`, `marketinguys/awesome-gtm-engineering`) still carry no verdict; left as pending on Rahul's instruction.
- Nothing in this session was git-staged or committed (per the new git gate, that's Rahul's action).
- Next real step: pick the first post-BENCH company from an actual open GTM Engineer posting, and run it through the new pipeline for real, which is what will actually test whether `session-pipeline.md` and `human-truth.md` hold up.

**Goal-contribution:** built the operating system the job-hunt goal now runs on; no company research or application produced yet this session.
