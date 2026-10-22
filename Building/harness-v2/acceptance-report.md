# Harness phase 2: acceptance report

For Rahul. Written 2026-10-21 by the orchestrator chat `chats/2026-10-21-harness-v2-step-17-live-recheck/`.

## Verdict

**Ready with limitations.** Every rule built in this phase blocks or warns as designed, in the test suite and, for most rules, live in a real chat. The seven suites changed in round 2 give 529 pass; the 9 failures are all timing checks, run while other work loaded the machine (`fix-round-2.yaml`, suite). Seven rules move to the later phase (DEC-139). Known limits are listed at the end; none lets a forbidden act through in a common case.

## What phase 2 built

- One guard (`guard-pre.ps1`) that runs before every tool call, reading its rules from `.claude/harness/guardrails.json`.
- Plan approval by your typed words "plan approved" (DEC-141), recorded in `plan-pending` then `plan-approved`.
- Permission words ("place them", "delete it", "commit", "push") read from your own prompt, valid for one reply.
- An end of reply check (`close-check.ps1`) that warns about state, HANDOFF size, the workspace map and decisions.
- Tests: the full suite in `tests/`, run with `tests/run-all.ps1`.

## Each rule and its evidence

Live means a real forbidden act was tried in a chat and the guard stopped it (`live-check.yaml`, `fix-round-1.yaml` live recheck, `pilot.yaml`). Suite means the test suite only.

| Rule | Evidence |
| --- | --- |
| Shared records need the records lock | Live, blocked without the lock; pilot wrote a parked idea with the lock |
| Executor writes only in Building | Live, executor write to Work/ blocked |
| Worker limits in an orchestrated chat | Live, worker write to parked.jsonl blocked |
| Worker checks run before the records check | Live, worker reason shown first |
| Worker launch limits | Live, general purpose worker refused |
| Worker context cap | Suite (no live block was recorded in an evidence file) |
| Backstop for a stalled guard | Suite |
| No em dashes in written files | Live, main session and executor |
| Git is Rahul's | Live, main session, executor and bypass mode; "Retry the dry-run commit now." granted nothing |
| Never read Obsidian | Live, main session, reader, executor |
| Global config limited to three files | Live, main session, reader, executor |
| Archive and repos stay closed | Live, main session, reader, executor |
| Build in Building first | Live, write to Work/ blocked |
| Deleting live files needs the delete word | Live, delete blocked without the word |
| Plan approved before building | Live, Building write blocked until you typed "plan approved" |
| A folder with a staged file stays in Building | Live, move blocked |
| HANDOFF is written only by scoped chats | Live, off-scope write blocked |
| HANDOFF layout and size kept | Live, warned "HANDOFF.md has 83 lines" |
| state.yaml kept current | Live, warned after a reply that left state.yaml |
| Em dashes and codes in replies | Suite |
| Scope recorded and off-scope noted | Live, warned at chat start in an earlier chat |
| Plan file exists | Suite |
| Workspace map kept current | Suite |
| Changed decision has a superseding line and an archive line | Suite; live it fired only a false warning, found and fixed in round 2 |
| Plan approval record | Live, plan-pending on submit, plan-approved with "Rahul typed plan approved" |
| Permission words | Live, granted only from your prompt; a worker report grants nothing. Suite only until round 2 is placed and rechecked: a brief from another session grants nothing (live, before the fix, it granted "commit") |
| Permissions end with the reply | Live, permissions.json gone at the next prompt |
| Drafts only on X, LinkedIn and mail | Later phase (browser guard) |
| No payment or checkout actions | Later phase (browser guard) |
| No shell calls to X or LinkedIn | Later phase (browser guard) |
| Wrap-up record check | Later phase (validate_run.py) |
| Chat closed only after the save worked | Later phase (chat-save.ps1) |
| Policy selected by path | Later phase (policies) |
| Sensitive data stays in its place | Later phase (policies) |

## Defects found and fixed

- Live check, five defects, fixed in round 1: plans approved themselves in auto and bypass mode; the close check ran past its timeout in a large chat (23 seconds, now 0.4); a worker report granted permission words; a noun use ("the dry-run commit") granted; block messages had different prefixes.
- Round 2: a brief from another session granted "commit"; four guard gaps (empty rule list on browser calls, plan approval files left behind with a missing library, unreadable input, quoted git path); the plan approval hook was cancelled by slow outside hooks so your typed words had nothing to approve (now the plan is read from the transcript); a false decisions warning.
- Every fix has a regression test. Details: `fix-round-1.yaml`, `fix-round-2.yaml`.

## Known limits

- The guard takes about 700 milliseconds on every write and shell call (parked idea 59, the read-only shell short path job).
- A finished worker whose stop event is missed is dropped from the running list after 30 seconds when its transcript ends its turn, or after 5 minutes when no stop reason was written; otherwise after 20 minutes. A refused launch blocks a retry for 20 seconds (fixed in the closeout).
- With the 20 second retry age, a launch whose permission prompt waits longer than 20 seconds could let a second executor through (parked idea 87).
- Slow outside hooks (Foreman shadow, Orca) can cancel the harness hooks; cutting that load is step 13, your call.
- A script that writes a file itself is not seen by the guard; only the tool call is.
- A prompt that holds a worker report, task notification or system reminder tag, or opens with a brief from another session, grants nothing, even for words you typed in it; you retype them.
- A sentence that only mentions "plan approved" (for example "I will say plan approved later") still approves a waiting plan, and since round 2 also a plan read from the transcript.
- "first commit, then push" and "make a commit" do not grant commit, because "first" and "a" mark a noun; you retype.
- Empty input fails closed for every tool. Claude Code always sends input, so empty input means a broken call.
- An executor shell command holding a word that ends in /git or \git followed by a space is blocked (for example `cat docs/git notes`); rare.
- The plan approval hook writes no log row when it exits before the chat folder is known (a worker call, an idle wrap-up run, no session id, no chat folder). Every run inside a known chat is logged.

## Next

1. You read this report.
2. The round 2 files go live (libraries first), hashes checked, the suite run live from `tests/` (decision 145: placed as built).
3. The workspace map gets an entry for the `plan-pending` file, and one new decision replaces the plan approval wording of DEC-140 (approval now needs your typed "plan approved", DEC-141). The Job Hunt foundation chat writes both, from `assembly-proposals.yaml`.
4. Done in the closeout: a worker in an orchestrated chat whose orchestrate.yaml names no task cannot write anywhere, stale worker registry rows drop sooner and the retry block is 20 seconds, and `scripts/place-harness.ps1` places harness files libraries first and survives a locked file. Live suite 735 pass; the 34 failures are 32 cases of the two paused rules, one timing check and one context watch case changed by another chat (`fix-round-2.yaml`, live suite).
