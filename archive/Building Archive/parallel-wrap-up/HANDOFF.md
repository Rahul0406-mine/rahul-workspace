---
created: 2026-08-02T17:11
updated: 2026-10-16T06:05
---
# HANDOFF

## What this workspace is

Rahul's workspace for getting hired as a GTM Engineer by the end of 2026. Claude is his thinking, research and writing partner. Every task serves one of the three projects below.

## Projects

- **Job Hunt**: get hired as a GTM Engineer (titles: GTM Engineer, Founding GTM Engineer, Head of GTM), remote first, anywhere.
- **Content Creation**: post proof of work on LinkedIn and X. No post published yet.
- **Workspace**: improve this local workspace and test tools (Claude, Jev, ChatGPT, Handy voice dictation) so the other two projects go faster (DEC-102).

## Where each project is

### Job Hunt
- **Building now:** Jev prompt router, the first Jev build (DEC-101): Jev picks skill, files and model for each prompt; log only for about a week first. Step 2 of 8 done, `Building/jev-prompt-router/`, plan `chats/2026-10-14-jev-pipeline-build/plan-jev-prompt-router.md`.
- **Live:** job radar (`Work/job-radar/radar.py`, run daily 09:00 to 22:00), job search pipeline (`leads.py`, `view.py`, gates; first live run not done, no `leads.json` yet).
- **Waiting on Rahul:** send the grill message in ChatGPT chat "Ask Planning Questions"; say "place them" for `Building/paperclip-ideas/`; confirm that Senior or Lead GTM Engineer counts as GTM Engineer; rotate the JobsPipe API key; review `Building/jev-prompt-router/catalog.json` (skill roster, file purposes).

### Content Creation
- **Building now:** nothing. One draft: `Work/posts/drafts/2026-09-24-readme-skim-vs-full-read.md`. Angles: `Work/posts/angles.md`.
- **Waiting on Rahul:** decide whether the creator search continues (stalled since 2026-10-11, batch one judged in `Building/creator-search/judged.yaml`).

### Workspace
- **Building now:** Handy voice dictation, replaces Wispr Flow on desktop (DEC-103, DEC-104). Handy installed with Parakeet Unified EN 0.6B. Pause wrapper live in `Work/handy/` (starts at login); third project in CLAUDE.md and the voice input rule in the user-level CLAUDE.md are live. First test of `/lets-continue` in a fresh chat is still due.
- **Waiting on Rahul (report):** in a new session run `/report` and check the gold Work Report chip in the footer (never seen live).
- **Waiting on Rahul (prompt upgrade):** Prompt Upgrade mod (`/better`) is staged in `Building/prompt-upgrade/`, loaded only in its own session; say which fixes to build (PARK-038) and "place them" after.
- **Waiting on Rahul (daily challenge):** open the Daily Challenge mod once on screen and say what to change; say "place them" for `Building/daily-challenge/`.
- **Waiting on Rahul (desk):** open `/desk` and check the Task checklist (plan `chats/2026-10-16-terminal-desk-checklist/plan-terminal-desk-checklist.md`, last step); review `archive/records/` and say which archived decisions, parked ideas or workspace.yaml entries come back (DEC-106).
- **Waiting on Rahul:** in Handy raise the history limit from 5, turn filler word removal off, remove "Cloud" from custom words, keep mute while recording on (safety net for media Windows cannot pause); retest the wrapper with Spotify and YouTube both playing, then Claude reads `Work/handy/media.log`; keep or delete `Building/idle-wrap-up-fix/` (three idle test scripts only); approve `chats/2026-10-12-chatgpt-review-judgment/plan-fix-confirmed-defects.md`; remove every trace of AWS (PARK-037, next chat, plan mode first; it retires the Bedrock LLM council).

## Planned

### Job Hunt
- Jev prompt router steps 3 to 8: `router.py` in log mode, `jev.ps1` launcher, 30-prompt test set Rahul labels, held-out score, place, one week log only.
- Jev title filter plan (after the router): review and place `Building/paperclip-ideas/`, drop "gtm lead" from the `leads.py` role regex, labelled title set split into tuning and held-out, one Jev Choice question, shadow code in `Building/jev-title-filter/`, two weeks shadow. Steps in `chats/2026-10-13-jev-report-and-title-filter/state.yaml`.
- First live run of the job search pipeline.
- Company pipeline (`Building/company-pipeline/plan.md`): waits on three answers (scorecard rubric source, video recording tool, Rahul's third case).
- Grade the remaining 92 starred repos with `/github-review` when Rahul says.

### Content Creation
- First case study post from the first company, drafts only.

### Workspace
- Weekly voice review (DEC-103): reads Handy history (`%APPDATA%\com.pais.handy\history.db`) for repeated phrases, filler words, restarted sentences and vocabulary; code counts, Claude judges, one practice target a week. Plan mode first.
- Finish Claude and ChatGPT loop run 1 (`chats/2026-10-13-claude-chatgpt-loop-run/state.yaml`).
- Jev query method walkthrough, step 2 of 7 (`chats/2026-10-13-jev-query-method/state.yaml`).
- Fix confirmed defects plan, then the workspace fixes: protect X and LinkedIn in `gates.py` before any gated run, control net for parallel chats, fix contradictions, safety net, smaller fixes.
- Prompt Upgrade fixes (PARK-038): chat context for the model calls, let @ mentions, pastes and short answers through, Send as typed on every step, placeholder warning. Plan mode first.
- Fix the Composio MCP connection (`chats/2026-10-13-2c343380/state.yaml`).

## Built

### Job Hunt
- Job radar: live, `Work/job-radar/radar.py`.
- Job search pipeline: live, `Work/job-radar/leads.py`, `view.py`, `gates.py`, diagram `Work/job-radar/pipeline-diagram.html`.
- GitHub review: live, `/github-review`, 119 repos graded.
- Jev research: done, `Building/jev-research/report.md` and `diagram.html` (Rahul has not read them yet).
- Jev phrasing tests: done, `Jev Testing/question_design/jev_question_design_report.md`.
- Jev prompt router (current build): catalog only, `Building/jev-prompt-router/` (build_catalog.py, catalog-overrides.json, catalog.json), not placed. Router, launcher and test set not built yet.

### Workspace
- Idle wrap-up: live, `.claude/hooks/idle-wait.ps1`.
- LLM council: built in `Building/llm-council/`, not run (Bedrock access blocked).
- HANDOFF restructure: live, `HANDOFF.md`, `/wrap-up` step 6, `/lets-continue`, `.claude/templates/handoff.template.md`.
- Handy pause wrapper: live, `Work/handy/` (AutoHotkey version 2, Startup shortcut).
- Terminal Desk mod with Task checklist and Workspace records: live, `C:/Users/DELL/.claude/skills/terminal-desk/` (DEC-105); `/desk`, checklist in each chat's `state.yaml`.
- Prompt Upgrade mod: built, not placed, `Building/prompt-upgrade/` (DEC-107); `/better`, validate and 14 tests pass.
- Daily Challenge mod: built, not placed, `Building/daily-challenge/`; `/challenge`, 365 challenges, streak; validate and 25 tests pass.
- Work Report mod: live, `C:/Users/DELL/.claude/skills/work-report/` (DEC-108); `/report`, `/report settings`, footer chip; 11 tests pass.
