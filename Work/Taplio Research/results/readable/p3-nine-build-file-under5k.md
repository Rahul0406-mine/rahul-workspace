# p3-nine-build-file-under5k

Fetched 2026-12-06T16:28:17.088533+00:00. Params: `{"query": "I built this workflow, here is the file", "max_followers": 5000, "max_days_old": 365, "lang": "en", "limit": 20}`. Raw file: `raw/20261206T162817-p3-nine-build-file-under5k.json`. Posts: 20.

## 1. Mike Fishbein  ({"name": "Mike Fishbein", "headline": null, "profile_url": "https://www.linkedin.com/in/michaelbfishbein", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAAOhYDkBgXoHN0crRBknBylxTkRLne0WoPs.jpg", "followers_count": 4338})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7435327349828509696/
- metrics: {"likes": 213, "comments": 561, "shares": 5}
- published: 2026-03-05T14:16:21.901Z  language: en

I turned Claude Code into the ultimate slide deck agent. It runs our entire pipeline from discovery to client stand ups. 

My company Atherial is on track for a record quarter. Making demo decks, proposals, and kickoff decks became a full-time job. So I built this system that cut time by 83% and improved quality. 

It's 6 Slash Commands and 5 Skills that crush design and copy based on context from prospect call recordings.

No more 3am wake ups fiddling with spacing issues. Just text prompt Claude Code and it builds for you in code. 

Here's what it does: 

- Run /new-demo-deck and it grabs client context, duplicates a template, applies copywriting and design system Skills, and builds every slide including a Mermaid architecture diagram. 

- Run /demo-proposal and it converts the demo deck into a proposal. It grabs the demo call recording transcript, extracts what changed, makes scope adjustments, and asks you questions on what else you want to propose.
 
- Run /add-weekly-update and it builds a full standup deck: what we built, updated architecture diagram, open questions for the client, and what we're building next. 

- Every command reads the same Skills before writing a single word of copy or code. You update the skills once and every future deck inherits them. No more reminding AI not to use em dashes. 

How to build this:

- Create a .claude/commands/ folder. Every .md file you put in it becomes a slash command that you can run from the Claude Code CLI. Write each command as a numbered workflow: what to ask you the user, what files to read, what to build, and where to save the output.

- Create a .claude/skills/ folder for best practices docs. They get read by commands that need them. Copywriting rules, brand guidelines, pricing tiers, diagram patterns. Point every command at the same skills files and tell it to read them before writing. 

- Create templates with your design system and the standard content slide options. Currently, Gemini 3.1 is best for design and Claude Sonnet 4.6 is best for copy IMO. 

- Use a consistent content/ folder structure. proposals/[client]/ for deck configs. calls/[client]/ for transcripts and dev updates. Give every command the same folder conventions so everything is organized.

- Push to GitHub + Vercel so you can share links with clients. 

Custom agents and tools like this are how we're building an AI-Native Agency. We're a team of 2 building a $2M company. 

Want a plan .md file you can give to Claude Code to build this deck agent for you? Comment "DECK" and I'll DM you the doc.

## 2. Victor Sankin  ({"name": "Victor Sankin", "headline": "", "profile_url": "https://www.linkedin.com/in/victor-sankin-89377b7a", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAABDX-i8BZGXeyitgp5Ey_XMB4kSl69RBfWs.jpg", "followers_count": 2830})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7442134965137338368/
- metrics: {"likes": 63, "comments": 87, "shares": 0}
- published: 2026-03-24T09:07:23.870Z  language: en

You can speed up learning from courses right now.

I set up Claude Code + Chrome, and while you watch the lesson, the agent structures the material.

I gave it one job: collect content from open public sources, organize it in Markdown, and save it using a template.

Here is the exact setup.

1. You need a paid Claude plan. Pro is $20/month or $200/year. Max 5x is $100/month. Max 20x is $200/month.

2. Install Claude Desktop - claude .ai/download

3. Add the Claude extension from the Chrome Web Store

4. In Terminal, run: npm install -g @ anthropic-ai/claude-code

5. In Claude Desktop, go to Settings > Connectors and turn on Chrome

6. Check that Claude in Chrome is enabled and available in Desktop through Connectors

If the extension is active and the connector is enabled, it works.

7. CLAUDE .md is the agent's brain at the start

Create a file called CLAUDE .md in your working folder.

This is not just a README.

This is the agent's starting context.

The agent reads it every time it starts and understands:

what project it is working on
how to name files
what format to save in
what to do if something goes wrong

8. Folder structure

/my-project/
CLAUDE .md
.claude/
settings .local .json
output/

Where:

CLAUDE .md = instructions for the agent
settings .local .json = permissions
output/ = the folder where the agent writes files

9. Legal use cases for automation

Summarizing open articles, blogs, and documentation
Structuring your own notes
Collecting public data like jobs, prices, and announcements
Automating your own Google Docs and Sheets
Monitoring public pages

10. How to use it with courses legally and fast

You should not scrape paid platforms.

But an agent can still make learning much faster in a different way.

While you watch the lesson, the agent structures the material.

The workflow looks like this:

1. You watch the video and manually open the transcript

2. The agent sees the open tab and moves the text into a Markdown file using your template

3. After each lesson, a finished summary appears in the /output/ folder

4. What to put in CLAUDE .md for courses

Mode: course note-taking

Wait until I open the lesson.

When I type "ready", read the transcript from the active tab and save it to /output/ using this template:

Title
Key points
Examples
My notes

11. What you get at the end

a structured archive of the whole course
cross-links between lessons
one summary file for the full course
your personal notes built into the context

A 3-day course turns into a few hours of watching plus a finished knowledge base.

You are still the one watching.

The agent just makes sure the knowledge does not disappear.

12. What breaks ToS and is better to avoid

Automatically going through lessons without human participation
Downloading video or protected content
Mass parsing of paid platforms in ways that bypass rate limits

## 3. Alex Lavaee  ({"name": "Alex Lavaee", "headline": "", "profile_url": "https://www.linkedin.com/in/alexlavaee", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAACqPdCoBcNLsjWV2QflyUuBhEUkGfVtLlEA.jpg", "followers_count": 2109})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7434664464689451009/
- metrics: {"likes": 89, "comments": 6, "shares": 14}
- published: 2026-03-03T18:22:17.768Z  language: en

OpenAI's harness engineering team built a million-line codebase with just 3 engineers. Their biggest lesson: progress was slow until they stopped focusing on the agent's coding ability and instead started building the tools, feedback loops, and scaffolding that made agents reliable.

Every serious agentic engineering company or developer has arrived at the same place.

Anthropic built a 100K-line C compiler across 2,000 Claude Code sessions and found environment design was as critical as model capability. Geoffrey Huntley demonstrated autonomous loops shipping MVPs but only with senior engineering judgment guiding every loop. Vivek Trivedy coined "harness engineering" and Dexter Horthy showed that managing context utilization is the difference between agents that hallucinate and agents that ship. A new paper (Vasilopoulos, 2026) validated it across 283 development sessions: three-tier context infrastructure on a 108K-line codebase prevented failures that single-file AGENTS.md can't handle at scale.

Addy Osmani nailed it: "The rise of AI coding doesn't replace the craft of software engineering — it raises the bar for it."

