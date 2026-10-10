**Overview**

Dynamic data is the live operational layer of the Finance & Operations Brain. Where static data (lesson 3) tells the Brain who the agency is and what commercial terms it operates under, dynamic data tells the Brain what is happening in the agency's finances and operations right now - which projects are over budget this week, which invoices are overdue, which freelancers are about to blow their engagement-fee cap, what the controller and CFO actually agreed in yesterday's reforecast call. Without dynamic data the Brain answers from policy and history alone; with it, the Brain becomes a real-time intelligence partner that surfaces what changed this morning and what it means for client profitability, utilisation, cashflow, and forecast.

---

**The Three Streams of Dynamic Data**

Dynamic data for a Finance & Operations Brain breaks into three streams:

- **Software integrations.** The continuous data flowing in from the tools the finance and ops team uses every day - accounting / ERP entries, time-and-billing activity, project management status, invoicing and AR, expense submissions, freelancer engagements, payroll runs. This is the structured, machine-generated layer.
- **Meeting records.** Transcripts and summaries from finance team meetings, client billing reviews, partner-and-CFO check-ins, resourcing meetings, scope-creep conversations, freelancer rate negotiations, board reporting prep, audit prep sessions. This is the unstructured, human-generated layer that captures the reasoning the ledger does not.
- **Internet research.** External signals the function needs to stay current - agency-industry benchmarks (SoDA, AAAA, IPA, R3, Mirren), holding-co quarterly disclosures, agency M\&A activity, freelancer rate trends, vendor pricing changes, payroll and tax law changes by jurisdiction, accounting standard updates affecting agencies (revenue recognition, lease accounting, talent cost capitalisation).

Each stream has its own capture pipeline, refresh cadence, and quality treatment. Below.

---

**Stream 1: Software Integrations**

The structured operational data, pulled continuously from the function's daily tools:

- **Accounting / ERP (Xero, QuickBooks Online, NetSuite, Sage Intacct, Workamajig finance module).** Journal entries, AR and AP postings, revenue recognised by client and project, expense allocations, vendor spend, write-offs, month-end close entries. The Brain uses this to answer "what is the current run-rate revenue by client this quarter," "which clients are tracking under budget on retained scope," and "where has overhead absorption landed this period vs forecast."
- **Time-and-billing / resource management (Workamajig, Paprika, Synergist, Harvest, Tempus, Forecast, Float, Runn).** Time entries by person, project, discipline, billability flag, capacity vs allocation, in-flight utilisation. The Brain uses this to surface "which projects are tracking over the time budget at week 4 of a 12-week scope," "which senior creatives are at 110% allocation while their juniors are at 60%," and "which disciplines are leaning on freelancers this quarter."
- **Project management activity (Asana, Monday, Wrike, ClickUp, Workamajig project module).** Project status updates, scope changes flagged, milestone completion, blocker logs. The Brain uses this to link financial entries to operational reality - "this project's time spend is 1.4x budget; the project management log shows two unbudgeted creative reviews."
- **Invoicing and AR (Stripe, Bill.com, Chaser, Xero / QBO invoicing modules).** Invoice issued, paid, ageing, collections notes. The Brain uses this to answer cashflow and client-payment-behaviour questions - "which clients have slipped from 30-day to 60-day payment over the last 6 months," "which invoices over $50K are at ageing 60+ days right now."
- **Expense and card spend (Expensify, Pleo, Brex, Ramp, Divvy).** Project-coded expenses, vendor spend, T\&E, credit card activity. The Brain uses this to surface unattributed spend, expenses miscoded to overhead that should sit on a client P\&L, and category trends.
- **Freelancer engagements (procurement system, freelancer-roster spreadsheet, vendor management).** Engagement start and end, agreed fee, current spend against fee, payment status, rate-card position. The Brain uses this to surface "which freelancers are at 90% of their engagement fee with 50% of the work remaining."
- **Calendar.** Finance team meetings, client billing reviews, month-end close milestones, board prep, audit prep. The Brain uses this to surface practice-wide patterns - which weeks the finance team is overloaded, where bottlenecks form during close.

