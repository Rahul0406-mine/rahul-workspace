**Overview**

This lesson is the worked-example companion to the building-it lesson. Seven workflows the Studio Operations Co-Pilot can run today, in Phase 1, with no dept memory and no orchestrator chain - just per-message context and live connector reads. Each workflow is named, scoped to a named role for the HITL gate, quantified for expected outcome, and closes with "Why Co-Pilot now, not Brain yet." The lesson ends with "Choosing Your First 3."

For the broader frame, see the Building Studio Operations Co-Pilot lesson earlier in this section, and the Pilot Example lesson in the by-department view.

---

**Workflow 1: Morning Status Synthesis**

- **Trigger.** Studio Manager opens the Co-Pilot at 8:30am every weekday.
- **Strategic question.** "What is in flight across the studio, what slipped overnight, what needs me today?"
- **What the Co-Pilot does.** Reads live project tickets in Asana, Monday, or Workamajig; the resourcing schedule in Float or Resource Guru; the producer Slack channel for overnight pings; the calendar for today's stand-ups and client reviews. Produces a traffic-light pull with blockers called out, milestones flagged, and the day's top three asks ranked.
- **HITL gate.** Studio Manager reviews before output is forwarded to the stand-up. No external send, no ticket update, no resourcing change.
- **Expected outcome.** Replaces a 30-minute manual sweep with a five-minute review. Across a 12-person team, compresses six to eight hours per week of coordination-layer time.
- **Why Co-Pilot now, not Brain yet.** Runs entirely from live connector reads. No cross-session memory needed; the Studio Manager carries that in their head. Phase 2's Brain will let the same Sub Agent compare today's status to a six-week pattern (early-warning signal on chronic slippers), but day-one does not need it.

---

**Workflow 2: Freelancer Brief Drafting**

- **Trigger.** Senior Producer needs to book a freelance creative for a project.
- **Strategic question.** "Brief the colourist on the \[Client] cutdown, three days of scope, references in the project folder."
- **What the Co-Pilot does.** Reads the project ticket, the brief, the references in Frame.io or the drive, and the agency's standard brief template. Drafts in the producer's voice: scope, deliverables, deadlines, references, single point of contact, pay terms.
- **HITL gate.** Senior Producer reviews and sends under their own name. The freelancer sees the producer's signature, exactly as today.
- **Expected outcome.** Brief drafting drops from 25 - 40 minutes per booking to a five-minute review. Across a busy week (10 - 15 freelance bookings), compresses several producer hours into client-facing time.
- **Why Co-Pilot now, not Brain yet.** Brief template, project ticket, references, and the producer's voice (from past sent emails) are all reachable from per-message context plus live reads. Phase 2's Brain will recall how this specific freelancer was briefed last time so the tone matches; for now the producer carries that.

---

**Workflow 3: Resourcing Conflict Surfacing**

- **Trigger.** Resource Manager runs the weekly sweep every Friday afternoon for the next four weeks.
- **Strategic question.** "Show me overbookings, holiday clashes, and freelancer-availability gaps in the next four weeks. Propose options."
- **What the Co-Pilot does.** Reads the resourcing schedule across four weeks. Identifies overbookings (named creative at 110%+), holiday clashes, freelancer-availability gaps. Proposes options: which projects flex, which roster freelancers have availability, which deadlines could be renegotiated.
- **HITL gate.** Resource Manager reviews. The Co-Pilot surfaces and proposes; the Resource Manager decides every move.
- **Expected outcome.** Conflicts spotted 5+ days out instead of less than 2. Fewer last-minute fire-drills, fewer designer burnouts. Estimated 2 - 3 hours per week recovered.
- **Why Co-Pilot now, not Brain yet.** Resourcing schedule is live in the connector; the Sub Agent runs simple logic and proposes from the roster. Phase 2's Brain will factor in historical patterns (which designers are over-allocated under stress, which freelancers are unavailable in school holidays).

---

**Workflow 4: Timesheet Chase Drafting**

- **Trigger.** Studio Coordinator runs the chase sweep every Monday morning, or the Sub Agent is scheduled daily.
- **Strategic question.** "Who has not logged hours from last week, and which projects are affected?"
- **What the Co-Pilot does.** Reads Harvest, Toggl, or Workamajig for unlogged hours. Cross-references the project ledger. Drafts chase emails in the producer's voice, with personalised reference to project and deadline implication.
- **HITL gate.** Studio Coordinator reviews each draft and sends under their own name. Coordinator decides which chases need a human follow-up versus a drafted nudge.
- **Expected outcome.** More hours logged in the same chase cycle. Coordinator drafting time drops from 45 - 60 minutes per week to a 10-minute review batch.
- **Why Co-Pilot now, not Brain yet.** Time tracker, project ledger, and the producer's voice are all live-readable. Phase 2's Brain will know which creatives chronically log late and adjust tone; week one runs without that.

---

**Workflow 5: Producer Stand-up Prep**

- **Trigger.** Executive Producer the morning of the weekly producer stand-up.
- **Strategic question.** "Give me a one-page studio brief for stand-up: status, resourcing picture, top asks, freelancer bookings going out."
- **What the Co-Pilot does.** Reads the project tool, resourcing schedule, inbox (past 48 hours), and calendar (week ahead). Produces a one-page brief: studio status by project, resourcing by week, top three asks, freelancer bookings to confirm.
- **HITL gate.** Executive Producer reviews before walking into stand-up. The stand-up is producer-led, not an AI read-out.
- **Expected outcome.** Replaces 20-minute prep with a 2-minute review. Stand-up runs measurably faster because every producer arrives with the same picture.
- **Why Co-Pilot now, not Brain yet.** Per-message context plus live reads is enough. Phase 2's Brain will flag week-over-week trends (an account amber three weeks running, a freelancer booked four times in five weeks); day one runs from live state.

