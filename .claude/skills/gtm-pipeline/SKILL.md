---
name: gtm-pipeline
description: Run Rahul's GTM pipeline (v2.1, Dec 20) for one company, part by part. Built parts are research (market, alpha, ICP, evidence ledger, jobs, pains and gains), segment (grouping mode, units and grades, select and rank), offer (value map, microservice, lead magnet and test cards) and lists-and-scoring. Lists-and-scoring (phase 2 lists and qualification) is built too. Use when Rahul asks to run the GTM pipeline, research a company's market or ICP, or build a value map, service or lead magnet.
---

# GTM pipeline

## FIXED (only Rahul changes this section)
Copied word for word from the FIXED section of "GTM pipeline v2.1 (Dec 20)" (https://claude.ai/artifact/EyLP6qXtHQWYVeki6dKNXu), which copies handoff-02 section 3. Item W1 (the pipeline framework) is the only work item; all rules apply to it. "Relayed" means recorded by an auditor, not verbatim unless in quotes.

| ID | Rule | Reason | Source | Recorded in | Date |
|---|---|---|---|---|---|
| OR1 | Analyse, don't list. Every output is a judgement backed by evidence, not a collection of findings. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR2 | Keep it small. At most 5 to 6 categories or segments per run. Each holds only its top jobs, pains and gains. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR3 | One method per run. Either category-wise or segment-wise. Never both, never cross-linked. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR4 | Mutually exclusive groups. No pain, gain, job or audience appears in two groups. If something seems to belong to two, the grouping is wrong, or the audience becomes its own segment. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR5 | Tag every claim as evidence (with its source) or assumption. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR6 | Gate between steps. A step's check must pass before the next step starts. Rahul approves each phase gate. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR7 | Important outputs live in artifacts, not loose files. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR8 | An audience that fits more than one group is removed from both and becomes its own segment; never assign it arbitrarily | reason not given | relayed: "explicitly stated rule" (auditor wording) | round 0 audit | 2026-12-19 |
| OR9 | Categorisation is about identifying the most important items, "not about relating"; category 1 is the most important | reason not given | relayed, partial quote | round 0 audit, departures table | 2026-12-19 |
| OR10 | The lead magnet gives the complete solution the buyer needs | so the buyer could do it themselves; the company sells the doing (base pipeline) | relayed; base pipeline step 8 | round 0 audit; pipeline doc | 2026-12-19 |
| OR11 | Magnets can be for different stages of information | reason not given | relayed | round 0 audit, departures table | 2026-12-19 |

Also: every document written for Rahul has a fixed section that only Rahul changes. (Rahul, Dec 19)

## Status of the parts (Dec 20)
| Part | v2.1 steps | File | Status |
|---|---|---|---|
| Research | Phase 1 steps 1 to 4 | `research.md` | Built |
| Segment | Phase 1 steps 5 to 7 | `segment.md` | Built on Rahul's Dec 20 answers to Q1, Q2, Q3, Q4, Q5, Q7, Q9 (closes bug N1) |
| Offer | Phase 1 steps 8 to 10 | `offer.md` | Built (groups come from the segment part's hand-over; Q6 answered Dec 20) |
| Lists and scoring | Phase 2 steps 2 and 3 | `lists-and-scoring.md` | Built on Rahul's Dec 20 answers to Q4, N3 and N2 |

Not in the skill yet, run from the v2.1 doc by hand: the phase 1 gate and step 11 first tests (see "Step 11 checklist" below), phase 2 steps 1 and 4 to 6, and the phase 2 closing gate. Phase 3 (reporting) stays parked. Rahul's Dec 20 answers for those: Q10, the lead segment is the one where he can line up 15 qualified people fastest (ties: stronger action evidence); N2, step 11 test lists are locked (see `lists-and-scoring.md`).

Note for Rahul: the v2.1 doc says "Skills: Build none until the manual pilot shows which rules hold." This skill was built on Dec 20 on his yes to building the research and offer parts now. It is the written procedure for running the manual pilot, not an automation; each part still stops at its check.

## Step 11 checklist (first tests, run by hand from the v2.1 doc)
Step 11 has no part file yet. Its rules sit in the doc's "Gate and step 11" section and in three part files; this list points to each, so none is missed. It adds no rule of its own.
1. Rahul has approved the phase 1 gate (`offer.md` "Gate"; record in `gate.md`).
2. Pick the groups to test, Category 1 first. Segment mode: the lead segment is the one where Rahul can line up 15 qualified people fastest; ties go to stronger action evidence in its Category 1; record it on the gate sheet (Q10).
3. Build the locked list: 15 confirmed records per tested group (role, company profile and situation checked before the conversation), in a fixed order, saved as a version before any outreach (`lists-and-scoring.md`, "Step 11 test lists").
4. One manual channel; a second only for the no-reply rule.
5. Run three qualified conversations about past behaviour per tested group. Log every contact, reply, follow-up and swap; only people on the list count.
6. Apply the thresholds in the doc's "Tests after phase 1": kill or redefine, inconclusive, signal only, problem-tested, or "inaccessible, untested" (with its recovery steps and a review date).
7. Update the status labels with n (`problem-tested (n=3)`), add each result, trigger, date and channel to the ledger, and use the test cards from `offer.md`.
8. Where a result contradicts an earlier decision, reopen that named step, revise it, repeat its checks and get approval at the gate before relying on it.
9. Phase 2 starts only after the lead Category 1 result is recorded, whatever it is. A provisional Category 1 stays provisional.

## How to run
1. Read this file, then the part file for the step you are on. Read the v2.1 doc if a step's wording here seems to differ from it; the doc wins, and the difference is a bug to log.
2. One run per company: `Work/gtm/runs/<company>/`. Research and offer outputs go in `01-understand/` (the existing 4-phase layout in `Work/gtm/CONTEXT.md`); its `check.md` starts with `pass` or `fail: <why>`, and only Rahul's approval turns it to `pass`.
3. Every output is a named, versioned file listed in `runs/<company>/register.md` (name, purpose, version, location, owner, date, upstream inputs). Never overwrite an input; write a new version (`ledger-v2.md`). Working notes may be temporary; decisions, evidence, specifications, tests and approvals are kept.
4. Gate between steps (OR6): a step's pass condition must hold before the next starts. On fail, do what the step's "On fail" says. Rahul approves each phase gate. Named exceptions (Rahul, Q11, Dec 20): an unresolved alpha (research step 2), a partly supported unit (step 6) and a Category 1 below the evidence bar (step 7) go on marked provisional and show on the gate sheet; every other failed check stops the run. OR6's own wording is Rahul's to change; a proposed rewording is in the v2.1 doc.
5. Runs are hypothetical unless the company says otherwise. Label them. Never invent a company fact. Nothing is sent to anyone without Rahul.
6. Subagents: `model: "opus"`, at most 4 at a time. Audits of a run use the handoff-audit skill (`Work/gtm/runs/<company>/handoffs/` or `Work/gtm/runs/pipeline/handoffs/` for the framework itself).

## Rules that hold everywhere (from v2.1)
- Analyse, do not list. Keep evidence apart from interpretation. Never invent a company fact.
- One grouping method per run: category or segment. Groups are exclusive: no unit sits in two groups. Each job, pain and gain statement names its actor and situation, so a shared broad theme is not a shared item.
- Evidence grades: E0 unsupported (excluded); E1 one indirect or vendor source; E2 several sources with limited independence; E3 at least two independent source origins; E4 direct customer evidence of a specific situation and actual behaviour, from a customer source the vendor did not pick or edit (own interview, unsolicited review, public forum).
- Vendor cap: anything the vendor published or curated (case studies, customer stories, testimonials, quotes it chose) caps at E1, whatever its content and however many pages repeat it.
- Independence: copies, quotes or summaries of one observation count as one source. Unknown independence does not count.
- Provisional is never a validated priority. A provisional unit, group or Category 1 carries the word "provisional" on every artifact built from it: value map, service, magnet, test cards, gate sheet and phase 2 lists.
- A run may contain at most 6 groups; fewer are fine; never merge unrelated items to reach a number. The first real run (the pilot) builds at most 3 groups. (Rahul, Q7, Dec 20)

## Open points that touch the built parts
- OR7 says important outputs live in artifacts. Rahul's later rule (Dec 19, late) says artifacts are not a knowledge base, only reusable templates, reference consulted again and again, or visuals. This skill reads "artifact" in v2.1 as a named, versioned file in the run folder listed in the register, not a claude.ai artifact. Rahul to confirm.
- Since Dec 20 (after the ChatGPT audit of handoff-03) the v2.1 doc has Rahul's answers written into its steps, and step 9 has criteria for the offer type (R06). Still open: R19 (relabel the Secfix desk test as a preliminary signal), outside the framework text. See the doc's "Bug status" and `Work/gtm/runs/pipeline/handoffs/handoff-04.md`.
- Audits (Rahul, Q8, Dec 20): desk audits of the framework stop; the manual pilot starts now. Audit only what the pilot breaks, with the handoff-audit skill.
