**Overview**

The previous lesson named the four to six Sub Agents that scaffold the Production & Studio Co-Pilot. This lesson walks through seven representative workflows the dept will run in Phase 1. Each is small enough to run from per-message context and live connectors, which is why it lands in Phase 1 (Co-Pilot) and not Phase 2 (Brain). Each names the trigger, the Co-Pilot's role, the HITL gate, the expected outcome with a number, and the "why Co-Pilot now, not Brain yet" rationale. Closes with Choosing Your First 3.

Deeper structural treatment of these workflows sits in the by-department view; see the Pilot Example lesson for wiring detail and the Rollout Across the Team lesson for cohort cadence.

---

**Workflow 1: Freelancer Booking Confirmation Drafting**

- **Trigger.** The Senior Producer or Executive Producer says in chat: "draft a booking confirmation for \[DOP name] for \[Job], shoot dates 28 - 30 May, day rate as agreed, kit fee included, weather contingency clause as standard, standard agency NDA, payment terms net 30."
- **What the Co-Pilot does.** The Booking Comms Sub Agent pulls the job brief, the freelancer's payment terms from the resource scheduler, and the standard booking-confirmation template. It drafts in the house voice with the rate the Producer provided (never one it invented), the contingency clause, and the standard NDA reference.
- **HITL gate.** Senior Producer or Executive Producer reviews and sends. The Co-Pilot does not have send authority on supplier-facing comms in Phase 1.
- **Expected outcome.** Drafting time drops from 8-12 minutes per booking to 30-60 seconds for the draft plus 1-2 minutes for review. For a Producer who books 4-6 freelancers a week, that is 30-50 minutes saved weekly and a real drop in the lag between "we agreed verbally" and "freelancer has it in writing."
- **Why Co-Pilot now, not Brain yet.** This needs per-message context plus a live connector to the resource scheduler. It does not need a corpus of past bookings or cross-session memory; the template pins to the Sub Agent's system prompt. Phase 2 will improve this by learning each Producer's tonal preferences, but the workflow is already valuable without that.

---

**Workflow 2: Job-Bag Status Note Drafting from a Production Meeting**

- **Trigger.** End of a 30-minute production sync. The Producer asks: "summarise the meeting we just had on \[Job] into a status note. Cover what is done, what is in progress, what is blocked, who owns the next step, and what the current cut version is."
- **What the Co-Pilot does.** The Status Note Sub Agent reads the meeting transcript (Granola or Otter), the relevant Slack thread, and the current job-bag entry. It returns a structured note in the standard format.
- **HITL gate.** Producer reviews. Week one, paste into the job bag manually. From week two, write access to Workamajig or Asana is on and the Co-Pilot logs the note with sign-off.
- **Expected outcome.** Status notes get logged after every production meeting, not just the formal ones. Studio Manager's morning visibility moves from "the four jobs I asked about" to "every active job, current as of yesterday." For a dept running 20-30 concurrent jobs, this is the metric the Head of Production has been chasing for years.
- **Why Co-Pilot now, not Brain yet.** Transcript and job-bag entry are the inputs; the template is pinned. The job bag is already the source of truth, so no cross-session memory needed. Phase 2 will surface patterns ("three of your last four jobs blocked on the same post house"), but baseline value is today.

---

**Workflow 3: Call Sheet Drafting**

- **Trigger.** The day before a shoot. The Senior Producer says: "draft the call sheet for \[Job], 28 May, \[Location], based on the production schedule, the talent and crew lists, and the location release."
- **What the Co-Pilot does.** The Call Sheet Drafter pulls the schedule, talent and crew confirmations, location address and parking details, the weather window, and the safety disclosure block. It produces a draft in the standard layout.
- **HITL gate.** Senior Producer cross-checks against the actual location release, signed talent contracts, and crew availability confirmations. Then sends to the unit via Slack plus a PDF attachment.
- **Expected outcome.** Call sheet drafting drops from a Coordinator's full afternoon (3-5 hours, often with multiple re-issues) to 30-45 minutes including the cross-check. On a shoot-heavy week with three call sheets out the door, this earns the Co-Pilot its month-one ROI on its own.
- **Why Co-Pilot now, not Brain yet.** All inputs sit in live connectors. The template is pinned. Cross-check must stay human in Phase 1 because a wrong call sheet causes a wrong-location shoot. Phase 2 will pre-empt the Producer ("you usually add a Plan B location for \[DOP]") but the baseline draft works today.

