**Overview**

If you walk into a Studio Operations function in any agency past 30 people and ask the Traffic Manager how many automations they run, the answer is "I have no idea." Workamajig has triggers. Asana has rules. Monday has automations. Zapier has chains. Bynder has auto-tagging. Frame.io has watch folders. Slack has reminder bots. None of them know about each other. Phase 3 changes this. The Studio Resource Planning orchestrator becomes the single vertical owner of the dept's end-to-end workflows, and every existing horizontal automation either gets absorbed under it or gets retired. This lesson explains why vertical integration is the right pattern, what it changes about the dept's day, and what the absorption plan looks like.

---

**The Mess Studio Operations Inherits**

The dept is the natural dumping ground for automation. When something fails between Creative and Production, the Traffic Manager writes a Zap. When an NDA expires and nobody catches it, the Studio Operations Lead asks the AI Champion to wire an alert. Five years in, the dept is running:

- **30 to 80 horizontal automations.** Asana rules, Monday recipes, Workamajig triggers, Zapier chains, Bynder auto-tags, Frame.io watch folders, Slack bots, calendar-sync scripts. No one person can list them all.
- **A side spreadsheet for everything the systems do not handle.** The conflict-of-interest register, the freelancer day-rate band, the burnout watchlist, the on-leave calendar, the brand-voice corpus version log.
- **A WhatsApp or Slack channel where the actual coordination happens.** Because the systems and the automations cannot reach across each other, humans stitch the gaps in chat. The audit trail is whatever Slack search returns.

This is not a Studio Operations failure - it is the natural state of a dept that owns connective tissue without an integration layer. Phase 3 is the integration layer.

---

**Vertical vs Horizontal in Studio Operations Terms**

The shift is concrete:

- **A horizontal Zap owns one hop.** "New brief in Asana > notify Traffic Manager in Slack" is one Zap. The dept might run 12 brief-related Zaps across Asana, Monday, Slack, email, and Workamajig. Each knows two things and nothing else.
- **A vertical orchestrator owns the whole workflow.** The Studio Resource Planning orchestrator owns "new brief lands > Capacity Read Sub Agent surfaces who is free > NDA and Conflict Check Sub Agent screens any flagged freelancers > Booking Proposal Sub Agent drafts a resourcing plan > Traffic Manager approves or routes exceptions > Freelancer Onboarding Pack Sub Agent generates day-one materials for new externals > Burnout Signal Sub Agent flags any senior craft person who would tip over the policy band." End-to-end. Audited at the workflow level.
- **A horizontal Zap has no memory.** The orchestrator queries the Brain at every step. The Booking Proposal Sub Agent grounds against this freelancer's actual past assignments, this Senior Designer's last six months of utilisation. The output is a proposal that knows the dept's history.
- **A horizontal Zap either runs or does not.** The orchestrator runs each step against the policy envelope the Studio Operations Lead set. Bookings under the junior day-rate ceiling run L2; senior bookings, conflict exceptions, and any freelancer on the burnout watch trigger L1 escalation. Policy lives in one place the dept can audit.

The dept that moves to vertical integration goes from 60 ungoverned automations to one governed orchestrator. The audit story collapses from "let me check 14 systems" to "let me show you the workflow trace."

---

**One Orchestrator for the Dept, Co-Ownership in One Adjacent Orchestrator**

The right shape is:

- **Studio Resource Planning Orchestrator (owned).** The Studio Operations Lead owns this end-to-end. Capacity, conflict, booking, onboarding, burnout - the dept's complete weekly workflow.
- **Concept to Production Orchestrator (co-owned with EP).** The EP owns the workflow; Studio Operations co-owns the schedule, vendor coordination, DAM routing, and post-shoot asset legs.

That is the dept's whole Phase 3 footprint. No third orchestrator. A common failure mode: an over-eager AI Champion proposes a "Studio Status Orchestrator," a "DAM Governance Orchestrator," and a "Freelancer Lifecycle Orchestrator" as separate units - three orchestrators all reading the same Brain and calling overlapping Sub Agents. The right answer is one orchestrator with multiple workflows scoped under it.

---

**What the Orchestrator Actually Does in a Day**

The Studio Resource Planning orchestrator's Monday morning pass:

- **Trigger.** Scheduled at 6am Monday, plus any escalations queued since Friday.
- **Read the Brain.** Current capacity across designers, writers, motion artists, and freelancers; current NDA register and conflict wall; burnout-watch list; DAM taxonomy version.
- **Call the Capacity Read Sub Agent.** Surfaces this week's bench, over-allocation, leave, and freelancer rotation against the active brief list.
- **Call the NDA and Conflict Check Sub Agent.** Cross-references every proposed booking against the conflict wall. Flags Honda exposure before any Toyota booking. Flags expiring NDAs that would block a Thursday vendor briefing.
- **Call the Booking Proposal Sub Agent.** For each brief that needs resourcing, drafts a proposal: who, why, conflict status, utilisation cost, burnout-watch impact. Grounded in the Brain.
- **Human approval gate.** The orchestrator pauses on every senior booking, every conflict-flagged booking, every burnout-watch flag, every freelancer outside the approved roster. The Traffic Manager works through these in one queue. L2 bookings inside policy go to Workamajig directly with the Resource Manager copied.
- **Call the Freelancer Onboarding Pack Sub Agent.** For any new freelancer cleared at the booking gate, drafts the day-one pack. L1; HR Lead approves before send.
- **Call the Burnout and Ramp Signal Sub Agent.** Flags utilisation threshold breaches and cold ramps. Escalation to the Studio Operations Lead and ECD.
- **Write back and log.** Confirmed bookings hit Workamajig or Float. Onboarding packs route through HR. Every step logs with provenance: which Sub Agent, which Brain context, which human approved, when.

The Traffic Manager's old Monday was three hours stitching across systems. The new Monday is 30 minutes reviewing exceptions and approving senior bookings.

---

**Why Vertical Integration Beats the Alternatives**

- **Buy a single resource-management vendor that "does AI."** Float, Resource Guru, Forecast all pitch AI features now. They only know what they store. The moment your workflow crosses into Asana for the brief, Bynder for the asset trail, and Workamajig for the cost code, the vendor-locked agent stops working.
- **Run more Zaps and Asana rules.** Past 50 chains no one can audit what runs against what. The audit needs a workflow-level diagram, not a screenshot of 80 automation rules.
- **Custom-code orchestration in-house.** Works at large holdco shops with engineering headcount; reinvents the pattern badly everywhere else. The platform's pattern gives Studio Operations the same shape out of the box with audit, identity, and policy built in.

---

**What Vertical Integration Changes**

Five visible shifts:

- **The Monday resourcing meeting becomes about calls, not data.** The orchestrator hands the Traffic Manager an exception queue.
- **The freelancer onboarding cycle compresses.** The Onboarding Pack Sub Agent drafts the whole pack, the HR Lead approves, day one starts ready.
- **The conflict-of-interest register stops being a side spreadsheet.** The NDA Sub Agent runs against a live register every time.
- **The DAM provenance trail becomes defensible.** Every asset carries a provenance block; the holdco audit answer is a query, not a reconstruction.
- **The dept's knowledge stops living in the Traffic Manager's head.** When the Resource Manager is on leave, the orchestrator keeps running.

---

**What This Means For You**

- **For the Studio Operations Lead.** Vertical integration is the architecture that lets the dept compound. The board-relevant metric is workflows-fully-orchestrated, not automations-running.
- **For the Resource Manager.** The orchestrator extends you; it does not replace you. Your craft is the call the orchestrator cannot make - which senior to hold for the renewal pitch, which freelancer to ramp into a stretch role.
- **For the Traffic Manager.** Policy ownership is yours. Calibrate it in the first month. Watch the exception queue weekly; too long, policy is too tight; too short, policy is too loose.
- **For the Studio Producer.** Your half of Concept to Production benefits from the same vertical integration. Hold shoot-day approvals at L1 and let standard schedule shifts run L2.
- **For the DAM Coordinator.** Your taxonomy is the orchestrator's grounding. Provenance preservation is non-negotiable on every write.
- **For the AI Champion.** Resist the pull toward more horizontal Zaps. Fewer, deeper orchestrators that own end-to-end workflows is the move.

---

**Apply It**

Inside Studio Operations, list every active Zap, Asana rule, Monday recipe, Workamajig trigger, Bynder auto-tag, Frame.io watch folder, and Slack bot the dept owns. Map each to a workflow under the Studio Resource Planning orchestrator. Anything that maps cleanly gets retired and absorbed. Anything that does not map probably is not earning its keep. If you cannot make this list in 90 minutes with the Resource Manager and Traffic Manager in the room, the dept's automation footprint has already outgrown anyone's ability to govern it - which is exactly why Phase 3 is the right next move.
