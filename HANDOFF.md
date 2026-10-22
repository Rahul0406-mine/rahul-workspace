---
created: 2026-08-02T17:11
updated: 2026-10-22T22:05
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
- **Live:** job radar (`Work/job-radar/radar.py`, run daily 09:00 to 22:00), job search pipeline (`leads.py` with titles per DEC-122, `view.py`, gates; `leads.json` 36 leads 2026-10-21). Six pipeline files in `.claude/pipelines/job-hunt/` (positioning, radar, qualify-lead, company-research, company-playbook, application), loaded by `/run-workflow <name> [company]`; tracker `Work/applications/tracker.yaml`.
- **Waiting on Rahul:** send the grill message in ChatGPT chat "Ask Planning Questions"; say "place them" for `archive/Building Archive/paperclip-ideas/`.
- **Company first (DEC-148):** Job Hunt testing (posting radar, first run) is stopped; the focus now is finding startups and checking the accelerators and venture firms behind them. Building in `Building/company-sourcing/`: 1,680 sources in `sources.json`, 1,279 with a description from their own site, 735 portfolio pages (Tavily, DEC-153); 6,320 Y Combinator companies in `companies.json`, view `companies.html`; batch 2021 and after in `companies-2021-on.json` and `.html` (3,849). Curator research runs first (DEC-154) in `Building/gtm-job-curators/`: round one confirmed and graded in `round_one-shortlist.yaml` (`grading`): follow The Shortlist, GTMJobs.xyz, GTM Daily; backup GTM Engineer Pulse, GTME Roundup, Jai Toor, GTM Jobs, RevOps Roles; drop Role Trackr, RevOps Careers, Customer Success Jobs, Noemie Jacquemin. Boards checked (only RevOps Careers posts on social), 9 references.
- **Positioning:** drafted and staged in `Building/job-hunt-positioning/positioning.md` (goes into `.claude/docs/job-hunt.md`); all 23 lines confirmed, open points left in `chats/2026-10-21-bf81285a/state.yaml`.

### Content Creation
- **Live:** five content pipelines in `.claude/pipelines/content-creation/` (discover, research, plan-content, draft, review), loaded by `/run-workflow <name>`. One draft: `Work/posts/drafts/2026-09-24-readme-skim-vs-full-read.md`. Angles: `Work/posts/angles.md`.
- **Waiting on Rahul:** fill `Work/posts/voice-and-audience.md` and `Work/posts/proof-of-work.md` (headings only); pick the posting cadence (PARK-005).
- **Kept in Content:** creator search (stalled since 2026-10-11, batch one judged in `archive/Building Archive/creator-search/judged.yaml`, DEC-123).

### Workspace
- **Building now:** Handy voice dictation, replaces Wispr Flow on desktop (DEC-103, DEC-104). Handy installed with Parakeet Unified EN 0.6B. Pause wrapper live in `Work/handy/` (starts at login); third project in CLAUDE.md and the voice input rule in the user-level CLAUDE.md are live.
- **Building now:** Jev shadow trial (DEC-120, DEC-125), placed 2026-10-18: scripts in `C:/Users/DELL/.foreman/shadow/`, enqueue hooks on five events in user `settings.json`, verdict hook removed, build folder in `archive/Building Archive/jev-shadow-trial/`. Logs to `~/.foreman/jev-calls.jsonl`; moving it to `Jev Logs/` by date is a restructure step. Live check 2026-10-18: logging works, no hook delay, harmless Foreman "arrived before work_submitted" errors before a session's first prompt. **Next:** test the off switch. Other Jev tools parked until the trial ends.
- **Side items moved to parked 2026-10-21:** mods to check live, Handy settings, small decisions and the AWS and JobsPipe keys are PARK-076 to PARK-083, each with a trigger; Prompt Upgrade stays PARK-038.

## Planned