For each integration, the prep work is: API access (modern finance and ops tools have APIs; older deployments may need export-based syncs), connector configuration through your platform, scope-of-data agreement (what the Brain reads vs ignores, with tier-scoping respected), and refresh frequency (lesson 6 covers cadences).

---

**Stream 2: Meeting Records**

The unstructured human layer. This is where the most valuable Brain content lives because it contains the reasoning, the commercial judgement, the partner-and-CFO calibration - context that never makes it into a journal entry or a status report in full:

- **Finance team meetings (weekly close, monthly P\&L review, quarterly forecast).** What the team identified as the variances, why, what assumptions changed in the forecast, what the controller flagged as needing investigation. The Brain uses this to teach pattern recognition across periods - "the team consistently flags this client at week 8 of every quarter; the variance pattern is now visible."
- **Client billing reviews.** Per-client monthly or quarterly billing conversations - what is being billed, what is being absorbed, what change orders are in flight, what the client is pushing back on. Captured by transcript, the Brain can compare across clients and surface recurring scope-creep and write-off patterns the agency is living with.
- **Partner-and-CFO check-ins.** The reasoning behind authority-threshold write-off decisions, the rationale for accepting certain commercial trade-offs, partner-level visibility into specific client situations. The Brain uses this to capture the commercial calibration that newer finance team members otherwise have to learn by shadowing.
- **Resourcing and traffic meetings.** The weekly resourcing call where the COO, traffic manager, and ECD line up capacity against project demand. Captures the trade-offs (which project gets the senior CD, which gets a freelancer, which gets pushed) that drive utilisation and margin.
- **Scope-creep and change-order conversations.** When a client requests an extension, the agency-side debate (is this in scope, is this a change order, do we absorb to protect the relationship). Captured by transcript, the Brain holds the precedent for the next conversation with that client.
- **Freelancer rate negotiations.** The agency's negotiating position with specific freelancers, the patterns of who flexes on rate and who does not. Highly sensitive, finance-tier access only.
- **Board reporting and holding-co reviews.** The conversations behind the board pack, the questions the board asked, management's response. Brain uses this for board-prep continuity year over year.
- **Year-end audit prep and external auditor conversations.** The judgement calls the agency made on revenue recognition, capitalisation, write-offs. Important for the next year's audit prep and for any due-diligence event.

Capture mechanisms are mature in 2025 - 2026: Otter, Granola, Read, Fireflies, Zoom AI summaries, Microsoft Teams summaries. Pick one tool for the function, get CFO buy-in, define the consent model for client billing calls (some clients will not consent to AI processing - respect it), and route transcripts to a document-management location the Brain reads, with tier-scoping intact.

---

**Stream 3: Internet Research**

External signals the function needs without an internal source:

- **Agency-industry benchmarks (SoDA, AAAA, IPA, R3, Mirren reports).** Utilisation benchmarks, EHR benchmarks, overhead ratios, revenue per head, EBITDA margin benchmarks by agency size and type. The Brain uses these to ground "are we tracking with the market" questions and to flag where the agency is materially above or below comparable peers.
- **Holding-co quarterly disclosures (WPP, Omnicom, Publicis, Interpublic, Stagwell, Dentsu, Havas, S4 Capital).** Public segment results, organic growth, margin trends, M\&A commentary. Useful context for board reporting and forecast-defence.
- **Agency M\&A activity.** Acquisitions, valuations, multiples on revenue and EBITDA, deal structures. Useful for any agency contemplating its own M\&A path and for benchmarking partner-economics expectations.
- **Freelancer rate trends.** Rate-card movements in specific disciplines (motion, AI engineering, senior creative leadership, performance media specialists). The Brain catches market drift before the agency's freelancer roster becomes uncompetitive on price or quality.
- **Vendor pricing changes.** Material vendor cost increases (production houses, post-production, talent agency rates, tech subscriptions, media platform rate cards). Inputs to forecast and pass-through-billing assumptions.
- **Payroll, tax, and accounting standards updates by jurisdiction.** Changes to PAYE / payroll tax, new revenue recognition guidance (ASC 606 amendments, IFRS 15 interpretations), lease accounting changes (ASC 842 / IFRS 16), R\&D tax credit eligibility changes. Compliance-critical and easy to miss.
- **Regulatory updates relevant to client funds and trust accounting.** Where the agency holds client production funds or media spend in trust, the relevant trust-accounting and AML rules.

