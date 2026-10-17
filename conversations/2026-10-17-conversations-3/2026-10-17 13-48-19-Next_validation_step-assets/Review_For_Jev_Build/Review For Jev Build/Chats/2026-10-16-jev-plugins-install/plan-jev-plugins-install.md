# Plan: Install the Jev plugins (safe set)

For: install jev-rules and claude-jev (Jev compaction only) without spoiling the jev-router week that ends on 2026-10-23.

## Context

Rahul asked to install the useful Jev repos from the review. He picked the safe set and pointer files:
- **jev-rules** (EliaAlberti/jev-rules, v0.5.0, commit a2b0dd3): Jev picks which docs Claude gets for each prompt.
- **claude-jev** (0x7067/claude-jev, v0.29.2, commit 021ce65): Jev compaction only. Its prompt router, subagent model picker and rule checker stay off until the review, because they change which model runs (DEC-113) and the rule checker would judge edits against our prose CLAUDE.md.
- Not installed: claude-mods `jev-route` (a second model picker, fights jev-router) and davila7 `jev-auto-mode` (overlaps Claude Code auto mode).

Checked on this PC: Node v24.20.0 (enough for both plugins), Claude Code 2.1.301, `TYPESAFE_API_KEY` set in the environment (both plugins read it), `CLAUDE_CODE_ENABLE_FUNCTION_HOOKS` not set yet. Only typesafe@typesafe-ai is installed as a plugin today.

## Goal, output, done

- **Goal:** Claude gets only the docs a prompt needs, and compaction keeps the exact rows instead of a summary.
- **Output:** two plugins installed at user scope; six pointer files staged in `Building/jev-plugins/jev-map/` with `placement.yaml`; after "place them", live in `.claude/jev-map/`.
- **Done:** `claude plugin list` shows both plugins enabled; claude-jev options show only compaction on; `npm run live` style check or a test prompt shows a jev-rules pick line; a `/compact` in a test session shows the claude-jev line in the debug log; the jev-router log still shows jev-router picking the model.

## Steps

1. Set this chat's title `jev-plugins-install` and scope `workspace`; save this plan in the chat folder and the checklist in `state.yaml`.
2. Install jev-rules: `claude plugin marketplace add EliaAlberti/jev-rules` then `claude plugin install jev-rules@jev-rules`. Key comes from `TYPESAFE_API_KEY`, so no `~/.jev-rules.env` key file. Add `JEV_DEBUG=1` to `~/.jev-rules.env` so picks are logged to `~/.jev-rules.log` for the review.
3. Install claude-jev: `claude plugin marketplace add 0x7067/claude-jev` then `claude plugin install claude-jev@claude-jev`.
4. In user `~/.claude/settings.json` (outside the workspace, logged in `state.yaml` only):
   - `pluginConfigs."claude-jev@claude-jev".options`: `promptRouter: false`, `subagentRouter: false`, `rules: false`, `compaction: true`.
   - `env.CLAUDE_CODE_ENABLE_FUNCTION_HOOKS: "1"` (needed by Jev compaction and the jev-rules pane).
   - If the safety check refuses the edit (as it did in the AWS chat), I give Rahul the exact lines to paste.
5. Build six pointer files in `Building/jev-plugins/jev-map/`, each a `description` line plus the path of the real doc, nothing else: `job-hunt` (`.claude/docs/job-hunt.md`), `content-creation`, `human-truth`, `git`, `cloud-sessions` (all in `.claude/docs/`), `tools` (`.claude/tools/tools.yaml`). Not mapped: closed folders (`archive/`, `repos/` content), `session-pipeline.md` (only if Rahul asks). No `.claude/jev-rules/` folder: CLAUDE.md rules are never broken, so they stay loaded every time. Add `placement.yaml`.
6. Stage the record changes for review: a line in CLAUDE.md's Markdown exceptions ("`.claude/jev-map/<name>.md`: pointer files, one description line and a path, read by the jev-rules plugin"), and the matching `format_policy` and folder entries in `workspace.yaml`.
7. Under the records lock: one new decision via `records.ps1 add-decision` (safe set installed, compaction only for claude-jev, pointer files, review of all of it on 2026-10-23); update HANDOFF (Workspace, Building now) and `workspace.yaml`.
8. Rahul says "place them": move the pointer files to `.claude/jev-map/`, apply the CLAUDE.md line.
9. Rahul restarts Claude Code (`jev-claude`), then the checks below.

## Verification

- `claude plugin list`: jev-rules and claude-jev enabled.
- Test prompt "what are the open job hunt steps": the line `jev-rules: Jev gave Claude: map job-hunt 0.9x` appears; `~/.jev-rules.log` has the entry.
- Test prompt "fix a typo in README": no map document picked.
- `/compact` in a throwaway session started with `-d`: `~/.claude/debug/<session id>.txt` says "hooked by claude-jev"; then the start hook still injects `state.yaml`.
- No routing hint lines and no subagent model change from claude-jev; `~/.jev-claude.log` still shows jev-router choosing the model.

## Risks and how to undo

- Jev compaction keeps rows, not a summary; if a restored chat loses its plan, turn `compaction` off in `/config` (our `state.yaml` restore hook is the safety net either way).
- jev-rules adds one Jev call (about 0.3 to 0.5 seconds) per prompt; slightly mixes with the jev-router week, noted for the review.
- The function hooks flag applies to every plugin; Terminal Desk and the other mods already load, so nothing new is expected.
- Undo: `claude plugin uninstall <name>`, remove the two settings entries, delete `.claude/jev-map/`.
