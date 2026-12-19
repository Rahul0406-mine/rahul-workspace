# AGENTS.md

Entry file for every agent working in this folder.

## Read in this order
1. `CLAUDE.md`: all shared rules. Where it says Claude, it means you. Nothing here overrides it.
2. `NOW.md`: the current priority and live tasks.

## Where things are
| Need | Path |
| --- | --- |
| Company runs, four phases and their gates | `Work/gtm/CONTEXT.md` |
| Job-hunt rules, company research and documents | `.claude/docs/job-hunt.md`, `Work/job-hunt/` |
| Posts and videos | `.claude/docs/content-creation.md`, `Work/content-creation/` |
| Decisions and lessons | `Brain/MACHINE/decisions/`, `Brain/MACHINE/lessons/` |
| Scripts | `tools/job-radar/`, `tools/checks/`, `scripts/` |
| Skills, commands, pipelines, agents | `.claude/` |

`Brain/HUMAN/` is read-only.

## Codex only
- There is no `.Codex/` folder: read shared docs, skills, commands and pipelines from `.claude/`.
- Codex files are in `.codex/`: `config.toml` (tool servers), `hooks.json` and `agents/`. `.codex/hooks` links to `.claude/hooks`.
- `.agents/skills/` holds links to `.claude/skills/` and `source-command-*` copies of the commands. The copies and `.codex/agents/*.toml` come from `.machine/scripts/sync-codex.py`, which is untracked and exists only on Rahul's computer. Without it, edit the source in `.claude/` and mirror the change.
