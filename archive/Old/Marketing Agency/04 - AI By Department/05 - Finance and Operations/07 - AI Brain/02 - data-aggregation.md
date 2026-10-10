**Overview**

A Finance & Operations Brain is only as good as the data it has read. Before the Brain can answer "which clients are truly profitable when overservicing is properly attributed" or "which freelancers blow our cinematic film margins," somebody has to find, collect, clean, structure, and access-scope the data the Brain will retrieve from. For an agency this is the unglamorous foundation of the entire Phase 2 effort - and it is where 60 - 75% of the project cost lives, plus the confidentiality-scoping work that financial data demands. This lesson is the playbook for what data goes into the Brain, where it comes from, and how to prepare it.

---

**The Data Sources That Matter For Finance & Operations**

A Finance & Operations Brain typically pulls from these sources, in rough order of value:

- **Accounting / ERP (Xero, QuickBooks Online, NetSuite, Sage Intacct, Workamajig finance module).** General ledger, AR/AP, revenue recognition by client and project, expense allocation, vendor spend, write-offs, journal entries. The spine of the Brain's understanding of agency economics.
- **Time-and-billing / resource management (Workamajig, Paprika, Synergist, Harvest, Tempus, Forecast, Float, Runn).** Time entries by person, project, discipline, billable / non-billable split, utilisation, capacity, allocation. This is what turns raw cost into client and project profitability.
- **Project management (Asana, Monday, Wrike, ClickUp, Workamajig project module).** Project metadata, briefs, scope, milestones, status, team assignment, deadlines. The Brain links financial entries to the work they paid for.
- **Contracts and MSAs (Ironclad, Juro, PandaDoc, DocuSign archive, SharePoint legal folder).** MSAs, SOWs, change orders, retainer agreements, freelancer contracts, vendor agreements. The boundary layer that defines what is in scope, what should have been billed, and where change-order recovery is owed.
- **Invoicing and AR (Stripe, Bill.com, Chaser, Xero / QBO invoicing modules).** Invoice records, payment status, ageing reports, collections notes. The Brain uses this for cashflow and client-payment-behaviour queries.
- **Expense and card spend (Expensify, Pleo, Brex, Ramp, Divvy).** Project-coded expenses, vendor spend, T\&E. Often the source of the leakage hiding in client P\&Ls.
- **HR and payroll, freelancer roster (Gusto, ADP, Deel, BambooHR, Rippling, freelancer-roster spreadsheets).** Salary cost loaded by employee, freelancer rates, contracts, payment terms. Required to convert time entries into true cost. **Note: employee compensation requires the strictest access tier in the Brain.**
- **Meeting transcripts (Otter, Granola, Read, Fireflies, Microsoft Teams summaries).** Finance team meetings, client billing conversations, MD-and-CFO partner check-ins, board reporting prep, freelancer rate negotiations, scope-creep discussions. Captures the reasoning behind decisions that ledger entries do not.
- **Email and Teams archive (Microsoft 365 / Google Workspace).** Client billing threads, scope-change discussions, freelancer rate threads, vendor negotiations. Subject to confidentiality and access-tier rules covered below.
- **External / industry benchmarks (SoDA reports, AAAA benchmarks, R3 / Mirren / IPA studies, holding-co disclosures).** Industry-wide rate cards, utilisation benchmarks, overhead ratios, agency M\&A multiples. Context for "are we tracking with the market."

Not every source goes in on day one. Start with accounting + time-and-billing + project management (the three highest-value sources for an agency Finance & Ops Brain), then add contracts and expense in wave 2, transcripts and email in wave 3.

---

**Static vs Dynamic Data**

The Brain's data splits into two categories, and the prep work differs:

- **Static data.** Doesn't change daily. Agency info, finance and ops team profiles, the agency's operating playbook (chart of accounts, project-coding rules, billable-rate cards, freelancer-rate bands, capitalisation policy, revenue recognition method), client commercial terms, KPI definitions. Covered in detail in the next lesson.
- **Dynamic data.** Changes continuously. Live time entries, invoices issued and paid, expense submissions, new SOWs and change orders, freelancer engagements, transcripts. Covered in the lesson after.

Static gets prepared once with periodic refresh (quarterly, plus a deeper refresh after rate-card changes or chart-of-accounts updates). Dynamic needs ongoing capture pipelines and refresh cadences (lesson 6 covers maintenance).

---

**The Four Steps of Data Preparation**

For each source, the prep process is the same four steps, with finance-specific overlays:

