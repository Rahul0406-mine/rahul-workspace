# I Let Claude AI Get Me Clients for 30 Days (condensed)

Source: Jordan Platten, Jordan Platten channel, YouTube, 2026-04-03, 24:42. https://www.youtube.com/watch?v=RcTjoLcUtgw
What it is: a walkthrough of an AI outbound system (lead list, sending setup, copy, multiple channels, reply handling) that Platten says he runs for his agency.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Main claim: his system books two to eight sales meetings a day. [00:00]
- It finds leads and writes personalised emails without manual sending or follow-up. [00:00]
- It sends across five channels. [00:00]
- It handles replies and books meetings into the calendar, so his team only attends calls. [00:00]
- Credential: over 10 years in sales. [00:26]
- Credential: built his marketing agency, affluent.co, to eight figures in revenue. [00:26]
- Credential: has sent millions of cold emails. [00:26]
- Claim: a system like this was not possible before now. [00:26]
- Why he built it: manual outreach stops when client work or a bad day gets in the way, and the pipeline is dry weeks later. [03:45, 04:14]
- He says he has seen that pattern across thousands of agency owners. [03:45]
- Outreach in short: find people who need the offer, message them, follow up. [04:14]
- The hard part is doing it consistently, so he took the human out of it. [04:14, 04:39]
- Claim: volume alone is what most people do; volume with personalisation and several channels performs very differently. [08:26]

## The system
- Five parts: lead scraping and scoring, sending infrastructure, AI copywriter, multi-channel "surround sound", AI appointment setting. [02:14, 02:43]
- Tool: Supabase is the database holding leads, campaigns and infrastructure. [00:55, 01:19]
- His database holds 52,000 fully enriched leads, each with a quality score. [00:55]
- Tool: Smartlead sends the emails. [01:19]
- Tool: Claude Code, run in VS Code, is the engine of the system. [01:44]
- Example: one Claude Code instance scoring a batch of new leads. [01:44]
- Example: a second instance importing a case study of a business taken from 700K to 4 million in revenue, for the copy engine. [01:44]

## The maths

### How to set daily volume
1. Write down the total addressable market: every company in the niche. [04:39, 05:09]
2. Narrow to the serviceable market: qualified companies matching the ideal customer profile. [05:09, 05:20]
3. Count how many of those have a findable, verified decision-maker email (enriched market). [05:20]
4. Divide the enriched market over three months (90 days) to get daily volume. [05:20, 12:19]

- Rule: let this calculation set the send number, not a guess. [04:39]
- Why three months: leads can be rotated back in that often, since they will have forgotten the sender. [05:20]
- Manual baseline: one person handled 30 to 50 new leads a day, so teams hired several people. [06:52]
- Market size caps volume; a bigger market needs only more back-end infrastructure. [06:52]
- The system runs around the clock and, he says, avoids human error while keeping quality checked. [06:52, 07:21]

### His figures

| Measure | Figure | Time |
|---|---|---|
| New leads entering per day | 880 (52,000 over 90 days would be about 578) | [05:49] |
| Personalised emails per day, follow-ups included | 3,000, with roughly three follow-ups | [05:49] |
| Meeting book rate on total leads | 0.2% to 1% | [05:49] |
| Meetings booked | 2 to 8 a day, 60 to 240 a month | [05:49] |
| Show rate benchmark for cold outreach | 60% | [05:49] |
| Attended meetings per month | 36 to 144 | [06:18] |
| New clients per month at a 20% close rate on attendance | 7 to 29 | [06:18] |
| Close rate across his business, helped by inbound | 40% | [06:18] |
| Lifetime value of the smaller leads reached | £60,000 | [06:18] |
| Lifetime value added per month, as stated | £420,000 to £870,000 (29 clients at £60,000 would be £1,740,000) | [06:18] |

- He calls 20% a very conservative close rate. [06:18]
- Lead quality is one driver of where the book rate lands between 0.2% and 1%. [07:21]
- He says the AI system can make sure only the highest quality leads enter. [07:21]
- Outreach quality is the other: each email should read as if written only for that person. [07:21, 07:45]
- AI now writes whole emails per lead, where before only name and company fields were merged in. [07:45]
- He says results could beat his estimates because of this. [07:45]
- Benchmark: he gives 0.5% as the average meeting book rate for cold email. [08:00]
- Claim: good personalisation, a matched case study and multi-channel follow-up raise it significantly. [08:00]

## Step 1: lead list

