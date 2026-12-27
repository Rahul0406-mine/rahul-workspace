# Apify tutorial: scraping leads in 2026 (condensed)

Source: Alex Vacca (ColdIQ co-founder), YouTube, 2026-02-14, 13:20. https://www.youtube.com/watch?v=Ouq5ayjDmmI
What it is: a beginner walkthrough of Apify for building lead and research lists, with three use cases for agencies and B2B businesses.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Main claim: Apify pulls data from almost any website automatically. [00:00:00]
- Platforms named: Google Maps, LinkedIn, Instagram, TikTok and YouTube. [00:00:08]
- Basic idea: choose a platform, say what to look for, get a spreadsheet to export. [00:00:08]
- Claim: it returns hundreds or thousands of results in minutes, replacing one-by-one copy and paste. [00:00:08]
- Data types named: names, emails, phone numbers, websites, follower counts and engagement figures. [00:00:08]
- Claim: any data that exists on a platform can be extracted. [00:00:08]
- Claim: competitor research stops taking hours. [00:00:08, 00:00:37]
- Claim: it surfaces leads a manual search would never find. [00:00:37]
- Three use cases: local businesses from Google Maps, B2B leads from LinkedIn, creator and brand research from Instagram, TikTok and YouTube. [00:00:37]
- Closing summary: pick an actor for the platform, add inputs, run, filter, export. [00:12:52]
- Recommended start: free plan, test the actors needed, upgrade once something works. [00:12:52]
- Closing advice: choose the use case that fits your agency and begin testing. [00:12:52]

## How Apify works
- Apify is a platform of ready-made scrapers, each called an actor. [00:01:06]
- The Apify store works like an app store for scrapers. [00:01:06]
- Each actor targets one platform; LinkedIn has many, and there are hundreds more beyond the five named. [00:01:06]
- Some actors are free and some are paid. [00:01:28]
- Paid actors are billed either by Apify or by community developers. [00:01:28]
- No coding is needed for any actor. [00:01:28]
- Every actor follows the same flow, so learning it once covers the whole platform. [00:01:38]
- Run time: from 30 seconds to several minutes, depending on data volume. [00:01:38]
- Export formats: CSV, Excel or JSON. [00:02:07]

Same flow for every actor:
1. Open the Apify store and pick the actor. [00:01:38]
2. Fill the required fields in the Input tab, usually keywords, URLs, locations or search settings. [00:01:38]
3. Click Start. [00:01:38]
4. Wait for the run to end. [00:01:38]
5. Open the Dataset tab to view the rows of results. [00:02:07]
6. Export. [00:02:07]

| Term | Meaning | Time |
|---|---|---|
| Actor | The scraper, built for one platform or task | 00:02:32 |
| Run | One execution of an actor, one extraction job | 00:02:32 |
| Dataset | The results table | 00:02:32 |
| Input | What the actor is told to look for: keywords, URLs, location, filters, settings | 00:02:32 |
| Output | The data the actor returns from the inputs | 00:02:58 |

## Choosing between actors
- The store often has several actors per platform; shown on screen are three Google Maps and five LinkedIn scrapers. [00:02:58]

| Check | Why | Time |
|---|---|---|
| Reviews and ratings | More reviews and higher ratings usually mean more reliable | 00:03:19 |
| Number of users | High usage usually means it works and is maintained | 00:03:19 |
| Documentation | Confirms the inputs needed and the data returned | 00:03:19 |
| Login needed | Some need session cookies pasted from the platform; the docs say | 00:03:19, 00:03:48 |
| Pricing | Some charge per result, others per run; match it to volume | 00:03:48 |

- Rule: spend about two minutes on these checks before any run, to save time and credits. [00:03:48]

## Which actors fit which agency

