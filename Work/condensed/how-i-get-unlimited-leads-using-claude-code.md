# How I Get Unlimited Leads Using Claude Code (For Cold Email) (condensed)

Source: Taylor Haren, YouTube, 2026-02-02, 17:28. https://www.youtube.com/watch?v=Vo9VUnzYqpw
What it is: a cold email agency owner's informal tour of the in-house lead system his team built with Claude Code to replace Clay.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Main claim: last week they ran 5 million leads through their own system, built with Claude Code. [00:00]
- Neither he nor James, his right-hand man, can write code. (name not checked) [00:00]
- James learned Claude Code only three weeks before building the system. [00:00]
- They are about to remove Clay from their stack entirely. [00:00]
- Speed claim: 272,000 leads per second, given as 1 million in five seconds. [00:00, 00:29]
- Running cost claim: $19.66 a month. [00:29]
- At one point they were Clay's largest user, at 17.3 million hits a week. [00:29]
- He still likes Clay and says everyone should use it; it could not keep up with their scale. [00:29, 01:25]
- Format: an unscripted look behind the curtain across many topics, because authenticity is one of his core principles. [01:02]

## Plans in progress (his)
- Moving lead data from Postgres to Convex for better real-time handling. [04:52]
- Considering moving all sending to Email Bison because of per-lead billing. (name not checked) [12:37]
- Turning the executive summary into weekly client reports soon. [12:08]
- Having the system create campaigns automatically from the report data. [12:08]
- Lead database is a development build, not in production yet. [13:17]
- Considering putting these features into Outfound if it launches to the public. [14:10]
- Goal: know which copy elements to use for a given role and industry, for example a director of marketing at a paper manufacturer. [11:11, 11:40]

## Why they built their own
- Fyxer AI alone needed 9 million leads a month at peak. (name not checked) [01:25]
- Clay limits: 50,000 rows per table and 12.5 million rows per workspace. [01:25]
- Deleted Clay tables take a few days to clear. [01:25]
- At millions of leads that meant clicking run thousands of times and waiting days. [01:55]
- Clay started testing charges per custom HTTP row and custom columns, so they moved before it hurt. [01:55, 02:13]
- Clay speed: 1 million leads takes 27 hours at best, and errors force reruns. [06:09]
- Why theirs is faster: a tool built for one team only needs tuning for them and can be fixed when it breaks. [04:23]
- A 1% error rate at Clay affects hundreds of thousands of users, so the two are built for different needs. [04:23]

## Build tools and spend

| Tool | Use | Cost | Time |
|---|---|---|---|
| Cursor | First tool, from about two months before | About $3,000 in a month alone; $450 a day with two users | 02:13, 02:28 |
| Claude Code | Replaced Cursor; better and cheaper | $200 a month per seat; their biggest cost | 02:28, 05:40 |

- Ralph loops had reached Claude Code a week or two before. [02:28]
- James built the whole core system in a week, new to all these tools. [02:28]
- The lead tools below were vibe coded in Cursor or Claude Code, with most credit to James. [07:04]

## Stack

| Part | Role | Time |
|---|---|---|
| GitHub | Cloud store for code, kept organised and backed up | 02:58 |
| Railway | Runs workers that process the code and leads | 02:58, 03:24 |
| Postgres on Railway | Holds every lead, validation result and enrichment | 04:23, 04:52 |
| Convex | Planned replacement for Postgres | 04:52 |
| Vercel | Hosts dashboards and visual interfaces; syncs with GitHub so new code can be previewed | 05:40 |
| WorkOS | Login protection on the internal tools | 15:57 |

