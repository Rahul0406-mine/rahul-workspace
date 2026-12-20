# GTM pipeline: offer part (phase 1, steps 8 to 10)

## FIXED (only Rahul changes this section)
- Value map; microservices from the company, the industry, or a new slice, starting from the ICP; one lead magnet per group. (Rahul, Dec 19 foundation, as recorded in the GTM pipeline docs)
- OR10 The lead magnet gives the complete solution the buyer needs, so the buyer could do it themselves; the company sells the doing. OR11 Magnets can be for different stages of information. (Rahul, Dec 19, relayed; full table in SKILL.md)
- OR4 Mutually exclusive groups. OR5 Tag every claim as evidence or assumption. OR6 Gate between steps. (Rahul, Dec 19)
- Every document has a fixed section that only Rahul changes. (Rahul, Dec 19)

Step text below follows "GTM pipeline v2.1 (Dec 20)". Where they differ, the doc wins.

## Before you start
- Input groups come from the segment part's hand-over (`segment.md`, "Handing over to the offer part"), after Rahul approves its gate.
- A group is one lead unit plus up to 2 supporting units with the same actor and situation (Rahul, Q1, Dec 20). Only the lead unit sets the microservice and the lead magnet; supporting units add pains and gains to the value map only.
- Magnets (Rahul, Q6, Dec 20): one magnet per group now, at one awareness stage, with the complete method for one narrow outcome. A group gets a magnet for a second stage only after its first magnet passes its test in step 11.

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
- **Do:** take the groups from the segment part's hand-over: category mode, categories in the order it set, with Category 1 first; segment mode, one group per segment, led by its top-ranked unit. At most 6 groups, and at most 3 in the pilot (Rahul, Q7, Dec 20); the rest go to a backlog with their reason. Then, per group: the current alternative (from the alpha profile and the evidence) with its cost, time or risk; pain relievers; gain creators.
- **Output:** group definitions, backlog, one value map each.
- **Pass:** exclusive; each claim beats the current alternative.
- **On fail:** back to step 7, or research the alternative.
- For the pilot, time or risk evidence may stand in for cost, in the current alternative.

## Step 9. Microservice
- **Input:** value map.
- **Do:** choose from the group's lead unit only (supporting units never set the service), starting from the ICP. Company offer: when the client's existing offer already delivers the lead unit's outcome to that actor and situation without material scope changes. Industry offer: when a repeatable industry-specific delivery method already meets the lead unit's needs, with evidence. New slice: when neither does and a distinct, feasible service can be defined. For the option chosen, document the evidence of outcome fit, delivery capability, dependencies, economics, operational constraints and differentiation; reject an option that cannot meet the outcome or cannot be delivered reliably. State outcome, inputs, work, deliverable and exclusions. Test feasibility against required capabilities, dependencies, delivery effort, economics and operational constraints. Test distinctness against existing offers and alternatives: identify what is materially different and why the group needs a separate service. Record assumptions and unresolved feasibility questions. Do not present an unverified service as deliverable.
- **Output:** one microservice per group.
- **Pass:** solves that group's unit with a clear boundary.
- **On fail:** redesign or reject.
- The choice criteria above came from the ChatGPT audit of handoff-03 (bug R06) and are in the v2.1 doc's step 9 since Dec 20. They are operating criteria, not a decision of Rahul's.

## Step 10. Lead magnet and test cards
- **Input:** service, group.
- **Do:** full what and how for one narrow outcome at one awareness stage; the company sells the doing. One magnet per group for now (Q6). Run the free-resource audit and the AI walkthrough. Write test cards and kill criteria.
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
