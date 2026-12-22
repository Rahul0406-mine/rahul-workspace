# Plan: analyze the YouTube creators Rahul picked

2026-12-23, India time. Version 2, corrected after ChatGPT's first audit. This is a plan only. No video list, caption or video was pulled for it.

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

Rahul, Dec 22, still in force:

> ok build them but dont pull any yt videos yet

## 1. The plan in short

Everything outside the FIXED section is a proposal by Claude until Rahul agrees.

1. List every long video on the 67 channels: title, date, views, length. No scripts. Older videos are listed because they show what is usual, but only past-year videos can be picked.
2. Sort the channels into four types and pick videos with a rule that fits each type.
3. Test on 10 channels and 30 videos. Go on only if the test passes.
4. Then work in rounds, sized by the option Rahul picks in section 6. A channel that stops giving new, important information gets no more rounds.
5. Every point from every script is matched to the points already in the bank, so "repeated", "new" and "important" are counted, not felt.

The end goal is the idea bank: the foundation of GTM (go-to-market) and how its topics connect. It feeds Rahul's own videos and articles. So a point that many separate people repeat is not waste. It is probably part of the foundation.

## 2. The creators

67 channels, all from Rahul's table. The ones he marked "n" stay in his table and are not used here. The same list is in [creators.csv](creators.csv).

**How to read the tables**
- Figures were read on YouTube on Dec 22. GTM share and usual views are estimates. Nobody has watched the videos.
- Pace: high is 8 or more uploads in the last 30 days, weekly is 4 to 7, slow is 1 to 3, quiet is 0.
- "Past year, rough" is the last 30 days times 12, never more than the channel's total. It can include Shorts, and one busy month can mislead. Where that would clearly be wrong, the table says what is known instead.
- Catalog compares that figure with all videos on the channel. "Mostly recent" is 60% or more from the past year, "mostly older" is under 25%.
- GTM share is how much of the channel is about go-to-market work. "Mostly off GTM" is 25% or less.
- "Unknown" means the figure was not read. No figure is made up. Step 1 fills the gaps. The type of nine channels is a guess, and the tables say which.

| Type | Channels | What makes it different |
|---|---|---|
| Podcast or show | 14 | The guest brings the information, and the views often follow the guest |
| Single creator | 13 | One person teaches. Views compare fairly inside the channel |
| Agency owner | 23 | Also one person on camera, but sells the service the videos teach |
| Company channel | 17 | A company runs it. Product promotion is mixed with teaching, and views may be paid for |

Single creators and agency owners get the same picking rule. They are kept apart because an agency owner earns from the service the videos teach. A few channels are a mix, such as Alex Zartarian, who runs an agency but mostly records long interviews. Each has one type, the one that fits most of its videos.

### Podcast or show (14)