Capture pipelines: RSS feeds from standard-setters and industry bodies, paid subscriptions (SoDA, AAAA, holding-co IR pages), manual flagging by the CFO or finance ops lead. Volume is lower than the other two streams; quality and recency are what matter, especially around rate cards and accounting standard changes that affect the forecast.

---

**Best Practices for Dynamic Data**

- **Start with the two streams that pay back fastest.** For most agencies, software integrations (accounting + time-and-billing + project management) and meeting records (finance team meetings, client billing reviews) are the highest value. Internet research comes in waves 2 - 3 of the rollout.
- **Set refresh cadences explicitly.** Accounting refreshes daily (hourly during month-end close week). Time-and-billing refreshes hourly during the workweek. Project management refreshes daily. Invoicing and AR refresh daily. Meeting transcripts on completion. Internet research and benchmarks refresh weekly to monthly depending on source. Lesson 6 covers maintenance in detail.
- **Filter the noise.** Not every accounting entry matters (auto-reversing accruals, system-generated allocations). Not every meeting transcript needs ingestion (5-minute scheduling calls, administrative check-ins). Filter aggressively so the Brain's signal-to-noise ratio stays high.
- **Handle confidentiality and access tiers at ingest, not later.** Apply tier-scoping metadata at ingestion time. Apply employee-data flags where personal compensation is in the source data. Apply client-consent flags to billing transcripts where the client has not consented to AI processing. Lesson 6 covers retention.
- **Plan for failure.** Connectors break. Accounting APIs get rate-limited during month-end close. Transcripts fail to upload. Build monitoring so the finance ops lead knows when the Brain's freshness is degrading - especially during close week and the budgeting / forecast cycle when freshness matters most.

---

**What This Means For You**

- **For the CFO / Finance Director**: dynamic data is where the Brain's operational value lives. The investment is mostly in capture infrastructure - meeting transcription, accounting API access, time-and-billing connectors, invoicing and AR connectors. Once set up, the Brain stays current automatically, including through month-end close and forecast cycles.
- **For the Financial Controller**: dynamic ingestion is where access tiers have to hold under load - especially during close week when the team is moving fast. Validate that ingestion respects tier walls in steady state and during high-pressure windows. Spot-check quarterly.
- **For the COO / Head of Operations**: utilisation and resourcing data feeding the Brain becomes the substrate of the weekly resourcing decision. Make sure time-and-billing data is being captured consistently across the agency - the Brain depends on it.
- **For Finance Managers and Resource Managers**: get the team into the habit of routing meeting transcripts to the Brain folder, with the right client and project code on the file. The agency's commercial learning depends on it. Make it a finance-meeting and resourcing-meeting norm.
- **For Billing Leads and AR Specialists**: assume your client billing conversations go into the Brain. Apply the same standard you would if the CFO were in the room - both for tone and for the precision of what is captured in writing.

---

**Apply It**

Pick the two highest-value dynamic streams (software integrations, then meeting records) and stand up the capture pipelines with tier-scoping intact. Set refresh cadences for each. The Brain becomes operationally useful the day these pipelines run reliably. Lesson 5 (RAG Architecture) covers how the Brain retrieves from this data to answer questions while enforcing access boundaries.
