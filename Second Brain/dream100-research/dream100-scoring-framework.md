# Dream 100 Scoring Framework — Pick Stage, B2B SaaS

Status: **designed, not yet run against a real candidate.** This is \[\[dream100-pipeline]]'s Stage 1 (Pick), made concrete. First vertical: B2B SaaS/tech (Rahul's choice, 2026-08-28 — richest public signal surface, lowest fabrication risk, matches the creators/repos already studied).

## Why this shape, not a copy of the repo scoring models

\[\[gtm-repo-landscape]] surfaced three repo scoring systems that look like they'd solve this directly: `niche-signal-discovery`'s Laplace-lift differential analysis, `swan-gtm`'s `account-tier-scoring` rule-based tier ladder, and `gtm-signal-scoring`'s `icp-definitions.yaml` weighted-category config. None of them transfer as-is:

- **niche-signal-discovery's statistical lift needs a won/lost customer dataset** (≥20 won, ≥10 lost) to compute differential signals against. Rahul has no customers, isn't selling anything — there's no won/lost dataset to build from. What transfers is the **method**, not the math: the signal reliability hierarchy, the seller-vs-buyer interpretation rules, the anti-fit list, and the per-vertical signal-vocabulary step (below).
- **account-tier-scoring's architecture is the right shape** — hard exclusion gates fire first, then a weighted score runs only on what survives, with explicit tiebreaker/never-demote discipline. This is rule-based judgment, not a trained model, which fits when there's no dataset. Borrowed directly.
- **gtm-signal-scoring's icp-definitions.yaml** is a literal template for encoding category → weight → rule → points, plus an `anti_fit` penalty list. Borrowed as the structural format below.

The optimization target is also different from all three: their models score "will this account buy." Ours scores **"will researching this company produce a real, differentiated, non-fabricated spec campaign worth publishing"** — i.e. it's optimizing for \[\[dream100-pipeline]] Stage 2-4 succeeding, not for a sale.

## Layer 1 — Gates (any exclusion fires → out, no score needed)

**Must be (entry criteria) — v1 draft, corrected after Rahul flagged Layer 1 had no positive side:**

- A real B2B company with a live, working product — not vaporware, not a landing page with a waitlist and nothing shipped.
- Has an identifiable founder or team member who is a real, findable public person (LinkedIn/X/site bio) — the whole content model depends on someone real being able to see and possibly engage with the post.
- Has a public trail beyond one static page — at least one place people other than the company talk about it (comments, reviews, social mentions) — this is the raw material Layer 2's research-depth score is measured against.

**Must not be (exclusion gates):**

