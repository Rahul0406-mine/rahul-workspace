Know every tool your agency pays for, who actually uses it, and what renews next month - so spend gets a decision, not an auto-charge.

---



After payroll and freelancers, software is one of the largest controllable lines on an agency P\&L - and the least governed. The stack accretes one tool at a time: a creative needs Midjourney, a producer wants a stock library, a strategist trials a research tool, a team lead puts Figma on a personal card. Two years later nobody has the full list, the spreadsheet is stale, and renewals auto-charge before anyone asks whether the tool is still used.

This agent connects to your identity provider, expense feeds, and finance system and builds a live inventory of every application the agency pays for - including the shadow IT nobody registered. It maps each seat to actual usage, surfaces every renewal 60–90 days ahead with usage context attached, benchmarks what you pay against market rates, and routes reclaim, downgrade, and consolidation decisions to the right owner before the money goes out.

Mid-market agencies typically find **20–30% of software spend is unused or underused** - dormant seats, redundant tools, over-provisioned tiers, subscriptions still billing for people who left. Recovering even half of that, plus the labour saved on renewal-chasing and audits, commonly returns **$8K–$15K per month** for a 120-person shop.

Start with one category - creative tooling, or the top ten renewals by value. Prove the inventory is accurate. Expand only once Finance and Studio Ops trust the data. This workflow is well served by off-the-shelf tools; there is no realistic case for a custom build today.

**Off-the-shelf options worth comparing:** Zylo AI (SaaS spend management), Tropic (SaaS spend management), Vendr (SaaS procurement intelligence). The hybrid pattern works. OTS for the data. Custom for the judgment. The data half - discovering apps, mapping seats to usage, tracking renewals, benchmarking price - is solved well by vendors; replicating it from scratch is wasted engineering. Full build-vs-buy framing in When Custom Implementation Wins below.

---



Before AI-assisted license management, software in most agencies is governed like this:

**Trigger:** Someone requests a new tool, or a renewal comes around - usually noticed because the charge already hit the statement.

**Human steps:**

1. **Request:** A creative, producer, or team lead asks for a tool - a Slack DM, a hallway conversation, an email to Studio Ops. Some requests skip Studio Ops entirely and go straight onto a personal or department card.
2. **Purchase:** Studio Ops or Finance approves and buys, usually on a shared card. Seat counts are set generously "to be safe," and procurement rigour tracks how busy the week is.
3. **Logging:** The tool is added to a spreadsheet - owner, seats, renewal date, cost - if anyone remembers. It's accurate the day it's made and decays from there.
4. **Renewal:** Most contracts auto-renew. The charge lands on the statement and Finance notices weeks later - no window to renegotiate, downgrade, or cancel.
5. **Audit:** Once or twice a year someone emails department heads to ask "do you still use these?" Responses are slow, partial, and optimistic. Offboarded staff keep licenses for months.

**Outcome:** The agency pays for a stack nobody can fully enumerate. Unused seats, redundant tools, and zombie subscriptions accumulate, and renewals are discovered rather than decided. When a client's security review asks for a software inventory, Studio Ops spends a week assembling one by hand.

---

This process evolved for understandable reasons. Speed matters in an agency - when a creative needs a tool to hit a deadline, a fast yes on a card beats a procurement process, and that instinct is usually correct. Software spend also used to be small enough to ignore: a few core tools, a handful of seats, a line item that didn't justify a system.

But the stack has outgrown the governance. A mid-market creative agency now runs creative software, AI generators, stock and font libraries, project management, review tools, finance and HR SaaS, comms, and analytics - often 80 to 150 distinct applications. Each was a small, sensible decision; together they are a six-figure line with no owner, no inventory, and no review cadence.

The habit that kept creatives unblocked quietly became the place a fifth of the software budget disappears.

---



AI discovers the entire software estate from systems the agency already runs, tracks real usage continuously, and turns every renewal into a decision with data attached.

**Trigger:** The agent is connected once to your identity provider (Okta, Google Workspace, Microsoft Entra), expense and card feeds (Ramp, Brex, card statements), and finance system. From then on it runs continuously.

**AI steps:**

1. **Discovery:** Identifies every application the agency pays for or logs into - from SSO sign-in events, expense and card transactions, and invoice data - including shadow IT that never reached a spreadsheet.
2. **Usage mapping:** Matches each paid seat to an active user and a last-active date. Dormant seats, duplicate tools, and licenses still assigned to departed staff are flagged automatically.
3. **Renewal calendar:** Surfaces every renewal 60–90 days out, with seat utilisation, spend trend, and the owning team attached - early enough to renegotiate, downgrade, or cancel.
4. **Spend benchmarking:** Compares your price per seat and contract terms against market data, flagging where you're paying above rate or over-provisioned on tier.
5. **Recommendation routing:** Sends reclaim, downgrade, and consolidation recommendations to the owning team lead. The agent never deprovisions a seat on its own - it surfaces the call; a human makes it.

