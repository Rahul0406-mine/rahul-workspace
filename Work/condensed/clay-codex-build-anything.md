# Clay + Codex: build a meeting prep app (condensed)

Source: Alex Lindahl and Everett (Clay), GTM Engineering & AI, YouTube, 2026-10-16, 35:36. https://www.youtube.com/watch?v=jZR8ctZu8RI
What it is: a live build of a rep meeting prep app using Codex, the Clay CLI and Google Calendar.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Everett: Clay has just launched a command line tool, the Clay CLI. [00:00]
- Everett: the trend is moving from clicking through software to working through coding tools and agents. [00:00]
- Everett: the CLI is how Clay lets its users do this agent-driven work with Clay. [00:00]
- Everett: non-technical users can just ask Codex or Claude Code, and the agent operates the API or CLI itself. [00:24]
- Everett: anyone can use it, and he cites Varun (name not checked) using Clay's CLI and API. [00:24]
- Alex: the finished app was built quickly with no technical expertise and saves him and other reps a lot of work. [35:17]

## Actions and next steps
- Everett: Clay is building a skills library that it had not yet announced. [26:02]
- Everett: the skill for this build will be shared in that library once it launches. [26:02, 26:32]
- Alex: a next video should show how to simulate inbound router changes, and Everett agreed. [20:14]

## Basics: what runs where
- Everett: the CLI and coding tools run locally on your computer. [01:41]
- Everett: the Clay workflows are deployed to Clay's own cloud. [01:41]
- Everett: the app lives on your computer, in folders that Codex controls. [01:41]
- Everett: Clay's CLI code is fully public, so no GitHub repository of your own is needed. [02:11]
- Everett: anyone could fork and modify the CLI. [02:11]
- Everett: the only special access needed is to Clay. [02:11]
- Everett: running the workflows spends real Clay credits and actions. [02:31]
- Everett: building with Codex spends real OpenAI tokens. [02:31]

## What you need
- Alex: a Clay login. [23:33]
- Alex: Codex with an OpenAI sign-up. [23:33]
- Everett: a calendar or email account, which most people already have. [23:33]
- Everett: Claude Code or Cursor also work in place of Codex. [23:33]
- Everett: you need the Clay plugin inside the coding tool. [23:33]
- Everett: he mainly uses Claude Code, and built some LinkedIn demos in Codex to try it. [23:33]
- Everett: Claude Code feels more technical and engineer-oriented, while Codex is also very good. [24:02]

## Step 1: install and check
1. Everett: go to developers.clay.com and copy the installation instructions. [00:52]
2. Everett: paste them into Codex and let it install everything. [01:13]
3. Everett: quit Codex and reopen it when told to. [02:31]
4. Everett: ask Codex which Clay user you are; a name and workspace confirm the connection. [02:31, 02:59]

- Everett: agentic coding tools remove most of the setup wrangling that technical tools usually need. [01:13]

## Step 2: pick the idea
- Everett: start by imagining your ideal rep tool. [02:59]
- Everett: his own example took a list of accounts, got contacts, wrote them a message and sequenced them. [02:59]
- Alex: the problem is looking up each meeting attendee one by one on LinkedIn, which is tedious. [03:27]
- Alex: the app reads Google Calendar and extracts the external people (customers). [04:53]
- Alex: Clay enriches each person with title and who they are. [04:53]
- Alex: Clay also researches where they appear online, such as podcasts and blogs. [04:53]
- Alex: those appearances are good sources for hooks and conversation starters. [04:53, 05:22]

