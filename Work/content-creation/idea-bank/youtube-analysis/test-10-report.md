# Test on 5 YouTube videos: topics, new or repeated, caption check

2026-12-23. Every claim is the speaker's, not a checked fact. The numbers come from scripts that count the files.

## FIXED (only Rahul changes this section)
None yet.

**Provisional.** 5 of 10 videos are in. New and repeated depend on what is already in the bank, so these labels are redone when the other 5 are checked.

## Topic map
| | Before | After |
|---|---|---|
| Topics | 18 | 31 |
| Items | 124 | 402 |

New topics: Automated experimentation, Speaker background, Data enrichment, Account research, Stakeholder mapping, Cold email workload, Email verification, GTM engineering, SEO content, Marketing analytics, Outbound system architecture, Account scoring, Buying signals.

## Small points merged
Rahul, Dec 23: "Yes, merge them". Settings, keywords, clicks and lone facts that belong to the same step or idea are one point now, and points stated twice are joined. A script checked that every number, name and timestamp is still there.

| Channel | Points before | After |
|---|---|---|
| Eric Nowoslawski | 89 | 55 |
| Hlib Storchak | 54 | 33 |
| Christian Bonnier | 125 | 80 |
| Cody Schneider | 76 | 53 |
| Deepline | 93 | 57 |
| Total | 437 | 278 |

## New or repeated, per video
Videos were read in this order. Each point was compared with the whole bank, then a second agent looked for doubles.

| Channel | Different points | Repeats an earlier video | Adds detail to an earlier video | Adds detail to its own points | Disagrees | New | Important | Important and new | Said twice in the same file, not counted |
|---|---|---|---|---|---|---|---|---|---|
| Eric Nowoslawski | 52 | 3 | 5 | 12 | 0 | 32 | 7 | 6 | 3 |
| Hlib Storchak | 31 | 2 | 3 | 8 | 0 | 18 | 8 | 8 | 2 |
| Christian Bonnier | 75 | 2 | 5 | 23 | 2 | 43 | 9 | 8 | 5 |
| Cody Schneider | 50 | 2 | 7 | 2 | 0 | 39 | 7 | 7 | 3 |
| Deepline | 52 | 0 | 0 | 24 | 0 | 28 | 3 | 3 | 5 |
| Total | 260 | 9 | 20 | 69 | 2 | 160 | 34 | 32 | 18 |

"Important" follows section 4 of the plan: it is about one of the ten jobs, says what to do or expect, and is shown, measured or said by three separate voices. Every point with its label and reason is in points-test-10.csv.

## Topics several separate voices share
Named speakers only. Eric Nowoslawski counts once, on his own channel and as a guest.

| Topic | Voices |
|---|---|
| AI assistants in outbound | 6 |
| List building | 5 |
| Creator business model | 5 |
| Cold email copy | 5 |
| Sending infrastructure | 3 |
| Offer creation | 3 |
| Email sequencers | 3 |
| Cold email results | 3 |
| Reply handling | 2 |
| Personalization | 2 |
| Market segmentation | 2 |
| Email warm-up | 2 |
| Data enrichment | 2 |

## Single points that voices in different videos share
- He dictates the prompt with Wispr Flow. (Cody Schneider, Eric Nowoslawski, Jayden Leilua)
- Example prompt: 50,000 manufacturing leads, 5 campaigns of 10,000 by sub-industry, founders, owners and CEOs, 10 to 50 employees, United States. (Christian Bonnier, Eric Nowoslawski, Jayden Leilua)
- New way: Claude Code connected to Get Leads, which he describes as unlimited verified business contacts. (Eric Nowoslawski, Hlib Storchak, Jayden Leilua)
- Christian's closing asks viewers to like, subscribe, buy a bundle and book a demo (Christian Bonnier, Cody Schneider)
- Christian says to give the AI as much context as possible, as vague input gives vague output (Christian Bonnier, Cody Schneider)
- To install Claude Code, go to code.claude.com and pick terminal or desktop; first-time users should probably avoid the VS Code and JetBrains options, and for terminal setup, which he uses himself, paste the command shown on the site into your terminal and it is ready. (Cody Schneider, Eric Nowoslawski)
- Claude Code setup is easy, and he says he has never written code. (Cody Schneider, Eric Nowoslawski)
- The video description has his Clay referral link, with 3,000 free credits after upgrading. (Eric Nowoslawski, Hlib Storchak)
- Example script 3: a plain offer of a few extra meetings with buyers who need parts made. (Hlib Storchak, Jayden Leilua)
- Step 2: give step 1 data; get back pains with intensity 1 to 10, exact wording, a poke-the-bear question, email hooks (Hlib Storchak, Jayden Leilua)
- Tool: his own cold email copy skill, holding his internal procedures. (Eric Nowoslawski, Jayden Leilua)
- Email Bison order: create an outbound campaign, import the lead file, add copy with fields, pick a schedule, set 1,000 a day, add warmed sender accounts, launch. (Christian Bonnier, Jayden Leilua)
- Rule: only the market decides which script is good; test scripts, and test the pains too. (Eric Nowoslawski, Jayden Leilua)
- Test: 1,000 emails a day per offer; the three or four with the highest reply rate go to the next phase, until one wins. (Eric Nowoslawski, Jayden Leilua)
- Sells a done-for-you cold email system by free call. (Hlib Storchak, Jayden Leilua)

The wording shown is the first speaker's.

## Caption check
Two machine transcripts of each talk were compared: YouTube's captions and one made on vicky from the audio with Whisper. Names and figures were also checked against titles, descriptions and websites.

| Channel | Same words in both | Confirmed | Corrected | Not settled | Corrections that change a point |
|---|---|---|---|---|---|
| Eric Nowoslawski | 98.2% | 47 | 1 | 1 | 0 |
| Hlib Storchak | 96.9% | 45 | 3 | 4 | 1 |
| Christian Bonnier | 97.6% | 54 | 2 | 4 | 0 |
| Cody Schneider | 98.4% | 38 | 0 | 1 | 0 |
| Deepline | 92.0% | 46 | 3 | 4 | 2 |
| Total | | 230 | 9 | 14 | 3 |

Still not settled:
- Eric Nowoslawski, 00:10:22: Instantly named as a sending tool, or just the word 'instantly'
- Hlib Storchak, 00:04:02: Name ESSA in the hires list
- Hlib Storchak, 00:04:05: Names Hari and Milan as recent hires
- Hlib Storchak, 00:05:06: Second result heard as Tommy
- Hlib Storchak, 00:07:14: Whose email address the last prompt names is unclear
- Christian Bonnier, 00:01: Guest's name, Daniel (first name only)
- Christian Bonnier, 07:57: CTA type captioned "demorial"
- Christian Bonnier, 09:44: Daniel's agency name, YouTube to Clients
- Christian Bonnier, 00:03:50: Eighth include keyword: captions growth consulting, Whisper road consulting
- Cody Schneider, 00:03:08: Folder name 'Graft Growth Agents', written Graphed Growth Agents
- Deepline, 00:02:35: Shout-out name Anand
- Deepline, 00:09:04: Whether he was or was not a junior software engineer
- Deepline, 00:09:09: Field where his skills mainly lie
- Deepline, 00:09:31: Name in the host's closing thanks

Every item with its source is in ../caption-check.csv.
