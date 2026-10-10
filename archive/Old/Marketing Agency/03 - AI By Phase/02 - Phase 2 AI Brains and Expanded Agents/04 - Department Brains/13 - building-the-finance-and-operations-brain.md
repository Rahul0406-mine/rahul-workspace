**Overview**

By the time you are planning the Finance & Operations Brain, your agency has been through Phase 1. The four Co-Pilot Sub Agents you stood up earlier (invoice and AR reconciliation, weekly utilisation summary, freelancer spend tracking, month-end variance commentary) are in daily use, the CFO has signed off on AI touching financial data once, and the Workamajig, Xero, and Harvest connectors are stable. This lesson is the by-phase question: at the point in the rollout where you are actually building the Brain, what does the project look like, what does the function need to commit to, and what changes the day it goes live. The by-department view covers the data and architecture at depth.

---

**Where the Brain Sits in the Rollout**

The Brain is the second of three phases. Phase 1 (Co-Pilot) is where individual finance and ops team members get an in-workflow assistant for one task at a time. Phase 3 (Multi-Agent System) is where Sub Agents chain together with reduced human review for narrow slices like automated AR ageing escalation drafts or freelancer fee-cap alerts. Phase 2 does two things at once:

- **It moves the unit of intelligence from the individual to the function.** The Co-Pilot helps one finance manager close one invoice run faster. The Brain answers "across 24 months of retainer clients, where is overservicing eating contribution margin, and which retainers need renegotiating before the next cycle."
- **It builds the data and trust foundation Phase 3 needs.** A Multi-Agent System that drafts AR escalation letters autonomously is only safe if the Brain it reads from is accurate, current, tier-scoped, and audited. Phase 2 is where that foundation gets built.

Co-Pilot is reactive (it answers when asked), Brain is panoramic (it synthesises across the function), Multi-Agent System is proactive (it acts on a schedule or trigger). The Brain is the pivot point.

---

**What the Brain Looks Like When You Are Building It**

The Phase 2 build is a 4 to 6 month project for a 60 to 200 person agency. Mid-build, the picture is:

- A single project owner, typically the Financial Controller, Head of Finance Operations, or BizOps lead, with 30 to 40% of their time blocked. The CFO is the executive sponsor.
- A small build team: one technical implementer (fractional AI engineer or finance-systems consultant), the project owner, and rotating subject-matter input from the Financial Controller, Resource Manager, AR Lead, and Commercial Lead.
- A static-data corpus assembled in parallel: chart of accounts, project-coding rules, rate cards, freelancer-rate bands, revenue recognition policy, scope-creep recovery protocol, KPI definitions, top-30 client MSA summaries. See the Brain Data Inputs lesson in the by-department view for the full inventory.
- A dynamic-data ingestion plan: which streams from Workamajig, Xero, Harvest, Float, Asana, and Pleo feed in, at what cadence, with what tier-scoping.
- A growing Sub Agent inventory. By the end of Phase 2 the function typically has 8 to 12 Sub Agents reading from the Brain, up from the 4 Co-Pilot agents at the start. The new ones: client margin analyser, scope-creep precedent retriever, project economics early-warning surfacer, capacity and freelancer mix advisor, forecast variance commentator, audit-prep packager. See the Example Finance & Operations Brain Workflows lesson in the by-department view for the patterns.

The Sub Agent point matters. A common misread is that the Brain is a single chatbot the finance team queries. It is not. The Brain is the underlying memory layer (RAG corpus, vector store, tier-scoped retrieval). Sub Agents are the interfaces that read from it, each specialised for a particular question pattern. The Brain is the library; the Sub Agents are the librarians who know which shelves to walk to.

---

**What the Function Has To Commit To**

This is where the Brain build either lands or stalls. Three commitments matter:

- **The Financial Controller commits to documenting the operating playbook.** Chart of accounts, project-coding rules, revenue recognition policy by project type, scope-creep recovery protocol, AR escalation ladder, write-off authority thresholds, month-end close calendar. Most of this exists informally across the controller's head, the CFO's drive, and finance-meeting decks. Phase 2 is the moment it gets written down in a Brain-readable form. Block 10 to 15 hours over the first 6 weeks.
- **The CFO commits to tier-scoping decisions before ingestion.** Who sees client gross margins (finance and leadership only). Who sees partner economics (partners only). Who sees freelancer rate negotiations (finance only). Who sees the agency M\&A discussions (board only). These decisions cannot be deferred to "we will figure it out later." They get baked into the ingestion pipeline, the RAG retrieval, and the audit log. A Brain without explicit tier-scoping is a Brain that leaks commercial-sensitive content to the wrong audience the first time someone asks an unguarded question.
- **The CFO and COO commit to a single source of truth for time tracking and project coding.** The Brain is only useful if Harvest, Workamajig, Asana, and Xero agree on what project code means what client and what discipline. Agencies that have lived with inconsistent project coding for years find Phase 2 forces the clean-up. Budget 3 to 5 weeks for project-coding hygiene work alongside the Brain build. This is often the longest-tail dependency.

