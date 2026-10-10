**Overview**

A People & Talent Brain is only as good as the data it has read. Before the Brain can answer "which source channel produces designers who stay past 24 months" or "which freelancers have we re-booked four or more times this year," somebody has to find, collect, clean, and structure the data the Brain will retrieve from. This is the unglamorous foundation of the entire Phase 2 effort - and it is where 60 - 75% of the project cost lives. For People & Talent specifically, the prep work also has to clear a higher legal bar than any other dept because the corpus is employee personal data. This lesson is the playbook for what data goes into the Brain, where it comes from, and how to prepare it.

---

**The Data Sources That Matter For People & Talent**

A People & Talent Brain typically pulls from these sources, in rough order of value:

- **ATS (Greenhouse, Lever, Ashby, Workable, SmartRecruiters).** Job specs, candidate pipelines, interview feedback, offers extended and accepted / declined, source channel, stage-by-stage funnel data, EEO and self-ID where collected. The spine of the Brain's understanding of who came in, why, and what happened.
- **HRIS (BambooHR, HiBob, Rippling, Workday, Personio, Justworks).** Current headcount, role family, level, comp band, tenure, manager, location, employment type (FTE, contractor, freelancer), promotion history, transfer history. The current-state source of truth on every employee.
- **Performance management (Lattice, 15Five, Culture Amp, Leapsome, Betterworks).** Performance reviews, goal-setting docs, calibration notes, promotion packets, PIP records. Captures the qualitative signal on how each person is performing and the manager's reasoning.
- **Engagement and survey data (Culture Amp, Officevibe, Peakon, Lattice Engagement).** Engagement surveys, eNPS, pulse surveys, manager effectiveness scores. Aggregated and individual-flagged signals where the agency runs them.
- **Exit interviews and offboarding docs.** Departure reason, regrettable / non-regrettable classification, themes, manager flagged, comp / culture / progression flags. The single highest-value-per-record source for retention pattern recognition.
- **Freelancer roster (typically spreadsheets, Notion, Airtable, Workamajig, Productive, or a custom ops tool).** Freelancer profiles, day rates, specialisations, past projects, CD requesters, NDA and contractor agreement status, repeat-booking count, recent availability. Critical for an agency where 20 - 40% of creative output runs through freelancers.
- **L\&D platforms (LinkedIn Learning, Workramp, Sana, Docebo, internal LMS).** Course completion, certification, skill progression, onboarding progress. Underused but valuable for skills-based queries.
- **Comp benchmarking exports (Pave, Figures, Ravio, Mercer, agency-specific surveys like 4As / IPA).** Market comp by role and geo, used in offer setting and retention discussions. Refreshes quarterly or semi-annually.
- **HR Slack channels, email, and shared drives.** Where the off-handed observations, manager debriefs, and policy questions live. Most sensitive source - typically restricted to HR-only ingestion.

Not every source goes in on day one. Start with ATS plus HRIS plus performance management plus the freelancer roster, then add the others in waves as the Brain proves out and legal review clears each step.

---

**Static vs Dynamic Data**

The Brain's data splits into two categories, and the prep work differs:

- **Static data.** Doesn't change daily. Agency info, dept structure, role-family ladders, comp bands and philosophy, HR policy library, the People & Talent playbook (how hiring runs, how reviews run, how offboarding runs), KPIs and targets. Covered in detail in the next lesson.
- **Dynamic data.** Changes continuously. Open requisitions, candidates moving through pipelines, new hires, new performance reviews, exit interviews, engagement survey waves, freelancer bookings, comp adjustments. Covered in the lesson after.

Static gets prepared once with periodic refresh (quarterly, plus event triggers like comp-band rebench or policy updates). Dynamic needs ongoing capture pipelines and refresh cadences (lesson 6 covers maintenance).

---

**The Four Steps of Data Preparation**

For each source, the prep process is the same four steps:

- **Collect.** Get the data out of its source system - export, API pull, or connector. ATS, HRIS, and performance tools all have APIs; engagement surveys typically export to CSV; the freelancer roster is wherever it lives (often a spreadsheet). The Phase 1 Co-Pilot's permissions and connector work gives the agency a head start.
- **Normalise.** Standardise dates (ISO format), employee IDs (matching the HRIS spine), role-family taxonomy (one canonical list across ATS / HRIS / performance), level taxonomy, manager hierarchy (current and historical), location codes, source channel categories. Mismatches here are where the Brain's quality degrades fastest, especially across the inevitable HRIS migration that every agency has done at least once.
- **De-duplicate and cleanse.** Resolve the same candidate appearing across three pipelines, the freelancer who exists with two ID rows from a roster rebuild, the employee record that was created twice during an HRIS migration. Strip irrelevant noise (system notifications, calendar holds, onboarding paperwork acknowledgements).
- **Tag and structure.** Apply metadata so the Brain can retrieve intelligently: tag records by role family, level, dept, manager, tenure band, employment type, location, and access level. For People & Talent, also tag by sensitivity level (manager-visible vs HRBP-only vs CPO-only) - this is what enables the access control covered in lesson 5 and is the single most important prep step in this dept.

