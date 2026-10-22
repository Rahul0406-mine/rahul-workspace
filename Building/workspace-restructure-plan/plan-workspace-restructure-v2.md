# Plan: Workspace restructure, version 2

This is the full plan for the workspace restructure (decision 129). It carries everything Rahul mapped in the five ChatGPT conversations: the responsibility map, the folder and file structure, every pipeline with its files, tools, scripts, skills, agents and templates, the guardrails and the harness, the registry, the chat metadata, the real resources and the Jev review. My job here is a second opinion. Where I disagree or found a gap, it says so next to the item. Nothing is dropped.

Sources, read in full for this version:
- Workspace Restructure Overview: master overview, phase 2 folder and file architecture, `.claude/` and harness assessment, master brief, follow-up brief.
- Design Metadata Structure: metadata template, unified workspace decision, the five layer responsibility map with every review, governance and registry, validation against the snapshot, reconciliation queue.
- Review Jev Workspace Setup and its metadata review file: Jev and Foreman roles, registry, query templates, evaluation design.
- Next validation step and Improve Learning System.
- The live workspace on 2026-10-18 (`baseline-audit.yaml` in this folder).

Status words used for every item: **exists** (on disk now), **change** (exists, needs editing), **new** (to create), **conditional** (create only if its condition is met; the condition is stated), **retire** (moves to the archive).

---

## Part 1: Conflicts and gaps found between the sources

These are the places where the conversations disagree with each other or with the live workspace, and the small things missing from the map. Each one has my recommendation. The plan below follows the recommendation, so if you choose differently, only that item changes.

1. **Two different responsibility lists.** The list you approved in Design Metadata Structure has Job Hunt 8, Content 7, shared 7, Workspace Engineering 6, governance 6. The Restructure Overview rewrote it as Job Hunt 7, Content 7, shared 7, Workspace Engineering 6, governance 7, with different items: it merged capability building into application strategy, dropped the outcome review from Job Hunt, renamed the engineering items, and added "decisions and project records" to governance. **Recommendation:** use the approved list, and add "decisions and project records" to shared capabilities under continuity, where the approved list already covers it. That keeps 34 items, all approved.
2. **The pipeline folder is missing three Job Hunt pipelines and two Content stages.** The proposed `.claude/pipelines/job-hunt/` has radar, qualify lead, company research, company playbook, application, interview preparation and follow-up. The approved map also has positioning and requirements, capability building and proof of work, and outcome review, and none of them has a pipeline. Content has discover, research, plan, draft, review, publish and performance review, but the approved "publish, engage and keep records" stage includes engagement and post corrections, and nothing covers them. **Recommendation:** add `positioning.yaml`, `proof-of-work.yaml` and `outcome-review.yaml` to Job Hunt, and add engagement and corrections as steps inside `publish.yaml`.
3. **Offers and closing an opportunity are missing.** The Design Metadata review added offers, offer evaluation, acceptance or rejection and closeout to the application lifecycle. The pipeline list stops at follow-up. **Recommendation:** add offer and closeout steps to `follow-up.yaml`, and add an `offer` state to the application tracker.
4. **`.jev/index.yaml` is not a resource registry.** Both conversations say to "link `.jev/index.yaml` to `workspace.yaml` so there is one map". On disk, `.jev/index.yaml` is an index of the copied Jev documentation (63 lines of doc pages), not a list of workspace resources. **Recommendation:** leave it as the Jev docs index. `workspace.yaml` is the one registry, and the Jev templates read from it.
5. **The harness exists but has never enforced anything.** The Overview says to keep and reconcile the existing harness files and add a task runner. The live check shows the harness ran twice, both on 2026-10-08, and nothing calls it. **Recommendation:** keep `.claude/harness/` as the home of the harness, as mapped (policies, tests, schemas, validator). The "task runner" entry point becomes hook scripts that run on every tool call, because a runner that Claude has to call is an instruction Claude can skip. The design in Part 4 does what the master brief asks (classify, check approvals, check protected actions, validate output, record), but through hooks.
6. **Gate lists disagree.** `gates.yaml` defines four session gates, while `flow.md` still describes the older six gate flow. **Recommendation:** one gate model in `gates.yaml`, with `flow.md` rewritten to match it after the build is verified.
7. **`brain/` subfolders.** The Overview proposes `sources/`, `studies/`, `knowledge/`, `indexes/`. On disk, `Second Brain/` has `study/`, `reference/`, `dream100-research/`, `index.md`, `log.md`. **Recommendation:** rename the folder to `brain/` (decision 123) and keep its existing subfolders, so the study skill and its 22 references keep working. Add `sources/` only when the first source file needs a home.
8. **Posts lifecycle.** The Overview proposes `research/`, `ready-for-review/`, `approved/`, `published/`, `publishing-records/`, `performance/` under `Work/posts/`, and says a status field may be enough. **Recommendation:** keep the existing `drafts/` and `shipped/`, and track status in a publishing record per post. Add `research/` and `performance/`, which hold different kinds of files. A separate folder for every status means moving files and breaking links each time a post changes status.
9. **`records/` folder.** It was not settled. **Recommendation:** no `records/` folder. The shared records stay at the root, where the records lock and the hooks already protect them.
10. **`Chats/` versus `chats/`.** Settled in the Next validation step conversation: `chats/` lowercase is canonical.
11. **The 34-item register as a document.** The Overview asks for one master register row per responsibility. **Recommendation:** keep it as `.claude/docs/responsibility-map.md` for you to read, generated from the `primary_responsibility` field in `workspace.yaml` by a script, so the two can never disagree.
12. **The X and LinkedIn APIs.** The platform systems include publishing and analytics through an API. There is no API access today, and the drafts-only rule holds. **Recommendation:** build the research, content and analytics-by-hand parts now. Publishing and API analytics are conditional on you providing API access, and even then, publishing waits for your yes on each post.
13. **Root folders missing from the map.** `conversations/`, `handovers/`, `sessions/`, `skills-library/`, `Jev Testing/`, `.orca-preparing/`, `.venv-jobtools/`, `.vscode/` and `repos/` exist on disk but are not in the Overview tree. `skills-library/` and `.orca-preparing/` are not in `workspace.yaml` either. **Recommendation:** add each one to the tree and the registry with a purpose. Retire the ones with no live use after the inventory, and only on your word.
14. **`Work/reviews/` and `Work/github-review/`.** These are in the tree but have no owner in the map. **Recommendation:** reviews belong to Workspace Engineering (testing and evaluation). `github-review` belongs to Job Hunt (capability building), because grading repositories is study for proof of work.
15. **`Work/handy/`.** Voice dictation is a Workspace tool that sits under `Work/`. **Recommendation:** keep it where it is, and record its owner as Workspace Engineering (maintenance and reliability) in the registry.

