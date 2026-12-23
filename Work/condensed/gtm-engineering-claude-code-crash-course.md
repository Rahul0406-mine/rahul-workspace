# GTM engineering with Claude Code crash course (condensed)

Source: Cody Schneider, YouTube, 2026-03-06, 13:20. https://www.youtube.com/watch?v=paF4J941uqg (number not checked)
What it is: a beginner walkthrough for setting up Claude Code for go-to-market work, with a live example that researches "versus" keywords, writes and publishes a blog post, then tracks and improves it.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Main claim: Claude Code can run marketing, sales, customer experience and product work tied to growth. [00:00, 00:07]
- Name for this: GTM engineering, short for go-to-market engineering. [00:12, 00:14]
- Claim: setup takes about 10 minutes. [00:17]
- Example of the work: Claude Code finds keywords, writes the blog post and publishes it. [00:24, 00:26, 00:28, 00:30]
- Example of the work: Claude Code researches Facebook ad topics, makes the ads, publishes them to Facebook and sorts weak from strong performers. [00:31, 00:33, 00:36, 00:38, 00:40]
- Claim: this is real work getting done, not a skill. [00:42]
- He says to start directly in Claude Code rather than Claude Cowork or n8n; he does not give the reason in the video. [01:01, 01:03]
- He says the setup can extend to building personal software and personal agents. [01:06, 01:07]
- Credential: co-founder of Graphed, over 15 years in marketing. [00:48, 00:51]
- Definition history: the term first meant cold email and outreach work. [01:39, 01:44]
- Clay (clay.com) first claimed the GTM engineer label. [01:48, 01:50]
- The term now covers customer experience, product, paid ads, SEO and any go-to-market work built with AI. [01:55, 02:01, 02:06]
- Role shift: you supply ideas, Claude Code does the middle work, and you polish the result at the end. [02:25, 02:32, 02:36]
- Middle work means the keyboard and mouse tasks you used to do by hand. [02:28]
- Mindset he asks for: the aim is always to get Claude Code doing the work for you. [02:44, 02:45, 02:47]
- Other agents could do this too; Claude Code is the one he uses here. [02:51]
- Your role becomes conductor and curator of the agents' actions. [06:50, 06:52]
- On "AI slop": he calls weak output a skill issue caused by giving no guardrails for good content. [09:28, 09:34, 09:41]
- Claim: anyone in a growth role who thinks AI will not change their job is fooling themselves. [09:46, 09:52]
- Claim: people who say AI SEO content fails do not refresh or improve it afterwards. [10:03, 10:07]

## Setup
1. Create a folder to work from; he uses one he calls Graphed Growth Agents (name not checked) and makes a new one called demo for the video. [03:01, 03:06, 03:11]
2. Open that folder in the Claude desktop app or the terminal. [03:15, 03:19]
3. Create an environment file that stores the API keys for your whole stack. [03:27, 03:29]
4. Create a Claude.md file telling Claude to add every new API key to the environment file, so keys build up and can be reused. [03:33, 03:38, 03:42]

- He works in the terminal rather than the desktop app, so he can keep several windows open and switch between them. [03:45, 03:47, 03:49]
- Terminal steps: open a terminal, move into the folder with cd documents/demo, type claude. [03:56, 04:02, 04:12]
- cd is a bash command for moving into a folder. [04:07]
- He asks Claude itself to create both files, with the instruction to log every new API key. [04:17, 04:20, 04:25]
- He dictates prompts with Superwhisper, started with Option plus Space. [04:36, 04:39, 04:41]
- Spoken prompt: make an environment file in this directory, add a Claude.md file, and instruct that any API key received goes into the environment file for later use. [04:44, 04:53, 05:00]
- "Directory" means folder. [04:49]
- That is all the setup needed. [05:11, 05:14]
- He then runs about five terminals at once and switches between agents. [05:18, 05:21, 05:25]

## Example: versus keyword campaign
1. Start a new chat in his main folder, the one holding all his API keys, and launch Claude. [05:39, 05:43, 05:48]
2. Prompt: use the Keywords Everywhere API to find every "Looker Studio versus" and "X versus Y" keyword. [05:50, 05:53, 05:58]
3. Claude knows the Keywords Everywhere API is available and researches how to find them. [06:06, 06:09]
4. While it runs, work in another window; he was editing this video's intro script. [06:27, 06:31, 06:34]
5. Pick a keyword from the results: Looker Studio versus Metabase. [07:13, 07:19]
6. Prompt: write a 1,500-word blog post on the target keyword, based on source material he will provide. [07:27, 07:29, 07:36]
7. Source material: the pages ranking on Google page one for that keyword. [07:39, 07:43]
8. Put the scraped source material in context and have it write the 1,500-word article. [08:45, 08:48, 08:52]
9. Prompt: publish the article to the blog through the Strapi API. [09:55, 09:58]
10. Check the post is live on the site. [10:18, 10:21]

