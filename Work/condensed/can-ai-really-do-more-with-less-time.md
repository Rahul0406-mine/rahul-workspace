# Can AI do more with less, Clay vs Claude Code, signals over lead scoring (condensed)

Source: CS2 - GTM Ops, YouTube, 2026-05-07, 39:29. https://www.youtube.com/watch?v=vguSh8vN00Y
What it is: a CS2 podcast where Crissy and Charlie discuss AI and headcount, Clay against Claude Code, and replacing scored MQLs with buying signals.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Speakers are worked out from context. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Charlie: AI will likely land in a happy medium, removing much busy work while companies still need teams. [03:11, 04:09]
- Charlie: Clay and Claude Code are not an either-or choice, and most value comes from having both. [16:18, 26:40]
- Crissy: a company should have both Clay and Claude Code. [26:40]
- A speaker: they have both themselves. [26:40]
- Charlie: stop sending scored-up MQLs to sales, send hand raisers, and run outbound on real buying signals. [32:19, 32:45]
- Crissy: apart from hand raisers, scored MQLs often convert about the same as outbound unless the scoring is very strict. [27:38, 28:04]

## Actions and next steps
- Charlie: Matt on the CS2 team will analyse how many MQLs from this client were recycled and later converted as hand raisers. (name not checked) [36:02, 36:32]
- Charlie: the analysis will test whether people who become ready would reach out anyway if MQLs were turned off. [36:32]
- Charlie: CS2 will probably then recommend that this client turn scored MQLs off and focus on true buying signals. [36:32, 37:03]
- Charlie: listeners whose scored MQLs do perform well are asked to say what they do differently. [38:56]
- Charlie: listeners going to either event are asked to let the hosts know. [01:20]

## Topic 1: can AI do more with fewer people?

### Headcount
- Crissy: the question is whether AI replaces people, when it can feel like you need to add people to make it effective. [01:49, 02:14]
- Crissy: that view is probably the opposite of what VCs want to hear. [02:14]
- Charlie: his view has swung between AI taking everything and AI being useless after a bad Claude Code session. [02:42]
- Charlie: AI is an incredible tool that will greatly improve what go-to-market teams can do. [03:11]
- Charlie: a teammate, Alison, said much of her current work is complex because AI now takes the simple tasks. (name not checked) [03:11, 03:41]
- Charlie: repetitive work such as list scrubbing used to give the brain a break. [03:41]
- Charlie: many ops people now spend the day on hard work plus coaching AI on easy work, which can be overwhelming. [03:41]
- Charlie: AI will open up things that were never possible before. [04:09]
- Charlie: jobs will shift, with more of some roles needed and fewer of others. [05:07]
- Charlie: on balance companies will need more ops people, who will own and maintain AI builds. [05:07]
- Charlie: in-house teams may have to hire far more than expected. [05:37]

### Cost of building your own tool
- Charlie: a vibe-coded tool brings maintenance, implementation and user training that a bought tool did not put on you. [04:09, 04:37]
- Charlie: it also makes you the support team. [04:37]
- Charlie: hosting and security become your job. [04:37]
- Charlie: every agentic build has to be monitored, improved and built on. [04:37]
- Charlie: token cost has to be managed. [04:37]
- Charlie: replacing Salesforce with a vibe-coded CRM is not advised. [05:37]
- Charlie: Salesforce has thousands of people maintaining it. [05:37]
- Charlie: a home-built replacement would need at least one hire to maintain it and train people as the company grows. [05:37]
- Charlie: CRMs backed by billions of dollars still draw complaints, so a home-built one is unlikely to be better or keep pace over three years. [10:38, 11:03]
- Crissy: cutting subscriptions by vibe coding can just move the cost onto an employee. [06:04]
- Crissy: an employee costs more, with taxes, benefits, management and keeping them happy. [06:04, 06:32]
- Crissy: hiring those people is good, but looking only at the subscription cost is the mistake. [06:32]
- Crissy: Gong's CEO and co-founder posted that building is 10% and running and supporting is the other 90% (she notes he runs a tech company). [06:32, 07:00]

### Gong CEO's run-and-support checklist, as Crissy relayed it
1. Crissy: who is on call at 3 a.m. for production. [07:00]
2. Crissy: who watches the uptime SLA. [07:00]
3. Crissy: who catches bugs. [07:28]
4. Crissy: security and compliance. [07:28]
5. Crissy: every integration in the stack needs maintenance, including when an API breaks. [07:28]
6. Crissy: performance cost, such as tokens. [07:28]
7. Crissy: docs and support. [07:28]
8. Crissy: what happens when the person who built it leaves. [07:28]

