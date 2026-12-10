# The 166 analysis jobs, by layer, with proposed keep or drop

Generated from `.claude/checklists/analysis-jobs.yaml`. Proposal only, nothing deleted. Change any Decision line you disagree with.

Target: a master document with four sections (1 Positioning, 2 Revenue model, 3 Company problems, 4 Industry problems), a role box at the top and shared evidence rules, written by the playbook's Method A (business understanding).

**Proposed result: 59 keep, 13 merge into a kept job, 94 drop. Plus 6 new items.**

Kept jobs by section: 1 Positioning 25, 2 Revenue model 12, 3 Company problems 13, 4 Industry problems 3, Evidence rules 4, Role box 15

## New items the playbook needs (not in the 166)

- `estimate-revenue-range-from-price-and-customers` (2 Revenue model): Playbook private company signal: price plans times stated customer count, arithmetic shown, labelled inference.
- `scale-dimensions-assessed` (2 Revenue model): Playbook: business maturity, revenue scale, go-to-market maturity and operating complexity, each rated separately.
- `growth-plans-stated` (2 Revenue model): How the company says it will grow: funding use, new markets, hiring plans, roadmap, only from public statements.
- `industry-problems-listed` (4 Industry problems): Problems the industry keeps facing, with or without a solution, from reviews, forums, analyst posts and rival pages.
- `industry-blockers-listed` (4 Industry problems): What holds the industry back: regulation, cost, skills, data, trust. Labelled observed, claimed or inference.
- `one-page-note-assembled` (Assembly): The one-page note from the playbook, joined from finished outcomes. No prompt of its own.

## Dropped for good reason

- Margins, retention, payback, rule of forty, cash runway, executive pay: need filings or internal data. The playbook says use them as questions only.
- Commercial system steps (arrival to expansion), growth loops, sticky stack: internal funnel detail not visible from outside.
- Fit tests, pain and gain matching, four value tests: opinion layered on the same facts.
- Build proposals, first tests, stop conditions: Rahul's side, belongs to proof of work, not the company reading.
- Segment emotions, success criteria, job chains and the five segment tests: more detail than a business-understanding read needs.

## Layer 1: Evidence base (4 jobs, 4 kept or merged)

Starts when: The research stage is finished and every logged claim has a number, a link and a date.

### 1. claim-answer-types

When research has logged claims from many sources, I want to give every claim one answer type, so I can know how strong each piece is before any layer uses it.

Answer: list. **Proposed: KEEP, section Evidence rules.** Your decision: ____

### 2. claim-speaker-interests

When a claim comes from a customer, a rival or a review site, I want to name who is speaking and what they gain, so I can weigh the claim by their interest.

Answer: list. **Proposed: MERGE into claim-answer-types, section Evidence rules.** Your decision: ____

### 3. claim-conflicts-listed

When two sources give different facts about the same thing, I want to list both side by side, so I can settle or keep visible every disagreement before it reaches the story.

Answer: list. **Proposed: KEEP, section Evidence rules.** Your decision: ____

### 4. unknowns-listed

When some information slots come back empty, I want to list each with the queries that were run, so I can tell not public apart from not searched.

Answer: list. **Proposed: KEEP, section Evidence rules.** Your decision: ____

## Layer 2: Business model (14 jobs, 7 kept or merged)

Starts when: Evidence base is done. Source is the company's own pages and logged claims.

### 5. company-one-sentence

When I start reading a new company, I want to say in one sentence what it sells and to whom, so I can give every later job the same starting point.

Answer: one sentence. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 6. customer-segments-named

When company and customer evidence name groups or use cases, I want to inventory candidate customer job groups, so I can test their boundaries before calling them final segments.

Answer: list. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 7. value-propositions-listed

When I read what the company says it delivers, I want to list each promise it makes, so I can test every promise against evidence later.

Answer: list. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 8. channels-listed

When I look at how customers find and reach the company, I want to list every channel it uses, so I can see how customers meet it.

Answer: list. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 9. channel-phases-covered

When I hold the list of channels, I want to mark which of awareness, evaluation, purchase, delivery and after sales each one covers, so I can find phases where the company has no visible channel.

Answer: list. Runs once per channel. **Proposed: DROP.** Your decision: ____

### 10. customer-relationships-described

When candidate customer interactions are documented, I want to inventory supported relationship types, so I can compare how each customer group is served.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 11. revenue-streams-listed

When I read the company's pricing and product pages, I want to list every way it earns money, so I can tell what customers actually pay for.

Answer: list. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 12. price-points-recorded

When a revenue stream shows a public price, I want to record the amount, billing unit and date, so I can compare it over time and against rivals.

Answer: list. Runs once per revenue stream. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 13. pricing-mechanism-named

