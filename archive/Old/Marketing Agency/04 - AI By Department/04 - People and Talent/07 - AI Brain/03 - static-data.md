**Overview**

Static data is the foundation layer of the People & Talent Brain - the slow-changing context that grounds every answer the Brain produces. Where dynamic data (lesson 4) tells the Brain what's happening across active pipelines, reviews, and freelancer bookings, static data tells it who the agency is, how it staffs and grows people, what the dept measures, and what good looks like. Without this layer the Brain produces fluent but generic HR answers; with it, every output is filtered through the agency's specific role-family ladders, comp philosophy, performance rubrics, and the team's actual specialisations.

---

**What Static Data Covers For People & Talent**

The static data corpus has four categories:

- **Agency information.** Office locations, leadership and dept-head bios, agency positioning (full-service vs creative-led vs digital-first vs content studio vs production-led), capabilities by discipline, client roster and category mix, headcount history, attrition history, agency POV on people topics (DEI commitment, flexible working stance, parental leave philosophy, freelancer vs FTE mix). The identity layer - the Brain uses it to answer "what does our hiring story look like to a senior creative we're trying to close" and "how do we compare to peer agencies on retention."
- **People & Talent team profiles and specialisations.** Each HRBP, recruiter, L\&D lead, and People-ops staffer - their dept coverage (creative, strategy, account, production, tech, finance), role-family expertise, tenure, languages, location, and any specialisation (executive search, freelancer ops, immigration, comp benchmarking). Makes the Brain useful for "who should staff the search for a new ECD" and "who owns the Berlin office's HR coverage."
- **People & Talent playbook.** The agency's standard processes - how job specs are written and approved, how interview loops are structured by role family, how reference checks run, how offer letters are constructed, how onboarding runs by discipline, how performance reviews and calibrations work, how comp adjustments are approved, how PIPs are managed, how offboarding and exit interviews run, how freelancer engagement is set up and renewed. Keeps the Brain's recommendations consistent with how the agency actually operates.
- **People & Talent KPIs.** What the dept measures and the targets. Examples: time-to-hire by role family, offer-acceptance rate by source channel, regrettable attrition by dept and tenure band, engagement-survey participation rate and eNPS, freelancer-to-FTE conversion rate, internal-mobility rate, promotion rate by demographic slice, cost-per-hire by role family, performance-review completion rate, manager-effectiveness score range. The Brain uses these to interpret data through the lens of what good looks like for this team.

A fifth dimension specific to People & Talent in an agency context: **role-family ladders and comp philosophy.** Documented career paths for each discipline (creative, strategy, account, production, design, motion, copy, data, technology, finance, operations) with leveling rubrics, expected scope at each level, comp band for each level by geo, and the agency's stated philosophy on internal versus external comparators, pay transparency, and parity reviews. This is the most queried per-record static content in the Brain because every offer, promotion, and retention conversation is benchmarked against it.

---

**Why Static Data Goes First**

Static data is the most concentrated value-per-effort in the entire Brain corpus. Three reasons:

- **It is small in volume.** The agency info, team profiles, playbook, KPIs, and the role-family ladders and comp bands fit in 200 - 500 documents. By contrast, dynamic data (candidates, reviews, exit interviews, freelancer bookings) runs into tens of thousands of records.
- **It changes slowly.** Quarterly refresh is sufficient for most of it. Comp bands rebench semi-annually or annually depending on market. Policy library updates on event triggers (regulation change, parental leave revision, flexible-working policy update).
- **It grounds everything else.** When the Brain retrieves dynamic data to answer a question, the static data is what tells it which interpretation lens to apply. Without static data the Brain produces answers that are factually correct but contextually wrong - "this candidate matches the spec" without knowing whether the level alignment is right, or "this comp ask is high" without knowing the band has moved 8% since the last cycle.

For these reasons, every Brain project should make static data the first ingestion target.

---

**How To Capture and Structure It**

For each category, the goal is to produce a clean, structured corpus the Brain can read:

