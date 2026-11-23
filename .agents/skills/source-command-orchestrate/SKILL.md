---
name: "source-command-orchestrate"
description: "Switch orchestration on or off for this chat, or show its state"
---

# source-command-orchestrate

Use this skill when Rahul types /orchestrate or asks for it by name. It is the Claude Code command `orchestrate`, kept in `.claude/commands/orchestrate.md`. Where the text below says $ARGUMENTS, use what Rahul wrote after the command name.

Argument: $ARGUMENTS

1. Find this chat's folder: the folder in `.machine/chats/` whose `session.yaml` has this session's id.
2. The switch lives in that folder's `orchestrate.yaml`, whose first line is `orchestrate: on` or `orchestrate: off`. A missing file means off.
3. Act on the argument:
   - `on [task folder name]`: write `orchestrate.yaml` in the chat folder with these lines:
     - `orchestrate: on`
     - `task: <task folder name from the argument; if it is missing, ask Rahul once>`
     - `plan: <the current plan file from this chat's state.yaml; if empty, the plan in the orchestrate.yaml of the chat named by continues in session.yaml; else empty>`
     - `worker_warning_tokens`, `worker_block_tokens` and `orchestrator_tokens`: the values under `caps` in `.claude/orchestration.yaml`.

     Also write `route: on` to `route.yaml` in the chat folder, because orchestration needs the role agents. Create `.machine/Building/<task>/briefs/` and `.machine/Building/<task>/progress/` when they are missing. Reply in one line: orchestration is on for the task; the rules are in `.claude/orchestration.yaml`; the rules reach me from the next message on.
   - `off`: write `orchestrate: off` to `orchestrate.yaml` and keep the other lines. Leave `route.yaml` as it is. Reply in one line: orchestration is off; routing stays as it was.
   - `status` or empty: change nothing. Reply with on or off, the task, the running workers from `active-agents.json` (count and types), and the finished worker runs from `models.jsonl` (lines with event `finished`, count per agent type).
   - anything else: change nothing and reply with the three valid arguments.
4. Touch no file or folder other than those named above.
