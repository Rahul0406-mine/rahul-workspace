<!--
Workflow template, v1, 2026-10-09 (S0).
Sources: old global _WORKFLOW-TEMPLATE.md (purpose, trigger, steps, handoff state) plus DEC-009 and DEC-038.
This file is for Rahul to read. Claude runs the pipeline from the step file, not from this file.
Copy next to the section's outputs (e.g. Work/<area>/workflow.md). Replace every <...>. Delete this comment.
-->

# Workflow: <name>

Section: <id>. Step file: `.claude/pipelines/<id>.yaml`. Updated: <date>.

## Purpose

<What this workflow produces and for which project. Two lines at most.>

## Trigger

<What starts a run: a command, a schedule, or what Rahul says or hands over.>

## How it runs

Steps run one after another without check-ins. A run stops only when a gate fails or a step needs Rahul's judgement (DEC-038). Anything that reaches a real person stays a draft.

## Steps

### Step <N>: <name>

- **Input:** <what the step receives>
- **Done by:** <agent name, script, or main thread>
- **What happens:** <one or two lines>
- **Output:** <file and path>
- **Gate:** <what is checked before the next step; script or checklist>
- **Stops for Rahul when:** <condition, or "never">

## When it is done

These exist when a run finishes:

- <artifact> at `<path>`
- <tracker line> in `<path>`

## Known limits

- <what this workflow does not cover yet>
