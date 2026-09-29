**Overview**

This is the day-1 lesson. Your agency has just decided to build the New Business & Pitching Co-Pilot, the seven dept-view lessons have been read, legal has signed, and the pilot Pitch Lead is sitting in front of you on Monday morning. This lesson is the synthesis and navigation map: what the Co-Pilot is on day one, which four to six Sub Agents land first, what changes for the Pitch Lead's Tuesday, and what the team commits to in writing.

Co-Pilot is the Phase 1 surface, a per-dept conversational agent scaffolded by the first four to six dept-scoped Sub Agents under heavy human review. Brain (Phase 2) is the dept memory and pitch-library RAG corpus that comes once the Co-Pilot has earned its keep. Multi-Agent System (Phase 3) is the orchestrator that runs pitch responses across Strategy, Creative, and Production. We are building the first frame this quarter.

---

**What the Co-Pilot Is on Day 1**

On Monday morning of go-live, the Co-Pilot is one chat box hooked to three systems: Email, Calendar, and the agency CRM. That is it. The pitch library, the case study archive, the prospect-research stack, and the RFP intake portals come in later cohorts, by design.

What sits inside that chat box is the Co-Pilot shell plus the first four to six dept-scoped Sub Agents the agency has decided to ship. Each Sub Agent is a tightly defined behaviour the Co-Pilot routes requests to. The Pitch Lead asks a question, the Co-Pilot dispatches internally, and a draft comes back with the source surfaced.

The first four to six Sub Agents we recommend the dept ship in its Co-Pilot, in this order, are:

- **RFP Triage Sub Agent.** Ingests an inbound RFP, classifies the prospect category, extracts deadlines, evaluation criteria, scoring weights, mandatory credentials, and ambiguities, and returns a structured one-page triage note. Pitch Lead reads, edits, decides pursue or no-pursue.
- **Chemistry-Meeting Prep Sub Agent.** Drafts a chemistry-meeting brief from the CRM record and any public context the Pitch Lead has pasted in. Names the likely buying committee, summarises recent campaigns, surfaces the prospect's stated business challenge, proposes three questions. Strategic angle is not authored. Researcher and Pitch Lead verify every named fact.
- **Credentials Drafter Sub Agent.** Takes a brief plus a case study selected by the Pitch Lead and assembles a one-page credentials slide in the agency's standard format. The Pitch Lead picks the case study; the Sub Agent never invents one. Pitch Lead verifies every quantified result against the source.
- **CRM Hygiene Sub Agent.** Drafts contact notes after a chemistry meeting, summarises recent activity on a pitch, proposes pitch-stage updates. Write-back to the CRM is review-then-save in week one and scoped-write from week two onward.
- **Prospect-Email Drafter Sub Agent.** Drafts follow-ups after chemistry meetings, warm-intro requests, and procurement-contact replies in the Pitch Lead's voice. Pitch Lead reviews and sends. The Co-Pilot does not send on its own.
- **Pitch Pipeline Summariser Sub Agent (optional sixth).** Pulls a pitch-stage view across the team's active pipeline on demand. Used by the New Business Director for weekly pipeline review. Optional because it depends on CRM hygiene having improved first.

That is the day-1 architecture. Five Sub Agents most agencies ship at go-live, a sixth most add by end of cohort 2. Each one is dept-scoped, each runs with heavy human review, each has a single named role on the hook. See the Pilot Example lesson in the by-department view for the day-by-day cadence and the five-point success bar.

---

**What Changes on Day 1 for the Pitch Lead**

The Pitch Lead's Tuesday looks different from their Monday in four concrete ways.

- **The inbox triage tax collapses.** When an RFP lands, the RFP Triage Sub Agent returns a structured one-pager in 90 seconds instead of 60 to 90 minutes of reading. The hours that used to go into appendices go into the strategic angle.
- **Chemistry-meeting prep happens the morning of, not the night before.** The Chemistry-Meeting Prep Sub Agent pulls recent campaigns, leadership context, and the prospect's stated challenge into a brief in three minutes. The Pitch Lead and Researcher verify and walk into the room sharper.
- **The CRM hygiene tax becomes a 30-second action.** After a chemistry meeting, the Pitch Lead dictates the highlights, the CRM Hygiene Sub Agent drafts the note in the standard format, the Pitch Lead reviews and saves. CRM completeness goes up because friction dropped.
- **Credentials assembly stops being the Friday-night job.** A response that used to take two hours of cut-and-paste now takes 25 minutes of "Sub Agent drafts, Pitch Lead picks the case study, Pitch Lead edits the language, Pitch Lead verifies the numbers."

What does not change on day 1: the strategic angle stays with the Strategy Director and the Pitch Lead. The creative platform stays with the ECD and the Creative Director. The chemistry-meeting performance stays with the Pitch Lead. The commercial terms stay with the New Business Director and the CFO. The Co-Pilot compresses the production layer underneath the pitch. The pitch craft sits exactly where it sat on Sunday night.

---

**What the Team Commits To**

Building the Co-Pilot is not a software install. It is four written commitments the New Business Director, the Pitch Leads, the Operations lead, and the legal lead co-sign before go-live.