When a revenue stream has pricing evidence, I want to inventory its pricing mechanisms, so I can understand which variables determine what buyers pay.

Answer: list. Runs once per revenue stream. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 14. key-resources-listed

When I know the promises, channels and revenue streams, I want to list the resources the model cannot run without, so I can see what a rival or a build would have to match.

Answer: list. **Proposed: DROP.** Your decision: ____

### 15. key-activities-listed

When I know the promises, channels and revenue streams, I want to list the activities the company must do every day to deliver, so I can see where the work and the risk sit.

Answer: list. **Proposed: DROP.** Your decision: ____

### 16. key-partners-listed

When I read integrations, partner pages and customer stories, I want to list the partners and suppliers the model depends on, so I can see which parts the company does not control.

Answer: list. **Proposed: DROP.** Your decision: ____

### 17. cost-drivers-listed

When I know the resources, activities and partners, I want to list the biggest costs of running the model, so I can know where the money goes before any figure exists.

Answer: list. **Proposed: DROP.** Your decision: ____

### 18. cost-orientation-judged

When I know the cost drivers and the promises, I want to judge whether cost or value drives the model, so I can understand what shapes the company's choices.

Answer: one choice. **Proposed: DROP.** Your decision: ____

## Layer 3: Money and filings (17 jobs, 5 kept or merged)

Starts when: Business model is done. Filing slots of the research library have been run, even if empty.

### 19. filings-available-listed

When the filing slots of the research have run, I want to list which filings and registers exist, so I can know which money jobs can use primary sources.

Answer: list. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 20. funding-history-recorded

When I look at how much money the company has raised, I want to record each round with date, amount and investor, so I can see who backs it and how much.

Answer: list. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 21. revenue-figure-recorded

When filings or statements give revenue, I want to inventory comparable dated revenue observations, so I can state current scale and supply valid inputs for growth.

Answer: list. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 22. revenue-growth-calculated

When I hold two dated revenue figures with the same definition, I want to calculate the growth between them, so I can know whether the company is growing and how fast.

Answer: one figure. **Proposed: DROP.** Your decision: ____

### 23. recurring-revenue-share-stated

When I know the revenue streams and the revenue figure, I want to state the share of revenue that recurs, so I can judge the quality of the revenue.

Answer: one figure. **Proposed: DROP.** Your decision: ____

### 24. gross-margin-calculated

When a source gives revenue and cost of revenue, I want to calculate gross margin, so I can see how much each sale leaves after delivery costs.

Answer: one figure. **Proposed: DROP.** Your decision: ____

### 25. net-revenue-retention-stated

When the company or a filing reports net revenue retention, I want to record it with its period, so I can see whether existing customers spend more or less over time.

Answer: one figure. **Proposed: DROP.** Your decision: ____

### 26. acquisition-payback-calculated

When I know gross margin and what winning a customer costs, I want to calculate the payback time, so I can see how long a new customer takes to repay its cost.

Answer: one figure. **Proposed: DROP.** Your decision: ____

### 27. rule-of-forty-calculated

When I know growth and a profit margin, I want to calculate the Rule of 40 and name the profit measure used, so I can compare growth against profit on one line.

Answer: one figure. **Proposed: DROP.** Your decision: ____

### 28. customer-count-recorded

When the company or others report how many customers it has, I want to record the count with its date and what it counts, so I can see how many customers the revenue is spread over.

Answer: list. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 29. customer-concentration-stated

When a source reports a customer concentration measure, I want to record that measure with its definition, so I can assess dependence without guessing from logos.

Answer: one figure. **Proposed: DROP.** Your decision: ____

### 30. cash-and-runway-estimated

When dated cash and net cash use are available, I want to estimate remaining runway, so I can describe the financing risk with its assumptions.

Answer: one figure. **Proposed: DROP.** Your decision: ____

### 31. headcount-trend-recorded

When profile sites and the company show team size, I want to record the headcount at two or more dates, so I can see whether the company hires faster than it earns.

Answer: list. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 32. revenue-per-employee-calculated

When I know revenue and headcount for the same period, I want to calculate revenue per employee, so I can judge how lean the company runs.

Answer: one figure. **Proposed: DROP.** Your decision: ____

### 33. risk-factors-listed

When a filing exists, I want to list the risks the company itself writes down, so I can see what it admits could hurt it.

Answer: list. **Proposed: DROP.** Your decision: ____

### 34. executive-pay-basis-stated

When a filing describes executive pay, I want to state what the executives are paid to achieve, so I can see which numbers the leaders are rewarded for.

Answer: list. **Proposed: DROP.** Your decision: ____

### 35. cash-balance-recorded

