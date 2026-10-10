**Overview**

The second visible Phase 3 change in this dept is the prompt itself. Up to Phase 2 the Strategy Lead's prompt was scoped: ask the Co-Pilot to draft one audience truth, ask the Brain to surface one category pattern. Phase 3 introduces single multi-agent prompting. One natural-language ask, the dept orchestrator decomposes it into a plan, calls the right Sub Agents, gates at human approval points, returns a coordinated result. This lesson explains what it looks like, why it is Phase 3, what the failure modes are, and how to scope it.

---

**What It Looks Like in Strategy & Planning**

Compare prompts across the phases.

- **Phase 1 (Co-Pilot).** "Draft three audience truths for the Toyota hybrid Gen Z brief." One task, one output. The senior planner picks and refines.
- **Phase 2 (Brain).** "Across our last 24 months of auto work, which territories drove campaigns that won effectiveness awards vs died in client review?" One Brain query, one ranked answer with cited prior cycles.
- **Phase 3 (single multi-agent).** "Prep the Toyota Q3 strategy refresh. Pull latest business context, audit voice and content patterns since the last refresh, scan the category for competitor moves and cultural shifts, draft three hypotheses grounded in our frameworks, have the review queue ready for me Thursday morning." One ask, cascading across the Client Context Refresher, Brand Audit Synthesiser, Market Scanner, Strategy Hypothesis Generator, and three Brains. Strategy Lead reviews a single queue Thursday morning.

The Phase 3 prompt becomes possible when the orchestrator can decompose, plan, dispatch under policy, and return a coordinated result. The Strategy Lead writes the same sentence they would say to their senior planner in a Monday stand-up; the orchestrator runs the workflow.

---

**Why This is a Phase 3 Capability for This Dept**

The single multi-agent prompt only works once three things are in place.

- **The dept Brain plus cross-dept Brains the cycle touches.** Strategy & Planning Brain, Account Management Brain, and Creative & Content Brain all need role-based access enforced and Chinese-wall constraints wired in. The orchestrator cannot decompose "prep the Toyota Q3 strategy refresh" if the Account Management Brain has not indexed the relationship.
- **Planning Sub Agents that work in isolation.** Client Context Refresher, Brand Audit Synthesiser, Market Scanner, Strategy Hypothesis Generator, Strategy Brief Drafter all shipping at L1 or L2 with the Strategy Lead's confidence. The orchestrator is the conductor; the Sub Agents are the team.
- **A policy envelope and HITL gates the Strategy Lead has signed.** Without explicit policy on which steps run L2 and which need hypothesis sign-off or brief sign-off, the cascade either stalls (useless) or runs past a gate that should have held (dangerous on strategy the client will see).

Agencies that try this before these three are in place produce theatrical demos that fall apart on the first real cycle.

---

**The Decomposition Layer**

How does one prompt become a plan? The answer is the decomposition layer inside the dept orchestrator (and inside the Chief Agent for cross-dept work).

- **Intent classification.** The orchestrator reads the prompt and identifies which workflow is in scope. "Prep the Toyota Q3 strategy refresh" maps to the Brand Strategy Cycle Orchestrator. "Run a competitor scan refresh on my top five retained accounts" maps to the Market Scanner under L2 policy.
- **Scope resolution.** The orchestrator resolves "my" and "this cycle" by checking the Strategy Lead's identity, account list, and calendar. Identity from Entra ID, Okta, or Google Workspace governs which Brains the cascade can touch. A planner on a non-walled account cannot accidentally cascade across a walled competitor account.
- **Plan generation.** Step-by-step: Client Context Refresher first, Brand Audit and Market Scanner in parallel, Strategy Hypothesis Generator after both, hypothesis sign-off gate before drafting, Strategy Brief Drafter after sign-off, full-team brief sign-off before client send.
- **Plan preview (for full-cycle cascades).** "I plan to query the Strategy & Planning Brain for prior Toyota cycles, pull Toyota earnings from the last 90 days, audit voice drift since the last refresh, surface three to five hypotheses, and queue review for Thursday. Approve?" Lower-stakes loops run without preview.
- **Dispatch.** The plan executes. Each step writes back to the Brain and systems of record with full provenance.

The decomposition layer makes the prompt feel like a senior planner's morning brief to a junior team. It is also where the failure modes hide.

---

**Failure Modes and Mitigations**

Three serious failure modes. A planning function with framework-library IP and client-NDA exposure has low tolerance for any of them.