This is why I built Atomic (https://lnkd.in/g923WPGG) with the sole purpose of making coding agents function on complex work. It's an open-source CLI that wraps Claude Code, GitHub Copilot CLI, and OpenCode with the infrastructure layer these teams built, but that coding agents don't ship with:

-> Specialized sub-agents that research your codebase in parallel with scoped system prompts tuned per task (locating files, analyzing implementations, finding patterns to model after, web research) that outperform general-purpose explore agents
-> Persistent memory via filesystem-backed research docs and specs enabling agents to rebuild context from disk artifacts. Every prompt template is technically curated to be optimized for both coding agent consumption and human review at each checkpoint
-> Structured flywheel: Research → Spec → Execute → Verify (Review + Debug) with explicit human-in-the-loop gates via waitNodes in a graph execution engine
-> Event-driven streaming layer — a unified client interface across all three SDKs routes workflow events, agent lifecycle, and UI updates through a single resilient pipeline regardless of provider
-> Ralph — DAG-based autonomous execution with dependency-aware task scheduling, parallel worker dispatch, and a reviewer sub-agent that audits output and performs fixes

Depending on your agent of choice, Claude Code, GitHub Copilot CLI, or OpenCode is the engine. Atomic is the harness. Agents need infrastructure to be reliable on complex work or the same principle as production systems needing CI/CD and monitoring.

Open source. Local-first. No cloud dependency. https://lnkd.in/g923WPGG

For a technical deep dive into harness engineering and learnings applied to Atomic check out the post here: https://lnkd.in/gjcQK7fe

## 4. Maryam Miradi, PhD  ({"name": "Maryam Miradi, PhD", "headline": null, "profile_url": "https://www.linkedin.com/in/maryammiradi", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAAL6vg4BpRRm1GeavAlqBcvltv39PXHen68.jpg", "followers_count": 4079})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7448766184977502209/
- metrics: {"likes": 177, "comments": 26, "shares": 0}
- published: 2026-04-11T16:17:29.882Z  language: en

🛠️🧭 How to Build AI Agents from Scratch – Even If You’ve Never Done It Before.
Using my 𝗦𝗠𝗔𝗥𝗧 𝗖𝗢𝗠𝗣𝗔𝗦𝗦 𝗿𝗼𝗮𝗱𝗺𝗮𝗽 I built 𝗮 𝗖𝘆𝗯𝗲𝗿 𝗗𝗲𝗳𝗲𝗻𝘀𝗲 𝗦𝘆𝘀𝘁𝗲𝗺 in 12 minutes in Langgraph.

My Hands-on Tutorial: https://lnkd.in/ehDfxUxv
Here is my roadmap so you can build it Yourself:

𝗣𝗵𝗮𝘀𝗲 𝟭: 𝗦𝗠𝗔𝗥𝗧 (The Core) 

》𝗦𝘁𝗲𝗽 𝟭: 𝗦etup & Stack
✸ Don't start from zero. Initialize the core requirements.
✸ Choose cost-effective models for high-volume analysis.

→ Tools: LangGraph, LangChain, OpenAI

》𝗦𝘁𝗲𝗽 𝟮: 𝗠ission
✸ Define the exact goal. We aren't building a chatbot.
✸ Goal: "Ingest logs, detect anomalies, and classify risks."

→ Outcome: A clear objective for the agent system.

》𝗦𝘁𝗲𝗽 𝟯: 𝗔rchitecture
✸ Map out the team structure (Nodes).
✸ Assign specific roles: Ingest, Detect, Classify, Report.

→ Concept: Multi-Agent Nodes instead of one massive prompt.

》𝗦𝘁𝗲𝗽 𝟰: 𝗥easoning
✸ Equip agents with "ReAct" (Reason + Act) capabilities.
✸ Allow them to think before they decide to use a tool.

→ Framework: ReAct Agent Construction

》𝗦𝘁𝗲𝗽 𝟱: 𝗧ools
✸ Create Python functions the AI can call upon.
✸ Specific skills: Pattern Detector, Anomaly Detector, Threat Lookup.

→ Code: @ tool decorated functions

For 9 more Real-World AI Agents Projects (incl. architecture, tools, design) Watch this:
https://lnkd.in/eAxVTess

𝗣𝗵𝗮𝘀𝗲 𝟮: 𝗖𝗢𝗠𝗣𝗔𝗦𝗦 (𝗧𝗵𝗲 𝗡𝗮𝘃𝗶𝗴𝗮𝘁𝗶𝗼𝗻) 

》𝗦𝘁𝗲𝗽 𝟲: 𝗖ollaboration
✸ Build the Graph (The Workflow).
✸ Define Edges: Connect Ingest → Detect → Classify.
✸ Add Conditional Logic: If no threats found → End.

→ Tool: LangGraph StateGraph

》𝗦𝘁𝗲𝗽 𝟳: 𝗢perate
✸ Run the initial pass to validate the data flow.
✸ Ensure the graph compiles and agents communicate.

→ Action: Initial execution & debugging.

》𝗦𝘁𝗲𝗽 𝟴: 𝗠emory
✸ Add persistence so agents share context.
✸ Use a Checkpointer so Agent B knows what Agent A saw.

→ Tool: LangGraph MemorySaver

》𝗦𝘁𝗲𝗽 𝟵: 𝗣resent & Prompt
✸ Force outputs into readable formats (Markdown).
✸ Refine personas: "You are a Senior Security Analyst."

→ Technique: System Prompt Engineering

》𝗦𝘁𝗲𝗽 𝟭𝟬: 𝗔ssess
✸ Validate the output against business logic.
✸ Check Agent Confidence Scores against real data.

→ Metric: Precision/Recall on anomalies.

》𝗦𝘁𝗲𝗽 𝟭𝟭: 𝗦ense (The UI)
✸ Stop working in the terminal.
✸ Build a simple frontend for file uploads.

→ Tool: Gradio Interface

》𝗦𝘁𝗲𝗽 𝟭𝟮: 𝗦how (Live Dashboard)
✸ Deploy the system.
✸ Allow users to upload logs and see real-time agent collaboration.

→ Result: A production-ready Cyber Defense Dashboard.

—-

ꆛ Join 46,000 AI Agents Builders - free:

+ Zero to Hero: How to Build AI Agents (30-min training)
+ 2 Guides: 88 pages of real-world agent best practices

→ https://lnkd.in/eqDxeGFR

## 5. Salman Habib  ({"name": "Salman Habib", "headline": null, "profile_url": "https://www.linkedin.com/in/salman-habib-3479191b9", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAADLcC6cB6ozfgBhYfUbvNyF-OuPY3-phpxc.jpg", "followers_count": 253})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7427550813935583232/
- metrics: {"likes": 234, "comments": 51, "shares": 9}
- published: 2026-02-12T03:15:11.263Z  language: en

Claude Code can build workflows faster. So why do I still use N8N?

I built the same workflow twice.
One in Claude Code. One in N8N.
Claude Code finished in 20 minutes. N8N took 30.
So why am I still picking N8N for client projects?
Here's what nobody's talking about.
When you build in N8N, you drag the tools in, connect them, hit activate.
Done. It runs.
When Claude Code builds you an agentic workflow, it writes beautiful code.
Then you need somewhere to host it. Then you need to deploy it. Then you pray nothing breaks.
But things break. Always.
In N8N, I click "Executions." I see exactly where it failed. I see the data that caused it. I fix it in 2 minutes.
In code? I'm digging through files. Or I give the whole codebase back to Claude and explain what went wrong. Then I get updated files. Then I redeploy. Then I test again.
Want to add a new step to your N8N workflow?
Drag. Drop. Connect. Done.
Want to add something to your Claude-built agent?
Open the code. Explain the change. Review the output. Test. Redeploy.
Every. Single. Time.
Look, I love Claude Code. I use it daily.
And I love N8N. I've built 300+ workflows on it.
This isn't about which tool is "better."
It's about which problem you're solving.
Claude Code builds things fast. N8N keeps things running.
For most service businesses, "running" is the whole game.
94% of my clients are still using workflows I built years ago.
Not because I'm a genius.
Because when something breaks at 2am, they can see exactly what happened.
They fix it themselves.
That's the 10% human in the loop I always build in.
My take: stop comparing Claude Code to N8N.
One is a builder. One is an operator.
You probably need both.
What are you using right now for your automations?

## 6. Agustín Zago  ({"name": "Agustín Zago", "headline": null, "profile_url": "https://www.linkedin.com/in/agustinzago", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAACBnzFQBS_K7Blekn_qg3c8HNUVrk6QXpBY.jpg", "followers_count": 842})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7419955934220931072/
- metrics: {"likes": 52, "comments": 4, "shares": 2}
- published: 2026-01-22T04:15:50.833Z  language: en

𝐏𝐥𝐞𝐚𝐬𝐞 𝐬𝐭𝐨𝐩 𝐥𝐞𝐭𝐭𝐢𝐧𝐠 𝐲𝐨𝐮𝐫 𝐀𝐈 𝐠𝐮𝐞𝐬𝐬.

We often complain that AI agents "lose the plot" or ignore existing architectural patterns. But usually, that’s because we skip the most critical steps of software engineering: Research and Planning.

To fix this, I implemented a modular Context Engineering Framework for Claude, strictly following the ACE (Advanced Context Engineering) methodology made by HumanLayer.

Instead of a chaotic chat, I built a structured CLI workflow that forces the agent to adhere to a strict development lifecycle:

Phase 1: Research ( /𝚛𝚎𝚜𝚎𝚊𝚛𝚌𝚑_𝚌𝚘𝚍𝚎𝚋𝚊𝚜𝚎) Before writing a single line of code, the agent must analyze the current architecture, dependencies, and patterns. It generates a docs file explaining how it understands the system.
Phase 2: Plan ( /𝚌𝚛𝚎𝚊𝚝𝚎_𝚙𝚕𝚊𝚗) Based on the research, it creates a detailed implementation plan. If the plan is wrong, we fix it here—not in the code.
Phase 3: Implementation ( /𝚒𝚖𝚙𝚕𝚎𝚖𝚎𝚗𝚝_𝚙𝚕𝚊𝚗) Only once the context is clear and the plan is approved, the agent executes the code.

Key principle: Context Hygiene. Clearing the terminal (/𝚌𝚕𝚎𝚊𝚛) between phases ensures the context window never gets polluted with irrelevant data (keeping it below 40%).

The Results: 
- Almost zero hallucinations
- Code that actually fits our style guide
- Automatic documentation for every PR
- 4x cost reduction through cache optimization
- Faster development cycles with fewer refactorings 

Winclap doesn't just allow AI adoption, it actively supports engineers in exploring how these tools can amplify our capabilities.

A huge thank you to Dexter Horthy and the HumanLayer team for pioneering this space and sharing their learnings so openly. Their work on context engineering is genuinely changing how we build with AI.
 
#AI #DeveloperProductivity #ContextEngineering #ClaudeAI

## 7. Natalia Gawlik  ({"name": "Natalia Gawlik", "headline": "Marketing Manager @ Houdiny | Helping 10,000+ teams automate LinkedIn & Email outreach and generate leads on autopilot", "profile_url": "https://www.linkedin.com/in/natalia-gawlik-2011133a3", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAGLLYmEBJ9iA0zJxCu8mfCCP3rp_Fo0R7CQ.jpg", "followers_count": 1135})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7458421683377594369/
- metrics: {"likes": 197, "comments": 1067, "shares": 13}
- published: 2026-05-08T07:45:00.091Z  language: en

I replaced 4 hours/day of Manual LinkedIn outreach with Claude

Thats why I built an AI Lead Generation System

Most people use Claude like a tool.

Top performers use it as an AI SDR.

But only if you set it up right.

Here's the 6-steps setup: 👇

1️⃣ Step 1: Give It a Role
Not: "Write me a LinkedIn message"
Yes: "You are my AI SDR. Your job is to find warm signals, score leads 0-100, and write personalized DMs that reference their specific buying intent."

2️⃣ Step 2: Build Workflows, Not One-Offs
Stop re-explaining everything every time.
e.g. Build 3 repeatable workflows:
→ Signal capture (find warm leads)
→ Lead scoring (qualify 0-100)
→ Message writing (personalize by signal)

3️⃣ Step 3: Give It Memory
Keep a context file with:
→ Your ICP
→ Your value prop
→ Your tone/style
→ Past winning messages
→ Current projects

4️⃣ Step 4: Let It Handle Low-Value Work
Audit your week. What takes time but doesn't need you?
→ Finding leads
→ Researching signals
→ Writing first drafts
→ Scoring leads
→ Use a Workflow to send Connection Request and Messages
⭐️ That's your Claude task list.

5️⃣ Step 5: Refine Weekly
Every Friday, review outputs:
→ What didn't hit the mark?
→ What prompt change would fix it?
→ What new task can I add?
Your system compounds. The tool doesn't get better. Your prompts do.

6️⃣ Step 6: Scale What Works
One workflow saves 4 hours/week? Build 3 more.
→ Signal capture
→ Lead scoring
→ Message writing
→ Reply handling
→ Meeting qualification

🏆 The result:
Before: 4 hours/day on manual prospecting

After: 30 min/week reviewing Claude's work

The difference: 
Manual Outreach VS. A predictable Lead Generation System

Want the exact setup?

👉 Comment "SYSTEM" and I'll send you:
↳ The 6-step Claude AI SDR system
↳ 5 copy-paste prompts (signal capture, scoring, messaging)
↳ Context file template
↳ Weekly refinement checklist
↳ Outreach Workflows

P.S: The ones who implement this will be running modern operation in 30 days.

## 8. Sandeep Gulati🎯  ({"name": "Sandeep Gulati🎯", "headline": null, "profile_url": "https://www.linkedin.com/in/sangulati", "image": "https://app.tweethunter.io/emptyProfile.jpg", "followers_count": 4112})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7434885525536313344/
- metrics: {"likes": 1024, "comments": 251, "shares": 0}
- published: 2026-03-04T09:00:42.781Z  language: en

Stop using one AI tool for everything.
I’ve watched marketing teams burn entire quarters doing exactly that.

They pick one model.
Standardise on it.
Force every workflow through it.

Then they wonder why:

• Outputs feel inconsistent
• Insights contradict each other
• Workflows break under pressure
• The ROI slide looks optimistic but fragile

Here’s the uncomfortable truth for 2026:

The tool isn’t the decision.
The workflow is the decision.

🎯 AI in Digital Marketing Is a Stack, Not a Subscription

Different tools solve different problems.

Trying to use one for everything is like running paid media, SEO, CRM, and analytics from the same spreadsheet.

Let’s make this practical 👇

🧠 ChatGPT → Ideation & Structured Drafting

Best for:

• Campaign brainstorming
• GTM outlines
• Messaging variations
• Scenario modeling

Use it to expand thinking.

Don’t use it as your final source of truth.

📄 Claude → Deep Document Analysis

Best for:

• Reviewing 30-page strategy docs
• Extracting insights from research
• Long-form synthesis

Use it when depth matters.

🔎 Perplexity → Cited, Real-Time Research

Best for:

• Market validation
• Competitive scanning
• Trend sourcing with citations

Use it when accuracy matters.

🧩 Gemini → Workspace Integration

Best for:

• Google Workspace collaboration
• Slide drafting
• Document workflows

Use it when context across files matters.

📊 Grok → Trend & Sentiment Monitoring

Best for:

• Real-time cultural signals
• Social sentiment analysis
• Rapid reaction insights

Use it when speed and pulse matter.

🏗 The 2026 Leadership Shift

The teams pulling ahead aren’t asking:
“Which AI is best?”

They’re asking:
• Which tool fits this task?
• Where does human review sit?
• How is quality evaluated?
• Who owns the outcome?

That’s workflow architecture.
That’s operating model design.
That’s where advantage compounds.

🧠 The 3C AI Leadership Model™

1. Clarity → Define what each tool is responsible for.
2. Control → Govern how it’s deployed and evaluated.
3. Capability → Execute across the stack without fragility.

Without that?

You don’t have an AI strategy.
You have multiple subscriptions.

🛠 Make This Actionable This Week

Ask your team:

1️⃣ Which tool is assigned to which workflow?
2️⃣ Who owns the output quality?
3️⃣ How are we measuring performance and drift?
4️⃣ What happens when the tool fails?

If those answers are unclear, the tools aren’t the problem.

The operating model is.

🎯 In 2026, AI in Digital Marketing Is About:
❌ Not “best model debates”
❌ Not viral tool hype
❌ Not prompt tricks

It’s about:
✅ Mapping tools to decisions
✅ Designing governed workflows
✅ Protecting brand + budget
✅ Turning AI into infrastructure

Stop chasing the tool.
Design the system.

🔁 Repost if you believe systems beat subscriptions
➕ Follow Sandeep Gulati🎯 for AI × digital marketing × frameworks built for what’s coming next

👉 Join Proptifi.com for more AI-powered interior design ideas

IC: Ashish Joshi

## 9. Sandeep Gulati🎯  ({"name": "Sandeep Gulati🎯", "headline": null, "profile_url": "https://www.linkedin.com/in/sangulati", "image": "https://app.tweethunter.io/emptyProfile.jpg", "followers_count": 4112})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7439324621075714048/
- metrics: {"likes": 316, "comments": 134, "shares": 0}
- published: 2026-03-16T15:00:05.632Z  language: en

Stop using one AI tool for everything.
I’ve watched marketing teams burn entire quarters doing exactly that.

They pick one model.
Standardise on it.
Force every workflow through it.

Then they wonder why:

• Outputs feel inconsistent
• Insights contradict each other
• Workflows break under pressure
• The ROI slide looks optimistic but fragile

Here’s the uncomfortable truth for 2026:

The tool isn’t the decision.
The workflow is the decision.

🎯 AI in Digital Marketing Is a Stack, Not a Subscription

Different tools solve different problems.

Trying to use one for everything is like running paid media, SEO, CRM, and analytics from the same spreadsheet.

Let’s make this practical 👇

🧠 ChatGPT → Ideation & Structured Drafting

Best for:

• Campaign brainstorming
• GTM outlines
• Messaging variations
• Scenario modeling

Use it to expand thinking.

Don’t use it as your final source of truth.

📄 Claude → Deep Document Analysis

Best for:

• Reviewing 30-page strategy docs
• Extracting insights from research
• Long-form synthesis

Use it when depth matters.

🔎 Perplexity → Cited, Real-Time Research

Best for:

• Market validation
• Competitive scanning
• Trend sourcing with citations

Use it when accuracy matters.

🧩 Gemini → Workspace Integration

Best for:

• Google Workspace collaboration
• Slide drafting
• Document workflows

Use it when context across files matters.

📊 Grok → Trend & Sentiment Monitoring

Best for:

• Real-time cultural signals
• Social sentiment analysis
• Rapid reaction insights

Use it when speed and pulse matter.

🏗 The 2026 Leadership Shift

The teams pulling ahead aren’t asking:
“Which AI is best?”

They’re asking:
• Which tool fits this task?
• Where does human review sit?
• How is quality evaluated?
• Who owns the outcome?

That’s workflow architecture.
That’s operating model design.
That’s where advantage compounds.

🧠 The 3C AI Leadership Model™

1. Clarity → Define what each tool is responsible for.
2. Control → Govern how it’s deployed and evaluated.
3. Capability → Execute across the stack without fragility.

Without that?

You don’t have an AI strategy.
You have multiple subscriptions.

🛠 Make This Actionable This Week

Ask your team:

1️⃣ Which tool is assigned to which workflow?
2️⃣ Who owns the output quality?
3️⃣ How are we measuring performance and drift?
4️⃣ What happens when the tool fails?

If those answers are unclear, the tools aren’t the problem.

The operating model is.

🎯 In 2026, AI in Digital Marketing Is About:
❌ Not “best model debates”
❌ Not viral tool hype
❌ Not prompt tricks

It’s about:
✅ Mapping tools to decisions
✅ Designing governed workflows
✅ Protecting brand + budget
✅ Turning AI into infrastructure

Stop chasing the tool.
Design the system.

🔁 Repost if you believe systems beat subscriptions
➕ Follow Sandeep Gulati🎯for AI × digital marketing × frameworks built for what’s coming next

👉 Join Proptifi.com for more AI-powered interior design ideas

IC: Ashish Joshi

## 10. Sandeep Gulati🎯  ({"name": "Sandeep Gulati🎯", "headline": null, "profile_url": "https://www.linkedin.com/in/sangulati", "image": "https://app.tweethunter.io/emptyProfile.jpg", "followers_count": 4112})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7442495704557715456/
- metrics: {"likes": 671, "comments": 194, "shares": 0}
- published: 2026-03-25T09:00:50.850Z  language: en

Stop using one AI tool for everything.
I’ve watched marketing teams burn entire quarters doing exactly that.

They pick one model.
Standardise on it.
Force every workflow through it.

Then they wonder why:

• Outputs feel inconsistent
• Insights contradict each other
• Workflows break under pressure
• The ROI slide looks optimistic but fragile

Here’s the uncomfortable truth for 2026:

The tool isn’t the decision.
The workflow is the decision.

🎯 AI in Digital Marketing Is a Stack, Not a Subscription

Different tools solve different problems.

Trying to use one for everything is like running paid media, SEO, CRM, and analytics from the same spreadsheet.

Let’s make this practical 👇

🧠 ChatGPT → Ideation & Structured Drafting

Best for:

• Campaign brainstorming
• GTM outlines
• Messaging variations
• Scenario modeling

Use it to expand thinking.

Don’t use it as your final source of truth.

📄 Claude → Deep Document Analysis

Best for:

• Reviewing 30-page strategy docs
• Extracting insights from research
• Long-form synthesis

Use it when depth matters.

🔎 Perplexity → Cited, Real-Time Research

Best for:

• Market validation
• Competitive scanning
• Trend sourcing with citations

Use it when accuracy matters.

🧩 Gemini → Workspace Integration

Best for:

• Google Workspace collaboration
• Slide drafting
• Document workflows

Use it when context across files matters.

📊 Grok → Trend & Sentiment Monitoring

Best for:

• Real-time cultural signals
• Social sentiment analysis
• Rapid reaction insights

Use it when speed and pulse matter.

🏗 The 2026 Leadership Shift

The teams pulling ahead aren’t asking:
“Which AI is best?”

They’re asking:
• Which tool fits this task?
• Where does human review sit?
• How is quality evaluated?
• Who owns the outcome?

That’s workflow architecture.
That’s operating model design.
That’s where advantage compounds.

🧠 The 3C AI Leadership Model™

1. Clarity → Define what each tool is responsible for.
2. Control → Govern how it’s deployed and evaluated.
3. Capability → Execute across the stack without fragility.

Without that?

You don’t have an AI strategy.
You have multiple subscriptions.

🛠 Make This Actionable This Week

Ask your team:

1️⃣ Which tool is assigned to which workflow?
2️⃣ Who owns the output quality?
3️⃣ How are we measuring performance and drift?
4️⃣ What happens when the tool fails?

If those answers are unclear, the tools aren’t the problem.

The operating model is.

🎯 In 2026, AI in Digital Marketing Is About:
❌ Not “best model debates”
❌ Not viral tool hype
❌ Not prompt tricks

It’s about:
✅ Mapping tools to decisions
✅ Designing governed workflows
✅ Protecting brand + budget
✅ Turning AI into infrastructure

Stop chasing the tool.
Design the system.

🔁 Repost if you believe systems beat subscriptions
➕ Follow Sandeep Gulati🎯for AI × digital marketing × frameworks built for what’s coming next

👉 Join Proptifi.com for more AI-powered interior design ideas

IC: Ashish Joshi

## 11. Sandeep Gulati🎯  ({"name": "Sandeep Gulati🎯", "headline": null, "profile_url": "https://www.linkedin.com/in/sangulati", "image": "https://app.tweethunter.io/emptyProfile.jpg", "followers_count": 4112})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7436335210691973120/
- metrics: {"likes": 496, "comments": 146, "shares": 0}
- published: 2026-03-08T09:01:14.656Z  language: en

Stop using one AI tool for everything.
I’ve watched marketing teams burn entire quarters doing exactly that.

They pick one model.
Standardise on it.
Force every workflow through it.

Then they wonder why:

• Outputs feel inconsistent
• Insights contradict each other
• Workflows break under pressure
• The ROI slide looks optimistic but fragile

Here’s the uncomfortable truth for 2026:
The tool isn’t the decision.
The workflow is the decision.

🎯 AI in Digital Marketing Is a Stack, Not a Subscription

Different tools solve different problems.
Trying to use one for everything is like running paid media, SEO, CRM, and analytics from the same spreadsheet.

It’s possible.
But it’s inefficient, fragile, and eventually expensive.

Let’s make this practical 👇

🧠 ChatGPT → Ideation & Structured Drafting

Best for:
• Campaign brainstorming
• GTM outlines
• Messaging variations
• Scenario modelling

Use it to expand thinking.

Not as your final source of truth.

📄 Claude → Deep Document Analysis

Best for:
• Reviewing long strategy documents
• Extracting insights from research
• Long-form synthesis

Use it when depth matters.

🔎 Perplexity → Cited, Real-Time Research

Best for:
• Market validation
• Competitive intelligence
• Trend sourcing with citations

Use it when accuracy matters.

🧩 Gemini → Workspace Integration

Best for:
• Google Workspace collaboration
• Document workflows
• Slide generation

Use it when context across files matters.

📊 Grok → Trend & Sentiment Monitoring

Best for:
• Real-time cultural signals
• Social sentiment analysis
• Rapid reaction insights

Use it when speed and pulse matter.

🏗 The 2026 Leadership Shift

The teams pulling ahead aren’t asking:

“Which AI is best?”

They’re asking:
• Which tool fits this task?
• Where does human review sit?
• How is quality evaluated?
• Who owns the outcome?

That’s workflow architecture.
That’s operating model design.

That’s where advantage compounds.

🧠 The 3C AI Leadership Model™

1️⃣ Clarity → Define what each tool is responsible for
2️⃣ Control → Govern how it’s deployed and evaluated
3️⃣ Capability → Execute across the stack without fragility

Without that?
You don’t have an AI strategy.
You have multiple subscriptions.

🛠 Make This Actionable This Week

Ask your team:

1️⃣ Which tool is assigned to which workflow?
2️⃣ Who owns the output quality?
3️⃣ What happens when the tool fails?

If those answers are unclear, the tools aren’t the problem.

The operating model is.

🎯 In 2026, AI in Digital Marketing Is About:
❌ Not “best model debates”
❌ Not viral tool hype
❌ Not prompt tricks

It’s about:
✅ Mapping tools to decisions
✅ Designing governed workflows
✅ Protecting brand + budget
✅ Turning AI into infrastructure

Stop chasing the tool.

Design the system.

🔁 Repost if you believe systems beat subscriptions
➕ Follow Sandeep Gulati🎯for AI × marketing × frameworks built for what’s coming next

👉 Join Proptifi.com for more AI-powered interior design ideas

IC: Ashish Joshi

## 12. Vineeth Sai Narajala  ({"name": "Vineeth Sai Narajala", "headline": "", "profile_url": "https://www.linkedin.com/in/vineethsai", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAABm5h9wBsv6IU3NuQsQ52c2TkIhRbEvWzaU.jpg", "followers_count": 2194})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7441951923739533312/
- metrics: {"likes": 115, "comments": 6, "shares": 13}
- published: 2026-03-23T21:00:03.400Z  language: en

🚀 Launching Cisco's AI Security Scanner IDE plugin 🚀 

I’m super excited to launch this. I originally built it for myself to fix a problem I kept running into, but quickly realized how much value something like this could have more broadly.

How many of you actually install a GitHub security tool like a Skill Scanner or MCP Scanner before adding something to your dev workflow? And how often do you realistically run it?

If we’re being honest, almost no one does this consistently. There’s too much friction. Even for those of us working in this space, it often feels like an extra step that gets skipped.

That friction is exactly what we’re trying to solve.

After releasing MCP and Skill Scanners, we’re now taking the next step by shifting security left and moving it directly into the developer’s IDE. The goal is to make security something that happens as you build, not something you have to remember to do afterward.

➡️ Install the free, enterprise grade Cisco AI Security Scanner IDE Plugin here on your IDE of choice here: https://lnkd.in/gngEnPZe ⬅️ 

The approach is simple. Protect critical configuration files like memory.md and .cursorrules in real time to prevent issues like memory poisoning or unauthorized injections. Treat MCP servers and agent skills as third-party dependencies and analyze their behavior before they introduce risk. And guide the model to generate secure code from the start instead of trying to catch vulnerabilities after the fact.
Security shouldn’t be a separate step. It should be part of the development loop itself.

Huge thanks to Idan Habler, PhD for helping me build this as well as support from Arjun Sambamoorthy, DJ Sampath, Adam Swanda, Harish Santhanalakshmi Ganesan, Benjamin Risher Ruchika P. Amy Chang for helping me bring this to the market! 

Also thankful for OWASP GenAI Security Project community for producing the base research on which this was build John Sotiropoulos, Rock Lambros, Ken Huang, Keren Katz, Chris Hughes, Apostol Vassilev, Ron F. Del Rosario, Steve Wilson, Chris H., Scott Clinton, Ads Dawson, Eva Benn, Evgeniy Kokuykin, Sandy Dunn, Venkata Sai Kishore Modalavalasa, Kayla Underkoffler, Helen Oakley, Allie Howe 

#AISecurity #DevSecOps #ShiftLeft #AppSec #DeveloperTools #GenAI #CodeSecurity #SecureCoding

## 13. Lorenzo Nuvoletta  ({"name": "Lorenzo Nuvoletta", "headline": null, "profile_url": "https://www.linkedin.com/in/lorenzonuvoletta", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAAFoC8UBg7Snbv_N2CbbL0A8jNCKD9_OWRk.jpg", "followers_count": 1288})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7471636158762860544/
- metrics: {"likes": 155, "comments": 23, "shares": 6}
- published: 2026-06-13T18:54:36.536Z  language: en

Yesterday, before they took down Fable 5, I was able to build a 3D editor tool that turns text into low poly 3D assets for games. It does work also with Opus 4.8 and GPT 5.5 but obviously Fable 5 was a bit more mindblowing.

This doesn't use technology like Meshy or Tripo. Each model is built with a STEP file format, which LLMs understand well and it also allows for super easy editing, like: "Make the countertop bigger".

The second part, was solving a fast way to texture those assets using AI image generation, combined with texture projection.

In the 5 images here there:
1) Initial concept art.
2) Concept transformed into a CAD sheet.
3) A rendered image at a specific camera angle.
4) Text-to-3D with STEP.
5) Texture projection.

