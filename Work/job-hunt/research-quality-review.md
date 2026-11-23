# Company research: recurring failures and an improvement brief for Claude

Prepared for Rahul on November 13, 2026. Reviewer: Codex.

**The research is improving in depth and candour, but the same reasoning and completion failures recur across companies. The next task is to make the existing standards executable, reconcile conclusions when evidence changes, and demonstrate that the resulting process works on another company.**

This document is a review and proposed implementation brief. Rahul can give it to Claude as the starting point for an improvement task. It does not claim that the improvements have been implemented or that any company study has passed a new review.

## 1. What we can and cannot predict

A useful research system should consistently produce traceable facts, explicitly conditional hypotheses, justified rankings, proposals connected to their causes, and honest completion states. It should also produce a bounded result when public information cannot answer the important question.

We cannot predict which company problem the evidence will reveal, guarantee a fixed number of useful problems, or guarantee identical model wording. Forcing the same outcome from every company would encourage invented diagnoses. We can make the structure, evidence requirements, stopping rules and verification repeatable, then measure how often they are followed.

The desired outcome is a dependable decision process. More files, more sources, longer documents and more confident prose are not acceptance measures.

## 2. Evidence behind this review

The comparison uses these local review records:

- [Earlier November 13 review](../../Building/claude-day-review/review.md): hypotheses presented as facts, unsupported problem premises, mismatched comparisons, solution-to-cause gaps, stale corrections and missing stage checks.
- [Subsequent diagnosis review](../../Building/company-problem-diagnosis/review.yaml): preservation and structural checks passed, but two scoped review rounds still failed, ending with six BetterContact citations pointing to the wrong claim ledger.
- [Follow-up review](../../Building/claude-followup-review/review.md): six later company studies and the demand map, seven material findings, selected calculations reproduced, selected owning sources reopened.
- [Checker acceptance experiment](../../Building/claude-followup-review/checker-empty-gate-test.yaml): a synthetic study with empty research content and zero gate items passed the current structural checker.

These records support a finding of recurring output defects. They do not establish an internal cause in the model or whether the model itself is learning. Some defects also survived Codex correction passes. The improvement must cover the whole production and review process.

## 3. Recurring failures, with specific examples

| Failure | Earlier evidence | Later evidence | Why it matters |
| --- | --- | --- | --- |
| Missing public information becomes an internal business failure | Secfix public expansion metrics were missing; prose called expansion unmeasured. Freed group hiring became a missing account-matching diagnosis. | Blackwall unknown partner activation and Fleetio unknown trial conversion are ranked as problems. CaptivateIQ absence of a later funding announcement becomes a financial-risk candidate. | A research gap can drive an expensive solution without evidence of the burden. |
| A plausible hypothesis acquires a factual title | Hiring and backlog signals became definite missing systems. | Nango rival comparison pages become rivals owning search results; CaptivateIQ keeps an ownership headline after its test says the narrative is contested. | Readers absorb the headline as fact even when a later caveat is careful. |
| New evidence is added without updating its consequences | Runware corrected pricing coexisted with an older contrary argument. | CaptivateIQ launch evidence coexists with a limited-beta diagnosis. | One document contains incompatible current answers. |
| A proposed system is attached to the wrong causal problem | A competitor tracker was presented as an answer to strategic defensibility. | CaptivateIQ compensation-agent trust is paired with a checker for sales messages. | The proposed system may be useful while leaving the stated problem untouched. |
| Presentation and structure substitute for completion | Earlier manifests or review artifacts were absent despite substantial documents. | Six new studies lack manifests, gate reports and independent review records. | The work looks finished before its evidence has passed review. |
| Correct arithmetic hides invalid meaning | Different Freed packages and Runware purchase terms were compared. | Monto's whole careers page contributes requirements from multiple roles; first or smallest experience number mixes different scopes. | Reproduction can confirm a calculation that answers the wrong question. |
| Revisions are not propagated across related records | BetterContact links existed but pointed to the wrong evidence owner. | Blackwall's employer location is corrected in research while its posting record remains stale; ranked and adversarial problem identities drift. | The next task reads a different answer depending on its entry point. |

