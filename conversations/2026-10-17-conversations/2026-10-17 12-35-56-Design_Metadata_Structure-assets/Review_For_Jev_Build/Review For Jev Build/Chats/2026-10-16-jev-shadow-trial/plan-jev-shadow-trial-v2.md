# Plan: Jev shadow trial, version 2 (Foreman and jev-for-all, one queue, one log)

For: building the shadow trial agreed in DEC-120, replacing steps 2 to 9 of `chats/2026-10-16-foreman-trial/plan-jev-shadow-trial.md`.

## Context

Rahul wants to learn different ways of working with Jev by running two tools side by side on every Claude Code session until he ends the trial: Foreman (thruwire/foreman, `repos/foreman`, commit c3142ef) and jev-for-all (emirbartu/jev-for-all, commit 4dbd6f9). Neither may change what Claude does. Every Jev call is logged with enough detail to compare the two, and Claude judges the calls where a tool would have acted.

Agreed in this chat: TypeSafe key already in user `settings.json` for both tools (jev-for-all through `LAYA_BASE_URL=https://api.typesafe.ai`, `LAYA_MODEL=jev-latest`, tested, picked the right skill in 410 ms); background hooks; one queue and one worker; an off switch; verdicts only on lines where a tool would act, in every session; Foreman keeps its built-in questions; no end date; credits are fine.

## Output and where it goes