| Agency type | Actors | Use | Time |
|---|---|---|---|
| Lead gen for local businesses (restaurants, dentists, contractors, gyms) | Google Maps scraper | Main tool; a local list for any city in minutes | 00:03:48, 00:04:18 |
| B2B lead gen | LinkedIn scrapers | Founders, VPs, heads of marketing or any target title | 00:04:18 |
| Ad agency | Google Maps for local clients, LinkedIn for tech clients, Instagram or TikTok for research | Creatives, UGC trends, competitor ads | 00:04:18 |
| Content agency | Instagram Reels, TikTok and YouTube scrapers | What competitors post, what gets views, which formats work | 00:04:47 |
| Automation agency | Any actor | A step inside larger workflows | 00:04:47 |

- His own flow: scrape with Apify, push to Clay or a CRM, then start an outreach sequence in Instantly automatically. [00:04:47]

## Use case 1: local businesses from Google Maps
- For: lead gen agencies targeting local businesses, ad agencies with local clients, anyone needing businesses in one area. [00:04:47, 00:05:16]
- Actor: Google Maps Scraper; he picks the one by Compass as reliable and widely used. [00:05:16]

| Input | What to enter | Time |
|---|---|---|
| Search query | Business type, such as dentist, real estate agency, gym, roofing contractor | 00:05:16 |
| Location | A city, region or country, broad or narrow | 00:05:45 |
| Max results | 100 to 200 for a test, then scale up once it works | 00:05:45 |

- Run time: usually a few minutes. [00:05:45]
- Output per business: name, category, full address, phone, website, Google rating, review count, opening hours. [00:05:45]
- Email comes back only sometimes, when listed. [00:05:45, 00:06:14]

| Filter | Reason | Time |
|---|---|---|
| Has a website | When selling to businesses already online | 00:06:14 |
| No website | When selling website builds | 00:06:14 |
| 50 or more reviews | Usually an established business with revenue that can pay | 00:06:14 |
| 4 stars or above | Decent businesses to work with | 00:06:14 |
| Category | Removes off-target results | 00:06:14 |

- Example: query "dental clinic", location Miami, filter for website, over 50 reviews and over 4 stars, export the qualified list as CSV. [00:06:44]

## Use case 2: B2B leads from LinkedIn
- For: B2B lead gen agencies, outbound teams, anyone prospecting companies and decision makers. [00:07:02]
- Two routes, depending on whether profile URLs are already in hand. [00:07:02]

Route A, URLs already in hand:
- Source of URLs: a Sales Navigator export or a list from someone else. [00:07:02]
- Actor: a LinkedIn profile scraper, found by searching "LinkedIn profile" in the store. [00:07:02]
- Warning: some actors need LinkedIn session cookies, others need no login; read the description first. [00:07:02, 00:07:32]
- Input: paste the profile URLs, then click Start. [00:07:32]
- Output: full name and headline, present employer and role title, location, past positions, education, and skills. [00:07:32]
- Use: enough to qualify the lead and personalise outreach. [00:07:32]

Route B, no URLs yet:
- Actor: a LinkedIn search scraper, which runs a LinkedIn search and saves results to a spreadsheet. [00:07:32]

| Input | Example | Time |
|---|---|---|
| Job title or keywords | Founder, head of marketing, VP of sales | 00:08:01 |
| Location | Country, city or region | 00:08:01 |
| Industry | If the actor supports it | 00:08:01 |
| Company size | If available | 00:08:01 |

- Output: names, headlines, profile URLs, current companies. [00:08:01]
- For fuller data, feed those URLs into a profile scraper. [00:08:01]

| Filter | Question | Time |
|---|---|---|
| Job title | Decision maker (founder, CEO, VP, head of) or an individual contributor without buying power | 00:08:30 |
| Location | Inside the target region | 00:08:30 |
| Company fit | Right industry, size and stage | 00:08:30 |

- Example: US SaaS founders at 10 to 50 employee firms, 100 results, filtered to founder and CEO titles. [00:08:51]
- Rule: start with small, tightly targeted lists rather than scraping thousands at once. [00:08:51]
- Claim: 50 well-matched prospects beat 500 random names. [00:08:51]

