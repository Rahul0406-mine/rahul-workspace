**Overview**

A PR & Influencer Brain is only as good as the data it has read. Before the Brain can answer "which journalists have actually run our tech-launch pitches over 24 months" or "which beauty creators delivered real sell-through versus vanity reach," somebody has to find, collect, clean, and structure the data the Brain will retrieve from. This is the unglamorous foundation of the entire Phase 2 effort - and it is where 60 - 75% of the project cost lives. This lesson is the playbook for what data goes into the Brain, where it comes from, and how to prepare it.

---

**The Data Sources That Matter For PR & Influencer**

A PR & Influencer Brain typically pulls from these sources, in rough order of value:

- **Media database and pitch CRM (Cision, Muck Rack, Meltwater, Prowly).** Journalist contacts, beats, outlet history, pitch send logs, reply rates, coverage outcomes. The spine of the Brain's media-relationship knowledge - who we pitch, who responds, who runs the story.
- **Coverage and clips archive.** Earned coverage links, screenshots, transcripts of broadcast hits, podcast appearances, syndication footprint. The proof corpus.
- **Influencer / creator platform (CreatorIQ, Tagger, Aspire, GRIN).** Creator rosters, partnership history, deal terms, deliverables, performance data (reach, engagement, CTR, conversions where pixels are wired).
- **Social listening (Brandwatch, Talkwalker, Sprinklr, Sprout Social).** Mentions, sentiment, share of voice, viral moments, crisis-trigger signals.
- **Project management (Asana, Monday, Wrike).** Campaign structure, milestones, account-team assignments, deliverables.
- **Talent and contract folders (DocuSign, Ironclad, drive folders).** Influencer agreements, talent NDAs, exclusivity clauses, usage rights, spokesperson contracts, embargo agreements. Sensitive, contract-grade content that needs careful access control.
- **Meeting transcripts (Otter, Granola, Read, Fireflies, Zoom AI, Teams summaries).** Client status calls, crisis war rooms, influencer briefings, talent calls, post-mortems.
- **Email archive (Gmail / Outlook).** Pitch threads, journalist back-and-forth, talent-agent negotiation, crisis comms, embargo confirmations. The richest unstructured corpus in the dept and the most sensitive.
- **Slack / Teams archives.** Client account channels, account-team rooms, crisis war rooms, influencer-ops channels.
- **Crisis playbook archive.** Runbooks, after-action reviews, statement templates, journalist-handling notes. Often the dept's most valuable institutional memory.
- **External / category research.** PRWeek, Holmes Report, Influencer Marketing Hub benchmarks, Edelman Trust Barometer, Reuters Digital News Report.

Not every source goes in on day one. Start with media database plus coverage archive plus influencer platform, then add the others in waves as the Brain proves out.

---

**Static vs Dynamic Data**

The Brain's data splits into two categories, and the prep work differs:

- **Static data.** Doesn't change daily. Agency info, publicist and influencer-manager profiles and specialisations, per-client messaging playbooks and crisis runbooks, PR and influencer KPIs. Covered in detail in the next lesson.
- **Dynamic data.** Changes continuously. Active pitches, fresh coverage, new social listening alerts, in-flight influencer briefs, talent negotiation threads, real-time client feedback, daily Slack chatter. Covered in the lesson after.

Static gets prepared once with periodic refresh (quarterly, plus client-rebrand or crisis-update events). Dynamic needs ongoing capture pipelines and refresh cadences (lesson 6 covers maintenance).

---

**The Four Steps of Data Preparation**

For each source, the prep process is the same four steps:

- **Collect.** Get the data out of its source system - export, API pull, or connector. Cision, Muck Rack, Meltwater, Brandwatch, CreatorIQ, and Tagger all have export tooling or APIs. Email comes through Gmail/Outlook APIs (with care for inbox-wide scoping). Slack via Slack Connect or export. The Phase 1 Co-Pilot's connector work gives the agency a head start.
- **Normalise.** Standardise dates (ISO), client codes, outlet names (Cision and your CRM often disagree on "The New York Times" vs "NYT"), creator handles across platforms (same person is @name on TikTok, @name.official on Instagram), and contract status (draft, signed, expired, in-flight). Mismatches degrade Brain quality fastest.
- **De-duplicate and cleanse.** Remove the same coverage clip appearing in five drive folders. Resolve the journalist contact card that exists three times in Cision with slightly different emails. Strip noise (autoresponders, holiday cards, calendar reminders).
- **Tag and structure.** Apply metadata so the Brain can retrieve intelligently: client, year, campaign, channel (earned, owned, paid amplification, influencer organic, influencer paid), discipline (PR, influencer, talent, crisis), stage (pitching, in-flight, landed, post-mortem), outcome (covered, partial pickup, no pickup, broke embargo). Also tag by relationship owner - this enables "find me everything Priya has worked on with this reporter."