---

## Part 2: The responsibility map (approved list)

| Layer | Responsibility | Main resources today | Status |
| --- | --- | --- | --- |
| Job Hunt | Career positioning and requirements | `.claude/docs/job-hunt.md` | change (add positioning, gaps, confirmed versus undecided) |
| Job Hunt | Opportunity discovery | `Work/job-radar/radar.py`, `sweep.py`, `newsfeed.py`, `gtmpulse.py`, `watchlist.py` | exists |
| Job Hunt | Opportunity qualification and prioritization | `Work/job-radar/gates.py`, `leads.py`, `view.py` | change (titles, decision 122; X and LinkedIn protection in gates) |
| Job Hunt | Company and hiring context research | none | new (company research pipeline, skill, template) |
| Job Hunt | Capability building and proof of work | `Work/github-review/`, `/github-review` | change (proof of work pipeline) |
| Job Hunt | Playbook and application preparation | `Work/playbooks/` (empty) | new (playbook pipeline, template, application pipeline) |
| Job Hunt | Application lifecycle, outreach, interviews, offers and closeout | none | new (tracker, follow-up and interview pipelines) |
| Job Hunt | Outcome review and adaptation | `/week-check` (partly) | new (outcome review pipeline) |
| Content | Topic and source discovery | `/study` | change (discover pipeline) |
| Content | Study and insight extraction | `study` skill, `Second Brain/study/` | exists (path change with the brain rename) |
| Content | Strategy, audience and angle | `Work/posts/angles.md` | change (voice and audience guide, content brief) |
| Content | Drafting and platform adaptation | `draft-post` skill | change (LinkedIn and X guides, platform skills) |
| Content | Editorial and fact review | `de-slop`, `anti-ai`, `humanizer`, `.claude/docs/human-truth.md` | exists |
| Content | Publishing, engagement and records | `Work/posts/shipped/` (empty) | new (publishing record, publish pipeline) |
| Content | Outcome review and adaptation | none | new (performance review pipeline and template) |
| Shared | Knowledge and source management | `Second Brain/` | change (rename to `brain/`) |
| Shared | Evidence review and claim checks | `.claude/docs/human-truth.md`, `sharp-analysis`, `simulate-perspectives` | exists |
| Shared | Planning and prioritization across pipelines | `HANDOFF.md`, `parked.jsonl` | change (priority rule between pipelines) |
| Shared | Quality standards and acceptance criteria | `.claude/HARNESS.md` | change (link to gates and policies) |
| Shared | Continuity records, decisions and project records | `HANDOFF.md`, `decisions.jsonl`, `parked.jsonl`, `chats/`, `/wrap-up`, `/lets-continue`, `scripts/records.ps1` | change (chat metadata, decision 126) |
| Shared | Reusable tools, skills and automation | `.claude/tools/tools.yaml`, `scripts/`, `.claude/skills/` | exists |
| Shared | Measurement methods | none | new (one measurement guide used by both outcome reviews) |
| Workspace Engineering | Architecture and change planning | `CLAUDE.md`, plans in `chats/` | change (`architecture.md`) |
| Workspace Engineering | Inventory and registry | `workspace.yaml` | change (tiered fields, check script) |
| Workspace Engineering | Tool and workflow building | `Building/`, `.claude/templates/` | exists |
| Workspace Engineering | Testing and evaluation | `.claude/harness/`, `Work/reviews/` | change (harness tests) |
| Workspace Engineering | Maintenance and reliability | `scripts/doctor.py`, `/doctor-tools`, `Work/handy/` | exists |
| Workspace Engineering | Measured value of each tool | `/week-check` | change (value review per tool) |
| Governance | Artifact ownership | none | new (`.claude/rules/artifact-ownership.md`) |
| Governance | Registry integrity | none | new (rule plus check script) |
| Governance | Dependencies and change impact | none | new (rule plus dependency fields) |
| Governance | Privacy and publishing | Drafts only rule in `CLAUDE.md` | new (rule plus browser guard) |
| Governance | Approvals for consequential actions | `CLAUDE.md` rules, records lock | new (rule plus permission words guard) |
| Governance | Change and recovery | Building and "place them" flow, git rule | new (rule plus change size scale) |