When a dated source reports available cash, I want to record that cash balance, so I can calculate runway without mistaking funding raised for money remaining.

Answer: one figure. **Proposed: DROP.** Your decision: ____

## Layer 4: Audience (27 jobs, 6 kept or merged)

Starts when: Business model is done. One segment at a time unless a job says otherwise.

### 36. buyer-roles-listed

When I look at how a purchase happens in this company's segments, I want to list who uses, recommends, approves and pays, so I can know whose job the product must serve in a deal.

Answer: list. Runs once per candidate segment. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 37. segment-business-job

When I look at one customer segment and the promises made to it, I want to state the core business job it hires the product for, so I can know what outcome the segment's company needs.

Answer: list. Runs once per candidate segment. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 38. segment-personal-job

When I look at a buyer inside a segment, I want to state their personal job, such as job security, recognition or avoiding blame, so I can see what the person gains or avoids by buying.

Answer: list. Runs once per candidate segment and buyer role. **Proposed: DROP.** Your decision: ____

### 39. segment-social-job

When a segment buys and uses the product, I want to state how it wants to be seen by others, so I can see status or trust reasons beside the functional job.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 40. segment-context-described

When the segment's job arises, I want to describe the situation in plain facts such as team size, tools in use and constraints, so I can separate customers who share a situation from customers who only share a label.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 41. segment-trigger-named

When I look at one segment, I want to name the event that makes it start looking for a solution, so I can know when and where the company can be found.

Answer: list. Runs once per candidate segment. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 42. segment-negative-emotions

When the segment's job is not yet done, I want to list the negative feelings it has, so I can see the pain the product is bought to remove.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 43. segment-consideration-set

When the trigger fires for a segment, I want to list the ways it already knows to get the job done, including doing nothing and doing it by hand, so I can know the real competitors.

Answer: list. Runs once per candidate segment. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 44. segment-success-criteria

When I look at the segment's job, I want to state its measurable success criteria with a direction and a level, so I can know what value the product must create to win.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 45. segment-higher-level-jobs

When I know the segment's business and personal jobs, I want to state the higher jobs they serve, so I can see what the segment is really trying to achieve.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 46. segment-positive-emotions

When the segment's job is done well, I want to list how it wants to feel, so I can see the feeling the buyer is buying.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 47. segment-job-chain-ordered

When customer jobs and higher purposes are supported, I want to map their purpose links, so I can see how customer progress connects without inventing a linear chain.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 48. segment-buyer-supporting-job

When a segment decides to buy, I want to state the steps of comparing, deciding and buying, so I can see the effort the buyer spends before value arrives.

Answer: list. Runs once per candidate segment. **Proposed: MERGE into buyer-roles-listed, section 1 Positioning.** Your decision: ____

### 49. segment-cocreator-supporting-job

When a segment starts using the product, I want to state what the customer must contribute, such as data, setup and training, so I can see the work the customer does to get value.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 50. segment-transferrer-supporting-job

When a segment stops using the product or moves on, I want to state what happens to it, so I can see the cost of leaving, which sets lock in.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 51. segment-push-stated

When I know a segment's trigger and negative feelings, I want to state the push of its present situation, so I can see why it moves at all.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 52. segment-pull-stated

When I know a segment's success criteria and the company's promises, I want to state the pull of the new solution, so I can see what the product offers that the habit does not.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 53. segment-anxiety-stated

When I know what a segment must contribute and what leaving costs, I want to state its anxiety about the new solution, so I can see what could stop it from buying.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 54. segment-habit-stated

When I know a segment's present ways of doing the job, I want to state the habit that holds it in place, so I can see what the product has to out pull.

Answer: list. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 55. segment-switching-balance-judged

When I hold the four forces of a segment, I want to judge whether push plus pull outweighs anxiety plus habit, so I can know whether the segment will switch.

Answer: one choice. Runs once per candidate segment. **Proposed: DROP.** Your decision: ____

### 56. segment-needs-distinct-tested

When I compare two segments, I want to test whether they need different offers, so I can keep a segment separate only when its need differs.

Answer: yes, no or unknown. Runs once per pair of candidate segments. **Proposed: DROP.** Your decision: ____

### 57. segment-channels-differ-tested

When I compare two segments, I want to test whether they are reached through different channels, so I can split segments that need different ways in.

Answer: yes, no or unknown. Runs once per pair of candidate segments. **Proposed: DROP.** Your decision: ____

### 58. segment-relationships-differ-tested

When I compare two segments, I want to test whether they need different relationships, so I can split segments that expect different contact.

Answer: yes, no or unknown. Runs once per pair of candidate segments. **Proposed: DROP.** Your decision: ____

### 59. segment-profitability-differs-tested

