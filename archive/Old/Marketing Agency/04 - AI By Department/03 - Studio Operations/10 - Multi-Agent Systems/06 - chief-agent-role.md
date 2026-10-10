**Overview**

When the agency stands up the Chief Agent above the dept orchestrators, Studio Operations becomes one of the most-queried dept layers in the building. The reason is structural: nearly every cross-dept question the Managing Director or Group Account Director asks has a Studio Operations dependency underneath. Can we take this pitch? Studio Operations holds the capacity. Should we book this freelancer for the new brand? Studio Operations holds the conflict wall. Will this expansion break the schedule? Studio Operations runs the calendar. Where did this AI-assisted asset come from? Studio Operations owns the DAM provenance. This lesson explains the dept's role in the cross-dept coordination layer: what it contributes upward, what gates have to hold under cross-dept queries, and how the dept's Brain and orchestrator surface inside agency-level decisions.

---

**Why Studio Operations Sits Underneath Every Cross-Dept Question**

Other depts own the relationship, the craft, or the commercial logic. Studio Operations owns the substrate that makes any of it executable:

- **"Can we run this pitch alongside our current load?"** Asked by the MD, answered by reading New Business's pipeline against Studio Operations's capacity, freelancer roster, and burnout watch. The Chief Agent assembles; Studio Operations contributes the truth about whether the studio can absorb the pitch prep without breaking three other campaigns.
- **"Is this freelancer free of conflicts for the new account?"** Asked by the ECD or Account Director, answered against Studio Operations's NDA register and conflict wall. The Chief Agent inherits the dept's competitor wall and cannot widen it.
- **"What is our actual margin on this campaign?"** Answered by combining Concept to Production's budget tracking with Studio Operations's actual freelancer day-spend and studio-hour utilisation.
- **"Where did this AI-generated asset originate?"** Asked by Client Procurement, the holdco audit, or the E\&O insurer, answered through Studio Operations's DAM provenance trail.
- **"Who is at risk of burning out this quarter?"** Asked by the MD or Head of Talent, answered against Studio Operations's 90-day utilisation patterns.

The pattern is the same in every case: the Chief Agent stages the answer, the requesting dept asks the question, Studio Operations holds the data the answer depends on. The dept's Phase 3 quality is upstream of the Chief Agent's answer quality.

---

**What Studio Operations Exposes Upward**

The Studio Resource Planning orchestrator and the Studio Operations Brain expose five categories of read to the Chief Agent:

- **Capacity reads (live and forecast).** Bookable hours by role and seniority over the next 30, 60, and 90 days. Over-allocation and bench by week. Forecasted load if pending pitches and renewal proposals land.
- **Freelancer roster and NDA register.** The active roster, NDA status per freelancer, expiry dates, scope restrictions per engagement.
- **Conflict wall.** Competitor-account exclusivities, category-exclusivity clauses in retainer MSAs, walled brand pairs, freelancer-specific conflict flags.
- **DAM provenance.** For every asset in Bynder or Frame.io: which brief, which client, which freelancer touched it, which orchestrator routed it, which brand-voice corpus version grounded it, which human approved its use.
- **Utilisation and burnout signals.** Senior craft people running hot, repeat over-allocation patterns by client, freelancers ramping cold into complex campaigns.

Each read is identity-scoped at the platform layer. The Chief Agent cannot widen the requesting user's scope. A Group Account Director asking about the Toyota team's capacity does not get to see the Honda team's bookings.

---

**What Gates Have to Hold When the Chief Agent Calls**

Cross-dept queries are fast and broad, which means the gates have to be strict:

- **The conflict wall is non-negotiable.** No Chief Agent query can return a freelancer or capacity proposal that violates the wall. Even if the MD prompts "find me anyone available for the new Adidas brief by Tuesday," the Chief Agent cannot return Nike-walled freelancers. The platform enforces this; policy cannot override it.
- **NDA register freshness is a precondition.** Any Chief Agent query that depends on the conflict wall must verify the register is current within 24 hours. If it is not, the Chief Agent surfaces a freshness warning before returning results.
- **Burnout-watch overrides require human approval.** The Chief Agent cannot stage a hiring or staffing decision that bypasses a burnout-watch flag without explicit Studio Operations Lead approval. The platform refuses to suppress the flag.
- **DAM provenance gaps surface as evidence gaps.** When the Chief Agent assembles a compliance pack, any asset without complete provenance is flagged in the pack itself, not silently omitted.
- **Cross-account queries respect Chinese walls at retrieval, not at prompt.** A user scoped to the Pepsi account cannot widen a query to include the Coca-Cola Brain by phrasing the prompt cleverly.

