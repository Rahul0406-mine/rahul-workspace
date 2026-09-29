**Overview**

It is day one of Phase 1 for Studio Operations. The Head of Studio has nominated a Studio Director to own rollout, the Co-Pilot license is provisioned, the first three connectors are scoped, and the volunteer Executive Producer has the calendar invite for kickoff. This lesson is the synthesis view: which 4 to 6 Sub Agents land inside the Studio Operations Co-Pilot from week one, what changes for the Studio Manager on the morning of go-live, and what commitments the agency signs up to in access control, content sensitivity, and regulator grounding. Each by-department view lesson is called out as the deeper-treatment reference when you need it.

---

**What "Building the Co-Pilot" Actually Means in Studio Operations**

It does not mean building a model or writing custom code. It means selecting a platform, wiring three or four connectors, defining four to six tightly-scoped Sub Agents that sit inside the chat surface, and standing up the human-in-the-loop discipline that keeps every external send, every resourcing change, and every freelancer booking under a named person's name.

The Co-Pilot is the conversational front door. The Sub Agents are the named, single-purpose workers inside it. The Studio Manager opens one chat box, asks for the morning status pull, and the Status Synthesis Sub Agent runs. They ask for a brief on the colourist for the Friday cutdown, and the Freelancer Brief Sub Agent runs. Same surface, different worker under the hood, every output reviewed and signed by the human before anything leaves the building.

For the deeper explanation of what a Co-Pilot is, how it is licensed, and the cost shape, see the Foundation for Department Co-Pilots & Costs lesson in the by-department view.

---

**The First Four to Six Sub Agents Inside the Studio Operations Co-Pilot**

These are the named workers that land in the chat surface on week one. Each has a tight scope, a clear trigger, a single human reviewer role, and a measurable output.

- **Status Synthesis Sub Agent.** Triggered by the Studio Manager every morning. Reads live project tickets in Asana or Monday or Workamajig, the resourcing schedule in Float or Resource Guru, the producer Slack channel, and the calendar. Produces a traffic-light status pull. Replaces the 30-minute manual sweep with a five-minute prompt-and-review.
- **Freelancer Brief Sub Agent.** Triggered by the Senior Producer when a freelance creative needs booking. Reads the project ticket, the brief, the references in the project folder, and the agency's past-brief format. Drafts in the producer's voice. The producer reviews and sends under their own name. The freelancer sees the producer's signature, exactly as today.
- **Timesheet Chase Sub Agent.** Triggered by the Studio Coordinator (or scheduled daily). Reads Harvest, Toggl, or Workamajig for unlogged hours, cross-references the project ledger, and drafts chase emails to named creatives in the producer's voice. The Coordinator reviews, hits send.
- **Resourcing Conflict Surfacing Sub Agent.** Triggered by the Resource Manager (or scheduled weekly). Reads the resourcing schedule across the next four weeks, identifies overbookings, holiday clashes, and freelancer-availability gaps, and proposes options. This Sub Agent only surfaces and proposes. The resourcing call is the Resource Manager's, every time, in Phase 1.
- **Stand-up Prep Sub Agent.** Triggered by the Executive Producer the morning of the producer stand-up. Pulls a one-page studio brief: status across live projects, resourcing picture, top three asks this week, freelancer bookings going out. Replaces the 20-minute pre-meeting prep with a two-minute review.
- **Utilisation Snapshot Sub Agent (optional week-one, common by week three).** Triggered by the Head of Studio for the weekly finance check-in. Reads the time tracker, summarises billable utilisation at the studio level and per-discipline. Stays at the operator's existing scope.

Four to six Sub Agents, scoped, named, shipped inside one chat surface. Heavy HITL on every one. No autonomous action, no external send, no resourcing change without a human in the loop.

For the live walkthrough of how the pilot operator runs these on day one, day five, day ten, and day fourteen, see the Pilot Example lesson in the by-department view.

---

**What Changes on Day One for the Studio Manager**

The Studio Manager's morning before go-live: open Asana, Float, Slack, Gmail, Workamajig, and the producer doc, then switch between them for two hours synthesising what is in flight. Their morning after go-live: open the Co-Pilot, ask the Status Synthesis Sub Agent for the morning pull, get the same picture in five minutes, spend the time recovered on the calls only a human producer can make - freelancer-relationship management, account-team negotiations, deadline-judgement conversations with the ECD.

The tab-switching tax collapses. The producer judgement does not move. The Co-Pilot speeds up synthesis and drafting; the resourcing call, the staffing call, and the freelancer-relationship call all stay with the named human role they sat with the day before.

For the cohort-by-cohort rollout that gets the rest of the dept onto this same morning by week ten, see the Rollout Across the Team lesson in the by-department view.

