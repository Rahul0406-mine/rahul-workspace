**Overview**

Static data is the foundation layer of the Studio Operations Brain - the slow-changing context that grounds every answer the Brain produces. Where dynamic data (lesson 4) tells the Brain what is happening across active jobs, static data tells it who the agency is, how the studio actually operates, what the dept measures and what good looks like, who is on the team and what each person can do, what the freelancer and vendor roster looks like and on what terms, and what the agency's actual cost model is. Without this layer the Brain produces fluent but generic operational answers; with it, every output is filtered through the agency's specific structure, the studio's playbook, the team's specialisations, the freelancer and vendor terms, and the real cost-to-deliver patterns.

---

**What Static Data Covers For Studio Operations**

The static data corpus has four categories:

- **Agency information.** Office locations, leadership and Head of Studio bios, agency positioning (full-service vs creative-led vs production-heavy vs digital-first), discipline capability (in-house edit / motion / mix / colour / VFX versus partner-dependent), client roster and category mix, equipment inventory and software estate, studio facilities (edit suites, sound stages, colour bays). The identity layer - the Brain uses it to answer "do we have the in-house capacity to deliver this in-house or do we need to scope external post?" and "what facility constraints apply this quarter?"
- **Studio team profiles and specialisations.** Each studio team member's discipline (Producer, Coordinator, Editor, Motion, Colourist, Sound, Mix, VFX), category strengths (broadcast, social, content, experiential, audio, gaming), tooling fluency (Avid, Premiere, Resolve, Flame, Pro Tools, After Effects, Cinema 4D, Unreal), seniority, day rate equivalent, project history, and any specialisation. Makes the Brain useful for "which producer has run a campaign of this shape before?" and "who do we put on this brief?"
- **Studio operations playbook.** The studio's standard processes - how traffic meetings run, how capacity is calculated, how jobs are booked and re-booked, how freelancer onboarding works (rate-card sign-off, contract issuance, IR35 / 1099 / Pty Ltd compliance, NDA, kit pickup), how vendors are evaluated and scorecard-reviewed, how the post pipeline runs (handoff, review cycles, version control, delivery specs), how job-cost reporting is run, how producer debriefs are captured. Keeps the Brain's recommendations consistent with how the studio actually operates.
- **Studio KPIs.** What the dept measures and the targets. Examples: studio utilisation by discipline, freelancer-to-staff ratio, on-time delivery rate, in-house rework hours per job, post-vendor drift rate, quoted-versus-actual cost-to-deliver, freelancer payment cycle time, vendor invoice cycle time, capacity-forecast accuracy 4 weeks out. The Brain uses these to interpret data through the lens of what good looks like for this team.

A fifth dimension specific to Studio Operations: **freelancer rate cards and vendor master service agreements.** For each active freelancer and post house, a curated bundle of day or project rate, kill fee terms, contract type (1099 / Pty Ltd / IR35 / PAYE / direct invoice), client conflicts, past project record, on-time and rework history, producer scorecard notes, NDA status, payment terms, certification status. For vendors: discipline, capability, rate card, on-time and rework history, technical specs they can handle, geographic limitations, finance terms. This is the most sensitive and highest-value-per-record static content in the Brain because every staffing and vendor-selection query benchmarks against it. Access-scope strictly.

---

**Why Static Data Goes First**

Static data is the most concentrated value-per-effort in the entire Brain corpus. Three reasons:

- **It is small in volume.** The agency info, studio profiles, playbook, KPIs, and the curated freelancer and vendor records for the top 150 - 300 freelancers and 30 - 60 vendors fit in 500 - 1,200 documents. By contrast, dynamic data (bookings, time entries, post pipelines, traffic chatter) runs into hundreds of thousands of records.
- **It changes slowly.** Quarterly refresh is sufficient for most of it. Freelancer rate cards refresh on contract renewal (typically annually). Vendor master service agreements refresh on the renewal cadence (1 - 3 years).
- **It grounds everything else.** When the Brain retrieves dynamic data to answer a question, the static data is what tells it which interpretation lens to apply. Without static data the Brain produces answers that are factually correct but contextually wrong - "this freelancer is available next week" without knowing whether their day rate is in scope for this client's budget, what client conflicts they carry, or what their on-time history looks like.

For these reasons, every Brain project should make static data the first ingestion target.

---

**How To Capture and Structure It**

For each category, the goal is to produce a clean, structured corpus the Brain can read:

- **Agency information.** One document per office, per leadership profile, per discipline capability, per facility, per equipment class. Standard structure: name, role, tenure, specialisation, kit list, facility constraints. One drive folder the Brain can scan.
- **Studio team profiles.** One document per team member: discipline, tenure, category strengths, tool fluency, project highlights, day rate equivalent, freelance status if applicable. Update annually. Worth flagging: this corpus is sensitive (effectively a skills inventory plus cost data) and should be access-scoped to studio leadership, HR, and finance.
- **Studio operations playbook.** Standard process docs - traffic meeting structure, capacity calculation method, freelancer onboarding checklist, vendor evaluation rubric, post-pipeline runbook with delivery specs, job-cost reporting template, producer debrief template. Many studios have these scattered across producer Notion docs and onboarding emails; the Brain project is the moment to consolidate.
- **KPIs.** A document per metric with target, current state, definition, data source, refresh frequency. Often the missing piece - studio metrics live in finance dashboards and traffic-system reports but are not interpreted through one operations lens. Writing them down is the prep work.
- **Freelancer rate cards and vendor master service agreements.** One record per freelancer with discipline, day or project rate, contract type, conflicts, past projects, on-time and rework history, producer notes, NDA / contract status, payment terms. One record per vendor with discipline, capability, rate card, on-time and rework history, technical specs, geographic and finance terms. The highest-value-per-effort slice of the entire Brain. Stored with strict access tags - studio leadership and finance only for the rate fields, broader for the capability and on-time history fields.

For all categories, the format matters less than the consistency. Markdown is the easiest format for LLM ingestion. PDFs are fine for vendor master service agreements. The thing to avoid is content trapped inside producer-personal spreadsheets - the Brain can read what is in the drive but cannot interpret a producer's private "scorecard.xlsx" they keep on their desktop. Centralise the source of truth as part of the prep.

---

**Best Practices**

- **Owner per category.** Agency info from the Head of Studio or operations director. Studio profiles from a studio operations lead with HR review. Playbook from the studio operations lead or senior producer. KPIs from studio operations and finance partnership. Freelancer and vendor records from the studio operations lead with finance review.
- **Quarterly refresh cadence.** Calendar a 30-minute review every quarter where each owner refreshes their slice. The Brain only stays useful if the static data stays current. Freelancer rate cards also get an event-triggered refresh on contract renewal; vendor master service agreements on the renewal cadence.
- **Mark sensitive content.** Freelancer rate-card data, individual day-rate equivalents, vendor pricing terms, studio team utilisation, agency facility cost data - all should be access-scoped to studio leadership, HR, or finance. Tag accordingly so the Brain's retrieval respects the same permissions a human would.
- **Capture the implicit.** A lot of what makes studio operations work lives in senior producers' and traffic managers' heads - "this freelancer is technically great but is a nightmare on client calls so we never use them on accounts where the client joins reviews," "this post house quotes low but always invoices 15% over because their producer adds discovery hours," "this client always under-scopes their post timeline and we should pad accordingly." The static data project is the right time to extract it through structured interviews and write it down. The Brain captures the tribal knowledge that would otherwise walk out the door when senior producers leave - a real risk in an industry with high producer churn.

---

**What This Means For You**

- **For the Head of Studio / Studio Director**: this is where the studio's competitive moat lives. Every agency has access to the same freelancer pool and the same post houses; few have a documented playbook, written KPIs, explicit specialisation profiles, and a structured freelancer-and-vendor scorecard that survives senior departures. Static data is the part of the Brain competitors cannot easily replicate.
- **For the Traffic Manager / Resource Manager / Senior Producers**: your decades of operational pattern recognition need to land in this corpus, especially the freelancer and vendor scorecards and the per-client cost-pattern notes. The Brain becomes a force multiplier only if your tribal knowledge is captured here. Block 8 - 12 hours over 6 weeks for interviews.
- **For Finance and HR**: this is where you partner on the sensitive slices. Rate-card scoping, utilisation access tiers, contractor compliance flag handling - your sign-off matters before any of this lands in the Brain.
- **For the Studio Operations Lead / IT**: this is mostly a content-management project, not a tech project. The Brain reads what you give it; the work is collecting, structuring, organising. Get the folder hierarchy and access-tag scheme right and the rest is easier.
- **For Newer Producers, Coordinators and Freelancers**: when the Brain is live, the playbook and the (access-appropriate slice of the) freelancer and vendor scorecards are where onboarding accelerates. The 4 - 8 weeks of asking colleagues "who do we use for X" collapses into a queryable knowledge base.

---

**Apply It**

Pick the category owners today - agency info, studio profiles, playbook, KPIs, and one owner for the freelancer and vendor roster consolidation. Block calendar time over the next 6 weeks for the structured interviews and content collection. Prioritise the freelancer and vendor scorecards because they are the highest-value-per-effort static content. By the end of week 6, the studio should have a static-data corpus the Brain can ingest. Lesson 4 (Dynamic Data) covers the larger but lower-value-per-record dynamic corpus.
