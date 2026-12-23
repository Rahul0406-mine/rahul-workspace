# Building email infrastructure that scales, with Alan D'Souza (condensed)

Source: Smartlead, Cold to Close season 2 episode 3, YouTube, 2026-10-29, 19:54. https://www.youtube.com/watch?v=EWSGECVxbCc
What it is: a podcast interview in which Abhishek (Smartlead host) asks Alan D'Souza (Zapmail founder and CEO) about cold email infrastructure, deliverability, domain life, blacklists and data safety (wording not checked).
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps; [description] marks a fact taken from the video description.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Alan: the first and most important misconception he names is that cheap infrastructure saves money; he says cheap is expensive (wording not checked). [00:03:01, 00:03:02]
- Alan: what works is the right infrastructure, the right sequencer and the right offer. [00:18:00, 00:18:02]
- Abhishek, summing up: warm-up and choosing the right infrastructure provider are the two things to focus on. [00:03:53, 00:03:55]
- Alan: if you follow the right practices, domain life has no time limit. [00:12:18, 00:12:20]
- Alan: only worry about a major blacklist such as Spamhaus, not minor ones. [00:17:25, 00:17:27, 00:17:33]

## Zapmail growth story
- Abhishek: Zapmail announced 50 million dollars ARR this year (wording not checked). [00:00:45, 00:00:48]
- Description: Zapmail went from zero to over 50 million dollars ARR in under 30 months, with over 25,000 customers. [description]
- Alan: Zapmail started in June 2024 at zero ARR, about 27 to 28 months before the interview. [00:01:10, 00:01:14]
- Alan: in the early days, around 10K ARR and the first four or five days, the first 5 to 10 users came asking for many changes. [00:01:21, 00:01:23, 00:01:28]
- Alan: he still works the support queue alongside his team. [00:01:36, 00:01:38]
- Alan: the most important thing for them is understanding what makes sense to users. [00:01:43, 00:01:44]
- Alan: they listen to users every day. [00:01:47]
- Alan: they run tools that show what is breaking for users. [00:01:50, 00:01:52]
- Alan: they interview users very regularly. [00:01:54, 00:01:57]
- Alan: build what users ask for, not what you picture. [00:02:02]
- Alan: he credits growth to strong support and user love. [00:02:10]
- Alan: a user told him that issues raised and features requested appear on the dashboard within about 2 weeks. [00:02:19, 00:02:28]
- Alan: that speed gives users confidence in what they are buying. [00:02:32, 00:02:34]
- Alan: he got into cold email because it worked for him in his earlier startups, then turned that knowledge into a product. [00:03:32, 00:03:35, 00:03:38]
- Alan: he has been cold emailing across startups since 2010. [00:14:48, 00:14:52]

## Why cheap infrastructure costs more
- Alan: he has seen people try many infrastructure options. [00:03:09, 00:03:11]
- Alan: beginners on tight budgets cut corners where they should not, such as saving on SMTP infrastructure. [00:03:17, 00:03:22, 00:03:27]
- Alan: most large businesses run on Google or Outlook. [00:03:41, 00:03:43]
- Alan: sending from trusted infrastructure providers is one key to landing in the right inboxes. [00:03:45, 00:03:47, 00:03:50]

## Choosing an infrastructure provider
- Abhishek: asks for the top five checks before picking a provider. [00:04:13, 00:04:15]
- The description calls them 4 things; Alan's answer gives these 5, in his order. [description]

| Check | What to ask | Time |
|---|---|---|
| Support | You will need support at some point; will they be around then, and how reliable do they look | 00:04:25, 00:04:35, 00:04:40 |
| Mailbox type | Do they supply Google or Outlook mailboxes | 00:04:52, 00:04:54 |
| Time to go live | How fast, and how consistently, mailboxes go live | 00:04:58, 00:05:02 |
| Setup and process | How reliably the infrastructure is built and which processes they follow | 00:05:23, 00:05:25 |
| Time in business | How long they have done it, since knowledge in this space compounds | 00:05:27, 00:05:32, 00:05:36 |

- Alan: at Zapmail, 97 percent of users get mailboxes within 22 minutes at most, consistently. [00:05:09, 00:05:14, 00:05:20]
- Alan: the industry changes fast, and only at scale do you see the small tweaks that push deliverability to its best. [00:05:40, 00:05:44, 00:05:49]

