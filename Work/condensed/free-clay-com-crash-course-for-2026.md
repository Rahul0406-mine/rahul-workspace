# Clay.com crash course for 2026 (condensed)

Source: Matt Lucero, YouTube, 2026-05-19, 35:06. https://www.youtube.com/watch?v=jEkDgA8hPmo
What it is: a tutorial on Clay, building one outbound workflow from lead list to email campaign, then adding signals.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
Clay's updates to features and pricing since his video of a bit over a year earlier prompted this new tutorial. [00:00]
He has since used Clay longer and taught it to people on his team. [00:00]
- Credential: Clay is one platform behind over a million cold emails a month for his agency and its clients. [00:00]
- Credential: just under 5,000 sales meetings booked for his agency and its clients. [00:00]
- Clay is a data orchestrator: one canvas connecting the data, validation and sending tools in a go-to-market stack. [01:27, 01:56]
- Using tools separately is painful and makes automation and joint working hard. [01:56]
- Much of Clay's value is pulling in specialist tools, more than its own scraper or email sender. [03:53, 04:23]
- Specialist tools usually beat tools that try to do everything. [04:23]
- He prefers exporting to a standalone sequencer such as Smartlead over sending from Clay. [27:21, 29:27]
- Clay's sequencer suits small account-based campaigns and avoids needing many other tools. [28:28]
- For 1,000, 5,000 or 10,000 cold emails a day, he recommends your own sequencer such as Smartlead or Instantly. [28:28]

## Workflow order
1. Scrape a lead list. [00:29, 34:18]
2. Check with AI that each lead fits. [00:58, 34:18]
3. Find work emails. [00:58, 34:18]
4. Validate the emails. [00:58, 23:07]
5. Push the leads to a sending tool or campaign. [00:58, 34:18]
- His typical volume for this flow is tens or hundreds of thousands of people. [34:18]
Clay's strength as he sums it up: scraping, scoring and working on leads with hundreds of tools in one place. [33:49]
Automated rules can push leads to campaigns, ping Slack or sync with a CRM. [33:49]

## Platform overview

### Uses
- Listed use cases include CRM enrichment, outbound, automated inbound, account research and territory planning. [01:27]
- CRM: connect it to Clay and re-enrich its data with other tools. [02:26]
- Outbound: scrape, enrich and validate leads, then run campaigns. [02:26]
- Email campaigns inside Clay were added in the last few months or so. [02:26]

### Pricing
- Plans now run from free to custom. [02:55]
- A change in roughly the last 12 months added action credits. [02:55]
- You can pay Clay for data, or bring your own API keys and pay action credits for activity in the platform. [02:55]
- He records on a legacy plan, so action limits do not bind him. [15:33]
- The Launch plan shown has 2,500 data credits. [09:43]
- Scraping people with Clay's native search used no data credits. [09:43]
Data credits are Clay's main billing unit. [09:43]

### Features

| Feature | What it does | Time |
|---|---|---|
| Workbooks and tables | The core canvas where workflows are built | [03:24, 03:53] |
| Find leads | Clay's own scraper or third-party sources | [03:53] |
| Signals | Alerts into a table or CRM on job changes, new hires or job postings | [04:52] |
| Ads | Builds audiences and ad campaigns; his plan does not include it | [05:21] |
| Campaigns | Cold email from Clay; he believes it is a white-labelled Smartlead | [05:21, 27:21] |
| Claygents | AI agents or web scrapers that run through tables | [05:21] |
| Functions | Reusable groups of enrichments or workflows, such as your own waterfall | [05:50, 33:19, 33:49] |
| MCP | A plugin connection to Claude or ChatGPT | [05:50] |
| Sculptor | Built-in AI assistant that takes plain English instructions | [06:19] |
| Claygent templates | Build your own agent and run it in tables | [33:19] |

### Lead sources

| Need | Tool | Time |
|---|---|---|
| Lookalike list | Ocean | [04:23] |
| Local businesses | Google Maps | [04:23, 09:14] |
| Small businesses | Openmart | [04:23] |
| Companies using specific enterprise technology | HG Insights | [04:23] |

### Integrations
The tools section covers AI, data enrichment, company enrichment and work email finding. [12:15]
- Clay has hundreds of enrichments, grouped in categories under "view all enrichments". [12:15]
- AI tools can scrape or generate videos. [12:15]
- There are pages of native integrations, usable with a click. [12:15, 12:45]
- A tool without a native integration can be called through its API. [12:45]
- Example: Lemlist for email sequences. [12:45]
- Example: ZoomInfo for pulling in data. [12:45]
- Example: Prospeo for phone numbers. [13:14]
- Example: RB2B for website data. [13:14]

