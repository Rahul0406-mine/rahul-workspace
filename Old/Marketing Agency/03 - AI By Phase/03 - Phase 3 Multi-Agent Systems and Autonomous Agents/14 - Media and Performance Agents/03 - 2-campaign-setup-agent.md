Turn a signed-off media plan into a launch-ready campaign structure - so your traders spend launch week tuning bid strategy, not re-keying a spreadsheet into a DSP.

---



Campaign setup is the translation layer nobody notices until it breaks. A plan gets signed off Thursday, the campaign goes live Monday, and in between a trader re-keys a spreadsheet into a blank DSP screen - campaigns, line items, audiences, budgets, flight dates - by hand, across two or three platforms.

This agent parses the locked media plan the moment it's approved, generates the full campaign architecture for each DSP - line-item hierarchy, targeting, budget splits, flighting, bid strategy, naming - and runs a pre-launch validation pass. The trader reviews and tunes a built campaign instead of constructing one from nothing.

Mid-market agencies typically reclaim **5–10 hours per trader per week**, cut setup errors by **50–75%**, and compress signoff-to-live from days to hours. That's roughly **$1,500–$3,200 in recovered trading labour per seat per month**, before counting media spend protected from a fat-fingered budget.

Start narrow - one DSP, one client, one campaign type. Off-the-shelf DSP tooling covers a lot; a custom build wins where setup carries real org judgment - cross-DSP budget logic, proprietary taxonomies, performance-based flighting.

**Off-the-shelf options worth comparing:** Basis Technologies (Omnichannel media automation DSP), The Trade Desk (Kokai) (Demand-Side Platform), Google Marketing Platform (DV360 + CM360 + GTM) (Integrated programmatic ad suite). Custom wins more often for setup than for trafficking. Trafficking is mostly deterministic - vendor APIs solve it. Full build-vs-buy framing in When Custom Implementation Wins below.

---



Before AI-assisted setup, the launch sequence typically looks like this:

**Trigger:** A media plan is signed off, the budget is locked, and the campaign must be live within 24–96 hours.

**Human steps:**

1. **Plan transcription:** The trader re-keys the approved plan - a spreadsheet or planning-tool export - into each DSP by hand: channels, line items, budgets, flight dates, KPIs, audiences.
2. **Structure build:** Trader builds the campaign hierarchy inside DV360, The Trade Desk, Meta, Amazon - campaigns, line items / ad sets, placements - matching the plan to each platform's model, which never quite lines up.
3. **Targeting and audiences:** Trader assigns audiences, geo, device, dayparting, inventory, and brand-safety settings, pulling segments from the DMP / CDP.
4. **Budgets, flighting and bidding:** Trader splits budget across line items, sets flight dates and pacing, and picks bid strategies - judgment bracketed by hours of mechanical entry.
5. **Naming and pre-launch QA:** Trader applies the agency naming convention, then self-checks against the plan. Mature teams add a second reviewer; many launch on one.
6. **Launch and reconciliation:** Day three, the analyst spots a line item with the wrong flight start and a budget split that doesn't match the signed plan. Re-key, re-launch, explain.

**Outcome:** Two to four days from signed-off plan to live campaign. Setup errors surface in the first days of flight, when they've already cost spend or lost time. The campaign that launches isn't always the one that was sold.

---

This process evolved for good reasons. No two DSPs model a campaign the same way, and none match a plan laid out in a spreadsheet. Media plans are living documents; the version signed off Thursday often carries tracked-change comments to reconcile by hand. Budget splits and bid strategy genuinely require trading judgment. And manual QA exists because one mis-keyed budget can overspend a month's allocation in a day.

But the cost compounds at scale. A mid-market agency running 25–40 active campaigns has traders spending 35–50% of their week on transcription and structural assembly - precision work that rewards no judgment. The process built to translate the plan faithfully becomes the bottleneck that delays every launch.

---



AI runs parsing, structural generation, targeting mapping, and pre-launch validation in parallel - minutes for what took most of a working day.

**Trigger:** The media plan is locked and approved in the planning tool; the agent picks up the event.

**AI steps:**

