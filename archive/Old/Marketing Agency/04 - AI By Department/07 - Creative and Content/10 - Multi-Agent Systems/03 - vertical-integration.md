**Overview**

The biggest architectural shift in Phase 3 for Creative & Content is vertical integration. Up to Phase 2 each Sub Agent ran independently, drawing from the Creative & Content Brain but not coordinating with the others. Phase 3 introduces a dept orchestrator that sits above the dept's Sub Agents and runs the dept's high-leverage workflows end-to-end: trigger fires, orchestrator reads the Brain, calls the Brief Interrogator, takes its output, calls the Reference Puller, gates at the Creative Director, calls the Concept Drafter, writes back, logs every step. This lesson explains why vertical integration is the right pattern, how it differs from the horizontal Zaps the dept has been running for years, and what it changes day-to-day.

---

**Vertical vs Horizontal Integration**

Most pre-Phase-3 automation inside this dept is horizontal: a Zapier or Make chain that watches one system and writes to another. A signed brief lands in Asana, a Zap pings the Senior Writer in Slack. A new moodboard hits Frame.io, a Zap routes it into Bynder. Useful, cheap, brittle. Every chain knows about exactly two systems, and nobody can answer "what runs against this client" without opening eight Zap dashboards.

Vertical integration is different in three ways:

- **The dept orchestrator owns a creative workflow, not a hop.** The Brief-to-Concept Orchestrator owns the whole "approved brief lands > Brain analyses brief against voice corpus and winning territories > Brief Interrogator surfaces gaps > Reference Puller assembles board > Moodboard Generator drafts territories > Creative Director reviews > Concept Drafter writes manifesto > Senior Writer reviews > ECD signs off." One workflow, many steps, voice grounding throughout.
- **The orchestrator reads the Brain at every step.** The Brief-to-Concept Orchestrator queries the client's voice corpus, the last three years of winning territories, the killed-concept rationale for this category, the awards-shortlist patterns the dept has hit. The Concept Drafter is grounded in actual craft history, not a generic LLM hallucination.
- **The orchestrator enforces craft policy and HITL at the workflow level.** The Brief-to-Concept Orchestrator runs each step against the policy envelope the ECD set: which steps need ECD approval, which run on policy, which trigger exceptions. Policy lives at the workflow level, not buried in 12 Zaps no one can audit when the holdco asks.

The teams still running horizontal automation have hundreds of Zaps and nobody knows what runs against which client. The teams that move to vertical integration have two orchestrators, each ECD-signed-off, each auditable end-to-end.

---

**One Orchestrator per High-Leverage Workflow**

The right unit is one orchestrator per high-leverage creative workflow. Not one orchestrator for the whole dept, not one per Sub Agent.

- **A single dept-wide orchestrator is too coarse.** If one orchestrator owned brief-to-concept and concept-to-asset and awards-entry and voice-corpus-refresh all at once, the policy envelope would collapse and the ECD would lose the ability to set different craft thresholds per workflow.
- **Per-Sub-Agent orchestrator is too fine.** The Copy Drafter is already a bounded autonomous worker. Wrapping it adds latency and a redundant control layer.
- **Per high-leverage workflow per dept is the right unit.** Creative & Content has the Brief-to-Concept Orchestrator and the Content Production Orchestrator. That is the typical Phase 3 footprint.