## Step 1: build the lead list
- Example target: people who became CMO in the last three months, who likely have marketing budget to spend. [06:49]
- Prompt Sculptor for recently promoted US CMOs; it asks clarifying questions first. [07:18, 07:28]
- Added filter: company size of 11 to 200 employees, to skip tiny companies. [07:28, 07:55]
- Sculptor built a people search with at most three months in role and a CMO or similar job title. [07:55]
- The same filters can be set by hand under new workbook, then find people. [08:24, 08:44]
- Sculptor makes this easier, especially for new users. [08:44]
- When unsure which lead tool to use, ask Clay's AI; it gives direction but is not perfect. [09:14]
He capped the demo at 50 people to avoid burning credits. [09:43]
- Save the results to a new workbook. [09:43, 10:10]
- Clay suggests enrichments: full profile, AI summary of LinkedIn, work email and professional posts. [10:10]
- He skipped extra enrichment and created the table of 50 or so leads. [10:10, 10:39]
The scraped rows include names, locations and company information, but do not show whether a company is B2B. [11:38]
- Sculptor stays in a side panel as a co-pilot, an easy way for beginners to navigate. [10:39]

## Step 2: qualify with AI
- Example criterion: B2B companies only, because his agency's ideal customers are B2B. [11:09]
- Checking each website by hand is tedious; an AI agent can read each one. [11:38, 12:07]
- Open tools, choose "use AI" and describe the task in plain words. [13:14]
- Ask for true if the company is B2B and false if not. [13:43, 14:05]
- A configure button allows more detailed setup. [13:43]
- Clay's meta prompter expands a lazy prompt into a detailed one. [14:05]
- AI types offered: web research, content modification and image creation. [14:34]
- Models offered include Clay's own, Claude Haiku 4.5 and GPT 4.1. [14:34]
- He uses GPT models with his own API key instead of Clay's models, to save cost. [15:03]
- The run shown would cost 1.1 Clay credits. [15:03]
- With your own OpenAI key, usage bills to OpenAI and not to Clay credits. [15:03]
- Your own key lets you run hundreds of enrichments at once. [15:03, 15:33]
- He picked GPT 5.1 for this run. [15:33]
- The generated prompt sets the role, the true or false output, instructions and evidence. [15:33, 16:02]
- Type a slash to insert data from another column; Clay had already inserted the company domain. [16:02]
- Set a max cost to cap spend on an AI run. [16:31]
- Expected cost: under a cent to a couple of cents, depending on model; cheap models cost fractions of a penny. [16:31]
- The meta prompter also sets up the output fields. [16:31, 17:00]
- Conditional logic limits which rows run; Clay's sample condition is a score over 4.2. [17:00]
- Example: run only where the location contains New York. [17:29, 17:46]
- His first New York wording wrongly skipped a New York lead; rewording to "location contains" fixed it. [17:29, 17:46]
- Run 10 rows as a sample before running everything. [17:46]
- Output adds a B2B checkbox, and the response field shows the reasoning. [18:15]
- Qualified example: homepage copy clearly aimed at businesses. [18:15, 18:44]
- Rejected example: a consumer sunscreen online shop, which he checked on its website. [18:44]
- The web agent is pretty good with the right model, good prompts and best practices, but not perfect. [18:44, 19:14]
- The run shown cost about two cents. [19:14]
- Then run the remaining 40 rows. [19:14]
- Example opener: mention the recent CMO promotion and that the company sells B2B, then pitch lead generation. [19:43]
- The whole list build can be done in a few minutes. [19:43]
- Filter to rows with the B2B box checked: 33 of 50. [20:12]

## Step 3: find work emails with a waterfall
- The 33 leads can be reached on LinkedIn, manually or with a sequencing tool. [20:41]
- He would still use more than one channel, or a large cold email campaign for bigger lists. [20:41, 21:10]
- A waterfall tries several providers for each email, not just one, for maximum coverage. [21:10, 21:40]
Single-provider example: Apollo. [21:10]
Single-provider example: ZoomInfo. [21:40]
- One provider might cover only about 50 percent of a list (his illustrative figure). (number not checked) [21:40]
- Clay runs five or ten providers in one click, with no separate exports. [21:40, 22:09]
- The work email enrichment shown uses 11 providers. [22:09]
- Inputs include full name, company website, company name and social profiles; optional fields improve results. [22:38]
- Providers shown: Findymail, Hunter, Prospeo, Kit (name not checked) and Datagma. [22:38]
- Providers run in order and can be reordered. [22:38]
- Each found email is validated between steps, since found does not mean good. [23:07]
- The validation provider can be switched, for example to ListMint. [23:07]
- He puts providers he has API keys for first and removes ones he may lack a key for. [23:07, 23:37]
He likes using Prospeo and moves it to the front of the queue. [23:07]
- LeadMagic is one he has a key for. [23:37]
- Run 10 first to check nothing breaks. [23:37]
- Phone numbers work the same way, with 14 mobile providers. [24:06]
- Full mobile coverage on cold leads is hard, unlike with opt-in form leads. [24:06]
- An active table filter limits the run to the 33 B2B leads. [24:35]
- Without a filter, set a run condition on the B2B checkbox. [24:35, 25:04]
- Sample result: valid emails for 9 of 10. [25:14]
- The tenth had an email flagged invalid, including Hunter's result; he guesses the person may have left the job. [25:14, 25:43]
- Then run the empty or out-of-date rows. [25:43]
- Optional further enrichments: phone numbers or an AI personalised first line. [26:23]
- For his outbound, a targeted list with emails is pretty much enough. [26:23]
New people, for example from signals, can be pushed into the same table to run through the workflow. [26:23]

