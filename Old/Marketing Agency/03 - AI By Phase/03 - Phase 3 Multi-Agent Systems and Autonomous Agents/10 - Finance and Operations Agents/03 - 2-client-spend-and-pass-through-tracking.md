At any given moment your agency is floating millions in client money - spread across corporate cards, AP, freelancer invoices, and media platforms. Most shops can't say how much of it is theirs to recharge until month-end tells them.

---



A finance director should be able to answer one question on demand: *how much have we spent on behalf of Client X this quarter, how much of it is recharged, and how much is still ours to bill?* In most mid-market agencies that answer takes half a day of spreadsheet archaeology - and it is stale by the time it lands.

This agent watches every client-attributable transaction across the agency's card, AP, expense, and media-platform feeds. It categorises each one - which client, which project, and whether it is a pass-through cost (recharged at cost or cost-plus), inside a fixed fee or retainer, or pure agency overhead - applies the matching SOW pass-through rule, and maintains a live per-client, per-project ledger of spend, recharge status, and budget burn-down. Finance and producers stop reconstructing the picture and start reading it.

Mid-market agencies running 50–200 active projects typically reclaim **90–180 hours per month** of finance and producer time, cut categorisation-to-billing lag from 30–60 days to under a week, and sharply reduce the mis-categorisation that quietly leaks margin in one direction and creates over-billing disputes in the other. On a $20M agency that is usually **$120K–$250K a year** in recovered labour and accuracy, before any cash-flow benefit.

This is an off-the-shelf workflow. Modern spend platforms already handle ingestion, AI categorisation, and approval routing - the work is wiring them to your project and SOW structure. Start with one client portfolio. Prove the ledger. Expand from there.

**Off-the-shelf options worth comparing:** Ramp or Brex + Workamajig / Productive.io (Corporate card plus agency PSA), Ramp AI (AI spend management), Bill.com AI (AP/AR automation platform). For client-spend tracking, custom is rarely the right call. Ingestion, AI categorisation, approval routing, and ledger-keeping are well solved by modern spend platforms. Custom earns its complexity only in narrow cases:. Full build-vs-buy framing in When Custom Implementation Wins below.

---



Before automation, client-spend tracking in most agencies looks something like this:

**Trigger:** A cost is incurred on behalf of a client - a media buy goes live, a freelancer invoice lands in AP, a producer charges a card for props or travel, a stock licence or software seat is bought for a specific engagement, a print run is commissioned.

**Human steps:**

1. **Spend scatters:** The transaction lands in one of five or more systems - corporate card platform, AP / bill-pay tool, expense app, the media-buying platform, a freelancer log. No single system sees all of it.
2. **Late, partial coding:** Someone tags it to a client and project - eventually. Project coding is right perhaps 70–80% of the time; the rest sits miscoded, against a generic overhead bucket, or uncoded until month-end forces the question.
3. **Month-end pull and reconcile:** Finance exports each system, stitches the exports together, and reconstructs which costs belong to which client and project. Receipts are missing. Memo lines are cryptic. Media spend arrives on its own platform timeline.
4. **SOW rule lookup:** For each cost, someone opens the SOW to decide the treatment - recharged at cost, cost-plus a markup, absorbed inside a retainer, or against an approved production estimate.
5. **Build the report:** Finance assembles a per-client spend summary by hand - usually a spreadsheet - for billing, for the AM, and increasingly for the client.
6. **Bill and field questions:** The recharge goes on the next invoice. When the client asks *"what is this $14K line,"* the answer is another archaeology dig.

**Outcome:** There is no live view of client spend. Categorisation lags 30–60 days behind the spend itself. Margin leaks both ways - legitimate pass-throughs absorbed, fee-inclusive costs accidentally recharged - and nobody can answer the finance director's question without a half-day of work.

---

