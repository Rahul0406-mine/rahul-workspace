**Overview**

The single biggest architectural shift inside PR & Influencer in Phase 3 is vertical integration. Up to Phase 2 each Sub Agent ran independently: a PR Account Manager kicked off the journalist-list builder, an Influencer Coordinator ran the vetting Sub Agent on a new creator, the coverage-monitoring Sub Agent ran on its own cron. Each pulled from the PR & Influencer Brain but none coordinated with the others. Phase 3 introduces a dept orchestrator that sits above the dept's Sub Agents and runs the high-leverage PR and creator workflows end-to-end: trigger fires, orchestrator reads the Brain, orchestrator calls Sub Agent A, takes its output, calls Sub Agent B, gates at the PR Director or Influencer Lead's approval point, calls Sub Agent C, writes back to Muck Rack and the brief tool, logs every step. This lesson explains why vertical integration is the right pattern for PR & Influencer, how it differs from horizontal automation, and what it changes day-to-day inside the dept.

---

**Vertical vs Horizontal Integration Inside PR & Influencer**

Most pre-Phase-3 PR automation is horizontal: a Zapier chain that watches one system and writes to another. A coverage clip lands in Meltwater, a Zap pings the PR Account Manager. A creator signs in DocuSign, a Zap opens the campaign tracker. Horizontal chains are useful, cheap, and brittle. Each one knows about two systems and one trigger.

Vertical integration is different in three ways:

- **The orchestrator owns a workflow, not a hop.** The Press Pitch orchestrator owns "launch confirmed > Brain pulls journalist relationships > journalist-list Sub Agent builds the tiered list > pitch-draft Sub Agent drafts per-journalist personalised pitches > PR Director reviews > embargo-tracking schedules > follow-up-cadence sequences > coverage-monitoring watches > sentiment-read summarises > daily wash-up lands in the PR Director's inbox."
- **The orchestrator reads the PR & Influencer Brain at every step.** Press Pitch queries the Brain for this journalist's recent stories, this outlet's embargo posture, this client's past coverage tone, this spokesperson's approved talking points. Influencer Campaign queries the Brain for the creator's past performance, contract terms, brand-category exclusivity, and disclosure-compliance record.
- **The orchestrator enforces policy and HITL at the workflow level.** Policy on disclosure language, embargo windows, journalist do-not-contact lists, creator brand-category exclusion: all enforced at the workflow level, not buried in 14 separate Zaps.

Depts still running horizontal automation in 2026 have dozens of Zaps and no one knows what runs against what. The dept that moves to vertical integration has two orchestrators, each auditable end-to-end against the FTC / ASA / ACCC.

---

**One Orchestrator per High-Leverage PR & Influencer Workflow**

The right unit is one orchestrator per high-leverage workflow inside the dept.

- **Agency-wide orchestrator is too coarse.** The Chief Agent routes across depts but does not own PR & Influencer workflows. A single orchestrator trying to own pitch + influencer + crisis would collide the policies and become unmaintainable.
- **Per-Sub-Agent orchestrator is too fine.** A Sub Agent is already a bounded autonomous worker. Wrapping it adds latency and redundant control.
- **Per high-leverage workflow is the right unit.** Press Pitch owns the press-push workflow. Influencer Campaign owns the paid-partnership workflow. PR Crisis Response (year two) owns incident response.

A typical PR & Influencer Phase 3 footprint is 2 orchestrators in year one and 3 by year two. Four or more inside one dept and you have a coordination problem disguised as an autonomy problem.

---

**What the Press Pitch Orchestrator Actually Does in a Day**

Take the Press Pitch orchestrator on a launch-week scenario.

- **Trigger.** A launch is confirmed in Asana with embargo window. The PR Director kicks it off: "Run Press Pitch on the \[client] \[product] launch, embargo lifts \[date/time], target tier-1 trade and consumer tech."
- **Read the Brain.** Orchestrator queries for this client's past coverage, this category's recent stories, the approved-spokespeople list with current talking points, the journalist-relationship corpus filtered to relevant beats, and embargo house rules.
- **Journalist-list builder Sub Agent.** Assembles a tiered list with per-journalist relationship score, recent stories, last-contact date, and embargo posture. L1; PR Director reviews.
- **Pitch-draft Sub Agent.** Drafts per-journalist personalised pitches grounded in the journalist's beat and the client's approved messaging. L1; Senior PR Account Manager reviews each.
- **Human approval gate.** The PR Director reviews the full set, edits framing, approves send. Edits log back to the Brain.
- **Embargo-tracking Sub Agent.** Schedules sends inside the embargo window with lift-time hard-enforced.
- **Follow-up-cadence Sub Agent.** Sequences follow-ups per outlet's response pattern. L1 on draft; L2 on scheduling.
- **Coverage-monitoring Sub Agent.** Watches the Meltwater and Cision feed post-embargo, pulls clips into the tracker, runs sentiment-read, surfaces tier-1 misses for second-wave pitching.

