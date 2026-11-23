---
name: "source-command-week-check"
description: "Weekly review against the job-hunt mission. Reports progress and scores the 7 HARNESS pillars."
---

# source-command-week-check

Use this skill when Rahul types /week-check or asks for it by name. It is the Claude Code command `week-check`, kept in `.claude/commands/week-check.md`. Where the text below says $ARGUMENTS, use what Rahul wrote after the command name.

Weekly review for this workspace. Named `/week-check` on purpose so it never collides with the global `/weekly`, which assumes a business, revenue and a pipeline. Those do not exist here. Be short: bullets, no paragraphs, no em dashes.

## Gather (read-only, measure, do not guess)

1. `Brain/MACHINE/knowledge/study/`: notes with modified date in the last 7 days, and any raw captures that moved from `resource` to `studied` status.
2. `Work/job-hunt/company-research/`: any new or updated company playbook this week, and its status (research, building, submitted).
3. `Work/content-creation/angles.md`: count of angles by status (idea, drafted, shipped).
4. `Work/content-creation/drafts/` and `Work/content-creation/shipped/`: files added in the last 7 days.
5. Posting cadence target: read the `Posting cadence target` line in `CLAUDE.md`. If missing or no number, say the target is UNKNOWN. Do not invent one.
6. Job-hunt signal: postings reviewed, replies received, interviews, anything read from a real hiring manager or posting this week. Read by hand, per `.claude/docs/human-truth.md`; do not infer this from file activity alone.

## Output (max 18 lines)

**Mission progress**
- Job hunt: companies researched, playbooks in progress or submitted, any reply or interview.
- Study: notes written this week, what they fed.
- Posting: drafted, shipped, vs target.

**HARNESS pillars** (PASS / FAIL / UNKNOWN, one clause of evidence each; UNKNOWN is never neutral; a PASS with nothing behind it scores UNKNOWN, not PASS)
1. Signal-to-noise: anything in the workspace that does not serve the mission.
2. Freshness vs cadence: last activity per mission thread vs the target.
3. Single source of truth: any fact stated in two places, any pointer to a folder or file that does not exist.
4. Retrieval accuracy: does `Brain/MACHINE/knowledge/index.md` match what is on disk.
5. Provenance: new notes or claims missing a source, a `last-verified` date, or an evidence tier.
6. Goal-alignment: which part of the mission this week actually advanced, and which did not.
7. Reality contact: what real human signal (replies, calls, quotes, hiring-side language) came in this week. Zero is a FAIL, state it plainly, don't soften it.

**Next**: top 3 actions, ranked by goal-alignment x urgency x dependency.

Any FAIL or UNKNOWN goes into `.machine/HANDOFF.md` under "Where each project is", as a blocker of the project it belongs to (or under Workspace).
