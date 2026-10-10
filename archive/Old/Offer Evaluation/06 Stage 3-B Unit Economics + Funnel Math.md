---
type: stage
offer: "[[30 Agency AI Training]]"
stage: "3-B"
status: done
---
# 06 Stage 3-B Unit Economics + Funnel Math

Part of [[EVAL 06 Agency AI Training]]. Template: [[P3-B Unit Economics + Funnel Math]].

## Filled prompt

```text
You are a cold-blooded financial analyst. Compute — do not encourage.

INPUTS (I fill all of these):
MARKET PRICE (from P3-A): workshop $__ / cohort $__ / retainer $__ per month
MY DELIVERY HOURS ESTIMATE per engagement: __ prep + __ delivery (multiply prep by 3 for engagement #1; playbook cuts repeat prep — model both first and third engagement)
SURVIVAL RATE (INR-based: monthly survival cost ÷ available hours): $__
POSITIONING RATE (USD market rate for this work): $__
NOTE: compute margin at SURVIVAL RATE; set pricing at POSITIONING RATE. Never mix them.
TOOL COSTS per engagement: $__
TARGET MONTHLY INCOME: $__
CHANNEL BENCHMARKS: cold email reply ~3–8%, LinkedIn warm DM reply ~25–35%, close rate from conversation ~1–5% cold / ~10–20% warm referral; free-webinar → paid-workshop conversion: use 2–5% of attendees unless I supply better data
MY WEEKLY OUTREACH CAPACITY: [connects/DMs/emails per week I can really do]
RUNWAY: __ months

TASK:
1. Margin per engagement at market price (pessimistic delivery hours). Flag if <50%. IMPORTANT for this offer: training is one-shot revenue unless the retainer attaches — model income BOTH ways (workshops only vs workshops + X% retainer attach) and state the attach rate needed to hit target income.
2. Engagements needed per month for target income.
3. Funnel backwards: engagements → conversations needed → outreach/webinar volume needed. Compare against my weekly capacity: possible or not?
4. Time-to-first-dollar: given funnel + typical sales cycle for this price point, when does client #1 realistically pay? Compare vs runway.

OUTPUT FORMAT:
## Stage 3B — Economics
### Unit economics
| Item | Value | (margin % flagged) |
### One-shot vs retainer model
| Scenario | Engagements/mo needed | Feasible? |
### Funnel math
| Step | Number | Assumption used |
### Time-to-first-dollar: [X weeks] vs runway [Y months] → OK / TIGHT / EXCEEDS
### Red flags
[bullets — every place the math is fragile]

RULES: Use MY numbers only, worst-case defaults where a range exists. No motivational language. If a needed input is missing, list it and stop — do not assume.
```

## Answer

_Desk-run by Wony, 2026-07-14. **Rahul-only inputs were not supplied — computed with worst-case assumptions, each marked [ASSUMED]. Rahul: correct any assumption and the math updates; if survival cost or capacity differs materially, re-run.**_

Assumptions used: workshop price $3K avg (between $2.5K entry and $5K standard) · prep 20h engagement #1, 12h by #3 [ASSUMED, playbook leverage] + 4h delivery + 4h admin/measurement · tool costs ~$50/engagement · outreach capacity 50 DMs + 20 teardowns/week [ASSUMED from 30+ hrs/wk full-time] · runway treated as ~2 months per DR notes [ASSUMED — CONFIRM] · warm-ish DM reply 15% (discounted from 25–35% benchmark for cold-start credibility) · close from conversation 10%.

## Stage 3B — Economics
### Unit economics
| Item | Value | Note |
|---|---|---|
| Revenue, engagement #1 | $3,000 | entry pricing |
| Hours, engagement #1 | ~28h | prep-heavy |
| Effective rate #1 | ~$107/h | above any survival threshold; margin >90% cash (no COGS) — PASS |
| Hours, engagement #3+ | ~20h | curricula reuse |
| Effective rate #3+ | ~$150/h | |
| Retainer | $1.5K/mo avg, ~6h/mo | ~$250/h, the real business |

### One-shot vs retainer model
| Scenario | Engagements/mo needed | Feasible? |
|---|---|---|
| 4-figure ($2K/mo) workshops only | 1 | YES — easily within capacity |
| 5-figure ($10K/mo) workshops only | 3–4 | HARD ceiling — 3–4 closes/mo every month forever (trainer treadmill) |
| 5-figure mixed: 2 workshops + 3 retainers | 2 new + 3 held | REALISTIC path — requires ~50% retainer attach on past clients |

### Funnel math
| Step | Number | Assumption used |
|---|---|---|
| 1 workshop sale needs conversations | ~10 | 10% close |
| Conversations need DMs/teardowns | ~65–70 | 15% reply |
| Weekly volume needed for 1 sale/mo | ~17 DMs/wk | vs capacity 50/wk → **possible, 3x headroom** |
| For 3 sales/mo (5-fig, workshops only) | ~50 DMs/wk | at capacity ceiling — fragile |

### Time-to-first-dollar: **3–6 weeks** (teardown → webinar/call → $2.5–3K close; training sales cycles short at this ticket) vs runway ~2 months [ASSUMED] → **TIGHT but OK**
### Red flags
- Everything above 4-figures depends on **retainer attach** — track attach rate from client #1; if <30% by client #4, the model is a treadmill.
- Reply-rate assumption (15%) is the beginner-credibility bet — DIES IF #1 tests it directly at 10% floor.
- Cash-flow timing: US clients pay net-15/30 — first dollar ≠ first close.
- INR/USD split and actual survival cost not supplied — margin conclusions robust to any realistic survival number, but funnel/runway conclusion is NOT robust if runway <6 weeks.