### Expectations and choosing use cases
- Crissy: operators tend to understand this because keeping systems and processes working like products is a big part of their job. [07:51]
- Crissy: the problem comes when a job or tool is seen as simply running itself. [08:13]
- A speaker: businesses have long expected a bought tool to do far more with far less, while someone still had to look after it. [08:13]
- Charlie: a custom-built tool needs much more babysitting than a bought one. [08:43]
- A speaker: support and similar costs are part of why tech companies struggle to become profitable. [08:43]
- Charlie: be careful about promising that a build will reduce headcount. [09:14]
- Charlie: example of the mismatch, a build might save three salespeople but need three more ops people. [09:40]
- Charlie: some AI use cases do save a lot of time, unlock value and cut people hours. [09:40]
- Charlie: start with use cases that have the most value and time saved with the least babysitting. [10:10, 10:38]
- Charlie: be careful with high-value, time-saving use cases that need heavy babysitting, such as a home-built CRM. [10:38]
- Charlie: a value against babysitting matrix could probably be built for AI use cases. [10:10]

## Topic 2: Clay vs Claude Code

### Context
- Crissy: Clay recently announced an MCP connection to Claude, around the time of or just after its Functions release (name not checked). [11:32]
- Crissy: she finds that Clay and Claude tie-up very interesting. [11:32]
- Crissy: her concern is that people ask whether they need Clay without thinking how the switch would work in practice. [12:02]
- Charlie: build versus buy is being called the biggest RevOps debate, per a LinkedIn post he saw. [12:02, 12:33]
- Charlie: Claude Code is a building tool that writes code for automations, scheduled jobs and agents, including agent harnesses. [12:33, 25:12]
- Charlie: Claude Code can stand in for what people use n8n or in-platform automation for. [12:33]
- Charlie: do not replace deterministic automation (marketing automation, Salesforce) with a non-deterministic system, which would be worse and probably costlier. [13:02]

### Which to use

| Speaker | Job | Choice | Time |
|---|---|---|---|
| Charlie | Always-on flow: new account, research, enrichment waterfalls, standardised data, push to CRM | Clay has the edge | [14:01] |
| Charlie | One-off hunt for a specialist data point across all accounts (web research, tools used, job descriptions) | Claude Code is very good | [14:01, 14:29] |
| Charlie | Building a proprietary data set with some core enrichment, then pushing the account list in | Either works, Claude Code may be quicker without complex Clay tables | [14:29, 14:54, 15:21] |
| Charlie | Signals, AI, enrichment and transformation connected to GTM tools with governance | Clay | [15:21] |

- Charlie: for most companies needing automated AI enrichment and data transformation, he does not see Claude Code replacing Clay now, though he may change his mind. [13:02, 13:33]
- Charlie: he does not see those companies rebuilding Clay in Claude Code and then having to maintain it. [13:33]
- Charlie: nor does he see them using Claude Code as the automation layer wired into their systems and enrichment vendors. [13:33, 14:01]
- Charlie: his maturity framework's level two is a human working through a process with AI help, here Claude Code. [14:54]
- Charlie: Clay's enterprise features include governance and visibility of how flows are built. [15:21]
- Charlie: they also include token-use reporting and security. [15:49]
- Charlie: scale-ups and enterprises that CS2 deals with require a mature product for these workflows. [15:49]
- Charlie: a small startup might be fine without Clay, but security and guardrail needs give Clay the edge. [16:18]
- Charlie: the main dividing question is whether the job must be automated or is one-off. [16:18]
- Crissy: large automated processes benefit from a platform with governance and visibility. [16:46]
- Crissy: Clay likely gives more control over cost and token use than heavy action loads in Claude Code, though she would need to see it in practice. [17:16]
- Crissy: Clay makes data types and sources easier to understand and access for GTM use cases. [17:37]
- Crissy: a bought platform comes with a team that looks into problems. [17:37]
- Crissy: marketers should start from a clear goal for what they are building. [18:07]
- Crissy: much of the value will come from level three, where processes run automatically and can be added to. [18:07, 18:37]
- Crissy: level three work may later become level four, which raises the platform choice again. [18:37]

