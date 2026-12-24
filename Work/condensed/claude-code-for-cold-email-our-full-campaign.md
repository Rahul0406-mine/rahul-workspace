# Claude Code for cold email: full campaign build (condensed)

Source: Michael Kyriakides, Prospectology, YouTube, 2026-11-11, 22:16. https://www.youtube.com/watch?v=rAnJtbvq6xo
What it is: a walkthrough of one outbound campaign built in Claude Code, from client brief to reviewed email and LinkedIn sequences, using a dummy campaign for his own agency.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- His agency runs its own and its clients' outbound inside Claude Code in the terminal. [00:46]
- They stopped paying for Clay about six or seven months ago. [00:46]
- Around the 10th client, running campaigns inside Clay became very difficult. [00:46, 01:16]
- He grants that Clay has improved a lot, but says their own engine fits their approach better. [01:16]
- He finds qualification, which could get technical and complicated in Clay, very simple in Claude Code if the brief is clear. [09:54, 10:11]
- He finds data cleanup much more efficient in Claude Code than in a Clay table, and calls this their preference. [11:13]
- Every campaign runs through Claude Code and follows a rule book, an MD file and a client brief he calls a crib sheet. [01:16, 01:49]
- The video is aimed at marketing leaders, sales leaders and founders. [01:16]

## Step 1: client brief (crib sheet)
- Each client gets a crib sheet, started from an onboarding form. [01:49]
- The form asks what the client sells today. [01:49]
- It asks for outcomes, not features. [01:49]
- It asks for social proof. [01:49]
- It asks for some of the existing client base. [01:49]
- Ask for AI notetaker call recordings, to draw out current clients' pain points. [02:12]
- Collect sales collateral for the engine to analyse. [02:12]
- The aim is to pick up the client's tone and stay on brand. [02:28]
- Ask for a list of current clients to suppress. [02:28]
- The same client list is used to generate lookalikes. [02:28, 09:17]
- The crib sheet is dictated by voice and fed to Claude Code as the context for the whole campaign. [02:28]
- He recommends a dictation tool such as Superwhisper or Wispr Flow because it makes briefing much easier. [02:56]
- The brief names the industries, segments and job titles to target. [02:56]
- The brief gives company size, company traits and the vertical. [02:56]
- Cap personas at two to three per company. [02:56, 03:25]
- Every campaign decision is written into the crib sheet, which is the campaign's foundation. [06:36, 07:02]
- The brief should state who not to target as well as the ideal customer. [10:11]
- Real client briefs set out fit and non-fit in more detail than the demo. [10:11]

## The demo brief
- Offer: done-for-you B2B outbound covering list building, enrichment, copy and automated multi-channel sending. [03:25, 03:54]
- Lead proof: the one id (name not checked) case study, with 85 qualified leads in four months. [03:54]
- The same proof includes booked calls with OpenAI, Bending Spoons, MoonPay and Betfred. [03:54]
- Target: UK custom cloud and software engineering consultancies. [04:23]
- Size sweet spot: 20 to 500 staff. [04:23]
- Why this segment: heavy reliance on referrals. [04:37]
- Why this segment: nobody in the business owns outbound or the pipeline number. [04:37]
- Why this segment: founder-led selling. [04:37]
- Why this segment: attention goes to client delivery over sales. [04:37]
- Exclude all current clients through a suppression list. [04:37]
- Write three emails per persona, each with a different angle. [04:37, 05:05]
- Email 1 call to action: offer the case study. [05:05]
- Email 2 call to action: offer free enrichment of up to 200 to 500 leads in any sector they choose. [05:05]
- Email 3 call to action: ask for a 20-minute call. [05:05]
- Signal to lead with: hiring project managers or client delivery roles, read as investment in delivery over outbound. [05:05, 05:37]
- Signal: relevant latest news. [05:37]
- Signal: new in role or long in role. [05:37]
- Signal: name some current clients shown on their website. [05:37]
- If naming their clients, offer to get them more clients like those. [05:37]
- Tie every observation back to how the agency can build them pipeline with an outbound engine. [06:06]
- He left personas out of the first prompt and adds them afterwards. [06:36, 08:26]

