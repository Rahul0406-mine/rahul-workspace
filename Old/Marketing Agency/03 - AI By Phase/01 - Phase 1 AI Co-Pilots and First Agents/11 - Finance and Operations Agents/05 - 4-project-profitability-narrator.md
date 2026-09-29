Most agencies know which projects lost money. Almost none can tell you *why* - until it's three quarters too late to fix it.

---



Every mid-market agency reports project margin at month-end. Very few understand *why* - not in real time, not in language an account director can act on, and rarely before the next quarter's pitch cycle locks in the same mistakes.

This agent watches time entries, supplier costs, and SOW fees, calculates live margin per project, account, and practice, and produces a written narrative explaining the drivers - senior over-servicing, unbilled scope, runaway revisions, supplier overruns, retainer drift - with citations back to the underlying records. Finance's first action moves from *"reconcile the numbers"* to *"review the story."*

Mid-market agencies running 40–120 concurrent projects typically reclaim **40–100 hours per month** across finance and account leadership, surface margin issues **3–8 weeks earlier**, and lift blended margin **1–3 points** by catching over-servicing and scope leakage while there's still time to course-correct. On a $20M agency that's commonly **$200K–$600K of recovered margin per year**, before any labour savings.

Start narrow. One practice or one client portfolio. Run narration alongside your existing reporting cadence for a quarter. Off-the-shelf agency platforms handle most of this well; custom typically wins only when unusual practice structures put real org-specific judgment in scope.

**Off-the-shelf options worth comparing:** Productive.io (Agency management platform), scoro (Professional Services Automation), workamajig (Agency management ERP). For profitability narration, custom is rarely the right answer. The data half is solved by agency-native PM and finance platforms; the narrative half by AI-augmented FP\&A tools and configurable BI + LLM stacks. Custom earns its complexity only in narrow cases:. Full build-vs-buy framing in When Custom Implementation Wins below.

---



Before AI narration, project profitability reporting in most agencies looks something like this:

**Trigger:** Month-end, quarter-end, or a leadership ask - *"why did the Q1 numbers slip?"*

**Human steps:**

1. **Data pull:** Finance exports time entries from Harvest / Float / Productive, supplier costs from QuickBooks / Xero / NetSuite, and milestone status from the PM tool. Three systems, three formats, manual reconciliation.
2. **Margin calculation:** Finance builds a spreadsheet - fees less recognised cost less out-of-pocket, blended by practice and account. Different agencies define "cost" differently, so the model is bespoke and brittle.
3. **Narrative drafting:** ADs and practice leads write the *why* - pulling from memory, Slack threads, and whatever the time-tracker shows. Some narratives are sharp. Many are defensive. Most are slow.
4. **Slide assembly:** Finance turns the spreadsheet + narratives into a deck for leadership, usually finalised the morning of the review.
5. **Leadership review:** MD, ECD, and FD debate margin trends 3–8 weeks old. Decisions get made on stale data, then leak back to the practices via follow-up email.

**Outcome:** Margin insight lands 3–8 weeks after the period it covers. The narrative is uneven, often political, and rarely actionable in time to save the project that produced the variance.

---

This process evolved for legitimate reasons. Profitability is genuinely hard to define - agencies differ on how they treat shared overheads, freelance vs staff costs, retainer burn-down, and reimbursables. Account leadership prefers to control the narrative on their accounts, because *"why margin is low"* often touches on staffing, scope concessions, or aggressively-priced pitches. The slow cadence is partly self-protective.

But the cost compounds at scale. A 100-person agency burns 40–100 hours a month consolidating data, and the narrative - when it finally lands - describes a margin problem that was visible in the time entries four weeks earlier. The lag between *when the data could have spoken* and *when it actually does* is where margin quietly evaporates.

The process built to manage internal politics became the bottleneck that makes margin a backward-looking number.

---



The agent watches time, cost, and SOW data continuously, calculates margin in near-real time, and writes a narrative explaining the drivers - citing the underlying records - so leadership and finance see margin issues while they're still fixable.

