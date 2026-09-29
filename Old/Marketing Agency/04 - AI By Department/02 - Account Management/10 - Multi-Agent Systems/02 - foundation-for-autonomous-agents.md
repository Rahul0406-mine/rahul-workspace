**Overview**

Phase 3 adds a third surface to the Account Management dept's stack: the Multi-Agent System, where existing Sub Agents stop running in isolation and start coordinating under an orchestrator against the workflows that decide retainer health. This lesson sets the foundation for the section from the Account Management point of view: what an autonomous agent is at retainer-portfolio scale, how it differs from the Co-Pilot the Account Director uses inside Outlook and Asana and the Account Brain that Account Managers query weekly, what "autonomous" actually means when the artefact in question is a client-facing scope renegotiation, and why the right unit of Phase 3 work here is one dept orchestrator coordinating four existing Sub Agents, not a brand-new fleet.

---

**The Three Surfaces, Now Coordinated**

Account Management has already shipped two surfaces. Phase 3 adds the third.

- **Co-Pilot (Phase 1's surface).** Chat-driven assistant inside the tools the Account Director already uses: ChatGPT or Claude for status-update drafting, the inline AI in Asana, Monday, or Wrike, Granola or Otter for client-call summaries, the Outlook or Gmail Copilot for inbox triage. One status report, one meeting recap at a time. Drafts on demand, forgets between sessions.
- **Account Brain (Phase 2's surface).** Dept-level intelligence layer with persistent memory across the retainer portfolio. Holds account history, retainer terms, exec sponsor relationship history, prior save plays and outcomes, scope-creep patterns, satisfaction-survey trends. Identity-aware, audit-logged, role-scoped. Chinese walls between competitor accounts hold at retrieval.
- **Multi-Agent System (Phase 3's surface).** The Account Health Save Orchestrator coordinates the four Account Management Sub Agents into a continuous portfolio-level workflow. Account Health Monitor feeds Save Play Drafter feeds Exec Sponsor Sequencer or Scope Renegotiation Drafter, with HITL gates at every client-facing artefact and policy thresholds on the internal loops.

Sub Agents are the cross-phase axis. What graduates is autonomy level and orchestration. Phase 1 shipped Sub Agents that always proposed; Phase 2 expanded them to read the Account Brain; Phase 3 introduces the orchestrator pattern that lets one Sub Agent's output feed another's input across the full save workflow.

---

**What "Autonomous" Means in Account Management**

Autonomy is a continuum, not a switch. The platform models three levels and the dept uses all three deliberately:

- **L1 - Propose only.** The Sub Agent drafts; the Account Director or Managing Director approves before anything reaches the client. Every save play, every exec sponsor outreach, every SOW variation, every renegotiation rationale sits in a review queue. Every client-facing artefact lives here.
- **L2 - Act within policy, review out-of-band.** Used for the safe loops: the nightly portfolio health sweep, the per-account rolling score update, the internal Slack ping when a threshold is breached, the structured signal aggregation across tools. The dept reviews exceptions on Monday, not every nightly run.
- **L3 - Act and notify.** Used sparingly. Examples: the Account Manager's morning dashboard auto-refresh, the calendar hold for renewal-pitch prep, the Asana ticket auto-created when a billing-dispute signal fires. Never for outbound client communication.

Most Account Management Phase 3 work lives at L2 internally and L1 on the client-facing side. The big shift from Phase 2 is not "the agent now sends emails to clients" - it is "the Account Director approves the save-play playbook once a quarter and the orchestrator runs the surveillance against it nightly." Senior time moves from per-action review to policy review, exception handling, and the relationship craft AI cannot do.

---

**Why Account Management Has Its Own Phase 3 Constraints**

The Account Management dept has the highest client-relationship exposure in the agency, and the orchestrator design reflects it:

- **Every artefact carries the Account Director's signature.** A tone-deaf save play reaching a wobbling CMO is the loss of the account. HITL gates on outbound client communication are non-negotiable and platform-enforced.
- **Per-retainer tone calibration.** The Coke account does not sound like the regional charity. Each retainer has its own communication tone, escalation preference, and confidentiality posture. The policy envelope for the Save Play Drafter and Sequencer is per-account, not dept-wide.
- **Contractual notification triggers.** Most retainers carry clauses on material scope changes, fee changes, and termination-adjacent moves. The orchestrator surfaces the relevant clause when the save play touches it, routes the Studio Operations Lead or COO into the approval chain, and refuses to ship the artefact without sign-off. Clause-surfacing is hard-coded, not policy-tunable.
- **Confidentiality between competitor accounts.** A save play on the Toyota account cannot retrieve signals from the Honda account. The Brain enforces this at retrieval; the orchestrator inherits it.
- **Sentiment is a craft read, not a metric.** The Health Monitor produces a score; the Account Director reads the room. The orchestrator surfaces what it can quantify (response-time lapses, scope-creep events, NPS drift); it does not pretend to know what the CMO meant in last Tuesday's meeting.

The dept that respects these constraints ships cleanly. The ones that automate outbound client communication or let the orchestrator widen across competitor accounts end up in a client incident inside the first month.

---

**What Phase 3 Looks Like in Practice for Account Management**

A representative independent or mid-sized agency past 50 people ships one orchestrator in this dept:

- **Account Health Save Orchestrator.** Coordinates the four Sub Agents end-to-end against the continuous retainer-portfolio workflow. L2 on the nightly safe loops; L1 when save-play and outreach loops fire on threshold breach. Owned by the Account Director with the MD on escalation, Studio Operations on contractual notification, and the Finance Lead on fee-change co-sign. Reads the Account Brain and the Finance and Operations Brain.

The dept does not ship five orchestrators. Account Management is one continuous portfolio loop with multiple play-type branches, not five distinct cycles. One orchestrator with a clear owner, policy envelope, and HITL gates is what the dept needs.

---

**Where the Account Management Orchestrator Lives in the Stack**

The orchestrator is not a new vendor purchase. It is a coordination layer that calls existing pieces:

- **The Account Brain underneath.** The orchestrator reads the Brain for memory and grounding before every step. No Account Brain, no orchestrator.
- **The four Sub Agents above.** Account Health Monitor, Save Play Drafter, Exec Sponsor Sequencer, Scope Renegotiation Drafter. The orchestrator composes them; it does not replace them.
- **The connector layer.** Asana, Monday, or Wrike for project signals; Slack and the email tool for sentiment; Frame.io for review-cycle dynamics; the finance system (Workamajig, Xero, NetSuite, or the holdco's) for billing-dispute signals; the satisfaction-survey tool. Ideally MCP-compliant.
- **Identity and audit.** Entra ID, Okta, or Google Workspace for identity; the LLM gateway for prompt routing, audit logging, and per-action provenance. Every step logged.
- **The runtime.** Claude managed agents, OpenAI responses, or self-hosted Temporal. Implementation detail; the orchestrator pattern is the same across them.

A clean architecture has one orchestrator, drawing from the Account Brain, calling four Sub Agents, logging to the same audit boundary the Brain uses. A messy one parses free-text Sub Agent responses and bypasses audit. The messy version does not survive the first holdco data-handling audit.

---

**What This Means For You**

- **For the Managing Director.** Phase 3 in Account Management is where retainer-defence economics shift. Ship one orchestrator here, prove the pattern across three save plays, then expand the policy envelope. Two orchestrators per dept on day one is not the answer.
- **For the Account Director / Group Account Director.** The orchestrator is yours. Per-retainer policy bands, HITL gates, and workflow shape are your call. Get your most opinionated Senior Account Manager and most cautious Studio Operations Lead to both sign off. If they disagree on a band, it is not ready for the floor.
- **For the Account Manager.** The morning-portfolio-scan and status-report stitching work compresses; the exception-handling, sentiment-reading, and relationship craft expand. The Senior Account Manager path now runs through policy-writing, not just account-handling.
- **For the AI Champion.** Phase 3 here is mostly a policy and audit project. Every L2 loop needs a written envelope, a documented HITL gate, a logged audit trail. Per-retainer policy is the right unit.
- **For the Studio Operations Lead.** Contractual notification triggers, EU AI Act disclosure on any generative artefact reaching the client, and Chinese-wall enforcement between competitor accounts are gating criteria for go-live. Verify on day one; re-verify quarterly.

---

**Apply It**

For the Account Management dept, pick the one workflow that, if it ran orchestrator-driven against the Account Brain, would defend your retainer book the most. Write it in plain English: trigger (continuous portfolio sweep, or threshold breach, or a specific signal type), steps, decision points, who approves what, which contractual clauses might be in play. That workflow is the Account Health Save Orchestrator. If you cannot name it, the dept is still in Phase 2 and the Brain rollout is where the leverage still is.
