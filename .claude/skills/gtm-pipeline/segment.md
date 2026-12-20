# GTM pipeline: segment part (phase 1, steps 5 to 7)

## FIXED (only Rahul changes this section)
- OR2 Keep it small: at most 5 to 6 categories or segments per run. OR3 One method per run, never both, never cross-linked. OR4 Mutually exclusive groups. OR8 An audience that fits more than one group becomes its own segment. OR9 Categorisation identifies the most important items, "not about relating"; category 1 is the most important. (Rahul, Dec 19; full table in SKILL.md)
- Every document has a fixed section that only Rahul changes. (Rahul, Dec 19)

Step text below follows "GTM pipeline v2.1 (Dec 20)" plus its section "Segment decisions (Dec 20)". Where they differ, the doc wins.

## Rahul's decisions on this part (Dec 20)
Rahul picked these on 2026-12-20, one question at a time. They were the seven open questions that held this part. They are applied in the steps below.
| Q | Decision | What it means here |
|---|---|---|
| Q1 | Lead unit plus support | A category is one lead unit plus up to 2 supporting units with the same actor and situation. Only the lead unit sets the microservice and the lead magnet. Supporting units add pains and gains to the value map only |
| Q2 | Action first | Pairwise order: action motivation, then impact, then recurrence |
| Q3 | Bar plus fallback | Category 1 needs E3 or E4 on job, pain, gain and the relationship; if none qualifies, rank 1 goes on as "Provisional Category 1: evidence insufficient" |
| Q4 | Split by situation | An audience is a role plus a situation. The same role may appear in two categories only when each category is a different situation. OR4 stays as written |
| Q5 | Research if buying signs | An overlap audience too thin for a unit gets one focused research pass only if it already shows spend or a workaround; otherwise it is parked with a review date |
| Q7 | Ceiling of 6, at most 3 in the pilot | At most 6 groups per run (OR2 as a ceiling, never padded). The first real run builds at most 3 groups |
| Q9 | E2 floor | Every part (job, pain, gain) and the relationship need E2 or better to be selected. A conflicted part takes the lower grade and the flag "conflicted". Below E2 goes to the assumption register |

## Outputs (in `Work/gtm/runs/<company>/01-understand/`, each listed in `register.md`)
| File | Step |
|---|---|
| `grouping.md` | 5: mode and reason; segment mode: segments with inclusion and exclusion rules, overlap test, parked and deferred audiences |
| `units.md` | 6: candidate units, a grade per part and for the relationship, vendor cap applied |
| `assumption-register.md` | 7: units and parts below the E2 floor, with what evidence would lift them |
| `ranking.md` | 7: kept and dropped units with reason codes, both comparison ledgers, ranks or tiers, ties, run disagreements, unknowns, Category 1 status |
| `check.md` | add one line per step's pass condition |

## Step 5. Choose grouping mode and boundaries
- **Input:** refined ICP (research step 2), atomic statements (research step 4).
- **Do:** choose one mode for the whole run (OR3).
  - Category mode: the same role and buying context, with several opportunities. An audience means a role plus a situation (Q4). Two categories may share a role only when their situations differ. Example: "CTO, first SOC 2 audit under a deal deadline" and "CTO, renewing SOC 2 with a new auditor" can be two categories.
  - Segment mode: audiences differ in company, situation, roles or buying context, and the difference changes what matters, delivery or reach. Write exclusive membership rules (inclusion and exclusion) now, before any unit is built.
- **Overlap rule (segment mode, OR8):** an audience that fits two segments is removed from both and becomes its own segment. If that segment cannot support a unit (step 6), look at its evidence first (Q5):
  - It shows action (existing spend, a workaround, hiring, a tool purchase, a consultant, a documented attempt to solve it): run one focused research pass on it (back to research steps 3 and 4 for this audience only), then try step 6 again. Record the pass, its sources and the result.
  - It shows no action, or the pass still cannot support a unit: park it, with the reason and a review date.
  - A rescued segment counts toward the group limit below.
- **Group limit (Q7, OR2):** at most 6 groups per run, fewer are fine, never merge unrelated items to reach a number. The first real run (the pilot) builds at most 3 groups. If more defensible segments emerge than the limit allows, record the rest as deferred with their reason, and stop for Rahul to approve which go into this run.
- **Output:** mode and reason; segment mode: segments with inclusion and exclusion rules, overlap test, research passes, parked and deferred audiences.
- **Pass:** one mode, with reasons; segment mode: every statement's actor fits one segment, or is parked or deferred.
- **On fail:** more research; never pick at random.

## Step 6. Build and grade units
- **Input:** step 4 statements, step 5 boundaries.
- **6a build:** one unit = one actor, one situation, one job, its top pain, its top gain. The relationship between them needs its own evidence. Segment mode: build units inside each segment. Each unit cites its ledger IDs.
- **6b grade:** E0 to E4 for each part (job, pain, gain) and for the relationship, vendor cap applied (vendor-published or curated material is E1 at most). Where sources conflict on a part, give that part the lower grade, flag it "conflicted" and list both sides (Q9).
- **Output:** candidate units with a grade per part and for the relationship.
- **Pass:** every part and the relationship has a traceable grade (E1 or better), each citing its evidence. Passing step 6 does not make a unit selectable: the E2 floor in step 7 decides that.
- **On fail:** split the unit, or mark it provisional.

