**Overview**

This is day one of Phase 1 for your Production & Studio team. The decision has been taken, the platform has been picked, and a Co-Pilot is about to land in the working day of Producers, Studio Managers, Post Producers, and Production Coordinators. This lesson is the synthesis view across the seven dept-view lessons, framed as "what does it actually mean for the dept right now, on day one." It names the first 4-6 Sub Agents the Co-Pilot will scaffold, what changes on Monday morning for the Senior Producer, and what the Head of Production and the Studio Manager are committing the team to. The deeper treatment of each topic sits in the by-department view; this lesson is the map and the commitment.

---

**What "Building the Co-Pilot" Actually Means in Production & Studio**

You are not building software. You are configuring a chat surface on top of systems the team already uses (Workamajig or Asana or Monday for project management, Float or Harvest for resource scheduling, Frame.io for asset review, Slack for comms, Outlook or Gmail for inbox, the team calendar), scoping its permissions to mirror each team member's existing access, and writing the prompt patterns that turn the surface into 4-6 reliable Sub Agents under the Senior Producer's sign-off.

The Foundation for Department Co-Pilots & Costs lesson in the by-department view covers the cost economics. The Platform Selection lesson explains why independent agencies converge on Claude or OpenAI and network agencies inherit Microsoft 365 Copilot or Google Agent Space from the parent contract. The Pilot Example lesson walks through the two-week pilot with one volunteer Producer. The Permissions & Access Control lesson is the gate to going live.

The Co-Pilot in Phase 1 is conversational, reactive, and HITL. It does not act on its own. The Producer types, the Co-Pilot drafts or summarises, the Producer reviews, the Producer sends. Every supplier-facing comm, every booking confirmation, every call sheet, every PO draft passes a human gate before it leaves the agency.

---

**The First 4-6 Sub Agents That Land in the Co-Pilot**

A Co-Pilot in Phase 1 is not one undifferentiated chatbot. It is a chat surface scaffolded by a small set of named, scoped Sub Agents that each handle one job well. For Production & Studio, the right first 4-6 Sub Agents are:

- **Booking Comms Sub Agent.** Drafts freelancer and supplier booking confirmation emails in the agency's house voice, from the job brief, the resource scheduler, and the Producer's intent. Never sends on its own and never quotes a rate the Producer has not provided.
- **Status Note Sub Agent.** Summarises a production meeting transcript or a long Slack thread into a job-bag status note ("what is done, what is in progress, what is blocked, who is the next owner, what version of the cut is current"). Producer pastes into the job bag in week one; write access turns on in week two once the format reads right.
- **Call Sheet Drafter Sub Agent.** Drafts the call sheet from the production schedule, talent list, location confirmations, and weather window already in the job bag. High-impact on shoot weeks because the call sheet draft typically eats a Coordinator's full afternoon.
- **Quote Consolidator Sub Agent.** Reads three or four supplier quotes (post house, DOP, gaffer, music supervisor) from inbox or drive and produces a comparison table. Never recommends a supplier on its own; the EP makes the call.
- **Inbox Triage Sub Agent.** Summarises overnight inbox, surfaces the three or four threads that need a response today, drafts replies for the routine ones. The daily-visible-win Sub Agent that drives adoption.
- **Asset Reconciliation Sub Agent (optional, depending on Frame.io connector availability).** Reconciles versions across Frame.io, the drive folder, and the post-production review thread to answer "which cut is current and what changed since v3."

Each is a scoped configuration of the same underlying Co-Pilot. The Pilot Example lesson in the by-department view walks through wiring the Booking Comms Sub Agent and the Inbox Triage Sub Agent first; these are the two that compound fastest and have the lowest revert risk.

---

**What Changes on Day One for the Senior Producer**

The Senior Producer is the IC persona this Co-Pilot is built for. On day one of go-live, here is what changes for them:

- The morning inbox sweep drops from 60-90 minutes to 20-30 minutes. The Inbox Triage Sub Agent has pre-summarised threads and drafted routine replies; the Senior Producer reviews, edits, and sends.
- Booking-confirmation drafting is now a chat prompt: "draft a booking confirmation for \[DOP] for the \[Job] shoot, 28 - 30 May, day rate as discussed, kit fee included, weather contingency clause as standard." Draft returns in 15 seconds. The Senior Producer edits and sends. The supplier on the other end is responding to the Senior Producer by name.
- Production meeting prep is a chat prompt: "give me the current status on \[Job], the open blockers, and what was decided in the last creative review." The Status Note Sub Agent returns a brief the Senior Producer reads on the way to the meeting.
- Call sheet drafting on the day before the shoot is now a Co-Pilot turn, not a Coordinator's afternoon. The Senior Producer reviews against the actual location confirmations and crew list, then sends to the unit.
- The Quote Consolidator Sub Agent surfaces three quotes side-by-side when the Senior Producer is choosing between post houses. The Senior Producer makes the call; the Sub Agent saves the transcribe-into-a-spreadsheet step.

