**Overview**

The second visible change in Phase 3 inside Studio Operations is the prompt itself. Up to Phase 2 the Studio Operations Lead's prompt was scoped: ask the Co-Pilot to draft a resourcing note, ask the Brain to surface a freelancer's last six bookings, ask one Sub Agent to run one check. Phase 3 introduces single multi-agent prompting: the Studio Operations Lead, Resource Manager, or Executive Producer writes one natural-language ask and the Studio Resource Planning orchestrator decomposes it, calls the right Sub Agents in sequence or parallel, gates at the right human approval points, and returns a coordinated result. This lesson explains what that looks like inside the dept, why it is a Phase 3 capability, the failure modes that hurt Studio Operations most, and how to scope cascades so they are useful rather than an audit risk.

---

**What the Prompt Looks Like Across Phases**

Compare prompts a Resource Manager would write across the rollout:

- **Phase 1 prompt (Co-Pilot).** "Draft a Slack note to the Senior Designer asking if she can take the Coca-Cola moodboard next Tuesday." One task, one tool, one output.
- **Phase 2 prompt (Brain).** "Across the last 18 months, which on-roster freelancers have we used most often for FMCG beverage briefs, and which had no conflict flags?" One Brain query, one ranked list.
- **Phase 3 prompt (single multi-agent).** "Run my Monday resourcing pass. Read this week's brief list, surface bench and over-allocation, screen every proposed booking against the conflict wall, draft booking proposals for the senior craft slots, prep onboarding packs for any new freelancers who clear, and flag anyone on the burnout watch I need to look at today." One ask, cascading work across the Capacity Read, NDA and Conflict Check, Booking Proposal, Freelancer Onboarding Pack, and Burnout Signal Sub Agents. The Traffic Manager reviews one queue Monday morning.

The Phase 3 prompt is what becomes possible when the orchestrator can decompose the ask, plan the steps, dispatch to the right Sub Agents under policy, and return a coordinated result.

---

**Why This is a Phase 3 Capability**

Three Studio Operations preconditions:

- **The Studio Operations Brain has to be production-grade.** Capacity history, freelancer roster, NDA register, conflict wall, burnout history, DAM taxonomy - all in one Brain with role-scoped access. The orchestrator cannot decompose "run my Monday pass" if the roster is half in the Brain and half in the Studio Operations Lead's drive.
- **The Sub Agents have to already work in isolation.** Capacity Read, NDA and Conflict Check, Booking Proposal, Freelancer Onboarding Pack, Burnout Signal all need to be shipping at L1 or L2 in Phase 2 with the Traffic Manager and Resource Manager's confidence.
- **The policy envelope and HITL gates have to be written down.** Which bookings run L2 (junior day-rate, approved roster, no conflict flag), which need Traffic Manager approval (senior, exception, new freelancer), which always need the Studio Operations Lead (burnout-watch override, conflict-wall waiver). Without explicit policy the cascade either stalls at every step or runs past a gate that should have held.

Functions that try the multi-agent prompt before these three things are in place produce theatrical demos that fall apart on the first real Monday.

---

**The Decomposition Layer Inside Studio Operations**

How does one prompt become a plan?

- **Intent classification.** The orchestrator reads the prompt and identifies which sub-workflows are in scope. "Run my Monday pass" maps to the full Sub Agent chain. "Onboard the new motion freelancer starting Wednesday" maps to the Freelancer Onboarding Pack Sub Agent plus a Capacity Read scoped to next week. "Audit the conflict wall against the active pitch list" maps to NDA and Conflict Check across pitches only.
- **Scope resolution.** The orchestrator resolves "my" and "this week" against the user's identity, role, account list, and calendar. The Resource Manager's "my" is the dept-wide capacity; the Studio Producer's "my" is the active production schedule. Identity from Entra ID, Okta, or Google Workspace governs which Brains the cascade is allowed to touch.
- **Plan generation.** A step-by-step plan: which Sub Agent runs first, which feeds which, where the HITL gates sit, what the policy envelope is for each step.
- **Plan preview (high-stakes only).** "I plan to read this week's brief list, screen 14 proposed bookings against the conflict wall, draft proposals for 6 senior slots, prep 2 freelancer onboarding packs, and flag 3 burnout-watch items. Approve to run?" Low-stakes cascades (standard asset tagging, calendar holds) run without preview.
- **Dispatch.** Each step writes back to the Brain and to Workamajig, Float, Asana, Bynder, or Frame.io with full provenance.

