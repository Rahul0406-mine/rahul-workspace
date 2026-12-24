# Build Your Self-Driving GTM Engine (condensed)

Source: Cargo - GTM Engineering, YouTube, 2026-09-14, 45:54. https://www.youtube.com/watch?v=b5cY2WkqlXs
What it is: a Cargo webinar and live demo on running GTM from a code repository with agents; Auré presents and an unnamed Cargo host frames and asks questions.
Condensed in Claude's words from the auto captions. Every claim and figure is the speakers', not checked. Speakers are inferred from context. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Host: every couple of months Cargo researches something new and shares it with its community. [02:06]
- Host: Cargo has tried this approach in-house and seen very good results. [02:06]
- Host: GTM is splitting into two tracks. [03:30]
- Host: the traditional track is to build your engine and then run the motion yourself. [03:30]
- Host: the new track gives AI the problem, contacts and data, and lets loops work out what to build and run. [04:00]
- Host: top-tier AI companies and AI labs are already on the new track. [04:00]
- Host: the two tracks will converge because the new way is superior, which he calls arguable. [04:28]
- Host: Cargo built many infrastructure primitives for the new track in the last few weeks. [04:28]
- Auré: today's GTM stack works very unlike a real software engineering one. [06:25]
- Auré: the gap in today's coding agents for GTM is a runtime. [11:38, 12:08]
- Auré: the fix is to move from imperative, stateless CLI or MCP calls to a declarative system written in files. [12:33, 13:01]
- Auré: most people in the audience are at level 2, and the big jump now is to level 3. [11:09, 11:38]
- Auré: Cargo itself runs at level 4 today. [37:01]

## Actions and next steps
- Host: build the repo foundation to reach level 3, then level 4. [44:28]
- Host: then talk with Cargo one to one for help reaching proactive level 4. [44:28]
- Host: smaller organizations can take on bigger chunks and larger ones smaller chunks. [44:28]
- Host: if it works, Cargo will release it more widely, with attendees first to implement it. [44:57]
- Auré: book a meeting with him or message him on LinkedIn or "Microsoft" (name not checked) for setup. [44:57]
- Host: Cargo will be back in a few weeks with more. [45:30]

## The problem
- Auré: with agents it is hard to know what ran last night. [05:28]
- Auré: it is also hard to know what the agent changed. [05:28]
- Auré: it is hard to know what the agent got wrong. [05:28]
- Auré: it is hard to stop specific things the agent has built. [05:28]
- Auré: Cargo hit this when it began building its own GTM with coding agents. [05:28, 05:58]
- Auré: a coding agent calls APIs, MCPs and CLIs, then loses it all when the session closes. [05:58]
- Auré: the next session has to pull the same data again to answer questions. [05:58, 06:25]
- Auré: enrichment results are forgotten after the tool call returns them. [06:54]
- Auré: logic deployed into a workflow or orchestration tool is forgotten too. [06:54]
- Auré: starting from scratch each session makes a systematic, autonomous engine very hard to build. [07:23]
- Auré: many people keep one session for everything until they hit the context limit and must summarize. [15:25]

## The fix: a file system the agent reads
- Auré: borrow the long-standing software practice of a file system that agents can read. [07:23, 07:53]
- Auré: put workflows in it, including outbound and inbound ones. [07:53]
- Auré: put the commands you want to run in it. [07:53]
- Auré: put context in it, including ICP, personas and customers. [08:19]
- Auré: the agent then works from written files instead of re-pulling data from many systems. [08:19]
- Auré: from those files the agent can try to work out what to do next. [08:48]
- Host (question): is imperative describing the engine in English, and declarative handing a machine a program to compile and send to Cargo? [14:21]
- Auré (analogy): imperative is like a talk with no recording, forgotten by the next meeting. [14:54]
- Auré: declarative keeps everything clearly written in a GitHub repo, so the session no longer matters. [15:54]
- Host: the promise is a proactive agent that finds its own work, proposes PRs and runs once you approve. [15:54]
- Auré: GTM belongs in git. [16:23]
- Auré: with git, every change has a name. [16:23]
- Auré: you get diffs, history, what was merged and who deployed what. [16:23]

## Five levels of autonomy
- Auré (analogy): like self-driving cars, from level 1 where you do all the driving to level 5 where you only give the destination. [08:48, 09:15]

| Speaker | Level | What happens in GTM | Time |
|---|---|---|---|
| Auré | 1 | You click through UIs to build workflows, send emails and work in the CRM, as people have for about 20 years | [09:43, 10:10] |
| Auré | 2 | You describe the job and a coding agent builds the workflows and sequences; this began a bit over a year ago | [10:10, 10:40, 11:38] |
| Auré | 3 | A runtime plus declarative files let the agent know what was done before | [11:38, 13:01, 13:27] |
| Auré | 4 | The agent iterates and suggests improvements and fixes, based on initiatives | [13:27] |
| Auré | 5 | A fully autonomous engine works toward company goals and initiatives; here he says you still approve its suggestions | [13:55] |

