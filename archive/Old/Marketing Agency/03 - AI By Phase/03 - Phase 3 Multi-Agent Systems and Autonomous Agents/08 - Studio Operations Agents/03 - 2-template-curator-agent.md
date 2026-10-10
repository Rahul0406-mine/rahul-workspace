Turn the agency's template library from a graveyard of half-right copies into a living system - so every project starts from the current best version, not last project's file.

---



Every agency has a template library. Almost none of them trust it. The creative brief has eleven versions, three in someone's personal Drive. The "master" SOW is two rate cards out of date. So people do the rational thing - they copy last project's file, because last project actually shipped.

This agent curates the agency's workflow template library - creative briefs, scopes of work, project plans, status report formats, production schedules, pitch skeletons, QA checklists. It surfaces the canonical version matched to the project type, client, and department at the moment of kickoff; it watches how teams actually adapt each template; it detects when the canonical version has drifted from live practice; and it drafts updates for a human to approve. Starter drafts come from observed behaviour, not a blank page.

Mid-market agencies typically reclaim **60–90 hours per month** in template hunting and re-adaptation, and cut downstream rework from wrong-template starts by **a third or more**. For a 120-person agency that's **$4K–$9K per month** in recovered labour - before the consistency and compounding value of a library people actually use.

Start narrow. Curate one department's templates. Prove the surfaced version is the right one. OTS vendors (Notion AI, Confluence AI) cover most teams well; custom wins disproportionately because your brief structure, client conventions, and brand voice are the org context vendors can't replicate.

**Off-the-shelf options worth comparing:** guru (AI knowledge management platform), Notion AI (AI-native collaboration workspace), coda ai (AI collaborative doc platform). The hybrid pattern works. OTS for storage, editing, and the template gallery UX. Custom for the judgment layer that knows which brief structure fits which client, what your brand voice requires, and when a template has genuinely drifted versus when one project was just unusual. Full build-vs-buy framing in When Custom Implementation Wins below.

---



Before a template curator agent, starting a new piece of work typically looks like this:

**Trigger:** A new project kicks off, a new phase begins, or someone needs to produce a recurring deliverable - a creative brief, a scope of work, a status report, a production schedule, a pitch skeleton.

**Human steps:**

1. **The hunt:** The person opens Drive, scrolls the team Notion, searches Slack for "template," and checks the shared folder that may or may not be current. Four levels deep, there are several candidates.
2. **Version roulette:** Multiple templates surface - a 2023 creative brief, a 2024 one, a "v2 FINAL" with a colleague's initials. None is clearly marked canonical. No one is sure which the agency actually endorses now.
3. **Copy last project instead:** The rational shortcut. Last project shipped, so its files are presumed current. The person duplicates that project's brief or SOW and works from there - inheriting whatever was specific to that client, plus whatever was wrong.
4. **Adapt by hand:** They strip out the old client's details, fix the rate card, re-add the sections this project needs, and reformat. Twenty to forty minutes, every time.
5. **Library stays frozen:** The improvements they just made never go back to the library. The next person hunts again and starts from the same stale base.

**Outcome:** Every project starts from a slightly different, slightly wrong place. Scope sections get missed because last project didn't have them. Rate cards lag. The official library - if anyone maintains it - drifts further from how the agency actually works, until it's a graveyard everyone routes around.

---

This isn't disorganisation - it evolved for reasons. Templates genuinely vary by context: a creative brief for a CPG launch carries different sections than one for a B2B demand campaign, and a retainer SOW reads nothing like a project SOW. A single rigid master template would be wrong for most work, so teams forked their own - sensibly.

The "copy last project" instinct is rational too. Last project is proven and recent; the central library is neither, because no one owns it. Curating templates is unglamorous work that loses every prioritisation call against billable work.

So the library rots, the forks multiply, and the flexibility that was a feature becomes a graveyard nobody trusts.

---



A Template Curator Agent treats the template library as a living system - it surfaces the right version at kickoff, learns from how teams adapt it, and keeps the canonical set close to live practice.

**Trigger:** Same triggers - a project or phase kickoff, or a recurring deliverable that needs a template.

**AI steps:**

