**Overview**

This lesson is the concrete data inventory the People & Talent Brain ingests at build time. Every entry names the tool, the export or connector pattern, the owner role, the refresh cadence, and the sensitivity tag the retriever uses for access tier filtering. The IC reading this should be able to list, by Friday, exactly what their agency needs to wire in. For the architectural background on chunking, embedding, and retrieval, see the RAG architecture lesson in the by-department view. For the strategic context on what changes when the Brain goes live, see the Building the People & Talent Brain lesson in the by-department view.

---

**Static Data: The Slow-Changing Foundation**

Static data is what the retriever cross-references on every query. Volume is small (200 to 500 documents). Value-per-document is the highest in the corpus. Refresh cadence is quarterly to semi-annual.

- **Agency information.** Office locations, leadership bios, positioning, capability by discipline, client roster, headcount and attrition history. Source: shared drive plus HRIS export. Owner: COO or Chief of Staff. Refresh: quarterly. Sensitivity: public for most, confidential for headcount and attrition history.
- **People & Talent team profiles.** One document per HRBP, recruiter, L\&D lead, talent booker, People-Ops staffer. Coverage area, tenure, location, role-family expertise. Source: structured interview plus HRIS. Owner: Head of People. Refresh: annual plus on dept changes. Sensitivity: leadership and HR-Ops only.
- **People & Talent playbook.** Intake protocol, interview loop by role family, reference check protocol, offer letter template, onboarding checklist by discipline, performance review template, calibration protocol, comp adjustment workflow, PIP protocol, offboarding checklist, exit interview template, freelancer engagement template. Source: HR drive plus consolidation interviews. Owner: Head of People Operations. Refresh: semi-annual plus event-triggered. Sensitivity: HR and managers.
- **People & Talent KPIs.** Time-to-hire by role family, offer-acceptance rate by source channel, regrettable attrition by dept and tenure band, engagement participation and eNPS, freelancer-to-FTE conversion rate, internal-mobility rate, promotion rate, cost-per-hire, review completion rate, manager-effectiveness range, billable utilization from Workamajig. Owner: People-Ops Analyst with Finance. Refresh: monthly snapshot, quarterly with definitions. Sensitivity: leadership and HR-Ops.
- **Role-family ladders and comp philosophy.** One folder per discipline (Creative, Account, Strategy, Production, Design, Motion, Copy, Data, Technology, Finance, Operations). Leveling rubric, expected scope at each level, comp band by geo refreshed semi-annually, comparator philosophy, parity-review approach, pay-transparency stance by jurisdiction. Source: Head of Total Rewards plus discipline heads (ECD, Group Account Director, Strategy Director, Head of Studio, Senior Producer, PR Director, Media Director). Owner: Head of Total Rewards. Refresh: semi-annual rebench. Sensitivity: HRBP-and-above tier, with comp bands at the tightest access tier in the dept after manager effectiveness.

Static data is captured in markdown with clear front-matter for metadata (dept, role family, geo, sensitivity tier, owner, last reviewed date).

---

**Dynamic Data Stream 1: Software Integrations**

The continuous, structured data flowing in from the dept's daily tools. These connectors are wired in weeks five through nine.