### Enrichment and agents
- Charlie: easy enrichment means fields such as industry and job title. [18:37, 19:06]
- Charlie: richer enrichment structures unstructured web data to find data points no database has yet. [19:06]
- Charlie: level four is an automated agent with a lot of agency that can decide to do things differently. [19:06]
- Charlie: core enrichment, even complex agent-based research on unstructured data, should run the same way each time, so level three is enough. [19:34, 20:02]
- Charlie: agent freedom might suit the edges of enrichment, not the chosen core data points. [19:34]
- Charlie: client example, find job descriptions showing a change in how legal contracts are handled and push that to Salesforce, with little agency. [19:34, 20:02]
- Charlie: he questions whether such a job needs Claude Code at all. [20:02]
- Crissy: the salesperson's role may be changing. [20:32]
- Crissy: the one case she sees for a level four agent is owning the whole research-to-salesperson process, though she is not saying it should go that way. [20:32, 21:27]
- Crissy: such an agent would research, summarise, find key contacts and missing data points, and verify people on LinkedIn. [20:32, 21:01, 21:27]
- Crissy: it would then ask the salesperson to approve the sequence or email strategy. [21:01]
- Charlie: plain contact finding and CRM refresh needs no AI or tokens, only enrichment vendors. [21:56, 22:27]
- Charlie: client example, a Clay process finds and refreshes contacts in CRM for new accounts and accounts that meet thresholds. [21:56]
- Charlie: AI is needed to structure unstructured data such as job descriptions. [22:27, 24:14]
- Charlie: the reasoning agent belongs on top of all the inputs, to make sense of them. [22:53]
- Charlie: client example, Actively AI reasons over the inputs and picks which accounts go to sales and when. (name not checked) [22:53]
- Charlie: in that setup it also gives the rep the context for how to prospect the account. [22:53]
- Charlie: it also writes the emails for the rep. [22:53]
- Crissy: data and enrichment run by automation, while the agent reasons and serves results to the rep. [23:22]
- Crissy: the agent could act like an SDR who researches and strategises with the rep, as in weekly target account calls. [23:48]
- Charlie: keep AI for what if-then logic cannot solve and for things not possible before. [24:14]
- Charlie: afterwards, refactor anything that runs AI but would work without it. [24:14]
- Charlie: the same rule applies to Clay and Claude Code, and CS2 has Claude Code builds that run fixed scripts for analysis. [24:42]

### Risk and cost
- Charlie: with Claude Code, be clear on guardrails, safety and what access it gets. [25:12]
- Charlie: weigh what could be risked or lost by moving Clay's core use cases to it. [25:12, 25:42]
- Charlie: some CS2 clients get a lot of value from Clay while barely touching their yearly credits. [25:42]
- Charlie: built the right way, Clay can return a lot of data basically free. [25:42]
- Charlie: people who find Clay costly may not have set it up efficiently. [26:11]
- Charlie: moving off good-value Clay means a more complex setup where you build guardrails and enterprise security yourself. [26:11]
- Charlie: a vendor with millions of dollars of funding does that security work for you. [26:11, 26:40]

## Topic 3: replace lead scoring with signals

### The MQL problem
- Crissy: many companies are working out how to harvest signals, send them to sales and prioritise accounts. [27:08]
- Crissy: companies also score leads into MQLs and pass those to sales. [27:08, 27:38]
- Crissy: companies keep sending scored leads because they fear holding back someone who might be interested. [28:04]
- Crissy: that fear suggests low confidence in marketing's ability to keep inbound people engaged. [28:30]
- Crissy: scored MQLs that rarely convert also compete with signal work for reps' time. [28:58]
- Charlie: they have argued for about 10 years or more to send only hand raisers, but lacked an alternative as good as AI now allows. [29:27]
- Charlie: one client's scoring was broken, with thousands of MQLs over six months to a year and basically no revenue from them. [36:02]
- Charlie: this pattern shows up across CS2's work, though advice varies by client. [38:31]

