# Workspace audit

Date: 2026-10-11. Audited by Claude (Opus 5.5, high effort). Checked against the workspace review (2026-10-08) and the templates and toolkit document (2026-10-09), traced through all 74 decisions and 21 parked lines.

Supporting files in this folder: `checklist.yaml` (all 86 planned items with status and evidence) and `concurrency-test.md` (the multi-session tests).

## The short answer

The workspace remembers well and checks nothing. Decisions, the file map and per-chat memory work. The main fix the review asked for, rules that a script enforces before an action, was never built. Building went to new features instead (job search, creator search, GitHub review, idle wrap-up). Most of the bugs I found sit in the newest automation, the idle wrap-up. One chat at a time is safe. Two chats are safe only if they stay off `HANDOFF.md`, the LinkedIn and X gate, and each other's wrap-ups.

## 1. The checklist in numbers

| Status | Items |
|---|---|
| Built as planned | 14 |
| Changed by a later decision, then built | 11 |
| Partly built | 18 |
| Not built | 29 |
| Proposed, never decided | 9 |
| Resolved for another reason | 4 |
| Dropped by decision | 1 |
| **Total** | **86** |

## 2. Completed items (no judgement yet)

Built as planned:
2. One log for every decision (`decisions.jsonl`)
3. One map of folders and files (`workspace.yaml`)
4. Note on working without the E drive
5. File templates (`.claude/templates/`)
6. State restored after compaction (`chat-start.ps1`)
7. Tool doctor (`scripts/doctor.py`, `/doctor-tools`)
8. Per-chat folders with title, plans and scope
9. Context watch, status line, `/wrap-up`
10. Automatic wrap-up after 55 idle minutes
11. Build in `Building/`, place on Rahul's word
12. Humanizer as the main writing gate
13. GitHub starred repo review
14. Sound hooks

Changed by a later decision, then built:
15. Gate set (now four session gates plus step gates)
16. File type rule (Markdown for Rahul only)
17. Old sample application (deleted instead of collapsed)
18. Job radar and job search (`radar.py`, `leads.py`)
19. Build, ops and project tasks (run by hand)
20. Radar leads file (`leads.json` instead of `leads.jsonl`)
21. HANDOFF shape (four sections)
22. Task folder (became a folder per chat)
23. Checkpoint before compaction (saves the transcript, not the state)
24. Saving chats as readable text (`save-conversation.ps1`)
25. Old gate names collision (fixed by the new gate file)

## 3. Judgement of the completed items