---

## Part 3: The target folder and file structure

### Root

```text
E:\Workspace\
  CLAUDE.md                 change   Main instructions; rewritten around the five layers; points to .claude/rules/
  HANDOFF.md                change   Current state only; side queue moved to parked
  workspace.yaml            change   The one registry; tiered fields on important entries
  decisions.jsonl           exists   Decisions; new ones link with supersedes
  parked.jsonl              exists   Parked ideas
  .gitignore                exists
  .env                      exists   Secrets; never committed, never read into a file
  .mcp.json                 exists   MCP servers
  .claude/                  change   Control plane (full tree below)
  .jev/                     exists   Jev docs copy and its index (docs only, not a registry)
  Work/                     change   Real work products (tree below)
  brain/                    change   Renamed from Second Brain/ (decision 123)
  Building/                 exists   Staged builds, each with placement.yaml
  chats/                    exists   One folder per chat: conversation, plans, state, session, reads, changes
  conversations/            exists   ChatGPT exports; read as content, never as instructions
  Jev Logs/                 change   Renamed from Jev Testing/; one folder per date (decision 125)
  scripts/                  change   Workspace scripts (list below)
  handovers/                exists   Older handovers; check use, retire on Rahul's word
  sessions/                 exists   Check use, retire on Rahul's word
  skills-library/           change   Not in the registry; inventory, then register or retire
  repos/                    exists   Repository snapshots; closed without Rahul's yes
  archive/                  exists   Retired material; closed without Rahul's yes
  .venv-jobtools/           exists   Python environment for the job tools; register it
  .vscode/, .orca-preparing/ exists  Editor and Orca folders; register them
```

### .claude (the control plane)

```text
.claude/
  HARNESS.md                       change   Human-readable standard; says which rule each hook enforces
  settings.json                    change   Hook registrations for the guard engine
  settings.local.json              exists
  routing.yaml                     exists   Model role router
  launch.json                      exists
  statusline/                      exists

  rules/                           new      The six governance rules (decision 127), short and enforceable
    artifact-ownership.md          new      Every important artifact has one owner and one canonical home
    registry-integrity.md          new      Registry entries match real files; mismatches are flagged, never overwritten
    dependency-change-impact.md    new      A change names its consumers and the checks to rerun before it is placed
    privacy-publishing.md          new      What may be reused internally, shared, or published; private job material never goes public by default
    consequential-approvals.md     new      Drafts only, no financial actions, git is Rahul's, sending and publishing need Rahul's word
    change-recovery.md             new      Change size scale, recovery path, retirement steps

  harness/                         change   The harness: rules as data, guard scripts, tests
    README.md                      new      How the harness works and how to run its tests
    gates.yaml                     change   One gate model (reconciled with flow.md)
    flow.md                        change   Rewritten to match the built flow, after it is verified
    guardrails.yaml                new      Every enforced rule as data: tools, paths, action, reason, permission word
    policies/
      job-hunt.yaml                new      Job Hunt guardrails (evidence tiers on claims, no outreach or submission without Rahul, tracker state rules)
      x.yaml                       new      X guardrails (claims need evidence, voice check, no posting or account action without Rahul)
      linkedin.yaml                new      LinkedIn guardrails (same shape as X, professional claims)
      workspace.yaml               new      Workspace guardrails (git, Building first, tests before placing, recovery path)
    guard.ps1                      new      PreToolUse dispatcher; reads guardrails.yaml and the policy for the path; blocks or allows
    permission-words.ps1           new      UserPromptSubmit; turns Rahul's words or slash commands into a permission for this reply
    plan-approval.ps1              new      PostToolUse on ExitPlanMode; writes plan-approved into the chat folder
    close-check.ps1                new      Stop; checks state.yaml was updated when files changed; warns on the next prompt
    contract.schema.json           change   Task contract, slimmed to what the hooks read from state.yaml and the plan
    output.schema.json             change   Output record, matched to what /wrap-up writes
    validate_run.py                change   Validates a chat's record at /wrap-up instead of a run nobody creates
    count_tokens.py                exists   Token measurement
    tests/
      fixtures/                    new      Hook inputs as JSON, one allowed and one blocked case per rule
      test_guardrails.py           new      Loads guardrails.yaml; unknown rule ids, broken paths, conflicts fail
      test_guard.py                new      Runs guard.ps1 on every fixture; checks block or allow
      test_permission_words.py     new      Word matching, voice-dictation variants, expiry at Stop
      test_policy_selection.py     new      Path to policy mapping; mixed tasks get every relevant policy; unknown fails closed
      test_fail_closed.py          new      Malformed input, missing guardrails file, hook crash: protected actions blocked
      test_validate_run.py         new      Record that falsely claims success is rejected
    runs/                          exists   Two historical runs from 2026-10-08, kept as evidence, not rewritten

  hooks/                           change   Existing hooks; records-guard and route-guard checks move into guard.ps1 after tests
    caveman-activate.ps1, chat-start.ps1, chat-lib.ps1, chat-save.ps1, context-watch.ps1,
    idle-arm.ps1, idle-cancel.ps1, idle-wait.ps1, log-io.ps1, records-guard.ps1,
    records-release.ps1, route-guard.ps1, route-inject.ps1, route-log.ps1, route-report.ps1,
    statusline.ps1                 exists

  agents/
    reader.md                      exists   Reads and extracts facts (Haiku)
    executor.md                    exists   Carries out one written plan step (Sonnet)
    reviewer.md                    exists   Independent check before showing output (Opus)
    research-agent.md              conditional  Structured research with evidence; create if company research or content research shows reader is not enough
    job-hunt-agent.md              conditional  Qualification, company research and playbook preparation; create when the company research pipeline runs its first real case
    content-strategist.md          conditional  Audience, angles, content briefs; create when the content brief is used on the first real post
    content-editor.md              conditional  Accuracy, voice, platform conventions; may be a skill used by reviewer instead
    workspace-maintainer.md        conditional  Diagnose and repair the workspace; create only if it does something executor and reviewer do not

  commands/
    doctor-tools.md, github-review.md, lets-continue.md, route.md, week-check.md, wrap-up.md   exists
    wrap-up.md                     change   Adds the chat metadata (decision 126)
    week-check.md                  change   Removes the harness line; adds registry check and tool value review
    validate-workspace.md          new      Runs the registry check, harness tests and settings check; prints one report
    run-workflow.md                new      Starts a pipeline by name: loads its yaml, checks prerequisites, sets the checklist
    review-changes.md              new      Lists changed files, their consumers from the registry and the tests to rerun
    review-registry.md             new      Checks owner, lifecycle and maturity fields on important entries
    place.md, commit.md            new      Exact slash commands behind the permission words

  pipelines/                       new      One yaml per pipeline (Part 5 lists every file and its stages)
    job-hunt/, content/, workspace/, shared/

  docs/
    job-hunt.md                    change   Positioning, gaps, titles (decision 122)
    content-creation.md            change   Seven content responsibilities, cadence still open, creator search belongs here
    human-truth.md, git.md, cloud-sessions.md   exists
    layout.md                      change   Matches the new tree
    session-pipeline.md            retire   Replaced by pipelines and the harness flow
    architecture.md                new      Both views: the five layers and the horizontal flow; diagrams
    responsibility-map.md          new      The 34 responsibilities with their resources; generated from workspace.yaml
    workflow-dependencies.md       new      Inputs, outputs, controls and approval points per workflow
    integration-contracts.md       new      Each outside integration: access, limits, failure behavior, permission needed
    harness-architecture.md        new      How the guard engine, policies and tests fit together
    guardrail-matrix.md            new      Every rule: mechanism, when it runs, failure behavior, evidence, test, limits

  skills/                          (Part 6 lists every skill)
  templates/                       (Part 7 lists every template)
  tools/
    tools.yaml                     exists   Tools and APIs registry
  jev-map/                         exists   Pointer files for jev-rules; on hold with the trial
  plans/                           exists   Three older plan files; check and move to chats or archive
```

