# Analysis layers and frameworks

For Rahul to read and study. Written 2026-11-24. This file says how the analysis of a company is built: which layers, which published framework each layer uses, and how each layer feeds the next. It follows DEC-001: every step has fixed inputs, fixed questions with closed answer sets, a named method and a fixed link to the next step.

Status: revised analysis design, 2026-11-28. The current 166 jobs and reviewed prompts live in `.claude/checklists/analysis-jobs.yaml` and `.claude/checklists/analysis-prompts.yaml`. This note explains the layers; exact execution follows the job dependencies and shared contracts. The final story structure, runtime outcome gate, research-pipeline wiring and company pilot remain unfinished.

## 1. The rule behind the layers

Research logs links and coverage through the fixed 42-slot library. Before analysis, an explicit preparation step must extract source-backed atomic claims into the claim log; a list of links alone is insufficient. Analysis follows the declared job dependencies, including same-layer inputs. Layers are labels, not rigid execution stages. Every result points to exact claims and scoped outcome items so repeated segments, roles and builds cannot be confused.

## 2. The closed answer set

These labels describe evidence provenance, not the allowed content of every answer. Inventories, records and reasoning use plain text. Classification jobs use their specific closed choices. Missing data and source conflicts are also recorded as outcome statuses, preserving the provenance of each source.

| Answer type | Meaning | Must carry |
| --- | --- | --- |
| Observed | An inspected artifact or behavior directly establishes this specific property; a promise printed on a page is still an assertion | Claim id, source, date |
| Claimed | The company or a founder says it, nothing independent confirms | Claim id, speaker |
| Reported by others | A customer, rival, review site or database says it | Claim id, speaker, their interest |
| Inferred | Worked out from other answers | The answer ids and claim ids it comes from, and the rule used |
| Not public from the sources checked | The slots were run and nothing usable came back | The slot ids and query ids that were run |
| Sources conflict | Two answers disagree | Both claim ids and what would settle it |

This is how a private startup without a 10-K stays inside the chain: the financial questions are still asked and are answered "not public from the sources checked", with the slots that were run.

## 3. The layers, in order

| Order | Layer                 | Question it answers                                                                                                          | Framework                                                                                                                       | Fed by                         | Feeds                                 |
| ----- | --------------------- | ---------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- | ------------------------------ | ------------------------------------- |
| 1     | Evidence base         | What do we actually know, and how strong is each piece?                                                                      | Workspace evidence tiers (`.claude/docs/human-truth.md`) and the claim record                                                   | The research slots             | Every layer                           |
| 2     | Business model        | How does the company make money and what does it cost to run?                                                                | Business Model Canvas                                                                                                           | Evidence base                  | Money and filings, audience, product  |
| 3     | Money and filings     | What do the numbers say, and how reliable are they?                                                                          | Financial statement analysis, with the common software metrics                                                                  | Business model, filing slots   | Problems                              |
| 4     | Audience              | Who buys, who uses, what job are they hiring (customer hires a product to solve a problem) this for, what makes them switch? | Jobs to be Done: job template, job graph, segments by job similarity | Business model, customer slots | Product, commercial system            |
| 5     | Product               | What exactly is offered, and how well does it fit the audience's job?                                                        | Value Proposition Canvas                                                                                                        | Audience, business model       | Commercial system, problems           |
| 6     | Vertical and industry | What kind of market is this, who has power in it, what does everyone assume?                                                 | Porter's five forces, Porter's value chain, and the workspace category beliefs lens                                             | Vertical slots                 | Audience, commercial system, problems |
| 7     | Commercial system     | How does a stranger become a paying, retained customer here?                                                                 | Workspace commercial sequence (arrival, trigger, first value, qualification, approval, payment, delivery, retention, expansion) | Audience, product, vertical    | Problems                              |
| 8     | Founder and team      | Who runs it, what do they say they prioritise, what does the hiring show?                                                    | Workspace dated-statement method; no published framework fits                                                                   | Founder slots, role slots      | Problems, fit                         |
| 9     | Problems              | Which problems exist, how big, how much would solving them change?                                                           | Workspace fourteen lenses, the size and impact scoring, the adversarial test                                                    | All layers above               | Build design, Rahul fit               |
| 10    | Rahul fit             | Where could Rahul's proof of work help, within his constraints?                                                              | Workspace fit map                                                                                                               | Problems                       | Board, application                    |

Where no published framework exists (evidence base, founder, commercial system, problems, fit) the file says so. These layers come from this workspace's own methodology and are labelled that way; they are not presented as industry standards.

## 4. The frameworks, one by one

### Business Model Canvas
- Source: Alexander Osterwalder and Yves Pigneur, Business Model Generation, 2010.
- Nine blocks: customer segments, value propositions, channels, customer relationships, revenue streams, key resources, key activities, key partnerships, cost structure.
- Used for: separately scoped inventories and judgments that supply each block. Evidence labels remain distinct from classification choices.
- Output: a nine-block record per distinct business model, assembled from compatible results. Platform sides and different payer arrangements remain explicit.

