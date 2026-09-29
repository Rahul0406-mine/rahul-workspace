**Overview**

The AI Lead owns the technical execution of the CAIO's roadmap across three distinct phases. Phase 1 is about platform selection and the first wave of Sub Agents with humans heavily in the loop. Phase 2 is about turning institutional knowledge into a Department Brain and expanding what Sub Agents can do. Phase 3 is about composing Sub Agents into multi-agent systems and raising autonomy where the risk profile allows. This lesson walks the technical decisions that matter in each phase, the failure mode that kills the rollout, and what success actually looks like before you advance.

---

**Phase 1: Platform, Connectors, First Wave of Sub Agents**

This is the foundation phase. Get it wrong and every later phase compounds the pain.

- **Pick one primary platform and commit**: The AI Lead picks the platform (Claude, ChatGPT Enterprise, or Microsoft Copilot) based on three criteria: where the org's data already lives, which model family the workforce trusts, and which vendor offers the governance controls Legal will sign. Avoid multi-platform sprawl in Phase 1. One platform, one billing relationship, one set of admin controls.
- **Wire the top 3-5 connectors before any agent ships**: A Sub Agent with no context is a chatbot. Before the first agent goes live, the AI Lead wires the connectors that matter for the functions going first: the CRM for a department like Sales, the project tool and code repo for engineering, the helpdesk for support. Connector breadth in Phase 1 is more valuable than agent count.
- **Ship 4-6 Sub Agents per department with heavy HITL**: Each agent should be narrow, high-frequency, and bounded by a human review step. Draft, summarise, classify, retrieve. No autonomous writes to systems of record in Phase 1.
- **The failure mode to avoid**: Shipping 30 thin agents that nobody uses because the platform choice is contested or the connectors aren't there. Better to ship 4 agents that 80% of a department uses daily than 30 demoware agents.
- **What success looks like**: At end of Phase 1, every department has 4-6 Sub Agents in daily use, the platform decision is settled with no shadow tools, and connector coverage handles roughly 70% of the data the next phase will need.

---

**Phase 2: Department Brain, Expanded Sub Agents, Deeper Coverage**

Phase 2 is where the org stops paying per-seat for a chatbot and starts compounding institutional memory.

- **Stand up the Department Brain per function**: The AI Lead works with each Department Lead to capture SOPs, gold-standard outputs, glossary, and decisions into a structured knowledge store the Sub Agents can read. This is not a wiki migration. It is a curated context layer with versioning, owners, and review cadence.
- **Expand Sub Agents to read from the Brain, not just connectors**: A Sub Agent that knows the SOP, the house style, and the last quarter's decisions outperforms one that only sees raw data. Every Phase 1 agent gets a Phase 2 upgrade.
- **Deepen connector coverage to 90%+**: The systems that were too edge-case for Phase 1 get wired in Phase 2. Billing, HRIS, contract repo, data warehouse. The AI Lead owns the integration roadmap and the auth model.
- **The failure mode to avoid**: Treating the Brain as a one-time content dump. If nobody owns SOP freshness inside the Department, the Brain rots in 90 days and Sub Agent quality silently degrades.
- **What success looks like**: Every department has a living Brain with named owners per SOP, the original Sub Agents are noticeably sharper than at Phase 1 close, and adoption has expanded from early users to the majority of the function.

---

**Phase 3: MAS Orchestrators, Chief Agent, Autonomy**

Phase 3 is composition. Sub Agents stop running in isolation and start handing work to each other.

- **Introduce MAS orchestrators for cross-step workflows**: The AI Lead designs orchestrators that chain Sub Agents into end-to-end workflows: lead-to-quote, ticket-to-resolution, candidate-to-offer. Each orchestrator has explicit handoffs, retry logic, and an audit trail.
- **Add the Chief Agent layer for cross-department routing**: When a request spans functions, the Chief Agent decides which department's orchestrator owns it. The AI Lead defines the routing rules with the Department Leads.
- **Raise autonomy levels deliberately, per workflow**: The CAIO sets the policy on which workflows can move from L1 (suggest) to L2 (execute with review) to L3 (execute and notify). The AI Lead implements the controls: scoped credentials, rate limits, rollback paths, kill switches.
- **The failure mode to avoid**: Raising autonomy across the board because the demos look good. Autonomy must be earned workflow by workflow with measured error rates and clear recovery paths.
- **What success looks like**: Multi-step workflows run end-to-end with humans reviewing exceptions rather than every step, the Chief Agent routes cross-functional work without manual triage, and at least a few low-risk workflows are running at L3 autonomy with a clean incident record.

---

**What This Means For You**

- **CEO/Founder**: The three phases are not a vendor pitch deck. They are 18-30 months of real organisational change. Fund the AI Lead role properly in Phase 1 or pay double in Phase 3 cleanup.
- **CAIO**: Your job is to defend the phase gates. Departments will want to skip from Phase 1 straight to autonomous orchestration. Hold the line on Brain maturity before MAS.
- **AI Lead**: Your hardest technical decision is in Phase 1 (platform) and your hardest political decision is in Phase 3 (autonomy levels). Document both heavily.
- **Department Lead**: Phase 2 is when your function's discipline shows. If your SOPs are stale, no amount of agent tuning will save the rollout in your area.
- **AI Champion**: You are the early warning system. When a Sub Agent stops being useful, surface it the same week, not the same quarter.

---

**Apply It**

Write down which phase your org is actually in today, not the one your slide deck claims. If you have agents but no Brain, you are mid-Phase 1, not Phase 2. If you have a Brain but no orchestrators, you are mid-Phase 2, not Phase 3. Then list the 3 technical decisions blocking the next phase gate and put a name and a date next to each one. Phase advancement is a calendar event, not an aspiration.