---

**Failure Modes Specific to Studio Operations**

Three failure modes that hurt the dept particularly:

- **Cascade overreach into bookings.** "Run my Monday pass" becomes "auto-confirm 14 bookings and notify 14 freelancers." Mitigation: hard-coded HITL gates on every booking write, plan preview on any cascade that touches more than a threshold number of records, and platform-enforced refusal to confirm a senior booking without Traffic Manager approval.
- **NDA register staleness amplified at speed.** The cascade can confidently propose a booking against a now-walled freelancer. Mitigation: the conflict check is platform-enforced as the first non-skip step; any cascade that returns no NDA register update warning within the last 24 hours flags. The orchestrator cannot proceed against a register the platform knows is stale.
- **HITL bypass on burnout-watch.** The cascade auto-routes a booking onto a Senior Designer on the burnout watch because the policy was ambiguous. Mitigation: Burnout Signal flags are platform-enforced as hard L1 escalation gates. The Traffic Manager can override case-by-case; the orchestrator cannot.

The platform's design choice is to make the safe path the easy path. The cascade defaults to narrow scope, asks for preview at the boundary, refuses to bypass HITL on bookings and burnout, and respects the conflict wall as non-negotiable.

---

**Where Single Multi-Agent Prompting Pays Back**

Six concrete patterns the dept will use weekly:

- **Monday resourcing pass.** Cascades the full Sub Agent chain across this week's brief list.
- **Pre-pitch resourcing forecast.** "What does the resourcing picture look like if we win three of the four pitches in the next 60 days?" Cascades Capacity Read against forecasted scope, NDA Check against pitch clients, Booking Proposal drafts for hypothetical wins, Burnout Signal at projected utilisation.
- **New freelancer onboarding.** "Onboard \[name] starting Wednesday, scoped to the \[client] account, NDA template \[n]." Cascades the Onboarding Pack Sub Agent plus Capacity Read for the next four weeks plus DAM access scoping.
- **Conflict wall audit.** "Audit the conflict wall against the active pitch list and the next 30 days of bookings." Cascades NDA and Conflict Check across both, flags every exception.
- **Burnout-watch pass.** "Run the burnout-watch pass across the senior craft team for this quarter." Cascades Capacity Read across 90 days of utilisation, Burnout Signal across senior bookings.
- **Cross-orchestrator resourcing check.** "Check that Concept to Production's vendor and shoot-day schedule for the \[client] campaign has no conflicts with our resourcing picture." Cascades both orchestrators' state through the Chief Agent.

The pattern is the same in every case: one ask, cascade across multiple Sub Agents, single review queue.

---

**What This Means For You**

- **For the Studio Operations Lead.** Single multi-agent prompting is the capability that makes Phase 3 feel different. Ship it only after the policy envelope is signed, the Brain is production-grade, and the Traffic Manager has used it through a full quarter without a booking incident.
- **For the Resource Manager.** The natural-language prompt is your new interface for the Monday pass and the weekly forecast. The skill that compounds is writing the prompt clearly.
- **For the Traffic Manager.** The platform's plan preview is your safety rail. If the preview ever surprises you, the cascade is not ready - sharpen the prompt or sharpen the workflow.
- **For the Studio Producer.** Cross-orchestrator cascades into Concept to Production are where your dept meets the EP's. The single prompt that checks both pictures at once is what stops a shoot-day double-booking.
- **For the DAM Coordinator.** Cascades that touch asset tagging run under the policy band you maintain. Watch outputs weekly for tagging drift.
- **For the AI Champion.** When leadership asks for "an AI that runs the studio," the answer is "single multi-agent prompting against the orchestrator we have built, scoped to workflows the dept has stable." Anything else is theatre.

---

**Apply It**

Pick the one weekly Studio Operations workflow you currently rehearse on a Sunday night - usually the Monday resourcing pass. Write the prompt you would give it as a single sentence: "Run my \[workflow], scoped to \[this week / this pitch / this client], grounded in \[the current roster and conflict wall], gated at \[Traffic Manager approval on senior bookings], returned as \[exception queue plus confirmed bookings]." If you can write that sentence in one line and the platform's plan preview matches what you imagined, you have your first single multi-agent prompt.