## Step 4: send
- For cold calls, pull phone numbers from the same table. [26:52]
- Tools section exports to sequencers such as Clay, Smartlead, Instantly or Email Bison. [26:52]
- HeyReach is the LinkedIn outreach option mentioned. [26:52]
- Clay's own sequencer is an option if you want fewer tools. [27:21]
- A campaign can be created inside the same workbook. [27:21]
- Clay's AI can generate the sequence; he used a demo product launch email. [27:51]
The generated email used first name and company name fields, with room for a few sentences on relevance. [27:51, 28:20]
- Connect email accounts, choose which to use, set options and launch. [28:28, 29:27]
- Generated messaging seems to draw on a setting elsewhere, which he would probably configure first. [28:58]
- His personal route is exporting a CSV to Smartlead or another tool. [29:27]

## Step 5: signals
Example goal: be told whenever a company in a chosen set of accounts hires a new CMO. [29:56]
- Signals monitor a chosen action across a chosen dataset. [30:53]
- New hire tracking needs company LinkedIn URLs. [30:24]
- It only watches companies already in the dataset. [30:24]
Catching every new CMO anywhere would mean scraping a huge number of companies, which he says would probably cost Clay a lot of money. [30:24]
- Example: watch the CMO list's companies for fundraising through the news and fundraising signal. [30:53, 31:22]
- Other news can be monitored too, such as downsizing. [31:22]
- Check frequency can be daily, weekly, quarterly and so on. [31:22, 31:52]
- Preview showed six companies with recent funding, with company, domain and news link. [31:52]
- One previewed company had raised a Series B of over 110 million. [31:52]
- Alerts can go to Slack, or update Salesforce or HubSpot. [31:52, 32:21]
- A signal can trigger outreach or serve as personalisation. [32:21, 32:50]
- He thinks he set this one to monthly. [32:21]
- Workflows can chain scraping, table, monitoring and email campaign. [32:50]
- Not covered: connecting a CRM, uploading your own leads and repeating workflows. [33:19]

## Side topics
- Affiliate: he gets a kickback from his Clay sign-up link. [00:58, 34:35]
- The link's free credits require a paid plan; the description puts them at 3,000. [34:35]
- He sells outbound agency services (cold calls and cold email) and invites applications. [11:09, 34:35]

## Left out
- Click-by-click screen directions: they only make sense on screen.
- Intro roadmap, recaps and repeated descriptions of Clay: merged into the position and workflow order.
- Greetings, sign-off, filler and self-corrections: no information.
- "Three years" in role [09:14]: a slip, since the filter shown is three months.
- "Last six months" [20:12]: conflicts with the three-month (90-day) filter used elsewhere.
- Table naming and searching for it while setting up signals: screen handling only.
- Description links (course, newsletter, scripts, social): not discussed in the video.
- Corrections: captions say "quad 4.5 haiku", written Claude Haiku 4.5.
- Corrections: captions say "Quad", written Claude.
- Corrections: captions say "collegents" and "they call clay", written Claygents.
- Corrections: captions say "Prospio" and "Prospy", written Prospeo.
- Corrections: captions say "FindEmail", written Findymail.
- Corrections: captions say "Detagma", written Datagma.
- Corrections: captions say "Kit", kept as heard (name not checked).
- Corrections: captions say "List Mint", written ListMint.
- Corrections: captions say "HD insight", written HG Insights.
- Corrections: captions say "Open mart", written Openmart.
- Corrections: captions say "LemList", written Lemlist.
- Corrections: captions say "smart leader instantly", written Smartlead or Instantly.
- Corrections: captions say "inevo.com", written anevomarketing.com per the description.
