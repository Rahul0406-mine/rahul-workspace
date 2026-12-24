# A go-to-market operating system built in Claude Code (condensed)

Source: Hlib Storchak, YouTube, 2026-03-26, 12:44. https://www.youtube.com/watch?v=i_c2163FBtU
What it is: a walkthrough of the Claude Code folder setup that a go-to-market agency uses for client work, shown mostly on a demo folder.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- His agency, Strongest Group, serves 14 clients with a team of three people. [00:00]
- He counts Claude Code as one more employee, used to run the agency's go-to-market operations. [00:00]
- He says the approach can be copied by and is useful for any company or startup founder, not only go-to-market agencies. [01:22, 01:48]
- He says he is not a coder, and builds systems as a go-to-market engineer without writing code himself. [01:48]
- He expects experienced coders to find mistakes and flaws in his setup. [02:12]
- He says the setup has worked really well for his team and adds leverage to operations. [02:12]
- He says the system is not perfect and much still needs improving. [10:42]
- He says others on LinkedIn and X are building things well beyond his level. [10:42, 11:12]
- He says a couple of clicks now ships many updates and automates tasks such as client onboarding. [11:12]
- He calls ignoring Claude Code in 2026 ridiculous. [11:12, 11:37]

## What Claude Code is
- It is an AI agent that writes code. [00:26]
- It installs with a single line and connects to your Claude account. [00:53]
- It can build a codebase from scratch. [00:53]
- It can find and fix mistakes in existing code. [00:53]
- It runs on desktop, in a terminal or on a phone. [01:22]
- Given access to your computer, it creates the folders that hold the code, materials and builds. [02:42, 03:00]

## Folder structure

### Client folders
- A clients folder holds a separate folder for each of the roughly 14 clients, which makes navigation easy. [03:00, 03:29]
- The onboarding form, called the GTM intelligence form, sits as an MD file in the client's folder. [04:26]

### Deep research agent
- When a new client signs, the agent researches their industry, competitors and more. [03:29]
- It also creates and sends onboarding forms. [03:29]
- He estimates this happens within 15 minutes of the company signing up to Slack. [03:29, 03:56]

### Campaign creation agent
He has a bot that creates campaigns from zero, and says it works pretty well. [03:56, 04:26]

1. Take the deep research and the onboarding form the client filled in. [03:56]
2. Combine the two. [03:56]
3. Apply his own frameworks, based on the agency's best-performing strategies, copy and offers. [03:56]
4. Ask Claude Code for a new approach and new campaigns for that client. [03:56, 04:26]

### Skills and knowledge base
- A copy and offer creation skill drafts both from the onboarding materials. [04:26]
- The skill aims for the offers the AI judges most promising and quickest to get results. [04:54]
- The knowledge base normally holds PDFs on how the agency writes copy and does its work. [04:54]

### Client reporting dashboard
- Claude Code reads API documentation in seconds. [04:54, 05:21]
- Integrations are built by connecting API keys. [05:21]
- Each client has a dashboard that pulls all campaigns and results from Salesforge, the sending tool. [05:21, 05:46]
- Clients get a detailed report each Friday, for example at 2 pm CT. [05:46]
- The report covers the past week's launched campaigns and results. [05:46]
- He values the reporting layer because clients can easily see what is happening. [05:46, 06:12]
- Setup: give Claude Code the API key, let it work out the rest, then pick a dashboard format. [06:12]

### Integrations folder
It holds Python scripts and data for the integrations and tools used daily. [06:12, 06:39, 07:06]

| Tool | Use | Time |
|---|---|---|
| Clay | | [06:39] |
| Firecrawl | Scraping | [06:39] |
| Serper | | [06:39] |
| Prospeo | Database | [06:39] |
| Instantly | Sending | [06:39] |
| Salesforge | Sending | [06:39] |
| Typeform | Creating onboarding forms | [06:39] |
| HubSpot | CRM integration | [06:39] |
| OpenAI client | Deep research through the API account | [06:39, 07:06] |
| Anthropic client | Deep research through the API account | [06:39, 07:06] |

### Workflows
- Workflows are created with Python scripts. [07:06]
- Example workflow: client onboarding. [07:34]
- Example workflow: GTM strategy builder. [07:34]
- Example workflow: ICP list builder. [07:34]
- Fed with each tool's capabilities, the AI picks the most suitable tool for a given client. [07:34]

## Scraping a gated attendee list
- Firecrawl is a custom scraping tool that saves working out how to scrape a site yourself. [08:02]
- Setup: copy the API key from the Firecrawl dashboard and give the website to scrape. [08:02, 08:31]
- Recent use case: the gated attendee list of the Shoptalk conference. [08:31]
- Claude Code suggested "cookie cutter" (name not checked) to capture cookies and read the applied filters from the cookie script. [08:31, 08:57]
- Firecrawl then found and scraped the people. [08:57]
- They were then contacted using their email addresses. [08:57]
- Outreach angle: say you saw they are going to Shoptalk, you are going too, state what you do and ask to meet. [08:57]

## Working from the terminal
- The terminal view he shows is closer to his real working setup than a demo. [09:25]
- He works in the terminal and prefers it. [09:25, 10:42]
- VS Code is an alternative. [09:25, 10:42]
- Code hosted on GitHub can be synced so the repository updates automatically. [09:52]
- Example request: find the script and materials in the YouTube folder for a planned video on Claude Code in GTM. [09:52, 10:18]
- Claude Code created a folder structure and described the folders. [10:18]
- He says he probably does not follow that structure and that this does not matter. [10:18]

## Side topics
- Personal brand use: he says Claude Code is pretty good at writing LinkedIn posts. [12:05]
- Personal brand use: he says it also creates YouTube video strategy. [12:05]
- Possible future videos on his personal brand use, if viewers ask in the comments. [12:05]
- He sells what is shown: the description offers a paid build and run of outbound systems by his agency, starting with a discovery call. [00:00]
- Salesforge is named in the video and carries his affiliate link in the description. [05:46, 06:39]
- Clay is named in the video and carries his affiliate link in the description. [06:39]
- Prospeo is named in the video and carries his affiliate link in the description. [06:39]

## Left out
- Greetings, the sign-off and requests for comments and use cases: no information.
- Repeated praise such as "pretty cool" and repeated wrap-up lines: no information.
- Remarks that names and API keys are hidden in the demo: they only concern the recording.
- Description only, not said in the video: a 12-section research report from 3 parallel agents, 22 copy rules and campaign health checks.
- Description only: research time of 20 minutes, while the video says about 15 minutes.
- Description only: 1,500+ sales calls booked a month, and affiliate links for other tools not named in the video.
- Captions say "Cloud Code", "cloud called", "cold code" and "load code", written Claude Code.
- Captions say "cloud account", written Claude account.
- Captions say "Farcrow", "Farcroll" and "farcrawl", written Firecrawl.
- Captions say "Prospio", written Prospeo.
- Captions say "Tropic client", written Anthropic client.
- Captions say "SalesForge", written Salesforge.
- Captions say "shop talk", written Shoptalk.
- Captions say "cookie cutter", kept as heard (name not checked).
