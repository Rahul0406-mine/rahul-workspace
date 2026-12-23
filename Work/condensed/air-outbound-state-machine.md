# How Air.inc runs outbound as a state machine (condensed)

Source: Tom Bonagura, Deepline, YouTube, 2026-09-24, 09:38. https://www.youtube.com/watch?v=xcmKswWJSY0 (number not checked)
What it is: a talk by a GTM engineer on rebuilding outbound as modular code where every account sits in one named state, recorded at GTM as Code, New York City, 2026-09-22, with audience questions.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Bonagura: he is a GTM engineer; he works at Air.inc (the captions' "Carrot Fertility" is a mis-transcription). [00:00, 00:02]
- Bonagura: the talk covers how he built his company's outbound motion as a state machine. [00:04, 00:06, 00:07]
- Bonagura: main claim is that GTM systems should all be built as modular code. [00:09, 00:11]
- Bonagura: hypothesis is that outbound should run like a state machine. [00:55, 00:57, 00:59]
- Bonagura: he wanted outbound treated as a real engineering project, not no-code tools held together by prayer. [00:59, 01:01, 01:03]
- Bonagura: his company bet on this approach alongside him. [01:04, 01:06]
- Bonagura: meeting booked rate on assigned accounts went from 1% to over 6%. [01:09, 01:13, 01:15]
- Bonagura: the rate is above 7% as of the talk. [01:15, 01:17]
- Bonagura: he also credits his reps for the result. [01:22, 01:23]
- Bonagura: he calibrates strong scoring weights against win-loss history. [01:23, 01:25, 01:27]
- Bonagura: his GTM theory is quick iterations with slow final decisions. [06:27, 06:34, 06:37]

## The problem with no-code
- Bonagura: most teams run no-code tables such as Zapier and Clay, joined by hand. [00:17, 00:19, 00:21]
- Bonagura: single providers get linked through columns or nodes that may not work together. [00:22, 00:25, 00:27]
- Bonagura: a single small edit can break three other parts of the system. [00:30, 00:31, 05:14]
- Bonagura: a failed step often fails silently, with no Slack alert. [00:31, 00:33, 00:35]
- Bonagura: he built this way for a while and it worked. [00:37, 00:39]
- Bonagura: he was not proud of that setup. [00:39]
- Bonagura: it was not modular and was not built to report breakage. [00:39, 00:42, 00:43]

## What a state machine is
- Bonagura: analogy is a package that is placed, shipped or delivered. [01:41, 01:45, 01:47]
- Bonagura: a package always sits in exactly one state. [01:47, 01:49]
- Bonagura: it is never in two states or in none. [01:49, 01:51]
- Bonagura: when something goes wrong, the package does not vanish. [01:53, 01:55]
- Bonagura: it is held with a reason and you are told it is delayed. [01:56, 01:57]
- Bonagura: it is rechecked constantly. [01:57, 01:59]
- Bonagura: apply the same treatment to every account in the pipeline. [02:02, 02:03, 02:05]

## How it was built
1. Bonagura: he set out to act like a systems architect. [02:07, 02:09]
2. Bonagura: he took a team from Toronto into a basement for about 5 hours of whiteboarding. [02:09, 02:11, 02:13, 02:15]
3. Bonagura: they mapped table schemas, the pipeline with the scraper, deduplication and the scoring logic. [02:18, 02:21, 02:23]
4. Bonagura: he turned the whiteboard into a Claude artifact. [02:25, 02:26]
5. Bonagura: Claude and Deepline's infrastructure built it from there. [02:26, 02:29, 02:31]
- Bonagura: he pointed Deepline at his spec. [02:41, 02:43]
- Bonagura: first pass produced 80% of the database structure in one shot. [02:45, 02:47]
- Bonagura: first pass wired 50% of the states. [02:47, 02:50]
- Bonagura: he was very happy with that first pass. [02:50, 02:51]
- Bonagura: Deepline builds each step as a play. [02:53, 02:55]
- Bonagura: Deepline creates the Postgres tables. [02:57]
- Bonagura: Deepline wires the tables through one central orchestration play. [02:57, 02:59]
- Bonagura: Deepline makes each part modular, swappable and versioned. [03:02, 03:03]

## The account states
- Bonagura: each block is both a state and the script that moves records to the next state. [03:09, 03:12, 03:16]

| State | What happens | Time |
|---|---|---|
| Signals | Web visitors, recent hires, web scraping and any other signals feed in | 03:18, 03:20, 03:22 |
| Domain | Signals become a domain | 03:24 |
| Queued | Script checks the CRM block list (customers, open deals, do not contact) before any spend | 03:30, 03:32, 03:35, 03:37 |
| Held | Blocked accounts go here | 03:39 |
| Triaging | Basic firmographic signals auto-disqualify accounts not worth rep time | 03:44, 03:45, 03:47 |
| Triage recheck | Re-enrichment every 60 days brings back companies that were too small | 03:53, 03:55, 03:59 |
| Triage pass | Accounts with good enough firmographic data move on to scoring | 04:01, 04:02, 04:05 |
| Scoring | Around 10 plays, each with its own provider, pull ad spend, tech stack, funding and other signals | 04:07, 04:09, 04:11, 04:14 |
| Scoring algorithm | One large scoring play takes all the data, scores and tiers it | 04:16, 04:18, 04:22 |
| Scored | Official score state | 04:22, 04:25 |
| Find contacts | Contacts are found from here | 04:28 |
| Contacts exhausted | Too few contacts found; rechecked every 60 days, hoping for a fitting new hire | 04:30, 04:34, 04:36 |

## Why a state machine
- Bonagura: data is explicit with no hidden flags. [04:46, 04:49, 04:51]
- Bonagura: in Clay-like tools a flag or error in a cell often just stops the row. [04:51, 04:53, 04:55]
- Bonagura: most people have no alert telling them something went wrong. [04:58, 04:59, 05:01]
- Bonagura: each state is named and carries a reason. [05:04, 05:06]
- Bonagura: he knows every reason a company did not reach the scoring state. [05:08, 05:10, 05:12]
- Bonagura: swapping one stage breaks nothing else. [05:20, 05:21, 05:24]
- Bonagura: example is replacing the scoring algorithm while triage and contact finding stay intact. [05:26, 05:27, 05:30]
- Bonagura: a stopped record in spreadsheet-style tools is easy to forget. [05:35, 05:37]
- Bonagura: in a state machine a stopped record is held and rechecked automatically. [05:41, 05:43]
- Bonagura: everything in the system can be pointed to and explained. [05:46, 05:47, 05:48]
- Bonagura: there are no hidden Salesforce field errors or dead Clay cells. [05:48, 05:51, 05:53]

## Modularity
- Bonagura: he calls modularity the most important part of a code engine for outbound or other GTM work. [05:57, 05:59, 06:01]
- Bonagura: one router serves as the orchestration play calling the other parts. [06:03, 06:06, 06:08]
- Bonagura: the router calls the Salesforce eligibility check, triage, full scoring and contact search. [06:09, 06:12, 06:13]
- Bonagura: this is why he chose code over a no-code canvas. [06:16, 06:18]
- Bonagura: any stage's new version can go straight to live traffic. [06:21, 06:23]
- Bonagura: a wrong version is reverted instantly. [06:23, 06:25, 06:26]
- Bonagura: drag-and-drop workflows have no diffs, no rollbacks and no way back to yesterday. [06:40, 06:41, 06:43]
- Bonagura: so returning to the last working state is always hard there. [06:43, 06:46, 06:47]
- Bonagura: his code setup avoids that problem. [06:49]

## Where it stands
- Bonagura: it is modular and still growing. [06:53, 06:56]
- Bonagura: he is confident in the input system, enrichment, scoring and prospecting. [06:56, 06:58, 07:01]
- Bonagura: what keeps changing is everything upstream. [07:01, 07:03, 07:05]
- Bonagura: adding a vendor or signal takes an API key and a prompt holding the context of every other state. [07:05, 07:09, 07:13]
- Bonagura: the result fits the system almost perfectly every time. [07:15, 07:17]

## Questions
- Audience member: asked whether the outreach sequence steps and copy are versioned. [07:27, 07:39, 07:42]
- Audience member: asked whether the gain from 1% to 6% came from enrichment or from tuning copy and sequences. [07:47, 07:50, 07:54]
- Bonagura: team and list size stayed the same. [08:02, 08:04, 08:06]
- Bonagura: copy has not changed once since the rise from 1% to 6%. [08:06, 08:08, 08:10]
- Bonagura: the scoring algorithm helped a lot. [08:10, 08:13]
- Bonagura: the main benefit is how fast he can iterate, including swapping providers. [08:17, 08:19, 08:22]
- Bonagura: one main provider is Adyntel, used for ad spend. [08:23, 08:25, 08:26]
- Bonagura: example test went from counting the assets in an advertiser's ads to comparing 6 months ago with today. [08:33, 08:34, 08:38]
- Bonagura: test method is push live, run a week, revert if the rate drops. [08:40, 08:43, 08:44]
- Audience member: asked about deterministic plays for evals and how each step of each module is evaluated. [08:48, 08:51, 08:53]
- Bonagura: he admits evaluation is somewhat naive. [08:57, 08:59]
- Bonagura: he calls himself very results-driven. [09:11]
- Bonagura: he is the only GTM engineer and works with an intern. [09:13, 09:15]
- Bonagura: method is move fast, test, revert if anything goes wrong within the week. [09:18, 09:20, 09:21]

## Side topics
- Deepline is the channel's own company and its product is the tool praised in the talk. [02:33, 02:41]
- Bonagura gives a shout-out to Jai (Jai Toor, Deepline co-founder) and Anand (name not checked). [02:35]
- Bonagura says the tool is named after what he called his outbound engine. [02:37, 02:39]

## Left out
- Room setup chatter by other speakers: no information. [00:46, 00:47, 00:51]
- Slide fumbling, the "any questions" close, applause, the host's last call and thanks: no information.
- His request to clarify "sequences" before the question was restated: no information. [07:30]
- Partly garbled line about his background (software engineer, skills mainly in a field the captions spell "CSM"): unclear, not used. [09:02, 09:07, 09:09]
- Captions say "Tom Bottegoni", written Tom Bonagura.
- Captions say "Carrot Fertility" and "Carrot's", the title and description say Air.inc and Air. Air.inc is right: Deepline's transcript, the event page and his LinkedIn put him at Air.
- Captions say "Deepen", written Deepline.
- Captions say "Cloud", written Claude.
- Captions say "Blaze", written plays.
- Captions say "play like tools" and "play cells", written Clay-like tools and Clay cells from context.
- Captions say "orchestration plate", written orchestration play.
- Captions say "internal respect", Whisper "ginormous spec"; written spec.
- Captions say "tech stats", written tech stack.
- Captions say "Salesforce key", written Salesforce eligibility check from context.
- Captions say "Calgary" and "wing loss history", read as calibrating scoring weights against win-loss history; Whisper has the same.
- Captions say "Jaden" in the host's thanks; it does not match the speaker's name, so it is not used.