### Financial statement analysis and software metrics
- Source: standard financial analysis practice (income statement, balance sheet, cash flow statement), plus the usual software measures (growth, gross margin, net revenue retention, customer acquisition payback, the Rule of 40). The four statement types are checked against the SEC guide. The software measures come from vendor and finance blogs that disagree on several (for example which profit margin the Rule of 40 uses), so every figure is reported with its definition, period and source. Details: `.claude/checklists/analysis-framework-definitions.yaml`.
- Used for: revenue size and growth, revenue quality (recurring or not), margins, customer concentration, cash and runway, risk factors, who the executives are paid to satisfy.
- Input: the filing slots of the library and `Brain/MACHINE/knowledge/public-filings-study-guide.md`.
- Output: a dated figure table, each figure with entity, definition, period, filing date and currency.

### Jobs to be Done: job template, job graph and segments by job similarity
- Source: Ivan Zamesin's video "So you think you know Jobs To Be Done?" (Advanced Jobs to be Done). One practitioner's method, tier claimed. The concept itself was developed by several thinkers (Ulwick, Pedi, Moesta, Nitterhouse) and popularized by Christensen and Ulwick, as Value Proposition Design states on its page 40 (footnote). Details and page references: `.claude/checklists/analysis-framework-definitions.yaml`.
- Job template: when (context, trigger, negative emotions, consideration set), I want to (expected outcome, success criteria), in order to (the higher level jobs), and I want to feel (positive emotions). Success criteria are the most important part because they say what value must be created.
- Job graph: chains and hierarchies of jobs. The higher level job is done when the last job in the chain is done. Different segments have different job graphs.
- Segments: customers grouped by similarity of jobs, not by demographics. The ideal customer profile is not used (decided 2026-11-27). The Business Model Canvas tests for a separate segment still apply: distinct needs, different channels, different relationships, different profitability, willingness to pay for different aspects.
- Job types (Value Proposition Design, page 40): functional, social, personal or emotional, and supporting jobs as buyer, cocreator and transferrer of value. For business buyers the video adds a business job and a personal job.
- Forces of progress (Moesta and Spiek, tier claimed, source jobstobedone.org/the-four-forces): push of the situation, pull of the new solution, anxiety of the new solution, habit of the present. The model describes switching through the balance of push, pull, anxiety and habit. This is not a numerical conversion predictor. Direct public customer statements retain their provenance; our reconstruction remains inferred, with missing motivation left unknown.
- Output: one job record per job type per segment, with the job graph and the forces where inferable.

### Value Proposition Canvas
- Source: Alexander Osterwalder, Yves Pigneur and others, Value Proposition Design, 2014.
- Two sides. Customer profile: jobs, pains, gains. Value map: products and services, pain relievers, gain creators. Fit means a pain reliever or gain creator matches a job, pain or gain important to the customer. The book defines three kinds of fit (pages 76 and 77): problem-solution fit (on paper), product-market fit (in the market) and business model fit (in the bank).
- Used for: testing the product against the audience layer. A pain with no reliever is a candidate problem; a reliever with no pain is a claim to doubt. The book adds that a value proposition need not answer every pain, only the ones that matter, in particular extreme pains. This layer reports problem-solution fit; product-market fit and business model fit are reported separately with their evidence, or as not public.
- Output: a fit table, each row a pain or gain with the feature that answers it and the evidence.

### Porter's five forces and value chain
- Source: Michael Porter, 1979 (five forces) and 1985 (value chain), read through the Harvard Business School Institute for Strategy and Competitiveness pages (both opened in full). The original articles and book were not opened. The activity lists have secondary-source corroboration recorded in the definitions sheet; the original book was not independently opened during this review.
- Five forces: rivalry among competitors, threat of new entrants, threat of substitutes, bargaining power of buyers, bargaining power of suppliers.
- Value chain: the activities from inputs to the customer, and where the company sits in them.
- Used for: how hard the market is, where power sits, who else could capture the profit.
- Added from the workspace: category beliefs (recurring assumptions within a stated source sample and observations that could contradict them), from the vertical research steps.
- Output: one rating per force with the claims behind it, a value chain position, and a list of category beliefs.

### Commercial system, fourteen lenses, scoring and adversarial test
- Source: this workspace (`Work/job-hunt/master_docs/00_research_methodology.md`, sections 2 and 4).
- These methods are workspace designs. The revised prompts specify evidence tests per lens, concrete size and impact anchors, rival explanations and disproof. Missing publicity alone is a research gap. All candidates remain visible, including rejected and unscored problems.

### Founder and team
- No published framework fits. The method is the workspace one: dated, attributed leader statements, with short exact excerpts or clearly labelled paraphrases. Open roles show advertised responsibilities; they do not establish missing ownership or internal failure.
- Separate prompts inventory leaders, statements, priorities, roles and dated events. A consistency check against public numbers does not prove motive or causality.

## 5. How the layers become one picture

1. The evidence base is built first and never edited by later layers.
2. Business model, then money, audience, product: the company and its customers in one chain.
3. Vertical evidence provides industry context. A company may perform differently from an industry pattern; that difference is not automatically a source conflict. Compare definitions and scope before judging inconsistency.
4. The commercial system joins audience, product and vertical into one flow, each connection with actor, input, action, owner, rule, tool, output and answer type.
5. The problems layer reads only answers from layers 1 to 8. Each problem names the layer answers it comes from.
6. The final understanding is the problems layer plus the nine-block business model, the fit table, the force ratings and the figure table, all in one place with claim ids.

## 6. What this file does not settle

- Final empirical validation of the revised prompts on a company Rahul chooses.
- Automatic integration of the explicit claims-preparation contract into the research pipeline.
- How the master document structure changes once filings are in.
- Re-running the earlier studies under one method (DEC-001).