**Observed improvement:** deeper research found real shipped capabilities; uncertainty and alternatives are more explicit; Rahul's background is usually separated from the target role; selected demand-map arithmetic reproduces; earlier mistaken claims were withdrawn. These are gains to preserve. They have not yet prevented recurrence.

## 4. Existing rules versus missing enforcement

Most of the intended behavior already appears in the [study contract](../../.claude/checklists/company-study.yaml), [methodology](master_docs/00_research_methodology.md), [research pipeline](../../.claude/pipelines/job-hunt/company-research.yaml), [analysis pipeline](../../.claude/pipelines/job-hunt/company-analysis.yaml) and [job-hunt rules](../../.claude/docs/job-hunt.md).

| Control area | Already specified | What still needs work |
| --- | --- | --- |
| Evidence | Sources, dates, retrieval states, company claims, inference and unknowns | Validate field coverage and source ownership. Review whether the excerpt supports the actual conclusion. |
| Company-specific diagnosis | Workflow, affected actor, competing explanation, disproving observation, specificity test | Reject missing-public-metric premises presented as confirmed internal failure. Keep hypotheses with honest wording. |
| Ranking | Size plus impact; ties to higher impact, then size | Compute ordering, preserve stable problem identifiers, and update every dependent summary after changes. |
| Proposals | Owner, intervention, manual alternative and three separate tests | Require a defensible causal link to the cited problem. Explain any departure between highest impact rank and proposed first investigation. |
| Completion | Manifest, gates, fresh review and stage checks | Reject incomplete gate coverage and invalid transitions. A prose disclaimer must not silently permit a later stage. |
| Updates | One current master document and a manifest identifying current evidence | Record which claims and conclusions a revision supersedes; reconcile affected records before calling the revision complete. |

Some control documents disagree. The contract asks for proposals for the top five problems, while the analysis pipeline says select one to three problems or none. The manifest template also omits review artifact entries that the checker expects before analysis. Claude should reconcile these with the latest applicable decisions and show the changes explicitly. Do not silently introduce a new problem quota or reopen settled preferences.

## 5. Required behavior after the improvement

### Evidence enters through a checked source boundary

Keep raw material separate from the extracted material used in analysis. A job record must identify the target employer and role, the relevant section boundaries, retrieval state and any contamination. Length alone is not cleanliness. A page containing five roles must not become one role's description.

For experience, preserve each relevant requirement with its subject and mandatory or preferred status. An overall minimum and a specialist minimum are different requirements. A recurring background-check interval is not an experience requirement. If the text cannot be separated confidently, mark it unusable for that calculation and explain the denominator change.

Every cited claim should resolve to its owning ledger and exact source locator. A link to a real file is insufficient. Deterministic checks can verify ownership and existence; a reviewer must assess whether the cited text supports the statement and its scope.

### Diagnosis stays distinct from missing information

Keep these outcomes distinguishable: an evidenced burden, a conditional mechanism worth investigating, and a research gap. A new role proves requested work, not that the current process fails. No public conversion number means conversion is unknown publicly, not that it is low or unmeasured.

Do not remove uncertain high-impact hypotheses merely because they are uncertain. Preserve their conditional stakes, competing explanations and discriminating tests. Score the actual candidate mechanism rather than the fact that the researcher lacks information. Missing evidence may change the candidate's wording or premise; confidence is not a multiplier that discounts impact.

### Revisions update decisions, not only paragraphs

Each material change needs a list of affected claims, diagnoses, scores, test results, proposals and reading sections. When a feature launch contradicts an absence claim, mark the earlier claim superseded, assess which problem remains, and update the verdict, ranked table, supporting records and proposal together.

Use stable problem identifiers independently of displayed rank. Reordering a table must not leave an adversarial test attached to a different problem. Keep old evidence and review history available, clearly distinguished from the current answer.

Prefer deriving repeated scores, ranks, evidence labels and status fields from current structured records. Narrative can remain written prose, but it needs a reconciliation check against those records. Do not force every sentence through a generator or create another current master document.