These gates are why Studio Operations gets to ship Phase 3 in a holdco shop at all.

---

**A Worked Cross-Dept Cascade**

The MD types Monday morning: "Show me whether we can take the Acme pitch given the current load, and if we win, what the resourcing picture looks like."

The Chief Agent decomposes:

- **Reads New Business Brain.** Pitch scope (60-day prep window, projected 6-month engagement, likely TVC plus social plus PR scope).
- **Reads Studio Operations Brain via the orchestrator.** Current capacity over the prep window and engagement window, current freelancer roster, conflict wall against Acme's category (Acme is in athletic apparel - any Nike or Puma conflict?).
- **Reads Account Management Brain.** Current retainer health for any account that shares the Senior Designer or Senior Writer the pitch would need.
- **Reads Production Brain.** Forecasted shoot-week conflicts if the engagement lands.
- **Reads Talent Brain.** Senior craft availability and burnout signal for the senior team the pitch would draw on.
- **Reads Finance Brain.** Pitch-cost projection against current margin position.

Studio Operations contributes the substrate in three of the six reads. The Chief Agent stages the answer: pitch is takeable with two specific senior bookings flagged, three freelancers cleared on conflict, one freelancer walled with an alternative proposed, projected resourcing if won shows a Q3 burnout risk on the Senior Designer that needs mitigation. The MD reviews; the decision routes back to New Business for the pitch go-no-go and to Studio Operations for the burnout mitigation.

The Chief Agent did not write to Workamajig directly. It asked the orchestrator for the reads through the orchestrator's exposed API. The orchestrator's HITL gates still apply on any downstream action.

---

**Where the Studio Operations Lead Sits in the Chief Agent Layer**

Three responsibilities at the Chief Agent layer:

- **Owning the cross-dept policy that lives in Studio Operations.** The conflict wall, the NDA register governance, the DAM provenance standard, the burnout-watch thresholds. Verbal policy does not survive the cross-dept layer.
- **Co-publishing the coordination charter with the AI Lead.** The one-page document that names which dept orchestrators are in scope, which cross-dept policies the Chief Agent enforces, which decisions stay with humans.
- **Approving any widening of the platform-enforced gates.** The conflict wall, the NDA freshness check, the burnout-watch escalation, the DAM provenance requirement. None can be loosened without the Studio Operations Lead's signature.

The Studio Operations Lead's role grows in Phase 3 from a dept-running operator to a cross-dept policy owner.

---

**What This Means For You**

- **For the Studio Operations Lead.** The Chief Agent layer is where your dept's discipline becomes the agency's discipline. Defend the gates; if a Chief Agent prompt tries to widen scope past them, the platform should refuse and you should back the refusal.
- **For the Resource Manager.** Your capacity reads now feed the Chief Agent. The data quality you maintain inside Workamajig and Float is now the substrate for the MD's pitch decisions. The forecasting view is your craft.
- **For the Traffic Manager.** The conflict wall and NDA register you maintain are queried by the Chief Agent on every cross-dept staffing question. Treat the register as production-critical data.
- **For the Studio Producer.** Cross-dept queries that involve Concept to Production touch your operator role. When the Chief Agent stages a shoot-week conflict query, your dept's view comes through the EP's orchestrator with Studio Operations's Sub Agent reads underneath.
- **For the DAM Coordinator.** Provenance is now a compliance artefact, not a hygiene one. Run weekly spot-checks; flag any orchestrator that drops a provenance block on a write.
- **For the AI Champion.** Resist the pressure to ship the Chief Agent before Studio Operations's orchestrator is stable. Every cross-dept query that hits a stale conflict wall or an incomplete provenance trail erodes Chief Agent credibility, and credibility takes a quarter to rebuild.

---

**Apply It**

Before the Chief Agent build starts, the Studio Operations Lead writes a one-page contribution charter: which reads the dept exposes upward, which gates are platform-enforced and cannot be loosened, which decisions always need Studio Operations Lead approval, and what the cross-dept routing surfaces look like in Workamajig, Asana, and Slack. Co-sign with the AI Lead. If the page fits on one side, the dept is ready to plug into the Chief Agent. If it does not, tighten the dept's Phase 3 first.
