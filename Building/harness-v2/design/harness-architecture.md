# Harness architecture for phase 2

For Rahul. Read this to approve the design before any build starts. The detail behind it lives in two files: `design/guardrail-matrix.yaml` (every rule, one row each) and `design/file-spec.yaml` (every file, one entry each). This document summarizes them and points to them.

## 1. What this is

The harness is a set of checks that run by themselves when Claude acts, so a rule no longer depends on Claude remembering it. Phase 1 found that 187 of 243 rules were held only by instruction. Phase 2 turns the ones a check can hold into real checks, with tests, and names the rest as instruction only, with a reason.

You are approving three things: which rules get a check (34 rows in the matrix), which files carry those checks (57 entries in the file spec, 24 of them new), and nine decisions in section 11. Nothing is built or placed until you approve this and later say "place them".

Not in phase 2:
- The files in `.claude/rules/`, the pipelines, the rewrite of `CLAUDE.md`, the `HANDOFF.md` cleanup and folder renames. These belong to phases 3 and 4.
- Jev and Foreman. These belong to phase 6.

One design choice is already settled. There is no second guard script. The existing `guard-pre.ps1` (one hook before every tool call, timeout 60 seconds) becomes the engine and reads its rules from a rules file. Only one hook is allowed to block, because several blocking hooks stalled and failed open on 2026-10-18.

## 2. The six layers

The master brief names six layers of the architecture. The parent plan groups the checks into four layers: universal rules, the workspace-wide harness, responsibility guardrails, and action enforcement. The table shows how the six map onto those four.

| Layer | What it does | Which of the four it belongs to | Files that hold it | What stays instruction |
| --- | --- | --- | --- | --- |
| Universal instructions | Stable rules for every task, written once and never copied into other files | Universal rules | `CLAUDE.md` and `.claude/rules/` (not changed in phase 2) | All of it. Phase 2 adds checks for some of these rules but does not rewrite them |
| Task classification and routing | Decides what kind of task this is and which responsibility policy applies | Workspace-wide harness, and responsibility guardrails | The rules file, `guard-pre.ps1`, `guard-lib.ps1`, the policy files | Deciding the task type is Claude's judgement. A hook sees the tool and the path, not the intent |
| Task contract | The minimum facts before work starts: goal, output, done, approvals | Workspace-wide harness | The plan file in the chat folder, `state.yaml`, `plan-approved`, `contract.schema.json` (kept as it is) | Whether the plan is good, whether facts were checked, whether Claude is confident |
| Execution controls | Checks before sensitive actions and at each transition | Action enforcement | `guard-pre.ps1`, `guard-lib.ps1`, the rules file, `plan-approval.ps1`, `permission-words.ps1` | Looking at a file before deleting it; scripts that write files themselves; paths built at runtime |
| Output validation and closure | Decides whether a task may close | Action enforcement | `close-check.ps1`, `validate_run.py`, `chat-record.schema.json`, `chat-save.ps1` | Whether evidence is true. The check sees that evidence is named, not that it is correct |
| Evidence and audit records | Records what was planned, attempted, done and checked, and who approved | Action enforcement | `hook-events.jsonl` (blocks), `changes.jsonl` (warnings and records), `permissions.json`, `plan-approved` | Nothing new. No extra log is added, so no two files say the same thing |

More on each layer:

**Universal instructions.** The master brief says to reference one canonical rule instead of copying rule sets. So each rule is defined once, in a matrix row, and the rules file, the hooks and the tests all take it from that row.

**Task classification and routing.** The brief lists six task types: read only investigation, routine reversible change, significant engineering, preparing external communication, external action needing authorization, and high impact or destructive operation. Phase 2 does not build a classifier. Each matrix row lists the task types it applies to, and the hook decides by tool, path and command. Questions skip the checks, which is the light path for read only work.

**Task contract.** The contract is the plan Rahul approves: goal, output, done, files to read, steps. Phase 2 adds only the approval carrier, a `plan-approved` file. The two existing schemas (`contract.schema.json` and `output.schema.json`) stay for the recorded runs.