**Outcome:** Studio Ops has a live, accurate inventory instead of a stale spreadsheet. Renewals arrive as decisions with usage context, not surprises on a statement, and unused seats are caught in weeks rather than at the annual audit. The inventory a client security review asks for is one export, not a week of archaeology.

---

- **Customer:** Internal teams - Creative, Strategy, Production, Account - get a real intake path instead of ad hoc Slack requests, a faster yes or no, and no more accidentally buying a tool the agency already owns. Tools people depend on stop getting cut by blunt cost reviews, because usage data shows who actually relies on them.
- **Employee:** Studio Ops and Finance lose the renewal-chasing, spreadsheet-reconciling, audit-emailing grind. The role shifts from clerical reconstruction to vendor strategy - which tools to standardise on, which to consolidate, where to push on price.
- **Business:** Recovered spend, real negotiation leverage on renewals, a current inventory for client security reviews and audits, and reduced shadow-IT risk. Typical lift: **10–18% of total software spend recovered in year one**, largest for agencies that have never run a structured SaaS review.

---

**Concrete ROI Estimations** - 120-person mid-market agency, \~$45K/month total software spend (\~$540K/year):

- Industry benchmark: 20–30% of SaaS spend is unused or underused (dormant seats, redundant tools, over-provisioned tiers, post-offboarding zombies)
- Realistic year-one reclaim (10–18% of total spend): **$54K–$97K / year**, roughly $4.5K–$8K / month
- Renewal negotiation leverage: benchmarking the 4–6 largest renewals typically takes 10–20% off list on those lines - commonly another **$15K–$40K / year**
- Labour reclaimed: Studio Ops + Finance spend \~5–8 hrs / week combined on requests, renewals, audits, and offboarding × $60–$85 / hr fully loaded = **\~$1,400–$2,900 / month**
- **Combined: $8K–$15K / month in recovered spend and labour** at steady state
- **Typical payback: 1–3 months** - OTS tooling runs $15K–$50K / year and is covered several times over

---

**Downside scenario:** even if year-one reclaim is only 5% and renewal negotiation saves nothing, the recovered labour plus baseline reclaim still covers the OTS tool several times over. The labour and baseline-reclaim math is the floor; negotiation leverage and consolidation are the multipliers.

Validate current total software spend, the unused-seat rate, and Studio Ops / Finance time-on-task with Finance before projecting. Reclaim rates are real but agency-specific - best confirmed with a one-category pilot rather than projected from vendor case studies.

---



This workflow demands a true SaaS Management Platform (SMP): discovery via SSO/finance integrations, seat-to-usage telemetry, renewal calendar surfacing, market benchmarks, and owner-routed reclaim workflows - not just a procurement negotiation service. Zylo is the enterprise-grade financial-system-of-record with the deepest benchmark dataset; Tropic blends SMP visibility with bundled human negotiators for mid-market teams that don't want to run procurement themselves; Vendr is the lightweight, freemium-anchored choice for agencies whose pain is renewal benchmarking and negotiation rather than discovery or usage mapping.



---

*Vendor research reviewed 31 May 2026 · refreshed monthly.*

---

### Zylo AI