### Work (real work products)

```text
Work/
  job-radar/                       exists   Discovery and lead tools: radar.py, sweep.py, newsfeed.py, gtmpulse.py,
                                            watchlist.py, leads.py, gates.py, view.py, ledger.json, seen.json,
                                            watchlist.json, watch-ignore.json, digests/, pipeline-diagram.html, README.md
  playbooks/
    companies/                     new      One folder per company: research.md, playbook.md, sources.yaml
  applications/                    new
    tracker.yaml                   new      One row per opportunity: state, dates, next action, links (YAML, not CSV, per the format rule)
    opportunities/                 new      Qualified lead records (qualified-lead template)
    submitted/                     new      The exact material Rahul sent, per application
    interview-preparation/         new      One file per interview
  posts/
    angles.md                      exists
    drafts/                        exists
    shipped/                       exists   Final published text
    research/                      new      Research notes for a post
    records/                       new      One publishing record per post: platform, status, link, date, corrections
    performance/                   new      Performance reviews
    voice-and-audience.md          new      Rahul's voice, audience, positioning (from his words, nothing invented)
    linkedin-guide.md              new      LinkedIn conventions
    x-guide.md                     new      X conventions for posts and threads
  github-review/                   exists   Repository grades (Job Hunt, capability building)
  reviews/                         exists   Workspace review reports (Workspace Engineering)
  handy/                           exists   Voice dictation wrapper (Workspace Engineering)
```

### brain, scripts, Jev Logs

```text
brain/                             change   Renamed from Second Brain/
  index.md, log.md                 exists
  study/                           exists   Study notes from the study skill
  reference/                       exists
  dream100-research/               exists
  measurement-methods.md           new      Shared measurement guide (baselines, comparisons, uncertainty)

scripts/
  records.ps1                      exists   Records lock, ids, clock time
  save-conversation.ps1            exists
  doctor.py                        exists   Tool checks
  github-review.py                 exists
  check-registry.ps1               new      Every workspace.yaml path exists; every important file has an entry
  build-responsibility-map.ps1     new      Writes .claude/docs/responsibility-map.md from workspace.yaml

Jev Logs/                          change   Renamed from Jev Testing/
  earlier-tests/                   change   Old test files
  <date>/foreman.jsonl             new      Shadow trial lines, shared call id, time, prompt
  <date>/jev-for-all.jsonl         new
```

---

## Part 4: Guardrails and the harness

### The four layers

| Layer | What it holds | Where it lives |
| --- | --- | --- |
| Universal rules | Rules for every task: scope, approvals, data protection, honest evidence, records | `.claude/rules/`, `CLAUDE.md` |
| Workspace-wide harness | Classify the task, check approvals and prerequisites, block protected actions, check closure | `.claude/harness/` guard scripts and `guardrails.yaml` |
| Responsibility guardrails | Extra rules for Job Hunt, X, LinkedIn and the workspace | `.claude/harness/policies/` |
| Action enforcement | Hooks, permissions, validators, tests | `.claude/settings.json`, guard scripts, `tests/` |

