**Overview**

The single biggest architectural shift in People & Talent's Phase 3 is vertical integration. Until Phase 2 every People & Talent automation ran horizontally: a Zap that watched Greenhouse and pinged Slack when a candidate moved stage, a Make scenario that watched HiBob and provisioned an equipment ticket, a Workato chain that read a signed contract in DocuSign and opened a Float record. Useful, cheap, and brittle. Phase 3 introduces a dept orchestrator that sits above every Sub Agent in People & Talent and runs the function's high-leverage workflows end-to-end: trigger fires, orchestrator reads the People & Talent Brain, calls Sub Agent A, takes its output, calls Sub Agent B, gates at a Head of Talent or People Partner approval point, calls Sub Agent C, writes back to HiBob, Float, Greenhouse, and the access-provisioning queue, logs every step. This lesson explains why vertical integration is the right pattern for People & Talent specifically, how it differs from the horizontal automation chain stack most agencies have today, and what changes about how the dept operates day-to-day.

---

**Vertical vs Horizontal Integration Inside People & Talent**

Most pre-Phase-3 People & Talent automation in an agency is horizontal. A typical Phase 2 setup has 40-plus Zaps and Make scenarios watching candidate-stage moves in Greenhouse, contract signatures in DocuSign, equipment requests in HiBob, freelancer bookings in Float, and engagement-survey results in Culture Amp. Each chain knows about exactly one trigger and one or two systems. None of them know what the others are doing, and nobody on the team can answer a holdco-audit question on which automation runs against which freelancer record.

Vertical integration is different in three ways inside the function:

- **The orchestrator owns a workflow, not a hop.** A horizontal Zap owns "candidate moved to offered > notify Talent Acquisition Lead in Slack." A vertical orchestrator owns "candidate moved to offered > People & Talent Brain checks comp-band fit > comp-benchmark Sub Agent confirms market position > offer-letter Sub Agent drafts the package against the policy envelope > People Partner reviews the package > offer goes via DocuSign > onboarding-paperwork Sub Agent stages contracts, NDAs, IP assignments > equipment and access Sub Agents stage tickets > buddy-assignment Sub Agent picks a peer > 30-60-90 day checkpoint Sub Agent schedules into Lattice." That whole sequence is one workflow, owned by one orchestrator, with one audit trail.
- **The orchestrator reads the People & Talent Brain at every step.** A horizontal Zap has no memory. A vertical orchestrator queries the Brain at every decision point. The offer-letter Sub Agent's draft is grounded in this role's comp band, this person's interview-panel feedback, the agency's standard contract template for this dept, and the most-recent comp-equity audit. The buddy-assignment Sub Agent picks against the Brain's read of who is currently lightly loaded and a strong cultural fit, not against a hard-coded rota.
- **The orchestrator enforces policy and human-in-the-loop at the workflow level.** A horizontal Zap either runs or does not. A vertical orchestrator runs each step against the policy envelope the Head of People and Head of Talent signed: which steps need People Partner approval, which run inside L2 policy, which trigger an exception path back to a human. The GDPR Article 22 hard-stops live in one place, not 14.

Agencies still running on horizontal automation in 2026 have hundreds of People & Talent Zaps and nobody knows which automation touched which freelancer record last Tuesday. Agencies that move to vertical integration have three orchestrators inside People & Talent, each owning a coherent workflow, each auditable end-to-end, each defensible to the holdco.

---

**One Orchestrator per High-Leverage People & Talent Workflow**

The right unit is one orchestrator per high-leverage workflow inside People & Talent. Not one orchestrator for the whole function, not one orchestrator per Sub Agent.

- **Whole-function orchestrator is too coarse.** A single People & Talent orchestrator trying to own Freelancer Roster, Onboarding & Ramp, and Producer Coaching at once would collapse the GDPR Article 22 boundary between operational L2 work (freelancer NDA checks) and human-decision L1 work (every hire, exit, comp, and performance action). Three orchestrators with clearly different policy envelopes is the right cut.
- **Per-Sub-Agent orchestrator is too fine.** Each Sub Agent is already a bounded worker. Wrapping the comp-benchmark Sub Agent or the NDA-and-conflict Sub Agent in its own orchestrator just adds latency. The orchestrator earns its keep by composing multiple Sub Agents against a workflow they could not run alone.
- **Per high-leverage workflow per dept is the right unit.** Freelancer Roster owns the inbound-freelancer workflow end-to-end. Onboarding & Ramp owns the offer-to-90-day workflow end-to-end. Producer Coaching / Retention owns the at-risk-craft-person workflow end-to-end. Each has a clear owner, a clear policy envelope, a clear Brain dependency, and a clear audit trail.

