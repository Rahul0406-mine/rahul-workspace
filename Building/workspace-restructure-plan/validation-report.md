# Validation report: .claude/ and the harness

Date: 2026-10-19T17:03:45. Phase: workspace restructure phase 1 (baseline and validation). Plan: Building/workspace-restructure-plan/plan-workspace-restructure-v2.md.
Method: read only inventory of the live files, plus the checks named under each item. Nothing was changed during the inspection.

## How to read this report

- Every finding carries a class, a severity, a status, its evidence (a path, a command and its output, or a log row) and a recommended correction.
- Classes: **confirmed defect** (checked and wrong today, or wrong when found and since fixed), **missing requirement** (something the rules need that does not exist), **design concern** (works, but the design will cause trouble), **unverified behavior** (could not be checked from files or a safe test), **improvement opportunity** (works, could be better).
- Severity: **high** (a rule Rahul relies on can fail silently, or work can be lost), **medium** (wrong or misleading, with a workaround), **low** (tidiness, wording).
- Status: open, or fixed with the date. Fixed findings are counted apart from open ones.
- A check counts as passed only when it was actually run. Reading the instructions for a check is not a pass.

## Summary

- The workspace is held by one blocking hook (guard-pre.ps1) and a lot of instruction. Of 243 rules, 187 are held only by Claude remembering them. Only 22 are held by a hook that blocks. No settings permission rule exists; the one rule counted as held by a permission in item 8 is a command line tool limit in idle-wait.ps1 (the allowed tools list for the headless wrap-up), not a settings rule.
- The guard timeout defect is fixed and placed on 2026-10-19 and rechecked live. A stall longer than 60 seconds still lets a call through.
- The harness folder (gates, flow, validator) is documentation only. Nothing calls it, and its validator cannot run because a Python package is missing.
- 35 findings: 33 open and 2 fixed. Open by severity: 5 high, 16 medium, 12 low. All 35 by class: 14 confirmed defects (13 open, 1 fixed), 4 missing requirements, 6 design concerns, 5 unverified behaviors, 6 improvement opportunities (5 open, 1 fixed).
- The three that matter most: no hook can stop a read of archive/, repos/ or E:/Obsidian/ (finding 1); Rahul's approval is not on disk, so a guard cannot tell an approved write from an unapproved one (finding 3); several documents tell Claude to do what the main rules forbid (finding 4). Two more open high findings: finding 2 (most rules are held by instruction only) and the chat save hook marks a chat closed even when the save failed, so work can be lost silently (finding 5).

## The ten baseline items

### 1. Inventory of relevant files
Evidence file: inventory-claude.yaml. It lists 16 hook scripts and libraries (lines 6 to 21 of the inventory); the live hooks folder holds 20 today, after the guard fix. It also lists the harness folder (gates, flow, two schemas, a validator, a token counter, two run folders), 5 root files, 13 skill folders (diagram-design alone holds 279 files), 6 commands, 3 agents, 7 docs, 7 templates, the tools file, 6 pointer files and 3 old plans. The inventory predates the guard fix: it still lists records-guard.ps1 and route-guard.ps1, which guard-pre.ps1 replaced on 2026-10-19. New files since then (guard-pre.ps1, guard-lib.ps1, context-watch-lib.ps1, worker-registry.ps1, subagent-context-watch.ps1, orchestrate-inject.ps1, orchestration.yaml, the orchestrate command, two worker templates) are described in enforcement-matrix.yaml. Surprises: leftover bytecode from Python 3.10, a launch file pointing into archive/, and a stray notes file named statusline.

### 2. Purpose of each component
Evidence file: inventory-claude.yaml. Every hook, command, agent and doc has an identifiable purpose. Components with no clear purpose: .claude/docs/layout.md (describes an old layout, read by nothing), section.template.yaml and script.template.py (read by nothing, and the folders the first one points to do not exist), .claude/launch.json (dead), the statusline notes file, and the stray study skill copy SKILL.ste.md. Two components with one purpose: gates.yaml and flow.md both define the session gates, with different gate lists. The caveman family of skills overlaps the Concise output style.