1. **Plan parsing:** Reads the locked plan - channels, line items, budgets, flight dates, KPIs, audiences, targeting - into a structured campaign model. Flags ambiguities instead of guessing.
2. **Architecture generation:** Generates the campaign hierarchy for each DSP, translating the plan into DV360 / TTD / Meta / Amazon models, with the naming convention applied deterministically.
3. **Targeting and audience mapping:** Maps plan rows to platform targeting objects - audiences, geo, device, dayparting, inventory, brand-safety - and flags any segment in the plan but not in the platform.
4. **Budgets, flighting and bid strategy:** Sets budget splits, flight dates and pacing exactly as the plan specifies, and recommends a bid strategy per line item from the stated KPI - recommendations the trader confirms.
5. **Validation and trader review (HITL):** Runs the built structure against the plan and platform policy, then presents a validated campaign with every field traced to its plan source. The trader adjusts judgment calls and launches.
6. **Post-launch monitoring:** Watches the live campaign for structural drift - a line item not spending, a flight that didn't start - and alerts the trader before the analyst finds it.

**Outcome:** Two to six hours from signed-off plan to live, validated campaign. Setup errors are caught before launch, when they cost nothing. Trader time goes to bid strategy, audience nuance, and in-flight optimisation.

---

- **Customer:** The campaign that goes live is the one that was sold - same budget splits, same flight dates, same audiences. Launches land on the promised day, and the *"why doesn't the live campaign match the plan we approved"* conversation stops.
- **Employee:** Traders stop spending launch week transcribing spreadsheets and reach Friday with judgment work left in the tank. The role becomes about performance, not data entry.
- **Business:** More campaigns launched per trader per quarter, fewer make-goods for setup errors, and campaigns that reconcile against what the client signed. Typical lift: **30–45% more campaigns shipped per trading seat per quarter**, with the largest gains for teams running launches without a structured workflow.

---

**Concrete ROI Estimations** - 4-person trading desk supporting 30 campaign launches / month across 10 clients:

- Manual setup + structural QA: \~6 hrs / campaign × 30 = \~180 trading hours / month
- AI-assisted: \~1.75 hrs / campaign × 30 = \~53 trading hours / month
- **Trading hours recovered: \~127 / month**
- Fully loaded media trader cost: $55–$85 / hour
- **Recovered labour: $7,000–$10,800 / month**
- Plus protected media spend: industry data suggests **3–8% of programmatic budgets are affected by setup errors** caught late; on a $500K monthly book that's $15K–$40K running against the wrong plan
- **Typical payback: 1–3 months** including platform and integration cost

---

**Downside scenario:** if your desk is mature and setup-error leakage is closer to 1–2%, labour recovery alone still clears positive ROI within 4–6 months. The labour math is the floor; reduced leakage and faster launches are the multipliers.

Validate launch volume, fully loaded trader cost, and your current error rate with Finance and your Head of Media before projecting - leakage is team-specific, best confirmed via an audit of recent launches.

---



Campaign setup from a locked media plan is a trader-workflow problem: you need a platform that ingests a plan, produces correctly-structured campaigns/line items per DSP, maps audiences and budgets to the plan's pacing, and gives traders a single surface to QA and launch. Basis Technologies is the agency-native option built around the brief-to-activation workflow with built-in financial reconciliation; The Trade Desk (Kokai) is the enterprise independent DSP where the Programmatic Table cockpit and Koa AI handle structure + bidding for $100K+/mo accounts; Google Marketing Platform (DV360+CM360+GTM) is the choice when YouTube and Google ecosystem inventory dominate the plan and Gemini-generated structures need to feed CM360 ad-serving downstream. They differ chiefly on inventory bias (independent vs. Google-walled), buyer scale, and how much of the trader's QA step is automated vs. manual.



---

*Vendor research reviewed 31 May 2026 · refreshed monthly.*

---



