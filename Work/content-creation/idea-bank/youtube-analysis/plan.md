# Plan: analyze the YouTube creators Rahul picked

2026-12-23, India time. Version 3, after ChatGPT's second audit. Nothing has been pulled from YouTube for this plan yet.

## FIXED (only Rahul changes this section)

Rahul, Dec 23, 12:15 AM India time, the request, in his words:

> also about the yt, x and insta creators we pulled, first we will work on yt video analysis, so i have added a column in yt table where you have to analyze the creator or not. so there you can eliminate the creators if "n" dont delete them from the list, just dont consider them for analysis.
>
> by the way before we move forward, each channel is kindof different, like he number videos, the frequency they upload and the lastest vs old.
>
> maybe first we categorize the channels with podcast, single creator based. and we need some kind of criteria where we can only pull the important vidoes but what and how we shall move forward, and only consider long form, no short form and also only videos from the past 1 year
>
> now you also have to see how much of informaition you get from all the scrtipts is repeating vs important and new etc
>
> so first i want you to write a plan which i will ask chatgpt to read and audt the approach and then this plan should have the creator list only which i selected to analyze. now do you have any quweastions or suggestison ?

Rahul, Dec 23, his answers to three questions (does a blank in the column mean yes, are Jordan Crawford and Maja Voje left out on purpose, is 5 videos per channel a fair limit):

> he blank means yes
>
> yes their long form are not importnat
>
> well i am not sure, first write the plan, after i having conversation with chatgpt i will come to a cnclusion

Rahul, Dec 22, about YouTube:

> ok build them but dont pull any yt videos yet

Rahul, Dec 23, 12:52 AM India time. He was asked:

> 1. Are you okay with starting at 2 and stopping at 5?
> 2. Can I pull that list once the fixes are in?

The list was described to him as "titles, dates, views and lengths only, no scripts or videos". His answer:

> Yes to both

So each channel starts with 2 videos and stops at 5, and the list may be pulled. Captions, scripts and videos still wait for his yes.

## 1. The plan in short

Outside the FIXED section, everything is a proposal by Claude until Rahul agrees.

1. **List** every long video on the 67 channels: title, date, views, length. Older videos are listed too, because they show what is usual, but only past-year videos can be picked.
2. **Pick** 30 test videos from 10 channels, with a rule that fits each kind of channel.
3. **Test** the method on them. Fix what fails.
4. **Read** the rest: 2 videos per channel, then one at a time up to 5, only where a channel still brings something new and important.
5. **Count** every point as repeated, new or important by matching it with the points already in the bank.

The goal is the idea bank: the foundation of GTM (go-to-market) and how its topics connect. A point that many separate people repeat is probably part of that foundation, so repeats are counted, not thrown away.

**Next step: the list (step 1 in section 6).** Sections 2 and 3 are all that step needs.

## 2. The creators

67 channels, all from Rahul's table. The ones he marked "n" stay in his table and are not used here. The same list is in [creators.csv](creators.csv).

**How to read the tables**
- Figures were read on YouTube on Dec 22. GTM share and usual views are estimates. Nobody has watched the videos.
- **Format** decides how videos are picked. **Role** says who gains from the claims: an agency sells the service it teaches, a company sells its product, independent is everyone else.
- Pace: high is 8 or more uploads in the last 30 days, weekly is 4 to 7, slow is 1 to 3, quiet is 0.
- "Past year, rough" is the last 30 days times 12, never more than the channel's total. It can include Shorts. The list replaces it.
- Catalog: "mostly recent" means 60% or more of the videos are from the past year, "mostly older" means under 25%.
- "Mostly off GTM" is a GTM share of 25% or less.
- "Unknown" means it was not read. The format of nine channels is a guess, and the tables say which. The list settles both.

### Podcast or show (14)