## What sits behind Google and Outlook mailboxes
- Abhishek: supplying Google or Outlook mailboxes has intricacies beyond the label. [00:05:59, 00:06:05]
- Alan: before Zapmail, he looked for people to set up infrastructure for his own outreach. [00:06:31, 00:06:32]
- Alan: he started Zapmail out of that frustration. [00:06:37]
- Alan: many providers then used educational and NGO licenses because those cost the provider nothing. [00:06:45, 00:06:48, 00:06:52]
- Alan: he wanted admin panel access to change DKIM and other settings to test deliverability, and providers refused, claiming Google gives no admin panel. [00:06:58, 00:07:04, 00:07:08]
- Alan: providers used shady tactics to raise margins. [00:07:18, 00:07:21]
- Alan: tactic 1: educational licenses. [00:07:23]
- Alan: tactic 2: 1,000 mailboxes on one dashboard. [00:07:26, 00:07:28]
- Alan: tactic 3: mixing one user's mailboxes with other users'. [00:07:30]
- Alan: tactic 4: NGO licenses. [00:07:33]
- Alan: accounts set up this way were banned overnight. [00:07:36, 00:07:38]
- Alan: at Zapmail, user trust comes before margin. [00:07:45, 00:07:47]
- Alan: Zapmail rule: authentic licensed Google mailboxes only. [00:07:49, 00:07:52]
- Alan: he says every mailbox comes on its own tenant. [00:07:55]
- Alan: Zapmail rule: every domain gets its own independent tenant. [00:07:57, 00:07:59]
- Alan: Zapmail rule: at most 5 mailboxes per tenant from one user. [00:07:59, 00:08:01]
- His one-mailbox-per-tenant line and the 5-mailbox limit do not agree. [00:07:55, 00:08:01]
- Alan: the aim is that users get value from what they invest in the platform. [00:08:10, 00:08:12]
- Alan: Zapmail mailboxes perform better through no magic, only by not cutting corners. [00:08:27, 00:08:31, 00:08:37]

## Scaling sending
- Abhishek: what breaks first when sends grow 10 times in 3 months? [00:08:41, 00:08:46]
- Alan: mailbox infrastructure and sequencer infrastructure are two separate things. [00:08:55, 00:08:56]
- Alan: a reliable sequencer such as Smartlead is extremely important. [00:08:58, 00:09:00, 00:09:03]
- His reason starts with today's bounce reasons, then the video cuts to the next question. [00:09:06, 00:09:08]

## Daily sending limits per mailbox
- Abhishek: what is good practice for managing a mailbox? [00:09:10, 00:09:12]
- Alan: these rules change day to day. [00:09:23, 00:09:25]
- Alan: in early September Microsoft changed its tenant limits. [00:09:26, 00:09:28]
- Alan: formula with 3 mailboxes per domain: 500 times 3 to the power 0.7, plus 9,500. [00:09:36, 00:09:40, 00:09:44]
- Alan: he gives the full quota as 10,496. [00:09:46, 00:09:47, 00:09:50]
- 500 times 3 to the power 0.7 is about 1,079, so the formula gives about 10,579; his figures do not agree. [00:09:43, 00:09:46]
- Alan: Microsoft allows only 10 percent of the quota in the first month, which is 1,049 emails. [00:09:56, 00:09:58]
- Alan: that is about 30 to 35 emails a day. [00:10:08]
- Alan: sending more than that brings error messages. [00:10:11, 00:10:13]
- Alan: plan around whether the partner gives Google or Microsoft mailboxes. [00:10:17, 00:10:20, 00:10:22]
- Alan: his recommended safe zone is 35 to 40 emails a day, warm-up included. [00:10:25, 00:10:27, 00:10:30]
- Alan: split as 15 cold emails to 25 warm-up emails. [00:10:37, 00:10:41, 00:10:44]
- Alan: within the 15 cold emails, up to 3 can be marked as spam, which is the margin before going over thresholds. [00:10:53, 00:10:58, 00:11:02]

## Domain life
- Abhishek: people report domains lasting 3 months, 6 months or a year. [00:11:11, 00:11:13, 00:11:16]
- Abhishek: he thinks a year is a stretch. [00:11:16, 00:11:17]
- Alan: user number 10 has had mailboxes active since Zapmail's first day in 2024. [00:11:28, 00:11:33, 00:11:36]
- Alan: that user sends in the corporate gifting space. [00:11:41, 00:11:43]
- Alan: that user's domains have delivered well for over two years. [00:11:45, 00:11:47]
- Alan: that user's deliverability has risen over time, with results still improving. [00:11:53, 00:11:55, 00:11:57]
- Alan: domains that are not managed and lack good practice usually last 5 to 6 months. [00:12:01, 00:12:05, 00:12:14]

## AI agents sending email
- Alan: agents sending email is a good signal that it is happening. [00:12:38, 00:12:40]
- Alan: agents lack a strong feedback loop, so with no response they keep pushing without knowing placement or whether inboxes deliver. [00:12:44, 00:12:54, 00:12:59]
- Alan: that takes them further down the rabbit hole. [00:13:01, 00:13:02]
- Alan: inbox filters on the receiving side are AI too and learn which copy is irrelevant or overly personalised (wording not checked). [00:13:16, 00:13:17, 00:13:22]
- Alan: he sees much better results from a strong offer and strong copy, not AI written, sent to a relevant audience. [00:13:28, 00:13:32, 00:13:37]
- Alan: the method he names is spintax plus strong copy and offer. [00:13:34, 00:13:37]
- Alan: start from what is relevant to the outcome you need instead of spray and pray. [00:13:42, 00:13:45, 00:13:49]

