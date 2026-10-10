**Overview**

This is day one of Phase 1 for the Account Management Co-Pilot. The pilot is approved, the enterprise license is signed, connectors to inbox, calendar, CRM, and project management are scoped, and the Managing Director and Head of Client Services have co-signed the Co-Pilot Access Map. The pilot AE is at her desk Monday morning. This lesson is the synthesis view of what that moment means and which 4-6 Sub Agents land inside the Co-Pilot during the first 12 weeks. The seven by-department view lessons cover each piece in depth; this is the navigation map that ties them together.

---

**What "Building the Co-Pilot" Actually Means**

The Co-Pilot is not a system the agency builds from scratch. It is a configuration on top of one of four frontier platforms (Anthropic Claude for Work, Microsoft 365 Copilot, Google Agent Space, OpenAI ChatGPT Enterprise), wired to the systems the bench already opens daily, scoped to account-only access, and rolled out in three cohorts over 10 weeks. The agency does not train a model and does not host infrastructure. The agency configures connectors, permissions, and the conflict-group map, runs a two-week pilot, and graduates the team cohort by cohort.

For why the Co-Pilot is the right first surface and what it costs, see the Foundation for Department Co-Pilots and Costs lesson in the by-department view. For the platform comparison across the agency's Microsoft or Google contracts, see the Platform Selection lesson in the by-department view.

---

**What Lands Inside the Co-Pilot in Phase 1**

The Co-Pilot is the conversational surface. Inside it, the team scaffolds the first 4-6 Sub Agents that handle the highest-volume Account Management production work. Each Sub Agent is a scoped configuration (a prompt template, a connector set, a set of human-in-the-loop gates) inside the Co-Pilot, not a separate system. The pilot AE talks to one chat box; the Co-Pilot routes the request to the right Sub Agent under the hood.

The 4-6 Sub Agents that ship inside the Account Management Co-Pilot in Phase 1:

1. **Inbox Triage Sub Agent.** Summarises long client threads on demand, classifies inbound client emails by urgency and intent, drafts a "here is the ask" header on every long thread, and flags threads that have gone 48 hours without an AE reply. The AE reviews and replies; the Sub Agent does not send.
2. **Status Report Drafter Sub Agent.** Pulls the week's project state from the project management system (Asana, Monday, Workamajig), the week's client email thread, and last week's status doc, and drafts the new status report in the AE's voice. Pre-tags action items to owners. HITL gate: Account Manager review before send, Account Director review on any status touching commercial terms or an active escalation.
3. **Contact Report Drafter Sub Agent.** From a meeting transcript (Granola, Otter, Read AI) or AE-dictated notes, drafts the contact report, pre-tagged by stakeholder and decision-owner. AE reviews attribution against memory, then saves to the CRM (Salesforce, HubSpot, Pipedrive). HITL gate: AE review before save, Group Account Director review on any contact report recording a commercial decision.
4. **Account History Brief Sub Agent.** On 15 minutes' notice before a client meeting, pulls the last 6 months of meetings, emails, deliverables, scope changes, and decisions into a one-screen brief. Used for QBR prep, mid-quarter check-ins, escalation prep, and handover. No HITL gate because the output is internal-only.
5. **Action Item Chaser Sub Agent.** Reads contact reports, status reports, and project tickets, identifies open action items, surfaces what is overdue, and drafts the polite internal nudge to the producer or the external nudge to the client contact. HITL gate: AE review on every external send, Account Director review on any chase to a senior client contact.
6. **Quiet Account Surfacer Sub Agent.** Runs across the AE's staffed accounts, flags accounts with no client touch in 14 days, and drafts a re-engagement note with a specific reason (not a "checking in" note). HITL gate: AE judgement on whether to send, GAD review on any top-tier account.

The pilot turns on the first three (inbox triage, status report drafter, contact report drafter) in week 1. The other three land during the three-cohort rollout. By end of Phase 1 all six are inside the Co-Pilot and used daily by 80%+ of the bench. For the deep walkthrough of how the pilot turns on the first three over two weeks, see the Pilot Example lesson in the by-department view.

---

**What Changes on Day 1 for the Account Director**

Day 1 for the pilot AE is concrete. She arrives Monday with a Co-Pilot tab open beside her inbox, read access to her staffed accounts only, across inbox, calendar, CRM, and her assigned project boards. She opens a 23-email client thread, asks for the ask and deadline, gets a one-paragraph answer with citations, and drafts her reply. A 12-minute reading task drops to four.

At 2:45pm she has a QBR with the marketing director. She asks for the account history brief, gets a one-screen pull of the last 6 months, prints it, walks to the meeting. After the QBR she dictates four bullets of notes, the Co-Pilot drafts the contact report, she verifies attribution (the marketing director raised the renewal question, not the brand manager), and saves to the CRM. Friday afternoon the Co-Pilot drafts her weekly status report; she edits the lead metric, removes a resolved action item, adjusts the launch-risk paragraph, and sends.

