# Video scripts for the Notion database

One Notion database holds every video script we have: 271 videos on Dec 30, 2026. The CSV files with the full scripts are not in this repo, because it is public. They are in the project's private files under `content/notion-scripts-2026-12-30/`.

## FIXED (only Rahul changes this section)

- "i wnat the video title, posted date, full raw scrtipt which is formated in md format and then the condensed version of that script." (Rahul, Dec 30, 2026)
- "tell vicky to open notion in orca and then upload that csv file direly than you  doing them via api. cause there would be limits." and "dont let vicky do the heavy lifting" (Rahul, Dec 30, 2026)
- "Leave them out" (Rahul, Dec 30, 2026, about the GTM scripts made from dubbed audio)
- "Yes, skip shorts" (Rahul, Dec 30, 2026, about condensing them)
- "only do tim videos" and "skip the rest for now" (Rahul, Dec 30, 2026, about condensing the 27 long reference videos)

## Columns

Title, Posted date, Category (GTM or Content), Format (Long or Short), Creator, Platform, Link, Video ID, Condensed script, Full script.

| Category | Long | Short |
|---|---|---|
| GTM | 56 | 0 |
| Content | 179 | 36 |

218 rows have a condensed script. The 36 shorts and 17 of the long reference videos have only the full script. For three very long courses (Albert Olgaard, Caleb Ralston, Chris Do) the condensed column holds the short notes from `chatgpt-pack/video-notes/`, and says so.

## The page script

`fill-script-pages.py` puts both scripts inside each video's Notion page as formatted text, condensed first. Run it on vicky after the CSV upload, with the CSV files on that computer:

```
python3 fill-script-pages.py DATABASE_ID video-scripts-*-of-3.csv --only cuVyTmbOZjk   # one video first, then look at it
python3 fill-script-pages.py DATABASE_ID video-scripts-*-of-3.csv                      # all of them
python3 fill-script-pages.py DATABASE_ID video-scripts-*-of-3.csv --check              # rows, columns and pages against the CSV
```

It uses the `ntn` login that is already there. It can be stopped and run again, never writes a page twice, and leaves alone any page that holds other text. Tested against a stand-in for Notion, not against Notion itself.

## Left out: scripts made from dubbed audio

Each one was compared with YouTube's captions of the same video. These share 3 to 8% of their four-word phrases with them. The kept GTM scripts share 66% or more. Eight were found, not the nine in the earlier note.

| Video ID | Creator | Title |
|---|---|---|
| `-dwof7n7ELE` | RevOps Co-op | RevOpsAF Podcast Episode 92: Why AI Agents Need RevOps |
| `76-mdSLcJcM` | Jayden Leilua | How I Scrape, Clean, and Enrich 10K Leads In Under 15 Mins (Cold Email) |
| `DoPx2vGYkoA` | Salesforge | Ultimate Guide to GTM Engineering for 2026 |
| `LfrzaAr69d4` | Deepline | How Ramp Helps 400 Reps Build Custom GTM Tools |
| `NjNHNa1R_OM` | Michael Gardiner | Grok Bot + Clay Just Broke B2B Lead Gen |
| `OSMw3Wz7xxc` | Xavier Caffrey | How 8 Grok Bots Booked Me 27 Meetings |
| `V1ORNz7GyPI` | Common Room | From PLG to Sales-Led: How Otter.ai Used First-Party Data to 2X Outbound Pipeline |
| `ryCsYWI-jv8` | Michael Saruggia | GTM Engineering With Claude AI For Beginners (Full Course) |

## Condensed for this database