When I compare two segments, I want to test whether they earn the company different margins, so I can split segments that differ in profit.

Answer: yes, no or unknown. Runs once per pair of candidate segments. **Proposed: DROP.** Your decision: ____

### 60. segment-willingness-to-pay-differs-tested

When I compare two segments, I want to test whether they will pay for different parts of the offer, so I can split segments that value different parts.

Answer: yes, no or unknown. Runs once per pair of candidate segments. **Proposed: DROP.** Your decision: ____

### 61. segment-job-similarity-judged

When I compare the job maps and success criteria of two candidate segments, I want to judge how similar their jobs are, so I can merge segments that do the same job and keep the others apart.

Answer: one choice. Runs once per pair of candidate segments. **Proposed: DROP.** Your decision: ____

### 62. final-segments-decided

When the similarity judgments and the five tests are done, I want to decide the final segment list, so I can give every later layer one agreed set of segments.

Answer: list. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

## Layer 5: Product (17 jobs, 4 kept or merged)

Starts when: Audience jobs for the segment are done.

### 63. products-and-services-listed

When I read the product pages, documentation and screens, I want to list each product, service and feature, so I can know exactly what is on offer and not only what is promised.

Answer: list. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 64. segment-pains-listed

When I know a segment's job and feelings, I want to list the pains it has while doing the job, so I can know what hurts, the first half of fit.

Answer: list. Runs once per final segment. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 65. segment-gains-listed

When I know a segment's success criteria and wished feelings, I want to list the gains it wants, so I can know what delight looks like, the other half of fit.

Answer: list. Runs once per final segment. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 66. segment-pains-ranked

When I hold a segment's pains, I want to rank them from extreme to moderate, so I can point the fit test at the pains that matter.

Answer: ranked list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 67. segment-gains-ranked

When I hold a segment's gains, I want to rank them from essential to nice to have, so I can point the fit test at the gains that matter.

Answer: ranked list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 68. pain-relievers-listed

When I know the products and features, I want to list what each does to relieve a pain, so I can see what the company claims it removes.

Answer: list. **Proposed: DROP.** Your decision: ____

### 69. gain-creators-listed

When I know the products and features, I want to list what each does to create a gain, so I can see what the company claims it adds.

Answer: list. **Proposed: DROP.** Your decision: ____

### 70. pain-matched-to-reliever

When I hold one pain next to the product's relievers, I want to find the reliever that answers it or see that none does, so I can spot what the product leaves open.

Answer: one choice. Runs once per pain. **Proposed: DROP.** Your decision: ____

### 71. gain-matched-to-creator

When I hold one gain next to the product's creators, I want to find the creator that delivers it or see that none does, so I can spot what the product leaves out.

Answer: one choice. Runs once per gain. **Proposed: DROP.** Your decision: ____

### 72. problem-solution-fit-judged

When every pain and gain of a segment is matched or left open, I want to judge problem solution fit, so I can know whether the paper promise matches what the segment cares about.

Answer: one choice. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 73. product-market-fit-evidence-listed

When I look for proof that a segment uses and keeps the product, I want to list the public evidence, so I can see whether the promise holds in the market.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 74. business-model-fit-evidence-listed

When I look at margin, payback and growth figures, I want to list the evidence that the product earns more than it costs to deliver, so I can see whether the model works in the bank.

Answer: list. **Proposed: DROP.** Your decision: ____

### 75. product-kills-a-job-tested

When I hold a segment's job chain and the product, I want to test whether the product removes a job from the chain, so I can find value created by making a step unnecessary.

Answer: yes, no or unknown. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 76. product-shrinks-gap-tested

When I hold a segment's success criteria and the product, I want to test whether the product makes the job cheaper, faster or easier against them, so I can find value created by closing the gap.

Answer: yes, no or unknown. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 77. product-performs-more-jobs-tested

When I hold a segment's present ways and the product, I want to test whether one product replaces several tools, so I can find value created by doing more jobs with one solution.

Answer: yes, no or unknown. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 78. product-climbs-a-level-tested

When I hold a segment's job chain and its alternatives, I want to test whether the product serves a higher job than they do, so I can find value created by moving up the chain.

Answer: yes, no or unknown. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 79. company-difference-stated

When I know what segments consider instead and what the product does better, I want to state in one sentence the one thing the company does that its alternatives do not, so I can give the story a single reason this company is worth writing about.

Answer: one sentence. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

## Layer 6: Vertical and industry (16 jobs, 14 kept or merged)

Starts when: Vertical slots of the research library have been run.

### 80. category-named

When I know what the company sells and its final segments, I want to name the one category it competes in, so I can fix the market every force rating is about.

Answer: one sentence. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 81. competitors-listed

