**Overview**

The primary objective of Phase 3 is a marketing agency where the full operation runs on Multi-Agent Systems coordinating Sub Agents across departments, with autonomy bounded by policy and human-in-the-loop gates at every craft, brand-safety, and client-impacting decision. A narrower goal than "use AI everywhere," and what the MD, ECD, ADs, Executive Producer, and AI Champion are accountable for at the end of the rollout. This lesson defines what "full operation" means, what "coordinating" means in practice, where the policy and human gates sit, and how you know you have reached it.

---

**The Objective In One Sentence**

By the end of Phase 3, every workflow that crosses more than one Sub Agent runs under a named orchestrator, every craft and client-impacting decision has a documented human-in-the-loop gate, and every action lands in an audit log a client procurement team, a holdco firm-risk officer, or an indemnity insurer can follow. The Chief Agent sits above dept orchestrators and routes cross-dept work. Senior Writers, CDs, ADs, and Producers spend their day on craft, strategy, and client relationship, supervising orchestrators rather than running workflows by hand.

That sentence is the deliverable. The rest of this lesson breaks it down.

---

**What "Full Operation" Means For A Marketing Agency**

"Full operation" does not mean every workflow has an orchestrator. It means the workflows that drive new business, defend retainer revenue, protect creative craft, manage production margin, and protect the agency from confidentiality breaches are orchestrator-driven. Concretely:

- **The pitch lifecycle is orchestrated.** From inbound RFP through pitch delivery, Pitch to Win coordinates prospect intel, competitive teardown, strategic territory, creative concept, deck assembly, and rehearsal prep. The MD, ECD, and Strategy Lead approve the policy. The team presents with judgement on top of the orchestrator's work, not from a blank page at midnight.
- **Brief-to-concept is orchestrated, with tight craft gates.** Brief to Concept runs separately because the craft bar is higher. Brief interrogation, audience research, reference gathering, territory exploration, first-round concept boards. Every brand-voice and creative-direction decision has a mandatory human-in-the-loop gate held by the CD and Senior Writer.
- **Concept to production is orchestrated end-to-end.** Production feasibility, vendor shortlisting, budget shaping, schedule drafting, Frame.io and DAM setup. Removes the manual chasing that leaks margin on every shoot above a threshold. The Executive Producer and Studio Operations Lead own it.
- **At-risk accounts are saved by an orchestrator, not by memory.** Client Save reads the Account Brain's at-risk signals weekly, drafts re-engagement plays, schedules outreach, and escalates accounts needing MD intervention or ECD creative refresh. AD approves the plays; the MD steps in on escalation.
- **Studio resourcing and freelancer roster health are orchestrated.** Studio Resource Planning reads capacity, conflict-of-interest blocks, ramp signals, and burnout indicators; drafts resourcing proposals; flags freelancers falling off the roster. Studio Operations Lead and ECD jointly own the policy.

Deliberately not orchestrated: one-off MD relationship moves, ECD interventions at chemistry meetings, partner-level client conversations, holdco moves, and anything where the value is in the human's taste, presence, or relationship. Orchestrate the workflows that compound, not every workflow.

---

**What "Coordinating Across Depts" Means**

Coordination is the difference between Phase 2 and Phase 3. In Phase 2 each Sub Agent runs in isolation and the AD or Executive Producer is the integration layer. In Phase 3 the orchestrator is the integration layer within a dept; the Chief Agent is the integration layer across depts.

- **Within a dept.** The orchestrator owns workflow state. Pitch to Win knows the RFP is at the creative-territory step, the strategy Sub Agent's output went to the creative concept Sub Agent at 09:14, and the ECD has three territories pending review. One source of truth per workflow.
- **Across depts.** The Chief Agent reads every dept Brain and routes cross-dept work. An inbound RFP that touches strategy, creative, production feasibility, and margin does not need four separate human handoffs in Slack - the Chief Agent threads the routing and dept orchestrators handle their slices. MD sees the cross-dept view; dept heads see their dept view; ICs see their craft view.
- **Identity flows through every layer.** Entra ID, Okta, or Google Workspace identity flows from the human through the orchestrator through the Sub Agent into the Brain and out to Asana, Monday, Wrike, Frame.io, Bynder, Adobe CC, and the brand-voice corpus. Every action attributed. No service-account hand-waving, no freelancer-laptop shortcut bypassing the NDA register.

Coordination is where Phase 3 ROI lives. Work that needed three people on a Teams call to align becomes a single orchestrator-driven workflow with three approvers signing off in their own time. Wall-clock time from RFP to pitch-ready deck drops; senior attention is reserved for chemistry, craft, and client relationship.

---

**What "Bounded By Policy" Means**

Autonomy is not unlimited - it is bounded by policy bands the dept leads and AI Champion set per orchestrator.

