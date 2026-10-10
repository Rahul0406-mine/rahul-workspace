---
type: stage
offer: "[[30 Agency AI Training]]"
stage: "2-C"
status: done
---
# 06 Stage 2-C Graveyard Scan

Part of [[EVAL 06 Agency AI Training]]. Template: [[P2-C Graveyard Scan]].

## Filled prompt

```text
You are a researcher looking for people who TRIED this business and quit — the cheapest education available.

VARIABLES:
OFFER/LANE: AI training / AI enablement for marketing agencies (include close-adjacent: corporate AI training, prompt-engineering courses/workshops for teams).

TASK:
Search for post-mortems, "why I shut down my X", "quit training/consulting", failed-startup writeups, Reddit threads by ex-operators of this exact lane. Pay special attention to the known failure mode of training businesses: one-shot revenue, no recurrence — did that kill them? For each: who, what they ran, why it died (their words), date, URL.

OUTPUT FORMAT:
## Stage 2C — Graveyard
| # | Who | What they ran | Cause of death (verbatim where possible) | Date | URL |
### Pattern
Recurring cause across failures: [one line]
Structural or execution? [structural = the market kills everyone the same way; execution = they made fixable mistakes — say which and why]

RULES: Real cases only. If none found, say so — absence of a graveyard in a young lane is normal; in an old lane it's information.
```

## Answer

_Desk-run by Wony, 2026-07-14._

## Stage 2C — Graveyard
| # | Who | What they ran | Cause of death | Date | URL |
|---|---|---|---|---|---|
| — | NOT FOUND | Post-mortem search for failed AI training/consulting businesses returned no named cases | — | — | — |

### Pattern
Recurring cause across failures: no data — lane too young for a public graveyard (gen-AI corporate training is ~3 years old).
Structural or execution? UNKNOWN. Known structural risk to carry manually: **training is one-shot revenue** — the classic trainer treadmill (sell every month forever) kills solos who never attach a retainer. No named body found, but price the risk in Stage 3-B (retainer-attach scenario) — done.