The dept also participates in the agency-wide Pitch-to-Win Orchestrator (Creative & Content's concept-territory and manifesto Sub Agents are called by it) but does not own that workflow. Beyond two, more is solutionism inside this dept.

---

**What an Orchestrator Actually Does in a Day Inside Creative & Content**

Take the Brief-to-Concept Orchestrator as the worked example for this dept.

- **Trigger.** A signed brief lands in Asana, tagged to a client and a Creative Director.
- **Read the Brain.** The orchestrator queries this client's voice corpus, recent winning concept territories on adjacent briefs, killed-concept rationale, and active brand-voice constraints (the "never say" list, the brand book version, the tone-of-voice anchors).
- **Brief Interrogator Sub Agent.** Surfaces gaps and drafts the clarification email back to the Account Director. L1; Senior Writer reviews before sending.
- **Reference Puller Sub Agent.** Assembles an inspiration board from past Bynder work, awards-shortlisted reference, and curated external sources, with provenance per asset.
- **Moodboard Generator Sub Agent.** Generates 3 to 5 visual territories using Midjourney, Firefly, or the dept's licensed generative stack, grounded in brand and references. L1; Art Director reviews.
- **Human approval gate.** Creative Director reviews moodboards and reference deck, picks 2 to 3 territories. Adjustments log back to the Brain.
- **Concept Drafter Sub Agent.** Writes the concept territory for each: insight, idea, manifesto, three example executions. Grounded in the voice corpus. L1 throughout because the manifesto is craft; Senior Writer reviews.
- **Write back and log.** Concept drafts route into the deck template in Keynote or Figma with full provenance: which Sub Agent drafted what, which voice corpus version grounded it, who approved, when. ECD signs off before any client share.

The team's day used to be "interrogate the brief, pull references for two days, build moodboards, write the territories, build the deck." Under the orchestrator it becomes "review the morning concepts, sit in the concept room to pick the leap, write the manifesto the AI cannot." The orchestrator replaces the stitch-and-prep work, not the craft.

---

**Why Vertical Integration Beats the Alternatives**

Three alternatives get pitched, and all underperform vertical integration:

- **Buy a vendor's "AI campaign generator."** It only knows the vendor's product. The moment the workflow crosses Asana into Frame.io into Bynder into the voice corpus into Keynote, the agent stops working. And it has no access to the dept's years of past pitches and killed-concept rationale, which is exactly the asset that grounds every good concept.
- **Run more horizontal Zaps.** Scales linearly until it does not. Past 40 Zaps nobody knows what runs against which client, the brand-voice IP wall gets ambiguous, and the client-procurement review on AI use cannot be answered cleanly.
- **Custom-code in-house.** Requires engineering headcount Creative & Content does not control, and tends to reinvent the brand-voice grounding pattern badly. The platform's dept orchestrators give Creative & Content the pattern out of the box.

---

**What Vertical Integration Changes Day-to-Day**

The day-to-day shifts in five visible ways inside this dept:

- **The Monday concept stand-up changes.** The orchestrator produces the brief-status + killed-concept view automatically; the stand-up becomes about the leap, not the data gathering.
- **The craft team's day moves up the value chain.** Brief-interrogation, reference-pull, and moodboard-build compress. Freed-up hours go to the concept leap, chemistry-meeting prep, awards-entry craft.
- **The Senior Writer's role evolves.** Manifesto-stitcher work moves toward exception handling on Copy Drafter's L2 cutdowns, voice-corpus stewardship, and the headlines that win the room.
- **Brand-voice compliance becomes a policy-review job.** Creative Director reviews voice-grounding policy monthly, exceptions weekly. A client-procurement review takes minutes to fulfil, not days.
- **Campaign craft knowledge lives in the Brain and orchestrator, not the Senior Writer's laptop.** When a Senior Writer leaves or a freelancer rotates off, the campaign keeps shipping and the next freelancer inherits a working workflow.

---

**What This Means For You**

- **For the Executive Creative Director.** Vertical integration is the architecture that lets Creative & Content compound. Pick two workflows to start (Brief-to-Concept first, Content Production second), prove the pattern, stop. The dept-relevant metric is workflows-fully-orchestrated, not Sub-Agents-shipped.
- **For the Creative Director.** Your orchestrator is the artefact that captures how Creative & Content works at its best. Treat the workflow design as a serious exercise. Get your most opinionated Senior Writer and your most cautious Account Director in the room. The orchestrator you ship is the workflow the dept runs from then on.
- **For the Senior Writer and Design Director.** The end-to-end audit trail on voice grounding is a single query, not a reconstruction across 14 systems. Write the voice-corpus policy once, version it, and reuse across both orchestrators and every client. The Chinese wall is enforced at the Brain layer and inherited by every orchestrator.
- **For the AI Champion inside Creative & Content.** Resist more horizontal Zaps. The right move in Phase 3 is fewer, deeper orchestrators. Help the ECD see the difference between "60 automations" (a coordination liability) and "two orchestrators covering brief-to-concept and concept-to-delivery" (a compounding craft asset).
- **For a Senior Copywriter or Junior Art Director.** Notice which parts of your day compress (chasing briefs, stitching references, version-naming, status updates) and which elevate (the concept leap, the manifesto, the client read). The freed-up hours determine whether your work ships shortlisted at Cannes.

---

**Apply It**

Pick one Creative & Content workflow. Sketch the sequence: trigger, each step, which Sub Agent runs it, where approval gates sit, what the policy envelope and voice grounding look like, where exceptions go. If you can sketch it in 15 minutes, it is ready for an orchestrator. If three people still disagree after an hour, tighten it manually first.
