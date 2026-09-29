**Overview**

This is the by-phase view of the rollout. You have shipped the Phase 1 Co-Pilot for Account Management. The first 4 to 6 Sub Agents (status-report drafter, scope-creep checker, renewal-email assistant, QBR opener, change-order language helper) have been live inside Workamajig, Asana, and the AD's inbox for three or more months. Weekly adoption sits above 70% across ADs and GADs. Now the agency builds the dept-level memory underneath all of it: the Account Management Brain. This lesson explains what that build looks like at the point you start it, what the dept needs to commit to before kickoff, and what changes the day the Brain goes live. The deep walkthrough of architecture, data prep, RAG, and maintenance lives in the by-department view. Treat this as the synthesis and navigation map for the phase.

---

**Where Building The Brain Sits In The Rollout**

The sequence is Co-Pilot, Brain, then Multi-Agent System. The Brain is the middle move and the one that converts the dept from "AI in individual workflows" to "AI with shared institutional memory."

- **What Phase 1 already gave you.** Connector groundwork into Salesforce or HubSpot, Workamajig, Otter or Granola, Slack, Gmail or Outlook, Frame.io. Permission scaffolding so an AM cannot retrieve what they would not see in the underlying systems. A trained dept that has stopped flinching when AI suggests change-order language.
- **What the Brain adds.** A persistent dept-scoped corpus that any Sub Agent can read. Pattern recognition across the full account book, not the one account the AD is staring at. Answers the Co-Pilot structurally cannot reach because it is bounded by one chat session and one account at a time.
- **What Phase 3 (Multi-Agent System) will layer on top.** Sub Agents chained to run a renewal motion, a QBR prep flow, or a churn-recovery sequence end-to-end with the Brain as the shared substrate. Not buildable until the Brain exists.

Skipping straight from Co-Pilot to MAS is the most common failure pattern in this category and it produces orchestration that hallucinates client history because there was never a corpus underneath it.

---

**What The Brain Looks Like At The Moment You Build It**

The Account Management Brain is not a chat product the dept logs into. It is a layer underneath everything the dept already touches. Three things stacked:

- **The corpus.** A retrieval-augmented index of CRM records, SOWs and change orders from Workamajig, QBR decks, status reports, transcripts from Otter or Granola, escalation email threads, NPS and CSAT pulses, contract clauses, and per-client account profiles. The full account memory of the dept, queryable in natural language. See the Account Management Brain Data Inputs lesson in the by-department view for what goes in.
- **The Sub Agents already shipped in Phase 1.** Status-report drafter, scope-creep checker, QBR opener. They keep working as before, but the day the Brain goes live they get a second set of eyes: instead of only seeing the account in front of the AD, they can reference historical analogue accounts, past renewal patterns, and the agency's playbook.
- **The new Brain-reading Sub Agents.** A churn-signal scanner across the AD's full portfolio. A renewal-benchmark agent. An exec-sponsor briefing assembler. A scope-creep-across-the-book detector. These cannot exist without the Brain. They are the visible payoff for the data-foundation work. See the Example Account Management Brain Workflows lesson in the by-department view for the full set.

The user-facing surface is still the Co-Pilot chat, the existing Workamajig and Asana panels, and the Slack thread. The Brain is the layer the Co-Pilot is now talking to. The AD's experience: "my Co-Pilot just got smarter and started knowing things across all my accounts, not just the one I'm in."

---

**What The Dept Needs To Commit To Before The Build Starts**

Year 1 typically $55K to $115K all-in for a 20 to 50 person dept, calendar 3 to 6 months from kickoff to first production query. Four commitments are non-negotiable.

- **A named owner with capacity.** Mostly a data and content project, not a tech project. Somebody in account operations, the Head of Client Service, or an AI Champion role owns it for 3 to 6 months at material capacity (40 to 60% of their week in the heaviest stretch). The most common failure is appointing an owner running 12 other things and watching the project stall at 60%.
- **MSA audit on the top 20 clients.** Most agency master service agreements have a clause governing AI ingestion of work product and commercial data. Some forbid it. Some require explicit opt-in. Some are silent. Legal review happens before any client data enters the Brain. Skip this step and an account walks the day a client procurement lead discovers their transcripts were embedded into a vector store without consent.
- **Static data ownership.** Agency info, account-team profiles, playbook, KPIs, and per-client profiles each need a named owner spending 6 to 10 hours over six weeks. The Head of Account Management owns the playbook slice. Senior ADs and GADs own their top-account profiles. Account ops owns the team profiles and KPIs.
- **Honest expectations on timeline.** The Brain does not produce useful answers in week 2. The first six weeks are data prep. Week 7 onwards the Sub Agents start answering portfolio questions, rough at first. Real value starts week 10 to 12. Year-one ROI lands in retention lift and renewal-prep hours saved, not week-one demos.

