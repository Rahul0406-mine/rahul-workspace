---
description: Save everything about this chat so it is safe to /clear or /compact
---

Wrap up this chat so nothing is lost when Rahul runs /clear or /compact (DEC-034).

1. Finish or stop at the end of the current step. Do not start new work.
2. Overwrite this chat's `state.yaml` in `chats/<date>-<title>/`: current plan, plans list with status, step, done, next, open questions, decision ids, parked ids, updated time.
3. Make sure every approved plan in this chat is saved as `plan-<name>.md` with its title and one-line purpose, and listed in `state.yaml`.
4. Append any agreed decision not yet logged to `decisions.jsonl`, and any idea for later to `parked.jsonl`.
5. If files were created, moved or retired: update `workspace.yaml`.
6. Update `HANDOFF.md` (sections: Projects, Last session, Left off, Future tasks; DEC-029). Nothing about the workspace restructure.
7. If the chat has no title yet, agree one with Rahul. Then run:
   `powershell -NoProfile -ExecutionPolicy Bypass -File "scripts/save-conversation.ps1" -Slug <title>`
8. Report in 3 lines: what was saved, the chat folder path, and "Safe to /clear (new task) or /compact (same task)."