- Auré: later he describes the level 5 goal as the engine doing the job with no human review. [38:26, 38:53]

## Repo structure

| Speaker | Folder | Holds | Time |
|---|---|---|---|
| Auré | Plan | Company-level initiatives | [16:57] |
| Auré | Context | Company facts such as ICP and personas, filled automatically by agents | [16:57, 17:25, 21:23] |
| Auré | Cadences | Audit trail of changes and the reasoning behind them over the weeks | [17:25, 21:23] |
| Auré | Infrastructure | All workflows, outbound sequences and Cargo setup as code | [17:52, 21:53] |
| Auré | Evals | Checks that the agents work properly | [21:53] |
| Auré | Initiatives | Shown in the repo, not explained | [21:53] |

- Host (question): does this replace or merge with an existing GTM repo? [17:52, 18:18]
- Auré: you can download the repo and start fresh, or pull in what is already in your Cargo workspace. [18:18]

## Setup steps
1. Auré: install the Cargo CLI with npm; the package is heard as "cargo.ai/CLI" (name not checked). [18:53]
2. Auré: run the setup command, heard as "cargo.ai" (name not checked). [18:53]
3. Auré: sign in through the browser and go to your workspace. [19:23]
4. Auré: create a new project; his is named "demo 09032026". [19:23, 20:12]
5. Auré: choose a specific use case or start blank; he picks blank. [20:12]
6. Auré: install everything, including Cargo's skills. [20:12]
7. Auré: enter your company domain so the agent researches the company and starts filling context. [20:50]
8. Auré: connect the GitHub repo to Cargo. [22:23]

- Auré (demo): the company research surfaced GTM engineers in B2B companies. [20:50]

## Cookbooks
- Auré: an agent is useless without context, so context capture comes first. [23:27]
- Auré: Cargo has five cookbooks today and plans to add more. [24:27]
- Auré: install a cookbook into the repo, then open Claude Code and tell it what was installed. [24:27, 24:53]
- Auré: Claude Code then adapts the cookbook to your workspace using the skills, which takes a while. [26:01]

### 1. Call capture
- Auré: the skill extracts company context into the repo. [23:53]
- Auré: it updates that context daily through a pull request. [23:53]
- Auré: installing it defines the Cargo workspace as code, so the agent knows what exists and can change and deploy it. [24:53, 25:31]
- Auré (example, prepared earlier on another repo): the daily pull request brings in your latest calls and summaries. [26:32, 27:02]
- Auré: it also updates the context layer with the objects and insights from those calls. [27:02]
- Auré: each morning you merge the change, or comment so it gets edited. [27:33]
- Auré: the script runs daily at 07:00 UTC to fetch call transcripts and update context. [31:15]

### 2. TAM building
- Auré: run it after context is updated; it uses the context to suggest a good first TAM. [28:02, 28:34]
- Auré: it creates an infrastructure folder of code. [29:01]
- Auré: the code includes a data model that adapts to your context; the sample values shown are random. [29:01]
- Auré: it runs agents for account tiering. [29:31]
- Auré: the workspace shows a table of tiers and what counts as a good account, shown on screen. [29:31]

### 3. Agentic engagement
- Auré: it engages people directly from the TAM. [30:08, 30:36]
- Auré: a new agent runs on every person you want to contact. [31:15]
- Auré: the agent sends emails, listens to email events and replies. [31:44]
- Auré: the agent's goal is to book a demo meeting. [31:44]

## Outbound setup
- Host (audience question from David): how do you set up outbound with this? (name not checked) [34:25]

1. Auré: define and buy a sending domain inside Cargo; his example is cargogtm.com. (name not checked) [34:25, 35:00]
2. Auré: create a mailbox on that domain, under his name in the example. [35:00]
3. Auré: create an agent that sends from that mailbox. [35:00, 35:28]

- Auré: the agentic engagement cookbook sets up the domain, mailbox and agents automatically. [35:28]
- Auré: in the Cargo UI, the "Engager" agent uses a send-email action on that mailbox to book meetings. (name not checked) [35:56, 36:26]

## How Cargo runs it in-house
- Auré: Cargo's own repo opens many pull requests about things to build. [32:52]
- Auré: those pull requests can be based on initiatives such as raising revenue. [32:52]
- Auré: they can name the specific TAM to engage. [33:22]
- Auré (example): the agent wrote a plan to engage 100 founder-led-sales accounts from YC and Speedrun. [33:22]
- Auré: merging that pull request starts the work. [33:22]
- Host: it can take over outbound. [33:57]
- Host: it also does customer success for Cargo. [33:57]
- Host: it ships product PRs from feedback. [33:57]
- Host: it reads product logs to detect what needs improving. [33:57]
- Host: Cargo has been doing this for only six or seven weeks. [33:57]

