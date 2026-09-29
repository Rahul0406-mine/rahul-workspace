**Overview**

An agency past 40 people does not have a single AI Brain, it has a portfolio of department Brains that share a common backbone but read different data, answer different questions, and live behind different access boundaries. The Creative Brain reads decks, awards entries, shot films, and review threads. The Account Brain reads project management, briefs, client emails, and timesheet patterns. The New Business Brain reads pitch decks, RFP responses, and won/lost analyses. Each is recognisably the same shape (vector store, retrieval pipeline, identity hook, governance) and recognisably distinct in what it knows. This lesson surveys the dept-level Brains a typical independent or holdco agency runs, explains why the right unit is the department, and points at what each Brain is good for so leadership can prioritise.

---

**Why Department-Scoped (Not Agency-Wide, Not Account-Team-Sized)**

Three observations shape the right scope for a Brain at an agency:

- **Agency-wide is too big.** A single all-knowing Brain collapses every confidentiality boundary the agency runs on. The FMCG client's brand strategy leaks into the brief for the competing FMCG client across the hall. Pitch confidentiality clauses get breached. Holdco conflict-of-interest walls dissolve. Even with role-based access control on top, the blast radius of a mistake is the whole shop, every active MSA, every pitch under NDA. Most client procurement teams and most agency CFOs will not sign off on it, and rightly so.
- **Account-team-sized is too small.** An eight-person account team Brain has too little corpus to draw real patterns. Eight people on one piece of business do not ship enough work in a year for meaningful creative-territory or scope-creep pattern detection. A two-pitch-per-quarter New Business pod does not run enough chemistry meetings for win/loss detection to be statistically useful. The data thin out and the answers get vague.
- **Department-scoped is the right unit.** A 20 to 150 person department has enough corpus for the Brain to find real patterns and a coherent enough trust boundary that access control is enforceable. It also matches the dept-head accountability model: the ECD owns the Creative Brain, the Head of Account Management owns the Account Brain, the New Business Director owns the New Business Brain. Each Brain has a clear human owner, a clear data scope, a clear list of who can query it, and a clear boundary around which clients are walled off from each other.

The same Brain-shape works whether the agency is 40 people (one Brain might cover what will later be two depts) or 1,500 people across a holdco network (one dept might have two Brains, e.g. Creative split into a Brand Creative Brain and a Performance Creative Brain).

---

**The Typical Department Brain Lineup at an Agency**

A representative independent or holdco-owned creative agency past 60 people usually has six to nine Brains in flight or on the roadmap. The headline ones:

- **New Business Brain.** Reads pitch decks, RFP responses, chemistry-meeting notes, won/lost reviews, and the credentials library. Answers ICP-fit on incoming RFPs, win patterns by buyer and category, fee benchmarks, recurring objections. Owner: New Business Director or MD. Often the first Brain built because the corpus is contained and the ROI attaches directly to new revenue.
- **Creative Brain.** Reads the case study library, awards entries (Cannes, D\&AD, One Show, Effies), Frame.io review threads, brand books, and post-campaign reports. Answers creative-territory patterns, award-shortlist patterns, brand-voice exemplar surfacing. Owner: ECD. Often the second Brain built once writers and art directors have 3+ months of Co-Pilot adoption.
- **Account Brain.** Reads Asana / Monday / Wrike, the brief library, client email threads, Granola or Otter transcripts, and timesheet variance. Answers scope-creep detection, approval-cycle drift, retainer health, escalation patterns. Owner: Head of Account Management. Highest day-to-day ROI at most agencies because it attaches to retention, scope expansion, and the unbilled-hours problem.
- **Strategy / Planning Brain.** Reads planning decks, audience research, focus group transcripts, and brand voice corpora. Answers audience-segment recurrence across clients, insight-reuse risk, trend surfacing. Owner: Head of Strategy. Highest sensitivity to cross-client leakage; needs the tightest client walls.
- **Production / Studio Ops Brain.** Reads SOWs, the production tracker, Frame.io threads, the vendor database, and shoot budgets. Answers production-partner reliability, DOP and editor approval-rate patterns, budget-overrun predictability. Owner: Executive Producer or Studio Operations Lead. Usually built after Creative and Account Brains.
- **Media Brain.** Reads media plans, trafficking sheets, attribution reports, and post-buy analyses. Answers channel-mix performance by brief archetype, creative-asset performance by channel, CPA / ROAS patterns. Owner: Media Director. At full-service agencies; creative-only shops may share this with their media-buying partner.
- **People / Talent Brain.** Reads the freelancer roster, project assignments, NDA registers, and performance reviews. Answers freelancer-fit by brief, conflict-of-interest screening, ramp-time patterns. Owner: Head of Talent or Head of People. Highest sensitivity, strictest access control.
- **Finance / Commercial Brain.** Reads Workamajig / FunctionFox / Synergist, time-tracking, retainer profitability, and the pitch-fee benchmark library. Answers account profitability, retainer-vs-project margin patterns, unbilled-hours patterns. Owner: CFO.

Smaller agencies collapse these into fewer Brains (e.g. one combined New Business + Creative Brain at a 40-person shop). Larger holdco-owned agencies split them further (Creative into Brand Creative Brain, Performance Creative Brain, and Social Creative Brain).

