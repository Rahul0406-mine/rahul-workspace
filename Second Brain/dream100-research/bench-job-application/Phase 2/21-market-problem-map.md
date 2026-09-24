# BENCH — Market-Problem Map

**Source: repo `collecting-intelligence` Task 2 + Notion AI Prompt "Conducting a Market-Problem Map Analysis to Identify the Best Go-to-Market Segment" (`a3bc9add...`).** Pure synthesis of `03/03b-problem-space.md` (rows) × `04-beachhead-candidates.md` (columns, plus its 2 "not recommended" segments added back in as contrast columns) — no new research. Scoring dimensions per the Miro template checked in `09`: Level of Pain, Ease of Sell, Implementation Ease (1-10 each), Total.

**This independently re-derives the beachhead ranking with numbers instead of narrative — directly addresses the audit's (`20`) flagged weakness that `04`'s justification bullets were thin. If the numbers land on the same top segment, that's real corroboration, not restated reasoning.**

## Matrix

| Problem | DACH Startups | AI Dev-Tool/Agent Startups | AI-Native Agencies | Enterprise Platform Teams *(not recommended)* | Solo/Indie Builders *(not recommended)* |
|---|---|---|---|---|---|
| **P1: Don't know what "good" means** | 9 / 8 / 8 = **25** | 10 / 6 / 9 = **25** | 6 / 6 / 6 = 18 | 7 / 2 / 2 = 11 | 7 / 7 / 3 = 17 |
| **P2: Guesswork on model/prompt choice** | 6 / 7 / 7 = 20 | 7 / 5 / 8 = 20 | 5 / 5 / 6 = 16 | — | — |
| **P3: Failures caught late** | 8 / 7 / 7 = 22 | 9 / 5 / 8 = 22 | 5 / 5 / 6 = 16 | — | — |
| **P4: Overpaying on model cost** | 7 / 7 / 8 = 22 | 6 / 5 / 8 = 19 | 5 / 6 / 6 = 17 | — | — |
| **P5: Can't evidence quality to stakeholders** | 4 / 5 / 6 = 15 | 5 / 4 / 6 = 15 | 8 / 6 / 6 = **20** | 8 / 2 / 2 = 12 | — |
| **P6: Undiagnosed failure $ cost** | 6 / 6 / 6 = 18 | 6 / 4 / 6 = 16 | 5 / 5 / 5 = 15 | — | — |

*(Scores = Level of Pain / Ease of Sell / Implementation Ease. Enterprise and Solo rows scored only on their most-relevant problem to keep this focused — the point is confirming/killing the segment, not exhaustively scoring problems that were already ruled out narratively in `04`.)*

## Good candidates for go-to-market (score ≥ 22)

**DACH Startups × P1 (25)** and **AI Dev-Tool Startups × P1 (25)** — tied highest, both on the same problem. DACH wins the beachhead pick specifically on **Ease of Sell** (8 vs 6 — the warm founder network from `11-ope-canvas-adapted.md`), not on pain intensity (AI Dev-Tool startups actually score higher pain, 10 vs 9, matching `04`'s own note that segment 2 has "the strongest need-fit"). This is the quantitative version of `04`'s qualitative call: **DACH wins on reachability, not on need** — worth stating that precisely in the eventual playbook rather than implying DACH is simply "the best" across the board.

## What the numbers confirm about the "not recommended" segments

- **Enterprise Platform Teams:** P1 pain is real (7) but Ease of Sell and Implementation Ease both collapse to 2 — the SOC2/HIPAA/GDPR gap from the SWOT isn't just a narrative concern, it mathematically kills this segment regardless of pain intensity.
- **Solo/Indie Builders:** Ease of Sell is actually the highest of any segment (7 — easy to reach via communities) but Implementation Ease collapses to 3 — confirms `04`'s "wrong economics" call quantitatively: reachability was never the problem here, willingness/ability to pay was.

## Implication for the 90-Day Plan

`16-90-day-gtm-plan.md`'s Week 3 interviews should prioritize testing **P1 specifically** with DACH prospects first (highest, most tied score) — if P1 doesn't validate in real interviews, the whole beachhead ranking needs revisiting, not just the messaging.