## Step 3: plan and prompt
- Everett: describe the interface you want, such as event tiles or a dashboard you can click through to people. [03:27]
- Everett: talk to Codex as you would to a web designer. [03:56]
- Everett: Codex handles the Google Calendar API authentication for the app, as it did the Clay setup. [03:56]
- Everett: build the interface first and the Clay enrichment backend afterwards. [03:56]
- Everett: following software engineers' advice, inspect the plan (spec) before building. [04:24]
- Everett: make your edits mainly in the spec, since Codex writes all the code and you will likely never read it. [04:24, 04:53]
- Everett: spend a few turns in dialogue until you get what you want. [05:22]
- Everett: have the agent make a plan and mock-up, then ask it to hunt for errors and gaps in them. [05:50]
- Everett: telling it to think deeply often surfaces ideas or gaps you missed. [06:07]
- Alex: ask the AI to interview you, with follow-ups, until it has all the context it needs. [06:07, 06:29]
- Everett: these tools work well with plenty of context. [06:29]
- Everett: it is also possible to have too much context in the tool. [06:29]
- Everett: a long conversation with the model is almost the best starting point. [06:55]
- Alex: ask for a mock-up of an app you like (he likes Clay's and Linear's interfaces), then give changes. [06:55]
- Everett: rambling prompts are fine and sometimes work better. [13:37]
- Everett: voice tools such as Wispr Flow help with that. [13:37]
- Alex: one message held several instructions (add a show/hide toggle, hide people and titles by default), and Everett said that is fine. [13:07, 13:37]

## Step 4: build and review the interface
- Everett: Codex writes the front end, such as React components, and manages the repository. [07:19]
- Alex: the build appears to use Codex Sites, a new OpenAI feature. [07:38]
- Everett: Sites shows the website in a side panel inside Codex. [07:38]
- Everett: he believes OpenAI plans to let people deploy these sites to Vercel, Render, Replit and others. [07:38]
- Everett: Clay is thinking about go-to-market apps and may have something to share. [08:05]
- Everett: inspect the first design, which holds filler data, and ask Codex for changes such as adding or removing a search box. [10:22]

## Step 5: build the Clay workflow
- Everett: describe the workflow in plain language and Codex builds it like code, starting with emails as input. [08:34]
- Everett: a short request to create a Clay workflow is enough. [08:34]
- Everett: tools do not always use attached skills well, so for best results name the actions, enrichments or waterfalls and their order. [09:01]
- Everett: Codex uses the Clay agent plugin to build the workflow. [10:52]
- Everett: check the workflow in Clay's interface to confirm it works as intended. [10:52, 14:36]
- Alex: Codex showed a visual map of the planned workflow. [12:16]
- Alex: Codex asked for approval of the webhook-based plan and recommended providers before creating the draft. [12:16]
- Alex: Codex asked which email domain counts as internal and should be excluded. [12:16]
- Alex: Codex asked whether to return the five best web appearances per person. [12:16]
- Alex: he approved the plan, excluded clay.com emails, said yes to the web appearances and asked to connect Google Calendar. [12:45]
- Everett: the workflow takes a calendar event as a webhook and extracts the email. [14:36]
- Everett: it then gets the domain and runs enrichment. [14:36]
- Everett: you can edit the workflow by hand in Clay if Codex does not get it right. [14:36]
- Everett: missing links between steps midway were intermediate, and Codex later wired them itself. [15:02, 16:19]
- Everett: a conditional block skips clay.com attendees so no enrichment credits are spent on them. [16:37]
- Everett: Codex ran a CLI command, Clay workflows create, which uses the Clay API underneath. [15:32]
- Everett: no separate API setup was needed. [15:32, 16:01]
- Everett: Codex explains each step as it goes, so you can make changes midway. [15:02]
- Everett: while Codex runs, you can start planning the next prompt in the same session. [11:21]

## Step 6: connect real data
1. Everett: ask Codex to verify it is connected to your calendar and pulling its events. [20:43]
2. Everett: authorize the Google Calendar application when asked. [21:12]
3. Alex: check the events returned are right, then ask to see them in the app. [21:12]
4. Everett: ask Codex to pull the real data and populate the app. [24:02]
5. Everett: Codex calls the Google Calendar API, feeds the app backend and sends a payload to Clay for enrichment. [24:29]
- Everett: Codex may need further access to log into Google Calendar. [24:29]
6. Everett: Codex states the Clay credit cost, and you approve it. [24:45]

