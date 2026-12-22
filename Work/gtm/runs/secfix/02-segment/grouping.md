## FIXED (only Rahul changes this section)
- OR3 one method per run; OR4 mutually exclusive groups; OR8 an audience fitting more than one group becomes its own segment; Q4, Q7, Q9 as in `.claude/skills/gtm-pipeline/segment.md`. (Rahul, Dec 19 and Dec 20)
- Internal test only; do not even out counts. (Rahul, Dec 22)

# Secfix run 1: phase 2 segment part, steps 5 to 7 (method-only dry run, 2026-12-22)

Note: units, assumption register and ranking content of this dry run sit inside `02-segment/grouping.md` instead of `units.md`, `assumption-register.md` and `ranking.md` (deviation from `segment.md` outputs; to split when the step is run for real).

Scope status: this is a method-only dry run on saved research. It is not an approved move into phase 2. Rahul's phase 1 review and approval stay open. No company list, offer, outreach or later phase starts until he approves the gate. Hypothetical, no new research, nothing sent. Run by one Claude session; the two independent ranking runs were not done.
Rules applied (Rahul's, in `.claude/skills/gtm-pipeline/SKILL.md` and `segment.md`): OR3 one method per run; OR4 mutually exclusive groups; OR8 an audience fitting more than one group becomes its own segment; Q4 split by situation; Q7 at most 3 groups in the pilot; Q9 the E2 floor. Evidence grades use his scale E0 to E4 with a plain word beside each (see the ledger).

## Step 5: mode and groups
Mode: segment mode (OR3), with a boundary that is a buying situation, not a company size. The boundary is the one thing the research ties to a buyer action: whether the company holds the certificate (ISO 27001) and sells to enterprise buyers. The certificate means the one the buyer asks for (ISO 27001 in most saved stories; some of the 27 requests concern TISAX). A firm that holds ISO 27001 but is asked for another certificate counts as not holding the certificate it needs. Company size, language and industry are descriptors to test later; they are not boundaries because no saved source ties any of them to the pain. A NIS2 or DORA duty is used only to separate the overlap audience (OR8).
| Segment | Inclusion | Exclusion |
| --- | --- | --- |
| A certificate missing | Sells to enterprise buyers, does not yet hold the certificate | Holds the certificate; does not sell to enterprise buyers; has a NIS2 or DORA duty (that is the overlap audience) |
| B certificate held, reviews stall deals (unproven situation) | Sells to enterprise buyers, holds the certificate | No certificate yet; does not sell to enterprise buyers; has a NIS2 or DORA duty (that is the overlap audience) |
| Overlap audience: regulated suppliers | A company with a legal duty (NIS2 or DORA) that also fits A or B | Companies fitting only A or only B; banks and energy firms with their own duties (parked separately) |
Overlap test (OR8): an audience that fits A or B and also has a legal duty is removed from both and becomes its own segment. It has no evidence of spending or a workaround (L12), so it is parked. Review date: 2026-12-29 (proposed; Rahul confirms), or earlier if any real source appears. Banks and energy firms with their own duties are parked separately; their duties, buying process and in-house ability may differ from small suppliers, so they must not be merged into one group.
Coverage: companies that do not sell to enterprise buyers fit nowhere and are out of scope. A and B are exclusive by certificate status. Result: 2 groups run (A, B), 2 parked (regulated suppliers fitting A or B; banks and energy firms). Within the pilot limit of 3 (Q7).
Pilot scope: Rahul chose small, German-speaking companies first. That is a filter for the later company list, not part of A or B. Size and language are therefore unproven descriptors; no source shows either one tied to the pain.

## Step 6 and 7: units, grades, selection
Grades: E0 to E4 as in the ledger. Vendor-published or curated material is E1 at most (vendor cap). The relationship is the link between actor, situation, job, pain and gain, and needs its own evidence (`segment.md` step 6a).
| Unit | Job | Pain | Gain | Relationship | Result |
| --- | --- | --- | --- | --- | --- |
| A1 certificate missing, deal waits | E1 weak (L02, L16) | E1 weak (L02, L01) | E1 weak (L16, L04) | E1 weak: vendor-picked stories, size and language unchecked (L01) | below the E2 floor, assumption register |
| B1 certificate held, questionnaires stall deals | E1 weak (L11) | E1 weak: positioning only (L10a) | E1 weak: one story (L10b) | E0: no source ties this to a company type | below the E2 floor, assumption register |
| A2 certificate missing, onboarding effort | E1 weak (L09) | E1 weak (L09) | E1 weak (L08) | E0 | below the E2 floor, assumption register |
Pains not built into a unit: L05a (staff time remains) and L06a (price) are the best-supported pains at E2 but are about the category, not tied to A or B, so no unit is built on them; a unit would still fail the E2 floor on its other parts.
No unit reaches the E2 floor (E2 means several sources with limited independence). Nothing is selectable.

## Selection and ranking
Selection: none. A is the situation tested first and is not an evidence-selected lead group; Rahul's pilot filter (small, German-speaking) is for the later list. B is an unproven situation. The regulated overlap audience is parked.
Ranking: not done. Ranking needs two independent runs and these units are below the floor. The owner fallback in Q3 ("Provisional Category 1: evidence insufficient") is not applied, because the ranking runs have not happened. Open question for Rahul in the handoff.
Action evidence: the saved sample has 27 of 37 stated triggers naming a buyer, partner or tender request. 37 counts accounts with a stated trigger; 27 of 54 counts every account, with no stated reason as a no, which is only about half (`desk-test.md`). These are vendor-picked stories from three vendors. Company size, language and group were not checked. The count does not show willingness to buy, spending by A, or that A beats B. No valid A versus B action ranking exists.

## Assumption register
| Unit part | Grade | Evidence that would lift it |
| --- | --- | --- |
| Job, pain and gain of A1, B1, A2 | E1 weak | A second source from a different origin per part (E3 needs two independent origins). A confirmation must come from a different buyer or user organisation, describe the same job or pain, and show the relevant company traits. Record role, company fit, date, source origin, commercial interest and location. One account shows a problem exists; it does not show how common it is. Repeated comments from one thread, vendor-picked stories and interested consultants are not separate confirmations. |
| Relationship of A1 | E1 weak | same lift as the A1 job, pain and gain |
| Relationship of A2 | E0 | a source tying uncertified firms selling to enterprise buyers to onboarding effort |
| Relationship of B1 | E0 | a source tying a company type to stalled reviews |

## Open questions the research raised and this run did not settle
First certificate versus continuous compliance; direct regulation versus a customer's requirement; ISO 27001 versus TISAX, SOC 2, NIS2 and DORA; software versus expert services (hours, cost and margin unknown); small versus mid-market (win rates and loss reasons unknown); founder versus security or compliance buyer; questionnaires as a job separate from certification; spreadsheets, consultants and cheap tools as alternatives; AI tools lowering the value of basic policy work.

## Gate (stop here)
Stop for Rahul before any offer or list work. Which group goes first is his decision.