When I know the category and what segments consider instead, I want to list the companies selling the same job to the same segment, so I can know who the buyer compares against.

Answer: list. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 82. substitutes-listed

When I know the category and what segments consider instead, I want to list the other ways buyers meet the same need, such as building it themselves or doing nothing, so I can see threats from outside the category.

Answer: list. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 83. entry-barriers-listed

When I know the category and the key resources, I want to list what stops a new company from entering, so I can rate how easily rivals can appear.

Answer: list. **Proposed: MERGE into new-entrant-threat-rated, section 1 Positioning.** Your decision: ____

### 84. suppliers-listed

When I know the category and the partners, I want to list the suppliers the whole category depends on, so I can see who holds power over its inputs.

Answer: list. **Proposed: MERGE into supplier-power-rated, section 1 Positioning.** Your decision: ____

### 85. rivalry-rated

When I know the competitors and the market growth, I want to rate the rivalry among them, so I can know how hard the market fights over price and customers.

Answer: rating. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 86. new-entrant-threat-rated

When I hold the list of entry barriers, I want to rate the threat of new entrants, so I can know how easily the market can be copied.

Answer: rating. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 87. substitute-threat-rated

When I know the substitutes and the habits that hold buyers, I want to rate the threat of substitutes, so I can know how easily buyers could leave the category.

Answer: rating. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 88. buyer-power-rated

When I know buyer concentration, switching ease and prices, I want to rate the bargaining power of buyers, so I can know whether buyers set the price.

Answer: rating. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 89. supplier-power-rated

When I hold the list of suppliers, I want to rate the bargaining power of suppliers, so I can know whether they can raise the company's costs.

Answer: rating. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 90. value-chain-activities-mapped

When I know the key activities and partners, I want to map which value chain activities the company does itself and which it buys, so I can see where it sits in the chain and who captures the rest of the margin.

Answer: list. **Proposed: DROP.** Your decision: ____

### 91. competitor-positioning-recorded

When I read one competitor's own pages, I want to record how it states its position and target buyer, so I can see how the company's position differs.

Answer: list. Runs once per competitor. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 92. competitor-prices-recorded

When one competitor shows public prices, I want to record them like the company's own, so I can place the company's price against the market.

Answer: list. Runs once per competitor. **Proposed: KEEP, section 1 Positioning.** Your decision: ____

### 93. market-size-claims-listed

When people state how large the category is, I want to list each figure with who said it and why, so I can see how big the market is claimed to be and by whom.

Answer: list. **Proposed: KEEP, section 4 Industry problems.** Your decision: ____

### 94. category-beliefs-listed

When competitor and buyer evidence repeat an assumption, I want to inventory recurring category beliefs, so I can test them without claiming every market participant agrees.

Answer: list. **Proposed: KEEP, section 4 Industry problems.** Your decision: ____

### 95. category-belief-falsifier-stated

When I hold one category belief, I want to state what would make it false, so I can turn the belief into something that can be tested.

Answer: list. Runs once per belief. **Proposed: DROP.** Your decision: ____

## Layer 7: Commercial system (12 jobs, 1 kept or merged)

Starts when: Audience, product and vertical jobs are done.

### 96. arrival-step-described

When I look at how a stranger first reaches the company, I want to describe the arrival step with its actor, input, action, owner, rule, tool and output, so I can see where attention comes from.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 97. trigger-step-described

When a buyer's trigger fires, I want to describe what the company puts in front of the buyer at that moment, so I can see whether it is present when buying starts.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 98. first-value-step-described

When a buyer first uses the product, I want to describe how and when it gets value, so I can see how fast a stranger reaches proof.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 99. qualification-step-described

When a lead reaches the company, I want to describe how it decides whether the lead is worth selling to, so I can see who is welcomed, who is filtered out and by whom.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 100. approval-step-described

When a buyer wants to purchase, I want to describe who must approve and how, so I can see how many people stand between interest and payment.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 101. payment-step-described

When a buyer says yes, I want to describe how it pays, so I can see the friction between yes and money.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 102. delivery-step-described

When payment is done, I want to describe how the product is delivered and set up, so I can see the effort between payment and use.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 103. retention-step-described

When a customer has finished its first term, I want to describe what keeps it or makes it leave, so I can understand how long the revenue lasts.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 104. expansion-step-described

When a customer is established, I want to describe how it buys more, so I can see how revenue per customer can grow.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

### 105. sales-motion-named

When I know how buyers reach first value and how leads are qualified, I want to name the go to market motion for each segment, so I can know whether customers buy alone, through sales or through partners.

Answer: one choice. Runs once per final segment. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 106. growth-loop-described

When I look at how customers arrive and expand, I want to describe any loop where one customer's use brings the next customer, so I can see whether distribution repeats without new spend.