---

**Same Backbone, Different Data**

Every dept Brain has the same architectural backbone:

- **A vector store** (Pinecone, Weaviate, Qdrant, or pgvector inside the team's existing Postgres) that holds the dept's embedded corpus.
- **Connectors** into the dept's systems of record, ideally MCP-compliant so the same connector works across multiple LLMs and surfaces.
- **Retrieval-augmented generation** that grounds every answer in retrieved passages from the corpus, not the model's training data.
- **Identity integration** through Google Workspace, Entra ID, or Okta, so role-based access carries through to every query, with an extra layer for client-wall enforcement.
- **Audit logging** of every query and every retrieved document, so client procurement reviews, GDPR obligations, and NDA evidence trails are met.
- **A refresh pipeline** that keeps the Brain current as the dept's systems update (covered later in the curriculum).

What changes from Brain to Brain is the data, not the architecture:

- **The Creative Brain** ingests decks, awards entries, case study films and their transcripts, Frame.io review threads, and brand books. Heavy on long-form text, image and video embeddings.
- **The Account Brain** ingests project management activity, briefs, client email threads, call transcripts, and structured timesheet data. Heavy on mixed-modal retrieval and time-series scope-creep detection.
- **The New Business Brain** ingests pitch decks, RFP responses, chemistry-meeting notes, and won/lost outcomes. Heavy on deck chunking and outcome-aware retrieval.
- **The People / Talent Brain** ingests roster profiles, project-assignment history, creative-output samples, NDA registers, and performance reviews. Heavy on PII redaction, freelancer/staffer access scoping, and conflict-of-interest checks at query time.

Building the second Brain is 30 to 50 percent cheaper than the first, because the connector framework, identity hook, vector infrastructure, audit pipeline, and client-wall patterns are reusable. By Brain four or five, you are mostly adding connectors and shaping retrieval prompts per dept.

---

**Which Brain to Build First**

The right Brain to start with depends on the agency's stage, data state, and pain. A useful decision tree most agencies fall through:

- **Top-of-funnel revenue lever, contained data: New Business Brain.** Many agencies past 60 people start here. The pitch library and won/lost record are reasonably contained, the questions are well-defined, and the ROI attaches to new revenue.
- **Retention and profitability lever, decent data: Account Brain.** If retainer churn or unbilled hours is the boardroom concern and the PM tool is in reasonable shape, the Account Brain often beats the New Business Brain on first-year ROI because every retained dollar is cheaper than a new dollar pitched.
- **Awards and craft lever, mixed data: Creative Brain.** At award-driven shops where the ECD is leading the AI charge, the Creative Brain pays back fastest in shorter time-to-territory and stronger reference work in pitches. Heavier lift because the corpus is multi-modal.
- **Strategic CMO mandate: Strategy Brain.** Less common as first because of cross-client leakage sensitivity, but where strategy is the differentiator, the Strategy Brain anchors the program. Needs the tightest client walls from day one.
- **Operational margin lever: Production or Finance Brain.** Usually third or fourth in sequence, but high long-term value where shoot budgets and freelancer rates swing margin.

Agencies that get this wrong build the Brain with the loudest meeting rather than the cleanest data and highest leverage. The right question is "which dept, if answered well, moves the agency most this year, and do they have the data?"

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** The portfolio is the strategy. Decide which two or three Brains you build in the next 12 months, in what order, and who owns each. Do not let "agency-wide Brain" be the answer; it is a fast path to a client confidentiality incident and a procurement question you cannot answer. In an industry where holdcos buy capability, a portfolio of dept Brains with a defensible brand-voice and pitch-pattern corpus is exactly the asset that gets valued in a deal.
- **For the CFO / COO / Head of Operations.** Treat the backbone (vector infrastructure, identity, connectors, audit, client-wall enforcement) as platform investment that every dept Brain rides on. Build it once, well, and the marginal cost of the next Brain drops sharply. If every dept ships its own from-scratch RAG, you have a platform failure dressed up as a Brain rollout.
- **For a Dept Head (ECD, AD, Strategy Lead, EP, Media Director, Head of Talent, New Business Director).** Your Brain is yours to own. The architecture is shared; the data scope, the access list, the refresh cadence, the client walls, and the questions it answers are your call. Plan your first three questions before you plan the build.
- **For the AI Champion.** Sequence matters. Build the highest-leverage Brain first, prove the pattern, then ride the same backbone into the next dept. Resist the temptation to launch four Brains at once; you will get four half-built ones.
- **For an Individual Contributor (Writer, Art Director, AE, Strategist, Producer, Editor, Media Planner).** When your dept's Brain ships, the questions it can answer are the ones you have been answering from memory or by asking the most senior person on the team. Help the Brain owner write those questions down; they are the spec.

---

**Apply It**

List the six to nine depts in your agency and circle the two whose cross-cutting questions, if answered well, would move the year most. Of those two, mark which has cleaner data today (pitch deck discipline, PM tool hygiene, awards-entry archive, brief library, Frame.io review discipline). That is your first Brain. The other is your second. The remaining four to seven can wait for the backbone to be built and the pattern to be proven. The next section of this curriculum goes deep on how to actually build the first one.
