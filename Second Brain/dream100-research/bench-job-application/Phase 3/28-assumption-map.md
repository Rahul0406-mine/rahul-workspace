# BENCH — Assumption Map

**Source: repo `validating-customers` Task 1 + Notion AI Prompt "Assumption Mapping for ICP-Centric Go-to-Market Strategies" (`f9ac9add...`).** Notion's version uses the same underlying logic (2-axis: known↔unknown, low↔high risk) as repo's Certainty×Impact scoring — converged, not split into two docs, same pattern as Value Prop Canvas. Pure aggregation of every assumption already flagged across Phase 1 (docs 01-20) and Phase 2 (docs 21-27) — no new research, which is exactly what this task should be at this point.

## All Assumptions

| # | Category | Assumption | Certainty (1-5) | Impact (1-5) |
|---|---|---|---|---|
| 1 | Customer | DACH pre-Series B technical founders are the right beachhead over AI dev-tool startups | 3 | 5 |
| 2 | Customer | The Padel-event founder network will convert to real warm intros, not just soft awareness | 2 | 4 |
| 3 | Customer | The DMU genuinely collapses to ~1 person at this segment | 3 | 3 |
| 4 | Problem | "Don't know what good means" (P1) is the right problem to lead outbound with | 3 | 5 |
| 5 | Problem | BENCH's production-monitoring mechanism is a real, working feature | **1** | **5** |
| 6 | Problem | The "trusted by OpenAI/Anthropic/AWS" logos represent real paying customers | 1 | 3 |
| 7 | Solution | The codebase-native static scan catches the failure modes prospects actually care about | **2** | **5** |
| 8 | Solution | Zero-instrumentation onboarding is meaningfully easier in practice than Langfuse's SDK setup | 2 | 4 |
| 9 | Business | The beachhead segment will actually pay for this | **1** | **5** |
| 10 | Business | Outbound can launch before pricing is fully finalized | 2 | 3 |
| 11 | Business | A 2-10 person team can move fast enough to matter before well-funded competitors close the gap (`24`'s finding: 4 of 5 direct competitors now $70-125M raised) | **2** | **5** |

## Leap of Faith Assumptions (High Impact ≥4, Low Certainty ≤2)

**#5, #7, #9, #11** are the four assumptions that could kill this GTM motion if wrong, and have the least evidence behind them right now. #2 also qualifies (Impact 4, Certainty 2) and is included as a fifth.

## Experiment Plan

### Experiment 1: Willingness-to-Pay Test (assumption #9)
- **Hypothesis:** DACH technical founders will state a concrete price once shown the scan, not just "maybe" or "only if free."
- **Test:** Direct WTP question, folded into the `26-interview-guide-and-recruitment-plan.md` interviews already planned for Sprint 1 Week 3.
- **Success metric:** ≥50% of interviewees name a concrete number rather than deflecting.
- **Duration:** 1-2 weeks. **Cost/effort:** none beyond the interviews already scheduled.

### Experiment 2: Production-Monitoring Reality Check (assumption #5)
- **Hypothesis:** The monitoring mechanism is either a real, demoable feature or it's aspirational.
- **Test:** Direct question to Maveen/Gabriel in the Week 1 founder conversation (`16-90-day-gtm-plan.md`).
- **Success metric:** A definitive answer, plus a live demo if the answer is "real."
- **Duration:** 1 conversation. **Cost/effort:** none.

### Experiment 3: Scan-Relevance Test (assumption #7)
- **Hypothesis:** BENCH's scan flags the same failure types a prospect already worries about, unprompted.
- **Test:** Run the actual scan against a willing prospect's real (or representative sample) codebase during the interview process, compare flagged issues against what they name as a concern before seeing the output.
- **Success metric:** ≥50% overlap between scan flags and prospect-named concerns.
- **Duration:** folded into Sprint 1 Week 3. **Cost/effort:** requires prospect codebase access — a real trust ask, may lower participation; frame as optional/anonymized.

### Experiment 4: Network Conversion Test (assumption #2)
- **Hypothesis:** Padel-event contacts will book a real 20-minute call, not just acknowledge a message.
- **Test:** Track actual reply/booking rate on the first 20 outreach messages to this specific network.
- **Success metric:** ≥30% booked (reasonable warm-network benchmark).
- **Duration:** first 2 weeks. **Cost/effort:** time only.

### Experiment 5: Speed-vs-Funded-Competitors Test (assumption #11)
- **Hypothesis:** BENCH's smaller size is actually an advantage a prospect notices (faster, more direct), not just a resourcing weakness.
- **Test:** Ask interviewed prospects directly whether they've evaluated or been approached by Langfuse/LangSmith/Arize/Braintrust/Confident AI, and how that process felt.
- **Success metric:** Qualitative signal that directness/speed is genuinely valued, not assumed.
- **Duration:** folded into the same interviews. **Cost/effort:** none.

## Decision Log

*(Left blank per the repo's own instruction — fill in as each experiment concludes, once inside BENCH.)*
