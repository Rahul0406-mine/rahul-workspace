**Overview**

The single biggest architectural shift in Phase 3 for New Business and Pitching is vertical integration. Up to Phase 2 each Sub Agent in the dept ran independently, called by the Head of New Business or scheduled on its own cron, drawing from the New Business Brain but not coordinating with the other Sub Agents in the dept. Phase 3 introduces the Pitch to Win Orchestrator that sits above the dept's Sub Agents and runs the pitch workflow end-to-end: an RFP lands, the orchestrator reads the Brain, the orchestrator calls the RFP Triage Sub Agent, takes its output, calls the Prospect Intel Sub Agent, gates at a Head of New Business approval point, calls the Competitive Teardown Sub Agent, writes back to the CRM and the pitch archive, logs every step. This lesson explains why vertical integration is the right pattern for the pitch dept, how it differs from the horizontal Zap chains the dept has been using, and what it changes about how the pitch team operates week to week.

---

**Vertical vs Horizontal Integration in the Pitch Dept**

Most pre-Phase-3 pitch automation is horizontal: a Zapier or Workato chain that watches one system and writes to another. A new RFP lands in the intake inbox, a Zap creates a record in the pitch tracker. A pitch is marked won in the CRM, a Zap creates the onboarding job in the project management tool. A chemistry meeting is scheduled in Calendly, a Zap creates the prep folder in Google Drive. Horizontal chains are useful, they are cheap, and they are brittle. Every chain knows about exactly two systems and one trigger.

Vertical integration in this dept is different in three ways:

- **The orchestrator owns the pitch workflow, not a hop.** A horizontal Zap owns one hop between two systems. The Pitch to Win Orchestrator owns the end-to-end pitch with many steps, many systems, and decision logic at every gate. It does not own "new RFP in inbox > create pitch record"; it owns "RFP lands > Brain analyses against win-pattern history > Triage Sub Agent surfaces go or no-go > Head of New Business approves pursuit > Prospect Intel and Competitive Teardown Sub Agents run in parallel > Strategy Lead reviews territories > Creative Concept Seeding Sub Agent runs > ECD approves concept seeds > Deck Assembly Sub Agent stitches the deck > pitch lead reviews > rehearsal scheduled > pitch delivered > win-or-loss logged > post-mortem queued."
- **The orchestrator reads the Brain at every step.** A horizontal Zap has no memory. The Pitch to Win Orchestrator queries the New Business Brain at every decision point. The Triage Sub Agent's go-or-no-go is grounded in the agency's win-rate for that category at that pitch size. The Prospect Intel Sub Agent's commercial picture is grounded in what won last time the agency pitched in that sector. The pricing scenario is grounded in fee-history patterns for similar scope. The orchestrator is the layer where the Brain's intelligence becomes action.
- **The orchestrator enforces policy and HITL at the workflow level.** A horizontal Zap either runs or does not. The Pitch to Win Orchestrator runs each step against the policy envelope the Head of New Business and Studio Operations Lead set: which pitch classes auto-mobilise the team, which need MD approval before any work, which prospect-facing artefacts always need ECD sign-off, what the competing-brand exception path looks like. Policy lives at the workflow level, not buried in 12 separate Zaps that no one can audit when the holdco asks.

The dept still running horizontal automation in 2026 has 30 to 60 Zaps and no one knows what runs against what. The dept that moves to vertical integration has one orchestrator owning the pitch workflow end-to-end, auditable in a single trace.

---

**One Orchestrator for the Pitch Dept, Not Many**

The right unit for New Business and Pitching is one orchestrator owning the end-to-end pitch workflow. Not one per pitch class, not one per Sub Agent.

- **One per pitch class is too fragmented.** Splitting into separate orchestrators for "holdco RFP," "mid-size project," "AOR pitch," and "always-on retainer" produces four similar-shaped pipelines that share 80 percent of their logic and immediately drift apart in maintenance. The right pattern is one orchestrator with a policy switch on pitch class, not four orchestrators.
- **Per-Sub-Agent orchestrator is too fine.** Each Sub Agent in the dept (RFP Triage, Prospect Intel, Competitive Teardown, Strategic Territory, Creative Concept Seeding, Deck Assembly) is already a bounded autonomous worker. Wrapping each in its own orchestrator adds latency and a redundant control layer. The orchestrator earns its keep by coordinating all six against the workflow they could not run individually.
- **One pitch workflow orchestrator is the right unit.** The Pitch to Win Orchestrator owns the whole arc from inbound RFP to win-or-loss logged. It carries the policy switch for pitch class, the conflict-check matrix, the cross-dept cascade triggers, and the audit boundary. It has one clear owner (the Head of New Business with the MD on escalation) and one clear audit trail.