1. **Match the canonical template:** From the project type, client, and department, the agent surfaces the current endorsed template - not eleven candidates, one - with its provenance and last-reviewed date visible.
2. **Pre-fill known context:** It populates what it already knows - client name, team, dates, rate card, recurring scope blocks - so the human starts from a 70%-complete draft, not a find-and-replace exercise.
3. **Observe how teams adapt it:** As people edit the surfaced template, the agent watches in aggregate - which sections get added, which get deleted every time, where the rate card gets overridden.
4. **Detect drift from practice:** When the canonical version consistently diverges from what teams actually do, the agent flags it - *"the project SOW deliverables section has been rewritten on the last nine projects; the canonical version is stale."*
5. **Draft the update:** It drafts a revised canonical template from observed practice and routes it to the template owner. A human approves before anything becomes canonical - no silent rewrites, and retiring or merging duplicates is a human call.

**Outcome:** Every project starts from the current best version, pre-filled with known context. The library stays close to reality because drift is forced into view instead of quietly accumulating. The eleven forks collapse back toward one.

---

- **Customer:** Clients feel the consistency. Every brief, SOW, and status report follows the same structure regardless of which pod they're working with - and brand voice shows up because every contributor pulls from the same live source. The *"why does this status report look nothing like last month's"* question goes away.
- **Employee:** Teams stop hunting and stop reinventing. Juniors start from a structured draft instead of a blank page or a colleague's old file. Seniors stop being the human template gatekeeper - the *"can you send me the good brief template"* DMs end.
- **Business:** Faster project setup, consistent deliverables across teams and clients, less rework from wrong-template starts, and a template library that compounds instead of rotting. Typical lift: **a third or more reduction in document-setup time**, with the biggest gains for agencies whose libraries are currently un-owned.

---

**Concrete ROI Estimations** - 120-person agency, \~200 template-driven document starts / month (briefs, SOWs, status reports, schedules, decks):

- Hunt + version uncertainty + manual adaptation: \~25–40 min per start
- 200 starts × \~32 min = \~107 hours / month
- Agent absorbs 60–70% → **\~65–90 hours / month recovered**
- Fully loaded blended cost: $60–$100 / hour
- **Recovered labour: $4K–$9K / month**
- Plus rework avoided: \~20–30 wrong-template incidents / month × \~1.5 hrs × $70 → **\~$2K–$3K / month**
- Plus new-joiner ramp and pitch-setup velocity - real, but team-specific
- **Typical payback: 3–6 months on custom, immediate on OTS**

---

**Downside scenario:** if adoption stalls at 30%, labour recovery drops to \~$1.5K–$3K / month - still immediately net positive on OTS, and net positive within 9–12 months on a custom build. The case doesn't depend on the upside.

Validate document-start volume, blended hourly cost, and your real rework rate with Finance and Studio Ops before projecting. Consistency and pitch-velocity gains are real but team-specific - best confirmed via controlled trial. The labour math is the floor.

---



This workflow is a knowledge-base loop, not a doc tool: an agent has to pick the right canonical template, pre-fill it from project context, watch how teams actually edit it, detect when the master has drifted from practice, and route an update for approval. That demands three things most platforms don't combine - a structured template library, usage/staleness signals, and a governance workflow for updates. Guru leads on the governance and drift-detection half (verification, duplicate detection, knowledge agents); Notion AI leads on template-as-database + agentic pre-fill inside the workspace agencies already live in; Coda AI sits in the middle with AI columns and two-way syncs that let templates programmatically inherit project context.



---

*Vendor research reviewed 31 May 2026 · refreshed monthly.*

---



