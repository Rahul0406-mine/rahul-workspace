**Overview**

The Production & Studio Brain is only as good as what it has read. When the Head of Production says "by the end of the 4-8 week prep window we will have ingested the dept's data," every line producer and senior EP needs a concrete picture of what that means. Which Workamajig export. Which Showbiz file format. Which Frame.io threads. Which Otter transcripts. Who owns each. How often each refreshes. This lesson is the concrete inventory. The Building the Production & Studio Brain lesson covers the overall commitment; this is one layer deeper. For the retrieval design on top of the data, see the by-department view RAG architecture lesson. For the workflow examples the data enables, see the Example Production & Studio Brain Workflows lesson in the by-department view.

---

**How To Read This Inventory**

For each data source, this lesson names five things:

- **The named tool.** What software the data lives in today.
- **The export or connector pattern.** API, native export, drive sync, transcript push.
- **The owner role.** The named role inside Production who owns ingest and quality. Almost always a Production role, not IT.
- **Refresh cadence.** How often the Brain re-reads or receives the source.
- **Sensitivity tag.** General, leadership-only, union-sensitive, talent-confidential, client-confidential, financial-sensitive. The retriever filters on this tag at query time so a junior coordinator's prompt cannot surface a talent's SAG-AFTRA rate. The RAG architecture lesson in the by-department view covers the enforcement.

The Sub Agents reading this corpus are dept-scoped. Phase 1 Co-Pilot Sub Agents (Bid Drafter, Call Sheet Generator, PPM Summariser) start reaching in the day the Brain goes live. Phase 2 Brain-reading Sub Agents (Bid Baseline, Vendor Recommendation, Overage Risk, Post-Shoot Knowledge Extraction, Reconciliation Pattern Mining) are built specifically to lean on it.

---

**Operational Spine: Job And Project Management**

This is the metadata layer that connects everything else. If it is wrong (job numbers drifted, EP-of-record not captured), retrieval quality degrades across every workflow.

- **Workamajig.** Job records, client codes, EP and line producer of record, status, milestone dates, budget approvals, mark-up structure. Owner: production-ops lead. Refresh: nightly delta plus on-demand. Sensitivity: leadership-only for budget and mark-up fields, general for job structure.
- **Asana, Monday, or Trello.** Task structure, assigned producers, dependencies, status flags, dailies and edit-review milestones. Owner: senior line producer per job. Refresh: hourly. Sensitivity: general inside dept.
- **Float, Toggl, or Harvest.** Crew utilisation, time tracking by job, freelancer day commitments. Owner: production-ops lead. Refresh: nightly. Sensitivity: leadership-only.

---

**Budgeting And Reconciliation: The Financial Spine**

The highest-value-per-effort slice of the entire corpus.

- **Showbiz Budgeting and Hot Budget.** Bid templates, reconciled actuals, line-item bid vs actual, contingency draws, vendor cost breakdown. Native exports into the ingest pipeline. Owner: head of production with senior line producer review. Refresh: on bid lock, on reconciliation, plus quarterly archive re-export. Sensitivity: financial-sensitive and client-confidential. Filtered against the user's client access list at retrieval.
- **Mediaocean Prisma.** Spend authorisation, IO ties to production. Owner: production-ops with media-finance partnership. Refresh: weekly. Sensitivity: financial-sensitive.
- **Pitchly.** Structured bid components, reusable assertions, vendor structured data. Owner: head of new business or head of production. Refresh: on update. Sensitivity: leadership-only.

Studios with reconciled budgets across two systems (post-merger or post-migration) need to reconcile the spine first. The Brain cannot tell you the overage pattern on $400K-$800K TVC work if half the archive is in old Showbiz files no one has exported.

---

**Creative And Review Tools: The Qualitative Layer**

Where the studio's qualitative judgement lives.

- **Frame.io.** Review threads, client comments, version history, approval flags, revision counts, post-house turnaround. Owner: post supervisor per job, EP for archive policy. Refresh: nightly delta. Sensitivity: client-confidential.
- **Adobe Creative Cloud project metadata (Premiere, After Effects, Photoshop, Illustrator).** Project structure, edit version history, finishing master notes. Owner: head of studio. Refresh: weekly. Sensitivity: client-confidential.
- **Figma.** Storyboard, animatic, and design-system reference relevant to in-house studio. Owner: head of studio. Refresh: nightly delta. Sensitivity: client-confidential.

Frame.io review threads carry the "why" behind every revision and are the single biggest qualitative signal for the Post-Shoot Knowledge Extraction Sub Agent (see the Example Production & Studio Brain Workflows lesson in the by-department view).

---

**Voice And Meeting Capture: The Reasoning Layer**

Without this, the Brain knows what happened but not why.

- **Otter, Granola, Read, Fireflies.** PPM, shoot-day debrief, post review, wrap-meeting, and vendor post-mortem transcripts. Owner: line producer of record per meeting. Refresh: same-day. Sensitivity: client-confidential, sometimes union-sensitive.
- **Loom.** Recorded walkthroughs of edits, reference reel commentary, EP-to-line-producer briefings. Owner: EP per recording. Refresh: same-day. Sensitivity: general inside dept.
- **Slack / Teams archives.** Job channels, vendor channels, on-set group chats. Owner: production-ops lead with channel-by-channel scoping. Refresh: hourly. Sensitivity: client-confidential for client-channel, general for internal.

