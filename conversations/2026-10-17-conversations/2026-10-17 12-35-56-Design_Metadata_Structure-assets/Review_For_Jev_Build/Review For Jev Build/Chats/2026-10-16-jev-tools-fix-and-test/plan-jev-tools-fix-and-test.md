# Plan: Fix and test the Jev tools

For: fixing the troubles found in the Jev tools review, then measuring whether the model router and the doc picker work.

## Context

None of the three installed Jev tools has run in a real session (this Claude Code started before the plugins were installed). The review found: the tools pointer is picked for unrelated prompts, claude-jev turns its features on if our "off" settings never reach it, jev-router's built-in model ids are old (claude-opus-5, claude-sonnet-5, claude-haiku-4-5) and are used if the account model list is not fetched, and there is no log tying Jev's requests and replies to a task. Goal: fix what is broken, then test with numbers.

Chat title: `jev-tools-fix-and-test`, scope `workspace`.

## Output and done

- Fixed files staged in `Building/jev-tools-fix/` with `placement.yaml`; placed only on "place them".
- Test sets, runner scripts and results in `Building/jev-tools-fix/tests/`.
- A results report `Building/jev-tools-fix/results.md` for Rahul: per tool, pass or fail, scores, wrong picks, what is still unverified.
- Done = every test below has run with its result written down, and each fix has a before and after score.

## Steps

1. **Set title and scope**, write the checklist into `state.yaml`, save this plan as `plan-jev-tools-fix-and-test.md`.
2. **Labelled test sets** (`tests/`): 24 of Rahul's real past prompts taken from `~/.claude/projects` transcripts plus a few written ones. Each labelled with (a) expected model tier (haiku, sonnet, opus) and (b) expected docs from the six pointer files. I label with the reason written beside each; Rahul can overrule any label.
3. **Model router test (jev-router)**: call its own `askJev` and `decide` (`jev-router/src/router.mjs`, `policy.mjs`) on the 24 prompts with the account's current models (Opus 5.5, Sonnet 5.5, Haiku 5.5). Score: right tier, too high (waste), too low (risk). Then one real end-to-end run: `jev-claude -p "<short prompt>"` with logging, to check the proxy starts, the account model list is fetched, and the request goes to a 5.5 model, not the old built-in id.
4. **Doc picker test (jev-rules)**: run its `run()` (`jev-rules/hooks/lib/run.mjs`) on the same 24 prompts in a test folder. Score right picks, missed docs, extra docs. Also one edit check through its before-edit hook.
5. **Fix the pointer descriptions**: narrow `tools.md` (only when a prompt is about a tool itself: install, login, key, broken) and tighten any other pointer that scores badly in step 4. Rerun step 4, keep the change only if the score goes up.
6. **Fix the claude-jev off switches**: start one real `claude -p` process with the plugins loaded and check whether claude-jev's router log (`~/.claude/jev-router-log.jsonl`) appears. If it does, our settings are not reaching the plugin: add the explicit off switches (`CLAUDE_PLUGIN_OPTION_PROMPTROUTER`, `SUBAGENTROUTER`, `RULES` set to false) to the env block of user `settings.json` and run the check again. The same run confirms jev-rules fires in a real session (its pick line and `~/.jev-rules.log`).
7. **Compaction test (claude-jev)**: run its offline compaction check (`claude-jev/eval/compact.ts`) on one long real transcript and check that the latest instruction and plan survive. If it cannot run offline, mark it unverified and leave it as a live step for Rahul.
8. **Old model ids**: if step 3 shows the old built-in ids are used, add a model override in `~/.jev-router.env` (its own `JEV_*_MODEL` settings, if it has them) so a missed catalog still lands on 5.5 models. Log the change in `state.yaml` (outside the workspace).
9. **Jev request log (optional, Rahul may drop)**: a small script `scripts/jev-log.ps1` that copies each day's lines from the three Jev logs into the active chat folder as `jev-log.jsonl` (time, tool, prompt start, pick, score), called by `/wrap-up`. This gives the 2026-10-23 review prompts and picks per task. If kept, it is planned in detail before building.
10. **Report**: write `results.md`, grade it against "done", report.

## Not in scope

- Agent and skill choice: nothing in the workspace picks agents or skills with Jev; our own prompt router stays paused until the 2026-10-23 review. Reported as a gap.
- The claude-jev hook delay (about a quarter to half a second per shell command): can only be fixed by editing the plugin's files, which an update overwrites. Reported, not changed.

## Known and assumed

- Known: jev-rules works when called directly (4 of 4 sensible picks); jev-router fix still applied; one Jev key serves all three tools.
- Assumed: the labels in step 2 are mine until Rahul checks them, so scores measure agreement with my labels.
- Cost: about 60 Jev calls (fractions of a cent) and two or three short real Claude runs.

## Verification

Each tool scored on the same 24 prompts; fixes rerun and compared before and after; real runs checked through the logs `~/.jev-claude.log`, `~/.jev-rules.log` and `~/.claude/jev-router-log.jsonl`.
