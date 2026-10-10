**Overview**

Dynamic data is the live operational layer of the People & Talent Brain. Where static data (lesson 3) tells the Brain who the agency is and how it staffs and grows people, dynamic data tells the Brain what is happening across the dept right now - which requisitions are open, which candidates are mid-loop, which performance reviews landed this week, what the external talent market looks like today, what competitors just announced. Without dynamic data the Brain answers from history alone; with it, the Brain becomes a real-time People partner that surfaces what changed this morning and what it means for the hires, retention conversations, and freelancer staffing in flight.

---

**The Three Streams of Dynamic Data**

Dynamic data for a People & Talent Brain breaks into three streams:

- **Software integrations.** The continuous data flowing in from the tools the dept uses every day - ATS pipeline activity, HRIS changes, performance management entries, engagement survey waves, L\&D progress, freelancer roster updates, calendar entries for interview loops. This is the structured, machine-generated layer.
- **Meeting records.** Transcripts and summaries from intake meetings with hiring managers, candidate interviews where consent has been given, manager calibration meetings, performance review conversations, stay interviews, exit interviews, and freelancer debriefs. This is the unstructured, human-generated layer that captures the qualitative context the systems do not.
- **Internet research.** External signals the dept needs to stay current - talent-market reports, competitor hiring announcements, comp benchmarking updates, regulatory updates (NYC LL 144, Illinois AIVI, EU AI Act, EU Pay Transparency Directive, GDPR enforcement actions, state-level pay-range laws, ADA / EEOC guidance), agency-industry news (acquisitions, layoffs, leadership moves), professional-network signals (key creatives leaving competitors).

Each stream has its own capture pipeline, refresh cadence, and quality treatment. Below.

---

**Stream 1: Software Integrations**

The structured operational data, pulled continuously from the dept's daily tools:

- **ATS pipeline activity (Greenhouse, Lever, Ashby, Workable).** Requisitions opened, candidates added, stage transitions, interview feedback submitted, offers extended, accepted, declined, withdrawals, source channel attribution. Answers "which roles are stalling at offer," "which source channel is converting best for this discipline," "which interviewer is the bottleneck."
- **HRIS changes (BambooHR, HiBob, Rippling, Workday, Personio).** New hires, role changes, manager changes, comp adjustments, location changes, terminations, return-from-leave, contract-to-FTE conversions. Keeps the Brain's headcount and dept-structure understanding current to the day.
- **Performance management entries (Lattice, 15Five, Culture Amp, Leapsome).** Review submissions, goal updates, 1:1 notes where opt-in, calibration outcomes, promotion decisions. The highest-value-per-record qualitative stream because it captures manager judgement in writing.
- **Engagement survey waves (Culture Amp, Officevibe, Peakon).** Survey responses (aggregated where individual flags would identify, individual where opt-in or under HR-only access), eNPS trends, manager effectiveness scores, hot-spot dept flags. Run on the agency's survey cadence (monthly pulse, quarterly deep, annual).
- **L\&D progress (LinkedIn Learning, Workramp, Sana, Docebo, internal LMS).** Course completions, certifications, learning-pathway progress, onboarding-milestone completion. Underused but valuable for "who has completed manager training" or "which producers are certified on the new production workflow."
- **Freelancer roster updates.** New freelancers added, day-rate changes, recent project bookings, CD requester history, availability windows, contractor agreement status. Critical for an agency where freelancer spend is 15 - 35% of the talent base.
- **Calendar.** Interview slots, calibration sessions, exit-interview windows, stay interviews. Surfaces dept-wide patterns - which hiring managers are running back-to-back loops, which HRBP is over-allocated.

For each integration, the prep work is: API access (most modern HR tools have one), connector configuration through your platform, scope-of-data agreement (what the Brain reads vs ignores - critical for HRIS comp fields and engagement-survey individual data), and refresh frequency (lesson 6 covers cadences).

---

**Stream 2: Meeting Records**

The unstructured human layer. This is where some of the most valuable Brain content lives because it contains the reasoning behind hiring decisions, performance calls, retention conversations, and departures - context that never makes it into a structured field:

- **Intake meetings with hiring managers.** What the manager actually wants beyond the spec they wrote, what the must-haves vs nice-to-haves are, what the dept dynamics are, what previous bad hires looked like for them. Surfaces hiring-manager-specific patterns the spec never captures.
- **Candidate interviews (where consent given).** Captured under explicit candidate consent only - many jurisdictions require it (Illinois AIVI, Maryland, NYC LL 144 disclosure obligations). When captured, surfaces interviewer calibration patterns and reduces structured-feedback friction.
- **Manager calibration meetings.** How a cohort of managers calibrated performance ratings, promotion decisions, comp adjustments. Captures the reasoning behind every distribution outcome.
- **Performance review conversations.** Where opt-in or under HR-only access, transcripts of the conversation behind the written review. The richest source of "what is actually going on" with each employee.
- **Stay interviews.** Conversations with high-performers about what would keep them or push them out. Highest-value per minute because they predict regrettable attrition before it lands.
- **Exit interviews.** What departed employees said about why they left, what they liked, what they did not, what advice they would give the manager and the CPO. The highest-value-per-record content for retention pattern recognition because departed employees are the most candid voice the dept has.
- **Freelancer debriefs.** Conversations after project wrap with re-booked freelancers - what worked, what did not, what they would change about the agency engagement.

