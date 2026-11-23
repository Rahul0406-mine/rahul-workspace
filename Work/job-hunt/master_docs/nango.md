# Nango: master document

Written November 13, 2026 in the same eleven sections as the other company documents. Facts come from one research session on November 13, 2026 (posting, homepage, pricing page, seed investor post, repository page and company blog index opened in full; rival, review, funding and issue sources read as search excerpts). Every point carries a claim identifier (nn- for company facts, nv- for market evidence, nf- for findings) or a link, so it can be checked in [the supporting records](../company-research/nango/). Evidence labels: **observed** (read on a page), **claimed** (a company or third party statement), **inferred** (our reasoning from evidence), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or the build proposed for it (decision 237).

Limits of this study, stated first: it is a first pass. No independent reviewer has checked it; the study checker and the research gate were not run; Reddit, Hacker News, Trustpilot, full G2 reviews, the application form and X posts beyond one profile page were not opened; many rival sources are search excerpts only (section 11).

## 1. Verdict and top three problems

Nango (nango.dev) sells infrastructure that lets software products and artificial intelligence agents connect to other software: sign-in handling, ready-made tools, data syncs and webhooks for more than 1,000 outside systems. It started in 2022, went through Y Combinator in the Winter 2023 batch, raised a seed round led by Gradient Ventures in March 2026, and says it has more than 700 paying customers including ServiceNow and Replit and a team of 20 (nn-01 to nn-05, posting-snapshot.md). It is hiring its first GTM Engineer, a founding role in San Francisco paid 150K to 225K plus 0.1 to 1 percent equity, to own growth experiments, signup and onboarding, tracking and attribution, lead scoring and the link between product usage and sales (posting-snapshot.md).

**Correction 2026-11-15 (completion pass, claims c4-gtm-role-gone and c4-gtm-cached-copy-conflict):** the GTM Engineer (Founding) role is no longer on Nango's own Ashby board, which lists five other roles. The posting address returns 404 and Ashby's public query returns null; two search readers still serve a cached copy, so the posting text below is from 2026-11-13 and may be stale. Verdict is now **role removed, defer**; recheck the board before any further work. Evidence: `Building/company-study-completion/cohort-one/nango/` (pilot output, independent review not run).

**Verdict: research case, needs clarification.** The role matches the Founding GTM Engineer title and the pay is inside the accepted band, but it is in person in San Francisco with no word on sponsorship, and it asks for a full-stack TypeScript engineer who ships alone. Rahul reports basic, mostly assisted coding, so the technical bar is a clear gap. Location alone does not reject it (decision 207). Applications stay deferred (decision 221).

**Largest conditional stakes, ranked by size and impact.** These are conditional risks, not proven company failures.

1. **The agent integration category may be consolidating around better funded or bundled rivals.** Size 5, impact 5; inferred. Composio has about 29 million dollars raised and 200,000 developers, Merge about 75 million, and Pipedream is moving inside Workday (nv-17, nv-16).
2. **Free signups and self-hosters may not convert to paid cloud accounts.** Size 5, impact 4; unknown. The repository has 13,204 stars, but free self-hosting is limited and its boundary is contested (nv-08, nv-09, nv-10).
3. **Product usage may not yet be joined to sales and marketing systems.** Size 4, impact 5; inferred from the posting, which asks the first hire to "connect product usage with marketing and sales systems".