| # | Channel | Role | Subscribers | Pace (last 30 days) | Videos in total | Past year, rough | Catalog | GTM share | Usual views | Flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [30 Minutes to President's Club](https://www.youtube.com/@30MPC) | independent | 24,400 | weekly (7) | 1,000 | 84 | mostly older | 60% | 1,000 |  |
| 2 | [Alex Zartarian](https://www.youtube.com/@Alexzartarian) | agency | 1,270 | slow (3) | 92 | 36 | mixed | 92% | 650 |  |
| 3 | [CS2 - GTM Ops](https://www.youtube.com/@cs2-gtmops) | agency | 1,170 | quiet (0) | 648 | unknown | quiet 5 months | 77% | 100 |  |
| 4 | [Exit Five](https://www.youtube.com/@exitfivemedia) | independent | 2,980 | high (25) | 589 | 300 | mixed | 51% | 165 |  |
| 5 | [focal (focal podcast)](https://www.youtube.com/@focalvc) | independent | 589 | quiet (0) | 33 | few | mostly older | 18% | 200 | mostly off GTM |
| 6 | [GTM Engineer School](https://www.youtube.com/@gtm-engineer-school) | independent | 693 | quiet (0) | 200 | unknown | quiet 3 months | 30% | 160 |  |
| 7 | [GTM Engineering & AI](https://www.youtube.com/@gtm_engineering_ai) | independent | 488 | slow (1) | 7 | 7 | mostly recent | 86% | 550 | very small catalog |
| 8 | [GTMnow (GTMfund podcast)](https://www.youtube.com/@GTM_now) | independent | 18,600 | slow (2) | 1,700 | 24 | mostly older | 53% | 1,100 |  |
| 9 | [Jason Bay (Outbound Squad)](https://www.youtube.com/@jasondbay) | independent | 5,560 | weekly (5) | unknown | 60 | unknown | unknown | 400 |  |
| 10 | [Nathan Lippi - Bootprint + GTM Engineering](https://www.youtube.com/@nathanlippi) | independent | 1,380 | slow (1) | 11 | 1 known | mostly older | 100% | 1,100 | very small catalog |
| 11 | [Pavilion](https://www.youtube.com/@JoinPavilion) | independent | 2,260 | unknown | unknown | unknown | unknown | unknown | unknown | format is a guess |
| 12 | [RevOps Co-op](https://www.youtube.com/@revopscoop) | independent | 1,070 | weekly (4) | 407 | 48 | mostly older | 86% | 55 |  |
| 13 | [The Signal (Brendan Short)](https://www.youtube.com/@TheSignal-club) | independent | 374 | high (9) | 106 | 106 | mostly recent | 94% | 120 |  |
| 14 | [Topline (podcast)](https://www.youtube.com/@TOPLINE-Media) | independent | 1,280 | weekly (4) | unknown | 48 | unknown | unknown | 600 |  |

### One person (36)

| # | Channel | Role | Subscribers | Pace (last 30 days) | Videos in total | Past year, rough | Catalog | GTM share | Usual views | Flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [Aaron Shepherd (GrowthFlare)](https://www.youtube.com/@AaronxShepherd) | agency | 6,050 | weekly (6) | 88 | 72 | mostly recent | 97% | 3,500 |  |
| 2 | [Alex Vacca (ColdIQ co-founder)](https://www.youtube.com/@AlexVacca) | agency | 2,330 | slow (3) | 78 | 36 | mixed | 77% | 700 |  |
| 3 | [Atishay Jain - Hyperke Growth Partners](https://www.youtube.com/@atishay-jain-hyperke) | agency | 1,140 | slow (3) | 324 | 36 | mostly older | 86% | 350 |  |
| 4 | [AVRAGE](https://www.youtube.com/@avrageyt) | independent | 24 | quiet (0) | 5 | 5 | mostly recent | 20% | 900 | mostly off GTM; very small catalog |
| 5 | [Chris Bussing](https://www.youtube.com/@chris.bussing) | independent | 8,450 | high (10) | 1,700 | 120 | mostly older | 24% | 450 | mostly off GTM |
| 6 | [Christian Bonnier](https://www.youtube.com/@Cbwritescopy) | independent | 8,920 | slow (3) | 124 | 36 | mixed | 89% | 1,300 |  |
| 7 | [Christian Plascencia (coldemailchris, Pipeline.tech)](https://www.youtube.com/@coldemailchris) | agency | 2,570 | weekly (4) | 74 | 48 | mostly recent | 95% | 550 |  |
| 8 | [Cody Schneider](https://www.youtube.com/@codyschneiderx) | independent | 32,400 | weekly (6) | 488 | unknown | uneven, gap April to August | 12% | 2,900 | mostly off GTM |
| 9 | [Connor Murray (Higher Levels)](https://www.youtube.com/@Connor-Murray) | independent | 27,200 | weekly (5) | 599 | 60 | mostly older | 42% | 3,800 |  |
| 10 | [David Walker-Dobson - GTM Engineer](https://www.youtube.com/@DavidWalkerDobson) | agency | 1,280 | weekly (7) | 43 | 43 | mostly recent | 93% | 400 |  |
| 11 | [Eric Nowoslawski (Growth Engine X)](https://www.youtube.com/@ericnowoslawski) | agency | 17,800 | weekly (5) | 312 | 60 | mostly older | 90% | 5,000 |  |
| 12 | [Hlib Storchak](https://www.youtube.com/@hlibstorchak) | agency | 641 | weekly (5) | 119 | 60 | mixed | 92% | 150 |  |
| 13 | [Hoani Taylor](https://www.youtube.com/@HoaniCtaylor) | agency | 6,560 | weekly (4) | 224 | 48 | mostly older | 67% | 1,200 |  |
| 14 | [Jayden Leilua (Velocityflow)](https://www.youtube.com/@JaydenLeilua1) | agency | 839 | slow (3) | 163 | 36 | mostly older | 92% | 700 |  |
| 15 | [Jordan Platten](https://www.youtube.com/@JordanPlatten) | agency | 400,000 | slow (2) | 1,200 | 24 | mostly older | 25% | 10,000 | mostly off GTM |
| 16 | [Josh Dueck (JKD Agency)](https://www.youtube.com/@JoshDueckBiz) | agency | 3,700 | high (8) | 434 | 96 | mostly older | 58% | 1,000 |  |
| 17 | [Lead Gen Jay](https://www.youtube.com/@leadgenjay) | agency | 92,600 | weekly (7) | 1,000 | 84 | mostly older | 60% | 5,500 |  |
| 18 | [Leon Matschke](https://www.youtube.com/@leonmts) | unknown | 249 | high (10) | unknown | 120 | unknown | unknown | unknown | views about 50 to 300; format is a guess |
| 19 | [Matt Lucero](https://www.youtube.com/@matthewlucero) | agency | 20,000 | weekly (5) | 212 | 60 | mixed | 90% | 8,000 |  |
| 20 | [Michael Gardiner - B2B Strategies](https://www.youtube.com/@MichaelGardinerB2B) | agency | 5,650 | slow (3) | 213 | 36 | mostly older | 85% | 430 |  |
| 21 | [Michael Kyriakides (Prospectology)](https://www.youtube.com/@michaelkyriakidesprospectology) | independent | 79 | unknown | unknown | unknown | unknown | unknown | unknown | format is a guess |
| 22 | [Michael Saruggia](https://www.youtube.com/@michaelsaruggia) | agency | 3,820 | slow (3) | 107 | 36 | mixed | 93% | 900 |  |
| 23 | [Michel Lieben (ColdIQ)](https://www.youtube.com/@MichLieben) | agency | 3,600 | weekly (4) | 292 | 48 | mostly older | 86% | 600 |  |
| 24 | [Mitchell Keller](https://www.youtube.com/@MitchellKeller_) | agency | 2,720 | quiet (0) | 98 | about 24 to 48 | quiet 1 month | 92% | 1,700 |  |
| 25 | [Nick Saraev](https://www.youtube.com/@nicksaraev) | independent | 687,000 | high (8) | 379 | 96 | mixed | 7% | 150,000 | mostly off GTM |
| 26 | [Oliver Marshall](https://www.youtube.com/@clientflowgrowth) | unknown | 2,630 | slow (1) | unknown | 12 | unknown | unknown | unknown | uploads with gaps; format is a guess |
| 27 | [Patrick Dang](https://www.youtube.com/@patrickdang) | independent | 443,000 | weekly (4) | 721 | 48 | mostly older | 21% | 50,000 | mostly off GTM |
| 28 | [Patrick Spychalski (The Kiln)](https://www.youtube.com/@Patrick-TheKiln) | agency | 680 | slow (1) | 4 | up to 4 | mostly recent | 100% | 4,800 | very small catalog |
| 29 | [Remo Duzkale](https://www.youtube.com/@RemoDuzkale) | agency | unknown | unknown | unknown | unknown | unknown | unknown | unknown | format is a guess |
| 30 | [Sabo Nagy](https://www.youtube.com/@sabonagy) | independent | 2,200 | weekly (7) | 384 | 84 | mostly older | 91% | 600 |  |
| 31 | [SalesCaptain](https://www.youtube.com/@SalesCaptain) | agency | unknown | unknown | unknown | unknown | unknown | unknown | unknown | format is a guess |
| 32 | [Shivam Gupta - Cold Email & B2B Strategy](https://www.youtube.com/@shivamguptab2b) | agency | 5,280 | weekly (5) | 239 | 60 | mixed | 63% | 150 |  |
| 33 | [Taylor Haren](https://www.youtube.com/@TaylorAHaren) | agency | 6,480 | slow (1) | 144 | 12 | mostly older | 94% | 8,000 |  |
| 34 | [Tim Yakubson](https://www.youtube.com/@Tim-Yakubson) | independent | 4,680 | weekly (4) | 254 | 48 | mostly older | 87% | 1,100 |  |
| 35 | [Tim Yakubson Unfiltered](https://www.youtube.com/@TimYakubsonUnfiltered) | independent | 857 | weekly (4) | 23 | 23 | mostly recent | 100% | 300 |  |
| 36 | [Xavier Caffrey GTM](https://www.youtube.com/@XaviercaffreyGTM) | agency | 1,470 | weekly (4) | 81 | unknown | uneven, gap April to September | 68% | 280 |  |

### Company channel (17)

| # | Channel | Role | Subscribers | Pace (last 30 days) | Videos in total | Past year, rough | Catalog | GTM share | Usual views | Flags |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [Artisan](https://www.youtube.com/@GetArtisanAI) | company | unknown | unknown | unknown | unknown | unknown | unknown | unknown | format is a guess |
| 2 | [Cargo - GTM Engineering](https://www.youtube.com/@cargohq) | company | 396 | slow (2) | 65 | 24 | mixed | 92% | 80 |  |
| 3 | [Common Room (by Zoom)](https://www.youtube.com/@CommonRoomHQ) | company | 1,010 | slow (1) | 213 | 12 | mostly older | 70% | 100 |  |
| 4 | [Deepline (Jai Toor)](https://www.youtube.com/@deepline-gtm) | company | 687 | slow (1) | 67 | 12 | mostly older | 97% | 210 |  |
| 5 | [FullEnrich](https://www.youtube.com/@FullEnrich) | company | unknown | quiet | unknown | unknown | quiet 3 months | unknown | unknown | last upload about 3 months ago; format is a guess |
| 6 | [Glencoco](https://www.youtube.com/@goglencoco) | company | 34,900 | slow (1) | 304 | 12 | mostly older | 49% | 15,000 |  |
| 7 | [HeyReach](https://www.youtube.com/@heyreach) | company | 4,020 | weekly (4) | 288 | 48 | mostly older | 69% | 600 |  |
| 8 | [Instantly](https://www.youtube.com/@InstantlyAI) | company | 82,800 | high (8) | 1,600 | 96 | mostly older | 75% | 1,800 |  |
| 9 | [Kidous Mahteme (Inframail)](https://www.youtube.com/@kidousandaman) | company | 1,730 | unknown | unknown | unknown | unknown | unknown | unknown | format is a guess |
| 10 | [RevPartners - RevOps + GTM Engineering on HubSpot](https://www.youtube.com/@revpartners) | company | 1,160 | quiet (0) | unknown | unknown | quiet 2 months | unknown | unknown |  |
| 11 | [Richard Illingworth](https://www.youtube.com/@RichardCIllingworth) | company | 233 | quiet (0) | 14 | up to 14 | quiet 5 months | 100% | 10,000 | very small catalog |
| 12 | [Salesforge](https://www.youtube.com/@salesforge) | company | 4,300 | high (13) | 1,000 | 156 | mostly older | 70% | 80 |  |
| 13 | [SCULPT by Clay](https://www.youtube.com/@SCULPTbyClay) | company | 869 | quiet (0) | 17 | up to 17 | quiet 2 months | 94% | 410 | very small catalog |
| 14 | [Smartlead](https://www.youtube.com/@smartleadai) | company | 34,800 | weekly (6) | 630 | 72 | mostly older | 71% | 420 |  |
| 15 | [Unify](https://www.youtube.com/@Unifygtm) | company | 483 | quiet (0) | 193 | unknown | quiet 2 months | 78% | 250 |  |
| 16 | [Wiza](https://www.youtube.com/@wizacom) | company | 3,710 | slow (3) | 121 | 36 | mixed | 83% | 285 |  |
| 17 | [Xgrid](https://www.youtube.com/@xgrid) | company | 1,290 | weekly (5) | 1,200 | unknown | uneven, bursts of clips | 3% | 30 | mostly off GTM |

**One voice on several channels.** A voice is the person speaking, or the company when its staff speak about its product or method. One voice on two channels is not separate confirmation. Where it is unclear who someone speaks for, mark it unclear and do not count it as separate confirmation.

| Voice | Where |
|---|---|
| Tim Yakubson | Both Tim Yakubson channels, HeyReach, Smartlead |
| ColdIQ | Michel Lieben, Alex Vacca |
| Clay | SCULPT by Clay, and its staff as guests on focal and Xgrid. GTM Engineering & AI is sponsored by Clay |
| Pavilion | Pavilion and Topline make episodes together |
| Eric Nowoslawski | Eric Nowoslawski (own channel), The Signal, Nathan Lippi, Josh Dueck |

## 3. Which videos count as important

Views show that a title pulled people in, not that the information is good. So views choose only some of the videos, and the reading decides what a video was worth.

**Three filters for every channel**
1. **Past year:** published in the 365 days before the day the list is pulled. That day is then frozen. Older videos go on a separate list and are not pulled.
2. **Long form:** longer than 3 minutes and not a Short, the limit already in the `pick-videos` skill. Videos of 3 to 8 minutes are marked "short long-form" and counted apart, so the test shows whether they are worth it.
3. **On a GTM topic:** GTM engineering, outbound and cold email, Clay and other tools, Claude Code and AI for GTM, RevOps, or positioning. Unclear titles go on a separate list for a second look. They are not dropped.

**Three kinds of picks.** They sample different videos. They are not a ranking, and their results are reported apart.

| Kind | Rule |
|---|---|
| Standout | At least 1.5 times the channel's usual views |
| Average | Between 0.75 and 1.25 times usual, drawn at random |
| Gap | On the open topic with the fewest separate voices in the bank, views ignored. In the test: a topic not in the bank at all |

- "Usual" is the median views of the channel's on-topic long videos published closest in time, older ones included. Videos under 14 days old get no score, but can be gap picks.
- If a channel has no standout or no average, a gap pick takes that place.
- If no open topic is left for a gap pick, the place stays empty, and the file says which topics were looked at and why each was ruled out. A popular video or a closed topic never fills it.
- Every pick is saved with the list version, date, score, kind and reason. Random draws are made by a script, and its seed is saved so the draw can be repeated.

| Format | How the videos are picked |
|---|---|
| One person | One standout and one average first, gap picks after that |
| Podcast or show | By guest and topic. Prefer guests who have done the work they talk about. Others qualify with research, decisions they made or evidence. Write down which it is. A guest is used once per topic across all shows. Views only break a tie |
| Company channel | Teaching only: builds, teardowns, workshops, customer methods. No launches, feature demos, customer adverts or "alternatives ranked" videos. One of 3 to 8 minutes counts only if it teaches one whole thing. Views only break a tie |

| Special case | What happens |
|---|---|
| Fewer than 8 videos with a score | Pick by topic. If only 1 or 2 past-year videos are left, take them |
| 8 to 21 | Scored, but older videos may look better. The list says so |
| Mostly off GTM | "Usual" comes from the GTM videos only |
| Clips and full episode, or the same recording twice | Keep the full one, once |
| Jayden Leilua | Three videos are already in the bank and count toward the 5 |
| Nothing left | The channel stays on the list, marked "nothing to analyze" |

## 4. New, repeated or important

**What gets counted.** Each script is condensed into short lines in Claude's own words, as in the first test. The points come from those lines. One point is a claim, an example or a tool that could be true, false or useful by itself. It keeps its speaker and the minute in the video. Spoken words are not copied. Matching and labeling run on Opus 5.5, the model Rahul fixed for script analysis.

**A. Find possible matches.** For each point, a script brings up at most 45 groups from the bank:
- the 15 closest by words in the whole bank, rare words weighing more
- the 15 closest under the same topic
- the 5 closest under each of the 3 nearest linked topics

The limit stays 45 however big the bank gets. I tried it on the 37 known matches between different videos in the bank ([search-test.py](search-test.py)):

| Search | Found | Groups read per point |
|---|---|---|
| 15 closest by words only | 33 of 37 | 15 |
| This search | 37 of 37 | 24 on average, 34 at most |
| This search, with 325 other notes mixed into the bank | 37 of 37 | 26 on average, 35 at most |

This is an easy case. Today no topic holds more than 17 points, so the search sees almost the whole topic. When a topic holds hundreds, matches in different words will be missed. That is what check 3 in the test measures.

**B. Choose a label.** Claude compares meaning and situation, and writes down the group and the reason.

| Label | Meaning | Example from the bank |
|---|---|---|
| Repeat | Same point. You would do nothing differently after hearing it again | "Warm every inbox for 2 weeks", in two videos |
| Adds detail | Same point, plus a number, step, example, limit or condition that helps you do it. A step of a method already in the bank is always this. A reason that changes nothing you would do is a repeat | "Send 1,000 emails a day per offer" becomes "an offer needs at least 1,000 sends to be judged" |
| Disagrees | Different answer to the same decision, in a similar situation. If the situation explains it, it is "adds detail" with the condition written down | "This process gives winning copy every time" against "nobody knows in advance what works" |
| New | Nothing in the bank says it. Unconfirmed until the end of the round | "1,000 emails a day needs about 5,000 prospects a week" |

**C. Group it.** Repeats share a group. "Adds detail" and "disagrees" open a new group, linked to the old one, and also count as a voice for the old one if they agree with it. At the end of a round each topic is read once from top to bottom and doubles are merged. Then two figures are counted:
- **New this round:** groups that were not in the bank when the round began, including those that add detail or disagree. A group that several channels bring counts once, shared between them. This decides whether a channel goes on.
- **Only this voice:** groups no other voice gives. This says in the final report what a channel is worth.

**D. Is it important?** Only when all three answers are yes. Important means useful and backed up in the source. It does not mean true.

1. **Task.** Is it about one of these ten jobs? Write down which: choosing the market and buyers, building and checking lists, finding signals or pains, offer and positioning, setting up sending and tools, writing messages, handling replies and calls, automating with AI or code, running the CRM and sales data (RevOps), testing and measuring results.
2. **Use.** Does it say what to do, choose, expect or avoid in that job?
3. **Backing.** Does it have at least one of these?
   - Shown: the steps, text, prompt, settings or worked example someone needs to repeat it. One bare instruction is not enough
   - Measured: a number the speaker counted or worked out, with what it counts, such as per inbox, per week or out of how many. Forecasts and figures of speech do not count
   - Said by 3 or more separate voices
   - Disagrees, with a reason, with something 3 or more separate voices say

Naming a tool, a credential, a sales pitch or a remark about the video is never enough. If the speaker earns money from it, only "shown" or "measured" counts.

| Point from the first three videos | Important? | Why |
|---|---|---|
| Test 500 emails a day per offer for two days, because an offer needs at least 1,000 sends to be judged | Yes | Testing. Shown |
| 1,000 a day over five sending days needs about 5,000 prospects a week | Yes | Building lists. Measured |
| Answer within 3 to 5 minutes, qualify, then book the call | Yes | Handling replies. Shown |
| Replying within 1 to 5 minutes raises the booking rate by 80 percent. No source given | No | A number, but not of what or against what |
| Only the market decides which script is good, so test scripts | Not yet | Nothing backs it until 3 voices say it |
| Over 2 million emails sent and thousands of sales calls booked | No | A credential |

**What the first try showed.** Two readers, both Claude, labeled the 124 points from three videos by one creator ([repeat-test.csv](repeat-test.csv)).
- From the second video on, about half the points were repeats. Reading in another order moved one video from 50% to 93% new, which is why the figures above are counted from groups.
- On 112 points the readers agreed on important or not for 110, on repeat or not for 106, and on all four labels for 93. Of 44 pairs that either put together, both did so for 32.
- The wording was made stricter afterwards, so these figures do not prove the present rules. Only new scripts can.

## 5. When a channel stops

A channel starts with 2 videos. After that it gets one more at a time, up to 5, while it still brings enough points that are both important and new this round.

"Enough" is set after the test, from real figures. For every video the test reports the number of important new groups, their share of all points, the time used, and the change from the channel's video before it. Counts always stand beside percentages, because a script split into small pieces gives a different share.

A topic is closed for gap picks when it has 3 or more separate voices and stops giving important new points. Its points are still matched and counted.

**Size.** 2 to 5 videos per channel means 134 to 335 videos, about 59 to 147 hours, or 80 to 200 times the first test. This assumes 20 minutes for a normal video and 50 for a podcast. The list gives the real lengths.

## 6. Steps and the test

All files go in `Work/content-creation/idea-bank/youtube-analysis/`.

| Step | What happens | Where | Output | Rahul's yes |
|---|---|---|---|---|
| 1. List | Title, date, views and length of every video on each channel's Videos and Live tabs. The exact date is read for videos near the one-year line | vicky | `video-list.csv` | **Given** |
| 2. Pick | Settle formats, filter, make the test picks. A second reader checks 20 rejected titles. Descriptions, for unclear titles and for guests, are read on vicky | cloud, vicky | `picks-test.csv`, `picks-unclear.csv`, `older-videos.csv` | Needed for descriptions, and for the picks |
| 3a. Test, first 10 videos | One per channel. Measure the use of the Claude limits, for reading, matching, checking and emotional analysis apart. The last is run on 2 scripts | vicky | `condensed/`, `points.jsonl`, `usage.csv`, `captions-index.csv` | Needed for captions of the 30 |
| 3b. Test, other 20 | Then all checks | vicky | `test-report.md` | Needed to go on after 3a |
| 4. Rounds | First 2 videos per channel, then one at a time | cloud picks, vicky reads | `picks-round-NN.csv`, `points.jsonl`, `topic-map.json` | Needed before each round's captions |
| 5. Report | What each channel gave, what is repeated, where they disagree, which topics are thin | cloud | `final-report.md` | |

**Emotional analysis.** Rahul's rule is every script, line by line, no sampling, on Opus 5.5. It runs as its own job with the `sentiment-analysis` skill and all its outputs, so it does not hold up the rest. At 5 videos per channel it is about 115,000 lines, against 571 in the first test.

**Passing files.** Every step pushes its output before the next one starts, and the next one starts from a fresh pull. If a local file differs from the repo, it stops. `run-log.csv` records the date, machine, commit read, files in and files out. While the repo is public, captions and scripts stay on vicky, and `captions-index.csv` holds a fingerprint of each so a missing or changed one shows up. `points.jsonl` is the working bank, and `topic-map.json`, one folder up, is built from it.

**The 10 test channels.** 3 videos each: one standout, one average, one gap. For podcasts and companies all three are picked by topic, one of them an ordinary episode. They count toward the 5.

| Channel | Why it is in the test |
|---|---|
| Eric Nowoslawski | Big, deep, and also a guest elsewhere |
| Hlib Storchak | Small, close to Rahul's own system |
| Tim Yakubson | Long tool courses |
| Christian Bonnier | Copy and offers |
| Cody Schneider | Mostly off GTM |
| The Signal | One pick is the episode with Eric, so repeats should be found |
| Exit Five | Positioning, which few others cover |
| RevOps Co-op | RevOps, with very low views |
| Deepline | Company, but real builds |
| Smartlead | Large catalog, low views, promotion mixed in |

**The checks.** Each is reported by itself, with the points behind it. The marks are starting numbers. The test can show that the method works or where it breaks. It cannot prove that it works the same on all 67 channels.

| # | Check | Mark |
|---|---|---|
| 1 | Captions cover at least 95% of the video | 27 of 30, and YouTube does not block vicky |
| 2 | Rahul sorts 30 pairs into same or not the same, without seeing Claude's answer. Half are pairs the two readers disagreed on | 27 of 30 |
| 3 | A second reader compares **every** group marked new with the whole bank | At least 95% are really new. Also report how many matches the 45-group search missed |
| 4 | A point means what is said at that minute in the captions | 19 of 20 |
| 5 | Grouping 10 videos again in the opposite order gives the same groups | Of all pairs either pass put together, 75% are together in both |
| 6 | Late videos still bring something | In the last 10 videos, at least 20% of points are important and new |
| 7 | Two readers condense and split the same 3 scripts, each alone. A third matches their points by meaning | Each finds 80% of the other's points, and the counts are within 20% |
| 8 | On the points both found, with the same bank and order, they agree | 80% on the label, 90% on important |

- Check 3 is the most expensive. 30 videos may give more than 1,000 new groups, each compared with the whole bank. Its cost is measured on the first 10 videos, and if it is too high Rahul decides whether the other 20 are checked in full or by sample.
- The cost is not a check. It is a report after 3a, and Rahul decides from it.
- If a check fails, the report says which rule broke and how it was changed, and the check is run again on material not used the first time. That proves only the changed part.

## 7. To build

| Piece | What is missing | Needed for |
|---|---|---|
| List script | Channel list without captions or video | Step 1 |
| `pick-videos` | Date limit, topic filter, "usual" from GTM videos only, random average pick, podcast and company rules, 3 to 8 minute mark | Step 2 |
| `scripts/ingest-video.sh` | Captions only, one original English track per video (`en-orig`), with pauses. A second track got error 429 in the first test | Step 3 |
| `condense` | A minute on every line, output to this plan's folder | Step 3 |
| `topic-map` | New fields, the 45-group search and the merge at the end of a round | Step 3 |

No logins, cookies, paid tools or video files. Cloud sessions cannot reach youtube.com, so all pulling runs on vicky, Rahul's Linux computer.

## 8. Weak spots

| Weak spot | What the plan does |
|---|---|
| It may be too much to read | Measured after 10 videos, before going on |
| Everything rests on Claude deciding what is "the same" | Checks 2, 3, 5 and 8 |
| Titles hide the topic | The unclear list, and 20 rejected titles checked again |
| Creators copy each other, and many sell what they teach | "5 voices say this", never "this is true". When a speaker names where an idea came from, both count as one voice |
| Captions miss what is only on screen, and get names and numbers wrong | Mark it "shown on screen" or "number not checked" |
| The bank holds only other people's ideas | Out of scope here. It needs a layer for Rahul's own work before any post is written |

## 9. Open for Rahul

**Before captions are pulled**
1. **Where do scripts and the bank live?** His first message said the idea bank "will not be visible to anyone online", but it is in the public repo now. As today: scripts on vicky, bank public. Or both in a second, private repo connected to ChatGPT, and then cloud sessions can do the reading.
2. **The 30 test videos,** once they are picked.

**After the test**
1. How much new information is enough for a channel to go on, and when a topic is closed. My starting idea: under 5% stops, over 15% goes on, one more video in between. On the first three videos that would not have stopped a channel that repeats itself about half the time, so it may be too soft.
2. Whether new groups are checked in full or by sample in the later rounds.
3. Whether 3 to 8 minute videos stay in.
4. Whether standouts are worth picking at all.
5. Emotional analysis on every script, as his rule says, or only on some.
6. Any exception to the past-year rule. Nathan Lippi and two or three focal episodes are the only strong cases. Until then: none.