- Everett: the demo ran on Clay's own workspace, shown with a 50 million credit balance. [24:45]
- A speaker: the AI uses the tools and works out how they fit, so you no longer wire them yourself. [21:42]
- A speaker: you need not handle the Google Calendar API, Clay API, website build or deployment, a large unlock for go-to-market engineers. [22:06]

## Step 7: debug and check data quality
- Everett: you can tell Codex to change the workflow to use fewer credits, and it edits the nodes and republishes. [25:34]
- Everett: changing a Clay workflow through Codex works like changing code or a website layout. [25:08, 25:34]
- Everett: Codex hit a payload problem and edited the workflow on its own. [25:08]
- Everett: recent runs in Clay show the data Codex sends through the workflow. [27:57]
- Everett: Codex noticed it was sending failed payloads and went back to fix the wiring. [27:57, 28:21]
- Everett: pairing with Clay adds input inspection, run history, version control and observability that calling data providers directly from Codex lacks. [28:21]
- Alex: you can see which runs fail or succeed and each record's path through the workflow. [28:50]
- Everett: click into an error to find a wiring issue or an enrichment that is not running. [28:50, 29:20]
- Everett: fix it yourself or, better, let Codex fix it. [29:20]
- Everett: the Clay plugin's skill tells Codex how to edit and interact with Clay workflows. [30:26, 30:52]
- Everett: the skill returns errors and suggested fixes to Codex. [30:52]
- Everett: the failed run completed after the fix, and Codex sent more test payloads. [30:52, 31:21]
- Everett: completed runs are not enough; for example, 10 complete runs with only 2 LinkedIn profiles signals a needed change. [31:49]
- Everett: most attendees ended up enriched to acceptable quality. [32:31]
- Everett: after judging quality good enough, Codex edited the app code to receive the enriched data. [32:31]
- Everett: the finished app showed meetings by day with Clay data, for example Monica Perez, global head of customer success at Lovable, with research on her. (name not checked) [34:48]

## Clay workflows vs Clay tables
| Speaker and point | Tables | Workflows | Time |
|---|---|---|---|
| Everett: interface | Spreadsheet, column-by-column enrichment, good for debugging and scrolling data | Step-based flow, described as tables 2.0 | [17:06, 17:39] |
| Everett: row limit | Capped at 50,000 rows | Removes this limit | [17:18, 17:39] |
| Everett: conditional logic | Many conditional statements get very messy | Handles advanced logic | [17:18, 17:39] |
| Everett: loops | Cannot loop back | Can loop back | [17:18, 17:39] |
| Everett: vibe-coded nodes | Cannot be added | Can be added | [17:18, 17:39] |
| Everett: observing runs at scale | Cannot observe hundreds of thousands of record runs at once | Can do this | [17:39] |
| Everett: agent plugin | Can read data, cannot build tables | Connected to the plugin and buildable from it | [17:39] |
| Everett: error correction | Needs a person at the computer | Tooling can observe and correct errors | [29:41] |

- Everett: the two can often do the same things. [16:37]
- Everett: over time, workflows will be the main way people use Clay through tools like this. [30:07]

## Clay API vs Clay MCP
| Speaker and point | Clay API | Clay MCP | Time |
|---|---|---|---|
| Everett: users | GTM engineers, RevOps, marketing ops, sales ops | Reps and other users | [33:00] |
| Everett: where it works | Codex and Claude Code | ChatGPT, Claude, Slack and other MCP interfaces | [33:30, 33:59] |
| Everett: technical level | More technical, though still not very | Much less technical | [33:59] |

- Everett: the MCP runs managed functions for tasks such as account research and enriching people. [33:30]
- Everett: ops teams can build golden functions for reps and deploy them to the MCP. [33:30]
- Everett: example function: look up an account hierarchy specific to your company. [33:30]
- Everett: example function: find your executives who have relationships with a target company's executives. [33:59]
- Alex: GTM engineers can codify how the best reps work and deploy it to everyone, raising the whole team's floor. [34:26]

