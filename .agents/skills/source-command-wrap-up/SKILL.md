---
name: "source-command-wrap-up"
description: "Save everything about this chat so it is safe to /clear or /compact"
---

# source-command-wrap-up

Use this skill when Rahul types /wrap-up or asks for it by name. It is the Claude Code command `wrap-up`, kept in `.claude/commands/wrap-up.md`. Where the text below says $ARGUMENTS, use what Rahul wrote after the command name.

Wrap up this chat so nothing is lost when Rahul runs /clear or /compact.

Other chats may be wrapping up at the same time, so re-read a file right before editing it. State lives in `NOW.md`, decisions and ideas for later in `Brain/MACHINE/decisions/`. `records.py` and the records lock do not exist here: skip any step that calls them.

1. Finish or stop at the end of the current step. Do not start new work.
   - Orchestrated chat (`orchestrate.yaml` in the chat folder says `orchestrate: on`): launch no new worker. Wait for running workers to return (`active-agents.json`); if one must be stopped, its progress file in `.machine/Building/<task>/progress/` holds its place. Name every unfinished step and its progress file in `next` in step 2.
1b. **Fact scan, before anything is saved.** Read the whole chat's messages from Rahul, not only the end (if the transcript is long, `python3 .machine/scripts/read-chat.py show <this session id>`). List every fact, correction, status change (a trial extended, a deadline, something he did or tried), commitment, task and answer to an earlier question that he stated. A fact he repeats counts as a miss of an earlier wrap-up: record it now. A fact is not a decision and is never dropped for being "one-off". His statement is recorded as his statement; do not write that it was independently checked.
2. Overwrite this chat's `state.yaml` in `.machine/chats/<date>-<title>/` with these keys, each once (never a repeated top-level key; always `decisions` and `parked`, never `decision_ids` or `parked_ids`): current plan, plans list with status, step, checklist (each step's true status), done, next (each item says whose task it is: Rahul or Claude), `facts` (one entry each: fact in plain words, source = date and a short description of where Rahul said it, status = current, corrected or superseded, as_of date when it matters), open questions, decisions, parked, and `summary`: 3 to 5 lines on what this chat was about and where it ended. Open questions: drop any that Rahul answered in this chat or that a later chat or decision answered; a task is a checklist or `next` item, not a question. Set `updated` from `records.py now`.
3. Make sure every approved plan in this chat is saved as `plan-<name>.md` with its title and one-line purpose, and listed in `state.yaml`.
4. If this session built anything in `~/.claude/dev-mods/<this session id>/`, copy each folder to `.machine/Building/<name>/` with a `placement.yaml` (file, live path, status). The dev-mods folder belongs to this session only.
5. Re-read `NOW.md` and `Brain/MACHINE/decisions/` before changing them.
6. New decisions and ideas for later: one file each, `Brain/MACHINE/decisions/<date>-<slug>.md`.
6b. Run `python3 .machine/scripts/meta.py unfiled` and show Rahul any item it lists (no project or topic) and any proposed new subtags from this chat; file them on his answer. Make sure `session.yaml` has `projects` set and every new record carries its `meta` tag (`records.py` adds it).
7. Skip: there is no workspace map file.
   Then refresh Rahul's timeline page: `python3 .machine/scripts/changed.py --days 14 --md` (writes `Brain/MACHINE/timeline.md`, the same data the Orca Timeline panel shows).
8. Read `scope` in `session.yaml`. If it is `off-scope`, do not touch `NOW.md` and say so. If `scope` is empty, ask Rahul. Otherwise edit only the `NOW.md` lines this chat changed.
9. If the chat has no title yet, agree one with Rahul. Then run:
   `python3 .machine/scripts/save-conversation.py --slug <title>`
   The script also copies every worker log of this session into `.machine/chats/<chat>/agents/` with an `index.yaml`.