The interesting unlock that game developers should fully embrace is that AI makes it much easier to create custom tools for exactly what your game needs.

In the past, a developer had to jump between many different tools, each with its own workflow, limitations, and learning curve. Now you could build a focused tool in a day, use it immediately, and keep adding features only when the project actually needs them.

Not every tool needs to be a product.
Not every pipeline needs to be universal.
Sometimes the best tool is the one built quickly for a very specific job.

## 14. Sambit Tripathy  ({"name": "Sambit Tripathy", "headline": null, "profile_url": "https://www.linkedin.com/in/sambit-tripathy-4207163", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAACjv9gBeo1ivgd3whWKIJyMhhsFxzGD8A0.jpg", "followers_count": 3597})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7435043768044675073/
- metrics: {"likes": 51, "comments": 0, "shares": 4}
- published: 2026-03-04T19:29:30.735Z  language: en

The people who learn Claude Code for Oracle ERP right now will be the star performers by next quarter. The rest will be catching up. The only question is ' where do you begin' ? 
It's called "The AI-ERP Playbook: Claude Code and Oracle." 

Download the pdf here 
https://lnkd.in/gcs3RZJP

12 chapters. 48 diagrams. Zero fluff.

Written for business users who have never touched Claude Code and want to understand what all the noise is about.

