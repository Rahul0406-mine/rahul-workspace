# Workspace restructure: build review and faster execution plan

**Prepared:** 2026-10-21  
**Purpose:** Review the work completed in Phases 1 and 2, identify process and design risks, and propose a faster dependency-aware plan for Phases 3-7.  
**Review basis:** `Building/workspace-restructure-plan/plan-workspace-restructure-v2.md`, Phase 1 `validation-report.md`, Phase 2 design/build/test/acceptance files, relevant decisions and parked items, and the latest Phase 2 chat state/change log available on 2026-10-21.

## Executive assessment

The work has produced a valuable baseline and a substantial first enforcement layer. The slowdown is mainly structural: the plan is very broad, work has been run phase by phase, every small unit has been routed through lengthy review cycles, and the project's status records have fallen out of sync. This makes it difficult to distinguish essential protection from optional completeness work.

The best improvement is **parallel construction with early integration**, not building every phase in isolation and attaching everything at the end. Split work by independent deliverables, define the interfaces first, keep each worker in its own build folder, and integrate into a shared staging area at each boundary. Keep live workspace changes for one final, controlled placement.

Recommended grades from the available evidence:

| Area | Grade | Reason |
|---|---|---|
| Phase 1 baseline and validation | **B+** | Broad inventory, evidence-backed findings, and useful accepted design decisions. Some checks were unavailable or incomplete, and the inventory/report had known scan and freshness limitations. |
| Phase 2 core guard design and implementation | **B+ for the core; not yet a final phase grade** | A meaningful single-hook guard, regression coverage, live checks, pilot, and several real defects fixed. The latest round's suite result is not recorded after the final edits, and several protections were explicitly deferred. |
| Phase 2 delivery/status discipline | **C+** | Parent checklists, chat state, the fix record, acceptance report, and latest edits do not agree on completion. This is the clearest current process defect. |

**Overall:** Phase 1 is a solid foundation. Phase 2 is close to an evidence-based acceptance, but should remain **provisional** until a full suite has run against the latest files, the result is saved, and the acceptance report reflects that result and its limits.

## Rahul's execution preferences

Rahul clarified on 2026-10-21:

- Build the Job Hunt workflow first; Content creation follows it.
- Prioritize templates, pipelines, and workflows. Add capabilities incrementally as real work exposes a need.
- Concurrent builders are allowed, provided their work is isolated and shared files have one integration owner.

This means Phase 3 and Phase 4 foundation work can proceed concurrently, but the Phase 5 Job Hunt slice should be implemented and validated before starting the Content slice. Content work may be scoped and prepared, but it is not the first delivery target.

## Evidence and current Phase 2 status

- Phase 1's validation report records 35 findings, including five open high-severity findings, and resulted in decisions 135-137. It also records that the `validate_run.py` checks could not run because `jsonschema` was unavailable, the 45 original `records.ps1` tests had not yet been run at report time, and the registry reference scan missed some map keys and inline lists. Later Phase 2 work addressed some, but not necessarily all, of those gaps.
- Phase 2 has meaningful proof: the recorded suite reached 642 passing tests before the later rounds; round one reports 679 passing; live checks and a pilot are recorded. This is a strong improvement over a hook layer held mostly by instructions.
- `Building/harness-v2/fix-round-2.yaml` still says `suite.result: pending`. The latest chat change log shows a suite result was read at 18:41, then test and hook files were edited between 18:42 and 18:44. The recorded run therefore cannot certify the final state. The result needs to be captured and the full suite rerun after those edits.
- `acceptance-report.md` says "Ready with limitations," while the fix record says the suite is pending. The parent plan still has Phase 2 checkboxes unchecked, while the newer chat records show placement, live checks, and pilot work. These are conflicting status sources, not proof that the underlying guard is broken.
- Phase 2's scope was intentionally cut by DEC-139 and DEC-142. Browser safeguards, path-selected policies, the wrap-up validator, save-result check, and one gate model are not part of the completed core yet. Jobs 17i, 17j, and 17l were also parked. They must not be described as implemented; some are still required before particular kinds of automated or browser-facing work.

## What is working well

1. **The work starts from evidence.** Phase 1 tested actual hooks and traced rule coverage instead of designing from assumptions.
2. **The guard moved from instruction to enforcement.** Phase 2 built around a single blocking `PreToolUse` hook and tested both allowed and denied cases.
3. **Live checks found defects the unit suite did not.** The plan-approval behavior across permission modes, permission words inherited from worker/session text, and hook timeouts were all valuable discoveries.
4. **The build/placement boundary is useful.** Building in `Building/` before placing reduces the risk of unreviewed changes reaching live settings and hooks.
5. **Scope has been cut before.** DEC-139 and DEC-142 show that deferring lower-priority scope is already an accepted way to finish important work sooner.