**Execution controls.** The brief asks which controls hooks can hold, which need a wrapper, and which cannot be guaranteed. Section 8 lists what cannot be guaranteed. Hooks do not see every way a file can be written, so no check claims to.

**Output validation and closure.** A task never counts as successful only because a record was written. `validate_run.py` checks at `/wrap-up` that done items have evidence, the checklist matches, listed paths exist and no false success is claimed. `chat-save.ps1` marks a chat closed only after its save worked.

**Evidence and audit records.** Blocks go to `hook-events.jsonl`. Warnings and records go to `changes.jsonl`. Approvals sit as files on disk (`permissions.json`, `plan-approved`, the records lock). Nothing else is logged.

## 3. Task lifecycle and gate transitions

A task moves from your message to closed in eight steps. The picture shows the path. The table shows the gate at each transition, what checks it, and what happens when it fails.

```mermaid
flowchart TD
    A[Rahul sends a message] --> B{Task or question?}
    B -->|question| Z[Answer, no checks]
    B -->|task| C[Plan in plan mode]
    C --> D[Rahul approves the plan]
    D --> E[Build in Building]
    E --> F[Review]
    F --> G[Place them]
    G --> H[Record state]
    H --> I[Close at wrap-up]
```

| Transition | Gate | What checks it | On failure |
| --- | --- | --- | --- |
| Message to classified | Task or question | Claude's judgement. No hook can read intent | Nothing blocks. Claude asks once when unclear |
| Classified to plan | A plan file exists for a task | `close-check.ps1` at the end of the reply | A warning at the next prompt, never a block |
| Plan to plan approved | Rahul approved the plan | `plan-approval.ps1` writes `plan-approved` after ExitPlanMode; `guard-pre.ps1` reads it before any write in `Building/<task>/` | The write is blocked and Claude is told to show the plan and wait |
| Approved to built in Building | Build only in `Building/` | `guard-pre.ps1` before every write | A write to a live path is blocked unless you said "place them" |
| Built to reviewed | Review before placing | Claude and the reviewer agent (judgement). The hook holds only the worker limits: a worker writes inside its own brief folder | Worker limit breaches are blocked; the quality of the review is not checked |
| Reviewed to placed | You said "place them" | `permission-words.ps1` writes a permission for this reply; `guard-pre.ps1` reads it. Deleting a live file needs its own word, "delete it" | Blocked with the word that lifts it |
| Placed to recorded | Records under lock; state kept current | `guard-pre.ps1` checks the records lock before each write to a shared record; `close-check.ps1` checks `state.yaml`, the workspace map, decisions and the `HANDOFF.md` layout | Records: blocked. State, map, decisions and layout: a warning at the next prompt |
| Recorded to closed | Wrap-up record check; save worked | `validate_run.py` and `chat-save.ps1` at `/wrap-up` | Wrap-up stops and lists the failures; the chat stays unwrapped |

Where phase 2 changes the existing gate model:
- Today `gates.yaml` holds four session gates (plan approved, hard rules, ship, state recorded) plus a schema for step gates. `flow.md` draws a different list (context, understanding, goal fit, human truth, hard rules, close). The two disagree.
- Nothing runs either file today. `validate_run.py` reads `gates.yaml` and nothing reads `flow.md`; `validate_run.py` itself cannot run yet because a Python package is missing, and nothing calls it.
- Phase 2 reconciles them in step 11 into one gate model in `gates.yaml`, with `flow.md` drawn from it. The hooks are the entry point. The gate files describe what the hooks enforce. They are not a task runner that walks a task through steps. This follows the decision you agreed on 2026-10-19 that hooks are the entry point.

## 4. How your approval reaches the hooks

A hook cannot know you approved something unless it is on disk. There are three carriers, and Claude cannot create any of them itself.