This sounds simple. It is not. A 100 - 250 person agency with 5 - 10 years of operating history has tens of thousands of candidate records across ATS migrations, thousands of performance docs, and a freelancer roster maintained in three different formats by three different ops generations. Expect 4 - 8 weeks of HR-ops time to get the first cut of data ready.

---

**Privacy and Compliance Considerations**

This is the highest-stakes privacy and compliance prep of any dept in the agency. Before any data goes into the Brain:

- **Legal counsel must sign off first.** Employment counsel reviews the AI ingestion plan against every jurisdiction the agency employs in. Non-negotiable: GDPR (lawful basis under Art 6, special-category data under Art 9, automated decision-making constraints under Art 22 for any decisioning use), UK GDPR, EU AI Act high-risk obligations for employment-related AI, NYC LL 144 (automated employment decision tools), Illinois AI Video Interview Act, Maryland and Colorado equivalents, Australian Privacy Principles for AU-employing agencies. Most of these require notification, bias auditing, or specific consent before AI processes employee data.
- **Scope what is in.** Decide explicitly which data fields are included. Most agencies exclude raw EEO / self-ID data from Brain retrieval (aggregated only, never per-individual), medical / accommodations data outright, legal-hold records, anything related to active investigations or disputes, and any data covered by works-council or union agreements that don't yet cover AI processing.
- **Apply role-based access at ingest time, not retrieval time.** Tag every record with its sensitivity tier (manager-visible, HRBP-visible, CPO-visible) and access scope (dept, region, specific manager hierarchy). Lesson 5 covers how this is enforced; the prep work is making sure every record carries the right tag before it lands in the index.
- **Document data residency.** For multi-region agencies, confirm the vector DB and embedding model providers store data in regions compatible with the agency's commitments. GDPR data residency is a hard requirement for European employee data; APP 8 cross-border disclosure rules apply for AU-employing agencies.
- **Consent and notification.** Update the employee privacy notice to disclose AI processing of employment data, the categories of data, the purposes, and the rights employees have. Some jurisdictions require explicit consent; some accept legitimate-interest balancing tests with proper notification. Counsel decides.
- **Set retention.** Decide how long the Brain retains each data type. Match (or be more conservative than) the agency's existing HR retention policy. Typical: candidate records 2 - 4 years post last interaction, employee records 6 - 7 years post departure (statute-of-limitations driven), exit interviews aligned to employee records, freelancer roster active while engaged plus 2 - 3 years.
- **Plan for individual rights requests.** GDPR right-to-access, right-to-rectification, right-to-erasure all apply to data in the Brain. The pruning workflow (lesson 6) needs to support targeted deletion at the individual level, not just bulk expiry.

---

**Best Practices for the First Pass**

- **Start with ATS plus HRIS, not seven sources.** These two get the Brain to 60 - 70% of the value. Adding performance docs and exit interviews expands coverage but adds 3 - 4x the prep work and the legal review surface. Prove value before expanding.
- **One owner, one timeline.** A named HR-ops or People-ops lead runs the data prep in a 4 - 8 week window. Multiple part-time owners produce a half-finished Brain.
- **Document data flows.** For each source, write down where it originates, how it is transformed, where it lands, and on what cadence it refreshes. This document is what makes lesson 6 (maintenance) and the lesson-6 audit trail possible.
- **Run a counsel-led pilot before scaling.** Pick one role family or one region where the legal review is cleanest. Prove the Brain on that slice before extending to the full dept.
- **Test with real questions.** Once the first cut is loaded, ask the Brain 10 - 15 of your real strategic questions. The gaps it reveals are the second cut's priority list.

---

**What This Means For You**

- **For the CPO / Head of People**: this is where the Brain project takes the most time, money, and legal attention. Skipping or skimping on the data prep or the privacy review is the single biggest reason People-Brain projects fail or trigger a breach incident. The legal-counsel step is non-negotiable.
- **For the Head of HR Operations / IT**: this is your project. Get a named owner for the data prep window, scope the ATS-plus-HRIS first approach, run employment counsel review before any data goes in. Per-individual sensitivity tagging is the highest-risk area to get wrong.
- **For HRBPs and Senior Recruiters**: your help is needed on metadata and tagging. The Brain only knows what each record means if the team labels it correctly (role family, level, manager, sensitivity tier, source channel).
- **For Junior Recruiters and Coordinators**: not much changes yet. The Brain becomes available to your Co-Pilot queries once it is built, but only records you would already have access to are visible.

---

**Apply It**

Pick the two highest-value data sources (almost always ATS and HRIS) and scope a 6-week data preparation window with a named owner. Brief employment counsel on the AI ingestion plan before the window starts and budget 3 - 6 weeks for their review across the relevant jurisdictions. Write the data flow document for those two sources. Lesson 3 (Static Data) and lesson 4 (Dynamic Data) drill deeper into each.