### 3. Entry points and dependencies
Evidence file: inventory-claude.yaml. Hooks are entered from settings.json events. Commands are entered by typing them; wrap-up is also entered by idle-wait.ps1 for the idle wrap-up. Nothing calls HARNESS.md, gates.yaml, flow.md or validate_run.py; only the week-check command mentions the harness. validate_run.py claims a Stop hook that does not exist. chat-lib.ps1 is the shared library for the older hooks; guard-lib.ps1 and context-watch-lib.ps1 serve guard-pre.ps1. chat-lib.ps1 has two functions with no caller. Jev-map files point to six real targets.

### 4. Hook registrations and matchers
Evidence file: hook-registrations.yaml (read on 2026-10-18), updated by the live settings.json (read 2026-10-19) and the enforcers list at the top of enforcement-matrix.yaml. Project hooks today, timeouts in seconds:

| Event | Matcher | Script | Timeout | Can block |
| --- | --- | --- | --- | --- |
| SessionStart | none | caveman-activate.ps1, chat-start.ps1 | 10, 15 | no |
| UserPromptSubmit | none | context-watch.ps1, idle-cancel.ps1, route-inject.ps1, orchestrate-inject.ps1 | 15, 15, 10, 10 | no |
| PreToolUse | * | guard-pre.ps1 | 60 | yes, the only blocking hook |
| PostToolUse | Read, Grep, Glob, Write, Edit, MultiEdit, NotebookEdit, Bash, PowerShell | log-io.ps1 | 60 | no (backstop that reports) |
| PostToolUse | Agent, Task | route-log.ps1 | 10 | no |
| PostToolUse | * | subagent-context-watch.ps1 | 10 | no (reminds) |
| PreCompact | none | chat-save.ps1 | 120 | no |
| Stop | none | context-watch.ps1, idle-arm.ps1, records-release.ps1, route-report.ps1 | 15, 15, 10, 10 | no |
| SessionEnd | none | chat-save.ps1, idle-cancel.ps1 | 120, 15 | no |
| SubagentStart, SubagentStop | none | worker-registry.ps1 | 10, 30 | no |

The status line runs statusline.ps1. User level hooks (Orca on every event, synchronous; Jev shadow enqueue on five events, asynchronous; two sound alerts) hold no workspace rule. The matcher on the blocking hook is now every tool, but its checks cover only records, agent roles, workers and launches. A main session call that is not Agent, Task or Skill and names no record exits before any check runs, so reads are not guarded. Whether Orca ever blocks is unknown (closed program).

### 5. Validators, tests and results
Evidence files: validators-check.yaml and spike-results.yaml.
- Harness validator (validate_run.py): ran on both recorded runs on 2026-10-19 and failed to start. The package jsonschema is missing in the global Python and in .venv-jobtools (exit 1, both runs). It writes nothing. Result: could not run.
- Guard test suite (in archive/Building Archive/guard-timeout-fix/tests/): 209 pass, 0 fail (records and role checks 41, worker guard 34, worker context watch 50, main hooks 14, guard-pre 33, backstop 37). This result is reported in validators-check.yaml; this report did not rerun it.
- Live check of three guard cases in a desktop chat after placing: passed (live-test-orchestrator.yaml, recheck_after_guard_fix).
- Original records script suite (45 sandbox tests): not opened, because it is in archive/ and needs Rahul's yes. Its guard half is covered by the 41 above; the records.ps1 half (lock, ids, times, recent, sweep) has no current result.
- Spike, 2026-10-18: a PreToolUse exit 2 and a JSON deny both block in bypass mode, for the main session and for a subagent (six cases run). A prompt hook sees the raw prompt byte for byte when it decodes input as UTF-8. An older note that hooks read input with the console reader and break non-ASCII text no longer applies: chat-lib.ps1 lines 11 to 14, guard-pre.ps1 lines 19 to 21 and subagent-context-watch.ps1 line 13 all read raw bytes and decode UTF-8.
- Timeout spike (archive/Building Archive/guard-timeout-fix/timeout-spike.yaml): timeout 60 holds a 15 second stall; timeout 10 fails open.

