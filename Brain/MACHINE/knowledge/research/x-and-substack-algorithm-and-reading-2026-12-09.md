# How X and Substack distribute posts, and who to read (first pass)

Written 2026-12-09. First pass from web sources only. No example posts analysed yet. Each claim carries a tag: **official** (the platform's own code or statement), **reported** (a creator or analyst who measured something, method stated or not), **guess** (advice with no evidence shown).

## 1. The two platforms differ on what they optimise

| | X | Substack |
|---|---|---|
| What the feed optimises | Predicted actions by each viewer, combined into one score (official) | Subscriptions and paid subscriptions, not time spent (official, Substack head of machine learning, 2025-10-27) |
| Where strangers come from | For You feed, out-of-network posts discounted (official) | Notes and Home feed, Recommendations between writers, app onboarding (official) |
| Who sees a post first | Followers, then out-of-network if the model predicts the viewer will act | A "trust graph": people you subscribe to plus people they recommend or restack (official, Substack founder, 2023, "simple, to be improved") |
| Links | No link penalty in the published code; opening a link has a small positive weight (official code, read by meikuio.com, reported). Click-away behaviour may still teach the model (guess, that source says so) | Substack says other platforms penalise external links and it does not (official, 2024-10-31) |
| Long form | X Articles get about 2x an author's usual views (reported, xleadforge, 15,798 posts from 553 creators) | Newsletters go by email; Notes are short and drive discovery |

## 2. X: what the open-source ranking code says (official unless marked)

Source: the xai-org/x-algorithm repository and its readme, plus analyses by getatrium.dev, saksham.digital, meikuio.com and ppc.land (those four are reported readings of the official code).

- Every viewer gets a predicted probability for each action (like, reply, repost, quote, share, copy link, dwell, profile click, follow author, and negatives: not interested, mute, block, report). Final score is the weighted sum. Weights scale predictions, not raw counts, so "one report cancels 468 likes" is a stated misreading.
- Default weights listed in the parameter file: reply 5.0, like 0.5, repost 1.0, quote 5.0, share via DM 5.0, share via copy link 20.0, follow author 4.0, report minus 234, mute minus 58.8, block minus 31.2, not interested minus 47.52. The file says defaults may change.
- A reply from someone who follows you back, on your original post, gets a bigger reply weight (5 raised to 20) (official code, saksham.digital reading).
- Replies and reposts from accounts the viewer does not follow are removed before ranking, so only original posts and quotes reach strangers (official code, getatrium.dev reading).
- Posts older than 48 hours are dropped from candidates (official code).
- Out-of-network posts are discounted, accounts that post a lot get decaying weight per extra post (author diversity), and authors with few impressions get a boost toward a target position (all official).
- Threads: only one post per conversation is kept, so a thread gives one discovery slot (reported, getatrium.dev).

Reported data on growth, not official:
- xleadforge (15,798 posts, 553 creators, 2026-11-02): Articles 2.0x views against the author's usual post but engagement rate 0.7 percent; links get 392 median views against 952 for text only; smaller accounts get more reactions per view.
- BlewUp (63 accounts that reached 10k followers, 2026-11-10): 19 of 58 breakouts were X Articles with median 577k views; days to 10k were about the same for one big post (112), a series (129) and slow build (133); posting volume matters less than start year.

## 3. Substack: what the platform says (official)

Sources: on.substack.com posts dated 2022 to 2025.

- The app is the number one source of subscriptions (3 million in one month against 2 million from Recommendations, October 2024). Recommendations and the app together drive about half of new subscriptions and a quarter of paid.
- The feed turns each user into a numeric profile (who they follow, subscribe to, language, interests, location) and matches posts to it. Goal: discover, subscribe, pay.
- Official advice: reach beyond your audience, publish consistently, state your value, reply and restack, cross-post notes to other platforms.
- Examples Substack cites: one note brought 32,535 subscribers; another brought nearly 4,000 (both examples chosen by Substack).

Creator reports (reported, mostly self-reported by the writer):
- Escape the Cubicle (Wes Pearce): studied 100+ viral Notes; stories beat advice, contrarian notes beat tips 3 to 4x, 10+ comments in the first hour made a viral note 5x more likely. Method is informal.
- Write Build Scale (four writers, 3,000+ notes): 11,000+ subscribers from Notes; one note a day went from 20 to 50 subscribers a month, three a day to 150 plus; keep notes short; repeat your best ideas.
- Andrew Best interviews: three writers post 1 to 5 notes a day, restack their own notes hours later, re-post top notes, personal stories and challenged assumptions do best. One of them reports 67 percent of subscribers from the app.
- Claire Diaz-Ortiz and Tim Denning: recommendations between writers, weekly free newsletter, then a paid tier.

## 4. Who gets recommended (to read or follow)

Counted from the pages above. A name seen once is a lead, not a verdict.

X growth and writing:
- Sahil Bloom (named frameworks, top of xleadforge's score, 1.2M followers)
- Justin Welsh (repeatable packaging; also posts notes to LinkedIn, per Substack)
- Amanda Natividad (zero-click content: the payoff stays on the platform)
- Harry Dry, Marketing Examples (concrete copy examples)
- Julian Shapiro (writing craft)
- Dickie Bush, Ship 30 for 30 (atomic essays)
- Katelyn Bourgoin, Why We Buy
- Alex Hormozi, James Clear, Codie Sanchez (top Growth Scores in the same data set)
- Viral launch list (Komal Khandelwal, LinkedIn): Greg Isenberg, Harry Dry, levelsio, Amanda Natividad, Alex Garcia, a16z New Media team (Erik Torenberg, Alex Danco, Gaby Goldberg)
- AI niche in the xleadforge top ten: Ben Lang, Arpit Bhayani

Substack:
- Substack's own newsletter (On Substack): the only official source
- Sarah Fay, Substack Writers at Work (paid advice; she sells to writers, so read her as seller and teacher)
- Wes Pearce, Escape the Cubicle
- Write Build Scale (Jari Roomer, Sinem Günel, Philip Hofmacher, Orel Zilberman)
- Andrew Best, Tom Kuegler, Claire Diaz-Ortiz, Newsletter Circle (Ciler)
- Lenny Rachitsky (quoted by Substack on Recommendations; top business writer)

Not found yet: creators in GTM and AI specifically on Substack or X Articles; the broad viral set on X.

## 5. What is not known yet

- Whether the For You weights in the public repository match what runs live. The readme itself says defaults can change.
- Whether X Articles are ranked by the same model as posts. Reported data says they get more views; no official statement found.
- Substack gives no weights or signal list. Everything on it beyond the broad statement is reported by writers.
- Creator advice on both platforms is mostly self-reported and sells courses; weigh it below the code and platform posts.

## 6. Next steps

1. Search for GTM and AI creators on X and Substack and check who the same sources name.
2. Pull example posts after the LinkedIn visual run ends: X posts and Articles, Substack Notes and newsletters, three niches (GTM, AI, broad). Record format, length, hook, likes, replies.
3. Compare against the LinkedIn findings and write the comparison.

## 7. Second pass: GTM, AI and X Articles (added 2026-12-09)

### GTM engineering creators (reported: lists written by other people, each is one person's or one site's opinion)

X accounts, from Imran Patel's list (2026-10-28, personal favourites, no scoring): retttx (helped build Clay's GTM engineering), BenyaminHolley, gtm_engineer (Alex Lindahl), jai__toor, idogoldd, brendanjshort (The Signal), schoeny, fivosaresti, dan__rosenthal, nathanclark, ENowoslawski, itsalexvacca, FlorinTatulea, Nickkonsta, coldemailchris, bretonwill, AaronxShepherd, RCIllingworth, ankit_saas, draprints, itsMoveek, MitchellKeller_, morganjingram, TechSalesGuy.

Cross-list ranking (GTME Pulse, "Top 25 GTM Engineering Voices", 2026-04-13, ranked by cross-list appearances and community impact; the site's own method): Eric Nowoslawski, Jared Waxman, Matteo Tittarelli, Kellen Casebeer, Alex Choi, Adam Robinson, Nico Druelle, Nathan Lippi, Jorge Macias, Joe Rhew. Many of them run paid programmes, so read them as sellers too.

Substack GTM newsletters (a LinkedIn list dated 2026-10-08, subscriber counts as claimed there): GTM Engineering: The GTM Engineer by Clay (9k+), Alex Lindahl's GTM Engineering Newsletter (8k to 11k+), brendan short The Signal (11k+), Jordan Crawford On the Edge (5k+), Manny Adelstein. Sales and RevOps: Topline (138k+), Prospecting from the Trenches (12k+), Outbound Kitchen (6k+), RevOps Impact (6k+). Strategy: GTMnow (59k+), April Dunford Positioning (44k+), Maja Voje GTM Strategist (36k+). Marketing: MKT1 (86k+), Full-Funnel B2B Marketing (27k+). The same GTM names recur across Lindahl's and Ignacio's own recommendation pages, which is a real cross-check.

Note: Alex Lindahl (Clay creator) runs a newsletter, daily X and daily LinkedIn under one name. He is a direct model for what Rahul wants to do.

### AI creators and newsletters (subscriber counts are the publishers' own claims unless marked)

- One Useful Thing, Ethan Mollick: about 490k subscribers (Substack page, read 2026-10-28), 410k on X. Evidence-based, for managers.
- How to AI, Ruben Hassid: about 805k subscribers claimed (one profile page), 890k LinkedIn followers. Screen-share tutorials, "copy me" format.
- Andrej Karpathy: 4.4M on X, posts rarely, individual posts reach millions (X profile data, 2026-10-29).
- Matthew Berman, Forward Future: 153k on X, 80k newsletter readers (self-reported).
- Ben's Bites about 120k, Import AI 136k to 147k, Ahead of AI 240k+ (Substack rounded figure), Latent Space 200k across channels, Last Week in AI 191k, The Rundown AI 2M+, TLDR AI 1.1M, The Neuron 700k+.
- Ben's Bites grew from zero to 100k in 13 months (Growth in Reverse case study, as quoted by Readless).

### X Articles: what the examples show (reported, mostly small samples)

- Official: Business Insider (2026-01-23) says X offered a large prize for Articles and Articles were limited to paid users. The Dan Koe article "How to fix your life in 1 day" passed 54,000 reposts by then (later reported at 170 million views, one unsourced blog).
- Studio Self on JA Westenberg's "Assume Entropy" (2.6M views, 154,800 likes, no ad spend, figures given by the author's site): a problem every reader already has, a first line true for everyone, a two-word title, "it wasn't your fault" framing, useful enough to save, published natively on X.
- Eden (Modern Creator), on the Dan Koe article: extreme time-bound promise, contrarian against the season (New Year), a system not a tip, self-diagnosis with a concept readers had not heard.
- PostSyncer playbook (2026-12-06, three Articles, 780k views, small sample): title with result, time and tool; banner repeating the title at 5 to 2 ratio; two dates in the opening; honest note early; day-by-day real numbers; a copyable list; one link and one question. Bookmarks were about twice the likes.
- Deep Feed (2026-05-23, seven Claude how-to Articles, 23.2M views): the outlier had 19.5M views, 18 steps each with a copy-paste prompt, an explicit value claim in the first lines, and a Substack mirror. Bookmark-to-view ratios of 0.11 to 0.32 percent on the others.
- Japanese study of 300 Articles (ppc-log.com, 2026-07-21 to 30, median 71,000 views): winning types are a broad pain redefined in one sentence, a famous person or company translated into usable lessons (75 percent of those passed 100,000 views against about 40 percent overall), and a hard-to-ask question. No link or title-length effect found. The author says he found no simple rule.
- Public databases of viral Articles exist (xrticles.com), usable later as an example source.

### Conflict between sources to remember

xleadforge says links get fewer median views (392 against 952 text only); the Japanese Article study found no link effect; the code shows no link penalty. Treat link penalty as unproven on X.