This sounds simple. It is not. A 25 - 50 person PR & Influencer dept with 5 - 10 years of operating history has tens of thousands of pitches, clips, threads, and contracts across systems and zero consistency in how they were named, foldered, or tagged. Expect 4 - 8 weeks of PR-ops time to get the first cut of data ready.

---

**Privacy and Compliance Considerations**

PR & Influencer work product carries client-confidential strategy, embargoed press material, settlement-adjacent statements, talent NDAs, FTC-relevant disclosure context, and crisis records that may touch regulator-relevant matters. Before any data goes into the Brain:

- **Scope what is in.** Decide explicitly which clients, campaigns, and talent records are included. Many agencies exclude crisis files under active litigation, embargoed pitches still in window, sealed settlement-adjacent statements, and talent contracts under specific carve-outs.
- **Read the MSAs and talent contracts.** Most agency MSAs and talent agreements have an AI-ingestion clause. Some forbid it; some require opt-in; some are silent. The Brain project is the moment to audit the top 10 client MSAs and top 20 talent contracts. A "we've always done it this way" Brain is the kind of thing that ends an account.
- **Apply role-based access.** A junior publicist's Co-Pilot should only see what they see in the underlying systems. Especially important for crisis files (partner-only) and high-value talent contracts (senior-lead-only).
- **Document data residency.** Confirm the vector DB and embedding providers store data in regions compatible with the agency's commitments. GDPR residency may be a contract requirement for European work; influencer-platform exports often carry creator PII that triggers GDPR obligations.
- **Embargo respect.** Apply embargo-end timestamps to ingested material and configure retrieval to suppress it pre-lift. Hard rule.
- **Set retention.** Match (or be more conservative than) the agency's existing archival policy. Most clients expect 3 - 7 year retention; crisis files often have specific legal-hold treatment.
- **Plan for right-to-delete.** When accounts end or influencer partnerships close, GDPR / CCPA may entitle clients or creators to deletion. Build a targeted deletion workflow before ingest.

---

**Best Practices for the First Pass**

- **Start with three sources, not nine.** Media database plus coverage archive plus influencer platform gets the Brain to 60 - 70% of the value. Adding email, Slack, and crisis archives expands coverage but adds 4x the prep work. Prove value before expanding.
- **One owner, one timeline.** A named PR-ops or influencer-ops lead runs the data prep in a 4 - 8 week window. Multiple part-time owners produce a half-finished Brain.
- **Document data flows.** For each source, write down where it originates, how it is transformed, where it lands, and on what cadence it refreshes. This document is what makes lesson 6 (maintenance) possible.
- **Pilot on one or two clients first.** Pick a client whose contract is AI-permissive and whose pitch and coverage archive is reasonably clean. Prove the Brain on that account before scaling.
- **Test with real questions.** Once the first cut is loaded, ask the Brain 10 - 15 of your real strategic questions - "which TechCrunch reporters actually run our enterprise B2B pitches" or "which beauty creators we used in 2024 are still worth the rate in 2026." The gaps it reveals are the second cut's priority list.

---

**What This Means For You**

- **For the Head of PR / Head of Influencer**: this is where the Brain project takes the most time and money. Skipping or skimping here is the single biggest reason Brain projects fail. The MSA-and-talent-contract audit step is non-negotiable.
- **For the Head of PR Operations / IT**: this is your project. Get a named owner for the data prep window, scope the first-three-sources approach, run client and legal review before any data goes in. Embargo respect and talent NDA scoping are the highest-risk areas.
- **For Senior Publicists and Influencer Managers**: your help is needed on metadata and tagging. The Brain only knows what each pitch, clip, or partnership means if the team labels it correctly (client, campaign, outlet, creator, relationship owner, outcome).
- **For Junior Publicists, Influencer Coordinators, Freelancers**: not much changes yet. The Brain becomes available to your Co-Pilot queries once it is built, but only records you would already have access to are visible.

---

**Apply It**

Pick the three highest-value data sources (almost always media database, coverage archive, and influencer platform) and scope a 6-week data preparation window with a named owner. Audit the top 10 client MSAs and top 20 talent contracts for AI clauses before the window starts. Write the data flow document for those three sources. Lesson 3 (Static Data) and lesson 4 (Dynamic Data) drill deeper into each.
