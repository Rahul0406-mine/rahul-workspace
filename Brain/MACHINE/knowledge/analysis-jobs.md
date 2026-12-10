---
type: study note
project: job-hunt
status: corrected design; company pilot and final story structure pending
---
# Analysis jobs list

166 jobs, 14 assemblies, 3 personal chains. Generated from `.claude/checklists/analysis-jobs.yaml`.

Each job produces one usable outcome. An inventory may contain related records and evidence. A separate decision or test gets its own job. Prompt source files live in `.claude/checklists/analysis-prompts-parts/`; the compiled library is `.claude/checklists/analysis-prompts.yaml`.

These are reviewed instructions, not proven company results. The old company-analysis pipeline has not yet been replaced. The analysis outcome gate, final story structure and company pilot remain unfinished.

## How the parts connect

**Before analysis.** Prepare the claim log and research coverage from the completed research sources, preserving quotations, dates, source provenance and access limits. A missing log blocks execution; no prompt invents it.

**Readiness.** needs names data dependencies, not chronological customer steps. A typed missing-data outcome can satisfy completion but cannot support an affirmative conclusion.

**Item identity.** Every run has company, study version, job, item key and scope keys. Every output item has a stable item_key. References include job, run item and result item; job name alone is insufficient for repeated outcomes.

**Candidate segments.** Before final-segments-decided, segment means a candidate use case with one core job. Company labels remain source labels. Buyer roles, success criteria and context are attached to that use case.

**Final segments.** After final-segments-decided, select outcomes for all candidate use cases mapped to the final segment, retaining role and context differences. An unresolved candidate stays provisional. Never copy a merged record by changing only its name.

**Enumeration.** Pairs are unordered distinct candidate pairs within the same business model. Pain, gain and responsibility items retain segment and role parents. Proposed build items are created only by build-intervention-proposed and retain their problem parent.

**Multi sided models.** Keep platform sides and distinct business models separate. Shared jobs do not authorize merging payer, user and supplier sides into one customer segment.

**Customer job graph.** Logical purpose links are different from chronological buying stages. Business and personal branches may coexist; no fabricated total order.

**Research return.** When evidence needed for a consequential conclusion is absent or stale, emit a concrete research request and invalidate affected downstream outcomes after new evidence. Do not browse silently inside analysis.

**Assembly limit.** Assemblies only collect or deterministically sort finished outcomes. The company-story-part-a assembly supplies the fixed company-story.yaml sections; separate narrative synthesis cannot introduce new facts or decisions.

## Three personal chains

| Goal | End outcome | Upstream jobs |
| --- | --- | --- |
| Should I apply to this role at this company? | apply decision made | 17 |
| Which problem should I build proof of work for, and what exactly? | proof of work picked | 128 |
| Do I understand this company well enough to write about it? | company story part a | 107 |

## Evidence base

The research stage is finished and every logged claim has a number, a link and a date.

### Claim answer types

When research has logged claims from many sources, I want to give every claim one answer type, so I can know how strong each piece is before any layer uses it.

Runs for: one business model.

Needs: prepared raw claim log and research coverage.

Success:

- Every raw claim is classified by what its evidence establishes; opening a page never verifies its performance assertions.
### Claim speaker interests

When a claim comes from a customer, a rival or a review site, I want to name who is speaking and what they gain, so I can weigh the claim by their interest.

Runs for: one business model.

Needs: claim answer types.

Success:

- Original speaker, publisher, documented interest and unknown interest remain distinct; company claims are included.
### Claim conflicts listed

When two sources give different facts about the same thing, I want to list both side by side, so I can settle or keep visible every disagreement before it reaches the story.

Runs for: one business model.

Needs: claim answer types.

Success:

- each pair names both claim numbers and what would settle it
- no pair is silently resolved
### Unknowns listed

When some information slots come back empty, I want to list each with the queries that were run, so I can tell not public apart from not searched.

Runs for: one business model.

Needs: claim answer types.

Success:

- Every applicable research slot has a coverage state, query references and access limits; not applicable and not searched are distinct.

## Business model

Evidence base is done. Source is the company's own pages and logged claims.

### Company one sentence

When I start reading a new company, I want to say in one sentence what it sells and to whom, so I can give every later job the same starting point.

Runs for: one business model.

Needs: claim answer types.

Success:

- At most 30 words; every factual proposition has evidence and its original provenance; no promotional claim becomes fact.
### Customer segments named

When company and customer evidence name groups or use cases, I want to inventory candidate customer job groups, so I can test their boundaries before calling them final segments.

Runs for: one business model.

Needs: claim answer types.

Success:

- Candidates retain source wording, customer role and provisional core job; demographics are descriptive only.
- A company label containing different jobs is represented by separate candidate use cases with stable names.
### Value propositions listed

When I read what the company says it delivers, I want to list each promise it makes, so I can test every promise against evidence later.

Runs for: one business model.

Needs: claim answer types.

Success:

- each proposition is a quoted or near quoted company statement
- each is tied to the segment it speaks to or the words not stated
### Channels listed

When I look at how customers find and reach the company, I want to list every channel it uses, so I can see how customers meet it.

Runs for: one business model.

Needs: claim answer types.

Success:

- each channel names where it is observed
- owned and partner channels are marked
### Channel phases covered

When I hold the list of channels, I want to mark which of awareness, evaluation, purchase, delivery and after sales each one covers, so I can find phases where the company has no visible channel.

Runs for: channel.

Needs: channels listed.

Success:

- Every phase is checked for this channel; unsupported phases are not shown, not declared absent from the business.
### Customer relationships described

When candidate customer interactions are documented, I want to inventory supported relationship types, so I can compare how each customer group is served.

Runs for: candidate segment.

Needs: customer segments named.

Success:

- One relationship inventory per candidate segment; all supported types retained; no inferred cost or stickiness.
### Revenue streams listed

When I read the company's pricing and product pages, I want to list every way it earns money, so I can tell what customers actually pay for.

Runs for: one business model.

Needs: claim answer types.

Success:

- each stream names who pays and for what
- a stream seen only in a competitor's description is not listed
### Price points recorded

When a revenue stream shows a public price, I want to record the amount, billing unit and date, so I can compare it over time and against rivals.

Runs for: revenue stream.

Needs: revenue streams listed.

Success:

- Every dated price observation preserves billing and quantity conditions; contact sales is copied only when explicitly stated.
### Pricing mechanism named

When a revenue stream has pricing evidence, I want to inventory its pricing mechanisms, so I can understand which variables determine what buyers pay.

Runs for: revenue stream.

Needs: revenue streams listed, price points recorded.

Success:

- Every evidenced mechanism is retained for the stream; contact sales alone is not negotiation.
### Key resources listed

When I know the promises, channels and revenue streams, I want to list the resources the model cannot run without, so I can see what a rival or a build would have to match.

Runs for: one business model.

Needs: value propositions listed, channels listed, revenue streams listed.

Success:

- each resource is tagged physical, intellectual, human or financial
- each ties to a value proposition, channel, relationship or revenue stream
### Key activities listed

When I know the promises, channels and revenue streams, I want to list the activities the company must do every day to deliver, so I can see where the work and the risk sit.

