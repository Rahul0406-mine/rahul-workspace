**Overview**

By the time the agency reaches the point in the rollout where it is building the People & Talent Brain, several things are already true. Phase 1 Co-Pilot has been live for at least three months with measurable adoption by HRBPs, recruiters, and the Head of People. The Greenhouse to Slack workflows that draft job specs, score CVs, and summarise interview notes are part of the dept's daily rhythm. The connectors into Workday or HiBob, into Lattice or Culture Amp, into the Workamajig project records, are already wired for the Co-Pilot Sub Agents. What changes when the Brain goes live is not the tooling. It is what the dept's institutional memory becomes. This lesson reframes the by-department view: at the point of building the Brain, what it looks like, what People & Talent has to commit to, and what changes the morning it goes live.

---

**What the Brain Is, At the Point of Build**

The People & Talent Brain is the dept-scoped memory layer that sits above the Phase 1 Co-Pilot. The Co-Pilot answers one workflow at a time: draft this job spec, score this CV against the ECD's brief, summarise this interview debrief, surface comp benchmarks for this Senior Strategist offer. The Brain answers the cross-cutting questions the Co-Pilot cannot, because it has read every job spec, every interview debrief, every performance review, every exit conversation, every freelancer debrief across the agency, scoped by role and tagged by sensitivity.

For a 200-person creative agency with a 6-person People & Talent function across London, New York, and Sydney, the Brain corpus at go-live typically holds:

- Three to five years of ATS records from Greenhouse or Ashby, scoped by role family and panel composition.
- Two to four years of HRIS data from Workday or HiBob, scoped by dept, manager hierarchy, and tenure band.
- Eighteen to thirty-six months of Lattice or Culture Amp performance reviews.
- Twelve to twenty-four months of exit interview transcripts, tagged regrettable or non-regrettable.
- The full freelancer roster currently tracked in Pitchly or in spreadsheets, with day rates, CD-requester history, and contractor agreement state.
- The dept's role-family ladders, comp bands by geo, and the People playbook (intake protocol, interview loop structure by role family, offer letter template, calibration cadence, PIP protocol, exit interview template).

For deeper coverage of each data category, owner, and refresh cadence, see the People & Talent Brain Data Inputs lesson in the by-department view.

---

**What Changes the Day It Goes Live**

The Brain going live is a quieter day than the Co-Pilot launch was, and that quietness is the point. A few changes show up immediately for the dept:

- **Senior HRBP recall stops being a single point of failure.** When the head of HRBP for North America rotates out, the institutional knowledge of which managers retain people, which freelancers the ECDs ask for by name, which source channels produce stayers, no longer walks out the door. The new HRBP queries it on day one.
- **The Monday pipeline review has new evidence.** The Head of New Business is asking whether the agency can staff the two pitches in flight if both close. With the Brain, the answer is a capacity-readiness matrix by discipline, with named gaps and named freelancer fallbacks, ready in the room.
- **Comp conversations are grounded.** A Senior Designer offer in London used to be benchmarked against memory and the most recent Ravio export. Now the Brain pulls the three most recent comparable offers, their retention outcomes, the band's movement since the last rebench, and the candidate signal from the interview debrief, in one structured brief.
- **Exit interview synthesis becomes weekly, not quarterly.** Recurring themes are surfaced continuously, with manager-specific patterns flagged the moment the third direct report of a given manager leaves citing similar reasons.

The Co-Pilot still runs every workflow it ran before. The Brain sits behind it and feeds it context. The day the Brain goes live, the Co-Pilot's answers get sharper because the retrieval layer now reaches across the dept's full history.

---

**What the Dept Has to Commit To**

Building the Brain is not a Co-Pilot extension. It is a separate commitment by the dept, and it requires four things the leadership team has to underwrite explicitly:

- **A dedicated owner.** The People-Ops Lead or Head of HR Operations, with eight to twelve hours per week protected for twelve weeks. Not a fractional commitment squeezed between hiring sprints.
- **Employment counsel sign-off, by jurisdiction.** GDPR for European employees, NYC LL 144 and Illinois AIVI for US offices, EU AI Act high-risk classification for employment use cases, UK GDPR for London, Australian Privacy Principles for Sydney. Counsel reviews data scope, retrieval rules, access tiers, audit logging. Not optional, not back-fillable.
- **A static data refresh discipline.** Role-family ladders, comp bands, the People playbook, leveling rubrics by discipline. Current at ingest and current after. Quarterly refresh cadence with named owners, calendared.
- **Access tier enforcement from day one.** The Brain reads everything. The retriever shows each user only what they would already be allowed to see. Manager tier sees direct reports' reviews. HRBP tier sees their portfolio. CPO sees aggregated everything with legal-hold exclusions. Build this in the architecture, not as a wrapper after.