- **Agency information.** One document per office, per leadership profile, per discipline capability, per agency POV doc. Standard structure: name, role, tenure, specialisation, biographical context. One drive folder the Brain can scan. Headcount and attrition history come as quarterly time-series exports from HRIS.
- **People & Talent team profiles.** One document per People & Talent staffer: role, dept coverage, role-family expertise, tenure, location. Update annually. Access-scoped to leadership and HR-ops since this corpus reveals dept structure and individual scope.
- **People & Talent playbook.** Standard process docs - job spec template, interview loop structure by role family, reference check protocol, offer letter template and approval workflow, onboarding checklist by discipline, performance review template and calibration protocol, comp adjustment workflow, PIP protocol, offboarding checklist, exit interview template, freelancer engagement template. Many agencies have these scattered across HR drives and HRBP email habits; the Brain project is the moment to consolidate.
- **KPIs.** A document per metric with target, current state, definition, data source, refresh frequency. Often the missing piece in agency HR functions - the metrics exist in HRIS dashboards but the definitions and targets aren't written down. Writing them down is the prep work.
- **Role-family ladders and comp philosophy.** A folder per discipline: leveling rubric (junior / mid / senior / lead / director / head of), expected scope at each level, comp band by geo refreshed semi-annually, internal vs external comparator philosophy, parity-review approach, pay-transparency stance by jurisdiction. The highest-value-per-effort slice of the entire Brain.

For all categories, the format matters less than the consistency. Markdown is the easiest format for LLM ingestion. The thing to avoid is content trapped inside slide decks or HRIS dashboards without metadata - the Brain can read what you give it but cannot interpret leveling rubrics or comp philosophy unless they are written down clearly somewhere.

---

**Best Practices**

- **Owner per category.** Agency info from the CPO or COO. Team profiles from People-ops with manager review. Playbook from the Head of People Operations or a senior HRBP. KPIs from People-ops in partnership with Finance. Role-family ladders and comp from the Head of Total Rewards (or the CPO directly in smaller agencies).
- **Quarterly refresh cadence.** Calendar a 30-minute review every quarter where each owner refreshes their slice. The Brain only stays useful if the static data stays current. Role-family ladders and comp bands get an event-triggered refresh on every rebench cycle.
- **Mark sensitive content.** Some static data (comp bands and ranges, leveling rubrics, agency attrition history, dept-level eNPS history, exec compensation philosophy) should be access-scoped tightly. Tag accordingly so the Brain's retrieval respects the same permissions a human would. The general principle: managers see their own dept's static data, HRBPs see their portfolio, the CPO sees all.
- **Capture the implicit.** A lot of what makes the agency's People & Talent function work lives in senior HRBPs' and the CPO's heads - "this dept head always pushes back on early-career comp asks," "this office's local market doesn't accept the agency's standard offer letter language," "this CD won't sign off on a hire who didn't go through a portfolio review with him personally." The static data project is the right time to extract it through structured interviews and write it down. The Brain captures the tribal knowledge that would otherwise walk out the door when a senior HRBP or the CPO rotates - a real risk in an industry with 20 - 25% annual HR-function turnover at this level.

---

**What This Means For You**

- **For the CPO / Head of People**: this is where your competitive moat lives. Every agency runs the same ATS and HRIS; few have documented role-family ladders, written comp philosophy, explicit KPIs, and per-discipline leveling rubrics that survive senior HR departures. Static data is the part of the Brain competitors cannot easily replicate.
- **For HRBPs and Senior Recruiters**: your years of judgement on what each level means, how each dept hires, and how the agency closes senior people need to land in this corpus, especially the role-family ladders. The Brain becomes a force multiplier only if your tribal knowledge is captured here. Block 6 - 10 hours over 6 weeks for interviews.
- **For the Head of HR Operations / IT**: this is mostly a content-management project, not a tech project. The Brain reads what you give it; the work is collecting, structuring, organising. Get the folder hierarchy right (and the sensitivity tags right at folder level) and the rest is easier.
- **For Hiring Managers and Dept Heads**: when the Brain is live, the role-family ladders and the playbook are where consistency comes from. The conversations about "is this a senior or a lead" stop being subjective when the rubric is documented and queryable.

---

**Apply It**

Pick the category owners today - agency info, People & Talent profiles, playbook, KPIs, and the role-family ladder owner per discipline. Block calendar time over the next 6 weeks for the structured interviews and content collection. Prioritise the role-family ladders and comp bands for the agency's largest disciplines first (typically creative, account, and production). By the end of week 6, the dept should have a static-data corpus the Brain can ingest. Lesson 4 (Dynamic Data) covers the larger but lower-value-per-record dynamic corpus.
