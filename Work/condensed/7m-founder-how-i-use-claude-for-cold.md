# How I use Claude for cold outreach in B2B sales (condensed)

Source: Alex Vacca (ColdIQ co-founder), YouTube, 2026-09-13, 07:30. https://www.youtube.com/watch?v=KBOk_ePE9Fk
What it is: a live build of a Claude workflow that turns LinkedIn post engagement into tiered leads and an outreach campaign; the title calls Alex a $7M founder.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Main claim: most tutorials miss two pieces that turn random names into qualified leads. [00:00]
- Alex uses Claude to generate LinkedIn leads for his own business and for clients. [00:00]
- Missing piece 1 is a data source that carries buying signals. [00:29]
- Missing piece 2 is a tiering system that filters and sorts leads. [01:27]
- Claim: with both pieces, an outreach system beats most others. [01:56]
- Result cited: one campaign built this way had 830 leads and a 5.5% reply rate. [00:00]
- Credential: runs the agency Frontal and has worked with more than 250 B2B companies. [00:00]

## Step 1: signal-based lead source
- Most outreach systems rely on a single lead source. [00:29]
- Common sources are Apollo and AP5 (name not checked), which he says can be great. [00:29]
- A signal is a data point suggesting someone may be in the market for your offer. [00:29]
- LinkedIn engagement is one of the strongest signals to track. [00:29]
- Reason given: engagers already know what you offer and can do for them. [00:58]
- Engagement on your own posts is the best source. [00:58]
- With a small following, track the audience on competitors' posts instead. [00:29, 00:58]
- Tracking several profiles gives a bigger and better lead list. [00:58]

## Step 2: tiering filter
- An email address or a comment does not make someone a fit. [00:58]
- Some people comment out of real interest in the product. [00:58]
- Others comment only to farm engagement for their own content. [00:58, 01:27]
- An unfiltered list holds hundreds of leads who will never buy. [01:27]
- Cost for a sales team: time wasted on the wrong people. [01:27]
- Cost for an AI automation: tokens wasted on people who would not buy. [01:27]
- The filter removes poor fits, then puts the rest into three tiers. [01:27]
- Each tier gets its own workflow. [01:27, 06:19]

## Step 3: tools

| Tool | Job | Time |
|---|---|---|
| Claude | Qualifies and sorts leads, drafts a personal message for each | 01:56 |
| Apify | Scrapes data, used here for LinkedIn | 01:56, 02:26 |
| Origami | Stores the lead data and runs enrichment and sending | 02:26 |

- Claude is connected to other tools to scrape LinkedIn (captions say it "can" on its own; the context suggests "cannot"). [01:56]
- Apify works like an app store of scrapers, which it calls actors. [01:56]
- Apify also has actors for sources such as Instagram, YouTube and Google Maps. [01:56, 02:26]
- Reason for Apify over Apollo: free to start (the captions also appear to say pay as you go). [02:26]
- Origami's own AI agent finds each lead's company, role and verified email. [02:26]
- The whole team can open the Origami list in an interface. [02:26]
- Origami has a built-in sequencer, so emails send from where the data lives. [02:26]
- Claude can drive Origami through its API, so clicking in the interface is optional. [02:55]

## Step 4: setup
- Start with a fresh Claude Code session. [03:24]
- Get one API key for Apify and one for Origami. [03:24]
- Save both keys in a file Claude can read. [03:24]
- Install the Origami skill so Claude knows how to use it. [03:24]

## Step 5: scrape and tier (live build)
1. Pick your recent posts; Alex uses three of his own. [03:24, 03:53]
2. Ask Claude to scrape their engagement into a CSV with each person's LinkedIn profile. [03:24, 03:53]
3. Ask Claude to tier the list, which it builds directly in Origami. [03:53, 04:22]

| Tier | Who | Time |
|---|---|---|
| 1 | Head of sales, VP sales, CRO, founder or CEO at B2B companies with at least 20 employees | 03:53, 04:52 |
| 2 | Go-to-market roles at B2B VC-backed companies | 03:53 |
| 3 | Everyone else | 03:53 |

- Exclude all agency owners and freelancers. [03:53, 04:22]
- Origami resembles Clay, with a table holding the data. [04:22]
- Alex finds Origami much easier than Clay: you chat and agents do the actions. [04:22]
- This removes the need to do the go-to-market engineering yourself. [04:22]
- Origami creates the columns, including employee count. [04:52]
- It researches whether each company is VC backed. [04:52]
- It checks whether each person is an agency or freelancer, then assigns the tier. [04:52]
- Example shown: a lead flagged as running an agency, consultancy, freelance or solo coaching business. [04:52, 05:21]
- Work can continue in Origami or in Claude Code through the API. [05:21]

## Step 6: campaign
- Ask for 10 tier 1 profiles and a LinkedIn campaign idea for your own profile. [05:21]
- The agent returned a shortlist of four tier 1 profiles, not 10. [05:21, 05:50]
- Campaign angle: prospects need experienced execution to turn revenue targets into pipeline, not another strategy. [05:21, 05:50]
- Then ask for a LinkedIn sequence, with copy written from the template. [05:50]
- The result is a three-step LinkedIn sequence. [05:50]
- Sequence starts with a connection request. [05:50]
- Next comes a first message (copy shown on screen). [05:50]
- With no reply, another message goes out six days later from his LinkedIn profile. [05:50, 06:19]
- Set the campaign settings, then launch straight from Origami. [06:19]

## Step 7: work each tier differently

| Tier | How to work it | Time |
|---|---|---|
| 1 | All in, potentially multichannel with cold calls, email and LinkedIn | 06:19, 06:46 |
| 2 | Account executives reach out by hand | 06:46 |
| 3 | Fully automated cold email campaign | 06:46 |

- For tier 1, consider changing the offer. [06:46]
- For tier 1, consider free work to get a foot in the door. [06:46]
- The simple LinkedIn campaign shown is only an example; dream accounts get much more than one message. [06:46]

## Side topics
- Alex's own agency, Frontal, sells a single B2B pipeline system that joins RevOps, content, ads and outbound. [02:55]
- He offers a free 30-minute Frontal call, linked in the description. [02:55, 03:24]
- He points to another of his videos on building a marketing team with Claude Code. [07:16]

## Left out
- Greetings, transitions, "perfect" remarks and the sign-off: no information.
- Repeated introductions of the two missing pieces: merged.
- Captions say "Cloud", "Cloud code" and "Cloud Codes", written Claude and Claude Code.
- Captions say "Epify", written Apify.
- Captions say "AP5", kept as heard (name not checked).
- Captions say "B2B VC by companies", written B2B VC-backed companies.