- Not B2B.
- No real public surface to verify facts from — can't research without fabricating, which breaks the pipeline's anti-fabrication rule (see \[\[stage-zero-findings]] on how common fabricated/unverifiable stats are in this content category).
- Already has a public agency case study or campaign written about them — no whitespace.
- Signal is stale — nothing real/recent found (no fresh trigger in \~12 months).
- Dead/shrinking — zero hiring activity in 12+ months (`niche-signal-discovery`'s own anti-fit pattern: not growing, no budget, no live pain). **Does not apply to pre-revenue/bootstrapped candidates sourced via Product Hunt** (below) — a solo founder isn't "hiring" by definition; use their own public building cadence (shipping, posting) as the freshness proxy instead.
- Bad look to publish about right now (active layoffs, scandal, crisis) — breaks the pipeline's "appreciation-framed, never a roast" rule.

## Layer 2 — Weighted score (0-100) on what survives

| Category                       | Points | What it's actually measuring                                                                                                                                                                              |
| ------------------------------ | ------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tension richness               | 40     | 2-5 independently-verifiable signals implying real structural tension (Jordan Crawford's method — a ratio, a mismatch, a hiring pattern). Biggest weight because it's the entire value the post delivers. |
| Research depth / verifiability | 30     | Enough public surface that every claim in Stage 2 traces to a real, citable source.                                                                                                                       |
| Whitespace / differentiation   | 15     | Nobody's already run the obvious campaign on them.                                                                                                                                                        |
| Audience resonance             | 15     | Would a GTM-operator/agency reader find this instructive or recognizable — not just "technically applies."                                                                                                |

n=1 caution carries over from `niche-signal-discovery`: one strong signal isn't a pattern. A candidate needs 2-3+ converging signals before Tension Richness scores above half.

## Sourcing venue — Product Hunt (added after Rahul's challenge, 2026-08-28)

The first draft below sourced its signal patterns entirely from the enterprise/mid-market-outbound repos (`niche-signal-discovery`, `account-tier-scoring`) — funding rounds, job postings, review-site volume. Wrong reference class. Those repos are built for vendors doing outbound sales to companies with an established GTM motion. Rahul isn't selling anything and needs candidates who (a) have fresh, verifiable signal and (b) are realistically reachable/engageable by a solo creator's public post. Rahul's own question — "why not Product Hunt" — is the correct fix, for three concrete reasons:

1. **It gives us the won/lost dataset niche-signal-discovery says we need but don't have, for free.** That skill's whole method (differential signal between Closed Won and Closed Lost) requires ≥20 won + ≥10 lost accounts. Product Hunt's own ranking — Product of the Day/Week/Month, upvote count, sustained post-launch activity vs. a launch that got 20 upvotes and went silent — **is** a public won/lost split. We can pull a "won" set and a "lost" set in the same category and run a lightweight version of the differential comparison, instead of only doing single-company judgment calls.
2. **It's the freshest signal source available, full stop.** New launches daily beats funding announcements (lag months) or hiring posts (lag weeks) on the Layer 1 signal-freshness gate.
3. **Founders are solo/small and public by construction** — far more likely to see and engage with a genuine, appreciation-framed spec campaign than an enterprise GTM team would notice a LinkedIn post about them. Fits the pipeline's posture better than the enterprise-outbound signal patterns did.

**Real trade-off, not glossed over:** a day-one PH launch is often just a landing page + one-line pitch — not enough public surface to build 2-5 verified tension signals (fails Layer 2's Research Depth gate). **Fix:** don't source day-of launches. Target products with roughly 1-6 months of public trail since launch — enough time for PH comments, a real X/Twitter posting history, maybe a changelog or a second launch — so there's actual material to research. Freshness gate still passes (still a young, live-building company); there's now something to work with.

**Bonus signal source the repos never mentioned:** a launch's comment section is unprompted, public, real user feedback — literal complaints, confusion about positioning, pricing pushback — arguably a cleaner tension signal than a G2 review because it's tied to a specific moment and trivially easy to read (one page, no scraping).

## Signal bank — B2B SaaS / tech (vertical #1)

Per `niche-signal-discovery`'s own process (its Step 0/0.5): signals aren't universal across B2B, so the vocabulary has to be built per vertical before scoring starts. **"B2B SaaS" is still too broad a category to build a real keyword-level bank against** — Rahul's own reference screenshots (a fraud/AML/KYC-compliance vendor's lead-scoring cheatsheet) prove the point: that bank works because it's built for one narrow niche (BaaS/embedded-finance companies needing fraud-compliance infrastructure), not "fintech" broadly. It has literal point-weighted terms (`"customer identification program"` +12, `"synthetic identity"` +12, `"ISO 27001" prominently marketed` -8), `site:domain.com` search operators per signal, and a buyer-persona table (title pattern → pain point → what to check). That's the actual bar — a checklist runnable in under 2 minutes per company. What's below is a placeholder one altitude too high; it gets rebuilt at that resolution once a narrow niche is picked (see "What's still open").

**Signal reliability, highest → lowest confidence (inherited from the repo, holds for SaaS):**

1. Job listings — active budget + acknowledged pain, highest-intent signal. (For PH-sourced solo/small candidates, substitute their own public shipping/posting cadence — they're not "hiring.")
2. **Review-site content (G2/Capterra) and PH launch comments — corrected claim, see below.**
3. Tech-stack signals (via BuiltWith/job posts mentioning tools) — infrastructure readiness or gap.
4. Pain language on careers/blog pages, or in their own launch/changelog posts — operational awareness.
5. Funding/press announcements — timing signal, not tension itself; needs pairing with another signal.
6. Product/marketing page copy — weakest, usually seller-framed, not evidence of internal reality (Rule 1 below).

**Correction — G2/Capterra ("never trust reviews"):** Rahul recalled `growthenginenowoslawski/coldoutboundskills` banning G2/Capterra as a data source. Went back and read the actual line (`campaign-strategy/SKILL.md`): *"G2, Capterra, Trustpilot reviews: These platforms protect their data heavily. Do not suggest scraping reviewer names or review content—it's not reliably accessible."* That's a **bulk-scraping access warning**, not a distrust-the-content warning — the same repo's copywriting companion (`campaign-copywriting/SKILL.md`) lists "Problem Sniffing" (built on "you have strong audit data, reviews, rankings") as one of only three core first-line strategies, gives the literal example *"I saw the review from Mary mentioning \[specific issue],"* and ships a dedicated `{{g2_review_complaint}}` template variable. Eric's actual position: reading a handful of one company's reviews by hand is a legitimate, even ideal signal; automating bulk extraction across hundreds of companies is what's unreliable. Our pipeline is one deep manual dive per company, never bulk scraping — this caveat doesn't block us. (My own error, not a contradiction in the source material — cited the pattern without re-verifying the actual repo text first, the exact failure mode this workspace has caught before; see \[\[stage-zero-findings]].)

**Interpretation rules (inherited, still hold for SaaS):**

- Careers/jobs page mentioning a pain = buyer-side signal. Product/features page mentioning the same words = they sell that capability, not a tension signal — don't confuse the two.
- Same keyword means different things by source page. Always note where a signal was found.
- A hiring surge in one function *without* matching hiring in the function that would support it is a stronger tension signal than either fact alone (e.g., Sales headcount growing, RevOps/Sales-Ops flat → process/tooling gap; CS shrinking while Sales grows → churn-risk tension).

**Starter tension patterns to watch for in B2B SaaS specifically:**

- Recent funding round + no matching hiring in the GTM function that funding would normally unlock (e.g., raised Series B, zero new AE/SDR postings 3+ months later).
- Job posts describing manual/spreadsheet-based GTM process (a role ad that reads like it's solving what should be automated).
- G2/Capterra reviews clustering on the same complaint (onboarding, support responsiveness, integration gaps) — pattern, not a single review.
- Job stack visible in postings shows legacy/generic tools (plain CRM, no enrichment/outbound stack) at a company whose product suggests they should know better.
- Expansion signal (new geo, new segment, new logo tier) without matching localization/vertical hiring.

**Anti-fit patterns specific to SaaS (exclude or heavily discount):**

- Consumer-facing language dominating the site (B2C dressed as "SaaS").
- Company *sells* the same category of tool the tension would be about — they're a competitor/seller, not a candidate with the tension.
- Heavy churn/retention language framed as a consumer subscription, not enterprise buying behavior.

## What's still open

- **Blocking: pick a narrow niche, not just "B2B SaaS."** The literal keyword-level signal bank (point-weighted terms + `site:` search operators + persona table, matching the depth of Rahul's reference cheatsheet) can't be built until a real narrow niche is chosen — candidate framing: a Product Hunt topic/category (e.g. GTM/sales/marketing tools — thematically aligned with Rahul's own study focus and audience — vs. AI agents, dev tools, no-code, or another category). Nothing below the sourcing-venue section is trustworthy until this is picked.
- This framework hasn't been run against a single real candidate yet — first real test is sourcing and scoring an actual shortlist once the niche is picked.
- The per-vertical signal bank above is a first draft from repo research at the wrong altitude (see correction above) — gets rebuilt narrow once the niche is picked.
- Audience Resonance (15 pts) is the softest, least evidence-backed category here — no repo studied has a rigorous method for this dimension specifically; it's currently pure judgment call.

## Links

- \[\[dream100-pipeline]] — this framework is Stage 1 (Pick) made concrete.
- \[\[gtm-repo-landscape]] — where the three source scoring models were found and ranked.
- \[\[stage-zero-findings]] — the anti-fabrication and comment-bait findings this framework's gates are built to respect.
- \[\[jordan-crowford]] — the tension-heuristic method Tension Richness scores against.
- Source skills (repos live outside the workspace now): `E:\Reference\gtm-repos\getaero-io\gtm-eng-skills\skills\niche-signal-discovery\`, `E:\Reference\gtm-repos\swan-gtm\gtm-skills\skills\amos-bar-joseph\account-tier-scoring\`, `E:\Reference\gtm-repos\getaero-io\gtm-signal-scoring\config\deepline\icp-definitions.yaml`.