If any of the three commitments cannot be made, the Brain will produce confidently wrong client margins, leak content across tiers, or get out of date inside a quarter. Defer the build, fix the precondition, then restart. See lesson 1 in the by-department view for the readiness check.

---

**What Changes the Day the Brain Goes Live**

Three concrete shifts on day one:

- **The questions leadership asks finance change shape.** Before the Brain, "which clients are truly profitable" was a multi-day FP\&A sprint asked once or twice a year. After the Brain, it is a 90-second Sub Agent query asked every monthly leadership meeting. The CFO, COO, and Managing Director get a new cadence on commercial questions that previously sat in the "too expensive to ask" bucket.
- **The finance team's daily rhythm shifts toward review and judgement.** Less data assembly, more commercial interpretation. The Brain pulls the historical change-order precedents, the freelancer cost trends, the AR ageing patterns. The finance manager's job becomes "is this the right read, is this the right move, what is the next conversation with the client." Plan a coaching layer for team members who built their confidence on the assembly work.
- **Audit and due-diligence readiness becomes a byproduct.** The Brain holds revenue recognition judgement calls, capitalisation decisions, write-off authority sign-offs, and freelancer-vs-employee classification on a rolling basis. When the external auditor arrives or an M\&A diligence event hits, the audit-prep Sub Agent surfaces what is needed in hours instead of weeks.

The day-one experience is less dramatic than people expect. The Brain does not replace the finance team's tools; it sits alongside them. Workamajig, Xero, Harvest, Asana, and Slack stay open on every screen. The Brain is queried when a cross-cutting question lands, not for every transaction.

---

**Common Mid-Build Wobbles**

Three patterns to watch for between weeks 8 and 16:

- **The "ingest everything" wobble.** Pressure builds to add every Workamajig table, every Slack channel, every Notion page, every Loom recording. Resist. Quality is proportional to signal-to-noise. Start narrow and widen by demand, not by hope.
- **The static-data documentation wobble.** Writing down the operating playbook is the least glamorous work in the project and the most consequential. It slips first when other priorities hit. Calendar-block it weekly.
- **The "Conducting AI or DIY" wobble.** Mid-project, an enterprise Brain offering ships an update that overlaps with the in-flight build. Decide upfront whether the build is "buy when available, scaffold in the meantime" or "DIY for the long term." Mixing them mid-build is what burns the project.

---

**What This Means For You**

- **For the CFO / Finance Director.** Phase 2 is where you commit budget ($70K to $135K Year 1), tier-scoping decisions, and the Financial Controller's time. Your job in this phase is unblocking, not building. Show up to the weekly project review, make the call on tier-scoping ambiguity, and protect the project from competing demands.
- **For the Financial Controller / Head of Finance Operations.** You are the project owner. Block 30 to 40% of your time, document the operating playbook on the schedule the build needs it, and stay close to the static-data and Sub Agent rollout. This is the role that determines whether Phase 2 ships clean or limps.
- **For the COO / Operations Director.** Time-tracking discipline, project coding hygiene, and Resource Manager engagement are your contributions. The Brain reads what the operations function captures; if Harvest entries are sloppy and Asana project codes drift from Workamajig, the Brain inherits the noise.
- **For the Managing Director / Agency Leader.** Your role is the executive sponsor. Greenlight the project, set the bar on tier-scoping (especially partner economics and M\&A content), and use the Brain visibly once it is live. Leadership using the Brain in front of the function is what drives adoption.
- **For Finance Managers, Resource Managers, AR Leads, Billing Leads.** Phase 2 changes your day-to-day. Less assembly, more interpretation. Lean into the Sub Agents as they come online, give honest feedback on output quality, and treat the Brain as a tool that makes your judgement more visible, not less. Your reviews are still required on every output.

---

**Apply It**

This week, run a 60-minute Phase 2 readiness session with the CFO, COO, Financial Controller, and one representative from Resource Management and AR. Walk through the three commitments above (operating playbook documentation, tier-scoping decisions, project-coding hygiene). Score the function honestly: green, amber, red on each. Any red means defer the Brain build until that commitment can be made. Any amber means scope the fix into the project plan. All green means kick off the static-data documentation work next week and pick a project owner with 30 to 40% of their time blocked. The by-department view covers the technical execution; this readiness session covers whether the function is actually ready to build.
