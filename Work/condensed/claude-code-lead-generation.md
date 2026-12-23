# Claude Code for cold email lead generation (condensed)

Source: Eric Nowoslawski, YouTube, 2026-04-26, 11:53. https://www.youtube.com/watch?v=RLHzU2_Xl5g (number not checked)
What it is: a tutorial on four ways his agency uses Claude Code for cold email lead generation, with a live list build.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Main claim: Claude Code can build a whole cold email lead generation system. [00:00:00, 00:00:03]
- Claim: it is reshaping everything in his business, from campaign ideas through list pulls, enrichment and end-to-end campaign setup. [00:00:05, 00:00:10, 00:00:14]
- Use 1: skills spread SOPs across the whole team. [00:00:17, 00:00:20]
- Use 2: plugging into databases to build and enrich lists fast. [00:00:25]
- Use 3: a sub agent hack for ICP filtering and personalised lines. [00:00:29, 00:00:31]
- Use 4: a new category of lead generation research, which he calls the most important of the four. [00:00:36, 00:00:43]
- Why it differs from a chatbot: ChatGPT or Claude in the browser only answer questions, maybe with a web search. [00:00:52, 00:00:58, 00:01:00]
- Claude Code reaches files on your computer, which a chat window cannot. [00:01:07, 00:01:14, 00:01:17]
- Claude Code makes tool calls and API requests between two pieces of software. [00:01:18, 00:01:20]
- Claude Code stores data, so an SOP written once keeps being used. [00:01:23, 00:01:25]
- He calls auto research the biggest change to lead generation in a long time. [00:11:38]

## Setup
- Claim: setup is easy; he says he has never written code. [00:01:34, 00:01:38]
- Go to code.claude.com and pick terminal or desktop. [00:01:42, 00:01:46]
- First-time users should probably avoid the VS Code and JetBrains options. [00:01:49]
- He uses the terminal himself. [00:01:52]
- Terminal setup: paste the command shown on screen into your terminal and it is ready. [00:01:53, 00:01:55]
- Fix for any setup error with these AI tools: screenshot it and ask the web chat version how to fix it; he says that always works. [00:01:58, 00:02:04, 00:02:06]

## Use 1: skills
- Before skills, people made custom GPTs or fine-tuned models; he says these worked only okay. [00:02:12, 00:02:18, 00:02:23]
- A skill file is just a text file loaded into Claude Code that holds a workflow's steps. [00:02:26, 00:02:28, 00:02:35]
- It holds the rules, boundaries and guidelines, so you stop repeating the steps every time. [00:02:40, 00:02:43]
- Way 1: build a process with Claude Code over several rounds, then lock it in as the standard, such as a report on which domains likely land in spam. [00:02:50, 00:02:53, 00:03:00]
- Way 2: download other people's skills instead of learning, say, front-end design or an API's edge cases yourself. [00:03:05, 00:03:11, 00:03:17]

### His repository: cold outbound skills
- He is still building it up; it currently holds four main skills. [00:03:19, 00:03:22]

| Item | What it does | Time |
|---|---|---|
| Cold email copy grader | Grades cold email copy; built on every campaign his agency ran in the past year | [00:03:25, 00:03:29] |
| Domain setup | Handles Dynadot and Zapmail edge cases, mostly API wording that confuses Claude when setting up inboxes; plug it in right away | [00:03:52, 00:03:56, 00:04:02] |
| Google Maps scrape | Scrapes Google Maps | [00:04:05] |
| Prospeo search | Runs Prospeo searches | [00:04:07] |
| List: US businesses | 12 million US businesses | [00:04:12] |
| List: SaaS companies | A list of SaaS companies | [00:04:16] |
| List: US zip codes | All US zip codes | [00:04:18] |

- How the copy grader was trained: Claude predicted a campaign's success from job titles and copy, checked the real result, and adjusted its guesses. [00:03:31, 00:03:35, 00:03:41]
- He says it ran this more than a thousand times. [00:03:45]
- He says it now knows what makes a campaign succeed. [00:03:48]
- Point Claude Code at the repository to use all of it. [00:04:19, 00:04:21]

## Use 2: list building and enrichment by voice
- He dictates to Claude Code with Wispr Flow. [00:04:24]
- Example request: with the Prospeo search skill, build 1,000 US marketing leaders at companies of 10 to 100 staff that recently raised money. [00:04:27, 00:04:32, 00:04:36]
- Claude Code reads the skill document and builds the list from it. [00:04:45, 00:04:48]
- It proposes filters: CMO, chief marketing officer, location, funding raised within the past 6 months, all stages. [00:04:49, 00:04:52, 00:04:57]
- It asks questions back, which he likes. [00:05:01]
- His answers: funding within 180 days, any stage, verified emails required, no industry filter. [00:05:02, 00:05:04, 00:05:09]
- He also asks it to open the finished CSV on his computer. [00:05:10, 00:05:13]
- Result: a CSV of US marketing leaders at many kinds of companies, built by voice alone, with no clicking. [00:05:19, 00:05:23, 00:05:27]
- His favourite part of voice control is cleaning up the data as well. [00:05:35, 00:05:37]
- Rule: Prospeo's search endpoint does not return emails; the enrich endpoint is needed. [00:05:39, 00:05:41, 00:05:43]
- Second request: use the enrich endpoint for all emails. [00:05:59, 00:06:01]
- He notes the enrich endpoint usually returns the company description too. [00:06:06, 00:06:08]
- Second request also: confirm with a Sonnet sub agent that each company is software or SaaS. [00:06:09, 00:06:13]
- Second request also: keep only leads that meet the first criteria, have a valid email and are confirmed SaaS or software. [00:06:17, 00:06:21, 00:06:25]
- Result: all contacts enriched with emails by voice, without him touching anything. [00:08:04, 00:08:06]
- Phone numbers stayed masked because he did not pay extra for them. [00:08:10, 00:08:12]
- Output columns include the company description, a SaaS yes or no, and the reasoning. [00:08:18, 00:08:21, 00:08:24]
- You can review the output and correct which companies count as SaaS. [00:08:31, 00:08:33]

