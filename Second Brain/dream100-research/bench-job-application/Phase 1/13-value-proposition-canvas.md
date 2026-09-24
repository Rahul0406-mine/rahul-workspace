# BENCH — Value Proposition Canvas 1.0

**Source: repo `gtm-foundations` Task 5 + Notion AI Prompt "Creating a Value Proposition Canvas" (`599c9add...`).** Checked both directly — they describe the identical Strategyzer framework (Customer Jobs/Pains/Gains ↔ Products/Pain Relievers/Gain Creators), no structural difference worth splitting into two docs. Built from `01-swot-analysis.md`, `03-problem-space.md`/`03b`, `06-competitor-analysis.md` — zero new research, pure synthesis, which is exactly what this task is supposed to be (repo: "Version 1.0 is your best hypothesis"). **Marked v1.0 — Pre-Validation, per the methodology's own instruction.**

## Customer Profile (right side)

**Jobs**
- Functional: ship the AI feature with confidence without manually spot-checking outputs forever; know whether a cheaper model swap holds quality.
- Emotional: ship without the anxiety of hidden edge-case failures surfacing publicly.
- Social: look rigorous to investors/team/early customers, not reckless — especially pre-fundraise.

**Pains** (cited, from `03-problem-space.md`)
- Don't know what "good" means for the use case.
- Guesswork choosing between models/prompts.
- Failures caught only after shipping, via user complaints.
- Overpaying for a more expensive model than necessary.
- Can't produce evidence of AI quality to stakeholders/investors.
- Undiagnosed failures accrue direct dollar cost silently (e.g. refund-policy errors).

**Gains desired**
- Confidence to ship fast without a dedicated eval team.
- Real cost savings from safely swapping to a cheaper model.
- A defensible answer when leadership/investors ask "is this actually good."
- Catching failures before users do, not after.

## Value Map (left side)

**Products & Services:** static, codebase-native scan of prompts/context; a claimed (unconfirmed-mechanism) production-monitoring layer.

**Pain Relievers**
- Pre-deployment static scan directly relieves "don't know what good means" and "guesswork on model/prompt choice" — this is the core, confirmed mechanism.
- Benchmark-before-deploy directly relieves "overpaying for cost" — BENCH's own demo example (Sonnet → GPT-5.4 mini) is a real, cited instance of this.

**Gain Creators**
- "Ship confidently before traffic exists" is a gain no competitor's onboarding assumes (`06`'s gap analysis) — genuinely unique gain creator.
- A "quality evidence" gain creator (for the social pain — proving quality to stakeholders) is **not confirmed to exist**. BENCH's site never mentions a report/audit-trail export feature. This is a real product gap, not just a messaging opportunity — flagged the same way in the SWOT.

## Fit Score

| Pain/Gain | Fit | Why |
|---|---|---|
| Don't know what "good" means | **Strong** | Directly relieved by the core, confirmed mechanism. Top-scored problem in both `03` and `03b`. |
| Overpaying on model cost | **Strong** | Directly relieved, BENCH's own example proves it. |
| Guesswork on model/prompt choice | **Strong** | Same mechanism as above. |
| Failures caught only after shipping | **Partial** | Only relieved if the production-monitoring half is real — and BENCH's site never explains how that half works (SWOT weakness). Can't claim full relief on this pain until that's resolved. |
| Can't evidence quality to stakeholders | **Weak / Unclear** | No confirmed reporting/export feature exists to serve this gain. Real gap — worth flagging to the founder as a possible roadmap item, not just a copy fix. |
| Undiagnosed failure dollar cost | **Partial** | Same caveat as failures-caught-late — depends on the unconfirmed monitoring mechanism. |

## Strongest positioning anchor

**Pre-deployment quality confidence, for a team about to ship (or that just shipped) its first LLM feature, with no tracing infrastructure yet in place.** This is where the fit is strongest (2 of 6 pains/gains fully relieved, not partially) and it matches the #1 beachhead segment (`04-beachhead-candidates.md`) exactly. Two pains (evidence-to-stakeholders, failures-caught-late) should NOT be leaned on hard in outbound copy until the founder confirms the production-monitoring mechanism and whether any reporting feature exists — leading with an unconfirmed capability would be the same mistake flagged in the SWOT.

## Next Steps (per the repo's own instruction)

Validate this canvas with real customer conversations once inside BENCH — this is Phase 3 territory (Alpha Testing, Community Launch) that requires actual access. Until then, this is the best hypothesis buildable from outside, not a finished canvas.