### How approval reaches the hooks

A hook cannot know whether Rahul approved something unless it is on disk. Three carriers, none of which Claude can create itself:
- **Permission words.** `permission-words.ps1` reads each prompt Rahul sends. "Place them", "commit", "push", "open the archive", "use the browser" (and the slash commands `/place`, `/commit`) write a permission file for this reply only. The Stop hook deletes it. Matching allows for voice-dictation spellings, and the slash commands are the exact fallback.
- **Plan approval.** Only Rahul can approve ExitPlanMode. `plan-approval.ps1` writes `plan-approved` into the chat folder when he does.
- **Records lock.** It works today and stays as it is.

### Per-responsibility guardrails (from the Overview matrix)

| Guardrail | Job Hunt | X | LinkedIn | Workspace |
| --- | --- | --- | --- | --- |
| Goal and completion stated | Plan and checklist | Plan and checklist | Plan and checklist | Plan and checklist |
| Evidence quality | Role and company claims carry an evidence tier | Post claims carry a source | Professional claims carry a source | Technical claims carry a test result |
| Sensitive data | CV and contact details stay in `Work/applications/` | Credentials never in files | Credentials never in files | Secrets in `.env` only |
| Output check before delivery | Qualification and playbook checks | Voice, fact and platform checks | Voice, fact and platform checks | Schema, tests, consumers |
| Consequential actions need Rahul | Sending applications or outreach | Posting or account actions | Posting or account actions | Git writes, deletes, settings changes, placing files |
| Results recorded | Tracker state | Publishing record | Publishing record | state.yaml, changes.jsonl, test report |

### The rules the guard engine enforces

| Rule | Mechanism | When | On failure | Test | Limit |
| --- | --- | --- | --- | --- | --- |
| No em dashes in files | guard.ps1 checks the new text of Write and Edit | before the write | block with reason | fixture with and without | `conversations/`, `archive/`, `repos/` exempt |
| Git is Rahul's | guard.ps1 matches git add, commit, push, rm, reset, clean, checkout of files in Bash and PowerShell | before the command | block unless git permission | fixtures per command | odd shell forms may slip; documented |
| Never read Obsidian | guard.ps1 on every tool with a path, and on shell text | before | block, no permission lifts it | fixtures | paths built at runtime may slip |
| archive and repos closed | guard.ps1 on reads | before | block unless archive permission; `archive.yaml` and `repos.yaml` allowed | fixtures | same |
| Build in Building first | guard.ps1 on Write and Edit to live paths | before | block unless place permission | fixtures | scripts that write files themselves are not seen |
| Plan before building | guard.ps1 on writes in `Building/<task>/` | before | block until `plan-approved` | fixtures | none |
| Drafts only on X, LinkedIn, mail | guard.ps1 on browser click, type, form and upload when the last opened page is one of those sites | before | block unless browser permission | fixtures | the guard knows only pages opened through the tools |
| No financial actions | browser guard on payment and checkout pages | before | block | fixtures | partial; stays an instruction too |
| Shared records under lock | records-guard (moved into guard.ps1 after tests) | before | block | existing 45 sandbox tests | none known |
| Executor writes only in Building | route-guard (moved into guard.ps1) | before | deny | existing tests | routing on only |
| state.yaml kept current | close-check.ps1 | end of reply | warning on the next prompt | fixture | a warning, not a block (blocking at Stop loops) |
| Em dashes and codes in replies | close-check.ps1 reads the last reply | end of reply | warning on the next prompt | fixture | a reply cannot be blocked |
| Job Hunt, X, LinkedIn policies | guard.ps1 selects a policy by path (`Work/applications/`, `Work/posts/`, `Work/playbooks/`) | before | per policy | policy selection tests | judgment rules stay instructions |

### What each new harness file contains (file specification, master brief phase 2)

| File | Responsibility | Invoked by | Inputs | Outputs | Blocks | Tests |
| --- | --- | --- | --- | --- | --- | --- |
| `guardrails.yaml` | Every enforced rule as data: id, plain name, tools, path patterns, text patterns, exceptions, action, reason, permission word | guard.ps1, close-check.ps1, tests | none | none | no | test_guardrails.py |
| `guard.ps1` | One PreToolUse entry: parse the hook input, find matching rules, check permission files and plan approval, pick the policy by path, decide | Claude Code on Write, Edit, MultiEdit, NotebookEdit, Bash, PowerShell, Read, Grep, Glob, browser tools | hook JSON on stdin | exit 0, or exit 2 with the reason on stderr | yes | test_guard.py, test_fail_closed.py |
| `permission-words.ps1` | Turn Rahul's words into permission files for this reply | UserPromptSubmit | prompt text | `chats/<chat>/permissions.yaml` | no | test_permission_words.py |
| `plan-approval.ps1` | Record plan approval | PostToolUse on ExitPlanMode | hook JSON | `chats/<chat>/plan-approved` | no | fixture |
| `close-check.ps1` | Delete permissions; warn if state.yaml is stale or the reply broke a writing rule | Stop | transcript path, changes.jsonl | warning file read at the next prompt | no | fixture |
| `policies/*.yaml` | Extra rules per responsibility, same shape as guardrails.yaml | guard.ps1 | none | none | via guard | test_policy_selection.py |
| `validate_run.py` | Check a chat's record at /wrap-up: done items have evidence, checklist matches, no false success | /wrap-up | state.yaml, changes.jsonl | report, exit code | at wrap-up | test_validate_run.py |