This process is not negligence - it evolved for real reasons. Spend genuinely is scattered: media platforms, card providers, and AP tools are separate systems by design, and no agency rebuilds them into one. SOWs treat pass-throughs inconsistently - some cost-plus, some inside a fixed fee, some capped against an estimate - so categorisation needs a human who knows the contract. Producers want to spend at the pace the work demands, not queue every transaction past finance. And account managers guard what the client sees, so the final recharge picture is deliberately assembled with judgment, not reflex.

But the cost compounds at scale. The lag between spend and categorisation is where the picture goes stale - and a stale picture is one nobody can bill or defend with confidence.

The process built to protect client trust became the bottleneck that hides the agency's own margin from itself.

---



The agent watches every spend feed in real time, categorises each transaction against the client, project, and SOW the moment it lands, and maintains a live ledger instead of a month-end reconstruction.

**Trigger:** A cost lands in any monitored system - a card swipe, an AP bill posted, a media-platform invoice, an approved freelancer invoice, an expense submission.

**AI steps:**

1. **Ingest and enrich:** Pulls the transaction with receipt OCR and vendor lookup, normalises currency, and attaches available metadata - card holder, vendor history, project tags, recent calendar and brief activity.
2. **Categorise to client and project:** Infers the client and project from those signals, confidence-scored. Above threshold it auto-applies; below threshold it asks the owner one question in Slack or email rather than guessing.
3. **Classify the treatment:** Decides whether the cost is a pass-through (recharged at cost or cost-plus), inside a fixed fee or retainer, or agency overhead - using the cost type and the relevant SOW.
4. **Apply SOW rules and markup:** Applies the contracted markup, withholding where required, VAT / GST treatment, and FX conversion, so the recharge value is calculated, not estimated.
5. **Update the live ledger:** Posts the categorised cost to a per-client, per-project ledger - spend to date, recharge status, markup applied, and budget burn-down all current to the last transaction.
6. **Route and feed downstream:** Sends ambiguous, sensitive, or threshold items to a human queue, and feeds the clean ledger straight into billing and client reporting.

**Outcome:** Categorisation happens in hours, not weeks. The finance director's question - *how much for Client X, how much recharged, how much still to bill* - is a dashboard, not a project. Margin stops leaking in both directions because the treatment is decided at the point of spend.

---

- **Customer:** Clients get transparency instead of surprises. Spend reports arrive with each cost traced to its project and SOW clause, media spend reconciled against plan, and pass-through markup applied consistently. The *"what is this line"* email gets shorter every quarter.
- **Employee:** Finance stops doing month-end forensics and starts doing analysis. Producers stop being part-time bookkeepers. The per-client picture is always current, so nobody dreads the question.
- **Business:** A live, queryable picture of client spend and pass-through exposure - for billing, for margin reporting, and for retainer-renewal conversations where you need to show exactly where the client's money went. Mis-categorisation drops, so margin stops leaking through absorbed pass-throughs and stops creating disputes through accidental recharges. On a $20M agency this commonly returns **$120K–$250K a year** in recovered labour and accuracy, plus a working-capital benefit from recharging weeks earlier.

---

**Concrete ROI Estimations** - $20M agency, \~120 active projects, \~1,000 client-attributable transactions / month across cards, AP, media, and freelancers:

- Categorisation, coding, and reconciliation time: \~6 min / transaction × 1,000 = **100 hours / month** across finance and producers
- Per-client spend reporting build: \~1.5 hours × \~30 reporting clients = **45 hours / month**
- Blended fully loaded cost: $70–$100 / hour
- **Recovered labour: \~$10K–$14.5K / month** (\~$120K–$175K / year)
- Accuracy gain: cutting mis-categorisation from a typical 1–3% of pass-through volume to under 0.5% protects **$50K–$150K / year** in margin on a $20M book
- Cash acceleration: categorising and recharging 30–45 days earlier on \~$500K monthly pass-through volume releases meaningful working capital in year one
- **Typical payback: 2–4 months on OTS subscription cost; 5–9 months including integration spend**

---