- Reason for page-one sources: Google signals with current rankings what it sees as a good result. [07:47, 07:52, 08:00]
- He finds it funny that Metabase has both variations; what they are is shown on screen. [07:55]
- Total time claimed for keyword research, writing and publishing: about 5 minutes. [05:30, 05:37]
- He uses Strapi as his CMS; the same process works with Webflow, WordPress or any publishing platform. [08:56, 09:00, 09:02]
- Scale: tell Claude to repeat the process and publish for every keyword found. [09:10, 09:14, 09:16]
- He says this basic version is pretty good and will rank. [08:35, 08:38]

## Better content (described, not shown)
1. Have an AI interview you for about 30 minutes on the topic. [08:11, 08:13, 08:15]
2. Use the transcript for your perspective, opinions and point of view. [08:16, 08:18]
3. Combine it with the scraped pages, your tone of voice and a style guide as source material. [08:24, 08:26, 08:29, 08:31]
4. Write from all of it; he says this gives the best output. [08:33, 08:34]

## Tracking and improving
- Next step after publishing: track the versus campaign. [10:23, 10:25]
- In Graphed, he picks the Google Search Console data source and asks for a dashboard. [10:27, 10:29, 10:33]
- It builds a line chart. [10:34]
- The dashboard filters by day, week or month. [11:08, 11:10]
- The dashboard can be shared with the team by link. [11:10, 11:11]
- Prompt: add a scorecard of impressions for blog URLs containing "versus". [11:13, 11:16, 11:18]
- Prompt: add clicks to the chart. [11:31, 11:34]
- Prompt: move clicks to the right Y axis, since clicks are much lower; impressions stay on the left. [11:57, 12:00, 12:04]
- In the same Claude Code chat, prompt: through the Graphed MCP, find the other versus articles, pull the top five versus pages from Google Search Console, find their related keywords and suggest optimisations from content and data. [10:43, 10:45, 10:50, 10:55, 11:01]
- Shorter version he sends: top five versus articles, the Search Console keywords for each URL via the Graphed MCP, and optimisation insights from that keyword data. [11:35, 11:38, 11:43, 11:49, 11:51]
- Claude Code returns improvement advice from his live data. [13:03, 13:05, 13:08, 13:12]
- Claim: this loop allows continuous improvement and reporting on go-to-market work. [12:15, 12:16, 12:21]

## Side topics
- The video is sponsored by Graphed, his own company. [01:12, 01:13]
- Graphed pitch: AI data analyst for go-to-market teams that unifies data, analyses it and builds reports and live dashboards. [01:14, 01:17, 01:19, 01:22]
- Graphed connects to Claude Code by MCP. [01:26]
- Graphed offer: 14-day free trial with 10 seats, at graphed.com. [12:30, 12:32, 12:34]
- He says everything he showed can be done in Graphed. [12:34, 12:36]
- His free course at gtmengineeringcourse.com, run by him and Graphed, is tutorials like this one. [06:54, 06:57, 07:01, 07:04]
- The same site has a free newsletter that sends videos like this. [12:40, 12:44, 12:46]
- The description links a Graphed marketing skills repository on GitHub. [description]
- He asks viewers to subscribe to his YouTube channel. [07:09, 12:48]
- He asks viewers to post questions as comments. [12:54, 12:56]
- He asks viewers to follow him on Twitter and LinkedIn. [12:59, 13:01]

## Left out
- Self-corrections, repeated prompt wording, laughter, his amazed reaction to the result and the sign-off: no information.
- Screen actions such as dragging windows and clicking into charts: shown on screen.
- Shout-out to "Neil" when naming Superwhisper: no information.
- Captions say "graph.com" and "Graph", written Graphed (graphed.com, per description).
- Captions say "Graph MCP", written Graphed MCP.
- Captions say "Graft Growth Agents", written Graphed Growth Agents (name not checked).
- Captions say "in 8 n", written n8n.
- Captions say "Claude Co-work", written Claude Cowork.
- Captions say "Super Whisper", written Superwhisper.
- Captions say "Cloud Code", written Claude Code.
- Captions say "Meta Base", written Metabase.
- Captions say "verse", written versus.
