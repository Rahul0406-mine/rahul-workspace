# Headless context layer for go-to-market with Octave and MCP (condensed)

Source: Sam Gong, WorkSpan, on The Signal (Brendan Short), YouTube, 2026-04-15, 08:16. https://www.youtube.com/watch?v=oLlOx0lanhk
What it is: a short live demo of one shared go-to-market context store (Octave) that Claude and other AI tools read over MCP.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Gong: is SVP of Marketing at WorkSpan. [00:00]
- Gong: the aim has been to speed up AI use across the whole team. [00:00]
- Gong: the unlock sought was one that moves the whole go-to-market org together, beyond prospecting or any single use case. [00:28, 00:43]
- Gong: the current answer is a shared context layer in Octave. [00:00, 00:43]
- Gong: the work is still in progress, about half built and half deployed. [00:43]
- Gong: calls it a complete game changer and a point of acceleration for the team. [03:41, 06:43]

## The problem
- Gong: WorkSpan has a complex buyer. [00:43]
- Gong: WorkSpan has a complex product. [00:43]
- Gong: every AI deployment needed a lot of context loaded into it. [00:43]
- Gong: that context went stale quickly. [00:43]
- Gong: a new feature release meant finding and updating prompts across about 15 n8n flows. [04:04]
- Gong: the prompts in the team's Lovable app then needed updating too. [04:04]

## What was tried first
- Gong: spent two years experimenting with many tools. [00:00, 00:28]
- Gong: built flows in n8n. [00:28]
- Gong: built tools in Clay. [00:28]
- Gong: did a lot with Claude projects. [00:28]
- Gong: also went down the route of OpenAI agents. [00:28]

## What the context layer is
- Gong: points to the Karpathy wiki approach to managing context, which he says takes about five minutes to set up. [01:13]
- Gong: people are building weighted concept graphs of what their company cares about. [01:13]
- Gong: Octave is a much cleaner, shared version of that idea, connected through MCP. [01:26]
- Gong: Octave works as a dictionary of products, segments, buyers and use cases. [01:26]
- Gong: it also holds go-to-market strategy and the sales plays run into each buyer. [03:17]

## Setup
- Gong: rejected Octave about a year ago despite a good pitch. [01:26]
- Gong: the reason was that nobody on his team could fill in some 50 objects with pages of text. [01:26, 01:56]
- Gong: an MCP that writes into Octave was the prerequisite that made it usable. [01:56, 02:23]
- Gong: the MCP lets the AI learn Octave's building blocks and load the company context into them. [01:56]
- Gong: the Octave team spent an hour on a call setting it up with him in Claude Code. [01:56]
- Gong: their advice was to upload transcripts of sales kickoff (SKO) workshops, positioning and training. [01:56, 02:23]
- Gong: one hour and three days of SKO content got it about 60% built. [02:23]

## Keeping it current
1. Gong: take new transcripts and slide decks, such as from a product team meeting about a new integration. [02:23, 02:51]
2. Gong: ask Claude whether Octave needs updating. [02:51]
3. Gong: ask how the news changes positioning and what goes out to the market. [02:51]
4. Gong: Claude updates the product positioning in Octave straight from the transcripts. [02:51]

- Gong: the Octave plugin for Claude saves tokens. [02:51]
- Gong: the plugin also helps Claude pick the right lookups. [02:51]
- Gong: wider use gives more reason to keep it updated, because each addition compounds. [03:17]
- Gong: context is now updated in one place instead of in each tool. [04:04, 06:43]
- Gong: once the context layer is built and working, it can be deployed everywhere and each connected tool works right away. [03:41]

## Where it is plugged in
Gong: every tool in use that can take an MCP now reads go-to-market context from Octave. [04:04]

| Place (named by Gong) | Time |
|---|---|
| Email | [03:41] |
| Slack | [03:41] |
| Claude sessions | [03:41] |
| n8n | [03:41, 06:43] |
| Lovable apps | [03:41] |
| Canva | [03:41, 06:14] |
| Websites | [06:14] |
| ABM templates | [06:14] |

## Use case: selling to an account (Snowflake example)
- Gong: a seller can simply ask Claude how to sell to Snowflake. [04:30]
- Gong: for comparison, Claude told not to use Octave relies on web research and what else it can assemble. [04:30]
- Gong: a Claude project loaded with documents does not come close to Claude connected to the concept graph. [04:30]
- Gong: the connected prompt pulls in relevant customer reference points. [04:58]
- Gong: it pulls in the product use cases and features that fit what is known about the account. [04:58]
- Gong: it can build an account plan, shown in a short version. [04:58]
- Gong: the plan showed four potential plays, drawn from those prioritised this quarter. [05:18]

## Use case: rolling out a new sales play
- Gong: the live example is an AWS migration mandate that AWS partners must meet by June. [05:18]
- Gong: it applies to Snowflake because AWS is a big Snowflake partner. [05:18]
- Gong: the play went live without a Monday slide session to train sales. [05:18, 05:39]
- Gong: he added it to Octave and announced it on Slack. [05:39]
- Gong: the announcement told sellers to watch for the AWS play on relevant accounts. [05:39]
- Gong: claims every seller prefers learning by doing, then asking on Slack or at office hours, to an hour of enablement. [05:39]

## Use case: onboarding new sellers and BDRs
- Gong: the team began rebuilding onboarding as a Lovable app covering core concepts. [05:55]
- Gong: it targets people new to partnership selling, with its many terms and acronyms. [05:55, 06:14]
- Gong: Claude Code acted as instructional designer and turned niche partner knowledge into a training module. [06:14]
- Gong: the app has an admin mode and a trainee mode. [06:14]
- Gong: Claude Code built it in essentially one attempt. [06:14]
- Gong: it compares the concepts with what a newcomer is unlikely to know. [06:14]
- Gong: it then writes metaphors to teach them. [06:14]

## Host's view
- Short: keeping context up to date in this layer is one of the big unlocks. [07:12]
- Short: felt this pain firsthand in enablement and in building AI systems and automations. [07:12]
- Short: even about five years ago, a new sequence or competitor could mean enabling 100 reps on new positioning, which gets more painful with scale. [07:12]
- Short: a living context layer that can update itself is a striking change. [07:40]
- A speaker: with this much AI help, rolling out new things becomes fun and less of a chore. [07:40]

## Side topics
- Gong: works at WorkSpan and says on air he would love to sell to Snowflake. [00:00, 04:30]
- Short: invites viewers to contact Gong on LinkedIn, and Gong agrees and offers to post it in the chat. [07:40]
- Gong: says he will return to answer the questions in the chat. [08:07]

## Left out
- Greetings, thanks, time check and sign-off: no information.
- Gong's note that the talk is a broad demo of several applications: the applications are listed above.
- Asides about the screen tour and the webinar being about MCPs: no information.
- Description promo (follow Sam on LinkedIn, subscribe to The Signal): not part of the talk.
- Repeated praise of the Octave team and plugin: merged into the plugin lines.
- Captions say "at end", "nnn" and "N8 inflows", written n8n.
- Captions say "cloud" and "cloud cloud code", written Claude and Claude Code.
- Captions say "SKL", written SKO.
- Captions say "clay", "octave" and "lovable", written Clay, Octave and Lovable.
