# GTM lead magnets and value givers: what Taplio showed

Status: first pass, from belief plus public posts. Nothing here shows a lead magnet made money; it shows what people give away and how much attention it gets.

## What was run
- Viral posts search, Explore more, 16 topic queries in each of two modes (32 runs, 30 posts each). Query list: `.machine/chats/2026-12-09-taplio-segment-verification/tools/leadmagnet-queries.txt`.
- Mode a: creators with 5,000 followers or fewer, posts with 100 or more likes. Mode b: no follower cap, 300 or more likes, 50 or more comments.
- 410 unique posts. 195 came from mode a, 221 from mode b. Every run keeps its raw page, parsed posts (author, followers, likes, comments, post age, LinkedIn link, full text), query and filter settings in `taplio-log/leadmagnet/`. Scored file: `all-unique-scored.json`; giveaway posts: `giveaway-posts.json`.
- Taplio can only sort by relevance or recency, so ranking by likes and comments was done afterwards.

## Pattern 1: the giveaway post (strongest finding)
Small accounts with 1,000 to 5,000 followers get 300 to 990 comments on a post that gives away a bundle of Claude agents, skills, prompts or a guide. Comments run 4 to 8 times the likes, which fits comment to get it.

| Creator | Followers | Likes | Comments | What is given away |
|---|---|---|---|---|
| Olly Topping | 2.1k | 229 | 971 | Client acquisition department: 35 agents, 35 skills, 35 prompts, 15 workflows, 10 playbooks |
| Olly Topping | 2.1k | 197 | 874 | Client acquisition map across 26 stages |
| Sergey Mun | 3.1k | 166 | 935 | Claude guide for user acquisition |
| Akash Kushwaha | 4k | 140 | 817 | 17 Claude skills for GTM and marketing |
| Ayushi Dixit | 1.1k | 145 | 724 | 8 Claude agents for LinkedIn GTM, free for 48 hours; says a lead magnet post got 750 comments and 22 booked calls |
| Leah Zellner | 1.3k | 110 | 332 | Claude GTM team for LinkedIn; says 6,000 leads in 30 days |
| Iara K. | 0.5k | 198 | 412 | 50 Claude skills based on Hormozi frameworks |

Many of these posts are near copies of one template: "I built a complete [X] inside Claude, free access 👇", then the list of what is inside. Of the 195 small creator posts, 8 show this comment-gated shape (comments at least 3 times likes and 100 or more).

## Pattern 2: free resources from larger accounts
- Chris Donnelly (1.3m followers): 38 resources lead gen team for free, 56 piece marketing department for free; both link to a page that asks for an email. His post says the fix is "a reason to hand over their email" and lists the parts: giveaway, post, page, emails after.
- Kyle Poyar (112k): free State of B2B GTM report built on 300 companies, funded by named partners (749 likes).
- Josh Sanders (190k): "steal the exact system" posts, 23,000 leads from LinkedIn in 30 days (his claim).

## Pattern 3: value without a giveaway (small accounts)
- Ignasi Castro (2.4k): summary of a 300 team signal survey with his own take.
- williamhellawell (4.2k): a LinkedIn to-do list for GTM, step by step.
- Pavel Gvay (1.1k): list of 20 funds that invest without traction, verified that week.
- Wolfgang Boecking (1.8k, up to 899 likes): "a lead is a name, a deal card is a reason to call". Mostly a product pitch, no giveaway; high likes per follower.

## Limits
- Likes and comments do not show leads or revenue. Comment-gated posts can inflate comments (people comment a word to get the file). Claims such as "6,000 leads" or "$2.3M" are the creators' own and unchecked.
- "Gives value" was my judgment from the text; the word matching I used is loose and caught newsletter lines (for example Justin Welsh) that are not giveaways. Some small creator results are off topic (games, hiring, law).
- Comment minimum in mode b was set to 50 but some parsed posts show no comment count, so I did not rely on it.
- Nothing was opened beyond the Taplio page; I have not checked what the giveaways contain or whether the links work.

## Open
- Who does this at the scale of our four segments, and what they sell after the magnet (next task).
- Check what each giveaway actually contains before copying any format.
