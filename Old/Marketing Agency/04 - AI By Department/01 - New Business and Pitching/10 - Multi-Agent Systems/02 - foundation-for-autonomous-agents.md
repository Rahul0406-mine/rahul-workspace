**Overview**

Phase 3 introduces the Multi-Agent System to New Business and Pitching. It is the moment the dept's Sub Agents stop running in isolation and start coordinating under an orchestrator, against the end-to-end pitch workflow, with explicit policy and human-in-the-loop gates. This lesson sets the foundation: what an autonomous agent is at the pitch-team scale, how it differs from the Co-Pilot the Strategy Lead has been using in Phase 1 and the New Business Brain the Head of New Business has been querying in Phase 2, what "autonomous" actually means when prospect NDAs, holdco data-handling clauses, and an unbuilt-trust prospect relationship are at stake, and why the right unit of Phase 3 work for this dept is one orchestrator coordinating existing Sub Agents, not a new fleet of agents.

---

**The Three Surfaces, Now With Coordination**

The dept has already shipped two surfaces. Phase 3 adds the third.

- **Co-Pilot (Phase 1's surface).** Chat-driven assistant inside individual pitch-prep tasks. One competitive-scan paragraph, one prospect intro line, one team-shape slide, one pricing scenario at a time. Reads on demand, drafts on demand, forgets between sessions. ChatGPT or Claude for the Strategy Lead and Head of New Business, the deck tool's inline AI for slide build, Granola or Otter for chemistry-meeting note-taking, the CRM's inline AI for pipeline notes, and Midjourney or Firefly for concept-seed visuals.
- **Brain (Phase 2's surface).** The New Business Brain, the dept-level intelligence layer with persistent memory across every prior pitch the agency has shipped, every RFP that triggered it, every territory explored, every deck shipped, every win or loss rationale, every fee captured. Identity-aware, audit-logged, role-scoped, NDA-respecting. Vector store plus retrieval-augmented generation plus connectors plus governance.
- **Multi-Agent System (Phase 3's surface).** The Pitch to Win Orchestrator coordinating the dept's Sub Agents into the end-to-end pitch workflow. One Sub Agent's output feeds the next. Policy thresholds and approval gates replace per-action review for narrow, low-risk loops (internal triage scoring, internal competitive scans, internal benchmark pulls). The Chief Agent sits above the dept orchestrator and routes cross-dept work (a pitch that needs Creative concept seeds, Production feasibility, Finance margin shape, and Talent chemistry-team availability in one cascade).

Sub Agents themselves are the cross-phase axis. They exist in all three phases. What graduates is autonomy level and orchestration. Phase 1 shipped the first scoped Sub Agents with heavy HITL. Phase 2 expanded the set so each Sub Agent reads from the New Business Brain. Phase 3 introduces the orchestrator pattern: a coordinator that calls the dept's existing Sub Agents in sequence or parallel against the full pitch workflow, under explicit policy.

---

**What "Autonomous" Means in New Business and Pitching**

Autonomy is a continuum, not a switch. The platform models three levels and the dept will use them like this:

- **L1 - Propose only.** The Sub Agent drafts, the human approves before anything reaches the prospect, leaves the inbox, gets shared in the chemistry meeting, or writes back to the CRM as a committed pursuit. Default for every prospect-facing artefact: the deck, the chemistry-meeting talking points, the pricing scenario, the team-shape page, the strategic territory, the creative concept seed, the post-pitch follow-up. The Head of New Business, the Managing Director, the Executive Creative Director, the Strategy Lead approve.
- **L2 - Act within policy, review out-of-band.** The Sub Agent acts inside an explicit policy envelope and only out-of-band cases come back for human review. Used in Phase 3 for narrow, low-risk internal loops: nightly RFP triage scoring against the agency's win-pattern signature, daily competitive-scan refresh against the active pitch list, internal pricing benchmark pulls, internal team-shape availability checks, internal Slack pitch-status pings.
- **L3 - Act and notify.** The Sub Agent acts and the responsible human sees the result on a dashboard. Used sparingly, only for the lowest-risk, most-reversible actions: pitch-room calendar holds, internal CRM stage-shift notifications, deck-template version pings, rehearsal-slot reminders to the pitch team. Never for prospect-facing copy, never for chemistry-meeting talking points, never for pricing commitments, never for territory or concept choices.

Most pitch-team Phase 3 work lives at L1. The big shift from Phase 2 is not "the agent now pitches alone," it is "the Head of New Business approves the triage policy once a month and the orchestrator runs against it daily, and the senior craft team only sees the pitches the policy says are worth their time." Senior time moves from per-RFP-triage review to policy review and exception handling, and from deck-stitching to chemistry-meeting craft.

---

**Why New Business and Pitching Has Its Own Phase 3 Constraints**

The pitch dept does not carry the same per-action regulatory burden Recruitment or Finance do, but it has constraints specific to the moment a prospect first decides whether to trust your agency.

- **Prospect confidentiality under early-stage NDA.** Every inbound RFP usually arrives with an NDA before any meaningful conversation. The Brain enforces this at the retrieval layer; the orchestrator inherits it. A Sub Agent running inside the Coke pitch workflow cannot retrieve a single RFP, prior pitch, or chemistry-meeting note from the Pepsi pitch workflow, no matter how the prompt is phrased.
- **Competing-brand conflict enforcement on inbound.** The single most pitch-killing failure mode is taking a brief from a brand that conflicts with an existing client and only spotting it after the chemistry meeting. The orchestrator's RFP Triage Sub Agent runs the conflict check against the active client roster at the moment the RFP lands, not three weeks later when the deck is half built.
- **Holdco vs independent split.** Holdco-owned shops face restrictions on which brands they can pitch against (no Coke pitch if a sister agency holds Pepsi without explicit waiver), plus parent-company data-handling clauses on every shipped pitch. Independents move faster but carry the full compliance load. The platform's policy envelope is the same shape in both cases; the thresholds and the conflict-check matrix differ.
- **Pitch-stage information asymmetry.** The prospect knows more about themselves than the agency does, the agency knows more about its own credentials than the prospect does, and the chemistry meeting is the first moment that asymmetry is bridged. A hallucinated stat about the prospect's category, or a competing-brand insight pulled from the wrong account, is a relationship-ending event in that meeting. The orchestrator must ground every prospect-facing draft in the Brain, with provenance.
- **Craft sensitivity on concepts and territories.** A Strategy Lead or ECD who sees the orchestrator put an obvious AI-shaped strategic territory or concept seed into a holdco pitch will lose trust in the platform in a single afternoon. The orchestrator must be calibrated by the senior craft owners before it ships. The version that earns the Strategy Lead's and ECD's signature is the version that runs in production.

The dept that respects these constraints gets to ship Phase 3 at all. The one that tries to bolt autonomous pitch-deck generation on top of a Brain without ECD or Strategy Lead sign-off gets a partner-meeting problem and a lost holdco pitch at the worst possible time.

---

**Where the Pitch to Win Orchestrator Lives in the Tech Stack**

The orchestrator is not a new vendor purchase. It is a coordination layer that calls existing pieces:

- **The New Business Brain underneath.** The orchestrator reads the dept's Brain for memory and grounding before every step. No Brain, no orchestrator. Every prospect-facing draft is grounded in prior-pitch patterns, win-rate by sector, and pricing benchmarks. Cross-dept queries also reach the Creative, Strategy, Production, Talent, and Finance Brains.
- **The Sub Agents above.** The orchestrator calls the six Sub Agents the dept already shipped: RFP Triage, Prospect Intel, Competitive Teardown, Strategic Territory, Creative Concept Seeding, and Deck Assembly. It composes them, it does not replace them.
- **The connector layer.** The CRM (HubSpot, Salesforce, Pipedrive, or the agency's pitch-tracker), the deck tool (Keynote, Figma, Pitch.com, Google Slides), the project management tool (Asana, Monday, Wrike), Slack, Google Workspace or Microsoft 365, the RFP intake form, the client-conflict register, and the agency's pitch archive. Ideally MCP-compliant so the same connectors serve every cross-dept cascade.
- **Identity and audit.** Entra ID, Okta, or Google Workspace for identity; the LLM gateway for prompt routing, audit logging, and per-action provenance. Every step is logged with who triggered it, which Sub Agent ran, what was retrieved from which Brain, what was drafted, and which human approved.
- **The runtime.** Claude's managed agents API, OpenAI's responses API, or a self-hosted Temporal workflow. The runtime is an implementation detail; the orchestrator pattern is the same across them.

A clean Phase 3 architecture for the pitch dept has one orchestrator running the pitch workflow end-to-end, drawing from the New Business Brain, calling the existing Sub Agents, logging every action to the same audit boundary the Brain uses. A messy one has the orchestrator reinventing memory inside the deck tool and bypassing the audit layer. The messy version does not survive the first holdco data-handling audit or the first lost-pitch post-mortem where the prospect cites a hallucinated stat.

---

**What This Means For You**

- **For the Managing Director.** Phase 3 is where AI starts showing up in new-logo economics, not just in the Strategy Lead's productivity. The triage, the stitch-the-deck, and the competitive-scan work all become orchestrator-driven, and the freed-up craft time moves to chemistry-meeting craft, pricing strategy, and the pitches that win. Plan one orchestrator in year one of Phase 3, not three. The pitch dept does not need more than one; it needs the one to work cleanly through a full pitch cycle.
- **For the Head of New Business.** The Pitch to Win Orchestrator is yours to own. The architecture is shared; the triage-scoring rules, the approval gates, the per-pitch-class policy bands, and the conflict-check matrix are your call. Get your most experienced pitch lead and your most cautious Account Director to both sign off. If they disagree on a pitch class, the policy band for that class is not ready for the floor.
- **For the Studio Operations Lead / Firm Risk.** Phase 3 in this dept is mostly a policy and audit project, not an AI project. Every L2 loop needs a written policy envelope, a documented HITL gate, and a logged audit trail. Prospect NDAs, holdco data-handling clauses, competing-brand conflict rules, and the brand-voice wall between competitor accounts are gating criteria for go-live. Build the policy template once and reuse it.
- **For the AI Champion.** Your Phase 2 New Business Brain rollout was the foundation. Your Phase 3 job is to translate "let's ship a pitch agent" into "let's ship one orchestrator against the pitch workflow, prove the pattern through three full pitches, then add cross-dept cascades." The first orchestrator is the template; cross-dept extensions are 30 to 50 percent cheaper because the patterns repeat.
- **For the Strategy Lead, Senior Strategist, or Account Director on the pitch team.** Phase 3 changes what your pitch week looks like. The workflow that was "log in to five systems, chase three people, stitch the deck together, then do the actual craft" becomes "approve the policy on Monday, review the orchestrator's outputs through the week, spend the recovered hours on chemistry-meeting rehearsal and the room read." Notice which of your pitch-week work survives Phase 3 (the territory leap, the chemistry-meeting read, the pricing call) and which gets compressed.

---

**Apply It**

For the pitch dept, pick the one pitch class that, if it ran orchestrator-driven against the New Business Brain, would move your year most. Write the workflow in plain English: trigger, steps, decision points, who approves what, which conflict-check is non-negotiable. That workflow is your first orchestrator scope. If you cannot name one, your Phase 2 New Business Brain rollout is still where the leverage is. If you can name one with confidence, the next three lessons in this section are exactly where you start.
