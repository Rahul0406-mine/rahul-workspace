Every cab receipt buried in a producer's inbox, every freelance invoice paid and forgotten, every courier charge missed at month-end is margin you've already spent - and never billed back.

---



Most mid-market agencies leak between 1% and 4% of project revenue through out-of-pocket and production costs that never make it onto a client invoice. The expense was paid. The job ran. Nobody chased the receipt.

This agent watches the agency's expense, AP, and corporate-card systems for project-coded out-of-pockets - freelancer invoices, courier charges, location fees, print, props, talent buyouts, travel, software hire - matches each cost to its SOW pass-through clause, applies the agreed markup, and drafts a reimbursable line item on the next milestone or monthly recharge invoice. The finance team's first action moves from *"hunt for what we forgot to bill"* to *"approve what's already collated."*

Mid-market agencies running 50–200 active projects typically recover **40–120 hours per month** of producer and finance time, capture **1–4% of project revenue** that was previously absorbed, and cut OOP-recovery latency from 30–90 days to 5–10. On a $20M agency that is usually **$200K–$800K in recovered annual revenue**, before any labour savings.

This is an off-the-shelf workflow. Modern expense and PM platforms handle the mechanics - the work is wiring the pipes between expense capture, project coding, and billing. Start with one practice or one client. Prove the recovery. Expand from there.

**Off-the-shelf options worth comparing:** Ramp or Brex + Workamajig / Productive.io (Corporate card plus agency PSA), scoro (Professional Services Automation), Forecast (AI-native PSA platform). For out-of-pocket recovery, custom is rarely the right answer. Capture, coding, markup, approval, and recharge are well solved by modern OTS platforms. Custom earns its complexity only in narrow cases:. Full build-vs-buy framing in When Custom Implementation Wins below.

---



Before automation, OOP recovery in most agencies looks something like this:

**Trigger:** A project-related cost is incurred - a freelancer invoice lands in AP, a producer charges a corporate card for a courier or props, a talent buyout fee is paid, a stock-image licence is bought, a casting venue is hired.

**Human steps:**

1. **Expense captured (sort of):** Producer pays via card or routes a freelancer invoice through Bill.com / Xero / NetSuite. Project coding gets entered correctly maybe 70–80% of the time; the rest sit miscoded or against a generic overhead bucket.
2. **Month-end scramble:** Producer or AM pulls card statements, AP reports, and a freelancer log, and reconstructs which costs belong to which milestone. Receipts are missing. Memo lines are cryptic.
3. **SOW reconciliation:** Someone opens the SOW, finds the pass-through clause ("third-party costs recharged at cost plus 17.65%" or "production budget billed against approved estimate"), and decides which costs qualify.
4. **Markup and draft:** A line item gets added to a working invoice - sometimes itemised, sometimes lumped under "production costs," depending on how much the AM trusts the client.
5. **Internal approval:** AM reviews for client palatability, finance for accuracy, ECD or MD occasionally weighs in on larger or sensitive items.
6. **Send (or quietly absorb):** Approved items go on the next milestone or monthly recharge invoice. Anything contested, unclear, or too late to chase gets written off - and the producer learns not to bother surfacing borderline costs next time.

**Outcome:** Recharge latency runs 30–90 days from spend. A meaningful share of legitimate pass-throughs are forgotten, miscoded, or written off rather than chased. Margin leaks quietly through the cracks no one is rewarded for closing.

---

This process is not laziness - it evolved for legitimate reasons. SOWs treat pass-throughs differently from project to project: some are cost-plus, some are inside a fixed production budget, some are capped at an approved estimate. Producers want flexibility to spend without queueing every receipt past finance. Account managers protect client trust and won't recharge anything the client hasn't been pre-warned about. The manual layer exists to make sure pass-through invoices match what the client believes they agreed to.

But the cost compounds at scale. A mid-market agency burns 40–120 hours a month on the mechanics of pulling, coding, marking up, and recharging out-of-pocket spend. Worse, the *delay* itself is what drives the leakage: by the time the producer tries to recharge a $1,800 courier and props bill from six weeks ago, the milestone has been invoiced, the client has paid, and re-opening it isn't worth the relationship cost.

The process built to protect client trust became the bottleneck that quietly bleeds the agency's margin.

---



The agent watches expense and AP feeds in real time, attaches every project-coded cost to its SOW pass-through clause, applies the right markup, drafts the recharge line, and hands a near-final invoice line to the AM instead of a forgotten receipt at month-end.

**Trigger:** A cost lands in any monitored system - corporate card swipe, AP bill posted, freelancer invoice approved, expense report submitted, software-hire invoice received.

**AI steps:**

