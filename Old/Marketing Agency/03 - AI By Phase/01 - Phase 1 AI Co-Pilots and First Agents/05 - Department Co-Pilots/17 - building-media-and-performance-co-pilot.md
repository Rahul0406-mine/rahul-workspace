**Overview**

This lesson sits at the top of the by-phase view of your Media & Performance Co-Pilot. It assumes you have finished the by-department view (the seven lessons from Foundation for Department Co-Pilots & Costs through Conclusion of Co-Pilot Setup) and are now standing at day 1 of the Phase 1 rollout. The purpose here is to pull the thread together at synthesis altitude, name the four to six dept-scoped Sub Agents that will land inside the Co-Pilot, and describe what changes on day 1 for the team's IC role (the Senior Planner, the Performance Lead). This is a navigator, not a re-walk of the by-department view.

---

**What "Building the Co-Pilot" Means Right Now**

In Media & Performance, building the Co-Pilot is not building a model. It is wiring a frontier-model chat surface (Claude, Microsoft 365 Copilot, Google Agent Space, or ChatGPT Enterprise) to the systems the team already opens every day, then scaffolding the first four to six Sub Agents inside it under heavy human review.

Day 1 has three concrete commitments:

- **The Co-Pilot reads from the productivity stack, not the bid managers.** Email, calendar, drive folder of dashboard exports, the media planning system (Mediaocean, Prisma, Lumina). Meta Ads Manager, Google Ads, LinkedIn Campaign Manager, TikTok Ads, DV360, Amazon DSP stay disconnected for all of Phase 1. The Permissions & Access Control lesson in the by-department view treats that boundary in depth.
- **The Co-Pilot drafts; the human ships.** Every client email, performance summary, and plan-update note is reviewed and sent by a named person. No autonomous sends. No autonomous spend changes. The Limitations lesson explains why review-then-send is the deliberate throughput ceiling.
- **Four to six dept-scoped Sub Agents scaffold the Co-Pilot as chat-callable patterns, not background automations.** The team member asks; the Sub Agent runs; the human reviews. The Brain in Phase 2 will sit on top of the same architecture.

If the team signs up to these on day 1, the rollout is buildable inside the 12-week window the Conclusion of Co-Pilot Setup lesson lays out.

---

**The First 4-6 Sub Agents That Land Inside the Co-Pilot**

A Sub Agent in Phase 1 is a named pattern the Co-Pilot can run on demand, with a clear scope, a clear trigger, and a named human reviewer. It is not a background process. It is not autonomous. It is the first scaffolding that the broader Multi-Agent System in Phase 3 will eventually compose into orchestrators.

The Media & Performance Co-Pilot ships with these:

