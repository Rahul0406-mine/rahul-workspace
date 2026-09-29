**Overview**

Phase 3 introduces a new surface to your agency's stack: the Multi-Agent System. It is the moment your Sub Agents stop running in isolation and start coordinating under an orchestrator, against end-to-end workflows, with explicit policy and human-in-the-loop gates. This lesson sets the foundation for the section: what an autonomous agent is at agency scale, how it differs from the Co-Pilot you rolled out in Phase 1 and the Brain you built in Phase 2, what "autonomous" actually means when client NDAs and brand-voice IP are at stake, and why the right unit of Phase 3 work is the department orchestrator coordinating existing Sub Agents, not a brand-new fleet of agents.

---

**The Three Surfaces, Now With Coordination**

You have already shipped two surfaces inside your agency. Phase 3 adds the third.

- **Co-Pilot (Phase 1's surface).** Chat-driven assistant inside individual workflows. One headline, one moodboard, one status report, one media plan, one PR pitch at a time. Reads on demand, drafts on demand, forgets between sessions. ChatGPT and Claude for senior writers and strategists, Midjourney and Firefly for art directors, Asana / Monday / Wrike inline AI, Frame.io comment summaries, Granola or Otter on client calls, Adobe Sensei inside the CC suite.
- **Brain (Phase 2's surface).** Department-level intelligence layer with persistent memory across the dept's full corpus. Identity-aware, audit-logged, role-scoped, NDA-respecting. Vector store plus retrieval-augmented generation plus connectors plus governance. The Creative Brain, the Account Brain, the Strategy Brain, the Production Brain, the Media Brain, the New Business Brain, the Talent Brain.
- **Multi-Agent System (Phase 3's surface).** Sub Agents coordinated by an orchestrator into end-to-end workflows. One Sub Agent's output feeds the next. Policy thresholds and approval gates replace per-action review for narrow, low-risk loops. The Chief Agent sits above the dept orchestrators and routes cross-dept work (the pitch that needs Strategy, Creative, Production, and New Business in one cascade).

Sub Agents themselves are the cross-phase axis. They exist in all three phases. What graduates is autonomy level and orchestration. Phase 1 ships the first 4 to 6 scoped Sub Agents per dept with heavy HITL. Phase 2 expands the set so each Sub Agent reads from the Brain. Phase 3 introduces the orchestrator pattern: a coordinator that calls multiple existing Sub Agents in sequence or parallel against a full workflow, under explicit policy.

---

**What "Autonomous" Means at a Marketing Agency**

Autonomy is a continuum, not a switch. The platform models three levels:

- **L1 - Propose only.** The Sub Agent drafts, the human approves before anything ships, posts, sends, or writes back to the system of record. Phase 1 and early Phase 2 default. Every campaign concept, every awards entry, every client status email, every media plan, every PR pitch sits in a review queue. The Senior Writer, the Creative Director, the Account Director, the Media Director, the PR Lead approve.
- **L2 - Act within policy, review out-of-band.** The Sub Agent acts inside an explicit policy envelope (approved brand-voice corpus, approved media buy ceiling, approved status-update cadence, approved freelancer roster) and only out-of-band cases come back for human review. Used in Phase 3 for narrow, low-risk loops: weekly status report distribution, internal timeline updates, asset-naming and DAM tagging, freelancer onboarding paperwork, post-shoot file routing.
- **L3 - Act and notify.** The Sub Agent acts and the responsible human sees the result on a dashboard. Used sparingly, only for the lowest-risk, most-reversible actions: meeting reminders, file delivery confirmations, internal Slack status pings, calendar holds. Never for client-facing copy, never for campaign sign-off, never for media spend authorisation, never for awards entry submission.

Most marketing-agency Phase 3 work lives at L2. The big shift from Phase 2 is not "the agent now acts alone," it is "the Creative Director approves the brand-voice policy once a month and the agent runs against it daily." Senior craft time moves from per-action review to policy review, exception handling, and the human-judgement work AI cannot do: the unexpected creative leap, the difficult client conversation, the awards-jury read of the room.

---

**Why a Marketing Agency Has Its Own Phase 3 Constraints**

Agencies do not carry the EU AI Act candidate-scoring burden Recruitment does, but they have their own non-negotiables that shape Phase 3 design.

- **Client confidentiality under NDA.** Every active brief carries a confidentiality boundary, often with explicit clauses on AI training, third-party model use, and data residency. The Brain enforces this at the retrieval layer; the orchestrator inherits it. A Sub Agent running inside the Coke account orchestrator cannot retrieve a single asset, brief, or thread from the Pepsi account, no matter how the prompt is phrased.
- **Brand voice as the moat.** The single most valuable asset your agency holds is the brand-voice corpus you have built across years of campaigns. Phase 3 orchestrators must treat brand-voice grounding as a hard requirement on every client-facing draft. A Sub Agent that hallucinates voice or pulls a Nike tagline pattern into an Adidas concept is worse than no Sub Agent at all. The Creative Brain anchors voice; the orchestrator queries it before any draft step.
- **Holdco vs independent split.** Holdco-owned shops carry parent-company data-handling policies, often with stricter LLM-vendor restrictions and tighter audit obligations. Independents move faster but carry the full compliance load themselves. The platform's policy envelope is the same shape in both cases; the thresholds differ.
- **Freelancer turnover and access control.** The freelance roster rotates weekly. Every freelancer onboarded gets time-bounded Brain and orchestrator access scoped to one client and one project; offboarding closes that access on day one through Entra ID, Okta, or Google Workspace. The Brain remains, the orchestrators remain, the campaign keeps shipping. This is the most under-discussed Phase 3 benefit at agencies with 40-plus freelancers in rotation.
- **Craft sensitivity and AI-output stigma.** A copywriter or art director who sees an orchestrator post an obvious AI-generated headline or moodboard under their client's brand will lose trust in the platform in a single afternoon. Phase 3 orchestrators must be calibrated by the senior craft owner (ECD, Creative Director, Senior Writer, Design Director) before they ship. The orchestrator that earns the ECD's signature is the one that runs in production.

The agencies that respect these constraints get to ship Phase 3 at all. The ones that try to bolt autonomous campaign-concepting on top of a Brain without ECD sign-off get a partner-meeting problem and a brand-voice incident at the worst possible client.

---

**What Phase 3 Looks Like in Practice at a Marketing Agency**

A representative independent or mid-sized agency past 50 people usually ships five orchestrators in Phase 3, one per high-leverage workflow:

- **Pitch-to-Win Orchestrator (New Business).** Coordinates the RFP-analysis, prior-pitch-pattern, creative-territory, team-shape, and chemistry-prep Sub Agents end-to-end against a single live pitch. L1 throughout because the pitch deck is craft. Managing Director and ECD review before chemistry meeting.
- **Brief-to-Concept Orchestrator (Creative).** Coordinates the brief-interrogation, brand-voice-grounding, reference-pull, moodboard, and concept-draft Sub Agents. Hands to the Creative Director at concept review. L1 to L2 mix. ECD final sign-off before any client share.
- **Campaign Production Orchestrator (Production / Studio Ops).** Coordinates the SOW, vendor-shortlist, schedule, budget-tracking, and asset-routing Sub Agents. L2 with policy gates on budget thresholds, vendor approval, and shoot-day spend authorisation. Executive Producer owns.
- **Account Health Orchestrator (Account Management).** Coordinates the scope-creep, status-cadence, satisfaction-signal, and retainer-renewal Sub Agents against each top retainer account. L1 outbound, L2 internal. Account Director reviews weekly.
- **Media Activation Orchestrator (Media).** Coordinates the plan-build, vendor-IO, trafficking, in-flight-pacing, and post-campaign-reporting Sub Agents. L2 within approved media-buy thresholds, L1 on creative changes and budget re-allocation past threshold. Media Director owns.

Each is covered as its own lesson later in this section. The point of this foundation lesson is to set the shape: Phase 3 is five orchestrators on top of existing Sub Agents, against the workflows that already matter most.

---

**Where the Orchestrator Lives in Your Tech Stack**

The orchestrator is not a new vendor purchase. It is a coordination layer that calls existing pieces:

- **The Brain underneath.** The orchestrator reads the dept's Brain for memory and grounding before every step. No Brain, no orchestrator. The Creative Brain grounds every voice-sensitive draft, the Account Brain grounds every client-comms touch, the Production Brain grounds every vendor and SOW decision, the Media Brain grounds every plan and pacing call.
- **The Sub Agents above.** The orchestrator calls existing Sub Agents (the ones you shipped in Phase 1 and expanded in Phase 2). It composes them, it does not replace them.
- **The connector layer.** Asana, Monday, Wrike, Workamajig, Frame.io, Bynder or the DAM, the brand-voice corpus, Adobe CC, Slack, Google Workspace or Microsoft 365, the media-buying platforms, the holdco's finance system. Ideally MCP-compliant so the same connector serves every orchestrator.
- **Identity and audit.** Entra ID, Okta, or Google Workspace for identity; the LLM gateway for prompt routing, audit logging, and per-action provenance. Every step is logged with who triggered it, which Sub Agent ran, what was retrieved, what brand-voice corpus grounded the draft, what was written, and which human approved.
- **The runtime.** Claude's managed agents API, OpenAI's responses API, or a self-hosted Temporal workflow. The runtime is an implementation detail; the orchestrator pattern is the same across them.

A clean Phase 3 architecture has one orchestrator per high-leverage workflow, drawing from the dept Brain, calling existing Sub Agents, logging every action to the same audit boundary the Brain uses. A messy one has each orchestrator reinventing memory and bypassing the audit layer. The messy version does not survive the first client-procurement security review or the first holdco data-handling audit.

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** Phase 3 is where AI starts showing up in agency economics, not just in the senior writer's productivity. The status-update and stitch-the-deck work becomes orchestrator-driven, and the freed-up craft time moves to client chemistry, creative leaps, and the pitches that win. Plan two to three orchestrators in year one of Phase 3, not five. Too many at once leaves you with five half-running orchestrators and the same headcount.
- **For the ECD / Creative Director.** Your Brief-to-Concept Orchestrator is yours to own. The architecture is shared; the brand-voice grounding rules, the approval gates, and the workflow shape are your call. Get your most opinionated senior writer and your most cautious account director to both sign off. If they disagree, the orchestrator is not ready for the floor.
- **For the COO / Studio Operations Lead / Firm Risk.** Phase 3 is mostly a policy and audit project, not an AI project. Every L2 loop needs a written policy envelope, a documented HITL gate, and a logged audit trail. Client NDAs, holdco data-handling clauses, and the brand-voice IP wall are gating criteria for go-live. Build the policy template once and reuse it across orchestrators.
- **For the AI Champion.** Your Phase 2 Brain rollout was the foundation. Your Phase 3 job is to translate "let's ship agents" into "let's ship one orchestrator against one workflow, prove the pattern, then ship the next." The first orchestrator is the template; the rest are 30 to 50 percent cheaper because the patterns repeat.
- **For a Senior Writer, Designer, Producer, or Account Manager.** Phase 3 changes what your day looks like. The workflows that were "log in to four systems, chase three people, stitch a deck together, then do the actual craft" become "approve policy on Monday, review exceptions through the week, spend the freed-up hours on the work that wins awards and keeps clients." Notice which of your work survives Phase 3 (the creative leap, the difficult client read, the senior judgement on the chemistry meeting) and which gets compressed.

---

**Apply It**

For your dept, pick the one workflow that, if it ran orchestrator-driven against the Brain, would move your year most. Write the workflow in plain English: trigger, steps, decision points, who approves what, which brand-voice grounding is non-negotiable. That workflow is your first orchestrator. If you cannot name one, your Phase 2 Brain rollout is still where the leverage is. If you can name three or four, the next four lessons in this section are exactly where you start.