### The waterfall (total list down to verified list)
1. Define the ideal customer: industry, revenue, employees, geography, tech signals. [08:40, 09:09]
2. Scrape matching companies from database providers that suit the industry. [09:20]
3. Find decision makers: founder or CEO at smaller firms, CMO or head of marketing at big ones. [09:20]
4. Find verified emails with a primary provider, then several fallbacks. [09:20]
5. Score every lead from 0 to 100 and store the score in the database. [10:06]
6. Find mobile numbers for top leads only. [10:35]

- Claude Code can help identify the right databases for an industry. [09:20]
- Fallback tool: LeadMagic. [09:49]
- Fallback tool: Hunter.io with pattern guessing from name and domain (e.g. j.platten, jordan.platten). [09:49, 10:06]
- AI runs these guessing patterns and recovers many more emails. [10:06]
- Scoring criteria depend on the business. [10:06]
- His scoring signals: product level. [10:06]
- His scoring signals: the brand's ethics (word not checked). [10:06]
- His scoring signals: industry and sub-industry. [10:06, 10:35]
- His scoring signals: the personas the brand targets. [10:35]
- The score aims to predict return for the client, and so spend and lifetime value. [10:35]
- Mobile numbers cost about five times more to find than emails, so weak leads do not get the lookup. [10:52]

### His waterfall result

| Measure | Figure | Time |
|---|---|---|
| Companies scraped that match his profile | About 76,000 | [11:07] |
| Contactable with one provider | About 21,000 | [11:07] |
| Left without an email after one provider | 55,000 | [11:35] |
| Contactable after the waterfall | 52,000 | [11:35] |

- Clay is his favourite enrichment provider and may beat that single-provider figure because it has built-in waterfalls. [11:07]
- AI allows fully custom waterfalls. [11:07]
- How it works: failed leads pass to other providers, each with different data. [11:35]
- He calls the gain triple a single provider (52,000 against 21,000 is about 2.5 times). [11:57]
- Scoring stops money being spent on every lead equally. [11:57]
- Weaker leads get email only; the best also get WhatsApp, a voicemail and a handwritten letter. [11:57]

## Step 2: sending infrastructure

| Item | Formula or rule | Time |
|---|---|---|
| Daily sends | Enriched market divided by 90 days | [12:19] |
| Email accounts | Daily sends divided by 10 (10 emails per account) | [12:19] |
| Domains | Email accounts divided by 15 (15 accounts per domain) | [12:45] |
| Warm-up | 2 weeks minimum, up to 4 | [12:59] |
| Backup accounts | About 10%, kept warmed | [14:04] |

- His setup: 300 warmed email accounts for this campaign. [01:19]
- His setup: around 20 domains bought at the start. [12:45]
- These account ratios have changed over time, so he says to follow the current ones closely. [12:19]
- Warm-up means the sending tool simulates healthy activity by sending and replying to emails. [12:59]
- Example: one domain shows 55 warm-up emails in seven days, none in spam, 100% reaching the inbox. [13:25]
- Rule: never skip warm-up. [13:25]
- Rule: never send cold email from the main business domain used with clients. [13:46]
- Rule: set up SPF, DKIM and DMARC on every domain. [13:46]
- Setup can be done with Claude Code (name not checked). [13:46]
- He pays someone on Fiverr to do the setup, which he says is very cheap. [13:46, 14:47]
- Backups matter because accounts can land in spam or get reported. [14:04]
- Claim: deliverability matters more than everything else shown, since mail in spam is not read. [14:23]
- Claim: spam filters got stricter over the past year. [14:23]
- Setup is tedious rather than hard. [14:23]
- His running cost: about $2,000 a month at his volume. [14:47]
- Lower volumes can run in the low hundreds. [14:47]

## Step 3: AI copywriter

### Three inputs
1. A copywriting framework. [15:16]
2. A "leverage library" of case studies, testimonials, results, proof points and awards. [15:40]
3. Scraped data on each lead. [16:10]

- Most common framework: AIDA (attention, interest, desire, call to action with the offer of a call). [15:16]
- AI matches each lead to the most relevant proof using the lead's niche, score and data. [15:40, 16:10]
- Claim: matched proof sharply raises reply and meeting book rates. [16:10]
- Lead data: company LinkedIn page. [16:10]
- Lead data: revenue level, if public. [16:10]
- Lead data: tech stack. [16:10]
- Lead data: recent social media or news activity. [16:10]
- The whole email is personalised within the framework, not only the first line. [16:39]
- Claim: output quality depends on the context fed in; with none it is generic. [17:22, 17:50]
- With lead data, a relevant case study and a framework, it reads as written by a person for one reader. [17:50]
- He does not show his exact waterfall or email, so competitors cannot copy a live system. [16:39, 17:05]