Answer: list. **Proposed: DROP.** Your decision: ____

### 107. sticky-stack-described

When I look at integrations and what leaving takes, I want to describe what the product connects to that makes it hard to remove, so I can see how deep it sits in the customer's tools.

Answer: list. Runs once per final segment. **Proposed: DROP.** Your decision: ____

## Layer 8: Founder and team (11 jobs, 5 kept or merged)

Starts when: Founder and role slots of the research library have been run.

### 108. leaders-listed

When I look for who runs the company, I want to list the founders and senior leaders with role and start date, so I can know who decides.

Answer: list. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 109. leader-backgrounds-recorded

When I look at one leader, I want to record their earlier roles and companies, so I can see what they have seen before and what they tend to build.

Answer: list. Runs once per leader. **Proposed: DROP.** Your decision: ____

### 110. dated-statements-recorded

When leaders speak in public about priorities, problems or plans, I want to record each statement word for word with its date, so I can know what they say they want and when.

Answer: list. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 111. stated-priority-named

When I hold a leader's dated statements, I want to name the priority they state most recently, so I can know where the company says its effort is going.

Answer: list. Runs once per leader. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 112. priority-matches-numbers-checked

When I hold a stated priority and the public numbers, I want to check whether they agree, so I can see where words and figures differ.

Answer: yes, no or unknown. Runs once per priority. **Proposed: DROP.** Your decision: ____

### 113. open-roles-listed

When I look at the employer's job board, I want to list every open role with date seen and link, so I can see what the company is trying to add.

Answer: list. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 114. role-hiring-reason-stated

When I read one open role next to the leaders' priorities, I want to state why the company is hiring it, so I can understand the need behind the posting.

Answer: list. Runs once per role. **Proposed: DROP.** Your decision: ____

### 115. hiring-gaps-inferred

When I see which roles exist and which do not, I want to infer which jobs the company is missing, so I can find work that nobody owns.

Answer: list. **Proposed: DROP.** Your decision: ____

### 116. company-timeline-recorded

When I look at the company's past, I want to record dated events such as founding, funding, launches and pivots, so I can see how it got here.

Answer: list. **Proposed: KEEP, section 2 Revenue model.** Your decision: ____

### 117. public-content-channels-listed

When I look for where the company and its leaders speak in public, I want to list each channel with address and last post, so I can know where to read what they say.

Answer: list. **Proposed: DROP.** Your decision: ____

### 118. content-themes-listed

When I read the company's and leaders' posts, I want to list the themes they keep returning to, so I can know what they care about and how they talk.

Answer: list. **Proposed: DROP.** Your decision: ____

## Layer 9: Problems (31 jobs, 11 kept or merged)

Starts when: Layers 1 to 8 are done. A problem may only cite answers from them.

### 119. lens-stated-by-company

When I read the company's own statements and posting reasons, I want to find the problems it admits, such as backlogs, complaints and work nobody owns, so I can start from what the company already says hurts.

Answer: list. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 120. lens-hiring-signals

When I compare the roles the company has with the roles it lacks, I want to find work that has no owner, so I can find a problem worth building for.

Answer: list. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 121. lens-measurement-blind-spots

When I look at the numbers the company watches, I want to find where a number hides a failure, so I can find what the company cannot see in its own figures.

Answer: list. **Proposed: DROP.** Your decision: ____

### 122. lens-pricing-and-packaging

When I read prices, tiers, rival prices and trial limits, I want to find unit asymmetries and tier gaps, so I can find pricing that blocks buying.

Answer: list. **Proposed: DROP.** Your decision: ____

### 123. lens-customer-words

When I read what customers say first hand, I want to find their complaints and wishes, so I can ground problems in the buyers' own words.

Answer: list. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 124. lens-channel-and-partner-dependence

When I look at partners and channels, I want to find distribution that depends on one partner, especially a rival, so I can find fragile routes to customers.

Answer: list. **Proposed: DROP.** Your decision: ____

### 125. lens-competitors-and-substitutes

When I look at rivals' moves, substitutes and how sticky the product is, I want to find where the company can be bypassed, so I can find problems that come from outside.

Answer: list. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 126. lens-category-beliefs

When I hold the category beliefs and what would break them, I want to find beliefs that may be false, so I can find problems the whole market overlooks.

Answer: list. **Proposed: MERGE into category-beliefs-listed, section 4 Industry problems.** Your decision: ____

### 127. lens-segment-mismatch

When I compare segments and the offer, I want to find where one offer is pushed at buyers with different jobs, so I can find messages and products that fit nobody well.

Answer: list. **Proposed: DROP.** Your decision: ____

### 128. lens-operational-fragility

