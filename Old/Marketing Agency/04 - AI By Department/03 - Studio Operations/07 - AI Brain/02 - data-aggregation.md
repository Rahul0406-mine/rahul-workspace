**Overview**

A Studio Operations Brain is only as good as the data it has read. Before the Brain can answer "which freelance editors deliver clean first cuts on healthcare work" or "where are we actually capacity-constrained next month after slippage is priced in," somebody has to find, collect, clean, and structure the data the Brain will retrieve from. This is the unglamorous foundation of the entire Phase 2 effort - and it is where 60 - 75% of the project cost lives. This lesson is the playbook for what data goes into the Brain, where it comes from, and how to prepare it.

---

**The Data Sources That Matter For Studio Operations**

A Studio Operations Brain typically pulls from these sources, in rough order of value:

- **Traffic and resource management system (Workamajig, FunctionFox, Float, Resource Guru, Forecast, Runn).** Job records, bookings, allocations, deadline shifts, role assignments, freelancer attachments, equipment bookings. The spine of the Brain's understanding of who has worked on what and when. Almost always the first source.
- **Project management system (Asana, Monday, Wrike, ClickUp, Workfront).** Project structure, task status, dependencies, client and producer assignments, discipline tags. The narrative layer of how a project actually moved through the studio.
- **Time tracking and job-cost system (Harvest, Tempo, Toggl, Replicon, Maconomy, Deltek, NetSuite job-cost).** Time entries by person, by job, by task. Linked to billing rates and freelancer fees. The cost-to-deliver truth layer. Sensitive - access controls matter.
- **Freelancer roster and vendor database (often a mix of HR contractor records, a spreadsheet, an ATS like Bullhorn, or a creative-freelancer platform).** Names, disciplines, day rates, past projects, contract status (1099 / Pty Ltd / IR35 / PAYE / Inside-IR35), client conflicts, ratings and notes from producers.
- **Post-production and review pipeline tools (Frame.io, Wipster, Vimeo Pro, Aspera, MASV).** Review cycles, version history, approval timestamps, vendor handoffs, technical specs. Where the post drift and rework signal lives.
- **Finance and rate-card systems.** Client rate cards, freelancer rate cards, vendor master service agreement terms, internal cost models, quoted versus actual reports. Usually under finance custody with controlled access.
- **Producer notebooks and project debrief docs (Google Drive, Dropbox, SharePoint, Notion).** Post-launch retros, vendor scorecards, freelancer feedback, "what we learned" docs. Where the qualitative producer wisdom lives.
- **Meeting transcripts (Otter, Granola, Read, Fireflies, Zoom AI, Microsoft Teams summaries).** Traffic meetings, capacity reviews, project kickoffs, post-mortems, vendor scorecard discussions. Captures the reasoning the systems never record - why a vendor was dropped, what the producer thought of the freelancer post-job.
- **Slack / Teams archives.** Studio channels, producer channels, traffic channels, freelancer-coordination DMs. Where the off-handed observations and in-flight booking decisions live.
- **External / category research.** Freelancer-platform rate benchmarks (The Loop, We Are Mighty, Working Not Working signals, Sortlist data, IPA / Setka rate surveys), industry compensation reports, post-house pricing intel.

Not every source goes in on day one. Start with traffic system plus time tracking plus producer debrief docs, then add the others in waves as the Brain proves out.

---

**Static vs Dynamic Data**

The Brain's data splits into two categories, and the prep work differs:

- **Static data.** Doesn't change daily. Agency info, studio team profiles and specialisations, studio operations playbook (how traffic meetings run, how capacity is calculated, how vendors are onboarded, how freelancer payment flows), studio KPIs, freelancer rate cards, vendor master service agreements. Covered in detail in the next lesson.
- **Dynamic data.** Changes continuously. Active project bookings, daily time entries, in-flight post-pipeline status, new freelancer outreach, vendor invoices arriving, traffic-meeting decisions, Slack chatter. Covered in the lesson after.

Static gets prepared once with periodic refresh (quarterly, plus rate-card and contract refresh events). Dynamic needs ongoing capture pipelines and refresh cadences (lesson 6 covers maintenance).

---

**The Four Steps of Data Preparation**

For each source, the prep process is the same four steps:

- **Collect.** Get the data out of its source system - export, API pull, or connector. Traffic systems and project management tools have export tooling; time-tracking and finance systems usually have a reporting API; vendor and freelancer rosters need a one-time consolidation from wherever they live; producer debrief docs come through connector-based access. The Phase 1 Co-Pilot's permissions and connector work gives the studio a head start.
- **Normalise.** Standardise dates (ISO format), client codes (matching the traffic system spine), job codes (matching across PM, traffic, time, and finance), discipline tags (Producer, Coordinator, Editor, Motion, Colourist, Sound, Mix, VFX), and project status (booked, in-flight, in-review, delivered, archived). Mismatches across job codes between traffic and finance are where the Brain's cost-to-deliver reporting silently degrades.
- **De-duplicate and cleanse.** Resolve the same freelancer appearing under three spellings of their name across systems. Reconcile vendors that exist under both the company name and the producer's individual contact. Strip irrelevant noise (calendar holds named after meetings, "admin" job codes used for general time, system-generated reminders).
- **Tag and structure.** Apply metadata so the Brain can retrieve intelligently: tag jobs by client, year, discipline mix, brief shape (TVC, social cutdown set, OOH adaptation, audio, content series, experiential build), pipeline configuration (in-house edit / external post / mixed), outcome (delivered on time / slipped / over budget / on margin), producer, traffic manager. Tag freelancers and vendors by discipline, category strength, past projects, on-time rate, rework rate, contract type, client conflicts. This metadata schema is what enables every interesting query in lesson 7.