**Immediate scope.** Secfix remains the active demonstration. Nango stays a research case. The public data cannot show conversion, churn or sales results; they are company-only.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | Open source (source available) platform that gives agents and products managed sign-in, 10,000+ tools, syncs, webhooks, logs and permissions across 1,200+ interfaces and Model Context Protocol servers | claimed, nn-08, nv-01 |
| How it works | Engineers write integration logic as TypeScript functions, or have a coding agent write them, and run them on Nango's runtime; the company calls this "just-in-time integrations" | claimed, nv-22, [GitHub](https://github.com/NangoHQ/nango) |
| Who buys | Engineering teams at software and agent companies (Replit, Vapi, Plain, Electric, Ramp, Mercor, ServiceNow named) | claimed, nv-03, nv-04 |
| Founders | Robin Guldener (chief executive; earlier co-founded Avrios) and Bastien Beurier (chief technology officer; two-time Y Combinator founder) | claimed, nn-02 |
| Funding | Seed led by Gradient Ventures (announced March 23, 2026); 7.5 million dollars per CB Insights (one third party); Y Combinator earlier | claimed, nn-03, nv-05 |
| Team | 20 (posting); 6 (stale Y Combinator page); "just over a dozen" (a rival) | conflict, nn-04 |
| Customers | 700+ paying (posting); billions of requests a month for Replit, Mercor and Ramp (investor post); 1M+ connected accounts (homepage) | claimed, nn-05, nv-04 |
| Pricing | Free 0 (10 connections, 10 compute hours, 10 GB); Pay-as-you-go 50 a month with 50 in credits, then 0.29 per connection, 0.72 per compute hour, 0.5 per GB; Growth add-on 450 a month; Enterprise custom | observed, nn-07, nv-06 |
| Pricing conflict | An earlier comparison (undated) shows Starter 20 connections and Growth from 500 a month with per-request meters; the current page differs | conflict, nv-07 |
| Compliance | SOC 2 Type II, GDPR, HIPAA with a business associate agreement | claimed, nn-08 |
| Open source | 13,204 stars, 1,522 forks, 127 open issues; Elastic license (source available, not fully open) | observed, nn-06, nv-08 |
| Open roles | GTM Engineer (Founding), Developer Relations (Founding), Head of Sales, engineering | observed and excerpt, nv-19 |
| Reviews | G2 4.5 stars from 67 reviews (excerpt); users praise ease of use and support | independent, small sample, nv-18 |

## 3. What they are trying to achieve

- **Become the default connection layer for agents.** Gradient: "the company that owns the integration layer for artificial intelligence agents will matter the way Stripe mattered for payments" (nv-04). Claimed by an investor.
- **Move away from the unified interface idea.** The chief executive wrote that unified interfaces went "from killer business to dead category in six months" (nv-15); the website now leads with agents, tools and Model Context Protocol. Observed.
- **Grow custom usage and larger customers.** "Custom integrations on Nango grew 7x since January" and "50+ integrations used to be a big-company thing" (nv-15); role based access, single sign-on, bring-your-own-cloud and a Head of Sales role point to enterprise sales (nv-19, nn-07). Inferred.
- **Win by content and comparison.** About a post a day, mostly comparisons, error-fix guides and protocol explainers (nv-14). Observed.
- **Why hire a GTM Engineer now (inferred).** Founders have run a developer-led motion alone; the posting says "turn market pull into scalable growth", which implies demand already exists and the missing piece is measurement and repeatable growth, not first demand.

## 4. Customers and buying situations

**Segments the sources name:** software companies that ship customer-facing integrations (the original unified interface buyer), and companies building agents that must act inside customers' tools (Replit, Vapi, Mercor) (nv-03, nv-04). Enterprise buyers appear through ServiceNow and the self-hosting and compliance features.

**How a purchase happens (observed and inferred):** an engineer signs up free, connects one system, tries a tool or sync, and upgrades to pay-as-you-go; support is in-app chat for free and pay-as-you-go plans, and a private Slack channel for Growth and Enterprise (pricing page, observed). Enterprise buys custom plans with commitments, bring-your-own-cloud or self-hosting (pricing page).

**Who decides (inferred):** the engineer is the user and likely first buyer; an engineering leader or security reviewer may approve at larger accounts; no source names the approver. Customer feelings and authority are not filled from imagination; see section 10.

**What customers say first hand (small sample):**
- Praise, company-published quotes: "Nango solved one of the hardest parts of integrations cleanly" (Replit tech lead); "Nango helped us go from zero to sixty integrations and beyond" (Electric) (nv-03). Interested source.
- G2: 4.5 stars from 67 reviews; themes ease of use and support (nv-18). Individual reviews were not read.
- Complaints from users: the free self-hosting limit question in issue 5536, where commenters call licensing boundaries "too vague and risky" (nv-09). Rival complaints (webhook timeout, minimal documentation) are interested (nv-11, nv-12).