### Timing and signals
- Charlie: what AI changes is what can be extracted from signals to tell whether someone is in market. [29:57]
- Charlie: example, someone shopping for a computer mouse will likely click even a very poor email offering one. [29:57, 30:28]
- Charlie: someone who does not need a mouse ignores even the best email and offer. [30:28]
- Charlie: outbound has always been about timing. [30:28]
- Charlie: timing comes from signals showing someone is open to a conversation or explicitly in need. [30:57]
- Charlie: job descriptions for open roles are a rich signal, and some clients have seen them call for buying their product. [30:57, 31:21]
- Charlie: a transformation initiative is also a signal. [31:21]
- Charlie: so are plans to bring AI into the function your product serves. [31:21]
- Charlie: funding alone is not a great signal. [31:50]
- Charlie: with AI you can extract why they raised and what they plan to spend on, then check it is relevant to you. [31:50]
- Charlie: AI makes it possible to prioritise accounts likely to be in market, which was very hard before. [32:19]
- Charlie: with that system running, you can be more confident turning off scored MQLs. [32:19]
- Charlie: meaningful outbound should probably convert far better than about 0.1 (unit not stated). [33:33]
- Crissy: a website visit is a weak signal, like a content download, and may not even identify the person. [34:03]
- Crissy: a signal should be strong enough to show there is a project. [34:34]
- A speaker: strong influence is another qualifying case. [34:34]
- Crissy: activity from a targeted account that shows it is a priority can be strong enough. [34:34]
- Crissy: in that case, getting in front of the person on your site and making the visit good is worthwhile. [34:34]
- Crissy: a generic signal does not justify the effort of effective outbound. [35:04]
- Crissy: the signal should give context for why you are reaching out. [35:04]
- Charlie: for a generic signal from someone who already knows you, try to convert them and keep marketing to them. [35:32]

### Three audience groups (Charlie)

| Speaker | Group | What to do | Time |
|---|---|---|---|
| Charlie | Know you and have raised a hand | Follow up | [32:45] |
| Charlie | Know you, no hand raised | With good marketing, many will reach out when in market | [32:45, 33:05] |
| Charlie | Do not know you | Focus outbound here, on those showing signals | [33:05] |

- Crissy: she doubts most companies' marketing is good enough for known non-raisers to come forward. [33:05]
- Charlie: reaching unaware accounts grows the pool who may come to you when they have a need, especially for lesser-known brands. [33:05, 33:33]
- Charlie: rethink outbound with AI instead of refining scoring and MQLs. [33:33]

### From signal to action (Charlie)
1. Charlie: find a signal that gives a meaningful reason to reach out. [37:03]
2. Charlie: extract the extra data from it. [37:03]
3. Charlie: prioritise the account. [37:03]
4. Charlie: get it to the sales rep in a usable way, not as an alert they will ignore. [37:03]
5. Charlie: help the rep write the copy. [37:31]
6. Charlie: keep automating more of the path from signal to action so it carries all the way through. [37:31]

### Why signal programmes fail
- Charlie: some companies treat signals as a box to tick and just pass them to sales. [37:03]
- Charlie: the signal is dull. [37:31]
- Charlie: no extra data is extracted from it. [37:31]
- Charlie: sales only gets an alert and has to do all the work. [37:31]
- Charlie: done properly, signal work does succeed. [38:01]
- Charlie: in data CS2 has looked at, even some bad outbound converts as well as MQLs, so the bar to beat is low. [38:01]
- Charlie: the aim is to save rep time for signal work. [38:01]
- Charlie: at minimum you reach people you would not have talked to before. [38:01]
- Charlie: calling a hand raiser an MQL is fine, as long as hand raisers are what gets sent. [38:56]

## Side topics
- Crissy: she will attend the event of Winning by Design, which she calls a great agency, in San Francisco the following week. [00:00, 00:26]
- Crissy: they hope to go to Demand and Expand the week after that. (name not checked) [00:26, 01:20]
- A speaker: a discount code is mentioned for CMOs or CROs in San Francisco (event not clear). [01:49]
- Charlie: events are now worth attending for AI content and networking. [01:20]
- Charlie: CS2 has an earlier podcast video on its AI pipeline analysis. [36:02]
- Seller interest: the channel is CS2's own, and the hosts cite CS2's client work, maturity framework and videos. [14:54, 36:02]
- No sponsorship or affiliate tie to Clay, Claude Code or Actively AI is stated in the video. [11:32, 22:53]

## Left out
- Accent jokes about "Demand and Expand", greetings and the sign-off: no information.
- Charlie staying home with the children: personal aside.
- Self-corrections (such as M&A corrected to funding), filler and repeated agreement: merged.
- Crissy's "level four" for automated processes: replaced by level three, which she corrected herself.
- "Rich 2.0 enrichment": unclear phrase, covered by the specialist data point row.
- Captions say "Chrissy" and "Christy", written Crissy.
- Captions say "Wedding by Design", written Winning by Design.
- Captions say "cloud code", "clod code" and "code code", written Claude Code.
- Captions say "clod", written Claude.
- Captions say "any 10", written n8n.
- Captions say "actively AI", written Actively AI.
- Captions say "function", written Functions (name not checked).
- Captions say "CR", written CRO.
- Captions say "hand races", written hand raisers.
- Captions say "erotize", written prioritise.
