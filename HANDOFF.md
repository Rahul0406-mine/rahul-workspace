---
created: 2026-08-02T17:11
updated: 2026-09-29T00:00
---
# HANDOFF

Local, project-scoped handoff doc. Read this at the start of a session. Current state only, overwritten each time. Session detail lives in `handovers/`.

## What Was Just Done (2026-09-29, harness redesign + job-hunt tooling)

Two jobs this session. Full detail: `handovers/2026-09-29-harness-redesign.md` and `handovers/2026-09-29-job-hunt-tools-setup.md`.

**Harness redesign:**
- Root `CLAUDE.md` cut from 11.5 KB to 3.8 KB, points out to `.claude/docs/` (`git.md`, `handoff.md`, `layout.md`, `human-truth.md`, `session-pipeline.md`, `job-hunt.md`, `cloud-sessions.md`).
- Mission reframed around getting hired: remote GTM Engineer, full-time, by 2026-12-31. Study and posting now serve that, not the other way round.
- `human-truth.md`: evidence tiers (T1 real quote to T4 my inference), two-seat rule, agent-panel roles named but not yet scripted.
- `.claude/HARNESS.md` v2: pillar 7 (reality contact), a PASS must cite evidence or scores UNKNOWN, stop rule (same failure twice, stop and ask). `/week-check` updated to match.
- Git gate simplified to two zones: autonomous workspace writes, Rahul-only git actions and deletes.
- BENCH closed, kept as reference, no further work. Next company picked fresh from an actual open GTM Engineer posting.
- Pulled 2 missing repos (`LeadMagic/gtm-skills`, `marketinguys/awesome-gtm-engineering`) into `repos/`, verdicts pending.
- Global `E:\.claude\IDENTITY.md` and `USER.md` fixed (stale "building a business" framing removed), affects all of Rahul's projects.
- Leak test confirmed: subagents inherit nothing unless it's put in the prompt.

**Job-hunt tooling:**
- Evaluated and kept `JobSpy` (job-posting scraper, no login, low risk) and `StaffSpy` (LinkedIn staff scraper, needs Rahul's login, real account-ban risk, his call to keep it and go slow).
- Installed both in an isolated venv (`.venv-jobtools/`, gitignored) after a global-Python install accidentally downgraded `numpy` and broke `tensorflow-cpu`/`opencv-python` compatibility; caught and fixed within the same session.
- Documented both, with the pacing rule, in `.claude/TOOLS-REGISTRY.md`.

**Goal contribution:** built the operating system the job-hunt goal runs on, and the tooling for its first step (find postings, find who to write the playbook for). No posting pulled, no company research or application produced yet.

## Key Decisions

- Approval model: ask what's needed up front, then run the task to a finished output without checking back mid-task. Rahul reviews the output, not the steps. Why: matches how Rahul actually wants to work, confirmed explicitly after an early conflict with the global `USER.md` default of "ask before every step."
- Don't build structure for a deliverable we haven't produced once yet. Why: caught myself pre-designing a playbook skeleton and a detailed pipeline before ever running one; Rahul corrected it directly. `job-hunt.md`, `session-pipeline.md`, `human-truth.md`'s panel roles all stay deliberately thin.
- Job hunt is the top objective, GTM Engineer roles only, no adjacent titles. Why: Rahul is entering the field new, with no resume in it; a custom company playbook substitutes for a resume, so the target has to be narrow and real, not a wide net.
- $50k pay floor is a flag, not a filter. Why: Rahul is new to the field, so a technically-below-market offer isn't an automatic no.
- StaffSpy stays installed despite real ban risk. Why: the hiring-side research it enables (real names, real titles) is genuine evidence for the two-seat rule, not a guess; Rahul accepted the risk on the condition of going slow, one account at a time.
- Job-hunt Python tools go in an isolated venv, never the machine's global Python. Why: the first install proved the risk immediately by downgrading `numpy` and breaking unrelated tools already on the machine.

## Learnings

- A subagent's isolation is real, confirmed by test, but only holds if I never paste project context into a "cold" agent's prompt by habit.
- A `.claude/rules/*.md` file loads as project instructions every session regardless of the root `CLAUDE.md`; the exa setup guide had been doing this unnoticed. Anything meant as reference, not standing instruction, belongs in `.claude/docs/` or `TOOLS-REGISTRY.md`, not `rules/`.
- Global `IDENTITY.md`/`USER.md` edits apply to every project of Rahul's, not just this one; worth flagging explicitly before editing them, which is what happened here.
- Installing a Python package with a bare `pip install` on this machine hits the global environment and can silently break unrelated tooling (numpy/tensorflow/opencv here); always check for an isolated environment first, or make one.
- Global session-end hooks and skills (the session-end-signal hook, `save-session`) assume a setup this project explicitly opts out of (global `HANDOFF.md`, Obsidian). This project's own `.claude/docs/handoff.md` is the rule that applies here; the global versions get skipped, not blindly followed, on a "stop here" trigger.

## Open Items

- Playbook format, submission ownership, and whether a target company must currently be hiring: all TBD, decided per company.
- `repos/README.md`'s two new snapshots (`LeadMagic/gtm-skills`, `marketinguys/awesome-gtm-engineering`) have no verdict yet (pending, by instruction).
- StaffSpy: which LinkedIn account to run it on (primary vs secondary) not yet settled, only "go slow" confirmed.
- Nothing this session was git-staged or committed; that's Rahul's action per `.claude/docs/git.md`. `.gitignore` has uncommitted changes (`.venv-jobtools/`, `*.pkl`).

## Next

- Pick the first post-BENCH company from an actual open GTM Engineer posting (JobSpy can pull the list) and run it through the new pipeline for real. This is the test of whether `session-pipeline.md` and `human-truth.md` hold up in practice.
- Rahul reviews the harness redesign and tooling; git add/commit/push is his call, not automatic.
- Read `handovers/2026-09-29-harness-redesign.md` and `handovers/2026-09-29-job-hunt-tools-setup.md` for full detail before continuing this thread.
