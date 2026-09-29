**Overview**

A People & Talent AI Brain is a department-level knowledge layer your agency queries instead of digging through ATS records, performance docs, freelancer rosters, exit interviews, and HRIS exports by hand. Where the Phase 1 Co-Pilot sits inside individual workflows (one job spec, one interview prep, one performance review), the Brain sits above the dept and answers cross-cutting questions: which creative profiles have stayed past 24 months, which freelancers we re-book and why, which managers run teams with the lowest burnout signal, what patterns hold across the offers that closed versus the ones that ghosted. This lesson explains what a People & Talent Brain is, what it costs, and what the current landscape of tools looks like.

---

**Co-Pilot vs People & Talent Brain**

The clearest way to understand the Brain is to contrast it with the Phase 1 Co-Pilot:

- **Co-Pilot (Phase 1).** Chat-driven assistant inside the talent lead's daily tools. Drafts a job description, scores a CV against a spec, summarises an interview note, drafts a performance review snippet. One human at a time, one workflow at a time. Optimised for productivity, not memory.
- **People & Talent Brain (Phase 2).** Department-level intelligence layer with persistent memory across job specs, candidate pipelines, interview transcripts, performance reviews, engagement surveys, exit interviews, freelancer roster, and HRIS records. Answers strategic and pattern-spotting questions the Co-Pilot cannot, because the Brain has read everything the dept has produced and the Co-Pilot has not.

You build the Co-Pilot first because the trust and connector groundwork is reusable. You build the Brain second because it needs that data infrastructure to exist and the team's calibration on AI to be in place.

---

**The Landscape Right Now**

There is no single dominant "company AI Brain" product yet - the category is forming. The closest pattern in use today is **Obsidian** plus the AI plugin ecosystem (Smart Connections, the Obsidian Copilot plugin, Khoj, and similar). Obsidian is a markdown-based knowledge tool that pairs cleanly with LLMs: notes are plain text, links are explicit, and AI plugins can read the entire vault and answer questions across it. A growing number of HR directors, talent partners, and senior recruiters run a personal Obsidian vault as their private AI Brain - candidate notes, manager debriefs, retention observations, comp benchmarks, all queryable in natural language.

That works well for a **personal AI Brain** - one human's knowledge, one person's privacy model. It is less well suited to a **company AI Brain**, especially for People & Talent where the sensitivity bar is the highest in the agency:

- Obsidian is file-based and per-user; multi-user collaboration is bolted on (Obsidian Sync, self-hosted git), not native.
- No real role-based access control - one HR partner's vault cannot enforce "only this manager can see their team's performance notes" or "comp data is HRBP and above only."
- No enterprise audit logs or governance, which means it does not meet the bar required for employee records under GDPR, EEOC discrimination defence, or any state-level pay transparency or AI-in-hiring law.
- Sync model assumes one user owns the vault, which collides with how People & Talent actually works (HRBPs, talent acquisition, L\&D, comp, all touching the same employee records under different access rules).

Conducting AI is building a more enterprise-grade Brain - department-scoped, role-aware, audit-logged, ready for the legal scrutiny that employee data carries. That product is in active development and not yet released. While the enterprise Brain matures, the architecture in this section (vector database plus retrieval-augmented generation, covered in lesson 5) is the pattern most agencies building their own implementation today are using - and it is also the foundation underneath both Obsidian's AI plugins and the future Conducting AI Brain.

---

**What a People & Talent Brain Compresses**

These are the cross-cutting questions a People & Talent Brain answers that the Co-Pilot cannot:

- "Pull every senior creative hire we've made in 36 months and surface the patterns across the ones still here versus the ones who left in under 18 months - source channel, interview panel, manager, comp band, onboarding signal."
- "Which freelancers have we re-booked four or more times in the last 24 months, what do they cost loaded, and which CDs request them by name?"
- "Show every exit interview from the last 12 months and surface the three or four themes that keep recurring across departments and tenure bands."
- "What does the offer-acceptance rate look like by source channel, role family, and gender / ethnicity self-ID over 24 months - and where is the funnel leaking?"
- "Which managers in the agency run teams with the lowest engagement-survey scores plus the highest regrettable attrition over the last two years?"
- "Pull every performance review for the design team over 18 months and surface the language patterns that correlate with promotion versus stagnation."

Each of these requires the Brain to have read across the dept's full historical corpus and to draw connections - a query no Phase 1 Co-Pilot can answer because the Co-Pilot only sees what the individual talent lead is looking at right now.

---

**What It Costs**

A People & Talent Brain rollout is more expensive than the Co-Pilot, because the data foundation has to be built. Realistic numbers for a 100 - 250 person agency with a 4 - 10 person People & Talent function (typical mid-sized independent or holding-co subsidiary):

