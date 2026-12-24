# If I started cold email in 2027 (condensed)

Source: Taylor Haren, YouTube, uploaded 2026-03-19, 16:02. https://www.youtube.com/watch?v=BGGD08Hponc
What it is: an agency roadmap for building cold email from zero to a large revenue channel, covering market mapping, infrastructure, testing, scaling and tracking.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Core approach: start broad, send many strong message variants, and let market response pick the winners instead of predicting them. [02:09, 02:27]
- Order: map the market, build infrastructure, test widely, scale winners with 70-20-10, set up evergreen campaigns, track the data. [01:13, 02:55, 05:33, 08:26, 12:13, 12:46]
- Track record claimed: he has built cold email into a large revenue channel many times. [00:00]

## Proof cited
- RB2B: cold email produced 42% of all revenue while it grew from zero to $4M annual recurring revenue in four months. [00:00]
- Fyxer AI: sending peaked at over 8.8 million cold emails a month. (name not checked) [00:26]
- Fyxer AI: over 4,200 user signups a month. [00:26]
- Fyxer AI: $4.3M in annual pipeline revenue generated. [00:26]
- Fyxer AI: went from product launch to a $10M Series A in 90 days. [00:26]
- Fyxer AI: later reached $17M annual recurring revenue before raising a $30M Series B. [00:26]
- His agency sends over 12 million cold emails a month. [05:10]
- His agency has sent over 50 million cold emails with this system. [15:32]

## Step 1: map the total addressable market
- Before sending anything, know who could buy and which group to target first. [01:13]
- Fyxer example: an AI inbox assistant for Gmail and Outlook had 132 million potential US contacts. [01:13, 01:41]
- A huge market cannot get one identical blast; the hard part is choosing where to spend first. [01:41]
- Common mistake: guessing which 3% are ready to buy now and which message will work on them. [01:41]
- Send combinations of your best messages, 25 campaigns in his example, across the whole market to see what resonates. [02:27]
- List the market's subsets and verticals likely to behave very differently. [02:27]
- Count how many people are in the total addressable market. [02:27]
- Check how each segment relates to the product. [02:27]

## Step 2: infrastructure
- Risk: one sequencer, one domain provider and one inbox type means a single failure stops all cold email. [02:55]
- At high volume, build full redundancy. [02:55]

| Set per client | When it runs | Time |
|---|---|---|
| Odd set | First half of the month | [02:55] |
| Even set | Second half of the month | [02:55] |
| Burner set | Idle backup | [03:24] |

- Spread sending across Gmail, Outlook and SMTP inboxes. [03:31]
- Top three sequencers, all used together for diversity: Instantly, Smartlead, Email Bison. [03:31]
- Outfound.io sits on top, analysing data from all of them. [03:31]
- Campaign data can be queried in conversation with an AI agent such as Claude Code. [03:31]
- This layered setup is how domains avoid burning over the long term. [04:00]
- Look up each recipient's inbox provider and send from the inbox type most likely to deliver to it. [04:00, 04:13]
- The best pairing changes all the time. [04:13]
- The right inbox and sequencer pairing, for example for Gmail recipients, usually delivers four times better than other combinations. [04:13]
- This matching tactic alone has improved reply rates 3x to 16x. [04:13]
- Set up inboxes in fingerprintless browsers with residential IPs. [04:41]
- Assign one IP to every 200 email accounts. [04:41]
- Log a logged-out account back in from the same IP, so it looks like one person on one device at home. [04:41]
- This login setup is very expensive and complex, but he says it is worth it for long-term infrastructure. [04:41, 05:10]

## Step 3: test (90-day pilot)
- Every client starts with a three-month pilot to find the best-converting message before scaling. [05:33, 06:01]
- Building the channel probably takes six months; the pilot aims to earn confidence in the process by day 90. [05:33]
- He cites Alex Hormozi saying a new channel still takes him 12 months to build. [05:33]
- Target example: a scalable campaign that signs up one user per 200 emails, then sent to the whole market. [06:01]

| Monthly email volume | Campaigns tested per month | Time |
|---|---|---|
| 100,000 | About 10 | [06:30] |
| 1 million | About 25 | [06:30] |
| 5 billion (as captioned, possibly 5 million) | At least 200 (number not checked) | [06:30] |

- Test fully different messages, angles and value propositions from the start, not subject line tweaks. [06:30]
- Test whether AI personalisation helps. [06:30]
- Test completely different offers. [06:30]
- Each campaign tests one specific hypothesis about what the market responds to. [06:56]
- Treat email like ads: run as many variants as budget and volume allow. [06:56, 07:19]
- Fyxer's worst campaign needed 25,000 emails per positive result. [07:19]
- Fyxer's best campaigns signed up a user per 600 emails, which he calls a 50x spread. [07:19]
- In that case the product and offer were the same and a special angle in the copy made the difference. [07:49]
- Testing one variant risks picking a loser and wrongly concluding cold email does not work. [07:57]
- Broad testing shows clearly what works, what does not, and what to double down on. [07:57]

## Step 4: scale with 70-20-10
- First expand wide to find targeting (he suggests calling this an accordion), then move to 70-20-10. [08:26]

| Share of volume | What it goes to | Time |
|---|---|---|
| 70% | Proven winning campaigns | [08:26] |
| 20% | Improved or varied versions of the winners | [08:26] |
| 10% | Completely new, very aggressive offers | [08:26, 08:49] |