**Downside scenario:** if the accuracy gain is only 0.5% of pass-through volume and cash acceleration is modest, recovered labour alone still produces a 6–10 month payback against typical OTS subscription cost. The labour case stands on its own. Accuracy and cash acceleration are the multipliers.

Validate transaction volume, current categorisation lag, blended hourly cost, and historical mis-categorisation rate with finance and the production heads before projecting. Accuracy and cash gains are real but agency-specific - best confirmed via a controlled pilot on a single client portfolio. The labour math is the floor.

---



Agency pass-through tracking is a hybrid workflow: it needs corporate-card spend capture and AI categorisation on the front end, but the back end is pure PSA territory - client/project allocation, configurable markup against SOWs, a live client ledger, and invoice sync. Most candidates in this pool are pure-play spend tools (Ramp, Brex, Bill.com, Tipalti) that nail steps 1–2 but have no concept of a client ledger or markup engine. Only one composite stack genuinely covers all six steps, which is why confidence is low and most alternatives are best read as 'pair with a PSA you already own'.



---

*Vendor research reviewed 31 May 2026 · refreshed monthly.*

---



[*Website Link*](https://www.brex.com/)*&#x20;· Corporate Card plus Agency PSA · Match 9/10 · Confidence: High*

>

---

>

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

1. **Ingest + enrich transaction** - Issue unlimited physical and virtual cards with per-card spend controls; Auto-collect, match, and code receipts via SMS or Slack
2. **AI categorise: client/project** - Run AI-driven expense compliance reviews and policy violation flagging; Manage project budgets, billing, and profitability from a single PSA
3. **Classify pass-through vs fee** - Track billable vs. non-billable time against project margins
4. **Apply SOW rules + markup** - Productive natively tracks out-of-pocket expenses against project budgets, supports configurable client markup (e.g., 10% on a $100 expense bills $110), and flows directly into invoicing - purpose-built for agency cost recovery.
5. **Update live client ledger** - Manage project budgets, billing, and profitability from a single PSA; Forecast revenue, utilisation, and profit with scenario modelling
6. **HITL + sync billing/reporting** - Generate client invoices directly from project actuals and time entries; Route invoice approvals with three-way PO matching and fraud detection; Sync media buy orders and invoices natively within agency workflows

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



[*Website Link*](https://ramp.com/)*&#x20;· AI Spend Management · Match 6/10 · Confidence: Medium*

>

---

>

---

- Issue unlimited virtual and physical cards with real-time policy enforcement
- Auto-code expenses to GL accounts using AI with 90%+ accuracy
- Route expenses through Policy Agent for fully automated review
- Extract invoice data via OCR and deploy AI agents for coding, fraud detection, and routing
- Perform two-way and three-way PO-invoice-receipt matching with automatic payment blocking
- Detect duplicate charges, unused subscriptions, and savings opportunities automatically
- Enforce travel spend policies at booking time and auto-rebook cheaper hotel rates
- Parse contracts and screenshots to pre-populate procurement request forms
- Sync bidirectionally with NetSuite, QuickBooks, Xero, Sage Intacct, Workday, and Oracle
- Pay vendors via ACH, Same-Day ACH, card, check, or wire with no domestic processing fees
- Reimburse employees in local currency within 1-2 business days
- Manage multi-entity spend with consolidated reporting and custom field mapping
- Access FDIC-insured business accounts with automated cash investment and target balance top-up

---

1. **Ingest + enrich transaction** - Issue unlimited virtual and physical cards with real-time policy enforcement; Extract invoice data via OCR and deploy AI agents for coding, fraud detection, and routing
2. **AI categorise: client/project** - Auto-code expenses to GL accounts using AI with 90%+ accuracy; Route expenses through Policy Agent for fully automated review
3. **Classify pass-through vs fee** - Route expenses through Policy Agent for fully automated review
4. **Apply SOW rules + markup** - *not covered natively*
5. **Update live client ledger** - *not covered natively*
6. **HITL + sync billing/reporting** - Sync bidirectionally with NetSuite, QuickBooks, Xero, Sage Intacct, Workday, and Oracle

---

- **Pricing** - The free tier is genuinely capable and funded by interchange; Plus at $15/user/month unlocks AI automation and advanced controls, with enterprise pricing negotiated annually based on entity count and integration complexity.
- **Setup** - Light (Days for card/expense basics; 2–4 weeks for accounting integrations; 4–8 weeks for full AP and ERP workflows)
- **Stack** - requires US-based business bank account or Ramp Treasury account, Ramp-issued corporate card (BYOC not supported); works standalone; complements NetSuite, QuickBooks, Okta / Microsoft Entra (SSO/SCIM), Workday / Rippling (HRIS provisioning), Navan (travel, if not using Ramp Travel)
- **Scale fit** - Mid-market (1–5,000+ employees)
- **Breaks at scale** - Travel management relies on a third-party and draws recurring quality complaints; reporting depth and approval workflow configurability lag SAP Concur at large enterprise scale; global card issuance is limited to USD/CAD below Enterprise tier.
- **Buying motion** - self-serve · trial available for serious eval · low procurement

---

- **Compliance** - SOC 2 Type II, SOC 1 Type II, ISO/IEC 27001:2022, PCI DSS v4.0, CCPA
- **Auth** - SSO, SAML, OAuth, MFA, SCIM
- **Major integrations** - NetSuite, QuickBooks Online, Sage Intacct, Xero, Microsoft Dynamics 365, Workday Financial Management, Oracle Fusion Cloud, Acumatica
- **Flags** - AI-native · API · Mobile app · Free tier · Trial
- **Deployment** - SaaS

---

- *Strongest* - **Unified card, AP, expense, procurement.** Ramp natively combines corporate cards, accounts payable, travel, procurement, and accounting automation in a single platform - competitors like Expensify, Brex, and Navan are more narrowly scoped.
- *Strongest* - **Agentic AI finance automation.** Four named AI agents (auto-coding, fraud prevention, approval routing, payment) handle finance workflows autonomously with 90% auto-coding accuracy - built as product primitives, not overlays.
- *Strong* - **Savings-aligned freemium business model.** The platform is free at base tier (funded by interchange revenue), and actively surfaces vendor savings opportunities and duplicate subscription detection, structurally aligning Ramp's incentives with customer cost reduction.
- *Strong* - **Real-time card-linked policy enforcement.** Spend controls are enforced before transactions occur via virtual cards scoped to single vendors and per-card limits - eliminating the reimbursement-chase cycle of legacy T\&E tools.
- *Strong* - **Sub-30-day implementation guarantee.** Ramp guarantees full implementation in 30 days or fewer and is genuinely self-serve for card and expense onboarding, with no professional services required for standard deployments.

---

- **Vendor** - Founded 2019 · Private · Late-stage pre-IPO (in talks at $40B+ valuation as of May 2026, up from $32B in November 2025) · Stability: Stable
- **Recent 12 mo** - Hit $1B ARR milestone (August 2025, +110% YoY); raised $300M at $32B valuation (November 2025); acquired 'Venue' (third acquisition); launched Microsoft Copilot integration; added ISO 27001 and SOC 1 certifications; IPO preparation signaled publicly; headcount grew to \~1,200.
- **Support** - G2 4.8 · Channels: Email, Chat, Phone · Quality: Strong
- **Common complaints** - Support slow to escalate to a human; bot-heavy initial interactions, Travel management quality issues (third-party powered, recurring technical complaints), Manager approval workflow and reporting depth insufficient for large enterprise needs

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** Both
- The Ramp card is the structural lock-in - spending controls, AI coding, receipt matching, and cashback all depend on Ramp-issued cards, so switching requires reissuing cards, updating all vendor payment methods, and rebuilding virtual card configurations, unlike BYOC-friendly platforms such as Expensify.

---



[*Website Link*](https://www.bill.com/)*&#x20;· AP/AR Automation Platform · Match 5/10 · Confidence: Low*

>

---

>

---

- Auto-capture and code multi-line invoice fields with 95%+ accuracy
- Autonomously email vendors to collect and enter W-9 forms
- Detect and flag duplicate invoices before payment
- Route bills through customisable approval workflows with automated reminders
- Process batch payments to up to 2,000 vendors simultaneously via ACH, card, check, or wire
- Send international payments to vendors in 130+ countries
- Monitor transactions in real-time with predictive fraud detection
- Automatically capture receipts and code expense transactions with AI
- Sync payables, receivables, and transactions bi-directionally with QuickBooks, Xero, NetSuite, Sage Intacct, and Dynamics
- Manage AP across multiple entities from a centralised console
- Issue corporate and virtual cards with spend limits and budget controls
- File 1099s directly from the platform
- Provide a self-service payment portal for customers to pay via ACH or card
- Surface a unified to-do view across payables, receivables, and spend in one dashboard

---

1. **Ingest + enrich transaction** - Auto-capture and code multi-line invoice fields with 95%+ accuracy; Automatically capture receipts and code expense transactions with AI
2. **AI categorise: client/project** - Auto-capture and code multi-line invoice fields with 95%+ accuracy
3. **Classify pass-through vs fee** - *not covered natively*
4. **Apply SOW rules + markup** - *not covered natively*
5. **Update live client ledger** - *not covered natively*
6. **HITL + sync billing/reporting** - Route bills through customisable approval workflows with automated reminders; Sync payables, receivables, and transactions bi-directionally with QuickBooks, Xero, NetSuite, Sage Intacct, and Dynamics

---

- **Pricing** - Three published tiers at $49, $65, and $89 per user per month for AP/AR; Spend & Expense module is permanently free; Enterprise is custom-quoted and gates SSO, SCIM, and NetSuite/Intacct/Dynamics sync.
- **Setup** - Light (1–2 weeks)
- **Stack** - works standalone; complements QuickBooks Online, Xero, Oracle NetSuite, Sage Intacct, Slack, Rillet
- **Scale fit** - SMB (5–500 employees)
- **Breaks at scale** - SSO, SCIM, multi-entity consolidation, and sync with NetSuite/Sage Intacct/Dynamics are all gated behind the custom-priced Enterprise tier; approval workflow customization is limited below Corporate; not designed for high-volume global mass payouts.
- **Buying motion** - self-serve · trial available for serious eval · low procurement

---

- **Compliance** - SOC 1 Type II, SOC 2 Type II, PCI Level 1, HIPAA, AML/OFAC
- **Auth** - SSO, SAML, MFA, SCIM
- **Major integrations** - QuickBooks Online, QuickBooks Desktop/Enterprise, Xero, Oracle NetSuite, Sage Intacct, Microsoft Dynamics, Acumatica, Slack
- **Flags** - AI-native · API · Mobile app · Free tier · Trial
- **Deployment** - SaaS

---

- *Strongest* - **AI trained on $1T+ payment volume.** BILL's AI models are trained on over 1.3 billion real business documents and $1 trillion in processed payments, enabling high-accuracy autonomous invoice capture and GL coding out of the box.
- *Strongest* - **Largest US SMB vendor payment network.** BILL's proprietary vendor network allows one-click ACH setup with millions of US suppliers already enrolled, dramatically reducing vendor onboarding friction versus competitors.
- *Strongest* - **Accounting firm partner channel.** BILL offers a dedicated multi-client console and wholesale pricing for accounting firms, making it the default AP outsourcing tool across thousands of US CPA practices.
- *Strong* - **Autonomous AP AI agents.** Purpose-built AI agents for W-9 collection/validation, receipt-to-transaction matching, and vendor onboarding run without human intervention, targeting fully touchless AP workflows.
- *Strong* - **Unified AP + AR + Spend platform.** A single subscription covers accounts payable, accounts receivable, and corporate card spend management, removing the need for separate tools across payables, receivables, and expense workflows.

---

- **Vendor** - Founded 2006 · Public · Public (IPO December 2019, NYSE: BILL) · Stability: Watching
- **Recent 12 mo** - May 2026: announced up to 30% workforce reduction (\~700 roles) alongside $1B share buyback program, citing profitability push; Q3 FY2026 revenue $406.6M with first GAAP net income ($12.8M); Hellman & Friedman reportedly in preliminary acquisition talks (Feb 2026, unconfirmed); March 2026 Rillet AI-native ERP partnership; October 2025 launch of AI agents for W-9 automation and receipt capture.
- **Support** - G2 4.4 · Channels: Email, Chat, Phone · Quality: Mixed
- **Common complaints** - Sync failures with QuickBooks Online and NetSuite disrupting historical data, Long support response times and difficulty reaching live agents, Vendor record immutability - payment detail errors require creating a new vendor rather than editing

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** Both
- Transaction history and vendor records are exportable via CSV and API, but BILL's proprietary vendor payment network relationships, embedded approval workflows, and accounting-system sync configurations create meaningful re-implementation effort when migrating to an alternative.

---



- [**Brex AI**](https://www.brex.com/) *AI-native corporate spend management* - Pick instead of Ramp AI for steps 1–2 if your agency has meaningful international card spend (Brex accepts in 210+ countries and issues local-currency cards in 40+) - but you still need to bolt on a PSA for steps 4–5.
- [**Ramp Plus + a BI / narrative layer (Hex, Looker, Mode)**](https://ramp.com/) *Spend management + BI narration* - Pick instead if your gap is step 6 reporting (CFO/partner narrative on pass-through margin) and you have the data engineering to build a Ramp API → warehouse → Hex pipeline rather than buy a PSA - but you still won't get a markup engine.
- [**Stampli AI**](https://www.stampli.com/) *AP automation / Procure-to-Pay* - Pick instead of Bill.com AI for the AP half if your pass-through invoices have heavy line-item complexity (production vendors, media bills) and you want collaborative in-invoice client/project tagging - still requires a PSA for markup and client ledger.
- [**Tipalti**](https://tipalti.com/) *Global AP automation & mass payments* - Pick instead if your pass-through spend is global mass payments to international contractors, influencers, or production crew across 100+ countries - Tipalti's tax-form and multi-currency depth beats Bill.com, but it still doesn't own markup or client ledger.
- [**Dext**](https://dext.com/) *Accounting document capture* - Pick instead at the very small end (sub-10-person studio) if your bookkeeper runs Xero/QuickBooks and you need cheap, high-accuracy receipt OCR with class/project tagging - but you'll handle markup manually in invoices.

---



For client-spend tracking, custom is rarely the right call. Ingestion, AI categorisation, approval routing, and ledger-keeping are well solved by modern spend platforms. Custom earns its complexity only in narrow cases:

- Non-standard pass-through structures - costs that flow through multiple agency entities, JV arrangements, or media-buying intermediaries before reaching the client
- Bespoke markup logic - escalating tiers by spend bracket, vendor-specific overrides, blended partner-vs-staff rates, talent-residual rules
- A custom PM, media-buying, or financial system no off-the-shelf spend vendor integrates with
- SOW clause libraries so varied that rule-matching needs a trained model rather than configuration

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

For almost every mid-market agency, OTS is enough. The work is choosing the right tier - Ramp or Brex for cards plus AI categorisation, Airbase where governance leads, a spend-platform-plus-PM pairing where project-level burn-down is the goal - and investing in clean integration between the spend feeds, the project structure, and the billing system. This lesson is won in the categorisation rules and approval design, not in vendor selection.

---



**Goal:** Build a live, trusted client-spend ledger without producers losing spending flexibility or AMs losing control over what the client eventually sees.

- **Scope the pilot:** Pick one client portfolio (5–15 accounts) or one practice. Start with one spend feed - usually corporate cards, the highest-volume and best-structured source - before adding AP, expenses, media, and freelancers.
- **Set expectations:** AI categorises and maintains the ledger; finance, producers, and AMs review and approve. Nothing reaches a client invoice or report without human sign-off during pilot.
- **Run side-by-side:** For 4–6 weeks, run the agent in parallel with the existing month-end reconciliation. Compare on categorisation accuracy, lag, and coverage.
- **Show it live:** Demonstrate before / after on a real client in a finance-and-production-leadership meeting. Categorisation lag, accuracy, and the live ledger become visible numbers.
- **Measure outcomes:** Categorisation accuracy and lag, mis-categorisation rate, finance and producer hours, time-to-build the per-client report, client query volume. Compare the pilot portfolio against a control.
- **Create a correction loop:** Finance flags treatment errors, producers flag bad project codes, AMs flag client-sensitive lines. Run a weekly review for the first 8–10 weeks - corrections train the categorisation.
- **Expand deliberately:** Add spend feeds one at a time. Add auto-feed into billing and client reporting only after the ledger has been right 95%+ of the time for two consecutive months.

---

- Any transaction where client / project match confidence falls below threshold
- Any pass-through treatment above a defined value (e.g., $500 per line, or 5% of project fee)
- Costs on a strategic or top-tier client account, regardless of size
- Vendors not previously seen on the project, or vendors with client-sensitive names
- Markup overrides, FX adjustments, or non-standard tax treatments
- **Manual override** - finance and AMs can always pull a line from the ledger and handle it by hand (preserves human judgment on sensitive client relationships)

Phase 2 extends into pass-through budget burn-down forecasting and proactive over-budget alerts before the spend lands. Phase 3 chains client-spend tracking with milestone billing and capacity planning, so the agency sees project-level margin in real time - not three weeks after the milestone closed.

---



Client-spend tracking sits on a nerve. Producers manage spending speed, AMs manage client relationships, and finance manages margin - and all three have strong, often-conflicting views on how client spend should be categorised and shown. Treat the rollout as a change in working pattern, not a tool deployment - and secure a manager-level rollout sponsor (Finance Director or MD) **before** the pilot starts. Without that sponsor, every contested categorisation becomes a debate and the rollout stalls.

- **Control & Trust:** The agent categorises and recommends - finance, producers, and AMs always approve. Show the reasoning behind every client / project match and SOW-treatment decision, with citations to the originating transaction, receipt, or contract clause. A sceptical AM should be able to see *why* the agent thinks a cost is recharge-eligible and dismiss it in one click.
- **Cognitive Load:** Surface categorisation and the ledger inside the tools people already use - the card app for producers, the PM sidebar for AMs, the billing queue for finance. Don't make anyone log into a separate portal. The categorisation prompt should feel like the next step in their workflow, not a new system.
- **Motivation:** Less reconciliation, more analysis for finance. Less bookkeeping, more creative oversight for producers. Fewer awkward client-spend conversations for AMs. Track and share the metric each group cares about: finance hours back, producer hours back, AM client-query volume.
- **Identity:** Position the agent as a spend analyst, not a replacement. The agent does the categorisation paperwork; humans do the judgment work - reading the contract, knowing the client, deciding what is palatable. The role becomes more strategic; the reconciliation drudgery goes away.

---

**Change Management Team.** As with every agent deployment, four equivalent job duties need to ideally be in place: CIO / CAIO-level coverage top down, an AI Lead and Department Lead working closely together to embed the agent into existing workflows, and an AI Champion driving on-the-ground adoption, training, and feedback capture. Conducting AI's training on these roles launches shortly.

Expect 1–2 people per team to resist initially - often the producers who view loose spend handling as part of their creative latitude, or the finance staff whose month-end ritual the agent replaces. That is normal, not a rollout failure. Pair sceptics with early adopters and let the accuracy and lag numbers do the persuading.

Some producers and AMs will feel surveilled - *"is the agent watching how I spend?"* Address it head-on: the agent categorises client-attributable transactions, not personal spending patterns. Ambiguous categorisations go to the owner first, not over their head. The audit trail exists to bill clients accurately and defend the agency in disputes, not to second-guess individual spend decisions. Trust is earned by transparency on the parts that affect the working relationship.

---



Client-spend tracking handles client commercial information, vendor invoices and pricing, freelancer financial data, and agency staff expense records. Several frameworks apply:

- **GDPR (EU):** Freelancer invoices, expense submissions, card-holder records, and approval trails contain personal data of staff and contractors; client contact data appears on spend reports. Confirm every processor in the chain - spend platform, AP tool, PM system, any iPaaS layer - holds a current DPA and can honour data subject access and deletion requests.
- **GDPR Article 22:** Categorisation and SOW-matching automation is generally not a "decision with legal effect" - every client-facing recharge is human-reviewed before billing. **Safeguard pattern:** keep the finance / producer / AM HITL gates in place, log every auto-decision (client match, project code, treatment, markup applied), and ensure no categorised cost reaches a client invoice without explicit human approval during pilot and the first six months of production.
- **CCPA (California):** Honour deletion and opt-out requests for California-resident freelancers and client contacts, and verify downstream vendor compliance - particularly any AI-categorisation vendor that may retain prompts or outputs.
- **Vendor sourcing:** Spend, card, and AP vendors must hold current SOC reports and sub-processor disclosures. Confirm contracts explicitly prohibit shared LLM training on your commercial and client data, and that any iPaaS layer in the data path is covered.
- **Data residency:** Most modern spend platforms are US-hosted with EU regions available. For UK / EU freelancer or client data, confirm the deployment region and that Standard Contractual Clauses cover any US data flow.
- **IP / client confidentiality:** Multi-client agencies must verify the vendor's data-isolation guarantees prevent cross-tenant exposure of vendor lists, rate cards, and client pass-through terms. Freelancer pass-throughs may also trigger withholding (1099 in the US, IR35 in the UK, equivalents elsewhere) - the agent applies the treatment; finance still owns the filing position.
- **MIT V4 risk taxonomy:** **Privacy & Security (P\&S).** The material risk is concentration - client commercial data, vendor pricing, and freelancer financial detail flowing through one categorisation pipeline. The exposure is a cross-tenant leak or breach, not a safety or rights harm. Mitigate with tenant isolation, least-privilege access, and a contractual prohibition on model training over agency data.
- **SOC 2:** CC criteria default. The Confidentiality criterion (C) is elevated - vendor rate cards, freelancer rates, and client pass-through terms are highly sensitive; pay particular attention to C1.1 and C1.2.
- **EU AI Act:** Client-spend categorisation is classified as Minimal Risk under the EU AI Act framework. No specific high-risk obligations apply.
- **Auditability:** Maintain logs of transaction ingestion, categorisation decisions, SOW-treatment matches, markup applied, approver identity, and final billing attachment for at least seven years - longer where client MSAs or local tax law dictate.

Review with legal / security teams before rollout, particularly for agencies serving regulated clients (financial services, healthcare, government), operating under client MSAs with audit clauses, handling EU / UK freelancer data through US-hosted spend infrastructure, or running cross-border pass-throughs with withholding-tax exposure.

---



Client spend and pass-through tracking is the Phase 3 agent that turns a month-end reconstruction into a live instrument. At any moment, your agency is floating client money across cards, AP, freelancers, and media platforms - and the agency that can see that picture in real time bills faster, defends margin better, and walks into renewal conversations with the receipts.

The math is straightforward. The discipline is harder. Start with one client portfolio and one spend feed, with categorisation reviewed before anything reaches a client. Prove the accuracy. Prove the lag drop. Add feeds, then automated billing and reporting, only after each prior layer has earned it.

Done well, this agent doesn't replace finance's judgment or an AM's read on what a client will accept - it gives both a current, trustworthy ledger to exercise that judgment against, instead of a stale spreadsheet assembled after the fact.