- **ATS pipeline activity.** Greenhouse, Lever, Ashby, or Workable. Requisitions opened, stage transitions, panel composition, interview feedback, offers extended, accepted, declined, source channel attribution. Owner: Head of Talent Acquisition. Refresh: hourly. Sensitivity: HRBP-and-above for candidate-identifying records.
- **HRIS changes.** Workday, HiBob, BambooHR, Rippling, or Personio. New hires, role changes, manager changes, comp adjustments, terminations, return-from-leave, contract-to-FTE conversions. Owner: HR-Ops Lead. Refresh: daily, event-driven for hires and terminations. Sensitivity: HRBP for portfolio; CPO for aggregated; comp fields at the tightest tier.
- **Performance management entries.** Lattice, 15Five, Culture Amp, or Leapsome. Review submissions, goal updates, 1:1 notes (where opt-in), calibration outcomes, promotion decisions. Owner: HR-Ops Lead. Refresh: on submission. Sensitivity: manager tier for own direct reports; HRBP for portfolio.
- **Engagement survey waves.** Culture Amp, Officevibe, or Peakon. Aggregated where individual flags would identify; individual under HR-only access only when opt-in. eNPS trends, manager-effectiveness scores, hot-spot dept flags. Owner: Head of People. Refresh: on wave completion. Sensitivity: aggregated for managers; individual at HRBP-and-above.
- **L\&D progress.** LinkedIn Learning, Workramp, Sana, Docebo, or internal LMS. Course completions, certifications, onboarding-milestone completion. Owner: L\&D Lead. Refresh: daily. Sensitivity: manager for own team; HRBP for portfolio.
- **Freelancer roster.** Pitchly or the working spreadsheet plus Workamajig bookings. Profile, day rate, specialisations, availability, CD-requester history, contractor agreement state, project ratings, category-tagged past work. Owner: Talent Booker or Senior Producer. Refresh: daily. Sensitivity: producer and HR-Ops tier; rates at HRBP-and-above.
- **Project staffing and utilization.** Workamajig, Float, Harvest, or Toggl. Who is staffed on what, billable hours, allocation by discipline. Critical for pitch capacity and retention risk signals. Owner: Senior Producer. Refresh: daily. Sensitivity: HR-Ops and producer tier.
- **Calendar.** Google Workspace or Microsoft 365. Interview slots, calibration sessions, exit-interview windows, stay interviews, 1:1 frequency. Owner: HR-Ops Lead. Refresh: daily. Sensitivity: HRBP-and-above for retrieval.
- **Slack comms signals.** Specific channels only (HR-Ops, hiring sync, exit notice), opt-in posture, DMs excluded. Owner: HR-Ops Lead with counsel sign-off. Refresh: hourly. Sensitivity: HR-Ops only.

Prep work per integration: API access, connector configuration, scope-of-data agreement with counsel, residency confirmation, refresh frequency.

---

**Dynamic Data Stream 2: Meeting Records**

The unstructured human layer, captured through Granola, Otter, Read, Fireflies, Zoom AI summaries, or Microsoft Teams summaries. These records contain the reasoning behind hiring decisions, performance calls, retention conversations, and departures.

- **Intake meetings with hiring managers (ECDs, Account Directors, Strategy Directors, Senior Producers).** What the manager wants beyond the spec, must-haves versus nice-to-haves, dept dynamics, previous-bad-hire patterns. Owner: Senior Recruiter. Refresh: on completion. Sensitivity: HRBP and recruiter tier.
- **Candidate interviews (consent required).** Only under explicit candidate consent and only where the jurisdiction permits (NYC LL 144, Illinois AIVI, Maryland law). Owner: HR-Ops Lead. Sensitivity: HRBP tier; candidate-side delete rights honoured.
- **Manager calibration meetings.** How a cohort calibrated ratings, promotions, comp adjustments. Owner: HRBP for the cohort. Sensitivity: HRBP-and-above.
- **Performance review conversations.** Where opt-in or under HR-only access. Owner: HRBP. Sensitivity: manager tier for own direct reports; HRBP for portfolio.
- **Stay interviews.** Conversations with high-performers. Highest-value per minute. Owner: HRBP. Sensitivity: HRBP-and-above.
- **Exit interviews.** Why departed employees left, what they liked, what advice they would give the manager and the CPO. Highest-value-per-record content for retention pattern recognition. Owner: HRBP or Head of People. Sensitivity: HRBP-and-above for individual; aggregated themes for executive review.
- **Freelancer debriefs.** Post-wrap conversations with re-booked freelancers. Owner: Senior Producer. Sensitivity: producer and HR-Ops tier.

