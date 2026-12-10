# Post analysis of the stored LinkedIn posts (descriptive, never causal)

Correction notice: these are historical single-pass coding tables. Absence of an explicit comment gate does not establish authentic or organic discussion. Gate presence does not establish how many comments it caused or whether any indicated useful interest. Comment text was not analyzed. Creator comparisons remain selected examples, not qualified creator endorsements. The separate corrected employer analysis supersedes the earlier posting findings.

Date 2026-12-06. Step E part one. Every figure was computed in code from `evidence/normalized/records.jsonl` and the codes in `evidence/coded/codebook-v2/` (corrections file applied where it names a post). Nothing here says why a post drew comments, who wrote it, or what a market does. Evidence tier for every count: observed in stored data, one reader (Claude), not independently re-coded.

## 1. Units and coverage

- 180 stored rows, 172 post identities (one identity is one web address). Eleven identities repeat the text of another and are flagged duplicate. By distinct text there are 157 posts by 134 distinct authors. All counts below use those 157 posts (post unit) or 134 authors (author unit). Fourteen authors have more than one distinct post, so post counts and author counts differ; both are shown where it matters.
- Collection: 12 searches (six planned, six early test searches). All stored posts have at least 43 likes (median 101, highest 1484). Published between 2025-12-17 and 2026-12-03.
- Coverage of coded fields: every one of the 157 posts has a value for author type, audience, territory, hook, proof type, copyable asset, call to action, flags and band. Missing or unknown: author type is unknown for 38 posts (24 percent); format is unknown for all 157 (the codebook leaves format unknown unless the text states it; only 12 posts carry a text cue such as "full resolution"); copyable asset is unknown for 3; the author headline is stored for only 16 posts, so author type comes from post text. The off topic flag was not set explicitly on the 19 earliest pilot posts, so off topic was read from the flag list for those (50 posts in total).
- Band comes from the author's follower count in the search that surfaced the post. Two authors show different bands in different searches; each post uses its own band.

## 2. Counts across all 157 posts

| Field | Counts (posts) |
| --- | --- |
| Band | under 5k: 93; 5k to 20k: 33; 20k to 50k: 18; over 50k: 13. Distinct authors per band: 85, 28, 15, 8 |
| Author type | unknown 38; agency 25; other 24; practitioner 21; educator or newsletter 19; employee of a vendor 13; founder 10; vendor or company page 6; recruiter 1 |
| Audience addressed | heads of GTM or founders 44; none clear 39; builders 35; entrants 20; hiring 19 |
| Main territory | market commentary 33; outbound prospecting 27; other 24; AI agents engineering 22; role and hiring 21; career entry 9; automation plumbing 8; data stack 5; growth web 5; customer system and reporting 3 |
| Format | unknown 157 (text cue present on 12) |
| Hook | claim 60; story 29; contrarian 20; number 18; question 12; other 11; list 7 |
| Proof type | none 111; numbers 23; story only 20; code or repository 2; screenshot 1 |
| Copyable asset | no 131; yes 23; unknown 3 |
| Call to action | none 67; link 33; question 28; comment for a file 15; invite to message 10; message a keyword 4 |
| Flags (a post can have several) | promotion 61; off topic 50; engagement bait 23; comment gated 15; hiring ad 10 |

Off topic share: 50 of 157 (32 percent). By band: under 5k 35 of 93 (38 percent); 5k to 20k 8 of 33; 20k to 50k 4 of 18; over 50k 3 of 13. By search: the search for a build with a file (small accounts) returned 13 off topic of 19; the "hired by project" search 14 of 20; the "n8n or Zapier broke" search 9 of 15; the search with no query 8 of 10. Plain searches for the role returned 0 off topic of 17 (hiring) and 0 of 10 (plain phrase). This is search drift: meaning-matching on a narrow filter returns popular general posts.

The three posts with code or screenshot proof are all off topic for GTM work (artificial intelligence tool posts). So among on-topic posts the only proof types seen are numbers (22), story only (16) and none (69).

On-topic posts only (107 posts, 90 authors): band under 5k 58, 5k to 20k 25, 20k to 50k 14, over 50k 10; copyable asset yes 18, no 87, unknown 2; comment gated 15..

## 3. Small accounts (under 5k) that show proof and a copyable asset

Unit: post, on topic, band under 5k, proof type numbers (the only proof type on topic), copyable asset yes. Coverage: 58 on-topic small posts; 14 have numbers; 8 offer a copyable asset.

Explicitly comment gated (the author offers a file for a comment word; counts may mix file requests with discussion, whose contents were not inspected). Five authors, all numbers plus a file offered, none showing the file itself:
- Natalia Gawlik, 1135 followers, 197 likes, 1067 comments (employee of a vendor).
- Mike Fishbein, 4338 followers, 213 likes, 561 comments (slide deck system built from commands and skills, "cut time by 83%").
- Joyce G., 4427 followers, 94 likes, 274 comments.
- Kevin Kuang, 3684 followers, 50 likes, 212 comments.
- Anantha Koppa, 1695 followers, 73 likes, 62 comments.

Without an explicit keyword-comment gate: zero on-topic small posts have both numbers and a copyable asset. The two small ungated posts with a file or code link (Alex Lavaee, Vineeth Sai Narajala) are off topic, with 6 comments each. Across all bands the five on-topic ungated posts with a copyable asset are Ariel Cohen (42300 followers), Kenny Damian (10006), Jonathan Molina (22489), Jonathan C. (2026), Felix Frank (41048); comments 22 to 76.