**Funnel actions visible:** free signup with no card, a free tier hard cap, upgrade to pay-as-you-go, Growth add-on, enterprise contact, a book a call button on the blog (observed). Activation, conversion and retention are unknown.

**What keeps customers (inferred):** integration code lives in the customer's own repository and Nango holds credentials and execution; moving away takes days for credentials and two to four weeks for custom logic, per Composio's own estimate (interested) (nv-13). A usage priced model also means cost grows with connections.

## 5. Market and competitors

**Market in one line:** connecting agents to outside software has moved from a settings page to a product category with tool runtimes, unified interfaces and workflow platforms competing on count, cost and control (nf-01).

**Detailed comparison set (rival pages read as excerpts):**

| Alternative | Offer and price | Who it serves | Edge or limit | Label and source |
| --- | --- | --- | --- | --- |
| Composio | 1,000+ integrations, delegated sign-in, free tier; 29M dollars raised, 200,000+ developers | Agent builders | Larger developer base; Merge notes a recent security incident (interested) | excerpt, nv-17 |
| Merge (Unified and Agent Handler) | Unified: 3 free linked accounts, then 650 a month for 10, 65 each; Agent Handler per tool call credit | Business software companies | Normalized models, no code ownership | excerpt, nv-12 |
| Paragon | Connected user billing, two tiers, no prices published | Products embedding integrations | Visual builder plus agent actions | excerpt, nv-11 |
| Pipedream Connect | 3,000+ connectors, 10,000+ tools | Developers and agents | Being bought by Workday; Workflows shutting down | excerpt, nv-16 |
| Scalekit, Arcade, Unified.to, Knit, StackOne, Ampersand | Various per call or per connection | Agent and product teams | Each publishes comparison pages against Nango | excerpt, nv-13 |
| Building in house | Engineering time; Gradient claims 30 to 40 percent of engineering cycles | Larger teams | Full control | claim, nv-04 |

Wider list of 15 in `vertical-research/competitors-long-list.yaml`; all from excerpts or pages written by rivals, none confirmed as a stage peer.

**Frame readings (condensed):**
- *Strategy one pager:* own agent connectivity with code-first control and open source trust, sell pay-as-you-go to developers and commitments to enterprises.
- *Strengths, weaknesses, opportunities, threats:* strengths are stars, customer logos, compliance and a fast content cadence; weaknesses to test are bill predictability and the self-hosting boundary; opportunities are Pipedream migrations and enterprise agents; threats are better funded rivals and bundling by large platforms (nv-17, nv-16).
- *Pricing and value metric:* per connection plus compute and data transfer; rivals charge per linked account or per tool call, so buyers compare on different units (nv-11).
- *Growth loop:* open source and developer community feed signups; whether a customer's use brings more developers is not evidenced. Unknown.
- *Assumption map, weakest evidence:* that open source reach leads to paid conversion; that code-first wins over config for most buyers; that comparison content wins deals.

**Beliefs the category takes for granted, and what would break them:** more integrations is better (counts disagree and are unaudited, nv-02); code control beats managed abstraction (breaks if buyers prefer config for simple jobs); open source is trusted (strained by a contested license boundary, nv-09). **Blind spots:** no public conversion or churn data; all comparisons are interested (nf-03). **Product gaps:** three recorded with competing explanations in `vertical-research/product-gaps.yaml`; none treated as open until checked against current documentation.
### Second pass: market evidence
Observed means a page was read; claimed means a speaker with an interest said it.

**Pricing units differ (observed, nv-06, nv-42, nv-43, nv-44, nv-45).** Nango: connection plus compute plus data. Arcade: Free 2,000 tool calls, Team 25 dollars a month plus 0.01 per call. Composio: free monthly allowances, then per call credits; first 1,000 connected accounts free on managed apps. Merge: 3 linked accounts free, 650 for 10, 65 each after. Paragon: no price published, scaled by connected users. No cost comparison is made until a workload is chosen.

**What buyers say (observed, read threads).** Auth is what independent users praise, with support (nv-30, nv-33). A buyer ruled out Paragon and Merge on price and found Nango's price public (nv-26). A commenter said Nango is cool but price is high at scale and the chief executive offered discounts (nv-34, excerpt). Rival commenters say self-hosting still needs ops work (nv-27, interested).

