# Plan: S0 section standard and gate model

For: setting the one template every section (B1, T1, J1, J2, C1, H1) is built from, and settling how gates work, so J1 can start next session.

## Context
- The section proposal (`chats/2026-10-09-workspace-restructure-part-2/proposal-sections.md`) has been approved with the reordered sequence: S0 (short), then J1+J2, then C1. B1, T1, B2 and H1 come only when a real gap needs them.
- There is a conflict to settle. `.claude/harness/gates.yaml` v1 has global gates G0 to G5, and the review doc proposed a merged global set G0 to G7 plus W1 (D1). DEC-006 says gates are per task, not global. DEC-009 says each pipeline is a yaml step file run by one shared Python runner.
- Serves: Job Hunt (unblocks J1/J2) and Content (C1).

## Goal, output, done
- **Goal:** one section standard plus one gate model that does not contradict DEC-006 or DEC-009.
- **Output (4 files):**
  1. `.claude/sections/section.template.yaml`: the 6 parts of a section (information map, agent, pipeline, tools, gates, test), each with required fields.
  2. `.claude/pipelines/pipeline.template.yaml`: the step file format from DEC-009. Each step has: id, reads, does, writes, gate {type: script|checklist, check, pass_evidence, fail_action}.
  3. `.claude/harness/gates.yaml` v2: two layers.
     - Layer A, session gates: fixed for every task and already in CLAUDE.md Session Flow. Plan approved, hard rules, ship (anti-ai then de-slop, draft only), state recorded. Kept to 4.
     - Layer B, step gates: live inside each pipeline yaml, per task (DEC-006). gates.yaml holds only their schema, never their content.
  4. New lines in `decisions.jsonl`:
     - D1 as a superseding decision: the global G0 to G7 set is rejected in favor of Layer A plus Layer B.
     - D2: task types 1 to 7 map to sections. Type 7 Project and Type 6 Ops are not sections now.
     - Judgement gates: until the reviewer agent is discussed (DEC-007), they are a checklist Claude grades in the main thread.
- **Done when:** both templates exist, and gates.yaml v2 parses. A dry fill of `section.template.yaml` for J1 (in this chat folder, not live) covers every field without gaps. Nothing contradicts DEC-001 to DEC-037. Rahul approves each file.

## Method (copied, not invented)
- **CI pipelines (GitHub Actions jobs, steps and required checks):** each step declares its inputs and outputs and has a pass/fail check before the next step runs. That is Layer B.
- **Stage-gate (Cooper):** one fixed set of gate criteria across projects. That is Layer A.
- **Our own harness v1** (`gates.yaml`, `validate_run.py`, `contract.schema.json`): reuse its field names (check, pass_evidence, fail_action, na_when) so nothing is relearned.

## Files to read
`.claude/harness/{gates.yaml, flow.md, validate_run.py, contract.schema.json}`, `.claude/HARNESS.md`, `Work/job-radar/gates.py` (the only built step gate, R1), and Doc 1 sections 8 and 9 in the restructure-part-2 transcript.

## Steps (one file at a time, Rahul reviews each, DEC-012)
1. Write `section.template.yaml`. Rahul reviews.
2. Write `pipeline.template.yaml`. Rahul reviews.
3. Rewrite `gates.yaml` to v2. Mark `validate_run.py` and `flow.md` as stale in workspace.yaml; they get rewritten when the runner is built.
4. Dry-fill the template for J1 in the chat folder as the test.
5. Append the decisions, update workspace.yaml, state.yaml and HANDOFF.

## Assumptions to confirm
- **The runner is built in J1, not S0.** S0 only fixes formats. Why: keeps S0 to one session.
- **Folder names `.claude/sections/` and `.claude/pipelines/` are new.** Alternative: put both under `.claude/harness/`.
- **HARNESS.md pillars and W1 Outcome are out of scope.** They stay with /week-check.

## Change 1 (approved 2026-10-09, option A)
All templates live in `.claude/templates/`. Sources: Doc 2 (`Work/reviews/2026-10-09-templates-and-toolkit.docx`) plus the old global kit `E:\.claude\project\` (read once on Rahul's ask).
Templates, one at a time, Rahul reviews each:
1. section.template.yaml (moved here; filled sections still go to `.claude/sections/<id>.yaml`)
2. agent.template.md (Doc 2 3.4 + global Does not read, Stop behaviour)
3. workflow.template.md (global workflow template + Handoff State)
4. pipeline.template.yaml (Doc 2 7.3 + output rule + optional version field; filled ones go to `.claude/pipelines/`)
5. tools.entry.template.yaml (Doc 2 section 11)
6. script.template.py (global script pattern, clean paths)
Then gates.yaml v2, J1 dry fill, decisions, records.
Open: step chaining (stop every step vs stop at gates only); PyYAML install.
