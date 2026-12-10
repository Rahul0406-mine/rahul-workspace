---
created: 2026-11-12
rewritten: 2026-11-13
type: study note
project: job-hunt
status: working method, rewritten after the BetterContact pilot; limits stated in section 10
---
# Company research: how a study is run, from first question to ranked problems and builds

This document says how to study one company so that the result is a master document Rahul can act on: what the company does and needs, every problem we can find ranked by size and impact, and the hardest credible build for the biggest ones. It follows the study contract at `.claude/checklists/company-study.yaml`, which has authority over this note, and the workspace rules, which have authority over both. Where the earlier method stopped at a cautious "bounded research case", this one carries on to ranked problems and full-difficulty builds, because Rahul decided on November 13, 2026 that problems are chosen only by size and impact and never by how hard they are or how new he is to the field.

Contents: 1 Purpose and where to read results. 2 Research sequence. 3 Evidence rules. 4 Problem finding and ranking. 5 Build design. 6 The seventeen frame models. 7 Content and channel grading. 8 Competitor and gap discovery. 9 Checker, commands and file map. 10 Current limits.

## 1. Purpose and where to read results

A study answers four questions in order:
1. What does this company sell, to whom, and how does it make money and grow?
2. What does it need, as shown by the role, the founders' words and its own behaviour?
3. What problems does it have, or overlook, anywhere in its history, product, market, team and channels, and which are biggest?
4. What could Rahul build for the biggest of them, at full difficulty, and what must he learn or get access to in order to build it?

Rahul reads one document per company: `Work/job-hunt/master_docs/<company>.md`. It has eleven sections: verdict and top three problems; company at a glance; what they are trying to achieve; customers and buying situations; market and competitors; the role and what the employer needs; ranked problems and gaps; build proposals with Rahul fit and learning gaps; content and channels; open questions and next actions; source map and research record. The structured evidence behind it stays in `Work/job-hunt/company-research/<company>/` and is for checking, not for reading. Review history, defect logs and gate states live in section 11 of the master document and in the supporting folder, never in the reading sections.

Search broadly and keep every supported or explicitly hypothesised problem ranked by size and impact, without a difficulty cap. This does not force a company-specific defect into existence. If research cannot establish a consequential unmet need, retain conditional candidates and say “no build justified yet”; lack of public evidence is not proof of internal failure. The honest limit is evidence: where a problem rests on thin evidence the master document says so beside it and shows what data would settle it.

## 2. Research sequence

The study runs in three stages inside one folder, `study/`, with a fourth folder, `vertical-research/`, for the market around the company. A retry writes a new numbered file and the manifest names the current one; this keeps earlier evidence but creates the `-1` and `-2` pairs that make folders hard to read (section 10 proposes a fix).

**Stage 1: Research.**
1. **Open the study.** Create the folder and `manifest.yaml`. Read the qualified lead (`opportunity.yaml`): the role link, the posting date, red flags already known.
2. **Run the fixed query library.** The agent does not write questions or invent searches. It opens `.claude/checklists/research-queries.yaml` (42 slots) and runs every slot for this company, layer 1 slots first, then layer 2 slots that need names found by layer 1. Each slot has fixed main queries with placeholders (company, domain, founder and so on), backups by type (direct: none; sometimes missing: 2 to 4 in order; conversation: 5 to 6 in order) and a stop rule. The agent only fills the placeholders. Search order: exa, tavily, sgai, free plans only.
3. **Log every link touched** in `<company>/research-links.yaml`: slot, query id, query text as run, tool, link, retrieval state, one line of what it gave. An empty result is valid when logged. Read the owning sources first (table below). Save the posting as `posting-snapshot.md` with the date and applicant count, quoting the key sentences exactly. Log every statement as a claim.
4. **Discover competitors** through the competitors slots of the library (the buyer's job and budget, not the company's own list; section 8). Run the rival slots once per rival.
5. **Run the vertical research** through the conversation slots (section 8): the library names where to look; read the pages, log claims with the speaker and their interest.
6. **Audit gaps.** After the backups, the agent may write at most two custom queries per slot, each logged as custom, then must write a stop reason. No slot ends early. Run `python3 .machine/scripts/check-research-queries.py <company>`: it fails a slot with no logged result or stop reason, a query used under the wrong slot, an unfilled placeholder, or an early stop. Analysis does not start until it passes.
7. **Write the dossier and the gate.** The query gate above must already pass. Every dossier line carries its claim identifier. The current study contract defines twenty research and eleven analysis gate items. Entering analysis requires research coverage; entering presentation requires both. Any fail is fixed first, substantive unknowns become bounded open questions, and required independent review must pass.
8. **Independent review.** A fresh reviewer agent checks the dossier against the contract. Material findings are fixed in new files and re-reviewed; after two failed rounds both attempts go to Rahul.

