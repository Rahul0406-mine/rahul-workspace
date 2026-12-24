# GTM engineering in 2026: a complete walkthrough (condensed)

Source: Patrick Spychalski (The Kiln), YouTube, 2026-09-02, 81:46. https://www.youtube.com/watch?v=3jIhI-joTMc
What it is: an agency co-founder's walkthrough of 12 go-to-market (GTM) use cases, the tools used for them and where he expects the field to go.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position

### Shelf life and credentials
- The information is likely useful for only about 4 to 8 months, because things change so fast. [00:55]
- The way the agency builds these systems changed radically over the past year. [00:55]
- He says not to watch it more than eight months after September 2026. [00:55]
- He co-founded an agency that has done GTM engineering for two to three years. [01:24]
- He was an early employee at Clay. [01:24]
- The agency's clients range from one-person startups to the Fortune 5. [01:24]
- The agency has built hundreds of GTM systems. [01:24]
- It has partnered with most of the larger AI companies. [01:24]
- The systems shown were built, field tested and drove results. [01:54]

### Five tenets
1. Tools and models change fast, so buy and build with that in mind. [02:49]
2. Build systems that are simple and usable. [03:45]
3. The most advanced GTM systems will keep moving toward being run by agents. [06:00]
4. Data is still the core of most GTM systems. [07:25]
5. Every system should have a direct line to more closed-won deals. [08:52]

### Tenet 1: fast change
- Mid-market and enterprise buyers are likely being sold one to two year AI tool contracts, a long time in AI. [02:49]
- Before signing, ask whether the features will still be needed over the contract term. [02:49]
- A tool may become obsolete, be replaced by another, or die because models no longer need it. [02:49, 03:19]
- A system that cannot adapt to new models probably should not be built. [03:19]
- If a model will likely replace a function within two to three months, design the system for that. [03:19, 03:45]

### Tenet 2: simplicity
- "Builder syndrome" (his term): a simple single-use workflow grows into something only its creator can use. [03:45, 04:14, 04:43]
- Example: an inbound enrich-and-qualify workflow keeps gaining features because the builder is excited by it. [04:14]
- Example: GTM engineers post on LinkedIn about 20-function agents that need long instructions only they know. [04:43]
- Team systems should hand the finished output to the user. [04:43, 05:12]
- Example: for a 100-person sales team, each rep opens the sequencing tool to 15 researched prospects with drafted messages and a few signals to add. [05:12, 05:38]
- Adoption is one of the agency's main struggles, and keeping it simple usually solves it. [06:00]

### Tenet 3: agentic
- Systems have become steadily more agentic over three years, which he thinks newcomers of the past year do not appreciate. [06:00, 06:29]
- Workflows used to be built by hand, clicking features and testing repeatedly for hours. [06:29]
- He says none of that manual building will remain within a year. [06:29]
- Every GTM system will be built by an agent connected to tools through MCPs. [06:56]
- Future GTM engineers will orchestrate agents and set the vision for systems. [06:56, 07:25]

### Tenet 4: data
- Care about the data as much as the system, since data sets the system's quality. [07:25]
- Example: with a poor email finder and validator, 50% coverage leaves half the leads unused. [07:25, 07:54]
- Data quality varies hugely between providers. [07:54]
- Aggregating providers in waterfalls can raise coverage well above what tools like ZoomInfo or Apollo give. [07:54, 08:23]
- Waterfalls should follow your own internal data guidelines. [08:23]
- Use the best data providers you can find. [08:23, 08:52]

### Tenet 5: revenue
- The fun builds are not always the ones that create pipeline and closed deals. [08:52]
- Thousands of new AI GTM tools appear yearly, so judge hard whether each really leads to revenue. [09:20, 09:48]
- Example: an AI SDR sounds ideal because it tests campaigns, messaging and audiences and does the outreach. [09:48, 10:14]
- In practice AI SDR tools fall far short of expectations. [10:14, 10:43]
- AI SDR check: where the data comes from, since a weak provider rules the tool out. [10:14]
- AI SDR check: whether the messages are AI slop, reflect the product and have the right language nuance. [10:14, 10:43]
- In outbound copy every syllable, line break and dash affects whether people keep reading. [10:43]
- The most discerning GTM teams will do best, especially with many sellers cashing in on the AI boom. [11:10]