## Flaws and overlooked risks

### 1. There is no single trustworthy project status

The parent plan, chat state, progress files, test results, and acceptance report have not been updated as one coherent release record. That creates duplicate reading and re-review, and risks either stopping with unfinished work or repeating completed work.

**Fix:** Maintain one concise phase ledger with, for every deliverable: owner, status, canonical artifact, latest test result and timestamp, review verdict, dependencies, and deferred items. Update it at each integration boundary. The parent plan should link to this ledger rather than duplicate detailed status.

### 2. Building in parallel and integrating only at the end creates an integration cliff

Separate phase folders prevent file collisions, but waiting until every phase is complete to combine them delays discovery of incompatible schemas, paths, gate states, or registry assumptions.

**Fix:** Build in isolated folders, but integrate into a non-live staging tree every day or at each interface milestone. Run contract checks there. Only live placement waits until the integrated release is accepted.

### 3. The plan is broader than the first useful outcome

Phase 3 includes 25 pipelines plus rules, commands, templates, and diagrams. Phase 4 includes broad record changes and folder renames. Some work is conditional on actual use, external access, or the end of a trial. Completing all of it before a first useful run delays value.

**Fix:** Make the first delivery a Job Hunt vertical slice from qualification through a draft application. Once it works, deliver the Content slice from discovery through a reviewed draft, reusing the proven templates and pipeline conventions. Add breadth after these slices work. Keep Rahul as the sender/publisher.

### 4. Reviews are too expensive when every small artifact receives a full cycle

Reviews caught consequential defects, so they should not be removed from permission, privacy, or guard behavior. But multiple rounds over every document and small edit multiply latency and context reloads.

**Fix:** Use one focused review per workstream and one integration review per group. Keep independent review for security, privacy, approval, and data-loss controls. For low-risk wording or optional improvements, permit one correction pass, then park non-blocking comments.

### 5. Shared files need an explicit single owner

`workspace.yaml`, `CLAUDE.md`, `HANDOFF.md`, `settings.json`, `decisions.jsonl`, `parked.jsonl`, and some commands/docs are natural collision points. Phase 3's responsibility map and Phase 4's map generator also share responsibility metadata. Concurrent edits here will erase the time saved through parallelism.

**Fix:** Workers produce proposals or generated outputs in their own build folders. A named integration owner is the only writer of shared files. Require a manifest for every contribution and reconcile it in staging.

### 6. Safety coverage is incomplete for some Phase 5 scenarios

The Phase 2 acceptance report lists browser guards and path-selected policies as later work. That is compatible with draft-only pilots, but it is not equivalent to full protection for browser actions, sensitive application data, or automated policy checks.

**Fix:** Before any browser interaction, external send/publish, or automated handling of sensitive application data, either build the relevant guard/policy or keep the action manual and explicitly human-gated. Do not let "Phase 2 accepted with limitations" imply those controls exist.

### 7. Optional renames can disrupt the active Jev trial

Phase 4 proposes renaming `Jev Testing/` to `Jev Logs/` and changing Foreman behavior; Phase 6 is explicitly conditioned on Rahul ending the trial.

**Fix:** Defer Jev path and trial changes until the trial ends or until the trial owner approves a coordinated migration. Build Phase 6's evaluation templates in parallel, but do not draw conclusions without Phase 5 task data and the trial's end.

### 8. One executor at a time prevents the desired concurrency

The current orchestration instructions say one executor at a time. Asking Claude to "parallelize" without changing that execution rule will still serialize the build, or lead to unsafe overlapping writes.

**Fix:** Approve a bounded concurrency rule: concurrent executors are allowed only when their writable folders are disjoint, briefs name those folders, shared files are excluded, and one integrator owns staging. Preserve the records lock and worker restrictions.

## Dependency map for Phases 3-7

| Phase/workstream | Hard dependency | Parallel opportunity |
|---|---|---|
| **3: control plane** | Phase 2's core guard contract and agreed pipeline/registry interfaces | Build documentation/rules, pipeline definitions, command/template groups in parallel if files are disjoint. |
| **4: foundation records** | Agreed responsibility list, canonical paths, and registry field contract | Build alongside Phase 3. Keep shared root files and map generation for the integration owner. Defer Jev migration until the trial condition is satisfied. |
| **5A: Job Hunt** | Relevant Phase 3 pipeline/templates and Phase 4 positioning, guides, registry, and gates | First Phase 5 delivery. Build and validate a draft application workflow before moving on. |
| **5B: Content** | Relevant Phase 3 content pipelines/templates and Phase 4 voice/audience, platform guides, registry, and gates | Follows the Job Hunt slice. Reuse the proven pipeline/template conventions. Keep publishing human-controlled; API work is conditional on access. |
| **6: Jev/Foreman review** | Phase 5 task examples with labeled files, plus Rahul ending the trial | Evaluation method, inventory templates, and integration-audit checklist can be prepared during Phase 5. Measurement and adoption decision wait. |
| **7: integration/upkeep** | Phase 6 evidence for adoption choices | Regression-test policy and weekly review template can be drafted early; adoption must follow Phase 6 evidence. |

