---
name: "source-command-lets-continue"
description: "Read HANDOFF and the recent chats, then say where we left off and the one next step"
---

# source-command-lets-continue

Use this skill when Rahul types /lets-continue or asks for it by name. It is the Claude Code command `lets-continue`, kept in `.claude/commands/lets-continue.md`. Where the text below says $ARGUMENTS, use what Rahul wrote after the command name.

Tell Rahul where we left off and the next step. This is a report only: change nothing in the work, start nothing until Rahul says go.

Arguments: `$ARGUMENTS`. If there is a topic (for example `jev` or `content`), narrow every step below to the work that matches it.

1. **Already loaded?** If this chat already holds a restored state (the start hook printed "CHAT STATE RESTORED" after a compact or resume), say "State already loaded" and report from it. Skip steps 2 and 3.
2. **Read .machine/HANDOFF.md.** Note `updated` in its front matter. If it is missing, empty or has merge conflict markers (`<<<<<<<`), say so, use step 3 alone, and offer to rebuild HANDOFF from `.claude/templates/handoff.template.md` at the next `/wrap-up`.
3. **Recent and unwrapped chats.** Run `python3 .machine/scripts/records.py recent` and `... records.py sweep` (skip if the start hook already printed both in this chat). `recent` lists wrapped chats newest first by the clock time they ended, with summary, next and open questions; several may have run in parallel, so read all of them, not only the newest. Skip `off-scope` chats. The last chat is the newest in `recent`.
4. **Unwrapped chats.** `sweep` lists chats that did work and never wrapped up (window closed, PC restarted). Those idle 50 minutes or more are wrapped automatically, no yes needed: start the background runner with `python3 .claude/hooks/sweep-wrap.py --session-id <this chat> &` (detached, it skips active chats, running workers and chats whose last wrap failed), unless the start hook already started it in this chat. Read each listed chat's `state.yaml` for `step`, `next` and `open_questions`, and its `idle-wrap-up.done` or `idle-wrap-up.failed`, and list them in the report as wrapped, wrapping now, or failed with the reason.
5. **Records lock.** If `records.py status` says the lock is held, another chat is writing the records right now: say so, and read HANDOFF again after it is freed.
6. **Check before claiming.**
   - Every path named in the next step exists. If not, say which is missing.
   - Decisions in `.machine/decisions.jsonl` dated on or after HANDOFF's `updated`: none contradicts the next step. If one does, say which and why.
   - Ideas in `.machine/parked.jsonl` with `status: parked` whose `when` is now met: list them, at most three.
   - Steps tied to a time or date (a run window, a lockout): compare with the current time.
   - HANDOFF says two different things about the same item: name the conflict, do not pick a side.
7. **Pick one next step.** From "Where each project is" and the recent chats' `next`, choose the single step that unblocks the most work. If it is Rahul's action and cannot be checked from files (a message sent, a key rotated), ask whether it is done.
   - **Orchestrated work.** If the chat this work continues has `orchestrate.yaml` saying `orchestrate: on`, the next step is the first checklist item in its `state.yaml` that is neither `done` nor `dropped`. List any progress file in `.machine/Building/<task>/progress/` whose `status` is `working`, `stopped at context limit` or `stopped on unclear spec`, and any block row in that chat's `hook-events.jsonl` for a read-only worker (its progress is in its answer in the worker logs); the next worker resumes from it. Add the report line `Orchestration: <task>, step <n> of <total>, stopped workers <list or none>`.
8. **Link the chat.** Write `continues: <the chat folder this work continues>` into this chat's `session.yaml`, under `title`. This is the only write.
9. **Report** in this form, short, no filler:

```
Left off: <one line per recent chat that matters, with its folder>
Open threads: <two or three, one line each>
Next step: <one step> (who: Rahul or Claude)
Waiting on Rahul: <items, or none>
Orchestration: <task, step n of total, stopped workers; omit if the work is not orchestrated>
Unwrapped chats: <folder, what it did, wrapped / wrapping now / failed and why; omit if none>
Warnings: <records lock held, missing paths, conflicts; omit if none>
Parked ideas now due: <omit if none>
```

Then wait. A successor orchestrator started by `/wrap-up` step 12 does not wait: its brief carries Rahul's rule that the work continues until complete, so it runs `/orchestrate on <task>` and goes on with the approved plan; a new phase is planned first, and Rahul is asked only if a question or choice is his (CLAUDE.md step 4). Otherwise, when Rahul says go, set the chat title and `scope` as CLAUDE.md says, and plan the step. If the step continues the last chat's plan, copy that chat's `checklist` into this chat's `state.yaml` as it stands, so the desk shows it here.
