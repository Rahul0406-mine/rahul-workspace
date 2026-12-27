# GTM pipeline: lists and scoring part (phase 2, steps 2 and 3)

## FIXED (only Rahul changes this section)
- Phase 2 covers data sources, lists and scoring, infrastructure, deliverables and channels. (Rahul, Dec 19 foundation)
- OR3 One method per run. OR4 Mutually exclusive groups. OR5 Tag every claim as evidence or assumption. OR6 Gate between steps; Rahul approves each phase gate. (Rahul, Dec 19; full table in SKILL.md)
- Every document has a fixed section that only Rahul changes. (Rahul, Dec 19)

Step text below follows "GTM pipeline v2.1 (Dec 20)" plus its sections "Segment decisions (Dec 20)" and "Gate, test and list decisions (Dec 20)". Where they differ, the doc wins.

## Before you start
- Phase 2 starts only after Rahul approves the phase 1 gate and step 11 has recorded the lead Category 1 test result, whatever that result was. Tests of other groups may run alongside phase 2.
- Inputs: the approved groups and their specs (category boundaries or segment membership rules), the evidence ledger's trigger, event and date columns, step 11 observations, and the status labels. Phase 2 step 1 (triggers and data sources) is still run by hand from the doc; use its trigger and source spec per group if it exists.
- Groups carrying "provisional" keep that word on every list built from them.

## Rahul's decisions on this part (Dec 20)
| ID | Decision | What it means here |
|---|---|---|
| Q4 | Split by situation | An audience is a role plus a situation. A record joins the category whose situation it shows |
| N3 | Confirmed or inferred | "Confirmed": a dated, sourced, still-current signal of the group's situation. "Inferred": matches the role and company profile only, labelled. If a record shows two situations, confirmed beats inferred, then the higher-ranked category wins |
| N2 | Locked list | Step 11 test lists are set in a fixed order before outreach; every contact, reply, follow-up and swap is logged; only people on the list count |

## Outputs (in `Work/gtm/runs/<company>/02-segment/`, the existing folder for scoring rules and scored lists; each listed in `register.md`)
| File | Step |
|---|---|
| `lists-<group>.md` (or `.tsv`) | 2: companies and people per group, with provenance and assignment status |
| `qualification-rules-v<N>.md` | 3: fit and timing criteria, evidence requirements, scoring bands, missing-data treatment, written before any record is scored |
| `prioritised-<group>.md` | 3: scored records with the rules version used |
| `check.md` | one line per step's pass condition |

## Step 2. Lists
- **Input:** approved groups and specs, trigger and source spec per group.
- **Do:** find companies and people matching each group. Each record carries its source and the date it was found (provenance). Never invent a company or person fact.
- **Assign (Q4, N3):** each record goes to one group only.
  - Category mode: a record joins the category whose situation it shows. "Confirmed" needs a dated, sourced signal of that situation that is still current (judge recency the way the evidence ledger does). Example: a dated job post for a first compliance lead confirms "first SOC 2 audit under a deal deadline". A record that matches only the role and company profile is "inferred" and labelled so.
  - If a record shows two situations: confirmed beats inferred; between two of the same status, the higher-ranked category wins. Record the reason.
  - Segment mode: assign by the segment membership rules from step 5, with the same confirmed or inferred label for the situation.
  - Claude's note, not in v2.1: a record with no signal and no profile match stays unassigned and is not contacted.
- **Output:** company and contact lists per group, each record with source, date, group and status (confirmed or inferred).
- **Pass:** every record sourced and assigned to one group, with its status.
- **On fail:** repair or exclude.

## Step 3. Qualification
- **Input:** lists from step 2.
- **Do:** write the rules before scoring any record: fit criteria, timing criteria, evidence requirements, scoring bands, missing-data treatment. Version them (`qualification-rules-v1.md`).
  - Score fit and timing separately. Each score cites its evidence.
  - Unknown stays unknown, never zero or negative.
  - Records with too little information get an explicit "incomplete" status and are never ranked equal to fully qualified records.
  - Claude's note, not in v2.1: inferred records are scored like any other, but keep the "inferred" label next to their score. Scoring (this step) and eligibility for a step 11 test list are separate decisions: only confirmed records go on a test list, however they score.
  - Record the rules version used so another operator gets the same result.
- **Output:** prioritised lists.
- **Pass:** reproducible: another operator with the same rules version and records gets the same order.
- **On fail:** revise the rules (new version) or enrich the records.

## Step 11 test lists (locked list, N2)
Step 11 still runs by hand from the doc, but its test list is built from the same kind of records, so the rule lives here too:
- Only "confirmed" records go on a step 11 test list (the person's role, company profile and situation are checked before the conversation).
- Set the 15 qualified prospects per tested group in a fixed order before any outreach, and save the list as a version.
- Log every contact, reply, follow-up and swap: who, when, channel, outcome. Claude's note, not in v2.1: a swap is only to the next person on the same list, with the reason.
- Only people on the list count toward the three conversations. Someone met outside the list can be logged as a note, but does not count.

## Gate
Phase 2 has a closing gate after step 6; steps 4 to 6 still run by hand from the doc. After step 3, stop and give Rahul: list sizes per group (confirmed, inferred, incomplete, unassigned), the qualification rules version, and the top of each prioritised list.

## Still open around this part
- Phase 2 steps 1 and 4 to 6 and the phase 2 closing gate are not in the skill yet.
- None of these decisions has been tried in a run yet.

Source: "GTM pipeline v2.1 (Dec 20)" (https://claude.ai/artifact/EyLP6qXtHQWYVeki6dKNXu), section "Phase 2" and the two decision sections of Dec 20; Rahul's answers in the Duet task "Answer the GTM pipeline segment questions", Dec 20.