### Shape shared by every system
1. Source data: CRM records, inbound leads or outbound lists from providers such as ZoomInfo. [11:39]
2. Enrich: find more information from the seed data, for example on people who submitted a web form. [12:00]
3. Orchestrate: structure the data so it can go to the output, such as a Slack message or an email. [12:00]
4. Reason: an LLM infers things about the company from the combined data. [12:27]
- The reasoning layer is the only part that changed drastically. [11:39, 12:27]
- The reasoning layer made systems much more scalable and effective. [12:56]

## Actions and next steps
- Learn Claude Code and other CLI tools, which he calls essential for running a modern GTM org. [01:19:56, 01:20:25]

## The 12 use cases

### 1. ICP definition
- Clients from seed stage to enterprise often define the ICP by guesswork among executives. [13:25]
- Today's data and LLMs make that guesswork unnecessary. [13:54]
- Hypothetical: Chobani launches B2B SaaS and 90% of inbound forms come from pre-seed to Series A companies. [14:24]
- In it, mid-market is about 5% and enterprise 1% to 5% of inbound. [14:51]
- In it, Series A customers stay only three to four months. [14:51]
- In it, enterprise customers stay five years on average, so they are the better ICP despite low volume. [15:20]
- Method: use past closed-won deals from the CRM to shape the ICP. [15:49]
- About 100 closed-won deals is more than enough for significance; his slide shows 500. [15:49]
- Use deals that have run their course or run for a long time. [15:49, 16:18]
- Feed all CRM deal information to an LLM and ask which attributes predict longer retention. [16:18]
- It is quick, cheap to do in-house and needs no agency. [16:18]
- It needs CRM data that is clean, fairly current and accurate. [16:18, 16:48]
- Such analyses usually surface findings that intuition or an analyst might miss. [16:48]
- With too few deals (common early on and with high contract values), test messaging on different ICPs. [16:48, 17:09]
- A high response rate shows that group at least feels the problem the message addresses. [17:09]
- Many clients had not tried LLM analysis of past deals for ICP work. [17:39]

### 2. Account scoring
- Even billion-dollar clients often score accounts by guesswork. [18:05]
- Typical failure: RevOps asks sales for a gut-feel formula. [18:05]
- The formula uses a few facts such as revenue, company size and one technology. [18:35]
- It is checked on two or three companies and then left. [18:35]

| Model | How it works | Time |
|---|---|---|
| Deterministic | Fixed points for ranges, such as funding of $50M to $100M versus $100M to $500M | [19:01] |
| Agentic | An agent scores from written heuristics and exceptions | [19:26] |
| In between | An agent runs the equation, handles exceptions and explains the score to reps | [19:26, 19:55] |

- The agentic model can work surprisingly well. [19:26]
- The in-between model is the one the agency often runs. [19:55]
- With millions of ICP companies, agentic scoring may cost too much, so use deterministic. [20:15]
- When allocation of sales capacity must be very precise, agentic or in-between may be worth it. [20:15, 20:40]
- Keep two separate scores, firmographic and signal. [20:40]
- Firmographic score: slow-changing facts such as industry, location and headcount, used for basic fit. [20:40, 21:09]
- Signal score: fast changes that may call for quick action. [21:09]
- Signal example: a new RevOps hire. [21:09]
- Signal example: buying technology that complements yours. [21:09]
- Signal example: a financial disclosure in a 10-K. [21:39]
- Run the firmographic score first, then the signal score. [21:57]
- Example: on a 0 to 100 scale, drop below about 40 and make 90 to 100 tier one. [21:57]
- A strong cluster of signals can lift a tier two account into tier one outreach. [21:57, 22:26]
- A signal score change should notify the rep. [22:26]
- Do not score yes or no around one cutoff; use at least three tiers. [22:26, 22:57]

| Tier | Treatment | Time |
|---|---|---|
| 1 | Heavy SDR and sales time, manual or human-in-the-loop | [22:57, 23:23] |
| 2 | Automated sequence or SDR email, plus calls | [23:23] |
| 3 | Good fit, fully automated sequence | [23:23] |

- Common mistake: set a score once and never revisit it. [23:52]
- Calibrate with 10 to 20 sure-fit accounts and 10 to 20 sure non-fits. [23:52, 24:20]
- Example: for enterprise SaaS, Google is a sure fit and an underwater welding firm a zero. [23:52, 24:20]
- Sure fits should always score 10 and non-fits 0; close every gap, using the agent to find it. [24:20, 24:49]
- The hard cases are the middle ones, such as telling a 1 from a 2 out of 10. [24:49]
- Then test uncertain accounts against your own guess. [24:49]
- The system is good when the agent's reasoned answers consistently match or improve on your guesses. [24:49, 25:19]