---

**Workflow 6: Utilisation Snapshot for the Weekly Finance Check-in**

- **Trigger.** Head of Studio every Friday afternoon ahead of the weekly check-in with the CFO or Finance Director.
- **Strategic question.** "Give me studio-wide billable utilisation for the week, broken by discipline, variance against target called out."
- **What the Co-Pilot does.** Reads the time tracker, summarises billable utilisation at studio level and per-discipline (creative, design, motion, copy, producer). Calls variance against the agency's target (typically 70 - 80% billable). Surfaces individual outliers only at the Head of Studio's existing scope.
- **HITL gate.** Head of Studio reviews. No individual-level utilisation in a producer's Co-Pilot. Internal artefact only.
- **Expected outcome.** Replaces 30 - 45 minute spreadsheet pull with a 5-minute review. Recovered time goes to the trend conversation, not the data prep.
- **Why Co-Pilot now, not Brain yet.** Time tracker is live. Target lives in a known document. Phase 2's Brain will show quarterly trend and flag patterns (a discipline trending down four weeks running); day one runs from current week.

---

**Workflow 7: Pitch Resourcing Feasibility Check (Strategic)**

- **Trigger.** Head of New Business or Managing Director asks "can we resource this pitch in the next four weeks?"
- **Strategic question.** "We have been invited to pitch \[Prospect]. Three weeks of intensive creative work. Can we resource it without breaking existing commitments?"
- **What the Co-Pilot does.** Reads the resourcing schedule, factors in likely team shape (creative + design + producer + strategy), identifies the lift on current schedule, proposes options: which projects flex, which roster freelancers cover, realistic cost-to-execute.
- **HITL gate.** Head of Studio and Executive Producer review. The pitch-yes-or-no call is the Managing Director's. Pitch and new-business folders carry stricter access scoping (see the Permissions & Access Control lesson in the by-department view).
- **Expected outcome.** Pitch feasibility moves from "tomorrow" to "20 minutes." Across 8 - 15 pitches a year, serious Head of Studio time recovered and pitch-yes decisions de-risked.
- **Why Co-Pilot now, not Brain yet.** Live resourcing schedule plus freelance roster is enough. Phase 2's Brain will factor historical pitch-resourcing patterns (what we said we could do versus what we actually did); day one runs from current state.

---

**Choosing Your First 3**

You will not pilot all seven in week one. Pick three: one weekly visible win, one compounding-data workflow, one strategic-justifier.

- **The weekly visible win: Morning Status Synthesis.** This is what the Studio Manager and Executive Producer feel from day one. Morning stand-up faster, producer channel calmer. The whole dept sees the Co-Pilot working without anyone reading a launch memo. Converts cohort-1 pioneers into cohort-2 advocates.
- **The compounding-data workflow: Resourcing Conflict Surfacing.** Every week this Sub Agent runs, the dept builds a record of which conflicts get caught early versus which slip. By month three the Resource Manager has a measurable improvement in catch rate, which becomes the data point Phase 2's Brain inherits and graduates to a history-aware version.
- **The strategic-justifier: Pitch Resourcing Feasibility Check.** This lands with the Managing Director and Head of New Business. Pitch feasibility from "tomorrow" to "20 minutes" justifies the AI investment commercially - faster pitch decisions, better-resourced pitches, higher win rate. The MD's confidence is what gives Phase 2's Brain investment its political air cover.

Why not the other four in week one? Freelancer Brief lands in week two once producer-voice prompts are tuned. Timesheet Chase lands in week two when the time-tracker connector has settled. Stand-up Prep lands in week three as a natural extension of Morning Status Synthesis. Utilisation Snapshot lands in week three for the Head of Studio.

---

**What This Means For You**

- **For the Managing Director and Head of Studio.** Pick three (Status Synthesis, Resourcing Conflict Surfacing, Pitch Feasibility) and you have a defensible AI investment by end of month one.
- **For the Studio Director.** Make sure each workflow has a named human reviewer, a defined trigger, and a success metric before cohort-1 pioneers touch it. Success of week one is whether pioneers come to retro saying "I want to keep using these."
- **For the Executive Producer and Senior Producer.** Morning Status Synthesis and Freelancer Brief Drafting are your daily wins. Co-Pilot does the manual sweep and brief drafting; you do the producer judgement and freelancer-relationship management.
- **For the Resource Manager.** Resourcing Conflict Surfacing catches earlier what you would catch eventually. The resourcing call is unchanged.
- **For the Studio Coordinator.** Timesheet Chase Drafting compresses the chase-email tax. The producer-track ladder gets steeper.
- **For the Head of New Business.** Pitch Resourcing Feasibility Check is yours to collaborate on with the Head of Studio. Faster pitch decisions, higher win rate, cleaner audit trail.
- **For the CFO and Finance Director.** Utilisation Snapshot lands data in your weekly check-in faster. Trend conversations replace data-prep conversations.

---

**Apply It**

Pick the three workflows for week one with the Studio Director: Morning Status Synthesis, Resourcing Conflict Surfacing, and Pitch Resourcing Feasibility Check. For each, name the human reviewer role, the trigger, and the success metric. Draft the prompts for the cohort-1 pioneer to test on day one. Pin the workflow list in the studio channel so operators can self-nominate to add Sub Agents in week two and beyond. The deeper treatment of each workflow's data flow, permissions, and limitations lives in the by-department view (Pilot Example, Permissions & Access Control, Limitations, and Conclusion of Co-Pilot Setup) - reference them as the team's questions land.