| # | Channel | Subscribers | Pace (last 30 days) | Videos in total | Past year, rough | Catalog | GTM share | Usual views | Flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [30 Minutes to President's Club](https://www.youtube.com/@30MPC) | 24,400 | weekly (7) | 1,000 | 84 | mostly older | 60% | 1,000 |  |
| 2 | [Alex Zartarian](https://www.youtube.com/@Alexzartarian) | 1,270 | slow (3) | 92 | 36 | mixed | 92% | 650 |  |
| 3 | [CS2 - GTM Ops](https://www.youtube.com/@cs2-gtmops) | 1,170 | quiet (0) | 648 | unknown | quiet 5 months | 77% | 100 |  |
| 4 | [Exit Five](https://www.youtube.com/@exitfivemedia) | 2,980 | high (25) | 589 | 300 | mixed | 51% | 165 |  |
| 5 | [focal (focal podcast)](https://www.youtube.com/@focalvc) | 589 | quiet (0) | 33 | few | mostly older | 18% | 200 | mostly off GTM |
| 6 | [GTM Engineer School](https://www.youtube.com/@gtm-engineer-school) | 693 | quiet (0) | 200 | unknown | quiet 3 months | 30% | 160 |  |
| 7 | [GTM Engineering & AI](https://www.youtube.com/@gtm_engineering_ai) | 488 | slow (1) | 7 | 7 | mostly recent | 86% | 550 | very small catalog |
| 8 | [GTMnow (GTMfund podcast)](https://www.youtube.com/@GTM_now) | 18,600 | slow (2) | 1,700 | 24 | mostly older | 53% | 1,100 |  |
| 9 | [Jason Bay (Outbound Squad)](https://www.youtube.com/@jasondbay) | 5,560 | weekly (5) | unknown | 60 | unknown | unknown | 400 |  |
| 10 | [Nathan Lippi - Bootprint + GTM Engineering](https://www.youtube.com/@nathanlippi) | 1,380 | slow (1) | 11 | 1 known | mostly older | 100% | 1,100 | very small catalog |
| 11 | [Pavilion](https://www.youtube.com/@JoinPavilion) | 2,260 | unknown | unknown | unknown | unknown | unknown | unknown | category is a guess |
| 12 | [RevOps Co-op](https://www.youtube.com/@revopscoop) | 1,070 | weekly (4) | 407 | 48 | mostly older | 86% | 55 |  |
| 13 | [The Signal (Brendan Short)](https://www.youtube.com/@TheSignal-club) | 374 | high (9) | 106 | 106 | mostly recent | 94% | 120 |  |
| 14 | [Topline (podcast)](https://www.youtube.com/@TOPLINE-Media) | 1,280 | weekly (4) | unknown | 48 | unknown | unknown | 600 |  |

### Single creator (13)

| # | Channel | Subscribers | Pace (last 30 days) | Videos in total | Past year, rough | Catalog | GTM share | Usual views | Flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [AVRAGE](https://www.youtube.com/@avrageyt) | 24 | quiet (0) | 5 | 5 | mostly recent | 20% | 900 | mostly off GTM; very small catalog |
| 2 | [Chris Bussing](https://www.youtube.com/@chris.bussing) | 8,450 | high (10) | 1,700 | 120 | mostly older | 24% | 450 | mostly off GTM |
| 3 | [Christian Bonnier](https://www.youtube.com/@Cbwritescopy) | 8,920 | slow (3) | 124 | 36 | mixed | 89% | 1,300 |  |
| 4 | [Cody Schneider](https://www.youtube.com/@codyschneiderx) | 32,400 | weekly (6) | 488 | unknown | uneven, gap April to August | 12% | 2,900 | mostly off GTM |
| 5 | [Connor Murray (Higher Levels)](https://www.youtube.com/@Connor-Murray) | 27,200 | weekly (5) | 599 | 60 | mostly older | 42% | 3,800 |  |
| 6 | [Leon Matschke](https://www.youtube.com/@leonmts) | 249 | high (10) | unknown | 120 | unknown | unknown | unknown | views about 50 to 300; category is a guess |
| 7 | [Michael Kyriakides (Prospectology)](https://www.youtube.com/@michaelkyriakidesprospectology) | 79 | unknown | unknown | unknown | unknown | unknown | unknown | category is a guess |
| 8 | [Nick Saraev](https://www.youtube.com/@nicksaraev) | 687,000 | high (8) | 379 | 96 | mixed | 7% | 150,000 | mostly off GTM |
| 9 | [Oliver Marshall](https://www.youtube.com/@clientflowgrowth) | 2,630 | slow (1) | unknown | 12 | unknown | unknown | unknown | uploads with gaps; category is a guess |
| 10 | [Patrick Dang](https://www.youtube.com/@patrickdang) | 443,000 | weekly (4) | 721 | 48 | mostly older | 21% | 50,000 | mostly off GTM |
| 11 | [Sabo Nagy](https://www.youtube.com/@sabonagy) | 2,200 | weekly (7) | 384 | 84 | mostly older | 91% | 600 |  |
| 12 | [Tim Yakubson](https://www.youtube.com/@Tim-Yakubson) | 4,680 | weekly (4) | 254 | 48 | mostly older | 87% | 1,100 |  |
| 13 | [Tim Yakubson Unfiltered](https://www.youtube.com/@TimYakubsonUnfiltered) | 857 | weekly (4) | 23 | 23 | mostly recent | 100% | 300 |  |

### Agency owner (23)

| # | Channel | Subscribers | Pace (last 30 days) | Videos in total | Past year, rough | Catalog | GTM share | Usual views | Flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [Aaron Shepherd (GrowthFlare)](https://www.youtube.com/@AaronxShepherd) | 6,050 | weekly (6) | 88 | 72 | mostly recent | 97% | 3,500 |  |
| 2 | [Alex Vacca (ColdIQ co-founder)](https://www.youtube.com/@AlexVacca) | 2,330 | slow (3) | 78 | 36 | mixed | 77% | 700 |  |
| 3 | [Atishay Jain - Hyperke Growth Partners](https://www.youtube.com/@atishay-jain-hyperke) | 1,140 | slow (3) | 324 | 36 | mostly older | 86% | 350 |  |
| 4 | [Christian Plascencia (coldemailchris, Pipeline.tech)](https://www.youtube.com/@coldemailchris) | 2,570 | weekly (4) | 74 | 48 | mostly recent | 95% | 550 |  |
| 5 | [David Walker-Dobson - GTM Engineer](https://www.youtube.com/@DavidWalkerDobson) | 1,280 | weekly (7) | 43 | 43 | mostly recent | 93% | 400 |  |
| 6 | [Eric Nowoslawski (Growth Engine X)](https://www.youtube.com/@ericnowoslawski) | 17,800 | weekly (5) | 312 | 60 | mostly older | 90% | 5,000 |  |
| 7 | [Hlib Storchak](https://www.youtube.com/@hlibstorchak) | 641 | weekly (5) | 119 | 60 | mixed | 92% | 150 |  |
| 8 | [Hoani Taylor](https://www.youtube.com/@HoaniCtaylor) | 6,560 | weekly (4) | 224 | 48 | mostly older | 67% | 1,200 |  |
| 9 | [Jayden Leilua (Velocityflow)](https://www.youtube.com/@JaydenLeilua1) | 839 | slow (3) | 163 | 36 | mostly older | 92% | 700 |  |
| 10 | [Jordan Platten](https://www.youtube.com/@JordanPlatten) | 400,000 | slow (2) | 1,200 | 24 | mostly older | 25% | 10,000 | mostly off GTM |
| 11 | [Josh Dueck (JKD Agency)](https://www.youtube.com/@JoshDueckBiz) | 3,700 | high (8) | 434 | 96 | mostly older | 58% | 1,000 |  |
| 12 | [Lead Gen Jay](https://www.youtube.com/@leadgenjay) | 92,600 | weekly (7) | 1,000 | 84 | mostly older | 60% | 5,500 |  |
| 13 | [Matt Lucero](https://www.youtube.com/@matthewlucero) | 20,000 | weekly (5) | 212 | 60 | mixed | 90% | 8,000 |  |
| 14 | [Michael Gardiner - B2B Strategies](https://www.youtube.com/@MichaelGardinerB2B) | 5,650 | slow (3) | 213 | 36 | mostly older | 85% | 430 |  |
| 15 | [Michael Saruggia](https://www.youtube.com/@michaelsaruggia) | 3,820 | slow (3) | 107 | 36 | mixed | 93% | 900 |  |
| 16 | [Michel Lieben (ColdIQ)](https://www.youtube.com/@MichLieben) | 3,600 | weekly (4) | 292 | 48 | mostly older | 86% | 600 |  |
| 17 | [Mitchell Keller](https://www.youtube.com/@MitchellKeller_) | 2,720 | quiet (0) | 98 | about 24 to 48 | quiet 1 month | 92% | 1,700 |  |
| 18 | [Patrick Spychalski (The Kiln)](https://www.youtube.com/@Patrick-TheKiln) | 680 | slow (1) | 4 | up to 4 | mostly recent | 100% | 4,800 | very small catalog |
| 19 | [Remo Duzkale](https://www.youtube.com/@RemoDuzkale) | unknown | unknown | unknown | unknown | unknown | unknown | unknown | category is a guess |
| 20 | [SalesCaptain](https://www.youtube.com/@SalesCaptain) | unknown | unknown | unknown | unknown | unknown | unknown | unknown | category is a guess |
| 21 | [Shivam Gupta - Cold Email & B2B Strategy](https://www.youtube.com/@shivamguptab2b) | 5,280 | weekly (5) | 239 | 60 | mixed | 63% | 150 |  |
| 22 | [Taylor Haren](https://www.youtube.com/@TaylorAHaren) | 6,480 | slow (1) | 144 | 12 | mostly older | 94% | 8,000 |  |
| 23 | [Xavier Caffrey GTM](https://www.youtube.com/@XaviercaffreyGTM) | 1,470 | weekly (4) | 81 | unknown | uneven, gap April to September | 68% | 280 |  |

### Company channel (17)

| # | Channel | Subscribers | Pace (last 30 days) | Videos in total | Past year, rough | Catalog | GTM share | Usual views | Flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | [Artisan](https://www.youtube.com/@GetArtisanAI) | unknown | unknown | unknown | unknown | unknown | unknown | unknown | category is a guess |
| 2 | [Cargo - GTM Engineering](https://www.youtube.com/@cargohq) | 396 | slow (2) | 65 | 24 | mixed | 92% | 80 |  |
| 3 | [Common Room (by Zoom)](https://www.youtube.com/@CommonRoomHQ) | 1,010 | slow (1) | 213 | 12 | mostly older | 70% | 100 |  |
| 4 | [Deepline (Jai Toor)](https://www.youtube.com/@deepline-gtm) | 687 | slow (1) | 67 | 12 | mostly older | 97% | 210 |  |
| 5 | [FullEnrich](https://www.youtube.com/@FullEnrich) | unknown | quiet | unknown | unknown | quiet 3 months | unknown | unknown | last upload about 3 months ago; category is a guess |
| 6 | [Glencoco](https://www.youtube.com/@goglencoco) | 34,900 | slow (1) | 304 | 12 | mostly older | 49% | 15,000 |  |
| 7 | [HeyReach](https://www.youtube.com/@heyreach) | 4,020 | weekly (4) | 288 | 48 | mostly older | 69% | 600 |  |
| 8 | [Instantly](https://www.youtube.com/@InstantlyAI) | 82,800 | high (8) | 1,600 | 96 | mostly older | 75% | 1,800 |  |
| 9 | [Kidous Mahteme (Inframail)](https://www.youtube.com/@kidousandaman) | 1,730 | unknown | unknown | unknown | unknown | unknown | unknown | category is a guess |
| 10 | [RevPartners - RevOps + GTM Engineering on HubSpot](https://www.youtube.com/@revpartners) | 1,160 | quiet (0) | unknown | unknown | quiet 2 months | unknown | unknown |  |
| 11 | [Richard Illingworth](https://www.youtube.com/@RichardCIllingworth) | 233 | quiet (0) | 14 | up to 14 | quiet 5 months | 100% | 10,000 | very small catalog |
| 12 | [Salesforge](https://www.youtube.com/@salesforge) | 4,300 | high (13) | 1,000 | 156 | mostly older | 70% | 80 |  |
| 13 | [SCULPT by Clay](https://www.youtube.com/@SCULPTbyClay) | 869 | quiet (0) | 17 | up to 17 | quiet 2 months | 94% | 410 | very small catalog |
| 14 | [Smartlead](https://www.youtube.com/@smartleadai) | 34,800 | weekly (6) | 630 | 72 | mostly older | 71% | 420 |  |
| 15 | [Unify](https://www.youtube.com/@Unifygtm) | 483 | quiet (0) | 193 | unknown | quiet 2 months | 78% | 250 |  |
| 16 | [Wiza](https://www.youtube.com/@wizacom) | 3,710 | slow (3) | 121 | 36 | mixed | 83% | 285 |  |
| 17 | [Xgrid](https://www.youtube.com/@xgrid) | 1,290 | weekly (5) | 1,200 | unknown | uneven, bursts of clips | 3% | 30 | mostly off GTM |

### What the tables show

- **Six channels have almost no figures:** Artisan, Inframail, Michael Kyriakides, Pavilion, Remo Duzkale and SalesCaptain. FullEnrich, Leon Matschke and Oliver Marshall have only a few. The type of all nine is a guess.
- **Eight channels are mostly off GTM:** AVRAGE, Chris Bussing, Cody Schneider, focal, Jordan Platten, Nick Saraev, Patrick Dang and Xgrid.
- **Ten channels are quiet.** They uploaded nothing in the last 30 days, or in FullEnrich's case for about 3 months.
- **The one-year rule removes most of two good archives.** Nathan Lippi has 11 deep interviews, but posted only one after a gap of about a year. The best focal episodes are about a year old. The rule stands; see question 5 in section 10.
- **Some voices appear on several channels.** A voice is the person speaking, or the company when its staff speak for it. A guest is one voice across all channels: the company's when they work there and speak about its product or method, otherwise their own. A sponsor is noted as commercial interest and does not make the channel its voice. One voice on two channels is not separate confirmation:

| Shared voice | Where |
|---|---|
| Tim Yakubson | Both Tim Yakubson channels, HeyReach, Smartlead |
| ColdIQ | Michel Lieben, Alex Vacca |
| Clay | SCULPT by Clay, and its staff as guests on focal and Xgrid. GTM Engineering & AI is sponsored by Clay |
| Pavilion | Pavilion and Topline make episodes together |
| Eric Nowoslawski | Eric Nowoslawski (own channel), The Signal, Nathan Lippi, Josh Dueck |

## 3. Which videos count as important

Views show that a title and topic pulled people in. They do not show that the information is good. So views choose only some of the videos, and the reading decides whether a video was worth it.

**First, three filters for every channel**
1. Published in the 365 days before the day the list is pulled. That day is then frozen.
2. Long form: longer than 3 minutes and not a Short. This is the limit already in the `pick-videos` skill.
3. On a GTM topic: GTM engineering, outbound and cold email, Clay and other tools, Claude Code and AI for GTM, RevOps, or positioning. Read from the title, and from the description when the title is unclear. Unclear videos go on a separate list for a second look. They are not dropped.

**Then, three kinds of picks**

| Kind | Rule | Why |
|---|---|---|
| Standout | At least 1.5 times the channel's usual views | Shows what people wanted to know |
| Average | Between 0.75 and 1.25 times usual, drawn at random | Shows whether standouts really hold more information |
| Gap | On a topic that has not met the topic stop in section 5, fewest separate voices first, views ignored. In the test: a topic not in the bank at all | Fills the holes that popular videos leave |

"Usual views" is the median of the channel's on-topic long videos published closest in time, as `pick-videos` does now. Videos younger than 14 days get no score, though they can be gap picks. Videos older than a year go on a separate list for Rahul and are not pulled.

Every pick is written down with its list version, date, score, kind and reason. Random draws are made by a script, and the file keeps the seed (the number that lets anyone repeat the draw).

A video is **usable** for this when it is long, on topic, at least 14 days old, and has views and a date, whatever its age. If a channel has no standout or no average, a gap pick takes that place.

**The rule per type**

| Type | How the videos are picked |
|---|---|
| Single creator, agency owner | One standout and one average first, gap picks after that |
| Podcast or show | By guest and topic. Prefer guests who have done the work they talk about. Others qualify when they bring research, decisions they made or evidence. Write down which one it is: did it, decided it, studied it, or opinion only. A guest is used once per topic across all shows. Views only break a tie |
| Company channel | Teaching only: builds, teardowns, workshops, customer methods. No launches, feature demos, customer adverts or "alternatives ranked" videos. Views only break a tie |

**Special cases, whatever the type**

| Case | What happens |
|---|---|
| Fewer than 8 usable videos | No view score. Pick by topic. If only 1 or 2 past-year videos are left, take them |
| 8 to 21 usable videos | Scored, but each is compared with all the others, so older videos may look better. The list says so |
| Mostly off GTM | "Usual" is worked out from the GTM videos only, so general AI hits do not set the bar. At most 2 videos, apart from the test |
| Company that only covers its own product | First round only |
| Clips and full episode | Keep the full episode, drop its clips |
| Same recording on two channels | Keep one |
| Jayden Leilua | Three videos are already in the bank, so round 1 for this channel is done, and they count toward its limit |
| Nothing left after the filters | The channel stays on the list, marked "nothing to analyze" |

## 4. New, repeated or important

**What gets counted.** One point is one thing a speaker says that could be true, false or useful by itself: a claim, an example or a tool. This is the item the `topic-map` skill already makes. As in the first test, each script is first condensed into short lines in Claude's own words, and the points come from those lines. Each point keeps its speaker, its line and the minute in the video. The spoken words are not copied.

**Step A: match it.** Each point is compared with what the bank already holds, in two ways:
1. By words: a script finds the 15 points with the most similar words, weighing rare words more.
2. By topic: every group under the same topic, plus the 15 closest by words under each linked topic. One point per group is read, not every repeat.

Claude reads both sets and compares meaning, situation and what the speaker wants done, then chooses one label. This search only finds candidates. Finding none does not prove the point is new. So "new" stays **unconfirmed** until the end of the round, when two things happen:
- Each topic is read from top to bottom once, and points that say the same thing are merged.
- A second reader takes 40 random points still marked new and searches the whole bank. If more than 4 are not new, every new point of that round is checked.

Only then are the figures counted and the stop rule used. For each point the file keeps the candidates, the group chosen and the reason.

I tested the word search on the bank as it is. My labels hold 37 matches between different videos. The 15 closest by words missed 4 of the 37, among only about 100 points. Words alone would miss more in a big bank. Reading every point under the same and linked topics found all 37. But for each video that meant reading 91% to 100% of the bank, so it proves nothing and could not be kept up. The narrower topic search above has not been tested.

| Label | Meaning | Example from the bank |
|---|---|---|
| Repeat | Same point. You would do nothing differently after hearing it again | "Warm every inbox for 2 weeks", in two videos |
| Adds detail | Same point, plus a number, step, example, limit or condition that helps you do it. A step of a method already in the bank is always this. A reason that changes nothing you would do is a repeat | "Send 1,000 emails a day per offer" becomes "an offer needs at least 1,000 sends to be judged" |
| Disagrees | Same question, different answer, in a similar situation. It must matter for the same decision | "This process gives winning copy every time" against "nobody knows in advance what works" |
| New | No point in the bank says it | "1,000 emails a day needs about 5,000 prospects a week" |

If two answers differ only because the situation differs, such as a small and a large sender, that is "adds detail" with the condition written down.

Matching and labeling run on Opus 5.5, the model Rahul fixed for script analysis, so results stay comparable.

**Step B: group it.** Points that say the same thing share one group. Only repeats share a group. "Adds detail" and "disagrees" open a new group, linked to the old one, and a voice that adds detail also counts as a voice for the old group.

Groups matter because "new" depends on what was read first, and a group does not. They give two figures:
- **New this round.** A point counts when its group was not in the bank before the round began. That covers points that are new, add detail or disagree. If several channels bring the same new point in one round, it counts once, shared equally between them. The stop rule uses this figure.
- **Only this voice.** Points that no other voice gives. The final report uses this figure to say what each channel is worth.

**Step C: is it important?** This is separate from new. A point is important only when all three answers are yes.

1. **Task.** Is it about one of these ten jobs? Write down which: choosing the market and buyers, building and checking lists, finding signals or pains, offer and positioning, setting up sending and tools, writing messages, handling replies and calls, automating with AI or code, running the CRM and sales data (RevOps), testing and measuring results. Tests of an offer or a script go under the last one.
2. **Use.** Does it say what to do, choose, expect or avoid in that job?
3. **Backing.** Does it have at least one of these?
   - Shown: the steps, text, prompt, settings or worked example someone needs to repeat it. One bare instruction is a rule, not shown
   - Measured: a number the speaker counted, or worked out from numbers given, together with what it counts, such as per inbox, per week or out of how many. Estimates, forecasts and figures of speech do not count
   - Said by 3 or more separate voices
   - Disagrees with something 3 or more separate voices say, and gives a reason or evidence

The first two kinds of backing are read from the point. The last two are counted by script from the groups, so a point can become important later.

Never important by itself: naming a tool, a credential, a sales pitch, or a remark about the video. If the speaker earns money from it, only "shown" or "measured" counts as backing.

| Point from the first three videos | Important? | Why |
|---|---|---|
| Test 500 emails a day per offer for two days, because an offer needs at least 1,000 sends to be judged | Yes | Job: testing and measuring. Shown |
| 1,000 a day over five sending days needs about 5,000 prospects a week | Yes | Job: building lists. Measured: worked out, with the count and the period |
| Answer within 3 to 5 minutes, qualify, then book the call | Yes | Job: handling replies. Steps someone can repeat |
| Replying within 1 to 5 minutes raises the booking rate by 80 percent. No source given | No | A number, but not of what or against what |
| Only the market decides which script is good, so test scripts | No, for now | Useful, but nothing backs it yet. It becomes important when 3 voices say it |
| Over 2 million emails sent and thousands of sales calls booked | No | A credential |
| Peeker AI for inboxes, shows account health | No | Names a tool the speaker gets paid for |

| | Important | Not important |
|---|---|---|
| **New, adds detail or disagrees** | What we are looking for | Kept, marked low |
| **Repeat** | Foundation: record how many separate voices say it | Count it and move on |

Many voices saying something does not prove it. Creators copy each other. When a speaker names where an idea came from, both count as one voice. The bank says "5 separate voices say this", never "this is true".

**What I tried already.** I read and labeled the 124 points already in the bank. They come from three videos by one creator, Jayden Leilua ([repeat-test.csv](repeat-test.csv)).

| Video | Points | New group when read in order A, B, C | When read in order C, B, A | Only in this video |
|---|---|---|---|---|
| A | 58 | 58 (100%) | 36 (62%) | 36 |
| B | 38 | 20 (53%) | 30 (79%) | 18 |
| C | 28 | 14 (50%) | 26 (93%) | 14 |

The columns count groups that are new, add detail or disagree. A group counts once per video. Two things follow. By the second video of the same creator, about half the points were repeats. And the order alone moved video C from 50% to 93%. The last column cannot move with the order once the groups are set. This covers three videos on one narrow subject, so it shows how the method behaves. It says nothing about the 67 channels.

**Do two readers agree?** A second reader, another Claude session that had not seen my labels, labeled the same points with this section's rules as they stood then. The rules contained examples for 12 of the 124 points, so those are left out here.

| Compared on 112 points | Agreement |
|---|---|
| Important or not | 110 (98%) |
| Repeat or not | 106 (95%) |
| All four labels | 93 (83%) |
| Pairs that either reader put in one group, over all 124 points | 32 of 44 (73%) |

Both readers called about 4 in 10 points important, so the rule neither passes nearly everything nor blocks nearly everything. Most disagreements were about "new" against "adds detail" for examples and steps, so I made the wording for those stricter afterwards. The new wording has not been tested. Both readers are the same kind of AI, and they were given ready-made points. Real scripts will be harder.

**How order is kept from deciding the result**
- Channels are read in a mixed order, drawn by script. The seed, the method, the order and the date are saved in the picks file.
- All videos in a round are compared with the bank as it stood when the round began, then with each other.
- In the test, the points from 10 videos are grouped a second time in the opposite order (check 5).

**How it is checked**

| Check | Who | Size |
|---|---|---|
| Same or not the same? | Rahul, without seeing Claude's answer | 30 pairs, half of them close calls |
| Was "new" really new? | A second reader searches the whole bank | 40 points marked new, in the test and again in every round |
| Is it important? | Two readers, apart from each other | Every point of 3 scripts |
| Is the point right? | A second reader compares it with the caption at that minute | 20 points |
| Same groups in the opposite order? | A second pass | The points from 10 videos |

## 5. When to stop

| Level | Stop when |
|---|---|
| Channel | In its latest 2 videos, under 5% of the points are both important and new this round, with points that add detail or disagree included. From 5% to 15% it gets one more video, once, inside its limit, and stops if the share over all 3 is under 10%. Above 15% it goes on |
| Topic | The same share is under 10% over at least 20 points on it, from 3 or more separate voices. After that, no gap picks go to the topic. Its points are still matched and counted |
| Everything | The same share is under 10% for a whole round |

A normal video should give about 55 points and a podcast about 140, so 10% of two videos is about 11 points or more. That is still rough, which is why the middle range gets one more video.

These are starting numbers with no evidence behind them yet. On my labels, the second and third Jayden videos score 21% and 18%, so this rule would not have stopped that channel although about half its points were repeats. It may be too soft. The test report shows the share for every video, from lowest to highest, and Rahul settles the numbers from that.

## 6. How many videos per channel (open, Rahul decides)

He is not sure about 5, so this is a choice to make after the audit. The sizes assume 20 minutes for a normal video and 50 for a podcast episode. The amounts of reading come from the first test: 44 minutes of video gave 124 points and 571 script lines.

| Option | Videos at most | Hours of video | Points | Compared with the first test | What it misses |
|---|---|---|---|---|---|
| A. 3 for every channel | 201 | 88 | 15,000 | 120 times | Deep channels are cut short, thin ones get the same share |
| B. 5 for every channel | 335 | 147 | 25,000 | 200 times | Spends most on repeats if channels are alike |
| C. Start with 2, then 2 more, then 1 more, only where it pays | 134 to 335 | 59 to 147 | 10,000 to 25,000 | 80 to 200 times | A channel with two weak picks may be dropped too early |
| D. 8 for every channel | 536 | 235 | 40,000 | 320 times | Little, but costs the most |

I suggest C, because the stop rule then sets the number and not a guess. The test still uses 3 per channel, whatever he chooses. For comparison, the 47 channels with enough figures upload about 2,700 videos a year by the rough count.

## 7. Steps, files and the test

All files go in `Work/content-creation/idea-bank/youtube-analysis/`.

| Step | What happens | Where | Output | Goes on when |
|---|---|---|---|---|
| 0 | ChatGPT audits this plan and Rahul decides the open points | ChatGPT, Rahul | Next version of `plan.md` | Rahul says yes, and lifts "dont pull" for lists |
| 1a | List titles, rough dates, views and lengths from each channel's Videos and Live tabs | vicky | `video-list.csv`, updated `creators.csv` | All 67 channels listed or marked as failed |
| 1b | Read the exact date and description of videos from about the last 13 months whose titles are not clearly off topic. The 10 test channels now, the others before round 1 | vicky | `video-details.csv` | Every video on that list is read or marked as failed |
| 2 | Filter, confirm the types, make the test picks. A second reader checks 20 rejected titles | cloud | `picks-test.csv`, `picks-unclear.csv`, `older-videos.csv` | Rahul okays the picks and lifts "dont pull" for captions |
| 3a | Test, first 10 videos, one per channel. Measure how much of the Claude limits they use. Also run the emotional analysis on 2 of them and measure it apart | vicky | `condensed/`, `points.jsonl`, `usage.csv`, `captions-index.csv` | The use is acceptable to Rahul |
| 3b | Test, other 20 videos, then all checks | vicky | `test-report.md` | The test passes, and Rahul settles the stop numbers |
| 3c | Emotional analysis, every script line by line | vicky | Tag files without the spoken words | Its own job, nothing waits for it |
| 4 | Before round 1, steps 1b and 2 for the other channels. Then each round: picks in the cloud, Rahul's yes for those captions, pulling and reading on vicky | both | `picks-round-NN.csv`, `points.jsonl`, `topic-map.json` | A stop rule or the limit ends it |
| 5 | Report: what each channel gave, what everyone repeats, where they disagree, which topics are thin | cloud | `final-report.md`, `channel-yield.csv` | Rahul has read it |

`points.jsonl` is the working bank, and `topic-map.json`, one folder up, is built from it. Before the test, the 124 points already there get the new fields. When the test passes, its points join the bank, and its 10 channels have done round 1. Their 3 videos count toward the channel's limit.

For check 8 the report lists the points both readers found, those only one found, where they split a point differently, and whether that changed a label. A second reader does the matching, not either of the two who split the scripts.

**Passing files between vicky and the cloud**
- Whoever finishes a step commits and pushes its output before the next step starts, wherever that runs.
- The next step starts with a fresh pull and reads the committed files. If a local file differs from the repo, it stops and says so. It never overwrites a newer version.
- `run-log.csv` gets one row per step: date, machine, commit it read, files in, files out.
- **What is pushed:** lists, picks, condensed scripts and points in Claude's own words with the minute, counts and reports.
- **What stays on vicky while the repo is public:** captions, scripts and anything holding the spoken words. For these, `captions-index.csv` is pushed with the video id, length, date and a fingerprint of each file, so a missing or changed script shows up.
- So every step that reads a script runs on vicky. If Rahul chooses a private repo (question 2 in section 10), scripts are pushed there and the reading moves to the cloud.

**The 10 test channels (proposed).** 3 videos each: one standout, one average, one gap. For podcasts and companies all three are picked by topic, and one is an ordinary episode as the comparison.

| Channel | Type | Why it is in the test |
|---|---|---|
| Eric Nowoslawski | Agency owner | Big, deep, and also a guest elsewhere |
| Hlib Storchak | Agency owner | Small, close to Rahul's own system |
| Tim Yakubson | Single creator | Long tool courses |
| Christian Bonnier | Single creator | Copy and offers |
| Cody Schneider | Single creator | Mostly off GTM |
| The Signal | Podcast or show | One pick is the episode with Eric, so repeats should be found |
| Exit Five | Podcast or show | Positioning, which few others cover |
| RevOps Co-op | Podcast or show | RevOps, with very low views |
| Deepline | Company channel | Company, but real builds |
| Smartlead | Company channel | Large catalog, low views, promotion mixed in |

**Pass or fail.** All nine must pass. The numbers are my proposals.

| # | Check | Pass |
|---|---|---|
| 1 | Captions arrive complete | For 27 of 30 videos they cover at least 95% of the length, and YouTube does not block vicky |
| 2 | Rahul agrees on same or not the same | 27 of 30 pairs |
| 3 | "New" was really new | 36 of 40 points |
| 4 | Points say what the captions say at that minute | 19 of 20 |
| 5 | Grouping again in the opposite order gives the same groups | Of all pairs that either pass put together, 75% are together in both |
| 6 | Late videos still bring something | In the last 10 videos of the mixed order, compared with the bank plus the first 20, at least 20% of points are both important and new |
| 7 | Measured use fits Rahul's Claude limits. Reading, matching and emotional analysis are shown apart, scaled up to the chosen option. Matching is scaled with the size of the bank too | Rahul says yes to the number |
| 8 | Two readers condense and split the same 3 scripts, each alone, and find the same points, matched by meaning | At least 80% of each reader's points are also found by the other, and the counts are within 20% |
| 9 | On the points both found, and starting from the same bank in the same order, the two readers agree | 80% for the label, 90% for important |

What happens on a fail:
- **1:** stop and tell Rahul.
- **2, 3, 5 or 9:** fix the label rules and label again.
- **4 or 8:** fix the rules for condensing and splitting, and do all test scripts again.
- **6:** stop. Rahul decides whether to go on with fewer channels.
- **7:** cut the limit or the channel list.

No fail needs new captions. After a fix, the check is run on scripts or points that were not used the first time.

The test also compares standouts with averages. There are only 5 of each from the single creators and agency owners, so nothing but a large difference would mean anything.

**The emotional analysis.** Rahul's rule is that every script is analyzed line by line on Opus 5.5, with no sampling. This plan keeps that rule but runs it as a separate job, step 3c, so it cannot hold up the information work. Under option B it is about 115,000 lines, against 571 in the first test. See question 3 in section 10.

## 8. What it takes to run

- **Pulling happens on vicky, Rahul's Linux computer.** Cloud sessions cannot reach youtube.com.
- **The list is cheap.** yt-dlp can list a channel without opening each video. In that mode dates are approximate and descriptions are missing. Step 1b reads those one video at a time, so it is slower and needs pauses. Not tested yet.
- **Captions only.** One original English track per video (`en-orig`), one at a time, with pauses. Asking for a second track got error 429, too many requests, in the first test.
- **No logins, cookies, paid tools or video files.**
- **Reading also happens on vicky for now.** Scripts are kept off the public repo because they are other people's words, so cloud sessions cannot read them. That works against Rahul's rule that vicky does the bare minimum. See question 2 in section 10.

**To build before the test**

| Piece | What is missing now |
|---|---|
| `scripts/ingest-video.sh` | A captions-only option, and a list-only option. Today it downloads the video too |
| `pick-videos` | Date limit, topic filter, "usual" from GTM videos only, random average pick, podcast and company rules |
| `condense` | A minute on every line, kept when repeats are merged, and output to this plan's folder |
| `topic-map` | Fields for group, label, important, job, backing, speaker, minute and "shown on screen", the two searches, and the merge pass |

## 9. Risks and weak spots

| Risk | Why it matters | What the plan does |
|---|---|---|
| Too much to read | Option B is about 200 times the first test, on Rahul's current Claude plan | Measure after 10 videos, then choose the size |
| Views reward titles, not knowledge | Small, deep channels can lose out | Average and gap picks. Results are judged by points, not views |
| Claude decides what is "the same" | Every count rests on it | Groups, hand checks, opposite-order reading |
| The bank gets big | At 10,000 points, repeats hide under other words | Two searches, a merge pass per topic, and 40 new points checked in every round. Matching costs more as the bank grows, so check 7 scales it with the bank |
| How finely a script is split changes the percentages | 40 tiny points and 20 full ones give different rates | One definition of a point. Checks 8 and 9 test it |
| Creators copy each other | Agreement can look like proof | Count separate voices and say "said by", never "true" |
| Titles hide the topic | Good videos are filtered out unseen | The unclear list. In the test, 20 rejected titles are checked again |
| Many creators sell what they teach | Claims lean toward their offer | The existing interest label, and a stricter test for important |
| Screen content is lost | Captions miss prompts and settings that are shown but not spoken | Mark "shown on screen". No fix without video |
| Auto captions get names and numbers wrong | A wrong number looks like a disagreement | Mark it "number not checked". Someone opens the video at that minute, without downloading it, before it counts as a disagreement |
| Ideas from others only | The bank could make Rahul a summarizer | Out of scope here. It needs a layer for his own work before any post is written |

## 10. Questions for Rahul

1. **How many videos per channel?** Options A to D in section 6. He decides after talking with ChatGPT.
2. **Where do the scripts and the bank live?** The repo is public so ChatGPT can read it. But his first message said the idea bank "will not be visible to anyone online", and `topic-map.md` is online now. Options: keep scripts on vicky and the bank public, as today; or put both in a second, private repo connected to ChatGPT. The second also lets cloud sessions do the reading.
3. **Emotional analysis on every script, or only some?** Every script is his current rule. Only the videos he may copy the style from would cut most of that work.
4. **When may the lists and captions be pulled?** The list first, then captions for the 30 test videos, then captions for each round. Each needs his yes.
5. **Any exception to the past-year rule?** Nathan Lippi and two or three focal episodes are the only strong cases. Default: no exception.

## 11. Questions for ChatGPT

Attack the approach. For each, say what would go wrong and give the exact replacement text.

1. Is the choice of standout, average and gap picks a good way to find information, or does it still follow popularity? What would you use instead, with only titles, dates, views and lengths?
2. Which option in section 6 gives the most new information for the least reading? Is there a better one, such as a limit in minutes instead of videos, or fewer channels?
3. Can the four labels be applied the same way by two people? `repeat-test.csv` now holds two readers' labels. Find points where you would choose differently from both.
4. Are "new this round" and "only this voice" really free of reading order? Where do they break?
5. Is "important" now defined well enough that two readers agree, or will too much or too little pass?
6. Is the stop rule sound (under 5% stops, 5% to 15% gets one more video, then 10% over three), given about 110 points in two videos? It would not have stopped Jayden. What would you use?
7. Can 10 channels and 30 videos show what the nine checks claim? Which check is too easy, too hard or impossible to measure?
8. Are the types right, and is any channel in the wrong one? Should agency owners be a separate type?
9. Is 3 minutes the right line for long form, or do 3 to 8 minute company clips fill the list with thin videos?
10. What is missing that would make this fail in real use?
