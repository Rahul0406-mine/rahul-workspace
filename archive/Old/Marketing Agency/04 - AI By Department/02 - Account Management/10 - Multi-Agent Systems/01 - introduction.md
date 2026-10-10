**Overview**

Phase 3 introduces the Multi-Agent System to Account Management, the third surface in the rollout after the Co-Pilot in Phase 1 and the Account Brain in Phase 2. This is the moment the Sub Agents your Account Directors, Account Managers, and Group Account Directors have been reviewing for 12 to 18 months stop running as one-off helpers and start coordinating against the workflows that actually decide whether retainers renew: account health monitoring, save plays on wobbling clients, scope renegotiation, exec sponsor outreach, retainer renewal prep, and the weekly status-and-sentiment pass across the portfolio. The orchestrator does the stitching. The Account Director supervises rather than chasing eight Slack threads and five Asana boards on a Friday afternoon. This lesson frames what changes for the Account Management dept specifically, and what has to be true before Phase 3 starts here.

---

**What Phase 3 Means for Account Management**

Account Management is where Phase 3 most directly defends agency revenue, because the retainer book is where 60 to 80 percent of agency revenue lives, and silent churn is what kills it. The new surface lets you do three things you could not do in Phase 2:

- **Run continuous portfolio health monitoring.** The Account Health Monitor Sub Agent that shipped in Phase 2 ran on a single account at a time when an Account Director asked. The Phase 3 orchestrator runs it nightly across every active retainer, aggregates signals into a rolling per-account score, and surfaces the threshold breaches by 8am the next morning. The Group Account Director walks into Monday with the portfolio picture already assembled.
- **Stitch save plays end-to-end.** Spotting a wobble used to surface through a Sub Agent. Drafting the save play, the exec sponsor outreach, and the scope renegotiation was three more Sub Agents in three more inboxes. The Account Health Save Orchestrator chains them under one workflow, with HITL gates at every client-facing artefact and a structured decision brief at every fork.
- **Lift the Account Director up the value chain.** The status-report-builder and timeline-chaser work compresses. The Account Director's freed-up hours move to chemistry-meeting prep, the difficult-client conversation, the relationship craft, and the retainer renewal pitch.

The Account Management orchestrator is usually wave 2 of the agency's Phase 3 rollout, after Pitch to Win and Concept to Production ship. The reason it follows rather than leads is the craft sensitivity: every client touchpoint an orchestrator generates carries the Account Director's signature, and the policy bands take longer to calibrate than a craft-internal workflow.

---

**The Account Management Orchestrator and the Sub Agents It Calls**

The dept ships one orchestrator in Phase 3: the **Account Health Save Orchestrator**, owned by the Account Director with the Managing Director on escalation. It coordinates four Sub Agents you already shipped:

- **Account Health Monitor Sub Agent.** Aggregates signals from Asana / Monday / Wrike (scope creep, deadline slips), Slack and email (response-time lapses, sentiment shifts), the brief intake log, Frame.io review cycles, finance (billing disputes, payment slowdowns), and the satisfaction-survey cadence. Produces a per-account rolling health score with structured provenance. Runs nightly at L2 within an approved policy envelope.
- **Save Play Drafter Sub Agent.** When a score breaches threshold, drafts the recommended play grounded in what worked on similar accounts: account replan, scope renegotiation, exec sponsor outreach, creative refresh, fee-structure renegotiation, or deliberate stand-down. L1 with Account Director approval.
- **Exec Sponsor Sequencer Sub Agent.** Drafts the exec sponsor outreach when the play calls for MD or ECD intervention. Reads relationship history, prior touchpoint cadence, chemistry-meeting notes, awards and press the client has been part of. L1 throughout; the MD always reviews and sends from their own inbox.
- **Scope Renegotiation Drafter Sub Agent.** Drafts the SOW variation, revised deliverables, revised fee, and client-facing rationale. L1 with Account Director plus MD plus (where required) Finance Lead co-sign.

What is not on the list: a "client email auto-sender." Phase 3 in Account Management is not where outbound client communication goes autonomous. Every client-facing artefact carries an HITL gate. The orchestrator drafts, the Account Director decides.