## What comes next
- Alan: Zapmail will keep scaling and adding what matters to users. [00:14:13, 00:14:14]
- Alan: Zapmail plans more features that let users run their work through agents, where he sees adoption heading. [00:14:20, 00:14:31, 00:14:33]
- Alan: email has delivered the best outcomes for the longest time, and he has never seen a channel beat it at scale. [00:14:43, 00:14:55, 00:15:01]
- Alan: over the next year filters will get stronger. [00:15:05, 00:15:09]
- Alan: relevance of the audience and the right offer will matter far more than mass sending and hoping for replies. [00:15:10, 00:15:16, 00:15:22]
- Abhishek, agreeing: spray and pray is over; relevance and offer will be key. [00:15:24, 00:15:26]

## Blacklists
- Alan: SURBL is a minor blacklist hitting delivery to secure gateways such as Mimecast and Proofpoint. [00:15:37, 00:15:47, 00:15:51]
- Alan: example of the pattern it targets: main domain abc.com with sending domains like try abc, get abc and abc hq. [00:16:04, 00:16:08]

| SURBL signal | Time |
|---|---|
| Similar domain names | 00:16:34 |
| Forwarding to the same location | 00:16:35, 00:16:37 |
| Registered at the same or similar timestamps | 00:16:39 |
| Registered at the same registrar | 00:16:41 |

- Alan: when these 4 match, they try to blacklist and go after the practice. [00:16:43, 00:16:45, 00:16:48]
- Alan: Heatwave is a very recent blacklist that began in early September. [00:16:56, 00:16:59, 00:17:01]
- Alan: Heatwave aims at outbound practices by listing them. [00:17:06, 00:17:08]
- Alan: a new blacklist appears almost every other day. [00:17:13, 00:17:16]
- Alan: email providers take very few blacklists into account. [00:17:20, 00:17:21]
- Alan: you will know you are on a major blacklist because bounce rate jumps to 90 percent. [00:17:37, 00:17:38, 00:17:41]
- Abhishek: with good practice, the right infrastructure and the right sequencer, there is nothing to worry about. [00:17:45, 00:17:47, 00:17:49]

## Mailbox data security
- Alan: mailbox scraping is a real concern. [00:18:27]
- Alan: they saw it very recently, though it has gone on for some time. [00:18:30, 00:18:34]
- Alan: certain infrastructure providers enter users' mailboxes and scrape warm-up pools and mailing lists. [00:18:35, 00:18:40, 00:18:46]
- Alan: they do it for their own growth and other gains. [00:18:49, 00:18:52]
- Alan: this is another reason cheap is expensive. [00:18:54, 00:18:55]
- Alan: such providers usually come at a lower price. [00:18:57, 00:19:00]
- Alan: if the product is free, you are the product. [00:19:06, 00:19:08]
- Alan: infrastructure is no different; you pay for the service one way or another. [00:19:14, 00:19:18, 00:19:20]
- Alan: the practice has taken a toll on the industry and on customers. [00:19:27, 00:19:31, 00:19:32]
- Alan: Zapmail customers never need to worry about this. [00:19:36, 00:19:38, 00:19:40]

## Side topics
- Alan is founder and CEO of Zapmail, so every Zapmail figure and comparison is about his own product. [00:05:09, 00:07:49, 00:19:38]
- The channel is Smartlead's own; Alan names Smartlead as a reliable sequencer on Smartlead's podcast. [00:09:00]
- Abhishek, the Smartlead host, stresses using the right sequencer (wording not checked). [00:17:49]
- The description links a free Smartlead trial. [description]

## Left out
- Intro clips and music: repeats of later lines.
- Greetings, congratulations, laughter and the sign-off: no information.
- Abhishek's comment that Alan has made this a pure science and his question wording: no information beyond the answers.
- The answer on what breaks first when scaling: cut off in the video after its start.
- Captions say "Close to Close", written Cold to Close.
- Captions say "Outgrow Lab"; this is Outbox Labs, the company Alan founded and the one behind Zapmail. The description names him founder of Zapmail.
- Captions say "Zap Mail", written Zapmail.
- Captions say "SmartLead", written Smartlead.
- Captions say "data limits", written tenant limits, per the description.
- Captions say "Sorbel" and the description "Serbel"; written SURBL, the domain blacklist.
- Captions say "heat wave", written Heatwave, per the description.
- Captions say "warmer pools", written warm-up pools.
- Captions say "Mailgun customers"; context is Alan's own customers, written Zapmail.
- Captions say "syntax"; Whisper has Spintax, written spintax (varying the wording of each email).
- Captions say "constantly promoting"; written as keep pushing, Whisper has "constantly bombarding"; both mean sending on without feedback.
- Captions say "the cop was checking"; read as inbox filters checking on the receiving side.