### Every proposed solution has a causal argument

For each proposal, explain: who has the burden, what causes it, which decision changes, what action follows, and how that action changes the outcome. Compare doing nothing and the existing manual alternative. Name required access and a test that could fail the proposal.

A monitor observes; an intervention changes behavior. Explain the bridge between them. A sales-copy evaluator cannot be counted as validation of compensation calculations. A competitor feed does not itself create differentiation.

Keep commercial need, decision-rule value and technical execution as separate tests. A synthetic technical pass proves neither customer need nor business improvement. A proposal may remain full ambition while implementation stays unauthorized.

### Completion is backed by artifacts and checks

The stage check must compare the required gate inventory with the recorded items. Missing, duplicate, unknown-status or untouched required items cannot disappear silently. An unknown substantive fact may be valid in a bounded study if its consequence and next test are recorded. An unknown review result is not a passed review.

Checker output should identify the checked artifact revisions and distinguish structural validation from evidence review. If an underlying claim changes, invalidate affected judgments and downstream reviews; a cosmetic correction should not force unrelated research to restart.

Fresh review must examine contradictions, source entailment, causal fit and exclusions, not merely file existence. Preserve the two-failed-review-round stop rule. Claude should provide both attempts and unfinished findings instead of declaring the task done.

## 6. Acceptance cases Claude should implement

These are proposed checks for the later improvement task. They have not been implemented by this document. Preserve original failures as fixtures and include passing controls so the system cannot succeed by rejecting everything.

| Case | Expected result |
| --- | --- |
| A synthetic study has empty research artifacts, a claimed ready verdict and zero gate items | Reject completion and explain missing coverage. The existing checker currently accepts this fixture. |
| A required gate item is missing, duplicated or has an unsupported status | Reject; show the specific missing or invalid entry. |
| A source page cannot be opened, with different routes tried and a decision consequence recorded | Allow an honestly bounded result when appropriate; do not invent content or call retrieval full. |
| CaptivateIQ launch evidence conflicts with limited-beta prose | Flag all active dependent conclusions; reconcile product-specific status and leave earlier wording as history. |
| Nango comparison pages exist but search positions were never measured | Accept page presence; reject search-dominance wording as unsupported. |
| A conversion metric is not public | Preserve the research gap and any distinct conditional failure mechanism; reject a factual low-conversion conclusion. |
| Size five plus impact four competes with size four plus impact five | Higher-impact candidate comes first under the declared tie rule. Reordering preserves problem-to-test and problem-to-proposal links. |
| A proposal checks sales copy but cites a compensation-calculation risk | Flag causal mismatch; require reassignment or a different intervention. |
| Monto raw text contains several job descriptions | Extract the target role or exclude it with a reason; do not count unrelated requirements. |
| A posting asks for five overall years and two specialist years, plus a recurring two-year check | Preserve both experience scopes; exclude the recurring check; do not label the role entry-level from the smallest number. |
| A BetterContact citation links to an existing but wrong ledger | Fail source ownership, even though the local link resolves. |
| A Blackwall location update appears in research but the posting record stays stale | Report unreconciled records. Preserve the location restriction without automatically rejecting the company. |
| A synthetic demonstration runs successfully | Report technical behavior only; do not upgrade it to commercial proof or Rahul's independent competence. |
| Evidence is sufficient but no consequential unmet need survives challenge | Accept a reviewed no-build conclusion; do not manufacture a defect to fill the template. |

Use deterministic checks for parsing, identifiers, exact ownership, gate coverage, ordering and reproducible counts. Use evidence review for inference strength, source support, causality and company specificity. A model-based check is a fallible second judgment; preserve its reasons and counterevidence.

## 7. How to tell whether the process improved

Freeze the cases and expected outcomes before tuning the implementation. Report each result, the observed output and any disagreement about the expected answer. Known cases measure regression repair, not generalization.

Then apply the improved process to one company outside these fixtures, chosen before inspecting its results. Record which parts can be established publicly and which remain unknown. A fresh reviewer should assess that company without receiving the author's preferred diagnosis. Any newly discovered failure becomes a future test after the evaluation is recorded; do not change the test during the run and claim an unchanged evaluation passed.