**Trigger:** A weekly cadence (typically Monday morning) plus event-based triggers - a project crosses 70% / 90% / 110% of budget, an account's trailing-12-week margin drops below threshold, or a practice lead requests a snapshot.

**AI steps:**

1. **Data ingestion:** Pulls time entries, supplier invoices, reimbursables, and SOW line items from configured sources (Harvest / Productive / Workamajig / QuickBooks / NetSuite). Resolves multi-currency and freelance vs staff cost normalisation up front.
2. **Margin calculation:** Computes margin per project, account, practice, discipline, and seniority band. Distinguishes contractual scope from over-servicing. Carries SOW assumptions explicitly.
3. **Driver analysis:** Identifies *why* margin is what it is - senior over-servicing on tactical work, unbilled scope, revisions past SOW limit, supplier overruns, retainer underutilisation, aggressive pitch pricing. Each driver cites the time entries, tasks, or cost lines that produced it.
4. **Narrative draft:** Generates a one-page commentary - what's profitable, what isn't, what changed since last week, what to investigate. Reads like a thoughtful FD's note, not a dashboard caption.
5. **HITL approval:** Routes to the finance owner and assigned AD. Both can edit, dispute, or annotate before distribution. Every override is logged and refines the model.
6. **Distribution:** Posts to a leadership Slack channel, board pack template, or portfolio review agenda. Different audiences get different summaries from the same analysis.

**Outcome:** A weekly margin narrative, grounded in live data, that lands while there's still time to act. Senior over-servicing surfaces in week 4, not month 3. Retainer drift is visible while the retainer is still running, not after it renews at the wrong price.

---

- **Customer:** Better-staffed projects. When senior over-servicing on tactical work is visible in week 4, the agency rebalances the team while the client is still getting quality work - rather than burning out the seniors and producing a mediocre Q3 deliverable. Retainer reviews become evidence-based, which strengthens renewal conversations.
- **Employee:** Account directors stop being part-time analysts. Finance stops being a spreadsheet factory. Practice leads see their own numbers continuously instead of finding out in a leadership review. The work shifts from reconciliation to interpretation.
- **Business:** Faster margin signal (3–8 weeks earlier than month-end), tighter portfolio discipline, and a quarterly margin trend that improves rather than drifts. Typical lift: **1–3 points of blended margin**, with the largest gains for agencies currently relying on month-end PDF reporting for primary visibility. Better pitch pricing follows once historical margin patterns are visible per discipline and per client type.

---

**Concrete ROI Estimations** - $20M agency, \~80 active projects, weekly narration cadence:

- Manual analysis + drafting: \~60 min × \~80 projects / month = **80 hours / month** across finance and account leadership
- Blended fully loaded cost: $80–$110 / hour
- **Recovered labour: $6,400–$8,800 / month** (\~$77K–$106K / year)
- Plus margin lift: 1–3 points on $20M = **$200K–$600K / year**
- Plus pitch-pricing improvement (later phase): historical margin patterns inform fee floors and discipline blends on new SOWs - meaningful but slow to compound
- **Typical payback: 3–6 months on subscription; 6–12 months with engineering integration**

---

**Downside scenario:** if margin lift is only 0.3–0.5 points and the agency acts on the narrative half the time, labour recovery alone still yields a 6–9 month payback against typical OTS subscription cost. The labour case stands on its own. Margin lift is the multiplier.

Validate active project count, current analysis hours, blended hourly cost, and historical margin variance with finance and the MD before projecting. Margin-lift claims depend on whether leadership actually acts on the narratives - best confirmed via controlled pilot. The labour math is the floor.

---



This workflow needs one system that holds live time, cost, and SOW data and a second layer (often AI) that can turn margin variance into a routed, cited narrative. The strongest fits are agency-native PSAs that already calculate real-time project margins - the differences come down to depth of native financials and how mature the AI narration is. Productive.io is the modern mid-market default with native AI Agents; Scoro pairs comparable PSA depth with a more mature AI assistant (ELI) and a Claude/ChatGPT MCP server for narrative generation; Workamajig is the heavier choice when you need a full agency GL and media-buy accounting baked in.