## Step 2: who to target (multi-persona hypothesis)
- The method maps the buying group. [07:02]
- Purchases, especially in mid-market and enterprise, involve more than one buyer persona. [07:02]
- Sometimes all three, or all five, personas need targeting. [07:30]
- He built the method because many clients did not know which role to target, especially in a new sector. [07:30]
- Evidence source: data. [07:57]
- Evidence source: competitor case studies. [07:57]
- Evidence source: job adverts. [07:57]
- Evidence source: the client's own call recordings. [07:57]
- The output is a matrix of the most relevant personas. [07:57]
- Job adverts also show each persona's pain points and what they are measured on. [07:57]
- Demo persona 1: MDs, founders and CEOs. [08:26]
- Demo persona 2: sales leaders such as a chief revenue officer or director of business development. [08:26]
- Demo persona 3: marketing leaders such as a CMO or head of marketing. [08:26, 08:55]

## Step 3: build the list
- AI Ark is the first data source. [08:55]
- He says AI Ark has the strongest LinkedIn data. [09:35]
- Prospeo is added to widen coverage and fill gaps. [09:17, 09:35]
- Lookalike search filters are used too. [09:17]
- Supabase stores all leads. [09:35]
- Storing them means never paying twice for the same lead. [09:35, 09:54]

## Step 4: qualify
- Claude orchestrates and applies the ideal customer fit criteria, with Supabase. [09:54]

## Step 5: pick people and clean data
- The multi-persona hypothesis decides which people are picked. [10:37]
- Bigger companies get more personas. [10:44]
- Most campaigns target two to three decision makers. [10:44]
- Avoid assistants, investors and board-only roles: they may reply but are not the ones who take the call. [10:44]
- Claude Code merges fields. [10:44, 11:13]
- It fixes scraped personal names, such as ones written fully in capitals. [10:44, 11:13]
- Company names are cleaned before they are used in copy. [11:13]

## Step 6: find and verify emails
- Waterfall order: AI Ark first. [11:31]
- AI Ark has BounceBan built in for its emails at no extra cost. [11:31]
- Prospeo second, filling most of the gaps. [11:31]
- BetterContact third. [11:31]
- Every address is validated with BounceBan or a catch-all verification tool. [11:49]
- Reason: bounces damage sending domains. [11:49]
- Deliverability is getting harder, especially with enterprise targets. [11:49]
- Exa gives a quick check through LinkedIn that the person still works at the company. [11:49]

## Step 7: research and signals
- Exa reads each company website for offer and positioning. [12:16, 12:25]
- It also picks up open roles. [12:25]
- It picks up the company's sector. [12:25]
- It picks up some of the company's case studies. [12:25]
- He highly recommends Exa for doing this at scale. [12:25]
- Parallel fills gaps Exa leaves. [12:25]
- PredictLeads, used for the last three to four months, supplies signals, and he highly recommends it. [12:25]
- Signals include job adverts, latest news, funding and technographics (tools in use). [12:55]
- Every fact found is stored in Supabase. [12:55]
- Aim: no generic copy, with every message hyper-personalised. [12:55]

## Step 8: observation waterfall
- For each company or persona, signals are ranked by relevance, and the engine works down until it finds a publicly observable one worth using. [13:18, 13:40]
- Enterprise and mid-market companies are more likely to have a signal than SMBs. [13:40]
- Fallback 1: a role pain point for the persona, taken from job adverts or industry knowledge. [13:40]
- Fallback 2: a predicted industry pain point. [14:10]
- With these fallbacks there is always something to lead with. [14:10]

## Channel routing
| Case | Channel | Time |
|---|---|---|
| Email found plus a solid observation that ties to the offer | Email and LinkedIn | [14:20] |
| Email found, fallback pain point only | Email only | [14:20, 14:50] |
| No email found (seen in the demo output) | LinkedIn message only | [20:20] |

- Reason for routing: signals cost credits, so the strong ones get more channels for return on spend. [14:50]
- LinkedIn limits daily connections and messages before it throttles an account. [15:09]
- LinkedIn targets therefore need the best copy the waterfall can produce. [15:09]

## Step 9: write the copy
1. Open with an observation, such as new or long role tenure, latest news or hiring. [15:28, 15:47]
2. Connect the observation to the offer. [15:47]
3. Add the cost of inaction if possible, though it is not always needed. [16:11]
4. Add social proof from a similar company or vertical, if there is any. [16:11]
5. End with a soft call to action. [16:40]

- Common B2B mistake: an observation, such as noticing a liked post, with no link to the offer. [15:47]
- The same mistake continues into product features and then a request for 20 minutes. [15:47]
- Replies and meetings are still possible without social proof. [16:40]
- Hand-raising method: offer something of value and ask if they want to see it. [16:40]
- Example offers: a white paper, or a seven-step process behind booking 20 calls in a month. [16:40]
- Pairing this with a cold or warm call raises conversions. [17:09]
- Keep every email to 80 words or fewer. [17:14]
- Shorter is better for attention, at 70, 60 or 50 words. [17:14]
- Do not send "following up" or "checking in" emails, which waste words. [17:14]
- Emails 2 and 3 each bring a new angle or observation and still offer value. [17:14, 17:44]
- Do not ask for a call in email 1. [17:44]
- He also tries to keep the call ask out of email 2. [17:44]
- A direct 20-minute call ask belongs in email 3 or 4. [17:44, 17:56]