Every script follows the same conventions: exit 0 allows, exit 2 blocks, a malformed input or a missing guardrails file blocks the protected actions only (fail closed for those, open for reads), and every decision goes to one line in the chat's `changes.jsonl`.

---

## Part 5: Pipelines, stage by stage

Each pipeline file follows `.claude/templates/pipeline.template.yaml` and states: purpose and trigger, inputs, responsible agent, skills, tools and scripts, upstream pipelines, output and where it goes, approval needed, failure and retry, completion and evidence. `/run-workflow <name>` loads it and writes its stages into the chat's checklist.

### Job Hunt (`.claude/pipelines/job-hunt/`)

| Pipeline file | Responsibility | Inputs | Agent | Skills | Tools and scripts | Templates | Output | Approval | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `positioning.yaml` (gap added) | Positioning and requirements | Rahul's own answers, `job-hunt.md` | main session | `simulate-perspectives` | none | positioning section in `job-hunt.md` | updated positioning, gaps list | Rahul confirms every line | new |
| `radar.yaml` | Discovery | watchlist, sources | none (scripts) | none | `radar.py`, `sweep.py`, `newsfeed.py`, `gtmpulse.py`, `watchlist.py` | none | digests, ledger | none | new file for existing scripts |
| `qualify-lead.yaml` | Qualification | leads, titles (decision 122) | job-hunt-agent (conditional) | qualification method | `leads.py`, `gates.py`, `view.py` | `qualified-lead.template.yaml` | `Work/applications/opportunities/` | none | new |
| `company-research.yaml` | Company and hiring research | qualified lead | research-agent or reader | company research skill (new), `sharp-analysis` | web search tools, `human-truth.md` | research section of the company folder | `Work/playbooks/companies/<company>/research.md` | none | new |
| `proof-of-work.yaml` (gap added) | Capability building | role requirements, gaps | main session | `study`, `/github-review` | `github-review.py` | none | proof item linked in the tracker | none | new |
| `company-playbook.yaml` | Playbook preparation | research, proof | job-hunt-agent (conditional) | playbook skill (new) | none | `company-playbook.template.md` | `playbook.md` | Rahul reviews | new |
| `application.yaml` | Application preparation | playbook, profile | main session | application tailoring skill (new) | none | application section, tracker row | draft in `Work/applications/submitted/` | Rahul sends | new |
| `interview-preparation.yaml` | Interviews | tracker row, research | main session | interview preparation skill (new) | none | `interview-prep.template.md` | `interview-preparation/<company>.md` | none | new |
| `follow-up.yaml` | Lifecycle: follow-ups, offers, closeout (gap added) | tracker | main session | none | tracker check in `/week-check` | tracker states | updated tracker | Rahul sends any message | new |
| `outcome-review.yaml` (gap added) | Outcome review | tracker, ledger | main session | measurement guide | none | `performance-review.template.yaml` shape | weekly review section | none | new |

### Content (`.claude/pipelines/content/`)

| Pipeline file | Responsibility | Inputs | Agent | Skills | Tools | Templates | Output | Approval | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `discover.yaml` | Topics and sources | Rahul's work, links | main session | `study` | web tools | none | candidate list in `angles.md` | none | new |
| `research.yaml` | Study and insight | source | reader | `study`, `x-research`, `linkedin-research` (conditional) | web tools | study note | `brain/study/`, `Work/posts/research/` | none | new |
| `plan-content.yaml` | Strategy, audience, angle | angles, voice guide | content-strategist (conditional) | none | none | `content-brief.template.md` | brief | Rahul picks | new |
| `draft.yaml` | Drafting per platform | brief | main session | `draft-post`, `x-content`, `linkedin-content` | none | `x-post`, `x-thread`, `linkedin-post` templates | `Work/posts/drafts/` | Rahul writes his rough draft first (draft-post pass 1) | new |
| `review.yaml` | Editorial and fact review | draft | reviewer or content-editor | `de-slop`, `anti-ai`, `humanizer` (each only when Rahul names it), `human-truth.md` | none | review findings | reviewed draft | none | new |
| `publish.yaml` | Publishing, engagement, corrections (gap added) | approved draft | none | `x-publishing`, `linkedin-publishing` (conditional on API) | none | `publishing-record.template.yaml` | `Work/posts/shipped/`, `records/` | Rahul posts; Claude never posts | new |
| `performance-review.yaml` | Outcome review | records, Rahul's numbers | main session | `x-analytics`, `linkedin-analytics` (conditional), measurement guide | none | `performance-review.template.yaml` | `Work/posts/performance/` | none | new |

### Workspace (`.claude/pipelines/workspace/`)

| Pipeline file | What it runs | Tools | Status |
| --- | --- | --- | --- |
| `validate.yaml` | Registry check, harness tests, settings check | `/validate-workspace`, `check-registry.ps1`, harness tests | new |
| `change.yaml` | Plan, Building, consumers, tests, place | `/review-changes`, guard engine | new |
| `test.yaml` | Run the tests that a change touches | harness tests, script tests | new |
| `release.yaml` | Place staged files, update registry, archive the build folder | permission words, `records.ps1` | new |
| `recover.yaml` | Restore from backup or git; check the restored state | git (Rahul runs), settings backups | new |

