**Overview**

An agency-wide Brain rollout is only as good as the data each dept's Brain has read. Before the Creative Brain can answer "which campaigns of ours have landed this kind of brief the way the client wanted," before the New Business Brain can surface "which pitches with these signals we have actually won," before the Account Brain can model "which client relationships were heading for non-renewal at this point in year two" - somebody has to find, collect, clean, and structure the data those Brains retrieve from. This is the unglamorous foundation of Phase 2, and where 60 - 75% of the cost lives. This lesson is the agency-level playbook for what data goes into each Brain and how the Managing Director, COO, or AI Champion sequences the prep work across Creative, Strategy, Account, New Business, Production, Studio Ops, Media, and Finance.

---

**The Data Sources That Matter, By Dept**

Each dept's Brain pulls from a different source set, but the pattern is consistent. The high-value-density sources for an independent or mid-size creative agency:

- **Creative.** Frame.io / Wipster (review cycles), Bynder / Brandfolder / Air (DAM), Figma / Adobe CC libraries, brand-voice corpora per client, awards write-ups, casebook entries. Concept-pattern queries.
- **Strategy.** Insight decks, planning frameworks (Brand Key, Get/To/By), audience research, social-listening exports (Brandwatch / Sprinklr), brand-tracking. Insight-pattern queries.
- **Account.** SOWs, contact reports, weekly status decks, change-order logs, client review transcripts, NPS, relationship-health notes in HubSpot / Salesforce. Renewal-risk and scope-creep queries.
- **New Business.** Pitch decks, RFP responses, win/loss interviews, prospect intel folders, credentials decks, case studies. Pitch-pattern queries.
- **Production.** Asana / Monday / Wrike, call sheets, vendor / freelancer rosters, talent agreements, post-house schedules, completion reports. Delivery-risk queries.
- **Studio Ops.** Float / Resource Guru / Runn (bookings), Harvest / Toggl / Replicon (time), freelancer onboarding, utilisation reports. Capacity queries.
- **Media.** Media plans, platform exports (Meta, Google, LinkedIn, TikTok, DV360), measurement frameworks, attribution dashboards, MMM / MTA. Performance queries.
- **Finance.** Xero / QuickBooks / NetSuite (GL), AP / AR ageing, project profitability, retainer reconciliations, forecast models. Profitability queries.

Not every Brain ships on day one. The dept sequencing question is the first decision the AI Champion has to make.

---

**Sequencing Brains Across The Agency**

A 120 - 250 person agency cannot stand up eight Brains simultaneously. The data-prep team is the bottleneck, and parallelism produces eight half-finished Brains rather than four working ones. The pattern that works:

- **Wave 1 (months 0 - 4).** Two Brains. Usually Creative and New Business (highest competitive leverage, most measurable ROI), or Creative and Account (if retention is the pressing problem). Each has a named dept lead, a data-prep owner, and a 10 - 14 week build window.
- **Wave 2 (months 4 - 8).** Two more Brains once wave 1 is producing answers the dept trusts. Common picks: Strategy and Production, or Account and Media.
- **Wave 3 (months 8 - 12).** Studio Ops, Finance, and the cross-dept connective Brain.
- **Cross-dept queries.** From wave 2 onwards, the AI Champion starts wiring cross-Brain queries - "show me retainer accounts where Creative shipped a major campaign in the last 60 days and Account flagged 2+ scope-creep notes." This is where Phase 2 investment compounds.

The sequencing is an MD / COO / AI Champion call. Every dept wants to be first; the agency-level lead holds the line.

---

**Static vs Dynamic Data, At Agency Level**

Inside every dept, the Brain's data splits the same way and the agency-level governance can be set once:

- **Static data.** Doesn't change daily. Agency credentials, dept charters, brand-voice guides per client, creative principles, retainer terms, rate cards, capabilities decks, IP policies. Quarterly refresh. Lesson 2.
- **Dynamic data.** Changes continuously. Frame.io reviews, Asana / Monday job movement, timesheets, pitch transcripts, social listening, media-platform exports, AP / AR. Hourly to daily refresh. Lesson 3.

The COO sets cross-dept retention policy, residency, embedding model, vector DB, and access-control pattern once.

---

**The Four Steps Of Data Preparation**

For each source in each dept the prep process is the same:

- **Collect.** Get the data out. Most modern agency tools have APIs (Asana, Monday, Wrike, HubSpot, Frame.io, Bynder, Float, Harvest, Xero, the major ad platforms, Otter / Granola / Fireflies for transcripts). The Phase 1 Co-Pilot's connector groundwork carries forward.
- **Normalise.** Standard formats. Client ID as canonical relationship key, Asana / Monday job ID for delivery, project codes for Finance, ISO dates, emails lowercased and deduped. Pick a canonical schema per data type and conform on ingest. Per-client folders use a single naming convention so the Creative Brain does not see "Acme - Master Brand," "Acme Inc," and "Acme*Brand*2025" as three different clients.
- **De-duplicate and cleanse.** Resolve "Unilever - Dove" / "Dove (UL)" / "Dove Masterbrand." Strip noise - calendar holds, system emails, the studio-banter Slack channel, automated CC notifications from review tools. Mask PII you do not need (talent contact details outside live productions) before ingest. Strip embargoed pitch material from any client-NDA folder.
- **Tag and structure.** Apply metadata so each Brain can retrieve intelligently. Creative: by client, campaign, brand, media type, awards tier. Account: by client, retainer / project, AD owner, tier. New Business: by prospect, category, pitch outcome, intel sensitivity. Production: by job, vendor, location, shoot week.