Three is the right count for People & Talent. More than four and the dept has a coordination problem disguised as an autonomy problem.

---

**What the Freelancer Roster Orchestrator Actually Does in a Day**

Take the Freelancer Roster orchestrator as the worked example, because it is the one most agencies ship first and the one that supplies every other dept.

- **Trigger.** A new resource need lands from Production's Campaign Production orchestrator, Creative's Brief-to-Concept orchestrator, or directly from a Producer in Float, tagged to a client account and a brief.
- **Read the Brain.** The orchestrator queries the People & Talent Brain for: freelancers with the right craft fit (DOP, Senior Writer, Editor, Producer), past engagement quality on similar work, current rate band, recent availability windows, the active NDA register entry, the freelancer's declared client history, and any cooling-off-period flags.
- **Call the sourcing Sub Agent.** Orchestrator hands the brief plus Brain context to the sourcing Sub Agent, which ranks the candidate roster against brief fit and assembles a shortlist of 5 to 8.
- **Call the NDA & conflict-check Sub Agent.** The most important Sub Agent in the function. Runs each shortlist line against the active NDA register, the competing-brand policy, and the freelancer's declared client history. L2 inside the policy envelope: clean cases pass through; any conflict, ambiguity, or first-time-freelancer case escalates.
- **Call the availability Sub Agent.** Confirms current availability windows against Float, the freelancer's declared calendar, and any in-flight booking conflicts across other agency briefs.
- **Human approval gate.** The Freelance Booker reviews the cleaned shortlist (typically 3 to 4 names), picks, and confirms.
- **Call the booking Sub Agent.** Orchestrator stages the booking record in Float, drafts the engagement letter and NDA in DocuSign, and stages the access ticket for the client account's scope (Frame.io, Slack channels, Bynder folders, brand-voice corpus read-only).
- **Write back and log.** Booking record live in Float, engagement letter out for signature, access ticket queued, NDA register updated. Full provenance: which Sub Agent ran each step, which Brain context grounded the shortlist, which human approved the booking, when.

The Freelance Booker's day used to be three to four hours of NDA-and-conflict checking across 15 to 25 shortlist lines, plus the booking paperwork hops, plus the access ticket chasing. Under the orchestrator the day becomes 30 to 45 minutes of reviewing the exception queue, approving the cleaned shortlists, and managing the freelancer relationships the orchestrator surfaces but cannot replace.

---

**Why Vertical Integration Beats the Alternatives for People & Talent**

Three alternatives get pitched, and all underperform vertical integration in the function.

- **Buy a single HR vendor end-to-end product.** Workday, HiBob, BambooHR, and Personio all pitch their own "AI HR assistant" that runs workflows inside their product. Each only knows their product. The moment your workflow crosses HiBob into Greenhouse into Float into DocuSign into the NDA register into the access-provisioning queue into Slack, the vendor-locked agent stops working. And it has no read on your freelancer NDA history, which is exactly the asset that grounds every clean booking.
- **Run more horizontal Zaps and Makes.** The instinct after Phase 2 is to bolt more chains onto the People & Talent Brain. Scales linearly until it does not. Past 50 chains the dept does not know what runs against what, and the GDPR data-subject-request response time goes from hours to days because the audit trail is reconstructed across 14 systems.
- **Custom-code each workflow in-house.** Almost no agency has the engineering headcount for this. The few that do reinvent the orchestrator pattern badly and miss the audit and policy layer that takes most of the build time.

Vertical integration on the platform's orchestrator framework is the cheapest, safest, and most portable option for a People & Talent function without a 10-person engineering team behind it, which is every People & Talent function in a marketing agency.

---

**What Vertical Integration Changes About How People & Talent Operates**

