---
description: Load a pipeline, check its inputs and put its steps on this chat's checklist
argument-hint: <pipeline name> [company]
---

Argument: $ARGUMENTS

1. Find this chat's folder: the folder in `.machine/chats/` whose `session.yaml` has this session's id.
2. Run `python .machine/scripts/check-pipeline.py <name>` through the command tool, adding `--company <company>` when a company is given. On exit 1, show Rahul the `fail:` lines and stop; change nothing.
3. On a pass, read the chat's `state.yaml`. If `checklist` holds any item that is not `done` or `dropped`, ask Rahul once whether to replace it. On no, stop.
4. Write the printed checklist into `state.yaml` as `checklist`, set `current` to `<name> run` plus the company when one is given, set `step` to the first checklist item, and set `updated` from `python3 .machine/scripts/records.py now`. Keep every other field.
5. Reply in a short list: the pipeline, its inputs result, the steps, the approval line from the pipeline file, and the first step to start.
6. Touch no file other than the chat's `state.yaml`.
