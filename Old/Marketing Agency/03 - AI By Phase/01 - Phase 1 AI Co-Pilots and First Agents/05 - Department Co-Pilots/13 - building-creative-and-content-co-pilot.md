**Overview**

This is day one of building the Creative & Content Co-Pilot. The platform is signed, the pilot creative is briefed, and the next twelve weeks belong to the Studio Operations lead and the rollout cohorts. This lesson compresses what "build the Co-Pilot today" means for a Creative & Content team: the four to six Sub Agents that scaffold this Co-Pilot in Phase 1, what changes on day one for the Senior Writer or Designer at their desk, and the commitments the team makes when they flip the switch. Where you need deeper treatment, this lesson points back to the by-department view by name.

---

**What "Building the Co-Pilot" Actually Means in Phase 1**

The Creative & Content Co-Pilot is not a new tool installed alongside Workamajig, Asana, Figma, Adobe Creative Suite, and Frame.io. It is a single chat surface over the systems the team already opens every day. The build is mostly configuration: OAuth scopes against the existing identity provider, connectors to the project management tool and asset library, retention policy to match the client-confidentiality rules in the MSA, and a library of agency-specific prompt scaffolds for daily workflows.

Underneath that chat surface, the Co-Pilot is scaffolded by four to six dept-scoped Sub Agents running under heavy human-in-the-loop control. A Sub Agent in Phase 1 is not a separate product the creative talks to; it is a specialised capability inside the Co-Pilot that activates when the conversation calls for it. Sub Agents are a cross-phase pattern. In Phase 1 they live inside the Co-Pilot under tight HITL; in Phase 2 they grow memory through the dept Brain; in Phase 3 they get composed by orchestrators inside a Multi-Agent System. Today you build the Phase 1 version.

For how the Co-Pilot foundation works (what it is, what it costs, why it goes first), see the Foundation for Department Co-Pilots & Costs lesson in the by-department view.

---

**The First Four to Six Sub Agents That Land in This Co-Pilot**

These are the Sub Agents the Creative & Content Co-Pilot scaffolds against on day one. They are deliberately production-layer Sub Agents, never craft-layer. The ECD's authorship line is held throughout.

- **Brief Interpretation Sub Agent.** Reads a raw client brief from the inbox or project management ticket, parses it into the agency's standard creative brief format (objective, audience, deliverables, mandatories, tone, success measures, deadline), flags missing fields back to the Account Director, and posts the structured draft into Workamajig or Asana. Heavy HITL: the Creative Director signs every brief before it enters the studio.
- **Brand Voice Checker Sub Agent.** Reads a copy draft against the client brand voice corpus, classifies as on-voice, drift-risk, or off-voice, and surfaces the lines that drift. Heavy HITL: the Senior Writer accepts or rejects. The Co-Pilot never publishes copy.
- **Review Round Consolidator Sub Agent.** Reads a long Frame.io comment stream, a marked-up PDF, or a client email thread, and consolidates them into one tracked-change document grouped by what changed, what is approved, what is blocked, and what is contradictory. Heavy HITL: the Senior Producer signs off before it goes to the studio.
- **Asset Versioning Sub Agent.** Reads the asset library state in Frame.io or the shared drive, drafts the version note, and updates the project management ticket. Heavy HITL: the Studio Manager confirms before the ticket moves.
- **Case Study Retrieval Sub Agent.** Reads an inbound brief or RFP, searches the agency's case study library for the past projects most relevant by sector, deliverable, or budget shape, and returns them with a one-line rationale per pick. Heavy HITL: the Head of New Business decides which to include.
- **Proofing Pass Sub Agent.** Runs a structured proof against grammar, factual claims, brief mandatories, and client legal flags (claims substantiation, competitive claims, regulated category language). Heavy HITL: the Creative Director signs off before copy ships.

Notice what is missing: concept generation, headline writing, campaign idea, art direction, design composition. Those are craft work. They stay with the human. The Phase 1 Co-Pilot is the production layer beneath the craft. For how the craft line gets explained without losing trust, see the Rollout Across the Team lesson in the by-department view.

---

**What Changes on Day One for the Senior Writer or Designer**

The Senior Writer or Designer is the Creative & Content IC this Co-Pilot is built for. On day one of go-live, three things look different at the desk.

Brief landing changes. Today, a raw client brief arrives by email or in Workamajig and the writer reads it cold, then manually transposes into the agency's creative brief template (twenty to forty minutes per brief). From day one, the Brief Interpretation Sub Agent has already drafted the structured brief by the time the writer opens it, missing fields flagged. The writer checks the draft, asks the Account Director the flagged questions, and routes to the CD.

The proofing round changes. Today, the Senior Producer manually collects review comments from Frame.io, email replies, and marked-up PDFs across three rounds. From day one, the Review Round Consolidator Sub Agent drafts the consolidated change log. The producer checks and signs off, not assembles.