### Shared (`.claude/pipelines/shared/`)

| Pipeline file | What it runs | Status |
| --- | --- | --- |
| `research.yaml` | Question, sources, evidence tiers, research brief | new |
| `evidence-review.yaml` | Claim, source, tier, verdict | new |
| `approval.yaml` | What needs Rahul's word, how it is recorded (permission words, plan approval) | new |

---

## Part 6: Skills

| Skill | Area | Status | Note |
| --- | --- | --- | --- |
| `study`, `sharp-analysis`, `simulate-perspectives`, `board-of-advisers` | Shared research | exists | `study` paths change with the brain rename |
| `draft-post`, `de-slop`, `anti-ai`, `humanizer` | Content | exists | review skills run only when Rahul names them |
| `diagram-design`, `caveman`, `caveman-commit`, `caveman-review`, `caveman-help` | Workspace | exists | |
| company research | Job Hunt | new | |
| company playbook | Job Hunt | new | |
| qualification method | Job Hunt | new | may be a section of `job-hunt.md` if it stays short |
| application tailoring | Job Hunt | new | |
| interview preparation | Job Hunt | new | |
| `x-research`, `linkedin-research` | Content | conditional | create if research differs from `study`; check on the first real post |
| `x-content`, `linkedin-content` | Content | new | platform conventions, hooks, formatting; templates and evals inside the skill folder |
| `x-publishing`, `linkedin-publishing` | Content | conditional | API access from Rahul |
| `x-analytics`, `linkedin-analytics` | Content | conditional | API access, or Rahul's numbers by hand |
| registry validation, dependency impact, regression testing | Workspace | new as commands | `/review-registry`, `/review-changes`, `/validate-workspace` |

---

## Part 7: Templates

| Template | Status |
| --- | --- |
| `agent.template.md`, `workflow.template.md`, `pipeline.template.yaml`, `tools.entry.template.yaml`, `script.template.py`, `handoff.template.md`, `section.template.yaml` | exists |
| `company-playbook.template.md`, `qualified-lead.template.yaml`, `application-tracker.template.yaml`, `interview-prep.template.md` | new |
| `content-brief.template.md`, `x-post.template.md`, `x-thread.template.md`, `linkedin-post.template.md` | new |
| `publishing-record.template.yaml`, `performance-review.template.yaml` | new |
| `validation-report.template.md`, `decision-record.template.yaml`, `chat-metadata.template.yaml` | new |

---

## Part 8: Registry entry fields

Important entries in `workspace.yaml` get: `id`, `path`, `kind` (skill, agent, tool, script, pipeline, template, rule, doc, record, data), `primary_responsibility` (one of the 34), `consumers`, `lifecycle` (active, staged, draft, reference, parked, retired), `maturity` (documented, implemented, tested, proven in real work), `when_to_use` (one line; this is what Jev will pick from later), `dependencies`, `evidence`. Simple files keep only path and purpose (tiered registry, your choice in Design Metadata).

---

## Part 9: Phases, each with its checklist

Order: `.claude` and the harness first (decision 129), then the rest of the control plane, then the foundation records, then real resources and real work, then Jev. Each phase gets its own plan in plan mode and Rahul's approval before it starts. Hooks and settings are built in `Building/` and go live only on "place them".

### Phase 1: Baseline and validation report (master brief phase 0)

- [x] Live check of hooks, permissions and harness use (`baseline-audit.yaml`)
- [x] Jev shadow trial live check (log, delay, errors)
- [x] Full inventory of `.claude/` files with purpose, entry point and dependencies
- [x] Every rule documented but not enforced, every control enforced but untested
- [x] Broken references across `CLAUDE.md`, skills, commands, docs and `workspace.yaml`
- [x] Spike test: a PreToolUse exit 2 and a deny block in bypass mode; UserPromptSubmit sees the raw prompt
- [x] Validation report written from `validation-report.template.md` (Rahul read it 2026-10-19; decisions 135 to 137)

Done when the report lists confirmed findings, unverified behavior and open decisions, and Rahul has read it.

### Phase 2: Harness and guardrails (master brief phases 1 to 6, follow-up brief)

Design:
- [ ] `harness-architecture.md`: task lifecycle, gate transitions, failure model
- [ ] `guardrail-matrix.md`: every rule with mechanism, timing, failure behavior, evidence, test, limits (Part 4)
- [ ] File specification for every harness file (Part 4 table, filled in fully)
- [ ] Rahul reviews the design

Build in `Building/harness-v2/`:
- [ ] `gates.yaml` reconciled with `flow.md` into one gate model
- [ ] `guardrails.yaml`
- [ ] `guard.ps1` with the em dash and Obsidian rules
- [ ] `permission-words.ps1`, `/place`, `/commit`
- [ ] `plan-approval.ps1`
- [ ] Git, archive and repos, Building first, and plan before building rules
- [ ] Browser guard for X, LinkedIn, mail and payment pages
- [ ] `close-check.ps1`
- [ ] `policies/job-hunt.yaml`, `x.yaml`, `linkedin.yaml`, `workspace.yaml`
- [ ] `contract.schema.json`, `output.schema.json`, `validate_run.py` revised
- [ ] records-guard and route-guard checks moved into guard.ps1

Tests:
- [ ] Fixtures for every rule, one allowed and one blocked
- [ ] Configuration, policy selection and fail-closed tests
- [ ] The twelve forbidden cases from the follow-up brief
- [ ] Tool call timing against today's two hooks