- The 10% is insurance, because current winners will probably stop working within six months. [08:49]
- Cut all losing campaigns and scale the winners. [08:49]

## Copy and deliverability rules
- What works differs sharply between clients. [08:49]
- For RB2B (heard as "our b2b"), short punchy copy works very well. (name not checked) [08:49]
- Some clients fail with short copy and need a more analytical style. [09:19]
- Others need softer, happier, marketing and storytelling copy. [09:19]
- For 99% of clients, sending follow-ups by email achieves nothing at all. [09:19]
- Exception: for one current client the fifth email is the one that performs, while emails one to four do not. [09:33]
- Some best practices hold roughly true across all clients. [09:51]
- No links in the first email, because spam filters read them as possible phishing. [09:51]
- In the signature, spell the domain with "(DOT)" instead of linking it, as in salesautomation(DOT)systems. [09:51]
- Do not over-personalise with AI. [10:20]
- A strong offer matters more than any copy technique. [10:20]
- Example: even with the best copy and deliverability, a worthless free offer would not get results. [10:20]

## Step 5: segment
- Once copy wins, layer in segmentation. [10:42]
- Segment tests: inbox type, seniority, industry, company size and their sub-combinations. [10:42]
- Targeting the right combination has produced 7x differences between segments. [10:42]
- Real winners come from combining segment tests with the earlier message tests. [10:42]

## Step 6: evergreen campaigns
- Send the whole market one email every 60 days with no follow-up sequence. [11:11]
- Reason: this avoids annoying the market into oblivion. [11:11]
- Only about 3% of a market is ready to buy at any time. [11:11]
- Write for the other 97% with one clear, consistent message. [11:26]
- Plan for the brand and channel 12 to 24 months out, not only for now. [11:26]
- Reaching people every one to two months means they think of you when they become ready to buy. [11:26]
- Example winner: Gmail-using SaaS founders, a specific sending inbox type, one conversion per 600 emails, a list of 300,000. [11:55]
- Put that list in the winning campaign, spread the volume over 60 days and leave it running as one "pillar". [12:13]
- Keep testing other parts of the market with the remaining volume to build more pillars. [12:13]
- 70-20-10 keeps improving each pillar so it does not expire and the work is not lost. [12:35]

## Step 7: tracking
- Base every decision on data, and do not trust what cannot be measured. [12:46]
- Sequencers (Instantly, Smartlead, Email Bison) calculate reply rates differently for the same campaign. [12:46, 13:14]
- Some count out-of-office messages and autoresponders as replies and some do not. [13:14]
- Measure the human reply rate: replies that a person actually wrote. [13:14]
- Calculate positive reply rate from human replies only, excluding out-of-office. [13:14]
- Sequencers do not report the out-of-office rate. [13:37]
- Watch that rate: a jump from a 15% average to 40% means far more people are away, so adjust other data for it. [13:37]
- Track emails needed per lead. [14:02]
- Track emails needed per positive reply. [14:30]
- Track emails needed per signup. [14:30]
- Set up attribution: clients stream in signups, booked meetings and paying customers. [14:30]
- Match those events against email send logs to see the days or weeks from email to signup, meeting or payment. [14:30]
- Example: the campaign with the most positive replies was beaten by another on meetings booked. [14:30, 14:59]
- That other campaign also had a higher show rate, visible only with proper analytics. [15:03]

## Side topics
- Sells: a done-for-you build of this system for SaaS, AI and B2B services companies through a free intro call. [05:10, 15:03]
- Sells: Outfound.io, his own analytics product, in development for 18 months. [13:37]
- Outfound.io is meant to unify outbound data and give users ownership of all their campaign data. [13:37, 14:02]
- Outfound.io was not yet launched, about to take first beta users, with a waitlist open. [14:02]
- Gains from: the client results cited (Fyxer, RB2B and others) promote his agency. [15:32]
- Other clients named: Directive, Testimonial Hero, Abe (name not checked). [15:32]
- Promotes his video on building a $32M cold email machine for Fyxer AI. [15:32]

## Left out
- Intro framing, transitions, self-corrections and repeated calls to book or subscribe: no new information.
- Repeated recaps of the test-then-scale idea: merged.
- "Follow us for deliverability reports": channel plug with no data given.
- The description's infrastructure service link (coldemailinfrastructure.com): not discussed by name in the video.
- Revenue target mismatch: the title and opening say $5M a month, the closing says $5 million a year.
- Captions say "Fixer AI" and "fixer", written Fyxer AI.
- Captions say "8.8 cold emails per month", written 8.8 million (unit missing in captions).
- Captions say "4 200", written 4,200.
- Captions say "Alex Hormozzi", written Alex Hormozi.
- Captions say "smart lead", written Smartlead.
- Captions say "AI cloud code", written AI agent such as Claude Code.
- Captions say "deliverability ports", written deliverability reports.
- Captions say "our b2b", written RB2B.
- Captions say "best and work segments", read as best and worst segments.
- Captions say "Coldi", read as cold email.
- Captions say "not taking your infrastructure", read as protecting long-term infrastructure.
- Captions say "5 billion", kept as heard and flagged as possibly 5 million.
- Captions say "abe", written Abe (name not checked).