The brand voice check changes. Today, a Senior Writer drafting for a less-frequent client re-reads the brand voice corpus to recalibrate. From day one, the Brand Voice Checker Sub Agent surfaces the lines that drift. Craft judgement is still the final call; the recalibration overhead is gone.

For the day-by-day cadence in the first two weeks, see the Pilot Example lesson in the by-department view.

---

**What the Team Commits to on Day One**

Building the Co-Pilot is a set of commitments, not just a configuration. The Managing Director, the ECD, the Studio Operations lead, and the Head of People sign off on these before go-live.

Access parity. The Co-Pilot inherits the team member's permissions exactly. A junior writer's Co-Pilot sees their assigned projects only. A Senior Designer on Client A cannot pull the brand voice corpus of Client B through the Co-Pilot. Per-account scoping is configured in the connector layer before go-live, not patched in later. For the full treatment of per-account scoping and cross-client IP leakage, see the Permissions & Access Control lesson in the by-department view.

Heavy HITL on every Sub Agent. Phase 1 is review-then-send. The Co-Pilot does not send a client email, save a project note, or publish copy without a named human approving the draft. The first three months are about earning trust one accurate output at a time.

The craft-protection rule, in writing. The agency's AI use policy states that the Co-Pilot does not produce concept, headline, or final craft work, and this is communicated to clients at MSA renewal. The ECD's authority over creative output is not negotiable in Phase 1.

Regulator grounding. Any AI-assisted copy in a regulated category (financial services claims, food and health claims, alcohol, gambling, children's advertising under CARU, COPPA, ASA in the UK, FTC Endorsement Guides in the US) goes through the agency's legal review path with the AI involvement documented. EU AI Act provisions on generative artefacts apply where the agency works for European clients.

Weekly audit log review. The Studio Operations lead spends one hour per week walking the audit log. Not quarterly; weekly until the team has many weeks of clean signal.

---

**Where Phase 2 and Phase 3 Sit From Here**

Phase 2 brings the dept Brain online: cross-session memory and a retrieval corpus that lets the Co-Pilot remember a client's tone across projects, recall the agency's past pitches in a category, and ground its drafts in accumulated dept knowledge rather than just the documents in the current chat. The same Sub Agents become more powerful because they read from the Brain, not just live connectors. Phase 2 is months away.

Phase 3 brings orchestrators and a Multi-Agent System that composes Sub Agents into longer workflows. A Chief Agent at the dept level coordinates Sub Agents across briefs, projects, and accounts under bounded autonomy. Phase 3 is a year out and depends on Phase 1 trust and Phase 2 memory. For the twelve-week Phase 1 picture, see the Conclusion of Co-Pilot Setup lesson in the by-department view.

---

**What This Means For You**

- **For the Managing Director**: building the Co-Pilot is a twelve-week investment with the pilot in weeks one and two and the three-cohort rollout in weeks three through ten. The investment is small (low six figures all-in for a thirty-person dept) and the productivity lift is measurable from week one. The craft line is held by design.
- **For the Executive Creative Director**: the four to six Sub Agents that land in the Co-Pilot are explicitly production-layer. None of them produce concept, headline, or final craft work. Your authorship line is intact and the agency's positioning is unchanged. Your job in the rollout is the signal you send to the dept that this surface is safe to adopt.
- **For the Senior Writer or Designer**: the day-one change is that brief interpretation, brand voice checking, and review round consolidation are draft-then-edit work instead of build-from-scratch work. The craft itself stays with you. You will recover four to eight hours a week of production-layer time.
- **For the Studio Operations lead**: this is your project for the next twelve weeks. The connector configuration, the per-account scoping, the weekly audit log review, and the cohort rollout cadence all sit on your calendar. Your discipline is what makes this land.
- **For the Account Director**: you are upstream of the Brief Interpretation Sub Agent. The cleaner the brief comes in from the client, the better the structured draft. The day-one habit change is sending the brief into the project management tool, not buried in an email thread.
- **For the Skeptical Veteran**: the Co-Pilot does not touch your concepts, your headlines, or your craft judgement. It compresses the production layer beneath the craft. If this surface ever drifts toward the craft, the agency's AI use policy and the ECD's veto stop it.

---

**Apply It**

Today, before anything else, write the one-page Day One Commitment Memo and circulate it to the ECD, the Studio Operations lead, the Head of People, and the pilot creative. Four sections: the four to six Sub Agents that land in the Co-Pilot, the access parity rule with per-account scoping, the craft-protection rule (Co-Pilot does not produce concept, headline, or final craft work), and the weekly audit log review owner. Get four signatures. That memo is the document the dept points back to when the first skeptic asks what changed.
