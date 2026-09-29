**Overview**

A Creative Brain is only as good as the data it has read. Before the Brain can answer "what routes have we pitched to this client's category that didn't make it" or "which writers consistently nail this brand's voice," somebody has to find, collect, clean, and structure the data the Brain will retrieve from. This is the unglamorous foundation of the entire Phase 2 effort - and it is where 60 - 75% of the project cost lives. This lesson is the playbook for what data goes into the Brain, where it comes from, and how to prepare it.

---

**The Data Sources That Matter For Creative & Content**

A Creative & Content Brain typically pulls from these sources, in rough order of value:

- **Project management system (Asana, Monday, Wrike, Workamajig, ClickUp).** Brief metadata, project structure, status, assigned team, deadlines, client codes, discipline tags. The spine of the Brain's understanding of what was made, for whom, by whom, and when.
- **Digital Asset Management (DAM) and brand systems (Frontify, Bynder, Brandfolder).** Brand books, logo lockups, type and colour systems, tone-of-voice guidelines, channel templates, do-and-don't examples. Grounds every output in the client's actual brand rules.
- **File storage with finished and in-progress work (Google Drive, Dropbox, SharePoint, Adobe Creative Cloud Libraries, Figma).** Decks, scripts, storyboards, edits, copy decks, animatics, mood boards. The corpus of work itself. Often the messiest source because folder conventions decay over years.
- **Creative review and client meeting transcripts (Otter, Granola, Read, Fireflies, Zoom AI, Microsoft Teams summaries).** ECD reviews, client presentations, internal critiques, kickoffs, post-mortems. Captures the reasoning - why a route was killed, what the client actually said - that the file system never records.
- **Slack / Teams archives.** Client account channels, project channels, discipline channels. Where the off-handed observations and in-flight feedback live.
- **Email archive (Gmail / Outlook).** Client correspondence, freelancer briefs, legal / clearance threads, awards-entry submissions. Subject to confidentiality scoping.
- **External / category research.** WARC case studies, D\&AD / Cannes / One Show award archives, competitive monitoring, category trend reports. Market and craft context for benchmarking.