Two cross-cutting constraints: explicit consent is required from any non-employee before capture under most jurisdictions, and individual employee transcripts go into HR-only folders by default.

---

**Dynamic Data Stream 3: Internet Research**

External signals the dept needs without an internal source. Volume is lower; quality and recency are what matter.

- **Talent-market reports.** LinkedIn Talent Insights, Greenhouse benchmarks, IPA and 4As surveys, AdAge salary surveys, Campaign, Adweek, Mumbrella. Owner: Head of Talent Acquisition. Refresh: weekly.
- **Comp benchmarking updates.** Pave, Figures, Ravio, Mercer. Owner: Head of Total Rewards. Refresh: on update cycle.
- **Competitor hiring announcements.** Senior hires at peer agencies, leadership moves, freelancer-exclusivity deals. Captured via Cision, Muck Rack, RSS plus manual flagging. Owner: People-Ops Analyst. Refresh: daily digest.
- **Agency-industry news.** Acquisitions, layoffs, restructures, leadership departures. Owner: People-Ops Analyst with Head of New Business cross-reference. Refresh: daily digest.
- **Regulatory updates.** NYC LL 144, Illinois AIVI, EU AI Act employment enforcement, EU Pay Transparency Directive transposition, state-level pay-range expansions, GDPR enforcement actions in HR, ICO guidance, EEOC and OFCCP shifts, Australian Privacy Principles. Owner: HR-Ops Lead with employment counsel. Refresh: weekly with event-triggered escalation.
- **Professional-network signals.** LinkedIn role changes for alumni, departed-employee landing patterns, endorsement signals on key creatives. Owner: Senior Recruiter. Refresh: weekly digest.

---

**The Inventory the IC Should Build This Week**

The practical output of reading this lesson is one spreadsheet, one row per data source, columns: tool name, export or connector pattern, owner role, refresh cadence, sensitivity tag, residency requirement, consent posture, counsel sign-off status. By Friday the People-Ops Lead has every static document type and every dynamic connector listed. By end of week two, every row has an owner and a delivery date. By end of week six, static rows are in the corpus; by week nine, dynamic connectors are wired.

For the architectural detail on how each input gets chunked, embedded, tagged, and retrieved under access control, see the RAG architecture lesson in the by-department view. For the specific workflows the inventory feeds, see the Example People & Talent Brain Workflows lesson in the by-department view.

---

**What This Means For You**

- **For the CPO / Head of People**: this inventory is the project plan in spreadsheet form. Approve the owners, fund the counsel review of consent and residency, protect the data prep timeline.
- **For the Head of HR Operations / People-Ops Lead**: this is your worksheet. Build the row-by-row inventory this week, assign owners, set delivery dates, and track sensitivity tags carefully because they become access tier metadata on every chunk.
- **For HRBPs and Senior Recruiters**: the meeting record stream depends on you. Get the team into the habit of routing intake meetings, calibration sessions, stay interviews, and exit interviews to the Brain folder under the right access tags from day one.
- **For the Talent Booker and Senior Producers**: the freelancer roster, day rate history, CD-requester data, and contractor agreement state are your inputs. The habit to form is keeping them current.
- **For Hiring Managers and Dept Heads**: assume your intake meetings are captured under HR access. The candor of the conversation is what makes future hires sharper.
- **For Employment Counsel**: review consent posture on candidate and freelancer interview capture, residency on HRIS and ATS connectors, access tiers on comp and manager-effectiveness data, retention windows on exit transcripts, audit logging on retrieval. Sign-off is gating.
- **For the AI Champion**: validate embedding model choice, vector DB residency support, access-tier filter ordering (must be pre-retrieval, not post-generation).

---

**Apply It**

Build the inventory spreadsheet today. Twenty-five to thirty-five rows for a mid-sized agency. Assign an owner and a delivery date to every row by end of week. Send the counsel sign-off scope to employment counsel this week. The Brain only ingests what is documented; the next lesson walks the workflows this inventory makes possible.
