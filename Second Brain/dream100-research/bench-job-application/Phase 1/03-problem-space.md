# BENCH — Problem Space Deep Dive (Repo version)

**Source: repo gtm-strategist-skills, Phase 1 Task 4.** Notion's own linked "AI Prompt" for this same task (`b1dc9add...`) uses a materially different structure (Importance/Solvability/Market-Demand scoring, not this 4-layer map) — see `03b-problem-space-notion.md` for that version and `05-comparison-problem-space-and-beachhead.md` for which to use.

Whose problems: BENCH's target customer (teams shipping AI products), not BENCH itself — this maps the world BENCH is trying to sell into. Structure: 4-layer problem map (functional/emotional/social/financial), each scored on severity + frequency + current workaround.

Evidence base: BENCH's own site + CEO Maveen Mushtaq's public framing of the pain (usebench.ai, LinkedIn), triangulated against how the 5 direct competitors describe the *same* underlying problem in their own words (`02-industry-landscape.md`) — if multiple unrelated vendors converge on the same pain language independently, that's a real, validated problem, not one company's marketing angle.

## Functional Problems

| Problem (customer's own words)                                                                                                                                                                                                   | Severity     | Frequency                                | Current workaround                                                 |
| -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------ | ---------------------------------------- | ------------------------------------------------------------------ |
| "We don't know what 'good' even means for our AI use case." (Maveen's own framing; Confident AI's site independently describes the same gap: teams "know their AI works" but "cannot say... whether a better prompt would help") | Hair on Fire | Daily (every ship decision runs into it) | Gut-check by whoever's most senior in the room, or no check at all |
| Choosing between models/prompts is guesswork without a quality baseline (Maveen: "choosing models, improving prompts or reducing cost is mostly guesswork")                                                                      | Important    | Weekly (every model/prompt iteration)    | Manual spot-checking a handful of outputs, informal team judgment  |
| Catching failures only after they've shipped (Braintrust's own framing: "agents fail differently than normal software," implying standard QA doesn't catch it)                                                                   | Hair on Fire | Ongoing/continuous                       | Waiting for user complaints or support tickets to surface failures |

## Emotional Problems

| Problem                                                                                                                       | Severity  | Frequency                                                        | Current workaround                                                                                                |
| ----------------------------------------------------------------------------------------------------------------------------- | --------- | ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------- |
| Anxiety about shipping AI features without being able to defend "is this actually good" if challenged by leadership/customers | Important | Every release cycle                                              | Overconfidence in demos, hoping edge cases don't surface publicly                                                 |
| Frustration at not knowing whether a cost-cutting model swap (e.g. dropping to a cheaper model) will quietly degrade quality  | Important | Whenever cost pressure comes up (recurring, budget-cycle-driven) | Avoiding model changes altogether even when cheaper options exist — leaving cost savings on the table out of fear |

## Social Problems

| Problem                                                                                                                   | Severity  | Frequency                                                         | Current workaround                                       |
| ------------------------------------------------------------------------------------------------------------------------- | --------- | ----------------------------------------------------------------- | -------------------------------------------------------- |
| Can't produce evidence of AI quality to stakeholders, investors, or enterprise customers doing vendor due diligence       | Important | Occasional but high-stakes (fundraising, enterprise sales cycles) | Anecdotal reassurance, cherry-picked demo examples       |
| Engineering looks reactive rather than rigorous when AI failures are found by users/customers instead of internally first | Important | Whenever a failure surfaces publicly                              | Post-hoc apology/fix cycle, no visible prevention system |

## Financial Problems

| Problem                                                                                                                                                                                              | Severity                                           | Frequency                                  | Current workaround                                              |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- | ------------------------------------------ | --------------------------------------------------------------- |
| Overpaying for a more expensive model than necessary because there's no confidence that a cheaper one holds quality (Maveen's site: swapping "Sonnet with GPT-5.4 mini" as the exact framed example) | Important                                          | Ongoing (every month of unnecessary spend) | Default to the most expensive/capable model as a safety blanket |
| Cost of undiagnosed failures — e.g. BENCH's own demo example cites "refund policy inaccuracies," a direct dollar-cost failure mode (wrong refunds issued)                                            | Hair on Fire for anyone it's actively happening to | Continuous until caught                    | No systematic detection — costs accrue silently                 |

## Validation note (per the repo's own rule: brainstormed problems are fiction until validated)

Everything above is currently **Confidence: LOW-MEDIUM** — sourced from BENCH's own marketing framing plus independent corroboration from competitor sites describing the same underlying pain, not from direct interviews with BENCH's actual customers (which we don't have access to, and won't — we're researching this from outside, not building BENCH's product). This is the ceiling of rigor available for an outreach research exercise; flagged honestly rather than presented as validated fact. The functional "don't know what good means" and financial "overpaying / undiagnosed failure cost" problems have the strongest independent corroboration (named by BENCH and at least one unrelated competitor in their own words) and are the safest to build the playbook's ICP/messaging around.