Not every source goes in on day one. Start with project management plus DAM plus a single curated file-store slice (the dept's "finished work" folder), then add the others in waves as the Brain proves out.

---

**Static vs Dynamic Data**

The Brain's data splits into two categories, and the prep work differs:

- **Static data.** Doesn't change daily. Agency info, creative team profiles and specialisations, client brand books and voice guidelines, the agency's creative playbook (how briefs are written, how concepts are reviewed, how legal review runs), creative KPIs. Covered in detail in the next lesson.
- **Dynamic data.** Changes continuously. Active project status, new briefs, new decks, new transcripts, Slack chatter, finished campaigns landing in the DAM, in-flight client feedback. Covered in the lesson after.

Static gets prepared once with periodic refresh (quarterly, plus client-brand-refresh events). Dynamic needs ongoing capture pipelines and refresh cadences (lesson 6 covers maintenance).

---

**The Four Steps of Data Preparation**

For each source, the prep process is the same four steps:

- **Collect.** Get the data out of its source system - export, API pull, or connector. Project management tools and DAMs have export tooling; transcripts come from the transcription vendor; file storage comes through connector-based access; Slack via Slack Connect or export. The Phase 1 Co-Pilot's permissions and connector work gives the agency a head start.
- **Normalise.** Standardise dates (ISO format), client codes (matching the project management spine), discipline tags (Copy, Design, Motion, Strategy, Production, Post), and project structure (brief / concept / production / delivered). Mismatches here are where the Brain's quality degrades fastest, especially across years where folder conventions have drifted.
- **De-duplicate and cleanse.** Remove the same deck appearing in three folders (writer, designer, account). Resolve the brand book that has six versions across the DAM and old drive shares. Strip irrelevant noise (autosaves, calendar holds, onboarding paperwork, Slackbot threads).
- **Tag and structure.** Apply metadata so the Brain can retrieve intelligently: tag work by client, year, discipline, campaign, channel (TVC, social, OOH, audio, experiential), stage (concept / production / delivered), status (won / killed in review / pitched but unawarded). For Creative & Content, also tag by craft owner (CD, writer, art director, designer) - this is what enables "find me everything Maya led on this client."

This sounds simple. It is not. A 30 - 60 person creative dept with 5 - 10 years of operating history has tens of thousands of files across systems and zero consistency in how they were named, foldered, or tagged. Expect 4 - 8 weeks of creative-ops time to get the first cut of data ready.

---

**Privacy and Compliance Considerations**

Creative work product carries client-confidential strategy, unreleased creative, competitive briefs, talent contracts, and (for regulated categories) clearance-sensitive material. Before any data goes into the Brain:

- **Scope what is in.** Decide explicitly which clients and fields are included. Many agencies exclude pitches that didn't convert (NDA exposure), clearance-sensitive medical / financial / legal copy, and anything under a client-specific MSA carve-out.
- **Read the MSAs.** Most agency master service agreements have a clause governing AI ingestion. Some forbid it outright; some require client opt-in; some are silent. The Brain project is the moment to audit the top 10 clients' contracts. A "we've always done it this way" Brain is the kind of thing that ends an account.
- **Apply role-based access.** If a junior creative's Co-Pilot queries the Brain, they should only see the records they would see in the underlying systems. Especially important for new-business pitch work and competitive accounts in the same category.
- **Document data residency.** For multinational client bases, confirm the vector DB and embedding model providers store data in regions compatible with the agency's commitments. GDPR residency may be a contract requirement for European work.
- **Brand voice IP.** A Brain that has ingested a client's voice can reproduce it. Decide whether the agency or the client owns that derived capability and capture the answer in the MSA or a brain-specific addendum.
- **Set retention.** Decide how long the Brain retains ingested work. Match (or be more conservative than) the agency's existing project-archival policy. Most clients expect 3 - 7 year retention.
- **Plan for client right-to-delete and freelancer IP.** When an account ends, some clients ask for their work to be purged. Freelancer-led work typically lives under work-for-hire or licensed terms; confirm those cover AI ingestion before ingest.

---

**Best Practices for the First Pass**

- **Start with two sources, not seven.** Project management plus DAM gets the Brain to 60 - 70% of the value. Adding transcripts and deep file-store ingest expands coverage but adds 4x the prep work. Prove value before expanding.
- **One owner, one timeline.** A named creative-ops lead runs the data prep in a 4 - 8 week window. Multiple part-time owners produce a half-finished Brain.
- **Document data flows.** For each source, write down where it originates, how it is transformed, where it lands, and on what cadence it refreshes. This document is what makes lesson 6 (maintenance) possible.
- **Pilot on one or two clients first.** Pick a client whose contract is AI-permissive and whose archive is reasonably clean. Prove the Brain on that account before scaling.
- **Test with real questions.** Once the first cut is loaded, ask the Brain 10 - 15 of your real strategic questions. The gaps it reveals are the second cut's priority list.

---

**What This Means For You**

- **For the ECD / Head of Creative**: this is where the Brain project takes the most time and money. Skipping or skimping here is the single biggest reason Brain projects fail. The MSA-audit step is non-negotiable.
- **For the Head of Creative Operations / IT**: this is your project. Get a named owner for the data prep window, scope the first-two-sources approach, run client / legal review before any data goes in. Brand voice IP and client-specific carve-outs are the highest-risk areas.
- **For Creative Directors and Senior Writers**: your help is needed on metadata and tagging. The Brain only knows what each piece of work means if the team labels it correctly (client, campaign, channel, craft owner, won / killed / pitched).
- **For Junior Creatives and Freelancers**: not much changes yet. The Brain becomes available to your Co-Pilot queries once it is built, but only records you would already have access to are visible.

---

**Apply It**

Pick the two highest-value data sources (almost always project management and DAM) and scope a 6-week data preparation window with a named owner. Audit the top 10 client MSAs for AI clauses before the window starts. Write the data flow document for those two sources. Lesson 3 (Static Data) and lesson 4 (Dynamic Data) drill deeper into each.