9b. **Final preservation check.** Read Rahul's messages again against `facts`, NOW.md and the records: every fact, correction and status change has an entry; every answered question is out of `open_questions`; every unfinished task has an owner and a next action; the checklist matches what happened; every new decision and parked id is in `state.yaml`. Then write `fact_audit: complete` in `state.yaml`. If anything could not be checked (transcript unreadable, a record locked), write `fact_audit: incomplete` and the reason, and never say the chat is safe.
10. Last command, in one shell call: `records.py wrapped` then `records.py unlock`. `wrapped` writes the clock time to `wrapped` in `session.yaml` and to `ended` and `updated` in `state.yaml`; the sweep counts any change logged more than 3 minutes later as unwrapped work.
11. Report in 3 lines: what was saved and the facts recorded (one short list), the chat folder path, and "Safe to /clear (new task) or /compact (same task)." Say instead what is incomplete when `fact_audit` is not `complete`.
12. Orchestrated chat whose work is not finished, in a normal wrap-up only (never in Idle mode and never when wrapping another chat) (Rahul's rule: the work continues until it is complete): start the successor orchestrator with `start_session` (fresh context, this workspace) and the brief under `successor` in `.claude/orchestration.yaml`, filled with this chat folder, the task and the plan file. Say in the report that the successor started and link it. Never start one for a chat that is not orchestrated.

## Wrapping another chat

When the start hook or `/lets-continue` lists a chat that did work and never wrapped up and was idle 50 minutes or more, it is wrapped automatically in the background (`.claude/hooks/sweep-wrap.py` runs `idle-wait.py --now` per chat, one after another; Rahul's rule 2026-11-11, no yes needed). Do not wrap such a chat by hand unless its `idle-wrap-up.failed` shows a failure and Rahul asks. Chats active in the last 50 minutes, with running workers, with a wrap in progress, or whose last wrap failed with no new activity are skipped. A manual wrap works from its files, never from guesses:
- Read its `session.yaml`, `state.yaml`, plans and `changes.jsonl`, and the end of its session log (`python3 .machine/scripts/read-chat.py show <its session id>`) (the last messages say where it ended).
- If its idle timer is still armed, stop it first: run `python3 -c "import sys; sys.path.insert(0, '.claude/hooks'); import chat_lib; chat_lib.stop_idle_waiter('<its folder>')"`.
- Run the steps above for that chat, passing `--session-id <its session id>` to `records.py wrapped`, and save its transcript with `python3 .machine/scripts/save-conversation.py --session-id <its session id> --quiet`. Take the lock from this chat as usual.
- Set `status: closed` in its `session.yaml`.

## Idle mode

Arguments: `$ARGUMENTS`. If they start with `idle`, this is the automatic idle wrap-up (`.claude/hooks/idle-wait.py`) and nobody is present:
- The chat folder is the path after `idle`. Use it; do not look for another.
- The records lock is already held for this chat by `idle-wait.py`; `records.py lock` confirms it.
- Step 6: write each JSON object to a file in the chat folder with Write, then run `records.py add-decision --file <that file>` (only `records.py` commands are allowed in the shell here).
- Never ask a question. Anything that needs Rahul goes into `open_questions` in `state.yaml`.
- Step 8: if `scope` is empty, set it in `session.yaml` only when the plan and the changed files clearly show one project (job-hunt, content-creation or workspace); if it is not clear, leave it empty. Then, with a scope set, edit `NOW.md` as in step 8; with none, do not touch `NOW.md` and add "scope not set, NOW.md skipped by the idle wrap-up" to `open_questions` in `state.yaml`. Never use off-scope as a guess.
- Step 1b: read the chat through `python3 .machine/scripts/read-chat.py show <session id>` when the shell allows it; if the transcript cannot be read, write `fact_audit: incomplete` with that reason and record only what `state.yaml`, `changes.jsonl` and the plan show. Never claim full coverage, never answer for Rahul.
- Skip step 9: no title, no rename, no transcript save (the idle script saves the transcript).
- Step 11: report in 3 lines without the "Safe to /clear" line.