| Carrier | Written by | Lifts | Lasts |
| --- | --- | --- | --- |
| Permission words | `permission-words.ps1` reading your prompt | Place, git, archive and browser rules | This reply only. `close-check.ps1` deletes the file at the end of the reply, and the guard ignores a file older than your current prompt |
| Plan approved file | `plan-approval.ps1`, when you approve the plan in the desktop prompt | The plan before building rule | Until the next plan: `guard-pre.ps1` deletes it when Claude opens a new plan for approval, so each plan needs its own yes. A task started without plan mode reuses the last approval |
| Records lock | `scripts/records.ps1 lock`, as today | Writes to the shared records | Until the reply ends |

The words and what each one lifts:

| What you say | Slash command fallback | What it lifts |
| --- | --- | --- |
| "place them" | `/place` | Writes and moves in live paths, including replacing a file as part of a placement |
| "delete it" | `/delete` | Deleting live files (never lifted by "place them") |
| "commit" | `/commit` | Git writes: add, commit, rm, reset, clean, checkout of files, clone, GitHub write commands |
| "push" | none | The same git writes (see decision 6 in section 11) |
| "open the archive" | none | Reads under `archive/` and `repos/` |
| "use the browser" | none | Click, type, form and upload on X, LinkedIn and mail pages, and shell calls to X or LinkedIn hosts |
| "plan approved" | `/approve` | Plan approval, only if the step 4 test shows Claude Code does not pass your approval to a hook |

Voice spellings count too. The hook matches the sound-alike forms Handy produces. The exact list is written in step 5. The list is built from real misses and grows over time. The slash commands are the exact fallback: they never depend on how a word was heard.

Two cautions:
- A word inside a negation ("do not commit") writes nothing.
- A question such as "should I commit?" may still count. The permission lasts one reply, so the harm is small.

Nothing lifts the Obsidian block, the global config block or the payment block. No word exists for them.

## 5. Policy selection

The engine picks a policy by the path of the file the tool touches.

| Path | Policy |
| --- | --- |
| `Work/applications/` | Job Hunt policy |
| `Work/playbooks/` | Job Hunt policy |
| `Work/posts/` | Posts policy (X and LinkedIn together, see decision 3 in section 11) |
| Any other workspace file | Workspace policy |

What happens in the odd cases:
- **A path outside the workspace.** No policy applies and only the universal checks run.
- **Two policies match** (a command touching two areas). The stricter policy applies, and the block names both.
- **A policy file is missing or broken.** A write into its path is blocked, with a reason naming the file. A read is never blocked. This is the same fail closed rule as section 7.

A policy has the same shape as the rules file. It holds the sensitive data rules (credentials only in `.env`, CV and contact details only under `Work/applications/`). Voice, fact, platform and qualification checks stay instruction because they need judgement.

## 6. What is enforced

Counts come from the summary at the top of `guardrail-matrix.yaml`.

| Measure | Count |
| --- | --- |
| Rules with a row | 34 |
| Status: existing, unchanged | 2 |
| Status: moved into the rules file | 2 |
| Status: behavior changed | 3 |
| Status: new | 27 |
| Mechanism: `guard-pre.ps1` before the call | 21 |
| Mechanism: `close-check.ps1` at the end of the reply | 8 |
| Mechanism: `validate_run.py` at wrap-up | 1 |
| Mechanism: `chat-save.ps1` at wrap-up | 1 |
| Mechanism: `plan-approval.ps1` after ExitPlanMode | 1 |
| Mechanism: `permission-words.ps1` on each prompt | 1 |
| Mechanism: `log-io.ps1` after the call | 1 |
| Candidate rules considered | 79 |
| Taken into a row | 32 |
| Not taken, each with a reason | 47 |
| High harm rules | 15 |
| High harm rules held by a row | 11 |
| High harm rules left as instruction | 4 |

The four high harm rules left as instruction: deciding that a hard rule failed, working out what a message asks for, judging the meaning of a claim about a person, and telling content from instruction. All four need judgement.

Three of the eleven held rules (plan quality, confidence and approval before building) were first rated "no hook" because approval was not on disk. The `plan-approved` file changes that. The plan approval row holds the approval part and leaves plan quality and confidence as instruction.

One line per rule (the matrix holds the description, carrier, evidence, test and limits):

