# Fin: master document

First pass, researched 2026-11-19. No independent review. Evidence labels: observed (read on the source), claimed (said by the company or an interested party), inferred (my reading). Supporting records: `Work/job-hunt/company-research/fin/` (staged in Building/batch-seven-research/fin/company-research/fin/).

## 1. Verdict and top three problems

Verdict: the role is open and the content is a strong match for a GTM Engineer (software and evaluation work on sales tools), but access is uncertain: hybrid three days a week in Dublin or London, no published pay, visa and India eligibility unknown. Retain as a research case; relocation and work authorization remain separate unknowns. The company is not an independent startup: it is Salesforce owned.

Top three problems (ranked only by size and impact, all hypotheses):
1. Fin and Salesforce Agentforce sell overlapping products after the merger; account ownership and routing may be unclear (inferred).
2. Outcome pricing at 0.99 dollars makes bills hard to forecast and the resolution definition is vendor set (claimed by competitor blogs).
3. Sales and success staff lack one view joining product usage, call content, Fin performance and CRM (the posting says the team is building this).

## 2. Company at a glance

Identity, checked from the company's own pages and the acquirer's release:
- Fin is the former Intercom. Intercom renamed itself Fin, after its AI agent, in May 2026 (The Next Web; exact date not given). fin.ai says "Originally founded as Intercom 14 years ago".
- Salesforce announced a definitive agreement in June 2026 (about 3.6 billion dollars per press, not in the Salesforce release) and completed the acquisition on 2026-09-10 (Salesforce release and fin.ai blog). Fin sits in Salesforce AI Labs, led by co-founder and chief executive Eoghan McCabe (claimed; the evidence labels only the completion and the brand).
- Brand versus legal: the brand is Fin, a Salesforce company. The employing legal entity is not stated on fin.ai, the careers page or the posting (unknown). The posting still lives on the Greenhouse board named intercom.
- Product: the Fin AI agent, which works on other helpdesks, plus the Intercom helpdesk that Fin can be bundled with. The post acquisition status of the Intercom helpdesk was not stated.
- Scale: more than 12,000 customers (fin.ai) or more than 30,000 companies (Salesforce); 76 percent average resolution claimed; 2 million weekly resolutions claimed. Funding, revenue and headcount not disclosed. Six offices (Berlin, Chicago, Dublin, London, San Francisco, Sydney); 117 open roles, 40 in Dublin, 30 in London.

## 3. What they are trying to achieve

Claimed: be the highest performing AI customer agent, resolving support (and now sales and commerce) conversations end to end on their own Apex models, with outcome pricing. Under Salesforce: a packaged, fast to deploy agent for small and mid-market customers while Agentforce serves larger ones (Salesforce framing via press summary). Recent shipments: Apex 2.0 and Fin 4 (2026-10-07), Operator, Snowflake and Pendo integrations (November 2026). Observed, blog titles.

## 4. Customers and buying situations

Claimed customers: Anthropic, Clay, Lightspeed, Rocket Money, Gamma, WHOOP, Personio, Matterport. Buyers are support leaders replacing or augmenting human support; entry is a 14 day trial and a 0.99 dollar per outcome price, bought with or without the Intercom helpdesk. Buying situations that matter to a GTM Engineer: trial to paid conversion, expansion as resolution rate grows, usage-linked renewal, and competitive displacement of Zendesk, Sierra or Decagon. Inferred; no case study bodies were read.

## 5. Market and competitors