Runs for: one business model.

Needs: value propositions listed, channels listed, revenue streams listed.

Success:

- each activity ties to a value proposition, channel, relationship or revenue stream
### Key partners listed

When I read integrations, partner pages and customer stories, I want to list the partners and suppliers the model depends on, so I can see which parts the company does not control.

Runs for: one business model.

Needs: claim answer types.

Success:

- each partner names what it provides and the source of the claim
- partners named only on the partner's own page are tagged reported by others
### Cost drivers listed

When I know the resources, activities and partners, I want to list the biggest costs of running the model, so I can know where the money goes before any figure exists.

Runs for: one business model.

Needs: key resources listed, key activities listed, key partners listed.

Success:

- each cost ties to a key resource, activity or partner
- an unseen cost is tagged not public, not guessed
### Cost orientation judged

When I know the cost drivers and the promises, I want to judge whether cost or value drives the model, so I can understand what shapes the company's choices.

Runs for: one business model.

Needs: cost drivers listed, value propositions listed.

Success:

- one choice with the cost and proposition claims behind it

Allowed choices: cost-driven, value-driven, mixed, not enough evidence.

## Money and filings

Business model is done. Filing slots of the research library have been run, even if empty.

### Filings available listed

When the filing slots of the research have run, I want to list which filings and registers exist, so I can know which money jobs can use primary sources.

Runs for: one business model.

Needs: unknowns listed.

Success:

- each filing names type, country or register, period and link
- none found lists the slots and queries run
### Funding history recorded

When I look at how much money the company has raised, I want to record each round with date, amount and investor, so I can see who backs it and how much.

Runs for: one business model.

Needs: claim answer types.

Success:

- each round has date, amount, currency and a source
- database figures are tagged reported by others
### Revenue figure recorded

When filings or statements give revenue, I want to inventory comparable dated revenue observations, so I can state current scale and supply valid inputs for growth.

Runs for: one business model.

Needs: filings available listed, claim conflicts listed.

Success:

- Every observation has value, unit, currency, period, entity scope, metric definition and source; latest and earlier comparable periods retained.
### Revenue growth calculated

When I hold two dated revenue figures with the same definition, I want to calculate the growth between them, so I can know whether the company is growing and how fast.

Runs for: one business model.

Needs: revenue figure recorded.

Success:

- both figures and periods named
- same definition on both sides, or not calculated
### Recurring revenue share stated

When I know the revenue streams and the revenue figure, I want to state the share of revenue that recurs, so I can judge the quality of the revenue.

Runs for: one business model.

Needs: revenue streams listed, revenue figure recorded.

Success:

- share with definition of recurring used
- or not public
### Gross margin calculated

When a source gives revenue and cost of revenue, I want to calculate gross margin, so I can see how much each sale leaves after delivery costs.

Runs for: one business model.

Needs: revenue figure recorded.

Success:

- formula (revenue minus cost of revenue) divided by revenue shown with both inputs
- or not public
### Net revenue retention stated

When the company or a filing reports net revenue retention, I want to record it with its period, so I can see whether existing customers spend more or less over time.

Runs for: one business model.

Needs: claim answer types.

Success:

- figure with period and who reported it
- or not public
### Acquisition payback calculated

When I know gross margin and what winning a customer costs, I want to calculate the payback time, so I can see how long a new customer takes to repay its cost.

Runs for: one business model.

Needs: gross margin calculated.

Success:

- version of the formula named
- or not public
### Rule of forty calculated

When I know growth and a profit margin, I want to calculate the Rule of 40 and name the profit measure used, so I can compare growth against profit on one line.

Runs for: one business model.

Needs: revenue growth calculated.

Success:

- growth and profit margin each named with period
- or not public
### Customer count recorded

When the company or others report how many customers it has, I want to record the count with its date and what it counts, so I can see how many customers the revenue is spread over.

Runs for: one business model.

Needs: claim answer types.

Success:

- count, date, who said it, and whether it counts paying accounts or sign ups
### Customer concentration stated

When a source reports a customer concentration measure, I want to record that measure with its definition, so I can assess dependence without guessing from logos.

Runs for: one business model.

Needs: customer count recorded, revenue figure recorded.

Success:

- One concentration measure has its population, denominator and period; other stated measures remain source context.
### Cash and runway estimated

When dated cash and net cash use are available, I want to estimate remaining runway, so I can describe the financing risk with its assumptions.

Runs for: one business model.

Needs: cash balance recorded.

Success:

- Only stated available cash and compatible net cash use produce runway; funding raised never substitutes for cash.
- Nonpositive burn, stale cash or missing inputs produce a named limit rather than a numeric runway.
### Headcount trend recorded

When profile sites and the company show team size, I want to record the headcount at two or more dates, so I can see whether the company hires faster than it earns.

Runs for: one business model.

Needs: claim answer types.

Success:

- each count has date and source
- profile site counts are tagged reported by others
### Revenue per employee calculated

When I know revenue and headcount for the same period, I want to calculate revenue per employee, so I can judge how lean the company runs.

Runs for: one business model.

Needs: revenue figure recorded, headcount trend recorded.

Success:

- revenue and headcount from the same period or the gap stated
### Risk factors listed

When a filing exists, I want to list the risks the company itself writes down, so I can see what it admits could hurt it.

Runs for: one business model.

Needs: filings available listed.

Success:

- Every risk preserves conditional versus occurred status; empty results name actual coverage even when filings exist.
### Executive pay basis stated

When a filing describes executive pay, I want to state what the executives are paid to achieve, so I can see which numbers the leaders are rewarded for.

Runs for: one business model.

Needs: filings available listed.

Success:

- measure named with the filing it comes from
- or not public
### Cash balance recorded

When a dated source reports available cash, I want to record that cash balance, so I can calculate runway without mistaking funding raised for money remaining.

Runs for: one business model.

Needs: filings available listed, claim conflicts listed.

Success:

- The one named outcome is supported by scoped evidence; missing inputs remain explicit.

## Audience

Business model is done. One segment at a time unless a job says otherwise.

### Buyer roles listed

When I look at how a purchase happens in this company's segments, I want to list who uses, recommends, approves and pays, so I can know whose job the product must serve in a deal.

Runs for: candidate segment.

Needs: customer segments named.

Success:

- each role names a job title or the words not stated
- roles tied to a source
### Segment business job

When I look at one customer segment and the promises made to it, I want to state the core business job it hires the product for, so I can know what outcome the segment's company needs.

Runs for: candidate segment.

Needs: customer segments named, value propositions listed.

Success:

- One core customer outcome per candidate use case, with context and higher purpose; additional core jobs return as new candidate use cases.
### Segment personal job

When I look at a buyer inside a segment, I want to state their personal job, such as job security, recognition or avoiding blame, so I can see what the person gains or avoids by buying.

Runs for: candidate segment and buyer role.

Needs: buyer roles listed, segment business job.

Success:

- Personal job is supported or explicitly unknown; inferred motives require premises and human evidence type.
### Segment social job

When a segment buys and uses the product, I want to state how it wants to be seen by others, so I can see status or trust reasons beside the functional job.