**Stage 2: Analysis.** Reconstruct the commercial system (arrival, trigger, first value, qualification, approval, payment, delivery, retention, expansion), each connection with its actor, input, action, owner, rule, tool, output, observable and status. Then run problem finding and ranking (section 4), build design (section 5), the adversarial test, and the Rahul fit map. Analysis may send questions back to research when missing evidence could change a rank; research answers in the same study and analysis reruns only what changed.

**Stage 3: Presentation.** The seventeen board frames (section 6) filled from the claims, rendered in Excalidraw to Rahul's Miro layout, checked by eye. Optional for reading; required before the board is called done.

**Where to look, source by source:**

| Source | What to extract | Label | Trap seen in the BetterContact run |
| --- | --- | --- | --- |
| Employer posting and application form | Exact work, stack, requirements, application rules quoted, location, pay, date, applicant count | observed | The posting proves requested work, not a missing process or a measured loss |
| Employer careers board | Whether the role is still open, every other open role | observed | Often missing (404); aggregator copies are unconfirmed |
| Product and pricing pages | Offer, plans, units, what a trial includes, integrations | observed | A pricing page proves a published offer, not adoption or delivery quality; recompute any totals (the vendor total here was 1,044 dollars, not 995) |
| Docs, changelog, roadmap | What exists today, what changed | observed | Needed to test whether a rival's "missing feature" is still missing; not read in the pilot |
| Founder LinkedIn and X posts | Dated statements of priorities, hires, pains, stories | claim, verbatim words for the speaker's own statement | A founder statement proves the belief, not customer demand or current results |
| Customer stories | Segment, problem, claimed result | claim published by company | Vendor chosen; baselines can differ inside one story |
| Review sites (G2, Capterra, Trustpilot) | First-hand praise and complaints in customer words | independent customer statement | Sign-in limits (G2 loads 10 of 43 without login); bot checks; a small sample says nothing about frequency |
| Reddit, forums, communities | What practitioners say unprompted | independent, but anonymous (weak) | The browser tool refuses reddit.com; aggregators summarise and can be wrong on counts |
| Competitor own pages | Offer, price, proof, route to customers | observed for the page; interested | Vendor "alternatives" pages are written to win the comparison; many repeat one origin |
| Funding and company databases | Rounds, headcount, founding date | third party claim | They disagree; absence from a database does not prove no outside money |
| Press and events | Dated launches, events, partners | observed | Event size differs between posting and tour page |
| Team profile pages | Titles, dates, locations | third party claim, self reported | Search extracts are partial; a profile never proves what someone owns inside the company |