**Beliefs and blind spots (inferred).** Code beats config is argued by Nango, its investor and an engineer thread (nv-29, nv-21) and is not disproved. Unified APIs are dead is a chief executive claim (nv-15); buyers still compare Merge. Everyone is blind to conversion and churn data. Unbuilt pain: a plain licence answer for embedders (nv-24) and cost forecasting across mixed meters.

**Product gaps (current check).** Self-host features: answered in docs (nv-37); README link dead (nv-38). Licence boundary: open. Webhook limits: confirmed current in docs (nv-40). Bill prediction: unverified. Detail in product-gaps-additions.yaml.

**Not reachable:** several Reddit threads by direct fetch (two were read through search raw content), one Hacker News thread, further G2 pages, X posts, rival changelogs.


## 6. The role and what the employer needs

**The role:** GTM Engineer (Founding), GTM department, San Francisco, in person, full time, 150K to 225K plus 0.1 to 1 percent equity. Duties: growth experiments across acquisition, onboarding and activation; website, signup flow and product onboarding; tracking, attribution and funnel analysis; lead scoring, enrichment and sales automation; connect product usage to marketing and sales systems; launch channels across advertising, marketplaces and product-led loops; ship growth product features end to end; turn successful experiments into systems (posting-snapshot.md, observed).

**What the employer needs (inferred):** one engineer who treats growth as a product, with enough marketing sense to choose experiments and enough code to build them in the product itself. The first-hire framing and "create structure without waiting for a playbook" say there is no current growth owner.

**Application rules:** no deadline, contact rule, interview stages or sponsorship statement on the page; the application form was not opened. Rahul sends anything; nothing is drafted.

**Rahul fit map (requirement, evidence, gap or unknown). Not applicant readiness:**

