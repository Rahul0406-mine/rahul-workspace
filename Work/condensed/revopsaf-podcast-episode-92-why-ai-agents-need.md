# Why AI agents need RevOps (condensed)

Source: Guillaume Jacquet and Matthew Volm, RevOps Co-op, RevOpsAF Podcast episode 92, YouTube, 2026-05-15, 38:59. https://www.youtube.com/watch?v=-dwof7n7ELE
What it is: a podcast talk on why AI agents give wrong answers on revenue data, and what RevOps can do about it. Jacquet is CEO and co-founder of Vasco; Volm hosts and is CEO of RevOps Co-op.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.
The captions are badly garbled and partly in Indonesian or Malay, so some meanings and speaker names are inferred. Check the video before quoting.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Jacquet: an agent is only as good as the data under it, and that data has been RevOps' job. [01:49]
- Jacquet: agents can give a team superpowers if they are built the right way. [01:49, 02:16]
- Jacquet: hallucination is the first thing people blame, but stronger models alone do not remove the problem. [07:35, 08:01]
- Volm: fixing the data behind wrong answers is RevOps' responsibility. [15:25]
- Jacquet: treat an agent like a new hire, not something that reads your mind from a few words. [20:31]

## Actions and next steps
Jacquet's way to build the data base, the hard route with your own data team and business analysts:

1. Write the metric definitions. [17:27]
2. Settle the detail of how figures roll up, such as by quarter and velocity, starting from raw facts before totals. [17:27]
3. Define how the different account records are reconciled. [17:57]
4. Make the many spreadsheet versions (he says 16) agree. [17:57]
5. Load the data into BigQuery. [17:57]
6. Connect it into a context graph, with each account linked to all its contacts. [17:57]

- Jacquet: there is no shortcut to building this semantic layer. [18:24]

## The problem: confident but wrong
- Volm: Claude made him feel he had superpowers after about two months of use. [02:16]
- Volm: easy, good-looking answers lead people to trust them without knowing how to check them. [02:48]
- Volm: the risk grows when Stripe, Gong, HubSpot, Salesforce, Slack and other sources are combined through MCP. [03:19]
- Volm: the combined output may report that you are on track. [03:44]
- Jacquet: Claude's output looks polished and confident, so you feel you understand the whole business. [04:12]
- Jacquet's scenario: a new VP of RevOps promises an AI strategy to the CRO and connects HubSpot, Salesforce, Gong, Slack and Zenith (name not checked) through MCP. [04:31]
- Jacquet's scenario: the reports impress the room at a high-stakes weekly business review. [05:00]
- Jacquet's scenario: a conversion rate turns out wrong because definitions differ. [05:00]
- Jacquet's scenario: everything looked on plan, yet the revenue target was missed by 21%. [05:00]
- Jacquet's scenario: something said on a call never reached the CRM, so a real risk read as fine. [05:28]
- Jacquet: connecting systems and APIs will not by itself make a tool understand your business accurately. [05:28, 05:52]
- Jacquet: the scenario ends with a late realisation that much more pipeline is needed to make the quarter. [05:52]
- Jacquet: he hears this story from CROs and VPs of Sales. [05:52]
- Volm: AI sounds like a person who knows, so your job is to question what it returns. [06:18, 06:47]
- Volm asks whether better LLMs will eventually make hallucination disappear. [07:35]
- Jacquet's example: asked how many deals closed this year, Claude queries the systems and guesses what the data means. [08:01, 08:29]
- Jacquet: old CRM setup decisions create technical quirks that make those guesses wrong, with HubSpot as his example. [08:29, 08:52]
- Jacquet: a model will not know your company's own terms unless they are connected to it. [09:21]

## The four things that make answers accurate

| Part | What it means | Time |
|---|---|---|
| Identity | One person or account recognised as the same across HubSpot, Salesforce, Intercom and Slack | [09:48] |
| Metric definitions | Agreed meanings for measures such as ARR | [10:18, 10:46] |
| Actuals against targets (inferred from garbled captions) | Results compared with plan, which is what you take to the CRO | [11:23] |
| Memory | Past results and judgements are kept, so they are not worked out again each time | [11:23] |

- Jacquet: without identity resolution, some account data will always be off. [09:48, 10:18]
- Jacquet: without shared definitions, marketing and others ask Claude and present stories built on metrics RevOps does not recognise. [10:18]
- Jacquet: whether a figure is good or bad depends on what you set out to achieve. [11:12]
- Jacquet: with a context graph built for LLMs, the same questions on the same data go from 11 to 30% accuracy up to 98%. [11:46]
- Jacquet: that gap separates a prototype from a production agent trusted for daily decisions. [11:46]
- Volm: 11 to 30% cannot support a decision, while 98% can. [12:14]
- Volm: RevOps has long said a company needs a data dictionary. [12:14, 12:44]
- A speaker: without it, people go straight to the source and build data points that support their own story. [13:42]
- A speaker: sales reps are skilled at picking data that sells whatever case they want. [13:42]