- **Cascade overreach.** The orchestrator decomposes too aggressively. "Prep the Toyota Q3 refresh" becomes "auto-send the workshop pre-read to the client list." Mitigation: explicit scope resolution against the Strategy Lead's account list, plan preview on any cascade touching more than a threshold of records or any external-facing send.
- **Cross-Brain leakage and Chinese-wall breach.** The orchestrator queries a Brain scope the planner should not see. The planner on Coke accidentally pulls posture patterns from the Pepsi Brain. Mitigation: identity-and-account-scoped Brain access at the retrieval layer. The prompt cannot widen scope. Highest-risk surface in this dept; verify on day one and re-verify quarterly.
- **HITL bypass on strategic-craft work.** The cascade runs past a gate that should have held. A hypothesis output reaches the brief drafter before the Strategy Lead signs off. Mitigation: hard-coded HITL gates on hypothesis sign-off and brief sign-off. Platform-enforced, not policy-tunable.

The platform's design choice for this dept is to make the safe path the easy path. The cascade defaults to narrow scope, asks for preview at the cycle boundary, refuses to bypass the hypothesis and brief gates. Studio Operations Lead can widen the L2 envelope on the market-scan refresh; they cannot remove the strategic-craft gates.

---

**Where It Pays Back**

Most useful where the Strategy Lead repeats the same multi-step preparation across cycles, accounts, or pitches. Six concrete patterns:

- **Annual or biannual strategy cycle kickoff.** "Prep the \[client] strategy refresh." Cascades the full Brand Strategy Cycle Orchestrator Sub Agent set.
- **Strategic territory build for a pitch.** "Pull the territory shortlist for the Acme RFP." Cascades Client Context Refresher, Market Scanner, Strategy Hypothesis Generator (territory-mode), staged for the Pitch-to-Win cross-dept orchestrator.
- **Weekly market-scan refresh.** "Run my Monday refresh on the top 10 retained accounts." Cascades the Market Scanner under L2 across each account.
- **Off-cycle client event response.** "\[Client] announced a new CMO. Prep the strategic implications memo." Cascades Client Context Refresher, Brand Audit Synthesiser, Strategy Hypothesis Generator.
- **Awards-entry strategy slate.** "Build the Cannes Effectiveness slate for this cycle." Cascades Brain query across shipped strategy work, awards-fit Sub Agent, entry-draft Sub Agent.
- **Renewal-cycle posture review.** "Prep the strategic posture review for \[client] renewal in 60 days." Cascades the cycle set scoped to renewal-readiness, with the Account Management Brain overlay.

One natural-language ask, cascade runs across multiple Sub Agents and Brains, Strategy Lead reviews a single queue. The work that took an all-week sprint takes a Thursday-morning review pass.

---

**What This Means For You**

- **For the Strategy Lead / Head of Planning.** This capability is what makes Phase 3 feel different on the floor. It has the most failure-mode surface area and is the one a client-procurement reviewer will probe hardest. Ship it only after the policy envelope is signed and you have used it through one full cycle without incident. The board-relevant metric is cascades-run-without-exception.
- **For the Senior Planner.** Your cascades are the cycles you already mentally rehearse on a Sunday night. Write it down step by step, gate by gate. Treat the plan preview as the contract. If it surprises you, the cascade is not ready.
- **For the Account Planner.** You operate the lower-stakes cascades (market-scan refresh, framework calibration, off-cycle event response on smaller accounts). The new craft is writing the prompt cleanly: what scope, what grounding, what returned, where to be asked.
- **For the Studio Operations Lead.** Hard-coded HITL gates and identity-scoped Brain access are non-negotiable; widen policy only inside those rails. Per-cascade and per-step audit trails; keep retention long enough for a client-procurement review.
- **For the AI Champion.** When leadership asks for "an AI that runs the planning dept," the answer is "single multi-agent prompting against the orchestrator, scoped to stable workflows." Anything wider is theatre.

---

**Apply It**

Pick the Monday-morning workflow you currently rehearse on a Sunday night. Write the prompt as one sentence: "Run my \[cycle / territory build / market-scan refresh], scoped to \[account / cycle / pitch], grounded in \[framework library + client brand-voice corpus], gated at \[hypothesis / brief sign-off], returned as \[dossier / hypothesis set / drafted brief]." If the plan preview matches what you imagined, you have your first cascade. If it surprises you, sharpen the prompt or workflow underneath, then try again.