---

**What the Team Commits To On Day One**

Building the Co-Pilot is not a software install. It is a set of agency commitments. On the morning of go-live, the dept signs up to:

- **Access parity, no exceptions.** The Co-Pilot inherits the operator's permissions exactly. No service account, no super-user studio-wide read. A junior coordinator's Co-Pilot sees their assigned projects only; the Head of Studio's sees the studio-wide picture. For the full treatment, see the Permissions & Access Control lesson in the by-department view.
- **Three sensitive surfaces protected from week one.** Freelancer-contractor data (rates, performance notes, contracts) stays scoped per role. Client-confidential project content stays scoped per account or per project. Timesheet and utilisation data stays at the operator's existing scope. Pitch and new-business folders carry a stricter access list that the Co-Pilot inherits automatically.
- **Regulator-grounded outputs.** ASA (UK), FTC Endorsement Guides, GDPR / UK GDPR for freelancer-contractor data, and the EU AI Act for generative artefacts all sit behind the access scoping and the audit log. Every Co-Pilot action is logged under the named human, attributable for any ASA challenge, FTC review, or GDPR subject-access request.
- **Heavy human-in-the-loop on every Sub Agent.** Every freelancer brief is reviewed and sent by the Senior Producer. Every status note is reviewed before save. Every resourcing change is decided by the human Resource Manager. Every external commitment goes through the named producer.
- **NDA walls and competing-brand conflict policy preserved.** A producer working \[Brand A] does not see \[Brand B] materials in their Co-Pilot, exactly as today. Per-account scoping at the connector layer plus producer review on every external send.

For the honest brief on what these commitments cannot fix (connector gaps, hallucinations, the HITL ceiling), see the Limitations lesson in the by-department view.

---

**What Comes Later (And Why It Is Not the Co-Pilot's Job Yet)**

The Co-Pilot in Phase 1 is intentionally bounded. It runs from per-message context plus live connector reads. It does not yet have:

- **A persistent department memory.** Each conversation starts fresh on cross-project synthesis. The Studio Director cannot ask "what did the Co-Pilot say about resourcing last Tuesday" and get a coherent answer. That memory and the dept-wide retrieval corpus is what the Brain (Phase 2) brings.
- **An orchestrator that runs Sub Agents in sequence.** Right now the Studio Manager calls each Sub Agent by hand. The Chief Agent and the orchestrator pattern that fans one strategic question out across multiple Sub Agents in a coordinated chain is what the Multi-Agent System (Phase 3) brings.

Both are forward-looking. Both depend on the Co-Pilot landing well in Phase 1. For the close of Phase 1 and the bridge into the four scoped Sub Agents that follow, see the Conclusion of Co-Pilot Setup lesson in the by-department view.

---

**What This Means For You**

- **For the Managing Director and Head of Studio.** Day one is a commitment to access parity, heavy HITL, and a producer-shaped rollout. Back the Studio Director publicly, hold the line on "the resourcing call stays with the human," listen to cohort-1 pioneers. Twelve weeks from now you have a productivity lift of six to ten hours per operator per week and a dept calibrated for Phase 2.
- **For the Studio Director (rollout owner).** This is your job for ten weeks. Four to six Sub Agents in the chat surface, three connectors, one volunteer pilot operator, three cohorts on a two-week stagger.
- **For the Executive Producer and Senior Producer.** The Co-Pilot collapses your tab-switching tax. Status Synthesis and Stand-up Prep are your daily wins from week one. Freelancer Brief drafting compresses brief time without changing the freelancer relationship.
- **For the Resource Manager.** The Resourcing Conflict Surfacing Sub Agent makes the weekly sweep cheaper and earlier. The call is yours, every time.
- **For the Studio Coordinator.** Your role shifts from execution to oversight - reviewing AI-drafted briefs, deciding which timesheet chases need human follow-up. The producer-track ladder gets steeper, and coordinators who learn to direct AI well gain a measurable career advantage.
- **For IT and Operations.** OAuth scoping, audit-log routing, retention configuration, off-boarding automation. Freelancer-contractor data and per-project NDA walls need extra care.
- **For the Skeptical Veteran Producer.** Your institutional memory is the dept's IP and the Co-Pilot does not replace it. It does the manual synthesis you do not enjoy. Try it once on a morning status pull.

---

**Apply It**

Today, with the Head of Studio's sign-off, name the Studio Director as rollout owner and put the four to six Sub Agents on a single page: name, trigger, human reviewer, expected output, success metric. Pin it in the studio channel. Send the calendar invite for the pilot operator's day-one kickoff. Walk through the Permissions & Access Control checklist with IT before the first connector is wired. The deeper-treatment lessons in the by-department view are your reference deck for each next step.