When I read founder statements and activities, I want to find single owners and undocumented systems, so I can find work that breaks when one person is away.

Answer: list. **Proposed: DROP.** Your decision: ____

### 129. lens-legal-and-data-provenance

When I look at the data and rules the business depends on, I want to find the exposure, without drawing a legal conclusion, so I can find risks that could stop the business.

Answer: list. **Proposed: DROP.** Your decision: ____

### 130. lens-trust-and-proof

When I compare public numbers and reviews, I want to find inconsistent figures and contaminated reviews, so I can find proof that buyers cannot rely on.

Answer: list. **Proposed: DROP.** Your decision: ____

### 131. lens-missing-growth-loop

When I look at how growth happens, I want to find distribution that does not repeat, so I can find growth that needs new spend every time.

Answer: list. **Proposed: DROP.** Your decision: ____

### 132. lens-history

When I read the company timeline, I want to find pivots, story changes and customers lost and won back, so I can find what the company learned the hard way.

Answer: list. **Proposed: DROP.** Your decision: ____

### 133. problems-merged

When the fourteen lenses have each returned candidates, I want to merge duplicates into one list and keep each with its lenses, so I can work on each problem once.

Answer: list. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 134. problem-level-labelled

When I hold one problem, I want to label it industry level, vertical level or company level, so I can know how specific its evidence is.

Answer: one choice. Runs once per problem. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 135. problem-commercial-position-stated

When a problem has a supported mechanism, I want to locate its primary commercial effect, so I can connect it to the relevant part of the business.

Answer: one choice. Runs once per problem. **Proposed: DROP.** Your decision: ____

### 136. problem-rival-explanations-listed

When I hold the evidence behind one problem, I want to list the other explanations for it, so I can avoid seeing a defect where there is none.

Answer: list. Runs once per problem. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 137. problem-disproof-stated

When I hold one problem, I want to state the evidence that would disprove it, so I can make the problem testable.

Answer: list. Runs once per problem. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 138. problem-size-scored

When I know where a problem sits, I want to score from 1 to 5 how much of the business it touches, so I can rank it without letting difficulty change the rank.

Answer: rating. Runs once per problem. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 139. problem-impact-scored

When I know where a problem sits and the company's figures, I want to score from 1 to 5 what solving it does for the company, so I can rank it without letting evidence strength change the rank.

Answer: rating. Runs once per problem. **Proposed: KEEP, section 3 Company problems.** Your decision: ____

### 140. problem-adversarial-test-run

When a problem has its scores, rival explanations and disproof, I want to argue the strongest case against it in two rounds and record whether it survives, so I can keep only problems that hold up.

Answer: one choice. Runs once per problem. **Proposed: DROP.** Your decision: ____

### 141. build-worth-doing-judged

When a problem has survived or been weakened, I want to judge whether it deserves a build, so I can keep a reviewed no build conclusion as a valid result.

Answer: one choice. Runs once per problem. **Proposed: DROP.** Your decision: ____

### 142. build-decision-named

When a problem is chosen for a build, I want to name the decision, its owner and the intervention the build would inform, so I can make sure the build changes an outcome and is not only a dashboard.

Answer: list. Runs once per problem. **Proposed: DROP.** Your decision: ____

### 143. build-data-needed-listed

When I know the decision a build informs, I want to list the data it needs and where each item comes from, so I can see what must exist before it can run.

Answer: list. Runs once per build. **Proposed: DROP.** Your decision: ____

### 144. build-data-access-level-chosen

When I know the data a build needs, I want to choose the highest access level that exists, from real company data to public proxies to synthetic events, so I can state what the build can and cannot prove.

Answer: one choice. Runs once per build. **Proposed: DROP.** Your decision: ____

### 145. build-first-test-defined

When the data access level is chosen, I want to define the first test and what it proves and does not prove, so I can know the smallest step that gives evidence.

Answer: list. Runs once per build. **Proposed: DROP.** Your decision: ____

### 146. build-stop-condition-stated

When the first test is defined, I want to state the observation that would end the work, so I can stop without sunk cost.

Answer: list. Runs once per build. **Proposed: DROP.** Your decision: ____

### 147. build-learning-needed-listed

When the first test is defined, I want to list the skills and tools I must learn to build it, so I can see the gap to close without shrinking the build.

Answer: list. Runs once per build. **Proposed: DROP.** Your decision: ____

### 148. build-intervention-proposed

When a problem merits investigation and its decision is named, I want to propose one company-specific intervention, so I can define what a hypothetical build would change.

Answer: list. Runs once per problem. **Proposed: DROP.** Your decision: ____

### 149. build-options-compared

When an intervention is proposed, I want to compare it with doing nothing and a manual alternative, so I can judge whether a build adds useful value.