**Tools.** Search and read with exa, tavily and sgai (read each tool's parameter list before the first call); open JavaScript pages with the Chrome tools. Log every attempt. Time stamps come from `python3 .machine/scripts/records.py now`, never from guessing. After writing any YAML file parse it before moving on, and recount every number from the source before writing it.

## 3. Evidence rules

Every claim has these fields: identifier, statement, entity, source link or path, excerpt or locator, source date, checked date, evidence type, retrieval state, limitation.

**Evidence types:** observed public artifact; company claim; customer quote published by the company; independent customer statement; third party claim; inference; unknown.

**Retrieval states:** opened and read; partial; snippet only; inaccessible; not attempted.

**Rules that matter most:**
- A founder statement proves the belief stated. A posting proves requested work. A vendor-published customer quote is a company claim even when verbatim. Funding is not revenue; a logo is not a paying customer.
- Unknown stays unknown: revenue, margins, headcount, tools, private facts.
- Absence claims ("no tool", "no process", "no signal") need two different logged searches with the count written in the cell; otherwise write "not found in the sources searched".
- Conflicts are listed, never silently picked. Each conflicting date, amount, count or entity gets its own claim row whose identifier ends in `conflict` and names the claims it joins. Different dates or definitions can explain a difference, so compare those before calling it a contradiction (BetterContact has conflicts on founding date, headquarters, headcount, revenue, provider count, the data-point figure and staff start dates).
- Many sources repeating one origin count once. A gap named by four vendor blogs is often one claim.
- Vendor and affiliate content is interested and labelled. Anonymous posts are weak.
- Ratings are labelled hypothesis with the reason written. A cell resting only on company claims is never scored high.
- Claims about people carry an evidence tier from `.claude/docs/human-truth.md`. Simulated views are inference.

**The four evidence labels in the master document** (observed, claimed, inferred, unknown) map onto these types: observed is a page or artifact read; claimed is any company, vendor or third-party statement; inferred is our reasoning from evidence; unknown has no evidence yet. The label is shown beside every ranked problem and never changes its rank.

## 4. Problem finding and ranking

This is the step that turns research into direction. It runs after the commercial sequence is drawn and repeats whenever new evidence arrives.

### 4.1 Find problems with fourteen lenses

Do not wait for the company to state a problem. Walk every lens and write every candidate down, selected or not. There is no cap and no quota; a candidate with thin evidence is still recorded, labelled, and ranked.

| Lens | What to look for | Where it shows up | BetterContact example |
| --- | --- | --- | --- |
| Stated by the company | Backlogs, founder complaints, "nobody owns this" | Posting, founder posts | Inbound faster than it can be routed; five backlog projects |
| Hiring signals | Which roles exist, which are missing, what the posting asks the hire to own | Posting, open roles | Product-led half of go-to-market has no owner |
| Measurement blind spots | The number the company watches hides a failure | Pricing page, billing rules | Credits used hides trial users who found nothing valid |
| Pricing and packaging | Unit asymmetries, gaps between tiers, what a trial can and cannot reach | Pricing page | Ten credits per mobile makes the trial five mobiles; 49 to 799 dollars with nothing between |
| Customer words, first hand | Complaints and wishes from users, not rivals | G2, support threads, Reddit | Slow lookups, no cancel, no country filter for phones |
| Channel and partner dependence | One partner behind distribution that is also a rival | Integrations, events, partner pages | Clay column and events with Clay, which sells its own waterfall |
| Competitors and substitutes | Rivals' moves, build-your-own, doing nothing | Competitor pages, practitioner posts | A self-built provider chain with the company as one link |
| Category beliefs | What everyone assumes and what would break it | Vertical research | More providers means better data; fill rate measures quality |
| Segment mismatch | One offer pushed at buyers with different needs | Customer stories, pricing | Agency, software embedder and sales team treated alike |
| Operational fragility | Single owners, undocumented systems | Culture lines, founder posts | Systems built by a founder at 11pm, no process, no onboarding document |
| Legal and data provenance | Rules the business depends on | Practitioner comments, regional rules | Mobile numbers dropped after a cleanup under a United States telephone rule |
| Trust and proof | Inconsistent public numbers, contaminated reviews | Site, review sites | 14, 15 plus or 20 plus providers; a third of mentions promotional |
| Missing growth loop | Distribution that does not repeat | Funnel evidence | Affiliate offer but no customer-to-customer loop evidenced |
| History | Pivots, founding-story changes, customers lost and won back, funding timeline | Founder posts, press, databases | One large customer left over product quality and returned after a rebuild |

For each candidate write: the problem in one sentence; who it hurts; where it sits in the commercial sequence; the evidence with claim identifiers; why the company overlooks it; rival explanations; evidence that would disprove it.

### 4.2 Score size and impact

Score each candidate on two scales from 1 to 5 and write the reason for each score. Use public numbers where they exist (for example, agencies are 42 percent of users, a company claim).

| Score | Size: how much of the business the problem touches | Impact: what solving it does for the company |
| --- | --- | --- |
| 1 | One rare case or one small task | Cosmetic or negligible |
| 2 | One team's recurring work or one minor segment | Saves some time or a small revenue effect |
| 3 | One important stage of the funnel or one meaningful segment | A clear, measurable improvement in one metric |
| 4 | Several stages, the largest segment, or the main channel | Moves a headline metric (signup to paid, retention, pipeline) or removes a major risk |
| 5 | The core revenue path, the core product value or survival | Changes the growth trajectory or removes an existential risk |

**Rank = size plus impact.** Ties go to the higher impact, then the higher size. Remaining ties are listed in the order found. Three rules protect the ranking:
1. **Difficulty never lowers a rank.** How hard a problem is to solve, and how experienced Rahul is, are not inputs. A hard problem with big impact ranks above an easy one with small impact.
2. **Evidence never moves a rank.** It is shown in its own column as observed, claimed, inferred or unknown. A big, thinly evidenced problem ranks high and carries the label, and its first task is the data that would settle it.
3. **The rank is a judgment, so show the reasoning.** The score reasons are written in the master document; Rahul can disagree with a score and change the order.

### Separate impact, confidence and permission

Size and impact scores describe conditional stakes, not demonstrated loss. Write a separate reason for each score, naming affected business scope and outcome. Show unknown exposure and rival explanations alongside the rank. A title must retain the uncertainty stated in its evidence column: “matching may miss clinics” does not become “clinics are not matched.” No public metric means not public, not unmeasured internally. Group overlapping problems by shared economic mechanism so their potential benefits are not double counted. Evidence can change what the problem says and therefore its size or impact premise; confidence itself is never a discount multiplier.

The problem ranking does not automatically select or authorize a build. If a lower-ranked problem receives the first proposal because its mechanism is more concrete, state that departure and the observation that would justify it. Rahul’s execution order, no-contact rules and zero-spend constraint still apply. Maintaining full ambition never requires immediate production scope or a claim of proven need.

### 4.3 Test the top problems against the strongest case

Before a problem stays near the top, run the adversarial test: argue the strongest case against it and its proposed build as a skeptical investor would, two rounds, with evidence for and against. Record where the case holds, where it fails, and what changed. A problem that survives only narrowed stays in the ranking with the narrowed wording (BetterContact trial activation survived narrowed: market sources point to product fit, phone cost and slow batches as reasons users stop, which a follow-up system cannot fix, so work starts by splitting stops by reason). A problem the research cannot test stays where it is, labelled untested.

Run the specificity test too: swap another company from the same niche into the problem. If the evidence, workflow, users, rule and integration can stay unchanged, narrow or rewrite it until it depends on this company's facts. Shared components are fine; the choice of problem and the shape of the build must not be.

### 4.4 Write the section

In the master document, section 7 holds a ranked table (rank, problem, size, impact, evidence label) and a short block per problem. The top three conditional stakes appear in the verdict. The build section contains proposals for one to three selected problems, or a reasoned no-build conclusion; selection reasons and any departure from impact rank are explicit.

### 4.5 Wording and revision rules (added 2026-11-13 after the research quality review)

**Missing public information is a research gap, not a company failure.** No public conversion number means conversion is unknown publicly, not low or unmeasured inside the company. A new role proves requested work, not that the current process fails. Keep three outcomes apart: an evidenced burden, a conditional mechanism worth investigating, and a research gap. A conditional mechanism keeps its stakes and its disproving test, but its title is worded as a hypothesis ("may", "if") and never as a fact. Presence of a page is not a search position, and absence of an announcement is not a financial risk.

**A revision updates decisions, not only paragraphs.** When new evidence contradicts an earlier claim, mark the earlier claim superseded, then list and update every dependent item in the same pass: the problem wording, size and impact scores, adversarial test result, proposal, verdict and the ranked table. Problem ids stay fixed when rank changes, so a test and a proposal never attach to a different problem after reordering. Old evidence stays, labelled as history.

## 5. Build design

For each selected problem (one to three, or none when no consequential unmet need survives challenge) write a proposal at full difficulty. A reviewed no-build conclusion is a valid result. The rule is to aim at the hardest credible build for the highest impact. “Credible” means the design names the causal mechanism, operating owner, required access and validation path. Production readiness requires implementation and operational evidence; a proposal cannot promise that the team could run it immediately.

**Fields for every proposal:**
- What it is: the system in plain words, end to end.
- Current workflow: how the company handles it today, or unknown.
- Inputs and access: the data, accounts and permissions needed.
- What is hard: the genuinely difficult part (attribution, identity resolution, causal measurement, capacity-aware assignment, ground truth), named plainly.
- Outputs: what the company receives and where it lands in their tools.
- Why this over doing nothing, and over the manual fix.
- Decision rule: how the system decides, and how thresholds get set from data.
- Failure modes: what breaks and how it is caught.
- Success measure and baseline status: unknown baselines are written as unknown, never invented.
- Stop condition: the observation that would end the work.
- Learning needed: what Rahul must learn to build it. This is a gap to close, never a reason to reduce scope.

**Three levels of data access, always stated:**
1. **Real company data**, requested or offered. The only level that can prove commercial need or lift.
2. **Public proxies**, such as the free trial, public pages, documentation and rival pages. These show the visible offer and can measure public behaviour, but cannot show what happens inside the company.
3. **Synthetic events**, labelled synthetic everywhere. These prove only that the rules run and replay identically; they never prove need, policy value or benefit.

**Three tests, kept separate for every build:** commercial (does the burden matter to this business, and what evidence would show it); policy (does the decision rule beat a simpler rule under a stated aim); technical (does the software follow the rule and recover from failure). For each, write the evidence access, the expected observation, what would fail it, and what a pass does not prove.

**Recording who did what.** Assistant work and Rahul's work are recorded separately. No generated artifact is called Rahul's until he has run and changed it and can explain it. Public posting is evidence distribution, not proof of competence. Applications stay Rahul's to send; share work first and obey the posting's contact rule.

**Show the path from system to outcome.** A monitor, dashboard or ledger produces information; it only addresses the strategic problem when an owner makes a defined decision and an intervention changes an outcome. Name that decision, the manual or existing-tool baseline, incremental revenue or saved work after operating cost, and reasons the intervention may fail. Observational before-and-after comparisons need a comparable group and explicit assumptions; they do not become causal merely by adding a holdout label. For each selected proposal, include an adversarial problem test and solution test, access, owner, baseline, success and stop criteria, and separate commercial, policy and technical tests. Missing evidence stays missing rather than receiving a retrospective pass.

## 6. The seventeen frame models

The frames come from Rahul's Miro board (GTM Strategist Checklist) and the Notion prompt library, turned around so the company is the subject and Rahul the outsider. Retrospectives, pre-mortem workshops, launch calendars, roadmaps, brand workshops, community canvases and pricing workshops were dropped because only a founder can fill them. Each frame feeds a part of the master document:

| Frame | Question it answers | Feeds master document section |
| --- | --- | --- |
| Strategy one pager | What focus follows from the evidence? | Verdict; what they are trying to achieve |
| Strengths, weaknesses, opportunities and threats | Which advantages, limits and risks are supported? | Market and competitors; ranked problems |
| Market problem map | Which segment has which problem and how uncertain is it? | Customers; ranked problems |
| Customer profile | Needs, pains, goals and scenario per segment | Customers and buying situations |
| Decision making unit | Who uses, starts, influences, approves, pays and blocks? | Customers and buying situations |
| Customer journey | What happens from discovery to renewal or departure? | Customers; ranked problems |
| Go-to-market motions | Which acquisition and sales mechanisms operate? | What they are trying to achieve; content |
| Funnel actions | Observed actions in acquisition, activation, retention, referral and revenue | Customers; ranked problems |
| Growth loop | Does a customer action repeatedly produce acquisition? | What they are trying to achieve; ranked problems |
| Competitor table | Which alternatives serve the same buyer job? | Market and competitors |
| Competitor positioning | Which buyer-supported differences matter, on two buyer-derived axes? | Market and competitors |
| Pricing and value metric | What is charged, in which units, for what value? | Company at a glance; market |
| Value proposition | Which capabilities address evidenced jobs, pains and gains? | Customers; market |
| Problem space | Which customer problems remain consequential? | Ranked problems |
| Sticky stack | What evidence shows switching friction? | Customers; ranked problems |
| Assumption map | Which important beliefs have the weakest evidence? | Open questions; evidence labels |
| Validation and first test | What observation would change the decision? | Build proposals; open questions |

An empty frame states what evidence is missing and stays on the board. Proposed and inferred cards stay visibly different from observed and claimed ones (dashed). Customer feelings and buyer authority are never filled from imagination. The board follows Rahul's supplied Miro layout with text at least sixteen pixels and a visual check; the generic builder and an unfinished conversion do not establish compliance. Rahul reads the master document, not the board.

**Prompt templates.** There are seventeen template files, each with a research and an analysis prompt, under `.claude/templates/company-study-prompts/`, with a mapping file linking to the Notion prompts. Rendering fills prompts; it does not run research, search pages or validate answers.

```bash
python3 .machine/scripts/render-study-prompt.py --list
python3 .machine/scripts/render-study-prompt.py <company> competitor-table research
python3 .machine/scripts/render-study-prompt.py <company> --all --outdir <folder>
```

The renderer picks claim rows by keywords in their identifier, statement and entity; it does not understand relevance, it clips claim text and some slot descriptions differ from the code. A populated slot is not proof of complete evidence. The BetterContact prompt answers were a desk run over existing evidence, not fresh searches, so customer-related frames stayed weak where customer quotes were missing.

## 7. Content and channel grading

Record the owner of each channel (company, founder, person), the exact page, how it was retrieved and the checked date. Separate full reads from titles, excerpts, cached posts and search text. A stale or selected sample cannot establish current cadence or a whole-channel absence.

Aim for eight to ten recent items where available, without padding, and record the actual sample. Judge specificity and apparent audience fit only inside the sample, with examples and confidence. Titles can support a topic and format inventory, not a grade for an unwatched video's substance. A blocked channel is not graded as if its feed had been read.

Traffic, reactions, views, subscribers, qualified leads and revenue are different measures and none substitutes for another. Commercial effectiveness is unknown without the right data. A content asset or lead magnet does not establish missing attribution, manual delivery or a need for routing software.

Use strong, mixed or generic only for the inspected sample; use not assessed when evidence is insufficient. Note what evidence could change the judgment. The conclusion and limits go in the master document's content section; detailed observations go in the company's `content-analysis.yaml`.

Known limits from the pilot: LinkedIn dates and text from search copies are partial; blog dates may be refresh dates; original collection notes are preserved under `Building/company-master-docs/content/`.

## 8. Competitor and gap discovery

**Two layers.** A broad long list of fifteen to twenty or more alternatives where evidence supports them (the BetterContact list holds 45), and a smaller subset of two to four competitors plus manual work or doing nothing for the detailed comparison. Never invent a competitor or pad to a number.

**Discovery routes, used as separate routes:** the buyer's job and budget; the company's own comparison and migration pages (interested claims); customers' stated alternatives; category directories and review sites; targeted searches; practitioner posts naming stacks. Keep leaders, emerging firms, adjacent products and manual alternatives. Deduplicate aliases and record route, source, retrieval state and the speaker's interest.

**Product similarity and company stage are separate.** For stage, record founding year, financing, team size, geography and buyer, each with a date and an owning source. Missing criteria mean "unconfirmed stage candidate", never "confirmed peer". Open each competitor's own pages (offer, pricing, proof, route to customers); one that cannot be opened stays in the table as snippet only with the reason. Compare pricing units before any cost claim: credits, actions and seats are not the same unit.

**Product gaps.** For each gap record the gap, affected actor, workflow step, claim references, speaker and interest, evidence strength, competing explanation, current feature verification and next test. A customer request does not prove a feature is absent now; a rival allegation is not independent customer evidence; a historical complaint may describe resolved behaviour. Check the changelog or documentation before calling a gap open.

**Vertical research.** Per company, in `vertical-research/`:
1. Discover where people talk about the company, its competitors and the category by running the conversation slots of `.claude/checklists/research-queries.yaml` (Reddit, X, Hacker News, forums, blogs, newsletters, video, podcasts, review sites, app stores), with their fixed queries and backups. Log every query and link in `research-links.yaml` and every result in `sources.yaml` with retrieval state.
2. Read the pages, not snippets. Add each usable statement to `claims.yaml` with the speaker (customer, competitor, vendor, observer) and their interest.
3. Add raw market material where public: competitor pricing, documentation, incumbent earnings calls and investor letters.
4. Ask forcing questions of the material: what do the winners know that customers do not say; which beliefs does the category take for granted and what would make each false; where do sources agree; where is everyone blind; which customer pains is nobody building for.
5. Write `findings.yaml`. Every finding cites claim identifiers and says observed, claimed, inferred or unknown.

Volume is a means, not a result: stop when new pages add no new evidence and say what was not reachable. Model answers are hypotheses until claim identifiers support them. Talking to buyers is the real test and stays Rahul's step. No outreach is sent.

Findings feed section 5 of the master document (beliefs, blind spots, gaps) and the ranked problems through the category beliefs, trust and proof, and competitor lenses.

## 9. Checker, commands and file map

**Commands.**

```bash
python3 .machine/scripts/check-company-study.py <manifest.yaml> --stage analysis
python3 .machine/scripts/check-company-study.py <manifest.yaml> --stage presentation
python3 .machine/scripts/render-study-prompt.py --list
```

**What the checker verifies.** Required files and earlier verdicts; pending research requests and review results; exact required upstream gate coverage from the current study contract; missing and duplicate items, duplicate YAML keys, unsupported current-stage status and unchecked evidence. Entering analysis checks twenty research items; entering presentation checks those plus eleven analysis items. Future-stage entries may remain untouched. Independent review cannot be unknown or not applicable when its stage must have passed. Selected row-count statements and dossier/conflict heuristics are also checked. The four presentation items still require a completion check after the board is built. The checker does not verify factual truth, citation entailment, every conflict, frame completeness, layout or visual quality. A structural pass does not certify a study.

**Verdicts.** Ready for next stage; bounded research case; blocked; defer. A bounded research case means evidence limits the confidence of the ranking, not that no problem exists.

**File map of a company folder** (`Work/job-hunt/company-research/<company>/`). The manifest names the current file for each item; numbered files are earlier versions kept for evidence.

| File or folder | What it holds | Notes |
| --- | --- | --- |
| `company.yaml`, `opportunity.yaml` | Entity facts and the qualified lead: link, pay, location, red flags, contact rule | Start of every study |
| `study/manifest.yaml` | The only index: which file is current for each item, stage verdicts | Read this first |
| `study/questions-N.yaml` | Questions, decision each could change, attempts, stop reasons | Highest N named in the manifest is current |
| `study/claims-N.yaml` | The claim ledger | N=2 is a superset of N=1 in the pilot; read the manifest |
| `study/competitors-N.yaml` | Detailed competitor comparison | Same rule |
| `study/research-N.yaml` | Research stage summary and requests | Same rule |
| `study/posting-snapshot.md` | The role text saved with date | Quote it, do not paraphrase |
| `study/dossier.md` | Supporting narrative with claim identifiers | Supporting only |
| `study/gate.yaml` | Sectioned records for twenty research, eleven analysis and four presentation items | Only completed upstream sections gate a transition; check review scope and evidence freshness |
| `study/review-*.yaml` | Independent review results and closure | Failed reviews are not erased by later fixes |
| `study/commercial-system.yaml` | Arrival to expansion connections | Analysis stage |
| `study/problem-inventory.yaml`, `study/solutions.yaml` | Problem candidates and conditional builds | Analysis stage; superseded by the ranked section but kept as evidence |
| `study/analysis.yaml`, `study/analysis.md` | Analysis summary | Supporting |
| `study/board.yaml`, `study/frame-research/`, `study/frame-analysis/` | Board data and seventeen frame readings | Presentation stage |
| `vertical-research/` | `sources.yaml`, `claims.yaml`, `findings.yaml`, `competitors-long-list.yaml`, `product-gaps.yaml` | Market around the company |
| `content-analysis.yaml` | Channel grading | Section 9 |
| `demonstration/` | Synthetic technical demonstration (Secfix only) | Proves rule execution, not need |

**Master document assembly.** Section 2 from the product, pricing and company claims; section 3 from founder statements, hiring and events; section 4 from stories, review sites and the frame readings; section 5 from the competitor files and vertical research; section 6 from the posting snapshot; section 7 from the problem lenses; section 8 from the analysis stage and the fit map; section 9 from content analysis; section 10 from the gate and the assumption map; section 11 from the manifest and reviews. Every point keeps its claim identifier or link. Update the same document whenever a supporting section changes, and never create a second live copy.

## 10. Current limits

- **The method has not passed a complete prospective run.** BetterContact is the worked example and its manifest, gate and later review record disagree on completion. Do not use it as a passed reference. The older Secfix, Runware and Mudita Studios supporting studies use earlier structures; their master documents were rewritten on November 13. Freed was subsequently researched as a first pass but omitted the required study manifest and stage records, so it is not a completed prospective run.
- **Most ranked problems need private data.** Funnel counts, billing, inbound volume and churn are not public, so the commercial test cannot run without company access. The proposals say what can run on synthetic events and what proves nothing.
- **The vertical research is assistant-written** and was not independently reviewed. Sources were partly blocked: Reddit threads, G2 beyond ten reviews, Capterra, Trustpilot, earnings calls.
- **Review gates lag.** The gate for BetterContact still shows a pending review that later failed with sixteen defects; the closure pass repaired them without a new independent pass.
- **The checker cannot judge ranking quality.** Nothing automatic verifies size and impact scores. They rest on written reasons and Rahul's review.
- **Too many files.** The `-1` and `-2` pairs and one-file-per-step layout make folders hard to search. Proposed fix, pending Rahul's decision: one current file per kind (`claims.yaml`, `competitors.yaml`, `questions.yaml`) with earlier versions moved to a `history/` folder, an index file at the top of each company folder that says where to find each kind of fact, and the checker pointed at the current files. This would not lose any evidence.
- **Next methodological work:** finish the evidence and review closure, run one full prospective study with the new ranking step on a fresh company, and test the ranking against what a company says when asked.
