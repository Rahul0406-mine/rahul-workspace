# HARNESS.md: Self-Evaluation Framework

Why this exists: reorganizing/acting without a way to judge whether any of it
matters is just repeated motion. This is the check every non-trivial task in
this project runs through before and after execution.

## The 6 Pillars

1. Signal-to-noise ratio: is this actually relevant, or dead weight.
2. Freshness vs. actual work cadence: current relative to real activity.
3. Contradiction rate / single source of truth: one canonical place per fact.
4. Retrieval accuracy: right memory/context surfaced for this task.
5. Provenance / traceability: why this is stated, when last verified true.
6. Goal-alignment: does this serve one of the three 2026 year-end objectives
   (study GTM engineering + turn it into public content; post consistently on
   LinkedIn/X; Dream 100: active since 2026-09-23, research a real company, build a
   spec campaign or playbook, publish it as build-in-public content) or is it dead
   weight from something retired.

## The Task Loop: Pre-Gate → Why → What → How → Close

Runs once per task, not per message.

PRE-GATE (pillars 1,3,4,5): is current context clean enough to reason from?
  2+ pillars UNKNOWN → stop, surface the gap, don't force an answer through.

WHY (pillars 6,2): does this still serve the actual goal, right now?
  Includes WHEN-priority: multiple competing tasks rank by
  goal-alignment × urgency × dependency, not gut feel.

WHAT: scope, bounded by WHY. Don't let a "what" survive its own "why."

HOW (pillars 3,5): does the method introduce a contradiction, is it traceable.

[ACTION]

CLOSE: re-score all 6. Sets WHEN-recheck (a revalidation trigger, so nothing
goes stale silently). FAIL/UNKNOWN that isn't resolved logs to the Open Items
section of this project's HANDOFF.md: not archived-and-forgotten.

Skip the loop for trivial/read-only actions. Required for anything that
writes, deletes, ships externally, or changes shared state.

## Scoring

Every pillar/gate returns PASS / FAIL / UNKNOWN: never a silent binary.
UNKNOWN is not neutral: it lowers confidence and must be stated, not swallowed.
Distinguish "not applicable" (clean skip) from "applicable but ungradable"
(real gap, name it).

## Task boundary

Fixed rule, not per-task-type variants: a new task starts when WHY changes.
Task type only helps recognize the shift, it doesn't get its own rule.

## Closure

FAIL/UNKNOWN outcomes go in this project's `HANDOFF.md` under an Open Items
section, scanned at session start, raised unprompted once stale: not
rediscovered by accident later.
