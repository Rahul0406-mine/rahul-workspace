# BENCH — Customer Profile & DMU (Miro version)

**Source: Miro board (`uXjVHsvpBgI=`), frames "Persona" (`?moveToWidget=3458764615008912276`) and "Decision Making Unit (DMU)" (`?moveToWidget=3458764615007546684`).** Different structure from both text-prompt versions — a visual persona canvas plus a stakeholder-mapping triangle neither Notion nor the repo's text prompts include. Note: the board's own "ECP profile" frame (`?moveToWidget=3458764614911269360`) is just an instructional header pointing back to "your research findings" — no additional structure there beyond what's already in `07`/`07b`.

## Persona Canvas

| Field | Content |
|---|---|
| **Name** | Composite, not a real individual — "Early-Stage DACH AI Founder" |
| **About me** | Technical co-founder at a pre-Series B AI-native startup (DACH region), 2-15 people, just shipped or about to ship the company's first LLM-powered feature. Hands-on, ships fast, no dedicated QA/eval function. |
| **Needs** | A fast, low-friction way to know if the shipped AI feature is actually good — before committing engineering time to build eval infrastructure from scratch. |
| **Pain points** | Doesn't know what "good" means for the use case; guesses between models/prompts; only finds out about failures when a user complains; can't justify swapping to a cheaper model without a quality safety net. |
| **Goals** | Ship the AI feature with confidence; keep the team small (no dedicated eval hire needed); keep LLM API costs proportional to a pre-Series B budget. |
| **Scenario** | About to ship (or just shipped) the startup's first LLM feature. No production traffic yet to trace, no budget for an enterprise eval platform, no time to build internal tooling — needs a signal *now*, not after weeks of instrumentation. |

## Decision Making Unit (DMU)

Applying the board's Decision Maker / Economic Buyer / Influencer / Initiation / End User framework to BENCH's top beachhead segment:

| Role | Who, at this segment |
|---|---|
| **Decision Maker** | The technical co-founder (same person as the persona above) |
| **Economic Buyer** | Same person — pre-Series B startups of this size rarely separate budget authority from the technical founder |
| **Influencer** | Investor or advisor, occasionally — raised as a due-diligence question rather than a proactive push |
| **Initiation** | Same person again — self-initiated when a near-miss failure happens or a first feature is about to ship |
| **End User** | Same person, or the small founding engineering team |

**Real finding from mapping this explicitly:** at BENCH's chosen beachhead stage, the DMU collapses to essentially one person across all five roles. That's not a template failure — it's evidence for *why* this segment was ranked #1 in `04-beachhead-candidates.md` (single decision-maker, no internal buying committee to navigate, fastest possible sales cycle). Worth re-checking this same DMU exercise against beachhead segment #2 (AI dev-tool/agent startups) before assuming it holds everywhere — larger or more mature companies in that segment may not collapse the same way.
