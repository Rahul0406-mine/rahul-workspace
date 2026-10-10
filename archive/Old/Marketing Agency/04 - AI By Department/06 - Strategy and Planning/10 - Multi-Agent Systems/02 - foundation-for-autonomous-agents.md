**Overview**

Phase 3 adds a new surface to the Strategy & Planning dept: the Multi-Agent System. The planning Sub Agents stop being individual tools the Strategy Lead reaches for one at a time and start coordinating under an orchestrator that owns the dept's high-leverage workflows end-to-end. This lesson sets the foundation. What an autonomous agent is at the scale of an agency's planning function, how it differs from the Co-Pilot and the Strategy & Planning Brain, what "autonomous" means when client confidentiality and framework-library IP are at stake, and why the right unit of Phase 3 work for this dept is one orchestrator on top of existing Sub Agents.

---

**The Three Surfaces Inside Strategy & Planning**

By the time Phase 3 starts, the dept already runs two AI surfaces. Phase 3 adds the third.

- **Co-Pilot (Phase 1's surface).** Chat-driven assistant inside individual planning tasks. One competitive teardown, one persona draft, one earnings-call summary at a time. ChatGPT and Claude for the Strategy Lead and senior planners, Perplexity for cited research pulls, Otter or Granola on client discovery calls. Reads on demand, drafts on demand, forgets between sessions.
- **Brain (Phase 2's surface).** The Strategy & Planning Brain. Dept-level intelligence layer with persistent memory across the framework library, prior strategy briefs per client, audience research, category and competitor pattern memory, and the strategic posture each client signed off across prior cycles. Identity-aware, audit-logged, role-scoped, NDA-respecting.
- **Multi-Agent System (Phase 3's surface).** Planning Sub Agents coordinated by a dept orchestrator into end-to-end workflows. One Sub Agent's output feeds the next. Policy thresholds and approval gates replace per-action review for narrow loops. The Chief Agent above the dept routes work when a planning question becomes cross-dept (a pitch territory that needs Strategy plus Creative plus Production input).

Sub Agents are the cross-phase axis. They exist in all three phases. What graduates in Phase 3 is autonomy level and orchestration. Phase 1 shipped 4 to 6 scoped planning Sub Agents. Phase 2 expanded the set to read from the dept Brain. Phase 3 introduces the orchestrator that calls them in sequence under explicit policy.

---

**What "Autonomous" Means Inside a Planning Dept**

Autonomy is a continuum. The platform models three levels and Strategy & Planning lives mostly at L1 and L2.

- **L1 - Propose only.** The Sub Agent drafts, the Strategy Lead or senior planner approves before anything ships. Every client-facing brief, every hypothesis, every workshop pre-read, every audience-truth statement. Stays L1 in Phase 3 for anything that touches the craft bar or leaves the building.
- **L2 - Act within policy, review out-of-band.** Sub Agent acts inside an explicit policy envelope (approved framework library, approved public-source list, approved freshness window) and out-of-band cases come back for review. Used for the dept's narrow loops: weekly category-pattern refresh, monthly framework-library calibration, public-sources monitoring on retained accounts.
- **L3 - Act and notify.** Used sparingly. Only for the lowest-risk planning-ops tasks: calendar holds, room booking, Miro board provisioning, internal-only pre-read distribution. Never for client-facing copy, hypothesis sign-off, or brief approval.

Most Phase 3 work in this dept lives at L1 with a few L2 loops. The shift is not "the planner's job goes away," it is "the Strategy Lead approves the market-scan policy monthly and the orchestrator runs the scan weekly against it." Senior craft time moves from first-pass research review to hypothesis judgement, the in-room client session, and the policy authoring work itself.

---

**Why Strategy & Planning Has Its Own Phase 3 Constraints**

The dept inherits the agency-wide constraints (client NDAs, brand-voice IP, holdco data-handling) and adds three of its own.

- **The framework library is the IP moat.** The accumulated planning frameworks and category lenses the agency has built across years are the single most differentiating asset the dept holds. The orchestrator must call them on every hypothesis-generation step. A Sub Agent that drafts a strategic territory grounded in a generic framework produces strategy that sounds like every other agency.
- **Strategic craft is publicly judged.** Strategy briefs get presented to client CMOs and CFOs. A hypothesis Sub Agent that produces an obviously model-default audience truth under the agency's strategy header does measurable damage to the client relationship. The Strategy Lead's craft gate is non-negotiable.
- **Chinese walls on competitor accounts cut deep.** If the agency holds two accounts in adjacent categories, the Chinese-wall scope on the Strategy & Planning Brain blocks cross-account retrieval at the Brain layer. The orchestrator inherits the block. Verify on day one of orchestrator go-live; re-verify quarterly.

Agencies that respect these constraints ship Phase 3 in this dept cleanly. Agencies that try to bolt autonomous strategy generation onto a Brain without Strategy-Lead sign-off get framework drift and a renewal conversation that does not land.

---

**What Phase 3 Looks Like in Practice Inside Strategy & Planning**

A mid-sized agency past 50 people usually ships one Strategy & Planning orchestrator, sometimes two.

- **The Brand Strategy Cycle Orchestrator.** Owns the annual or biannual strategy cycle on retained accounts. Coordinates the Client Context Refresher, Brand Audit Synthesiser, Market Scanner, Strategy Hypothesis Generator, and Strategy Brief Drafter end-to-end. Two hard HITL gates: Strategy Lead sign-off on hypotheses, full team sign-off on the brief. Reads the Strategy & Planning Brain, Account Management Brain, and Creative & Content Brain. Owned by the Strategy Lead.
- **(Optional) The Pitch Strategy Territory Orchestrator.** At pitch-heavy shops, a second orchestrator owns the strategic-territory build on inbound RFPs. Same Sub Agent set, tighter cycle, hand-off into the Pitch-to-Win cross-dept orchestrator. Most agencies fold this into the Brand Strategy Cycle Orchestrator's policy envelope.

The point of Phase 3 in this dept is not five orchestrators; it is one excellent orchestrator that owns the workflow the agency cannot afford to run badly.

---

**Where the Orchestrator Lives in the Dept's Stack**

The Strategy & Planning orchestrator is not a new vendor purchase. It is a coordination layer that calls existing pieces:

- **The Strategy & Planning Brain underneath.** Read at every step for framework selection, prior-cycle posture, and category memory.
- **The planning Sub Agents.** Client Context Refresher, Brand Audit Synthesiser, Market Scanner, Strategy Hypothesis Generator, Strategy Brief Drafter. The orchestrator composes them.
- **The connector layer.** Asana / Monday / Workamajig, the press-monitoring tool, earnings transcripts, the brand-tracking dashboard, Miro for workshop boards, Keynote or Figma for the brief output. MCP-compliant where possible.
- **Identity and audit.** Entra ID, Okta, or Google Workspace for identity; the LLM gateway for audit logging and per-action provenance.
- **The runtime.** Claude's managed agents API, OpenAI's responses API, or self-hosted Temporal. Implementation detail.

The clean architecture has one orchestrator drawing from the Strategy & Planning Brain, calling existing Sub Agents, logging every action to the same audit boundary. The messy version reinvents memory and bypasses audit, and does not survive the first client-procurement review.

---

**What This Means For You**

- **For the Strategy Lead / Head of Planning.** Phase 3 is where the dept's economics shift. Repeatable parts of every cycle become orchestrator-driven. Your time moves to hypothesis judgement, in-room sessions, and policy authoring. The board-relevant metric is cycles-shipped-at-craft-bar.
- **For the Senior Planner.** Notice what compresses (earnings pulls, competitor scans, brand-tracking aggregation, brief-template wrangling) and what elevates (the strategic leap, the in-room read, the awards-entry craft, the posture conversations that defend renewals).
- **For the Account Planner.** You operate the lower-stakes loops daily (market-scan refresh, framework calibration, public-sources monitoring) and co-pilot the senior planner on full cycles. The new craft is briefing Sub Agents clearly inside the policy envelope.
- **For the Studio Operations Lead.** This is mostly a policy and audit project. Every L2 loop needs a written envelope, a HITL gate, an audit trail. Chinese-wall config and framework-library IP wall are gating criteria.
- **For the AI Champion.** Keep the dept building one orchestrator well rather than two badly. The first orchestrator is the template; a second is 30 to 50 percent cheaper if patterns repeat.

---

**Apply It**

Pick the one Strategy & Planning workflow that, if it ran orchestrator-driven against the dept Brain, would move your year most. Write it in plain English: trigger (calendar event, RFP inbound, off-cycle client event), the steps the senior planner currently runs by hand, the decision points, who approves what, which framework grounding is non-negotiable, which Brain queries are in scope, where the cross-dept hand-offs sit. That workflow is your orchestrator. If you cannot name one, your Phase 2 Strategy & Planning Brain is still where the leverage is. If you can name it cleanly, the next lessons walk through how the orchestrator coordinates everything end-to-end.
