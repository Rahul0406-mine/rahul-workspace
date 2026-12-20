# GTM pipeline: lists and scoring part (phase 2, steps 2 and 3): HELD

## FIXED (only Rahul changes this section)
- Phase 2 covers data sources, lists and scoring, infrastructure, deliverables and channels. (Rahul, Dec 19 foundation)
- OR3 One method per run. OR4 Mutually exclusive groups. OR5 Tag every claim as evidence or assumption. OR6 Gate between steps; Rahul approves each phase gate. (Rahul, Dec 19; full table in SKILL.md)
- Every document has a fixed section that only Rahul changes. (Rahul, Dec 19)

## Status: held, do not build or run from this file
Step 2 (lists: companies and people matching each group, with provenance, each record in one group) and step 3 (qualification: fit and timing criteria, evidence requirements, scoring bands and missing-data treatment, written before any record is scored) depend on how a record is matched to a group. That rule does not exist yet. This file gets written once the points below are settled. Phase 2 also needs Rahul's approval of the phase 1 gate and a recorded step 11 test of the lead Category 1 first.

## What holds it
| ID | Open point | What changes with the answer |
|---|---|---|
| N3 (major bug) | No evidence or tie rule for deciding whether a phase 2 record matches a category; category mode has no membership rule | Step 2's assignment and step 3's scoring both need this rule |
| Q4 (answered Dec 20) | Rahul chose "split by situation": an audience is a role plus a situation, so a record joins the category whose situation it shows, or the higher-ranked one if it shows two | Gives step 2 its membership rule; the evidence a record needs to show a situation is still part of N3 |
| N2 (minor bug) | Nothing links the three test conversations to the list of 15 qualified prospects or records substitutions | Affects how step 11's test list feeds the phase 2 lists |

What v2.1 already fixes for step 3, to keep when this file is written: score fit and timing separately; each score cites its evidence; unknown stays unknown, never zero or negative; records with too little information get an explicit incomplete status; record the rules and version used so another operator gets the same result.

Source: "GTM pipeline v2.1 (Dec 20)", sections "Phase 2", "Open bugs" and "Decisions waiting on Rahul".