### 6. Missing files and broken references
Evidence file: references-check.yaml. 93 files scanned, 636 references found, 357 unique, 133 missing after 28 slash commands were filtered out (155 before). The map file workspace.yaml was not really scanned: the script tests only values under the keys path, file, live_path and location, and the scan checked one reference in the whole map (finding 7). Real broken references: .claude/TOOLS-REGISTRY.md (retired, still named in the stray study skill copy, an old plan, and by workspace.yaml lines 96 and 677, which the scan did not test), .claude/docs/handoff.md (named by session-pipeline.md), the retired records-guard.ps1 (named in HANDOFF.md), Second Brain/ paths (the plan renames it to brain/, not done), Jev Testing/ and Jev Logs/ paths, Old/ paths in git.md and cloud-sessions.md (the folder is now archive/), de-slop reference files (brand.md, organization.md, strategy.md, icp.md, company-fit.md, voice.md, visual.md, Work/posts/de-slop-log.md), Work/job-radar/leads.json and leads.html named in job-hunt.md, and Building/ folders that have since moved to archive/. False alarms: bare file names that live in each chat folder (session.yaml, state.yaml, route.yaml, models.jsonl, changes.jsonl, hook-events.jsonl, active-agents.json), commands and scripts named without their folder (records.ps1, idle-wait.ps1), global files read from E:/.claude/ (SOUL.md, IDENTITY.md, USER.md), E:\Obsidian\ (named only to forbid it), files that diagram-design creates, the old workspace-reset plan's paths from the previous root, and text that only looks like a path. A split of real against false alarm was made from reading the list, not by checking each one.

### 7. Conflicting or outdated documents
Evidence files: conflicting-documents.yaml and the contradictions list in inventory-claude.yaml.
- gates.yaml against flow.md: twelve differences. gates.yaml (four session gates, a step gate schema, a weekly gate) says it replaces the older six gates in flow.md, but flow.md still uses them. The two recorded runs are scored on the flow.md gates, so the validator would reject them. Neither matches what runs: no gate runs at all.
- HARNESS.md: eleven claims, ten say enforced no and one is partly coded in a validator nothing runs. What actually runs and is not mentioned there: the records lock and the agent limits.
- Documents against CLAUDE.md (CLAUDE.md matches what runs in each pair): job-hunt.md searches Head of GTM and drops India on-site roles; content-creation.md says project 2 of 2 and handoff.template.md lists two projects; git.md, cloud-sessions.md and layout.md use Old/ and sessions/; cloud-sessions.md tells the session to commit and push; gates.yaml and the caveman skill run the writing gates on all writing; session-pipeline.md and flow.md say no mid-task check-ins; the study skill reads repos/README.md; wrap-up.md uses Building/<name>/ where CLAUDE.md says Building/<task>/; lets-continue.md contradicts its own two lines on writes; the week-check command expects a posting cadence line that CLAUDE.md lacks; the github-review command runs plain python where tools.yaml says research tools run in .venv-jobtools.
- Codes in files that forbid codes: human-truth.md, content-creation.md, wrap-up.md, gates.yaml and several templates.