The day-to-day shifts in five visible ways.

- **The weekly booking meeting changes.** Previously the Freelance Booker and Talent Acquisition Lead spent the morning pulling shortlists, running NDA checks one-by-one, reconciling Float against Greenhouse, and chasing access tickets. The orchestrator now produces a clean exception queue and the meeting becomes about the cases the orchestrator could not resolve alone, not the data assembly.
- **The People Partner's role evolves.** Status work moves to the orchestrator. The freed-up hours go to the difficult conversations the orchestrator cannot have: the senior performance discussion, the comp-equity escalation, the DEI-pipeline conversation, the chemistry-meeting hire.
- **The GDPR data-subject request becomes a single query.** Every action the orchestrator took on a person is logged in one place with provenance back to the Brain context and the human approval. The 7-day GDPR turnaround becomes a same-day response. The holdco data-handling auditor's annual visit becomes a one-meeting conversation.
- **Cross-dept resourcing decisions get faster.** Production's Campaign Production orchestrator and Creative's Brief-to-Concept orchestrator both call the Freelancer Roster orchestrator for shortlists. What used to be a half-day round-trip via the Freelance Booker becomes a same-hour clean shortlist with NDA-and-conflict already cleared.
- **The People & Talent knowledge starts to live in the Brain and the orchestrators, not in the Freelance Booker's head.** When a Freelance Booker leaves or rotates, the roster keeps moving. The Brain remembers; the orchestrators keep running; the next Freelance Booker inherits a working workflow, not an inbox full of half-resolved NDA queries.

---

**What This Means For You**

- **For the Head of People / Head of Talent.** Vertical integration is the architecture that lets the function compound. Horizontal automation adds cost linearly. Vendor-locked HR products add lock-in and exclude the cross-system workflows that matter most (Float, Greenhouse, DocuSign, the NDA register). Pick Freelancer Roster as the first orchestrator; prove the pattern; expand. The board-relevant metric is workflows-fully-orchestrated, not Sub-Agents-shipped.
- **For the People Partner / HR Business Partner.** The orchestrator captures how the function actually works at its best. Treat the workflow design as a serious exercise: trigger, steps, decision points, exception paths, GDPR Article 22 hard-stops, approval gates. Get the most cautious People Partner and the most operationally-minded Freelance Booker in the room. The orchestrator you ship is the workflow the function runs from then on.
- **For the Talent Acquisition Lead.** Onboarding & Ramp is where vertical integration most changes your day. Offer-to-90-day used to be a stitch across HiBob, Greenhouse, DocuSign, Float, the access-provisioning queue, and Slack. Now it is one orchestrator with one exception queue. Defend the L1 gate on every offer; comp and culture-fit calls stay human-signed.
- **For the Freelance Booker / Resource Manager.** The Freelancer Roster orchestrator is your daily tool now. NDA-and-conflict-check hours collapse; relationship-management hours expand. The freelancers who keep coming back to the agency are the ones who feel known, not the ones who get booked fastest. Use the freed-up hours on the relationship side.
- **For the AI Champion / AI Lead inside the dept.** Resist the pull toward more horizontal Zaps. The right move in Phase 3 is three deeper orchestrators that own end-to-end workflows. Help leadership see the difference between "we have 40 People & Talent automations" (a coordination liability) and "we have three orchestrators covering the workflows that move the function" (a compounding asset).
- **For the COO / Studio Operations Lead.** The audit trail is the gift vertical integration gives Risk and Compliance. The GDPR data-subject request, the holdco data-handling audit, the freelancer NDA review by the E\&O insurer, all become single-query answers. Write the policy template once, version it, reuse across all three People & Talent orchestrators.

---

**Apply It**

Pick the one People & Talent workflow that, if it ran orchestrator-driven, would compress the dept's week most. For most agencies that is Freelancer Roster. Sketch the workflow as a sequence: trigger, each step, which Sub Agent runs each step, where the human approval gates sit, what the policy envelope and GDPR Article 22 hard-stops look like, where exception paths go. If you can sketch it in 15 minutes on a whiteboard, it is ready for an orchestrator. If three people in the room still disagree on the policy envelope after an hour, tighten it manually first, then orchestrate.