### 3. Signals
- "Signal" is overused by people who do not understand what it is. [25:19]
- Companies often bought black-box platforms such as 6sense just to have signals. [25:19, 25:47]
- Such platform data is often vague and not fully actionable, though sometimes helpful. [25:47]
- Too many alerts create noise that reps learn to ignore. [25:47, 26:15]
- Example: ten signals across all ICP accounts can send reps 10 to 50 Slack messages a day. [26:15]
- He stops opening channels that send constant low-value messages. [26:45]
- Signals should feel like real alerts that reps are keen to act on. [26:45]
- Decide precisely which signals to track, their priority and how they shape the account view. [27:12]
- Rank by funnel position: a website visit shows more intent than a funding round. [27:12, 27:35]
- Weight signals differently even at the same funnel level. [27:50]
- Example: for Salesforce, a job post seeking a new CRM beats a funding round, so they should not both weigh 10. [27:50]

#### Signal: website visits
- It has worked across many accounts from startup to enterprise. [28:16]
- It takes little time to set up and is highly recommended. [28:16]
- It complements other signals, for example a visit two days after a sales call. [28:41, 28:53]
- Such a visit may mean they are reading case studies or showing a superior. [28:53]
- Tool: RB2B, which de-anonymizes website visitors. [28:53]
- No visitor platform is perfect, and RB2B sometimes returns random people. [28:53]
- Example of a doubtful match: a barista showing up on a CRM vendor's site. [29:22]
- Run visitors through qualification to cut noise. [29:22]

#### Signal: job listings
- He calls it the most underrated signal. [29:22]
- Using only the presence of a job post is the wrong way; the value is in the text. [29:52]
- Example of the weak use: Salesforce contacting any company with a RevOps opening. [29:52]
- Posts can reveal new tech, initiatives and regions. [30:19]
- Hundreds of posts from one company can paint a picture of its internal plans. [30:19]
- Tool: Centrion (name not checked), a job-listing aggregator that infers company information. [30:19, 30:48]
- Example: it showed inside information about a company he knows well, including things that later happened. [30:48, 31:14]
- Build your own model for this or use Centrion. [31:14]
- Centrion has a large database with historical listings, which are hard to source. [31:14]

#### Signal: champion tracking
- It is one of the highest-converting signals the agency has built. [31:44]
- It is very easy to set up. [31:44, 32:40]
- Method: put all past contacts and customers from Salesforce or the warehouse in a table and alert on job changes. [31:44]
- Include only people neutral or positive about your product. [31:44, 32:12]
- People tend to rebuy what they used before, especially for fairly basic tools. [32:12]
- He reports seeing conversion rates of 90% or more. [32:12]
- A Clay table can do it. [32:40]

#### Signal: product usage
- Product-led (PLG) companies often leave usage data unused for outreach. [32:40]
- Example: a client with about 70,000 free signups a week would not notice 15 from Google. [32:40, 33:05]
- Detect many signups from one company. [33:05]
- Detect feature combinations that predict purchase of a third feature. [33:32]
- Pitch a manager on moving their 15 free users to an enterprise plan. [33:32, 33:52]
- The pitch's argument is that the manager now has no control over what those users do with the product. [33:52]
- Usage signals from the CRM and warehouse also help renewals. [33:52]
- For service or high-value businesses, mine client Slack, Gmail or Intercom service messages for trends and if-then rules. [33:52, 34:20]

#### Signal: custom signals
- The most useful signals are usually unique to your company. [34:20, 34:45]
- A signal every competitor uses, such as a Y Combinator raise, gets a prospect 10 to 30 similar pitches and no reply. [34:45]
- Deep product usage and ICP data are usually where unique signals are found. [35:14]
- Hypothetical: an influencer brand-deal agency spots accounts jumping from 10 to 100k followers before others do. [35:14]
- Unique signals take more thought but return significantly more, as seen across clients. [35:42]

### 4. List building
- List building changed a lot in the past year and a half, and costs fell sharply. [35:42, 36:10]
- Data sets once $50,000 a year can now cost a couple hundred dollars a month, unlimited. [36:10]
- Example: Adam Robinson's Molt Sets (name not checked), about $30 a month for unlimited data. [36:10]
- Data is a race to the bottom and will keep getting cheaper. [36:10]
- The audience decides how to build the list. [36:34]

