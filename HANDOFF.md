---
created: 2026-08-02T17:11
updated: 2026-10-18T15:29
---
# HANDOFF

## What this workspace is

Rahul's workspace for getting hired as a GTM Engineer by the end of 2026. Claude is his thinking, research and writing partner. Every task serves one of the three projects below.

## Projects

- **Job Hunt**: get hired as a GTM Engineer (titles: GTM Engineer, Founding GTM Engineer only, DEC-122), remote first, anywhere.
- **Content Creation**: post proof of work on LinkedIn and X. No post published yet.
- **Workspace**: improve this local workspace and test tools (Claude, Jev, ChatGPT, Handy voice dictation) so the other two projects go faster (DEC-102).

## Where each project is

### Job Hunt
- **Live:** job radar (`Work/job-radar/radar.py`, run daily 09:00 to 22:00), job search pipeline (`leads.py`, `view.py`, gates; first live run not done, no `leads.json` yet).
- **Waiting on Rahul:** send the grill message in ChatGPT chat "Ask Planning Questions"; say "place them" for `archive/Building Archive/paperclip-ideas/`; rotate the JobsPipe API key.

### Content Creation
- **Building now:** nothing. One draft: `Work/posts/drafts/2026-09-24-readme-skim-vs-full-read.md`. Angles: `Work/posts/angles.md`.
- **Kept in Content:** creator search (stalled since 2026-10-11, batch one judged in `archive/Building Archive/creator-search/judged.yaml`, DEC-123).

### Workspace
- **Building now:** Handy voice dictation, replaces Wispr Flow on desktop (DEC-103, DEC-104). Handy installed with Parakeet Unified EN 0.6B. Pause wrapper live in `Work/handy/` (starts at login); third project in CLAUDE.md and the voice input rule in the user-level CLAUDE.md are live.
- **Building now:** Jev shadow trial (DEC-120: Foreman and jev-for-all both in shadow mode as background hooks in every Claude Code session, existing TypeSafe key for both, no end date, Rahul ends it), plan `chats/2026-10-16-foreman-trial/plan-jev-shadow-trial.md`, replaced by `chats/2026-10-16-jev-shadow-trial/plan-jev-shadow-trial-v2.md`; placed 2026-10-18 (scripts in `C:/Users/DELL/.foreman/shadow/`, hooks in user `settings.json`, build folder in `archive/Building Archive/jev-shadow-trial/`). **Next:** live test in a new session (Claude checks the log, hook delay, off switch). Foreman at `repos/foreman` (in `.gitignore`). jev-for-all tested against TypeSafe: works with `LAYA_MODEL=jev-latest`, runs on Node (no Bun). One log `~/.foreman/jev-calls.jsonl` with `tool` and `decision_type` fields; Claude's verdict only on lines where a tool would act. Other Jev tools parked until the trial ends.
- **Waiting on Rahul (report):** in a new session run `/report`, check the footer chip and that a scoped chat's prompt lands in its project row (never seen live).
- **Waiting on Rahul (prompt upgrade):** Prompt Upgrade mod (`/better`) is staged in `archive/Building Archive/prompt-upgrade/`, loaded only in its own session; say which fixes to build (PARK-038) and "place them" after.
- **Waiting on Rahul (daily challenge):** restart Claude Code, run `/challenge` once and say what to change (placed, never seen on screen).
- **Waiting on Rahul (parallel wrap-up):** next time two chats run, wrap both up within seconds and check that `scripts/records.ps1 recent` shows both and HANDOFF kept both edits; the first new session moves 10 empty chat folders to `archive/chats-empty/`.
- **Waiting on Rahul (learning prompt):** paste `archive/Building Archive/learn-skill/chatgpt-learn-prompt.md` (version 3) into a ChatGPT Project and run `archive/Building Archive/learn-skill/tests.md` on Python and GTM systems; bring back what fails (DEC-114).
- **Waiting on Rahul (desk):** open `/desk` and check the Task checklist (plan `chats/2026-10-16-terminal-desk-checklist/plan-terminal-desk-checklist.md`, last step); review `archive/records/` and say which archived decisions, parked ideas or workspace.yaml entries come back (DEC-106).
- **Waiting on Rahul:** in Handy raise the history limit from 5, turn filler word removal off, remove "Cloud" from custom words, keep mute while recording on (safety net for media Windows cannot pause); retest the wrapper with Spotify and YouTube both playing, then Claude reads `Work/handy/media.log`; keep or delete `archive/Building Archive/idle-wrap-up-fix/` (three idle test scripts only); approve `chats/2026-10-12-chatgpt-review-judgment/plan-fix-confirmed-defects.md`; delete the access key aws-cli-key in the AWS console and remove the AWS lines left in user `settings.json` and `.claude.json`, or allow Claude to (DEC-112).

## Planned