- **Collect.** Get the data out of its source system. Modern accounting platforms (Xero, QuickBooks Online, NetSuite) have well-documented APIs; time-and-billing systems have export or API tooling; project management connectors are mature; contract repositories vary widely. The Phase 1 Co-Pilot's permissions and connector work gives the agency a head start. **Finance-specific note**: collection must respect access tiers from day one - employee compensation, partner economics, and client-specific gross margins cannot be ingested into a single uniform-access pool.
- **Normalise.** Get the data into a consistent format. Standardise project codes across accounting and project management (the single biggest cause of bad client P\&Ls is project codes that don't match), standardise client identifiers, standardise discipline tags (Creative, Strategy, Account, Production, Media, Data, Finance, Ops), standardise rate bands, standardise revenue-recognition policy across project types (fixed fee, retainer, T\&M, performance-based). Mismatches here are where the Brain's quality degrades fastest, and in finance the consequence is a wrong number on a margin report.
- **De-duplicate and cleanse.** Remove the same invoice appearing in three folders, resolve the SOW that has been amended five times with no clear final version, strip irrelevant noise (system-generated audit logs, ledger reversals that net to zero, calendar holds in the time system). Preserve every entry that touches a billable hour or a vendor cost - even the small ones add up across a year.
- **Tag and structure.** Apply metadata so the Brain can retrieve intelligently and respect access boundaries. Tag every chunk with: client, project code, project type (brand platform, TVC, social, content shoot, performance, retainer), discipline, fiscal period, billability flag, scope-vs-out-of-scope flag, access tier (general / finance-only / partner-only / board-only). The richer the metadata, the better the retrieval (lesson 5 covers why) - and for finance, the safer the access enforcement.

This sounds simple. It is not. A 60 - 200 person agency with 5 - 10 years of operating history has hundreds of thousands of time entries, tens of thousands of invoices and ledger lines, and substantial inconsistency in how project codes were applied. Expect 5 - 9 weeks of finance ops lead time to get the first cut of data ready.

---

**Privacy, Confidentiality, and Access Tiers**

Financial data is more confidentiality-sensitive than almost any other dept's data corpus inside an agency. Before any data goes into the Brain:

- **Default to tiered access.** The Brain should support at least four access tiers: general (utilisation by discipline, anonymised), finance team (full client P\&L, vendor spend, freelancer rates), partner / leadership (employee compensation aggregates, client gross margins, M\&A-sensitive data), board (full agency P\&L, partner economics, holding-co reporting). A finance manager should not be able to retrieve partner compensation; a creative director should not be able to retrieve a specific freelancer's rate; an account director should not be able to retrieve the client gross margin on the account they manage unless leadership has explicitly opened that tier.
- **Employee compensation walls.** Salary, bonus, equity, and partner-economics data requires the tightest tier. Many agencies choose to exclude this from the Brain entirely in the first wave and add only aggregated, anonymised compensation patterns in wave 2.
- **Client commercial sensitivity.** Client gross margin, scope-recovery history, and write-off patterns are sensitive both internally (account teams may behave differently if they see margin numbers) and externally (clients should not be able to FOIA-equivalent a Brain that holds their commercial position). Scope carefully.
- **Regulatory anchors.** GDPR Art 22 and Art 9 (employee data, personal financial data), SOC 2 if the agency holds it for client-pitch purposes, state and federal payroll-data privacy rules, plus any holding-co or board-driven internal control requirements (SOX-equivalent for listed holding-co subsidiaries). The CFO should sign off on how the Brain handles each.
- **Document data residency.** Confirm the vector DB and embedding model providers store data in the jurisdictions your employee and client base requires. UK and EU employees, in particular, drive residency requirements.
- **Set retention.** Match the agency's existing financial-record retention policy (typically 7+ years for accounting records, 3 - 7 years for HR records depending on jurisdiction, plus contract retention terms). Brain retention should not exceed the underlying-record retention.
- **Plan for client departure and employee exit.** When a client leaves or an employee departs, the Brain's content relating to them transitions according to the agency's retention and privacy rules. Plan the workflow before it is needed.

The CFO and Head of People should jointly sign the data scope document before any data goes in. This is non-optional for an agency Finance & Ops Brain.

---

**Best Practices for the First Pass**

- **Start with three sources, not nine.** Accounting + time-and-billing + project management get the Brain to 70% of the value. Adding contracts, expense, and transcripts expands coverage but adds 3x the prep work. Prove the value before expanding.
- **One owner, one timeline, CFO aligned.** A named finance ops or BizOps lead runs the data prep with a 5 - 9 week window, with CFO check-ins at week 2 and week 6. Multiple part-time owners produce a half-finished Brain.
- **Document data flows and access policies.** For each data source, write down where it originates, how it is transformed, where it lands in the Brain, on what cadence it refreshes, and which tiers can retrieve from it. This document is what makes lesson 6 (maintenance) possible and any internal audit or holding-co review question answerable.
- **Fix project coding before ingest, not after.** If accounting and project management use different project codes for the same job, the Brain will produce wrong client P\&Ls and lose trust on day one. Reconcile codes in the source systems first.
- **Test with real CFO and COO questions.** Once the first cut is loaded, ask the Brain 10 - 15 of your real strategic questions - the kind the CFO asks the FP\&A team in the corridor. The gaps it reveals are the second cut's priority list. Iterate.

---

**What This Means For You**

- **For the CFO / Finance Director**: this is the part of the Brain project that takes the most time and money. Budget accordingly, and budget extra vs other departments because of the access-tier work. Skipping or skimping here is the single biggest reason agency Finance & Ops Brain projects fail - either on quality, on trust, or on a confidentiality incident.
- **For the COO / Operations Director**: project-coding consistency and time-tracking discipline are the foundations the Brain depends on. The data-prep window is the right moment to enforce both across the agency.
- **For the Head of People / HR Director**: this is the lesson where employee data scoping lands. Sign off on what is in, what is excluded, what is aggregated only, and what tier each compensation chunk sits in before any HR data goes near the Brain.
- **For Finance Managers and Resource Managers**: your help is needed on metadata and tagging. The Brain only knows what each ledger entry or time entry means if the source systems carry the right project type, scope flag, and discipline tag. Build the habit into month-end close and resource-allocation reviews from now on.

---

**Apply It**

Pick the three highest-value data sources (almost always accounting + time-and-billing + project management) and scope a 6 - 8 week data preparation window with a named owner and CFO sign-off. Reconcile project codes across the three systems before the window starts. Write the data flow and access-tier policy document for those three sources before any data moves. Lesson 3 (Static Data) and lesson 4 (Dynamic Data) drill deeper into each.
