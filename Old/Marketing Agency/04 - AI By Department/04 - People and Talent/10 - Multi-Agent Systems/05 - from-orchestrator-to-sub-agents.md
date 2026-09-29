**Overview**

The four foundation lessons before this one have built up People & Talent's Phase 3 picture: a new surface (the Multi-Agent System), a new pattern (vertical integration through dept orchestrators), and a new interface (single multi-agent prompting). This closing foundation lesson zooms in on the relationship between People & Talent's orchestrators and the Sub Agents they call. The orchestrator is not a smarter Sub Agent; it is a different artefact, and the function that gets that distinction wrong ends up with a Phase 3 deployment that either over-escalates (everything ends up in the Head of People's queue) or under-escalates (a GDPR data-subject request lands on a Sub Agent action the People Partner never approved). This lesson explains how the People & Talent orchestrators delegate to existing Sub Agents, what the contract between them looks like, what the Chief Agent adds on top, and how the dept's three orchestrators plug into the pattern.

---

**The Orchestrator Calls Existing Sub Agents, Not New Ones**

The most important point about People & Talent's Phase 3 architecture is that the orchestrators do not bring new Sub Agents with them. They call the ones the dept already shipped.

- **Phase 1 Sub Agents inside People & Talent.** The first 4 to 6 scoped Sub Agents that shipped alongside the Co-Pilot rollout in HiBob, Personio, BambooHR, Greenhouse, Lever, Float, Lattice. High human-in-the-loop, narrow scope, propose-only. Examples: job-spec draft, sourcing, candidate-screen, NDA & conflict-check, onboarding-paperwork, scheduling.
- **Phase 2 Sub Agents inside People & Talent.** The expanded set that reads from the People & Talent Brain. Same Sub Agents in many cases, now grounded in the dept's corpus, plus a few the Brain made possible: the engagement-signal Sub Agent (needs the Brain's history of Culture Amp, Lattice, and peer-feedback patterns), the comp-benchmark Sub Agent (needs the Brain's role-band history and external market data), the exit-interview synthesis Sub Agent (needs the Brain's full exit corpus), the brief-fit Sub Agent for freelance bookings (needs the Brain's past-engagement-quality data).
- **Phase 3 orchestrators inside People & Talent.** Freelancer Roster, Onboarding & Ramp, and Producer Coaching / Retention call exactly the Sub Agents listed above. They add coordination, not new workers.

This matters because it determines the order of investment. You do not skip Phase 1 and Phase 2 Sub Agents to ship orchestrators inside People & Talent. The orchestrators are a coordination layer on top of an already-working set. Skip the foundation and the orchestrator has nothing to coordinate, and a People & Talent orchestrator with nothing under it will produce confident-sounding personnel recommendations grounded in incomplete data, which is the worst possible failure mode for the function.

---

**The Contract Between People & Talent Orchestrators and Sub Agents**

The orchestrator and the Sub Agent talk through a structured contract, not free text. Inside People & Talent the contract has five parts and one extra clause that matters more here than anywhere else: the GDPR Article 22 flag.

- **Input.** The orchestrator passes a structured payload: the workflow context, the relevant People & Talent Brain retrieval, the scope (which dept, which account, which freelancer, which hire, which review cycle), any GDPR-relevant flags, and the policy envelope for this step.
- **Task scope.** The orchestrator tells the Sub Agent exactly which step of the workflow it is running. The Sub Agent does not need to know the whole workflow; only the step. This is what keeps Sub Agents reusable across orchestrators. The NDA & conflict-check Sub Agent runs the same way whether it is called from the Freelancer Roster orchestrator on a new shortlist or from the Onboarding & Ramp orchestrator on a new hire.
- **Output.** The Sub Agent returns a structured payload: what it did, what it proposes (if L1), what it actually wrote back (if L2), what exceptions it raised, and what it learned (which goes back to the People & Talent Brain for calibration). Cleanly-resolved freelancer bookings feed the Brain's roster-quality corpus; first-time-freelancer cases that escalated feed the Brain's exception-pattern corpus with the resolution path attached.
- **Provenance.** Every Sub Agent output carries a provenance block: which Brain query grounded it, which policy envelope version was used, which human approved any decision, when. The orchestrator stitches per-step provenance into the workflow-level audit trail. A GDPR data-subject request asking "what processing has happened on me" gets a complete, defensible answer in one query.
- **GDPR Article 22 decision flag.** Unique to People & Talent. Every Sub Agent output carries a flag indicating whether the output could materially affect a person (hire, exit, comp, performance, access). Where the flag is true, the orchestrator is forbidden from progressing the step automatically. It must stage a decision brief for a named human.
- **Exception path.** If the Sub Agent cannot complete the step, it returns an exception with enough context for the orchestrator to route to a human or retry under different scope. Exceptions are first-class; they are not failures. An NDA & conflict-check Sub Agent that flags a competing-brand exception is doing its job correctly.

The clean version of this contract lets the function swap a Sub Agent implementation (new model, new vendor, new prompt) without touching the orchestrator. The messy version has the orchestrator parsing free-text Sub Agent responses, which is unauditable and a non-starter for a function under GDPR Article 22.

---

**The Chief Agent Sits Above the Dept Orchestrators**

A 25-person independent agency may run Phase 3 with just dept orchestrators and no Chief Agent. A 200-person holdco shop or independent past 80 people needs the Chief Agent to coordinate cross-dept work. People & Talent's three orchestrators are the ones most queried by the Chief Agent when it runs.

- **One Chief Agent per agency.** Not per dept, not per discipline. The Chief Agent's job is to route cross-dept asks and query every dept Brain on behalf of authorised users.
- **Cross-dept routing into People & Talent.** When the Managing Director asks "show me the three retainers most at risk this quarter, the campaigns most over-budget inside them, and the senior craft people best placed to lead a save," the Chief Agent routes that to the Account Brain, the Production Brain, and the People & Talent Brain. The People & Talent Brain answers the "senior craft people best placed" half of the question, and the dept's Producer Coaching / Retention orchestrator surfaces any of those people who are mid-flight on coaching paths.
- **Cross-dept policy enforcement that flows through People & Talent.** The competing-brand walls, the freelancer NDA register, the EU AI Act and GDPR Article 22 boundaries on automated personnel decisions. The Chief Agent inherits all of these; the People & Talent orchestrators enforce them. The Toyota team's senior craft people remain invisible to the Honda team's Chief-Agent queries.
- **The conductor of conductors, calling People & Talent often.** The dept orchestrators conduct their Sub Agents. The Chief Agent conducts the dept orchestrators when a workflow crosses depts. Almost every cross-dept Chief Agent query reaches into People & Talent because almost every cross-dept question involves people: who is on what, who is at risk, who is available, who is conflicted, who is ramping. The dept's Brain is the most-queried Brain in the agency.

This is why the section heading uses "Multi-Agent System" rather than "Autonomous Agent." The unit of Phase 3 is the system: Sub Agents, dept orchestrators, the Chief Agent above them, the Brains they read, the policy envelopes that constrain them, and the audit boundary that makes the whole thing defensible.

---

**How the Three People & Talent Orchestrators Plug Into the Pattern**

Each of the dept's three orchestrators is covered as its own lesson later in this section. Here is how each plugs into the orchestrator-Sub Agent contract.

- **Freelancer Roster orchestrator.** Calls the sourcing, NDA-and-conflict, availability, brief-fit, and booking Sub Agents. Reads the People & Talent Brain plus, on demand, the Account Brain for active competitor accounts. L2 inside the booking-policy envelope; L1 on any conflict or first-time-freelancer case. GDPR Article 22 flag: low on most steps (operational), high on any step that materially affects a freelancer's continued engagement. Owner: Head of Talent. Called constantly by Production's Campaign Production orchestrator and Creative's Brief-to-Concept orchestrator.
- **Onboarding & Ramp orchestrator.** Calls the contract, NDA, IP assignment, equipment provisioning, access ticketing, buddy assignment, and 30-60-90 checkpoint Sub Agents. Reads the People & Talent Brain. L2 inside the standard-hire envelope; L1 on senior hires, bespoke contracts, or anyone in a regulated-client account. GDPR Article 22 flag: high on offer and contract steps (decision brief only), low on equipment and access (operational). Owner: Head of People.
- **Producer Coaching / Retention orchestrator.** Calls the engagement-signal, performance-history, comp-equity, and 1:1-prompt Sub Agents. Reads the People & Talent Brain plus, with permission, the Account, Production, and Creative Brains for current account load. L1 throughout. GDPR Article 22 flag: high on every step (these are decision briefs about people, never automated actions). Owner: Head of People with the relevant dept Head per case.

Each orchestrator follows the same shape: a workflow it owns end-to-end, a set of Sub Agents it calls, a Brain it reads from, a policy envelope it enforces, a GDPR Article 22 boundary it respects, and an audit trail it produces. The shape is reusable, which is why the second and third orchestrators are 30 to 50 percent cheaper to build than the first.

---

**What Stays the Same and What Changes Across Phases for People & Talent**

The clearest way to close the dept's foundations is the cross-phase view on one page.

- **The People & Talent Brain is the substrate.** Grows in Phase 2, refreshed across Phase 3. The Brain every Sub Agent and orchestrator reads from. Always the most-rotated dataset in the agency because the freelance roster rotates weekly.
- **Sub Agents are the workers.** Exist in all three phases. What changes is autonomy level (L1 in Phase 1, L1 to L2 in Phase 2, L1 to L2 with rare L3 in Phase 3) and the orchestration above them.
- **The Co-Pilot is the People Partner's daily assistant.** Still ships, still gets used inside HiBob, Personio, Lattice, Slack, Notion. Phase 3 does not replace it.
- **The orchestrator is the Phase 3 addition.** Coordinates Sub Agents into end-to-end workflows. Three is the typical People & Talent footprint.
- **The Chief Agent is the cross-dept conductor.** One per agency. Calls People & Talent's orchestrators more than any other dept's because every cross-dept question involves people.
- **Policy envelopes, GDPR Article 22 boundaries, and human-in-the-loop gates make the function shippable.** Without them, autonomous agents inside People & Talent are a regulatory risk and a partner-meeting problem. With them, they are a compounding asset.

The function that respects the whole picture and executes methodically over 12 to 18 months ships Phase 3 cleanly. The one that leaps to the Chief Agent before dept orchestrators are stable, or to orchestrators before Sub Agents are reliable, or to Sub Agents before the Brain is trustworthy, ends up retrofitting the substrate while a GDPR data-subject request is open.

---

**What This Means For You**

- **For the Head of People / Head of Talent.** People & Talent's Phase 3 footprint at a healthy mid-sized agency is: 3 dept orchestrators, 6 to 9 Sub Agents underneath, the People & Talent Brain underneath those, and a Chief Agent above that calls into your orchestrators more than any other dept's. The capital question is the order you build them in (Freelancer Roster first, Onboarding & Ramp second, Producer Coaching last) and who owns each. The acquisition question is whether the People & Talent Brain and the orchestrator workflows would survive a change of ownership intact, which is what a holdco buys.
- **For the People Partner / HR Business Partner.** Each orchestrator you own runs one workflow. Get the Sub Agents you call ready before the orchestrator ships: they should already be running at L1 in Phase 2 with the Talent Acquisition Lead's and Freelance Booker's confidence. The orchestrator is then a coordination layer, not a from-scratch build. The GDPR Article 22 boundary is your craft lever; insist on the decision-brief framing on every personnel-affecting step.
- **For the Talent Acquisition Lead and the Freelance Booker.** The orchestrators call the Sub Agents you already use. What changes is the queue. Phase 1 was a per-action review queue; Phase 3 is an exception queue. The skill that compounds is reading the exception queue quickly and the policy envelope cleanly so the orchestrator escalates the right cases and only the right cases.
- **For the AI Champion / AI Lead inside the dept.** Your job through Phase 3 is to keep the architecture clean: Sub Agents under orchestrators, orchestrators under the Chief Agent, People & Talent Brain underneath all, policy and audit threaded through every layer, GDPR Article 22 hard-stops never tunable. Resist any shortcut that bypasses the Brain or the policy envelope.
- **For the L\&D Lead, DEI Lead, Comp & Benefits Manager.** The Producer Coaching / Retention orchestrator pulls from your data hardest. Keep the L\&D outcomes, DEI pipeline data, and comp benchmarks current in the Brain. The orchestrator above can only be as good as the data feeds underneath.
- **For the COO / Studio Operations Lead.** Phase 3 audit inside People & Talent is workflow-level. Per-orchestrator policy envelope, per-step human-in-the-loop gate, per-cascade provenance, GDPR Article 22 flag on every personnel-affecting step. Build the template once with the Head of People; reuse across all three orchestrators.

---

**Apply It**

Sketch the People & Talent Phase 3 footprint your function will have when it is fully in place: the People & Talent Brain, the Sub Agents under it, the three orchestrators, the Chief Agent above. Mark the parts already shipped (Brain feeds, Sub Agent by Sub Agent), the parts mid-build, and the orchestrators that are next. That sketch is the dept's Phase 3 roadmap. The rest of this section walks through each of the three orchestrators one by one, in the order most agencies build them.