- Workers: like little robots processing leads around the clock. [03:54]
- About 50 workers run at the same time. [03:54]
- Railway lead processor cost shown on screen as $20.12; he says it was $19.12 earlier, against the $19.66 stated at the start. [03:24]
- Railway bill stays very low. [05:40]
- An older n8n instance on Railway processed about 12 million items an hour. (name not checked) [03:24, 03:54]
- Convex is not for everything; Outfound will use a custom Postgres database. [04:52, 05:15]
- He could not vibe code Outfound today. [05:15]
- Outfound is being built with their developer stimuli (name not checked), his co-founder on it. [05:15]
- Outfound will include a lead database for all users. [05:15]
- He expects a model could build what Outfound does within a year or two. [05:15]
- Dashboards show what is happening across campaigns. [05:40]
- Fast processing lets a failing campaign switch to new lists almost at once. [06:09]
- Claim: most senders cannot reach 100,000 emails a month, which they treat as entry level. [06:39]
- 272,000 a second works out to under 4 seconds per million, so "five seconds" is rounded up. [06:09]

## Tool 1: Google Maps scraper
- Custom scraper for local business leads. [07:04, 07:31]
- Has a front end the whole team can use. [07:04]
- Built by James in Cursor in three or four hours. [07:31]
- Method: scrape zip code by zip code, not by city or state, so every query returns results. [07:31]
- He puts the number of zip codes at over 32,000, unsure. [07:31]
- AI enrichment then searches public sources for contacts at each company. [07:48]
- A second AI layer segments further, for example multi-location medical practice or 20 years in business. [07:48, 08:04]
- Each segment finding comes with a confidence score. [08:04]
- Purpose: narrow to the ideal customer before any outreach. [08:04]
- Target: three leads per company. [08:04]
- Cost claim: a fifth of a penny for three qualified leads, also given as 0.002 cents; the two figures differ by 100 times. [08:04, 08:28]

## Tool 2: AI lead finder
- Later added to the regular process, not only Maps scrapes; it can find anyone online. [08:35]
- AI Ark, one of their favourite vendors and found recently, has replaced Apollo for them. (name not checked) [08:35]
- When AI Ark has no match for a company, the AI search finds contacts. [08:35]
- It always tries to find three more contacts per company. [09:01]
- With no valid email for a person, it looks for their other emails, personal or from another job. [09:01, 09:12]
- Senior people often partner or consult at several companies; they are contacted at the other address about the company that fits. [09:12]
- Runs for every company where the first extraction returned data. [09:12]
- Output: LinkedIn profile, confidence level and reasoning on fit for each lead. [09:12]
- The LinkedIn URL then goes through their usual waterfall to get the email. [09:41]
- Claim: Apollo or LinkedIn yield about 30% of a list validated; theirs reaches over 95% of target contacts with a valid email. [09:41]
- Clients are sometimes confused when a reply comes from someone outside the ideal customer; the person's other job is the fit. [09:41, 10:11]

## Tool 3: ad library scrapers
- Built for the Google and LinkedIn ad libraries. [10:11]
- Finds every company running ads in the last 30 or 60 days, or any window set. [10:11]
- Can filter by how many ads a company runs. [10:11]
- Reason: advertisers are trying to grow and likely have budget set aside for winning clients, so they are warmer leads. [10:38]
- Claim: nobody else has this at their scale. [10:38]

## Tool 4: executive summary
- An AI reviews all campaigns and sends him and James a daily report. [10:38, 11:07]
- Shown: a snapshot of 15 randomly picked clients. [11:11]
- Covers average rates, email-to-lead ratios and meetings per campaign. [11:11]
- Copy analysis matches every email template to a schema. [11:40]
- Schema fields: subject line, question or curiosity statement, AI personalisation, hook type, call to action, body message category, social proof category, client's ideal customer. [11:40]
- It generates recommendations from the schema. [11:40]
- Uses the last week's sends plus each client's history. [12:08]
- Borrows what works for other ideal customers that could suit a client. [12:08]

## Tool 5: Friday Analytics
- Automatically cleans out Instantly workspaces, because billing is by leads loaded. [12:08]
- He names Smartlead and Email Bison in the same point and says he likes Email Bison. [12:37]
- Deletes leads from campaigns. [12:37]
- Loads the correct lead list. [12:37]
- Tracks everything and sends a report every Friday, hence the name. [12:37]