### Recommended groups

**Group 0 - Close Phase 2.** Freeze the current build, run the full suite after the last edits, save the result, align the acceptance report and ledger, and identify any blocker. This is the only required gate before the next integration work. Phase 3/4 interface planning can happen during this closeout.

**Group 1 - Phase 3 + Phase 4, concurrent.** Agree interfaces first. Build separate deliverables in `Building/phase-3-control-plane/` and `Building/phase-4-foundations/`. Integrate into `Building/workspace-restructure-integration/`; do not edit live root files from worker branches.

**Group 2 - Phase 5 Job Hunt, then Content.** Start Job Hunt after Group 1 contracts are stable. Prioritize the pipeline and templates needed to qualify a lead, research the company, prepare a playbook, and produce a draft application. Run that workflow and record friction. Then build the Content workflow using the proven conventions, from discovery through a reviewed draft. Keep the two deliveries in separate build folders if useful, but preserve this delivery order. Do not build conditional agents or APIs in advance of evidence/access.

**Group 3 - Phase 6 preparation during Group 2, then Phase 6 execution.** Prepare measurement templates and task-labeling rules concurrently. Execute the comparison only when real Phase 5 task data exists and Rahul ends the Jev trial.

**Group 4 - Phase 7.** Adopt only proven Phase 6 recommendations. Add regression checks and upkeep after the integrated release is stable.

## Core versus deferrable work

### Must be in the first useful release

- Shared contracts for pipelines, gate states, registry fields, file ownership, and canonical paths.
- The six core governance rules and a clear mapping from each rule to its enforcement mechanism.
- First: a working Job Hunt draft path, with tests and evidence. Next: a working Content reviewed-draft path, reusing the validated template and pipeline conventions.
- Human approval before external send/publish; no unapproved live placement.
- Registry validation for the files touched by the first release.
- Integration tests for cross-phase paths, schemas, and references.
- Explicit limits where Phase 2 browser/policy protections have not been built.

### Defer until triggered by use or evidence

- Conditional agents, unless the first real run shows the existing reader/reviewer/executor roles are insufficient.
- X/LinkedIn APIs and automated publishing/analytics until Rahul supplies access and approves the scope.
- Full pipeline breadth not used by the first two vertical slices; build remaining pipelines as a queue after the first runs.
- Jev/Foreman trial changes until the trial ends.
- Diagrams, broad cleanup, low-impact naming/style changes, and performance improvements that do not block safety or the first runs.
- PARK-059 worker-registry and speed work unless their specific risk affects the next build; the placement reliability item should be addressed before any risky multi-file hook placement.

## Faster review and integration rules

1. **Write acceptance criteria before implementation.** Each brief names inputs, outputs, exact files, allowed write folder, tests, dependencies, and what can be parked.
2. **Use an interface-first contract.** Specify schemas, IDs, paths, and ownership before parallel workers start. Version the contract if it changes.
3. **Keep workers isolated.** One workstream per `Building/` folder. No worker edits shared root files or another stream's folder.
4. **Integrate continuously in staging.** Merge by deliverable boundary, not at the end of all phases. Run automated contract checks on every integration.
5. **Use risk-based review.** Independent review is mandatory for guards, privacy, approvals, data-loss, and external actions. Use concise automated checks and one reviewer for low-risk docs/templates.
6. **Limit review cycles.** One review, one bounded fix pass, and a targeted recheck. A non-blocking issue becomes a parked item with an owner/trigger.
7. **Maintain one status ledger.** The ledger is authoritative; chat transcripts and phase plans link to it. Update only after evidence exists.
8. **Separate "built," "tested," "integrated," and "placed."** Never label an artifact complete merely because its worker finished.

## Time estimate

These are planning estimates, not guarantees. They assume timely user answers, no major redesign, no new external integrations, scoped deliverables, parallel work in disjoint folders, and one bounded review/fix cycle. Phase 6's start depends on the Jev trial, so it cannot be given a reliable calendar completion date.