## Why the semantic layer matters
- Jacquet: BI tools such as Looker, Tableau and Power BI hit the same problem 10 years ago. [16:36]
- Jacquet: accurate BI needs a semantic layer between the data sources and the dashboards, holding definitions and identity resolution. [17:05]
- Jacquet cites Gartner: about 70 to 80% of BI projects fail, which he ties to not building that layer. [17:05]
- Jacquet: the same problem has now returned in the AI era. [17:27]
- Jacquet: LLMs reason better on a context graph and can find their own way through it. [18:24]
- Jacquet: Vasco's engineers have spent some years building this properly. [18:24]
- Volm: connecting identities across Gong, HubSpot, Salesforce and other tools sounds very hard. [15:48]
- Volm: agreeing definitions and keeping memory add to the workload, so where to start is unclear. [16:10]

## Agents as hires
- Volm: an agent working through nights and evenings is the payoff to weigh against the build effort. [18:48]
- Volm: set up correctly, an agent does manual work nonstop at over 98% accuracy instead of 10 to 30%. [19:21]
- Volm: this is uncomfortable for operators, because it is work they used to do themselves. [19:42]
- Volm asks whether an agent is one more tool or an employee the operator manages. [19:42, 20:07]
- Jacquet: a person hired for the same job would get lots of context and feedback, so give an agent the same. [20:31]
- Jacquet: the prompting itself is not very hard. [21:00]
- Jacquet: write the prompt as the job description you would use to hire someone for that work. [21:00]
- Jacquet: frame it as a job to be done, as product teams do. [21:00]
- Jacquet: results are much better when prompted this way. [21:27]

Jacquet's agent scorecard:

| Field | What to state | Time |
|---|---|---|
| Job | The work it is hired to do | [21:49] |
| Reports to | CRO or a lower manager, which shapes the depth of the insight | [22:06] |
| Cadence | For example weekly or daily | [22:06] |
| Outputs | What lands in someone's inbox | [22:33] |
| Trade-offs | What the team stops doing | [22:33] |
| KPIs and results | How it works and what it should deliver | [23:26] |

## Worked example: an ICP analyst agent
- Jacquet: today the ICP sits in about five spreadsheets and Google Docs and keeps changing. [22:33, 22:58]
- Jacquet: learning why customers buy or leave means hearing thousands of calls. [22:58]
- Jacquet: hire an ICP analyst agent for this. [22:58, 23:26]
- Jacquet: it reports to the VP of Marketing or the CRO. [23:26]
- Jacquet: its output is a quarterly ICP analysis. [23:26]
- Jacquet: the team stops the yearly ICP debate from memory and arguing from the last closed deal. [23:26]
- Jacquet: the job profile goes into Claude with little extra prompting, on top of correct data. [23:55, 24:10]
- Jacquet: the demo result came from a single prompt using this method (shown on screen). [24:29]
- Demo output: five defining customer traits, of which only some can be made out. [24:29]
- Demo trait: B2B SaaS. [24:29]
- Demo trait: a size range of 1 to 100 million (measure not clear). [24:29]
- Demo trait: HubSpot as the main CRM. [24:29]
- Demo trait: selling into the US and Canada. [24:29]
- Demo output: a combined ICP view. [24:29]
- Demo output: ACV range. [24:55]
- Demo output: close rate. [24:55]
- Demo output: the category the ICP sits in. [24:55]
- Demo output: reasons for buying, taken from calls on all deals closed in the last two quarters. [24:55]
- Demo pain point: CRM data integrity. [24:55, 25:16]
- Demo pain point: channel attribution. [25:16]
- Demo pain point: reporting limits. [25:16]
- Demo buying trigger: a VP of RevOps is hired or promoted. [25:16]
- Demo buying trigger: preparing QBRs takes a lot of manual work. [25:16]
- Demo output: spread of customers by company size. [25:46]
- Demo output: spread of customers by geography. [25:46]
- Demo output: performance by channel. [25:46]
- Demo output: targeting recommendations. [25:46]
- Demo output: what each function should do to improve. [25:46]
- Demo estimate: following the plan adds about 100 thousand (captions unclear on the measure). [25:46]
- Demo estimate: following the plan cuts churn by 45 thousand. [25:46]
- Volm: reporting becomes easy and accurate when it rests on the four parts. [26:13]
- Volm: the worst case is a well-received report that proves half wrong and has to be rebuilt. [26:45]

## Jobs and the future of RevOps
- Volm: operators ask whether agents will replace them. [27:16]
- Volm: in almost 18 years of work, he has never had more to do than now. [27:42]
- Jacquet: everyone can get a team of AI agents that sharply raises productivity. [28:31]
- Jacquet: at RevOps conferences he hears that bad data and CRM limits eat the time meant for strategy. [28:54]
- Jacquet: AI can be the catalyst to clean the data, because it only works on well-built systems. [28:54, 29:24]
- Jacquet: pressure to adopt AI from VCs, boards, executives and the wider company creates the opening. [29:24]
- Jacquet: RevOps can take a strategic role and stop making weekly reports for people who ask without much thought. [29:39]
- Jacquet: you can keep your CRM platform and add the layer he described to get what it lacks. [29:39]
- Jacquet: RevOps people suit this because they are systems people. [30:09]
- A speaker: self-serve answers through Claude can replace many ad hoc tickets to RevOps. [14:10, 14:34]
- A speaker: RevOps, not a data team lacking business detail, should own how metrics are measured. [14:54]
- A speaker: owning this is a chance for RevOps to get a strategic seat that should not be missed. [14:10, 14:54]

