# HARNESS.md: Self-Evaluation Framework

Why this exists: reorganizing/acting without a way to judge whether any of it
matters is just repeated motion. This is the check every non-trivial task in
this project runs through before and after execution. v2, 2026-09-29: added
pillar 7 (reality contact) and the evidence requirement, since a workspace can
score clean on pillars 1-6 and still be full of invented buyer or hiring-manager
belief. See `.claude/docs/human-truth.md` for the rule this pillar enforces.

## The 7 Pillars

1. Signal-to-noise ratio: is this actually relevant, or dead weight.
2. Freshness vs. actual work cadence: current relative to real activity.
3. Contradiction rate / single source of truth: one canonical place per fact.
4. Retrieval accuracy: right memory/context surfaced for this task.
5. Provenance / traceability: why this is stated, when last verified true.
6. Goal-alignment: does this serve getting hired as a remote GTM Engineer by
   2026-12-31 (study GTM in depth, build company playbooks as applications,
   post consistently on LinkedIn/X as proof of work), or is it dead weight
   from something retired.
7. Reality contact: did this week's or this task's work touch a real human
   signal, replies, calls, quotes, posting reactions, hiring-side language
   from an actual posting. Zero contact is a FAIL even when every other
   pillar is clean. Files being tidy is not evidence that anything true was
   learned about a person.

## The Task Loop: Pre-Gate → Why → What → How → Close

Runs once per task, not per message.

PRE-GATE (pillars 1,3,4,5): is current context clean enough to reason from?
  2+ pillars UNKNOWN → stop, surface the gap, don't force an answer through.

WHY (pillars 6,2): does this still serve the actual goal, right now?
  Includes WHEN-priority: multiple competing tasks rank by
  goal-alignment × urgency × dependency, not gut feel.

WHAT: scope, bounded by WHY. Don't let a "what" survive its own "why."

HOW (pillars 3,5,7): does the method introduce a contradiction, is it
  traceable, and where any claim touches a real person, does it carry an
  evidence tier per `.claude/docs/human-truth.md`.

[ACTION]

CLOSE: re-score all 7. Sets WHEN-recheck (a revalidation trigger, so nothing
goes stale silently). FAIL/UNKNOWN that isn't resolved goes under "Where each project is"
in `.machine/HANDOFF.md` as a blocker: not archived-and-forgotten.

Skip the loop for trivial/read-only actions. Required for anything that
writes, deletes, ships externally, or changes shared state.

## Scoring

Every pillar/gate returns PASS / FAIL / UNKNOWN: never a silent binary.
UNKNOWN is not neutral: it lowers confidence and must be stated, not swallowed.
Distinguish "not applicable" (clean skip) from "applicable but ungradable"
(real gap, name it).

A PASS must cite what makes it true (a file path, a quote with its tier, a
command's output). A PASS with nothing behind it is scored UNKNOWN, not PASS.
This is the difference between the harness proving something happened and
the model merely claiming it did.

## Stop rule

The same approach failing the same way twice means stop, don't try a third
variant blind. Either change the approach or surface the block and ask.

## Task boundary

Fixed rule, not per-task-type variants: a new task starts when WHY changes.
Task type only helps recognize the shift, it doesn't get its own rule.

## Closure

FAIL/UNKNOWN outcomes go in `.machine/HANDOFF.md` under "Where each project is", scanned
at session start, raised unprompted once stale: not rediscovered by accident
later.