### Job Hunt
- GTM job curators (plan `chats/2026-10-22-gtm-job-curators/plan-gtm-job-curators.md`): **next** rerun the five Google queries on 2026-10-23 from 09:00 (gate hours; command in `chats/2026-10-22-curator-boards-grade/state.yaml`), rounds two and three, `report.md`. Then build for companies and post (PARK-091).
- Jev shadow trial review when Rahul ends the trial: read `~/.foreman/jev-calls.jsonl`, compare Foreman and jev-for-all, count Claude's disagreements, then write criteria and examples; decide on the parked Jev tools.
- Jev title filter plan (parked until the shadow trial review): review and place `archive/Building Archive/paperclip-ideas/`, labelled title set split into tuning and held-out, one Jev Choice question, shadow code in `Building/jev-title-filter/`, two weeks shadow. Steps in `chats/2026-10-13-jev-report-and-title-filter/state.yaml`.
- First real Job Hunt run: stopped for now and no longer a gate (DEC-147). Hypergen the only shortlist (`chats/2026-10-21-job-hunt-foundation/first-run/`). Resume only when Rahul says: `qualify-lead` on Hypergen, then `company-research`, `company-playbook`, `application`. Rahul sends.
- Company study (plan `chats/2026-10-22-company-study/plan-company-study.md`): step one done, 34 of 43 kept in `Building/company-study/screen.yaml`; paused until both lists are complete.
- Complete both lists (plan `chats/2026-10-22-company-study-run/plan-complete-lists.md`, approved): portfolio search done on Tavily (plan `chats/2026-10-22-complete-lists-run/plan-tavily-search.md`); **next** Rahul picks free recheck or Tavily for the 350 dead sites, dead-site run, then `pull`, checkpoint with Rahul before any ScrapeGraph call, then `describe-companies`, merge, `sources.html`; place in `Work/company-radar/` on his word.
- Company pipeline (`archive/Building Archive/company-pipeline/plan.md`): waits on three answers (scorecard rubric source, video recording tool, Rahul's third case).
- Grade the remaining 92 starred repos with `/github-review` when Rahul says.

### Content Creation
- First case study post from the first company, drafts only.

### Workspace
- Workspace restructure (`Building/workspace-restructure-plan/plan-workspace-restructure-v2.md`): the rest runs in parallel at level zero (DEC-143 to DEC-146, plan `chats/2026-10-21-parallel-build-plan/plan-parallel-build.md`). Job Hunt foundation done and placed 2026-10-21; harness closeout placed 2026-10-21 23:06 (hashes match), live suite 735 pass, 34 explained fails (`Building/harness-v2/fix-round-2.yaml`), the context watch fail fixed 2026-10-22; two guard rules paused until Rahul says restore (DEC-147). Parked rows of that plan are PARK-061 to PARK-075. Content skeleton placed 2026-10-22. **Next:** first real post through the content pipelines once Rahul fills the voice and proof of work files; publish, performance review and platform guides after it (PARK-088).
- Side items parked 2026-10-21: weekly voice review, tool trials, Composio fix (PARK-084 to PARK-086), defects plan (PARK-082), Prompt Upgrade fixes (PARK-038).

## Built

### Job Hunt
- Job radar: live, `Work/job-radar/radar.py`.
- Job search pipeline: live, `Work/job-radar/leads.py`, `view.py`, `gates.py`, diagram `Work/job-radar/pipeline-diagram.html`.
- GitHub review: live, `/github-review`, 119 repos graded.
- Jev research: done, `archive/Building Archive/jev-research/report.md` and `diagram.html` (Rahul has not read them yet).
- Jev phrasing tests: done; the report is no longer in `Jev Testing/question_design/` (folder empty on 2026-10-21, see `Building/job-hunt-foundation/registry-report.yaml`).
- Jev prompt router: catalog only, `archive/Building Archive/jev-prompt-router/` (build_catalog.py, catalog-overrides.json, catalog.json), not placed; parked until the Jev shadow trial review (PARK-046).
- Job Hunt foundation: live 2026-10-21, pipeline template version 2, six job hunt pipelines, three templates (qualified lead, company playbook, application tracker), `/run-workflow`, `scripts/check-pipeline.py`, `scripts/check-registry.ps1` (registry 0 missing), `Work/job-radar/test_leads.py`.

### Workspace
- Idle wrap-up: live, `.claude/hooks/idle-wait.ps1`.
- Content skeleton: live 2026-10-22, five pipelines in `.claude/pipelines/content-creation/`, templates `content-brief`, `linkedin-post`, `x-post` in `.claude/templates/`, headings-only `Work/posts/voice-and-audience.md` and `proof-of-work.md`, `draft-post` saves one file per platform and Rahul's rough draft; review notes parked (PARK-089).
- Everything search: live, `es` across all drives, rule in CLAUDE.md, entry in `.claude/tools/tools.yaml`, `/doctor-tools` row (DEC-128).
- LLM council: shelved, Bedrock build deleted (DEC-112, PARK-039).
- HANDOFF restructure: live, `HANDOFF.md`, `/wrap-up` step 6, `/lets-continue`, `.claude/templates/handoff.template.md`.
- Handy pause wrapper: live, `Work/handy/` (AutoHotkey version 2, Startup shortcut).
- Terminal Desk mod with Task checklist (Workspace records window removed 2026-10-16): live, `C:/Users/DELL/.claude/skills/terminal-desk/` (DEC-105); `/desk`, checklist in each chat's `state.yaml`.
- Prompt Upgrade mod: built, not placed, `archive/Building Archive/prompt-upgrade/` (DEC-107); `/better`, validate and 14 tests pass.
- Daily Challenge mod: live, `C:/Users/DELL/.claude/skills/daily-challenge/`; `/challenge`, 365 challenges, streak; validate and 25 tests pass.
- Parallel-safe wrap-up: live, `scripts/records.ps1`, records check in `.claude/hooks/guard-pre.ps1`, `records-release.ps1` (DEC-109, DEC-110); records lock, ids and times from the script, recent and unwrapped chats at session start; 45 sandbox tests pass.
- Work Report mod: live, `C:/Users/DELL/.claude/skills/work-report/` (DEC-108, DEC-111); rows per project, salary-based rate, saved, invested and net; 16 tests pass.
- Orchestrator kit and phase 2 harness: live, `/orchestrate on <task>`, `.claude/orchestration.yaml`, `guard-pre.ps1` with the rule engine on `.claude/harness/guardrails.json`, plan approval, permission words, close check, `log-io.ps1` backstop, tests `tests/run-all.ps1` (DEC-140, DEC-134); speed fixes placed 2026-10-20 (context watch, Foreman window); records in `archive/Building Archive/`.
- Model role router: live, `.claude/routing.yaml`, agents `reader` (Haiku), `executor` (Sonnet), `reviewer` (Opus), `/route on|off`, route hooks plus the role check in `guard-pre.ps1` (DEC-116); used live 2026-10-19.
- treg tool gateway: live, entry in `.claude/tools/tools.yaml`, skill and MCP at user scope; ask Rahul before any paid call. Optional: Rahul rotates the team token (it was pasted in chat).
- Building Archive: live, `archive/Building Archive/` (DEC-117); placed folders move there after placing; 12 unfinished folders parked there 2026-10-16, their tasks above still stand. `jev-accuracy-loop` and `jev-router-patch` parked there too (DEC-120); jev-rules and claude-jev switched off in user settings.
