**Overview**

A Production Brain is only as good as the data it has read. Before the Brain can answer "which production companies actually delivered on schedule and on budget for this kind of work" or "which post houses turn around hero finishing inside three weeks," somebody has to find, collect, clean, and structure the data the Brain will retrieve from. This is the unglamorous foundation of the entire Phase 2 effort - and it is where 60 - 75% of the project cost lives. This lesson is the playbook for what data goes into the Brain, where it comes from, and how to prepare it.

---

**The Data Sources That Matter For Production & Studio**

A Production & Studio Brain typically pulls from these sources, in rough order of value:

- **Production-management and budgeting systems (Showbiz Budgeting, Hot Budget, Truelight Final Bid, Studio Binder, Yamdu).** Bid templates, reconciled budgets, line-item history, vendor cost benchmarks, schedule templates, call sheets. The spine of the Brain's understanding of what each job was supposed to cost and what it actually cost.
- **Project management (Asana, Monday, Wrike, Workamajig, ClickUp).** Job metadata, project structure, status, assigned producers, milestone dates, client codes. The operational spine connecting the rest.
- **DAM and finished-work archive (Frontify, Bynder, Brandfolder, Adobe Creative Cloud Libraries).** Hero films, photography, animatics, finishing master files, behind-the-scenes content. Provides the "what we made" reference layer paired with the budget and schedule data.
- **Edit, post, and review tools (Avid Media Composer, Adobe Premiere, DaVinci Resolve project metadata, Frame.io, Wipster, Iconik).** Edit version history, client review comments, revision counts, approval flags, post timeline data. The qualitative layer of how a job got from rushes to delivered.
- **File storage with bids, treatments, call sheets, contracts (Google Drive, Dropbox, SharePoint).** Director treatments, bid PDFs, contracts, talent releases, location agreements, music licences, insurance certificates. Often the messiest source because folder conventions decay over years.
- **Shoot and post-mortem transcripts (Otter, Granola, Read, Fireflies, Zoom AI, Microsoft Teams summaries).** PPM (pre-production meeting) transcripts, shoot-day debriefs, post review notes, wrap meetings, vendor post-mortems. Captures the reasoning - why a shoot day went long, why a vendor underperformed, what the client actually said about the cut - that the file system never records.
- **Slack / Teams archives.** Job channels, vendor channels, on-set group chats. Where the off-handed observations and in-flight problems live.
- **Vendor and crew records.** Production company scorecards, DOP reels and rate cards, post house performance, crew availability databases, freelance day rates by role, vendor invoice history. The corpus that powers casting and bidding decisions.
- **External / category research.** Director representation rosters (Smuggler, Anonymous, Stink, Pulse, Caviar, Park Pictures), post-house reels, location service databases, union rate cards (SAG-AFTRA, ACTRA, PACT, Equity), insurance bulletins, location-permit databases.

Not every source goes in on day one. Start with production-management plus reconciled budgets plus vendor scorecards, then add the others in waves as the Brain proves out.

---

**Static vs Dynamic Data**

The Brain's data splits into two categories, and the prep work differs:

- **Static data.** Doesn't change daily. Agency info, production team profiles and specialisations, vendor and crew master records, the studio's production playbook (how bids are built, how PPMs run, how shoot reports are captured, how post handovers work, how reconciliation runs), production KPIs. Covered in detail in the next lesson.
- **Dynamic data.** Changes continuously. Active job status, in-flight bids, new treatments arriving, daily shoot reports, edit reviews, vendor invoices coming in, transcripts, Slack chatter, reconciled budgets landing. Covered in the lesson after.

Static gets prepared once with periodic refresh (quarterly, plus vendor-roster events). Dynamic needs ongoing capture pipelines and refresh cadences (lesson 6 covers maintenance).

---

**The Four Steps of Data Preparation**

For each source, the prep process is the same four steps:

- **Collect.** Get the data out of its source system - export, API pull, or connector. Showbiz and Hot Budget have export tooling; project management tools have APIs; Frame.io and Wipster expose review data through API; transcripts come from the transcription vendor; file storage comes through connector-based access. The Phase 1 Co-Pilot's permissions and connector work gives the dept a head start.
- **Normalise.** Standardise dates (ISO format), client and job codes (matching the production-management spine), discipline tags (Live Action, Stills, Animation, VFX, Audio, In-House Studio), and project structure (bid / pre-production / shoot / post / delivered / reconciled). Mismatches here are where the Brain's quality degrades fastest, especially across years where job-numbering conventions have drifted (a re-numbering after an agency merger is a classic landmine).
- **De-duplicate and cleanse.** Remove the same bid appearing in three folders (EP, line producer, account). Resolve the call sheet that has six versions (V1, V2*final, V2*final*actual*final). Strip irrelevant noise (autosaves, calendar holds, courier-tracking emails, Slackbot threads, payroll-system noise that doesn't belong in the production corpus).
- **Tag and structure.** Apply metadata so the Brain can retrieve intelligently: tag work by client, year, discipline (live action, stills, animation, VFX, audio, in-house studio), budget band, channel (TVC, OLV, social, OOH, audio, experiential), stage (bid / shot / delivered / reconciled), outcome (on-budget / overage / underage with magnitude), production company, director, DOP, post house, music supervisor. For Production & Studio, also tag by EP and line producer of record - this is what enables "find me everything Maya line-produced over $500K in 18 months."

This sounds simple. It is not. A 20 - 50 person production dept with 5 - 10 years of operating history has tens of thousands of files across systems and zero consistency in how they were named, foldered, or tagged. Expect 4 - 8 weeks of head-of-production or production-ops time to get the first cut of data ready.

---

**Privacy and Compliance Considerations**

Production work product carries client-confidential budgets, vendor cost data, talent contracts, music licences, location agreements, insurance certificates, and union paperwork. Before any data goes into the Brain:

- **Scope what is in.** Decide explicitly which clients, jobs, and fields are included. Many agencies exclude pitches that didn't convert (NDA exposure), talent rates and minor-talent records (SAG-AFTRA confidentiality, child-actor protections), insurance claims, and anything under a client-specific MSA carve-out.
- **Read the MSAs and the union agreements.** Most agency master service agreements have a clause governing AI ingestion. SAG-AFTRA's 2023 agreement and subsequent guidance have specific provisions on AI use with talent likenesses and performances. ACTRA, PACT, Equity have analogous positions. The Brain project is the moment to audit the top 10 clients' contracts and confirm union-side language. A "we've always done it this way" Brain that ingests talent performance data is the kind of thing that ends an account or triggers a union grievance.
- **Apply role-based access.** If a junior producer's Co-Pilot queries the Brain, they should only see the records they would see in the underlying systems. Especially important for new-business bid work and competitive accounts in the same category - vendor cost data is one of the agency's competitive assets.
- **Document data residency.** For multinational client bases, confirm the vector DB and embedding model providers store data in regions compatible with the agency's commitments. GDPR residency may be a contract requirement for European work; California Civil Code 3344 and analogous likeness statutes apply to US talent.
- **Talent likeness and synthetic performance.** A Brain that has ingested rushes, takes, and behind-the-scenes content can in theory reconstruct talent performance. Decide explicitly what is and is not used downstream, and capture that in the MSA, talent contracts, and a brain-specific addendum.
- **Set retention.** Decide how long the Brain retains ingested work. Match (or be more conservative than) the agency's existing job-archival policy. Most clients expect 3 - 7 year retention; some regulated categories (pharma, financial services) require longer.
- **Plan for client right-to-delete and freelance-crew IP.** When an account ends, some clients ask for their work to be purged. Freelance crew (directors, DOPs, editors, composers) typically have specific rights in their contracts; confirm those cover AI ingestion before ingest.

---

**Best Practices for the First Pass**

- **Start with two sources, not seven.** Production-management plus reconciled budgets gets the Brain to 60 - 70% of the value. Adding vendor scorecards and shoot transcripts expands coverage but adds 4x the prep work. Prove value before expanding.
- **One owner, one timeline.** A named head-of-production or production-ops lead runs the data prep in a 4 - 8 week window. Multiple part-time owners produce a half-finished Brain.
- **Document data flows.** For each source, write down where it originates, how it is transformed, where it lands, and on what cadence it refreshes. This document is what makes lesson 6 (maintenance) possible.
- **Pilot on one or two clients first.** Pick a client whose contract is AI-permissive, whose budget archive is reasonably clean, and where the agency has a 24+ month production history. Prove the Brain on that account before scaling.
- **Test with real questions.** Once the first cut is loaded, ask the Brain 10 - 15 of your real strategic questions - the overage patterns, the vendor selection calls, the bid benchmarks. The gaps it reveals are the second cut's priority list.

---

**What This Means For You**

- **For the Head of Production / Executive Producer**: this is where the Brain project takes the most time and money. Skipping or skimping here is the single biggest reason Brain projects fail. The MSA + union-agreement audit step is non-negotiable - this dept's data is contractually loaded.
- **For the Head of Studio Operations / IT**: this is your project. Get a named owner for the data prep window, scope the first-two-sources approach, run client / legal / union review before any data goes in. Talent rates, minor-talent records, and competitive client cost data are the highest-risk areas.
- **For Senior Line Producers and Post Supervisors**: your help is needed on metadata and tagging. The Brain only knows what each job means if the team labels it correctly (client, discipline, budget band, vendors, on-budget vs overage, root cause if overage).
- **For Junior Producers and Production Coordinators**: not much changes yet. The Brain becomes available to your Co-Pilot queries once it is built, but only records you would already have access to are visible.

---

**Apply It**

Pick the two highest-value data sources (almost always production-management/budgeting and reconciled budgets) and scope a 6-week data preparation window with a named owner. Audit the top 10 client MSAs and the relevant union agreements (SAG-AFTRA, ACTRA, PACT, Equity) for AI clauses before the window starts. Write the data flow document for those two sources. Lesson 3 (Static Data) and lesson 4 (Dynamic Data) drill deeper into each.