Runs for: candidate segment.

Needs: segment business job.

Success:

- one statement or the words none found
- tagged inferred unless quoted
### Segment context described

When the segment's job arises, I want to describe the situation in plain facts such as team size, tools in use and constraints, so I can separate customers who share a situation from customers who only share a label.

Runs for: candidate segment.

Needs: segment business job.

Success:

- situation in plain facts: team size, tools in use, stage, constraint
- each fact traces to a claim or is tagged inferred
### Segment trigger named

When I look at one segment, I want to name the event that makes it start looking for a solution, so I can know when and where the company can be found.

Runs for: candidate segment.

Needs: segment context described.

Success:

- Trigger is an event starting action; supported variants remain visible and are distinct from awareness and context.
### Segment negative emotions

When the segment's job is not yet done, I want to list the negative feelings it has, so I can see the pain the product is bought to remove.

Runs for: candidate segment.

Needs: segment context described.

Success:

- each feeling quoted or tagged inferred
### Segment consideration set

When the trigger fires for a segment, I want to list the ways it already knows to get the job done, including doing nothing and doing it by hand, so I can know the real competitors.

Runs for: candidate segment.

Needs: segment trigger named, segment context described.

Success:

- Actual considered alternatives and analyst-proposed options are separated; no tool or non-tool category is filled without evidence.
### Segment success criteria

When I look at the segment's job, I want to state its measurable success criteria with a direction and a level, so I can know what value the product must create to win.

Runs for: candidate segment.

Needs: segment business job.

Success:

- Direction, measure and source are explicit; numerical target and priority remain not stated unless supported.
### Segment higher level jobs

When I know the segment's business and personal jobs, I want to state the higher jobs they serve, so I can see what the segment is really trying to achieve.

Runs for: candidate segment.

Needs: segment business job, segment personal job.

Success:

- Supported purpose links preserve parallel branches and stop where evidence stops.
### Segment positive emotions

When the segment's job is done well, I want to list how it wants to feel, so I can see the feeling the buyer is buying.

Runs for: candidate segment.

Needs: segment success criteria.

Success:

- each feeling quoted or tagged inferred
### Segment job chain ordered

When customer jobs and higher purposes are supported, I want to map their purpose links, so I can see how customer progress connects without inventing a linear chain.

Runs for: candidate segment.

Needs: segment business job, segment personal job, segment higher level jobs.

Success:

- Each directed job link states how lower job serves higher job; business and personal branches are not forced into one sequence.
### Segment buyer supporting job

When a segment decides to buy, I want to state the steps of comparing, deciding and buying, so I can see the effort the buyer spends before value arrives.

Runs for: candidate segment.

Needs: segment consideration set, buyer roles listed.

Success:

- Only supported buying jobs are included; optional paths and missing stages remain visible.
### Segment cocreator supporting job

When a segment starts using the product, I want to state what the customer must contribute, such as data, setup and training, so I can see the work the customer does to get value.

Runs for: candidate segment.

Needs: segment business job, value propositions listed.

Success:

- each contribution named or the words none found
### Segment transferrer supporting job

When a segment stops using the product or moves on, I want to state what happens to it, so I can see the cost of leaving, which sets lock in.

Runs for: candidate segment.

Needs: segment business job.

Success:

- export, cancel and migrate steps named or the words not public
### Segment push stated

When I know a segment's trigger and negative feelings, I want to state the push of its present situation, so I can see why it moves at all.

Runs for: candidate segment.

Needs: segment negative emotions, segment trigger named.

Success:

- Demand hypothesis cites exact premises and preserves direct statements versus analytical interpretation.
### Segment pull stated

When I know a segment's success criteria and the company's promises, I want to state the pull of the new solution, so I can see what the product offers that the habit does not.

Runs for: candidate segment.

Needs: segment success criteria, value propositions listed.

Success:

- Buyer attraction, vendor promise and observed choice are kept separate.
### Segment anxiety stated

When I know what a segment must contribute and what leaving costs, I want to state its anxiety about the new solution, so I can see what could stop it from buying.

Runs for: candidate segment.

Needs: segment cocreator supporting job, segment transferrer supporting job.

Success:

- Concern is stated or a bounded inference from specific evidence; effort alone does not prove fear.
### Segment habit stated

When I know a segment's present ways of doing the job, I want to state the habit that holds it in place, so I can see what the product has to out pull.

Runs for: candidate segment.

Needs: segment consideration set.

Success:

- Persistence or inertia has evidence or is explicitly hypothetical; a listed alternative alone does not establish habit.
### Segment switching balance judged

When I hold the four forces of a segment, I want to judge whether push plus pull outweighs anxiety plus habit, so I can know whether the segment will switch.

Runs for: candidate segment.

Needs: segment push stated, segment pull stated, segment anxiety stated, segment habit stated.

Success:

- one choice with the four forces named

Allowed choices: switches easily, switches with effort, unlikely to switch, not enough evidence.
### Segment needs distinct tested

When I compare two segments, I want to test whether they need different offers, so I can keep a segment separate only when its need differs.

Runs for: pair of candidate segments.

Needs: segment business job, segment success criteria.

Success:

- yes, no or unknown per pair with claim numbers
### Segment channels differ tested

When I compare two segments, I want to test whether they are reached through different channels, so I can split segments that need different ways in.

Runs for: pair of candidate segments.

Needs: channels listed, segment trigger named, channel phases covered.

Success:

- yes, no or unknown per pair with claim numbers
### Segment relationships differ tested

When I compare two segments, I want to test whether they need different relationships, so I can split segments that expect different contact.

Runs for: pair of candidate segments.

Needs: customer relationships described.

Success:

- yes, no or unknown per pair with claim numbers
### Segment profitability differs tested

When I compare two segments, I want to test whether they earn the company different margins, so I can split segments that differ in profit.

Runs for: pair of candidate segments.

Needs: revenue streams listed, cost drivers listed.

Success:

- yes, no or unknown per pair with claim numbers
### Segment willingness to pay differs tested

When I compare two segments, I want to test whether they will pay for different parts of the offer, so I can split segments that value different parts.

Runs for: pair of candidate segments.

Needs: price points recorded, segment success criteria, revenue streams listed.

Success:

- yes, no or unknown per pair with claim numbers
### Segment job similarity judged

When I compare the job maps and success criteria of two candidate segments, I want to judge how similar their jobs are, so I can merge segments that do the same job and keep the others apart.

Runs for: pair of candidate segments.

Needs: segment job chain ordered, segment success criteria.

Success:

- one choice per pair naming both candidates' core jobs and criteria

Allowed choices: same job, similar job, different job, not enough evidence.
### Final segments decided

When the similarity judgments and the five tests are done, I want to decide the final segment list, so I can give every later layer one agreed set of segments.

Runs for: one business model.

Needs: segment job similarity judged, segment needs distinct tested, segment channels differ tested, segment relationships differ tested, segment profitability differs tested, segment willingness to pay differs tested.

Success:

- Every candidate maps to a final segment or a provisional unresolved group.
- Merge only with supported job and criteria compatibility; all pairs within a merged group are checked; five tests qualify boundaries without a numerical vote.

