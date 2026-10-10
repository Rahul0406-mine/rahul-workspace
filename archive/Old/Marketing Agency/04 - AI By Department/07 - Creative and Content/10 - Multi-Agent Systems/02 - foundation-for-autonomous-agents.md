**Overview**

Phase 3 adds a new surface to Creative & Content: the Multi-Agent System. It is the moment the dept's Sub Agents stop running in isolation and start coordinating under an orchestrator, against the workflows that define the studio, with policy and HITL gates at every craft-sensitive step. This lesson sets the foundation for the section from the dept's point of view: what an autonomous agent is inside Creative & Content, how it differs from Phase 1's Co-Pilot and Phase 2's Brain, what "autonomous" actually means when brand-voice IP is at stake, and why the right unit of Phase 3 work is the orchestrator coordinating existing Sub Agents.

---

**The Three Surfaces, Now Coordinated Inside Creative & Content**

Two surfaces are already in place inside this dept. Phase 3 adds the third.

- **Co-Pilot (Phase 1's surface).** Chat-driven assistant inside individual workflows. One headline, one moodboard, one manifesto line at a time. ChatGPT and Claude for writers, Midjourney and Firefly for art directors, Adobe Sensei inside the CC suite, Frame.io comment summaries.
- **Brain (Phase 2's surface).** The Creative & Content Brain - a dept-level intelligence layer with persistent memory. Holds every client's brand-voice corpus, three-plus years of approved campaigns, killed-concept rationale, awards-shortlist patterns, and the Chinese walls between competitor accounts enforced at retrieval.
- **Multi-Agent System (Phase 3's surface).** The dept's Sub Agents coordinated by the Brief-to-Concept and Content Production Orchestrators into end-to-end creative workflows. Policy thresholds and approval gates replace per-action review for narrow, low-risk loops. The Chief Agent sits above and routes cross-dept work that needs Creative & Content's craft input.

Sub Agents are the cross-phase axis. What graduates is autonomy level and orchestration. Phase 1 shipped the first 4 to 6 scoped Sub Agents with heavy HITL. Phase 2 expanded the set so each read from the Brain. Phase 3 introduces the orchestrator pattern: a coordinator that calls existing Sub Agents in sequence against a full workflow, under policy.

---

**What "Autonomous" Means Inside Creative & Content**

Autonomy is a continuum, not a switch. The platform models three levels, and the dept's Sub Agents map cleanly onto them:

- **L1 - Propose only.** The Sub Agent drafts; the human approves before anything ships. Every concept manifesto, every hero copy line, every awards-entry write-up, every voice-grounded body copy sits in a review queue. Copy Drafter on hero copy runs L1 forever.
- **L2 - Act within policy, review out-of-band.** The Sub Agent acts inside an explicit policy envelope (approved voice corpus, approved cutdown patterns) and only out-of-band cases come back for review. Used for social cutdowns where the Creative Director has accepted 95% of drafts as-is on a given client, internal moodboard variants, asset-naming on routine DAM uploads.
- **L3 - Act and notify.** The Sub Agent acts and the craft owner sees the result on a dashboard. Used sparingly: file-version logging in Frame.io and Bynder, Slack pings on round-completion, calendar holds. Never for client-facing copy, manifestos, or awards entry submission.

Most Creative & Content Phase 3 work lives at L1 with selective L2 on routine output. The shift from Phase 2 is not "the agent ships the concept," it is "the Creative Director approves the brand-voice policy once a month and the Copy Drafter runs against it daily on cutdowns." Senior craft time moves from per-action review to policy review, exception handling, and the human-judgement work AI cannot do.

---

**Why Creative & Content Has Its Own Phase 3 Constraints**

Other depts have their own constraints (Production around budget thresholds, Account Management around client confidentiality, Media around spend authorisation). Creative & Content has four non-negotiables that shape Phase 3 design inside this dept specifically:

- **Brand voice as the moat.** The single most valuable asset Creative & Content holds is the brand-voice corpus built across years of campaigns. Phase 3 orchestrators must treat voice grounding as a hard requirement on every client-facing draft. A Copy Drafter that pulls a Nike tagline pattern into an Adidas concept is worse than no Copy Drafter at all.
- **Chinese walls between competitor accounts.** A Concept Drafter running inside the Coke workflow cannot retrieve a single reference, killed concept, or voice token from the Pepsi account. The Brain enforces this at retrieval; the orchestrator inherits it.
- **Craft-visible AI output is platform suicide.** A copywriter or art director who sees an orchestrator post an obvious AI-generated headline under their client's brand loses trust in a single afternoon. Phase 3 orchestrators must be calibrated by the senior craft owner before they ship.
- **Freelancer rotation and IP cleanliness.** The freelance roster rotates weekly. Every freelancer gets time-bounded Brain and orchestrator access scoped to one client and one project; offboarding closes that access on day one. The brand-voice corpus stays inside the dept.

The teams that respect these constraints ship Phase 3. The teams that bolt autonomous concept-drafting on top of a Brain without ECD sign-off get a brand-voice incident at the worst possible client.

---

**Where the Orchestrator Lives in the Creative & Content Stack**

The dept's orchestrators are not new vendor purchases. They are coordination layers that call existing pieces inside Creative & Content:

- **The Creative & Content Brain underneath.** Each orchestrator reads the Brain for memory and grounding before every step. The voice corpus grounds every copy draft; the killed-concept rationale prevents re-pitching dead territories.
- **The dept's Sub Agents above.** The orchestrators call existing Sub Agents from Phase 1 and Phase 2: Brief Interrogator, Reference Puller, Moodboard Generator, Copy Drafter, Concept Drafter, Proofing Round Manager, Asset Namer, Awards-Fit Scorer.
- **The connector layer.** Asana, Monday, or Wrike for briefs. Frame.io and Bynder or the studio DAM for asset versioning. Adobe CC for the design and copy desk. Midjourney and Firefly for moodboards. Slack for craft-team communication.
- **Identity and audit.** Entra ID, Okta, or Google Workspace for identity; the LLM gateway for prompt routing, audit logging, and per-action provenance. Every concept draft is logged with who triggered it, which Sub Agent ran, which voice corpus version grounded the draft, who approved, when.

A clean Phase 3 architecture for this dept has two orchestrators on top of seven Sub Agents drawing from one dept Brain, logging every action to the same audit boundary the Brain uses.

---

**What This Means For You**

- **For the Executive Creative Director.** Phase 3 is where the dept's economics shift. The brief-interrogation and reference-stitch work compresses, and freed-up senior-craft time moves to the concept leap, the manifesto, the chemistry-meeting craft. Plan two orchestrators in year one, not four.
- **For the Creative Director.** Your Brief-to-Concept Orchestrator is yours to own day-to-day. The voice grounding rules, approval gates, and workflow shape are your call. Get your most opinionated Senior Writer and your most cautious Account Director to both sign off. If they disagree, it is not ready for the floor.
- **For the Senior Writer and Design Director.** Phase 3 is mostly a policy and audit project, not an AI project. Every L2 loop needs a written envelope, a HITL gate, and an audit trail. The brand-voice IP wall is gating criteria for go-live. Build the policy template once and reuse it across orchestrators.
- **For the AI Champion inside Creative & Content.** Your job is to translate "ship AI concept-drafting" into "ship the Brief-to-Concept Orchestrator against one client, prove the pattern, then ship the next." The first orchestrator is the template; the second is 30 to 50 percent cheaper.
- **For a Senior Copywriter, Junior Art Director, or Studio Lead.** Phase 3 changes your day. The work that was "open the brief, pull references for a day, build moodboards, then do the real concept work" becomes "review the morning drafts, push the leap, write the manifesto line the AI cannot." Notice which work survives and which compresses.

---

**Apply It**

For Creative & Content, pick the one workflow that, if it ran orchestrator-driven against the Brain, would move the dept's year most. Most teams pick brief-to-first-concept-board. Write the workflow in plain English: trigger, steps, decision points, who approves what, which brand-voice grounding is non-negotiable. That workflow is your first orchestrator. If you cannot name one, your Phase 2 Brain rollout is still where the leverage is. If you can name two, the next five lessons in this section are exactly where you start.