## Step 7. Select and rank
- **Input:** graded units.
- **Select:**
  - Deduplicate. Drop out-of-scope, vague and compound units.
  - E2 floor (Q9): a unit is selectable only if its job, pain, gain and relationship are each E2 or better. Any part below E2 sends the unit to `assumption-register.md`, with the part, its grade and what evidence would lift it. It comes back when a second source arrives.
  - Cap: at most 10 units per run in category mode, at most 10 per segment in segment mode. Choose by distinct situation and fit with the ICP, never by mention count.
  - Give each kept, dropped or deferred unit a short written reason code; the codes show on the gate sheet.
- **Rank, in pairs (Q2):** action motivation first, then impact, then recurrence. Move to the next criterion only when the evidence does not distinguish the two units on the one before.

| Criterion | Counts as evidence |
|---|---|
| Action motivation | Existing spending, a workaround, hiring, a tool purchase, an external consultant or a documented attempt to solve the problem |
| Impact | Cost, time or risk to the named actor: documented lost opportunity, operational interruption, material risk, cost or substantial effort |
| Recurrence | How often the situation occurs for the actor: repeated instances within a defined period, repeated occurrences across independent customer accounts, or a recurring operational process. Never the number of mentions in the corpus |

- Each comparison records: criterion, evidence IDs, what A shows against B, actor and situation, confidence. "This seems more severe" fails. Missing evidence is "unknown", not low. Never break a tie by input order, source count or AI preference.
- Two independent runs on the same candidates, evidence and written criteria. The second run is a fresh AI session (a new subagent) that does not see the first run's ranking or conclusions, with the candidates in a changed order. Keep both comparison ledgers.
- Use a deterministic comparison sort whose output does not depend on input order. Cycles (A over B, B over C, C over A) and disagreements between the two runs are ties. Never average the runs or take a majority. Unresolved ties stay in one tier; if ties remain, report tiers. If a tier crosses a group cut, the gate decides.
- Segment mode: rank inside each segment only. Rankings are not compared across segments.
- Rahul checks evidence citations and records unresolved comparisons.
- **Category 1 (Q3):** the highest-ranked unit with E3 or E4 on job, pain, gain and the relationship. In segment mode this holds per segment. If none qualifies, rank 1 goes forward labelled "Provisional Category 1: evidence insufficient", keeping its grades and what evidence is missing; the run continues. Never manufacture one, and never present a provisional one as a validated priority.
- **Provisional labels:** every selected unit with any part below E3 carries "provisional" on everything built from it (value map, service, magnet, test cards, gate sheet, phase 2 lists).
- **Output:** ranked units or tiers, both comparison ledgers, reason codes, ties, unknowns, run disagreements, assumption register, Category 1 status.
- **Pass:** every comparison cites evidence; order does not depend on input order; the E2 floor and the Category 1 rule held.
- **On fail:** keep ties; back to step 4 or 6.

## Handing over to the offer part (step 8)
How the ranked units become groups, so `offer.md` gets the same groups every time:
- **Category mode (Q1, Q4):** walk the ranked list from the top, with Category 1 placed first. A unit whose actor and situation no category has yet opens a new category as its lead unit. A unit with the same actor and situation as an existing category becomes one of its supporting units, up to 2; any further one goes to the backlog with its reason. Stop opening categories at the group limit (3 in the pilot, 6 after); the rest go to the backlog. A tie tier that crosses the cut goes to the gate.
- **Segment mode:** each segment from step 5 is a group, led by its top-ranked unit (its Category 1). Supporting units follow the same rule: same actor and situation as the lead, up to 2.
- In both modes only the lead unit sets the microservice and the lead magnet. Supporting units add pains and gains to that group's value map only. No job, pain or gain appears in two groups (OR4).

## Gate before the offer part
Add to `check.md` one line per pass condition above, with evidence. Then stop and give Rahul: the mode and why, the groups (lead and supporting units, with grades), Category 1 and whether it is provisional, what went to the assumption register, what was parked or deferred, and the tie tiers. Start the offer part only after he approves.

## Still open around this part
- Q11 (Rahul, Dec 20): only named failed checks go on, marked provisional. In this part that is a partly supported unit (step 6) and a Category 1 below the evidence bar (step 7). Every other failed check stops the run.
- Q10 (Rahul, Dec 20): in segment mode, the lead segment for the first test is the one where Rahul can line up 15 qualified people fastest; ties go to stronger action evidence in its Category 1. Record it on the gate sheet.
- How records join categories in phase 2 (bug N3) is in `lists-and-scoring.md`.
- None of these decisions has been tried in a run yet.

Source: "GTM pipeline v2.1 (Dec 20)" (https://claude.ai/artifact/EyLP6qXtHQWYVeki6dKNXu), steps 5 to 7, "Fixed checks inside phase 1" and "Segment decisions (Dec 20)"; Rahul's answers in the Duet task "Answer the GTM pipeline segment questions", Dec 20.
