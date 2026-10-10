**Overview**

Static data is the foundation layer of the Production Brain - the slow-changing context that grounds every answer the Brain produces. Where dynamic data (lesson 4) tells the Brain what is happening across active jobs, static data tells it who the agency is, what the studio's capabilities are, how the dept measures production success, who the vendor pool is, and what good looks like. Without this layer the Brain produces fluent but generic production answers; with it, every output is filtered through the agency's specific bid logic, each client's budget tolerances, the dept's craft standards, the vendor pool's actual track record, and the team's actual specialisations.

---

**What Static Data Covers For Production & Studio**

The static data corpus has four categories:

- **Agency information.** Office locations, leadership and EP bios, studio positioning (full-service production / in-house studio / hybrid / production-led agency), capabilities by discipline (live action, stills, animation, VFX, audio, in-house photo/video), client roster and category mix, awards history, agency POV documents on production approach. The identity layer - the Brain uses it to answer "can we deliver this in-house or do we need to bid out?" and "do we have the production muscle to take on this scope?"
- **Production team profiles and specialisations.** Each producer's role (EP, line producer, production manager, production coordinator, studio manager, post supervisor, in-house DOP, editor, colorist, sound designer), discipline strengths (live action / stills / animation / VFX / audio / in-house studio), budget-band experience, category strengths (automotive, fashion, FMCG, pharma, finance, public sector), notable jobs, awards. Makes the Brain useful for "who do we put on this $1.2M international shoot?" and "which line producer has run pharma where SAG-AFTRA and FDA voice-over compliance both apply?"
- **Production playbook.** The studio's standard processes - how bids are built (template, mark-up structure, contingency rules), how PPMs run, how shoot reports are captured, how dailies and rough-cut reviews flow, how post handovers work, how legal / clearance / music licensing fits in, how reconciliation runs, how kill decisions are documented, how post-shoot retros are captured. Keeps the Brain's recommendations consistent with how the studio actually operates.
- **Production KPIs.** What the dept measures and the targets. Examples: bid-to-actual variance, schedule variance, overage rate, on-budget rate by budget band, vendor scorecard (on-schedule, on-budget, revisions to lock, EP qualitative), in-house cost per asset (photo, short-form video, social cuts), client CSAT on production, crew utilisation, post turnaround time from picture lock to delivery. The Brain uses these to interpret data through the lens of what good looks like for this team.

A fifth dimension specific to Production & Studio: **vendor and crew master.** For each production company, post house, music supervisor, casting director, location-service company, animation studio, VFX shop, freelance director, DOP, editor, colorist, sound designer, composer in the studio's working pool: contact info, rate cards or last-bid range, discipline, category strengths, EP qualitative notes, client preferences and kill list, on-time / on-budget track record, last job worked on. This is the most valuable per-effort static content in the Brain because every casting and bidding decision is benchmarked against it.

---

**Why Static Data Goes First**

Static data is the most concentrated value-per-effort in the entire Brain corpus. Three reasons:

- **It is small in volume.** The agency info, production profiles, playbook, KPIs, and the curated vendor / crew master for the studio's top 200 - 400 working vendors fit in 500 - 1,200 documents. By contrast, dynamic data (jobs, bids, transcripts, edits, Slack) runs into hundreds of thousands of records.
- **It changes slowly.** Quarterly refresh is sufficient for most of it. Vendor and crew master updates on the studio's working-relationship cycle - new directors added when reels impress, vendors flagged when they underdeliver. Rate cards update on union cycles or vendor-by-vendor.
- **It grounds everything else.** When the Brain retrieves dynamic data to answer a question, the static data is what tells it which interpretation lens to apply. Without static data the Brain produces answers that are factually correct but contextually wrong - "this director is a good fit for this brief" without knowing whether the studio has tried him twice and the client's CMO killed both treatments, or whether his rate band overshoots the budget.

For these reasons, every Brain project should make static data the first ingestion target.

---

**How To Capture and Structure It**

For each category, the goal is to produce a clean, structured corpus the Brain can read:

- **Agency information.** One document per office, per leadership profile, per discipline capability, per agency POV doc. Standard structure: name, role, tenure, specialisation, awards, biographical context. One drive folder the Brain can scan.
- **Production team profiles.** One document per producer or studio operator: role, tenure, discipline strengths, budget-band experience, category strengths, notable jobs, awards, freelance status. Update annually. Worth flagging: this corpus is sensitive (effectively a skills inventory) and should be access-scoped to leadership and head of production.
- **Production playbook.** Standard process docs - bid template and mark-up rules, PPM agenda template, shoot-report template, dailies and rough-cut review protocol, post handover checklist, clearance and music licensing routing, reconciliation procedure, post-shoot retro template, on-set health and safety protocol. Many studios have these scattered across SOPs, EP email habits, and the line-producer-of-record's head; the Brain project is the moment to consolidate.
- **KPIs.** A document per metric with target, current state, definition, data source, refresh frequency. Often the missing piece in production depts - the metrics exist inside Showbiz reports and finance dashboards but are not interpreted through a production-leadership lens. Writing them down is the prep work.
- **Vendor and crew master.** A record per working vendor / freelancer: contact, rate band or last-bid range, discipline, category strengths, EP qualitative notes ("Maria nails calm-confident voice work; Marco runs hot on talent management"), client-specific approval / kill notes ("CMO at Acme approved this DOP twice; CMO at Banyan killed twice"), on-time / on-budget history with magnitude, last job worked on, union status (SAG-AFTRA, IATSE, ACTRA, etc.). The highest-value-per-effort slice of the entire Brain.

For all categories, the format matters less than the consistency. Markdown is the easiest format for LLM ingestion. PDFs are fine for bid templates and union docs. The thing to avoid is content trapped inside finished bid PDFs without metadata - the Brain can read bids but cannot interpret why a director was killed at PPM unless the reasoning is captured somewhere else (transcripts, the playbook's kill-decision doc, the vendor master's qualitative notes).

---

**Best Practices**

- **Owner per category.** Agency info from the Head of Production or EP-of-record. Production profiles from a production-ops lead with EP review. Playbook from the Head of Production or a senior EP. KPIs from production-ops with finance partnership. Vendor / crew master from the EPs and line producers who actually work with each vendor - this is the single most distributed prep job in the project.
- **Quarterly refresh cadence.** Calendar a 30-minute review every quarter where each owner refreshes their slice. The Brain only stays useful if the static data stays current. Vendor / crew master also gets event-triggered refresh when a vendor's situation changes (key creative leaves a production company, a post house gets acquired, a freelance DOP becomes signed elsewhere).
- **Mark sensitive content.** Some static data (agency financial structure, mark-up rules, EP compensation, bid-strategy decks, vendor cost benchmarks, talent rate history, production-team skills inventory) should be access-scoped to senior leadership. Tag accordingly so the Brain's retrieval respects the same permissions a human would.
- **Capture the implicit.** A lot of what makes the studio's production work win lives in senior EPs' and line producers' heads - "this director always promises a stunt second-unit day he never costs in," "this post house misses by a week on horror but nails comedy," "this composer needs three rounds, never two." The static data project is the right time to extract it through structured interviews and write it down. The Brain captures the tribal knowledge that would otherwise walk out the door with the next senior departure - a real risk in an industry with high freelance and rotating EP attrition.

---

**What This Means For You**

- **For the Head of Production / Executive Producer**: this is where your competitive moat lives. Every agency has the same Showbiz template; few have a documented playbook, written KPIs, explicit specialisation profiles, and a vendor / crew master with qualitative track-record memory that survives senior departures. Static data is the part of the Brain competitors can't easily replicate.
- **For Senior Line Producers and Post Supervisors**: your decades of vendor-and-crew pattern recognition need to land in this corpus, especially the vendor / crew master. The Brain becomes a force multiplier only if your tribal knowledge is captured here. Block 8 - 12 hours over 6 weeks for interviews.
- **For the Head of Studio Operations / IT**: this is mostly a content-management project, not a tech project. The Brain reads what you give it; the work is collecting, structuring, organising. Get the folder hierarchy right and the rest is easier.
- **For Newer Producers and Coordinators**: when the Brain is live, the playbook and vendor / crew master are where onboarding accelerates. The 4 - 8 weeks of ramping by reading old bids and shadowing EPs collapses into a queryable knowledge base.

---

**Apply It**

Pick the category owners today - agency info, production profiles, playbook, KPIs, and the vendor / crew master leads (typically the senior EPs and line producers, one per discipline). Block calendar time over the next 6 weeks for the structured interviews and content collection. Prioritise the vendor / crew master for the studio's top 100 - 200 most-worked vendors first - the long tail can come later. By the end of week 6, the studio should have a static-data corpus the Brain can ingest. Lesson 4 (Dynamic Data) covers the larger but lower-value-per-record dynamic corpus.