## Step 10: check everything
- The AI copywriter must follow all of the "20 commandments", and breaks are flagged and corrected. [17:56]
- The 20 rules are shown on screen. [17:56]
- Reason for checks: data sources have sometimes made things up or given a wrong date. [17:56]
- Every campaign passes the hard rules. [18:25]
- Every campaign is also audited against the engine's past mistakes. [18:25]
- Each new mistake is fed back into the engine so it does not recur. [18:25]
- Every date or claim taken from Exa, Parallel or PredictLeads is fact-checked. [18:25, 18:48]
- Each claim needs a clickable source that supports what the copy says. [18:48]

## Step 11: review and launch
- Nothing is sent until the operator (Prospectology) approves it. [19:03]
- The client also reviews for tone and brand. [19:03]
- On a campaign of 5,000, they try to check 20 to 30 percent by eye, one at a time. [19:03, 19:32]
- The engine sends a live review link when it finishes. [19:44, 20:05]
- The review shows the copy, the personas found and some of the enrichment. [19:44]
- In the review, each draft can be improved, rejected or edited. [20:05]
- Approved copy is then pushed to the sending channels. [19:44]

## The finished demo campaign
- The run produced about 18 personas. [20:05, 20:20]
- A contact with a good signal and an email gets a three-step email sequence. [20:20]
- The same kind of contact also gets a two-step LinkedIn sequence. [20:20]
- Spintax in Instantly makes each message slightly different. [20:20]
- Example observation: 12 open roles including a senior data engineer, read as a focus on delivery over outbound. [00:00, 20:47]
- The example then ties the offer to that signal. [20:47]
- It adds social proof. [20:47]
- Its soft call to action asks to share the case study. [21:08]
- Its length is about 64 words. [00:12, 21:08]
- A later step offers free leads. [21:08]
- The last step offers a 20-minute call. [21:08]

## Side topics
- He is the founder of Prospectology, which sets up outbound engines like this for clients, so he gains from the method shown. [00:12, 00:41]
- He asks viewers to book a call if they want one built for them, with the link in the description. [21:34]
- The demo campaign itself sells Prospectology's done-for-you service. [03:25]
- He mentions a recent post on the 20 copywriting rules. [17:56]
- He mentions an earlier video that covered the copy structure. [15:28]

## Left out
- Intro promises, greetings, subscribe request and sign-off: no information.
- Repeated recaps of the brief, the hypothesis and the finished example: merged.
- The wait while the prompt runs and the key press: screen narration only.
- HeyReach: listed in the description's tools but not named in the video.
- Correction: captions say "Claudeco", "clawed code", "clawco", "Claudco", "claw code" and "Claude co", written Claude Code.
- Correction: captions say "clay", written Clay.
- Correction: captions say "Super Whisper", written Superwhisper.
- Correction: captions say "Whisper Flow", written Wispr Flow.
- Correction: captions say "open ai", "bending spoons", "moon pay" and "betfred", written OpenAI, Bending Spoons, MoonPay and Betfred.
- Not corrected: captions say "one id", kept as heard (name not checked).
- Correction: captions say "free emails", "first third call to action" and "email free", written three emails, third call to action and email three.
- Correction: captions say "new enroll, old enroll", written new in role or long in role.
- Correction: captions say "MPH framework", written multi-persona hypothesis.
- Correction: captions say "ai arc", written AI Ark.
- Correction: captions say "Prospio", written Prospeo.
- Correction: captions say "superbase", written Supabase.
- Correction: captions say "bounce band", written BounceBan.
- Correction: captions say "better contact", written BetterContact.
- Correction: captions say "Excel", "XR" and "exo", written Exa.
- Correction: captions say "parallel web systems", written Parallel.
- Correction: captions say "predict leads", written PredictLeads.
- Correction: captions say "cold cooler or a warm cooler", written cold or warm call.
- Correction: captions say "via eye", written by eye.
- Correction: captions say "spin tax", written spintax.
- Correction: captions say "12 rows rows open", written 12 open roles.
- Correction: captions say "canning link", taken to be the Calendly link in the description.
