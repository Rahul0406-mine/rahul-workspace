**Overview**

A Strategy Brain is only as good as the data it has read. Before the Brain can answer "what frames have we pitched to this client's category that didn't make it" or "which planners consistently land insights that compound into creative," somebody has to find, collect, clean, and structure the data the Brain will retrieve from. This is the unglamorous foundation of the entire Phase 2 effort - and it is where 60 - 75% of the project cost lives. This lesson is the playbook for what data goes into the Strategy & Planning Brain, where it comes from, and how to prepare it.

---

**The Data Sources That Matter For Strategy & Planning**

A Strategy & Planning Brain typically pulls from these sources, in rough order of value:

- **Strategy work archive (Google Drive, Dropbox, SharePoint, Notion, Confluence).** The dept's deliverables - briefs, positioning docs, brand audits, segmentation studies, JTBD libraries, comms architectures, channel plans, pitch strategy decks, category POVs. The corpus of work itself. Often the messiest source.
- **Research repository (Dovetail, EnjoyHQ, Aurelius, Reframer).** Qualitative research notes, interview transcripts, ethnography write-ups, focus-group reads, social-listening synthesis. Where audience-truth content lives in structured form.
- **Pretest and brand-tracking platforms (System1, Kantar Link, Zappi, Latana, Tracksuit, YouGov BrandIndex).** Concept pretest scores, brand-health metrics, ad recall, persuasion shift, attribute tracking. The pre- and post-launch quant layer.
- **Category and audience-data subscriptions (WARC, Mintel, Kantar, Nielsen, GWI, YouGov, Statista).** Syndicated category reports, audience profiling, trend studies. Worth the licence-audit step because some vendors restrict AI ingestion.
- **Project management system (Asana, Monday, Wrike, Workamajig, ClickUp).** Project structure, status, assigned planners, deadlines, client codes. The spine of the Brain's understanding of what was made, for whom, by whom, and when.
- **Meeting transcripts (Otter, Granola, Read, Fireflies, Zoom AI, Microsoft Teams summaries).** Kickoffs, audit interviews, strategy workshops, pretest debriefs, brand-team presentations, post-launch retros, pitch rehearsals. Captures the reasoning the deliverables don't.
- **Slack / Teams archives.** Client account channels, planning discipline channels, strategy chat. Where the off-handed observations and in-flight thinking live.
- **Survey platforms (Qualtrics, SurveyMonkey, Typeform, Pollfish).** Bespoke quant the dept has run for clients.
- **External / category research (web).** Competitor positioning shifts, category news, regulatory shifts, cultural signals.

Not every source goes in on day one. Start with strategy work archive plus research repository plus project management, then add the others in waves as the Brain proves out.

---

**Static vs Dynamic Data**

The Brain's data splits into two categories, and the prep work differs:

- **Static data.** Doesn't change daily. Agency info, planner profiles and specialisations, the agency's strategic playbook (how briefs are written, how audits are run, how positioning is reviewed, how pretest reads are interpreted), strategy KPIs, per-client brand systems and segmentation frameworks. Covered in detail in the next lesson.
- **Dynamic data.** Changes continuously. Active project status, new briefs, fresh audits, pretest results landing, new transcripts, Slack chatter, finished positioning work, in-flight client feedback, category trend reports as they publish. Covered in the lesson after.

Static gets prepared once with periodic refresh (quarterly, plus client-brand-refresh events). Dynamic needs ongoing capture pipelines and refresh cadences (lesson 6 covers maintenance).

---

**The Four Steps of Data Preparation**

For each source, the prep process is the same four steps:

- **Collect.** Get the data out of its source system - export, API pull, or connector. Project management tools and research repositories have export tooling; transcripts come from the transcription vendor; file storage comes through connector-based access; Slack via Slack Connect or export; pretest platforms via API or scheduled CSV export. The Phase 1 Co-Pilot's permissions and connector work gives the agency a head start.
- **Normalise.** Standardise dates (ISO format), client codes (matching the project management spine), discipline tags (Strategy, Planning, Research, Insights, Analytics), deliverable types (brief / audit / positioning / segmentation / comms architecture / pretest read / post-mortem), and audience tagging (segment, demographic, JTBD, category). Mismatches here are where the Brain's quality degrades fastest, especially across years where folder conventions have drifted.
- **De-duplicate and cleanse.** Remove the same audit appearing in three folders (planner, account, ECD). Resolve the segmentation deck that has six versions across the drive. Strip irrelevant noise (autosaves, calendar holds, onboarding paperwork, Slackbot threads, draft scratch decks the planner abandoned).
- **Tag and structure.** Apply metadata so the Brain can retrieve intelligently: tag work by client, year, deliverable type, campaign, audience, methodology (qual / quant / mixed), stage (audit / strategy / brief / pretest / post-mortem), status (live / archived / superseded / killed). For Strategy & Planning, also tag by planner lead - this is what enables "find me everything Priya led on this client" and "which planners consistently authored strategy that survived brand-team review."