A 7 - 15 year old agency with hundreds of past campaigns and inconsistent file-naming hygiene has more clean-up than first estimates suggest. Expect 6 - 10 weeks of dedicated prep per Brain.

---

**Privacy, Confidentiality, And Cross-Dept Governance**

The MD / COO / AI Champion sets one governance frame and every dept inherits it. Agencies carry confidentiality risks tech companies do not, so this frame is heavier. The non-negotiables:

- **Scope what is in.** Decide which sources and folders each Brain can ingest. Most agencies exclude active pitch folders (NDA), embargoed campaign material, talent personal contact details, legal-hold matter, holdco-confidential commercial terms, and any client folder where the MSA bars third-party data processing.
- **Respect client NDAs and data-use clauses.** Read the MSA before ingest. Many large clients restrict use of their material to the engagement; training the agency's general Brain on it may breach the contract. The right pattern is per-client Brain partitions where retrieval cannot cross client boundaries, plus an agency-general Brain trained only on agency-owned material (credentials, cleared case studies, capability docs, post-mortems with client identifiers redacted).
- **Apply role-based access at retrieval.** A junior creative should not retrieve another team's live pitch material. A producer should not retrieve confidential talent fees outside their job. An AD should not retrieve another client's commercial terms. Identity flows through Google Workspace, Microsoft 365, or Okta; the retriever applies the filter (lesson 4).
- **Honour recording and consent.** Two-party-consent jurisdictions require explicit notice. GDPR Article 22 sets the bar for automated decision-making (relevant for talent / freelancer screening). Only ingest content with documented lawful basis.
- **Set residency and retention.** US clients: vector DB and embedding-model providers store in US data centres. EU clients: EU residency, EU AI Act risk tier documented, DPAs in place. APAC clients (AU / UK independents): local Privacy Act / GDPR overlays. Retention matches or beats the MSA, agency policy, and source-system policy - whichever is shortest.
- **Plan for right-to-delete.** GDPR Article 17, CCPA / CPRA, and most modern privacy regimes require deletion on request. The workflow propagates from source system to vector store. Build it before launch.
- **Brand-IP and confidentiality evidence.** Every retrieval is logged. The access filter is tested quarterly. Holdco internal audit will ask for the same evidence package SOC 2 produces in tech.

---

**Best Practices For The First Pass**

- **Two Brains in wave 1, not eight.** Pick the two depts with cleanest data and most measurable Phase 2 question. Wave 2 starts in month 4 - 5 once wave 1's pipelines run reliably.
- **One owner per Brain, one timeline per Brain.** A named dept ops lead runs each prep window. Multiple part-time owners produce half-finished Brains.
- **One platform team for the shared substrate.** Vector DB, embedding pipeline, retrieval layer, access-control filter, audit logs are shared infrastructure. A platform engineer, fractional CTO, or vendor owns this once.
- **Document data flows per source.** Where it originates, how it is transformed, where it lands, on what cadence. The document makes lesson 5 and the client-confidentiality audit possible.
- **Test with real questions.** Run 10 - 15 real strategic or creative questions through each Brain's first cut. The gaps are the second cut's priority list.

---

**What This Means For You**

- **For the MD / Founding Partner**: data prep is the biggest line in the Phase 2 budget. Eight Brains at $30K - $100K each is real money. Sequencing two at a time on a shared substrate keeps total Year 1 cost in the $250K - $600K range rather than $1M+.
- **For the COO**: this is the shared-infrastructure project most agency leaders underestimate. Vector DB, embedding pipeline, access filter, retention engine, audit-log layer built once. Resist letting each dept procure its own RAG stack.
- **For the AI Champion**: sequencing is your call. Wave 1 picks shape the next 12 months. Pick the two depts with cleanest data and clearest pattern questions, not the two that lobbied loudest. Creative wants to be first; sometimes New Business has cleaner data.
- **For dept leadership (ECD, Strategy Lead, AD, Head of New Business, Executive Producer, Studio Ops Lead, Media Director, Financial Controller)**: your dept's ops lead is the linchpin. Block their calendar for the 8 - 12 week prep window when your dept is in the wave.
- **For Individual Contributors**: your data hygiene is what the Brain inherits. The senior writer who tags brand-voice work properly, the producer who closes out jobs cleanly in Asana, the account exec who files contact reports consistently - all upstream of how useful the Brain becomes.

---

**Apply It**

Pick wave 1 today - two depts, named ops leads, a shared platform owner. Scope an 8 - 12 week prep window. Write the data-flow document for those depts' sources before the window starts. Set the cross-dept governance frame (client-NDA respect, per-client partitions, residency, retention, access control, audit) at agency level so every wave inherits it. Lessons 2 and 3 drill into each.