1. **Capture and code:** Ingests the transaction with receipt OCR and vendor lookup, infers the project from card holder, vendor pattern, project tags, and recent calendar activity. Confidence-scored project codes auto-apply above threshold; below threshold it asks the producer one question in Slack or email.
2. **SOW clause matching:** Maps the cost type (freelancer / courier / talent / print / travel / software) to the right SOW pass-through clause - cost-plus, included in fixed fee, against production estimate, capped, or non-billable.
3. **Markup and tax handling:** Applies the agreed markup (commonly 17.65% to net cost-plus-15%, sometimes 10–20%), withholding for freelancers where required, VAT / GST treatment, and FX conversion for multi-currency pass-throughs.
4. **Recharge draft:** Generates a clean recharge line - vendor name optionally suppressed, description in client-facing language, supporting receipt attached, variance against approved budget visible.
5. **HITL approval:** Routes to producer (for coding sanity), AM (for client palatability), and finance (for accuracy). Out-of-budget items, sensitive vendor names, and any cost over a threshold are gated for explicit approval.
6. **Post and attach:** Approved recharges queue against the next milestone or monthly recharge run, sync to the GL, and register against the project's pass-through budget so the AM sees burn-down in real time.

**Outcome:** OOP recharge latency drops from 30–90 days to 5–10. Capture rates rise sharply - 1–4% of project revenue that was leaking begins to flow. Producers stop being part-time bookkeepers. Finance shifts from forensics to review.

---

- **Customer:** Recharge invoices arrive promptly with clear references to the SOW clause and itemised supporting detail. Disputes drop because the trail of *what was spent, on what, for which milestone* is explicit. Clients who hate "surprise" recharge bills at quarter-end get visibility instead.
- **Employee:** Producers stop chasing receipts and re-coding card statements. Finance gets a queue of clean drafts instead of a forensic puzzle. The work shifts from reconciliation to judgment - and producers reclaim the creative oversight time the role was supposed to be about.
- **Business:** Faster cash conversion on pass-through spend (cash leaves and comes back in weeks, not quarters), measurable recovery of leaked recharges, cleaner project-level margin reporting, and a finance function that stops dreading month-end pass-through cleanup. On a $20M agency this commonly returns **$200K–$800K** in year-one captured revenue plus reduced working-capital drag.

---

**Concrete ROI Estimations** - $20M agency, \~120 active projects, \~600 billable OOP transactions / month:

- Manual handling time: \~10 min / transaction × 600 = **100 hours / month** across producer, AM, and finance time
- Blended fully loaded cost: $70–$100 / hour
- **Recovered labour: $7,000–$10,000 / month** (\~$84K–$120K / year)
- Leakage recovery: 1–4% of project revenue captured = **$200K–$800K / year** on a $20M book
- Cash acceleration: 30–60 days faster recharge on \~$500K monthly pass-through volume = **$500K–$1M one-time working-capital release** in year one
- **Typical payback: 2–4 months on OTS subscription cost; 6–10 months including integration spend**

---

**Downside scenario:** if leakage recovery is only 0.5% of project revenue and cash acceleration is just 15–20 days, labour recovery alone still yields a 6–9 month payback against typical OTS subscription cost. The labour case stands on its own. Leakage recovery is the multiplier.

Validate OOP transaction volume, current recharge latency, blended hourly cost, and historical write-off rate with finance and the production heads before projecting. Leakage capture is real but agency-specific - best confirmed via controlled pilot on a single practice. The labour math is the floor.

---



Recovering out-of-pocket production costs in 5-10 days with <0.5% leakage requires three things most tools don't combine: clean capture at the card/receipt level, a project/SOW model that knows how to attach a cost to a clause and apply markup, and an invoice pathway that actually puts the line item in front of the client. The composite Ramp/Brex + Workamajig/Productive stack is the most explicit fit because Productive natively supports configurable client markup on tracked expenses, while Scoro and Forecast offer all-in-one mid-market PSA alternatives where capture-to-invoice lives inside one platform - Scoro leaning operational/EU-friendly and Forecast leaning AI-assisted estimating. None of the three handle SOW-clause matching automatically; that step remains the HITL gate in every option.



---

*Vendor research reviewed 31 May 2026 · refreshed monthly.*

---

### Ramp or Brex + Workamajig / Productive.io

[*Website Link*](https://www.brex.com/)*&#x20;· Corporate Card plus Agency PSA · Match 9/10 · Confidence: High*


---

TL;DR - Best if you're a US-based marketing or advertising agency (10-200 staff) that wants AI-coded card capture flowing into a PSA that already understands agency markup, media-buy reconciliation, and project-actuals-to-invoice in one motion. Coverage gap: Step 2 (SOW-clause matching) is the weakest link; consider an SOW intake tool or a Clause-aware contract repository upstream so project codes align cleanly to billable categories.





Pick for this workflow if - You're a US-based marketing or advertising agency (10-200 staff) that wants AI-coded card capture flowing into a PSA that already understands agency markup, media-buy reconciliation, and project-actuals-to-invoice in one motion.

Skip for this workflow if - You're under 5 people (Workamajig's 10-user minimum kills the economics) or you need primary card issuance outside the US - both card layers are US-anchored.

