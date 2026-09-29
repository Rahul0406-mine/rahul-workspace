**Overview**

Static data is the foundation layer of the New Business Brain - the slow-changing context that grounds every answer the Brain produces. Where dynamic data (lesson 4) tells the Brain what is happening across the active pipeline, static data tells it who the agency is, how the agency actually wins, what each pitch-team partner is good and bad at, what the new-business playbook looks like, and what good looks like for this dept. Without this layer the Brain produces fluent but generic pitch answers; with it, every output is filtered through the agency's specific positioning, each partner's actual strengths, the dept's pitch process, and the team's win history.

---

**What Static Data Covers For New Business & Pitching**

The static data corpus has four categories:

- **Agency information.** Office locations, leadership and CGO bios, agency positioning (full-service vs creative-led vs digital-first vs media-led vs integrated), capabilities by discipline, current client roster and category mix, awards history, agency POV documents, the founder story, the "why we exist" narrative used at the start of every chemistry meeting. The identity layer - the Brain uses it to answer "is this prospect a fit for the agency we actually are?" and "what does our credentials deck claim and is that still accurate?"
- **Pitch-team profiles and specialisations.** Each senior partner and lead pitcher's discipline, category strengths (fintech, healthcare, automotive, DTC, B2B, luxury, public sector, retail, QSR), pitch-room style (analytical vs charismatic vs craft-led), notable wins, notable losses, the prospects they have history with from prior agencies, and any specialisation. Makes the Brain useful for "which lead partner is the best fit for this prospect's CMO?" and "who do we staff this pitch with?"
- **New-business playbook.** The agency's standard pitch process - how RFPs are triaged (chase / decline / hybrid), how the chase committee runs, how chemistry meetings are designed, how the pitch team is assembled, how procurement Q\&A is handled, how pricing is built, how the final pitch is rehearsed, how debriefs are run, how losses are processed. Plus the agency's pricing principles, scope guardrails, and the explicit list of categories or work types the agency will and will not pursue. Keeps the Brain's recommendations consistent with how the agency actually operates.
- **New-business KPIs.** What the dept measures and the targets. Examples: hit rate by pitch type (overall, RFP-led, marketer-direct, chemistry-led, bake-off), average billings won per pitch, average time-from-first-touch-to-decision, conversion rate at each stage (qualified to RFP, RFP to chemistry, chemistry to final, final to win), retention at 12 / 24 / 36 months post-win, senior-partner hours per pitch, pitch-cost-to-win-billings ratio, average discount from pitched fee at signing, intermediary attribution (which search consultants drive which hit rates). The Brain uses these to interpret data through the lens of what good looks like for this team.

A fifth dimension specific to New Business & Pitching: **per-category pitch playbooks.** For each category the agency actively pursues (fintech, retail, FMCG, healthcare, automotive, B2B tech, luxury, public sector, DTC, etc.), a curated bundle of the agency's win narrative in that category, the past three to five pitches the agency ran (won and lost), the category-specific data points and stats that consistently land in chemistry, the procurement-Q\&A patterns that recur, the senior-partner combination that performs best, and the credentials examples that lead. This is the most valuable per-effort static content in the Brain because every pitch is benchmarked against it.

---

**Why Static Data Goes First**

Static data is the most concentrated value-per-effort in the entire Brain corpus. Three reasons:

- **It is small in volume.** The agency info, pitch-team profiles, playbook, KPIs, and the curated category playbooks for the top 8 - 12 categories the agency pursues fit in 150 - 400 documents. By contrast, dynamic data (CRM records, decks, transcripts, emails) runs into tens of thousands of records.
- **It changes slowly.** Quarterly refresh is sufficient for most of it. Pitch-team profiles update on partner changes; category playbooks update when the agency wins or loses a meaningful pitch in the category.
- **It grounds everything else.** When the Brain retrieves dynamic data to answer a question, the static data is what tells it which interpretation lens to apply. Without static data the Brain produces answers that are factually correct but contextually wrong - "we have pitched this category before" without knowing whether the partner who led those pitches still works at the agency, or whether the agency's positioning in that category has shifted since.

For these reasons, every Brain project should make static data the first ingestion target.

---

**How To Capture and Structure It**

For each category, the goal is to produce a clean, structured corpus the Brain can read:

- **Agency information.** One document per office, per leadership profile, per discipline capability, per agency POV doc, plus the canonical "what we do and why" deck used in chemistry openings. Standard structure: name, role, tenure, specialisation, awards, biographical context. One drive folder the Brain can scan.
- **Pitch-team profiles.** One document per senior partner and lead pitcher: discipline, tenure, category strengths and gaps, pitch-room style, prospect history from prior agencies (highly valuable for matching), notable wins with billings, notable losses with rationale, current allocation. Update quarterly. Worth flagging: this corpus is sensitive (effectively a senior-partner performance dossier) and should be access-scoped to the CGO, the new-business operations lead, and HR.
- **New-business playbook.** Standard process docs - RFP triage protocol, chase-committee structure, chemistry-meeting design template, pitch-team-staffing guide, procurement-Q\&A response standards, pricing build process, rehearsal cadence, debrief template, loss-processing protocol, decline-rationale documentation, and the explicit chase / decline criteria. Many agencies have these scattered across the CGO's email habits and individual partners' practices; the Brain project is the moment to consolidate.
- **KPIs.** A document per metric with target, current state, definition, data source, refresh frequency. Often the missing piece in new-business - the metrics exist in CRM dashboards but are not consolidated or interpreted across the function. Writing them down is the prep work.
- **Per-category pitch playbooks.** A folder per actively-pursued category: win narrative, three to five reference pitches, category-specific data points, procurement-Q\&A patterns recurring in that category, best-performing senior-partner combination, leading credentials examples, common kill reasons in losses. The highest-value-per-effort slice of the entire Brain.

For all categories, the format matters less than the consistency. Markdown is the easiest format for LLM ingestion. PDFs are fine for credentials and case studies. The thing to avoid is content trapped inside finished pitch decks without metadata - the Brain can read decks but cannot interpret why a route was chosen or why a pitch was lost unless the reasoning is captured somewhere else (transcripts, the playbook's debrief docs).

---

**Best Practices**

- **Owner per category.** Agency info from the CGO or Head of New Business. Pitch-team profiles from the new-business operations lead with CGO review. Playbook from the CGO or a senior pitch partner. KPIs from new-business operations or finance partnership. Per-category playbooks from the lead partner on each category.
- **Quarterly refresh cadence.** Calendar a 30-minute review every quarter where each owner refreshes their slice. The Brain only stays useful if the static data stays current. Per-category playbooks also get an event-triggered refresh when a category-shaping pitch is won or lost.
- **Mark sensitive content.** Some static data (pitch-team performance dossiers, pricing-discount history, decline-rationale records, the agency's chase / decline secret-sauce criteria) should be access-scoped to senior leadership only. Tag accordingly so the Brain's retrieval respects the same permissions a human would.
- **Capture the implicit.** A lot of what makes the agency's new-business work win lives in senior partners' and the CGO's heads - "this prospect's procurement always weights price 35% and we need to come in with a tiered fee structure," "search-consultant X always over-counts capability slides," "this category's CMOs respond to the founder story and not the case-study reel," "we lose this category whenever creative leads chemistry." The static data project is the right time to extract it through structured interviews and write it down. The Brain captures the tribal knowledge that would otherwise walk out the door with the next senior partner departure - a real risk in an industry with high senior-pitch-leader mobility.

---

**What This Means For You**

- **For the Chief Growth Officer / Head of New Business**: this is where your competitive moat lives. Every agency has the same credentials structure and the same award reels; few have a documented playbook, written KPIs, explicit pitch-team specialisation profiles, and per-category pattern memory that survives senior departures. Static data is the part of the Brain competitors cannot easily replicate.
- **For Pitch Partners and Senior Strategists**: your decades of pitch-pattern recognition need to land in this corpus, especially the per-category playbooks. The Brain becomes a force multiplier only if your tribal knowledge is captured here. Block 6 - 10 hours over 6 weeks for interviews.
- **For the New Business Operations Lead / IT**: this is mostly a content-management project, not a tech project. The Brain reads what you give it; the work is collecting, structuring, organising. Get the folder hierarchy right and the rest is easier.
- **For Newer New Business Team Members**: when the Brain is live, the per-category playbooks and the new-business playbook are where onboarding accelerates. The 3 - 6 months of ramping by sitting in pitches collapses into a queryable knowledge base. You still need to be in the pitches; the gap between "first pitch" and "useful in the pitch" closes.

---

**Apply It**

Pick the category owners today - agency info, pitch-team profiles, playbook, KPIs, and one owner per top-8 category. Block calendar time over the next 6 weeks for the structured interviews and content collection. Prioritise the per-category playbooks for the agency's top 3 - 5 highest-volume pursuit categories first. By the end of week 6, the agency should have a static-data corpus the Brain can ingest. Lesson 4 (Dynamic Data) covers the larger but lower-value-per-record dynamic corpus.