Answer: list. Runs once per build. **Proposed: DROP.** Your decision: ____

## Layer 10: Rahul fit (17 jobs, 15 kept or merged)

Starts when: Problems are done and Rahul's constraints in .claude/docs/job-hunt.md are loaded.

### 150. role-open-checked

When I have found a role, I want to check whether it is open on the employer's own board today, so I can avoid spending time on a closed role.

Answer: yes, no or unknown. Runs once per role. **Proposed: KEEP, section Role box.** Your decision: ____

### 151. role-title-class-set

When I read a role's responsibilities, tools and title, I want to place it in one title class, so I can apply the title rules of my job hunt.

Answer: one choice. Runs once per role. **Proposed: MERGE into role-responsibilities-extracted, section Role box.** Your decision: ____

### 152. role-responsibilities-extracted

When I read a posting, I want to extract the responsibilities in its own words, so I can judge the role by what it does.

Answer: list. Runs once per role. **Proposed: KEEP, section Role box.** Your decision: ____

### 153. role-stack-and-tools-listed

When I read a posting, I want to list the tools and stack it names, so I can see what I would work in.

Answer: list. Runs once per role. **Proposed: MERGE into role-responsibilities-extracted, section Role box.** Your decision: ____

### 154. workplace-type-recorded

When I read a posting, I want to record whether the role is remote, hybrid or on site, so I can apply my remote preference.

Answer: one choice. Runs once per role. **Proposed: KEEP, section Role box.** Your decision: ____

### 155. hiring-locations-recorded

When a posting or its application form limits where the employer hires, I want to record the countries or regions, so I can apply the remote preference without rejecting on location alone.

Answer: list. Runs once per role. **Proposed: MERGE into workplace-type-recorded, section Role box.** Your decision: ____

### 156. location-eligibility-checked

When I know the workplace type and the hiring locations, I want to check whether I can be hired from where I am, so I can stop only on a stated limit and never on a guess.

Answer: yes, no or unknown. Runs once per role. **Proposed: MERGE into workplace-type-recorded, section Role box.** Your decision: ____

### 157. pay-range-recorded

When a posting or a source states pay, I want to record the range with currency and period, so I can tag roles under 60 thousand a year without rejecting them.

Answer: one figure. Runs once per role. **Proposed: KEEP, section Role box.** Your decision: ____

### 158. contract-type-recorded

When I read a posting, I want to record whether the role is full time, part time, contract or internship, so I can know what kind of work arrangement it is.

Answer: one choice. Runs once per role. **Proposed: MERGE into workplace-type-recorded, section Role box.** Your decision: ____

### 159. application-route-recorded

When a role is open, I want to record how one applies, so I can know the exact step I must take.

Answer: list. Runs once per role. **Proposed: KEEP, section Role box.** Your decision: ____

### 160. role-skill-match-rated

When I hold one responsibility next to my proof of work and skills, I want to rate how ready I am for it, so I can see where I am ready and where I must learn.

Answer: rating. Runs once per responsibility. **Proposed: KEEP, section Role box.** Your decision: ____

### 161. build-fit-to-rahul-checked

When I know what a build needs and what I would have to learn, I want to check whether I can build it at its data access level, so I can pick a build I can finish and show.

Answer: yes, no or unknown. Runs once per build. **Proposed: DROP.** Your decision: ____

### 162. apply-decision-made

When role facts and my requirement matches are available, I want to recommend apply, hold for evidence or skip, so I can plan effort while preserving stated constraints and Rahul's control.

Answer: one choice. Runs once per role. **Proposed: KEEP, section Role box.** Your decision: ____

### 163. proof-of-work-picked

When I hold the ranked problems and the builds I could do, I want to pick the one build to make, or none, so I can turn the study into a visible proof of work.

Answer: one choice. **Proposed: DROP.** Your decision: ____

### 164. role-requirements-extracted

When a posting describes qualifications, I want to inventory its actual requirements, so I can check experience, degree and other conditions separately from responsibilities.

Answer: list. Runs once per role. **Proposed: MERGE into role-responsibilities-extracted, section Role box.** Your decision: ____

### 165. role-requirement-match-recorded

When a role requirement and confirmed personal evidence are available, I want to record whether that requirement is met, so I can expose readiness gaps without inventing experience.

Answer: list. Runs once per role requirement. **Proposed: MERGE into role-skill-match-rated, section Role box.** Your decision: ____

### 166. application-instructions-checked

When the application route lists instructions, I want to record which required materials are available, so I can distinguish a viable opportunity from permission to submit.

Answer: list. Runs once per role. **Proposed: MERGE into application-route-recorded, section Role box.** Your decision: ____
