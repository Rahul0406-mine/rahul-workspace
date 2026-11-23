# Session pipeline

v1, minimal on purpose. Only what's confirmed goes in here. It gets fixed and improved as we actually run it, not designed ahead of use (correction logged 2026-09-29).

1. **Read `.machine/HANDOFF.md`** at session start.
2. **Brief.** Ask what's needed up front: scope, what "done" looks like, anything I'm missing. Confirmed model (2026-09-28): ask once, up front, then run the rest without checking back mid-task.
3. **Execute.** Autonomous zone per `.claude/docs/git.md`: research, writing, file creation inside the workspace, no pre-approval. Any claim about a person follows `.claude/docs/human-truth.md`.
4. **Deliver.** One finished output. Rahul reviews the output, not the intermediate steps.
5. **Close.** If the task wrote or changed anything non-trivial, note it in `.machine/HANDOFF.md`. If Rahul says stop or hand off, follow `.claude/docs/handoff.md`.

## Not yet decided

Do not invent ahead of the work: when a review panel (`human-truth.md` roles) actually gets invoked, what a playbook's fixed structure is, cadence for company-playbook output. These get written up after we've done each once, not before.
