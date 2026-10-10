**Overview**

A New Business & Pitching AI Brain is a department-level knowledge layer your agency queries instead of digging through past pitch decks, RFP responses, prospect research files, win/loss notes, and senior partner inboxes by hand. Where the Phase 1 Co-Pilot sits inside individual pitch workflows (one RFP, one chemistry meeting, one credentials deck), the Brain sits above the dept and answers cross-cutting questions: which pitch theatre moves correlate with wins across 24 months of activity, which prospect categories the agency converts disproportionately well, what the kill patterns look like across the pitches that died in chemistry and what bake-off scopes the procurement team tends to inflate. This lesson explains what a New Business Brain is, what it costs, and what the current landscape of tools looks like.

---

**Co-Pilot vs New Business Brain**

The clearest way to understand the Brain is to contrast it with the Phase 1 Co-Pilot:

- **Co-Pilot (Phase 1).** Chat-driven assistant inside a new-business team member's daily tools. Reads a single RFP, drafts a single section, recalls a single past pitch on demand for one human at a time. Optimised for productivity, not memory.
- **New Business Brain (Phase 2).** Department-level intelligence layer with persistent memory across RFP responses, credentials decks, chemistry-meeting transcripts, win/loss debriefs, procurement Q\&A logs, pitch retrospectives, and the agency's full new-business CRM history. Answers strategic and pattern-spotting questions the Co-Pilot cannot, because the Brain has read everything the dept has produced and lost and won, while the Co-Pilot has not.

You build the Co-Pilot first because the trust and connector groundwork is reusable. You build the Brain second because it needs that data infrastructure to exist and the team's calibration on AI to be in place.

---

**The Landscape Right Now**

There is no single dominant "company AI Brain" product yet - the category is forming. The closest pattern in use today is **Obsidian** plus the AI plugin ecosystem (Smart Connections, the Obsidian Copilot plugin, Khoj, and similar). Obsidian is a markdown-based knowledge tool that pairs cleanly with LLMs: notes are plain text, links are explicit, and AI plugins can read the entire vault and answer questions across it. A growing number of pitch leaders, new-business directors, and senior strategists run a personal Obsidian vault as their private AI Brain - past pitches, prospect research, chemistry-meeting notes, win/loss reflections, all queryable in natural language.

That works well for a **personal AI Brain** - one human's knowledge, one person's privacy model. It is less well suited to a **company AI Brain**:

- Obsidian is file-based and per-user; multi-user collaboration is bolted on (Obsidian Sync, self-hosted git), not native.
- No real role-based access control - one director's vault cannot enforce "this prospect's competitive intel is visible to the lead pitch team only, not the wider agency."
- No enterprise audit logs or governance, which means it does not meet the bar an agency needs for NDA-bound prospect information and confidential procurement Q\&A.
- Sync model assumes one user owns the vault, which collides with how new-business actually works (rotating pitch teams, fractional senior involvement, cross-discipline tigers, external consultants).

Conducting AI is building a more enterprise-grade Brain - department-scoped, role-aware, audit-logged, ready for multi-prospect new-business environments where the same agency may be pitching three brands in the same category in the same quarter. That product is in active development and not yet released. While the enterprise Brain matures, the architecture in this section (vector database plus retrieval-augmented generation, covered in lesson 5) is the pattern most agencies building their own implementation today are using - and it is also the foundation underneath both Obsidian's AI plugins and the future Conducting AI Brain.

---

**What a New Business & Pitching Brain Compresses**

These are the cross-cutting questions a New Business Brain answers that the Co-Pilot cannot:

- "Across every pitch we've run in 24 months, which combinations of lead pitch partner, strategy lead, and creative lead correlate with the highest win rate, broken out by prospect category and pitch type (RFP vs chemistry-led vs bake-off)?"
- "Pull every pitch we've lost in the last 18 months where the debrief flagged 'chemistry' as the primary reason - what patterns hold in the room compositions, the agenda structures, the credentials slides used, and which pitch leaders showed up?"
- "Summarise our hit rate by procurement-led RFP versus marketer-direct invitations over 24 months, with average billings won, average time-from-RFP-to-decision, and the deals where our discount-to-original-fee ratio at signing landed above 15%."
- "Which prospects in our pipeline have shown two or more buying-signal patterns we historically convert on (incumbent on review, new CMO inside 12 months, recent capability gap, parent-co consolidation), and have not been touched by our new-business team in the last 60 days?"
- "What has the agency learned about retail-grocery FMCG pitches this year, drawn from debriefs, procurement Q\&A logs, and the bake-off scopes we've responded to?"
- "Across our last 30 chemistry meetings, what specific questions did CMOs ask that we answered well versus answered poorly, and which slides in our credentials deck triggered the most follow-up?"

Each of these requires the Brain to have read across the dept's full historical corpus and to draw connections - a query no Phase 1 Co-Pilot can answer because the Co-Pilot only sees what the individual new-business team member is looking at right now.

---