𝗧𝗵𝗲 𝗽𝗿𝗼𝗯𝗹𝗲𝗺 𝘁𝗵𝗶𝘀 𝘀𝗼𝗹𝘃𝗲𝘀
Every Oracle customer I talk to has the same questions.
→ What is Claude Code, and do I need to be technical 
→ Is my data safe 
→ How does AI actually connect to Oracle 
→ Will it make stuff up 
→ Does it work with EBS or only Fusion
This document answers all of them. In plain English. With a diagram on nearly every page.

𝗪𝗵𝗮𝘁'𝘀 𝗶𝗻𝘀𝗶𝗱𝗲
𝗣𝗮𝗿𝘁 𝟭 — Demystifying Claude Code 
→ What it is and what it isn't 
→ The 3 step flow from question to answer 
→ SKILL.md files and CLAUDE.md configuration 
→ MCP as the universal translator 
→ All through simple analogies, a non-technical person can follow

𝗣𝗮𝗿𝘁 𝟮 — Security and Accuracy 
→ Where your data lives and who can see what 
→ Why your data never leaves your cloud 
→ How SKILL.md guardrails eliminate hallucination 
→ Every answer traceable to real Oracle tables

𝗣𝗮𝗿𝘁 𝟯 — Oracle EBS and Fusion Cloud 
→ Full chapters on both platforms with equal depth 
→ Integration architecture and data flow diagrams 
→ Supply Chain Planning, Procurement, Inventory, Order Management, Financials 
→ Eight detailed use cases per platform