### 8. Rules documented but not enforced
Evidence file: enforcement-matrix.yaml (summary_total). 243 rules checked: CLAUDE.md and HARNESS.md (96), gates, flow and agent files (part two), commands and others. Held by instruction only 187, hook blocks 22, hook reminds 16, hook logs 6, script 8, permission 1, none 3. Claims against code: matches 19, overstated 2, understated 23, not claimed 199. Ten rules that a hook could hold are named in held_only_by_instruction_but_a_hook_could_hold_it: scan written text for em dashes after each write; remind at Stop when scope is empty; remind at Stop when the state file is stale; block a HANDOFF.md write when the chat scope is off scope (three rules share this check); compare HANDOFF.md sections with the template; count HANDOFF.md lines on write; count summary lines in the state file on write; a script that checks the named paths exist. Reads of archive/, repos/, E:/Obsidian/ and E:/.claude/ are only logged after the fact. The one rule held by a permission is the headless idle wrap-up tool limit in idle-wait.ps1 (the allowed tools list on the command line; enforcement-matrix.yaml line 1797), not a settings rule.

### 9. Controls enforced but not tested
Evidence file: enforcement-matrix.yaml (summary_total, enforced_but_untested). 24 rules have a control but no test: 13 from CLAUDE.md, 1 from the flow file, 4 from the agent files and 6 from the commands. The list of keys and the rule text under each are in the evidence file. They are mostly reminders and logging in the context watch, chat start, idle wrap-up and routing hooks. The blocking checks in guard-pre.ps1 are tested (209 cases). Nothing in this list has a test of its own.

### 10. Unknowns that static inspection cannot settle
Evidence: findings-seed.yaml, hook-registrations.yaml, baseline-audit.yaml, validators-check.yaml.
- Whether memory pressure causes the hook stalls. The machine has 2.5 to 2.8 GB free of 15.7, with 13 to 15 Claude processes and 8 Orca processes, and each tool call starts several hook processes. A test: time the hook start under normal and low memory and log stalls over a week (parked idea 48, hook load cuts).
- Whether a stall over 60 seconds ever happens now. A test: watch the backstop breach rows in hook-events.jsonl over a week.
- Whether Orca ever blocks a call. Closed program. A test: read its log or run a session with it off.
- Whether the Jev shadow off switch works (never tested), and whether its 28 "arrived before work_submitted" errors matter.
- Whether both status lines (project and user) are set and which wins (the registration file notes project wins, not checked).
- Which permission mode the desktop chat runs in (finding 21).
- The 45 records script tests: need Rahul's yes to open the archive folder and rerun.
- Whether the idle wrap-up still works end to end (its cost cap of 2 US dollars and 15 minute limit are hard coded; not run in this phase).
- What a fresh worker sees in a real orchestrated chat beyond the three live guard cases already rechecked.

## Findings

Sorted high first, then medium, then low. Status is open unless stated.