See `vertical-research/competitors-long-list.yaml` (twelve entries). Main rivals: Sierra (enterprise, quote only), Decagon (4.5 billion dollar valuation per one source), Ada, Zendesk AI, Agentforce (the parent; 2.00 dollars per conversation in Fin's own comparison), Freshworks, HubSpot, Giga, Chatbase, plus direct builds on frontier models. All rival detail is from vendor and affiliate pages with an interest; no rival site was read in full.

Pricing: Fin 0.99 per outcome, 50 outcome monthly minimum, 19 dollar seat with Intercom, Pro from 100 a month, Copilot 35 per user, qualifications 9.99 (observed on the pricing page 2026-11-19). Older pages show seats at 29, 85 and 132 dollars; not reconciled.

## 6. The role and what the employer needs

GTM Engineer (Applied AI), Dublin or London, hybrid at least three days in office, requisition JR105132, first published 2026-03-26, updated 2026-11-05, board API returned 200 on 2026-11-19 (observed). Apply page: https://job-boards.greenhouse.io/intercom/jobs/7749323 (page returns 200; the form was not opened). Pay not published for Ireland or UK. Remote not offered. India eligibility, visa and relocation unknown. Location does not reject the role; it is an open cost.

Content: build and ship agents and LLM tools for Sales and Success (account research, call prep, follow-up, renewal risk, pipeline review); Python, Snowflake, React; traces, evaluation sets, human and model graders, replay testing; decide agent autonomy versus rep review; measure conversion, win rate, cycle time, retention; run enablement. Needs 4 plus years of production software, LLM apps used by real users, strong Python and SQL, heavy AI coding tool use. Nice to have: Salesforce, Gong, Outreach, dbt, Airflow, evaluation tools, sales or customer success experience.

Reading: this is internal applied AI engineering for revenue teams, not marketing operations. Four years of production software is the main gap. The posting is eight months old and was refreshed; other GTM roles (Data Scientist, Director Revenue, Senior Director Enablement) are open in San Francisco.

## 7. Ranked problems and gaps

Ranked only by size and impact (decision 237). All conditional.
1. Overlap with Agentforce and unclear account ownership. Size 5, impact 5. Inferred.
2. Outcome pricing unpredictability and vendor set resolution definition. Size 4, impact 5. Claimed by competitors.
3. Product usage, call and CRM data not yet joined for reps. Size 4, impact 5. Claimed by the posting.
4. Rep trust in agent output; edits and ignored suggestions. Size 4, impact 4. Inferred.
5. Headline numbers vendor defined and inconsistent (12,000 versus 30,000 customers; 76 percent). Size 3, impact 4. Observed conflict.
6. Brand and seat price confusion across agent, Intercom helpdesk and Salesforce. Size 3, impact 3. Observed, inferred.

Product gaps are in `product-gaps.yaml`.

## 8. Conditional build proposals

Hypothetical demonstrations on permitted public or synthetic data only. They do not establish company failures, access, adoption or results. Ranked by company impact; none is selected for execution.

1. Account routing and overlap model on synthetic accounts.
2. Bill forecast and resolution definition explainer using public pricing.
3. Account health brief with an evaluation set and representative edit tracking on synthetic usage, call and customer relationship data.

Additional problem questions retained for research, with no current build proposal:

- Agents for reps risk low trust; reps edit or ignore output.
- Headline claims (76 percent, G2 lead, 12,000 versus 30,000 customers) are vendor defined and inconsistent; buyers and competitors challenge them.
- Seat price and brand confusion between the agent, the Intercom helpdesk and the Salesforce relationship.

These three proposals retain the first three items in the existing impact-ranked inventory. They are a bounded research shortlist, not a validated build choice. Proposal one addresses the highest-ranked question; proposals two and three address the next two. The ranking is provisional because internal impact has not been measured.

Only these three are current proposals. Other problems remain research questions; older proposal wording is retained in supporting records as historical. Applications remain deferred. Secfix stays the first active demonstration. Assistant-generated work does not establish Rahul’s own competence.

## 9. Content and channels

Observed on the blog first page (2026-09-10 to 2026-11-12, ten titles): about one post a week, mostly launches (Fin 4, Apex 2.0, Snowflake and Pendo integrations), an event (Pioneer 2026), the acquisition, and thought pieces. Search capture through fin.ai/learn comparison pages (Fin vs Sierra, Fin vs Decagon, pricing comparison) and rival "Fin alternatives" pages. Not reached: post bodies, LinkedIn, X, YouTube. Content angle for Rahul: a public study of how an agent vendor measures resolutions and prices outcomes, or the account health brief build.

## 10. Open questions, reclassified candidates and next actions

- Which legal entity employs Dublin and London staff, and does the Salesforce hiring process apply?
- Visa, relocation or sponsorship for a non European candidate; India eligibility unknown.
- Pay in Ireland or UK.
- Is the search actively open (eight months old) and what does the apply form ask?
- What happens to the Intercom helpdesk and brand?
- Read the Fin 4 and acquisition post bodies.

Next: read the application fields, check the Irish company register and relocation terms, then revisit the ranked problem evidence. Any demonstration remains unselected and waits for the Secfix milestone or Rahul’s explicit change of scope.

## 11. Source map and research record

Full list in `vertical-research/sources.yaml`. Primary: Greenhouse board API (job and board list, saved raw), Salesforce release 2026-09-10, fin.ai home, pricing, careers, blog. Secondary: The Next Web, search results (martech, Techradar, Quartz and others, excerpts only). Interested: competitor comparison and complaint pages. Pages were read as tool summaries, not verbatim. Not reached: LinkedIn, X, YouTube, G2, Trustpilot, Glassdoor, company register, post bodies, apply form. No independent review. Adversarial test: `adversarial-test.yaml`.

### Fact check notes (2026-11-19)

First pass review against saved evidence. Items not fixed in place:

- Evidence disagrees on posting rate (one post a week versus two a week); only the Data Scientist role is placed in San Francisco by the claims file.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01  (full JSON response, saved raw/greenhouse-7749323.json): https://boards-api.greenhouse.io/v1/boards/intercom/jobs/7749323
- s-02  (full list, 117 jobs, saved raw/intercom-board.json): https://boards-api.greenhouse.io/v1/boards/intercom/jobs
- s-03  (page summary; footer and legal entity not present in the extracted text): https://fin.ai/
- s-04  (page summary): https://fin.ai/pricing
- s-05  (page summary; no policy, visa or role titles): https://fin.ai/careers
- s-06  (first page list of ten posts only; post bodies (Fin 4, Salesforce completes acquisition) not read, titles only): https://fin.ai/blog
- s-07  (page summary; no price, no headcount): https://www.salesforce.com/news/?p=95171
- s-08  (page summary; rename in May 2026, 3.6 billion dollars, expected close fourth quarter fiscal 2027): https://thenextweb.com/news/salesforce-acquires-fin-intercom-3-6-billion
- from opportunity.yaml: https://job-boards.greenhouse.io/intercom/jobs/7749323
