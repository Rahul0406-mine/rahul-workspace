# Project handoff: Rahul's GTM job-hunt workspace (updated 2026-12-22, with pull request 8)

## FIXED (only Rahul changes this section)
- Goal: Rahul gets hired as a GTM Engineer. No deadline. Build the GTM system and proof work first (4-phase method, Secfix is run 1); applications come after. (CLAUDE.md, NOW.md)
- Before any pull request is merged, write its handoff with the `handoff-audit` skill, committed in the same pull request; this project handoff is updated each time. (Rahul, Dec 22)
- Old bugs may live only in the history; a fresh auditor must never find one in the final product. A re-found old bug is a failed fix and a process fault. (Rahul, Dec 22)
- Full rules: `CLAUDE.md`.

## What this file is
One page for the whole product. Each pull request keeps its own handoff with the full bug log. This file holds the index, the state of each line of work, and what only Rahul can decide. Where this and a pull request handoff differ, the pull request handoff is the detail.

## Index of pull request handoffs
| Pull request | Work | Handoff | State |
| --- | --- | --- | --- |
| 8 | Secfix run 1 segment pilot (method-only dry run) | `Work/gtm/runs/secfix/handoffs/handoff-05.md` | open; round 5 fixes pushed, one targeted recheck by ChatGPT pending, Rahul's answers pending (B120 desk test, B121, B122) |
| earlier | GTM pipeline framework | `Work/gtm/runs/pipeline/handoffs/` | see that folder |

## State of the work
- GTM pipeline (Rahul's rules): `.claude/skills/gtm-pipeline/`. Secfix run 1 is the first run. Phase 1 gate: desk test passed on a vendor-story sample; Rahul's approval open. Segment step ran as a dry run, nothing selected.
- Job hunt: applications and outreach are drafts only, later.
- Audit method: handoff, one-line prompt, bug log with statuses, no blind audit unless Rahul asks.

## Lessons carried forward
- Round 4 of pull request 8 showed what breaks the loop: audits without a handoff, blind prompts, pasting an auditor's text without checking sources, and a stale project file (current-state.md) feeding an auditor a wrong rule.
- Check each fix against its source and by an agent that did not make it, before the next audit.

## For Rahul
Open questions are in section 16 of each pull request handoff. Right now: `handoff-05.md` section 16.
