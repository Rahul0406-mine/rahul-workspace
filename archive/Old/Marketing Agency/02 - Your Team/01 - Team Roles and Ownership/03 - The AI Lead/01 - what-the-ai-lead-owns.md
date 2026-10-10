**Overview**

The AI Lead is the person who turns the CAIO's roadmap into shipped systems. Where the CAIO decides what the company is building toward and why, the AI Lead decides how each Phase 1, 2, and 3 build cycle actually gets executed: who codes what, which vendor gets wired in this sprint, how the build is documented, and how Dept Leads and Champions are kept in the loop. The role has three distinct ownership areas that often get conflated: technical rollout, build documentation, and cross-team collaboration. This lesson breaks each one apart and draws a hard line around what the AI Lead does NOT own.

---

**Technical Rollout: Running Each Phase Build Cycle**

The AI Lead is the operator of the rollout, not the strategist. The CAIO sets the sequence (which function gets a Co-Pilot first, which Sub Agent ships in Phase 1 vs Phase 2, when MAS comes online). The AI Lead executes:

- **Sprint planning per function.** Translates the CAIO's quarterly roadmap into two-week build cycles. Decides which agent, which Sub Agent integration, and which Brain ingestion job runs this sprint.
- **Build vs buy calls at the tactical level.** The CAIO approves the vendor budget; the AI Lead decides whether this specific workflow uses an off-the-shelf vendor, a Conducting AI Custom, or a hybrid wrap.
- **Eng coordination.** Works with internal engineering or contracted vendors to ship the agents, integrations, and pipelines. Owns the technical acceptance bar (does this agent actually produce the gold-standard output the Dept Lead specified?).
- **Phase gate readiness.** Decides when a function is technically ready to move from Phase 1 (Co-Pilot) to Phase 2 (Brain) to Phase 3 (MAS). Brings that recommendation to the CAIO for the autonomy-level sign-off.

---

**Build Documentation: The AI Build-Log**

Most companies skip this and regret it within 6 months. The AI Lead owns the institutional memory of the build:

- **The AI Build-Log.** A running document of every agent shipped, every Sub Agent wired in, every Brain ingestion job. For each entry: what was built, why it was built, who specified it, who built it, what broke in the first two weeks, what the gold-standard output looks like.
- **Vendor decision records.** Why this vendor was picked over alternatives, when the contract renews, what the switching cost would be.
- **SOP-to-agent mapping.** Which SOP each agent was built from, which Champion is the named iteration owner, which Dept Lead signed off on the gold standard.
- **Postmortems on agent failures.** When an agent gets switched off or rolled back, the AI Lead writes the postmortem so the org learns. This is the single most under-invested artefact at most companies.

The Build-Log is what lets a new hire onboard in two weeks instead of two months, and it is what an acquirer reads first in diligence.

---

**Cross-Team Collaboration: The Connective Tissue**

The AI Lead sits at the intersection of three groups who do not naturally talk to each other:

- **Dept Leads** who specify what their function needs (the SOP, the gold-standard output, the adoption pace).
- **Engineering / vendors** who build it (internal eng team, contracted builders, vendor implementation teams).
- **Champions** who iterate it once it ships (the front-line users who catch the broken edge cases and propose v2 features).

The AI Lead runs the rituals that keep these three groups synchronised: the weekly build review, the Champion office hours, the Dept Lead intake meeting where new agent requests get scoped. Without an AI Lead, Dept Leads end up filing tickets directly to engineering, Champions get ignored, and the build drifts away from what the business actually needs.

---

**What the AI Lead Does NOT Own**

This is where most companies get the role wrong on the first attempt:

- **Business strategy is NOT the AI Lead's job.** Which functions get AI first, what the AI thesis for the company is, how much to spend, what the board hears: all CAIO.
- **Per-function adoption is NOT the AI Lead's job.** Whether the sales team actually uses the Co-Pilot daily, whether the Ops team's gold-standard output is being met, whether Champions are running their fortnightly demos: all Dept Lead.
- **Front-line SOP capture is NOT the AI Lead's job.** The AI Lead facilitates the SOP capture sessions, but the SOP itself is owned by the Dept Lead and the Champion who actually does the work.

If the AI Lead is doing strategy, the CAIO role is empty. If the AI Lead is chasing daily adoption, the Dept Lead role is empty. Fix the empty role; do not absorb it into the AI Lead.

---

**What This Means For You**

- **CEO / Founder.** Hire (or appoint) the AI Lead second, right after the CAIO. In a sub-50-person company this is often the CTO wearing a second hat for the first 12 months. Below \~30 people the founder holds both CAIO and AI Lead until the build pace forces a split.
- **CAIO.** Your AI Lead is your operator. Give them the roadmap and the budget envelope, then get out of the sprint-level decisions. Read the Build-Log weekly; do not write it.
- **AI Lead.** Three ownership areas, in order of how often they get dropped: build documentation, cross-team rituals, technical rollout. Most AI Leads default to the third and let the first two slide. Reverse that priority for the first 90 days.
- **Department Lead.** Your AI Lead is the person you bring agent requests to. Bring the SOP, the gold-standard output, and the named Champion. Do not bring vague asks; the AI Lead will bounce them.

---

**Apply It**

If you have a CAIO but no named AI Lead, that gap is why your roadmap is slipping. Identify the Staff Engineer or Head of Platform who already gets pulled into every AI conversation and make the role official this week. Give them one deliverable for the first 30 days: stand up the AI Build-Log, backfill every agent shipped to date, and run the first weekly build review with one Dept Lead and one Champion in the room. If no such person exists internally, the CTO holds the role until you hire.