---

*Vendor research reviewed 31 May 2026 · refreshed monthly.*

---

### Productive io 

[*Website Link*](https://productive.io/)*&#x20;· Agency Management Platform · Match 9/10 · Confidence: High*

---

TL;DR - Best if you're a 50–300-staff agency that wants real-time project margins, retainer/rate-card logic, and the newer AI Agents layer to draft the variance commentary inside the same tool that holds the time and SOW data. Coverage gap: Native HITL approval routing for finance vs AM sign-off is light - pair with Slack or a lightweight approval flow for the review gate before distribution.





Pick for this workflow if - You're a 50–300-staff agency that wants real-time project margins, retainer/rate-card logic, and the newer AI Agents layer to draft the variance commentary inside the same tool that holds the time and SOW data.

Skip for this workflow if - You need US/HIPAA data residency or if your finance team requires a full GL inside the PSA rather than syncing to Xero/QBO for the actual books.

Gotcha - AI Agents only launched in Productive 5.0 (May 2026) - narrative-drafting depth is still emerging compared to a dedicated FP&A or BI layer, so expect to template the citation format yourself.

Coverage gap - Native HITL approval routing for finance vs AM sign-off is light - pair with Slack or a lightweight approval flow for the review gate before distribution.

Vs. top competitor for this workflow - Productive beats Scoro on agency-CRM/proposal continuity and AI Agent autonomy; Scoro wins on the narrative step itself thanks to a more mature ELI assistant and a native MCP server for Claude/ChatGPT.

---

- Allocate resources by skills, seniority, and availability
- Track time against projects and budgets in real time
- Manage team time-off and capacity in one calendar
- Visualize project timelines and dependencies via Gantt charts
- Track project budgets and profitability per client engagement
- Generate client invoices directly from tracked time and expenses
- Recognize revenue by project type and contract terms
- Model financial scenarios with a built-in scenario builder
- Forecast future revenue and utilization across the portfolio
- Manage the sales pipeline and proposals via built-in CRM
- Automate recurring workflows with rule-based automations
- Run AI Agents to autonomously execute defined work tasks
- Capture meeting notes automatically with AI Notetaker
- Report on utilization, margins, and project health via dashboards

---

1. **Pull live time + cost + SOW** - Track time against projects and budgets in real time; Track project budgets and profitability per client engagement
2. **Calculate live margins** - Track project budgets and profitability per client engagement; Recognize revenue by project type and contract terms
3. **Identify variance drivers** - Report on utilization, margins, and project health via dashboards; Model financial scenarios with a built-in scenario builder
4. **Draft narrative w/ citations** - Run AI Agents to autonomously execute defined work tasks; Capture meeting notes automatically with AI Notetaker
5. **Route HITL Finance + AM** - Automate recurring workflows with rule-based automations
6. **Distribute to leadership** - Report on utilization, margins, and project health via dashboards

---

- **Pricing** - Three named tiers (Essential $10, Professional $25, Ultimate $33 per user/mo on annual); volume discounts at 50+ seats; nonprofit 50% discount; no free tier but 14-day trial requires no credit card.
- **Setup** - Moderate (1–3 weeks)
- **Stack** - works standalone; complements Slack, Xero, QuickBooks, HubSpot, Jira, Personio, BambooHR
- **Scale fit** - Mid-market (10–500 employees)
- **Breaks at scale** - No US or custom data residency option (EU AWS only); no HIPAA or ISO 27001 certification; enforce-SSO/2FA gated to top-tier plan; bootstrapped vendor with \~150 employees creates concentration risk for large enterprise procurement.
- **Buying motion** - self-serve · trial available for serious eval · low procurement

---

- **Compliance** - SOC 2 Type II, GDPR, CCPA
- **Auth** - SSO, SAML, MFA, SCIM
- **Major integrations** - Slack, Jira, HubSpot, Xero, QuickBooks, Google Calendar, Zapier, Microsoft Outlook
- **Flags** - AI-native · API · Mobile app · Trial
- **Deployment** - SaaS

---

- *Strongest* - **Integrated agency financial management.** End-to-end financial layer covering budgets, rate cards, retainers, revenue recognition, invoicing, overhead calculation, and multi-subsidiary forecasting - all tied to live project data rather than exported to a separate finance tool.
- *Strong* - **Profitability visibility per project and account.** Real-time budget burn, billable utilisation, and margin dashboards at the project and account level give agency finance leads a live P\&L without manual spreadsheet reconciliation.
- *Strong* - **Built-in sales CRM and proposal pipeline.** A native CRM with deal pipelines, company/contact records, and PDF proposal export removes the need for a separate CRM for agencies whose sales motion is project-based.
- *Strong* - **Resource planning with capacity conflict resolution.** Scheduling placeholders, workload views, time-off management, and a booking conflict resolver allow resource managers to plan and rebalance capacity without leaving the tool.
- *Emerging* - **Native AI Agents for autonomous work.** Productive 5.0 (launched May 2026) introduced AI Agents that execute tasks autonomously within user-defined limits - including resource allocation, timesheet auto-fill from calendar analysis, and call note-to-task conversion - going beyond copilot-style suggestions.

---

- **Vendor** - Founded 2014 · Private · Bootstrapped · Stability: Stable
- **Recent 12 mo** - Productive 5.0 launched May 11, 2026 - largest release in company history, introducing AI Agents, AI Notetaker, Connectors, MCP Server, and Skills; \~58% ARR growth YoY (to \~$6.8M ARR as of Oct 2024 per GetLatka); headcount grew to \~153 by Feb 2026; no acquisitions, layoffs, or leadership changes reported.
- **Support** - G2 4.6 · Channels: Chat, Email, Community · Quality: Strong
- **Common complaints** - Occasional bugs in time logging and invoice/PDF export, Steep initial learning curve for full financial configuration, US-timezone support lag (company headquartered in Zagreb, Croatia)

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** Both
- Because Productive replaces 4–5 separate tools (PM, time tracking, invoicing, resource planning, CRM), migrating out requires rebuilding those workflows in successor tools simultaneously, raising effective switching cost despite clean CSV/API data export.

---

### Scoro

[*Website Link*](https://www.scoro.com/)*&#x20;· Professional Services Automation · Match 9/10 · Confidence: High*

---

TL;DR - Best if narrative quality matters most - Scoro's ELI assistant plus the native MCP server lets you wire Claude/ChatGPT directly to live margin data and produce a cited variance story without exporting to a BI tool. Coverage gap: Explicit multi-stakeholder HITL routing (Finance approval then AM approval) is not a first-class workflow - supplement with Slack approvals or a simple ticketing handoff.





Pick for this workflow if - Narrative quality matters most - Scoro's ELI assistant plus the native MCP server lets you wire Claude/ChatGPT directly to live margin data and produce a cited variance story without exporting to a BI tool.

Skip for this workflow if - You need retainer rollover and revenue-recognition logic on the entry tier - those are gated to Growth/Performance plans, so the real per-seat cost lands at $49.90/user/mo.

Gotcha - MCP-driven narrative drafting works, but Scoro doesn't ship a pre-built 'margin narrator' template - your team will need to author the prompt scaffolding and citation pattern.

Coverage gap - Explicit multi-stakeholder HITL routing (Finance approval then AM approval) is not a first-class workflow - supplement with Slack approvals or a simple ticketing handoff.

Vs. top competitor for this workflow - Scoro edges Productive on the narrative step (more mature AI assistant + MCP); Productive edges Scoro on autonomous AI Agents that can execute the routing/distribution actions, not just answer queries.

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

1. **Pull live time + cost + SOW** - Log billable and non-billable time with background timer; Capture supplier bills and employee expenses against projects; Create project quotes with automated cost and margin estimation
2. **Calculate live margins** - Track budget burn in real time against planned vs actual costs; Forecast project profitability by role, service, and client
3. **Identify variance drivers** - Report across 47 pre-built templates for financial and performance analysis; Forecast project profitability by role, service, and client
4. **Draft narrative w/ citations** - Query business data in natural language via AI assistant (ELI); MCP server for AI orchestration
5. **Route HITL Finance + AM** - Manage recurring retainer work with rollover tracking
6. **Distribute to leadership** - Report across 47 pre-built templates for financial and performance analysis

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

### Workamajig

[*Website Link*](https://www.workamajig.com/)*&#x20;· Agency Management ERP · Match 7/10 · Confidence: Medium*


---

TL;DR - Best if you're a media-heavy agency or in-house marketing team that needs project profitability to roll up through a native GL (no Xero/QBO export) and you can stomach a 3–6 month implementation. Coverage gap: Step 4 (AI narrative + citations) is not covered natively - pair with a Claude/ChatGPT workflow over Workamajig API exports, or use Pigment/Scoro as the narrative layer on top.





Pick for this workflow if - You're a media-heavy agency or in-house marketing team that needs project profitability to roll up through a native GL (no Xero/QBO export) and you can stomach a 3–6 month implementation.

Skip for this workflow if - AI-drafted narrative is essential - Workamajig is not AI-native and you'll need to bolt on a separate LLM layer (Claude/ChatGPT against exports) to handle the narration step.

Gotcha - Reviewers consistently flag dated UI and load lag - building a margin-narrative loop that depends on fast dashboard interaction will feel sluggish at larger team sizes.

Coverage gap - Step 4 (AI narrative + citations) is not covered natively - pair with a Claude/ChatGPT workflow over Workamajig API exports, or use Pigment/Scoro as the narrative layer on top.

Vs. top competitor for this workflow - Workamajig wins on financial depth (native GL, media-buy integration) for steps 1–2; Productive and Scoro both decisively win on step 4 narrative drafting because Workamajig has no AI layer.

---

- Kick off projects from templates with pre-built schedules, resourcing, and budgets
- Convert approved estimates into live budgets tracked against actuals in real time
- Route creative files through multi-round proofing with annotation and markup tools
- Request simultaneous vendor bids and generate purchase orders with prebilling
- Bill clients on time-and-materials, fixed fee, retainer, or media billing models
- Track team utilisation across tasks, meetings, and vacations by office or department
- Submit project requests and track status through a client-facing intake portal
- Group related projects into campaigns with unified reporting and billing
- Analyse profitability by client, service, and project with built-in reporting
- Run a full agency general ledger, accounts payable/receivable, and invoicing natively
- Sync media orders and invoices with external media platforms
- Support multi-currency, multi-office operations with global financial rollup
- Enforce enterprise security via SSO, 2FA, and optional on-premises installation

---

1. **Pull live time + cost + SOW** - Convert approved estimates into live budgets tracked against actuals in real time; Sync media orders and invoices with external media platforms
2. **Calculate live margins** - Analyse profitability by client, service, and project with built-in reporting; Run a full agency general ledger, accounts payable/receivable, and invoicing natively
3. **Identify variance drivers** - Analyse profitability by client, service, and project with built-in reporting
4. **Draft narrative w/ citations** - *not covered natively*
5. **Route HITL Finance + AM** - Bill clients on time-and-materials, fixed fee, retainer, or media billing models
6. **Distribute to leadership** - Analyse profitability by client, service, and project with built-in reporting

---

- **Pricing** - Tiered per-seat pricing starting at $50/user/mo for 5–9 users, scaling down to \~$34/user/mo at 50–99 users; annual billing is the published rate with one month free for prepayment; no free trial or free tier.
- **Setup** - Heavy (3–6 months) · requires dedicated admin
- **Stack** - works standalone; complements Slack, Google Sheets, Zapier, Adobe Creative Cloud
- **Scale fit** - SMB (5–500 employees)
- **Breaks at scale** - Reviewers consistently report UI lag, slow load times, and overwhelming navigation complexity at larger team sizes; the interface is frequently cited as outdated and unsuitable for enterprise-scale rollouts.
- **Buying motion** - demo-led · medium procurement

---

- **Compliance** - GDPR
- **Auth** - SSO, SAML, MFA
- **Major integrations** - Zapier, Slack, Google Sheets, Excel, QuickBooks (via Zapier/third-party), Xero (via third-party)
- **Flags** - API
- **Deployment** - Hybrid

---

- *Strongest* - **Built-in agency accounting module.** Replaces standalone tools like QuickBooks with purpose-built agency financials-billing, purchasing, and general ledger-eliminating the need for external accounting integrations.
- *Strong* - **Unified creative agency ERP.** Combines project management, resource scheduling, CRM, time tracking, and full accounting in a single system designed exclusively for creative agencies and in-house marketing teams.
- *Strong* - **Built-in traffic and resource scheduling.** Native traffic management allows operators to assign, schedule, and balance workloads across teams, departments, and offices without a separate resourcing tool.
- *Strong* - **Dedicated per-account trainer/manager.** Every account receives an assigned account manager who handles onboarding and ongoing support for the life of the subscription-an unusual white-glove model at this price tier.
- *Mature* - **Dual in-house and agency product tier.** Ships separate pricing and feature configurations for independent creative agencies and corporate in-house marketing departments under a single platform.

---

- **Vendor** - Founded 1986 · Private · Bootstrapped · Stability: Stable
- **Recent 12 mo** - New 'Next Era' UI theme and dark mode shipped in 2025; accounting and analytics capabilities enhanced mid-2025 after agency-owner feedback; 2026 Scholarship Program launched; company described AI roadmap as a 'thoughtful approach' with no shipped AI features confirmed as of early 2026; Project Management Bootcamp event held in San Diego, February 2026.
- **Support** - G2 3.7 · Channels: Email, Phone · Quality: Mixed
- **Common complaints** - Steep learning curve with overwhelming interface complexity, Outdated, clunky UI with frequent lag and slow load times, Long initial setup-some users report 6–12 months to full adoption

---

- **Contract:** Annual · **Migration:** High · **Data export:** Both
- Workamajig's integrated accounting, billing history, and project financials are deeply embedded in proprietary data structures, making migration off-platform a significant financial reconciliation effort.

---

### Others Worth Considering

- [**Forecast**](https://www.forecast.app/) *AI-native PSA platform* - Pick instead of Productive if AI-assisted estimates and proactive margin-risk alerts (firm-specific, learned from your own top performers) are the wedge - but only if you have 15+ users and don't mind a demo-led sale with no public pricing.
- [**Ramp or Brex + Workamajig / Productive.io**](https://www.brex.com/) *Corporate card plus agency PSA* - Pick this stack instead if production out-of-pocket spend dominates your margin story - Ramp's AI policy agents pull card-level costs into Productive/Workamajig with markup billing, so the variance narrative includes real-time OOP recovery, not just labour.
- [**Pigment AI**](https://www.pigment.com/) *AI-native enterprise planning* - Pick instead if you've outgrown PSA-native reporting and want a real AI-native FP\&A layer (Modeler/Analyst/Planner agents + auto variance narratives) sitting on top of your existing PSA - accept the $30K–$75K/yr floor and 2–4 month implementation.
- [**Harvest + native invoicing**](https://www.getharvest.com/) *Time tracking and invoicing* - Pick instead if you're a sub-20-person agency that just needs time→budget→invoice with real-time budget alerts and will handle the variance narrative manually - vastly cheaper and lighter than Productive or Scoro.
- [**AgencyAnalytics**](https://agencyanalytics.com/) *Agency client reporting platform* - Pick instead only if your 'profitability narrative' is really campaign performance reporting to clients - AgencyAnalytics nails AI-generated, white-labelled marketing reports, but it doesn't hold time/SOW/margin data, so it won't replace a PSA for true project profit.

---



For profitability narration, custom is rarely the right answer. The data half is solved by agency-native PM and finance platforms; the narrative half by AI-augmented FP\&A tools and configurable BI + LLM stacks. Custom earns its complexity only in narrow cases:

- Holding-co structures with cross-entity charging, transfer pricing, and shared-resource allocation no OTS vendor models cleanly
- Unusual fee structures - performance fees, equity-for-services, JV revenue shares - outside standard agency accounting
- Pre-existing custom time-tracking or finance systems that no OTS narrative vendor integrates with
- A specific narrative framework (e.g. matching the MD's board commentary style) needing deep prompt engineering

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

For almost every mid-market agency, OTS is enough. The selection question is agency-native (Productive.io / Workamajig / Scoro) vs finance-led (Sage Intacct / NetSuite + Vena / Cube) - usually agency-native, unless finance is the dominant stakeholder and consolidation outweighs agency-specific reporting. Narrative quality is mostly won or lost in prompt design, HITL discipline, and clean upstream data - not vendor selection.

---



**Goal:** Build a continuous margin signal finance and account leadership trust enough to act on - without erasing the qualitative judgment that should still come from humans who know the client.

- **Scope the pilot:** One practice or client portfolio (10–25 active projects). Run weekly narration alongside the existing month-end cadence - don't replace anything yet.
- **Set expectations:** AI drafts; ADs and finance approve and edit. Distribution only after human sign-off during pilot. Auto-distribution comes later.
- **Run side-by-side:** For 6–8 weeks, generate the narrative weekly and compare against human-authored month-end commentary. Track accuracy, what the agent caught early, and what humans surfaced that it missed.
- **Show it live:** Demonstrate before / after on a real project in a leadership meeting - a project the agent flagged in week 4 that the human report would have surfaced in week 12.
- **Measure outcomes:** Margin trend by practice and account, hours saved, time-from-variance to documented action, and the rate of acted-on vs ignored narratives.
- **Create a correction loop:** AMs flag bad attributions or wrong tone. Finance flags miscategorised costs. Weekly review with finance and one AD for the first 8–10 weeks.
- **Expand deliberately:** Add practices one at a time. Add event-triggered alerts only after the weekly narrative is trusted. Add pitch-pricing recommendations last.

---

- Any narrative covering a top-tier or strategic client account
- Any project flagged at >110% budget burn or sub-zero margin
- Any new practice or client type the agent hasn't seen
- Any quarter-end or board-distribution narrative
- Any narrative where data confidence is below threshold (missing time, unmatched costs, SOW ambiguity)
- **Manual override** - the FD can always pull a narrative from the queue and rewrite it manually

Phase 2 expands into proactive intervention - the agent drafts the staffing rebalance, scope-recovery message, or retainer renegotiation note, not just the narrative. Phase 3 chains narration with forward forecasting and pitch-pricing - historical margin patterns feed into the SOWs being drafted next week.

---



Profitability narration touches a sensitive part of the agency. ADs own the client relationship and the margin story; practice leads own staffing and over-servicing; finance owns the numbers. All three have strong, sometimes conflicting opinions about how profitability should be discussed. Treat the rollout as a change in working pattern, not a tool deployment - and secure a manager-level rollout sponsor (FD or MD) **before** the pilot. Without that sponsor, every uncomfortable narrative becomes a debate about whether the agent is *right*, and rollout stalls before the labour case is proven.

- **Control & Trust:** The agent drafts and recommends - humans always edit and approve before distribution. Show citations behind every driver claim with links to time entries. A sceptical AD should be able to see *why* the agent reached its conclusion and override it with one click and an explanation that feeds back into the next iteration.
- **Cognitive Load:** Surface the narrative inside the tools people already use - Slack for leadership, the PM tool for ADs, the finance queue for finance. Don't make any group log into a separate portal. The narrative should feel like a smarter version of the email the FD already writes.
- **Motivation:** Less reconciliation, more strategy for finance. Less defensive narrative-writing, more proactive client prep for ADs. Less guessing, more evidence for practice leads on staffing. Track and share the metric each group cares about: margin trend, hours back per close, time-from-flag to action.
- **Identity:** Position the agent as the FD's analyst, not their replacement. The agent does the reconciliation and pattern-spotting; humans do the judgment - what the narrative means, what the client conversation should be, how to staff the recovery. The role becomes more strategic; the spreadsheet work goes away.

---

**Change Management Team.** As with every agent deployment, four equivalent job duties need to ideally be in place: CIO / CAIO-level coverage top down, an AI Lead and Department Lead working closely together to embed the agent into existing workflows, and an AI Champion driving on-the-ground adoption, training, and feedback capture. Conducting AI's training on these roles launches shortly.

Expect 1–2 ADs per practice to resist initially - typically those who view qualitative control over the margin story as a relationship-management asset, or who've used the slow cadence as cover for over-servicing that hasn't paid off. That's normal, not a rollout failure. Pair sceptics with early adopters and let the trend numbers persuade.

Some ADs will feel surveilled - *"is the agent watching my book?"* Address it head-on: the agent watches projects, not people; variance drivers point at the work, not at individual staffing decisions. Narratives go to the AM first, not over their heads. The audit trail exists to defend the agency in renewal conversations, not to second-guess the team. Trust is earned by transparency on the parts that affect the working relationship.

---



Profitability narration handles client commercial data, staff time records, supplier costs, and commentary that may touch on individual staffing performance. Several frameworks apply:

- **GDPR (EU):** Time entries and approval records contain employee personal data; client fee data is confidential commercial data under DPAs. Confirm processors (PM platform, finance system, BI / LLM layer) are GDPR-compliant and that subject access / deletion requests can be honoured across the chain.
- **GDPR Article 22:** Pure narrative generation is generally not "a decision producing legal effect" - the narrative is read by humans before action. **Safeguard pattern:** keep the finance + AD HITL gate in place during pilot and the first 6 months, log every auto-generated narrative, and ensure nothing is distributed without human approval.
- **CCPA (California):** Honour deletion and opt-out requests for California-resident client contacts and any agency staff covered by CCPA-relevant records.
- **Vendor sourcing:** Finance and PM platforms must hold the relevant DPAs and sub-processor disclosures. LLM vendors should commit to no training on agency commercial data; confirm contracts cover this.
- **Data residency:** Most modern agency PM and finance platforms are US-hosted with EU regions available. For UK / EU data, confirm deployment region and that SCCs are in place for any US data flow.
- **MIT V4 risk taxonomy:** **Safe** (operational financial reporting) with **Mis** (misinformation / misleading narrative) risk surface. Narratives can sound more confident than the data supports. Mitigation: require citations on every driver claim, flag low-confidence sections, and brief HITL reviewers to challenge overstated language.
- **SOC 2:** CC criteria default. Confidentiality (C) is elevated given that fees, rate cards, and staffing costs are sensitive commercial data - particularly C1.1 and C1.2.
- **EU AI Act:** Profitability narration is Minimal Risk. If the narrative is ever used to drive automated employment decisions (e.g. staffing changes based on margin attribution), risk rises sharply - keep humans in the loop on any staffing implication.
- **IP / client confidentiality:** Multi-client agencies must verify vendor data-isolation prevents cross-tenant exposure, and that no shared LLM training occurs on agency-specific data. Client MSAs may explicitly prohibit AI processing - audit the active MSA portfolio before rollout.
- **Auditability:** Maintain logs of source data, narrative drafts, approver identity, edits, and final distributed output for at least 7 years or longer if dictated by client MSAs.

Review with legal / security teams before rollout, particularly for agencies serving regulated clients (financial services, healthcare, government), handling EU / UK personal data through US-hosted infrastructure, or operating under client MSAs with explicit AI-processing restrictions.

---



Profitability narration is the highest-leverage Phase 1 finance agent for any mid-market agency running more than 30 concurrent projects. Most agencies already know which projects lost money - the gap is in understanding *why*, in time to do something about it. The narrative gap, not the data gap, is what bleeds margin.

The math is straightforward. The discipline is harder. Start with one practice, run narration alongside the existing cadence, and let the agent distribute on its own only after human-reviewed narratives have been right for two consecutive months. Add event-triggered alerts second. Add pitch-pricing influence last.

Done well, this agent doesn't replace finance judgment or AD instinct - it concentrates both on the margin decisions that actually move the agency's P\&L.
