---
created: 2026-11-27
type: study note
project: job-hunt
status: step three of the analysis jobs plan; mapping from headings, section samples and the methodology file, not a line by line audit
---
# Where the present master document and methodology sit against the ten analysis layers

Review note, 2026-11-28: this remains a bounded historical mapping of headings and selected sections, not proof that every existing company document contains or lacks the listed content. Current execution rules and job boundaries are in `.claude/checklists/analysis-jobs.yaml`. No company master document was rewritten by the prompt review.

This is step three of `.machine/chats/2026-11-27-analysis-jobs-definitions/plan-analysis-jobs-pipeline.md`. The layers are in `Brain/MACHINE/knowledge/analysis-layers-and-frameworks.md`. Order: 1 evidence base, 2 business model, 3 money and filings, 4 audience, 5 product, 6 vertical and industry, 7 commercial system, 8 founder and team, 9 problems, 10 Rahul fit.

How it was done: I read the headings of the Partsbase, BetterContact and Clay master documents, the full text of Partsbase section 1 and BetterContact sections 2 and 3, and the whole methodology file `00_research_methodology.md`. The sections not read in full are placed by heading and by what the methodology file says each section is assembled from, so treat those rows as a first mapping to confirm.

## 1. The eleven master document sections against the layers

| Section | Main layer | Also touches | Mixed? |
| --- | --- | --- | --- |
| 1 Verdict and top three problems | 9 Problems | 10 Rahul fit (role open, remote, pay, verdict) | Yes: a summary of two layers |
| 2 Company at a glance | 2 Business model (product, pricing, customers, affiliate programme) | 3 Money (revenue, funding, headcount), 5 Product, 8 Founder and team, 1 Evidence (conflict labels) | Yes: one table holds four layers |
| 3 What they are trying to achieve | 8 Founder and team (dated statements, hiring reason) | 2 Business model (motions, events, partners) | Yes |
| 4 Customers and buying situations | 4 Audience | 7 Commercial system (buying situations, approval) | Partly |
| 5 Market and competitors | 6 Vertical and industry | 5 Product (positioning), 4 Audience (alternatives the buyer weighs) | Partly |
| 6 The role and what the employer needs | 8 Founder and team (what the hiring shows) | 10 Rahul fit (blockers, evidence about fit) | Yes |
| 7 Ranked problems and gaps | 9 Problems | Reads every other layer | No |
| 8 Conditional build proposals | 9 Problems (build design) | 10 Rahul fit (learning gaps, access levels) | Yes |
| 9 Content and channels | 7 Commercial system (arrival and channels) | 8 Founder voice, 2 Business model channels block | Partly |
| 10 Open questions and next actions | 1 Evidence base (unknowns, assumptions) | 10 Rahul fit (next actions) | Yes |
| 11 Source map and research record | 1 Evidence base | none | No |

## 2. The methodology against the layers

| Methodology part | Layer |
| --- | --- |
| Section 2 research sequence and the query library | 1 Evidence base |
| Section 3 evidence rules | 1 Evidence base |
| Section 4 problem finding, ranking and the adversarial test | 9 Problems |
| Section 5 build design and the three data access levels | 9 Problems, then 10 Rahul fit |
| Section 6 the seventeen frame models | Spread across layers (table below) |
| Section 7 content and channel grading | 7 Commercial system, 8 Founder and team |
| Section 8 competitors, product gaps and vertical research | 6 Vertical and industry, 5 Product |
| Stage 2 commercial system (arrival to expansion) | 7 Commercial system |

The fourteen problem lenses each read one or two layers: stated by the company and hiring signals read 8; measurement blind spots read 3 and 7; pricing and packaging read 2 and 5; customer words and segment mismatch read 4; channel and partner dependence read 2 and 6; competitors and substitutes read 6 and 4; category beliefs and legal and data provenance read 6; trust and proof read 5 and 1; operational fragility reads 8 and 7; missing growth loop reads 7; history reads 8 and 2.

The seventeen frames: strategy one pager (9); strengths, weaknesses, opportunities and threats (6, 9); market problem map (4, 9); customer profile (4); decision making unit (4, 7); customer journey (7); go-to-market motions (2, 7); funnel actions (7); growth loop (7); competitor table (6); competitor positioning (6, 5); pricing and value metric (2, 5); value proposition (5); problem space (9); sticky stack (4, 7); assumption map (1); validation and first test (9, 10).

## 3. Gaps

**Layers with no home in the master document**
1. **Layer 3, money and filings.** No section holds it. Figures sit in the section 2 table as labelled conflicts. There is no dated figure table, no software metrics, no filing reading, and the methodology has only the filing slots of the library.
2. **Layer 2, business model.** There is no nine-block record. Product, pricing, customers and the affiliate programme are in section 2; channels in section 9; partners only appear as a problem lens. Cost structure, key resources and key activities appear nowhere as blocks.
3. **Layer 7, commercial system.** It exists in the methodology as a stage 2 file but is not a reading section. A reader meets it only through ranked problems.

**Layers present but built differently from the new design**
4. **Layer 4, audience.** Section 4 names segments by type (agencies, software embedders, sales teams) not by job similarity. There is no job record per segment, no job graph, no forces of progress and no business job versus personal job split.
5. **Layer 5, product.** No fit table. The value proposition frame exists only in the board prompts. Product-market fit and business model fit are not reported separately from problem-solution fit.
6. **Layer 6, vertical.** Competitors and category beliefs are covered. The five force ratings and the value chain position are absent from the methodology.
7. **Layer 8, founder and team.** Founder statements are scattered across sections 3 and 6. No dated statement table.
8. **Layer 9, problems.** Covered well. The fourteen lenses are an open walk ("write every candidate"), not closed questions, which the plan wants to change.

**Mismatches between files**
9. **Answer labels.** The layers file has six answer types (observed, claimed, reported by others, inferred, not public from the sources checked, sources conflict). The master document uses four (observed, claimed, inferred, unknown) and the methodology evidence rules use seven types. One set must be chosen.
10. **Mixed sections.** Sections 2 and 6 each blend several layers in one table or list, which makes one analysis job per layer hard to place. The new document structure has to split them.
11. **Section 7 shape differs by company.** BetterContact has fifteen problems each with a block, Clay lists five and collapses the rest into "6 to 8", Partsbase lists top three in the verdict. The shape depends on the company, not on a rule.

## 4. What this means for the next step

- Layers 2, 3, 4, 5, 6 (forces), 7 and 8 need analysis jobs written from scratch or restructured; layer 9 needs its lens walk turned into closed questions; layers 1 and 10 mostly need renaming and the answer label unification.
- A Part A and Part B split already has a natural cut: sections 2 to 5, 7 and 9 are the company story; sections 1 (fit lines), 6 (fit evidence), 8 (fit) and 10 are Rahul's decisions. This is a hint for step seven, not decided.
- Rahul's new instruction (2026-11-27) groups the analysis jobs by the type of outcome each job produces, not by layer. The layers stay as the place a job reads from. His answer on whether layers stay as a second label on each job is still open.