Gotcha - The composite stack means two implementations, two admins, and the SOW-clause match in step 2 still has to be wired by hand between Ramp's coding and Productive/Workamajig's budget structure - no vendor in the stack does it natively.

Coverage gap - Step 2 (SOW-clause matching) is the weakest link; consider an SOW intake tool or a Clause-aware contract repository upstream so project codes align cleanly to billable categories.

Vs. top competitor for this workflow - Beats Scoro on step 1 (Ramp's AI receipt coding is materially ahead of Scoro's expense capture) and on step 3 (Productive ships explicit configurable markup); Scoro wins for non-US, single-vendor buyers who don't want to operate two systems.

---


- Issue unlimited physical and virtual cards with per-card spend controls
- Enforce category and vendor spending policies automatically on card swipe
- Auto-collect, match, and code receipts via SMS or Slack
- Route invoice approvals with three-way PO matching and fraud detection
- Track real-time budget vs. actuals across departments and entities
- Issue cards in local currencies across 30+ countries for multi-entity teams
- Run AI-driven expense compliance reviews and policy violation flagging
- Manage project budgets, billing, and profitability from a single PSA
- Plan and rebalance team capacity with visual resource scheduling
- Track billable vs. non-billable time against project margins
- Generate client invoices directly from project actuals and time entries
- Forecast revenue, utilisation, and profit with scenario modelling
- Sync media buy orders and invoices natively within agency workflows
- Convert CRM opportunities into scoped projects with a single action

---

1. **Capture + project-code (AI-assisted)** - Auto-collect, match, and code receipts via SMS or Slack; Run AI-driven expense compliance reviews and policy violation flagging
2. **Match cost to SOW clause** - Manage project budgets, billing, and profitability from a single PSA; Sync media buy orders and invoices natively within agency workflows
3. **Apply markup + tax rules** - Productive natively tracks out-of-pocket expenses against project budgets, supports configurable client markup (e.g., 10% on a $100 expense bills $110), and flows directly into invoicing - purpose-built for agency cost recovery
4. **Draft recharge line item** - Generate client invoices directly from project actuals and time entries; Track billable vs. non-billable time against project margins
5. **Route AM + Finance HITL** - Route invoice approvals with three-way PO matching and fraud detection; Enforce category and vendor spending policies automatically on card swipe
6. **Attach to next invoice / sync GL** - Generate client invoices directly from project actuals and time entries; Workamajig integrates directly with Strata, Mediaocean, GaleForce, and Bionic to pull insertion orders and vendor bills into project cost tracking and client invoices

---

- **Pricing** - Card layer is effectively free (Ramp) or free (Brex Essentials); agency PM layer runs $10–49/seat/month, with Workamajig requiring demo-led sales and a 10-user minimum floor.
- **Setup** - Moderate (Ramp: \~1 week (cards same day, ERP connect in minutes); Brex: days to 2 weeks; Productive: 2–4 weeks self-serve or guided; Workamajig: 2–3 months with structured training) · requires dedicated admin
- **Stack** - requires US bank account or entity (Ramp/Brex); works standalone; complements NetSuite, QuickBooks Online, Xero, Sage Intacct, Workday, AvidXchange (Workamajig), Slack, HubSpot (Productive)
- **Scale fit** - Mid-market (5–500 employees)
- **Breaks at scale** - Productive reporting is less robust at enterprise scale; Workamajig UI and load times degrade under very large concurrent project counts; Ramp Free tier inadequate for multi-entity or NetSuite shops.
- **Buying motion** - self-serve · trial available for serious eval · medium procurement

---

- **Compliance** - SOC 2 Type II (Ramp, Brex), PCI-DSS (Ramp, Brex), SOC 1 Type II (Brex), FINRA (Brex), GDPR (Productive.io), CCPA (Productive.io)
- **Auth** - SSO, SAML, OAuth, MFA, SCIM
- **Major integrations** - QuickBooks (Ramp, Brex, Productive), NetSuite (Ramp, Brex, Productive), Xero (Ramp, Brex, Productive), Sage Intacct (Ramp, Brex), Workday (Ramp, Brex), Slack (Ramp, Brex, Workamajig), Okta (Ramp, Brex), HubSpot (Productive)
- **Flags** - AI-native · API · Mobile app · Free tier · Trial
- **Deployment** - SaaS

---

