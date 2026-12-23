# Test on 5 YouTube videos: topics, new or repeated, caption check

2026-12-23. Every claim is the speaker's, not a checked fact. The numbers come from scripts that count the files.

## FIXED (only Rahul changes this section)
None yet.

**Provisional.** 5 of 10 videos are in. New and repeated depend on what is already in the bank, so these labels are redone when the other 5 are checked.

## Topic map
| | Before | After |
|---|---|---|
| Topics | 18 | 31 |
| Items | 124 | 561 |

New topics: Automated experimentation, Speaker background, Data enrichment, Account research, Stakeholder mapping, Cold email workload, Email verification, GTM engineering, SEO content, Marketing analytics, Outbound system architecture, Account scoring, Buying signals.

## New or repeated, per video
Videos were read in this order. Each point was compared with the whole bank, then a second agent looked for doubles.

| Channel | Different points | Repeats an earlier video | Adds detail to an earlier video | Adds detail to its own points | Disagrees | New | Important | Important and new | Said twice in the same file, not counted |
|---|---|---|---|---|---|---|---|---|---|
| Eric Nowoslawski | 77 | 3 | 3 | 26 | 0 | 45 | 13 | 13 | 12 |
| Hlib Storchak | 42 | 3 | 3 | 17 | 1 | 18 | 9 | 9 | 12 |
| Christian Bonnier | 111 | 2 | 9 | 42 | 1 | 57 | 18 | 17 | 14 |
| Cody Schneider | 65 | 1 | 3 | 22 | 0 | 39 | 14 | 14 | 11 |
| Deepline | 69 | 0 | 0 | 35 | 0 | 34 | 7 | 7 | 24 |
| Total | 364 | 9 | 18 | 142 | 2 | 193 | 61 | 60 | 73 |

"Important" follows section 4 of the plan: it is about one of the ten jobs, says what to do or expect, and is shown, measured or said by three separate voices. Every point with its label and reason is in points-test-10.csv.

## Topics several separate voices share
Named speakers only. Eric Nowoslawski counts once, on his own channel and as a guest.

| Topic | Voices |
|---|---|
| AI assistants in outbound | 6 |
| List building | 5 |
| Creator business model | 5 |
| Cold email copy | 5 |
| Email sequencers | 4 |
| Sending infrastructure | 3 |
| Offer creation | 3 |
| Cold email results | 3 |
| Reply handling | 2 |
| Personalization | 2 |
| Market segmentation | 2 |
| Email warm-up | 2 |
| Data enrichment | 2 |

## Single points that voices in different videos share
- He dictates the prompt with Wispr Flow. (Cody Schneider, Eric Nowoslawski, Jayden Leilua)
- Christian says to give the AI as much context as possible, as vague input gives vague output (Christian Bonnier, Cody Schneider)
- The video description has his Clay referral link, with 3,000 free credits after upgrading. (Eric Nowoslawski, Hlib Storchak)
- He uses Claude Code in the terminal himself. (Cody Schneider, Eric Nowoslawski)
- Claude Code setup is easy, and he says he has never written code. (Cody Schneider, Eric Nowoslawski)
- Copy pattern 3: ask about the problem, then offer a lead magnet as a question. (Daniel, Jayden Leilua)
- Warning: the extra sentences are where the AI shows, so edit them out. (Christian Bonnier, Jayden Leilua)
- Example script 3: a plain offer of a few extra meetings with buyers who need parts made. (Hlib Storchak, Jayden Leilua)
- Rule: open with the prospect's own pain wording, so they feel understood. (Hlib Storchak, Jayden Leilua)
- Step 2: give step 1 data; get back pains with intensity 1 to 10, exact wording, a poke-the-bear question, email hooks (Hlib Storchak, Jayden Leilua)
- Tool: his own cold email copy skill, holding his internal procedures. (Eric Nowoslawski, Jayden Leilua)
- Rule: 1,000 a day over five sending days needs about 5,000 prospects a week. (Christian Bonnier, Jayden Leilua)
- Example prompt: 50,000 manufacturing leads, 5 campaigns of 10,000 by sub-industry, founders, owners and CEOs, 10 to 50 employees, United States. (Eric Nowoslawski, Jayden Leilua)
- New way: Claude Code connected to Get Leads, which he describes as unlimited verified business contacts. (Eric Nowoslawski, Jayden Leilua)
- Email Bison order: create an outbound campaign, import the lead file, add copy with fields, pick a schedule, set 1,000 a day, add warmed sender accounts, launch. (Christian Bonnier, Jayden Leilua)
- Sells a done-for-you cold email system by free call. (Hlib Storchak, Jayden Leilua)

The wording shown is the first speaker's.

## Caption check
Two machine transcripts of each talk were compared: YouTube's captions and one made on vicky from the audio with Whisper. Names and figures were also checked against titles, descriptions and websites.

| Channel | Same words in both | Confirmed | Corrected | Not settled | Corrections that change a point |
|---|---|---|---|---|---|
| Eric Nowoslawski | 98.2% | 46 | 1 | 2 | 0 |
| Hlib Storchak | 96.9% | 44 | 3 | 5 | 1 |
| Christian Bonnier | 97.6% | 54 | 2 | 4 | 0 |
| Cody Schneider | 98.4% | 36 | 0 | 3 | 0 |
| Deepline | 92.0% | 45 | 3 | 5 | 2 |
| Total | | 225 | 9 | 19 | 3 |

Still not settled:
- Eric Nowoslawski, 00:00:00: Publication date 2026-04-26
- Eric Nowoslawski, 00:10:22: Instantly named as a sending tool, or just the word 'instantly'
- Hlib Storchak, 00:00:00: Upload date 2026-01-27
- Hlib Storchak, 00:04:02: Name ESSA in the hires list
- Hlib Storchak, 00:04:05: Names Hari and Milan as recent hires
- Hlib Storchak, 00:05:06: Second result heard as Tommy
- Hlib Storchak, 00:07:14: Whose email address the last prompt names is unclear
- Christian Bonnier, 00:01: Guest's name, Daniel (first name only)
- Christian Bonnier, 07:57: CTA type captioned "demorial"
- Christian Bonnier, 09:44: Daniel's agency name, YouTube to Clients
- Christian Bonnier, 00:03:50: Eighth include keyword: captions growth consulting, Whisper road consulting
- Cody Schneider, 00:03:08: Folder name 'Graft Growth Agents', written Graphed Growth Agents
- Cody Schneider, 00:00:00: Upload date 2026-03-06
- Cody Schneider, 00:00:00: Video length 13:20
- Deepline, 00:02:35: Shout-out name Anand
- Deepline, 00:00:00: Upload date 2026-09-24
- Deepline, 00:09:04: Whether he was or was not a junior software engineer
- Deepline, 00:09:09: Field where his skills mainly lie
- Deepline, 00:09:31: Name in the host's closing thanks

Every item with its source is in ../caption-check.csv.
