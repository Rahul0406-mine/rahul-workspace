# TAM Map + Signal Scoring — Posting Machine

Compiled 2026-08-28, at Rahul's request for a structured TAM → Personas → Signals approach, matching the depth of his reference lead-scoring-cheatsheet screenshots (point-weighted signals, named verification method, explicit reasoning per signal).

## Scope note — read before using this

This is deliberately scoped **narrow**: criteria to find 1-2 real, named, verifiable example prospects to ground the ONE spec campaign in something concrete — not infrastructure to run Posting Machine's actual lead-gen at TAM-wide scale. Building the latter would quietly turn a public portfolio post into unpaid consulting work for a company we have no relationship with. Same rigor, deliberately smaller target. See chat discussion, 2026-08-28.

## TAM → SAM → SOM

| Layer | Definition | Constraints applied |
|---|---|---|
| **TAM** | All B2B leaders who could theoretically benefit from founder-led LinkedIn content | Broadest, not actionable directly |
| **SAM** | Narrowed by Posting Machine's own stated + evidenced constraints | B2B only; Seed-Series A funding stage; vertical SaaS/fintech-adjacent leaning (Dylan Pak/OpenTrade precedent); English-speaking, LinkedIn-active (US/UK); budget ≥$500-3,000/mo; persona is CEO/founder OR senior marketing exec (CMO/Head of Growth) |
| **SOM** | What we actually need for this project | 1-2 real, named companies/people scoring highest on the signal table below |

## Table A — Signal Scoring Cheatsheet

| Signal | Points | Why This Signal | How to Verify |
|---|---|---|---|
| Currently working with / recently churned from a competitor agency (Windmill Growth, Concurate, Stop The Scroll, storyarb-style) | +15 | Highest intent — already sold on the category, actively evaluating alternatives. Exactly the persona the competitor-analysis angle is built for | Check LinkedIn posts/comments for agency mentions or tags; look for a sudden style/quality shift in post history (possible agency handoff tell) |
| Raised a Seed-Series A round in the last 6 months | +15 | Matches stated ICP stage exactly; fresh capital = budget + investor pressure to show traction | `site:techcrunch.com "[company]" raises` OR `site:linkedin.com "excited to announce" "raised" [company]` |
| CMO/Head of Growth/Head of Marketing title exists at the company (not solo-founder-only) | +12 | Validated buyer isn't only the CEO — the real named client (Dylan Pak) is a CMO, not the founder | `site:linkedin.com/in "CMO" OR "Head of Growth" "[company]"` |
| Vertical SaaS / fintech-adjacent category | +10 | The one real validated client archetype (OpenTrade) | Crunchbase category tags, or company's own description |
| Founder/exec posts inconsistently — long gaps, or one high-impression post with no follow-up | +10 | Matches Hank's own thesis (dabbled but no system) — latent capability, no execution | Profile's public Activity tab — posting cadence and impression counts where visible |
| Company hiring for content/marketing/brand roles while the CEO isn't posting | +8 | Signals recognized need for visibility without having found the right solution | `site:linkedin.com/jobs "[company]" "content" OR "marketing"` cross-checked against founder's own posting activity |
| Site/social copy uses "build in public" / "follow our journey" language | +8 | Directly matches stated ICP qualifier ("believes LinkedIn matters") | `site:[domain] "build in public"` or About page language |
| Founder has explicitly stated anti-ghostwriting sentiment | **-25** | Direct stated objection — approaching anyway is tone-deaf and guaranteed dead | Own posts, e.g. "I write every word myself" |
| Company >500 employees or Series C+ | -20 | Outside stated ICP stage; likely already has an internal team, different buying process | Crunchbase/LinkedIn company size + funding stage |
| B2C/consumer-facing business | -20 | Explicitly outside B2B ICP | Company description, product type |
| Already has 10,000+ followers with consistent weekly posting | -15 | Already solved the problem themselves — low urgency | LinkedIn profile follower count + Activity tab |
| No public funding/budget signal and no visible traction | -10 | Can't verify ability to pay $500-3,000/mo | General public-surface check (site depth, press, reviews) |

## Table B — Buyer Persona Quick Reference

Maps directly onto the 5-persona set from `persona-reassessment.md` — not a new set, just formatted to the reference structure.

| Persona | Title Pattern | Pain Point | Signal to Reference | Search Method |
|---|---|---|---|---|
| Solo technical founder | Founder, CEO, Co-Founder (pre-Seed/Seed) | Built something good, nobody knows it exists | Inconsistent posting + recent funding | `site:linkedin.com/in "Founder" OR "CEO" "[company]"` |
| Freshly-funded founder under investor pressure | CEO, Founder (post-raise) | Told to "post more," no system, no time | Recent funding announcement within 6mo | Crunchbase funding filter + LinkedIn search |
| Non-founder senior exec building personal brand | CMO, Head of Growth, VP Marketing | Wants own visibility, not just company's | CMO/Head of Growth title + inconsistent personal posting | `site:linkedin.com/in "CMO" "[company]"` |
| Fractional CMO / GTM consultant (channel angle, not end-user) | Fractional CMO, GTM Consultant, Growth Advisor | Manually ghostwriting for 3-5 clients, doesn't scale | "Fractional CMO" in headline + multiple client mentions | `site:linkedin.com/in "Fractional CMO"` |
| Accelerator/studio growth partner (unconfirmed, low confidence) | Growth Partner, Platform Lead, Program Director | Getting a cohort visible before demo day | Accelerator/studio affiliation + batch timing | `site:linkedin.com/in "Growth Partner" accelerator` |

## Table C — Search Operator Verification

| What to Check | Search Operator | Positive Result Looks Like |
|---|---|---|
| Funding recency | `site:techcrunch.com "[company]" seed OR "series a"` | Article dated within last 6 months |
| CMO/Head of Growth presence | `site:linkedin.com/in "CMO" OR "Head of Growth" "[company]"` | Named profile with matching current title |
| Build-in-public language | `site:[domain] "build in public" OR "follow our journey"` | Explicit mention on site/About/blog |
| Competitor agency relationship | `"[founder name]" "Windmill Growth" OR "storyarb" OR "Concurate"` | Any mention, tag, or testimonial link |
| Posting inconsistency | LinkedIn profile → Activity → Posts (manual) | Gaps of 60+ days, or one viral post with no follow-up |
| Hiring for content/marketing | `site:linkedin.com/jobs "[company]" "content" OR "marketing"` | Open req while founder's own posting is sparse |
| Company size/stage | Crunchbase or `site:linkedin.com/company/[company]` | Under ~100 employees, Seed-Series A tag |

## What will work / what won't — strategic note

**Will work:** using this table to find 1-2 real, verifiable, non-client example prospects to ground the eventual Angle/Copy work in something specific — avoids the generic-mail-merge trap the repos flagged repeatedly. The "already evaluating a competitor" signal (+15) is the single highest-leverage one, since it directly matches the competitor-analysis angle already found.

**Won't work / risk to avoid:** treating this table as the seed of an actual outbound campaign engine for Posting Machine at TAM-wide scale. That's a materially bigger undertaking than one public spec-campaign post needs, and starts to look like free, unrequested consulting work for a company with no relationship to this project. Kept deliberately narrow — SOM of 1-2 real prospects, not a scored list.

## Not yet done

Have not run this table against real candidates yet — no real example prospects surfaced. Natural next step once approved.

## Links

- Builds on `founders-and-company.md`, `persona-reassessment.md`, and `competitor-analysis.md` in this same folder.
- Feeds [[dream100-pipeline]] Stage 2 (Research) — Stage 3 (Angle) and Stage 4 (Copy) still not started.