[*Website Link*](https://zylo.com/)*&#x20;· SaaS Spend Management · Match 9/10 · Confidence: High*


---


TL;DR - Best if you're a 500+ employee agency (or holding co) with sprawling SaaS, an ERP/AP system Zylo can ingest, and a Finance+IT owner who will treat the tool as a system of record rather than a one-off audit. Coverage: all 5 workflow steps covered natively.





Pick for this workflow if - You're a 500+ employee agency (or holding co) with sprawling SaaS, an ERP/AP system Zylo can ingest, and a Finance+IT owner who will treat the tool as a system of record rather than a one-off audit.

Skip for this workflow if - You're under ~500 employees or you don't already have an ERP/AP and IdP feed - Zylo explicitly requires those inputs and the ROI breaks below mid-enterprise scale.

Gotcha - Zylo's seat-to-usage telemetry depends on IdP and direct SaaS connector coverage; long-tail marketing tools (creative, ad-buying, influencer platforms) often lack connectors and fall back to spend-only discovery, leaving step 2 partially blind for agency-specific stacks.

Vs. top competitor for this workflow - Zylo beats Tropic on steps 1, 2 and 5 (deeper native discovery, usage telemetry, owner workflow) and ties on step 4 ($75B vs $18B benchmark sets); Tropic wins on step 3 execution because it bundles human negotiators that actually close the renewal.

---

- Discover and categorize all software spend across the enterprise
- Ingest and parse contracts with AI-powered structured extraction
- Track AI/cloud consumption costs across variable spend models
- Forecast true-up exposure and runaway spend before it occurs
- Benchmark renewal pricing against $75B in real transaction data
- Rank renewal pipeline by savings impact and risk
- Identify unused licenses and quantify reclaimable savings
- Query the entire software portfolio in natural language via Clarity AI
- Surface shadow IT and unmanaged applications entering the stack
- Connect SaaS spend data to external AI tools via MCP integration
- Assign application ownership and track entitlements centrally
- Generate data-driven renewal recommendation packages
- Automate spend categorization across all business units

---

1. **Auto-discovers every app and seat** - Discover and categorize all software spend across the enterprise; Surface shadow IT and unmanaged applications entering the stack
2. **Maps seats to real usage** - Identify unused licenses and quantify reclaimable savings; Unified contract, spend, and usage record
3. **Surfaces renewals 60–90 days out** - Rank renewal pipeline by savings impact and risk; Generate data-driven renewal recommendation packages
4. **Benchmarks price against market** - Benchmark renewal pricing against $75B in real transaction data; Proprietary $75B spend benchmarking
5. **Routes reclaim/consolidate to owner** - Assign application ownership and track entitlements centrally; Query the entire software portfolio in natural language via Clarity AI

---

- **Pricing** - Three named tiers (Core, Premium, Enterprise) with no public pricing; third-party sources estimate $35K–$45K/yr base; all tiers require a sales engagement and no free trial exists.
- **Setup** - Moderate (4-8 weeks) · requires dedicated admin
- **Stack** - requires ERP or accounts payable system for spend discovery; complements Okta, Microsoft Entra, Jira, Slack, Salesforce, Microsoft Teams
- **Scale fit** - Enterprise (500–50,000+ employees)
- **Breaks at scale** - Multi-business-unit management and M\&A support are gated to the Enterprise tier; below \~500 employees the ROI is typically insufficient to justify contract cost.
- **Buying motion** - demo-led · high procurement

---

- **Compliance** - SOC 2 Type II
- **Auth** - SSO, SAML, SCIM
- **Major integrations** - Okta, Microsoft Entra, Salesforce, Jira ITSM, Slack, Microsoft Teams, NetSuite, AWS Marketplace
- **Flags** - AI-native · API
- **Deployment** - SaaS

---

- *Strongest* - **Proprietary $75B spend benchmarking.** Zylo's benchmark dataset - covering $75B+ in SaaS spend and 40M+ licenses - gives buyers real-world price comparisons unavailable from competing platforms.
- *Strong* - **Zylo Clarity AI natural language querying.** Clarity AI lets non-technical stakeholders query the full SaaS portfolio in plain English, generate reports, and receive ranked savings recommendations without analyst involvement.
- *Strong* - **Unified contract, spend, and usage record.** Zylo merges contract metadata (automated via Contract Assist Agent), financial spend from ERP/AP systems, and IdP-sourced usage data into a single financial-grade system of record.
- *Strong* - **Gartner MQ Leader two consecutive years.** Named a Gartner Magic Quadrant Leader for SaaS Management Platforms in both 2024 and 2025, positioned highest on Ability to Execute, with 93% client recommendation rate on Gartner Peer Insights.
- *Emerging* - **AI consumption cost governance.** Dedicated tooling tracks variable and consumption-based AI pricing models (e.g. per-token SaaS), forecasts true-up exposure, and enforces spend controls - addressing a gap most SMP competitors have not yet closed.

---

- **Vendor** - Founded 2015 · Private · Series C · Stability: Stable
- **Recent 12 mo** - Record 284% YoY expansion revenue growth in 2025; launched three new AI features (AI Smart Filters, Contract Assist Agent, AI Controls); named Gartner Magic Quadrant Leader for second consecutive year and sole Customers' Choice in 2025 Gartner Peer Insights Voice of the Customer; 4th consecutive Inc. 5000 listing; no layoffs, acquisitions, or executive departures reported.
- **Support** - G2 4.8 · Channels: Email, Chat, Dedicated CSM · Quality: Strong
- **Common complaints** - Heavy Okta/SSO dependency - apps not behind an IdP are tracked poorly for usage, Data accuracy requires full integration breadth; misleading results until ERP/AP connections are complete, Limited benchmark coverage for niche applications, reducing negotiation leverage

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** API
- SaaS inventory, contract metadata, and spend history are exportable via the Enterprise API, but rebuilding comparable integration breadth and proprietary benchmark context on a competing platform requires substantial re-integration effort.

---

### Tropic

[*Website Link*](https://www.tropicapp.io/)*&#x20;· SaaS Spend Management · Match 8/10 · Confidence: High*


---

TL;DR - Best if you're a 100–2,000 employee agency with $1M+ SaaS spend and you'd rather pay one vendor to handle benchmarking, contract intel, and the actual renewal negotiation than build internal procurement muscle. Coverage gap: Weak on step 2 (real seat-level usage telemetry) - pair with an IdP-native usage tool like Productiv or BetterCloud if reclaim decisions must be defensible to app owners.





Pick for this workflow if - You're a 100–2,000 employee agency with $1M+ SaaS spend and you'd rather pay one vendor to handle benchmarking, contract intel, and the actual renewal negotiation than build internal procurement muscle.

Skip for this workflow if - Step 2 (true seat-to-usage mapping) is your real pain point - Tropic is spend-first, not usage-first, and its discovery layer leans on ERP/SSO signals rather than per-user telemetry.

Gotcha - Tropic's bundled negotiators have been criticised for thin category expertise in highly specialised software; for niche marketing/ad-tech contracts (DSPs, MMPs, creative AI tools) the human-negotiation premium may underperform versus self-running the deal with Vendr benchmarks.

Coverage gap - Weak on step 2 (real seat-level usage telemetry) - pair with an IdP-native usage tool like Productiv or BetterCloud if reclaim decisions must be defensible to app owners.

Vs. top competitor for this workflow - Tropic wins on step 3+5 execution (bundled negotiators actually close renewals) but loses to Zylo on step 1+2 depth, and loses to Vendr on entry-level cost since Vendr's free benchmarking tier requires no commit.

---

1. **Auto-discovers every app and seat** - Shadow spend detection via ERP and SSO
2. **Maps seats to real usage** - *not covered natively*
3. **Surfaces renewals 60–90 days out** - AI agents for procurement automation
4. **Benchmarks price against market** - $18B+ proprietary spend benchmark data
5. **Routes reclaim/consolidate to owner** - Bundled human negotiation services; AI agents for procurement automation

---

- **Pricing** - Tropic is sold via demo/sales motion with pricing based on company headcount, starting around $3,167/month; all tiers bundle unlimited users and expert negotiation services with no published list prices beyond the floor.
- **Setup** - Moderate (4-6 weeks)
- **Stack** - works standalone; complements NetSuite, Workday, Okta, QuickBooks Online, BambooHR, Ironclad, DocuSign, Slack
- **Scale fit** - Mid-market (100-2,000 employees)
- **Breaks at scale** - Benchmarking data thins out for highly specialized or niche software categories; negotiators have been criticised for lacking deep category-specific procurement expertise at enterprise scale.
- **Buying motion** - demo-led · trial available for serious eval · medium procurement

---

- **Compliance** - SOC 2 Type II
- **Auth** - SSO, SAML
- **Major integrations** - Slack, Okta, NetSuite, Workday, DocuSign, Ironclad, Coupa, Sage Intacct
- **Flags** - AI-native · API · Trial
- **Deployment** - SaaS

---

- *Strongest* - **$18B+ proprietary spend benchmark data.** Tropic's Supplier Graph ingests contract, usage, and transactional data from tens of thousands of deals to deliver SKU-level price benchmarks and negotiation playbooks unavailable on most competing platforms.
- *Strong* - **Bundled human negotiation services.** Unlike pure-software competitors, Tropic bundles unlimited expert advisory and full-service negotiation into its platform price, acting as an outsourced procurement team alongside the software.
- *Strong* - **No-commission supplier marketplace.** Tropic's 'Supplier Code of Ethics' prohibits it from accepting commissions or kickbacks from vendors, differentiating it from marketplaces with conflicted supplier relationships.
- *Strong* - **Shadow spend detection via ERP and SSO.** Deep integrations with accounting systems and identity providers surface every unsanctioned tool and transaction automatically, giving IT and finance a complete spend picture without manual audits.
- *Emerging* - **AI agents for procurement automation.** Five purpose-built AI agents (Compliance Copilot, Contract Intelligence Engine, Negotiation Navigator, AI Invoice Match, Purchase Prep Assistant) automate high-friction procurement tasks end-to-end, not just surface insights.

---

- **Vendor** - Founded 2019 · Private · Series B · Stability: Watching
- **Recent 12 mo** - Strong 2025 operating metrics ($85M in customer savings, $18B spend under management, 236% YoY growth in insights delivered); launched five AI agents and an MCP server integration; expanded leadership team (President/CFO, VP Sales, CPO promotions). Offset by multiple reported layoff rounds - employee reviews on Glassdoor reference up to five rounds in two years as of early 2026, raising workforce stability questions despite growth claims.
- **Support** - G2 4.4 · Channels: Email, Chat, Help Center · Quality: Strong
- **Common complaints** - Workflow complexity and non-customisable approval fields, Limited benchmarking data for niche software categories, Steep learning curve for new features

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** API
- Tropic holds centralised contract and spend history that is difficult to replicate elsewhere, but its public API enables data extraction; the main lock-in is the proprietary benchmark data and negotiation relationships, not technical barriers.

---

### Vendr

[*Website Link*](https://www.vendr.com/)*&#x20;· SaaS Procurement Intelligence · Match 7/10 · Confidence: High*


---

TL;DR - Best if your renewal pain is the price (not the inventory) - you already know which tools you use, you want best-in-class benchmarks and optional AI/expert negotiation, and you like that the benchmarking tier is permanently free. Coverage gap: Misses steps 1 and 2 (auto-discovery + usage mapping); pair with Zluri, Torii, or an IdP-driven usage feed if you need full inventory hygiene rather than renewal-only intelligence.





Pick for this workflow if - Your renewal pain is the price (not the inventory) - you already know which tools you use, you want best-in-class benchmarks and optional AI/expert negotiation, and you like that the benchmarking tier is permanently free.

Skip for this workflow if - You actually need steps 1 and 2 - Vendr is procurement intelligence, not a SaaS management platform; it won't auto-discover apps via SSO or map seats to per-user activity.

Gotcha - Vendr's credit-based negotiation pricing (~600–1,000 credits per $1M of spend negotiated) scales linearly with your SaaS footprint, so agencies with rapidly growing tool spend will see the bill compound faster than a flat-fee Zylo/Tropic contract.

Coverage gap - Misses steps 1 and 2 (auto-discovery + usage mapping); pair with Zluri, Torii, or an IdP-driven usage feed if you need full inventory hygiene rather than renewal-only intelligence.

Vs. top competitor for this workflow - Vendr beats Tropic on step 4 depth (130K negotiations + per-supplier playbooks, with a free benchmarking tier) but loses on step 1+5 because Tropic's ERP/SSO discovery and managed negotiators do more of the work for you.

---


- Benchmark vendor quotes against 130,000+ real negotiation outcomes
- Identify fair price, best price, and discount range by supplier
- Analyse contracts to surface overcharges and renewal traps
- Run autonomous AI negotiations via asynchronous email (0 meetings)
- Execute advisory-mode negotiations with expert guidance and buyer control
- Review renewal timing to identify optimal negotiation windows
- Access pricing data across 4,500+ SaaS suppliers
- Evaluate incoming quotes instantly for fairness before signing
- Track and manage software spend with intake-to-procure workflow
- Integrate procurement workflows via Zip partnership
- Access Pricing API and Negotiation API for programmatic procurement
- Discover and browse software via vendor marketplace
- Monitor renewals to prevent auto-renewals and capture savings

---

1. **Auto-discovers every app and seat** - Discover and browse software via vendor marketplace
2. **Maps seats to real usage** - *not covered natively*
3. **Surfaces renewals 60–90 days out** - Monitor renewals to prevent auto-renewals and capture savings; Review renewal timing to identify optimal negotiation windows
4. **Benchmarks price against market** - Benchmark vendor quotes against 130,000+ real negotiation outcomes; Access pricing data across 4,500+ SaaS suppliers; Identify fair price, best price, and discount range by supplier
5. **Routes reclaim/consolidate to owner** - Intake-to-procure workflow orchestration; Track and manage software spend with intake-to-procure workflow

---

- **Pricing** - Permanent free tier for benchmarking; paid Platform is $12,000/year flat with 100 negotiation credits included; advisory and autonomous tiers are custom-quoted and scale by credit consumption (\~600 and \~1,000 credits per $1M in spend negotiated respectively), with median real-world contracts running $36,000/year.
- **Setup** - Light (1-2 weeks)
- **Stack** - works standalone; complements Slack, Okta, NetSuite, Ironclad, Workday, Zip
- **Scale fit** - Mid-market (50-5,000 employees)
- **Breaks at scale** - Credit-based negotiation billing scales linearly with SaaS spend volume, becoming expensive for enterprises managing $10M+ annually who could justify fully staffed internal procurement teams at lower marginal cost.
- **Buying motion** - self-serve · trial available for serious eval · low procurement

---

- **Compliance** - SOC 2 Type II, GDPR
- **Auth** - SSO, SAML, SCIM
- **Major integrations** - Okta, Slack, NetSuite, Workday, Ironclad, DocuSign, Jira Service Management, Sage Intacct
- **Flags** - AI-native · API · Free tier · Trial
- **Deployment** - SaaS

---

- *Strongest* - **$15B+ proprietary pricing benchmark database.** Built from 130,000+ real supplier negotiations across 4,500+ SaaS vendors, giving buyers verified SKU-level pricing data unavailable elsewhere.
- *Strong* - **Ruth autonomous AI negotiation agent.** AI agent conducts asynchronous email-based supplier negotiations end-to-end on the buyer's behalf, with no meetings required, using deal-specific playbooks drawn from the benchmark database.
- *Strong* - **Human-plus-AI hybrid execution model.** Buyers can blend advisory (expert-coached self-negotiation) and autonomous (fully delegated) modes per deal, backed by a satisfaction guarantee on autonomous negotiations.
- *Strong* - **Supplier-specific deal intelligence.** Per-supplier negotiation playbooks surface which vendors negotiate on price, average discount depths, and renewal trap clauses, derived from the proprietary deal corpus.
- *Mature* - **Intake-to-procure workflow orchestration.** No-code approval routing with unified Slack, email, and in-app communications creates a single procurement front door without requiring IT implementation.

---

- **Vendor** - Founded 2019 · Private · Series B ($150M raised June 2022; $216M total across 5 rounds; investors include SoftBank Vision Fund 2, Craft Ventures, Tiger Global, Y Combinator) · Stability: Watching
- **Recent 12 mo** - Launched Ruth AI negotiation agent (2024-2025); headcount remains reduced to \~230 after a 25% workforce layoff (400+ employees) in May 2023 and further cuts in January 2024; maintains $1B valuation; ranked #82 on Forbes Next Billion-Dollar Startups 2024.
- **Support** - channels: Email, Chat, Slack · Quality: Mixed
- **Common complaints** - Inconsistent negotiation outcomes - customers occasionally report better results negotiating independently, Technical login and access issues impeding platform use, Pricing opacity and unclear ROI at higher credit consumption tiers

---

- **Contract:** Annual · **Migration:** Low · **Data export:** API
- Vendr operates as an intelligence and service layer rather than a system of record, so technical lock-in is minimal; the proprietary benchmark data and deal history do not transfer to a competing platform, but historical contracts and spend data are accessible via API.

---



- [**Ramp**](https://ramp.com/) *Corporate spend management* - Pick instead if you're a small agency that already runs corporate cards on Ramp - its 'Automated vendor savings identification' covers a lightweight version of steps 1, 3 and 5 from card/AP data and is free, though it won't map seats-to-usage (step 2) or deliver SKU-level benchmarks (step 4).

---



**The hybrid pattern works.** OTS for the data. Custom for the judgment. The data half - discovering apps, mapping seats to usage, tracking renewals, benchmarking price - is solved well by vendors; replicating it from scratch is wasted engineering. The judgment half - your chargeback model, your multi-entity rollups, your approval routing - is the only place OTS occasionally runs out of headroom.

Custom is worth the investment in a narrow set of cases:

- Agency groups aggregating software spend across multiple brands or legal entities with per-entity chargebacks
- Bespoke cost-allocation logic - splitting shared-tool cost across clients, departments, or P\&Ls in a way no off-the-shelf tool models cleanly
- Holding-company-level governance dashboards spanning many agency brands

---

**The realistic build path.** A real custom version isn't "Claude Code makes it easy" - it's hiring an engineer, or commissioning an AI agency, with Claude Code as the productivity tool inside that engagement. In mid-2026 what a good engineer + Claude Code can ship is genuinely further than 12 months ago. The cost isn't the build - it's everything underneath:

- **You own the compliance posture.** Vendor SOC 2 / ISO 27001 / GDPR / HIPAA / SOX coverage becomes your problem. So does the audit response.
- **You own the customer data.** Where it lives, who can access it, how breaches are reported, how it gets deleted on request.
- **You own the model risk.** Tuning, drift, evaluation harness, regression catches - none of which come free with the LLM API.
- **You own the org-change cast.** Both paths need someone making the call (CAIO-level), a department lead bought in as workflow owner, an AI engineer building or integrating, and an AI champion driving adoption inside the team. Custom multiplies all four - senior decision weight, engineering hours, and the change-management surface area that has to land with the people doing the work.
- **You own the distraction.** Every hour your team spends on custom infrastructure is an hour not on your differentiated product. For most teams in most workflows, that opportunity cost is the real reason OTS wins - not the build cost.

---

**The strategic counter.** Custom isn't only about this workflow - it's one step closer to a cohesive Company AGI: where every AI system knows of the others, shares the company context, and every prompt, eval, and learned behaviour is IP you own rather than rent. There are diminishing returns to this - off-the-shelf delivers \~80% of the impact at \~20% of the effort for most workflows, and that math is usually the right one. But a truly IP-owned asset has full customisation, compounds as your context graph thickens, and doesn't reset every time a vendor pivots. The question worth asking: is this workflow one where compounding ownership matters - or one where the 80/20 trade is the smart trade?

---

**Where this is heading.** The tooling cost of custom is collapsing. A near-term reality - months, not years - is AI taking a workflow spec like this one plus your company context and software stack and assembling the automation itself. The build line shrinks toward zero. What doesn't shrink is the change-management work: trust, gold-standard outputs against your brand and positioning, encoding what "good" looks like for *your* company. That's still real work, and it's the part no vendor can do for you. When you put that work in, custom can genuinely outperform off-the-shelf - your specific voice, your specific judgment, your IP - but it earns its lead through the work AI can't shortcut.

---

**The Shopify-moment risk.** Conducting AI is building software to make Company AGI a platform, and Claude Code, OpenAI, and others will ship their own versions in time. There's a real chance that purely custom AI work in 2026 ends up looking like custom ecommerce sites in the mid-2000s - locally optimal until a Shopify-equivalent arrives and turns most of it into legacy. The custom path is most defensible where the workflow is genuinely irreducible to platform abstractions. Most exposed where it isn't.

---

Treat the build as CAPEX, the ongoing inference + maintenance as OPEX, and the operational burden as the third hidden line item - usually larger than the other two combined.

---

If your agency is a single entity and buys software on a recognisable set of cards and contracts, an off-the-shelf tool covers you completely - discovery, usage tracking, renewal alerts, and benchmarking. The custom path only earns its complexity when cost-allocation or multi-entity structure has org-specific judgment to encode. Most agencies should start on OTS and never need anything else.

---



**Goal:** Build an accurate, trusted inventory and a renewal rhythm without turning Studio Ops into the team that says no.

- **Scope the pilot:** Start with one category - creative tooling, or the top ten renewals by annual value. Connect discovery, but act only on that slice for 4–6 weeks.
- **Set expectations clearly:** The agent discovers, tracks, and recommends - it never deprovisions a seat or cancels a contract itself. Humans own every removal decision; make that boundary explicit up front.
- **Validate the inventory:** Before acting on anything, have Studio Ops and team leads confirm the discovered inventory is accurate. Errors caught early protect trust in every later recommendation.
- **Run the first renewals live:** Take the next 3–5 renewals through the new flow - usage context, benchmark, owner decision, 60–90 days of runway. A renegotiated renewal is the most visible early win.
- **Measure outcomes:** Spend recovered, unused-seat rate, renewals reviewed before auto-charge, Studio Ops time-on-task, intake-request turnaround.
- **Create a correction loop:** Team leads flag mis-attributed apps and wrong owners; Studio Ops reviews weekly during the pilot, and corrections sharpen discovery.
- **Expand deliberately:** Add categories one at a time - creative, then PM and collaboration, then business SaaS. Add the intake-request workflow once the inventory is trusted; don't attempt a whole-stack cutover.

---

- Any recommendation to reclaim, downgrade, or cancel a seat or contract - always an owner decision, never automatic
- An app discovered but unmatched to a known owner or team
- A renewal flagged as redundant with another tool already in the stack
- A seat assigned to someone who has left - confirm before deprovisioning, in case of shared or service accounts
- **Team-lead override** - the owning team lead can keep any tool or seat the agent recommends cutting, no justification required; usage data informs the call, it doesn't make it

Phase 2 adds a structured intake-and-approval workflow - new tool requests route through the agent with a "do we already have this?" check before any purchase. Phase 3 connects license management to onboarding and offboarding, so seats are provisioned and reclaimed automatically as people join and leave, with HITL review at the reclaim gate.

---



Software license management looks purely operational, but it touches two sensitive nerves: the tools people use to do their craft, and the perception that someone is now watching how they work. Treat the rollout as a change in how the agency governs spend, not a software install - and secure a senior, manager-level rollout sponsor (ideally the MD, COO, or Head of Studio Ops) *before* the pilot, so cuts and consolidation decisions carry leadership weight rather than landing as Studio Ops overreach.

- **Control & Trust:** The agent discovers and recommends; humans decide. No seat is reclaimed and no contract cancelled without an owner's explicit sign-off. The team-lead override is one click, no justification required. Say plainly, in writing, that the agent has read-only access and cannot remove anything itself.
- **Cognitive Load:** For most of the agency this should be *less* work, not more - a clean intake path replaces ad hoc Slack begging, and nobody chases renewal spreadsheets. For Studio Ops, the daily surface is one dashboard, not ten vendor portals. Don't add review steps that outweigh the friction removed.
- **Motivation:** Tie the rollout to outcomes teams care about. Recovered spend can fund the tools people actually want, and faster intake means less waiting on a yes. Usage data defends well-used tools from blunt across-the-board cuts - it's a defence, not just a hit list.
- **Identity:** Position the agent as Studio Ops' analyst, not a cost-cutting enforcer. It does the discovery and reconciliation; Studio Ops does the vendor strategy and the judgment calls. The role becomes more strategic - standardisation, consolidation, negotiation - not less.

---

**Change Management Team.** As with every agent deployment, four equivalent job duties need to ideally be in place: CIO / CAIO-level coverage top down, an AI Lead and Department Lead working closely together to embed the agent into existing workflows, and an AI Champion driving on-the-ground adoption, training, and feedback capture. Conducting AI's training on these roles launches shortly.

Expect 1–2 people per team to resist initially - usually those whose pet tool shows low usage, or who value the speed of an unquestioned card purchase. That's normal, not a rollout failure. Give them the override, show them the data, and let the savings speak.

The surveillance question deserves a direct answer. Some staff will worry that usage tracking is a back-door productivity monitor. Address it head-on: the agent tracks usage at the seat and license level for cost decisions - not individual performance, hours, or activity inside the tools. Access is restricted to Studio Ops and Finance. Publish what is and isn't tracked, and make the boundary auditable. Trust is earned by being specific about what's *not* watched.

---



Software license management gives the agent broad read access across identity, expense, and finance systems, and it processes employee usage data. Several frameworks apply - most routine for an agency already running enterprise SaaS, but the breadth of access raises the bar on access control.

- **GDPR (EU / UK):** Seat-to-user mapping and usage data are employee personal data. The lawful basis is usually legitimate interest or contract performance - document it in your employment data-processing notice, and be ready to honour data subject access requests across the usage logs.
- **GDPR Article 22:** License management does not normally constitute a fully automated decision with legal or significant effect - the human-in-the-loop sign-off on every reclaim and cancellation is the safeguard. **Safeguard pattern:** ensure no seat is deprovisioned and no contract cancelled without explicit owner confirmation, log every recommendation and the decision taken, and surface override patterns in periodic review.
- **CCPA (California):** Honour employee access and deletion requests on usage data. Confirm vendor sub-processors are CCPA-compliant.
- **Vendor sourcing:** The agent connects to your most sensitive systems - SSO, finance, expense. Review where the vendor stores and processes that data and its sub-processors, and confirm it holds least-privilege, read-only scopes rather than write or admin access.
- **Data residency:** Confirm where identity and spend data is stored. EU / UK employee data processed in the US typically requires Standard Contractual Clauses (SCCs) and, for the UK, the international data transfer addendum.
- **MIT V4 risk taxonomy:** Classified under **Privacy & Security (P\&S)**. The risk is not biased decision-making - it's the breadth of access the agent holds across identity, expense, and finance systems. Mitigate with scoped read-only credentials, least-privilege access, no autonomous deprovisioning, and access logging on the agent itself.
- **SOC 2:** CC criteria default. Security (CC6 - logical access) is elevated given the agent's cross-system reach; confirm the vendor's SOC 2 report covers it. Confidentiality (C) and Privacy (P) criteria both apply - financial data and employee PII respectively.
- **EU AI Act:** Software license management is currently outside the high-risk categories - it makes no automated decisions affecting individuals' rights or access to essential services. The recommend-and-sign-off pattern keeps it there.
- **Auditability:** Maintain logs of discovery results, recommendations, owner decisions, and overrides for at least 12 months. The audit trail doubles as evidence for client security reviews and your own SOC 2 cycle.

Review with legal / security teams before rollout, particularly for agencies handling EU / UK employee data, granting the agent access to finance and identity systems, or operating under client contracts with strict vendor-security or sub-processor disclosure requirements.

---



Software is the agency line item that grew up without a parent. Every subscription was a small, reasonable decision; together they became a six-figure spend with no inventory, no owner, and no review cadence - and a fifth of it, on average, buys nothing at all.

The math is straightforward. The discipline is harder. Start with one category or the top ten renewals. Prove the inventory is accurate before you act on it. Earn the agency's trust by being explicit that the agent recommends and humans decide. Expand category by category until every renewal is a decision and the inventory is always current.

Done well, this agent doesn't replace Studio Ops' judgment about which tools the agency should run - it removes the spreadsheet archaeology and the renewal surprises, and turns a neglected six-figure line into one that finally gets a decision before the auto-charge hits.