---

**Workflow 4: Supplier Quote Consolidation**

- **Trigger.** EP is choosing between three post houses for a TVC edit. Three quote emails with PDFs have come in over the past week. The EP says: "consolidate the three quotes from \[Post House A/B/C] into a comparison table. Cover day rates, included scope, grade and online fees, contingency, and delivery format."
- **What the Co-Pilot does.** The Quote Consolidator reads the three emails and attached PDFs from inbox and drive. It builds a side-by-side comparison in chat.
- **HITL gate.** Executive Producer makes the call. Head of Production signs off on the chosen quote per the standard approval flow before any spend commitment.
- **Expected outcome.** Consolidation drops from 45-60 minutes of manual PDF-reading and spreadsheet-building to 5-10 minutes of Co-Pilot drafting plus EP review. For an EP making 8-12 supplier choices a month, that is 5-8 hours back.
- **Why Co-Pilot now, not Brain yet.** Three quotes are the inputs. Comparison format is pinned. Phase 2 will flag "this quote is 18% above the post house's average over 12 jobs" but consolidation itself is the win today.

---

**Workflow 5: Inbox Triage and Routine Reply Drafting**

- **Trigger.** First thing in the morning. The Producer opens the Co-Pilot and asks: "summarise overnight inbox. Flag anything that needs a reply today. Draft replies for the routine ones."
- **What the Co-Pilot does.** The Inbox Triage Sub Agent reads the overnight inbox, groups threads by job, surfaces the three or four threads that need a reply today, classifies the rest, and drafts routine replies (booking acknowledgements, freelancer availability check-ins, standard status responses).
- **HITL gate.** Producer reads, edits, sends. Anything client-facing or supplier-rate-bearing gets a closer review.
- **Expected outcome.** Morning triage drops from 60-90 minutes to 20-30 minutes. The Producer arrives at the 10am production stand-up with a cleared inbox. Over a week that is 4-5 hours back per Producer; over a quarter, roughly one billable week recovered.
- **Why Co-Pilot now, not Brain yet.** Inbox is the input; no cross-session memory needed. Phase 2 will learn each Producer's tonal preferences and prioritised senders, but baseline triage is valuable today and is the daily-visible-win Sub Agent that drives adoption.

---

**Workflow 6: Post-Production Review Thread Synthesis**

- **Trigger.** Senior Post Producer is walking into a post review. They say: "summarise the \[Job] post thread since last review. Cover what changed, what was approved, what is blocked, what version is current in Frame.io, and the open notes."
- **What the Co-Pilot does.** The Asset Reconciliation Sub Agent reads Frame.io review comments, the Slack thread, email exchanges with the client team, and the current job-bag entry. It returns a structured pre-read.
- **HITL gate.** Senior Post Producer reads on the way to the meeting. Any version-current claim is sanity-checked in Frame.io before the meeting starts.
- **Expected outcome.** Post review prep drops from 20-30 minutes flipping between Frame.io, Slack, and inbox to a 5-minute pre-read. Reviews start sharper; cut-to-final lag closes by half a day on most jobs.
- **Why Co-Pilot now, not Brain yet.** All inputs sit in live connectors. The synthesis is per-meeting and ephemeral. Phase 2 will remember the client's notes pattern ("this client always asks about colour pass timing in v4"), but baseline pre-read is high-value today.

---

**Workflow 7: Talent and Crew Availability Shortlisting**

- **Trigger.** The EP is looking for a gaffer for a shoot in 3 weeks. They ask: "who have we used as a gaffer in Sydney in the past 18 months. Pull job history, debrief notes if logged, and current availability from the resource scheduler."
- **What the Co-Pilot does.** A Roster Shortlister configuration reads the resource scheduler and past job bags. It returns a shortlist with past job count, last-job debrief sentiment if logged, and availability flag.
- **HITL gate.** Executive Producer verifies availability directly with the freelancer before any booking commitment. The Limitations lesson in the by-department view flags fabricated freelancer availability as a known hallucination risk.
- **Expected outcome.** Shortlisting drops from 20-40 minutes of digging through past jobs to 2-5 minutes of Co-Pilot drafting plus 5-10 minutes of EP verification. Broader than memory alone, surfacing freelancers the EP had forgotten from 14 months ago.
- **Why Co-Pilot now, not Brain yet.** Job bags and resource scheduler are inputs, in live connectors. Phase 2 will surface preferences proactively, but baseline shortlist is valuable today.