| Number | Class | Severity | Status | Finding | Evidence | Recommended correction |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | missing requirement | high | open | No hook can stop a read of archive/, repos/, E:/Obsidian/ or E:/.claude/; reads are only logged after the fact, and the reader agent bans are text only. | enforcement-matrix.yaml, enforcers (guard-pre.ps1 and log-io.ps1); hook-registrations.yaml, observations | Phase 2 input: the parked read guard idea (parked idea 3 in parked.jsonl). A read guard that blocks E:/Obsidian/ always, allows only SOUL.md, IDENTITY.md and USER.md in E:/.claude/, and allows archive/ and repos/ only with Rahul's yes, as archive/archive.yaml says. |
| 2 | missing requirement | high | open | 187 of 243 rules are held only by Claude remembering them; no permission rule exists at any level and the session is assumed to run in bypass mode (finding 21). | enforcement-matrix.yaml, summary_total | Phase 2: rank the 187 by harm and move the top ones to hooks first. |
| 3 | missing requirement | high | open | Rahul's approval is not on disk and no hook watches ExitPlanMode, so a guard cannot tell an approved write from an unapproved one. | baseline-audit.yaml, what_this_means; hook-registrations.yaml, observations | Phase 2: record plan approval on disk first, then guard writes against it. |
| 4 | confirmed defect | high | open | Documents tell Claude to do what the main rules forbid: commit and push (cloud-sessions.md), writing gates on all writing (gates.yaml, caveman skill), read repos/README.md (study skill), run a script inside archive/ (tools.yaml), search Head of GTM and drop India roles (job-hunt.md). | inventory-claude.yaml, contradictions_between_files; conflicting-documents.yaml; decisions.jsonl, DEC-122 | Rewrite each to match CLAUDE.md. Head of GTM is already ruled out by the job titles decision (job-hunt.md line 7 contradicts it); only the India on site part needs asking Rahul. |
| 5 | confirmed defect | high | open | The chat save hook ignores a failed save and still marks the chat closed at session end, so work can be lost silently. | .claude/hooks/chat-save.ps1 lines 17 to 27 (the save call output is discarded and its exit code is never read, then session.yaml is set to closed); inventory-claude.yaml line 19 | Check the save result; mark the chat closed only when the save worked, and report a failure. |
| 6 | confirmed defect | high | fixed 2026-10-19 | Worker guards failed open in the live orchestrator test; hook groups stalled 11 to 45 seconds and Claude Code lets the call through at the timeout. | spike-guard-timeouts.yaml; live-test-orchestrator.yaml, recheck_after_guard_fix | Fixed: one guard at timeout 60 plus a backstop; live recheck passed. |
| 7 | confirmed defect | medium | open | The reference check never tests the map: it tests only values under the keys path, file, live_path and location, so map entry keys and inline lists in workspace.yaml are skipped. Only one reference in the whole map was checked. workspace.yaml still lists .claude/TOOLS-REGISTRY.md (lines 96 to 102, status active, and line 677 in the study skill reads), and the file does not exist. | check-references.py lines 13 and 20; references-check.yaml line 678 (workspace.yaml: 1); workspace.yaml lines 96 to 102 and 677 | Phase 4 registry check must test entry keys and lists. Repair the two workspace.yaml lines in the records phase. |
| 8 | confirmed defect | medium | open | The harness validator cannot run (jsonschema missing in both Pythons) and nothing calls it; it last ran 2026-10-08. | validators-check.yaml, harness_validator | Decide the harness entry point (open decision 5); install the package when phase 2 revises the validator (open decision 1). |
| 9 | confirmed defect | medium | open | Two rules (the gate flow and its close step) name validate_run.py as the enforcer of the gates; nothing calls it and it cannot run. | enforcement-matrix.yaml, summary_total.overstated (FLOW-01, FLOW-13) | Reword both to say the gates are held by instruction until a hook holds them. |
| 10 | confirmed defect | medium | open | gates.yaml and flow.md describe different gate models (four against six gates, twelve differences); the recorded runs use the one the validator rejects. | conflicting-documents.yaml, gates_yaml_against_flow_md | Keep one gate model, delete or rewrite the other, and re-score the two runs or retire them. |
| 11 | confirmed defect | medium | open | 133 paths are missing after slash commands were filtered. A part are real (.claude/TOOLS-REGISTRY.md, Second Brain/ and Jev Testing/ names, Old/ names, de-slop reference files); a part are false alarms (SOUL.md, IDENTITY.md, USER.md, E:\Obsidian\, state.yaml, session.yaml, route.yaml, the old workspace reset plan's paths). The split was made by reading, not per path. | references-check.yaml, summary and missing; item 6 of this report | Fix the live ones; delete or archive the old plans that hold the rest. |
| 12 | confirmed defect | medium | open | The orchestrator method decision says workers write only inside Building/<task>/ and hooks enforce it, but the code checks only Building/: any task folder passes. The worker file write branch checks only chats/ and records. | decisions.jsonl, DEC-133; guard-lib.ps1 lines 66 to 67 and 110; guard-lib.ps1 lines 83 to 93; enforcement-matrix.yaml, AGENT-01, AGENT-12, AGENT-08 | Phase 2: limit a worker to the folder in its brief. |
| 13 | design concern | medium | open | A stall longer than 60 seconds still fails open; the backstop only reports, it does not undo. | .claude/hooks/guard-pre.ps1 line 10 (a stall past the timeout fails open); plan-guard-timeout-fix.md, known limits | Phase 2: cut hook load (parked idea 48) so stalls stay far below 60 seconds. |
| 14 | design concern | medium | open | The records check blocks a shell command that only mentions a record name next to a write pattern. Seen at least twice in this orchestrator chat on 2026-10-19 (16:45 and 16:46) and once on 2026-10-18. | guard-lib.ps1 lines 35 to 37 (the shell check matches a record name anywhere in a command that has a write pattern); chats/2026-10-19-guard-fix-and-restructure-orchestrator/hook-events.jsonl, records-guard rows; inventory-claude.yaml, guard_false_positive_seen_live | Phase 2: match the written target path, not any word in the command; workaround today is to keep record names out of such commands. |
| 15 | design concern | medium | open | A worker that writes a record gets the records lock message first, because the records check runs before the worker check, so a worker could take the shared lock. | .claude/hooks/guard-pre.ps1 lines 42 to 47 (records check first) | Open decision: run the worker checks before the records check (see open decisions). |
| 16 | design concern | medium | open | The user settings hold an access key in plain text, the default permission mode is auto (which mode the desktop chats really run in is not settled, see finding 21), the dangerous mode prompt is skipped, and no deny rules exist. | hook-registrations.yaml, user other and permissions | Move the key out of the settings file; add deny rules for the paths in finding 1 as a second layer. |
| 17 | missing requirement | medium | open | 24 controls are enforced but have no test (reminders and logging in the context watch, chat start, idle wrap-up and routing hooks). | enforcement-matrix.yaml, enforced_but_untested | Add a test for each when phase 2 builds the harness test folder. |
| 18 | unverified behavior | medium | open | The machine runs low on memory with many processes and each tool call starts several hook processes; the main suspect for the stalls, not proven. | findings-seed.yaml (machine check 2026-10-19 16:10); parked idea 48 | Measure hook start time under load for a week before choosing cuts. |
| 19 | unverified behavior | medium | open | Orca runs synchronously on every event, including every tool call, and can block in principle; whether it ever does is unknown. | hook-registrations.yaml, observations | Read its log or run one session with it off. |
| 20 | unverified behavior | medium | open | The 45 original records script tests were not rerun; the 41 guard cases cover only the guard side, not records.ps1 itself. | validators-check.yaml, records_guard_tests | Open decision: open the archive tests folder and rerun them. |
| 21 | unverified behavior | medium | open | The permission mode is stated two ways. The registration file assumes bypass mode, so the auto mode soft deny on force push is thought inactive; the timeout spike shows the desktop chat in auto mode (from hook payloads), so that soft deny may be active in desktop chats. Not tested. | hook-registrations.yaml line 56; spike-guard-timeouts.yaml line 24 | Read the permission mode from a hook payload in a desktop chat and a command line chat, then correct whichever note is wrong. |
| 22 | improvement opportunity | medium | open | Ten rules held only by instruction could be held by a hook (em dash scan, scope reminder, stale state reminder, off scope handoff block, handoff size checks). | enforcement-matrix.yaml, held_only_by_instruction_but_a_hook_could_hold_it | Phase 2: build the em dash scan first. |
| 23 | confirmed defect | low | open | Skill text contradicts the rules: the caveman ultra level abbreviates, caveman-help names a level that does not exist, diagram-design names two scripts that are not installed, board-of-advisers says no external tools but tells Claude to search the web. | inventory-claude.yaml, skills | Fix or remove each line when the skills are reviewed. |
| 24 | confirmed defect | low | open | tools.yaml holds a full Composio user id on line 63. | inventory-claude.yaml, tools_and_maps | Replace with a placeholder and keep the real value outside the repository. |
| 25 | confirmed defect | low | open | guard-lib.ps1 says the worker check is for orchestrated chats, but the code blocks any call with an agent id in every chat; the role check applies whether routing is on or off. | guard-lib.ps1 line 6 (header says orchestrated chats) against lines 124 to 126 (no orchestrate check) | Correct the header comment, or add the orchestrate check if that was the intent. |
| 26 | confirmed defect | low | open | The routing report hook prints one line instead of the Models used table that routing.yaml asks for. | .claude/hooks/route-report.ps1 line 78 (one system message); routing.yaml line 42; inventory-claude.yaml line 17 | Print the table, or reword routing.yaml to the one line. |
| 27 | confirmed defect | low | open | The github-review command runs plain python while tools.yaml says research tools run in .venv-jobtools. | .claude/commands/github-review.md lines 7 and 14; inventory-claude.yaml lines 59 and 113 | Run the command through the .venv-jobtools Python. |
| 28 | design concern | low | open | Hard-coded values: a sweep date in chat-lib.ps1, the fallback path E:/Workspace, the 150 thousand threshold in two places, the idle wrap-up cost cap and limit. | inventory-claude.yaml, hooks | Move to one settings file in phase 2. |
| 29 | design concern | low | open | The chat start hook moves blank chat folders into archive/ by itself, which is a closed folder by rule. | inventory-claude.yaml, chat-start.ps1 | Allow it by name in the archive access file, or move blank folders elsewhere. |
| 30 | unverified behavior | low | open | Both a project and a user status line are set; the registration file notes the project wins, not checked. | hook-registrations.yaml, status_line | Open one session and see which line shows. |
| 31 | improvement opportunity | low | open | Executors cannot write helper scripts to the scratchpad (outside Building/), so they hand write large YAML files. | guard-lib.ps1 lines 66 to 67 (the executor is limited to Building/) | Allow the scratchpad for executors, or keep as is and accept the cost. |
| 32 | improvement opportunity | low | fixed 2026-10-19 | The parent plan's phase 1 checkboxes were out of date. | plan-workspace-restructure-v2.md, Part 9 phase 1 | Ticked in the phase 1 records step; the report box waits until Rahul has read this report. |
| 33 | improvement opportunity | low | open | 23 rules are held by a hook but the text says nothing about it. | enforcement-matrix.yaml, summary_total.claim_check | Add one line to each rule that names its hook. |
| 34 | improvement opportunity | low | open | Dead or stray files: .claude/launch.json, the statusline notes file, SKILL.ste.md, layout.md, section.template.yaml, script.template.py, Python 3.10 cache, three old plans. | inventory-claude.yaml, root_files, templates, plans_folder | Archive them in the structure phase. |
| 35 | improvement opportunity | low | open | 28 Jev shadow errors "arrived before work_submitted" from tool events before the first prompt; harmless but noisy. | baseline-audit.yaml, jev_shadow_trial_live | Ignore, or ask the Jev owner to skip pre-prompt events. |

Counts. Total 35: 33 open, 2 fixed (findings 6 and 32). By class (all 35): confirmed defect 14 (high 3, medium 6, low 5; 13 open, 1 fixed), missing requirement 4 (high 3, medium 1), design concern 6 (medium 4, low 2), unverified behavior 5 (medium 4, low 1), improvement opportunity 6 (medium 1, low 5; 5 open, 1 fixed). By severity (all 35): high 6, medium 16, low 13. Open only: high 5, medium 16, low 12 (33).

## Earlier observations checked

- gates.yaml and flow.md may describe different gate models. Confirmed: four session gates against six, twelve listed differences. Evidence: conflicting-documents.yaml.
- validate_run.py may validate records without controlling execution. Confirmed: it only reads, nothing calls it, and it cannot run today. Evidence: validators-check.yaml, inventory-claude.yaml.
- The harness may be invoked by hand instead of wired in. Confirmed, and worse: no hook or command calls it, only the week-check command mentions it, and it last ran on 2026-10-08. Evidence: baseline-audit.yaml, harness_folder; validators-check.yaml.
- workspace.yaml may reference a missing .claude/TOOLS-REGISTRY.md. Confirmed, still live on 2026-10-19: workspace.yaml lines 96 to 102 still list .claude/TOOLS-REGISTRY.md with status active, and line 677 lists it in the study skill's reads; the file does not exist. The reference scan missed it because it does not test map entry keys or inline lists (finding 7). Evidence: workspace.yaml lines 96 to 102 and 677; baseline-audit.yaml, registry_staleness_live; references-check.yaml.
- Some hook registrations may protect only some tools or action types. Confirmed: before 2026-10-19 both blocking hooks skipped Read, Grep, Glob, web and browser tools. The blocking hook now matches every tool, but its checks still cover only records, agent roles, workers and launches, so reads and web tools remain unguarded. Evidence: hook-registrations.yaml, observations; enforcement-matrix.yaml, enforcers.
- Some safety rules may exist only in documentation. Confirmed: 187 of 243 rules, including drafts only, no financial actions and no em dashes. Not examples: the git rule (hook blocks for workers) and the archive, repos and Obsidian read bans (hook logs). Evidence: enforcement-matrix.yaml, summary_total.

## Open decisions for Rahul

From the validation work:
1. Install jsonschema into .venv-jobtools (a download, Rahul's yes needed). Recommendation: yes, when phase 2 revises validate_run.py; the parent plan (Part 9) keeps a revised validate_run.py, so the validator stays. Not before then.
2. Open archive/Building Archive/parallel-wrap-up/tests/ to rerun the 45 records script tests. Recommendation: yes, read and run only; they are the only test of records.ps1 itself.
3. Run the worker checks before the records check for calls with an agent id (changes the order in the approved guard plan). Recommendation: yes; a worker then gets the worker message, not the shared lock hint.

From the parent plan, Part 10 (the plan follows each recommendation until Rahul says otherwise):
4. The responsibility list is the approved Design Metadata list plus records under continuity. Recommendation: yes.
5. The harness entry point is hooks, not a task runner Claude calls. Recommendation: yes; this report shows nothing calls the task runner today.
6. Posts keep drafts/ and shipped/ plus a publishing record, not one folder per status. Recommendation: yes.
7. No records/ folder. Recommendation: yes.
8. brain/ keeps its existing subfolders. Recommendation: yes.

## Input for the next phase

Phase 2 (harness and guardrails, Part 9 of the parent plan) should take:
- Hooks are a working enforcement layer for the main session and for subagents (spike-results.yaml). Build on them; permission rules do not exist. Settle the permission mode first (finding 21).
- First build step: record plan approval on disk (finding 3); every approval-based guard depends on it.
- Take the parked read guard idea (it covers archive/ and repos/ with Rahul's yes) as phase 2 input and extend it with the CLAUDE.md read rules (finding 1): block E:/Obsidian/ always, allow only SOUL.md, IDENTITY.md and USER.md in E:/.claude/, and allow archive/ and repos/ only with Rahul's yes as archive/archive.yaml says.
- Make the chat save hook check the save result before it marks a chat closed (finding 5).
- Rank the 187 instruction-only rules by harm, and take the ten named hook-holdable rules first (findings 2 and 22).
- Cut hook load and watch stall time before adding more hooks; keep every blocking hook well under the 60 second timeout (findings 13 and 18).
- Make the records check match the written target, not any mention (finding 14), and settle the check order for workers (finding 15).
- Limit a worker to the folder in its brief (finding 12).
- Choose one gate model and one entry point, then delete or rewrite the other documents (findings 8 to 10, decisions 1 and 5 above).
- Make the phase 4 registry check test map entry keys and inline lists (finding 7).
- Write tests for the 24 untested controls as each is rebuilt (finding 17), and rerun the records script tests if Rahul agrees (decision 2).
- Fix the documents that contradict CLAUDE.md before they are used as input (findings 4, 23 and 27).