- **Brief Reader.** Drafts a structured media brief from a raw client RFP or campaign request, mapped into the agency's standard brief template. Surfaces the questions the brief leaves unanswered (audience definition, KPI hierarchy, budget caveats, market priorities) so the planner can chase them before the strategy work starts. Human reviewer: Senior Planner or Strategy Director.
- **Pacing Summariser.** Reads the dashboard export the team puts in the connected drive folder, summarises pacing against plan ("87% pacing, 12% CTR lift week-on-week, top three creatives are X, Y, Z, three line items underspending"), and flags the line items that need a trader's eye. Does not raise bids. Does not move budgets. Human reviewer: Performance Lead or Senior Trader.
- **Performance Summary Drafter.** Drafts the weekly client performance summary in the planner or buyer's voice, with every number explicitly cited to the dashboard export it came from. Human reviewer is required to verify every number against the live dashboard before the summary leaves the agency.
- **Inbox Triager.** Summarises long client threads ("what was asked, what was answered, what is still open"), drafts replies the team member dictates the intent of, and pulls recent emails on a given client or campaign before a meeting. Human reviewer: whichever Account Manager or Senior Planner owns the relationship.
- **Meeting Prep Packer.** Pulls together a one-page brief for a weekly performance call or QBR (last week's results, current pacing, open issues, next-week tests, any client-side context from the inbox). Human reviewer: the team member running the meeting.
- **Optimisation Rationale Drafter.** Drafts the written rationale that accompanies an optimisation change (audience swap, creative rotation, budget shift between line items). The Co-Pilot writes the why; the trader makes the actual change manually in the ad platform. Human reviewer: Senior Trader or Performance Lead.

Six is the upper bound for day 1. Most teams ship four (Brief Reader, Pacing Summariser, Performance Summary Drafter, Inbox Triager) in the pilot and add Meeting Prep Packer and Optimisation Rationale Drafter once the cohort-1 pioneers ask for them. The Pilot Example lesson in the by-department view spells out which to ship first and why one Senior Planner running these for a fortnight is enough to know whether the rollout is real.

---

**What Changes on Day 1 for the Senior Planner**

The Media & Performance IC is the role this Co-Pilot is centred on. For a Senior Planner staffed on three to five active clients, here is what changes the morning the Co-Pilot is provisioned:

- Morning inbox triage on three clients compresses from 30 minutes to about 10. The planner asks the Inbox Triager what changed overnight, reads the summaries, dictates reply intents, reviews the drafts, sends.
- Weekly performance summary work moves from a 90 to 180 minute block per client to a 30 to 45 minute block. The Performance Summary Drafter pulls from the dashboard export; the planner verifies every number against the live dashboard (this step does not move) and edits the narrative.
- A new RFP no longer eats the morning. The Brief Reader produces a structured response template with unanswered questions flagged. The planner spends time on the strategic angle.
- Plan-update logging stops being the thing that slips. Decision notes get logged against the campaign from the conversation that just happened.
- Thursday pacing call prep becomes 10 minutes instead of 45. The Meeting Prep Packer assembles results, pacing, open issues, and proposed tests.

What does not change: the trader's read on the auction, the planner's strategic angle on a brief, the client relationship. The Co-Pilot does the structuring layer around them.

---

**What the Team Commits To**

To get there, the team commits to the following on day 1:

- **Access parity.** The Co-Pilot inherits each team member's permissions exactly, scoped per client. Cross-client benchmark documents stay scoped to the team that authors them. The Permissions & Access Control lesson in the by-department view documents the connector checklist in full.
- **Ad-platform exclusion.** Meta Ads Manager, Google Ads, LinkedIn Campaign Manager, TikTok Ads, DV360, Amazon DSP, the trade desks: none of these connect in Phase 1. The Operations Lead and Managing Director co-sign the exclusion before go-live.
- **First-party audience data exclusion.** Customer match lists, hashed emails, server-side conversion feeds, pixel data: none are reachable in Phase 1. GDPR, UK GDPR, and CCPA posture is held by not connecting these sources.
- **Regulator-grounded outputs.** Any claim that touches ASA, FTC Endorsement Guides, CARU, COPPA, IAB standards, or AdChoices is verified against current source by a human before include.
- **Number verification.** Every performance number in a client-facing deliverable is verified against the live dashboard by the named human before send.
- **Audit-log review.** Every Co-Pilot action lands in the audit log under the team member's name. The Operations Lead reviews weekly.

These commitments are the floor. The Rollout Across the Team lesson in the by-department view shows how the three-cohort pattern carries them through the 10-week rollout.

---

**How This Fits Into the Broader AI Rollout**

The Co-Pilot is Phase 1. Two phases follow.

- **Phase 2, the Brain.** The dept's accumulated context (every brief, plan, performance summary, optimisation rationale, client preference) becomes a retrievable corpus with retrieval-augmented generation on top. The Co-Pilot stops asking the planner for context and starts answering from dept memory. The Phase 1 Sub Agents get smarter because they have a corpus to ground on. The live-spend boundary is reviewed at Phase 2 start and may or may not move with explicit governance signoff.
- **Phase 3, the Multi-Agent System.** Orchestrators compose the Sub Agents into chains (a Weekly Performance Orchestrator runs Pacing Summariser, Performance Summary Drafter, and Optimisation Rationale Drafter in sequence under review, then drafts the client email). A Chief Agent for the dept sits above them. The trader is still the executor on every live-spend change.

Phase 1 is what makes Phase 2 and Phase 3 land cleanly.

---

**What This Means For You**

- **For the Managing Director / Head of Media**: Phase 1 is a 12-week investment with a productivity lift of 3 to 6 hours per team member per week. The spend governance line is held throughout because the bid managers never connect. By week 12 you have the cultural runway for Phase 2.
- **For the Media Director / Performance Lead**: the four to six Sub Agents are the architecture for the next 10 weeks. Brief Reader, Pacing Summariser, Performance Summary Drafter, Inbox Triager ship first. Optimisation Rationale Drafter earns the most trust with the trader cohort. The Pilot Example lesson shows the two-week test.
- **For the Senior Planner / Performance Lead IC**: day 1 changes your morning inbox triage, weekly performance summaries, and RFP reading. Your strategic angle, client relationships, and auction read do not change.
- **For Operations / IT / Trafficking Lead**: connector configuration, audit-log review, off-boarding automation, ad-platform exclusion sign-off. The Permissions & Access Control lesson is the operational spec.
- **For the Veteran Trader**: nothing about your auction read, bid strategy, or client relationship changes. The Co-Pilot drafts the rationale; execution stays in your hands, in the ad platform.
- **For the Junior Analyst**: drafting reps move to directing the Co-Pilot and verifying its numbers. That is the right shape for the next ten years of your career.
- **For the Compliance / Legal-Adjacent Lead**: GDPR, UK GDPR, CCPA, ASA, FTC, EU AI Act posture is held by access parity plus first-party data exclusion plus regulator-grounded verification. Forensic trail lives in the audit log under each team member's name.

---

**Apply It**

Block 60 minutes this week with the Media Director, the Operations Lead, and the IT lead. Walk through the four Sub Agents the pilot will ship (Brief Reader, Pacing Summariser, Performance Summary Drafter, Inbox Triager) and the two that ship to cohort 2 (Meeting Prep Packer, Optimisation Rationale Drafter). Confirm the named human reviewer for each. Confirm the ad-platform exclusion list. Then move to the next lesson and look at the five to seven Co-Pilot workflows you can ship this week, which are the working surface of those Sub Agents.
