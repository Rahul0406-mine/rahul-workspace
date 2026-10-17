# Git workflow

`main` branch. Remote: private GitHub repo `Rahul0406-mine/rahul-workspace` (reachable from phone and web). Only what `.gitignore` allows goes up: never `.env`, `.mcp.json`, `settings.local.json`, or `Old/`.

## The gate

Two zones, not three:

- **Autonomous zone.** Research, notes, drafts, any file write inside the workspace. No pre-approval needed. Write it, report it.
- **Git zone, Rahul's alone.** `git add`, `git commit`, `git push`, and any delete. I never run these on my own judgment, whatever else is autonomous. Rahul runs them, or explicitly tells me to.

This replaces the old three-stage Working / Staging / Committing gate (archived in `Old/`, decided 2026-09-29). The old model gated file writes themselves; this one only gates git and deletion, because writing a note inside the workspace is reversible and low-risk, and shipping to git or deleting is not.

## Branching and commits

Branch per task, named for the task, merged to `main` only when Rahul approves. Commit format: `type: short description` (`add:`, `update:`, `fix:`, `remove:`, `refactor:`), first line under 60 characters.

## Running from GitHub (phone or web session)

See `.claude/docs/cloud-sessions.md`.
