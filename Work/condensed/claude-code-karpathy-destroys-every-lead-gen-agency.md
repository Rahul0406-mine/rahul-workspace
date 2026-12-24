# Claude Code + Karpathy Destroys Every Lead Gen Agency (condensed)

Source: Eric Nowoslawski, Growth Engine X, YouTube, 2026-05-31, 11:16. https://www.youtube.com/watch?v=qw0xdTtzK1w
What it is: a walkthrough of a self-improving cold outbound system built with Claude Code, with a pilot result and a public repository.
Condensed in Claude's words from the machine transcript. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Decisions and current position
- Main claim: Claude Code plus Karpathy's idea will wipe out every lead generation agency within 12 months, his own included. [00:00]
- The system optimizes for positive reply rate. [01:27]
- Karpathy's repository itself was dropped by Claude Code as unnecessary; only its idea is used. [01:27]
- He says his repository is largely about gathering company context. [02:04]
- Without very good context, he says none of the rest matters. [02:33]
- The public version waits for user approval before the next campaigns run. [08:45, 09:35]
- He believes AI running experiments faster than people will start the next era of marketing. [10:09]
- He describes the previous era of outbound as getting as much data as possible and seeing what could be done with it. [10:09]
- In the next era, AI gets all the context and data and runs far more variations than you could alone. [10:09, 10:38]
- He expects the same shift in outbound, paid media and organic. [10:38]
- He says others are already doing it. [10:38, 10:46]

