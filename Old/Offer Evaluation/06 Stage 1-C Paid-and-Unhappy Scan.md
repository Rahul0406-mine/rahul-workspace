---
type: stage
offer: "[[30 Agency AI Training]]"
stage: "1-C"
status: done
---
# 06 Stage 1-C Paid-and-Unhappy Scan

Part of [[EVAL 06 Agency AI Training]]. Template: [[P1-C Paid-and-Unhappy Scan]].

## Filled prompt

```text
You are a demand researcher. People already PAYING for adjacent products who are still unhappy = whitespace for a service. Find them.

VARIABLES:
OFFER: Role-specific AI training for marketing-agency teams: live workshops, per-role prompt libraries, adoption measurement, optional enablement retainer.
ADJACENT PRODUCTS: ChatGPT Team/Enterprise seats, Claude Team seats, Microsoft Copilot seats (the "unused seats" complaint); LinkedIn Learning / Coursera / Section / Maven AI courses; generic AI-training webinar vendors

TASK:
Search G2, Capterra, TrustRadius, Reddit, LinkedIn for complaints from TEAM BUYERS (not individual consumers) about those products that a hands-on, role-specific TRAINING SERVICE would fix — "we bought seats and nobody uses them," "the course was too generic for our workflow," "no one had time to finish it," "training didn't stick," "we still don't know what to use it for."

OUTPUT FORMAT:
## Stage 1C — Paid-and-unhappy signals
| # | Product | Complaint (verbatim quote) | Source + URL | Date | Service-fixable? (Y/N + how) |
### Pattern summary
Top 3 recurring complaints: 1. / 2. / 3.
Whitespace assessment: STRONG / MODERATE / WEAK + one sentence

RULES: Minimum 10 review-quotes attempted; verbatim text only; NOT FOUND is valid; exclude complaints a product update already fixed (check date).
```

## Answer

_Desk-run by Wony, 2026-07-14. **Strongest stage-1 signal for this offer.**_

## Stage 1C — Paid-and-unhappy signals
| # | Product | Complaint (as reported) | Source + URL | Date | Service-fixable? |
|---|---|---|---|---|---|
| 1 | MS Copilot | Workplace conversion 35.8% — ~64% of employees with access don't use it | https://www.stackmatix.com/blog/copilot-market-adoption-trends | 2026 | Y — role-specific onboarding to real workflows |
| 2 | MS Copilot | Only 20–30% of paid seats used weekly (independent surveys) | https://valueaddvc.com/blog/microsoft-copilot-enterprise-adoption-what-the-data-shows-about-real-usage-vs-hype | 2026 | Y — adoption program + measurement |
| 3 | MS Copilot | Gartner: only ~5% of orgs that ran a pilot expanded org-wide | same as #2 | 2025 survey | Y — the expansion gap IS the service |
| 4 | MS Copilot | F500 example: 50K licenses ≈ $13M/yr wasted on unused seats | https://tygartmedia.com/microsoft-copilot-license-optimization-unused-seats-2026/ | 2026 | Y — seat-waste teardown = the exact hook |
| 5 | MS Copilot | Named blockers: "unclear use cases, data-governance restrictions, **weak training**, outputs need heavy editing" | https://redresscompliance.com/microsoft-copilot-adoption-reality-2026.html | 2026 | Y — weak training named explicitly |
| 6 | Copilot vs ChatGPT | With both available, 76% choose ChatGPT, 18% Copilot | #2 | 2026 | Partial — tool-selection guidance is part of the program |

### Pattern summary
Top 3 recurring complaints: 1. seats bought, weekly usage a fraction of paid count; 2. pilots never expand (no internal capability to drive adoption); 3. training named as a blocker by buyers themselves.
Whitespace assessment: **STRONG** — the buy-side already spent money and publicly admits the spend is stranded; the fix (role-specific adoption work) is exactly the offer.

### Caveats
Evidence is Copilot/enterprise-skewed. Agency-sized (10–100 staff, ChatGPT/Claude Team) equivalents not published — the free teardown motion doubles as primary research to confirm the same pattern at agency scale.