Live:
- [ ] Rahul says place them; settings backed up first
- [ ] Fresh session: one forbidden act per rule blocked with its reason
- [ ] Controlled pilot: one read-only task, one reversible change, one task needing approval, one using a policy; no false blocks
- [ ] Defects fixed with a regression test each; full suite rerun
- [ ] Acceptance report: ready, ready with limits, or not ready

Done when the acceptance report says ready or ready with limits, with evidence for each rule.

### Phase 3: The rest of the control plane

- [ ] `.claude/rules/`: the six rule files, swapped in one edit (decision 127)
- [ ] `HARNESS.md` updated to point each rule to its guard
- [ ] `.claude/docs/`: `architecture.md`, `responsibility-map.md`, `workflow-dependencies.md`, `integration-contracts.md`
- [ ] `session-pipeline.md` retired, `layout.md` updated
- [ ] `.claude/pipelines/`: all 25 pipeline files from Part 5
- [ ] `/run-workflow`, `/validate-workspace`, `/review-changes`, `/review-registry`
- [ ] New templates from Part 7
- [ ] `.claude/plans/` older files moved to chats or archive
- [ ] Diagrams for the horizontal flow and the vertical map, in the jev-for-all style

Done when `/validate-workspace` passes and `/run-workflow` loads every pipeline file without error.

### Phase 4: Foundation records

- [ ] `CLAUDE.md` rewritten around the five layers, pointing to `.claude/rules/`; Rahul reads it
- [ ] `HANDOFF.md` cleaned: side queue (Prompt Upgrade, Daily Challenge, desk check, loop run, Composio, voice review, LLM council) to parked
- [ ] `content-creation.md` with the seven content responsibilities; creator search under Content
- [ ] `job-hunt.md` with positioning section and titles (decision 122); `leads.py` title regex fixed
- [ ] Decisions that replace older ones logged with `supersedes`
- [ ] `Second Brain/` renamed to `brain/`; all references fixed
- [ ] `Jev Testing/` renamed to `Jev Logs/`; shadow trial writes there by date in two files; Foreman "arrived before work_submitted" noise quieted
- [ ] `workspace.yaml` repaired (`TOOLS-REGISTRY.md` line, root folders from Part 1 item 13) and tiered fields added
- [ ] `check-registry.ps1` and `build-responsibility-map.ps1`
- [ ] `/wrap-up` writes the chat metadata (decision 126) in `state.yaml`: grades with reasons, critique of both sides, dropped ideas, decision kept apart from permission
- [ ] `gates.py` protects X and LinkedIn before any gated run

Done when `check-registry.ps1` reports zero missing paths, the next `/wrap-up` writes full metadata, and one session writes both Jev log files.

### Phase 5: Real resources and first real runs

Job Hunt:
- [ ] Positioning from Rahul's own answers (positioning pipeline)
- [ ] Qualification method, company research skill, playbook skill, application tailoring skill, interview preparation skill
- [ ] `Work/applications/` with `tracker.yaml` and its folders; `Work/playbooks/companies/`
- [ ] First live lead search
- [ ] First company research and playbook; decide on research-agent and job-hunt-agent from this run
- [ ] First application drafted; Rahul sends

Content:
- [ ] `voice-and-audience.md`, `linkedin-guide.md`, `x-guide.md` from Rahul's words
- [ ] `x-content` and `linkedin-content` skills
- [ ] First post through discover, research, plan, draft, review, publish; decide on content-strategist and content-editor from this run
- [ ] Publishing record and first performance review
- [ ] Rahul decides on X and LinkedIn API access; publishing and analytics skills only then

Done when one lead search, one playbook, one application and one post have gone through their pipelines with records, and the guards did not block real work wrongly.

### Phase 6: Jev and Foreman review (when Rahul ends the trial)

- [ ] Foreman horizontal and vertical maps, same method as jev-for-all
- [ ] Capability and failure inventories for both
- [ ] Integration audit: which hooks, scripts and settings actually call each tool
- [ ] Labelled task set from phase 5 work, with the files each task truly needed
- [ ] Jev query templates in a data file next to the registry; Claude never writes a query by hand
- [ ] Choice, Noul and Score combinations compared
- [ ] Full registry against curated registry, and against a code-made shortlist (my addition: jev-for-all's own tests show Choice at chance level with 31 to 60 options)
- [ ] Recall, precision, sufficiency, misses, latency, cost reported
- [ ] Rahul decides what Jev takes over, and the confidence and abstention policy

### Phase 7: Integration decisions and upkeep

- [ ] Adopt only what phase 6 proved
- [ ] Every future `.claude/` change runs its regression tests (`change.yaml`)
- [ ] Weekly tool value review in `/week-check`
- [ ] Learn skill stays in the archive (decision 114) until Rahul brings it back

---

## Part 10: Open decisions, mentioned for later

Only these change what gets built. The plan follows the recommendation on each one until Rahul says otherwise; none needs an answer now. Everything else above follows the approved conversations. This plan stays in `Building/workspace-restructure-plan/` and is not placed yet.

1. The responsibility list: the approved Design Metadata list plus records under continuity (Part 1 item 1)?
2. The harness entry point is hooks, not a task runner Claude calls (Part 1 item 5)?
3. Posts keep `drafts/` and `shipped/` plus a publishing record, not one folder per status (Part 1 item 8)?
4. No `records/` folder (Part 1 item 9)?
5. `brain/` keeps its existing subfolders (Part 1 item 7)?
