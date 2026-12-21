---
description: Show the open tasks in order and continue the approved plan from its first open step
---

Continue the work Rahul already planned. Show only open tasks, never history. Do not ask permission for a step an approved plan already covers.

Arguments: `$ARGUMENTS`. If there is a topic (for example `jev` or `content`), narrow every step below to the work that matches it.

0. **Pull first. GitHub is the source of truth for progress.** Before reading anything, in the first reply: `git fetch --all --prune`, then `git pull --ff-only` on the current branch. Never stash, reset, merge or switch branches to make the pull work. Read progress from the latest `origin/main`, not from local files: `git show origin/main:NOW.md`, `git ls-tree` and `git show` for `Brain/MACHINE/decisions/`, handoffs and plans, `git log origin/main` and `gh pr list` for what was finished or is waiting. A local file counts only for work not yet pushed; name it in Warnings as "not on GitHub". If the fetch or pull fails, say so in Warnings before reporting.
1. **Already loaded?** If this chat already holds a restored state (the start hook printed "CHAT STATE RESTORED" after a compact or resume), report from it and skip steps 2 and 3 (step 0 still runs).
2. **Read `NOW.md`** and the newest files in `Brain/MACHINE/decisions/`, both from `origin/main` (step 0).
3. **Recent and unwrapped chats.** Run `python3 .machine/scripts/records.py recent` and `... records.py sweep` (skip if the start hook already printed both in this chat). Several chats may run in parallel: read all of them, skip `off-scope` chats. The newest chat does not own every task; each task belongs to the chat whose plan holds it.
4. **Unwrapped chats.** Those idle 50 minutes or more are wrapped automatically in the background: start `python3 .claude/hooks/sweep-wrap.py --session-id <this chat> &` unless the start hook already did. Mention one only if its failure blocks the work being continued.
5. **Records.** State lives in `NOW.md`, decisions and ideas for later in `Brain/MACHINE/decisions/`. `records.py` and the records lock do not exist here: skip any step that calls them.
6. **Rebuild the open tasks from the newest plan, not from chat summaries.**
   - Find the newest chat whose `state.yaml` has a plan with a checklist step that is not `done` or `dropped`. That plan and its checklist are the primary source and order. A task in `next` that is not in a checklist counts only if no plan covers it.
   - Facts: read each chat's `facts` list. The latest statement by Rahul wins over an older one; a fact marked `superseded` is ignored.
   - Questions: for every `open_questions` entry, look for the answer in later chats' `facts`, `done` and `summary`, in `Brain/MACHINE/decisions/`, in NOW.md, and if still unsure in the end of the later chats (`python3 .machine/scripts/read-chat.py show <session id>`). A question already answered is dropped and never shown or asked again. Keep only the unanswered part of a partly answered one. A task is not a question: put it in the open tasks with its owner.
   - Check before claiming: every path the next step names exists; no decision dated on or after NOW.md's updated date contradicts it; a step tied to a date or time (a run window, a trial end) is compared with the current time from `records.py now`; if NOW.md says two different things about one item, name the conflict and do not pick a side.
7. **Pick the next step.**
   - Resume the first checklist step with status `doing`; otherwise the first with `todo`. Never jump ahead.
   - If it belongs to Claude and nothing blocks it, start it in this reply: set the chat title and `scope` as CLAUDE.md says, write `continues: <chat folder>` into this chat's `session.yaml` under `title`, copy that plan's `checklist` into this chat's `state.yaml` as it stands, save or link the plan, then work as CLAUDE.md step 4 says (a plan already approved is not planned again).
   - If it belongs to Rahul (a choice, an approval, an action no file can show), ask only that one question and wait. If an action cannot be checked from files (a message sent, a key rotated), ask whether it is done; skip any item his `facts` already answer.
   - If the plan has no open step: say the plan is complete, do not invent a task; use the next unambiguous item in `NOW.md`, else show the open tasks and ask what to approve.
   - Orchestrated work (`orchestrate.yaml` says `orchestrate: on`): the same first open step; list any progress file in `.machine/Building/<task>/progress/` with `status` `working`, `stopped at context limit` or `stopped on unclear spec`, and any block row for a read-only worker in that chat's `hook-events.jsonl`; the next worker resumes from it; never start a duplicate of a worker still running.
8. **Parked ideas.** Show at most three with `status: parked` whose `when` or `review_at` is now met, only if unrelated to the plan; they never replace the plan's next step.
9. **Report** in this form, nothing else, no history, no resolved questions:

```
Open tasks:
1. <task> (owner: Rahul or Claude; status: todo, doing or blocked)
Starting now: <first Claude step, or none>
Waiting on Rahul: <one necessary choice or action, or none>
Due parked ideas: <omit if none>
Warnings: <lock held, missing path, conflict, failed wrap that blocks the work; omit if none>
Orchestration: <task, step n of total, stopped workers; omit if not orchestrated>
```

Then do the "Starting now" step in the same reply; do not stop after the report. A successor orchestrator started by `/wrap-up` step 12 does the same with `/orchestrate on <task>`.