## Use case 3: creator and brand research
- Purpose is research, not cold outreach lists. [00:09:20]
- Uses: finding creators to collaborate with, seeing which content works, spotting active brands in a niche, learning which formats get engagement. [00:09:20]
- For: content agencies doing competitor research, ad agencies looking for UGC patterns and creative ideas, anyone tracking what performs on social. [00:09:20]

Instagram:
- Actor: Instagram Reel Scraper. [00:09:52]
- Input: usernames, profile URLs or direct reel URLs. [00:09:52]
- Output: caption, hashtags, accounts mentioned, views, likes, comments, shares, video length. [00:09:52]
- Some actors also return transcripts. [00:09:52]
- Content agency use: see what competitors post and which reels and formats work or fail. [00:09:52]
- Ad agency use: find UGC patterns, working hooks and angles that get engagement. [00:09:52, 00:10:21]
- Claim: creative choices then rest on data instead of guesses. [00:10:21]

TikTok:
- Actor: TikTok Scraper by Clockworks. [00:10:21]
- Input: hashtags, keywords or usernames. [00:10:21]
- Output, user data: follower counts and bio. [00:10:21]
- Output, video figures: likes, shares, comments, views. [00:10:38]
- Output, video details: captions, hashtags, posting dates. [00:10:38]
- Use: search a client's industry hashtags to find creators posting and gaining traction. [00:10:38]
- Use: build a list of possible UGC creators or collaboration partners. [00:10:38]
- Use: see which content style works in the niche now. [00:10:38]

YouTube:
- Route A, known channels: a YouTube channel scraper with channel URLs as input. [00:10:38]
- Route A output: every video with views, upload date, likes and comments. [00:10:38, 00:11:07]
- Route A use: deep competitor research on set channels. [00:11:07]
- Route B, new channels: a YouTube search results scraper with a niche keyword as input. [00:11:07]
- Route B output: videos and channels ranking for that keyword. [00:11:07]
- Route B use: finding creators not known before. [00:11:07]
- B2B angle: find creators who post on a topic and also sell services; they may need help with lead gen. [00:11:07]

## Limits
- Some scrapers need session cookies pasted from the platform; the actor docs explain how, and he says it is not hard. [00:11:37, 00:11:43]
- Platforms may briefly block requests when scraping is too heavy or too fast; start small and scale slowly. [00:11:43]
- Only public data can be scraped; private LinkedIn or Instagram profiles are out of reach. [00:11:43, 00:12:07]
- Actor quality varies a lot in speed and reliability, which is why reviews and usage matter. [00:12:07]

## Pricing
- Apify runs on credits; each run uses some. [00:12:07, 00:12:23]
- Credit use depends on data volume and run length. [00:12:23]
- A free plan gives a limited monthly credit amount, usually enough to test actors and run small jobs. [00:12:23]
- Paid plans give more credits and are needed for heavy scraping. [00:12:23]
- Pricing scales with usage. [00:12:23]
- Upside he names: the same credits can test many different scrapers. [00:12:23]
- Some actors add their own charge, per result or per run, on top of Apify credits, mostly community-built ones; check before running. [00:12:23, 00:12:52]

## Side topics
- The description sells a done-for-you RevOps build service through a Frontal link (go.frontal.so); the speaker gains from it. [description]
- The channel names him as ColdIQ co-founder; ColdIQ is not pitched in the video itself. [channel name]

## Left out
- Intro promise, sign-off and "let's get into it" lines: no information.
- Repeated flow recaps: merged into the six-step flow.
- Click-by-click screen directions: they only make sense on screen.
- Captions say "Epify", "AP5" and "Appify", written Apify.
- Captions say "follower accounts" and "followers cons", written follower counts.
- Captions say "Google Maps script", written Google Maps scraper.
- Captions say "hazard websites", written has a website.
- Captions say "add HR", written ad agencies.
- Captions say "outboard teams", written outbound teams.
- Captions say "call outreach", written cold outreach.
- Captions say "tick tock", written TikTok.
- Captions say "clockworks", written Clockworks.
- Captions say "Legion", written lead gen.
- Captions say "touch your list" after the CSV export; the meaning is unclear, so it is left out.
