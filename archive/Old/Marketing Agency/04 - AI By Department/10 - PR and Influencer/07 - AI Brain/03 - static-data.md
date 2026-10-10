**Overview**

Static data is the foundation layer of the PR & Influencer Brain - the slow-changing context that grounds every answer the Brain produces. Where dynamic data (lesson 4) tells the Brain what is happening across active pitches, partnerships, and coverage, static data tells it who the agency is, what each client's messaging actually is, how the dept measures success, and what good looks like for PR and influencer work. Without this layer the Brain produces fluent but generic answers; with it, every output is filtered through the agency's specific positioning, each client's approved messaging house, the dept's craft standards, and the team's actual relationships and specialisations.

---

**What Static Data Covers For PR & Influencer**

The static data corpus has four categories:

- **Agency information.** Office locations, leadership and senior partner bios, agency positioning (consumer PR vs corporate / B2B vs influencer-led vs crisis specialist), capabilities by discipline, client roster and category mix, awards history (Sabres, PRWeek, Cannes PR / Social & Influencer, Effies), agency POV documents. The identity layer - the Brain uses it to answer "is this story angle in our wheelhouse?"
- **Publicist and influencer-manager profiles and specialisations.** Each team member's discipline (senior publicist, account director, influencer manager, talent lead, crisis specialist), category strengths (consumer tech, beauty, finance, healthcare, automotive, food and beverage, entertainment), media relationships by outlet tier, influencer-roster relationships, languages, geographies. Makes the Brain useful for "which publicist has the deepest WSJ relationships for an enterprise launch?"
- **PR & Influencer playbook.** Standard processes - how pitches are written and approved, how media lists are built and tiered, how embargoes are run, how crisis war rooms are convened, how statements move from drafting to legal review to release, how influencer partnerships are scoped and contracted, how FTC #ad disclosure is enforced, how post-campaign measurement is reported.
- **PR & Influencer KPIs.** What the dept measures and the targets. Pitch-to-response rate by tier, pitch-to-coverage conversion rate, share of voice movement, sentiment trend, message pull-through rate in earned coverage, influencer cost per engagement, cost per acquisition (where pixels are wired), creator repeat rate, contract close cycle time, crisis response time to first statement, on-message rate in earned coverage.

A fifth dimension specific to PR & Influencer: **per-client messaging houses, crisis playbooks, and approved-spokesperson lists.** For each active client, a curated bundle of approved messaging, holding statements for foreseeable scenarios, spokesperson roster with quotes and bios, no-comment policies, regulator-sensitive topics, embargo conventions, and prior crisis archive. This is the most valuable per-effort static content in the Brain because every pitch, statement, and reactive response is benchmarked against it.

---

**Why Static Data Goes First**

Static data is the most concentrated value-per-effort in the entire Brain corpus. Three reasons:

- **It is small in volume.** The agency info, publicist and influencer-manager profiles, playbook, KPIs, and the curated messaging houses for the top 15 - 25 clients fit in 200 - 600 documents. By contrast, dynamic data (pitches, coverage, social listening, influencer activity) runs into hundreds of thousands of records.
- **It changes slowly.** Quarterly refresh is sufficient for most of it. Per-client messaging houses update on the client's brand or comms-strategy refresh (typically 12 - 36 months), with minor updates triggered by campaign launches or executive changes. Crisis playbooks are updated post-incident.
- **It grounds everything else.** When the Brain retrieves dynamic data to answer a question, the static data is what tells it which interpretation lens to apply. Without static data the Brain produces answers that are factually accurate but contextually wrong - "this statement reads well" without knowing whether the client's general counsel would actually approve that phrasing, or what the CEO has historically refused to say on the record.

For these reasons, every Brain project should make static data the first ingestion target.

---

**How To Capture and Structure It**

For each category, the goal is to produce a clean, structured corpus the Brain can read:

- **Agency information.** One document per office, per leadership profile, per discipline capability, per agency POV doc. Standard structure: name, role, tenure, specialisation, awards, media-relationship summary where relevant.
- **Publicist and influencer-manager profiles.** One document per team member: discipline, tenure, category strengths, media and influencer relationships, languages, geographies, project highlights. Update annually. This corpus is sensitive (a relationship inventory) and should be access-scoped to senior leadership.
- **PR & Influencer playbook.** Pitch template and approval checklist, media-list tiering rules, embargo protocol, war-room convening protocol, statement-drafting and legal-review routing, influencer contract template, FTC disclosure enforcement, post-campaign measurement template.
- **KPIs.** A document per metric with target, current state, definition, data source, refresh frequency. Often the missing piece - vanity metrics (impressions, AVE) get reported while genuine outcome metrics (message pull-through, share of voice, sell-through) live in scattered dashboards.
- **Per-client messaging houses, crisis playbooks, approved-spokesperson lists.** A folder per active client: messaging house, holding statements for foreseeable scenarios, spokesperson roster, no-comment policies, regulator-sensitive topics, embargo conventions, past crisis archive with after-action reviews. The highest-value-per-effort slice.

For all categories, the format matters less than the consistency. Markdown is the easiest format for LLM ingestion. PDFs are fine for messaging houses and brand documents. The thing to avoid is reasoning trapped inside finished pitch decks or crisis post-mortems without metadata - the Brain can read decks but cannot interpret why a statement was approved or rejected unless the reasoning is captured somewhere else (transcripts, the playbook's decision-rationale doc).

---

**Best Practices**

- **Owner per category.** Agency info from the Head of PR or Managing Partner. Publicist and influencer-manager profiles from a PR-ops lead with manager review. Playbook from the COO of comms or a senior account director. KPIs from PR-ops or measurement partnership. Per-client messaging houses from the senior lead on each account; crisis playbooks from the crisis specialist or partner-in-charge.
- **Quarterly refresh cadence.** Calendar a 30-minute review every quarter where each owner refreshes their slice. The Brain only stays useful if the static data stays current. Per-client messaging houses also get an event-triggered refresh on client rebrand, CEO change, regulatory shift, or post-crisis update. Crisis playbooks get refreshed post-incident.
- **Mark sensitive content.** Some static data (agency financials, senior partner compensation, new-business pitch strategy decks, the publicist relationship inventory, the talent-roster economics) should be access-scoped to senior leadership. Crisis playbooks for sensitive sectors (pharma adverse events, financial services restatements, public-sector incidents) often need partner-only access. Tag accordingly so the Brain's retrieval respects the same permissions a human would.
- **Capture the implicit.** A lot of what makes PR & Influencer work effective lives in senior publicists' and influencer leads' heads - "this CMO will not approve any statement that uses the word 'unfortunately'," "this WSJ reporter only runs stories with a CFO quote, not a CMO quote," "this beauty creator over-promises on delivery and always renegotiates rates two weeks before launch." The static data project is the right time to extract it through structured interviews and write it down. The Brain captures the relationship knowledge that would otherwise walk out the door with the next senior departure - a real risk in an industry with 20 - 30% annual senior attrition and high freelance churn.

---

**What This Means For You**

- **For the Head of PR / Head of Influencer**: this is where your competitive moat lives. Every agency has Cision and Muck Rack; few have a documented playbook, written KPIs, explicit publicist relationship inventory, and per-client messaging-and-crisis memory that survives senior departures. Static data is the part of the Brain competitors cannot easily replicate.
- **For Senior Publicists and Influencer Managers**: your decades of relationship knowledge need to land in this corpus, especially the per-client messaging houses and crisis playbooks. The Brain becomes a force multiplier only if your tribal knowledge is captured here. Block 8 - 12 hours over 6 weeks for interviews.
- **For the Head of PR Operations / IT**: this is mostly a content-management project, not a tech project. The Brain reads what you give it; the work is collecting, structuring, organising. Get the folder hierarchy right and the rest is easier.
- **For Newer Publicists and Influencer Coordinators**: when the Brain is live, the per-client messaging houses, the playbook, and the past crisis archive are where onboarding accelerates. The 4 - 8 weeks of ramping by reading old pitch threads and crisis decks collapses into a queryable knowledge base.

---

**Apply It**

Pick the category owners today - agency info, publicist and influencer-manager profiles, playbook, KPIs, and one owner per top-15 client (messaging house) and per top-10 crisis-sensitive client (crisis playbook). Block calendar time over the next 6 weeks for the structured interviews and content collection. Prioritise the messaging houses and crisis playbooks for the agency's top 5 - 8 revenue clients first. By the end of week 6, the agency should have a static-data corpus the Brain can ingest. Lesson 4 (Dynamic Data) covers the larger but lower-value-per-record dynamic corpus.
