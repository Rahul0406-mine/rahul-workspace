**Overview**

An Account Management Brain is only as good as the data it has read. Before the Brain can answer "which accounts are showing early churn signals" or "what renewal patterns hold for clients in this category at this tenure," somebody has to find, collect, clean, and structure the data the Brain will retrieve from. This is the unglamorous foundation of the entire Phase 2 effort - and it is where 60 - 75% of the project cost lives. This lesson is the playbook for what data goes into the Brain, where it comes from, and how to prepare it.

---

**The Data Sources That Matter For Account Management**

An Account Management Brain typically pulls from these sources, in rough order of value:

- **CRM (Salesforce, HubSpot, Pipedrive).** Account records, contact roster, opportunity history, renewal dates, contract values, account-team staffing, activity logs. The spine of the Brain's understanding of who the client is, who the agency has been working with, and what the commercial relationship looks like.
- **Agency management system (Workamajig, Function Point, Synergist, Scoro, Mavenlink).** SOWs, change orders, project hours actual vs estimated, billable utilisation, retainer consumption, project profitability. Tells the Brain what is actually being delivered against what was sold.
- **Client meeting transcripts (Otter, Granola, Read, Fireflies, Zoom AI, Microsoft Teams summaries).** Status calls, QBRs, kickoffs, executive check-ins, escalation calls, renewal conversations. Captures the qualitative tone of the relationship - sentiment, concerns, signals - that the structured systems never record.
- **Email archive (Gmail / Outlook).** Client correspondence, escalation threads, scope conversations, renewal negotiations, payment-issue threads. High-value for churn-signal detection, subject to confidentiality scoping.
- **Slack / Teams archives.** Internal account channels, client-facing shared channels, Slack Connect channels with clients. Where the off-handed observations live.
- **Finance and billing data (NetSuite, QuickBooks, Xero, Harvest, Float).** Invoiced vs billed vs collected, payment timing, write-offs, margin per account. The commercial truth of each account.
- **Contract and document management (Ironclad, ContractWorks, DocuSign CLM, SharePoint).** MSAs, addenda, NDAs, DPAs, renewal terms, exclusivity clauses, IP carve-outs. The legal spine of every account.
- **Shared drives with QBR decks, status reports, and account plans (Google Drive, Dropbox, SharePoint).** The narrative of what the agency has presented to each client over time.
- **NPS / CSAT survey tooling (Delighted, AskNicely, Qualtrics).** Satisfaction signals, qualitative comments, trend over time.

Not every source goes in on day one. Start with CRM plus agency management plus a curated transcript slice (status calls and QBRs for the top 15 accounts), then add the others in waves as the Brain proves out.

---

**Static vs Dynamic Data**

The Brain's data splits into two categories, and the prep work differs:

- **Static data.** Doesn't change daily. Agency info, account-team profiles and account-handling specialisations, per-client account plans, the agency's account management playbook (how QBRs are run, how renewals are sequenced, how escalations are routed), account management KPIs. Covered in detail in the next lesson.
- **Dynamic data.** Changes continuously. Live CRM activity, new SOWs and change orders, fresh meeting transcripts, ongoing email threads, Slack chatter, billing events, NPS/CSAT pulses. Covered in the lesson after.

Static gets prepared once with periodic refresh (quarterly, plus event triggers like a CMO change or an exec-sponsor transition). Dynamic needs ongoing capture pipelines and refresh cadences (lesson 6 covers maintenance).

---

**The Four Steps of Data Preparation**

For each source, the prep process is the same four steps:

- **Collect.** Get the data out of its source system - export, API pull, or connector. CRM and agency management systems have export tooling; transcripts come from the transcription vendor; finance comes through a finance-system connector; Slack via Slack Connect or export; contracts via the CLM API. The Phase 1 Co-Pilot's permissions and connector work gives the agency a head start.
- **Normalise.** Standardise dates (ISO format), account IDs (matching the CRM spine), account-team role labels (AD, GAD, AM, AE, account coordinator, executive sponsor), contract types (retainer, project, hybrid, performance), and lifecycle stage (kickoff, in-flight, mid-cycle, renewal window, churn risk, lost). Mismatches here are where the Brain's quality degrades fastest, especially across CRM merges or finance-system migrations.
- **De-duplicate and cleanse.** Remove the same SOW appearing in three folders (AD, finance, legal). Resolve the client contact who exists three times in CRM with subtle spelling differences. Strip irrelevant noise (autosaves, calendar holds, system-generated CRM activity, Slackbot threads, internal birthday celebrations).
- **Tag and structure.** Apply metadata so the Brain can retrieve intelligently: tag records by account, year, AD/GAD owner, contract type (retainer / project / hybrid), tenure bucket (<1yr / 1-3yr / 3-5yr / 5yr+), category (DTC, B2B SaaS, financial services, healthcare, public sector), revenue band, lifecycle stage, and outcome (retained / grew / shrank / churned). For Account Management, also tag by relationship type - working-team relationship, exec-sponsor relationship, procurement relationship - because these have different signals and need to be retrievable separately.