## Tool 6: private lead database
- Nearly 50 million leads. [12:37]
- Stores every lead ever pulled for a client unless an NDA forbids it. [12:37]
- Most of the time no new data is bought; only people new to the market are fetched. [13:06]
- Compares which vendor has the most valid data for each ideal customer. [13:06]
- Screen shows a development build with example data, mostly zeros. [13:17]
- Tracks where each lead came from so vendors can be compared in real time. [13:17]
- Example: LeadMagic might lead on cybersecurity while Wiza does better on ecommerce. (name not checked) [13:17, 13:41]
- Lets them tune the waterfall per client and industry. [13:41]
- Auto refill: when a client runs low, old leads are deleted from Instantly and new ones uploaded. [13:41]
- Avoids paying to store leads not being emailed, cutting the Instantly bill. [13:41]
- Clients never run out of leads. [13:41]

## Building your own (his advice)
- No developer skills needed; he gives himself as proof, though it can still be a lot. [14:10, 14:26]
- He bought Claude Code licences for the whole team and dropped Cursor. [14:26]
- His executive assistant uses it to process CSVs faster. [14:26]
- He calls it the best money they spend. [14:26]
- Start with one pain point, not everything at once. [14:45]
- Pick the task that slows you down most. [14:45]
- Their first: processing speed and rate limits. [14:45, 15:28]
- High-volume lead prep used to take a month; now it takes a few days. [14:45, 15:11]
- After solving one problem, move to the next. [15:28]
- Ask Claude Code how to integrate a tool, for example get the LeadMagic API and walk through setup step by step. [15:28, 15:57]
- Ask good questions and be willing to learn. [15:57]
- It still takes time and the tools are imperfect; effort up front buys time back through automation. [15:28]
- What matters is knowing the goal, not understanding the code. [15:57]
- Caution: he would not release these apps publicly and does not yet understand their security; they stay internal. [15:57]
- Two paths: build your own one piece at a time, or hire them. [16:26]

## Side topics
- Own service: free intro call to have his agency run the cold email system (salesautomation.systems link in description). [06:39, 16:26]
- Own service: coldemailinfrastructure.com for infrastructure setup, in the description, not said in the video. [description]
- Own product: Outfound, which he co-founded; waitlist link in the description. [05:15, 14:10]
- Own offer: accelerator plan clients pay $100k a month to send 5 million emails, launched within one to three weeks of signing. [15:11]
- Case claim: RB2B reached $4 million annual recurring revenue in four months, 42% from their cold email. [16:26]
- Case claim: $4.3 million annual pipeline for Fyxer AI. [16:26]
- Case claim: covering Fyxer AI's whole market every 60 days would have meant $32.2 million recurring, counted as signups to paid. [16:26, 16:55]
- Case claim: Directive Consulting books 15 to 20 meetings a day through cold email. [16:55]
- He points to another video on the Fyxer AI setup sending 8.8 million emails a month. [16:55, 17:24]

## Left out
- Intro promise of what the video covers, greetings, "I don't know what this does" asides and repeated praise for Clay and Railway: no information.
- Repeated speed figures and call-to-action repeats: merged into single lines.
- Unclear phrase about subject lines in the summary ("waiting"): meaning not recoverable.
- Captions say "cloud code", written Claude Code.
- Captions say "Ralph Loops", written Ralph loops.
- Captions say "fixer ai", written Fyxer AI.
- Captions say "nan", written n8n.
- Captions say "outphone.io", written Outfound.
- Captions say "AR arc", written AI Ark.
- Captions say "whizza", written Wiza.
- Captions say "lead magic", written LeadMagic.
- Captions say "work os", written WorkOS.
- Captions say "Smart Lead", written Smartlead.
- Captions say "roll limits" and "road limits", written rate limits.
- Captions say "context", written contacts.
- Captions say "front-end ur", written front end.
- Captions say "stimuli", kept as heard (name not checked).
