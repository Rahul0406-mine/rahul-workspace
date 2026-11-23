---
name: "source-command-wrap-up"
description: "Save everything about this chat so it is safe to /clear or /compact"
---

# source-command-wrap-up

Use this skill when Rahul types /wrap-up or asks for it by name. It is the Claude Code command `wrap-up`, kept in `.claude/commands/wrap-up.md`. Where the text below says $ARGUMENTS, use what Rahul wrote after the command name.

Wrap up this chat so nothing is lost when Rahul runs /clear or /compact.

Other chats may be wrapping up at the same time. Shared records (`.machine/HANDOFF.md`, `.machine/decisions.jsonl`, `.machine/parked.jsonl`, `.machine/workspace.yaml`) are written only under the records lock; the records guard hook blocks any other write. Every time written to a file comes from the clock (`records.py now`), never from memory. Below, `records.py` means `python3 .machine/scripts/records.py`.

1. Finish or stop at the end of the current step. Do not start new work.
   - Orchestrated chat (`orchestrate.yaml` in the chat folder says `orchestrate: on`): launch no new worker. Wait for running workers to return (`active-agents.json`); if one must be stopped, its progress file in `.machine/Building/<task>/progress/` holds its place. Name every unfinished step and its progress file in `next` in step 2.
2. Overwrite this chat's `state.yaml` in `.machine/chats/<date>-<title>/`: current plan, plans list with status, step, checklist (each step's true status), done, next, open questions, decision ids, parked ids, and `summary`: 3 to 5 lines on what this chat was about and where it ended. Set `updated` from `records.py now`.
3. Make sure every approved plan in this chat is saved as `plan-<name>.md` with its title and one-line purpose, and listed in `state.yaml`.
4. If this session built anything in `C:/Users/DELL/.claude/dev-mods/<this session id>/`, copy each folder to `.machine/Building/<name>/` with a `placement.yaml` (file, live path, status). The dev-mods folder belongs to this session only.
5. Take the records lock: `records.py lock`. If it is busy, wait as it says and try again; never write the records without it. After taking it, re-read every record you will change: another chat may have changed it since you last read it.
6. New decisions and ideas for later: pass each as one JSON object without an id to `records.py add-decision` or `records.py add-parked` on stdin. The script gives the next id; put the ids it prints into `state.yaml`. Never pick an id yourself.
6b. Run `python3 .machine/scripts/meta.py unfiled` and show Rahul any item it lists (no project or topic) and any proposed new subtags from this chat; file them on his answer. Make sure `session.yaml` has `projects` set and every new record carries its `meta` tag (`records.py` adds it).
7. If files were created, moved or retired: update `.machine/workspace.yaml`.
   Then refresh Rahul's timeline page: `python3 .machine/scripts/changed.py --days 14 --md` (writes `Brain/MACHINE/timeline.md`, the same data the Orca Timeline panel shows).
8. Read `scope` in `session.yaml`. If it is `off-scope`, do not touch `.machine/HANDOFF.md`; state in the report that it was skipped and why. If `scope` is empty, ask Rahul before deciding. If it is `job-hunt`, `content-creation` or `workspace`, edit `.machine/HANDOFF.md` in place:
   - Keep the sections and their order from `.claude/templates/handoff.template.md`. Never add a section. If HANDOFF is missing or broken, rebuild it from that template and the chat states in `.machine/chats/`.
   - Edit only the lines this chat changed. Lines about other work stay as they are, even if another chat wrote them a minute ago.
   - Something built from the plan: remove it from Planned and add it to Built with its live path. A finished build collapses to one line in Built.
   - Something dropped: remove it from Planned and from Where each project is.
   - No chat summary, session history, decisions, rules or tool notes in HANDOFF. Each chat's summary lives in its own `state.yaml`; the start hook and `/lets-continue` list recent chats with `records.py recent`.
   - If HANDOFF passes 80 lines, shorten the lines this chat touched before saving. Then run `records.py stamp-handoff` to set `updated`.
9. If the chat has no title yet, agree one with Rahul. Then run:
   `python3 .machine/scripts/save-conversation.py --slug <title>`
   The script also copies every worker log of this session into `.machine/chats/<chat>/agents/` with an `index.yaml`.
10. Last command, in one shell call: `records.py wrapped` then `records.py unlock`. `wrapped` writes the clock time to `wrapped` in `session.yaml` and to `ended` and `updated` in `state.yaml`; the sweep counts any change logged more than 3 minutes later as unwrapped work.
11. Report in 3 lines: what was saved, the chat folder path, and "Safe to /clear (new task) or /compact (same task)."
12. Orchestrated chat whose work is not finished, in a normal wrap-up only (never in Idle mode and never when wrapping another chat) (Rahul's rule: the work continues until it is complete): start the successor orchestrator with `start_session` (fresh context, this workspace) and the brief under `successor` in `.claude/orchestration.yaml`, filled with this chat folder, the task and the plan file. Say in the report that the successor started and link it. Never start one for a chat that is not orchestrated.

## Wrapping another chat

When the start hook or `/lets-continue` lists a chat that did work and never wrapped up and was idle 50 minutes or more, it is wrapped automatically in the background (`.claude/hooks/sweep-wrap.py` runs `idle-wait.py --now` per chat, one after another; Rahul's rule 2026-11-11, no yes needed). Do not wrap such a chat by hand unless its `idle-wrap-up.failed` shows a failure and Rahul asks. Chats active in the last 50 minutes, with running workers, with a wrap in progress, or whose last wrap failed with no new activity are skipped. A manual wrap works from its files, never from guesses:
- Read its `session.yaml`, `state.yaml`, plans and `changes.jsonl`, and the end of its session log `C:/Users/DELL/.claude/projects/E--Workspace/<its session id>.jsonl` (the last messages say where it ended).
- If its idle timer is still armed, stop it first: run `python3 -c "import sys; sys.path.insert(0, '.claude/hooks'); import chat_lib; chat_lib.stop_idle_waiter('<its folder>')"`.
- Run the steps above for that chat, passing `--session-id <its session id>` to `records.py wrapped`, and save its transcript with `python3 .machine/scripts/save-conversation.py --session-id <its session id> --quiet`. Take the lock from this chat as usual.
- Set `status: closed` in its `session.yaml`.

## Idle mode

Arguments: `$ARGUMENTS`. If they start with `idle`, this is the automatic idle wrap-up (`.claude/hooks/idle-wait.py`) and nobody is present:
- The chat folder is the path after `idle`. Use it; do not look for another.
- The records lock is already held for this chat by `idle-wait.py`; `records.py lock` confirms it.
- Step 6: write each JSON object to a file in the chat folder with Write, then run `records.py add-decision --file <that file>` (only `records.py` commands are allowed in the shell here).
- Never ask a question. Anything that needs Rahul goes into `open_questions` in `state.yaml`.
- Step 8: if `scope` is empty, set it in `session.yaml` only when the plan and the changed files clearly show one project (job-hunt, content-creation or workspace); if it is not clear, leave it empty. Then, with a scope set, edit `.machine/HANDOFF.md` as in step 8; with none, do not touch `.machine/HANDOFF.md` and add "scope not set, HANDOFF skipped by the idle wrap-up" to `open_questions` in `state.yaml`. Never use off-scope as a guess.
- Skip step 9: no title, no rename, no transcript save (the idle script saves the transcript).
- Step 11: report in 3 lines without the "Safe to /clear" line.
