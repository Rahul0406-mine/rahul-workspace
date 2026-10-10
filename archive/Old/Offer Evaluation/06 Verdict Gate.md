---
type: stage
offer: "[[30 Agency AI Training]]"
stage: "final"
status: pending
---
# 06 Verdict Gate

Part of [[EVAL 06 Agency AI Training]]. Template: [[P6 Verdict Gate - Scorecard + Decision]].

## Filled prompt

```text
You are the decision judge. Everything below is the complete evidence file for one offer. Produce the final verdict. You do not get to hedge.

VARIABLES:
OFFER: Role-specific AI training for marketing-agency teams: live workshops, per-role prompt libraries, adoption measurement, optional enablement retainer.
RUNWAY: [RAHUL: fill - months]
DIES IF (Stage 0): [paste]

PASTED INPUTS:
[paste P1-E, P2-D, P3-D, P4-E, P5-B verdict outputs]

TASK:
1. Fill the scorecard. Every score must cite pasted evidence — a score without a citation is invalid.
| Dimension | Weight | Score 1–5 | Evidence cited |
| Demand strength | 25% | | |
| Supply gap credibility | 15% | | |
| Economics + speed | 25% | | |
| Buyer-reality confirmation | 25% | | |
| Delivery feasibility + energy | 10% | | |
2. Apply rules: weighted >=4.0 AND no dimension <=2 → COMMIT. 3.0–4.0 → PARK with a named re-entry condition. <3.0 or any stage KILL → KILLED.
3. If COMMIT: draft the 90-day contract — offer/buyer/price/channel locked; the only 2 valid switch triggers; 5 weekly numbers to track.
4. If PARK: one sentence: "revisit if/when ___."
5. If KILLED: one paragraph why, written so future-me stops re-arguing it.

OUTPUT FORMAT:
## VERDICT — Agency AI Training — [date]
### Scorecard
[table]
### Weighted score: __ → COMMIT / PARK / KILLED
### [Contract / Park condition / Kill paragraph]
### DR-ledger entry (2 lines, ready to paste into 06-Decision-Records.md)

RULES: Any stage verdict of INCOMPLETE in the inputs → the only allowed output is "GATE NOT READY — complete Stage __ first." Mood, sunk cost, and excitement are not evidence. If both offers in this round score PARK-or-better, apply the forced-pick rule: output a constrained COMMIT (60 days, halved targets, same lock rules) for the higher score — an evaluation round may not end with zero commitments.
```

## Answer

_Paste agent output verbatim here. NOT FOUND is a valid answer._