𝗣𝗮𝗿𝘁 𝟰 — The U2xAI Advantage 
→ Traditional customization versus the AI approach 
→ Autonomous agents and multi-agent collaboration 
→ Workflow automation with real-world scenarios 
→ Time saved metrics and a clear getting-started roadmap
𝗪𝗵𝗼 𝘁𝗵𝗶𝘀 𝗶𝘀 𝗳𝗼𝗿
→ Supply Chain leaders evaluating AI for planning and forecasting 
→ Procurement teams exploring spend analytics automation 
→ Finance controllers tired of waiting weeks for custom reports 
→ Oracle admins curious about how MCP actually works 
→ CIOs building the business case for AI in ERP 
→ Anyone who works with Oracle and keeps hearing about AI but has no clue what it looks like in practice

𝗪𝗵𝗮𝘁 𝘁𝗵𝗶𝘀 𝗶𝘀 𝗻𝗼𝘁
This is not a sales deck. Not a whitepaper with three pages of content and seven pages of logos.

It's a teaching document. Every concept starts from zero. Every diagram is built for someone seeing this for the first time. Every chapter walks through real Oracle queries and real results.

𝗧𝗵𝗲 𝗯𝗼𝘁𝘁𝗼𝗺 𝗹𝗶𝗻𝗲
If you have ever been stuck between "I know AI is coming to ERP" and "I have no idea what that means for my day-to-day" this guide closes that gap.