This sounds simple. It is not. A 20 - 50 person account dept with 5 - 10 years of operating history has tens of thousands of records across systems and zero consistency in how they were named, foldered, or tagged. Expect 4 - 8 weeks of account-ops time to get the first cut of data ready.

---

**Privacy and Compliance Considerations**

Account Management data carries client-confidential commercial terms, margin data, renewal strategy, and exec-sponsor intelligence. Before any data goes into the Brain:

- **Scope what is in.** Decide explicitly which clients and fields are included. Many agencies exclude lost pitches (NDA exposure), commercial terms under strict confidentiality, and anything under a client-specific AI carve-out.
- **Read the MSAs.** Most agency master service agreements have a clause governing AI ingestion of client work product or commercial data. Some forbid it; some require opt-in; some are silent. Audit the top 20 clients' contracts before the Brain build. A "we've always done it this way" Brain is the kind of thing that ends an account.
- **Apply role-based access.** If a junior AM's Co-Pilot queries the Brain, they should only see what they would see in the underlying systems. AD-and-above data (commercial margin, exec-sponsor notes, renewal strategy) needs explicit scoping. Especially important for accounts under exclusivity with category competitors elsewhere on the book.
- **Document data residency.** For multinational client bases, confirm the vector DB and embedding providers store data in regions compatible with the agency's commitments. GDPR residency may be a contract requirement for European work.
- **Commercial data segregation.** Margin, write-off, and account-profitability data is among the most sensitive. Decide whether it enters the Brain at all, and if so, scope retrieval to leadership only. Many agencies exclude it in year one.
- **Set retention.** Match (or be more conservative than) the agency's existing account-archival policy. Most clients expect 3 - 7 year retention.
- **Plan for client right-to-delete.** Some clients ask for their data to be purged at account end. Build the workflow for surgical per-client deletion before you need it.

---

**Best Practices for the First Pass**

- **Start with three sources, not eight.** CRM plus agency management plus the top-15-account meeting transcripts gets the Brain to 60 - 70% of the value. Adding email, Slack, finance, contracts, and surveys expands coverage but multiplies the prep work. Prove value before expanding.
- **One owner, one timeline.** A named account-ops lead runs the data prep in a 4 - 8 week window. Multiple part-time owners produce a half-finished Brain.
- **Document data flows.** For each source, write down where it originates, how it is transformed, where it lands, and on what cadence it refreshes. This document is what makes lesson 6 (maintenance) possible.
- **Pilot on one client portfolio first.** Pick a portfolio (one GAD's accounts, say) whose contracts are AI-permissive and whose CRM hygiene is reasonably clean. Prove the Brain on that slice before scaling to the whole book.
- **Test with real questions.** Once the first cut is loaded, ask the Brain 10 - 15 real strategic questions - the kind ADs and the Head of Client Service actually wrestle with. The gaps it reveals are the second cut's priority list.

---

**What This Means For You**

- **For the Managing Director / Head of Client Service**: this is where the Brain project takes the most time and money. Skipping or skimping here is the single biggest reason Brain projects fail. The MSA-audit step is non-negotiable - it is also the step most likely to surface client-specific carve-outs you did not know existed.
- **For the Head of Account Management / Account Operations**: this is your project. Get a named owner for the data prep window, scope the first-three-sources approach, run client / legal review before any data goes in. Commercial-data access scoping and competitive-account isolation are the highest-risk areas.
- **For Account Directors and Group Account Directors**: your help is needed on metadata and tagging. The Brain only knows what each record means if the team labels it correctly (account, tenure bucket, contract type, lifecycle stage, AD/GAD owner). Block 4 - 6 hours over the prep window.
- **For Account Managers and Account Coordinators**: not much changes yet. The Brain becomes available to your Co-Pilot queries once it is built, but only records you would already have access to are visible.

---

**Apply It**

Pick the three highest-value data sources (almost always CRM, agency management, and the top-15-account meeting transcripts) and scope a 6-week data preparation window with a named owner. Audit the top 20 client MSAs for AI clauses before the window starts. Write the data flow document for those three sources. Lesson 3 (Static Data) and lesson 4 (Dynamic Data) drill deeper into each.