| Requirement | What exists | Status |
| --- | --- | --- |
| Pragmatic full-stack engineer who can ship independently | Basic coding, mostly assisted (Rahul's confirmed answer); no inspected project yet | gap |
| TypeScript, modern web applications, interfaces and data | Not recorded | unknown |
| Instrumentation, attribution and funnel analysis | Not recorded; Secfix demonstration touches evidence scoring with synthetic data | unknown |
| Lead scoring, enrichment and sales automation | Secfix demonstration (assistant written, Rahul review pending) | partial, unproven |
| Copy, user experience, conversion sense | Not recorded | unknown |
| Growth or developer tools experience (bonus) | None; no employment or internship experience | gap |
| In person in San Francisco | Rahul is in India; sponsorship and remote exception unknown | unknown (not a rejection) |
| Degree | Unknown | unknown |

## 7. Ranked problems and gaps

Active ranks use size plus impact only, then higher impact and size. Confidence and difficulty never discount rank. A score describes the stakes **if the problem is material**, not demonstrated loss. Full records in `problems-and-builds.yaml`.

| Rank | Problem or risk | Size | Impact | Evidence label | Size reason | Impact reason |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | The agent integration category may be consolidating around better funded or bundled rivals | 5 | 5 | inferred | The whole market Nango sells into | Could change the growth path or survival if it squeezes a code-first runtime |
| 2 | Free signups and self-hosters may not convert to paid cloud accounts | 5 | 4 | unknown | The main acquisition path | Could move the headline revenue metric if conversion is low |
| 3 | Product usage may not yet be joined to sales and marketing systems | 4 | 5 | inferred | Several funnel stages from signup to expansion | Late detection of qualified accounts moves pipeline and expansion |
| 4 | Three stacked price meters may make bills hard to predict | 4 | 4 | observed meters, inferred effect | Every paid account meets the meters | Could change conversion and expansion if buyers hesitate |
| 5 | Rivals publish "Nango alternatives" and comparison pages; whether they hold the search results is unmeasured | 4 | 4 | observed pages, inferred effect | A main discovery path for evaluators | Could shift which vendor reaches the shortlist |
| 6 | The free self-hosting boundary and Elastic license may deter engineers | 3 | 4 | observed issue, unknown extent | One segment (self-host buyers) | Could block adoption by security-minded teams |
| 7 | Customer proof is quotes without numbers; agent proof is newer | 3 | 4 | claimed by a rival and observed | Enterprise and agent evaluations | Could change large deal confidence |
| 8 | The Pipedream Workflows shutdown is a time-limited migration window | 3 | 4 | observed event, unknown conversion | One displaced user group | Could add accounts if captured; lost if not |
| 9 | Small team and seed funding may weigh on enterprise purchases | 3 | 4 | claimed by a rival | Enterprise segment | Could slow large deals |
| 10 | Public integration and tool counts vary by page and source | 3 | 3 | observed | One trust signal | Could weaken headline claims |
| 11 | Advertising and marketplace channels have no public baseline | 2 | 4 | claimed in the posting | Channels still to launch | Could add acquisition if tested |

### 1. The agent integration category may be consolidating around better funded or bundled rivals
**What supports it:** Composio about 29 million dollars raised and 200,000 developers; Merge about 75 million; Pipedream inside Workday (nv-17, nv-16). Rivals publish alternatives pages against Nango (nv-13). This describes a competitive threat, not a measured Nango loss.
**Mechanism and consequence:** Buyers who choose a bundled or broader catalog stop reaching a code-first runtime.
**Strongest alternative:** Nango's code ownership and open source trust may win the engineers who matter, and customers like Replit and Ramp stay.
**Evidence that changes the decision:** Win and loss reasons from lost evaluations; share of trial accounts that compare vendors.

### 2. Free signups and self-hosters may not convert to paid cloud accounts
**What supports it:** 13,204 stars and a free self-host path limited to authentication and proxy (nv-08, nv-10). No conversion figure is public.
**Mechanism and consequence:** Reach that stays free does not pay for the team.
**Strongest alternative:** Free self-host is deliberately narrow so serious users must pay, and the 3,000 member community already feeds paid accounts.
**Evidence that changes the decision:** Signup to paid cohorts by source, and how many paid accounts started on self-host.

### 3. Product usage may not yet be joined to sales and marketing systems
**What supports it:** The posting asks the first hire to "connect product usage with marketing and sales systems" and "own instrumentation, attribution, and funnel analysis" (posting-snapshot.md). Requested work is not proof that nothing exists.
**Mechanism and consequence:** If a team of 20 has no shared usage view, qualified accounts show up in support or at renewal, not at the moment they hit limits.
**Strongest alternative:** Product analytics and a customer relationship tool already exist and the hire scales them.
**Evidence that changes the decision:** The current tool stack and how the first enterprise deals were found.

### 4. Three stacked price meters may make bills hard to predict
**What supports it:** Meters for connections, compute hours and data transfer; each run rounds up to a second; empty sync runs still bill compute (nv-06, nv-11, nv-07). An earlier price shape differs from the current page.
**Mechanism and consequence:** Finance and engineering cannot forecast a bill, which slows approval or triggers bill shock.
**Strongest alternative:** The dashboard breakdown and spend alerts already solve it, and volume discounts reduce concern.
**Evidence that changes the decision:** Sales call notes on pricing questions, and invoice disputes.

### 5. Rivals publish "Nango alternatives" and comparison pages; whether they hold the search results is unmeasured
**What supports it:** Composio, Scalekit, Merge and Knit each publish pages on Nango alternatives (nv-13). Nango answers with its own best-of lists and publishes nearly daily (nv-14).
**Mechanism and consequence:** Evaluators read rival framing first.
**Strongest alternative:** Nango's volume and answer-engine presence already win these queries; the rival pages rank lower than shown.
**Evidence that changes the decision:** Ranking and citation counts for twenty comparison queries over time.

### 6 to 11
Problems 6 to 11 are recorded in `problems-and-builds.yaml` with claim references. Problem 6 rests on one issue thread still unresolved in May 2026 (nv-09); problem 8 is a dated event (nv-16) with no evidence of conversion yet.
### Second pass: adversarial test and changes
Ranks unchanged. Evidence labels updated after the adversarial test.

| Rank | Change |
| --- | --- |
| 1 | inferred; survived two rounds; no loss evidence either way |
| 2 | unknown; auth-only use supports the risk (nv-28, nv-33) |
| 3 | inferred; no new evidence |
| 4 | observed meters; effect weakened to low confidence: independent evidence is two old comments (nv-32, nv-34), discounts offered |
| 5 | unresolved; ranking test not run |
| 6 | rewrite around the licence boundary: issue 5536 open since 2026-02-27, unanswered, stale four times (nv-23); same question in 2024 and 2025 (nv-24, nv-32); README link dead (nv-38). The feature half is answered in docs (nv-37) |

#### 6. Free self-hosting boundary and licence (replacement)
**What supports it:** nv-23, nv-24, nv-32, nv-38. **Strongest alternative:** docs table and blog state the split openly (nv-37, nv-39); the company may treat licence terms as a sales matter. **Evidence that changes the decision:** a licence reading or a company answer (Rahul's step, no outreach sent).


## 8. Conditional build proposals and the evidence decision

No implementation starts from these proposals. A requested capability or a high-impact risk does not prove an unmet need. Existing tools and manual decisions are the baseline.

**Concrete workflow to diagnose.** A developer signs up, connects a system, deploys a function and reaches a free limit. Today a person would have to notice. The first test is whether Nango already has this view.

### Problem 3: Product usage to revenue signal system

- **Proposed owner:** Proposed growth owner with sales.
- **Decision:** Which account deserves a human conversation, a guided in-product nudge or nothing.
- **Full system and boundary:** Join signup, connection, function and error events with company identity (email domain, GitHub organization, enrichment), score product-qualified accounts, route to the right action, record what was shown and measure with a holdout.
- **Existing or manual alternative:** Founders reading the dashboard and product analytics.
- **Inputs and access:** Level one: real Nango event data (needs company access). Level two: public proxies (GitHub stars, issues, package downloads, public community posts). Level three: synthetic events labelled synthetic.
- **What is hard:** Identity resolution from a personal email or an anonymous self-hosted instance to a company; scoring from sparse events; causal measurement of any nudge.
- **Outcome and baseline:** Incremental paid conversion and expansion after cost of effort. Baseline unknown.
- **Main failure:** Scoring a free tier hobbyist as a high-intent account, or nudging users who would have converted anyway.
- **Stop condition:** A usage view already exists, or volume is too low for a holdout.
- **Learning needed:** Event data modelling, identity matching, experiment design, TypeScript (a gap, not a reason to reduce scope).

### Problem 2: Open source to cloud conversion measurement

- **Decision:** Where to put effort between self-hosters and cloud signups.
- **Full system and boundary:** Combine repository, package and signup signals into an estimate of the self-host base and its path to cloud, with an uncertainty band per source.
- **Existing or manual alternative:** Founders' own sense of the community.
- **Inputs and access:** Public proxies only without company data; the true path needs internal signup attribution.
- **What is hard:** Anonymous usage cannot be joined to accounts; stars are not users.
- **Outcome and baseline:** A decision on self-host limits and conversion offers. Baseline unknown.
- **Main failure:** Treating stars or downloads as customers.
- **Stop condition:** Internal data already shows the path, or no public signal separates real use from curiosity.

### Problem 4: Bill forecast and cost replay engine

- **Decision:** Whether a published rate is predictable enough, and which buyer profiles pay more than they expect.
- **Full system and boundary:** Replay labelled workloads (a sync every hour, an agent making tool calls) through the three meters and rival unit prices, and flag empty sync runs and one second rounding.
- **Existing or manual alternative:** The pricing page and spend alerts.
- **Inputs and access:** Level two (published rates) and level three (synthetic workloads); real usage would need a customer's consent.
- **What is hard:** Choosing realistic workloads; comparing unlike units (connection, linked account, tool call).
- **Outcome and baseline:** Fewer pricing questions in sales calls; baseline unknown.
- **Main failure:** A calculator built on a stale price shape (the pricing differs between sources).
- **Stop condition:** Buyers do not ask about bills.

### Problem 5: Alternatives search and answer-engine position tracker (first step measures the position nobody has measured)

- **Decision:** Which comparison content to publish or correct.
- **Full system and boundary:** Daily tracking of rank and citation for comparison queries across search and answer engines, diffing rival claims against current Nango facts.
- **Existing or manual alternative:** Manual searching.
- **Inputs and access:** Public pages only.
- **What is hard:** Answer-engine results vary by run; attributing a deal to a page.
- **Outcome and baseline:** Share of queries where Nango is cited; baseline unknown.
- **Main failure:** Optimising ranking for pages that do not convert.
- **Stop condition:** Comparison traffic does not appear in signups.

### Problem 8: Pipedream migration pipeline

- **Decision:** Whom to reach and how to scope a migration.
- **Full system and boundary:** Find public signals of Pipedream Workflows use (templates, repositories, community posts), assemble migration scoping against Nango equivalents, queue for human review.
- **Existing or manual alternative:** Nango's migration guide.
- **Inputs and access:** Public artifacts only; no outreach is sent.
- **What is hard:** Public signal is sparse; target companies are not exposed publicly.
- **Outcome and baseline:** Migrated accounts; baseline unknown.
- **Main failure:** Pursuing hobby workflows with no budget.
- **Stop condition:** Fewer than a handful of identifiable affected companies.

**Three separate tests (each build).** Commercial: inspect the burden with company data. Policy: compare the rule with the existing manual alternative against the stated outcome. Technical: freeze the rule and test failure and recovery on labelled fixtures. Need does not prove policy value; synthetic execution proves neither. No test was executed.

**Rahul fit remains in section six.** Basic assisted coding is not proof of independent implementation. Difficulty does not shrink these designs.

## 9. Content and channels

Sample read: blog index (11 posts dated October 13 to November 13, 2026, titles and one line each), homepage, pricing page, one profile page for the chief executive on X, the seed investor post. Nothing was watched and no feed was read in full, so grades apply only to this sample (`content-analysis.yaml`).

- **Company blog:** mixed. About one post a day; rival comparisons, error-fix how-tos and protocol explainers aimed at people already searching; one controlled experiment on tool loading. Substance not read; confidence low (nv-14).
- **Comparison pages:** mixed and interested on both sides (nv-13).
- **Chief executive on X:** strong for the sample. Short growth numbers and a sharp category claim; 783 followers; about eight posts seen (nv-15).
- **Repository and community:** reach shown by 13,204 stars; cadence not assessed.
- **Customer quotes:** generic to mixed; four short quotes without metrics (nv-03).
- **Not established:** traffic, leads, which channel yields paying accounts, advertising and marketplace results.

## 10. Open questions, reclassified candidates and next actions

**Unknown, with how to find out:**
- Posting date, applicant count, hiring manager, application fields, contact rule: open the application form; not on the posting.
- Sponsorship, work from India, remote exception: not stated; do not ask cold (decision 223).
- Signup to paid conversion, self-host to cloud path, churn, revenue: company data only.
- Current tools (product analytics, customer relationship tool, billing): not found; ask only if Rahul applies.
- Current self-hosting documentation date against the unresolved issue: read the live documentation and issue.
- Reddit, Hacker News, G2 individual reviews, X feed: retry with a browser.
- Rahul's degree, TypeScript and growth experience: his answers.

**Next action.** Rahul reads sections 1, 6 and 8. If Nango stays interesting, open the application form and read the live self-hosting documentation. Keep Nango research only; no company is contacted, no account is created and no paid source is used.

## 11. Source map and research record

**Status:** first pass, November 13, 2026. No independent review, no checker run, no gate. Sources opened in full: posting, homepage, pricing, repository page, blog index, Gradient post. Everything else is a search excerpt.

**Where each kind of fact lives** (all under [company-research/nango](../company-research/nango/)):
- `company.yaml`, `opportunity.yaml`, `posting-snapshot.md`: entity facts, lead record, saved posting.
- `vertical-research/sources.yaml`: every source with retrieval state.
- `vertical-research/claims.yaml`: 22 market claims (nv-01 to nv-22).
- `vertical-research/findings.yaml`, `competitors-long-list.yaml`, `product-gaps.yaml`: reading of the market.
- `content-analysis.yaml`: channel grading.
- `problems-and-builds.yaml`: 11 ranked problems and 5 build outlines.

**Known conflicts kept:** team size (6, 12, 20); funding amount and date; integration and tool counts; pricing shape; Nango's own comparison with Composio against Composio's own.