hashtag

#OracleERP hashtag

#ClaudeCode hashtag

#AI hashtag

#SupplyChain hashtag

#Procurement hashtag

#OracleCloud hashtag

#OracleEBS hashtag

#ERP hashtag

#U2xAI hashtag

#AIinEnterprise hashtag

#DigitalTransformation

## 15. Holly Moe  ({"name": "Holly Moe", "headline": "", "profile_url": "https://www.linkedin.com/in/hollyamoe", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAAFwucIBdyPQvlbR6P9zIIz1f58o7RDiuqQ.jpg", "followers_count": 1356})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7449818255902392320/
- metrics: {"likes": 170, "comments": 108, "shares": 0}
- published: 2026-04-14T13:58:03.137Z  language: en

The fastest path to AI productivity is not solo. Not even close.

I joined a community.
I asked questions along the way.
I made real progress because others were building alongside me.

Frankly, without that community, the productivity gains I have made with AI would not have happened nearly as fast.

Which is why I want to lift up what Ronnie Parsons is doing.

His Claude Cowork Bootcamp is a game-changer.  
And he is one of the most generous as well as brilliant systems thinkers I know.

And by generous, his Co-work boot camp is a perfect example. He gives you the scripts, skills, and tools to get set up from the start.  

I've taken it, as well as am part of his community. 
I wouldn't be where I am with AI without him.

And the great news...it's for anyone who wants to increase their productivity as well as develop some AI knowledge: 

Founders. VPs. Directors. Line workers. Someone starting a business. Anyone who just wants their current work to sing so they can focus on what matters most.

For sales professionals, this could be a genuine personal productivity partner depending on where your company is in its AI journey.

Check out Ronnie Parsons's upcoming bootcamp. 
Here are the details:

*******
Most people use Claude the same way they use Google. 

Type a question, get an answer, start over next time. That works for quick answers. But Claude can now handle real work across your business — 𝘤𝘰𝘯𝘵𝘦𝘯𝘵, 𝘳𝘦𝘴𝘦𝘢𝘳𝘤𝘩, 𝘰𝘱𝘦𝘳𝘢𝘵𝘪𝘰𝘯𝘴, 𝘤𝘭𝘪𝘦𝘯𝘵 𝘥𝘦𝘭𝘪𝘷𝘦𝘳𝘺 — 𝘄𝗶𝘁𝗵𝗼𝘂𝘁 𝘆𝗼𝘂 𝗱𝗿𝗶𝘃𝗶𝗻𝗴 𝗲𝘃𝗲𝗿𝘆 𝘀𝘁𝗲𝗽.

This bootcamp sets that up: https://lnkd.in/gtNnSsqd
 
On April 28–30, we spend 3 sessions building yours:
 
𝟭. 𝗬𝗼𝘂𝗿 𝗯𝘂𝘀𝗶𝗻𝗲𝘀𝘀 𝗼𝗿𝗴𝗮𝗻𝗶𝘇𝗲𝗱 𝗶𝗻 𝗖𝗼𝘄𝗼𝗿𝗸 Folders, context files, and a playbook that tells Claude how your business works. Live demo: a full content pipeline start to finish.
 
𝟮. 𝗖𝘂𝘀𝘁𝗼𝗺 𝘀𝗸𝗶𝗹𝗹𝘀 𝗯𝘂𝗶𝗹𝘁 𝗳𝗿𝗼𝗺 𝘆𝗼𝘂𝗿 𝗿𝗲𝗮𝗹 𝘄𝗼𝗿𝗸𝗳𝗹𝗼𝘄𝘀 You pick a workflow you actually do every week. We turn it into a skill Claude runs your way, with your standards. You watch it happen live and leave knowing how to build more.
 
𝟯. 𝗘𝘃𝗲𝗿𝘆𝘁𝗵𝗶𝗻𝗴 𝗰𝗼𝗻𝗻𝗲𝗰𝘁𝗲𝗱, 𝗿𝘂𝗻𝗻𝗶𝗻𝗴 𝗮𝘀 𝗼𝗻𝗲 𝘀𝘆𝘀𝘁𝗲𝗺 Claude wired to your actual tools — Gmail, Slack, Notion, whatever you use. Memory between sessions. A full day running your business with the system you built.
 
Every participant also gets:
 
→ 3 folder structure templates ready to use 
→ Skills blueprint and agents blueprint 
→ Playbook template and brand voice template 
→ 4 curated plugins with setup guide 
→ Full recordings of every session 
→ Between-session assignments to keep momentum
 
No code required. You build on your business while I show you exactly what to set up and why.

$99 early bird. 100 spots.

Link in comments.
*******

Follow Holly Moe for insights that future-proof sellers and win great deals.
Save this if you are ready to stop going solo with AI.

## 16. Sufyan Maan, M.Eng  ({"name": "Sufyan Maan, M.Eng", "headline": "\"Knowledge has to be improved, challenged, and increased constantly, or it vanishes.\" Peter F. Drucker\n\nI believe technology magnifies human intent, and when applied by great, empathetic people, it can transform our world for the better.\n\nMy newsletter and articles speak for themselves—all thanks to my dedication to writing, which has gained a loyal audience of 71,000+.\n\nAs a lifelong learner and a technology optimist, I aim to help companies by guiding teams with my customer knowledge to build loved products. I have worked in various industries, including telecommunications, e-commerce, education (eLearning), intelligent transportation, and tech startups.\n\nI hold a master's in engineering and a bachelor's in mathematics/CS; my diverse background as a writer, entrepreneur, researcher, engineer, and product manager has allowed me to develop strong analytical and leadership skills.\n\nI am passionate about technology and education charities because I believe that education can solve all problems.\n\nAs a global citizen and world traveler, I bring a unique breadth of perspective.\n\nIf you want to learn more, you can join my newsletter:\n\n→ GO HERE: https://www.sufyanmaan.com/newsletter\n\nTwitter: @sufyanmaan\nMedium: @sufyanmaan\nInstagram: @sufyanmaan\nYouTube: @sufyanmaan\nTikTok:@sufyanmaan_", "profile_url": "https://www.linkedin.com/in/sufyanmaan", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAAMn0IkBVwLEcTDMkKnkoyup2BwAVI2nZEg.jpg", "followers_count": 2436})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7443620411235459072/
- metrics: {"likes": 310, "comments": 111, "shares": 11}
- published: 2026-03-28T11:30:01.818Z  language: en

Most people think Google AI is just Gemini.
It’s not even close.

Google has built one of the most complete AI ecosystems and I mapped the whole thing out so you don’t have to spend hours piecing it together.

Here’s what’s actually inside it:

The Brain 
Gemini Flash, Flash Lite, Pro, and Advanced. Each one built for a different job, from fast, lightweight responses to deep, complex reasoning. You pick the right one for the right task.

Creative & Video Tools
Veo turns your text prompts into video. Flow Studio helps you build scene-based stories. Google Vids makes video creation a team sport. If you’re still making videos the old way, this changes things.

Design & UI 
Stitch AI converts your ideas into UI layouts. Whisk visualizes concepts from prompts. NanoCanvas handles image generation. Designers and developers, this one’s for you.

Coding Tools
Gemini CLI brings AI into your terminal. Antigravity IDE is an AI-powered dev environment. Jules Assistant handles async coding across projects. Your workflow will never look the same.

Knowledge Tools
Notebook AI organizes everything you know. Pomelli AI generates campaign ideas. AI Search Mode gives you advanced multimodal search. Think smarter, not harder.

Autonomous Agents
Google ADK lets you build scalable AI agents. FileSearch API powers retrieval intelligence. A2A Protocol enables agent-to-agent communication. This is where AI stops being a tool and starts taking action.

Most people are only using 10% of what Google AI can actually do.

Now you know what the other 90% looks like.

Save this post. You’ll want to come back to it.

I publish deep dives like this every week on my newsletter
→ https://lnkd.in/gYpAAyW4

Follow me Sufyan Maan, M.Eng.  for more
Repost to help others