The client relationship is untouched. The AE's judgement is still the deliverable. Production-layer time has compressed by roughly 40%.

---

**What the Team Commits to on Day 1**

When the Co-Pilot goes live, the team commits to five operating rules signed off by the Head of Client Services:

- **Access parity, always.** The Co-Pilot inherits the AE's permissions exactly. No service account, no super-user read, no "let it see everything for now." For the mechanics, see the Permissions and Access Control lesson in the by-department view.
- **Account-only scoping plus conflict-group map.** The Co-Pilot cannot read content from accounts the AE is not staffed on, and it cannot read content from competing brands in the same conflict group. The conflict-group map is the single source of truth. New-business pitch folders are firewalled unless the AE has been explicitly added.
- **Human-in-the-loop on every client-facing send.** The Co-Pilot does not send to clients. Commercial-terms communications get GAD review before send. Active escalations, client complaints, and at-risk renewals get senior-on-the-account review.
- **Grounded summaries only, no generated history.** The team commits to verifying every commercial number against the source system, every contract reference against the actual SOW clause, and every contact attribution against the AE's memory of the room. For the five hallucination patterns specific to account work, see the Limitations lesson in the by-department view.
- **Regulator-grounding at the policy layer, not the model layer.** ASA (UK), FTC Endorsement Guides, GDPR / UK GDPR, CCPA, and the agency's NDA obligations are AE-owned. The Co-Pilot helps with drafting; the AE owns compliance on what gets sent.

These five are non-negotiable in Phase 1 and are what makes Phase 2 (where the Co-Pilot graduates into more autonomous behaviour) earnable.

---

**The 12-Week Picture, Compressed**

Weeks 1-2 are the pilot: one Senior AE on a stable 3-5 account portfolio, three connectors, first three Sub Agents on, two weeks of measurement. Weeks 3-10 are the three-cohort rollout (pioneers, early majority, late adopters). Weeks 11-12 are settle-and-document. By week 12, 80%+ of the bench is on the Co-Pilot daily, all six Sub Agents are live, and the agency has captured the workflow patterns the team invented.

For the full rollout playbook including the skeptic protocol (the veteran AD whose accounts are her relationship, the top performer afraid of losing the moat, the junior AE worried about ramp, the Finance Director worried about billable hours), see the Rollout Across the Team lesson in the by-department view. For the close-out and what hands off to Phase 2, see the Conclusion of Co-Pilot Setup lesson in the by-department view.

---

**Looking Forward to Phase 2 and Phase 3**

Phase 2 is the AI Brain, a dept-scoped memory and RAG corpus built from the agency's status report archive, contact report history, SOW library, voice-of-client transcripts, and brand voice patterns. The Brain graduates the Inbox Triage Sub Agent from "summarises the thread" to "summarises the thread with awareness of how this client has reacted to similar threads in the past," and the Status Report Drafter from "drafts last week's state" to "drafts in the AE's voice as it has evolved across two years of this relationship." Phase 2 is months away; Phase 1 is the foundation.

Phase 3 is the Multi-Agent System: orchestrators and a Chief Agent that compose Sub Agent chains across Account Management and the Co-Pilots of other depts (Strategy, Creative, Studio, Media, PR). A QBR-prep orchestrator might call the Account History Brief Sub Agent, the Strategy Insight Surfacer, the Media Performance Summary, and the Creative Output Roundup in one chain. Phase 3 is a year out. Phase 1 is the cultural on-ramp that makes it earnable.

---

**What This Means For You**

- **For the Managing Director.** Day 1 is a low-risk launch into the production layer of the AE day. The client relationship is held, the commercial-terms gate is held, productivity lift is measurable from week one.
- **For the Head of Client Services.** A 10-week rollout with a settled close. The skeptic protocol is where you spend personal time because the veteran ADs hold the relationships the agency cannot afford to disturb. The conflict-group map is your sign-off.
- **For the Group Account Director.** This is your job for 12 weeks: cohort kickoffs, skeptic conversations, weekly audit-log review.
- **For the Account Director and Account Manager.** The Co-Pilot compresses your production layer. Friday status doc drops from 90 minutes to under 45. Monday inbox triage drops by a third. Contact reports are drafted while the meeting is fresh.
- **For the Senior Producer / Studio Manager.** The Action Item Chaser surfaces overdue items before they become fire drills.
- **For Operations / IT.** Connector setup, OAuth scopes, account-only enforcement, conflict-group map, weekly audit log review. Most technical work happens in weeks 0-2 then settles.

---

**Apply It**

If today is day 1, the next 7 days look like this. Confirm the Co-Pilot Access Map is signed. Confirm the pilot AE is briefed, the rollout owner has the kickoff invite sent, and baseline measurement is starting. Walk the GAD and Head of Client Services through the seven by-department view lessons in order before the first cohort lands. The first three Sub Agents go live in the pilot tab Monday week 1. Everything else compounds from there.