#### LinkedIn-based audiences
- This fits customers who are at least semi-active on LinkedIn and easy to research there. [36:34]
- Tools: Clay's company and people scrapers, Blitz API or Deepline, which he says share one data set at different depths. (name not checked) [36:34]
- For basic industry and size lists, use Blitz API, a couple hundred dollars a month for unlimited quality data. [37:04]
- For tech stack, 10-K scraping and financials, use Clay or Deepline. [37:04, 37:28]
- They combine: build the list in Blitz API, then enrich in Deepline or Clay. [37:28]

#### Local businesses
- Local leads have a physical location and are rarely active on LinkedIn, such as dentists, auto body and HVAC owners. [37:28]
- Base list: Serper (a Google scraper) or Clay's Google Maps source. [37:28, 37:57]
- Example: start with every HVAC company in the US, then filter. [37:57, 38:14]
- Narrow by specialty with an AI search tool such as Exa or Parallel. [38:14]
- Find emails and phones with Deepline waterfalls. [38:14]
- Many small or less online companies have no email in any database. [38:34]
- If waterfalls underperform, scrape the company website or Better Business Bureau for a contact email. [38:14, 38:34]
- Validate scraped emails (ZeroBounce) to protect deliverability. [38:14, 38:34]

#### Ecommerce stores
- Stores need their own data provider, and the available detail is large. [38:53]
- Available data includes average product price, estimated sales and popular products. [38:53]
- Product pictures, sales numbers and website traffic are also available. [39:14]
- Clay has a good ecommerce database, believed to be built on Store Leads, which can be used directly. [39:14]
- Example campaign: for a site-speed client a year or two ago, pull each store's product price, estimated monthly sales and site speed. [39:38]
- The email argued that 500 ms of added speed could lift conversion 7%, with the revenue gain calculated per store. [40:05]
- The offer cost about $5,000, which made it an easy decision. [40:05]

#### Public-record industries
- Government contractors and regulated, registered businesses appear in public databases that are legal to scrape. [40:27]
- Get Claude to code a Python-based scraper, or else pull down the database itself. [40:27]
- Octoparse is another way to build a scraper. [40:49]
- Data vendors sell the same data for more, so hire someone to scrape rather than pay about $50,000. [40:49]

#### When nothing else works
- Find public databases to scrape. [40:49]
- Build the list from web search with Exa or Parallel. [41:12]
- Write Python scripts to scrape sites instead of doing it manually. [41:12]
- Example: a script went through professional databases (he calls them doctors, to hide the client), found emails and validated them. [41:12, 41:40]

### 5. Fully automated outbound
- It does not work for everyone, so check whether another approach fits better. [41:40, 42:09]
- Fit: low contract value and a large prospect pool, where manual writing has poor return and testing does little damage. [42:09, 42:38]
- Clients who fit that profile have had a lot of success with it. [42:38]
- Fit: message-market fit is proven and SDR intervention is no longer needed. [42:38, 43:04]
- Stack: list building as above, Clay for enrichment and workflow, then a template. [43:04]
- Send with Smartlead or Instantly, which he calls the best email sequencers. [43:04]
- Clay covers qualification firmographics such as industry, funding and revenue. [43:30]
- Clay can scrape 10-Ks and find recent news for personalization. [43:30]
- Clay can find contacts and rank them by seniority. [43:30]
- Skip any enrichment that does not affect scoring, qualification or the message. [43:30]

#### Copywriting
- Do not let agents write the copy; he calls good copy more art than science. [43:55, 44:25]
- Hire a highly regarded copywriter and turn their copy into a template. [44:25]
- Agents fill variable sentences or part sentences in the template, Mad Libs style. [44:25, 44:47]
- Example split: about half static, such as the value proposition, with a dynamic opening on why you are reaching out. [44:47]