A typical pitch-dept Phase 3 deployment has exactly one orchestrator. That is the right count for this dept. Adding a second usually means the dept tried to split the workflow when it should have parameterised one.

---

**What the Pitch to Win Orchestrator Actually Does in a Day**

Take a typical inbound RFP week as the worked example.

- **Trigger.** An RFP lands in the new-business intake inbox, tagged with prospect name, sector, scope hints, and budget hints if any.
- **Read the New Business Brain.** The orchestrator queries the Brain for prior pitches at this prospect, prior pitches at similar prospects in this sector, the agency's win-rate signature for this category and pitch size, and any prior chemistry-meeting notes or executive-relationship history.
- **Call the RFP Triage Sub Agent.** Orchestrator hands the RFP plus Brain context to the Triage Sub Agent, which scores fit (sector match, scope shape match, fee size match, timeline feasibility), runs the conflict check against the active client roster, surfaces budget vs scope mismatch signals, and produces a structured go or no-go recommendation. L1 propose-only; the Head of New Business approves the call before any pitch team is mobilised.
- **Cross-dept conflict cascade.** If the Triage Sub Agent flags a competing-brand or category conflict, the orchestrator escalates to the Chief Agent, which queries the Account Management Brain for the conflicting client's MSA exclusivity language and recent precedent on similar conflict calls. The Managing Director and Group Account Director decide before any pursuit.
- **Parallel call: Prospect Intel and Competitive Teardown Sub Agents.** Once approved, the orchestrator runs Prospect Intel (commercial picture, brand health, agency-of-record history) and Competitive Teardown (likely incumbent, likely competing agencies, their recent adjacent-client work) in parallel. Both are L1; the Strategy Lead reviews before territory work begins.
- **Call the Strategic Territory Sub Agent.** Orchestrator passes the intel and teardown to the Territory Sub Agent, grounded in the Strategy Brain. Outputs 3 to 5 territory options with rationale. L1; the Strategy Lead and ECD jointly pick the 2 to 3 territories to develop.
- **Human approval gate.** The orchestrator pauses. The Strategy Lead and ECD review the territories and intel together, pick the territories that go to creative-concept seeding, adjust the pitch narrative as needed. Decisions log back to the Brain for future calibration.
- **Call the Creative Concept Seeding Sub Agent.** Orchestrator passes the approved territories to the Concept Seeding Sub Agent, grounded in the Creative Brain. Outputs 2 to 3 concept directions per territory. L1; the ECD reviews every seed before the deck-build kicks off.
- **Call the Deck Assembly Sub Agent.** Orchestrator stitches the approved concepts, intel, teardown, team-shape page, and pricing scaffold into the agency's master pitch template. L1; the pitch lead reviews the full deck before any rehearsal.
- **Write back and log.** The deck routes into the pitch folder with full provenance per slide: which Sub Agent drafted what, which Brain context grounded it, which human approved, when. The CRM stage shifts to "Pitch In Flight," and the rehearsal slots and chemistry-meeting calendar holds populate.

The pitch team's week used to be "triage the RFP late Monday, scramble research Tuesday and Wednesday, build the deck Thursday at midnight, rehearse Friday morning, pitch Friday afternoon." Under the orchestrator it becomes "approve the triage Monday, review the orchestrator's outputs Tuesday through Thursday morning, rehearse Thursday afternoon and all day Friday, pitch Friday afternoon with the team well-rested." The orchestrator does not replace the Strategy Lead or the ECD; it replaces the stitch-and-scramble work that consumed every pitch week's first three days.

---

**Why Vertical Integration Beats the Alternatives**

Three alternatives get pitched to agency leadership, and all underperform vertical integration for the pitch workflow:

- **Buy a single vendor end-to-end pitch product.** A handful of vendors pitch their own "AI pitch generator" that runs the workflow inside their product. It only knows their product. The moment the workflow crosses the CRM into the deck tool into Google Drive into the brand-voice corpus into Keynote, the vendor-locked agent stops working. And it has no access to the agency's prior pitches, which is exactly the asset that should ground every territory and concept.
- **Run more horizontal Zaps.** The team's instinct after Phase 2 is to bolt more Zapier chains onto the New Business Brain. Scales linearly until it does not. Past 40 Zaps no one knows what runs against what, the audit story collapses, and a holdco AI-use review cannot be answered cleanly. The holdco will ask; the answer needs to be a single workflow-level diagram, not a screenshot of 60 Zaps.
- **Custom-code each pitch workflow in-house.** A few large holdco shops write orchestration in Temporal or Airflow. Works, but requires engineering headcount the pitch dept does not have. The platform's dept orchestrator gives the pattern out of the box with audit, identity, conflict-check, and policy built in.

