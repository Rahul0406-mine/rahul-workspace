**Overview**

This lesson is the "what does the Brain actually do" answer for your dept. It walks through seven concrete workflows a Studio Operations Brain enables - each one with the question the user asks, the data sources the Brain retrieves from, and the output. Some of these workflows are impossible without a Brain (no Co-Pilot can answer "which freelance editors deliver clean first cuts on healthcare and are available this fortnight" because it requires cross-corpus pattern recognition with current-state filtering); others are simply 10x faster than the manual version. Use this lesson to communicate the Brain's value to the dept, and to scope the queries the build needs to handle on day one.

---

**Workflow 1: Capacity Forecast With Slippage Priced In**

- **Question pattern.** "What's the real booked-versus-available picture for the next 8 weeks by discipline? Apply historical slippage for projects at this stage with these producers and clients, factor freelancer availability we already have, surface where we're going to be capacity-constrained before the booking sheet shows it."
- **Data sources retrieved.** Traffic system bookings, project management status, time-tracking actuals against scoped hours, historical slippage rates by client / producer / brief shape, freelancer roster with current availability flags, post-pipeline status (rework hours), producer debriefs from comparable past projects.
- **Output.** A discipline-by-discipline capacity view for the next 8 weeks with slippage-adjusted utilisation, ranked risk list with specific signals ("editor capacity in weeks 3 - 5 is 92% booked - this client's projects at this stage historically slip 1.6x and we have one freelance editor on hold who has not confirmed"). Traffic manager uses this for the weekly capacity review.
- **Why this works on a Brain and not a Co-Pilot.** No single system holds slippage history, current bookings, freelancer availability, and producer-pattern data together. Cross-corpus pattern recognition is the only way to answer it.

---

**Workflow 2: Freelancer Selection For A New Booking**

- **Question pattern.** "I need a freelance editor for a 90-second cinematic in the healthcare space, starting in 2 weeks for a 3-week edit, mid-range rate band, no Pepsi or AstraZeneca conflicts. Rank our roster by fit and availability."
- **Data sources retrieved.** Freelancer roster (discipline, category strengths, rate band, conflicts, contract type), past project history (which freelancers have delivered comparable jobs), producer debrief scorecards (on-time, rework, ease-of-working, client feedback), current availability flags from the roster updates.
- **Output.** A ranked shortlist of 4 - 6 freelancers with fit reasoning ("Maya: 3 cinematic healthcare edits in 18 months, 2 on-time delivery, scorecard average 4.6/5, available from week 2, day rate within band, no conflicts"). Producer uses this to make the booking call.
- **Why this is high-value.** Captures the per-freelancer tribal knowledge that otherwise lives in the head of whichever producer worked with them last. When that producer leaves, the Brain holds the scorecard. Saves 30 - 90 minutes per booking decision and dramatically reduces "we wasted a week on the wrong freelancer" incidents.

---

**Workflow 3: Vendor Selection For An External Post Job**

- **Question pattern.** "We need to scope external colour and online for a TVC delivering in 5 weeks. Rank our vendor roster by on-time delivery, rework history, pricing relative to our internal cost model, technical-spec capability for this delivery (Clearcast + broadcaster + 4K HDR), and current availability."
- **Data sources retrieved.** Vendor master service agreement records, vendor scorecard from quarterly reviews and per-job debriefs, vendor invoice history with cost-versus-quote pattern, technical-spec capability tags, past on-time and rework data, current availability flags, internet research on competitive vendor pricing.
- **Output.** A ranked vendor shortlist with reasoning ("Vendor A: 11 jobs in 18 months, 10 on-time, average 4% over-quote on final invoice, can hit HDR delivery, currently available for week 3 - 5"). Studio producer or Head of Studio uses this for the vendor pitch.
- **Compounding value.** Every vendor engagement that gets debriefed into the Brain makes the next selection sharper. Vendors that drift on price or quality become impossible to hide from the next ranking.

---

**Workflow 4: Quoted-Versus-Actual Cost-To-Deliver Reporting**

- **Question pattern.** "For all delivered jobs in the last 6 months by \[client], pull quoted versus actual cost-to-deliver. Break down by brief shape, by producer, by pipeline configuration. Surface where margin is consistently leaking and the specific signals that predict it before the next job."
- **Data sources retrieved.** Project management scope records, time-tracking actuals, freelancer fees, vendor invoices, equipment and software allocation, quoted hours and rates from the original scope, finance job-cost rollups, comparable historical jobs for pattern context.
- **Output.** A structured cost-to-deliver report with quoted-versus-actual by job, aggregated by brief shape and producer, with the top 5 margin-leakage drivers identified ("post-pipeline rework hours running 2.3x on this client's TVC briefs - rework triggered by the CMO's mid-process feedback pattern"). The Head of Studio and finance use this in the monthly margin review.
- **Why this is Brain-only.** Finance dashboards show the numbers; only the Brain ties them back to producer notes, traffic patterns, and debrief context that explains the why. The why is what changes future quoting.

---

**Workflow 5: Post-Pipeline Risk Surfacing**