## 17. Niharika Tanaya  ({"name": "Niharika Tanaya", "headline": null, "profile_url": "https://www.linkedin.com/in/niharika-tanaya-763241117", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAB0LlvsBtx9AFETgA1VJNQVBMZ6Un4I6bIg.jpg", "followers_count": 1865})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7436259411016437761/
- metrics: {"likes": 50, "comments": 17, "shares": 0}
- published: 2026-03-08T04:00:02.605Z  language: en

Building AI agents might sound like sci-fi, but it’s actually more like building with LEGOs. 🧱

I just finished breaking down a great guide on how to build AI Agents from scratch—even if you have zero previous knowledge. 

Here is the blueprint to go from "AI curious" to "AI architect."

🤖 What exactly is an AI Agent?
OpenAI defines an agent as a system that independently accomplishes tasks on your behalf. Think of it as software that doesn't just follow a script but can think, decide, and act without you micromanaging every single step.

The 3 Core Building Blocks:
To make an agent work, you need three things:
1. The Brain (LLM): This handles the reasoning and decision-making.
2. The Hands & Eyes (Tools/APIs): These allow the agent to interact with the world and access real-time data.
3. The Instructions (Prompt): This defines the specific behavior and personality of your agent.

🧠 Strategy: Start Smart, Then Optimize
When picking a "Brain" for your agent, follow this professional workflow:

🔹 Establish a Baseline: Build your prototype using the most powerful model (like GPT-4) to see what’s possible.
🔹 Meet Accuracy Targets: Focus on getting the job done right first with the best models.
🔹 Optimize for Cost: Once it works, swap in smaller, cheaper models for simple tasks like intent classification to save on latency and budget.

🛠️ Giving Your Agent "Hands"
Agents aren't restricted to just chatting; they can use tools to get work done:
🔹 Data Tools: Web search for up-to-date info or file search to read PDFs.
🔹 Action Tools: Sending emails, updating a CRM, or processing a refund.
🔹 Computer Use: Some agents can even operate browsers and apps exactly like a human would.

📝 The Secret Sauce: Robust Instructions
A "helpful" agent is a vague agent. To make yours robust, use a structured prompt template:
🔹 Define the Role: "You are a Technical Support Agent...".
🔹 Outline the Process: Step-by-step instructions on how to categorize and handle tasks.
🔹 Set Constraints: Explicitly tell the agent what never to do (e.g., "Never guess facts").

The future isn't just about using AI; it's about building systems that work for you while you sleep. 🚀

## 18. Mashford Mahute  ({"name": "Mashford Mahute", "headline": null, "profile_url": "https://www.linkedin.com/in/mashford-mahute-012487178", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAACoSp04Blqq4uieNUr9-V7mHt-HqVd24dCc.jpg", "followers_count": 1733})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7438162502728847360/
- metrics: {"likes": 1484, "comments": 83, "shares": 157}
- published: 2026-03-13T10:02:15.027Z  language: en

𝗛𝗼𝘄 𝗜 𝗖𝗿𝗲𝗮𝘁𝗲𝗱 𝗧𝗵𝗶𝘀 𝗟𝗮𝗻𝗱 𝗖𝗼𝘃𝗲𝗿 𝗠𝗮𝗽 𝗼𝗳 𝗕𝗲𝗻𝗶𝗻 (𝗦𝘁𝗲𝗽-𝗯𝘆-𝗦𝘁𝗲𝗽 𝗶𝗻 𝗤𝗚𝗜𝗦)

Here is the workflow I used to produce this 𝗟𝗮𝗻𝗱 𝗖𝗼𝘃𝗲𝗿 𝗠𝗮𝗽 𝗼𝗳 𝗕𝗲𝗻𝗶𝗻 using 𝗘𝗦𝗥𝗜 𝗦𝗲𝗻𝘁𝗶𝗻𝗲𝗹‐𝟮 𝟭𝟬𝗺 𝗟𝗮𝗻𝗱 𝗖𝗼𝘃𝗲𝗿 and elevation data from 𝗨𝗦𝗚𝗦.

𝟭. 𝗗𝗼𝘄𝗻𝗹𝗼𝗮𝗱 𝘁𝗵𝗲 𝗗𝗮𝘁𝗮

𝗟𝗮𝗻𝗱 𝗖𝗼𝘃𝗲𝗿 𝗗𝗮𝘁𝗮

Download the 𝟮𝟬𝟮𝟰 𝗘𝗦𝗥𝗜 𝗦𝗲𝗻𝘁𝗶𝗻𝗲𝗹-𝟮 𝟭𝟬𝗺 𝗟𝗮𝗻𝗱 𝗖𝗼𝘃𝗲𝗿 𝗱𝗮𝘁𝗮𝘀𝗲𝘁 from:

ArcGIS Living Atlas: https://lnkd.in/d7vZ2u_K

𝗘𝗹𝗲𝘃𝗮𝘁𝗶𝗼𝗻 𝗗𝗮𝘁𝗮

Download 𝗦𝗥𝗧𝗠 𝗗𝗘𝗠 𝘁𝗶𝗹𝗲𝘀 from:

USGS Earth Explorer: https://lnkd.in/dhfrySmj

𝟮. 𝗠𝗼𝘀𝗮𝗶𝗰 𝘁𝗵𝗲 𝗟𝗮𝗻𝗱 𝗖𝗼𝘃𝗲𝗿 𝗧𝗶𝗹𝗲𝘀

In 𝗤𝗚𝗜𝗦:

𝗥𝗮𝘀𝘁𝗲𝗿 → 𝗠𝗶𝘀𝗰𝗲𝗹𝗹𝗮𝗻𝗲𝗼𝘂𝘀 → 𝗕𝘂𝗶𝗹𝗱 𝗩𝗶𝗿𝘁𝘂𝗮𝗹 𝗥𝗮𝘀𝘁𝗲𝗿

Settings:

• Input layers → Select the Sentinel-2 land cover tiles
• Keep “𝗣𝗹𝗮𝗰𝗲 𝗲𝗮𝗰𝗵 𝗶𝗻𝗽𝘂𝘁 𝗳𝗶𝗹𝗲 𝗶𝗻𝘁𝗼 𝗮 𝘀𝗲𝗽𝗮𝗿𝗮𝘁𝗲 𝗯𝗮𝗻𝗱” unchecked
• Enable 𝗔𝗹𝗹𝗼𝘄 𝗽𝗿𝗼𝗷𝗲𝗰𝘁𝗶𝗼𝗻 𝘁𝗿𝗮𝗻𝘀𝗳𝗼𝗿𝗺𝗮𝘁𝗶𝗼𝗻 if required
• Save output as 𝗕𝗲𝗻𝗶𝗻_𝗟𝗖.𝘃𝗿𝘁

This creates a seamless 𝗹𝗮𝗻𝗱 𝗰𝗼𝘃𝗲𝗿 𝗺𝗼𝘀𝗮𝗶𝗰.

𝟯. 𝗖𝗹𝗶𝗽 𝘁𝗵𝗲 𝗥𝗮𝘀𝘁𝗲𝗿 𝘁𝗼 𝘁𝗵𝗲 𝗕𝗲𝗻𝗶𝗻 𝗕𝗼𝘂𝗻𝗱𝗮𝗿𝘆

Download a 𝗕𝗲𝗻𝗶𝗻 𝗮𝗱𝗺𝗶𝗻𝗶𝘀𝘁𝗿𝗮𝘁𝗶𝘃𝗲 𝗯𝗼𝘂𝗻𝗱𝗮𝗿𝘆 (e.g., Natural Earth or GADM).

Then run:

𝗥𝗮𝘀𝘁𝗲𝗿 → 𝗘𝘅𝘁𝗿𝗮𝗰𝘁𝗶𝗼𝗻 → 𝗖𝗹𝗶𝗽 𝗥𝗮𝘀𝘁𝗲𝗿 𝗯𝘆 𝗠𝗮𝘀𝗸 𝗟𝗮𝘆𝗲𝗿

Settings:

• Input raster → Land cover VRT
• Mask layer → Benin boundary
• Output → 𝗕𝗲𝗻𝗶𝗻_𝗟𝗖_𝗖𝗹𝗶𝗽𝗽𝗲𝗱.𝘁𝗶𝗳

𝟰. 𝗥𝗲𝗽𝗿𝗼𝗷𝗲𝗰𝘁 𝘁𝗵𝗲 𝗥𝗮𝘀𝘁𝗲𝗿 𝗳𝗼𝗿 𝗔𝗰𝗰𝘂𝗿𝗮𝘁𝗲 𝗔𝗿𝗲𝗮 𝗖𝗮𝗹𝗰𝘂𝗹𝗮𝘁𝗶𝗼𝗻𝘀