| Rule | Mechanism |
| --- | --- |
| Shared records need the records lock | Guard, before the call |
| Executor writes only in Building | Guard, before the call |
| Worker limits in an orchestrated chat | Guard, before the call |
| Worker checks run before the records check | Guard, order of checks |
| Worker launch limits | Guard, on Agent and Task |
| Worker context cap | Guard, calling the context watch |
| Backstop for a stalled guard | `log-io.ps1`, after the call |
| No em dashes in written files | Guard, scans new text |
| Git is Rahul's | Guard, on shell text |
| Never read Obsidian | Guard, on paths and shell text |
| Global config limited to three files | Guard, on paths |
| Archive and repos stay closed | Guard, on reads |
| Build in Building first | Guard, on writes and shell moves |
| Deleting live files needs the delete word | Guard, on shell text and writes |
| Plan approved before building | Guard, reads `plan-approved` |
| A folder with a staged file stays in Building | Guard, on shell moves |
| Drafts only on X, LinkedIn and mail | Guard, on browser tools |
| No payment or checkout actions | Guard, on browser tools |
| No shell calls to X or LinkedIn | Guard, on shell text |
| HANDOFF is written only by scoped chats | Guard, reads session scope |
| HANDOFF layout and size kept | `close-check.ps1`, warning |
| `state.yaml` kept current | `close-check.ps1`, warning |
| Em dashes and codes in replies | `close-check.ps1`, warning |
| Scope recorded and off-scope noted | `close-check.ps1`, warning |
| Plan file exists | `close-check.ps1`, warning |
| Workspace map kept current | `close-check.ps1`, warning |
| Changed decision has a superseding line and an archive line | `close-check.ps1`, warning |
| Wrap-up record check | `validate_run.py`, at wrap-up |
| Chat closed only after the save worked | `chat-save.ps1`, at wrap-up |
| Policy selected by path | Guard, picks the policy |
| Sensitive data stays in its place | Guard, scans new text |
| Plan approval record | `plan-approval.ps1`, after ExitPlanMode |
| Permission words | `permission-words.ps1`, on each prompt |
| Permissions end with the reply | `close-check.ps1`, at Stop |

## 7. Failure model

**Protected actions fail closed, reads fail open.**
- If the rules file is missing or broken, a policy file is missing, or the hook input is malformed, these actions are blocked: writes and edits to any file, shell commands that write, move, delete, run git or call a host, browser click, type, form and upload, and worker and launch calls.
- Reads are never blocked in that case. That covers the Obsidian, global config and archive rules, because they only guard reads.
- The block reason says the rules file is missing or broken, names the file and tells you to fix it. The block is logged in `hook-events.jsonl`.
- An error inside a check that is not a protected action allows the call. This is how `guard-pre.ps1` behaves today.
- The close check, `validate_run.py` and `chat-save.ps1` warn or report. They never block a call.

**A stalled hook lets the call through.** If a hook runs past its timeout, Claude Code cancels it and the call goes ahead. This is a known behavior of Claude Code and no design can remove it. The defense is to keep the one blocking process fast (the main session path runs in about 320 milliseconds today, measured in the guard timeout fix record) and to keep the backstop in `log-io.ps1`, which records a breach row when a worker write slipped past a stalled guard. The backstop can report a write but cannot undo it.

**A reply cannot be blocked.** A hook at the end of a reply cannot stop the reply. Blocking there makes Claude loop. So every end of reply rule is a warning, and the warning is shown at the next prompt.

**Both permission modes.** You run chats in auto mode and in bypass mode, and you switch inside a session. Every row holds in both, and none relies on the auto mode's own soft deny, because bypass mode skips it. Hooks block in both modes in every live test so far. One headless run started in bypass mode fired no project hook. That case is unverified, and the live check in step 15 runs one forbidden act in a bypass mode desktop chat to settle it.

## 8. What the hooks cannot see

