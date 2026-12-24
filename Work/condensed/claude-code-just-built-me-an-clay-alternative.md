# Claude Code as a Clay alternative for outbound (condensed)

Source: Remo Duzkale, Remo Duzkale channel, YouTube, 2026-04-08, 16:38. https://www.youtube.com/watch?v=CdHBkAhQHNc
What it is: a screen-share build of an outbound pipeline in Claude Code, with an energy supply and demand matching example.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Clay raised its prices the week before recording and users are angry. [00:00]
- Using your own HTTP APIs in Clay now costs about $500 a month. [00:00, 00:28]
- He says Clay did this on purpose, to push out people who use third-party APIs. [00:00]
- His alternative is Claude at about $100 a month. [00:28]
- He says the $100 Max plan gives enough Claude Code use. [00:28]
- Audience problem: people who are neither engineers nor go-to-market agencies need a cost-efficient option. [00:00]
- Positioning: place yourself in the middle of a market disruption as the deal flow operator. [03:23, 04:44]
- He dismisses selling SEO to random companies as beginner work. [04:44]
- Campaign ideas should come from what is moving the market. [05:08]
- He finds these through creative and emotional thinking. [05:08]

## Step 1: setup
- Upgrade to Claude Pro or Max. [00:53]
- Open a Supabase account for data storage. [00:53]
- He says Supabase lets you store any number of tables and rows. [00:53]
- Open a terminal and start Claude there. [00:53, 01:06]
- An IDE is an easier alternative to the terminal because you can watch changes as they happen. [01:55]
- His root folder holds project management and a "marketing OS". [01:55]
- The workspace has its own rules. [01:55]
- It has its own skills. [01:55]
- It has its own commands. [01:55]
- It holds context on who he is. [01:55]
- It holds context on what his team looks like. [01:55]
- It holds his brand assets. [01:55]
- The same workspace is also used for content ideas. [01:55]

## Step 2: campaign plan
- Start in plan mode with a plain-language description of the campaign. [01:06, 01:34]
- Example target: oil and gas energy leads, grouped by region. [01:06]
- Exclude the Middle East because of current events. [01:06]
- Data wanted: LinkedIn profile. [01:06]
- Data wanted: company domain. [01:34]
- Data wanted: the CEO. [01:34]
- He will run outbound to these leads through "deal flow demand". [01:34]
- He tells Claude the angle is that of a commodity buyer. [01:34]
- The plan targets executives at oil and gas energy companies. [02:24]
- Regions in the plan: US, Canada, Norway, UK, Brazil and Australia, as key hubs. [02:24]
- The plan looks for lead sources that need no API. [02:47]

| Source in the plan | Note | Time |
|---|---|---|
| OpenCorporates | No API needed | 02:55 |
| SEC EDGAR | No API needed | 02:55 |
| Wikipedia | He does not know why it is listed | 02:55 |
| LinkedIn Sales Navigator | Available to him | 02:55 |
| Google search | No API needed | 02:55 |

- The sources produce a CSV. [02:55]
- The plan lists the files to be created, including skills and Python scripts. [02:55]
- Trigger for the offer: disruption in energy and manufacturing. [03:23]
- The plan covers two sides, including energy providers with spare capacity. [03:23]
- The plan includes the intro. [03:23]
- The plan includes lead sourcing. [03:23]
- The plan includes the copy. [03:23]
- The fee structure is left out of the build for him to work on separately. [03:23, 03:48]
- Paste your plan changes back to Claude and have it rebuild the plan. [03:48, 04:16]
- The rebuilt plan has both a selling side and a buying side. [04:16, 04:44]
- It names where to find each side, with sources and usable skills. [04:44]
- Clear the context, then start the build of the whole pipeline. [04:44]

