**Overview**

This is day one of Phase 1 for People & Talent. The platform decision is signed, the pilot greenlit, and the rollout owner (almost always the Head of People) has the calendar blocked. What follows is the synthesis view: what it means to build the People & Talent Co-Pilot right now, which first Sub Agents land inside it, what the team commits to before go-live, and what changes for the People Operations Coordinator on the morning the connectors flip on. The 7-lesson by-department view is the deep treatment; this lesson is the map.

---

**What "Building the Co-Pilot" Means at Day One**

A People & Talent Co-Pilot is not a piece of software you write. It is a per-dept conversational agent, scaffolded by a small set of Sub Agents that each own one bounded job. The build is a configuration exercise plus a discipline exercise: pick the platform, wire the connectors, write the prompts that define each Sub Agent's job and guardrails, set the access rules, and put the human-in-the-loop gates in writing so every team member knows where the Co-Pilot stops and the Head of People starts.

For the cost envelope and procurement framing, see the Foundation for Department Co-Pilots & Costs lesson in the by-department view. For the platform decision (Claude for Work, Microsoft 365 Copilot, Google Agent Space, ChatGPT Enterprise), see the Platform Selection lesson. Both decisions are upstream of this build.

What changes at day one is not the org chart. It is the daily surface area: the People Operations Coordinator stops opening four tabs to draft a JD, the Talent Acquisition Lead stops re-typing the same scorecard summary three times, and the Head of People gets a faster path to the judgement work that protects culture and quality of hire.

---

**The First 4-6 Sub Agents That Land Inside the Co-Pilot**

In Phase 1 the Co-Pilot is the surface. The Sub Agents are the named jobs the Co-Pilot can do well, each with its own prompt, scope, and human-review gate. For People & Talent in a marketing or creative agency, these are the first six to scope and ship, in priority order:

- **JD Drafter.** Takes a hiring manager's brief (a Loom, a Slack message, a Notion doc) and drafts a job description in the agency's standard format. Reads the past 20 JDs as voice corpus. The Creative Director edits and signs off; the People human is the integrity check on inclusive language, salary band, and competing-brand conflict policy before posting to Workable or Greenhouse.
- **Candidate Screen Summariser.** Pulls the candidate's application materials (resume, portfolio link, cover note, recruiter call notes) and drafts a one-page screen summary for the hiring panel. Cites the source for each claim. The Talent Acquisition Lead reads the actual materials, edits, and posts to the candidate record. Never scores, ranks, or recommends advance-or-reject.
- **Scorecard Consolidator.** After the four-person panel completes their scorecards in the ATS (Greenhouse, Lever, Workable, Ashby), pulls the four together into one decision document with disagreements flagged and the panel members' actual words quoted. The panel debates and decides.
- **Interview Scheduler.** Reads panel calendars, finds 45 or 60-minute slots inside 7 to 10 working days, drafts the candidate-facing email proposing two options, and (after the People human reviews tone) sends invites once the candidate replies. People Operations Coordinator territory in most agencies.
- **Policy Lookup Agent.** When a manager asks an HR question, reads the live employee handbook in the connected Notion or drive, cites the specific section, and drafts an answer. The People human verifies and sends. Never improvises policy from training data.
- **Candidate Communication Drafter.** Drafts candidate-facing emails (scheduling, status updates, polite rejections, offer cover notes) in the agency's voice. Reads the past 12 months of People-function candidate emails as tone corpus. Every draft is reviewed and sent by the People human; no send authority.

Four to six is the right number for Phase 1. Each Sub Agent is one well-defined job under heavy human-in-the-loop. The Co-Pilot routes between them based on what the team member asks for.

For the deeper treatment of the pilot scope that proves these out (Email, Calendar, ATS or HRIS connectors, two-week measurement window), see the Pilot Example lesson in the by-department view.

---

**What the Team Commits To, in Writing, Before Go-Live**

A People & Talent Co-Pilot touches the most sensitive personal data the agency stores. Six commitments go in writing before the connectors flip on:

- **Access parity.** The Co-Pilot inherits the team member's permissions exactly. No service account, no super-user mode. Confidential executive searches and active employee-relations cases are scoped per record, not per user.
- **The hiring-decision line.** The Co-Pilot does not score, rank, screen out, or recommend any candidate in Phase 1. Hiring decisions stay with the human panel, with the People human as bias check. Written into the AI use policy and quoted in cohort kickoffs.
- **Regulator grounding.** Policy answers cite the live employee handbook. Employment-law questions (notice periods, IR35, GDPR data-subject rights, US state-by-state non-compete rules, ASA endorsement rules for influencer talent contracts) go to employment counsel, not to the Co-Pilot. EU AI Act and GDPR Article 22 considerations are documented.
- **Candidate-facing human review.** Every candidate-facing message is human-reviewed before send. No send authority. The candidate experience is the agency's brand experience for the talent market.
- **Audit log review weekly.** Every Co-Pilot action shows up under the People human's name. The Operations lead or Head of People reviews the log weekly for the first three months, then monthly. Any anomaly is investigated same-day.
- **Off-boarding within the hour.** When a People team member leaves, Co-Pilot access is revoked the same hour via identity-management automation.