- *Strongest* - **Ramp AI policy enforcement agents.** Ramp deploys AI agents that automatically review 100% of expenses, approve low-risk spend, flag violations, and code transactions at 90%+ accuracy - reducing month-end close effort dramatically.
- *Strongest* - **Workamajig media-buy integration.** Workamajig integrates directly with Strata, Mediaocean, GaleForce, and Bionic to pull insertion orders and vendor bills into project cost tracking and client invoices - unique in advertising agency workflows.
- *Strongest* - **Ramp zero-cost base tier.** Ramp's free tier includes unlimited physical and virtual cards, expense management, bill pay, accounting automation, and API access with no per-seat or platform fees - lowest total cost of ownership at base.
- *Strong* - **Productive production cost markup billing.** Productive natively tracks out-of-pocket expenses against project budgets, supports configurable client markup (e.g., 10% on a $100 expense bills $110), and flows directly into invoicing - purpose-built for agency cost recovery.
- *Strong* - **Brex global multi-entity card issuance.** Brex issues local-currency corporate cards in 40+ countries with automated VAT tracking and multi-entity ERP sync, making it the strongest card layer for agencies with international operations.

---

- **Vendor** - Founded 2019 · Private · Ramp: Series E-2, $32B valuation (Nov 2025), $2.3B total raised; Brex: acquired by Capital One April 2026 for $5.15B (now Subsidiary); Productive: bootstrapped/profitable, founded 2014; Workamajig: privately held by Creative Manager Inc., founded 2001 · Stability: Stable
- **Recent 12 mo** - Ramp: revenue \~$700M ARR (doubled YoY), launched AI procurement agents, named CNBC Disruptor 50; Brex: Capital One acquisition completed April 2026, hit $700M ARR, first operating cash-flow positive; Productive: launched Productive 5.0 with AI Agents, Skills, Connectors, and MCP Server; Workamajig: AvidXchange became exclusive embedded AP partner, new customizable dashboards
- **Support** - G2 4.65 · Channels: Email, Live chat, Phone, Help center / knowledge base, Dedicated account manager (Enterprise tiers), Zoom/webinar training (Workamajig), SMS and WhatsApp (Brex) · Quality: Mixed
- **Common complaints** - Ramp: slow email response, bot-heavy first contact, limited AP automation depth, Workamajig: steep learning curve, clunky UI, laggy load times, Productive: reporting gaps (no Net Revenue reporting), limited task features vs. dedicated PM tools, support only during business hours

---

- **Contract:** Both · **Migration:** Medium · **Data export:** Both
- Ramp and Brex offer clean CSV and API export with no reported data lock-in; Productive and Workamajig store deep project history, billing data, and accounting entries - particularly Workamajig's integrated accounting makes clean extraction complex.

---

### Scoro