## Actions and next steps
1. Install the public repository (https://github.com/growthenginenowoslawski/coldoutboundskills). [00:00]
2. Give it your company context. [02:33, 03:03]
3. Build the full TAM (total addressable market) data before running experiments. [03:32, 03:56]
4. Approve the experiments and copy, then launch. [07:14, 08:16]
5. Schedule a weekly review with a Claude Code routine or a Codex automation. [08:16, 09:35]

## Results he reports
- His team has over 50 customers. [00:00]
- He gives 200 to 300 positive responses a day across them. [00:00]
- An enterprise customer's reply rates doubled after the strategy was presented to them. [00:00]
- In that case his team wrote no emails. [00:00]
- In that case his team uploaded no leads by hand. [00:00]
- Reply figures were pulled through the Smartlead API. [00:29]

| Campaigns, April 6 to 17 | Replies per 1,000 | Time |
|---|---|---|
| Automatic | 20.71 | [00:29] |
| Other | 10.71 (about 1%) | [00:29] |

- The automatic campaigns held their pace into the second week, so he does not see it as a fluke. [00:29, 00:58]

## The idea behind it
- Andrej Karpathy is a software engineer who used to work at OpenAI and shares ideas as open source repositories. [00:58]
- His auto-research repository was built to train a small local model on a computation he wanted to do. [00:58]
- It ran an experiment every five minutes, learned what worked and kept improving itself. [00:58, 01:27]
- He describes this as machine learning run straight from a MacBook. [01:27]
- The enterprise customer was fully willing to try the idea. [01:27]
- The system reads the copy of all past campaigns. [01:56]
- It reads which leads and companies those campaigns targeted. [02:04]
- It compares who replied negatively and who replied positively. [02:04]
- It finds the campaigns with the highest positive response rate. [02:04]
- It does more of what works and less of what does not. [02:04]
- No human has to come up with all the new ideas. [02:04]

## Step 1: company context
1. Enter your website so the skill learns what it can about the company and offer. [02:33]
2. Run the automatic onboarding draft. [02:33]
3. Fill in the gaps. [02:33]

- He recommends going for a walk and recording a voice memo on your dream campaigns and target customer. [02:33, 03:03]
- Give the memo's transcript to Codex, Claude Code or whatever runs the system. [03:03]

| File or content it builds | Time |
|---|---|
| ICP (ideal customer profile) Markdown file | [03:03] |
| Case study Markdown file | [03:03] |
| Value proposition Markdown file | [03:03] |
| Problem statement Markdown file | [03:03] |
| What your customers care about | [03:32] |
| How you help them | [03:32] |

## Step 2: full TAM data up front
- Pull the entire TAM, which he calls very important to the process. [03:32]
- Mistake they made: Claude chose segments on the fly, such as companies with a recent product launch, then went to find them. [03:32, 03:56]
- That gave weak decisions. [03:56]
- It gave poor coverage. [03:56]
- Too few companies had launched products, so the sample was too small and the test failed. [03:56]
- Fix: collect every data point and qualitative signal you would want on the companies before experimenting. [03:56, 04:25]
- With the data ready, Claude Code or Codex makes no on-the-spot data decisions. [04:25]
- Refresh the data monthly, which he says is very easy with Claude Code and Codex. [04:25]
- Rule: get every data point you can reasonably want about your TAM into Claude Code. [05:44, 06:14]

### Example: data collected for a company targeting B2B SaaS
- The standard company data shown can be had from Clay and its derived data points. [04:25]
- Custom data was collected on top of it. [04:25, 04:54]
- The customer's top need was knowing each company's sales motion. [04:54]
- The second need was each company's pricing. [04:54]

| Data point | Time |
|---|---|
| Demo booking call to action | [04:54] |
| Contact sales call to action | [04:54] |
| Soft match and matched text | [04:54] |
| "Talk to sales" button | [04:54] |
| "Get a demo" button | [04:54] |
| "Meet with somebody" button | [04:54] |
| Lowest price listed on the website | [05:16] |
| Highest price listed on the website | [05:16] |
| Enterprise plan | [05:16] |
| Free trial | [05:16] |
| Number of sales leaders | [05:44] |
| Number of sales individual contributors | [05:44] |
| Number of marketing leaders | [05:44] |
| Has a CRO | [05:44] |
| Has a VP of sales | [05:44] |
| Has a director of sales | [05:44] |
| Has a CMO | [05:44] |
| Has a VP of marketing | [05:44] |
| Has a go-to-market engineer | [05:44] |
| Running Meta ads | [05:44] |
| Running Google ads | [05:44] |
| Has case studies on the website | [05:44] |
| Which case studies are mentioned | [05:44] |
| Offer summary | [05:44] |

- Headcount data has no current use and is kept for possible later experiments. [05:16]
- Possible experiment: companies with sales leadership in place but zero sales individual contributors. [05:16]
- Possible experiment: many sales individual contributors but no sales leader. [05:16]
- Possible experiment: many marketing leaders but no individual contributors. [05:16]
- Possible experiment: the ratios between these roles. [05:16]

### Data tools

| Tool | Use | Time |
|---|---|---|
| RapidAPI | Most of the data, together with the next three | [06:14] |
| Apify | Most of the data, together with the other three | [06:14] |
| Prospeo | Most of the data, together with the other three | [06:14] |
| BlitzAPI | Most of the data, together with the other three (name not checked) | [06:14] |
| html2text (open source library) | Website crawling to find keywords such as meeting booking wording | [06:14] |
| Batch API with GPT-5 Nano | Some of the AI processing | [06:14] |
| Apify MCP | Ads data and similar | [06:14] |

- To pick a provider, tell Claude Code which data you want and ask who supplies it, or search Google. [06:43]

## Step 3: experiments
- Claude or Codex creates the first round once it has social proof, context, TAM companies and data points. [06:54]
- A saying he cites: the list is the message. [06:54]
- Some campaigns come from data points that can uncover a pain. [06:54]
- Others are broad campaigns that share value propositions. [07:14]
- You approve which experiments run. [07:14]

## Step 4: copy
- After approval it suggests an email based on the experiment and context. [07:14, 07:26]
- He spent no time perfecting its email writing, since users will have their own view of a good cold email. [07:26]
- It shows three to five contacts with contact and company details so you can write the message yourself. [07:26]
- Example basis for a message: a VP of sales, a demo button and no sales team. [07:26, 07:55]
- You can add your own messaging skill to the repository. [07:55]

## Step 5: launch and weekly loop
- Launch inputs are the company list, contact list, offer context, experiments and copy. [07:55]
- The first batch of campaigns is loaded into Smartlead and Instantly. [08:16]
- He suggests a Codex automation every Friday. [08:16]
- The weekly run reviews past performance and helps propose the next campaigns. [08:16]
- You see what was learned in the past week. [08:45]
- You decide which campaigns run next week. [08:45]
- You approve the copy before everything is pushed to Smartlead with the contacts. [10:03, 10:09]
- It tracks who has and has not been contacted, so new experiments can keep running. [10:09]
- Internally, his team has it create and send campaigns automatically. [08:45]
- He will not release or promise that automatic sending, though he expects you could prompt for it. [08:45]

## Guardrails he says to keep
- Keep the call to action locked. [08:45]
- Reason: they feared a generated campaign might give a customer's software away free. [09:11]
- A meeting-booking goal stays locked to booking meetings. [09:11]
- A lead magnet offer stays locked to that lead magnet. [09:11]
- The wording of the call to action may vary while the action stays fixed. [09:11]
- He calls the call to action lock the most important part. [09:11]
- No email goes into Smartlead unless MillionVerifier has approved it. [09:35]
- User approval is hard coded. [09:35]
- He had shown customer company and TAM files stored in Supabase. [09:35]
- Your copy runs locally from a CSV file, so no cloud setup is needed. [09:35]

## Side topics
- He sells lead generation: his company offers a free first campaign, with an application link in the description. [10:46]
- That offer is aimed at B2B owners over $3 million revenue whose sales team lacks leads and who want it installed for them. [10:46]
- For the free campaign they use their infrastructure, pull the list and write the copy, to prove leads before any contract. [10:46]
- The repository given away is his own company's. [00:00]
- Clay, named as a data source, has an affiliate signup link of his in the description. [04:25]

## Left out
- Greetings, previews of what the video covers and the sign-off: no information. [00:00, 00:29, 10:46]
- Repeated recaps of the ingredients and the weekly loop: merged. [07:55, 09:35]
- Remarks that the data list is meant to show what is possible: merged into the data rule. [05:44]
- Description's framing of Karpathy's repository as the foundation: the video says only the idea was used. [01:27]
- Description's line that teams running 50 experiments a week beat teams running 5 campaigns a month: not said in the video.
- Captions say "OddCode", "Cloud Code" and "ClaudeCode", written Claude Code. [00:00, 01:27, 04:25]
- Captions say "Smart Lead", written Smartlead. [00:29]
- Captions say "andre karpathy", written Andrej Karpathy. [00:58]
- Captions say "open ai", written OpenAI. [00:58]
- Captions say "Rapid API", written RapidAPI. [06:14]
- Captions say "Appify", written Apify. [06:14]
- Captions say "Prospio", written Prospeo. [06:14]
- Captions say "Blitz API", written BlitzAPI. [06:14]
- Captions say "HTML2Text", written html2text. [06:14]
- Captions say "million verifier", written MillionVerifier. [09:35]
- Captions say "superbase", written Supabase. [09:35]