- **Question pattern.** "Which active post pipelines are at risk this week? Use version-upload cadence against the project's stage, review-cycle duration versus this client's pattern, vendor-side delays from invoice or check-in signals, technical-spec failures flagged."
- **Data sources retrieved.** Post-pipeline tool activity (Frame.io, Wipster, Vimeo Pro), project management status, traffic system deadline data, vendor check-in records, technical-spec failure logs, comparable historical pipelines for this client.
- **Output.** A ranked at-risk list with the specific signal for each ("Project AUR-2024-014: version 6 uploaded 3 days later than this client's pattern at this stage; vendor has not confirmed grade slot; broadcast spec QC failed on first ingest"). The Head of Studio uses this for the weekly post pipeline review.
- **Pattern.** Surfaces risk in time to act, not after the slip has become a delivery problem. The single highest-impact operational workflow for studios that run a lot of post.

---

**Workflow 6: Producer Debrief Synthesis And Playbook Update**

- **Question pattern.** "Pull all producer debriefs from delivered jobs in the last 12 months. Synthesise the recurring lessons by brief shape, by client, by pipeline configuration. Surface anything that should update our studio playbook or our per-client cost model."
- **Data sources retrieved.** Producer debrief docs, post-mortem transcripts, traffic-meeting summaries discussing delivered jobs, vendor scorecard reviews, time-tracking and job-cost data for context, current studio playbook (static data).
- **Output.** A structured synthesis - recurring lessons grouped, frequency-weighted, with the specific debrief references behind each pattern. Highest-value lessons get flagged for playbook update or per-client cost model adjustment. The Head of Studio reviews quarterly and the playbook gets updated.
- **Value over time.** Every delivered job that goes through this workflow makes the next project of the same type sharper. Compounding institutional knowledge that does not walk out the door when senior producers leave.

---

**Workflow 7: Freelancer And Vendor Quarterly Scorecard**

- **Question pattern.** "Generate the quarterly scorecard for our active freelancer roster and vendor stable. For each, summarise jobs delivered this quarter, on-time rate, rework hours triggered, scorecard notes from producers, cost performance versus quote. Surface anyone who is drifting and anyone who is outperforming."
- **Data sources retrieved.** Freelancer and vendor records, project history this quarter, producer debrief scorecards, post-pipeline rework records, finance job-cost data, traffic-meeting notes mentioning the freelancer or vendor.
- **Output.** A scorecard per freelancer and per vendor with quantified metrics, qualitative notes, and a drift / outperform flag. Sub Agent extension worth considering for Phase 2+: an autonomous scorecard-builder that runs quarterly without a producer manually triggering it (human signs the final). The Head of Studio uses this for the quarterly roster review and to decide who gets the bigger jobs next quarter and who comes off the active list.
- **Why this is Brain-only.** Requires reading across the full job archive, producer debriefs, post pipelines, and finance data simultaneously. No producer has the time to do this manually, and the alternative - "ask around" - produces noisy and politically-coloured answers. The Brain produces a defensible operational scorecard.

---

**Choosing The Right Seven For Your Build**

These seven workflows are illustrative, not prescriptive. The Brain build should be scoped around the 5 - 10 highest-value workflows for your studio specifically. To pick:

- Run a structured interview with the Head of Studio, the traffic manager, and the senior producers: "what are the five operational questions you wish you could answer in minutes instead of hours?"
- Cross-reference against the data sources you actually have. Some workflows require producer debriefs the studio does not capture yet - decide whether to invest in that capture or defer the workflow.
- Pick a mix: 2 - 3 "easy wins" the Brain delivers in week 1 (workflows 2, 3, 5 above), 2 - 3 "compound value" workflows that get more useful over months (workflows 6, 7), and 1 - 2 "strategic" workflows that justify the project to agency leadership (workflows 1, 4).

The build team trains the Brain on these specific workflows first - the retrieval, the prompt scaffolding, the answer format. New workflows are added in the second wave once the first set is stable.

---

**What This Means For You**

- **For the Head of Studio / Studio Director**: workflows 1 (capacity forecast), 4 (cost-to-deliver reporting), and 7 (freelancer and vendor scorecard) are the ones that pay back at the leadership level. Workflow 6 (debrief synthesis) is the one that builds the compounding institutional moat that survives senior departures. Greenlight the build with these in mind.
- **For the Traffic Manager / Resource Manager**: workflows 1, 2, and 5 are the ones you and your team will use daily. Your feedback on output quality is what shapes how the Brain scales to the rest of the dept.
- **For Senior Producers and Studio Producers**: workflows 2, 3, and 6 are where the Brain compounds your judgement. Your debrief discipline is what makes workflow 6 possible - if you do not write the debrief, the Brain has nothing to synthesise.
- **For Finance and the Head of Studio**: workflow 4 is the one that changes commercial decisions. It only works if the job-code reconciliation from lesson 2 is clean and stays clean.
- **For the Studio Team**: the Brain is not autonomous. Every output goes through your review before it touches a client conversation or a booking commitment. The judgement on people, vendors, and scheduling calls stays human; the retrieval and synthesis layer is what speeds up. As Phase 2+ Sub Agents come online for narrower autonomous slices (automated capacity forecasting, scorecard drafting, post-pipeline risk surfacing), the same review principle holds: the human still signs.

---

**Apply It**

Run the structured interview with the Head of Studio, traffic manager, and senior producers this week: which 5 - 10 operational questions would the Brain answering save the most time on. Compare against the seven examples above. The output is the workflow shortlist that scopes the Brain's initial build.