- **Access parity, per-pitch scoped.** The Co-Pilot inherits each Pitch Lead's permissions exactly. It cannot see a pitch the Pitch Lead is not staffed on. Conflicting pitches (Cola A and Cola B in the same CRM) are firewalled at the platform level. The Permissions & Access Control lesson in the by-department view is the deeper treatment.
- **Heavy human review on every send.** Every prospect email is reviewed by the Pitch Lead. Every CRM note is reviewed. Every credentials slide is reviewed. Every quantified result, awards claim, and prospect fact is verified against a real source. The Co-Pilot does not have send authority in Phase 1 and does not have it in Phase 2 for prospect-facing content. The Limitations lesson in the by-department view names the five hallucination patterns to catch.
- **The pitch-craft line is held in writing.** The AI use policy states: the Co-Pilot does not author the strategic angle, the creative platform, or the chemistry-meeting performance. Cultural and trend insight stays human-led. Read aloud in every cohort kickoff.
- **The win-rate scoreboard governs the rollout.** The single KPI that decides whether the Co-Pilot stays in production is win-rate-by-cohort. If win rate is flat or higher, rollout proceeds. If it drops, rollout pauses.

These four commitments are the Phase 1 contract, and what makes the conversation with the ECD partner, the CFO, and the Chief Strategy Officer go smoothly.

---

**Where Each Dept-View Lesson Lives**

The by-department view holds the deeper treatment of every step you are about to execute. Read them in order before cohort 1 starts.

- **Foundation for Department Co-Pilots & Costs** explains what a Co-Pilot is in detail, what licensing and connector-setup costs look like for a New Business team of 8 to 12, and why this surface is the right first AI step.
- **Platform Selection: Google Agent Space, OpenAI, Claude** walks the four-platform decision (Anthropic Claude, Microsoft 365 Copilot, Google Agent Space, OpenAI Enterprise) against the five criteria with a small-vs-enterprise lens for procurement freedom.
- **Pilot Example: New Business & Pitching Co-Pilot** is the day-by-day playbook for the two-week pilot with one Pitch Lead, three connectors, and one named owner. This is where the five-point success bar lives.
- **Permissions & Access Control** is the access-parity-plus-per-pitch-scoping treatment, including the conflicting-pitch firewall, the four sensitive surfaces, and the Connector Configuration Checklist.
- **Rollout Across the Team** is the three-cohort pattern, the skeptic protocol, the training cadence, and the five rollout metrics.
- **Limitations: Connectors, Hallucinations, Human-in-the-Loop** names the four real limitations and the five New-Business-specific hallucination patterns (fabricated case studies, misattributed results, hallucinated prospect facts, misattributed awards, stale cultural references).
- **Conclusion of Co-Pilot Setup** is the end-of-Phase-1 retrospective frame and the bridge into Phase 2's Brain.

---

**What This Means For You**

- **For the Managing Director / New Business Lead**: by end of week two of go-live, the pilot Pitch Lead has lived with five Sub Agents inside one Co-Pilot, the legal lead has reviewed the audit log, and the win-rate scoreboard is intact. By end of week 10, 75% of the dept is on the Co-Pilot and the production-layer hours are showing up in the metrics. The Phase 2 Brain conversation becomes easy because the trust is built.
- **For the New Business Director**: your adoption signal lands in cohort 3, not in the pilot. Until then your job is to defend the win-rate-scoreboard frame in the rollout-owner conversations, sit through the cohort-1 retrospective, and walk through the data-processing addendum line by line with legal before cohort 3 onboarding.
- **For the Pitch Lead in the pilot**: you are the canary, not the pitch person on trial. Your overrides teach the platform. Every workflow you flag becomes the playbook for cohort 2. The strategic angle and the chemistry-meeting performance are still yours, regardless of whose Sub Agent drafted the credentials slide underneath.
- **For Operations / IT / New Business Operations**: this is mostly connector setup, per-pitch scoping, weekly audit-log review with legal, and being the rollout owner across the 10-week cohort plan. Block the calendar for it.
- **For the Legal Lead**: per-pitch scoping plus the audit-log review give you the forensic posture for any NDA-breach inquiry. The Permissions & Access Control lesson in the by-department view is the document to read first.
- **For the ECD Partner**: the strategic angle, the creative platform, and the chemistry-meeting performance are not authored by the Co-Pilot, in Phase 1 or in Phase 2. Hold us to it.
- **For the Skeptical Pitch Veteran**: the Co-Pilot does not change what wins pitches. It changes how many production-layer hours you lose to get to the room. Your judgement and your win rate are intact.

---

**Apply It**

Today, pull the four-commitment co-sign meeting onto the calendar with the Managing Director, the New Business Director, the Operations lead, and the legal lead. The output is a one-page Co-Pilot Charter that names the five Sub Agents shipping in the pilot, the three connectors, the pilot Pitch Lead, the pilot pitch (non-tentpole), the rollout owner, and the win-rate scoreboard as the governing KPI. Pin it in the team channel before the Pilot Example lesson's Day-1 kickoff. The Charter is the artefact that makes day 1 of Phase 1 a real thing rather than an aspirational thing.