What stays with the human: the supplier conversation, the rate negotiation, the freelancer judgement call, the rights and licensing call, the spend approval, the relationship layer. The Permissions & Access Control lesson in the by-department view makes this explicit and is what the Head of Production should sign off on before go-live.

---

**What the Team Commits To on Day One**

Going live with the Co-Pilot is a commitment from the dept leadership, not just a deployment. The Head of Production, the Studio Manager, and the Group Account Director are signing up to the following on day one:

- **Access parity is the rule.** The Co-Pilot inherits the team member's permissions exactly. No service account with super-user rights. Rate cards and freelancer-fee folders are excluded from connected scope in Phase 1. The Permissions & Access Control lesson is the authoritative reference.
- **Human gates on relationship-bearing comms.** Every booking email, every PO, every contract, every call sheet, every rights or licence summary, every rate quote passes the named human approver. The Limitations lesson in the by-department view names where hallucinations cluster.
- **Regulator-grounding is real.** ASA (UK) and FTC Endorsement Guides (US) apply to anything in market; GDPR and the Privacy Act apply to freelancer and talent personal data; the EU AI Act applies to generative artefacts that ship to the public.
- **The pilot is small and the rollout is staged.** One Producer in the pilot, three cohorts in the rollout (pioneers, early majority, late adopters), ten weeks end to end. The Pilot Example lesson and the Rollout Across the Team lesson are the playbooks.
- **The Coordinator pipeline is protected.** The Co-Pilot eats the coordination tax, but the Coordinator role shifts toward editing AI output and learning the production judgement the Co-Pilot will not have for years.
- **Audit logs are reviewed weekly.** Every Co-Pilot action sits in the platform's admin console under the team member's name. The Studio Operations lead reviews at least weekly.

---

**Where Phase 2 (Brain) and Phase 3 (Multi-Agent System) Fit Later**

This Co-Pilot is reactive and per-message. It does not yet have memory of "how we book at this agency", it does not yet have a corpus of past booking-comms artefacts to learn the house voice from, and it does not yet have orchestrators that chain Sub Agents together end-to-end. Those are Phase 2 (the dept Brain, the RAG corpus, the cross-session memory) and Phase 3 (the Production & Studio orchestrator and the Chief Agent). The Conclusion of Co-Pilot Setup lesson in the by-department view points forward to both. For now, the Co-Pilot is the Sub-Agent scaffold and the cultural on-ramp.

---

**What This Means For You**

- **For the Managing Director and Head of Production:** day one is a configured chat surface with five or six scoped Sub Agents and an audit trail. Supplier relationships, freelancer trust, and rate-data confidentiality are protected by access parity and the rate-card exclusion. The productivity lift is measurable from week one (5-10 hours per Producer per week).
- **For the Executive Producer and Senior Producer:** the supplier black book, the freelancer judgement, the rights call, and the relationship layer stay with you. The Co-Pilot eats the drafting and the consolidation.
- **For the Studio Manager and Head of Studio:** the morning standup is informed by Co-Pilot-summarised job-bag state. Status notes get logged more often because the friction is lower. Your existing flow stays where it is.
- **For the Production Coordinator:** you are the first reviewer of the booking drafts, the call sheets, and the status notes. The Coordinator role becomes editing AI output and learning the production judgement. The Rollout lesson in the by-department view names this conversation explicitly.
- **For Operations, IT, and Compliance:** the Permissions & Access Control lesson is your gate. The Co-Pilot Access Map is your sign-off artefact. Audit log review is weekly; the platform-dependency risk is your quarterly watch.
- **For the Skeptical Veteran Executive Producer:** this is not the AI that picks your DOPs or signs your contracts. It is the assistant that drafts the booking confirmation you still review and consolidates the three quotes so you can make the call faster. The relationships stay yours.

---

**Apply It**

In the next three working days, run the day-one commitment review with the Head of Production, the Studio Manager, the Group Account Director, the Studio Operations lead, and IT. Walk through the five commitments above. Confirm the four to six Sub Agents you will configure first (Booking Comms, Status Note, Call Sheet Drafter, Quote Consolidator, Inbox Triage, and optionally Asset Reconciliation). Sign the Co-Pilot Access Map from the Permissions & Access Control lesson. Then read the next lesson in this section for the workflow-by-workflow picture of what the dept will run on the Co-Pilot in week one.
