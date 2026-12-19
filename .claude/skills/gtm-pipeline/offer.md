# GTM pipeline: offer part (phase 1, steps 8 to 10)

## FIXED (only Rahul changes this section)
- Value map; microservices from the company, the industry, or a new slice, starting from the ICP; one lead magnet per group. (Rahul, Dec 19 foundation, as recorded in the GTM pipeline docs)
- OR10 The lead magnet gives the complete solution the buyer needs, so the buyer could do it themselves; the company sells the doing. OR11 Magnets can be for different stages of information. (Rahul, Dec 19, relayed; full table in SKILL.md)
- OR4 Mutually exclusive groups. OR5 Tag every claim as evidence or assumption. OR6 Gate between steps. (Rahul, Dec 19)
- Every document has a fixed section that only Rahul changes. (Rahul, Dec 19)

Step text below follows "GTM pipeline v2.1 (Dec 20)". Where they differ, the doc wins.

## Before you start
- Input groups come from the segment part (steps 5 to 7), which is held until Rahul answers its questions. Until then this part runs only on groups Rahul names himself, or as a dry run on a group marked "provisional" on every file.
- Open questions that can change this part: Q1 (is a category one evidence-backed unit or a wider set of top jobs, pains and gains; a wider set changes steps 6 to 9 and makes one microservice per group harder) and Q6 (one magnet per group at one stage and one narrow outcome, versus per-stage magnets and a broader solution, which OR10 and OR11 allow). Say on the output which reading you used.

## Outputs (in `Work/gtm/runs/<company>/01-understand/`, each listed in `register.md`)
| File | Step |
|---|---|
| `groups.md` | 8: group definitions and backlog |
| `value-map.md` | 8: one value map per group |
| `services.md` | 9: one microservice per group, with feasibility and distinctness tests |
| `lead-magnets.md` | 10: one lead magnet per group, awareness stage, status |
| `magnet-audit-<group>.md` | 10: free-resource audit log |
| `magnet-walkthrough-<group>.md` | 10: AI walkthrough log |
| `test-cards.md` | 10: test cards and kill criteria |

## Step 8. Groups and value map
- **Input:** ranked units, alpha profile (from research step 2).
- **Do:** category mode: the top 5 or 6 ranked units become categories, in rank order; the rest go to a backlog with their reason. Segment mode: each segment from step 5 is a group, led by its top-ranked unit (at most 6 groups; bug H1 notes the doc does not repeat the limit here). Then, per group: the current alternative (from the alpha profile and the evidence) with its cost, time or risk; pain relievers; gain creators.
- **Output:** group definitions, backlog, one value map each.
- **Pass:** exclusive; each claim beats the current alternative.
- **On fail:** back to step 7, or research the alternative.
- For the pilot, time or risk evidence may stand in for cost, in the current alternative.

## Step 9. Microservice
- **Input:** value map.
- **Do:** select a company offer, an industry offer or a new slice using documented evidence of fit, starting from the ICP. State outcome, inputs, work, deliverable and exclusions. Test feasibility against required capabilities, dependencies, delivery effort, economics and operational constraints. Test distinctness against existing offers and alternatives: identify what is materially different and why the group needs a separate service. Record assumptions and unresolved feasibility questions. Do not present an unverified service as deliverable.
- **Output:** one microservice per group.
- **Pass:** solves that group's unit with a clear boundary.
- **On fail:** redesign or reject.
- Bug R06 is open: "documented evidence of fit" has no criteria yet. Write down which evidence you used and why it shows fit, so Rahul can judge it.

## Step 10. Lead magnet and test cards
- **Input:** service, group.
- **Do:** full what and how for one narrow outcome at one awareness stage; the company sells the doing. Run the free-resource audit and the AI walkthrough. Write test cards and kill criteria.
- **Output:** one lead magnet per group, audit log, walkthrough log, test cards, status.
- **Pass:** all checks pass.
- **On fail:** narrow, apply to a specific audience, or park the group.

### Free-resource audit
Write "A [audience] can [task] in [situation] using this". Search: task + step-by-step guide or playbook; task + free template or checklist; outcome + implementation guide. Two search engines, first 10 non-ad results each, up to 15 resources in detail, plus official, professional and vendor libraries. Log every query, engine, date and resource reviewed. Pass only if nothing free gives substantially the same complete method to the same audience and situation, and the magnet has a named, meaningful difference, not merely a different title, format or branding. If narrowed or applied to a specific audience, the revised magnet must still fit the group's membership rule or category boundary, solve the group's top-ranked job and address its top pain. Narrowing must not evade the free-resource comparison by changing the audience, situation or promised outcome without recording the resulting change in the group definition and obtaining gate approval.

Claude's note, not in v2.1: with only built-in web search available, run the queries through it and through one more engine reachable by web fetch, and log which engines were used. If two engines are not reachable, log that the audit used one and mark the audit "partial".

### AI walkthrough
A fresh AI session gets only the magnet and its assets, attempts the task and logs every point where it must guess, infer or use knowledge the magnet did not supply. Pass: it executes the promised task with no blocking gaps or hidden instructions; every non-blocking guess is fixed or listed as a limitation. Label: "AI walkthrough passed, not user-tested". Claude's note, not in v2.1: run it as a subagent with no other context (`model: "opus"`), given only the magnet files.

### Awareness stage
Unaware, problem-aware, solution-aware, product-aware or most-aware. No evidence: "problem-aware, assumed, unverified".

### Test cards
One card per hypothesis: hypothesis, test type, participants, procedure, success, failure and kill criteria. Compliments never count; no claim beyond evidence. The tests themselves run in step 11 (not in this skill yet): three qualified conversations about past behaviour per group, Category 1 first, with the thresholds in the v2.1 doc.

## Three ways this can still give a confident wrong magnet (check each)
| Failure | Check |
|---|---|
| Vendor stories repeat one narrow problem and look corroborated | Source-origin audit; vendor-published or curated evidence caps at E1; keep vendor-picked evidence apart from independent |
| Job, pain and gain are each plausible but not the same actor's | Relationship evidence names the same actor and situation, else split or provisional |
| Magnet is complete but nobody cares, or wrong awareness stage | Compare the promise with observed behaviour; Category 1 problem test in step 11 |

## Gate
After step 10, prepare the gate pack for Rahul (up to two pages, with links to the files): market and ICP, evidence grades and source count, kept and dropped units with reason codes, ranking and reasons, groups, value maps, services, magnets and audit results, test cards, open decisions. Rahul approves, approves with conditions, or rejects named steps; record it in `gate.md` (approver, date, decision, conditions with owner, check and due step, rejected steps, reason; one line per group: grade, status label, open conditions). No phase 2 without approval.
