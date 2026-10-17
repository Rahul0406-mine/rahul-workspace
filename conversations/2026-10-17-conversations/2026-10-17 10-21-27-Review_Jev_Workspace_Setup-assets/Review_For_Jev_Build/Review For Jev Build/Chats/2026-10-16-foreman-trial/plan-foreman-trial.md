# Plan: Foreman only, park the other Jev tools, add a Jev call log

For: running a clean one-week Foreman trial (to 2026-10-23) with nothing else calling Jev, and a log of every request sent to Jev and every answer it gives back.

## Context

Rahul installed thruwire/foreman (repos/foreman) for a one-week trial. He wants every other Jev tool parked, so the trial has one source of Jev calls. He also wants the Jev request and response watcher he asked for on 2026-10-16. It was planned as step 9 of the Jev tools fix, then never built. Foreman's own log does not cover it: `src/foreman/usage.py` deliberately stores only token counts and byte sizes, and `.foreman/runs/<id>/events.jsonl` stores the scores but not the evidence that was sent.

This contradicts two standing decisions (jev-router trial to 2026-10-23, and the two Jev plugins). They get a new decision that supersedes them.

## What is live today (checked)

| Item | State |
| --- | --- |
| jev-rules plugin plus `.claude/jev-map/` pointer files | Working: fires on every prompt, `~/.jev-rules.log` written today at 22:00 |
| claude-jev plugin (compaction only) | Enabled; compaction passed its offline test, not seen live |
| jev-router (`jev-claude`, npm 0.3.0) plus `Building/jev-router-patch/` | Installed but never used: `~/.jev-claude.log` does not exist |
| `Building/jev-accuracy-loop/` | Half done, waiting on Rahul's label check |
| Our prompt router, Jev title filter | Paused or only planned, nothing running |
| `Jev Testing/` scripts, `jev_loop.py` | Old one-off research scripts, nothing calls them |
| Workspace hooks | None call Jev |
| typesafe-ai plugin, `.jev/docs/` | Docs only, never call Jev |

## Output and done

- jev-rules and claude-jev are switched off in user settings, still installed.
- jev-router stays installed but unused. Its patch folder and the accuracy loop folder move to `archive/Building Archive/`.
- One new decision (supersedes the jev-router trial and Jev plugins decisions). One parked line per parked tool, each saying when to bring it back (after the Foreman review on 2026-10-23).
- The Jev call log: `Building/foreman-trial/foreman_logged.py` plus `placement.yaml`. It runs Foreman unchanged and appends one line per Jev call to `~/.foreman/jev-calls.jsonl`: time, run id, purpose (routing or assessment), the full state sent, the questions, the answers, tokens and seconds.
- Done means a new Claude session gets no jev-rules injection, and one real Foreman run leaves its requests and answers in the log.

## Steps

1. Save this plan in the chat folder, write the checklist into `state.yaml`, set title `foreman-trial`, scope `workspace`.
2. Records (under the records lock): add the decision and the parked lines; update `workspace.yaml` and `HANDOFF.md` lines for the Jev tools.
3. Switch off the plugins: in `C:\Users\DELL\.claude\settings.json`, set `jev-rules@jev-rules` and `claude-jev@claude-jev` to false in `enabledPlugins`. Keep `TYPESAFE_API_KEY`, because Foreman needs it. Log this in `state.yaml` as a write outside the workspace.
4. Move `Building/jev-router-patch/` and `Building/jev-accuracy-loop/` to `archive/Building Archive/`. Leave `.claude/jev-map/` in place: nothing reads it while the plugin is off.
5. Build the call log in `Building/foreman-trial/foreman_logged.py`, without editing Foreman. It wraps `JevDecisionAdapter.evaluate` (`src/foreman/decision_models/jev.py`, the single point every Jev call goes through, both routing and assessment). It writes the request and the parsed answers with one append per line (same method as `usage.py`), then calls `foreman.cli.app`. A failed log write never stops a run. Pattern copied from Foreman's own `DecisionUsageRecorder`.
6. Test run: a throwaway repo `Building/foreman-trial/sandbox/` (git init, one small Python file), job "add a function that adds two numbers, with a pytest test". Run it through the wrapper. Cost: Codex usage on Rahul's ChatGPT plan and a few Jev calls (well under one cent).
7. Grade against "done", then report.

## Known and assumed

- Known: every Jev call in Foreman goes through `JevDecisionAdapter.evaluate`; Codex 0.163.0 is logged in; the Jev key is set.
- Assumed: the log lives in `~/.foreman/` (outside git, next to Foreman's own usage log) because it holds diffs and worker output.
- Assumed: the typesafe-ai docs skill and `.jev/docs/` stay, because they never call Jev.
- Open: whether `repos/foreman/` goes into `.gitignore` (Rahul's call, not part of this plan).

## Verification

- New session: no `jev-rules` pointer text arrives with a prompt, and `~/.jev-rules.log` stops growing.
- Test run: `~/.foreman/jev-calls.jsonl` has one line per call, with state, questions and answers. The count matches the assessments in `.foreman/runs/<id>/events.jsonl`.
- `foreman demo` still runs through the wrapper.