## Product

Audience jobs for the segment are done.

### Products and services listed

When I read the product pages, documentation and screens, I want to list each product, service and feature, so I can know exactly what is on offer and not only what is promised.

Runs for: one business model.

Needs: value propositions listed.

Success:

- Offer inventory distinguishes shipped, announced, optional and proposed items with source provenance.
### Segment pains listed

When I know a segment's job and feelings, I want to list the pains it has while doing the job, so I can know what hurts, the first half of fit.

Runs for: final segment.

Needs: segment business job, segment negative emotions, final segments decided.

Success:

- each pain is a bad outcome, obstacle or risk
- tagged inferred unless a customer said it
### Segment gains listed

When I know a segment's success criteria and wished feelings, I want to list the gains it wants, so I can know what delight looks like, the other half of fit.

Runs for: final segment.

Needs: segment success criteria, segment positive emotions, final segments decided.

Success:

- each gain is a benefit, saving or wish
- tagged inferred unless a customer said it
### Segment pains ranked

When I hold a segment's pains, I want to rank them from extreme to moderate, so I can point the fit test at the pains that matter.

Runs for: final segment.

Needs: segment pains listed, final segments decided.

Success:

- Workspace severity and frequency anchors are applied only with support; unknown factors stay unscored and no automatic extreme label is imposed.
### Segment gains ranked

When I hold a segment's gains, I want to rank them from essential to nice to have, so I can point the fit test at the gains that matter.

Runs for: final segment.

Needs: segment gains listed, final segments decided.

Success:

- Importance follows customer criterion evidence with explicit anchors; missing importance stays unscored.
### Pain relievers listed

When I know the products and features, I want to list what each does to relieve a pain, so I can see what the company claims it removes.

Runs for: one business model.

Needs: products and services listed.

Success:

- each reliever ties to a product or feature
- tagged claimed unless observed in the product
### Gain creators listed

When I know the products and features, I want to list what each does to create a gain, so I can see what the company claims it adds.

Runs for: one business model.

Needs: products and services listed.

Success:

- each creator ties to a product or feature
- tagged claimed unless observed in the product
### Pain matched to reliever

When I hold one pain next to the product's relievers, I want to find the reliever that answers it or see that none does, so I can spot what the product leaves open.

Runs for: pain.

Needs: segment pains ranked, pain relievers listed.

Success:

- Primary match uses a scoped reliever item key, none after comparison or not enough evidence; coverage limits and ties are explicit.

Allowed choices: item keys from pain relievers listed, plus none, not enough evidence.
### Gain matched to creator

When I hold one gain next to the product's creators, I want to find the creator that delivers it or see that none does, so I can spot what the product leaves out.

Runs for: gain.

Needs: segment gains ranked, gain creators listed.

Success:

- Primary match uses a scoped creator item key, none after comparison or not enough evidence; coverage limits and ties are explicit.

Allowed choices: item keys from gain creators listed, plus none, not enough evidence.
### Problem solution fit judged

When every pain and gain of a segment is matched or left open, I want to judge problem solution fit, so I can know whether the paper promise matches what the segment cares about.

Runs for: final segment.

Needs: pain matched to reliever, gain matched to creator, segment pains ranked, segment gains ranked, final segments decided.

Success:

- On-paper fit follows supported priority needs, mechanism coverage and residual gaps, never a count-only threshold.

Allowed choices: strong, partial, weak, not enough evidence.
### Product market fit evidence listed

When I look for proof that a segment uses and keeps the product, I want to list the public evidence, so I can see whether the promise holds in the market.

Runs for: final segment.

Needs: final segments decided, customer count recorded.

Success:

- each item is a customer count, review, case study or usage figure with source and date
- company chosen case studies tagged claimed
### Business model fit evidence listed

When I look at margin, payback and growth figures, I want to list the evidence that the product earns more than it costs to deliver, so I can see whether the model works in the bank.

Runs for: one business model.

Needs: gross margin calculated, acquisition payback calculated, revenue growth calculated.

Success:

- each item is a margin, profit, payback or growth figure with source
- or not public
### Product kills a job tested

When I hold a segment's job chain and the product, I want to test whether the product removes a job from the chain, so I can find value created by making a step unnecessary.

Runs for: final segment.

Needs: segment job chain ordered, products and services listed, final segments decided.

Success:

- yes, no or unknown with the job named and the claim behind it
### Product shrinks gap tested

When I hold a segment's success criteria and the product, I want to test whether the product makes the job cheaper, faster or easier against them, so I can find value created by closing the gap.

Runs for: final segment.

Needs: segment success criteria, products and services listed, final segments decided.

Success:

- Direction and compared performance have evidence; unstated target is not invented and progress is distinct from reaching target.
### Product performs more jobs tested

When I hold a segment's present ways and the product, I want to test whether one product replaces several tools, so I can find value created by doing more jobs with one solution.

Runs for: final segment.

Needs: segment consideration set, products and services listed, final segments decided.

Success:

- Distinct customer jobs and actual coverage are identified; more features or tools alone do not establish more jobs served.
### Product climbs a level tested

When I hold a segment's job chain and its alternatives, I want to test whether the product serves a higher job than they do, so I can find value created by moving up the chain.

Runs for: final segment.

Needs: segment job chain ordered, segment consideration set, final segments decided.

Success:

- yes, no or unknown with the higher job named
### Company difference stated

When I know what segments consider instead and what the product does better, I want to state in one sentence the one thing the company does that its alternatives do not, so I can give the story a single reason this company is worth writing about.

Runs for: one business model.

Needs: segment consideration set, product performs more jobs tested, product shrinks gap tested, competitors listed, competitor positioning recorded.

Success:

- At most 30 words about an actual scoped alternative; no unsupported exclusivity or upgrade of assertions.

## Vertical and industry

Vertical slots of the research library have been run.

### Category named

When I know what the company sells and its final segments, I want to name the one category it competes in, so I can fix the market every force rating is about.

Runs for: one business model.

Needs: company one sentence, final segments decided.

Success:

- At most 30 words for a bounded working category; company-only label remains attributed and provisional.
### Competitors listed

When I know the category and what segments consider instead, I want to list the companies selling the same job to the same segment, so I can know who the buyer compares against.

Runs for: one business model.

Needs: category named, segment consideration set.

Success:

- each competitor names the segment it shares
- found by two or more independent sources or tagged single source
### Substitutes listed

When I know the category and what segments consider instead, I want to list the other ways buyers meet the same need, such as building it themselves or doing nothing, so I can see threats from outside the category.

Runs for: one business model.

Needs: category named, segment consideration set.

Success:

- Each alternative names underlying progress and evidence; analytical possibilities remain hypothetical.
### Entry barriers listed

When I know the category and the key resources, I want to list what stops a new company from entering, so I can rate how easily rivals can appear.

Runs for: one business model.

Needs: category named, key resources listed.

Success:

- each barrier names its kind (scale, brand, distribution, switching cost, data, rules)
- tagged inferred unless a source states it
### Suppliers listed

When I know the category and the partners, I want to list the suppliers the whole category depends on, so I can see who holds power over its inputs.

Runs for: one business model.