#### Deliverability
- About 60% to 70% of companies the agency talks to have deliverability problems. [44:47]
- Fix deliverability before anything fancier. [45:18]
- Do not send from the primary email. [45:18]
- Send no more than about 15 to 20 emails a day per inbox. [45:18]
- Use multiple inboxes, no more than three per account. [45:18]
- Hire someone (Upwork or part-time) to set up Google and Microsoft inboxes by hand. [45:48]
- Avoid private-server email providers (about $5 an inbox), which often fail. [45:48, 46:17]
- A failed inbox cannot just be replaced, because new ones need two weeks of warm-up. [46:17]
- His early private servers crashed and lost him money. [46:32]
- One bad user can bring down a whole private server. [46:32, 47:01]
- Split inboxes 50/50 Google and Microsoft to use provider matching. [46:32]
- Smartlead and Instantly handle warm-up and provider matching. [46:32]

#### Iteration and failure causes
- Most remaining work is adjusting lists, keeping deliverability high and testing copy, personalization and offer. [47:01]
- If enough testing gets nothing, the problem may be the product or offer. [47:01, 47:24]
- Commoditized offers such as insurance or recruiting can struggle to get replies. [47:24]
- The offer made in exchange for a call has driven the biggest response-rate changes. [47:24]
- The first sentence also matters greatly, since most read no further if it is bad. [47:52]
- AI slop is spotted instantly and skimmed past. [47:52]

### 6. Human-in-the-loop outbound (GTM copilots)
- Same as automated outbound, but a person audits or edits at some point. [47:52, 48:15]
- The human touch makes a major difference in results for some companies. [48:15, 48:38]
- A person can call a prospect or follow up informally. [48:38]
- His casual hand-written messages do much better than formulaic AI outbound. [48:38]
- Sourcing, enrichment and research are the same as in automated outbound. [49:05]
- Sequencer is often Outreach, Salesloft or Apollo. [49:05]
- Usual mode: an SDR or BDR edits the drafted message and sends it. [49:05]
- Alternative for cautious clients: AI only preps research and the rep writes from scratch, which also works well. [49:05, 49:31]

### 7. Inbound forms and routing
- Many company forms ask for 10 to 20 fields. [50:00]
- Conversion drops fast with each extra field, and cutting fields can double or triple it. [50:28]
- Ask only name and work email, and enrich the rest. [50:28, 50:57]
- Enrichment can fill company, size, industry, job title and phone. [50:57]
- Keep "how did you hear about us", which enrichment cannot fill. [50:57]
- Fields can only be removed with near 100% enrichment coverage, or leads are lost. [51:27]
- Example: 70% coverage would throw away 30% of leads. [51:27]
- Use a Clay or Deepline waterfall, or both together. [51:52, 52:17]
- Near-full coverage is possible in some industries such as B2B SaaS, not all. [51:52]
- Keep routing in the CRM for most cases. [52:17]
- Route after enrichment, so routing does not act on missing or wrong data. [52:17, 52:45]
- PLG companies should audit product signup fields the same way, since more fields mean fewer signups. [52:45]

### 8. Meeting automation
- The agency builds two for most clients: pre-meeting prep, and post-meeting follow-up with CRM updates. [53:08]
- Pre-meeting needs a call recorder and a decent enrichment provider. [53:08]
- Prep combines past calls, emails and Slack messages with external firmographics and signals. [53:32]
- Build it as a Claude skill connected by MCP to Slack, email, the call recorder and a data API such as Deepline. [53:32, 54:01]
- The output covers past contact, planned topics, follow-ups sent and attachments to review. [54:01]
- The skill can ship to sales reps inside a plugin, where they call it manually. [54:01, 54:30]
- To run it automatically before every meeting, host it on Railway so it runs with computers closed. [54:30]
- The hosted version sends the prep to reps in Slack or Teams with no manual step, which he prefers. [54:30, 54:56]
- Post-meeting uses a similar design plus an agent connected to the CRM. [55:16]
- Mid-market and enterprise should at least have a person accept or decline updates in Slack or Teams. [55:16, 56:07]
- Reps enter CRM data inconsistently or not at all. [55:38]
- The agent can update deal status and next steps and create activities and tasks. [55:38]

### 9. Proposal drafting
- The agency does this internally and has built it for many clients. [56:07]
- Manual proposal drafting should be a thing of the past. [56:07]
- Build a Claude skill from past proposals and feed it a discovery call transcript to get a Google Doc. [56:07, 56:34]
- Connect a Google Docs MCP so the output can be edited. [56:34]
- The agency removed AI phrasing from its skill, so the output is hard to spot as AI, and says this is easy. [56:34, 57:04]

### 10. ABM asset generation
- ABM has a high-touch outbound side, done heavily where contract values are large. [57:33]
- The GTM copilot motion is usually best for it. [57:52]
- The other side is making assets, examples or demos to impress high-value accounts. [57:52]