## Getting from level 3 to level 4
- Auré: it took longer than expected. [37:01]
- Auré: too much autonomy early gives ideas that make no sense, because the agent does not know the business. [37:01]
- Auré (example): early pull requests made nonsensical suggestions about customers, markets to pursue and whom to contact. [37:31, 37:56]
- Auré: the agent has to be taught, iteratively, what matters and what does not. [37:56]
- Auré: record everything, including internal calls, customer calls if possible, and Slack channels. [37:56, 38:26]
- Auré: Cargo aims to reach level 5 within six months. [38:26]
- Host: the more detail on the plan and its constraints up front, the shorter the agent's learning period. [38:53]
- Host (example): told only to raise revenue, the agent may take the fastest route, such as asking customers to spend more, which may not be sensible. [39:24]

## Bigger organizations
- Host (question from an attendee, heard as Yorgos): this looks like a 10-person startup setup, so how would it work in larger commercial teams? (name not checked) [39:24, 39:59]
- Auré: companies will have to rethink how sales is structured, as engineering has. [39:59]
- Auré: engineering teams now do the same work with fewer engineers. [40:31]
- Auré: sales teams have not made that shift and still value headcount, which he says he may be wrong about. [40:31]
- Auré: people in sales do not yet think about cutting a team in half, so this can be a challenge. [40:31, 41:01]
- Auré (example): outbound needs no human until the lead reaches a salesperson. [41:01]
- Auré: not all of GTM can run automated, but some parts should be able to. [41:31]
- Host: break the team's knowledge and relationship work into pieces and take them one at a time. [41:31]
- Auré: Cargo itself tries to automate everything internally. [42:00]
- Auré: in an organization of 100 or more, people own narrow areas, so automating everything at once will not work. [42:00]
- Auré: start with specific initiatives that can run automatically. [41:01, 42:29]
- Host: start with the work that needs the least human involvement. [42:29]
- Host (example): demand generation or nurturing. [42:29]
- Auré (example): demand generation is one starting point. [42:29]
- Auré (example): retention is another. [42:29]
- Auré: the agent can do all the work there, with a human only at the end of the process. [42:57]
- Auré: change is harder in a mature team than from scratch. [43:26, 43:57]
- Auré: it is still possible if you prioritize which initiatives to focus on. [43:57]

## Where this is going
- Host: frontier labs have done very well at automating coding work. [42:57]
- Host: knowledge work is AI's next target, with whole teams of AI engineers on it. [42:57, 43:26]
- Host: GTM suits autonomy and it is a matter of time, though current organization structures make it harder. [43:26]
- Host: old-style GTM engineering needs to evolve to match. [43:26]

## Side topics
- Host: Cargo sells the product and platform shown here, so the speakers gain from its adoption. [04:28, 44:28]
- Auré: offers meetings to set it up. [44:57]
- Host: some people write a spec with one agent harness and review it with another, and it works well. [02:36, 02:59]
- Host: the same cross-review works for code. [02:59]
- Host: this cross-review can be built into how you set up your repo. [02:59]
- Host: audience members report using Claude Code, Codex, Cursor, Zed, Qwen, MiniMax and Cargo. [01:10, 02:36, 02:59]
- Host: a user named Jonathan is one of the heaviest Cargo users. (name not checked) [02:59]
- Host: event audiences are now spread widely, including many sign-ups from Latin America, where talks two years ago drew mostly Europeans and some Americans. [01:37]
- Host: this session was deliberately small, mostly people who have used Cargo or spoken with the team. [44:28]

## Left out
- Greetings, attendee roll call and locations: no go-to-market content.
- Recording notice, headcount and wrap-up thanks: event logistics.
- Demo narration, waiting and on-screen navigation: only makes sense on screen.
- Repeats of the session-memory problem: merged into the problem section.
- Video description claims not said in the recording (such as deterministic scoring and the Manifest template): not in the transcript.
- Captions say "aurelia" and "Auré", written Auré (name not checked).
- Captions say "Yogi", read as addressed to Auré (name not checked).
- Captions say "Your ghost", written Yorgos (name not checked).
- Captions say "Cloud Code" and "cloud code", written Claude Code.
- Captions say "spitting", written splitting.
- Captions say "quen" and "Quan", written Qwen.
- Captions say "contacts", written context where the sense is company context.
- Captions say "code capture", written call capture.
- Captions say "core script" and "core transcripts", written call script and call transcripts.
- Captions say "codebook", written cookbook.
- Captions say "full request", written pull request.
- Captions say "time" and "time building", written TAM and TAM building.
- Captions say "specific term", written specific TAM.
- Captions say "agenting engagement" and "agent tick engagement", written agentic engagement.
- Captions say "speedrun", written Speedrun.
- Captions say "UTM", written GTM.
- Captions say "dimension", written demand generation.
- Captions say "close the station", written close the session.