Needs: category named, key partners listed.

Success:

- Supplier groups and company vendors are distinguished; concentration requires actual market evidence.
### Rivalry rated

When I know the competitors and the market growth, I want to rate the rivalry among them, so I can know how hard the market fights over price and customers.

Runs for: one business model.

Needs: competitors listed, revenue growth calculated.

Success:

- Rating uses industry-scoped factors and explicit workspace anchors; company growth never substitutes for industry growth.
### New entrant threat rated

When I hold the list of entry barriers, I want to rate the threat of new entrants, so I can know how easily the market can be copied.

Runs for: one business model.

Needs: entry barriers listed.

Success:

- Rating states entrant capability, barrier mechanism and material missing evidence.
### Substitute threat rated

When I know the substitutes and the habits that hold buyers, I want to rate the threat of substitutes, so I can know how easily buyers could leave the category.

Runs for: one business model.

Needs: substitutes listed, segment habit stated.

Success:

- Rating compares scoped substitute price-performance and switching effort, or remains insufficient evidence.
### Buyer power rated

When I know buyer concentration, switching ease and prices, I want to rate the bargaining power of buyers, so I can know whether buyers set the price.

Runs for: one business model.

Needs: customer concentration stated, segment switching balance judged, price points recorded.

Success:

- Rating names relative buyer strength and actual alternatives, with uncertainty in material factors.
### Supplier power rated

When I hold the list of suppliers, I want to rate the bargaining power of suppliers, so I can know whether they can raise the company's costs.

Runs for: one business model.

Needs: suppliers listed.

Success:

- Rating names input criticality, supply concentration and switching alternatives, or insufficient evidence.
### Value chain activities mapped

When I know the key activities and partners, I want to map which value chain activities the company does itself and which it buys, so I can see where it sits in the chain and who captures the rest of the margin.

Runs for: one business model.

Needs: key activities listed, key partners listed.

Success:

- All nine activities have own, bought, mixed or not visible status; software adaptation is labelled workspace interpretation.
### Competitor positioning recorded

When I read one competitor's own pages, I want to record how it states its position and target buyer, so I can see how the company's position differs.

Runs for: competitor.

Needs: competitors listed.

Success:

- quoted tagline and target buyer from the competitor's own page with date
### Competitor prices recorded

When one competitor shows public prices, I want to record them like the company's own, so I can place the company's price against the market.

Runs for: competitor.

Needs: competitors listed.

Success:

- Price records preserve conditions; contact sales requires those actual words, not missing content.
### Market size claims listed

When people state how large the category is, I want to list each figure with who said it and why, so I can see how big the market is claimed to be and by whom.

Runs for: one business model.

Needs: category named.

Success:

- each figure has who said it, their interest, definition and year
- conflicting figures are all kept
### Category beliefs listed

When competitor and buyer evidence repeat an assumption, I want to inventory recurring category beliefs, so I can test them without claiming every market participant agrees.

Runs for: one business model.

Needs: competitors listed, competitor positioning recorded.

Success:

- Recurring assumption is supported within a stated independent source sample; no universal consensus claim.
### Category belief falsifier stated

When I hold one category belief, I want to state what would make it false, so I can turn the belief into something that can be tested.

Runs for: belief.

Needs: category beliefs listed.

Success:

- one observable event or number per belief

## Commercial system

Audience, product and vertical jobs are done.

### Arrival step described

When I look at how a stranger first reaches the company, I want to describe the arrival step with its actor, input, action, owner, rule, tool and output, so I can see where attention comes from.

Runs for: final segment.

Needs: channels listed, segment trigger named, final segments decided.

Success:

- step record has actor, input, action, owner, rule, tool and output, each observed, inferred or unknown
### Trigger step described

When a buyer's trigger fires, I want to describe what the company puts in front of the buyer at that moment, so I can see whether it is present when buying starts.

Runs for: final segment.

Needs: arrival step described, segment trigger named, final segments decided.

Success:

- same step record fields
- compared against the segment trigger
### First value step described

When a buyer first uses the product, I want to describe how and when it gets value, so I can see how fast a stranger reaches proof.

Runs for: final segment.

Needs: trigger step described, products and services listed, final segments decided.

Success:

- same step record fields
- time to first value stated or unknown
### Qualification step described

When a lead reaches the company, I want to describe how it decides whether the lead is worth selling to, so I can see who is welcomed, who is filtered out and by whom.

Runs for: final segment.

Needs: first value step described, buyer roles listed, final segments decided.

Success:

- same step record fields
- the rule used is quoted or unknown
### Approval step described

When a buyer wants to purchase, I want to describe who must approve and how, so I can see how many people stand between interest and payment.

Runs for: final segment.

Needs: qualification step described, buyer roles listed, final segments decided.

Success:

- same step record fields
- roles taken from buyer-roles-listed
### Payment step described

When a buyer says yes, I want to describe how it pays, so I can see the friction between yes and money.

Runs for: final segment.

Needs: approval step described, pricing mechanism named, final segments decided.

Success:

- same step record fields
- payment method, billing unit and contract form stated or unknown
### Delivery step described

When payment is done, I want to describe how the product is delivered and set up, so I can see the effort between payment and use.

Runs for: final segment.

Needs: payment step described, segment cocreator supporting job, final segments decided.

Success:

- same step record fields
- customer effort taken from segment-cocreator-supporting-job
### Retention step described

When a customer has finished its first term, I want to describe what keeps it or makes it leave, so I can understand how long the revenue lasts.

Runs for: final segment.

Needs: delivery step described, segment transferrer supporting job, final segments decided.

Success:

- Retention record distinguishes continued value, renewal condition and switching constraint without treating lock-in as satisfaction.
### Expansion step described

When a customer is established, I want to describe how it buys more, so I can see how revenue per customer can grow.

Runs for: final segment.

Needs: retention step described, net revenue retention stated, final segments decided.

Success:

- same step record fields
- upsell, seats or usage named or unknown
### Sales motion named

When I know how buyers reach first value and how leads are qualified, I want to name the go to market motion for each segment, so I can know whether customers buy alone, through sales or through partners.

Runs for: final segment.

Needs: first value step described, qualification step described, final segments decided.

Success:

- one motion per segment backed by what a buyer can do without talking to anyone

Allowed choices: self serve, sales led, partner led, community led, mixed, not enough evidence.
### Growth loop described

When I look at how customers arrive and expand, I want to describe any loop where one customer's use brings the next customer, so I can see whether distribution repeats without new spend.

Runs for: one business model.

Needs: expansion step described, channels listed.

Success:

- loop named with its input, action and output, or the words none found with what was searched
### Sticky stack described

When I look at integrations and what leaving takes, I want to describe what the product connects to that makes it hard to remove, so I can see how deep it sits in the customer's tools.

Runs for: final segment.

Needs: retention step described, key partners listed, final segments decided.

Success:

- Dependencies preserve provenance; actual switching effort is not inferred from integration presence alone.

## Founder and team

Founder and role slots of the research library have been run.

### Leaders listed

When I look for who runs the company, I want to list the founders and senior leaders with role and start date, so I can know who decides.

Runs for: one business model.

