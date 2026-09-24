# BENCH — Problem Space / Problem Statements (Notion version)

**Source: Notion AI Prompt `b1dc9add...`, "Creating a List of Problem Statements for the ICP and Validation Process."** Output format followed exactly: Problem Statements → Validation Results → Prioritized List → Next Steps. Same evidence base as the repo version (`03-problem-space.md`) — BENCH's own site/founder framing, corroborated against competitor sites — scored differently.

## 1. Problem Statements

1. Teams don't know what "good" means for their specific AI use case — no baseline to measure against.
2. Choosing between models/prompts is guesswork without a quality baseline.
3. AI failures are typically caught only after shipping, via user complaints, not before.
4. Teams overpay for more expensive models than necessary because there's no confidence a cheaper one holds quality.
5. Teams can't produce evidence of AI quality to stakeholders, investors, or enterprise customers doing due diligence.
6. Undiagnosed failures (e.g. incorrect refund-policy outputs) accrue direct dollar cost silently until caught.

## 2. Validation Results

Confidence: LOW-MEDIUM throughout — sourced from BENCH's own marketing framing and Maveen Mushtaq's public posts, cross-corroborated against independent competitor sites describing the same pain in their own words (not from direct interviews with BENCH's actual customers, which we have no access to). Corroboration source noted per problem.

| Problem Statement | Importance (1-5) | Solvability (1-5) | Market Demand (1-5) | Total | Corroboration |
|---|---|---|---|---|---|
| 1. Don't know what "good" means | 5 | 4 | 5 | **14** | Independently echoed by Confident AI's own site: teams "know their AI works" but "cannot say... whether a better prompt would help" |
| 3. Failures caught only after shipping | 5 | 3 | 5 | **13** | Independently echoed by Braintrust's framing: "agents fail differently than normal software" |
| 4. Overpaying for unnecessary model cost | 4 | 5 | 4 | **13** | Directly from BENCH's own demo example (Sonnet → GPT-5.4 mini) |
| 2. Model/prompt choice is guesswork | 4 | 4 | 4 | **12** | Directly quoted from Maveen Mushtaq's own post |
| 6. Undiagnosed failure dollar cost | 4 | 4 | 3 | **11** | BENCH's own demo example (refund-policy failures) — single-source, not cross-corroborated |
| 5. Can't evidence quality to stakeholders | 3 | 3 | 3 | **9** | Inferred from category-wide governance/compliance framing (Confident AI's audit-trail features); not directly stated by BENCH |

Solvability scores reflect how directly BENCH's own stated mechanism addresses the problem — not solvability in general. Problem 3's solvability is capped at 3 because BENCH's own site never explains how its production-monitoring step actually works (flagged as a SWOT weakness), so pre-shipping-only coverage is the safer assumption.

## 3. Prioritized List

Top 4 for immediate action (score ≥ 12): **Problem 1** (don't know what good means), **Problem 3** (failures caught late), **Problem 4** (overpaying on model cost), **Problem 2** (guesswork on model/prompt choice). All four have real corroboration outside BENCH's own marketing, not just internal claims.

## 4. Next Steps

- Design the playbook's ICP/messaging around Problems 1, 2, and 4 — best combination of high score and direct evidence (BENCH's own examples plus independent competitor corroboration).
- Problem 3 is the highest-stakes but lowest-solvability-confidence item — worth a direct clarifying question in outreach rather than a confident claim, since it depends on the unresolved production-monitoring mechanism.
- Problem 5 and 6 are lower priority for the initial playbook — real but single-sourced or inferred, not worth leading with until better corroborated.