## Use 3: Sonnet sub agents instead of API calls
- Old way: AI fit checks on a company description, keyword or contact went through their OpenAI key, a prompt and a direct call. [00:06:39, 00:06:45, 00:06:49]
- New way: Sonnet sub agents inside Claude Code do the ICP filtering and personalised lines, skipping direct API calls. [00:06:58, 00:07:03, 00:07:07]
- Reason: he says the $200 a month plan gives a lot of extra usage. [00:06:54, 00:06:56]
- Claim: the work runs inside his plan usage, with no extra token costs or other charges. [00:07:24, 00:07:41, 00:07:43]
- His prompt is roughly: prove they are a SaaS company, and use a Sonnet sub agent. [00:07:09, 00:07:12]
- It will probably confirm with him what counts as SaaS before running. [00:07:14, 00:07:16]
- On screen it classifies in batches, such as batch one and batch two as SaaS, by spinning up Sonnet agents. [00:07:32, 00:07:34, 00:07:36]
- He calls it one of his favourite ICP filtering hacks. [00:08:38, 00:08:40]

## Use 4: auto research
- He calls it the most game-changing part of Claude Code. [00:08:44, 00:08:57]
- It is what his agency is working on most right now for customers. [00:08:49, 00:08:50]
- Auto research is a repository by Andrej Karpathy, whom he says many see as a top AI researcher. [00:08:59, 00:09:02, 00:09:04]
- He calls the idea simple; the gain is Claude Code running it repeatedly on its own. [00:09:08, 00:09:12, 00:09:15]
- You give it context on your business or an experiment, plus one number to optimise, such as positive response rate or reply rate. [00:09:20, 00:09:25, 00:09:30]
- Outside cold email it could optimise something like Google Ads bidding. [00:09:34, 00:09:36]
- It then keeps running experiments without you and improves the result over time. [00:09:43, 00:09:48, 00:09:50]
- Reason he gives: marketing is really just testing under a fancier name. [00:10:05, 00:10:07]
- The only input is context up front, such as do not give services away free, plus rules on allowed experiments. [00:10:12, 00:10:16, 00:10:18]
- It connects to the sending tool, such as Smartlead or Instantly (name not checked). [00:10:20, 00:10:22]
- It changes the copy and the lead list and runs the experiments for you. [00:10:24, 00:10:26]
- His agency created an offer campaign loop version, kept in their repository and visualised on screen. [00:10:30, 00:10:33, 00:10:35]
- Context they give per customer: allowed experiment boundaries, allowed offers and the target audience. [00:10:44, 00:10:48, 00:10:51]

### Offer campaign loop
1. Pull recent results from the campaigns auto research is pointed at. [00:10:40, 00:10:42]
2. Judge the latest experiment, such as yesterday's, as better or worse than baseline. [00:10:55, 00:10:57, 00:10:58]
3. Reread the context file to choose new allowed experiments. [00:10:59, 00:11:01, 00:11:03]
4. Change the list filter and the copy. [00:11:04, 00:11:06]
5. Relaunch the campaigns autonomously. [00:11:08, 00:11:10]
6. Store the new experiment so the best list filter and copy are learned over repeated rounds. [00:11:10, 00:11:16, 00:11:20]

- Results claimed: installed for two of their enterprise customers. [00:11:23, 00:11:27]
- They give 10 percent of each customer's total volume to auto research. [00:11:29, 00:11:31]
- For one customer it is starting to beat human-written campaigns. [00:11:33, 00:11:34]

## Side topics
- The cold outbound skills repository is his own, linked in the description (github.com/growthenginenowoslawski/coldoutboundskills). [00:03:19]
- He runs an outbound agency, Growth Engine X per the description, which says it sends 8,000,000 emails a month for clients. [00:06:34]
- His agency installs auto research for customers as a service. [00:08:49, 00:11:23]
- The description offers a free campaign launch through an application form (tally.so/r/mRvWxd). [description]
- The description has his Clay referral link, with 3,000 free credits after upgrading. [description]
- The description links a social proof deck for his agency. [description]
- He mentions a follow-up video. [00:11:48]

## Left out
- Repeated praise ("game-changer", "paradigm shift") and the stick-around prompt: no information.
- Waiting chatter while the agent runs and the sign-off: no information.
- Repeat statements that sub agents cost nothing extra: merged into one line.
- Repeat statements that auto research runs without you touching anything: merged into one line.
- Captions say "Prospector", "Prospector.io" and "Prospector search", written Prospeo.
- Captions say "WhisperFlow", written Wispr Flow.
- Captions say "SmartLead instantly", written Smartlead or Instantly (name not checked).
- Captions say "CloudCode", written Claude Code.
- Captions say "DynaDot", written Dynadot.
- Captions say "open AI", written OpenAI.
- Captions say "Zapier" for the inbox setup API, written Zapmail.