**What It Costs**

A New Business Brain rollout is more expensive than the Co-Pilot, because the data foundation has to be built. Realistic numbers for a 10 - 25 person new-business function (typical mid-sized independent or holding-co subsidiary, including the pitch-team senior partners who get tagged into pitches but sit elsewhere in the org chart):

- **Data preparation effort.** The largest single cost, typically 60 - 75% of the project. Data lives across CRM systems (Salesforce, HubSpot, Pipedrive, Copper), pitch project management (Asana, Monday, Workamajig, Wrike), the new-business deck library (Google Drive, Dropbox, SharePoint, agency intranet), RFP response repositories (Loopio, Responsive, RFPIO, or a shared drive), chemistry-meeting and debrief transcripts, win/loss CRM notes, finance for billings-won data, and the senior partners' email archives. Getting it clean and AI-ingestible takes 4 - 8 weeks of a new-business operations lead's time plus one technical implementer (fractional AI engineer or vendor). Plan $20K - $50K depending on data state.
- **Vector database infrastructure.** $120 - $500 per month for a managed vector database depending on volume. New-business corpora are smaller than creative or operations corpora (lower binary-asset weight, mostly text-heavy decks and transcripts), but the metadata schema is unusually rich because every chunk needs prospect, pitch stage, and outcome tagging.
- **LLM API costs.** $250 - $800 per month for a 10 - 25 person new-business function, depending on usage and whether multimodal models (Claude Sonnet vision, GPT-4o, Gemini) are in the loop for reasoning over deck imagery and competitor work-samples.
- **Build / integration.** Implementing the RAG pipeline and connecting it to the dept's data sources. $25K - $60K for the initial build, less if your IT team handles it in-house or if you adopt a packaged offering when Conducting AI's Brain or similar releases.
- **Ongoing maintenance.** Lesson 6 covers this - typically 10 - 16 hours per month of a new-business ops lead's time plus the infrastructure costs above.

For most 10 - 25 person new-business functions, all-in Year 1 cost lands in the $55K - $115K range. Year 2 onwards drops to roughly the ongoing-maintenance line. ROI is more measurable than most Brains because new-business outcomes are dollar-attached: faster RFP response cycle time, higher hit rate, less time re-finding past pitch components, fewer "we already pitched against this prospect three years ago and forgot" misses, and lower senior-partner involvement per dollar of new-business revenue. A single additional won pitch in the $500K to $3M annual billings range pays back the entire Year 1 cost.

---

**When to Build the Brain**

Not every agency should build a Brain in Phase 2. The right pre-conditions:

- The Phase 1 Co-Pilot has been live for 3+ months with measurable adoption (>70% active new-business team members per week).
- The dept's data is reasonably consistent - pitches are filed in one place, the CRM is current, chemistry meetings are transcribed, debriefs are written within a week of decision.
- The agency has a new-business operations lead or AI Champion with capacity for the project.
- There is at least one high-value strategic question (like the examples above) that nobody can currently answer in under an hour without help.
- NDAs and prospect confidentiality terms permit AI ingestion of pitch materials, or the agency has scoped which prospects are in versus out.

If those are not in place, defer the Brain. Strengthen the Co-Pilot and the data foundation first.

---

**What This Means For You**

- **For the Chief Growth Officer / Head of New Business**: strategic infrastructure investment, not a productivity tool. The Brain becomes a competitive moat that compounds with every pitch run, every debrief filed, every prospect researched. Year 1 cost is meaningful ($55K - $115K); the asset value grows every year after, especially given the senior-partner attrition that otherwise walks decades of pitch pattern-recognition out the door.
- **For the New Business Operations Lead / IT**: mostly a data project, not an AI project. Most cost and risk lives in getting the CRM, the pitch deck library, the debrief archive, and chemistry-meeting transcripts clean and ingestible. NDA scoping is the biggest design constraint - some prospects' NDAs explicitly forbid AI processing of their materials.
- **For Pitch Partners and Senior Strategists**: the Brain answers questions you have been answering from memory for years - what worked in this category last time, which CMO style this prospect's leader matches, what the procurement Q\&A typically asks. Done well it captures and scales your pattern-recognition. Done badly it confidently makes up answers - which is why lesson 5 and lesson 6 matter.
- **For the Skeptical Veteran**: the Brain does not replace your read of the room, your relationships, or your judgement on whether to chase. It compresses the recall step (pulling the right past pitch, surfacing the right debrief, recalling who pitched against you last time) so you spend more time on the work that wins and less hunting through drives.

---

**Apply It**

Before the next lesson, run a quick readiness check: does your Co-Pilot have 3+ months of measurable adoption, is your CRM and pitch archive in a reasonably consistent state, do your standard NDAs permit AI ingestion (or have you scoped which prospects are in), and is there an owner with capacity for a 3 - 6 month build? If yes, lesson 2 (Data Aggregation & Preparation) is where the project actually starts. If no, defer the Brain until those pre-conditions are met.