Built in `Building/jev-shadow-trial/` with `placement.yaml`. Live path for the scripts is `C:\Users\DELL\.foreman\shadow\` (outside the workspace, so hooks work in every project). Log: `C:\Users\DELL\.foreman\jev-calls.jsonl`.

| File | Job |
| --- | --- |
| `enqueue.mjs` | Hook entry for every event. Reads the hook input, skips if the off switch is on or the guard variable is set, appends one line to the queue under a lock, starts the worker if it is not running, exits 0 and prints nothing. |
| `worker.py` | One worker at a time (lock file). Takes queued events in order and hands each to Foreman and, for prompts, to jev-for-all. Never touches Claude Code. |
| `foreman_logged.py` | Runs Foreman's own `hook` command in process with `JevDecisionAdapter.evaluate` (`repos/foreman/src/foreman/decision_models/jev.py:58`) wrapped: redacts secrets in the state, records state, questions, answers, tokens and time, and after Foreman's outcome is known writes the lines with `would_do`. Foreman's source is not edited. |
| `jfa-shadow.ts` and its build `jfa-shadow.cjs` | Our entry for jev-for-all. Imports its own `decide`, `selectAgent`, `selectTier` and roster code and wraps its `createJev` ask function to log each call. Computes what it would inject or deny and logs it, emits nothing. Built with `npx esbuild` after `npm install` in `repos/jev-for-all`, so no Bun and no source edits. |
| `jev_log.py` and `jevlog.mjs` | Shared log writer (same format, same lock, field size cap, key redaction, rotation at 50 MB). `jev_log.py` also has the commands `verdict <id> agree or disagree "<decision>" "<reason>"`, `off`, `on`, `status`, `report`. |
| `verdict.mjs` | Stop hook (not in the background). If this session has acting lines with no verdict, up to 5, it asks Claude to judge them through `jev_log.py verdict`. Guarded by `stop_hook_active` and a shown list, so it can never loop. |
| `settings-hooks.json` | The hook entries to merge into user `settings.json`. |
| `tests/` | Offline tests and saved hook inputs. |

One log line per Jev call: `id`, `tool` (foreman or jev-for-all), `decision_type` (routing, assessment, skill, subagent, tier), `time`, `session_id`, `cwd`, `agent`, `event`, `state`, `questions`, `answers`, `jev_model`, `tokens`, `seconds`, `error`, `would_do` (continue, inject, block, steer, halt, pick with its value), `claude_verdict`, `claude_decision`, `claude_reason`.

## Done

- A real chat after placing produces lines from both tools, each with its own `tool` and all fields filled.
- At least one acting line carries Claude's verdict, written through `jev_log.py verdict`.
- The chat is never blocked and the hook adds under 100 ms per event.
- The off switch stops new lines within one event.
- Offline tests pass.

## Steps

1. **Finish parking.** In user `settings.json` set `jev-rules@jev-rules` and `claude-jev@claude-jev` to false (backup first). Move `Building/jev-router-patch/` and `Building/jev-accuracy-loop/` to `archive/Building Archive/`. Update `workspace.yaml` and HANDOFF.
2. **Get jev-for-all.** Clone to `repos/jev-for-all` at 4dbd6f9, add it to `.gitignore` and `repos/repos.yaml`, run `npm install` there. Check that `npx esbuild` can bundle a test entry that imports its `src/` files.
3. **Log writer.** `jev_log.py` and `jevlog.mjs`: append under a lock file with retry, redaction (the real key value, `sk-` and similar key shapes, `api_key` style fields), 4000 character cap per text field, rotation. Commands listed above.
4. **Queue and worker.** `enqueue.mjs` and `worker.py`. Skip slash command prompts for jev-for-all. Guard variable `JEV_SHADOW_CHILD=1` set by the worker so nothing it starts fires our hooks again. Worker exits after 2 idle minutes.
5. **Foreman side.** `foreman_logged.py`: map the Claude Code hook input onto Foreman's Codex adapter (`repos/foreman/src/foreman/hook_adapters.py`), filling any field Claude Code does not send. No `hooks.repositories` in Foreman's config, so every folder is in scope (`repository_scope.py:30`). Check command evidence is empty, so Stop runs no commands. Foreman errors become `would_do: block` with the error text, never output.
6. **jev-for-all side.** `jfa-shadow.ts`: on each non-slash prompt, run its skill, subagent and tier decisions with the same thresholds it uses live (spend cap 500 per session from its `spec/decisions.json`), timeout raised to 10 seconds to match Foreman. Skill roster from `~/.claude/skills` and the session folder's `.claude/skills`. State in `~/.foreman/jev-for-all/`.
7. **Verdict hook.** `verdict.mjs` as described, a short list with id, tool, what the tool would have done and a one line summary of the state.
8. **Offline tests.** Replay saved inputs for all five events; Jev unreachable (no crash, error lines); 20 parallel enqueues (no broken lines); off switch; redaction with a fake key; verdict hook loop guard; worker restart after a crash.
9. **Stage and place.** Rahul reviews `Building/jev-shadow-trial/`; on "place them", copy the scripts to `C:\Users\DELL\.foreman\shadow\`, merge `settings-hooks.json` into user settings (backup first). Five events (SessionStart, UserPromptSubmit, PreToolUse, PostToolUse, Stop) run `enqueue.mjs` with `async: true`; Stop also runs `verdict.mjs` in line. Move the folder to the archive after placing.
10. **Live test.** Rahul starts a new session and runs one short real task. Claude checks the log against "done", measures hook delay, tests the off switch.
11. **Grade, report, records.** `workspace.yaml`, `repos/repos.yaml`, HANDOFF, this chat's `state.yaml`; outside-workspace writes listed in `state.yaml`.

## Known and assumed

- Known: both tools reach TypeSafe with the existing key; Foreman calls Jev on every tool event (`hooks.py:449`); command hooks accept `async: true` and matching hooks run in parallel (Claude Code docs); Orca already has hooks on every event, which run alongside ours.
- Assumed until step 2: jev-for-all's `src/` bundles with esbuild after `npm install` (it has a `bun.lock`, not a `package-lock.json`). If it does not, fall back to patching its built `dist/system-one.js`, kept as a patch file.
- Assumed until step 5: Claude Code's hook input carries every field Foreman's Codex adapter requires; missing ones get filled by our mapping.
- Assumed until step 10: background hooks behave the same on Windows as the docs say.
- Risk: the log holds prompt and tool text from every project. It stays in `~/.foreman/`, outside git, with keys redacted.