| Item | What is right | What is wrong | Edge cases missed |
|---|---|---|---|
| Decision log | 74 lines, no duplicate ids, no gaps. A wrong decision was corrected by a new line that names what it replaces, as designed. | Five lines name chats that do not exist (four cite `0d012e27`, one cites `voice-tap-mod`). Nothing records whether a decision was built. | Two chats can take the same next id; nothing assigns ids. |
| Workspace map | 102 of 112 paths exist. Recent files are mapped. | Still lists `leads.jsonl`, replaced by `leads.json`. Uses document and decision codes in its text, against the no-codes rule. | Two chats editing it at once: last writer wins. |
| Per-chat folders | Found by id, so renames are safe for the chat itself. Compaction restore works. | 9 of 23 chats never got a title. Only 2 have a scope, and the `session.yaml` template has no `scope` line even though CLAUDE.md asks for one. One task across two chats (creator search) has no single home; HANDOFF carries it by hand. `chats/` is git-ignored, so plans and state have no backup. | A session with no `session.yaml` gets an empty folder (tested). Headless runs open new folders. A rename breaks any process holding the old path (proved by a stuck lock). |
| Compaction restore | Injects `state.yaml` and the current plan. | Restores the chat, not the decisions or parked lines it depends on. | A plan name with spaces will not be found. |
| Context watch and status line | Read the real token count. Warn once per 25K band. | None found. | None that matter. |
| `/wrap-up` | Clear steps; respects scope for HANDOFF. | Step 7 renames the folder, which breaks the idle timer that may be running it. | When run headless it can ask questions nobody sees. |
| Idle wrap-up | Saves state before the cache expires. | Its lock has no expiry, so a stuck lock blocks the chat forever. It writes "done" even when the run fails, so Rahul is told to clear an unsaved chat. No timeout. Ran twice on one chat. Named and renamed a chat folder on its own. Corrupts `session.yaml` by appending without a newline. Asked "which scope, which title" with nobody there, so HANDOFF was skipped. Left a lock that never clears. Starts one hidden process per reply (19 sleeping at 00:17). Nothing cancels it when a chat closes or after `/clear`: the closed creator-search chat was wrapped up at 00:20 on 2026-10-11 for $1.98. | Runs inside the original chat history, so the chat record holds a turn Rahul never typed. Two chats' timers can edit HANDOFF in the same minute (two were set 9 seconds apart last night). Four logged runs cost about $2.81, with no cap. |
| `Building/` workflow | Rahul reviews from one folder. Staged copies are removed after placing. | None found. | Two chats building the same task folder have no owner. |
| Writing gate | CLAUDE.md and `draft-post` agree. | `gates.yaml` ship gate and the caveman text injected every session still say outgoing writing runs anti-ai then de-slop. Both contradict the decision. | None beyond the contradiction. |
| GitHub review | Hand-run, read-only, verdicts saved. | 92 of 104 not graded. | None found. |
| Tool doctor | Ran clean, 13 of 13. | HANDOFF says "13 of 13 usable", but the doctor tests only that MCP servers can be reached, not their keys. | A dead key looks healthy. |
| Templates | All six exist. | Nothing has been made from them yet. | None. |
| Sounds | Work. | None. | None. |
| Gate file | One set of names, matches CLAUDE.md. | Text only; nothing checks it. Uses codes in its comments. Ship gate contradicts the writing decision. | None. |
| File type rule | Written into CLAUDE.md and the map. | No conversion has started; `HARNESS.md` and the docs are still Markdown that Claude is meant to follow. | None. |
| Job radar and job search | Careful gate code: whitelist, random waits, lockout on a block sign, one radar at a time. Caps match the decisions. | Never run live; `leads.json` does not exist. The ledger loses counts and crashes when two programs use it at once: 141 of 600 calls counted in the test. Only `radar.py` and `leads.py` take the radar lock, and `leads.py` releases it before its LinkedIn detail calls. Each call sleeps on an old copy of the ledger, then overwrites newer writes, including a lockout. Lockout and active hours are checked once per site, not per call. The day counters were reset by hand twice on 2026-10-10, and X returned a real rate-limit error 78 seconds later. The title filter keeps any title with "GTM" and searches "Head of GTM", wider than GTM Engineer only. | "Sign in to" and "login" moved from block signs to setup errors, so a real login wall from LinkedIn now gets no 24-hour lockout and is retried on the next run. A failed ledger read becomes an empty ledger, which also empties lockouts. |
| Chat transcripts | Full text, keys masked. | Large (up to 262 KB each) and nothing reads them. | Without a session id the script takes the newest transcript on disk, which with two chats open can be the other chat's. |
| Checkpoint before compaction | Transcript saved. | `state.yaml` is not written by the hook, so it is only as fresh as Claude's last manual update. | None. |

## 4. What went right

- Decisions reach a file. The review's first finding ("decisions that stay in chat get lost") is mostly fixed.
- The map is accurate, and new files get mapped.
- Chat memory across compaction works.
- Rules mostly hold in files. (Correction from the second reviewer: two em dashes remain in the `simulate-perspectives` skill, and the radar copies em dashes from headlines into its digests.)
- The gate code that protects Rahul's accounts is careful, when one program uses it.
- Asking for plans first and placing on Rahul's word gives him control.

## 5. What went wrong

1. **Nothing enforces the rules.** The review's central finding was that text rules get skipped. Its rollout put "block forbidden actions before they run" as step 2. It was not built. Permission mode is "auto", with no deny list and no pre-action hook. Git, deletes and archive reads are protected only by Claude remembering.
2. **The plan was overtaken by new features.** The rollout said no new tools during the review. Since then: job search, creator search, GitHub review, idle wrap-up, voice. The lead to playbook pipeline, the part that produces applications, is not built. No application drafted, no post published.
3. **Automation writes shared files with nobody watching.** The idle wrap-up is where most bugs are.
4. **Live instructions contradict decisions.** The caveman text injected every session, `gates.yaml`, `/week-check` (points at an "Open Items" section HANDOFF no longer has and a cadence line CLAUDE.md never had), and the session template.
5. **Decided but not built, with no list of it.** Session start overview hook, shared pipeline runner, `brain/` rename, North Star file. Only `workspace.yaml` notes hint at this.
6. **No safety net.** Last commit 2026-10-10 18:20, 24 files changed since, from at least six chats. `chats/` is not in git at all.