### Checks and testing
- An agent checks every email before it can send. [17:50]
- Check: word count. [18:14]
- Check: spam triggers. [18:14]
- Check: number of questions. [18:14]
- An email that fails any check is discarded and rewritten. [18:14]
- Treat outreach like ads and test continually. [18:14, 18:41]
- Every two weeks the system reviews replies, ignored emails and meetings booked with the right prospects. [18:41]
- It then writes new variants, runs split tests and replaces losing copy automatically. [18:41]

## Step 4: surround sound (channels by score)

| Tier | Score | Gets | Time |
|---|---|---|---|
| All leads | Any | Email sequence | [19:07, 19:33] |
| Priority | Above 50 | Email, WhatsApp or SMS by region, voicemail drop | [19:33, 20:02] |
| Top | 75 and up | All of the above plus a handwritten letter | [20:02, 20:28] |

- Sequence: cold opener, short bump, breakup email. [19:07]
- Breakup tactic: say you will give them one last chance before approaching their competitors. [19:07]
- He also tests a second bump, usually for three follow-ups, depending on volume and how the earlier ones perform. [19:33]
- Priority leads get more touches because they are the most likely to convert. [20:02]
- Online services can send the handwritten letters. [20:28]
- Claim: physical mail stands out in a digital world and works very well. [20:28]
- Letters cost more, so they go to top leads only. [20:28]
- Claim: stacking channels compounds response, since most competitors use only email or DMs. [20:56]
- The lead score decides how much is spent per lead. [20:56]

## Step 5: AI appointment setting
- Interested reply: the agent sends a booking link. [20:56, 21:22]
- It also suggests times from the integrated calendar and books the meeting. [21:22]
- "Not now" or "not interested": the agent handles the objection using full context on the business, offer and customer. [21:22]
- It keeps replying until the lead books or is removed for the time being. [21:22, 21:50]
- Claim: it is far more persistent than a VA at high email volume. [21:50]
- Speed to lead: AI answers a 2am reply in seconds; a VA might take eight hours, by which time the lead is cold. [21:50]
- Claim: replying within 10 minutes makes conversion 20 times more likely. [21:50]
- Claim: VAs, even teams of them, easily get lazy with high volumes of email replies. [22:15]
- He rates email replies as arguably the best place to use AI appointment setting. [22:15]

## Step 6: recycle leads
- Leads that did not convert or engage re-enter the sequence every 90 days. [22:47]
- Every fresh round changes the message, the angle and the case study being shared. [22:47]
- The AI tracks which cycle a lead is on, which was too much effort to do by hand. [22:47, 23:15]

## Starting small
- He says the build took him time, thought and experience, not one day. [23:34]
- Minimum version: a basic lead list, a couple of scraping tools, a decent AI prompt and a copy framework. [23:34]
- Claim: that alone puts you far ahead of people doing it manually. [23:34]
- Claim: the architecture and its principles work at any scale. [23:34]

## Side topics
- Platten sells help building such systems, booked through a call link in the description. [23:59]
- Affluent, named as the proof of results, is his own business. [00:26]
- Lead magnet: follow @jordanplatten on Instagram and DM "AI Outreach" for the Notion document. [03:01, 03:22, 24:24]
- Competition: comment your biggest business obstacle; one in every 100 wins a coaching call with a senior team member. [03:01, 03:22]
- He points to his other videos on email copy. [15:16]

## Left out
- Greetings, asides, the subscribe prompts and the sign-off: no information.
- Repeated recaps and the note that data is blurred on screen: no new information.
- Description links not spoken in the video: Affluent Academy (his offer), Appointwise trial (affiliate link), GoHighLevel trial (likely affiliate link), Agency Giants podcast and social handles.
- Correction: captions say "super base", written Supabase.
- Correction: captions say "smartly" and "smart lead", written Smartlead.
- Correction: captions say "clawed code", written Claude Code.
- Correction: captions say "record code", written Claude Code (name not checked).
- Correction: captions say "lead magic", written LeadMagic.
- Correction: captions say "jordanplatin" and "j.platin", written with Platten.
- Correction: captions say "ada", written AIDA.
- Correction: captions say "fire", written Fiverr.
- Correction: captions say "136 to 144", written 36 to 144, which fits a 60% show rate on 60 to 240 meetings.
- Correction: captions say "60 sharp rate", written 60% show rate.
- Correction: captions say "free follow-ups", written three follow-ups.