| Option | Use | Trade-off | Time |
|---|---|---|---|
| Claude Design | Upload brand assets to get slides, PDFs and ads | Lowest effort, but its look is increasingly recognizable | [58:20, 58:49] |
| Claude skills with design MCPs | Custom assets that look human; also used for LinkedIn content | Takes hours and many iterations | [59:13, 59:36, 01:00:32] |
| Canva, Higgsfield, Recraft interfaces | Quick one-off designs with no skill or MCP | | [01:01:27] |

- Claude Design suits audiences that do not know or care about the AI look. [58:49, 59:13]
- Do not have Claude build assets from scratch, which gives poor, inconsistent results. [59:36]
- Use MCPs built for design. [59:36]
- Tool: Hyperframes, free and easy, good for motion such as GIFs and short videos. [01:00:05]
- Tool: Higgsfield AI, for basic design up to long videos to send prospects. [01:00:05]
- He thinks Higgsfield reached about $700 million ARR in about eight months. [01:00:05]
- Make a separate skill for each asset type, such as images, slide decks and GIFs. [01:00:32]
- Roll the skills out as a plugin, alone or inside a wider sales plugin; this is the recommended option. [01:00:32]
- The agency also uses it to make tutorials with GIFs and images for clients. [01:00:59]

### 11. Event plays
- Event plays are among the highest-converting and are often overlooked. [01:01:27]
- Virtual events get the basics: follow-up emails, LinkedIn connections and a tailored campaign. [01:01:51]
- In-person step 1: scrape every LinkedIn post that mentions the event, such as Dreamforce. [01:01:51, 01:02:16]
- Step 2: filter with Claude for posters who are actually attending. [01:02:16, 01:02:44]
- Step 3: qualify those posters in Clay. [01:02:44]
- Step 4: message qualified people that you are both going and would like to compare notes. [01:02:44]
- Illustration: 10,000 posts, 5,000 attendees, perhaps 500 qualified. [01:02:44]
- Client result: about 30 positive replies from 100 or 200 messages before Dreamforce. [01:03:14]
- That client had more meetings than it could attend. [01:03:14]
- It got a lot of closed-won revenue from the play. [01:03:14]

### 12. CRM hygiene and enrichment
- He calls this arguably the most important use case. [01:03:38]
- It is a major problem for mid-market and enterprise, and growing startups will hit it too. [01:03:38, 01:04:00]
- Years of old rules, hierarchy problems and stale data pile up. [01:04:00]
- A one-time cleanup goes stale within a year. [01:04:00]
- A continuously updating system can solve this for good. [01:04:00]

| Data problem | Meaning | Time |
|---|---|---|
| Stale | Found years ago (his example: 2015) and probably wrong now | [01:04:00] |
| Incorrect | Entry errors or wrong provider data, such as industry or revenue from ZoomInfo or Apollo | [01:04:30] |
| Empty | Missing email, headcount or location | [01:04:59] |
| Unstructured | Mixed formats, such as headcount with and without a year, which hinders analysis | [01:04:59, 01:05:29] |

- It is simple in theory but hard in CRMs with millions of records, such as at multi-billion-dollar firms. [01:05:29]
- Start by importing a low-stakes list into a tool like Clay. [01:05:29, 01:05:56]
- CRM enrichment is fragile: hierarchy, deduplication, parent-child rules and workflow errors. [01:05:56, 01:06:24]
- Normalize data first so that variants such as "fintech" and "financial technology" are not flagged as different. [01:07:18]
- An agent comparison can treat such variants as the same; rigid matching causes false updates. [01:07:18, 01:07:46]
- For emails and phones, validate first, then waterfall only the failures. [01:06:24, 01:06:49]
- Example: of 100 accounts, only the 50 or so emails that fail validation go to the waterfall. [01:06:24, 01:06:49]
- For fields like funding rounds, enrich first, then compare with the CRM value. [01:06:49]
- Use Clay: runs can be reviewed before pushing, and it is safer and more compliant than Claude. [01:07:46]
- Clay's Salesforce integration pushes deterministically, field to field. [01:08:09]
- A well set up Clay flow keeps enriching new records from imported list views. [01:08:09, 01:08:37]
- It only needs changes if the enrichment data changes in a major way. [01:08:37]

## Tools in current use

