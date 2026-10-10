**Overview**

The Phase 2 Brain holds memory. The Phase 3 Sub Agent takes action. The interesting question is the bridge - the architecture that lets an autonomous Pitch Prep Sub Agent retrieve the right case studies from the Account Brain, or a Brand Voice QA Sub Agent pull the right principles from the Creative Brain. This lesson covers Brain-to-Agent integration: Brain as MCP server, Sub Agent as MCP client, identity and access propagation (including conflict-wall propagation), and why this separation - memory in the Brain, action in the Agent - is the architecture that scales to autonomous agency workflows. It is the design Conducting AI's enterprise Brain and Managed Agents stack are converging on, and what lets an independent agency punch above its headcount without compromising on the confidentiality discipline retainers depend on.

---

**Why Separate Memory From Action**

There is a tempting alternative where each Sub Agent owns its own knowledge - "the Pitch Prep Sub Agent has its own little memory of past pitches" - and acts on it. This pattern breaks at three to five Sub Agents per dept:

- **Memory duplication.** Each Sub Agent indexing its own slice multiplies storage, multiplies refresh complexity, and produces inconsistent answers. The Pitch Prep Sub Agent and the Capabilities Deck Sub Agent reading slightly-different copies of the same case studies is how conflicts get into client-facing material.
- **Governance fragmentation.** If memory lives in each Sub Agent, access controls, conflict walls, audit logs, and quality monitoring (Lessons 1, 2, 3) replicate per Sub Agent. The surface grows linearly and "unmanageable" lands as a leaked client deck or a wall breach.
- **Slow Sub Agent iteration.** Sub Agents iterate fast - behaviour shifts every two weeks based on what worked. Coupling memory to the Sub Agent makes every change risk a memory regression.

The right architecture: a Brain (memory) and one or many Sub Agents (action) that retrieve from the Brain. The Brain owns ingestion, embeddings, retrieval, access control, conflict walls, audit, and quality monitoring. Sub Agents own action loops and approval gates, pulling context on demand. It composes, and the senior creative trusts the Sub Agent because the Brain layer is the same one they have already calibrated.

---

**MCP As The Standard Interface**

The Model Context Protocol (MCP) has emerged as the standard interface between AI systems and their context and tools. Anthropic released it; OpenAI, major IDEs, and the enterprise stack (Conducting AI included) have converged on it. For Brain-to-Agent integration:

- **Brain as MCP server.** Each dept Brain exposes itself as an MCP server with resources (chunks scoped by access policy and conflict wall) and tools (search, citation, structured lookups). The server enforces all access controls at the protocol boundary.
- **Sub Agent as MCP client.** Each Sub Agent connects to one or more Brain MCP servers, retrieves context, then acts using its own action tools (write to Asana, file a Frame.io review request, send a Slack message, draft a deck).
- **Identity propagation.** The MCP connection carries user identity context from the Sub Agent's session into the Brain query - including client assignments and conflict-wall membership. The Brain's retriever applies the user's access scope, not the Sub Agent's identity. A Sub Agent acting on behalf of a senior creative on Client X cannot retrieve content from a conflict-walled Client Y, even if the Sub Agent is configured broadly.
- **Audit trail per MCP call.** Every request and response is logged. SOC 2 evidence, client info-sec data, incident-response trail in one stream.

A Sub Agent does not need its own custom integration into Asana, Frame.io, Bynder, or the brand voice corpus - it talks to the Brain via MCP, and the Brain already has those pipelines. The first Sub Agent is the slow one; the tenth is fast because the Brain has done the data work.

---

**Worked Example: The Pitch Prep Sub Agent**

Consider an Account Sub Agent that prepares pitch credentials briefs for the Account Director ahead of every new-business pitch:

- **Trigger.** Runs on a schedule (every Friday for the next two weeks of pitches) or on demand when the AD clicks "prep brief".
- **Identity context.** Runs on behalf of the Account Director. The AD's identity, client assignments, and conflict-wall membership flow into every MCP call. If the prospect is in a conflict-walled category, the Sub Agent only retrieves content the AD is cleared to see.
- **Brain retrievals.** Calls Account Brain for relevant case studies and prior pitches. Calls Strategy Brain (via the cross-Brain policy from Lesson 3) for category insights. Calls Creative Brain for award-winning work in the prospect's category and brand voice samples. Calls Studio Ops Brain for the proposed team's availability over the production window.
- **Synthesis.** The Sub Agent synthesises a structured prep brief: case-study shortlist, category insight summary, suggested ECD and CD pairing, team availability check, recommended pitch angle, known risks (conflict-wall proximity, freelancer gaps).
- **Action with human approval.** The brief drafts to the AD's preferred surface (Notion, pitch tracker, email). Next-step actions (book the kick-off, draft an internal Slack thread, request the senior CD's calendar block) surface with a one-click approval gate.
- **Audit and feedback.** Every retrieval, draft, and action lands in the audit log. The AD's accept / modify / reject signal feeds behaviour tuning over time.