Measure:

- Repeat failures among the known cases, including false rejection of acceptable bounded results.
- Unsupported definitive claims, unresolved current contradictions and wrong evidence ownership in the evaluated outputs.
- Missing required artifacts and gate items, incorrect rankings and broken dependency references.
- Source depth and access limits, with inspected sample items saved so another reviewer can repeat the check.
- Time, tool usage and repeat research caused by corrections, using actual records rather than guessed token or subscription conversions.

For the evaluated scope, completion requires the frozen cases to meet their expected outcomes, no unresolved material review finding, and an honest record of the fresh-company result. A failed fresh-company run means the process needs another scoped revision. One successful fresh company is evidence of transfer, not proof of universal reliability.

## 8. Suggested implementation order and boundaries

1. **Establish one executable contract.** Compare current rules, pipeline, manifest template, checker and known unresolved conflicts. Publish the exact input, output and completion requirements. Repair mismatches in the existing files rather than introducing another parallel rulebook.
2. **Make the known failures testable.** Save minimal synthetic fixtures and preserved real examples with expected results. Demonstrate which failures the current process detects and misses.
3. **Implement mechanical enforcement.** Gate coverage, stable identifiers, evidence ownership, deterministic ranking, role extraction validation and count reproduction. Keep semantic judgments explicit and reviewable.
4. **Implement revision reconciliation and semantic review.** Update dependent conclusions when evidence changes. Require causal fit, conditional wording and evidence-backed scope. Use one existing company, CaptivateIQ is a useful candidate, to exercise the complete flow.
5. **Evaluate transfer.** Run the frozen checks and the fresh-company evaluation. Report failures and limits before claiming improved reliability.

This is a proposed sequence for Rahul to give Claude. It does not authorize outreach, applications, spending, new accounts or production builds. Keep the Secfix execution sequence and current research-only limits. Preserve existing evidence and the full problem inventory; reclassification is not deletion. Rank problems by size and impact, keep difficulty separate, and assess Rahul's readiness from confirmed evidence.

Do not turn this task into more company collection before the process is tested. The deliverable is a working improvement with observed checks, one coherent current company document, and a report showing what passed and what remains open. A new methodology document by itself does not satisfy this brief.

## 9. What remains outside this review

The underlying reviews did not reopen every customer or competitor source, certify every application field or incident detail, or measure the demand dictionary's full recall. They reproduced selected main counts, inspected supporting records and reopened selected owning pages. The checker experiment tests structural acceptance only.

The causes suggested here, such as repeated information drifting across files and completion not being enforced, are process explanations supported by the observed outputs. They are not a diagnosis of model internals. The company facts and current source availability may change; consequential claims must be checked again in the owning source when implementation depends on them.

## 10. Suggested instruction Rahul can give Claude

> Read Work/job-hunt/research-quality-review.md and its linked review evidence. Treat it as the brief for improving our company-research process. Start by inspecting the current contract, pipelines, template and checker. Show which existing controls were bypassed, which are incomplete, and which conflict. Write the implementation plan, resolve only questions that need my choice, then implement within the workspace rules. Preserve my decisions and existing evidence. Demonstrate the known failures with tests, fix the process, reconcile one existing company end to end, and evaluate it on one company outside the test fixtures. Report observed passes, failures and limits. Do not call the workflow improved merely because the rules were rewritten or because the known cases passed.

## Implementation status after the interrupted correction session

Rahul chose one to three proposals or none and approved a smaller seven-step correction plan in Claude. Codex completed that interrupted plan: current-contract gate enforcement, targeted tests, consistent proposal wording, scoped CaptivateIQ/BetterContact/Nango/Blackwall repairs and review. Thirty-one checker cases passed, and independent review passed for the correction set. The wider acceptance programme, whole-company review and fresh-company evaluation remain open. See the [completion report](<../../archive/Building Archive/process-fixes-completion/completion-report.md>) and its review limits.
