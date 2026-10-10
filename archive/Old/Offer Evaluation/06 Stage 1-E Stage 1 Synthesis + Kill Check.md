---
type: stage
offer: "[[30 Agency AI Training]]"
stage: "1-E"
status: done
---
# 06 Stage 1-E Stage 1 Synthesis + Kill Check

Part of [[EVAL 06 Agency AI Training]]. Template: [[P1-E Stage 1 Synthesis + Kill Check]].

## Filled prompt

```text
You are a strict research judge. Below are four demand-research outputs for one offer. Synthesize and apply kill criteria. Do not soften.

VARIABLES:
OFFER: Role-specific AI training for marketing-agency teams: live workshops, per-role prompt libraries, adoption measurement, optional enablement retainer.
DIES IF (from Stage 0): [paste the 3 statements]

PASTED INPUTS:
[paste P1-A output]
[paste P1-B output]
[paste P1-C output]
[paste P1-D output]

TASK:
1. Score demand evidence: how many INDEPENDENT signals exist, and are any from the strong categories (job posts / marketplace purchases / paid-and-unhappy)?
2. Check each DIES IF statement against the evidence: TRIGGERED / NOT TRIGGERED / UNTESTED.
3. Kill rule: if demand exists ONLY in weak categories (surveys/venting) after all four scans → KILL.
4. SUB-TYPE CALL: from the sub-type tags across all four inputs, name which agency sub-type (paid media / SEO-content / creative / PR / full-service) shows the loudest demand — this becomes the vertical for Stage 2 onward. If the data can't separate them, say INCONCLUSIVE and recommend the cheapest tiebreaker.

OUTPUT FORMAT:
## Stage 1 — Demand verdict
| Signal | Category | Strength | Source ref |
### DIES IF check
| Statement | Status | Evidence |
### Sub-type call: [named sub-type + 2-sentence justification, or INCONCLUSIVE + tiebreaker]
### VERDICT: PASS / KILL / INCOMPLETE (what's missing)
[3-sentence justification max]

RULES: Judge only from pasted evidence. If inputs are thin, say INCOMPLETE — do not fill gaps from general knowledge.
```

## Answer

_Desk-run by Wony, 2026-07-14, judging only the four desk answers above._

## Stage 1 — Demand verdict
| Signal | Category | Strength | Source ref |
|---|---|---|---|
| Seat non-usage (35.8% conversion, 20–30% weekly use, 5% pilot expansion, $13M/yr waste example) | Paid-and-unhappy (STRONG category) | STRONG | 1-C #1–5 |
| "Weak training" named by buyers as adoption blocker | Paid-and-unhappy | STRONG | 1-C #5 |
| Upwork AI work +50% YoY; team training top-growing cluster | Marketplace (STRONG category) | MODERATE (no verbatim posts yet) | 1-B |
| 141K marketing-AI jobs / $116K salaries agencies can't pay | Job posts (substitution logic only) | WEAK-as-direct | 1-A |
| Community verbatims | Community | UNTESTED (manual pending) | 1-D |

### DIES IF check
| Statement | Status | Evidence |
|---|---|---|
| 1. Teardown probes <10% response (beginner-credibility) | UNTESTED | Stage 4 |
| 2. Buyers prefer free route even after seeing waste number | UNTESTED | Stage 4 |
| 3. No purchase confirmed at $2.5K–$7.5K band | NOT TRIGGERED so far | $5K/day standard rate + $2.5K–$25K program range published (Stage 3-A refs); buyer-side confirmation still pending |

### Sub-type call: **INCONCLUSIVE from desk.** Enterprise data skews Copilot/corporate; nothing separates paid-media vs SEO vs creative agencies yet. Cheapest tiebreaker: send the first 20 seat-waste teardowns split 5 per sub-type, compare reply rates (Stage 4-C doubles as the vertical test).

### VERDICT: **PASS (desk-confidence)** — demand evidence exists in two strong categories (paid-and-unhappy loud, marketplace momentum), not only weak ones, so the kill rule does not trigger. Confidence capped: zero buyer verbatims collected yet; 1-D manual mining and Stage 4 must confirm the pain at agency scale or this PASS downgrades.