- **Data preparation effort.** The largest single cost, typically 60 - 75% of the project. Data lives across the ATS (Greenhouse, Lever, Ashby, Workable), HRIS (BambooHR, HiBob, Rippling, Workday, Personio), performance tools (Lattice, 15Five, Culture Amp, Leapsome), engagement surveys (Officevibe, Peakon, Culture Amp), L\&D (LinkedIn Learning, Workramp, Sana), freelancer rosters in spreadsheets and ops tools, exit interview docs, comp benchmarking exports (Pave, Figures, Ravio, Mercer), HR shared drives and Slack DMs. Getting it clean and AI-ingestible takes 4 - 8 weeks of an HR-ops or People-ops lead's time plus one technical implementer (fractional AI engineer or vendor). Plan $20K - $50K depending on data state.
- **Vector database infrastructure.** $150 - $500 per month for a managed vector database depending on volume. People data is mostly text and structured records, so corpora are lighter than Creative & Content but the access-control overhead is higher.
- **LLM API costs.** $200 - $800 per month for a People & Talent dept of this size, depending on usage and whether the Brain is open to all employees (for FAQ-style queries) or scoped to HR / managers only.
- **Build / integration.** Implementing the RAG pipeline and connecting it to the dept's data sources. $25K - $60K for the initial build, less if your IT team handles it in-house or if you adopt a packaged offering when Conducting AI's Brain or similar releases.
- **Ongoing maintenance.** Lesson 6 covers this - typically 10 - 16 hours per month of an HR-ops lead's time plus the infrastructure costs above.

For most mid-sized agency People & Talent functions, all-in Year 1 cost lands in the $55K - $120K range. Year 2 onwards drops to roughly the ongoing-maintenance line. ROI shows up in faster pitch and project staffing decisions, less time re-finding past candidates and freelancers, fewer "we already had a great candidate for this six months ago" misses, and institutional retention knowledge that stops walking out the door when an HRBP or Head of Talent leaves.

---

**When to Build the Brain**

Not every agency should build a Brain in Phase 2. The right pre-conditions:

- The Phase 1 Co-Pilot has been live for 3+ months with measurable adoption (>70% active People & Talent leads per week).
- The dept's data is reasonably consistent - ATS pipelines follow a convention, HRIS records are clean, performance reviews are completed on cadence, exit interviews are documented.
- The agency has an HR-ops or People-ops lead with capacity for the project.
- There is at least one high-value strategic question (like the examples above) that nobody can currently answer in under an hour without help.
- Privacy and legal counsel have signed off on AI ingestion of employee data under the agency's jurisdictional mix (GDPR for European employees, state-level AI-in-hiring laws in the US such as NYC LL 144 and Illinois AIVI, Australian Privacy Principles, UK GDPR, plus EU AI Act high-risk classification for employment use cases).

If those are not in place, defer the Brain. Strengthen the Co-Pilot and the data foundation first.

---

**What This Means For You**

- **For the CPO / Head of People**: strategic infrastructure investment, not a productivity tool. The Brain becomes a retention and hiring moat that compounds with every hire, review, and exit the dept adds. Year 1 cost is meaningful ($55K - $120K); the asset value grows every year after, especially given that institutional retention knowledge otherwise walks out when senior People leaders rotate.
- **For the Head of HR Operations / IT**: mostly a data project, not an AI project. Most cost and risk lives in getting ATS records, HRIS data, performance docs, and exit interviews clean and ingestible. Employee-data scoping and legal review are the biggest design constraints - this corpus is more sensitive than any other dept's.
- **For HRBPs and Senior Recruiters**: the Brain answers questions you have been answering from memory for years - which source channel works for which role, which manager retains people, which freelancer to call for a given brief. Done well it captures and scales your tribal knowledge. Done badly it confidently makes up answers about real humans - which is why lesson 5 and lesson 6 matter more here than almost anywhere else.
- **For the Skeptical Veteran**: the Brain does not replace your judgement about people. It compresses the recall step (finding the right past candidate, surfacing the right precedent on a comp decision) so you spend more time on the human conversation and less hunting through systems.

---

**Apply It**

Before the next lesson, run a quick readiness check: does your Co-Pilot have 3+ months of measurable adoption, is your dept's data in a reasonably consistent state, has legal counsel cleared AI ingestion of employee data under the jurisdictions you employ in, and is there an owner with capacity for a 3 - 6 month build? If yes, lesson 2 (Data Aggregation & Preparation) is where the project actually starts. If no, defer the Brain until those pre-conditions are met.