## 6. Multi-session safety

Full detail in `concurrency-test.md`. In short:

| Pattern | Today |
|---|---|
| One chat with subagents | Likely safe (not tested) |
| Two chats on different files | Works with care; `HANDOFF.md`, next ids and `workspace.yaml` collide |
| Two chats using the LinkedIn or X gate, or a chat beside the radar | Not safe: caps and pacing break |
| Any chat after `/clear` or close | Not safe: the old idle timer still runs a wrap-up 55 minutes later |

## 7. Questions for Rahul

1. The review proposed turning caveman off; the project now turns it on every session. Keep it? If yes, its writing section needs to match the humanizer decision.
2. The idle wrap-up: fix it, or switch it off until the basics are enforced?
3. Which parallel work do you want: several chats on different tasks, subagents in one chat, scheduled jobs beside a chat? (Unanswered earlier, so I tested all three.)
4. Should workspace building pause until one company runs from lead to drafted application?
5. Is the "auto" permission mode on purpose?

## 8. Suggestions, ranked

1. **Build the one guard the review asked for.** A pre-action hook plus a deny list: block git, deletes, `archive/`, `repos/` and `E:\Obsidian` reads, and direct edits to `HANDOFF.md`, `decisions.jsonl` and `parked.jsonl`. Small, and it turns the hard rules from memory into code.
2. **Write shared records through one script with a file lock.** It assigns the next decision and parked id and appends. Then HANDOFF can be rebuilt from each chat's `state.yaml`, as the toolkit proposed, so no chat edits it by hand.
3. **Fix the idle wrap-up or switch it off.** If kept: cancel it on session end and on `/clear`; find the chat folder by session id when it fires, not by a stored path; never ask questions or rename when headless; run once per chat, not one process per reply; clear the stuck lock in `github-review-jev`.
4. **Lock the job radar ledger** and take the radar lock on every gated call. Put "sign in to" and "login wall" back as block signs for LinkedIn.
5. **Fix the five contradictions** (caveman text, gate file, `/week-check`, session template, map entry).
6. **Commit at every wrap-up** (you run it), and back up `chats/` state and plans.
7. **Then stop building and run one company end to end.** The pilot shows which parts of the harness matter.

## 9. Merged with the second reviewer

The second reviewer (Opus 5.5, separate process, no workspace context) is in `reviewer-opinion.md`. I checked each of its corrections against the files; all held.

**Both reviews agree:** memory works and nothing is enforced; the rollout was overtaken by features; the idle wrap-up holds most bugs; the radar ledger is unsafe with two writers; caveman, the gate file and `/week-check` contradict decisions; no backup for `chats/` and no recent commit; more than one chat at a time is not safe today.

**Where I was wrong (corrected above):**
- Em dashes do exist in live files (one skill, radar digests).
- The idle wrap-up does not start a new chat folder; it runs inside the original chat. The folder `e16b85d7` came from something else, probably a hand test.
- The overlap in `0b0b6a28` was the headless run misreading its own lock, not a proven double run.
- Five decision lines, not two, point at chats that do not exist.
- I expected the closed creator-search timer not to fire. It fired at 00:20 and cost $1.98.

**What the reviewer found that I missed:** failure written as success, no timeout, a folder renamed without consent, `session.yaml` corruption, the stale ledger overwrite, no per-call lockout check, the early lock release in `leads.py`, the hand resets of the caps before a real rate-limit error, the wide title filter, and two validator defects (unchecked time format; the HANDOFF rule blocks every off-scope task).

**Where we rank differently:** the reviewer puts "switch off the idle wrap-up" and "protect the X and LinkedIn accounts" above the pre-action hook, because those two cause damage now. I agree. Final order:

1. Switch off the idle wrap-up (two entries in `.claude/settings.json`), end its sleeping processes, delete the stuck lock in `github-review-jev`.
2. Do not run the uncapped X scan or reset the ledger by hand until `gates.py` locks its ledger, re-reads it after each wait, checks lockout and hours per call, and stops on a bad read.
3. Build the pre-action hook and deny list; fix the five contradictions in the same pass.
4. One locked writer for decisions, parked and HANDOFF; until then, one HANDOFF-writing chat at a time, and commit at each wrap-up.
5. Tighten the job title filter, then stop building and run one company end to end.
