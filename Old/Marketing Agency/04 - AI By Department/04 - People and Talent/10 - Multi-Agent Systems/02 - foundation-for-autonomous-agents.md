**Overview**

This lesson sets the foundation for People & Talent's Phase 3 work specifically. What an autonomous agent is when the subjects of every decision are humans, what the three surfaces (Co-Pilot, Brain, Multi-Agent System) look like from a Head of People's seat, what "autonomous" actually means in a function where GDPR Article 22 and freelancer NDAs sit on every action, and why the right unit of People & Talent Phase 3 work is the dept orchestrator coordinating Sub Agents you already have, not a new fleet of agents. The function that touches every other dept's headcount cannot afford to ship Phase 3 sloppy.

---

**The Three Surfaces, From a People & Talent Seat**

You have already shipped two. Phase 3 adds the third.

- **Co-Pilot (Phase 1's surface).** Chat-driven assistant inside the tools your dept already lives in. Drafts a job spec inside a Notion brief, summarises a 1:1 inside Lattice or 15Five, drafts the contract clause inside HiBob or Personio, drafts the comp letter inside Workday, drafts the Slack DM to a freelancer about availability. One task at a time, no memory between sessions.
- **Brain (Phase 2's surface).** The People & Talent Brain. Persistent memory across every hire ever made, every exit interview ever held, every freelancer engagement ever booked, every NDA ever signed, every Culture Amp pulse, every 360, every comp-band update. Identity-aware, role-scoped, audit-logged. Connectors to HiBob or Personio or BambooHR, to Greenhouse or Lever, to Float or Runn or Resource Guru, to Lattice and Culture Amp, to Slack, to Workday or Gusto or Deel.
- **Multi-Agent System (Phase 3's surface).** Sub Agents coordinated by a dept orchestrator into end-to-end People & Talent workflows. Freelancer Roster orchestrator, Onboarding & Ramp orchestrator, Producer Coaching / Retention orchestrator. Sub Agents you already shipped, now composed under policy.

Sub Agents themselves are the cross-phase axis. They exist in all three phases. What graduates in Phase 3 is autonomy level and orchestration: a Phase 1 Sub Agent proposes every action; a Phase 3 Sub Agent runs inside an explicit policy envelope, escalates exceptions, and the human's attention shifts from per-action approval to policy review and exception handling.

---

**What "Autonomous" Means When Every Subject is a Human**

Autonomy is a continuum, and in People & Talent the bands are narrower than anywhere else in the agency. The platform's three autonomy levels translate to your dept as:

- **L1 - Propose only.** The Sub Agent drafts; the People Partner, Talent Acquisition Lead, or Head of Talent approves before anything writes back to a system of record or reaches a candidate, freelancer, or employee. Every hire decision, every comp change, every performance plan, every exit communication, every freelancer first-time booking. This is the default for People & Talent and stays the default for anything that materially affects a person.
- **L2 - Act within policy, review out-of-band.** The Sub Agent acts inside an explicit policy envelope set by the Head of People and signed by the Head of Talent. Used in Phase 3 for narrow, low-risk loops: NDA-and-conflict checks on a freelancer shortlist where the policy is unambiguous, standard onboarding-paperwork drafts for a known role band, equipment requests and access tickets inside the standard envelope, calendar holds and scheduling for already-confirmed interviews.
- **L3 - Act and notify.** Used only for the lowest-risk, most-reversible operational actions: standing-meeting calendar holds, interview-room bookings, peer-buddy slot reminders, NDA register sync. Never for a hire, never for an exit, never for comp, never for performance, never for the content of any first-touch communication with a person.

Most People & Talent Phase 3 work lives at L1 and L2. The big shift from Phase 2 is not "the agent now hires people." It is "the People Partner approves the freelancer-booking policy once a month, and the Sub Agent runs against it daily." Senior craft time moves from per-shortlist NDA checks to policy refinement, exception handling, and the human-judgement work the orchestrator cannot do: the difficult exit conversation, the senior-creative chemistry read, the comp negotiation, the DEI-pipeline strategy call.

---

**Why People & Talent Has Its Own Phase 3 Constraints**

The function has three constraints no other dept carries to the same degree.

- **GDPR Article 22 and EU AI Act on automated decisions about people.** Any output that materially affects a hire, an exit, a comp band, a performance rating, or an access decision is subject to specific rules on automated processing. The platform enforces this at the orchestrator level: those steps are staging only, never automated, with explicit human decision capture and audit. This is non-negotiable, and the People Partner signs off on the boundary before any orchestrator ships.
- **Freelancer NDAs and competing-brand conflicts.** The freelance roster rotates weekly across hundreds of names. Every line on every shortlist has to clear an NDA-and-conflict check before booking. Phase 2 ran that check Sub-Agent-by-Sub-Agent with the Talent Acquisition Lead reviewing each. Phase 3 runs it at orchestrator level with the policy envelope written down, the exception queue surfacing only conflicts, and the audit trail intact. This is also where the function delivers the most measurable hour-savings to other depts.
- **Chinese walls and access scoping across competitor accounts.** A Senior Designer on Coke cannot read into Pepsi work. A freelance Producer on Honda cannot read into Toyota. The People & Talent Brain enforces this at the retrieval layer, the Freelancer Roster orchestrator inherits it, and identity-scoped access in Entra ID, Okta, or Google Workspace closes the freelance access on the day the engagement ends. The most under-discussed Phase 3 benefit at any agency with 40-plus rotating freelancers is that the access boundary is now enforced by the orchestrator, not by an over-stretched Office Manager.

The agencies that respect these constraints ship People & Talent Phase 3 cleanly. The ones that try to compress them get a GDPR data-subject request they cannot defend, a freelance-NDA breach at the worst possible client, or a board-paper question about access control they cannot answer.

---

**The Three People & Talent Orchestrators at a Glance**

Three orchestrators is the typical Phase 3 footprint for the function. Each is covered as its own lesson later in this section.

- **Freelancer Roster orchestrator.** Coordinates sourcing, NDA-and-conflict, availability, brief-fit, and booking Sub Agents. Reads the People & Talent Brain. L2 inside the booking-policy envelope. Owner: Head of Talent. Wave 1, because it relieves the highest-volume operational load and supplies other depts most directly.
- **Onboarding & Ramp orchestrator.** Coordinates contract, NDA, IP assignment, equipment provisioning, access ticketing, buddy assignment, and first-90-day checkpoint Sub Agents. Reads the People & Talent Brain. L2 inside the standard-hire envelope. Owner: Head of People. Wave 2.
- **Producer Coaching / Retention orchestrator.** Coordinates engagement-signal, performance-history, comp-equity, and 1:1-prompt Sub Agents to surface at-risk craft people early. Reads the People & Talent Brain plus, with permission, the Account, Production, and Creative Brains. L1 throughout. Owner: Head of People with the relevant dept Head per case. Wave 3.

The Freelancer Roster orchestrator is the one most agencies ship first because the operational load is highest and the policy envelope is easiest to write. Producer Coaching ships last because the cross-Brain dependencies and the human-judgement work demand the most maturity in both Brain and craft-leader trust.

---

**Where the Orchestrator Lives in Your Stack**

The orchestrator is not a new HR vendor purchase. It is a coordination layer that calls existing pieces.

- **The People & Talent Brain underneath.** Reads every hire, every exit, every freelancer engagement, every NDA, every 360, every Culture Amp pulse, every comp band. Connectors to HiBob, Personio, BambooHR, Workday, Gusto, Deel, Greenhouse, Lever, Float, Runn, Resource Guru, Lattice, Culture Amp, 15Five, Officevibe. No Brain, no orchestrator.
- **The Sub Agents above.** Job-spec, sourcing, screen, NDA-and-conflict, onboarding-paperwork, engagement-signal, comp-benchmark, exit-synthesis. The ones you already shipped, now composed.
- **The connector layer.** Ideally MCP-compliant so the same connector serves every orchestrator across depts. The freelancer record in Float is the same record Production's Campaign Production orchestrator reads.
- **Identity, access, and audit.** Entra ID, Okta, or Google Workspace for identity; the LLM gateway for prompt routing, audit logging, and per-action provenance. Every step logs who triggered it, which Sub Agent ran, what the Brain returned, what was written, and which human approved. This is what defends the GDPR data-subject request, the holdco audit, the E\&O insurer questionnaire, and the partner-meeting "show me what changed last week" question.
- **The runtime.** Claude managed agents, OpenAI responses, or self-hosted Temporal. Implementation detail; the orchestrator pattern is the same.

A clean People & Talent Phase 3 architecture has three orchestrators, the People & Talent Brain underneath, the Sub Agents already shipped, and one audit boundary that covers everything. A messy one has each orchestrator reinventing memory and bypassing the audit layer. The messy version does not survive a GDPR data-subject request or a holdco data-handling audit, and at a marketing agency both come up inside the first year.

---

**What This Means For You**

- **For the Head of People / Head of Talent.** Phase 3 is the layer that turns People & Talent from a cost-and-compliance function into the dept that supplies every other dept with cleaner talent decisions. Defend the autonomy bands; insist on L1 for every hire, exit, comp, and performance action. The Freelancer Roster orchestrator alone is enough to justify the year-one investment because the operational load it removes is visible in week one.
- **For the People Partner / HR Business Partner.** The policy envelope is your craft now. Write it clearly enough that the orchestrator knows what is standard and what escalates. Audit the exception queue weekly for the first quarter; the patterns there tell you where the envelope is too wide, too narrow, or just unwritten.
- **For the Talent Acquisition Lead and the Freelance Booker.** Phase 3 compresses the operational hops in your day. NDA-and-conflict checks, scheduling, paperwork drafts, candidate-comparison synthesis all move into the orchestrator's exception queue rather than your inbox. The recovered hours go to the senior hires, the chemistry meetings, and the relationship work that holds the freelancer roster together.
- **For the AI Champion / AI Lead inside the dept.** Resist the pull to ship more than three orchestrators. The function does not have a fourth high-leverage workflow that is ready for Phase 3 inside year one. Keep the Brain current; the People & Talent Brain has the freshest data dependency of any dept Brain in the agency because the roster rotates weekly.
- **For the COO / Studio Operations Lead / Firm Risk co-sponsor.** People & Talent's Phase 3 audit story is the one the holdco data-handling auditor will dig into hardest. The GDPR Article 22 boundary, the freelancer NDA register, the competing-brand walls, the access lifecycle on freelance engagements. Build the policy template once with the Head of People; reuse it across orchestrators.

---

**Apply It**

Pick the one People & Talent workflow that, if it ran orchestrator-driven against the Brain, would free your dept's week most. For most agencies that is Freelancer Roster. Write the workflow in plain English: trigger, steps, decision points, who approves what, where the policy envelope sits, where the GDPR Article 22 hard-stop lives. If you can write that sketch in 15 minutes on a whiteboard, you have your first orchestrator. If you cannot, the People & Talent Brain or the freelancer NDA register is still where the leverage is, and Phase 3 waits.