Area calculations must be performed in **projected coordinates**.

In QGIS:

𝗥𝗮𝘀𝘁𝗲𝗿 → 𝗣𝗿𝗼𝗷𝗲𝗰𝘁𝗶𝗼𝗻𝘀 → 𝗪𝗮𝗿𝗽 (𝗥𝗲𝗽𝗿𝗼𝗷𝗲𝗰𝘁)

Parameters:

• Target CRS → 𝗪𝗚𝗦𝟴𝟰 / 𝗨𝗧𝗠 𝗭𝗼𝗻𝗲 𝟯𝟭𝗡
• Resampling method → 𝗡𝗲𝗮𝗿𝗲𝘀𝘁 𝗡𝗲𝗶𝗴𝗵𝗯𝗼𝘂𝗿 (critical for categorical land cover data)
• Output → 𝗕𝗲𝗻𝗶𝗻_𝗟𝗖_𝗨𝗧𝗠.𝘁𝗶𝗳

𝟱. 𝗖𝗮𝗹𝗰𝘂𝗹𝗮𝘁𝗲 𝗔𝗿𝗲𝗮 𝗽𝗲𝗿 𝗟𝗮𝗻𝗱 𝗖𝗼𝘃𝗲𝗿 𝗖𝗹𝗮𝘀𝘀

Open the 𝗣𝗿𝗼𝗰𝗲𝘀𝘀𝗶𝗻𝗴 𝗧𝗼𝗼𝗹𝗯𝗼𝘅 and run:

𝗥𝗮𝘀𝘁𝗲𝗿 𝗟𝗮𝘆𝗲𝗿 𝗨𝗻𝗶𝗾𝘂𝗲 𝗩𝗮𝗹𝘂𝗲𝘀 𝗥𝗲𝗽𝗼𝗿𝘁

Input:

• `Benin_LC_UTM.tif`

The output table provides:

• Pixel value (class)
• Pixel count

𝟲. 𝗖𝗼𝗻𝘃𝗲𝗿𝘁 𝗣𝗶𝘅𝗲𝗹 𝗖𝗼𝘂𝗻𝘁𝘀 𝘁𝗼 𝗔𝗿𝗲𝗮

For 𝗦𝗲𝗻𝘁𝗶𝗻𝗲𝗹-𝟮 𝟭𝟬 𝗺 𝗿𝗲𝘀𝗼𝗹𝘂𝘁𝗶𝗼𝗻:

10 m × 10 m = 𝟭𝟬𝟬 𝗺𝟮 𝗽𝗲𝗿 𝗽𝗶𝘅𝗲𝗹

Convert to square kilometres:

100 m² = 𝟬.𝟬𝟬𝟬𝟭 𝗸𝗺𝟮

Using the 𝗙𝗶𝗲𝗹𝗱 𝗖𝗮𝗹𝗰𝘂𝗹𝗮𝘁𝗼𝗿:

𝗔𝗿𝗲𝗮 (𝗸𝗺𝟮)

"𝘤𝘰𝘶𝘯𝘵" * 0.0001

𝗔𝗿𝗲𝗮 (%)

"𝘈𝘳𝘦𝘢_𝘬𝘮2" / 𝘢𝘨𝘨𝘳𝘦𝘨𝘢𝘵𝘦(@𝘭𝘢𝘺𝘦𝘳,'𝘴𝘶𝘮',"𝘈𝘳𝘦𝘢_𝘬𝘮2") * 100

Last steps in the comments. ⬇️ 

If you find this post valuable, kindly consider reposting.

#GIS #Geospatial #RemoteSensing #QGIS #Sentinel #ArcGIS #Mapping #Cartography #DataViz #DataAnalytics #Landsat #ESRI #USGS

## 19. Sufyan Maan, M.Eng  ({"name": "Sufyan Maan, M.Eng", "headline": "\"Knowledge has to be improved, challenged, and increased constantly, or it vanishes.\" Peter F. Drucker\n\nI believe technology magnifies human intent, and when applied by great, empathetic people, it can transform our world for the better.\n\nMy newsletter and articles speak for themselves—all thanks to my dedication to writing, which has gained a loyal audience of 71,000+.\n\nAs a lifelong learner and a technology optimist, I aim to help companies by guiding teams with my customer knowledge to build loved products. I have worked in various industries, including telecommunications, e-commerce, education (eLearning), intelligent transportation, and tech startups.\n\nI hold a master's in engineering and a bachelor's in mathematics/CS; my diverse background as a writer, entrepreneur, researcher, engineer, and product manager has allowed me to develop strong analytical and leadership skills.\n\nI am passionate about technology and education charities because I believe that education can solve all problems.\n\nAs a global citizen and world traveler, I bring a unique breadth of perspective.\n\nIf you want to learn more, you can join my newsletter:\n\n→ GO HERE: https://www.sufyanmaan.com/newsletter\n\nTwitter: @sufyanmaan\nMedium: @sufyanmaan\nInstagram: @sufyanmaan\nYouTube: @sufyanmaan\nTikTok:@sufyanmaan_", "profile_url": "https://www.linkedin.com/in/sufyanmaan", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAAMn0IkBVwLEcTDMkKnkoyup2BwAVI2nZEg.jpg", "followers_count": 2436})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7452680138779181056/
- metrics: {"likes": 129, "comments": 80, "shares": 0}
- published: 2026-04-22T11:30:09.186Z  language: en

Here is the playbook I wish I had on day one.

How to spend your first 60 minutes.

🔹 Start a real task (5 min)
Write a clear prompt with context and a goal.

Ask Claude to ask you questions before it answers.
Use Opus 4.7 for anything that needs real reasoning.

🔹 Build your core .md files (15 min)
Create about-me.md and a personal style guide.

Add your tone, preferences, format, and workflow.

Context is what turns generic output into your output.

🔹 Create a dedicated Project (10 min)
One project per active stream of work.

Upload reference files. Connect the relevant folders.

Keep the surrounding noise out.

🔹 Build your folder system (15 min)
Create one parent folder: CLAUDE COWORK.

Inside it: ABOUT, TEMPLATES, PROJECTS, OUTPUTS

Structure compounds. Mess taxes every prompt you write.

🔹 Set global instructions (10 min)
Define the rules Claude must follow in every chat.
Lock in tone, length, format, and your hard “do nots.”

Write it once
Apply it everywhere

🔹 Add tools and automations (5 min)
Install the official plugins (11+ available).

Connect Slack, Drive, Gmail, and Calendar.

Schedule the repetitive work you keep redoing.

The people getting 10x leverage are not smarter.

They just spent 60 minutes others refused to.

📩 More like this → sufyanmaan.substack.com

## 20. William Gilmurray  ({"name": "William Gilmurray", "headline": "", "profile_url": "https://www.linkedin.com/in/williamgilmurray", "image": "https://ez4cast.s3.eu-west-1.amazonaws.com/linkedinProfilePictures/ACoAAD7mLJ4Bat0XF5N68otNlVLMwtL015Z8WEM.jpg", "followers_count": 3184})
- url: https://www.linkedin.com/feed/update/urn:li:activity:7407004154159591424/
- metrics: {"likes": 52, "comments": 4, "shares": 0}
- published: 2025-12-17T10:30:05.834Z  language: en

Most people don’t realise this 👇

You do not need better prompts.
You need a better setup.

If you use ChatGPT for the same task again and again, you should not be starting from a blank chat every time.

You can create your own custom GPT in minutes.
No coding.
No technical setup.
No engineering background.

Here is how it actually works.

1. Go to GPTs → Create
Open ChatGPT on the web, click GPTs, then hit Create.

2. Define the job
Give it a name.
Write a short description.
Tell it exactly what it is responsible for and what it is not.

3. Set behaviour, not prompts
This is where most people go wrong.
You define tone, structure, constraints, and decision rules.
This is what makes the output consistent.

4. Train it lightly
Upload reference files if needed.
Test it with real examples.
Adjust what it does when it gets things wrong.

5. Refine over time
Click Edit GPT and tighten the instructions as you use it.
Good GPTs are built once and improved, not rewritten daily.

That is it.
You now have an assistant that behaves the same way every time.

A well-built GPT does not feel clever; it feels boring and reliable. That is the point.

If you want a custom GPT built around your role, your workflows, or your business context, message me.

I build these to be used, not demoed.