---

**Choosing Your First 3**

You do not pilot all six (or seven) workflows in week one. The Pilot Example lesson in the by-department view is explicit on this: pilot small, measure clean, decide on signal. Here is the recommended first three and the reasoning behind each:

- **Pilot pick 1: Inbox Triage and Routine Reply Drafting (Workflow 5).** The daily visible win. Every Producer feels the time saved on day one, the metric is easy to measure cleanly, and the adoption signal travels fast through the dept channel because every Producer has the same morning pain. Without a daily visible win in the pilot, the cohort kickoffs feel theoretical.
- **Pilot pick 2: Job-Bag Status Note Drafting (Workflow 2).** The compounding-data workflow. Every note logged becomes a row in the job-bag history the Phase 2 Brain will read from in three months. Logging more notes now, more consistently, in a clean format, is the highest-impact action the dept can take to make Phase 2 land smoothly. It also gives the Studio Manager the slate visibility they have been asking for.
- **Pilot pick 3: Freelancer Booking Confirmation Drafting (Workflow 1).** The strategic justifier. The veteran Executive Producer with the supplier black book (per the Rollout Across the Team lesson's skeptic protocol) needs to see the Co-Pilot drafts a confirmation that passes their own taste bar after a 30-second edit. If it does, relationship-erosion concern softens. If it does not, the prompt or voice corpus needs work and you have caught that in pilot week one rather than after a public rollout.

The other workflows (Call Sheet Drafting, Supplier Quote Consolidation, Post-Production Review Thread Synthesis, Talent and Crew Availability Shortlisting) come online in cohort 2 or cohort 3 as the team's Co-Pilot fluency builds and the Sub Agent prompts get tuned against real work.

---

**What This Means For You**

- **For the Managing Director and Head of Production:** the first three workflows give you a measurable lift in week one (4-5 hours per Producer per week back, cleaner job-bag history, faster booking turn-around) without exposing the dept to a wrong call sheet or wrong-supplier moment.
- **For the Executive Producer and Senior Producer:** workflows 1 and 5 change your day-one experience the most. Inbox triage from 60-90 minutes to 20-30. Booking confirmation drafting from a frequent context-switch to a 60-second prompt. Freelancer judgement and supplier conversation stay yours.
- **For the Studio Manager and Head of Studio:** workflow 2 gives you slate-wide visibility for the morning standup. Status notes logged after every production meeting means you walk into Monday with current state on every active job.
- **For the Senior Post Producer:** workflow 6 is your highest-impact one. Five-minute pre-reads instead of 25-minute hunts across Frame.io, Slack, and inbox.
- **For the Production Coordinator:** workflows 1, 2, and 3 are where you become the first reviewer of Co-Pilot drafts. This is the editing-reps phase that builds your production judgement. The Rollout Across the Team lesson in the by-department view names this conversation explicitly.
- **For Operations, IT, and Studio Operations:** workflows 1 and 4 need inbox and drive connectors. Workflow 2 needs the production-management system connector. Workflow 3 needs calendar plus production-management. Workflow 6 needs Frame.io if available; drive plus Slack works as fallback.
- **For the Veteran Executive Producer:** if the Booking Comms Sub Agent's draft passes your taste bar after a 30-second edit, the supplier relationship layer is intact. If it does not, say so on day one and the prompt gets fixed before the rest of the dept sees the workflow.

---

**Apply It**

Before pilot week one, write the trigger phrases for each of the first three Sub Agents and pin them to the Co-Pilot's launcher. Confirm the connector list with IT. Brief the pilot Producer on the three workflows and have them walk through each once in front of the Head of Production before go-live. Re-read the Permissions & Access Control lesson in the by-department view to confirm the Co-Pilot Access Map signoff is current. Pilot week one starts the morning after.