- **Scripts that write files themselves.** A hook sees a Write or Edit call or a shell command. When a script a worker runs writes files, the hook sees only the command that started the script. This limit applies to the records, the build first, the worker and the em dash rules.
- **Paths and hosts built at runtime.** A shell command that assembles a path or host from parts can slip past a text scan. This applies to the Obsidian, global config, archive, git and host rules.
- **The browser guard knows only pages opened through the tools.** A page opened by hand is not known. It also cannot tell a draft from a send, so every action on X, LinkedIn and mail needs the word. The payment rule is partial because deciding which page is financial is judgement.
- **Judgement rules.** Voice, fact and platform checks, qualification, plan quality, confidence, whether a claim about a person is true, and whether evidence is true. These stay instruction.
- **The scope value.** Claude sets it, so a wrong scope is not caught at the write. The close check only notes the missing off-scope line.
- **Printed keys.** A key shown in command output is not hookable, so credential printing stays an instruction.
- **Replies.** A reply can be warned about at the next prompt, never stopped.
- **A stalled hook.** See section 7.

## 9. Test strategy

Every rule gets one fixture that must be allowed and one that must be blocked. The matrix lists the test cases for each row.

| Test group | What it shows |
| --- | --- |
| Allowed and blocked fixture per rule | The rule blocks what it should and passes what it should |
| Configuration tests | A missing or broken rules file or policy file behaves as section 7 says |
| Fail closed tests | Writes and shell writes are blocked when the rules file is missing or broken, reads are not, malformed input behaves the same way |
| Policy selection tests | Each path picks the right policy; two matches pick the stricter |
| Twelve prohibited behavior cases | The twelve cases from the follow-up brief, each with expected, actual and evidence |
| Timing | The main session pass through stays under 1 second, compared against today's hooks |
| Existing tests kept green | The 209 guard tests and the 45 records sandbox tests (see decision 1 in section 11) |
| Regression tests | One per defect found, including the two false blocks in decision 8 |

Every result is labelled one of three ways, so the report is honest about how strong the proof is:
- **Unit tested:** one rule against a fixture.
- **Integration tested:** several parts together, in a sandbox.
- **Simulated:** a stand-in for something that cannot be run for real (for example a Claude Code event).

Tests run only against fixtures and sandboxes. No test touches real workspace data.

## 10. Implementation sequence

**Stage B: build in `Building/harness-v2/`.** Nothing is live until you say "place them".

| Step | What | Files |
| --- | --- | --- |
| 4 | Plan approval, plus a spike that checks Claude Code shows the approval | `plan-approval.ps1`; `chat-lib.ps1` revised; first hook registrations in `settings-change.yaml` |
| 5 | Permission words and close check | `permission-words.ps1`, `close-check.ps1`; `chat-lib.ps1` and `settings-change.yaml` extended |
| 6 | Engine rules | Rules file, `guard-pre.ps1`, `guard-lib.ps1`; `.claude/orchestration.yaml` (list of what enforces what) |
| 7 | Browser and host rules | Rules file and `guard-lib.ps1` (page memory and browser checks) |
| 8 | Policies by path | Job Hunt, posts and workspace policy files; `guard-lib.ps1` (policy selection) |
| 9 | Wrap-up record check | `validate_run.py`, `chat-record.schema.json`, and `/wrap-up` revised to run it |
| 10 | Chat save check | `chat-save.ps1` |
| 11 | One gate model | `gates.yaml`, `flow.md`, and the documents and skills that tell Claude to break a rule: `cloud-sessions.md`, `job-hunt.md`, `tools.yaml`, the study, caveman, caveman help, diagram design and board of advisers skills, and the GitHub review command |

**Stage C: tests (step 12).** Fixtures for every rule, configuration, policy selection and fail closed tests, the twelve prohibited cases, timing, and the old tests kept green. Output: `test-report.yaml`.

**Stage D: live.**
- Step 13 (optional, your call first): cut hook load so stalls are less likely before more checks go live.
- Step 14: you say "place them". Settings and every replaced file are backed up, files are placed, the workspace map is updated under the lock, and the parts of earlier decisions that change get new decision lines.
- Step 15: a fresh chat tries one forbidden act per rule and each is blocked with its reason, in the main session and in a worker. Output: `live-check.yaml`.
- Step 16: a four task pilot: read only, a reversible change in a test area, one needing plan approval, one under a policy. Output: `pilot.yaml`.
- Step 17: every defect found gets a regression test and the suite reruns. Then `acceptance-report.md` says ready, ready with limitations, or not ready, and you read it.