Small ungated on-topic posts that show numbers from the author's own work, without a copyable file (nine authors): Willy Hernandez 137 comments ("Enriching CRM record completeness from ~40% to 90%+", announcing an agency); Salman Habib 51 (built one workflow twice, 20 versus 30 minutes, 94 percent of clients still on workflows built years ago); Margaret Sikora 46 (vendor employee, customer results); Chanan Burstein 35 ("90,500 sent / 1,834 replies / 21 positive / 6 meetings booked"); Shubham Sandilya 31 (a ten tool stack, revenue claim); Tim Salikhov 30 (spend shares from bookkeeping clients); Imran Patel 28 (replaced Clay enrichment with a coded step, coverage and cost before and after); Leonardo Sdraulig 8 (a job advert); Talia Schleifer 6 (vendor page).

Comments of small ungated on-topic posts by proof type (post counts are small; medians are descriptive only): numbers, 9 posts, median 31 comments; story only, 9 posts, median 10; none, 31 posts, median 22. Same filter across all bands: numbers 15 posts median 35; story only 16 posts median 18.5; none 61 posts median 51.

## 4. Observable writing features on posts that drew comments (features only)

Group: on-topic, not comment gated, 92 posts. "Drew comments" is set at 40 or more stored comments, a split near the middle of the data (median 38), chosen for simplicity and not tuned: 45 posts at 40 or more, 47 below. No claim is made that any feature caused comments or that a person or a tool wrote any post.

| Feature (post share) | 40 or more comments (45) | Under 40 (47) |
| --- | --- | --- |
| First line contains a digit | 44 percent | 40 percent |
| First line is a question | 7 percent | 4 percent |
| Arrow characters used in the body | 51 percent | 32 percent |
| First person words (I, my, we, our) | 87 percent | 81 percent |
| Three or more list style lines | 78 percent | 68 percent |
| Median length in characters | 1736 | 1535 |
| Median number of lines | 49 | 36 |
| Median length of first line, characters | 39 | 49 |

Coded features with an exact span, counted over all 92 ungated on-topic posts: tidy list 50 posts; repeated sentence shape 16; plain personal voice 10; stock phrase 2. By group: tidy list 26 versus 24; repeated sentence shape 8 versus 8; plain personal voice 6 versus 4. Proof among the 45 posts with 40 or more comments: none 36, numbers 6, story only 3; among the 47 below: none 25, numbers 9, story only 13. Reading: the differences are small, the groups are small and selected, and the clearest observed gap is arrow lines and longer, more line broken posts among the group with more comments. Posts with a story and no measured result sit mostly in the lower group. Limits: the span rule undercounts plain personal voice; the coding was one reader; no feature was tested against posts that were not in the stored slice.

## 5. Hooks and proof: benchmarks compared with small peers

Groups by band, on-topic posts: under 5k (58 posts, 53 authors); 5k to 20k (25, 20); over 20k (24, 18).

| Pattern | Under 5k | 5k to 20k | Over 20k |
| --- | --- | --- | --- |
| Hook: claim | 21 | 8 | 7 |
| Hook: contrarian | 13 | 2 | 2 |
| Hook: number | 7 | 7 | 4 |
| Hook: story | 6 | 3 | 6 |
| Hook: question | 4 | 3 | 0 |
| Proof: none | 35 | 16 | 18 |
| Proof: numbers | 14 | 4 | 4 |
| Proof: story only | 9 | 5 | 2 |
| Copyable asset yes | 8 | 4 | 6 |
| Comment gated | 9 | 3 | 3 |
| Promotion flagged | 22 | 12 | 16 |

The eight studied creators (15 stored posts, 14 on topic): the four benchmarks (Michel Lieben, Tim Yakubson, Luke Shalom, Alex Vacca; 11 posts, one off topic) open with a claim or a number in 8 of 11 posts. A measured result appears in 2 (Luke Shalom's client numbers), a story with no result in 2, and nothing in the other 7. Three of the 11 are comment gated (Tim Yakubson, one Luke Shalom, one Alex Vacca). The four small peers (Salman Habib, Imran Patel, Joris van Kappen, Mike Fishbein; 4 posts) show numbers from something they built in three posts and a five block reference map in one; the Mike Fishbein post is the only gated one. So in these 15 posts the small peers show a measured result more often (3 of 4) than the benchmarks (2 of 11). That is an observation about eight authors chosen by us, not a rate.

## 6. Data traps and how each applies

- Selected popular slice (false negative): every post has at least 43 likes, so ordinary posts and quiet posts do not appear. A missing pattern means not seen in this slice. No post rate, market size or success rate can be stated.
- Search drift (wrong data): narrow filters returned generic popular posts (tool lists, general artificial intelligence skills). 32 percent of all posts are off topic; 38 percent of the under 5k posts.
- Duplicates: 172 identities collapse to 157 texts; some authors repost the same list under two addresses. Counts use distinct text and distinct author.
- Comment gating: 15 posts ask readers to comment a word for a file; their comment counts (median 264 on a median of 122 likes) should not be interpreted as the same engagement mechanism as the 92 posts without an explicit keyword-comment gate (median 37.5 comments on 90.5 likes).
- Promotion: 61 of 157 posts are flagged promotion (an author selling a tool, service or hire); results quoted there are self-reported.
- Self-report: every number inside a post (replies, hours, revenue) is the author's claim, unchecked.
- Small groups: counts under about ten posts are shown only to describe, never to compare.
