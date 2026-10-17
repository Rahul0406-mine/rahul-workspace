# Plan: Foreman and jev-for-all in shadow mode, one shared Jev call log

For: running Foreman and jev-for-all side by side on every Claude Code chat for one week (to 2026-10-23). Neither one blocks anything. Every Jev call is logged with Claude's verdict, so we can see which tool works and what criteria and examples to write.

## Context

Foreman is installed at `repos/foreman` (Python 3.12 venv). Rahul approved:
- Keep TOML for Foreman's question files. Jev itself always receives JSON.
- Both tools run in shadow mode on every chat. Jev decides, Claude judges in the same log line, and Claude's decision wins.
- Each tool's log entries are told apart by a `tool` field.
- Node is already installed (v24.20.0, npm 11.19.0, winget LTS), so no Node install is needed.
- Criteria and examples are written later, from what the logs show.

## Output and done

- Parking from `plan-foreman-trial.md` finished: jev-rules and claude-jev switched off, folders moved, records updated.
- A Claude Code adapter for Foreman, staged in `Building/jev-shadow-trial/` with `placement.yaml`. It is a hook entry that runs `foreman hook` for Claude Code events, in observe-only mode: Foreman's directive is logged, never returned as a block or a steer.
- jev-for-all installed at user scope with lean mode off, its routing in observe-only mode (logged, not applied), if its settings allow that. If they do not, stop and report.
- One log, `~/.foreman/jev-calls.jsonl`, with one line per Jev call: `tool` (foreman or jev-for-all), `time`, `session_id`, `chat`, `purpose`, `state`, `questions`, `answers` (Jev's probabilities), `jev_decision`, `claude_verdict` (agree or disagree), `claude_decision`, `claude_reason`, `tokens`, `seconds`.
- Done means one real chat produces lines from both tools in the log, each tool's line carries its own `tool` value, and Claude's verdict is filled in.

## Steps

1. Finish parking. Move the replaced jev-router trial and Jev plugins decision lines to `archive/records/decisions-archive.jsonl`. Set `jev-rules@jev-rules` and `claude-jev@claude-jev` to false in user settings. Move `Building/jev-router-patch/` and `Building/jev-accuracy-loop/` to `archive/Building Archive/`. Update `workspace.yaml` and HANDOFF.
2. Read jev-for-all in full: clone it to `repos/jev-for-all`, read its README, `WHERE-JEV-WINS.md`, `spec/decisions.json`, its hook files and its config. Write down its decisions, which hooks it uses, and whether it has an observe-only switch. Confirm the overlap with Foreman.
3. Shared logger: `Building/jev-shadow-trial/jev_log.py` (Python), plus a small Node equivalent if jev-for-all cannot call Python. Both append one JSON line per call (same single-append method as Foreman's `usage.py`), and a failed write never breaks a chat.
4. Foreman logging: the wrapper `foreman_logged.py` wraps `JevDecisionAdapter.evaluate` and writes lines with `tool: foreman`. Foreman's source is not edited.
5. jev-for-all logging: wrap or patch its single Jev call point to write lines with `tool: jev-for-all`. If a patch is needed, keep it as a patch file in `Building/jev-shadow-trial/`, because an update overwrites it.
6. Claude Code adapter for Foreman: map Claude Code hook input (UserPromptSubmit, PreToolUse, PostToolUse, Stop) onto Foreman's Codex hook adapter (`src/foreman/hook_adapters.py`). The event names already match. Observe-only: always return "continue" to Claude Code.
7. Claude's verdict in the same line: a Stop hook prints the newest unjudged Jev lines for this session to Claude. Claude writes `claude_verdict`, `claude_decision` and `claude_reason` into those lines through `jev_log.py verdict <id>`. Claude's decision is what happens.
8. Register the hooks in user settings (every chat): Foreman's adapter and jev-for-all's hooks, each logging with its own `tool` value.
9. Test: one short real chat. Check that both tools write lines, that the fields are complete, and that Claude's verdict is filled.
10. Grade against "done", report, update records.

## Known and assumed

- Known: every Foreman Jev call goes through `JevDecisionAdapter.evaluate`; Foreman's Codex hook event names match Claude Code's; Node v24.20.0 is installed.
- Assumed until step 2: jev-for-all hooks into Claude Code and has one Jev call point. My notes come from the 2026-10-11 research, not from a full read.
- Assumed: hooks on every event add some delay to each step (two Jev calls per event, each with a timeout). Measured in step 9.
- Risk: the log holds diffs and chat text, so it stays in `~/.foreman/`, outside git.

## Verification

- `foreman demo` still runs through the wrapper.
- A real chat leaves lines with `tool: foreman` and `tool: jev-for-all`, each with its state, questions, answers and Claude's verdict.
- No chat is blocked or redirected by either tool.
- The jev-rules log stops growing after the plugins are switched off.
