---
created: 2026-12-09
project: content-creation
status: first pass, tags set by fixed text rules, not hand checked
---
# Why logged LinkedIn posts did well or badly (934 Taplio posts)

Question (Rahul, 2026-12-09): from all logged posts, why did some work and some not, looked at through hook, context, problem and solution. Data: 410 lead magnet posts (`taplio-log/leadmagnet/all-unique-scored.json`) and 524 viral search posts (`taplio-log/viral/all-unique.json`). Code and raw counts: chat folder `.machine/chats/2026-12-09-taplio-post-analysis/` (`analyze.py`, `compare3.py`, `within_creator.py`).

## Conclusion first

1. **Follower count explains most of the gap, not wording.** Pooled, the top third of posts by likes per follower had a median of 2,100 followers and the bottom third 75,000. Every tag looked important until followers were removed.
2. **With followers and search group held equal, no tag separates hit from miss by more than 10 points.** With 307 posts per side, a gap under about 8 points is noise. Only "has numbers or results as proof" (49 percent against 38) is borderline.
3. **The same creator's better post beats their weaker post in a few repeatable ways** (95 creators, best post at least 1.5 times the likes of their weakest, median 2.7 times): a number in the first line, a short first line, a named tool. A post that names the buyer's problem did worse than the same creator's other posts.
4. **The tags are too coarse to explain the biggest hits.** Reading the 9 largest same-creator gaps shows the hit is a single concrete thing (one person's result, a real job, a named handbook, one specific buyer scene) and the weaker post is a generic tip list. No tag measures that.

## What the data is and is not

- Hit and miss means top and bottom third of likes within each follower band and search group (12 groups). The lead magnet posts were chosen for high engagement, so true flops are rare there. Taplio's Viral library holds only posts with traction, so no real failure set exists (a low-likes search still returned posts from 49 to 833 likes).
- Misses are therefore "weaker among posts that already did something", not posts nobody saw. Posts show no leads, calls or revenue.
- 145 creators appear more than once; 191 of 410 lead magnet and 227 of 524 viral rows repeat an author, so a few creators weigh heavily in the group tables.
- One post has no follower count parsed (Florian Palatini shows 0), so it sits in the smallest band.
- Tags are text rules written before looking at results, except the comment gate rule: its first version caught 1 percent, I looked at actual text, and rewrote it (9 of 410 lead magnet posts now match, in line with the earlier finding that 8 of 195 small creator posts are comment gated). Tags are not hand checked, so "problem" in particular is a crude word match.

## Table 1: tags, hit against miss, followers and group held equal (likes)

| Frame | Tag (rule) | Hit | Miss | Gap |
| --- | --- | --- | --- | --- |
| Context | Numbers or results as proof | 49% | 38% | +10 |
| Context | Time story ("last week", "I built") | 36% | 28% | +8 |
| Solution | Link to get it | 26% | 20% | +7 |
| Solution | Says free | 22% | 16% | +6 |
| Context | Names a tool | 34% | 28% | +6 |
| Solution | Names a template, guide or playbook | 29% | 25% | +4 |
| Problem | Names a pain | 57% | 55% | +2 |
| Hook | Number in first line | 38% | 36% | +2 |
| Hook | Short first line (8 words or fewer) | 26% | 34% | -8 |
| Solution | Asks to DM | 6% | 12% | -6 |
| Solution | Comment to get it | 3% | 1% | +2 |
| Format | Median words | 221 | 214 | none |

Hook type (question, contrarian, "I" opener, result in first line) shows gaps of 2 points or less. Table 1 compares tag rates; it does not show that a tag causes likes.

## Table 2: same creator, better post against weaker post (95 pairs)

Count of creators whose better post had the tag and weaker post did not, against the reverse. 26 tags were tested, so about one false hit is expected.

| Frame | Tag | Better only | Weaker only | Chance it is noise |
| --- | --- | --- | --- | --- |
| Hook | Number in first line | 28 | 13 | about 2 in 100 |
| Hook | Short first line | 19 | 8 | about 3 in 100 |
| Context | Names a tool | 19 | 7 | about 2 in 100 |
| Context | Numbers as proof | 23 | 15 | about 19 in 100 |
| Problem | Names a pain | 17 | 33 | about 2 in 100 (worse) |
| Solution | Asks to DM | 3 | 10 | about 5 in 100 (worse) |
| Solution | Steps or bullets | 18 | 16 | no signal |
| Solution | Says free | 6 | 9 | no signal |
| Context | Time story | 18 | 17 | no signal |

Table 1 says short first lines do slightly worse across creators; Table 2 says they do better within a creator. The two disagree, so short first lines stay unknown.

## What the biggest same-creator gaps show (read by hand, 9 pairs)

Hit posts: one person's concrete result with a named outcome ("four of my clients accepted new roles", "I got a job after 521 applications"), a named free handbook with its contents listed, a pipeline with tools at each step, a single buyer scene (a CEO who hangs up on cold calls). Weaker posts from the same people: general advice lists ("10 places to look", "phrases to avoid"), product feature lists, or a close variant of the hit. Nine pairs is a reading, not a count; no sample was drawn.

## What this means for the founder offer work

- Do not expect a hook formula to carry a post. The data supports "something specific and proven in the post" more than any wording pattern.
- Comment gated giveaways are rare in the data (about 4 percent of lead magnet posts) but include the highest comment counts from small accounts; engagement there is partly people commenting a word to get the file.
- Problem naming did not help and may hurt in these posts, but the tag is crude. Check by hand before using it.

## Still unknown

- Whether any post produced leads or clients.
- Why a given post took off: no timing, reposts by large accounts or pre-existing audience are in the data.
- A hand tagged sample of hook, context, problem and solution (for example 60 posts) would test whether the rule tags are the reason Table 1 is flat.
- Segment comparison (Taplio against the four founder segments' jobs, pains and gains) is still open.

# Part 2: the most viral posts, any niche (logged separately)

Asked by Rahul 2026-12-09: skip our niche and look at the most viral posts. Log: `.machine/chats/2026-12-09-taplio-post-analysis/taplio-log-top/` (30 broad topic queries, Taplio likes minimum at the slider top of 2,000, no follower cap; merged file `all-unique.json`). Code: `top_compare.py`. Kept apart from the niche logs above.

## What was collected

- 900 result slots returned 228 unique posts from 63 authors. Taplio keeps showing the same posts, so this is a small library, not the top of all LinkedIn.
- One creator, Justin Welsh, is 79 of the 228 posts (35 percent). Company leaders (Sundar Pichai, Satya Nadella) hold 3 of the 4 biggest posts (30,000, 17,000, 15,800 likes). 125 posts have no follower count and 62 no comment count in the parsed page.
- Likes run from 2,000 to 30,000, median 3,100. Comments are about 9 percent of likes. There is no weak group here, so this set can only be compared with the niche set, not split into hit and miss.

## What the most viral posts are

| Kind of post (hand read of the best post per author, 63 authors) | Examples |
| --- | --- |
| Announcement or news from a well known leader or company | Pichai, Nadella, HubSpot chief executive leaving, IKEA replacing 8,500 service roles with AI, 13,000 employees becoming 3 |
| Leadership, culture and manager opinion or story | Brigette Hyacinth (8 posts, 9,900 to 17,800 likes), Eric Partaker, Ronnie Kinsey |
| Personal career story with a low point or a surprise | Lara Acosta "rock bottom", Tobi Oluwole hiring someone with no experience, Shan Hanif on a 26,000 pound salary |
| Sales, marketing, GTM tactics | Josh Braun, Alex Hormozi, a few others; a small share |

Word rules agree: 29 percent of the most viral posts mention sales, marketing, leads, outbound or GTM, against 77 percent of the niche viral search and 59 percent of the lead magnet posts. Career, jobs, hiring and layoffs: 46 percent, against 37 and 33. AI: 24, 15 and 42 percent. Leadership and culture: 38, 43 and 40 percent. Personal story wording ("when I", "I was", "I hired"): 19, 15 and 10 percent. These are word matches, not hand tagged.

## Hook, context, problem, solution against the niche set

With Justin Welsh left out (149 posts), the same text rules give almost the same picture as the niche set. Differences of 10 points or more:

| Tag | Most viral (without Welsh) | Niche viral search | Niche lead magnet and viral, all |
| --- | --- | --- | --- |
| Asks to DM | 1% | 11% | 10% |
| Numbers as proof | 28% | 43% | 44% |
| Time story ("last week", "I built") | 21% | 31% | 32% |
| Uses emoji | 58% | 28% | 40% |
| Short first line (8 words or fewer) | 38% | 26% | 29% |

Justin Welsh alone lifts "has a link" to 53 percent and "names a template, guide or system" to 46 percent of the whole set; without him they fall to 28 and 20 percent. The most viral posts are therefore not built on free offers or DM gates. They carry less proof in numbers, and use more emoji and a shorter first line.

## What this suggests, and what it does not

- The biggest posts win on who posts and what the subject is (leadership, careers, layoffs, AI news, a personal low point), not on a hook pattern. The creators with the largest numbers are well known leaders, so reach is mostly audience.
- Among non-famous creators the repeatable thing is a human story with a named outcome in your own words, the same finding as Part 1.
- Sales and GTM content is a small share of what goes most viral. Posting for founders sits in the niche, where posts get hundreds, not thousands, of likes.
- Not shown: which of these posts drew clients, whether the audience is buyers, or why a post took off. A famous author's reach cannot be copied.
- Not done: hand tagging of hook, context, problem and solution on this set, and a check on creators under 20,000 followers only (the follower count is missing for 125 posts).