If the dept cannot make these four commitments, defer the Brain. Strengthen the Co-Pilot and the Phase 1 data capture instead, and revisit in a quarter.

---

**What Changes The Day The Brain Goes Live**

The launch is a staged rollout over 2 to 4 weeks once the corpus is loaded and retrieval is tuned.

- **Co-Pilot answers stop sounding generic.** "Draft the opening for this renewal" now pulls from the four closest analogue renewals in the agency's history.
- **Portfolio-level questions become askable.** "Which of my 14 accounts show leading churn signals this quarter" answers in seconds, ranked by signal severity with specific evidence.
- **QBR prep collapses from days to hours.** The QBR-prep Sub Agent pulls the last QBR, this quarter's Workamajig delivery against SOW, finance pacing, and status-call transcripts. The AD spends their time on narrative refinement.
- **Scope creep becomes systematically catchable.** A scope-creep agent runs weekly across the book. The change-order conversation moves from "the AM remembers in week 5" to "the agent flagged it in week 2."
- **Renewal prep stops being tribal.** The Brain has read every renewal in the last 24 months and surfaces the closest analogues in minutes.

What does not change: the AD still owns the client relationship, the human signs every output that touches a client deck, judgement on when to make a call stays human. The ASA, FTC, GDPR, and competing-brand conflict guardrails carry over from Phase 1 unchanged. The Brain is a memory and synthesis layer, not an autonomous actor.

---

**Where The Detail Lives**

This lesson is the navigation map. The by-department view is where the build gets executed. Overview & Costs covers the cost model. Data Aggregation & Preparation is the playbook for the prep window. Static Data and Dynamic Data are the two halves of the corpus. RAG Architecture is the technical spine. Brain Refresh & Maintenance keeps the Brain useful at month 12 and 24. Example Account Management Brain Workflows is the full workflow catalogue.

---

**What This Means For You**

- **For the Managing Director and Head of Client Service.** The Brain is the retention asset that compounds. The cost is a real Year 1 number; ROI is measurable in retention lift, not productivity tickets. Make the commit-or-defer call based on the four commitments above, not on enthusiasm. If you are not ready, the right answer is to deepen Phase 1 for another quarter.
- **For the Head of Account Management and Account Operations.** You are the named owner if no one else is. Block 40 to 60% of your week for 3 to 6 months. The single highest-impact decision you make is the first three data sources (CRM plus Workamajig plus top-15-account transcripts) and the MSA-audit scope.
- **For Account Directors and Group Account Directors.** Your tribal knowledge needs to land in the static-data corpus, especially the per-client account profiles for your top accounts. Block 6 to 10 hours over the build window. The Brain becomes a force multiplier only if you put your pattern recognition into it.
- **For Account Managers, Account Executives, and Account Coordinators.** Not much changes during the build. The day the Brain goes live, your Co-Pilot starts knowing things across the whole book it could not see before. Your access is still scoped to what you would see in CRM and Workamajig.
- **For the Senior Producer, Head of Studio, and Studio Manager.** When the Brain knows scope envelope, retainer consumption, and project margin patterns, the re-scope or freelancer-extension conversation gets faster and less political. Expect to be pulled into the static-data interviews on how the agency staffs and resources accounts.
- **For the CFO and Finance Director.** Margin, write-off, and account-profitability data is the most sensitive slice. Decide whether it enters the Brain in Year 1 at all, and if so, scope retrieval to leadership only.

---

**Apply It**

Run the four-commitments check this week with the Managing Director, Head of Client Service, and Head of Account Management in the room: named owner with capacity, MSA audit scope, static data owners, honest timeline. If all four land, schedule the kickoff and route to the Data Aggregation & Preparation lesson in the by-department view to start. If any of the four wobble, defer the Brain a quarter and use the time to deepen Phase 1 transcript capture, CRM hygiene, and SOW filing discipline.