This sounds simple. It is not. A 15 - 40 person strategy dept with 5 - 10 years of operating history has thousands of decks and audits across systems and limited consistency in how they were named, foldered, or tagged. Expect 4 - 8 weeks of strategy-ops time to get the first cut of data ready.

---

**Privacy and Compliance Considerations**

Strategy work product carries client-confidential brand audits, unreleased positioning, competitive intelligence, segmentation that informs pricing, and (for regulated categories) clearance-sensitive insight work. Before any data goes into the Brain:

- **Scope what is in.** Decide explicitly which clients and fields are included. Many agencies exclude pitches that didn't convert (NDA exposure), brand-health data the client owns rather than the agency, M\&A-adjacent positioning work, and anything under a client-specific MSA carve-out.
- **Read the MSAs.** Most agency master service agreements have a clause governing AI ingestion of work product. Some forbid it outright; some require client opt-in; some are silent. The Brain project is the moment to audit the top 10 clients' contracts.
- **Audit panel and syndicated-data licences.** This is the step Strategy & Planning has that other depts don't. WARC, Mintel, Kantar, Nielsen, GWI, YouGov, System1, and Tracksuit licences each have their own clauses on derivative works, AI ingestion, and data persistence. Some explicitly forbid ingestion into vector databases; some allow it for internal analysis only. Get a written read per platform before ingesting. Getting this wrong can void the licence.
- **Apply role-based access.** If a junior planner's Co-Pilot queries the Brain, they should only see the records they would see in the underlying systems. Especially important for new-business pitch work and competitive accounts in the same category.
- **Document data residency.** For multinational client bases, confirm the vector DB and embedding model providers store data in regions compatible with the agency's commitments. GDPR residency may be a contract requirement for European work.
- **Audience PII.** Qualitative research transcripts often contain respondent names, location, employer, sensitive disclosures. Strip or pseudonymise PII at ingest. This is also a contractual obligation under most research-vendor agreements and a GDPR / CCPA requirement.
- **Set retention.** Decide how long the Brain retains ingested work. Match (or be more conservative than) the agency's existing project-archival policy. Most clients expect 3 - 7 year retention; respondent data is usually shorter (12 - 36 months).

---

**Best Practices for the First Pass**

- **Start with two sources, not seven.** Strategy work archive plus research repository gets the Brain to 60 - 70% of the value. Adding pretest data, panel research, and full meeting-transcript ingest expands coverage but adds 4x the prep work. Prove value before expanding.
- **One owner, one timeline.** A named strategy-ops lead or planning director runs the data prep in a 4 - 8 week window. Multiple part-time owners produce a half-finished Brain.
- **Document data flows.** For each source, write down where it originates, how it is transformed, where it lands, and on what cadence it refreshes. This document is what makes lesson 6 (maintenance) possible.
- **Pilot on one or two clients first.** Pick a client whose contract is AI-permissive and whose archive is reasonably clean. Prove the Brain on that account before scaling.
- **Test with real questions.** Once the first cut is loaded, ask the Brain 10 - 15 of your real strategic questions. The gaps it reveals are the second cut's priority list.

---

**What This Means For You**

- **For the Chief Strategy Officer / Head of Planning**: this is where the Brain project takes the most time and money. Skipping or skimping here is the single biggest reason Brain projects fail. The MSA-audit and panel-licence-audit steps are non-negotiable.
- **For the Head of Strategy Operations / IT**: this is your project. Get a named owner for the data prep window, scope the first-two-sources approach, run client / legal review before any data goes in. Panel-data licensing and client-specific carve-outs are the highest-risk areas.
- **For Planning Directors and Senior Planners**: your help is needed on metadata and tagging. The Brain only knows what each piece of work means if the team labels it correctly (client, audience, methodology, planner lead, live / superseded / killed).
- **For Researchers and Junior Planners**: not much changes yet. The Brain becomes available to your Co-Pilot queries once it is built, but only records you would already have access to are visible. PII-stripping at ingest protects respondents and the agency's licences.

---

**Apply It**

Pick the two highest-value data sources (almost always the strategy work archive and the research repository) and scope a 6-week data preparation window with a named owner. Audit the top 10 client MSAs and every panel / syndicated-data licence for AI clauses before the window starts. Write the data flow document for those two sources. Lesson 3 (Static Data) and lesson 4 (Dynamic Data) drill deeper into each.