| Approach | Phases 3-5, focused effort | Likely elapsed time | Notes |
|---|---:|---:|---|
| Continue phase by phase, full breadth, repeated review loops | ~12-20 focused workdays | ~3-6 calendar weeks | Most sensitive to context handoffs, repeated whole-suite runs, and user approval waits. |
| Parallel Groups 1 and 2, still build all planned breadth | ~8-14 focused workdays | ~2-4 calendar weeks | About 25-40% less elapsed time is plausible; integration and shared-file work prevent a simple multiplier. |
| Recommended Job Hunt first, Content second, then extend | ~5-10 focused workdays | ~1-3 calendar weeks | Includes Phase 2 closeout, minimum Phase 3/4 foundation, one Job Hunt draft flow, then one Content draft flow, integration, and acceptance. |

**Phase 6-7:** add the time needed to complete/stop the Jev trial, gather labeled task data, review findings, and implement only approved changes. If the trial has already ended and evidence is ready, the technical review may take several additional focused days; if the trial continues, Phase 6 is intentionally waiting rather than late.

The likely speed gain comes more from cutting scope and preventing rework than from adding workers. Parallelism can overlap independent work, but it also increases coordination and integration cost. A realistic expectation is roughly **1.3-1.7x faster elapsed time** for the Phase 3-5 work when dependencies are handled well, not 4x or 5x.

## Immediate next actions

1. Run and record the final Phase 2 suite after the 18:42-18:44 edits; update `fix-round-2.yaml` and `acceptance-report.md` to match.
2. Reconcile Phase 2's parent checklist, chat state, acceptance report, and current artifacts. Mark each item built/tested/integrated/placed accurately.
3. Write one umbrella execution plan for Groups 1-4, with Phase 3/4 subplans, interfaces, owners, parallel write boundaries, risk-based reviews, and the first-release scope. Obtain the required plan approval before implementation.
4. Start Groups 1's Phase 3 and Phase 4 workstreams concurrently only after their shared contract and folder ownership are agreed.
5. Prepare the Job Hunt brief first. Implement and validate its templates, pipelines, and draft workflow. Then prepare and build the Content slice using the conventions that worked. Keep first runs draft-only.
6. Park non-blocking additions with a specific trigger, so they do not silently return to the critical path.

## Prompt for Claude

> Read `Building/workspace-restructure-plan/parallel-build-review-and-execution-plan.md` and the linked source artifacts. First close Phase 2 evidence: freeze the current build, run the full suite after the latest edits, save the result, reconcile `fix-round-2.yaml`, `acceptance-report.md`, the parent checklist, and the phase ledger. Do not claim the suite passed unless the final result is recorded.
>
> Then prepare one dependency-based umbrella plan for Phases 3-7 using the groups and prerequisites in the report. Split Phase 3 and Phase 4 into concurrent workstreams with disjoint `Building/` folders. Define the shared pipeline, gate, registry, canonical-path, and file-ownership contracts before workers start. Keep shared root files under one integration owner and integrate into staging at each boundary, not only at the end.
>
> Follow Rahul's order: Job Hunt first, Content second. Prioritize templates, pipelines, and workflows, then add capabilities incrementally when real work shows they are needed. First build and validate one Job Hunt draft path. After that, build one Content reviewed-draft path using the proven conventions. Label every remaining item core, conditional, or optional; park conditional agents, APIs without access, full pipeline breadth not needed for those runs, diagrams, cleanup, and non-blocking review notes. Preserve privacy, approval, and human-send/publish controls. Do not treat the current Phase 2 limits as protections that have not been built.
>
> Concurrent builders are authorized when they work in disjoint named folders; keep Phase 5 delivery in Rahul's requested order. Use independent review for guards, privacy, approvals, data-loss, and external actions; use one bounded review/fix cycle for ordinary work. Keep Jev/Foreman changes gated on the trial ending and Phase 6 adoption gated on actual Phase 5 evidence. Return the umbrella plan, dependency graph, acceptance criteria, and time estimate for approval before implementation or live placement.

## Sources checked

- `Building/workspace-restructure-plan/plan-workspace-restructure-v2.md`
- `Building/workspace-restructure-plan/validation-report.md`
- `Building/harness-v2/design/`
- `Building/harness-v2/tests/test-report.yaml` (historical Phase 2 full-suite report)
- `Building/harness-v2/fix-round-2.yaml`
- `Building/harness-v2/acceptance-report.md`
- `Building/harness-v2/progress/17g-permission-words-parent-brief.yaml`
- `Building/harness-v2/progress/17h-guard-engine-gaps.yaml`
- `chats/2026-10-21-harness-v2-step-17-live-recheck/state.yaml`
- `chats/2026-10-21-harness-v2-step-17-live-recheck/changes.jsonl`
- `chats/2026-10-21-harness-v2-step-17-live-recheck/models.jsonl`
- `decisions.jsonl` (DEC-139 through DEC-142)
- `parked.jsonl` (PARK-054 through PARK-060)

This report records findings and recommendations from the artifacts above. It does not change the parent plan, mark any phase complete, or authorize placement.
