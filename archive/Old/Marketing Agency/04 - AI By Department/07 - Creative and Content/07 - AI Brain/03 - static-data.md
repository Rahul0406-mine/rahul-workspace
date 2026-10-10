**Overview**

Static data is the foundation layer of the Creative Brain - the slow-changing context that grounds every answer the Brain produces. Where dynamic data (lesson 4) tells the Brain what's happening across active projects, static data tells it who the agency is, what each client's brand actually is, how the dept measures creative success, and what good looks like. Without this layer the Brain produces fluent but generic creative answers; with it, every output is filtered through the agency's specific positioning, each client's brand voice, the dept's craft standards, and the team's actual specialisations.

---

**What Static Data Covers For Creative & Content**

The static data corpus has four categories:

- **Agency information.** Office locations, leadership and ECD bios, agency positioning (full-service vs creative-led vs digital-first vs content studio), capabilities by discipline, client roster and category mix, awards history, agency POV documents. The identity layer - the Brain uses it to answer "is this concept on-brand for our agency?" and "do we have the in-house craft to deliver this idea?"
- **Creative team profiles and specialisations.** Each creative's discipline (CD, ACD, senior writer, designer, art director, motion lead, strategist), category strengths (fintech, healthcare, automotive, DTC, B2B, luxury, public sector), tone range (witty / earnest / cinematic / direct response), notable past work, awards, and any specialisation. Makes the Brain useful for "which writer is the cleanest fit for this client's tone?" and "who do we staff this pitch with?"
- **Creative playbook.** The agency's standard processes - how briefs are written and reviewed, how concepts move from kickoff to internal review to client share, how tissue sessions run, how legal / clearance fits in, how production handovers work, how kill decisions are documented, how post-launch retros are captured. Keeps the Brain's recommendations consistent with how the agency actually operates.
- **Creative KPIs.** What the dept measures and the targets. Examples: brief-to-internal-review cycle time, internal-review-to-client-share cycle time, concept-acceptance rate by client, route-to-production conversion, award-shortlist rate, client CSAT on creative, freelancer utilisation. The Brain uses these to interpret data through the lens of what good looks like for this team.

A fifth dimension specific to Creative & Content: **per-client brand systems.** For each active client, a curated bundle of brand book, voice and tone document, channel-by-channel templates, golden examples (do-this), cautionary examples (don't-do-this), CMO and brand-team preferences, legal / clearance constraints, and any creative carve-outs. This is the most valuable per-effort static content in the Brain because every creative output is benchmarked against it.

---

**Why Static Data Goes First**

Static data is the most concentrated value-per-effort in the entire Brain corpus. Three reasons:

- **It is small in volume.** The agency info, creative profiles, playbook, KPIs, and the curated brand systems for the top 15 - 25 clients fit in 200 - 600 documents. By contrast, dynamic data (projects, decks, transcripts, Slack) runs into hundreds of thousands of records.
- **It changes slowly.** Quarterly refresh is sufficient for most of it. Client brand systems update on the client's rebrand cycle (typically 2 - 5 years), with minor updates more often.
- **It grounds everything else.** When the Brain retrieves dynamic data to answer a question, the static data is what tells it which interpretation lens to apply. Without static data the Brain produces answers that are factually correct but contextually wrong - "this concept matches the brief" without knowing whether the brand's voice would actually allow that wording, or what the client's CMO has historically killed.

For these reasons, every Brain project should make static data the first ingestion target.

---

**How To Capture and Structure It**

For each category, the goal is to produce a clean, structured corpus the Brain can read:

- **Agency information.** One document per office, per leadership profile, per discipline capability, per agency POV doc. Standard structure: name, role, tenure, specialisation, awards, biographical context. One drive folder the Brain can scan.
- **Creative team profiles.** One document per creative: discipline, tenure, category strengths, tone range, project highlights, awards, freelance status. Update annually. Worth flagging: this corpus is sensitive (effectively a skills inventory) and should be access-scoped to leadership and creative-ops.
- **Creative playbook.** Standard process docs - brief template and review checklist, concept review protocol, tissue session structure, legal / clearance routing, kill-decision documentation, production handover checklist, post-launch retro template. Many agencies have these scattered across training decks and ECD email habits; the Brain project is the moment to consolidate.
- **KPIs.** A document per metric with target, current state, definition, data source, refresh frequency. Often the missing piece in creative depts - the metrics exist in finance dashboards but are not interpreted through a creative lens. Writing them down is the prep work.
- **Per-client brand systems.** A folder per active client: current brand book, voice and tone document, channel template library, golden / cautionary examples, CMO and brand-team preference notes from review transcripts, legal / clearance constraints, creative carve-outs. The highest-value-per-effort slice of the entire Brain.

For all categories, the format matters less than the consistency. Markdown is the easiest format for LLM ingestion. PDFs are fine for brand books. The thing to avoid is content trapped inside finished decks without metadata - the Brain can read decks but cannot interpret why a route was chosen or killed unless the reasoning is captured somewhere else (transcripts, the playbook's kill-decision doc).

---

**Best Practices**

- **Owner per category.** Agency info from the ECD or Head of Creative. Creative profiles from a creative-ops lead with manager review. Playbook from the Head of Production or a senior CD. KPIs from creative-ops or finance partnership. Per-client brand systems from the lead creative on each account.
- **Quarterly refresh cadence.** Calendar a 30-minute review every quarter where each owner refreshes their slice. The Brain only stays useful if the static data stays current. Per-client brand systems also get an event-triggered refresh when a client rebrands or updates voice guidelines.
- **Mark sensitive content.** Some static data (agency financial structure, creative compensation, pitch strategy decks, creative-team skills inventory) should be access-scoped to senior leadership. Tag accordingly so the Brain's retrieval respects the same permissions a human would.
- **Capture the implicit.** A lot of what makes the agency's creative work win lives in senior CDs' and ECDs' heads - "this client's CMO always pushes back on the dark route," "this category needs a celebrity attachment to break through," "this brand always wants the founder line buried, not headline." The static data project is the right time to extract it through structured interviews and write it down. The Brain captures the tribal knowledge that would otherwise walk out the door with the next senior departure - a real risk in an industry with 25 - 35% annual creative attrition.

---

**What This Means For You**

- **For the ECD / Head of Creative**: this is where your competitive moat lives. Every agency has the same fonts and stock libraries; few have a documented playbook, written KPIs, explicit specialisation profiles, and per-client brand-pattern memory that survives senior departures. Static data is the part of the Brain competitors can't easily replicate.
- **For Creative Directors and Senior Writers**: your decades of taste-pattern recognition need to land in this corpus, especially the per-client brand systems. The Brain becomes a force multiplier only if your tribal knowledge is captured here. Block 8 - 12 hours over 6 weeks for interviews.
- **For the Head of Creative Operations / IT**: this is mostly a content-management project, not a tech project. The Brain reads what you give it; the work is collecting, structuring, organising. Get the folder hierarchy right and the rest is easier.
- **For Newer Creatives and Freelancers**: when the Brain is live, the per-client brand systems and the playbook are where onboarding accelerates. The 4 - 8 weeks of ramping by reading old decks collapses into a queryable knowledge base.

---

**Apply It**

Pick the category owners today - agency info, creative profiles, playbook, KPIs, and one owner per top-15 client. Block calendar time over the next 6 weeks for the structured interviews and content collection. Prioritise the per-client brand systems for the agency's top 5 - 8 revenue clients first. By the end of week 6, the agency should have a static-data corpus the Brain can ingest. Lesson 4 (Dynamic Data) covers the larger but lower-value-per-record dynamic corpus.