[*Website Link*](https://www.getguru.com/)*&#x20;· AI Knowledge Management Platform · Match 8/10 · Confidence: High*

>

---

>

---

- Deliver permission-aware AI answers within workflow apps via Knowledge Agents
- Search knowledge via browser extension without leaving current tab
- Transform complex questions into guided research plans with cited sources
- Surface contextual knowledge automatically when viewing relevant websites
- Auto-verify accurate content and flag outdated information for review
- Detect and surface duplicate knowledge cards using AI
- Push announcements to teams and confirm reading comprehension
- Track content usage, search behaviour, and knowledge performance analytics
- Identify subject-matter experts automatically via AI recommendations
- Sync employee records and org charts from HRIS systems
- Connect knowledge base to external LLMs via Guru MCP Server
- Integrate with 100+ apps including Salesforce, Confluence, Notion, and Zendesk
- Organise content into collections with role-based access control

---

1. **Match canonical template** - Deliver permission-aware AI answers within workflow apps via Knowledge Agents; Surface contextual knowledge automatically when viewing relevant websites
2. **Pre-fill known project context** - *not covered natively*
3. **Observe how teams adapt it** - Track content usage, search behaviour, and knowledge performance analytics
4. **Detect drift from practice** - Auto-verify accurate content and flag outdated information for review; Detect and surface duplicate knowledge cards using AI
5. **Draft update for approval** - Knowledge agents with auto-improvement; Organise content into collections with role-based access control

---

- **Pricing** - Fully custom enterprise pricing with no published tiers; buyers must engage sales for a quote tailored to organization scale, knowledge complexity, and AI maturity; a nonprofit discount program ('Guru for Good') is available for eligible 501(c)(3) organizations.
- **Setup** - Moderate (2-6 weeks)
- **Stack** - works standalone; complements Slack, Microsoft Teams, Salesforce, HubSpot, Zendesk, Confluence, Jira, Notion
- **Scale fit** - Mid-market (50-5,000 employees)
- **Breaks at scale** - G2 reviewers consistently report that search degrades with large content volumes and relies on exact-match keywords rather than conceptual queries, making it unreliable as a sole enterprise search layer at very large organizations.
- **Buying motion** - demo-led · medium procurement

---

- **Compliance** - SOC 2 Type II, GDPR, EU-U.S. Data Privacy Framework, CPRA, HIPAA-ready
- **Auth** - SSO, SAML, SCIM, MFA
- **Major integrations** - Slack, Microsoft Teams, Google Drive, Confluence, Salesforce, HubSpot, Zendesk, Jira
- **Flags** - AI-native · API
- **Deployment** - SaaS

---

- *Strongest* - **Automated knowledge verification and governance.** Guru continuously assesses and verifies knowledge quality-moving teams from \~60% to 100% of knowledge assessed-ensuring AI answers are grounded in accurate, current information rather than stale or hallucinated content.
- *Strong* - **Permission-aware AI search.** AI answers enforce existing role-based access controls at query time, so users only receive information they are authorized to see-critical for enterprise compliance and multi-department deployments.
- *Strong* - **Citation-based AI answer traceability.** Every AI-generated answer links back to its source document, enabling trust auditing and reducing hallucination risk compared to black-box AI search implementations.
- *Strong* - **Knowledge agents with auto-improvement.** Automated agents identify stale, inaccurate, or missing knowledge and trigger verification workflows without manual intervention, reducing the administrative burden of maintaining a live knowledge base.
- *Emerging* - **MCP connectivity as governed LLM context layer.** Guru connects as a verified knowledge source via Model Context Protocol to ChatGPT, Claude, and Microsoft Copilot, allowing enterprises to inject governed, accurate context into any LLM workflow.

---

- **Vendor** - Founded 2013 · Private · Series C · Stability: Watching
- **Recent 12 mo** - Launched AI-powered enterprise search with MCP connectivity and Knowledge Agents (Jan 2025); continued strategic pivot to 'AI Source of Truth' positioning; no new funding since April 2020 Series C (\~$70.7M total raised); Glassdoor employee reviews reference multiple past restructuring/layoff rounds; CEO Rick Nucci remains in role as of mid-2025.
- **Support** - G2 4.7 · Channels: Email, Chat, Community · Quality: Strong
- **Common complaints** - Search requires exact keyword matches rather than conceptual or fuzzy queries, Performance and relevance degrade with large or poorly-maintained knowledge bases, Concerns about organizational stability based on employee Glassdoor reviews referencing multiple restructuring rounds

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** API
- Knowledge content is exportable via API, but Guru's card-based structure, verification workflows, and permission mappings require significant reconstruction effort when migrating to a flat wiki or competing knowledge platform.

---



[*Website Link*](https://www.notion.com/)*&#x20;· AI-native Collaboration Workspace · Match 8/10 · Confidence: High*

>

---

>

---

- Chat with AI agent to create and edit pages across workspace
- Build custom agents for recurring team workflows with scheduled triggers
- Answer team questions automatically via Q\&A agents
- Triage and route incoming tasks to the right team via agents
- Generate recurring status reports and summaries automatically
- Search across connected apps (Slack, Google Drive, GitHub) in one query
- Transcribe meetings and surface action items with AI meeting notes
- Autofill database properties using AI-inferred values
- Draft and improve written content inline within pages
- Research topics and generate detailed reports via Research mode
- Integrate with Gmail, Slack, HubSpot, Linear, Figma via AI agents
- Manage email-read, label, draft replies-via AI automation
- Create and update calendar events autonomously through agents

---

1. **Match canonical template** - Search across connected apps (Slack, Google Drive, GitHub) in one query; Build custom agents for recurring team workflows with scheduled triggers
2. **Pre-fill known project context** - Autofill database properties using AI-inferred values; Chat with AI agent to create and edit pages across workspace
3. **Observe how teams adapt it** - Build custom agents for recurring team workflows with scheduled triggers
4. **Detect drift from practice** - *not covered natively*
5. **Draft update for approval** - Autonomous multi-step AI Agents; Permission-aware AI architecture

---

- **Pricing** - Full AI (Agents, Meeting Notes, Enterprise Search) requires the Business plan at $20/seat/mo ($16 billed annually); the Plus plan at $10/seat includes only a limited AI trial, making Business the effective AI entry point.
- **Setup** - Light (1-3 days)
- **Stack** - works standalone; complements Slack, GitHub, Jira, Google Workspace, Zapier, Make, Datadog
- **Scale fit** - Mid-market (1–10,000+ employees)
- **Breaks at scale** - Performance degrades with very large databases; no self-hosted/on-premise option blocks air-gapped or strictly regulated deployments; Notion Mail lacks Microsoft 365/Outlook support, a significant gap for enterprise Microsoft shops; data residency excludes Calendar and Mail even at Enterprise tier.
- **Buying motion** - self-serve · trial available for serious eval · low procurement

---

- **Compliance** - SOC 2 Type 2, ISO 27001, ISO 27701, ISO 27017, ISO 27018, HIPAA, BSI C5, GDPR, CCPA
- **Auth** - SSO, SAML, OAuth, MFA, SCIM
- **Major integrations** - Slack, GitHub, Jira, Google Drive, Zapier, Figma, Asana, Datadog
- **Flags** - AI-native · API · Mobile app · Free tier · Trial
- **Deployment** - SaaS

---

- *Strongest* - **AI bundled at Business tier.** Since May 2025, the full AI suite (Agents, Meeting Notes, Enterprise Search, writing assistant) is included in the $20/seat Business plan with no separate add-on, undercutting competitors who charge AI as an extra line item.
- *Strong* - **Autonomous multi-step AI Agents.** Notion Agents (launched September 2025) execute multi-step workflows up to 20 minutes, operate across hundreds of workspace pages simultaneously, and use the workspace's own databases as their persistent memory layer.
- *Strong* - **Unified docs, PM, calendar, email, AI.** A single data model spans wikis, project management (kanban/timeline/table), Notion Calendar (Cron acquisition), Notion Mail (Skiff acquisition), and AI, replacing multiple point tools without integration glue.
- *Strong* - **Permission-aware AI architecture.** Notion AI only surfaces content the querying user already has access to, with zero-data-retention agreements with LLM providers at Enterprise tier, preventing cross-permission data leakage from AI queries.
- *Emerging* - **Workers custom code runtime.** The May 2026 Developer Platform added a hosted JavaScript/Python runtime (Workers) inside Notion's infrastructure, enabling agents to run custom code and positioning Notion as a lightweight developer platform, not just a productivity tool.

---

- **Vendor** - Founded 2013 · Private · Series D ($275M, Oct 2021); $11B valuation secondary tender completed Jan 2026 with GIC, Sequoia, and Index Ventures · Stability: Stable
- **Recent 12 mo** - September 2025: Notion 3.0 launched autonomous AI Agents, row-level DB permissions, expanded MCP connectors, and EU data residency (Frankfurt). April 2025: Notion Mail launched. May 2025: AI add-on discontinued, AI bundled into Business/Enterprise. May 2026: Developer Platform launched (Workers runtime, External Agents API, native integration with Claude Code, Cursor, Codex). January 2026: $11B tender offer completed. IPO consideration reported by Bloomberg for late 2026. No layoffs reported. ARR estimated \~$600M+ (Sacra, early 2026); cash-flow positive.
- **Support** - G2 4.6 · Channels: Email, Chat, Community · Quality: Mixed
- **Common complaints** - AI cost wall: full AI requires $20/seat Business plan with no middle-ground option, Performance degradation with large databases at scale, Billing surprises: annual seats charged upfront for new members without confirmation prompt; separate billing per workspace

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** Both
- Content exports cleanly via Markdown+CSV and API, but AI workflows, automations, and relational database formulas embedded in Notion Agents are proprietary and cannot be reconstructed in competing tools.

---



[*Website Link*](https://coda.io/)*&#x20;· AI Collaborative Doc Platform · Match 7/10 · Confidence: Medium*

>

---

>

---

- Chat with AI to brainstorm ideas and draft content in-doc
- Generate tables from natural language prompts
- Summarise documents and extract key findings with AI
- Run AI column automation across every row of a table at scale
- Auto-capture meeting notes and action items via AI templates
- Search and surface answers across 600+ connected tools via AI knowledge assistant
- Delegate repetitive doc tasks to AI agents
- Build interactive apps inside docs using formulas, buttons, and automations
- Sync data two-ways with external tools in real time
- Publish docs as interactive, shareable websites
- Connect AI agents to external systems via MCP
- Embed and trigger actions in Slack, Jira, Google Calendar, and Figma from a doc
- Create personalised data views (cards, timelines, calendars) per user

---

1. **Match canonical template** - Search and surface answers across 600+ connected tools via AI knowledge assistant; Generate tables from natural language prompts
2. **Pre-fill known project context** - Sync data two-ways with external tools in real time; Run AI column automation across every row of a table at scale
3. **Observe how teams adapt it** - Build interactive apps inside docs using formulas, buttons, and automations
4. **Detect drift from practice** - Run AI column automation across every row of a table at scale
5. **Draft update for approval** - Delegate repetitive doc tasks to AI agents; Chat with AI to brainstorm ideas and draft content in-doc

---

- **Pricing** - Only 'Doc Makers' pay (Pro \~$10/mo annual, Team \~$36/mo annual, Enterprise custom); all editors and viewers are free - total cost depends almost entirely on how many people build rather than consume.
- **Setup** - Moderate (1–3 weeks)
- **Stack** - works standalone; complements Slack, Jira, Salesforce, GitHub, Google Workspace, Zoom, Figma
- **Scale fit** - Mid-market (5–500 employees)
- **Breaks at scale** - Complex docs with heavy formula logic can degrade in performance and become opaque to non-builders; the 'you build it, you own it' dynamic creates institutional knowledge fragility; no multi-region data residency limits regulated enterprise use.
- **Buying motion** - self-serve · trial available for serious eval · low procurement

---

- **Compliance** - SOC 2 Type II, ISO 27001, ISO 27017, ISO 27018, GDPR, CCPA, HIPAA
- **Auth** - SSO, SAML, OAuth, MFA, SCIM
- **Major integrations** - Slack, Jira, Salesforce, GitHub, Google Sheets, HubSpot, Figma, Microsoft Teams
- **Flags** - AI-native · API · Mobile app · Free tier
- **Deployment** - SaaS

---

- *Strongest* - **AI bundled into Doc Maker seat.** Coda AI (writing assistance, AI columns, summarization, chat) is included for every paid Doc Maker at no extra cost, unlike Notion and Confluence which charge AI as a separate add-on.
- *Strongest* - **Doc Maker billing - viewers free.** Only document creators ('Doc Makers') incur a per-seat charge; unlimited editors and viewers collaborate for free, dramatically lowering total cost for large contributor teams.
- *Strong* - **AI column automation at table scale.** AI columns allow bulk AI-powered data enrichment across entire tables - e.g., auto-classify, summarize, or generate content for every row - without writing code.
- *Strong* - **Two-way live sync with external systems.** Native two-way sync with Jira, Salesforce, GitHub, and Google Sheets lets teams work inside Coda while keeping external source-of-truth systems updated in real time.
- *Emerging* - **MCP connectivity for AI agents.** April 2026 public beta lets external AI tools (Claude, ChatGPT, Cursor) read and write Coda docs and tables via MCP, positioning Coda as a composable workspace layer for AI agent workflows.

---

- **Vendor** - Founded 2014 · subsidiary · Acquired by Grammarly/Superhuman (January 2025) · Stability: Watching
- **Recent 12 mo** - Grammarly acquired Coda in January 2025 and rebranded the parent entity as 'Superhuman' in October 2025; Coda is now part of the 'Superhuman Suite' alongside Superhuman Mail, Grammarly writing tools, and the Superhuman Go AI assistant; Superhuman separately acquired spreadsheet tool Rows in February 2026, expanding the suite; Coda employee count is approximately 136 as of April 2026.
- **Support** - G2 4.4 · Channels: Email, Chat, Community · Quality: Mixed
- **Common complaints** - Steep learning curve for advanced formulas and automation, Permissions management increasingly complex and restrictive, Mobile editing experience significantly weaker than desktop

---

- **Contract:** Both · **Migration:** Medium · **Data export:** Both
- Coda's proprietary formula language (CFL) and Pack-based automation mean complex docs cannot be migrated without significant rebuilding, though tabular data is exportable via CSV and admin API.

---



- [**Slab**](https://slab.com/) *Knowledge base wiki* - Pick instead of Guru if you're a sub-200-person agency that mostly needs step 4 (Slab natively tracks post staleness and surfaces unanswered questions) without the mid-market price or governance overhead.
- [**Airtable AI**](https://www.airtable.com/) *AI-native no-code app platform* - Pick if templates are structured records (briefs, campaign specs) and you want Field Agents running per-row enrichment to pre-fill context across hundreds of projects at once.
- [**ClickUp AI**](https://clickup.com/) *AI project management platform* - Pick if the 'template' is a project plan and you want template matching, pre-fill, and adaptation tracking living inside the same PM tool teams deliver the work from - Super Agents can be assigned as the curator role.
- [**Loopio or Responsive (formerly RFPIO)**](https://www.responsive.io/) *RFP response management* - Pick if 'templates' in your context are proposal/RFP answer blocks - these tools are literally template-library-curation products with TRACE-style accuracy scoring and approval workflows built in.
- [**Jasper**](https://www.jasper.ai/) *AI marketing content platform* - Pick if the templates are brand-voiced marketing copy and what 'drift' really means is off-brand language - Jasper IQ enforces voice/tone at write-time rather than detecting drift after the fact.

---



**The hybrid pattern works.** OTS for storage, editing, and the template gallery UX. Custom for the judgment layer that knows which brief structure fits which client, what your brand voice requires, and when a template has genuinely drifted versus when one project was just unusual. The judgment half is where vendors run out of configuration headroom.

Custom is worth the investment when curation has real agency-specific judgment to encode:

- Context-aware matching - the right brief or SOW structure for this project type, client, and department, not a flat gallery
- Brand voice enforcement - flagging when a drafted template drifts from a client's tone-of-voice corpus
- Drift detection tuned to your work - distinguishing a real practice shift from one-off project noise
- Client-convention rules - some clients mandate specific SOW formats or approval blocks; the canonical template must respect that
- Pre-fill from your systems - pulling rate cards, scope blocks, and team data from the PM and finance stack

---

**The realistic build path.** A real custom version isn't "Claude Code makes it easy" - it's hiring an engineer, or commissioning an AI agency, with Claude Code as the productivity tool inside that engagement. In mid-2026 what a good engineer + Claude Code can ship is genuinely further than 12 months ago. The cost isn't the build - it's everything underneath:

- **You own the compliance posture.** Vendor SOC 2 / ISO 27001 / GDPR / HIPAA / SOX coverage becomes your problem. So does the audit response.
- **You own the customer data.** Where it lives, who can access it, how breaches are reported, how it gets deleted on request.
- **You own the model risk.** Tuning, drift, evaluation harness, regression catches - none of which come free with the LLM API.
- **You own the org-change cast.** Both paths need someone making the call (CAIO-level), a department lead bought in as workflow owner, an AI engineer building or integrating, and an AI champion driving adoption inside the team. Custom multiplies all four - senior decision weight, engineering hours, and the change-management surface area that has to land with the people doing the work.
- **You own the distraction.** Every hour your team spends on custom infrastructure is an hour not on your differentiated product. For most teams in most workflows, that opportunity cost is the real reason OTS wins - not the build cost.

---

**The strategic counter.** Custom isn't only about this workflow - it's one step closer to a cohesive Company AGI: where every AI system knows of the others, shares the company context, and every prompt, eval, and learned behaviour is IP you own rather than rent. There are diminishing returns to this - off-the-shelf delivers \~80% of the impact at \~20% of the effort for most workflows, and that math is usually the right one. But a truly IP-owned asset has full customisation, compounds as your context graph thickens, and doesn't reset every time a vendor pivots. The question worth asking: is this workflow one where compounding ownership matters - or one where the 80/20 trade is the smart trade?

---

**Where this is heading.** The tooling cost of custom is collapsing. A near-term reality - months, not years - is AI taking a workflow spec like this one plus your company context and software stack and assembling the automation itself. The build line shrinks toward zero. What doesn't shrink is the change-management work: trust, gold-standard outputs against your brand and positioning, encoding what "good" looks like for *your* company. That's still real work, and it's the part no vendor can do for you. When you put that work in, custom can genuinely outperform off-the-shelf - your specific voice, your specific judgment, your IP - but it earns its lead through the work AI can't shortcut.

---

**The Shopify-moment risk.** Conducting AI is building software to make Company AGI a platform, and Claude Code, OpenAI, and others will ship their own versions in time. There's a real chance that purely custom AI work in 2026 ends up looking like custom ecommerce sites in the mid-2000s - locally optimal until a Shopify-equivalent arrives and turns most of it into legacy. The custom path is most defensible where the workflow is genuinely irreducible to platform abstractions. Most exposed where it isn't.

---

Treat the build as CAPEX, the ongoing inference + maintenance as OPEX, and the operational burden as the third hidden line item - usually larger than the other two combined.

---

If your agency has a single dominant doc system, a manageable template set, and standard structures that don't vary much by client, OTS covers you. Notion AI, Confluence AI, or Coda solves 70–80% of the value at 10–20% of the cost. Custom earns its complexity when context-aware matching, brand voice, and client-convention rules need to be encoded as judgment - not just stored and searched. Most agencies should start on OTS and consider custom only once they hit the ceiling.

---



**Goal:** Land the agent without surfacing the wrong template as canonical (which destroys trust faster than any other failure) or stepping on the seniors who currently own the master files.

- **Scope the pilot:** Pick one department - Studio Ops or Account Management usually have the highest template churn. Curate that department's template set first. Surface-and-match only; no auto-drafted updates yet.
- **Set expectations:** The agent surfaces the canonical version and pre-fills context. Humans still own what *"canonical"* means and approve every change. The agent is curation support, not the template authority.
- **Run side-by-side:** For 2–4 weeks, let the agent surface templates alongside the usual hunt. Template owners spot-check matches. Track match accuracy, setup time, and how often people still fall back to copying last project.
- **Show it live:** Demo a real kickoff - *before* (20-minute hunt, copy last project) and *after* (right template, pre-filled, in 2 minutes) - in a team meeting. The case becomes self-evident.
- **Measure outcomes:** Document-setup time, match accuracy, rework incidents from wrong-template starts, and the share of starts that begin from the canonical version rather than a copied file.
- **Create a correction loop:** Owners mark matches *"right / wrong / close"* and accept, edit, or reject drafted updates. Feedback tunes matching and drafting. Weekly review with Studio Ops for the first 6–8 weeks.
- **Expand deliberately:** Add departments one at a time. Turn on drift detection once match accuracy is consistently high. Enable auto-drafted template updates last - and always behind human approval.

---

- Template update proposal - always human-approved before it becomes canonical
- Low confidence on which template matches a project (the agent surfaces options and asks, rather than guessing)
- Retiring or merging a duplicate template - always a human call
- Templates touching client-specific conventions or contractual formats - route to the Account or Studio lead
- **Strategic-account override** - template changes for top-revenue clients always cc a named senior owner, regardless of confidence

Phase 2 adds proactive curation - the agent surfaces the right template inside the kickoff thread before anyone goes hunting, and nudges owners when a template is overdue for review. Phase 3 chains into the wider SOP framework: drafting full template updates from observed practice, retiring dead templates with sign-off, and flagging when a new template type should exist because teams keep building the same thing from scratch.

---



A template curator agent touches identity in a quiet way. Someone, somewhere, owns *"the good brief template."* That ownership is a small source of status and control - and an agent that decides what's canonical can feel like it's taking it, even from people who never wanted the maintenance burden.

- **Control & Trust:** The agent proposes; humans decide. Template owners still approve every update and every retirement, and every surfaced template carries its provenance and last-reviewed date. A sceptical owner should reach the source and the change history in one click - nothing becomes canonical silently.
- **Cognitive Load:** Surface templates inside the tools teams already use - the project kickoff flow, the doc editor - not a separate portal. The agent should feel like the library got smarter, not like a new system to check.
- **Motivation:** Less hunting, less reinventing, less version anxiety. Frame the rollout around starting every project from the current best version - and around freeing template owners from being a help desk. Track the metric teams feel: time from kickoff to a usable draft.
- **Identity:** The agent makes template owners curators and editors, not gatekeepers and the human search engine. Their judgment is what trains the agent; they move from maintaining files to shaping how the whole agency starts work.

---

**Change Management Team.** As with every agent deployment, four equivalent job duties need to ideally be in place: CIO / CAIO-level coverage top down, an AI Lead and Department Lead working closely together to embed the agent into existing workflows, and an AI Champion driving on-the-ground adoption, training, and feedback capture. Conducting AI's training on these roles launches shortly.

**Secure a manager-level rollout sponsor BEFORE the pilot.** The agent's matching will get publicly judged the moment it surfaces a wrong or stale template as *"canonical"* on a visible project. Without a named senior sponsor - typically Head of Studio Ops or COO - owning the *"it's getting better, we're tuning it"* narrative, one bad match can torpedo adoption permanently. The sponsor absorbs the political cost and routes feedback into the correction loop, not the rumour mill.

Expect 1–2 people per department to resist initially - usually the *"I maintain the master template"* archetype who built the current set by hand. That's normal, not a rollout failure. Bring them in as the first template owners and reviewers; their judgment is exactly what the agent needs.

Some staff will feel surveilled by drift detection - the agent does, after all, watch how documents get edited. Address it head-on: drift detection observes practice in aggregate to keep templates accurate, not to evaluate individuals. Logs are not used in performance reviews. Trust is earned by transparency on the parts that affect identity and standing.

---



A Template Curator Agent processes internal commercial data (rate cards, scope structures, fee blocks), client confidential information embedded in templates, and sometimes personal data in example content. Several frameworks apply:

- **GDPR (EU / UK):** Where templates or pre-fill data include personal data, document the lawful basis (usually legitimate interest). Honour data subject access and deletion requests across indexed templates and any derived drafts.
- **GDPR Article 22:** Template curation is rarely a fully automated decision affecting individuals, so Article 22 is rarely triggered. **Safeguard pattern:** if scope ever extends to templates that drive staffing or freelancer decisions, route those through human review and log the basis explicitly.
- **CCPA (California):** Honour deletion and opt-out-of-sale requests for any client or audience personal data carried in template content.
- **Vendor sourcing:** Many template and knowledge tools store content, embeddings, and edit logs in US infrastructure - confirm this fits your client agreements before indexing.
- **Data residency:** Some clients have explicit *"data stays in EU"* clauses in the MSA; indexing templates that contain that client's data in a US-based vendor can breach it. Permission models must also respect MSA access rules.
- **IP / copyright:** Templates can carry reused creative or AI-generated assets. Flag AI-generated content in templates and confirm reuse rights before a template propagates an asset across many projects.
- **MIT V4 risk taxonomy:** *Misinformation (Mis)* is the primary risk - the agent can confidently surface a stale template as *"canonical,"* propagating an out-of-date scope structure, rate card, or compliance clause across dozens of projects before anyone notices. Mandatory provenance and last-reviewed stamps, the drift-detection loop, and human approval of canonical status are the core mitigations.
- **SOC 2:** CC criteria default. Confidentiality (C) elevated given client confidential material and commercial data in templates.
- **EU AI Act:** Internal template curation is currently classified as Minimal Risk. No high-risk obligations apply, but document the system's purpose in case scope expands.
- **Auditability:** Log template versions, match decisions, drafted updates, and acceptance / edit / rejection outcomes for at least 12 months. Review override and rejection patterns quarterly to catch matching or drafting drift.

Review with legal / security teams before rollout, particularly for organisations handling EU / UK client data, regulated client industries (financial services, healthcare, pharma), or any client with explicit data-residency or AI-use restrictions in the MSA.

---



Every agency already owns a template library. The question is never whether the templates exist - it's whether the current best version is the one a team actually reaches for at kickoff, or whether they quietly copy last project's file because the library can't be trusted.

The math is straightforward. The discipline is harder. Start with one department and surface-and-match only. Prove the canonical version is the right one. Secure a manager-level sponsor before going live, and feed every wrong match and rejected draft back into the correction loop.

Done well, this agent doesn't replace your template owners - it turns them from gatekeepers of stale files into curators of a library the whole agency can finally trust.
