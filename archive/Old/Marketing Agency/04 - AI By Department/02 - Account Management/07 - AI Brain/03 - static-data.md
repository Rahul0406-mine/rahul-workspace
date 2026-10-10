**Overview**

Static data is the foundation layer of the Account Management Brain - the slow-changing context that grounds every answer the Brain produces. Where dynamic data (lesson 4) tells the Brain what's happening across active accounts, static data tells it who the agency is, what each client's account profile actually is, how the dept measures account health, and what good looks like. Without this layer the Brain produces fluent but generic account-management answers; with it, every output is filtered through the agency's specific positioning, each client's account profile, the dept's playbook, and the team's actual specialisations.

---

**What Static Data Covers For Account Management**

The static data corpus has four categories:

- **Agency information.** Office locations, leadership and client-service bios, agency positioning (full-service vs creative-led vs digital-first vs content studio), capabilities by discipline, client roster and category mix, awards history, agency POV documents on partnership and retention. The identity layer - the Brain uses it to answer "what is the agency's narrative when an FMCG client asks about our portfolio in their category?" and "do we have the in-house bench to absorb this client's expanded scope?"
- **Account team profiles and specialisations.** Each account-management role (Managing Director, Group AD, Account Director, Account Manager, Account Executive, project manager, executive sponsor), category strengths (DTC, B2B SaaS, financial services, healthcare, automotive, public sector, luxury), client-type fit (founder-led, holding-co, in-house-built marketing, procurement-heavy), notable accounts run, retention track record. Makes the Brain useful for "who is the cleanest AD to lead this account?" and "who do we put on this pitch given the client's procurement style?"
- **Account management playbook.** The agency's standard processes - how kickoffs are run, how status reports are structured, how QBRs are sequenced and what they cover, how change orders are written and approved, how escalation routing works, how renewal motions are timed, how exec-sponsor coverage is staffed, how at-risk accounts are flagged and recovered. Keeps the Brain's recommendations consistent with how the agency actually operates - and surfaces the playbook gaps when it does not match what the Brain finds in transcripts.
- **Account management KPIs.** What the dept measures and the targets. Examples: net revenue retention (NRR), gross retention, account churn rate, average renewal uplift, revenue per AD, account-profitability by tier, scope-creep ratio (delivered hours vs sold hours), QBR cadence adherence, NPS by account, CSAT by account, time-to-renewal-close, change-order frequency, payment-days-outstanding by account. The Brain uses these to interpret data through the lens of what good looks like for this team.

A fifth dimension specific to Account Management: **per-client account profiles.** For each active client, a curated bundle of contact roster (role, decision power, sentiment, last interaction), exec sponsor mapping, contract summary (term, value, scope, renewal date, key clauses), historical context (kickoff date, biggest wins, biggest pain points, past escalation notes), commercial pattern (retainer / project / hybrid, payment timing, scope volatility), and stakeholder preferences (meeting cadence, reporting style, communication channel). This is the most valuable per-effort static content in the Brain.

---

**Why Static Data Goes First**

Static data is the most concentrated value-per-effort in the entire Brain corpus. Three reasons:

- **It is small in volume.** The agency info, account-team profiles, playbook, KPIs, and the curated per-client profiles for the top 30 - 50 accounts fit in 300 - 800 documents. By contrast, dynamic data (CRM activity, transcripts, status reports, finance events) runs into hundreds of thousands of records.
- **It changes slowly.** Quarterly refresh is sufficient for most of it. Per-client profiles update on contact-roster changes (CMO transitions, procurement re-orgs, exec-sponsor moves), with renewal-window deep refreshes once a year per account.
- **It grounds everything else.** When the Brain retrieves dynamic data to answer a question, the static data is what tells it which interpretation lens to apply. Without static data the Brain produces answers that are factually correct but contextually wrong - "this client looks like a churn risk" without knowing whether the agency has a strategic exec-sponsor relationship that has weathered three CMO transitions, or what the client's CFO has historically said about scope expansion.

For these reasons, every Brain project should make static data the first ingestion target.

---

**How To Capture and Structure It**

For each category, the goal is to produce a clean, structured corpus the Brain can read:

- **Agency information.** One document per office, per leadership profile, per discipline capability, per agency POV doc. Standard structure: name, role, tenure, specialisation, notable accounts, biographical context.
- **Account team profiles.** One per role-holder: title, tenure, category strengths, client-type fit, notable accounts, retention track record, NPS and CSAT pattern. Update annually. Sensitive (effectively a performance inventory) and access-scoped to senior leadership and account-ops.
- **Account management playbook.** Standard process docs - kickoff template, status-report template, QBR deck framework, change-order template, escalation procedure, renewal motion playbook, exec-sponsor coverage protocol, at-risk-account recovery procedure, post-mortem template. The Brain project is the moment to consolidate scattered process knowledge.
- **KPIs.** A document per metric with target, current state, definition, data source, refresh frequency. Often the missing piece - metrics exist in finance dashboards but are not interpreted through an account-management lens.
- **Per-client account profiles.** A folder per active client: contact roster with sentiment and decision power, exec-sponsor mapping, contract summary, historical context, commercial pattern, stakeholder preferences. The highest-value-per-effort slice of the entire Brain.

For all categories, the format matters less than the consistency. Markdown is the easiest format for LLM ingestion. PDFs are fine for contracts and QBR decks. The thing to avoid is content trapped inside finished QBR decks without metadata - the Brain can read decks but cannot interpret why a renewal was tough or what the procurement objection actually was unless the reasoning is captured somewhere else (transcripts, the playbook's escalation doc, post-mortems).

---

**Best Practices**

- **Owner per category.** Agency info from the Managing Director or Head of Client Service. Account-team profiles from an account-ops lead with manager review. Playbook from the Head of Account Management or a senior GAD. KPIs from account-ops or finance partnership. Per-client account profiles from the lead AD on each account.
- **Quarterly refresh cadence.** Calendar a 30-minute review every quarter where each owner refreshes their slice. The Brain only stays useful if the static data stays current. Per-client account profiles also get an event-triggered refresh on contact-roster changes (new CMO, new procurement lead, new exec sponsor) and on contract amendments.
- **Mark sensitive content.** Some static data (account profitability, commercial terms, AD performance patterns, account-team compensation, renewal strategy) should be access-scoped to senior leadership. Tag accordingly so the Brain's retrieval respects the same permissions a human would.
- **Capture the implicit.** A lot of what makes the agency's account work win lives in senior ADs' and GADs' heads - "this client's CMO always pushes back hardest on the renewal in week 6, not week 1," "this procurement lead never approves above 3% uplift without an exec-sponsor call," "this client's CFO uses the same three objections every time, prepare for them." The static data project is the right time to extract it through structured interviews and write it down. The Brain captures the tribal knowledge that would otherwise walk out the door with the next senior departure - a real risk in an industry with 20 - 30% annual account-management attrition.

---

**What This Means For You**

- **For the Managing Director / Head of Client Service**: this is where your retention moat lives. Every agency has the same generic playbook templates; few have a documented per-client commercial-pattern memory, written KPIs interpreted through an account lens, explicit AD-fit profiles, and per-client stakeholder-preference notes that survive senior departures. Static data is the part of the Brain competitors can't easily replicate.
- **For Account Directors and Group Account Directors**: your years of client-pattern recognition need to land in this corpus, especially the per-client account profiles. The Brain becomes a force multiplier only if your tribal knowledge is captured here. Block 6 - 10 hours over 6 weeks for interviews on your top 5 - 8 accounts.
- **For the Head of Account Management / Account Operations**: this is mostly a content-management project, not a tech project. The Brain reads what you give it; the work is collecting, structuring, organising. Get the folder hierarchy and the per-client profile template right and the rest is easier.
- **For Newer Account Managers and Account Coordinators**: when the Brain is live, the per-client account profiles and the playbook are where onboarding accelerates. The 4 - 8 weeks of ramping by reading old QBR decks and shadowing senior ADs collapses into a queryable knowledge base.

---

**Apply It**

Pick the category owners today - agency info, account-team profiles, playbook, KPIs, and one owner per top-30 account. Block calendar time over the next 6 weeks for the structured interviews and content collection. Prioritise the per-client account profiles for the agency's top 8 - 12 revenue accounts first - those are the ones where a churn signal missed costs the most. By the end of week 6, the agency should have a static-data corpus the Brain can ingest. Lesson 4 (Dynamic Data) covers the larger but lower-value-per-record dynamic corpus.