Vertical integration on the platform's orchestrator framework is the cheapest, safest, and most portable option for a pitch dept without a dedicated engineering team behind it.

---

**What Vertical Integration Changes About How the Dept Operates**

The pitch-week shifts in five visible ways:

- **The Monday triage meeting changes.** Previously the Head of New Business and Strategy Lead spent the morning reading every inbound RFP and arguing fit. The orchestrator now produces the triage view automatically and the meeting becomes about the close-call pursuits and conflict-exception decisions, not the data gathering.
- **The senior craft team's pitch week moves up the value chain.** The stitch-and-prep work compresses. The freed-up hours go to the territory leap, the chemistry-meeting prep, the pricing conversation, and the room read that decides which version of the pitch lands.
- **The Account Director on the pitch team evolves.** Deck-stitchers and competitive-scan-stitchers move toward exception handling, chemistry-meeting prep, and pursuit-strategy craft. The dept that handles this transition well retains its best pitch Account Directors in new shapes.
- **Compliance becomes a policy-review job, not an audit-after-the-fact job.** The Studio Operations Lead reviews the conflict-check matrix monthly, exception decisions weekly, and audit logs on demand. The orchestrator's end-to-end provenance means a holdco AI-use review takes minutes to fulfil, not days.
- **Pitch knowledge starts to live in the Brain and the orchestrator, not the senior Strategy Lead's laptop.** When a Strategy Lead leaves or a pitch Account Director rotates off, the workflow keeps running. The orchestrator keeps running, the New Business Brain keeps remembering, and the next hire inherits a working pitch workflow, not a Google Drive folder full of half-finished decks and a CRM only one person knew how to navigate.

---

**What This Means For You**

- **For the Managing Director.** Vertical integration is the architecture that lets new-logo growth compound. Horizontal Zaps add cost linearly. Vendor-locked pitch products add lock-in. Custom code adds engineering headcount. One dept orchestrator on top of the existing Sub Agents adds leverage. Ship one orchestrator covering the pitch workflow end-to-end, prove the pattern across three full pitches, then add cross-dept cascades. The board-relevant metric is pitches-orchestrated-without-exception, not Sub-Agents-shipped.
- **For the Head of New Business.** The Pitch to Win Orchestrator is the artefact that captures how the dept actually wins pitches at its best. Treat the workflow design as a serious exercise: trigger, steps, decision points, exception paths, conflict-check matrix, approval gates. Get your most experienced pitch lead and your most cautious Account Director in the room. The orchestrator you ship is the workflow the dept runs from then on.
- **For the Studio Operations Lead / Firm Risk.** Vertical integration is your friend. The end-to-end audit trail is a single query, not a reconstruction across 14 systems. Holdco AI-use questions are satisfied at the workflow level. Write the policy template once, version it, and reuse it across pitch classes. The competing-brand wall is enforced at the conflict-check layer and inherited by every cascade.
- **For the AI Champion.** Resist the pull toward more horizontal Zaps for the pitch dept. The right move in Phase 3 is one deeper orchestrator that owns the end-to-end workflow. Help leadership see the difference between "we have 40 pitch automations" (a coordination liability) and "we have one orchestrator running every pitch from RFP to win-loss" (a compounding asset).
- **For the Strategy Lead, Senior Strategist, or Account Director on the pitch team.** Notice which parts of your pitch week vertical integration compresses (chasing, stitching, copy-paste, slide-build, status updates) and which parts it elevates (the territory leap, the chemistry-meeting read, the pricing call, the room judgement). The freed-up hours are the point of Phase 3, and what you do with them is what determines whether the agency holds its win-rate.

---

**Apply It**

Sketch the pitch workflow as a sequence: trigger, each step, which Sub Agent runs each step, where the human approval gates sit, what the policy envelope and conflict-check look like, where the exception paths go. If you can sketch it in 20 minutes on a whiteboard, it is ready for an orchestrator. If it takes more than an hour and three people still disagree, the workflow is not yet stable enough; tighten it manually across the next three pitches, then orchestrate.
