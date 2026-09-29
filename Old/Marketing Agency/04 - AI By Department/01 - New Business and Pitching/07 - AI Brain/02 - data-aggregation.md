**Overview**

A New Business Brain is only as good as the data it has read. Before the Brain can answer "what patterns hold across the pitches we won in this category" or "which prospects in the pipeline match the buying-signal cluster that converts," somebody has to find, collect, clean, and structure the data the Brain will retrieve from. This is the unglamorous foundation of the entire Phase 2 effort - and it is where 60 - 75% of the project cost lives. This lesson is the playbook for what data goes into the Brain, where it comes from, and how to prepare it.

---

**The Data Sources That Matter For New Business & Pitching**

A New Business & Pitching Brain typically pulls from these sources, in rough order of value:

- **CRM (Salesforce, HubSpot, Pipedrive, Copper).** Prospect records, pitch opportunities, stage history, lost / won reason codes, billings-at-decision, time-from-first-touch-to-decision, account-team assignments. The spine of the Brain's understanding of every opportunity the agency has ever pursued.
- **Pitch deck and RFP response library (Google Drive, Dropbox, SharePoint, Loopio, Responsive, RFPIO, agency intranet).** Credentials decks, capabilities one-pagers, RFP responses by section, chemistry-meeting agendas, final pitch decks, leave-behind materials, procurement Q\&A logs. The corpus of the work itself.
- **Chemistry-meeting and pitch presentation transcripts (Otter, Granola, Read, Fireflies, Zoom AI, Microsoft Teams summaries).** What the prospect actually said, what questions came up, what they pushed back on, what they responded to. Captures the qualitative context the CRM never records.
- **Debrief and win/loss documentation (Google Docs, Notion, Confluence, sometimes embedded in CRM).** Post-decision reflections by the pitch team, anonymous prospect feedback where it was solicited, the senior partner's read of what landed and what didn't. The highest-signal content per minute when written well.
- **Prospect research and intelligence files (Google Drive folders, Notion pages, ChatGPT-generated research, third-party tools like Crayon or Klue for competitor monitoring).** What the agency knew going in - the prospect's situation, the incumbent, the buying-committee map, the cultural read.
- **Senior partner email archives (Gmail, Outlook).** Inbound inquiries, outbound prospecting, intermediary referrals (search consultants, pitch consultancies), the long tail of relationship history that pre-dates any CRM record. Subject to confidentiality scoping.
- **Finance billings data and contract terms (Xero, NetSuite, agency finance system, contract repository).** What the actual signed billings looked like vs the pitched fee, scope creep history, retention curves. Essential for honest win-pattern analysis.
- **External intelligence (search-consultant newsletters, AdAge / Campaign / Adweek / The Drum review-list reporting, LinkedIn changes at CMO and CCO level, marketing-team movement, RFP-pipeline trackers).** Signals about which prospects are about to go to review.

Not every source goes in on day one. Start with CRM plus the pitch deck library plus debrief documentation, then add chemistry transcripts and senior-partner email in waves as the Brain proves out.

---

**Static vs Dynamic Data**

The Brain's data splits into two categories, and the prep work differs:

- **Static data.** Doesn't change daily. Agency information, pitch-team profiles and specialisations, the new-business playbook (how the agency runs a pitch, chemistry choreography, RFP response standards, pricing principles, decision criteria for chase vs decline), the agency's win narrative and credentials, the dept's KPIs. Covered in detail in the next lesson.
- **Dynamic data.** Changes continuously. Active pitch status, new RFP arrivals, new chemistry transcripts, new debrief writeups, CRM activity, pipeline movement, fresh prospect intelligence, search-consultant chatter. Covered in the lesson after.

Static gets prepared once with periodic refresh (quarterly, plus event-driven for big-pitch retrospectives). Dynamic needs ongoing capture pipelines and refresh cadences (lesson 6 covers maintenance).

---

**The Four Steps of Data Preparation**

For each source, the prep process is the same four steps:

- **Collect.** Get the data out of its source system - export, API pull, or connector. CRMs and RFP-response platforms have export tooling; transcripts come from the transcription vendor; deck libraries come through connector-based access; senior partner emails via account-scoped Gmail / Outlook integration. The Phase 1 Co-Pilot's permissions and connector work gives the agency a head start.
- **Normalise.** Standardise dates (ISO format), prospect codes (matching the CRM spine), pitch stage labels (qualified / RFP / chemistry / final / decision), outcome codes (won / lost - chemistry / lost - price / lost - capability / declined / disqualified / withdrawn), discipline tags on team members. Mismatches here are where the Brain's quality degrades fastest, especially across years where the CRM has been re-architected or where pitches were tracked in spreadsheets before formal CRM adoption.
- **De-duplicate and cleanse.** Remove the same deck appearing in three folders (lead partner's drive, account-team drive, official library). Resolve the prospect record that exists three times because nobody enforced unique entity rules across spelling variations. Strip irrelevant noise (calendar holds, internal scheduling threads, draft autosaves, declined-without-engaging records that pollute pattern analysis).
- **Tag and structure.** Apply metadata so the Brain can retrieve intelligently: tag every chunk by prospect, category, year, pitch stage, outcome, lead partner, strategy lead, creative lead, RFP type (procurement-led vs marketer-direct vs search-consultant-led), billings band, and access level. For New Business & Pitching, also tag by what worked - chemistry rating, procurement score where the agency was told the score, intermediary involved if any. This is what enables the cross-cutting pattern queries that justify the Brain.

This sounds simple. It is not. A 10 - 25 person new-business function with 5 - 10 years of operating history has thousands of pitch documents, hundreds of CRM opportunity records, and zero consistency in how outcomes were coded across the agency's senior-partner turnover. Expect 4 - 8 weeks of new-business operations time to get the first cut of data ready.

---

**Privacy and Compliance Considerations**

New business work is unusually sensitive: every pitch carries prospect-confidential strategy, the agency's competitive read of its rivals, internal commercial reasoning (the discount the agency was willing to take), incumbent agency intelligence, and (for procurement-run reviews) explicit NDA-bound material. Before any data goes into the Brain:

- **Scope what is in.** Decide explicitly which prospects, pitches, and material types are included. Many agencies exclude pitches where the NDA explicitly forbids retention or AI processing, declined-engagement records with no commercial relationship, and anything still under active NDA exclusivity windows.
- **Read the NDAs.** Most new-business NDAs have a clause governing retention, processing, and AI use - if the agency signs the prospect's paper, the prospect's terms govern. The Brain project is the moment to audit the agency's last 24 months of signed NDAs against the AI-ingestion question and surface the ones with restrictive language. A "we've always retained everything" Brain is the kind of thing that ends a relationship and triggers a procurement complaint.
- **Apply role-based access.** If a junior new-business team member's Co-Pilot queries the Brain, they should only see the records they would see in the underlying systems. Especially important for live pitches in flight where competitive intelligence on rival agencies should not leak across pitch teams.
- **Document data residency.** For multinational prospects, confirm the vector DB and embedding model providers store data in regions compatible with the agency's commitments. GDPR residency may be a contract requirement for European prospects.
- **Procurement-confidential material.** Procurement teams routinely share pricing benchmarks, evaluation criteria weightings, and decision-committee composition under separate confidentiality terms beyond the prospect NDA. Tag this material with stricter access controls and shorter retention.
- **Set retention.** Decide how long the Brain retains ingested pitch material. Match (or be more conservative than) the agency's existing archival policy. Most prospects expect 2 - 5 year retention windows.
- **Plan for prospect right-to-delete and incumbent-intelligence carve-outs.** When a prospect declines to engage further, some ask for their material to be purged. Incumbent-agency intelligence (sometimes provided informally by search consultants) typically has its own carve-outs; confirm those before ingest.

---

**Best Practices for the First Pass**

- **Start with three sources, not seven.** CRM plus pitch deck library plus debrief documentation gets the Brain to 65 - 75% of the value. Adding chemistry transcripts and senior-partner email expands coverage but adds 3x the prep work. Prove value before expanding.
- **One owner, one timeline.** A named new-business operations lead runs the data prep in a 4 - 8 week window. Multiple part-time owners produce a half-finished Brain.
- **Document data flows.** For each source, write down where it originates, how it is transformed, where it lands, and on what cadence it refreshes. This document is what makes lesson 6 (maintenance) possible.
- **Pilot on one or two prospect categories first.** Pick a category where the agency has clean historical data and where NDAs are AI-permissive. Prove the Brain on that slice before scaling.
- **Test with real questions.** Once the first cut is loaded, ask the Brain 10 - 15 of your real strategic questions - the ones the CGO or pitch partners actually ask. The gaps it reveals are the second cut's priority list.

---

**What This Means For You**

- **For the Chief Growth Officer / Head of New Business**: this is where the Brain project takes the most time and money. Skipping or skimping here is the single biggest reason Brain projects fail. The NDA-audit step is non-negotiable and is best done jointly with general counsel before any data goes in.
- **For the New Business Operations Lead / IT**: this is your project. Get a named owner for the data prep window, scope the first-three-sources approach, run NDA / legal review before any data goes in. Procurement-confidential material and incumbent-intelligence carve-outs are the highest-risk areas.
- **For Pitch Partners and Senior Strategists**: your help is needed on metadata and tagging. The Brain only knows what each pitch meant if the team labels it correctly (prospect, category, outcome, lead partner, why-it-was-won, why-it-was-lost). Block 6 - 10 hours for the historical retag effort.
- **For Junior New Business Team Members**: not much changes yet. The Brain becomes available to your Co-Pilot queries once it is built, but only records you would already have access to are visible. The "this prospect was on a previous review and the lead partner remembers it" gap closes once the historical corpus is loaded.

---

**Apply It**

Pick the three highest-value data sources (almost always CRM, the pitch deck library, and debrief documentation) and scope a 6-week data preparation window with a named owner. Audit the last 24 months of signed NDAs for AI-ingestion language before the window starts. Write the data flow document for those three sources. Lesson 3 (Static Data) and lesson 4 (Dynamic Data) drill deeper into each.