## Step 3: what was built
- Python script to scrape energy demand. [05:08]
- Python script to scrape energy supply. [05:08]
- Script to run the demand campaign. [05:08]
- Script to run the supply campaign. [05:08]
- Ideal customer profile and scoring files for finding contacts. [05:33]
- He reused his existing enrichment waterfall. [05:33]
- Waterfall tool: Clearbit. [05:33]
- Waterfall tool: Exa. [05:33]
- Waterfall tool: RapidAPI. [05:33]
- Waterfall tool: LinkUp. [05:33]
- Waterfall tool: his own email finders and verifiers. [05:33]
- He also uses another "hidden" API that he does not name. [05:33]
- Trigger.dev schedules and runs the automation. [05:33, 05:54]
- Supabase tables were created for both demand and supply. [06:18, 06:28]
- Table field: company domain. [06:28]
- Table field: contact enrichment. [06:28]
- Table field: email copy. [06:28]
- Table field: pain points. [06:28]
- Table field: competitors. [06:28]
- Table field: supply. [06:28]

## Step 4: daily automated flow
1. Run every day at 7 a.m. [06:28]
2. Check energy demand by scraping four sources. [06:28]
3. Deduplicate the results. [06:28]
4. Find each company's domain. [06:28]
5. Enrich the company. [06:28]
6. Find a contact. [06:28]
7. Verify the contact. [06:57]
8. Write the copy. [06:57]
9. Store the record in Supabase. [06:57]
10. Route it automatically to Instantly. [06:57]

- The automation also checks that supply and demand fit. [05:54]
- It also researches the pain points each company is dealing with, so campaigns are well informed. [05:54]

## Step 5: fixes during the build
- An email that is already found and verified does not need a second verification pass. [06:57]
- He questioned why LinkedIn Jobs was in the source list. [06:57]
- Claude's answer: a company posting energy procurement roles is likely dealing with supply chain pain. [07:26]
- Claude also granted that the question was fair (the rest of its reply is unclear). [07:55]
- He said to keep LinkedIn Jobs if it has a use. [07:55]
- Claude's caveat: LinkedIn Jobs may be a lower-intent signal. [07:55]
- He told Claude to use the copy he had pasted earlier. [06:57, 07:26]
- He asked to see both emails of the two-touch sequence. [07:26]
- Leads were scraped for both demand and supply. [07:55]
- A run through the pipeline showed emails and statuses as false or missing. [08:15]
- Fix: keep adding enrichment fallbacks. [08:15, 08:44]
- Main problem found: the pipeline could not pinpoint the decision maker. [08:44]
- No verified emails were coming through. [08:44]
- There were also too few supply leads. [08:44]
- A later check showed contacts found 10 out of 10, with emails found and verified. [09:11]
- Enrichment was still low, put down to the Instantly API on EU industrial companies. [09:11]
- Exa is mentioned right after, apparently as part of the remedy. [09:11]
- He added more fallback points to get more leads. [09:41]
- Rule in the pipeline: only verified contacts get copy. [09:54, 10:24]
- The supply-side copy came out as one crowded block and needed line spacing. [10:48, 11:13]
- Manual correction may be needed for the formatting for now. [11:13]
- Always check the work Claude and other AI tools produce. [11:13]
- Run the pipeline and review the copy before letting it send to Instantly. [11:13]
- The copy used no AI writing, only a placeholder filled by region, which he was happy with. [11:13, 11:43]

## Step 6: copy
- Demand email opens by saying route disruptions have made energy costs hard for manufacturers. [08:15, 09:54, 14:05]
- It then says he links mid-market manufacturers with vetted providers in stable regions seeking long-term clients. [09:54, 14:05]
- It closes by asking for a short call if they are reassessing energy sourcing. [08:15, 09:54, 14:05]
- Supply email opens by saying he works with EU and US manufacturers who lost their main energy supplier and want new partners. [10:24, 12:37]
- It says several are mid-market, with budget and urgency. [10:24, 12:37]
- It offers a direct introduction if the supplier has capacity and is open to new clients. [10:24, 12:37]
- It ends by asking if a conversation is worthwhile. [10:24, 12:37]
- Add the personalisation fields before sending; his first preview lacked them. [11:43, 12:07]
- The fix adds the recipient's first name. [12:07]
- The sign-off carries his name. [12:07]
- The sign-off carries a company name. [12:07]
- A "sent from my phone" line is added under the sign-off. [12:37]

