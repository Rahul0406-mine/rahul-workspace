**Overview**

Static data is the foundation layer of the Finance & Operations Brain - the slow-changing context that grounds every answer the Brain produces. Where dynamic data (lesson 4) tells the Brain what is happening in the agency's finances and operations this week, static data tells it who the agency is, what commercial terms it operates under, how it measures performance, and what good looks like. Without this layer the Brain produces fluent but generic answers; with it, every output is filtered through your agency's specific chart of accounts, rate cards, project-type definitions, KPI targets, and revenue recognition rules.

---

**What Static Data Covers For Finance & Operations**

The static data corpus has four categories:

- **Agency information.** Office locations and entities, parent / holding-co structure, leadership and partner roster, agency positioning (independent, holding-co subsidiary, network, specialist), service lines (creative, strategy, media, production, performance, content, data), client roster summary, agency M\&A history (acquired studios, joined networks), regulatory and licensing footprint (where the agency carries client funds, agency-of-record status, tax registrations). This is the identity layer - the Brain uses it to answer "is this commercial pattern consistent with our agency's structure?"
- **Finance and operations team profiles and specialisations.** Each finance manager's, resource manager's, billing lead's, and ops manager's portfolio focus, client coverage, technical specialisations (production accounting, retainer modelling, performance-fee structures, multi-country billing, holding-co reporting, talent payments, international payroll, AR collections), and operational areas of strength. This is what makes the Brain useful for "which finance manager has the cleanest history on production-heavy clients with talent costs?"
- **Operating playbook and commercial rules.** The agency's standard operating model - chart of accounts, project-coding rules, billable-rate cards by discipline and seniority, freelancer-rate bands by discipline, blended-rate calculation, utilisation target by role, scope-creep recovery protocol, change-order workflow, revenue recognition policy by project type (fixed fee on percentage-of-completion, retainer ratable, T\&M on delivery, performance fee on outcome), capitalisation policy, vendor-onboarding requirements, freelancer-engagement workflow, AR escalation ladder, write-off authority thresholds, month-end close calendar, year-end audit prep checklist. The operating playbook is what makes the Brain's recommendations consistent with how your agency actually books and bills work rather than generic agency-finance guidance.
- **Finance & Operations KPIs.** What the function measures and the targets. Examples: net revenue margin, gross margin by client and project type, contribution margin after directly attributed cost, utilisation by role and discipline (with separate targets for senior vs junior), billability rate, effective hourly rate (EHR) realised vs rate card, time-tracked vs payroll-hours, scope-creep absorbed vs recovered, write-off rate, DSO (days sales outstanding), DPO, freelancer spend as percent of net revenue, overhead absorption rate, EBITDA margin, revenue per head, revenue concentration by top client. The Brain uses these to interpret operational data through the lens of what good looks like for this agency.

A fifth dimension worth noting: **client commercial terms.** Each retained client's MSA terms (payment terms, scope boundaries, change-order mechanism, rate card or fixed retainer structure, IP and clearance terms, audit rights), retainer scope definition, special terms (volume rebates, MSA caps, performance triggers), and historical commercial-renegotiation outcomes. This sits at the intersection of agency info and operating playbook and is the single highest-value slice of static data once it is in.

---

**Why Static Data Goes First**

Static data is the most concentrated value-per-effort in the entire Brain corpus. Three reasons:

- **It is small in volume.** The agency info, finance and ops team profiles, operating playbook, and KPIs fit in 200 - 500 documents. By contrast, dynamic data (time entries, invoices, ledger lines, transcripts) runs into hundreds of thousands of records.
- **It changes slowly.** Quarterly refresh is sufficient for most of it. Annual refresh works for the deepest agency-strategy layer, with off-cycle refresh required after rate card changes, chart-of-accounts updates, or a new client signing (which the client-terms slice has to reflect immediately).
- **It grounds everything else.** When the Brain retrieves dynamic financial data to answer a question, the static data is what tells it which interpretation lens to apply. Without static data the Brain produces answers that are numerically correct but commercially off - "this project went over budget by 30%" without knowing whether the client SOW carried a change-order clause that would have recovered the overage.

For these reasons, every Finance & Operations Brain project should make static data the first ingestion target.

---

**How To Capture and Structure It**

For each category, the goal is to produce a clean, structured corpus the Brain can read:

- **Agency information.** One markdown or document per office, per leadership profile, per entity, per service line, per major holding-co reporting requirement. Standard structure: name, role, tenure, focus area, biographical context, reporting line. Save in a single document-management folder the Brain can scan, with the static-data folder access-scoped per tier (agency info is generally readable; partner and holding-co economics are finance-and-leadership only).
- **Finance and operations team profiles.** One document per finance manager, resource manager, billing lead, ops manager with the same structure: client coverage, technical specialisations, areas of strength, recent training focus. Update annually or when the team member's portfolio changes.
- **Operating playbook.** Standard documents - chart of accounts (with one-paragraph descriptions of each account's intended use), project-coding rules and decision tree, rate cards by discipline and seniority (current and prior 24 months), freelancer-rate bands, revenue recognition policy by project type with worked examples, capitalisation policy, scope-creep recovery protocol with example language for change orders, AR escalation ladder, write-off authority thresholds, month-end close calendar, year-end audit prep checklist. Many agencies have these in scattered places (finance-team SharePoint, partner-meeting decks, the CFO's drive); the Brain project is the right moment to consolidate them into a single operating-playbook folder.
- **KPIs.** A KPI document per metric with target, current state, definition (how it is calculated), data source (accounting, time-and-billing, project management), and refresh frequency. This is often the missing piece in agencies - the metrics exist informally in finance-meeting decks but are not written down in a Brain-readable form. Writing them down is the prep work, and it doubles as the documentation the agency needs for any due-diligence or holding-co review.
- **Client commercial terms.** One document per retained client with MSA summary (payment terms, scope boundaries, change-order mechanism, rate card or retainer structure, IP terms, audit rights), current SOW summary, special commercial terms, renegotiation history. Update on any contract amendment or SOW change.

For all five categories, the format matters less than the consistency. Markdown is the easiest format for LLM ingestion. PDFs are fine for executed MSAs already in that form. The thing to avoid is data trapped inside complex spreadsheets without metadata - the Brain can read sheets but cannot interpret rate-card columns labelled "Tier 1" without context, or capitalisation entries whose meaning lives in a workbook comment.

---

**Best Practices**

- **Owner per category.** Agency info from the Managing Partner / COO office. Finance and ops team profiles from the CFO and Head of People jointly. Operating playbook from the Financial Controller or Head of Finance Operations. KPIs from the FP\&A lead or finance ops manager. Client commercial terms from the Commercial / Client Finance lead with Legal review.
- **Quarterly refresh cadence, off-cycle on commercial change.** Calendar a 30-minute review every quarter where each owner refreshes their slice. When rate cards change, when the chart of accounts is updated, when a major MSA is signed or renegotiated, or when revenue recognition policy is adjusted, trigger an off-cycle refresh immediately - the Brain cannot stay useful while pointing to last year's rate card or a superseded MSA.
- **Mark sensitive content.** Some static data (partner compensation structure, equity arrangements, agency M\&A discussions, individual client gross margins, holding-co reporting) should be access-scoped to leadership only. Tag accordingly so the Brain's retrieval respects the same permissions a human would. Client gross margins in particular need careful scoping - they support agency-wide pattern recognition but are commercially sensitive and should be limited to finance and leadership tiers.
- **Capture the implicit.** A lot of what makes the agency's commercial model work lives in the CFO and senior finance team's heads - judgement on when to push for change-order recovery vs absorb, the patterns that signal a client is about to renegotiate, the freelancer-rate ceiling for specific disciplines that the agency has learned through experience. The static data project is the right time to extract it through structured interviews and write it down. The Brain captures the commercial judgement that would otherwise leave when the CFO retires or moves on.

---

**What This Means For You**

- **For the CFO / Finance Director**: this is where your commercial moat lives. Every agency has accounting; few have a documented operating playbook, written KPIs, and explicit client commercial-terms summaries in a Brain-readable form. Investing in static data is investing in the part of the Brain that competitors and even larger holding-co siblings cannot easily replicate.
- **For the Financial Controller / Head of Finance Operations**: your operating playbook needs to land in this corpus. Block out 10 - 15 hours over the next 4 - 6 weeks for the structured operating-playbook documentation work. The exercise also pays back in year-end audit prep and any holding-co reporting.
- **For the COO / Head of People**: utilisation targets, billability rates, and the rate cards that depend on people-cost loading sit at the intersection of finance and ops. Make sure both functions sign off on the rate-card and utilisation slice.
- **For the Managing Partner / Agency Leader**: client commercial terms are the static slice that drives the highest-value Brain queries (client profitability, scope-creep recovery, contract renegotiation patterns). Block leadership time to make sure the client commercial-terms slice is complete and current for the top 20 - 30% of revenue.
- **For Finance Managers and Resource Managers**: when the Brain is live, the static data corpus is where your day-to-day questions resolve fastest. The month-end close, the resourcing review, the freelancer-rate check - all become faster because the rate card, the policy, and the client terms are right there.

---

**Apply It**

Pick the five category owners today. Block calendar time over the next 4 - 6 weeks for the structured interviews and operating-playbook documentation work. By the end of week 6, the agency should have a static-data corpus the Brain can ingest. Lesson 4 (Dynamic Data) covers the larger but lower-value-per-record dynamic financial and operational corpus.
