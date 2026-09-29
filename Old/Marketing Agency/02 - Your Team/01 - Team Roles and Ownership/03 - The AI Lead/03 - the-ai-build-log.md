**Overview**

Every Sub Agent, Brain, and MAS your company ships needs a paper trail. Not for bureaucracy, but for the very practical reasons that people leave, vendors change, agents drift, regulators ask, and the AI Lead two years from now will need to understand why something was built the way it was. The AI Build-Log is a structured record kept by the AI Lead that captures what was built, the SOP it implements, the stack it runs on, who owns it, and how to tell if it is still working. This lesson covers what goes in the log, where it lives, and the cadence for keeping it honest.

---

**What the Build-Log Actually Captures**

The log is one entry per shipped AI asset (Sub Agent, Brain, or MAS orchestration). Each entry holds a fixed set of fields so the asset can be audited, debugged, or replaced without archaeology.

- **Identity**: Asset name, type (Sub Agent / Brain / MAS), version, and the date it shipped to production
- **SOP linkage**: Which standardised procedure it implements, with a direct link to the SOP doc that the Department Lead signed off
- **Stack**: The vendor or model powering it, the orchestration layer, the integrations it touches, and the monthly cost at current usage
- **Autonomy level**: Where it sits on the L1 to L3 scale (suggests, drafts for review, acts independently) and who approved that level
- **Ownership**: The Department Lead accountable for the business outcome, the AI Champion who iterates on prompts and SOPs day-to-day, and the AI Lead who owns the technical surface
- **Failure modes**: Known edge cases, where the agent hands off to a human, and the last three incidents with root cause
- **Metric it moves**: The single business number the asset is meant to improve, the baseline before launch, and the current reading

---

**Why This Discipline Pays Off**

Skipping the log feels harmless in Phase 1 when there are six Sub Agents and everyone remembers why they exist. By Phase 2, with a Brain and twenty Sub Agents in production, institutional memory cracks. By Phase 3, with a Chief Agent orchestrating MAS workflows across departments, undocumented assets become genuinely dangerous.

Four concrete payoffs justify the time:

- **Turnover insurance**: When the AI Champion who built a Sub Agent moves teams or leaves, the next owner picks up the entry and is productive in a day, not a month
- **Vendor switching**: When a model provider deprecates a version or doubles its price, you can grep the log for everything affected and plan a migration in hours
- **Drift detection**: Monthly review of the metric column surfaces agents that have quietly stopped moving the number they were built to move
- **Audit and compliance evidence**: When a regulator, customer, or acquirer asks "what AI do you use, what does it do, who approved it", you hand them the log instead of scrambling for two weeks

---

**Where the Build-Log Lives**

The log does not need to be fancy. What it needs is to be the single source of truth, searchable, and updated by the people closest to each asset.

- **Notion or Confluence database**: Most common starting point. One database, one row per asset, properties matching the fields above. Filter views per department, per autonomy level, per phase
- **Dedicated AI governance platform**: Mature companies graduate to a tool that ties the log to live monitoring, cost dashboards, and policy enforcement. Worth the spend once you cross roughly fifty assets in production
- **A spreadsheet**: Fine for a thirty-person company in Phase 1 with eight Sub Agents. Outgrows you fast, but better than nothing

The AI Lead owns the schema and the audit. The AI Champion for each asset owns keeping their row current. The Department Lead reviews their department's slice in the monthly cadence.

---

**When to Update the Log**

Two triggers, both non-negotiable.

- **Immediately on ship**: A new asset cannot be marked production until its log entry exists with all required fields filled. The AI Lead enforces this gate. No entry, no ship
- **Monthly review**: The AI Lead schedules a thirty-minute review per department where the Department Lead and AI Champion walk their entries. Metric still moving? Autonomy level still appropriate? Cost still justified? Failure modes still accurate? Anything stale gets flagged and either fixed, retired, or escalated

The monthly cadence is what keeps the log honest. Without it, entries calcify and the document becomes a museum piece.

---

**What This Means For You**

- **CEO / Founder**: When a board member, customer, or acquirer asks what AI you run and what it costs, you should be able to answer in five minutes from one document. If you cannot, fund the discipline
- **CAIO**: The Build-Log is your single biggest governance artefact. It feeds your risk reporting, your vendor consolidation decisions, and your phase-sequencing calls. Make it non-optional for any asset shipped to production
- **AI Lead**: This is your document. You own the schema, the ship-gate, and the monthly review cadence. Resist the temptation to make it pretty before it is complete. Complete and ugly beats elegant and partial
- **Department Lead**: Your department's slice of the log is how you stay accountable for outcomes rather than for vibes. Walk it monthly with your AI Champion. Retire what is not moving the number
- **AI Champion**: You are the ground truth on what your assets actually do, where they break, and what the prompt last changed to. Keep your rows current. Future-you will be grateful when you onboard a peer

---

**Apply It**

This week, the AI Lead picks the tool (Notion, Confluence, spreadsheet) and stands up the schema with the seven field groups above. Backfill every production asset within ten working days, even if some fields are best-guess. Make "log entry complete" the final checkbox on the ship checklist. Schedule the first monthly review with each Department Lead and AI Champion for thirty days out. Once the cadence runs twice, the log stops being a project and starts being how the company remembers what it built.