[*Website Link*](https://basis.com/)*&#x20;· Omnichannel Media Automation DSP · Match 9/10 · Confidence: High*

>

---

>

---

- Activate programmatic, search, social, and site-direct from one interface
- Access 2,000+ curated private marketplace deals across premium publishers
- Target audiences using 25,000+ segments from 30+ third-party data providers
- Build custom first-party audience segments and lookalike models
- Apply contextual targeting via natural language processing
- Execute hyper-local geo-fencing campaigns
- Run cross-device targeting and conversion attribution
- Serve ads across CTV, display, video, audio, native, DOOH, and mobile
- Automate campaign billing reconciliation and invoice creation
- Generate campaign documentation automatically via Basis Assistant
- Use Compass AI to activate campaigns from a brief autonomously
- Monitor brand safety and fraud in real-time across all buys
- Access enterprise API for custom programmatic integrations
- Manage team workflows and communications in a centralized portal

---

1. **Parse locked media plan** - Use Compass AI to activate campaigns from a brief autonomously; Generate campaign documentation automatically via Basis Assistant
2. **Generate per-DSP architecture** - Activate programmatic, search, social, and site-direct from one interface; Serve ads across CTV, display, video, audio, native, DOOH, and mobile
3. **Map targeting + audiences** - Target audiences using 25,000+ segments from 30+ third-party data providers; Build custom first-party audience segments and lookalike models; Access 2,000+ curated private marketplace deals across premium publishers; Apply contextual targeting via natural language processing
4. **Set budgets, flighting, bids** - Activate programmatic, search, social, and site-direct from one interface; Automate campaign billing reconciliation and invoice creation
5. **Validate + trader review** - Manage team workflows and communications in a centralized portal; Generate campaign documentation automatically via Basis Assistant
6. **Launch + monitor structure** - Monitor brand safety and fraud in real-time across all buys; Activate programmatic, search, social, and site-direct from one interface

---

- **Pricing** - Enterprise custom pricing structured as an estimated 5–15% technology fee on gross media spend plus a separate SaaS platform fee; no published minimum spend, annual contract required.
- **Setup** - Moderate (4-8 weeks) · requires dedicated admin
- **Stack** - works standalone; complements Mediaocean Prisma, Google Campaign Manager, LiveRamp, DoubleVerify, Snowflake, ThoughtSpot
- **Scale fit** - Mid-market (50–2,000 employees)
- **Breaks at scale** - DSP bidding engine is less sophisticated than The Trade Desk for very large open-web programmatic budgets; reporting granularity gaps versus DV360 for Google-ecosystem-heavy buyers.
- **Buying motion** - demo-led · medium procurement

---

- **Compliance** - SOC 2 Type II
- **Major integrations** - Google Ads, Microsoft Ads, Google Campaign Manager, Facebook / Instagram, LinkedIn, TikTok, DoubleVerify, LiveRamp
- **Flags** - AI-native · API
- **Deployment** - SaaS

---

- *Strongest* - **Unified omnichannel workflow in one platform.** Basis claims to be the only platform that consolidates media planning, programmatic buying, paid search, paid social, direct publisher deals, and financial reconciliation in a single interface - eliminating inter-tool exports.
- *Strong* - **Compass AI for brief-to-activation.** Compass converts campaign briefs into omnichannel media plans and activations automatically, citing 50% faster planning via Basis's proprietary IMPACT methodology, with transparent reasoning before execution.
- *Strong* - **Built-in financial reconciliation.** Automated billing and reconciliation are native to the platform - connecting ad server to billing system - removing the manual spreadsheet reconciliation work common at agencies running multiple DSPs.
- *Strong* - **2,000+ active PMP deals at launch.** Basis ships with a pre-negotiated private marketplace library spanning hundreds of premium publishers including Hulu, ESPN, Disney+, and Roku, reducing the deal-sourcing burden for agency buyers.
- *Strong* - **No mandatory minimum media spend.** Unlike The Trade Desk ($100K+/month) and Amazon DSP managed service ($50K minimum), Basis imposes no published minimum spend floor, making it accessible to mid-size and regional agencies.

---

- **Vendor** - Founded 2001 · PE-backed · PE-backed (Vista Equity Partners, acquired \~2020); last disclosed pre-PE funding: Series B $30M (June 2015, Neuberger Berman) · Stability: Stable
- **Recent 12 mo** - Launched Compass AI (April 2026) converting campaign briefs to omnichannel activation; announced foundational integration with Mediaocean (Prisma, Innovid, Protected) in January 2026; named Frost & Sullivan 2025 Customer Value Leader for Global DSP; VP of Product – DSP appointed June 2025; \~$155M estimated ARR, \~1,400 employees; no reported layoffs or leadership exits.
- **Support** - G2 4.4 · Channels: Email, Phone, Dedicated CSM · Quality: Strong
- **Common complaints** - Reporting granularity gaps versus DV360, UI described as dated and information-dense, Bidding engine less advanced than The Trade Desk for complex algorithmic strategies

---

- **Contract:** Annual · **Migration:** High · **Data export:** API
- Workflow automation, financial reconciliation, audience segments, and unified reporting are deeply embedded in Basis, meaning migration requires rebuilding ops processes across multiple replacement tools simultaneously.

---



[*Website Link*](https://www.thetradedesk.com/)*&#x20;· Demand-Side Platform · Match 9/10 · Confidence: High*

>

---

>

---

- Buy display, video, CTV, audio, mobile, DOOH, and native ads from one platform
- Score every impression with AI across thousands of signals to optimize bids
- Forecast campaign outcomes using an engine that analyzes 1,000× more data signals
- Target audiences via Unified ID 2.0 and EUID without relying on third-party cookies
- Activate retail purchase data from major retailers for audience targeting
- Measure online and offline retail sales lift against ad spend via Retail Sales Index
- Assess CTV ad experience quality across streaming platforms with TV Quality Index
- Optimize bid levels dynamically with AI-driven predictive clearing
- Generate audio creatives in-platform via integrated Bunny Studio workflow
- Access premium CTV supply directly through OpenPath and Ventura integrations
- Monitor real-time hourly spend and pacing across campaigns in portfolio view
- Manage and verify all campaign settings at a glance via Programmatic Table cockpit
- Integrate third-party measurement, data, and audience partners via self-serve Partner Portal
- Benchmark audience reach quality and loyalty expansion with Quality Reach Index

---

1. **Parse locked media plan** - *not covered natively*
2. **Generate per-DSP architecture** - Buy display, video, CTV, audio, mobile, DOOH, and native ads from one platform; Access premium CTV supply directly through OpenPath and Ventura integrations
3. **Map targeting + audiences** - Target audiences via Unified ID 2.0 and EUID without relying on third-party cookies; Activate retail purchase data from major retailers for audience targeting; Integrate third-party measurement, data, and audience partners via self-serve Partner Portal
4. **Set budgets, flighting, bids** - Score every impression with AI across thousands of signals to optimize bids; Optimize bid levels dynamically with AI-driven predictive clearing; Forecast campaign outcomes using an engine that analyzes 1,000× more data signals
5. **Validate + trader review** - Manage and verify all campaign settings at a glance via Programmatic Table cockpit
6. **Launch + monitor structure** - Monitor real-time hourly spend and pacing across campaigns in portfolio view; Benchmark audience reach quality and loyalty expansion with Quality Reach Index

---

- **Pricing** - No seat license; TTD charges approximately 20% of gross media spend as a platform take rate, with all-in effective cost (including data, measurement, and feature fees) typically reaching 30–40% of gross spend; no public pricing, enterprise and agency access only.
- **Setup** - Heavy (2–6 weeks for first campaign live; 1–3 months for full optimization) · requires dedicated admin
- **Stack** - works standalone; complements Ad server (Google CM360 or equivalent), CRM platform, Brand safety tools (IAS, DoubleVerify), Data clean room, Retail media network integrations
- **Scale fit** - Enterprise (50–10,000+ employees (primarily agencies and enterprise brands))
- **Breaks at scale** - Not a scale ceiling issue; the structural barrier is at the low end - teams without $100K+/month media budgets or dedicated programmatic expertise are effectively locked out, making the platform unsuitable for SMB or lean in-house teams
- **Buying motion** - RFP-led · high procurement

---

- **Compliance** - SOC 1 Type 2, SOC 2 Type 2, PCI-DSS SAQ-A, GDPR-aligned, SOX Section 404
- **Auth** - SSO, SAML, MFA
- **Major integrations** - Walmart Connect, Comscore, Integral Ad Science (IAS), DoubleVerify, Acxiom, Roku, The Guardian (OpenPath), Hearst (OpenPath)
- **Flags** - AI-native · API
- **Deployment** - SaaS

---

- *Strongest* - **Independence from walled gardens.** TTD owns no media inventory, aligning its optimization incentives entirely with advertiser outcomes rather than proprietary supply monetization.
- *Strongest* - **Unified ID 2.0 open identity standard.** TTD originated and operates the open-source, email-based UID2/EUID cookieless identity framework, giving it an interoperable identity graph across the open internet that no competing DSP can fully replicate.
- *Strong* - **CTV supply quality via OpenPath and Ventura.** OpenPath provides direct supply access to premium publishers bypassing SSP hops, and the Ventura OS ecosystem (launched February 2026) positions TTD as the leading independent DSP for connected TV inventory control.
- *Strong* - **Koa AI omnichannel impression optimization.** Kokai's Koa AI scores up to 15 million ad opportunities per second, applies predictive clearing in RTB auctions, and simultaneously optimizes audience, bidding, budget allocation, and channel mix across every campaign dimension in real time.
- *Strong* - **Retail data marketplace depth.** Native integrations with Walmart, Walgreens, CVS, Target, Albertsons, Dollar General, and Home Depot retail media networks provide first-party purchase data for closed-loop measurement unavailable in most competing DSPs.

---

- **Vendor** - Founded 2009 · Public · Public (IPO September 2016, Nasdaq: TTD) · Stability: Watching
- **Recent 12 mo** - Revenue growth decelerated from 26% (FY2024) to 12% YoY (Q1 2026); removed from Nasdaq-100 in December 2025; minor layoffs (39 employees, <1% of workforce) in November 2025; CFO transition (Alex Kayyal replaced Laura Schenkein, effective August 2025); Ventura OS ecosystem launched February 2026 for CTV supply control; Q4 2024 was the first revenue guidance miss in 8+ years; Q1 2026 EPS missed consensus estimates with gross margin at 8-quarter low.
- **Support** - G2 4.4 · Channels: Email, Phone, Dedicated CSM · Quality: Strong
- **Common complaints** - Steep learning curve, significantly worse after Kokai UI migration, High total effective cost (30–40%+ of gross spend when including data and measurement fees), Kokai periodic table interface criticized as unintuitive; forced migration created buyer friction in 2024–2025

---

- **Contract:** Annual · **Migration:** High · **Data export:** API
- Switching DSPs requires rebuilding pixel infrastructure, audience segment taxonomies, UID2 identity graphs, PMP/deal relationships, and custom reporting configurations - a 3–6 month parallel migration effort with meaningful performance degradation risk during transition.

---



[*Website Link*](https://marketingplatform.google.com/)*&#x20;· Integrated Programmatic Ad Suite · Match 8/10 · Confidence: High*

>

---

>

---

- Plan and execute campaigns end-to-end in one platform
- Bid on programmatic inventory across display, video, audio, and CTV
- Access exclusive YouTube Reserve and Google Preferred inventory
- Activate first-party audience segments across DV360 campaigns
- Apply ML-powered automated bidding and spend optimisation
- Serve and traffic ads centrally across web, apps, YouTube, and CTV
- Measure cross-channel attribution with built-in ad verification
- Run data-driven attribution modelling across paid media
- Integrate Analytics 360 audiences directly into DV360 targeting
- Manage creative assets and approvals in collaborative workspaces
- Implement and update website tags without editing code
- Test tags across multiple environments before publishing
- Control granular access and permissions across marketing and IT teams
- Connect offline data sources to paid media performance reporting

---

1. **Parse locked media plan** - Gemini-native media planning
2. **Generate per-DSP architecture** - Plan and execute campaigns end-to-end in one platform; Bid on programmatic inventory across display, video, audio, and CTV; Access exclusive YouTube Reserve and Google Preferred inventory
3. **Map targeting + audiences** - Activate first-party audience segments across DV360 campaigns; Integrate Analytics 360 audiences directly into DV360 targeting; Connect offline data sources to paid media performance reporting
4. **Set budgets, flighting, bids** - Apply ML-powered automated bidding and spend optimisation; Run data-driven attribution modelling across paid media
5. **Validate + trader review** - Manage creative assets and approvals in collaborative workspaces; Control granular access and permissions across marketing and IT teams
6. **Launch + monitor structure** - Serve and traffic ads centrally across web, apps, YouTube, and CTV; Measure cross-channel attribution with built-in ad verification

---

- **Pricing** - All 360 products are negotiated directly with Google or a certified reseller - no public list prices; total platform cost in the US typically starts at $150K/yr before media spend, with DV360 fees running \~10–15% of open-auction spend and \~4% for YouTube/Programmatic Guaranteed.
- **Setup** - Heavy (1–3 months) · requires dedicated admin
- **Stack** - requires Google account / Google Workspace for auth and admin, Google Marketing Platform contract (via Google or reseller); complements Google Analytics 4 / Analytics 360, Google BigQuery, Search Ads 360, Salesforce CRM, LiveRamp / clean-room identity, AppsFlyer / mobile attribution partner
- **Scale fit** - Enterprise (200+ employees (enterprise and large agency))
- **Breaks at scale** - Cross-channel attribution still requires external data unification (e.g. BigQuery + Meridian MMM); DV360 native reporting does not connect with non-Google channels, creating measurement gaps for advertisers running significant Meta, Amazon, or programmatic-direct spend.
- **Buying motion** - RFP-led · high procurement

---

- **Compliance** - ISO 27001, SOC 2 Type 2, ISO 27017, ISO 27018, ISO 27701, GDPR, LGPD, FedRAMP (Google Workspace/Cloud layer)
- **Auth** - SSO, SAML, OAuth, MFA
- **Major integrations** - Google Analytics 4 / Analytics 360, Google BigQuery, Search Ads 360, AppsFlyer, LiveRamp, Netflix Ads, Disney Ad Server, Salesforce (via data connectors)
- **Flags** - AI-native · API
- **Deployment** - SaaS

---

- *Strongest* - **Exclusive YouTube programmatic inventory.** DV360 is the only DSP with direct programmatic access to YouTube, including connected TV, live sports, and creator inventory via Pause Ads and Creator Takeovers.
- *Strong* - **Gemini-native media planning.** As of 2025-2026, Gemini AI is embedded directly into DV360's planning and buying workflow - marketers upload a brief and Gemini auto-generates cross-channel campaign structures, audience segments, forecasts, and budgets with one-click activation.
- *Strong* - **Unified measurement across ad server and DSP.** CM360 acts as the single ad server and measurement layer across all DSPs and direct buys, giving agencies a deduplicated, cross-channel view of impressions, clicks, and conversions that competitors cannot replicate without third-party tools.
- *Strong* - **First-party data activation at scale.** Tight integration with GA4 audiences, Google Ads Data Hub, and retail data partnerships (e.g. Kroger SKU-level attribution) enables first-party audience activation across the open web and YouTube within a single contract.
- *Mature* - **Tag management + trafficking in one stack.** GTM/GTM 360 feeds clean, consent-aware tag data directly into CM360 and DV360, eliminating the external TMS integration step required by competing ad stacks.

---

- **Vendor** - Founded 2018 · subsidiary · Subsidiary of Alphabet Inc. (NASDAQ: GOOGL) · Stability: Stable
- **Recent 12 mo** - Google Marketing Live 2026 (May 2026): launched Ask Advisor unified Gemini agent spanning GMP, Google Ads, and Merchant Center; Gemini folded into DV360 media planning and buying (March 2026 Newfronts); Netflix exchange inventory added to DV360; Disney live-sports certification for DV360; Kroger shopper-data integration with SKU-level attribution; Meridian MMM integrated into Analytics 360. No material layoffs or leadership changes specific to GMP reported.
- **Support** - channels: Dedicated Google account team (high-spend clients), Certified GMP partner / reseller support, Google Help Center / community, Email (via partner) · Quality: Mixed
- **Common complaints** - Steep learning curve and complex interface, Slow creative upload and trafficking sheet processing, Support response times are slow when issues escalate beyond the partner layer

---

- **Contract:** Annual · **Migration:** High · **Data export:** Both
- Historical audience segments, Floodlight conversion tags, and attribution history live inside Google's walled garden; migrating to an independent DSP or ad server requires rebuilding tracking infrastructure, re-tagging properties, and accepting measurement discontinuity - a process that typically spans months and significant PS cost.

---



- [**Skai**](https://skai.io/) *Omnichannel Commerce Media Platform* - Pick instead if your locked plan is dominated by retail media networks + paid search + paid social across 100+ publishers rather than open-web programmatic - Skai handles the per-publisher structure (step 2) where Basis/TTD/DV360 lean programmatic.
- [**Smartly.io**](https://www.smartly.io/) *AI Multi-Channel Ad Platform* - Pick instead if the plan is paid social + CTV creative-heavy (Meta/TikTok/Snap/Pinterest) and step 2 is really 'spin up thousands of creative variants per audience' rather than per-DSP IO/line-item structure.
- [**albert.ai**](https://albert.ai/) *Autonomous paid media AI* - Pick instead if you want steps 4 and 6 (bidding + monitoring) fully autonomous across Google/Meta/TikTok/DV360 inside your existing ad accounts, and you're willing to give up trader-level control of the structure.
- [**Lotame**](https://www.lotame.com/) *Data collaboration & identity platform* - Pick instead as a complement (not a replacement) when step 3 (audience mapping) is the hardest part of the plan - Panorama ID + the data marketplace feed segments into whichever DSP you're using for steps 2 and 6.
- [**Northbeam**](https://www.northbeam.io/) *Ecommerce marketing attribution* - Pick instead as a measurement complement when the agency's plan is DTC ecommerce and step 6 monitoring needs cross-channel attribution feeding back into the DSPs via Apex - Northbeam doesn't set up campaigns, but it fixes the signal layer.

---



**Custom wins more often for setup than for trafficking.** Trafficking is mostly deterministic - vendor APIs solve it. Campaign setup carries more org-specific judgment: how your agency splits budget across DSPs, how flighting responds to performance, how your taxonomy handles multi-client conflicts. Off-the-shelf platforms model *your agency's* logic only as far as their configuration headroom allows.

Custom earns the investment when setup encodes real agency judgment:

- Cross-DSP budget-allocation logic that rebalances spend by performance
- Proprietary naming taxonomy with multi-client conflict and isolation rules
- Performance-based flighting - pacing logic that shifts on early signal
- Deep integration with an in-house planning tool the DSPs can't ingest from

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

### When OTS Is Enough

If your desk runs a normal mix of programmatic and social across standard DSPs, with a naming convention that fits on a page, an off-the-shelf platform - TTD Kokai, DV360, or Smartly.io - covers most of the value. The custom path earns its complexity only when setup is genuinely fused with agency-specific judgment downstream.

---



**Goal:** Land setup automation without eroding trader confidence in the build or breaking a live campaign on rollout day.

- **Scope the pilot:** One DSP (whichever your desk builds in most), one client, one campaign type - e.g., always-on programmatic for a single retainer. Run build-only first; traders still launch.
- **Set expectations:** AI generates the structure and validation; traders own bid strategy and launch. Expect to edit 20–40% of first builds, mostly on bid strategy and audience nuance.
- **Run side-by-side:** For 3–6 weeks, compare AI-generated structures against manually built ones. Track setup time, errors caught pre- vs. post-launch, and plan-adherence.
- **Show it live:** Demo before / after on a real campaign in a trading-desk standup.
- **Measure outcomes:** Signoff-to-live cycle time, setup errors per 100 campaigns, weekly build hours, trader satisfaction. Compare pilot client to a control client.
- **Create a correction loop:** Traders flag bad structures and taxonomy edge cases; use corrections to refine prompts and API templates. Weekly review with the Head of Media for the first 6–8 weeks.
- **Expand deliberately:** Add DSPs one at a time, clients gradually. Add automated launch only after 60+ days of trusted structure with a negligible error rate.

---

- First campaign for a new client (no plan or taxonomy precedent)
- New DSP the agent has insufficient ground truth for
- Any campaign above a defined budget threshold (e.g., $100K+ in flight)
- Non-standard structure - custom attribution windows, cross-platform budget pooling, unusual flighting
- **Top-client override** - any top-5 client campaign passes through senior trader review regardless of AI confidence

Phase 2 expands into automated launch for low-risk recurring campaigns and mid-flight structural suggestions. Phase 3 chains setup with in-flight optimisation, pacing management, and reporting prep, with HITL approval at each gate.

---



Campaign setup feels mechanical but isn't entirely, and traders know the difference. The transcription is drudgery; the structural judgment inside it is craft. An agent that takes the whole task risks taking the craft with the drudgery - handle the rollout carefully.

- **Control & Trust:** AI builds the structure; traders own bid strategy and launch. Every field cites its source - budget from plan row 7, audience from the named DMP segment - so a sceptical trader can trace any value back to the signed plan and override freely.
- **Cognitive Load:** Surface the built structure inside the existing workflow - the DSP UI, the plan sheet, the project board. Don't add a tab. It should feel like an upgrade to the build template, not a tool to babysit.
- **Motivation:** Less transcription, more trading. The agent gives traders their launch weeks back and shifts hours toward performance work. Track what traders care about: campaigns launched per week, time on optimisation vs. setup.
- **Identity:** Position the agent as the trader's build assistant, not their replacement. It handles the deterministic translation; the trader handles the judgment - bid strategy, audience nuance, the cross-platform calls no API resolves. The role tilts from "campaign assembler" to "performance trader."

---

**Change Management Team.** As with every agent deployment, four equivalent job duties need to ideally be in place: CIO / CAIO-level coverage top down, an AI Lead and Department Lead working closely together to embed the agent into existing workflows, and an AI Champion driving on-the-ground adoption, training, and feedback capture. Conducting AI's training on these roles launches shortly.

**Secure a manager-level rollout sponsor - Head of Media or Trading Director - before the pilot starts.** Rollouts without senior sponsorship stall: traders read tool changes as a verdict on the precision they've built their reputation on. With a credible sponsor publicly using and refining the agent, adoption follows.

Expect 1–2 traders per desk to resist initially - that's normal, not a rollout failure. The most experienced trader often resists hardest: their fluency across every DSP's quirks *is* their differentiation, and an agent that replicates it can feel like a threat.

Some traders will feel surveilled if build time and error rates become individually visible. Address it head-on: the agent measures the build, not the trader. Make the criteria visible, and don't tie error rates to performance reviews during the pilot.

---



Campaign setup touches client-confidential media plans, audience data flowing from DMPs / CDPs into DSPs, and ad-tech vendor APIs operating across jurisdictions. Several frameworks apply:

- **GDPR (EU / UK):** Audience segments may be built on personal data - confirm each has a documented lawful basis and respects consent state. The agent assigns audiences defined in the plan; it must not create or infer new ones.
- **GDPR Article 22:** If the agent ever launches without human review, apply HITL gates. **Safeguard pattern:** require trader sign-off before launch; log when the agent flags plan ambiguities or budget mismatches; surface those in periodic review.
- **CCPA / CPRA (California):** Honour opt-out and deletion requests where consumer data flows through audience segments and conversion tracking. Ensure DMP / CDP and DSP vendors are CCPA-compliant.
- **IP and client confidentiality:** Media plans, budgets, and audience strategy are client property - don't store them in shared model memory; use enterprise no-training tiers. Multi-client agencies must prevent cross-pollination between competing clients via audience isolation and access scoping.
- **Vendor sourcing:** Review where ad-tech and audience vendors source data, run inference, and persist it. Reputable vendors disclose transparently; pressure those who don't.
- **Data residency:** Confirm where campaign data, audience uploads, and plan exports are stored. EU / UK clients increasingly require regional residency; most US ad-tech vendors require SCCs.
- **MIT V4 risk taxonomy:** Classified **Safe** - campaign setup translates an approved plan into platform structure and makes no autonomous spend or targeting decisions. Residual data-integrity risk is mitigated by plan-source citation, trader sign-off, and post-launch monitoring.
- **SOC 2:** CC criteria default. Confidentiality criterion (C) elevated given client-confidential media plans and audience data - specifically C1.1 and C1.2.
- **EU AI Act:** Campaign setup automation is currently classified as Minimal Risk - no high-risk obligations apply. Watch the classification if you chain into autonomous budget allocation or bidding.
- **Auditability:** Keep logs of every plan input, generated structure, trader edit, and launched campaign for at least 24 months. Provide override and roll-back mechanisms for live campaigns.

Review with legal / security teams before rollout, particularly for agencies handling regulated-vertical clients (pharma, finance, alcohol, gambling, kids' brands), EU / UK consumer data, or audience data crossing jurisdictions.

---



Campaign Setup is the Phase 3 agent that turns launch week from a transcription marathon into a judgment review. The work between a signed plan and a live campaign still decides whether the campaign matches what the client bought - the question is whether the trader spends the week trading or typing.

The math is straightforward; the discipline is harder. One DSP, one client, one campaign type. Prove the structure holds against the signed plan, build trust through transparency, and expand only after each prior layer has earned it.

Done well, this agent doesn't replace the trader - it gives them their launch weeks back, so the judgment the role is for goes to bid strategy instead of re-keying a spreadsheet into a DSP.