This flow uses four dept Brains, applies cross-Brain access policies with conflict-wall propagation, propagates identity end-to-end, and surfaces a human approval gate before any side effect. None of it requires the Sub Agent to own memory.

---

**The Approval-Gate Architecture**

Brain retrievals are read-only and safe to automate. Sub Agent actions touch real systems with client-facing consequences and need a human approval gate for almost all use cases at first, dropping to selective automation as trust is earned:

- **Read-only retrievals run autonomously.** Brain queries do not need approval.
- **Internal-side-effect actions run with notification.** Filing an Asana task, updating Notion, posting in an internal Slack channel - notification to the responsible human and a one-click revert window of 1 to 24 hours.
- **External-side-effect actions run with explicit approval.** Sending an email to a client, posting publicly, sharing work on Frame.io with a client, sending a final cut to media - explicit human approval, every time, until autonomy is earned per workflow per Sub Agent.
- **Approval surface lives in the human's tool.** Slack, project tracker, or inbox - never a separate "AI approval queue." Friction kills adoption faster than quality issues, and a senior creative will silently abandon any Sub Agent that adds a click.

Autonomy graduates on measured outcomes. A Sub Agent that drafted 200 pitch credentials briefs and got 95% accept-as-is can move to "auto-send to internal AD Slack with no gate"; one at 70% stays gated. The ratchet is per-workflow per Sub Agent.

---

**The Failure Modes To Design Against**

Brain-to-Agent integrations fail in a few predictable ways at agencies:

- **Stale Brain context driving wrong action.** The Sub Agent retrieves a 36-hour-old client status because the Account Brain's refresh cadence is daily, then drafts a Friday review email saying "all on track" when the client escalated Thursday afternoon. Fix: Sub Agents check Brain freshness metadata at retrieval and either refresh on demand or hold the action.
- **Identity propagation broken at the MCP boundary.** A Sub Agent runs with its service account instead of the user's identity, retrieves content across a conflict wall, acts on it visibly. Fix: identity propagation is non-optional at the MCP layer; service-account fallback is disallowed for user-facing Sub Agents.
- **Sub Agent loops without grounding.** Sub Agent queries Brain, gets ambiguous content, re-queries, accumulates context nobody reviewed, drafts a deck on a synthesis nobody can trace. Fix: cap retrieval rounds (3 to 5), surface the chain at approval, audit-log every iteration.
- **Brain-Agent coupling that locks in vendor choice.** Vendor-specific APIs create lock-in. Fix: hold the line on MCP. Matters particularly when a holdco acquires the agency and standardises on a different stack - MCP is the portability layer.

---

**What This Means For You**

- **For the Managing Director / Founding Partner**: Brain-to-Agent integration is what makes Phase 3 pay back. Without it, Sub Agents stay shallow. With it, Brain investment compounds across every Sub Agent - pitch prep, brand voice QA, capacity forecasting, freelancer onboarding. Marginal build cost drops after the first three, which lets a 60-person independent operate like a 120-person shop.
- **For the AI Lead**: own the MCP layer. Standardise on MCP from day one. Standardise identity and conflict-wall propagation across all Sub Agents. The first three Sub Agents set the platform pattern.
- **For Dept Leadership (ECD, Account Director, Strategy Lead, Media Director, Studio Ops Lead, Executive Producer)**: decide which Sub Agents your dept needs and which Brains they consume. Cross-Brain Sub Agents (the Pitch Prep Sub Agent reading four Brains) need explicit cross-dept sign-off including conflict-wall propagation.
- **For the General Counsel / Head of Operations**: the approval-gate hierarchy is your control surface. Sign off on which Sub Agents can act externally. The audit log per MCP call is the evidence pack when a client asks how their content moves through the agency's AI stack.
- **For Individual Contributors (writers, designers, planners, account execs, producers, freelancers)**: when a Sub Agent prepares a brief for you, the approval gate is yours. Take it seriously. Every accept, edit, and reject feeds calibration. A Sub Agent the team rubber-stamps becomes one the team cannot trust - and a senior CD's instinct on "this brand voice is off" is exactly the signal the Brain layer needs.

---

**Apply It**

Before standing up the first Sub Agent, AI Lead and General Counsel publish a one-page Brain-to-Agent integration pattern: MCP as the interface, identity and conflict-wall propagation end to end, audit logging at every MCP call, the read-only / internal-notify / external-approval gate hierarchy, and the autonomy-ratchet criteria per workflow. MD co-signs. The pattern is the platform contract for every Sub Agent that follows; locking it in for the first is how the tenth, twentieth, and fiftieth ship fast, safe, and client-defensible.