Capture mechanisms are mature in 2025 - 2026: Otter, Granola, Read, Fireflies, Zoom AI summaries, Microsoft Teams summaries. For People & Talent, two extra constraints apply: explicit consent is required from any non-employee (candidates, freelancers) before capture under most jurisdictions, and individual employee transcripts go into HR-only access folders, never broadly retrievable.

---

**Stream 3: Internet Research**

External signals the dept needs without an internal source:

- **Talent-market reports.** LinkedIn Talent Insights, Greenhouse benchmarks, IPA / 4As / Cannes industry surveys, AdAge salary surveys, Campaign / Adweek / Mumbrella industry pulse. Synthesises into market context for offer decisions and pipeline strategy.
- **Comp benchmarking updates.** Pave, Figures, Ravio, Mercer, agency-specific surveys. Most rebench quarterly or semi-annually. The Brain consumes the updates and surfaces band shifts to comp leads.
- **Competitor hiring announcements.** Senior hires at peer agencies (poaching signal both directions), leadership moves, freelancer-exclusivity deals. Useful for retention conversations and pipeline targeting.
- **Agency-industry news.** Acquisitions, layoffs, restructures, leadership departures. Affects pipeline supply ("layoffs at Agency X means a wave of senior creatives is back on market") and competitive intelligence ("Agency Y is restructuring - which clients are vulnerable").
- **Regulatory updates.** NYC LL 144 enforcement, Illinois AIVI updates, EU AI Act milestone enforcement on employment use cases, EU Pay Transparency Directive transposition by member state, state-level pay-range law expansions in the US, GDPR enforcement actions in HR, EEOC and OFCCP guidance shifts. Catches them so a missed update does not become a compliance incident.
- **Professional-network signals.** LinkedIn role changes for the agency's alumni, departed-employee landing patterns (where do people who leave go), endorsement signals on key creatives in the open market.

Capture pipelines: RSS feeds, purchased data subscriptions (Pave, LinkedIn Talent Insights), manual flagging by the People-ops lead or recruiter, web scraping with care for terms-of-service. Volume is lower than the other two streams; quality and recency are what matter.

---

**Best Practices for Dynamic Data**

- **Start with the two streams that pay back fastest.** For most agencies, software integrations (ATS + HRIS + performance management) and meeting records (intake meetings + exit interviews) are the highest value. Internet research comes in waves 2 - 3 of the rollout.
- **Set refresh cadences explicitly.** ATS activity refreshes hourly. HRIS changes daily (or event-driven for hires and terminations). Performance entries on submission. Engagement waves on completion. Freelancer roster daily. Calendar daily. Internet research weekly. Lesson 6 covers maintenance in detail.
- **Filter the noise.** Not every ATS activity matters (auto-status syncs, system-generated reminders). Not every HRIS change needs ingestion (cosmetic field updates). Not every meeting transcript needs ingestion (5-minute scheduling calls). Filter aggressively so the Brain's signal-to-noise ratio stays high.
- **Handle individual consent and sensitivity at ingest, not later.** Candidate and freelancer interview capture requires explicit consent and disclosure under multiple jurisdictions. Performance review and exit interview transcripts get HR-only access tags at ingest. Lesson 5 covers how this is enforced.
- **Plan for failure.** Connectors break. Transcripts fail to upload. ATS rate-limits hit during high-hiring weeks. Build monitoring so the People-ops lead knows when the Brain's freshness is degrading.

---

**What This Means For You**

- **For the CPO / Head of People**: dynamic data is where the Brain's operational value lives. The investment is mostly capture infrastructure - ATS / HRIS connector wiring, performance transcript pipelines, exit interview consistency. Once set up, the Brain stays current automatically.
- **For the Head of HR Operations / IT**: this is the heavier engineering part. Connector configuration, transcript pipelines with consent capture, access scoping per record, monitoring, refresh cadences. Individual-employee leakage is the highest-stakes failure mode - build access tags into ingest, not retrieval.
- **For HRBPs and Senior Recruiters**: get the team into the habit of routing intake meetings, calibration sessions, stay interviews, and exit interviews to the Brain folder under the right access tags. The agency's institutional retention learning depends on it.
- **For Hiring Managers and Dept Heads**: assume your intake meetings and calibration conversations are captured by the Brain under HR access. The Brain only sees what the HRBP would already see. Your candor in those conversations is what makes the Brain useful for future hires and reviews.

---

**Apply It**

Pick the two highest-value dynamic streams (ATS + HRIS, then intake meetings + exit interview transcripts) and stand up the capture pipelines. Set refresh cadences for each. Get explicit consent language into every candidate and freelancer-facing template before any non-employee transcripts go in. The Brain becomes operationally useful the day these pipelines run reliably. Lesson 5 (RAG Architecture) covers how the Brain retrieves from this data to answer questions.