## Ideas to extend the app
- Everett: add a deep research button for a meeting you have no context on, running a separate Clay workflow. [18:07, 18:34]
- Alex: several Clay workflows can power one app. [19:00]
- Everett: Clay tables can be connected to the app too. [19:00]
- Everett: schedule a daily calendar refresh with a Slack message about who you are meeting. [22:06, 22:36]
- Everett: email the people you are meeting a custom app relevant to the meeting. [22:36]
- Everett: in his API series on LinkedIn he posted an app that used no Clay data and only monitored an inbound workflow's metadata. [19:00]
- Everett: that metadata can show row errors, lead counts and how many leads are processing. [19:00, 19:22]
- Everett: technical operations GTM engineers will want monitoring like this for many of their systems. [19:22]
- Alex: RevOps could build observability apps across tables and workflows. [19:22, 19:46]
- Everett: use the Clay API to simulate inbound router changes before making them live. [19:46, 20:14]
- Everett: Clay often adjusts its own inbound router, and used to do so live and then watch the result. [19:46]
- Everett: example: route companies over 500 people to mid-market instead of enterprise and see the meetings mid-market reps would get. [20:14]

## Side topics
- Everett is from Clay, so he gains from the Clay products promoted here (CLI, API, MCP, workflows, plugin, skills library). [00:00, 26:02]
- Alex's channel description says he was one of Clay's first GTM engineers and promotes his own GTM Engineering newsletter. [35:17]
- Everett: while waiting, give agents other work, including overnight or during meals. [09:53]
- Everett: advanced users can run multiple agents on different parts of an app. [09:25]
- Everett: many go-to-market engineers may soon have builds running even away from the computer, with very large productivity gains. [09:53]
- Everett: Codex notifies you when a task finishes, so you can work elsewhere. [23:04]
- Everett: the industry has not yet worked out how to be most productive with this. [23:04]
- Everett: people working with agents will soon get far more done than one person alone. [23:04]
- Everett: better models and tooling should let you give an instruction, walk away and return to a finished build. [29:20, 29:41]
- Everett: taste matters more than ever for go-to-market engineers, more than technical knowledge. [11:51]
- Everett: a working workflow may not be the one you want, so expect to steer and tune it. [11:51, 12:16]
- Everett: Clay's interface remains useful for double-checking, observability and test runs. [11:21]
- Everett: for live demos, hide attendee emails and company names. [12:45, 13:07]
- Everett: turn a finished build into a skill to repeat it or hand it to others. [26:02]
- Everett: a shared skill is downloaded, loaded into your AI and run to get the same result. [26:02, 26:32]
- A speaker: skills that call Clay and other tools suit distribution to a sales team through Codex, ChatGPT or Claude. [26:32]
- Everett: use the most advanced model you can for planning. [27:01]
- Everett: execution can use faster, cheaper or lower-token models. [27:01]
- Everett: you can also choose an older model whose behaviour you know, or a different effort level. [27:01]
- Everett: Clay likewise lets you pick a stronger model for tasks such as web research. [27:29]
- A speaker: check the selected model, since the tool opens with the last one used and may waste tokens. [27:29, 27:57]

## Left out
- Greetings, jokes, praise, the subscribe request and the sign-off: no information.
- On-screen click directions, tab switching and progress narration: only make sense on screen.
- Repeated remarks on no technical setup and natural language building: merged.
- Alex's side remark about being able to change or debug the app instantly: merged with the editing points.
- Mid-demo change to show titles and some company information while keeping names private: a demo display tweak; the default hiding and the demo privacy tip are kept.
- captions say "Cloud Code" and "Cloud", written Claude Code and Claude.
- captions say "whisper flow", written Wispr Flow.
- captions say "Excel is typing this", written as Alex typing.
- captions say "linear UI", written Linear.
- captions say "ejected coding tool", read as agentic coding tool.
- captions say "Clay API plugin", written Clay plugin.
- captions say "rich people", written enriching people.
- captions say "alexlindolaclay.com", read as Alex's Clay calendar account.
- captions end the question about needing a personal GitHub repo with "or now", read as "or no".
- "Varun" is kept as heard (name not checked).