[*Website Link*](https://www.scoro.com/)*&#x20;· Professional Services Automation · Match 8/10 · Confidence: High*


---

TL;DR - Best if you want a single-vendor, mid-market PSA (especially in EU/ANZ) where quote → expense → invoice lives in one platform and you don't want to operate a separate card-management stack. Coverage gap: Step 1 capture is thin compared to the Ramp/Brex composite; pair with a dedicated card/expense layer (Pleo, Payhawk, or Brex) if receipt-side leakage is the main loss driver.





Pick for this workflow if - You want a single-vendor, mid-market PSA (especially in EU/ANZ) where quote → expense → invoice lives in one platform and you don't want to operate a separate card-management stack.

Skip for this workflow if - Your capture volume is heavy on corporate-card receipts - Scoro's expense capture is utility-grade and lacks the AI coding depth of Ramp/Brex.

Gotcha - Scoro's approval routing is generic workflow tooling, not a purpose-built AM + Finance HITL queue - expect to configure the dual-approval gate yourself.

Coverage gap - Step 1 capture is thin compared to the Ramp/Brex composite; pair with a dedicated card/expense layer (Pleo, Payhawk, or Brex) if receipt-side leakage is the main loss driver.

Vs. top competitor for this workflow - Loses to the Ramp+Productive stack on steps 1 and 3 (weaker AI capture, no explicit configurable markup widget) but wins on operational simplicity - one login, one admin, one contract - and is materially cheaper at <50 seats.

---

- Create project quotes with automated cost and margin estimation
- Track budget burn in real time against planned vs actual costs
- Plan and assign resources with drag-and-drop capacity scheduling
- Visualise team utilisation via colour-coded heatmap reports
- Log billable and non-billable time with background timer
- Manage recurring retainer work with rollover tracking
- Generate invoices automatically from approved quotes
- Capture supplier bills and employee expenses against projects
- Forecast project profitability by role, service, and client
- Run Gantt and Kanban views across project tasks and dependencies
- Query business data in natural language via AI assistant (ELI)
- Report across 47 pre-built templates for financial and performance analysis
- Sync calendars and auto-log meeting time to projects

---

1. **Capture + project-code (AI-assisted)** - Capture supplier bills and employee expenses against projects
2. **Match cost to SOW clause** - Create project quotes with automated cost and margin estimation; Track budget burn in real time against planned vs actual costs
3. **Apply markup + tax rules** - Create project quotes with automated cost and margin estimation; Forecast project profitability by role, service, and client
4. **Draft recharge line item** - Generate invoices automatically from approved quotes; Capture supplier bills and employee expenses against projects
5. **Route AM + Finance HITL** - Query business data in natural language via AI assistant (ELI)
6. **Attach to next invoice / sync GL** - Generate invoices automatically from approved quotes

---

- **Pricing** - Four tiers from $19.90/user/mo (Core) to $49.90/user/mo (Performance), with retainer and revenue-recognition features gated to upper tiers; Enterprise pricing on request.
- **Setup** - Moderate (2–6 weeks)
- **Stack** - works standalone; complements Xero, QuickBooks, HubSpot, Salesforce, Slack, Stripe, Expensify
- **Scale fit** - Mid-market (20–500 employees)
- **Breaks at scale** - At 500+ users, enterprise governance features (advanced role hierarchies, multi-entity consolidation, dedicated SLAs) are limited compared to heavyweight PSA platforms like Kantata or Certinia.
- **Buying motion** - self-serve · trial available for serious eval · low procurement

---

- **Compliance** - ISO 27001, GDPR
- **Auth** - SSO, SAML, SCIM
- **Major integrations** - Xero, QuickBooks, HubSpot, Salesforce, Zapier, Stripe, Okta, Google Drive
- **Flags** - API · Mobile app · Trial
- **Deployment** - SaaS

---

- *Strong* - **Unified project-to-invoice PSA.** Scoro combines CRM, project management, time tracking, resource planning, quoting, and invoicing in a single platform, eliminating the tool-switching common in agencies and consultancies.
- *Strong* - **Real-time project profitability tracking.** Budget vs. actuals and margin visibility are surfaced at the project and account level in real time, not just in post-period reports.
- *Strong* - **Native retainer management.** Growth and higher plans include purpose-built retainer management with automatic rollover tracking and utilisation monitoring, a differentiator for recurring-revenue agencies.
- *Mature* - **Revenue recognition and profit forecasting.** Performance plan includes revenue recognition rules and forward-looking profit forecasts, capabilities usually only found in heavier enterprise PSA tools.
- *Emerging* - **MCP server for AI orchestration.** Scoro launched a native MCP server (early 2026) enabling integration with Claude, ChatGPT, and other AI agents to query and manipulate Scoro data via natural language.

---

- **Vendor** - Founded 2013 · Private · Series B · Stability: Stable
- **Recent 12 mo** - Acquired Envoice (Estonian AI expense/bill management company) in January 2026 to expand financial automation; launched native MCP server for AI integration; introduced subtasks and automated retainer watchdogs. No reported layoffs or leadership changes. \~145 employees.
- **Support** - G2 4.5 · Channels: Email, Chat, Community · Quality: Mixed
- **Common complaints** - Steep initial setup and learning curve, Pricing feels expensive for small teams, Some UI areas described as cumbersome or outdated

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** Both
- Data is exportable via CSV and API, but deep reliance on Scoro's unified financial and project model means migrating to a different PSA requires re-mapping billing, time, and project history across multiple modules.

---

### Forecast

[*Website Link*](https://www.forecast.app/)*&#x20;· AI-native PSA Platform · Match 7/10 · Confidence: Medium*

---

TL;DR - Best if you're a 15-200 person services firm that wants AI-assisted project estimates and rate-card-driven billing in one PSA, and you can live with bolt-on approval tooling for the HITL step. Coverage gap: Step 5 (AM + Finance HITL routing) has no native approval workflow surfaced in the capability set - pair with a lightweight approval tool or use a manual review gate in invoicing.





Pick for this workflow if - You're a 15-200 person services firm that wants AI-assisted project estimates and rate-card-driven billing in one PSA, and you can live with bolt-on approval tooling for the HITL step.

Skip for this workflow if - You're under 15 users (vendor explicitly discourages it) or operate across many currencies/time zones - internationalisation is a known weak point.

Gotcha - Forecast is demo-only with no published pricing and is post-acquisition - buyer should pressure-test roadmap commitments on the billing/expense modules before signing a multi-year contract.

Coverage gap - Step 5 (AM + Finance HITL routing) has no native approval workflow surfaced in the capability set - pair with a lightweight approval tool or use a manual review gate in invoicing.

Vs. top competitor for this workflow - Beats Scoro on AI-assisted estimation and firm-specific learning (step 1-2 intelligence) but trails Scoro on the operational HITL/approval side and on transparent pricing.

---


- Track time with AI-assisted timesheet suggestions
- Allocate resources with soft and hard booking modes
- Plan project scope and set baselines to track deviations
- Visualise project timelines and dependencies via Gantt charts
- Manage client retainers with daily/weekly/monthly visibility
- Create and apply custom rate cards for billing consistency
- Recognise revenue in line with regulatory standards
- Generate invoices and track billing against project budgets
- Monitor portfolio-wide utilisation in real time
- Run capacity planning and demand forecasting across teams
- Report on project financials and margin at portfolio level
- Set and track project milestones against schedule
- Manage project expenses within the project workflow
- Plan sprints using story points with dedicated sprint settings
- Integrate CRM, ERP, and dev tools (HubSpot, Sage, Jira, GitHub)

---

1. **Capture + project-code (AI-assisted)** - Manage project expenses within the project workflow; Track time with AI-assisted timesheet suggestions
2. **Match cost to SOW clause** - Plan project scope and set baselines to track deviations; Set project budgets (fixed fee, T\&M, or hours) with live burn tracking
3. **Apply markup + tax rules** - Create and apply custom rate cards for billing consistency; Recognise revenue in line with regulatory standards
4. **Draft recharge line item** - Generate invoices and track billing against project budgets
5. **Route AM + Finance HITL** - *not covered natively*
6. **Attach to next invoice / sync GL** - Generate invoices and track billing against project budgets; Integrate CRM, ERP, and dev tools (HubSpot, Sage, Jira, GitHub)

---

- **Pricing** - Forecast sells a single packaged offering on a custom quote basis with no published tier pricing; the vendor advises against deployments below \~15 users.
- **Setup** - Moderate (4-8 weeks)
- **Stack** - works standalone; complements Salesforce, HubSpot, Pipedrive, Jira Cloud, GitHub, Slack, BambooHR, HiBob, Sage Intacct, QuickBooks, Xero
- **Scale fit** - Mid-market (15–500 employees)
- **Breaks at scale** - Internationalisation support is rated low - limited multi-currency and time-zone handling makes it a poor fit for globally distributed professional services firms; also noted as weak for long-range (12+ month) portfolio forecasting.
- **Buying motion** - demo-led · medium procurement

---

- **Compliance** - SOC 2 Type I, GDPR
- **Auth** - SSO, SAML, MFA, SCIM
- **Major integrations** - Salesforce, HubSpot, Jira Cloud, Sage Intacct, QuickBooks, Xero, Slack, BambooHR
- **Flags** - AI-native · API · Mobile app
- **Deployment** - SaaS

---

- *Strongest* - **Firm-specific AI estimates.** AI learns from top performers within the client's own organisation to produce task duration and staffing recommendations, rather than using generic benchmarks.
- *Strong* - **Unified PSA with native financials.** Projects, resource allocation, rate cards, revenue recognition, and invoicing are natively integrated - not assembled from modules or third-party apps.
- *Strong* - **Retainer and recurring revenue management.** Native retainer management tracks recurring client budgets and burn against ongoing delivery, a gap in most competing project management tools.
- *Strong* - **Placeholder-based demand planning.** Teams can model capacity demand using role placeholders before named resources are assigned, enabling pipeline-driven workforce planning ahead of confirmed headcount.
- *Strong* - **Real-time margin and budget risk surfacing.** Predicted variance, budget overrun detection, and margin risk alerts are surfaced proactively across all active client engagements in a single view.

---

- **Vendor** - Founded 2016 · subsidiary · Acquired by Accelo (July 2025) · Stability: Watching
- **Recent 12 mo** - Acquired by Accelo (PSA platform backed by Bow River Capital and Level Equity) on July 22, 2025. Forecast's \~75 employees joined Accelo; founder Dennis Kayser became SVP of Product AI. No product consolidation or end-of-life timeline has been announced, and the Forecast brand and site continue to be actively maintained as of mid-2026.
- **Support** - G2 4.0 · Channels: Email, Chat · Quality: Mixed
- **Common complaints** - Steep learning curve before getting useful outputs, Mobile app largely neglected (iOS last updated October 2021, rated 2.5/5), Reporting capabilities considered limited by power users

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** API
- As a full PSA covering projects, resources, timesheets, and financials, migrating away requires extracting tightly coupled data from multiple modules, though the public REST API provides a programmatic export path.

---

### Other Worth Considering

- [**Ramp Plus + a BI / narrative layer (Hex, Looker, Mode)**](https://ramp.com/) *Spend management + BI narration* - Pick instead if step 1 (AI capture + auto-coding) is your dominant pain and you'll handle markup/recharge inside an existing PSA or ERP - Ramp's AI coding agents are best-in-class but it doesn't draft client recharge line items.
- [**SAP Concur**](https://www.concur.com/) *Travel & Expense Management* - Pick instead if you're an enterprise agency inside an SAP shop where receipt capture, policy enforcement, and AP must roll into S/4HANA - but accept that the recharge/markup logic still has to live in a downstream PSA or billing system.
- [**Xero**](https://www.xero.com/) *Cloud accounting software* - Pick instead if you're a sub-20-person agency where the GL is the system of record and a lightweight billable-expense workflow inside Xero (with mobile receipt capture) is enough - leakage tolerance will be higher than 0.5% without a PSA layer.
- [**Tipalti**](https://tipalti.com/) *Global AP automation & mass payments* - Pick instead if the cost-recovery problem is dominated by cross-border freelance/vendor invoicing (production crews, international suppliers) and you need global tax compliance on the inbound side - pair with a PSA for the client-recharge side.

---



For out-of-pocket recovery, custom is rarely the right answer. Capture, coding, markup, approval, and recharge are well solved by modern OTS platforms. Custom earns its complexity only in narrow cases:

- Multi-agency JV or pass-through structures where the spending entity, billed entity, and receiving entity differ in non-standard ways
- Highly bespoke markup logic - escalating tiers by spend bracket, vendor-specific overrides, partner-vs-staff blended markups, complex talent residual rules
- A custom PM, time-tracking, or financial system no OTS expense vendor integrates with
- Production-heavy shops (e.g., film / experiential) with unusual budget structures - line-itemised approved estimates, change-order workflows, talent guild requirements - that don't fit standard SOW pass-through models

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

For almost every mid-market agency, OTS is enough. The work is selecting the right tier - Ramp or Brex on card capture, Workamajig / Productive on PM context, or an all-in-one if simplicity beats best-of-breed - and investing in clean integration between the card / AP feed, the PM tool, and the billing platform. The configuration and approval design is where this lesson is won or lost, not vendor selection.

---



**Goal:** Compress OOP recharge latency and close the leakage gap without producers losing flexibility or AMs losing control over what gets shown to the client.

- **Scope the pilot:** Pick one practice (e.g., production) or one client portfolio (5–15 accounts). Run one cost type first - typically freelancer invoices, which are the largest single OOP bucket - before adding cards, expenses, and AP.
- **Set expectations:** AI captures, codes, and drafts; producers, AMs, and finance approve. Nothing leaves the building without human sign-off during pilot. Auto-attach to invoices comes later.
- **Run side-by-side:** For 4–6 weeks, run the agent in parallel with existing month-end OOP reconciliation. Compare on coverage, accuracy, latency, and write-off rate.
- **Show it live:** Demonstrate before / after on a real project in a finance-and-production-leadership meeting. Latency, captured leakage, and approval cycle time become visible numbers.
- **Measure outcomes:** OOP capture rate, recharge latency, write-off dollars, producer and finance hours, dispute volume. Compare pilot portfolio against a control.
- **Create a correction loop:** Producers flag bad project codes, AMs flag client-sensitive recharges, finance flags markup or tax errors. Run a weekly review for the first 8–10 weeks.
- **Expand deliberately:** Add cost types one at a time - freelancers, then corporate cards, then expense reports, then AP-routed third-party invoices. Add auto-attach to invoices only after drafts have been right 95%+ of the time for two consecutive months.

---

- Any recharge above a defined threshold (e.g., $500 per line, or 5% of milestone fee)
- Any cost on a strategic / top-tier client account, regardless of size
- Costs from vendors not previously seen on the project, or vendors with client-sensitive names
- Any line where SOW clause match confidence falls below threshold
- Markup overrides, FX adjustments, or non-standard tax treatments
- **Manual override** - producers and AMs can always pull a recharge from the queue and handle it manually (preserves human judgment on sensitive vendor relationships)

Phase 2 expands into talent and residual recovery, expense reimbursable categorisation by client policy, and pass-through budget burn-down forecasting. Phase 3 chains OOP recovery with milestone billing and capacity planning - the agency starts to see project-level margin in real time, not three weeks after the milestone closed.

---



Out-of-pocket recovery sits on a nerve. Producers manage spending speed. AMs manage client relationships. Finance manages margin. All three have strong, often-conflicting opinions about how OOP should be handled. Treat the rollout as a change in working pattern, not a tool deployment - and secure a manager-level rollout sponsor (Finance Director or MD) **before** pilot. Without that sponsor, every contested recharge becomes a debate, and rollout stalls.

- **Control & Trust:** The agent drafts and recommends - producers, AMs, and finance always approve. Show reasoning behind every project-code and SOW-match decision with citations to the originating expense, receipt, or contract clause. A sceptical AM should be able to see *why* the agent thinks a courier charge is recharge-eligible and dismiss it with one click.
- **Cognitive Load:** Surface drafts inside the tools people already live in - card app for producers, PM tool sidebar for AMs, billing queue for finance. Don't make any of them log into a separate portal. The draft should feel like the next step in their workflow, not a new system to learn.
- **Motivation:** Less reconciliation, more creative oversight for producers. Less client-relationship friction over surprise recharges for AMs. Less forensics, more analysis for finance. Track and share the metric each group cares about: producer hours back, AM dispute volume, finance leakage captured.
- **Identity:** Position the agent as an OOP analyst, not a replacement. The agent does the paperwork; humans do the judgment work that requires understanding the client and the production. The role becomes more strategic; the receipt-chasing drudgery goes away.

---

**Change Management Team.** As with every agent deployment, four equivalent job duties need to ideally be in place: CIO / CAIO-level coverage top down, an AI Lead and Department Lead working closely together to embed the agent into existing workflows, and an AI Champion driving on-the-ground adoption, training, and feedback capture. Conducting AI's training on these roles launches shortly.

Expect 1–2 producers per team to resist initially - typically the ones who view loose OOP handling as part of their creative latitude. That's normal, not a rollout failure. Pair sceptics with early adopters and let the leakage-captured and latency numbers persuade.

Some producers and AMs will feel surveilled - *"is the agent watching my spending?"* Address it head-on: the agent watches project-coded transactions, not personal patterns. Capture decisions go to the producer first, not over their head. The audit trail exists to defend the agency in client disputes and to prove margin to leadership, not to second-guess individual spend. Trust is earned by transparency on the parts that affect the working relationship.

---



Out-of-pocket recovery handles freelancer personal data, client commercial information, vendor invoices, and agency staff expense records. Several frameworks apply:

- **GDPR (EU):** Freelancer invoices, expense submissions, and approval records contain personal data of staff and contractors. Confirm processors (expense platform, AP platform, PM tool, iPaaS layer) are GDPR-compliant and that data subject access / deletion requests can be honoured. Client contact data on recharge invoices is also in scope.
- **GDPR Article 22:** Pure project-coding and SOW-matching automation is generally not "decisions of legal effect" - recharges are reviewed by humans before any client-facing invoice goes out. **Safeguard pattern:** keep producer / AM / finance HITL gates in place, log every auto-decision (project code, SOW clause, markup applied), and ensure no recharge attaches to a client invoice without explicit human approval during pilot and the first 6 months of production.
- **CCPA (California):** Honour deletion and opt-out requests for California-resident freelancers and client contacts. Verify vendor downstream compliance, particularly for any AI-coding vendor that may retain prompts or outputs.
- **Vendor sourcing:** Expense, card, and AP vendors must hold the relevant DPAs and sub-processor disclosures. iPaaS layers (Make, n8n, Workato) sit in the data path - confirm contracts cover this and that no shared LLM training occurs on agency-specific commercial data.
- **Data residency:** Most modern expense and card platforms are US-hosted with EU regions available. For UK / EU freelancer or client data, confirm deployment region and that SCCs are in place for any US data flow.
- **IP / client confidentiality & tax:** Multi-client agencies must verify vendor data-isolation guarantees prevent cross-tenant exposure of vendor lists, pricing, and rate cards. Freelancer pass-throughs may also trigger withholding (1099 in the US, IR35 in the UK, equivalents elsewhere) - the agent applies the treatment; finance still owns the filing position.
- **MIT V4 risk taxonomy:** **Safe.** The risk surface is operational and financial, not safety-critical or rights-impacting. Pricing flows from the SOW, not from AI-derived judgment about the client or freelancer.
- **SOC 2:** CC criteria default. Confidentiality criterion (C) is elevated given that vendor rate cards, freelancer rates, and client pass-through clauses are highly sensitive - particularly C1.1 and C1.2.
- **EU AI Act:** OOP recovery automation is classified as Minimal Risk under the EU AI Act framework. No specific high-risk obligations apply.
- **Auditability:** Maintain logs of cost ingestion, project-code decisions, SOW-clause matches, markup applied, approver identity, and final recharge attachment for at least 7 years or longer if dictated by client MSAs or local tax law.

Review with legal / security teams before rollout, particularly for agencies serving regulated clients (financial services, healthcare, government), operating under client MSAs with audit clauses, handling EU / UK freelancer data through US-hosted expense infrastructure, or running cross-border pass-throughs with withholding-tax exposure.

---



Out-of-pocket and production cost recovery is the lowest-visibility, highest-margin-impact Phase 1 agent for any mid-market agency. Every cab receipt, freelance invoice, and courier charge that never makes it onto a client recharge is margin the agency has already paid for - and quietly absorbed instead of billed.

The math is straightforward. The discipline is harder. Start with one practice, one cost type, and approval-only automation. Prove the latency drop. Prove the leakage recovery. Add auto-attach and broader cost types only after each prior layer has earned it.

Done well, this agent doesn't replace producer flexibility or AM judgment on client palatability - it concentrates both on the work that actually protects the margin and the relationship.