For the full configuration checklist (OAuth scopes, per-record scoping, data-subject-rights handling), see the Permissions & Access Control lesson in the by-department view.

---

**What Changes on Day 1 of Go-Live for the People Operations Coordinator**

The People Operations Coordinator is the persona who lives inside this Co-Pilot from day one. What they notice on the first morning:

- The JD Drafter cuts a first-pass JD from a Creative Director's three-paragraph Slack brief in 90 seconds. The Coordinator edits for salary band, inclusive language, and house tone, then sends back to the CD. A 45-minute "I'll have something by EOD" message becomes a 10-minute round-trip.
- The Candidate Screen Summariser turns recruiter call notes and a portfolio link into a one-page summary while the Coordinator gets a coffee. The Coordinator reads the actual portfolio, edits, and posts to Greenhouse with source citations intact.
- The Interview Scheduler proposes the panel slot directly in the candidate-facing draft, with the Account Director, the ECD, and the hiring manager all on the invite. Tone review, send, panel booked inside 20 minutes instead of three days of back-and-forth.
- The Policy Lookup Agent answers the third "what is our policy on..." Slack DM of the morning by quoting the handbook section. Verify, send.
- The Coordinator gets four to six hours back that week. The Head of People uses those hours to sit in on the final-round panel for the senior strategist hire.

For the rollout playbook that extends this surface to the rest of the People function and to the hiring managers across the agency, see the Rollout Across the Team lesson in the by-department view.

---

**Where the Build Stops and Phase 2 Begins**

The Co-Pilot is the Phase 1 surface. It is conversational, per-message, reviewed by a human on every send. It does not have a dept memory yet. It does not know that the same Creative Director rejected three similar JDs last quarter, or that the agency's offer-accept rate dipped 8 points in March. That memory is what the AI Brain (Phase 2) builds: the dept's RAG corpus, cross-session memory, the curated knowledge that turns the Co-Pilot from a draft tool into something with a year of context behind every answer.

Phase 3 adds the orchestrators and the Chief Agent layer: a single "running open roles" orchestrator that coordinates the JD Drafter, the Screen Summariser, the Scheduler, and the Communication Drafter across all 12 open positions in parallel, surfacing escalations to the Head of People instead of waiting for the Coordinator to prompt each Sub Agent in turn.

You do not need any of that to start. The Co-Pilot ships value in week one. The Limitations lesson in the by-department view is the honest brief on what Phase 1 cannot do yet; the Conclusion of Co-Pilot Setup lesson is the 12-week picture that sets up Phase 2.

---

**What This Means For You**

- **For the Managing Director / Agency Principal**: building the Co-Pilot is a 12-week project, not a 12-month one. The first 4-6 Sub Agents land inside it with explicit guardrails, the hiring-decision line is held, productivity lift shows up week one. By week 12 the People function is faster across JD drafting, scheduling, screen summaries, and candidate communications, with candidate experience and bias signals intact.
- **For the Head of People (Build Owner)**: this is your build for 12 weeks. The first 4-6 Sub Agents are scoped to one job each with human-review gates documented. You are the integrity check on bias and candidate experience throughout; the rollout depends on you saying when something is not safe enough to ship.
- **For the People Operations Coordinator / Talent Acquisition Lead**: the morning your daily surface changes. The Sub Agents draft, summarise, schedule, and look up; you review, edit, and send. Four to six hours back per week go to the judgement work.
- **For Operations / IT / Studio Manager**: connector configuration, per-record scoping for confidential surfaces, audit log review cadence, identity-management automation for off-boarding. The People function is the strictest data-residency owner in the agency; build to their bar.
- **For the People Veteran Skeptical of Algorithmic Bias**: the Sub Agents in Phase 1 do not score, rank, screen out, or recommend. The hiring-decision line is written into the AI use policy and quoted in every cohort kickoff. You are the integrity check throughout.
- **For Hiring Managers Across the Agency (Cohort 2-3)**: faster JD drafts, faster candidate summaries, faster scheduling. You still read the portfolio, run the panel, and make the decision. What changes is the cycle time between "I need to hire" and "we have a strong slate to debate."

---

**Apply It**

Block 90 minutes this week with the Head of People, the Operations or IT lead, and one cohort-1 People human. Walk through the first 4-6 Sub Agents and decide which two ship first (most pick JD Drafter and Candidate Screen Summariser). Write the six commitments onto one page, get the Managing Director's sign-off, pin it. The Pilot Example lesson in the by-department view is the next read.