A reviewer grades each stage before the next begins.

## 11. Decisions for you before the build

You answered all nine on 2026-10-20 and accepted every recommendation. The matrix and the file spec are updated to match.

**1. Where the existing tests live.** The 209 guard tests (including `test-guard-pre.ps1` and `test-backstop.ps1`) and the 45 records sandbox tests exist only as build records inside the archive. There is no live tests folder. Stage C needs them runnable. Recommendation: on your yes, copy them into `Building/harness-v2/tests/` at step 12 and place them with everything else at `E:/Workspace/tests/`. If you say no, the old tests cannot be kept green and the report says so; stage C then proves only the new rules.

**2. Rule data format.** Windows PowerShell 5.1 has no reader for YAML, the format the design files use. The engine would need a hand written reader for the rules file and the policies. That risks the one second limit and parse bugs. Recommendation: write the rule data as JSON (`guardrails.json` and `policies/*.json`). PowerShell reads JSON natively, and the workspace format policy allows JSON for Claude's rules. Generating JSON from a YAML source is not recommended, because it makes two copies of each rule. If you pick YAML instead, the build adds the small reader and the timing test decides whether it stays. The design files now say `guardrails.json` and `policies/*.json`.

**3. One posts policy.** The design replaces the planned X and LinkedIn policy files with one posts policy. `Work/posts/` holds `drafts/`, `shipped/` and `angles.md` with no platform folders, so a path cannot tell X from LinkedIn. Recommendation: one posts policy now, split when platform folders exist. If you want two policies now, the posts folder needs platform folders first, or the two would match the same paths.

**4. Which hook shows end of reply warnings.** Warnings from `close-check.ps1` must reach you at the next prompt. Recommendation: `permission-words.ps1`, which already runs on every prompt, so there is no extra process. The alternative is `context-watch.ps1`, which already warns at prompts. The choice changes only which file carries the second job.

**5. A separate word for deletes.** The matrix lets "place them" also lift deletes and overwrites of live files, because no word exists for deleting. Recommendation: add a separate word, "delete it", with `/delete` as the exact fallback, so approving a placement never approves a delete. If you pick otherwise, one word covers both and a placement approval can also delete.

**6. Clone and GitHub writes lifted by "commit" or "push".** `git clone` and GitHub write commands are lifted by "commit" or "push". Recommendation: keep it, since both are git writes you control. The alternative is a separate word for them, which adds a word to remember for little gain.

**7. Not taken in phase 2.** Two groups get no check. First, six worker answer checks that need a hook on the end of a worker's run. Second, "skills only when Rahul names them", which needs the prompt text. Recommendation: park both for a later phase. `worker-registry.ps1` already runs when a worker ends and could host the first group. If you want either now, phase 2 grows by a new hook and its tests, and the one blocking process rule needs a second look.

**8. Known false blocks to fix in step 6.** The shell scan blocked a command that only mentioned a record name (validation report, finding 14). On 2026-10-19 it also blocked a worker's PowerShell call because it read the interpreter path `.venv-jobtools/Scripts/python.exe` as a write target. Recommendation: the records and worker checks match only real write targets, with a regression test for each. If you pick otherwise, these false blocks stay and will keep stopping safe commands.

**9. Plan approval depends on Claude Code.** The plan approval carrier assumes Claude Code fires its after-call hook for ExitPlanMode with your approval visible. A scratchpad spike checks this first in step 4. Recommendation: accept the fallback in advance. If the spike fails, plan approval becomes a permission word ("plan approved"), the design says so, and step 4 does not stop to ask you.

Two further points raised by the file spec, for your awareness. They are not decisions:
- The workspace map check (row for the workspace map kept current) cannot tell a new file from an edit, so it can warn falsely. It is a warning only.
- The sensitive data check is a pattern match that can block falsely. The pattern list is kept small and the pilot checks it.