### Claude
- He calls Claude the most powerful tool in GTM tech now and expects agentic CLIs to stay. [01:09:07]
- Anthropic keeps shipping things that help GTM builders. [01:09:07]
- Build a Claude plugin of GTM skills for the whole sales team. [01:09:26]
- Proposals, follow-ups and CRM updates should be controlled by someone who understands systems, not by each rep. [01:09:50]
- On a Claude team plan, everyone who joins gets the plugin immediately. [01:09:50]
- A setup skill walks each user through installing the MCPs they need. [01:10:14]
- He sees plugins as the best current way to build with Claude for large GTM teams. [01:10:14]

### Clay
- Clay is an orchestration layer with infrastructure you would otherwise build yourself. [01:10:41]
- It runs hundreds of thousands of rows concurrently, which is hard to do yourself with APIs. [01:10:41]
- It has built-in audiences and functions. [01:10:41, 01:11:09]
- Its MCP lets Claude build Clay systems, with each run visible in Clay. [01:11:09]
- Its marketplace has hundreds of data providers. [01:11:09]
- Pricing is complex (action and data credits), so size the build before buying. [01:11:37]
- Estimate cost with a credit calculator, such as the one on Clay's website. [01:11:37]

### Other tools

| Tool | Use | Time |
|---|---|---|
| Deepline | MCP aggregating data providers for Claude workflows, great coverage and waterfalls | [01:12:04] |
| Blitz API | $500 a month unlimited LinkedIn data, same quality he believes as pricier plans | [01:12:04, 01:12:25] |
| Serper | Google Maps scraper | [01:12:25] |
| RB2B | Website de-anonymization | [01:12:25] |
| Instantly, Smartlead | Automated outbound: email infrastructure, out-of-office, replies, warm-up | [01:12:37] |
| Outreach | Sequencer for large sales teams running GTM copilots | [01:12:37] |
| lemlist | Probably the favorite multichannel sequencer | [01:12:37] |
| Railway | Hosting projects built with Claude | [01:14:04] |
| Centrion (name not checked) | Job signals | [01:14:04] |
| n8n | Complex workflows beyond Clay's scope, good MCP | [01:14:04] |
| Gong | Enterprise sales intelligence, used by larger clients | [01:14:33] |
| Fathom | Note taker that is visible in calls | [01:14:33] |
| Granola | Note taker not visible in calls; he thinks it keeps only a summary, not the transcript | [01:14:33] |
| Gamma | Slide decks, now mainly through its API inside workflows | [01:14:55] |
| Snowflake, Segment, BigQuery, Databricks | Data warehouses and lakes clients use for product data | [01:14:55] |

- Multichannel sequencing risks a LinkedIn ban, since LinkedIn hates automation. [01:12:37]
- Some people on his team use both Fathom and Granola. [01:14:33]

### CRMs
- CRMs will stay important and AI will not replace them soon, given their depth. [01:12:37, 01:13:03, 01:13:24]
- CRMs may get much more expensive. [01:13:36]
- They have many built-in features that are easy to overlook. [01:13:36]
- They have great MCPs. [01:13:36]

| CRM | His view | Time |
|---|---|---|
| Salesforce | Usually great for enterprise, with many niche features | [01:13:36] |
| Attio | The most AI-forward, but missing key enterprise features | [01:13:36] |
| HubSpot | Used at The Kiln: simple, enough features, good MCP, very AI-forward | [01:13:36, 01:14:04] |

### Will Claude Code replace Clay?
- He disagrees with the claim that Claude Code will replace Clay completely. [01:15:21]
- Clay's moat is its data-provider marketplace, which he doubts Anthropic will try to copy. [01:15:47]
- He puts Anthropic's value at probably nearly half a trillion dollars, with many other priorities. [01:15:47]
- Clay also has strong platform engineering. [01:16:14]
- Clay has a compliant interface that large enterprises need. [01:16:14]
- Claude Code has the most powerful models. [01:16:14]
- Claude Code is very flexible. [01:16:14]
- For certain workflows Claude Code is far cheaper than Clay. [01:16:14, 01:16:43]
- It connects to tools and data providers, and Supabase or Google Sheets can mimic Clay's interface. [01:16:43]
- CRM updates: Clay is best for now, since agents should not yet run freely in a CRM. [01:16:43, 01:17:13]
- He hopes Claudeforce (name not checked) may solve the CRM safety issue. [01:16:43]
- Data: Claude with Blitz API or Deepline can often replace Clay's data. [01:17:13]
- Some providers remain a Clay moat, such as HG Insights for tech stack. [01:17:13]
- Claygent's native models cannot be bought off the shelf, but Claude is probably enough for many cases. [01:17:41]
- Engineering: Clay is probably still best for CRM cases; lists and campaigns are easy to build in Claude. [01:17:41]
- Example: Eric Nowoslawski uses Claude Code to send millions of emails a day for clients. (name not checked) [01:17:41, 01:18:11]