## Results to show
- Jacquet: RevOps should prove ROI with data. [31:00]
- Jacquet's agent example: preparing account research. [31:24]
- Jacquet's agent example: detecting churn risk. [31:24]
- Jacquet's agent example: listening to calls to check the playbook is followed. [31:24]
- Jacquet: every team can have an agent that prepares research and surfaces signals. [31:24]
- Jacquet: four metrics sit at the centre of this. [31:53]

| Metric | Jacquet's claim | Time |
|---|---|---|
| Quota to OTE | SaaS benchmark is 4 to 5 times, so a rep paid 200 thousand should book 800 thousand to 1 million | [31:53, 32:17] |
| Manager to individual contributor | Usually 1 to 5 for reps or SDRs; agents can make it 1 to 10 | [33:24, 33:54] |
| RevOps time on system building | About 30% goes to building and 70% to other, largely reactive work (garbled) | [33:56] |
| Speed of insight to the CRO (inferred) | Data arrives at the start of the month, not a month late | [34:26] |

- Jacquet: reps spend much of their time on account research. [32:17]
- Jacquet: best case, a rep's bookings reach 2 million as selling time rises from 30% to as much as 95%. [33:01]
- Jacquet: an assistant that coaches the rep can also raise win rate. [33:01]
- Jacquet: RevOps people who can show this metric moving become heroes. [33:01]
- Jacquet: agents can take over managers' data work, call review, playbook checks, alerts and deal review. [33:24]
- Jacquet: a wider manager ratio lets a company scale with fewer managers and more contributors. [33:56]
- Jacquet: giving the team self-serve BI through agents returns time to RevOps for building systems. [34:26]
- Jacquet's model: at 5 to 20 million ARR, moving these metrics is worth 1.2 to 3.4 million. [34:26, 34:48]
- Jacquet calls that almost 30% of revenue from basics alone, though 1.2 on 5 is 24% and 3.4 on 20 is 17%. [34:48]

## The trap and the cost of waiting
- Jacquet: starting is so easy and the first answer so confident that the gains look easy too. [35:15]
- Jacquet: much unseen groundwork comes first, such as writing job descriptions nobody enjoys writing. [35:37]
- Volm: doing that groundwork puts you far ahead of others, including your own team. [36:05, 36:20]
- Jacquet: without it, months later the demos and slides still have not reached production. [36:20]
- Jacquet: a CRO's job lasts about 18 months, with about two quarters to prove themselves. [36:47]
- Jacquet: helping the CRO succeed can make you a hero with a seat at the table. [36:58]
- Jacquet: the alternative to leading this is being handed urgent tasks with no agenda of your own. [36:58]
- Jacquet: he would rather do the hard work up front. [36:58]
- Volm: sticking with the status quo is how you end up on the chopping block. [37:22]
- Volm: there is plenty of unfinished strategic work to take on. [37:48]
- Volm: your team will use ChatGPT, Claude and similar tools whether you see it or not, so take control of it. [37:48]
- Volm: otherwise 50 people produce 50 versions of one number from unapproved tools. [38:12]
- Volm: you will be held responsible for those conflicting numbers. [38:12]

## Side topics
- Jacquet sells Vasco, a revenue data layer for AI agents, and gains from the approach he recommends. [01:49, 18:24]
- Volm runs RevOps Co-op, whose own podcast this is; he puts the community at more than 20,000 professionals. [00:26]

## Left out
- Show intro, greetings, thanks, agreement and sign-off: no information.
- Repeated recaps of the four parts and the accuracy figures: merged.
- On-screen demo walkthrough beyond the outputs listed: only makes sense on screen.
- Jacquet's note that live examples were made that morning for the episode: no effect on any point.
- Garbled passages with no recoverable point, around 07:09, 13:14 and 18:48.
- Gaps where the captions show only dots, at 32:35 and 38:30.
- Links to episodes 50 and 75: in the description, not discussed in the captions.
- Captions say "FASCO", "VASCO" and "Basque", written Vasco.
- Captions say "Guam Jack" and "Guom", written Guillaume Jacquet.
- Captions say "Matthew Ballem", written Matthew Volm.
- Captions say "Revops Coop", written RevOps Co-op.
- Captions say "Cloud", "Cloudy" and "Claudia", written Claude.
- Captions say "Refops", "Refox", "Revox" and "REVOLPS", written RevOps.
- Captions say "Sales Force" and "Slug", written Salesforce and Slack.
- Captions say "gom", written Gong.
- Captions say "Luchar", written Looker.
- Captions say "graphic context", written context graph.
- Captions say "QBREX", written QBRs.
- Captions say "CUN" and "tune", written churn.
- Captions say "agent IE", written AI agent.
- Captions say "QOT", written quota to OTE.
- Captions say "R" and "RR", written ARR.
- Captions say "Zenith", kept as heard (name not checked).
