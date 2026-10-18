# Multi-session safety test

Date: 2026-10-11, 00:15 to 00:55 IST. All tests that write ran on a scratch copy of the hooks and the job radar folder, never on live files. Live evidence was only read.

## What was tested

| # | Case | How | Result |
|---|------|-----|--------|
| 1 | Twelve tool calls logged at the same moment by one chat | 12 copies of `log-io.ps1` started together against one scratch chat folder | 12 of 12 lines written. Pass. |
| 2 | Thirty at once | Same, 30 copies | 30 of 30 lines written. Pass. |
| 3 | A tool call from a session with no `session.yaml` (a headless run, or a chat whose start hook did not run) | `log-io.ps1` fed an unknown session id | Created a new chat folder with no `session.yaml`. Every later call from that session repeats the scan. Matches the empty live folder `chats/2026-10-10-1b0de81f/`. Fail. |
| 4 | Two programs counting calls in the job radar ledger at the same time | 3 processes, 200 increments each, through the real `_load`, `_day`, `_save` in a copy of `gates.py` | 141 of 600 calls counted. 286 writes crashed with a Windows file-in-use error. The daily caps can be passed by a wide margin when two gated programs run together. Fail. |
| 5 | Lockout survives the race above | Same run, a lockout preset in the ledger | Lockout kept. Pass in this run, but `_load` turns any read error into an empty ledger, which would also empty the lockouts. Not reproduced. |
| 6 | Shell calls logged (parked item about errors on every shell call) | `log-io.ps1` fed a shell payload; this chat's own log checked | Logged, exit 0; 30 of 30 shell calls in this chat are in `changes.jsonl`. The parked problem no longer happens. |

## Live evidence read from the workspace

| What | Where | What it shows |
|------|-------|---------------|
| Closed chat wrapped up anyway | `chats/2026-10-10-creator-search/idle-wrap-up.log`, 00:20 on 2026-10-11 | The chat had closed and its work had moved on; the timer still ran a full wrap-up for $1.98. |
| Three chats open at once | idle timers in `chats/2026-10-10-creator-search`, `creator-search-run`, `df73c7cc`, armed 23:24 to 23:54 | Parallel work is already happening, above the two-chat limit the toolkit proposed. |
| 19 sleeping timer processes | process list at 00:17 | One hidden PowerShell process per reply, each sleeping 55 minutes. Only the newest per chat can act; the rest wake and exit. |
| Idle wrap-up ran twice on one chat | `chats/2026-10-10-0b0b6a28/idle-wrap-up.log` | Two automatic runs an hour apart on the same chat, writing a decision line and HANDOFF with nobody present. |
| Idle wrap-up asked questions nobody could answer | `chats/2026-10-10-91310fc5/idle-wrap-up.log` | Headless run stopped at "which scope, which title"; HANDOFF was not updated and the answer sat in a log Rahul does not read. |
| Lock never released | `chats/2026-10-10-github-review-jev/idle-wrap-up.lock` since 22:48 | The wrap-up renamed the chat folder (title step) while `idle-wait.ps1` held the old path. Its clean-up wrote to a folder that no longer existed. That chat can never be idle-wrapped again, and on resume it is told "being wrapped up right now". |
| Headless wrap-up runs inside the original chat | `chats/2026-10-10-github-review-jev/github-review-jev-conversation.md` (second reviewer) | `claude -p --resume` adds a turn Rahul never typed to the live chat's history, and renamed that chat's folder on its own. (An earlier version of this row said it opens a new folder; that was wrong.) |
| Parked ids skipped and out of order | `parked.jsonl`: no 13, 14, 15; 019 and 020 before 018; one line with no status | Two chats picked ids by guessing the next number. No line was lost that can be found, but the order shows interleaved writers. |
| HANDOFF holds a stale line from a parallel chat | `HANDOFF.md` "Left off": "Rahul confirms the top 1% bar, then run the full search", while "Last session" says the bar was set and the search ran | Each chat edits HANDOFF by hand. The last writer keeps or drops other chats' lines by judgement. |
| Decision sources that point nowhere | `decisions.jsonl` lines 63 and 74 name chats `0d012e27` and `voice-tap-mod`, which do not exist | A chat folder renamed or never created breaks the trace from a decision to its conversation. |
| One git working tree for every chat | 24 files changed since the last commit on 2026-10-10 18:20 | Work from at least six chats sits in one uncommitted change set. One bad change cannot be undone alone. `chats/` is in `.gitignore`, so plans and state have no backup at all. |

## Shared writers and their protection

| Shared file or resource | Who writes it | Lock | Two writers at once |
|---|---|---|---|
| `HANDOFF.md` | every chat at wrap-up, idle wrap-up | none | last writer wins; lines dropped or left stale |
| `decisions.jsonl`, `parked.jsonl` | any chat | none | append is safe; the next id is guessed, so two chats can take the same id |
| `workspace.yaml` | any chat that moves a file | none | last writer wins |
| `chats/<chat>/` files | that chat's hooks | none needed | safe while one session id maps to one folder |
| chat folder rename | wrap-up, `save-conversation.ps1 -Slug` | none | breaks any process holding the old path (proved above) |
| `Work/job-radar/ledger.json` | `gates.py` from radar, leads and any ad hoc gated call | none on the file | counts lost, writes crash (proved above) |
| browser for LinkedIn and X | `gates.py` | radar lock, taken by `radar.py` and `leads.py` only | an ad hoc gated call (creator search) can drive the browser while the radar runs |
| git working tree | Rahul | none | mixed commits |
| idle wrap-up | one timer per chat | a lock file per chat | two chats' idle runs can edit HANDOFF in the same minute |

## Verdict

- **One chat plus subagents inside it: likely safe, not tested.** Subagents end with their own stop event, not the chat's, so they should not arm the idle timer. Their file writes have no lock, so two subagents told to edit the same file would collide like two chats.
- **Two chats on different files, no wrap-up overlap: works, with care.** The real risk is `HANDOFF.md`, the next decision or parked id, and `workspace.yaml`.
- **Two chats that both use the LinkedIn or X gate, or a chat plus the radar: not safe.** Caps and pacing break (test 4).
- **Any chat after `/clear` or after closing: not safe yet.** The old chat's idle timer still fires 55 minutes later and runs a full wrap-up on stale context.