## Where it is going
- Agents will eventually run everything, with no pointing and clicking. [01:18:11]
- Agents will take on more and more intellectual work over time. [01:18:11]
- Agents already build and test workflows and run outbound campaigns. [01:18:41]
- Agents will in time write copy, analyze campaigns, retest and create new audiences. [01:18:41, 01:19:04]
- The GTM engineer's role becomes tastemaker who sets up and orchestrates agents. [01:19:04]
- Smaller companies are already doing this; enterprises lag. [01:19:04, 01:19:31]
- GTM tools are becoming agentic platforms or plug-ins to them. [01:19:31]
- Many companies will become just an MCP, which can still make good money. [01:19:31]
- Agents will optimize workflows, such as rewriting weak campaigns. [01:19:56]
- If later-stage deals close less, agents may analyze calls and suggest changes. [01:19:56]
- The edge will come from discerning, data-based GTM people who prompt and build with craft. [01:20:25]

## Side topics
- He sells what is discussed: his agency builds GTM systems for hire, and he invites enquiries. [01:24, 01:21:25]
- He used to work at Clay, has friends there, and says he may be biased about it. [01:15:21]
- He offers The Kiln's internal Clay credit calculator to viewers who ask. [01:11:37]
- Centrion is run by his friend Rafael; he says he is not paid to mention it. (name not checked) [30:19]
- Eric Nowoslawski, whom he praises, is his friend. [01:17:41]
- He planned to buy Salesforce stock while it was down on AI fears, but it rose after an Anthropic partnership first. [01:13:03, 01:13:24]
- He may put the prompt that removes AI phrasing in the video description; the supplied description does not include it. [57:04]
- This video is higher level than many of his others, which demo how to build systems. [01:20:56]

## Left out
- Greetings, the plan for the video, recaps and sign-off: no information. [00:00, 02:24, 01:20:56]
- Cat interruption, editing remarks and self-corrections: no information. [50:00, 01:15:47]
- The inbound conversion graph he says he will insert: shown on screen, not in the captions. [50:00]
- The account score and ICP visuals: shown on screen; only the spoken figures are kept. [14:51, 24:49]
- He says a funding round is "further down" the funnel than a visit; written as visits showing more intent, which is what he means. [27:35]
- He says the self-reported source field ("how did you hear about us") is not one you can fill "manually"; written as enrichment cannot fill it, per context. [50:57]
- Captions say "Six cents" and "Sixth Sense", written 6sense. [25:19, 25:47]
- Captions say "Centrion" and "Centurion", written Centrion (name not checked). [30:19, 01:14:04]
- Captions say "molt sets", written Molt Sets (name not checked). [36:10]
- Captions say "deep line" and "Deep Lime", written Deepline. [36:34, 01:12:04]
- Captions say "K1 scraping", written 10-K scraping. [37:04]
- Captions say "server", written Serper. [38:14]
- Captions say "zero bounds", written ZeroBounce. [38:14]
- Captions say "ecomscored", written ecommerce. [39:14]
- Captions say "store leave", written Store Leads. [40:05]
- Captions say "smart leader" and "smartly", written Smartlead. [43:04, 46:32]
- Captions say "called skill", "claud", "clawed" and "cloud", written Claude. [53:32, 56:07, 01:09:50]
- Captions say "CloudCode" and "Cloud Code", written Claude Code. [01:16:14, 01:20:25]
- Captions say "GTM Copile", written GTM copilot. [57:52]
- Captions say "bid market", written mid-market. [55:16]
- Captions say "Lemless", written lemlist. [01:12:37]
- Captions say "Adio", written Attio. [01:13:36]
- Captions say "clawed force" and "Claude Force", written Claudeforce (name not checked). [01:13:24, 01:16:43]
- Captions say "Eric Nosplowski", written Eric Nowoslawski. [01:17:41]