## Step 7: Instantly campaigns
- The energy supply campaign has 55 qualified leads. [11:43]
- A second campaign, with the demand copy, shows 67 (the unit is not said). [14:05]
- Schedule: 9 a.m. to 6:30 p.m. [12:37, 14:36]
- First campaign sender accounts: ScaledMail Google. [13:08]
- First campaign sender accounts: ScaledMail Microsoft. [13:08]
- First campaign sender accounts: Zapmail. [13:08]
- First campaign sender accounts: "Meet Mill" (name not checked). [13:08]
- He enters a value of 1,500 for now, on a setting shown on screen. (number not checked) [13:37]
- Send as plain text. [13:37]
- Turn off open tracking. [13:37, 15:05]
- Use reply rate as the winning metric. [13:37]
- Add custom sender-to-recipient provider rules, which he finds help keep his domains intact. [13:37]
- Routing named for the first campaign: Google to Google. [13:37]
- Routing named for the first campaign: Google to Microsoft. [13:37]
- Second campaign sender accounts: ScaledMail. [14:36]
- Second campaign sender accounts: "Puzzle" (name not checked). [14:36]
- Second campaign sender accounts: "mail in one" (name not checked). [14:36]
- The second campaign gets a value of 500, on a setting shown on screen. [15:05]

| Sender | Recipient (second campaign) | Time |
|---|---|---|
| Google | Google | 15:05 |
| Google | Microsoft | 15:05 |
| Microsoft | Microsoft | 15:05 |
| Microsoft | Google | 15:05 |
| Google | All | 15:05 |

- Save, launch and publish each campaign. [13:37, 14:05, 15:05]

## Result
- The campaign was built and run with Claude in place of Clay. [15:33]
- The back end can be watched under production runs, shown on screen. [15:33]
- The runs were not showing at recording time, which he puts down to probable deployment. [16:02]
- The system covers choosing which sources to use. [16:02]
- It covers creating the APIs and endpoints. [16:02, 16:20]
- It automates his whole outbound. [16:02]
- He says the end-to-end build took about four hours. [16:20]
- He says the system is now good to run for the rest of the year. [16:20]

## Side topics
- He sells: a partnership call for B2B companies, linked below the video. [16:20]
- He sells: the system without building it yourself, by application at seqnced.com (description, no timestamp).
- He offers: the "AI team" that runs his outbound, at archive.seqnced.com (description, no timestamp).
- He offers: a review of your systems, at seqnced.com (description, no timestamp).
- He gains from the method shown, since outbound and deal flow are his own business. [02:24, 16:20]

## Left out
- Greetings, jokes, the blue light glasses remark, the Game of Thrones aside and the sign-off: no information.
- Click-by-click screen actions and pauses while Claude ran: they only make sense on screen.
- Recipient names read from email previews: no bearing on the method.
- Repeated readings of the two emails: merged in Step 6.
- US-only first version of the plan: replaced by the plan with both sides.
- Second email verification pass: dropped by him as unnecessary.
- Claude's first copy and "connector link" wording (name not checked): replaced by his pasted copy.
- The description's legal disclaimer and LinkedIn link: not part of the method.
- Unclear fragments ("let's look for radis", "prioritize Mac leads", "MT", "job wars", "biotech"): meaning cannot be told.
- Captions say "cloud", "Cloud Code", "clock code" and "claw", written Claude and Claude Code.
- Captions say "cloud.ai", written Claude (claude.ai).
- Captions say "CloudMax", written Claude Max.
- Captions say "IDI", written IDE.
- Captions say "reman" and "remol", written Remo.
- Captions say "open corporate", written OpenCorporates.
- Captions say "SCC Edgar", written SEC EDGAR.
- Captions say "clear bit", written Clearbit.
- Captions say "exit", written Exa.
- Captions say "link up", written LinkUp.
- Captions say "original" before the waterfall tools, not listed as a tool (name not checked).
- Captions say "scale mail" and "scaled mail", written ScaledMail.
- Captions say "zapmail", written Zapmail.
- Captions say "back points", read as fallback points.
- Captions say "boasting energy procurement rules", read as posting energy procurement roles.
- Captions say "root disruptions", written route disruptions.
- Captions say "new beam" and "new view gen" for the company name in the sign-off (name not checked).