### Job Hunt
- Jev shadow trial review when Rahul ends the trial: read `~/.foreman/jev-calls.jsonl`, compare Foreman and jev-for-all, count Claude's disagreements, then write criteria and examples; decide on the parked Jev tools.
- Jev title filter plan (parked until the shadow trial review): review and place `archive/Building Archive/paperclip-ideas/`, drop "gtm lead" from the `leads.py` role regex, labelled title set split into tuning and held-out, one Jev Choice question, shadow code in `Building/jev-title-filter/`, two weeks shadow. Steps in `chats/2026-10-13-jev-report-and-title-filter/state.yaml`.
- First live run of the job search pipeline.
- Company pipeline (`archive/Building Archive/company-pipeline/plan.md`): waits on three answers (scorecard rubric source, video recording tool, Rahul's third case).
- Grade the remaining 92 starred repos with `/github-review` when Rahul says.

### Content Creation
- First case study post from the first company, drafts only.

### Workspace
- Workspace restructure from the five ChatGPT conversations in `conversations/` (DEC-121 to DEC-127, DEC-129): Claude has full freedom, `.claude/` and the harness come first. **Next:** Rahul commits git; a new chat reads all five conversations in depth and writes one phased plan merging `chats/2026-10-17-chatgpt-plan-adoption/plan-workspace-restructure.md` and the master brief in `conversations/2026-10-17-conversations-4/`; Rahul reviews it.
- Weekly voice review (DEC-103): reads Handy history (`%APPDATA%\com.pais.handy\history.db`) for repeated phrases, filler words, restarted sentences and vocabulary; code counts, Claude judges, one practice target a week. Plan mode first.
- Finish Claude and ChatGPT loop run 1 (`chats/2026-10-13-claude-chatgpt-loop-run/state.yaml`).
- Jev query method walkthrough, step 2 of 7 (`chats/2026-10-13-jev-query-method/state.yaml`).
- Fix confirmed defects plan, then the workspace fixes: protect X and LinkedIn in `gates.py` before any gated run, fix contradictions, safety net, smaller fixes.
- Prompt Upgrade fixes (PARK-038): chat context for the model calls, let @ mentions, pastes and short answers through, Send as typed on every step, placeholder warning. Plan mode first.
- Fix the Composio MCP connection (`chats/2026-10-13-2c343380/state.yaml`).

## Built

### Job Hunt
- Job radar: live, `Work/job-radar/radar.py`.
- Job search pipeline: live, `Work/job-radar/leads.py`, `view.py`, `gates.py`, diagram `Work/job-radar/pipeline-diagram.html`.
- GitHub review: live, `/github-review`, 119 repos graded.
- Jev research: done, `archive/Building Archive/jev-research/report.md` and `diagram.html` (Rahul has not read them yet).
- Jev phrasing tests: done, `Jev Testing/question_design/jev_question_design_report.md`.
- Jev prompt router: catalog only, `archive/Building Archive/jev-prompt-router/` (build_catalog.py, catalog-overrides.json, catalog.json), not placed; parked until the Jev shadow trial review (PARK-046).

### Workspace
- Idle wrap-up: live, `.claude/hooks/idle-wait.ps1`.
- Everything search: live, `es` across all drives, rule in CLAUDE.md, entry in `.claude/tools/tools.yaml`, `/doctor-tools` row (DEC-128).
- LLM council: shelved, Bedrock build deleted (DEC-112, PARK-039).
- HANDOFF restructure: live, `HANDOFF.md`, `/wrap-up` step 6, `/lets-continue`, `.claude/templates/handoff.template.md`.
- Handy pause wrapper: live, `Work/handy/` (AutoHotkey version 2, Startup shortcut).
- Terminal Desk mod with Task checklist (Workspace records window removed 2026-10-16): live, `C:/Users/DELL/.claude/skills/terminal-desk/` (DEC-105); `/desk`, checklist in each chat's `state.yaml`.
- Prompt Upgrade mod: built, not placed, `archive/Building Archive/prompt-upgrade/` (DEC-107); `/better`, validate and 14 tests pass.
- Daily Challenge mod: live, `C:/Users/DELL/.claude/skills/daily-challenge/`; `/challenge`, 365 challenges, streak; validate and 25 tests pass.
- Parallel-safe wrap-up: live, `scripts/records.ps1`, `.claude/hooks/records-guard.ps1` and `records-release.ps1` (DEC-109, DEC-110); records lock, ids and times from the script, recent and unwrapped chats at session start; 45 sandbox tests pass.
- Work Report mod: live, `C:/Users/DELL/.claude/skills/work-report/` (DEC-108, DEC-111); rows per project, salary-based rate, saved, invested and net; 16 tests pass.
- Model role router: live, `.claude/routing.yaml`, agents `reader` (Haiku), `executor` (Sonnet), `reviewer` (Opus), `/route on|off`, four `route-` hooks (DEC-116). Waiting on Rahul: restart with `claude --model opus`, `/route on`, live test.
- Building Archive: live, `archive/Building Archive/` (DEC-117); placed folders move there after placing; 12 unfinished folders parked there 2026-10-16, their tasks above still stand. `jev-accuracy-loop` and `jev-router-patch` parked there too (DEC-120); jev-rules and claude-jev switched off in user settings.