If any of these four are not in place at the build kickoff, defer the Brain by a quarter. Strengthen the Co-Pilot, finish the data hygiene, get counsel through the review. The Brain only pays back when these are solid.

---

**What the Sub Agents Look Like at This Point**

Sub Agents are a cross-phase axis. Phase 1 introduced the first four to six Co-Pilot Sub Agents per dept, each with heavy human-in-the-loop oversight (the JD Drafter Sub Agent, the CV Screener Sub Agent, the Interview Debrief Summariser Sub Agent, the Offer Brief Sub Agent). At the point of building the Brain, those Sub Agents do not disappear. They get an upgrade: each one reads from the Brain on every invocation. The CV Screener Sub Agent now scores against the full ATS history of comparable hires, not just the live job spec. The Offer Brief Sub Agent now pulls the three closest comparable offers with retention outcomes, not just the comp band.

Phase 2 also introduces new dept-scoped Sub Agents that exist specifically because the Brain exists. The Exit Theme Synthesis Sub Agent. The Manager Effectiveness Sub Agent (with the tightest access tier in the dept, CPO and named senior HRBPs only). The Pitch Capacity Sub Agent. The Freelancer Booking Recommendation Sub Agent. These are Phase 2 because they are Brain-dependent. They cannot exist without a corpus the retriever can read across. Multi-Agent System orchestration of these Sub Agents is a Phase 3 question and not relevant to the Brain build itself.

---

**The Build Timeline, in Practice**

A realistic People & Talent Brain build for a mid-sized creative agency runs twelve to sixteen weeks of focused work after the readiness check passes. Weeks one to two are scope, counsel review, data inventory, and owner confirmation. Weeks three to six handle static data corpus capture (role-family ladders, comp bands, playbook, KPIs, team profiles). Weeks five to nine wire the dynamic data connectors (Greenhouse, HiBob, Lattice, Pitchly, calendar, transcripts under consent). Weeks eight to eleven stand up the RAG architecture (embedding, vector DB with data residency, retriever with metadata filter ordering, reranker queued for v2, generation model). Weeks ten to thirteen configure access tiers, audit logging, and counsel review of the live system. Weeks twelve to fifteen validate the chosen first three to five workflows (see the Example People & Talent Brain Workflows lesson in the by-department view). Week sixteen is go-live with the dept and the executive team. Calendar effort is closer to twenty weeks if the dept is also running a full hiring quarter.

---

**What This Means For You**

- **For the CPO / Head of People**: the Brain is the asset that survives senior People leader rotation. Underwrite the four commitments, name the owner, sign the counsel scope, protect the timeline from quarter-end hiring panic.
- **For the Head of HR Operations / People-Ops Lead**: this is your project. The data inventory, connector wiring, static data corpus, access tier configuration, audit logging. Block the twelve weeks; do not run it side-of-desk.
- **For HRBPs and Senior Recruiters**: the Co-Pilot Sub Agents you use every day get smarter the day the Brain goes live. New Sub Agents (exit themes, manager effectiveness, pitch capacity) answer questions you used to answer by hand. The build needs your hour-long calibration interview to capture the tribal knowledge.
- **For Hiring Managers and Dept Heads**: your intake meetings and calibration sessions get captured into the Brain under HR access. The candor of those conversations is what makes the Brain useful for the next hire.
- **For Employment Counsel**: scope review is yours and it is gating. Data scope, retrieval rules, access tiers, audit logging, retention windows, jurisdictional residency.
- **For the AI Champion**: validate architecture choices against the implementer. Chunking strategy, metadata schema, retrieval filter ordering, reranker plan, audit logging, residency by jurisdiction.
- **For the Skeptical Veteran**: the Brain does not make people decisions. It compresses the recall and synthesis step so the HRBP and the CPO spend more time on the human conversation. The judgement stays human.

---

**Apply It**

Schedule the readiness conversation with the CPO this week. Confirm the Co-Pilot adoption metric, the named owner, the counsel scope, and the calendar window. If all four are green, kick off the build with weeks one to two of the timeline. If any are amber or red, hold the Brain build and use the quarter to strengthen them. The Brain pays back only when the conditions are met; rushed builds become breach risks. The next lesson covers the concrete data inputs the build ingests.
