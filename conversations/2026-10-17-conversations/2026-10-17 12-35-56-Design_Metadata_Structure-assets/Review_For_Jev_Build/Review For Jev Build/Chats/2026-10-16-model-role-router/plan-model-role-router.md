# Plan: Model role router

What it is for: when Rahul switches it on, Claude hands each piece of work to the right model by itself (Opus thinks and reviews, Sonnet executes, Haiku reads and extracts) and tells Rahul in the chat which model did what.

## Context

Today every piece of work in a chat runs on the one main model. Rahul wants the work split by role so that Opus tokens go only to thinking and reviewing. Claude cannot switch its own main model in the middle of a turn, because there is no tool for /model. What it can do is hand each job to a subagent, and each subagent can run on its own model. So the router works by passing jobs to three role agents. The main session stays the thinker.

Method source: Anthropic's subagent docs (the `model` and `tools` settings in `.claude/agents/<name>.md`, and the `model` setting on each Agent call). Our existing `log-io.ps1` pattern is used for logging. The hooks are built from scratch in that style.

## What gets built (in `Building/model-role-router/`, with `placement.yaml`)

1. **Three role agents** (`agents/reader.md`, `agents/executor.md`, `agents/reviewer.md`, live in `.claude/agents/`)
   - reader: Haiku. Tools: Read, Grep, Glob, WebFetch, WebSearch. Reads and extracts facts with file and line or URL. It never judges what matters and never writes anything.
   - executor: Sonnet. Tools: Read, Write, Edit, Grep, Glob, PowerShell. Carries out one fully written plan step and writes only inside `Building/<task>/`. It never touches records, git or live paths.
   - reviewer: Opus, starting fresh. Read only. Grades an output against the plan's "done", `decisions.jsonl` and the CLAUDE.md rules. It also checks any finding before it is reported.

2. **Routing rules** (`routing.yaml`, live at `.claude/routing.yaml`). These are the rules I follow when routing is on:
   - Use reader when a job reads more than about 3 files, any web pages, or one large file.
   - Use executor when a plan step is written out fully and is mechanical, such as building a file from a spec or a set of edits.
   - Use reviewer before showing a graded output, and on findings before they are reported.
   - Do the work myself for small reads, small edits, records (state, decisions, handoff), talking with Rahul, and planning.
   - Stop rule: after two fix rounds with no progress, stop and show Rahul.

3. **On and off switch**: a `/route` command (`commands/route.md`). `/route on`, `/route off` and `/route status` write `route: on|off` into this chat's `state.yaml`. It is off by default and set per chat.

4. **Rule injection hook** (`hooks/route-inject.ps1`, runs on UserPromptSubmit). When routing is on for this chat, it adds the short rules from `routing.yaml` to each prompt. When routing is off, it does nothing. This is what makes it automatic mid task.

5. **Model log hook** (`hooks/route-log.ps1`, runs on PostToolUse with matcher `Agent`). For each Agent call, it adds a line to the chat's `models.jsonl` with the time, the agent, the model, the job description and the tokens used. The model comes from the call's `model` setting, or else from the agent file. Agents without a model of their own are logged as the main model.

6. **Chat report hook** (`hooks/route-report.ps1`, runs on Stop). If agents ran this turn, it shows one line under the reply, for example `Models this turn: Haiku 5.5, read 6 job files | Sonnet 5.5, built placement.yaml | Opus 5.5 (main), plan and review`. It shows this even if I forget.

7. **Reply table**: `routing.yaml` also tells me to end each routed reply with a short "Models used" table (model, job, why that model).

8. **CLAUDE.md**: one line under Session Flow step 5, Execute: "When `route` is on in state.yaml, follow `.claude/routing.yaml`; handing work to role agents counts as Rahul's standing request." This is staged as a diff and is not applied until Rahul says to place it.

9. **settings.json**: three hook entries, staged as a diff.

10. Records: update `workspace.yaml` for the new files, and add one decision: routing by role, switched on per chat. This needs the records lock.

## What I know
- The CLI effort levels are low, medium, high, xhigh and max.
- Hooks receive `tool_input` for Agent calls, which includes `subagent_type`, `model` and `description`.
- The `chat-lib.ps1` helpers I will reuse are `Read-HookInput`, `Get-ChatDir`, `Add-JsonLine` and `Test-Headless`.

## What I am assuming
- A Stop hook's `systemMessage` shows to Rahul under the reply. I will check this in the test step. If it does not show, the reply table becomes the only report, and I will tell Rahul.
- Token counts are present in the Agent tool result. If they are not, the log leaves them out.

## Conflicts with decisions
- The jev-router week (to 2026-10-23) still chooses the main session model. This router only chooses helper models. Risk: if jev-router picks Haiku for the main session, then the thinker is Haiku. For routed chats, Rahul starts plain `claude --model opus`.
- The claude-jev subagent model picker stays off, so there is one picker only.

## Done means
- All files are in `Building/model-role-router/` with `placement.yaml` and diffs for CLAUDE.md and settings.json.
- Test in this chat after placement: `/route on`, then a task that reads about 6 files and builds one file. Expected: reader on Haiku and executor on Sonnet appear in `models.jsonl`, the hook line shows under the reply, and the table shows. With `/route off`, the same prompt hands nothing off.
- Graded against this plan, the decisions and the rules (no em dashes, no abbreviations).

## Steps
1. Write the three agent files.
2. Write `routing.yaml`.
3. Write the `/route` command.
4. Write the three hooks.
5. Write the CLAUDE.md and settings.json diffs and `placement.yaml`.
6. Grade the work, then Rahul says "place them".
7. Run the live test (needs a Claude Code restart for the agents and hooks).
8. Write records: decision, workspace.yaml, state.