Needs: claim answer types.

Success:

- each person has role, start date and source
- profile site data tagged reported by others
### Leader backgrounds recorded

When I look at one leader, I want to record their earlier roles and companies, so I can see what they have seen before and what they tend to build.

Runs for: leader.

Needs: leaders listed.

Success:

- each earlier role has company, years and source
### Dated statements recorded

When leaders speak in public about priorities, problems or plans, I want to record each statement word for word with its date, so I can know what they say they want and when.

Runs for: one business model.

Needs: leaders listed.

Success:

- Short exact excerpts or labelled paraphrases preserve speaker, date and context; full passages remain in evidence.
### Stated priority named

When I hold a leader's dated statements, I want to name the priority they state most recently, so I can know where the company says its effort is going.

Runs for: leader.

Needs: dated statements recorded.

Success:

- Latest relevant primary priority has explicit emphasis or remains unresolved; isolated recent post is not automatic company strategy.
### Priority matches numbers checked

When I hold a stated priority and the public numbers, I want to check whether they agree, so I can see where words and figures differ.

Runs for: priority.

Needs: stated priority named, revenue growth calculated, headcount trend recorded, executive pay basis stated.

Success:

- yes, no or unknown per priority with the statement and figure named
### Open roles listed

When I look at the employer's job board, I want to list every open role with date seen and link, so I can see what the company is trying to add.

Runs for: one business model.

Needs: claim answer types.

Success:

- Listing, apply-route, closure and inaccessible states remain distinct; missing page alone is not closed.
### Role hiring reason stated

When I read one open role next to the leaders' priorities, I want to state why the company is hiring it, so I can understand the need behind the posting.

Runs for: role.

Needs: open roles listed, stated priority named.

Success:

- Stated reason is quoted; any analytical explanation is separately inferred with alternatives; absent reason remains unknown.
### Hiring gaps inferred

When I see which roles exist and which do not, I want to infer which jobs the company is missing, so I can find work that nobody owns.

Runs for: one business model.

Needs: open roles listed, leaders listed, key activities listed.

Success:

- Ownership visibility gaps remain separate from supported bottleneck hypotheses and unowned-work claims.
### Company timeline recorded

When I look at the company's past, I want to record dated events such as founding, funding, launches and pivots, so I can see how it got here.

Runs for: one business model.

Needs: funding history recorded, leaders listed.

Success:

- each event has date, source and tier
- founding, funding, launches and pivots all appear when found
### Public content channels listed

When I look for where the company and its leaders speak in public, I want to list each channel with address and last post, so I can know where to read what they say.

Runs for: one business model.

Needs: leaders listed.

Success:

- each channel has address, owner and last post date
### Content themes listed

When I read the company's and leaders' posts, I want to list the themes they keep returning to, so I can know what they care about and how they talk.

Runs for: one business model.

Needs: public content channels listed, dated statements recorded.

Success:

- Recurring theme cites at least two independent posts in a stated sample and period; isolated subjects remain separate.

## Problems

Layers 1 to 8 are done. A problem may only cite answers from them.

### Lens stated by company

When I read the company's own statements and posting reasons, I want to find the problems it admits, such as backlogs, complaints and work nobody owns, so I can start from what the company already says hurts.

Runs for: one business model.

Needs: dated statements recorded, role hiring reason stated.

Success:

- each candidate quotes the statement and its date
### Lens hiring signals

When I compare the roles the company has with the roles it lacks, I want to find work that has no owner, so I can find a problem worth building for.

Runs for: one business model.

Needs: hiring gaps inferred, open roles listed.

Success:

- each candidate cites a role or a gap
### Lens measurement blind spots

When I look at the numbers the company watches, I want to find where a number hides a failure, so I can find what the company cannot see in its own figures.

Runs for: one business model.

Needs: price points recorded, pricing mechanism named, first value step described.

Success:

- each candidate names the watched number and what it hides
### Lens pricing and packaging

When I read prices, tiers, rival prices and trial limits, I want to find unit asymmetries and tier gaps, so I can find pricing that blocks buying.

Runs for: one business model.

Needs: price points recorded, pricing mechanism named, segment willingness to pay differs tested, competitor prices recorded.

Success:

- each candidate names the price rows involved
### Lens customer words

When I read what customers say first hand, I want to find their complaints and wishes, so I can ground problems in the buyers' own words.

Runs for: one business model.

Needs: segment pains ranked, claim speaker interests.

Success:

- each candidate quotes a customer, not a rival
- reviews with a promotional pattern are flagged
### Lens channel and partner dependence

When I look at partners and channels, I want to find distribution that depends on one partner, especially a rival, so I can find fragile routes to customers.

Runs for: one business model.

Needs: key partners listed, channels listed, competitors listed, channel phases covered.

Success:

- each candidate names the partner and what depends on it
### Lens competitors and substitutes

When I look at rivals' moves, substitutes and how sticky the product is, I want to find where the company can be bypassed, so I can find problems that come from outside.

Runs for: one business model.

Needs: competitors listed, substitutes listed, substitute threat rated, sticky stack described.

Success:

- each candidate names the rival or substitute
### Lens category beliefs

When I hold the category beliefs and what would break them, I want to find beliefs that may be false, so I can find problems the whole market overlooks.

Runs for: one business model.

Needs: category belief falsifier stated.

Success:

- each candidate names the belief and its falsifier
### Lens segment mismatch

When I compare segments and the offer, I want to find where one offer is pushed at buyers with different jobs, so I can find messages and products that fit nobody well.

Runs for: one business model.

Needs: final segments decided, segment job similarity judged, problem solution fit judged.

Success:

- each candidate names the segments and the job difference
### Lens operational fragility

When I read founder statements and activities, I want to find single owners and undocumented systems, so I can find work that breaks when one person is away.

Runs for: one business model.

Needs: dated statements recorded, key activities listed, content themes listed.

Success:

- each candidate cites a statement or posting line
### Lens legal and data provenance

When I look at the data and rules the business depends on, I want to find the exposure, without drawing a legal conclusion, so I can find risks that could stop the business.

Runs for: one business model.

Needs: key resources listed, risk factors listed, category beliefs listed.

Success:

- each candidate names the rule or source
- no legal conclusion is drawn, only the exposure
### Lens trust and proof

When I compare public numbers and reviews, I want to find inconsistent figures and contaminated reviews, so I can find proof that buyers cannot rely on.

Runs for: one business model.

Needs: claim conflicts listed, product market fit evidence listed, market size claims listed.

Success:

- each candidate names the two inconsistent numbers or the review pattern
### Lens missing growth loop

When I look at how growth happens, I want to find distribution that does not repeat, so I can find growth that needs new spend every time.

Runs for: one business model.

Needs: growth loop described, sales motion named.

Success:

- each candidate cites growth-loop-described
### Lens history

When I read the company timeline, I want to find pivots, story changes and customers lost and won back, so I can find what the company learned the hard way.

Runs for: one business model.

Needs: company timeline recorded.

Success:

- each candidate cites dated events
### Problems merged

When the fourteen lenses have each returned candidates, I want to merge duplicates into one list and keep each with its lenses, so I can work on each problem once.