---

**The Account Brain Underneath**

The orchestrator reads from the **Account Management Brain**, the dept-level intelligence layer you built in Phase 2. The Brain holds account history, retainer terms, exec sponsor relationship history, prior save plays and outcomes, scope-creep patterns, satisfaction-survey trends, key client contacts and turnover history, prior brief patterns, and review-cycle dynamics. For commercial decisions the orchestrator also queries the Finance and Operations Brain for SOW history, fee structure history, profitability per account, and prior scope-variation history.

No Account Brain, no orchestrator. The orchestrator without the Brain underneath is the brittle-Sub-Agent failure mode from Phase 2 scaled up, and in Account Management that failure mode is a tone-deaf message reaching a wobbling client's CMO at the worst possible moment.

---

**What Has To Be True Before Phase 3 Starts in This Dept**

Three preconditions before the Account Health Save Orchestrator can ship:

- **The Account Brain is production-grade.** Account Directors are already using it weekly to pull retainer history, exec sponsor notes, prior save-play outcomes, and scope-creep timelines. If the dept still works off shared Google Docs and inbox archaeology, the orchestrator on top of that has nothing to ground against.
- **The four Sub Agents have a track record.** Each has been running under Phase 2 governance for at least three months at a measurable approval rate. Account Directors trust the Health Monitor's signals, the Save Play Drafter's recommendations, the Sequencer's tone on exec outreach, and the Renegotiation Drafter's SOW variations.
- **Co-Pilot adoption inside the dept is above 70%.** Account Directors and Account Managers are already working with AI inside the project management tool, Slack, Outlook or Gmail, and the satisfaction-survey tooling. An orchestrator that runs a multi-step continuous workflow on top of a dept that ignored Co-Pilot will get switched off inside a fortnight.

Agencies that respect these preconditions ship the Account Management orchestrator in months 18 to 24. Agencies that compress end up with a save-play draft reaching the wrong client, an Account Director publicly contradicting it, and a partner-meeting freeze on the rest of Phase 3.

---

**What This Means For You**

- **For the Managing Director.** Phase 3 in Account Management is where retainer-defence economics start to shift. The save plays that used to fire late (or not at all) now fire on the morning of the threshold breach. Plan to sponsor the orchestrator personally on the first three save plays it runs, then step back to the escalation role. The agencies that ship this orchestrator cleanly hold their retainer book through a downturn; the ones that do not lose two or three large clients to silent churn before noticing.
- **For the Group Account Director / Account Director.** The orchestrator is yours. You set the policy bands for each retainer (tone, escalation preference, contractual notification triggers, fee-change thresholds). You approve every client-facing artefact. The recovered hours go to the chemistry meeting on the renewal pitch, the difficult conversation with the wobbling CMO, and the relationship craft that an orchestrator cannot do.
- **For the Account Manager.** Your day changes the most. The status-report stitching, the morning portfolio scan across eight tools, the inbox archaeology for last quarter's scope-creep notes - all orchestrator-driven now. Your role moves toward exception handling, sentiment reading, and the relationship craft that compounds into Senior Account Manager and Account Director. Writing the policy band on your accounts becomes part of the job.
- **For the AI Champion.** Keep the dept from over-policing the orchestrator. The Account Director's instinct will be to approve everything by hand for the first quarter. That defeats the point. Help set L2 thresholds on the safe loops (nightly portfolio sweeps, internal-only health-score dashboards) and keep L1 on every client-facing artefact.
- **For the Studio Operations Lead.** Contractual notification triggers are yours to enforce. Every retainer carries clauses on material scope changes, fee changes, and termination-adjacent moves. The orchestrator surfaces the relevant clause when the save play touches it; you confirm the humans on the approval chain are present.

---

**Apply It**

Write one sentence per Sub Agent in the Account Management chain naming the trigger that fires it, the Brain it reads, and the HITL gate that holds. If you can do this for all four Sub Agents in 10 minutes, the dept is ready for the orchestrator. If even one Sub Agent is fuzzy on its Brain or its HITL gate, the dept is still in Phase 2 governance and Phase 3 here would be premature.