The reasoning layer catches the variance before it lands in reconciliation. A producer texts "DOP is calling out an extra grip day, not yet costed" at 9:42pm on a shoot day. That message, ingested into the Brain, surfaces the overage risk three days before it hits Showbiz.

---

**Vendor, Crew, And Talent Records: The Casting Spine**

The highest-value-per-effort static content in the corpus.

- **The dept's vendor and crew master (often Notion, Pitchly, or a custom database).** Production companies, post houses, music supervisors, casting directors, location services, freelance directors, DOPs, editors, colorists, sound designers, composers. Rate cards, EP qualitative notes, per-client approve/kill history, on-time and on-budget track record. Owner: senior EP for qualitative notes, line producer of record for last-job updates. Refresh: on every wrap plus quarterly EP review. Sensitivity: leadership-only for rate cards and qualitative notes.
- **Tagger and Aspire.** Talent rosters, performance and brand-fit data, rate history. Owner: PR director or head of new business. Refresh: weekly. Sensitivity: talent-confidential.
- **Cision and Muck Rack.** Earned-media context that informs PR-led production. Owner: PR director. Refresh: weekly. Sensitivity: general.
- **Director representation rosters (Smuggler, Anonymous Content, Stink, Pulse, Caviar, Park Pictures).** Public roster plus the dept's qualitative notes. Owner: senior EP. Sensitivity: general for public, leadership-only for qualitative.

The vendor and crew master is the corpus most senior EPs hold in their heads. Structured interviews to extract it are the highest-value prep work in the entire project.

---

**Audience And Brand-Safety Listening**

- **Brandwatch, Sprinklr, Sprout Social, Hootsuite.** Social listening relevant to a campaign's launch context, audience-sentiment signals that inform talent and creative direction. Owner: head of strategy or PR director. Refresh: weekly. Sensitivity: client-confidential.
- **Google Ads, Meta Ads Manager, LinkedIn Campaign Manager, TikTok Ads.** Performance data on previously-produced creative, which feeds back into what the studio should produce next. Owner: media director. Refresh: weekly. Sensitivity: client-confidential.

These are not core on day one. They become valuable in waves two and three as the studio asks the Brain how its last 18 months of produced creative actually performed.

---

**External And Compliance Streams**

These keep the Brain current on the regulatory and union surface.

- **ASA (UK Advertising Standards Authority) bulletins.** Owner: head of new business or legal liaison. Refresh: weekly. Sensitivity: general.
- **FTC Endorsement Guides updates.** Owner: legal liaison. Refresh: monthly. Sensitivity: general.
- **SAG-AFTRA, ACTRA, PACT, Equity bulletins.** Owner: senior EP with union experience. Refresh: monthly plus event-triggered on agreement updates. Sensitivity: general for public, leadership-only for the dept's response policy.
- **IAB, AdChoices, CARU, COPPA, BBB National Programs.** Owner: legal liaison. Refresh: monthly. Sensitivity: general.
- **GDPR, UK GDPR, CCPA, EU AI Act guidance.** Owner: legal liaison with head of studio review. Refresh: quarterly plus event-triggered. Sensitivity: general for public, leadership-only for the agency's interpretation memos.

The EU AI Act matters because generative artefacts produced by the studio fall under its scope. The dept's policy on generative work and the Brain's awareness of current rules need to track each other.

---

**Static Reference: The Studio's Own Playbook**

Easy to forget and easy to undervalue.

- **Production playbook documents.** Bid template logic, PPM agenda, shoot-report template, post handover checklist, clearance and music-licensing routing, reconciliation procedure, on-set health and safety. Owner: head of production. Refresh: quarterly. Sensitivity: general inside dept.
- **Production team profiles.** Each producer's discipline strengths, budget-band experience, category strengths, notable jobs. Owner: head of people with head of production. Refresh: annual. Sensitivity: leadership-only.
- **Production KPI definitions.** Bid-to-actual variance, schedule variance, overage rate, post turnaround, crew utilisation, in-house cost per asset, client CSAT. Owner: production-ops lead with CFO partnership. Refresh: quarterly. Sensitivity: leadership-only.

---

**What This Means For You**

- **For the Head of Production / Executive Producer.** Walk this inventory the day the prep window opens. Assign an owner to every line. Anything without a named owner does not get ingested.
- **For the Head of Studio Operations.** Sequence in waves. Wave one: operational spine, budgeting, vendor and crew master, transcripts, Frame.io. Wave two: Slack/Teams archives, Adobe metadata, listening data. Wave three: external bulletins and playbook.
- **For Senior Line Producers and Post Supervisors.** Your vendor and crew master notes are the single most valuable content the Brain can hold. Carve out the structured-interview time when asked.
- **For Junior Producers and Production Coordinators.** The PPM transcripts in Otter and Granola, the Frame.io review threads, and the Workamajig metadata you keep clean are direct inputs. The discipline matters.
- **For the AI Champion.** Hold sensitivity tagging accountable. A general tag on financial-sensitive content is the leak that ends an account.
- **For the CFO / Finance Director.** Sign off on the Showbiz and Hot Budget connector scope with the head of production before the data moves.

---

**Apply It**

Take this inventory into the prep-window planning meeting. For every named source, write the owner's name in the margin. Sources without a clear owner are the gaps the meeting has to close before connectors get built. Prioritise the wave-one list (operational spine, budgeting and reconciliation, vendor and crew master, transcripts, Frame.io) and target it for the first 4 weeks. Remaining waves follow after the first cut is tested against the workflow shortlist in the Example Production & Studio Brain Workflows lesson in the by-department view.