Runs for: one business model.

Needs: lens stated by company, lens hiring signals, lens measurement blind spots, lens pricing and packaging, lens customer words, lens channel and partner dependence, lens competitors and substitutes, lens category beliefs, lens segment mismatch, lens operational fragility, lens legal and data provenance, lens trust and proof, lens missing growth loop, lens history.

Success:

- no candidate dropped, only merged
- each entry lists the lenses and claim numbers it came from
### Problem level labelled

When I hold one problem, I want to label it industry level, vertical level or company level, so I can know how specific its evidence is.

Runs for: problem.

Needs: problems merged.

Success:

- one label per problem with the evidence that sets it

Allowed choices: industry level, vertical level, company level, not enough evidence.
### Problem commercial position stated

When a problem has a supported mechanism, I want to locate its primary commercial effect, so I can connect it to the relevant part of the business.

Runs for: problem.

Needs: problems merged, commercial flow.

Success:

- One supported primary commercial step or not located; cross-cutting scope remains visible.

Allowed choices: arrival, trigger, first value, qualification, approval, payment, delivery, retention, expansion, not located.
### Problem rival explanations listed

When I hold the evidence behind one problem, I want to list the other explanations for it, so I can avoid seeing a defect where there is none.

Runs for: problem.

Needs: problems merged.

Success:

- Plausible rival mechanisms have current support and distinguishing observations; no search or explanation is invented.
### Problem disproof stated

When I hold one problem, I want to state the evidence that would disprove it, so I can make the problem testable.

Runs for: problem.

Needs: problems merged.

Success:

- one observable fact or number
### Problem size scored

When I know where a problem sits, I want to score from 1 to 5 how much of the business it touches, so I can rank it without letting difficulty change the rank.

Runs for: problem.

Needs: problem commercial position stated, final segments decided.

Success:

- score with written reason naming the business scope
- difficulty is not an input

Allowed choices: 1, 2, 3, 4, 5, not enough evidence.
### Problem impact scored

When I know where a problem sits and the company's figures, I want to score from 1 to 5 what solving it does for the company, so I can rank it without letting evidence strength change the rank.

Runs for: problem.

Needs: problem commercial position stated, figure table.

Success:

- score with written reason naming the outcome
- evidence strength is not an input

Allowed choices: 1, 2, 3, 4, 5, not enough evidence.
### Problem adversarial test run

When a problem has its scores, rival explanations and disproof, I want to argue the strongest case against it in two rounds and record whether it survives, so I can keep only problems that hold up.

Runs for: problem.

Needs: problem rival explanations listed, problem disproof stated, problem size scored, problem impact scored.

Success:

- Observed disproof, unresolved uncertainty and supported survival have distinct verdicts; inability to answer does not prove false.

Allowed choices: survives, survives weaker, falls, not enough evidence.
### Build worth doing judged

When a problem has survived or been weakened, I want to judge whether it deserves a build, so I can keep a reviewed no build conclusion as a valid result.

Runs for: problem.

Needs: problem adversarial test run, problem level labelled, problem size scored, problem impact scored.

Success:

- one choice with the adversarial result cited

Allowed choices: build, no build, not enough evidence.
### Build decision named

When a problem is chosen for a build, I want to name the decision, its owner and the intervention the build would inform, so I can make sure the build changes an outcome and is not only a dashboard.

Runs for: problem.

Needs: build worth doing judged, problems merged, buyer roles listed.

Success:

- One decision or operational action has an owner role, affected outcome and evidence boundary; owner may be unknown.
### Build data needed listed

When I know the decision a build informs, I want to list the data it needs and where each item comes from, so I can see what must exist before it can run.

Runs for: build.

Needs: build intervention proposed, build decision named.

Success:

- each data item names its source and whether it is public
### Build data access level chosen

When I know the data a build needs, I want to choose the highest access level that exists, from real company data to public proxies to synthetic events, so I can state what the build can and cannot prove.

Runs for: build.

Needs: build data needed listed.

Success:

- Selected level supports the actual test with per-field provenance; unavailable meaningful test returns not enough evidence.

Allowed choices: real company data, public proxies, synthetic events, not enough evidence.
### Build first test defined

When the data access level is chosen, I want to define the first test and what it proves and does not prove, so I can know the smallest step that gives evidence.

Runs for: build.

Needs: build intervention proposed, build options compared, build data access level chosen, build data needed listed.

Success:

- One proposed test names procedure, observable result, decision rule and limits at its data level; no unrun test is called passed.
### Build stop condition stated

When the first test is defined, I want to state the observation that would end the work, so I can stop without sunk cost.

Runs for: build.

Needs: build first test defined.

Success:

- one observable condition
### Build learning needed listed

When the first test is defined, I want to list the skills and tools I must learn to build it, so I can see the gap to close without shrinking the build.

Runs for: build.

Needs: build first test defined.

Success:

- each item is a named skill or tool
### Build intervention proposed

When a problem merits investigation and its decision is named, I want to propose one company-specific intervention, so I can define what a hypothetical build would change.

Runs for: problem.

Needs: build worth doing judged, build decision named, problems merged.

Success:

- One hypothetical intervention has stable build key and problem parent, input, transformation, output, user and changed action.
- Company specificity and assumptions are explicit; execution remains unauthorized.
### Build options compared

When an intervention is proposed, I want to compare it with doing nothing and a manual alternative, so I can judge whether a build adds useful value.

Runs for: build.

Needs: build intervention proposed, build decision named, problem size scored, problem impact scored.

Success:

- Build, manual alternative and doing nothing are compared against the same objective without invented cost or return estimates.

## Rahul fit

Problems are done and Rahul's constraints in .claude/docs/job-hunt.md are loaded.

### Role open checked

When I have found a role, I want to check whether it is open on the employer's own board today, so I can avoid spending time on a closed role.

Runs for: role.

Needs: open roles listed.

Success:

- yes, no or unknown, with link, date and time of the check
### Role title class set

When I read a role's responsibilities, tools and title, I want to place it in one title class, so I can apply the title rules of my job hunt.

Runs for: role.

Needs: open roles listed, role responsibilities extracted, role stack and tools listed.

Success:

- one class judged by responsibilities, tools and stack, not title alone

Allowed choices: GTM Engineer, Founding GTM Engineer, GTM intern, GTM Systems Engineer, other role that fits, other role that does not fit, not enough evidence.
### Role responsibilities extracted

When I read a posting, I want to extract the responsibilities in its own words, so I can judge the role by what it does.

Runs for: role.

Needs: open roles listed.

Success:

- each responsibility quoted
### Role stack and tools listed

When I read a posting, I want to list the tools and stack it names, so I can see what I would work in.

Runs for: role.

Needs: open roles listed.

Success:

- each tool quoted
- tools implied but not named are tagged inferred
### Workplace type recorded

When I read a posting, I want to record whether the role is remote, hybrid or on site, so I can apply my remote preference.

Runs for: role.

Needs: open roles listed.

Success:

- one value with the posting's own words

Allowed choices: remote, hybrid, on site, not stated.
### Hiring locations recorded