The PR team's launch week used to be "build the list, draft per-journalist, chase follow-ups across three days, pull clips, summarise sentiment." Under the orchestrator it becomes "review the morning pitch queue, approve the send batch, sit on broadcast prep, write the journalist coffees that win the next launch."

---

**Why Vertical Integration Beats the Alternatives**

Three alternatives get pitched, all underperform vertical integration:

- **Buy a single-vendor end-to-end PR product.** Some PR-tech vendors pitch their own "AI press push" feature inside their product. It only knows their data. The moment your workflow crosses Muck Rack into the brief tool into the contract library into Asana, the vendor-locked agent stops working.
- **Run more horizontal Zaps.** Past 30 Zaps inside one dept no one knows what runs against what, the audit story collapses, and the FTC question on a paid post without the right label cannot be answered cleanly.
- **Custom-code each workflow.** Reinvents the pattern badly and tends to skip disclosure-language grounding. The platform's dept orchestrator gives you the pattern out of the box with audit, identity, journalist-relationship grounding, and disclosure-language enforcement built in.

---

**What Vertical Integration Changes About How PR & Influencer Operates**

The day-to-day shifts in five visible ways:

- **The Monday dept stand-up changes.** Previously the PR Director and Influencer Lead spent the morning pulling reports from Muck Rack, Meltwater, Tagger, and campaign trackers. The orchestrator produces the view automatically and the stand-up becomes about exceptions: the journalist who flipped negative, the creator who breached disclosure, the embargo that may have leaked.
- **The senior PR team's day moves up the value chain.** List build and follow-up chase compress. Freed hours go to broadcast prep, spokesperson coaching, the journalist coffee, and awards-PR craft.
- **The PR Account Manager's role evolves.** List-builders and clip-chasers move toward exception handling, relationship signal-reading, and crisis-prep.
- **Disclosure compliance becomes a policy-review job.** The Studio Operations Lead reviews disclosure policy monthly, exceptions weekly, audit logs on demand. An FTC inquiry takes minutes to answer.
- **Journalist and creator knowledge lives in the Brain, not the PR Account Manager's laptop.** When a Senior PR Account Manager leaves, the relationship corpus stays. The next Account Manager inherits a working workflow.

---

**What This Means For You**

- **For the PR Director / Head of PR.** Vertical integration is the architecture that lets your dept compound. Pick one workflow to start (almost always Press Pitch), prove the pattern, then expand to Influencer Campaign. The dept metric is workflows-fully-orchestrated, not Sub-Agents-shipped.
- **For the Influencer Lead.** Your Influencer Campaign orchestrator captures how the dept runs creator work at its best. Treat workflow design seriously: trigger, steps, decision points, disclosure-language grounding per region and platform, contract gates, content-review checkpoints. The orchestrator you ship is how the dept runs influencer from then on.
- **For the Studio Operations Lead.** Vertical integration is your friend in PR & Influencer above any other dept. The end-to-end audit trail per paid post is a single query. Write the disclosure-language template once, version it, inherit across both orchestrators.
- **For the AI Champion.** Resist the pull toward more horizontal Zaps. The right move is fewer, deeper orchestrators that own end-to-end workflows. "We have 30 PR automations" is a coordination liability; "we have two orchestrators covering the workflows that move the quarter" is a compounding asset.
- **For the Senior PR Account Manager and Influencer Coordinator.** Vertical integration compresses list-building, copy-paste, follow-up chase, clip-pulling, weekly recap, and elevates journalist coffees, broadcast prep, creator chemistry calls, and awards-PR storytelling.

---

**Apply It**

Pick one workflow. Most PR Directors pick Press Pitch on a launch; most Influencer Leads pick a multi-creator paid-partnership campaign. Sketch as a sequence: trigger, each step, which Sub Agent runs it, where approval gates sit, what the Brain grounding looks like (journalist relationships for pitch, disclosure language for influencer), where exception paths go. If you can sketch it in 15 minutes, it is ready for an orchestrator.