| Creator | Video | Published | Words |
|---|---|---|---|
| Alex Hormozi | [How I Would Build a Personal Brand in 2027 (If I Had to Start Over)](../alex-hormozi/how-i-would-build-a-personal-brand-in-2027-if-i-had-to-start-5rOIS7GHD5Y.md) | 2026-10-23 | 2252 |
| Andres Vidoza | [Amazon Can Run a Home Server… Too](../andres-vidoza/amazon-can-run-a-home-server-too-AR3DJ_EniCk.md) | 2026-11-04 | 1104 |
| Dan Koe | [How To Build A Better Personal Brand Than 99% Of People](../dan-koe/how-to-build-a-better-personal-brand-than-99-of-people-HA6XxtGNOm0.md) | 2025-06-08 | 2903 |
| Diandra Escobar | [I Studied 131 Viral LinkedIn Hooks, These 5 Will Make You Go Viral](../diandra-escobar/i-studied-131-viral-linkedin-hooks-these-5-will-make-you-go-Zc4E_K48v48.md) | 2026-05-28 | 1981 |
| Diandra Escobar | [How to Grow Your LinkedIn SO Fast in 2026 It Feels ILLEGAL](../diandra-escobar/how-to-grow-your-linkedin-so-fast-in-2026-it-feels-illegal-_ZFncQNrOhw.md) | 2026-07-21 | 2726 |
| Diandra Escobar | [How to Optimize Your LinkedIn Profile in 2026 (8x More Views)](../diandra-escobar/how-to-optimize-your-linkedin-profile-in-2026-8x-more-views-Bkx6G_4zX6M.md) | 2026-10-15 | 2923 |
| Diandra Escobar | [Unfortunately, Growing on LinkedIn Really Is This Simple](../diandra-escobar/unfortunately-growing-on-linkedin-really-is-this-simple-vXNrzWe5cNI.md) | 2026-11-15 | 2765 |
| Joanna Wiebe | [The Psychology of Building a Personal Brand People Beg To Buy From](../joanna-wiebe/the-psychology-of-building-a-personal-brand-people-beg-to-bu-G4jMW7zapoQ.md) | 2026-03-26 | 1896 |
| Jordan Pulmano | [How to Talk to Camera / Showing My Mistakes](../jordan-pulmano/how-to-talk-to-camera-showing-my-mistakes-EUlCb_TGxuI.md) | 2026-12-07 | 1364 |
| Jordan Pulmano | [I Almost Ruined Vlogmas...Day 15](../jordan-pulmano/i-almost-ruined-vlogmas-day-15-fRW-8keafg8.md) | 2026-12-15 | 836 |
| NetworkChuck | [you need to learn Git RIGHT NOW!!](../networkchuck/you-need-to-learn-git-right-now-c5TSRxrDEK8.md) | 2026-11-18 | 3168 |
| NetworkChuck | [you need to self-host Google Photos RIGHT NOW!!](../networkchuck/you-need-to-self-host-google-photos-right-now-Z9q4S0Phq_Q.md) | 2026-11-25 | 2557 |
| NetworkChuck | [you need to self-host Github RIGHT NOW!!](../networkchuck/you-need-to-self-host-github-right-now-jHnQycWHW-s.md) | 2026-11-26 | 2164 |
| Tim Yakubson | [f*ck it, full GrokBot cold outreach course for beginners (1 hour)](../tim-yakubson/fck-it-full-grokbot-cold-outreach-course-for-beginners-1-hou-RyfZTXiVkgc.md) | 2026-09-28 | 4687 |
| Tim Yakubson | [2 years of GTM engineering knowledge in 40 minutes](../tim-yakubson/2-years-of-gtm-engineering-knowledge-in-40-minutes-7eSWr0KFySQ.md) | 2026-10-02 | 3245 |
| Tim Yakubson | [10 New Clay Features Explained in 19 Minutes](../tim-yakubson/10-new-clay-features-explained-in-19-minutes-G0EIIXZPgbI.md) | 2026-10-13 | 1801 |
| Tim Yakubson | [How to use Floqer (Complete beginner guide 2026)](../tim-yakubson/how-to-use-floqer-complete-beginner-guide-2026-10aZXUJWuzU.md) | 2026-11-17 | 2251 |