When a posting or its application form limits where the employer hires, I want to record the countries or regions, so I can apply the remote preference without rejecting on location alone.

Runs for: role.

Needs: open roles listed.

Success:

- each limit quoted from the posting or the application form, or the words none stated
### Location eligibility checked

When I know the workplace type and the hiring locations, I want to check whether I can be hired from where I am, so I can stop only on a stated limit and never on a guess.

Runs for: role.

Needs: workplace type recorded, hiring locations recorded.

Success:

- yes, no or unknown, with the stated rule and the application form check
### Pay range recorded

When a posting or a source states pay, I want to record the range with currency and period, so I can tag roles under 60 thousand a year without rejecting them.

Runs for: role.

Needs: open roles listed.

Success:

- range or not stated; converted figure labelled inferred
### Contract type recorded

When I read a posting, I want to record whether the role is full time, part time, contract or internship, so I can know what kind of work arrangement it is.

Runs for: role.

Needs: open roles listed.

Success:

- one value from the posting

Allowed choices: full time, part time, contract, internship, not stated.
### Application route recorded

When a role is open, I want to record how one applies, so I can know the exact step I must take.

Runs for: role.

Needs: open roles listed.

Success:

- board link, form or address, as the posting states
### Role skill match rated

When I hold one responsibility next to my proof of work and skills, I want to rate how ready I am for it, so I can see where I am ready and where I must learn.

Runs for: responsibility.

Needs: role responsibilities extracted, role stack and tools listed.

Success:

- Rating cites confirmed personal evidence with explicit ability anchors; no evidence is unknown rather than automatic low.
### Build fit to rahul checked

When I know what a build needs and what I would have to learn, I want to check whether I can build it at its data access level, so I can pick a build I can finish and show.

Runs for: build.

Needs: build learning needed listed, build data access level chosen, build first test defined.

Success:

- Feasibility uses confirmed skills, resources and availability; unknown learning duration is not fabricated or a reason to reduce problem rank.
### Apply decision made

When role facts and my requirement matches are available, I want to recommend apply, hold for evidence or skip, so I can plan effort while preserving stated constraints and Rahul's control.

Runs for: role.

Needs: role open checked, role title class set, location eligibility checked, pay range recorded, role skill match rated, contract type recorded, application route recorded, role requirements extracted, role requirement match recorded, application instructions checked.

Success:

- Closed roles, excluded work arrangements and incompatible duties have explicit evidence; unknowns remain visible.
- Location and low pay do not alone reject a role; active demonstration and application deferrals are obeyed.
- Recommendation is planning only, never authorization to submit.

Allowed choices: apply, hold for evidence, skip.
### Proof of work picked

When I hold the ranked problems and the builds I could do, I want to pick the one build to make, or none, so I can turn the study into a visible proof of work.

Runs for: one business model.

Needs: build fit to rahul checked, build stop condition stated, ranked problem list, build worth doing judged, build intervention proposed, build options compared, build first test defined, build data access level chosen, build learning needed listed.

Success:

- One proposed build item key, none or not enough evidence; highest-impact comparison and active demonstration constraint are preserved.

Allowed choices: item keys from build intervention proposed, plus none, not enough evidence.
### Role requirements extracted

When a posting describes qualifications, I want to inventory its actual requirements, so I can check experience, degree and other conditions separately from responsibilities.

Runs for: role.

Needs: open roles listed.

Success:

- Every required or preferred qualification is quoted with alternatives, source and stable role-parented item key.
### Role requirement match recorded

When a role requirement and confirmed personal evidence are available, I want to record whether that requirement is met, so I can expose readiness gaps without inventing experience.

Runs for: role requirement.

Needs: role requirements extracted.

Success:

- Each requirement is met, gap or unknown using confirmed evidence; generated artifacts and target narrative are not experience.
### Application instructions checked

When the application route lists instructions, I want to record which required materials are available, so I can distinguish a viable opportunity from permission to submit.

Runs for: role.

Needs: application route recorded.

Success:

- Every submission requirement has actual readiness and current execution-limit status; nothing is sent.

## Assemblies

### Nine block record

join

Parts: final segments decided, value propositions listed, channels listed, customer relationships described, revenue streams listed, key resources listed, key activities listed, key partners listed, cost drivers listed.

### Figure table

join

Parts: funding history recorded, revenue figure recorded, revenue growth calculated, recurring revenue share stated, gross margin calculated, net revenue retention stated, acquisition payback calculated, rule of forty calculated, customer count recorded, customer concentration stated, cash and runway estimated, headcount trend recorded, revenue per employee calculated, cash balance recorded.

### Segment record

join, one per final segment

Parts: segment business job, segment personal job, segment social job, segment context described, segment trigger named, segment negative emotions, segment consideration set, segment success criteria, segment higher level jobs, segment positive emotions, segment job chain ordered, segment buyer supporting job, segment cocreator supporting job, segment transferrer supporting job, segment push stated, segment pull stated, segment anxiety stated, segment habit stated, segment switching balance judged.

### Fit table

join, one per segment

Parts: segment pains ranked, segment gains ranked, pain matched to reliever, gain matched to creator, problem solution fit judged, product market fit evidence listed, business model fit evidence listed.

### Pains without relievers

script filter of pain-matched-to-reliever where the answer is none

Parts: pain matched to reliever.

### Relievers without pains

script filter of pain-relievers-listed not named in any match

Parts: pain relievers listed, pain matched to reliever.

### Value creation test results

join, one per segment

Parts: product kills a job tested, product shrinks gap tested, product performs more jobs tested, product climbs a level tested.

### Five force ratings

join

Parts: rivalry rated, new entrant threat rated, substitute threat rated, buyer power rated, supplier power rated.

### Commercial flow

join, one per segment

Parts: arrival step described, trigger step described, first value step described, qualification step described, approval step described, payment step described, delivery step described, retention step described, expansion step described.

### Founder statement table

join

Parts: dated statements recorded, stated priority named, priority matches numbers checked.

### Ranked problem list

Sort scored problems by size plus impact descending, then impact descending; preserve ties in source order. Retain every candidate with its adversarial verdict. List unscored candidates separately. Evidence strength and difficulty never change scores; rejected candidates remain visible but are not eligible proposals.

Parts: problems merged, problem size scored, problem impact scored, problem adversarial test run.

### Build proposal

join, one per build

Parts: build intervention proposed, build options compared, build decision named, build data needed listed, build data access level chosen, build first test defined, build stop condition stated, build learning needed listed.

### Role record

join, one per role

Parts: role open checked, role title class set, role responsibilities extracted, role stack and tools listed, workplace type recorded, hiring locations recorded, location eligibility checked, pay range recorded, contract type recorded, application route recorded, role requirements extracted, role requirement match recorded, application instructions checked.

### Company story part a

Collect source outcomes for the fixed company-story.yaml sections; narrative synthesis and publication are validated separately.

Parts: company one sentence, cost orientation judged, value chain activities mapped, leader backgrounds recorded, nine block record, figure table, segment record, fit table, value creation test results, five force ratings, commercial flow, founder statement table, company timeline recorded, company difference stated, category beliefs listed, content themes listed, claim conflicts listed, unknowns listed.