- **Three-band policy is the default.** **Draft-and-send** for low-risk, high-frequency actions (internal updates, log writes to Asana or Monday, Frame.io comment summaries). **Draft-and-route** for medium-risk (client-facing status emails, internal creative reviews, vendor RFQs, freelancer bookings). **Escalate-to-human** for novel or high-stakes (creative-territory sign-off, client-facing concept language, MSA-touching scope changes, MD save plays).
- **Craft and client-impacting decisions always have a human gate.** Brand voice, creative direction, on-camera or on-air language, and anything a client could see route to a named human (CD, Senior Writer, AD). The orchestrator drafts; the craft owner signs. This is the gate that protects the moat.
- **Confidentiality is enforced at the orchestrator, not just the Brain.** Pitch to Win for an inbound auto brand brief does not surface that prospect to the team on the competing auto brand, even if a Sub Agent could technically access the data. Freelancers rotating onto the brief inherit the confidentiality posture automatically.
- **Policy is reviewable monthly.** AI Champion, ECD, and ADs jointly review each orchestrator's bands monthly for six months, quarterly after. Bands tighten when an exception is missed; loosen when a high-approval-rate action has earned more autonomy. Living document.

The point of the boundary is auditability. A client procurement review, a holdco firm-risk audit, or a CMO asking "show me how this concept got made" can see what the orchestrator was allowed to do, what it did, who approved it, and what the policy was at the time.

---

**How You Know You Have Reached The Objective**

Phase 3 is done when these are all true and have held for one full quarter:

- **The five orchestrators are live, owned, and used.** Each named (Pitch to Win, Brief to Concept, Concept to Production, Client Save, Studio Resource Planning), each with a named owner, each running against its dept Brain, each with a recent month of policy-exception reviews on file.
- **The Chief Agent is live for cross-dept work.** Routing work, querying dept Brains, surfacing patterns the MD, ECD, and ADs use weekly. Pipeline, retainer-health, studio-capacity, and margin in one view.
- **Policy bands exist and have been reviewed at least twice.** Each orchestrator has documented draft-and-send, draft-and-route, and escalate-to-human bands, signed off by AI Champion plus dept owners. Brand-voice gates explicitly named and held by the ECD.
- **The audit log is complete and tested.** Every action attributable to a human via Entra ID or Okta. A quarterly Chinese-wall access test passes. A "show me how the work was made" request can be answered in under one business day.
- **Senior time has shifted.** Senior Writers, CDs, ADs, and Executive Producers spending measurably more time on craft, strategy, and client relationship and less on stitching workflows. Awards entries, retainer renewals, and pitch-win rates show the lift on a dashboard, not in anecdote.

If any one is missing, Phase 3 is in progress, not done. The honest partner-meeting framing is "four of five orchestrators live, Chief Agent in pilot, policy review cadence holding, audit log green, senior time shift measurable in Creative and New Business but not yet Production" rather than "we are AI-native."

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** The operating-leverage step. Done well, it is the difference between an agency that scales revenue per head and one that scales by hiring more heads. Done badly, it is a holdco firm-risk escalation or a client-confidentiality headline. Fund the governance investment alongside the orchestrator investment.
- **For the Executive Creative Director.** You own the craft gate on Brief to Concept and the creative quality bar on Pitch to Win. Your monthly review of policy bands on these two is the single most important craft-governance ritual in Phase 3. Block the time. Bring the CDs. The awards profile and brand-voice moat live or die on this discipline.
- **For the Account Director.** You own Client Save and co-own the client-facing voice of every orchestrator touching your accounts. Your sign-off on policy bands per account protects the trust the CMO has in your agency. Retainer renewals, next briefs, and procurement referrals flow through it.
- **For the Executive Producer and Studio Operations Lead.** Jointly own Concept to Production and Studio Resource Planning. EU AI Act classification on freelancer-decision orchestrators, GDPR enforcement on freelancer data, audit-log integrity, NDA-register integration. Your sign-off is the difference between shipping Phase 3 and shipping a confidentiality incident.
- **For the AI Champion.** Make the objective concrete and visible. Build the dashboard. Five orchestrators, owner, status, policy review date, last exception, audit-log health, senior time-shift metric, brand-voice gate health. Show it weekly.
- **For the Senior Writer, Designer, Account Manager, or Strategist (IC).** Your day is supervising orchestrators rather than running workflows. The new craft is policy-band writing - describing your judgement, taste, and brand-voice instincts clearly enough that the orchestrator can act inside the band and surface what falls outside. ICs who can do that scale with the agency.

---

**Apply It**

Write the one-sentence objective for your dept's contribution to Phase 3. Name the orchestrator, the Brain it runs against, the policy bands you will set, and the metric you will use to know it is working. If you cannot write that sentence cleanly, the rest of this section is where you find the pieces.