This sounds simple. It is not. A 30 - 60 person studio team with 5 - 10 years of operating history has tens of thousands of job records, freelancer engagements, vendor invoices, time entries, and post pipelines across systems and limited consistency in how they were named or coded. Expect 4 - 8 weeks of studio operations time to get the first cut of data ready.

---

**Privacy and Compliance Considerations**

Studio Operations data carries some of the most sensitive material in the agency: freelancer rate cards, vendor terms, individual utilisation data, employee time entries, client cost-to-deliver, contractor compliance flags. Before any data goes into the Brain:

- **Scope what is in.** Decide explicitly which data classes are included. Many agencies include traffic and project data on day one, include vendor master terms only at leadership-eligible access, include freelancer rate cards only at studio-leadership-eligible access, include individual employee utilisation only at HR-and-management-eligible access.
- **Treat freelancer rate cards as confidential.** A freelancer's day rate is commercially sensitive both to them and to the agency. The Brain holding the entire roster's rate data is a competitive asset for the agency and a privacy obligation to each freelancer. Apply strict access scoping.
- **Treat utilisation data carefully.** Individual employee utilisation can become a performance-management surface fast. Decide explicitly: is the Brain answering "this individual is over-utilised" (which is acceptable in operational use) or "rank the team by utilisation" (which crosses into employment law territory in many jurisdictions)? Align with HR before any data goes in.
- **Watch contractor compliance data.** IR35 (UK), AB5 (California), 1099 / W-2 status (US), Australian PAYG / contractor classification, Pty Ltd structures. Status flags often live in finance or HR systems and may carry tax-sensitive implications. Scope carefully.
- **Apply role-based access.** A junior coordinator's Co-Pilot queries should only see the records they would see in the underlying systems. A producer should see their own jobs but not the dept-wide margin report. Studio leadership and finance get broader access. The Brain's access filter (lesson 5) enforces this at retrieval time.
- **Document data residency.** For multinational client and freelancer rosters, confirm the vector DB and embedding model providers store data in regions compatible with the agency's commitments. GDPR residency may be a contract requirement for European freelancer data.
- **Set retention.** Decide how long the Brain retains ingested data. Match (or be more conservative than) the agency's existing archival policy. Most agencies retain 5 - 7 years for job-cost data (tax-driven) and 2 - 5 years for traffic and project data.
- **Plan for freelancer right-to-delete.** Freelancers and vendors may invoke GDPR / state-privacy-law deletion requests. The pruning workflow must support targeted removal across all sources, not just bulk expiry.

---

**Best Practices for the First Pass**

- **Start with three sources, not eight.** Traffic system, time tracking, and producer debrief docs gets the Brain to 60 - 70% of the value. Adding freelancer rosters and post pipelines expands coverage but adds 3 - 4x the prep work. Prove value before expanding.
- **One owner, one timeline.** A named studio operations lead runs the data prep in a 4 - 8 week window. Multiple part-time owners produce a half-finished Brain.
- **Document data flows.** For each source, write down where it originates, how it is transformed, where it lands, and on what cadence it refreshes. This document is what makes lesson 6 (maintenance) possible.
- **Reconcile job codes first.** The single biggest data-quality issue in studio data is job codes that drift between traffic, project management, time, and finance. Reconciling these is the unglamorous work that makes every downstream query possible. Block a week for it before anything else.
- **Pilot on one client first.** Pick a client with at least 2 years of clean data and clear contracts permitting AI-assisted internal analysis. Prove the Brain's queries on that account before scaling.
- **Test with real questions.** Once the first cut is loaded, ask the Brain 10 - 15 of your real strategic questions. The gaps it reveals are the second cut's priority list.

---

**What This Means For You**

- **For the Head of Studio / Studio Director**: this is where the Brain project takes the most time and money. Skipping or skimping here is the single biggest reason Brain projects fail. The job-code reconciliation step is non-negotiable - without it, cost-to-deliver queries are noise.
- **For the Traffic Manager / Resource Manager / Studio Operations Lead**: this is your project. Get a named owner for the data prep window, scope the three-sources approach, run HR and finance review before sensitive data goes in. Freelancer rate-card and utilisation data are the highest-risk areas.
- **For Senior Producers and Studio Producers**: your help is needed on metadata and tagging. The Brain only knows what each job means if the team labels it correctly (client, brief shape, pipeline configuration, outcome, vendor mix). The producer debrief doc is the highest-value source per record - if those exist, surface them; if they don't, consider standing up a lightweight template now.
- **For Finance and HR**: your partnership is needed on rate-card, time, and utilisation data scoping. The Brain is operationally valuable but only if these sensitive slices land in the right access tier.
- **For Junior Coordinators and Freelancers**: not much changes yet. The Brain becomes available to your Co-Pilot queries once it is built, but only records you would already have access to are visible.

---

**Apply It**

Pick the three highest-value data sources (almost always traffic system, time tracking, and producer debrief docs) and scope a 6-week data preparation window with a named owner. Audit job-code consistency across traffic, PM, time, and finance before the window starts. Partner with HR and finance on the access tiers for rate-card, utilisation, and vendor data. Write the data flow document for those three sources. Lesson 3 (Static Data) and lesson 4 (Dynamic Data) drill deeper into each.
