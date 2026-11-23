# fonio.ai: master document

Written November 19, 2026 in the same eleven sections as the other company documents. First pass, one research session, no independent reviewer; the study checker and research gate were not run. Evidence labels: **observed** (read on a page), **claimed** (company or third party statement), **inferred** (our reasoning), **unknown**. Every point carries a claim identifier (fo-) or a link, checkable in [the supporting records](../company-research/fonio-ai/).

Ranking rule for problems: size and impact on the company only (decision 237).

Limits stated first. Opened and read: the hiring board data, home page, pricing page, both company press releases, The Next Web, Sacra, the OMR founder interview write-up, one rival comparison. Search excerpts only: review platforms, podcasts, funding outlets. Not reached: the apply form fields, the Deutsche Startups interview (blocked), company blog index (404), LinkedIn, X and YouTube, Trustpilot, employee reviews, rival pricing pages, churn and margin data.

## 1. Verdict and top three problems

fonio.ai is a Vienna company (founded autumn 2024) selling AI phone, WhatsApp and chat agents to small and medium businesses. It says it passed 10 million dollars annual recurring revenue in under 12 months, raised a 17 million dollar seed round in June 2026 at 140 million dollars valuation led by 20VC, and has 10,000 or more customers (fo-04, fo-05). It is hiring a GTM Engineer to own the outbound email engine, 65K to 95K euros (board header) or 80K to 100K euros (description) plus equity.

**Is the role open now: yes.** The hiring board lists it on 2026-11-19, published 2026-08-18 (observed, fo-c01). The apply form was not opened.

**Remote or onsite: conflict, probably onsite in Vienna.** The location label says Remote, but workplace type is OnSite, the text says "based in Vienna" and relocation is offered (observed, fo-c02). Remote is not established; ask before assuming. India eligibility: unknown.

**Verdict: research case, with blockers to check, not a rejection.** Core title, pay inside the band, rich public material. But native level German is a stated must-have and the role wants someone who has personally run dozens or hundreds of mailboxes on Smartlead or Instantly. Location alone does not reject it (decision 207). Applications stay deferred (decision 221). No outreach drafted.

**Largest conditional problems, ranked by size and impact (conditional risks, not proven failures):**
1. Outbound deliverability at 6 to 7 figures a month, after a reported earlier failure with 2,000 domains. Size 5, impact 5; claimed and inferred.
2. Retention below 100 percent with no trial, while hiring about 40 sellers, so lead scoring and routing must work early. Size 5, impact 4.
3. Ten markets with separate languages, data and sender reputation. Size 4, impact 4.

## 2. Company at a glance

| Item | What is known |
| --- | --- |
| Identity | fonio.ai, Vienna, Austria; domain, careers board and press agree (fo-c05) |
| Vertical | AI phone assistants and agents for small and medium businesses |
| Founders | Daniel Keinrath (chief executive), Matthias Gruber (chief technology officer) (fo-03) |
| Funding | 3.9 million dollar angel round December 2025; 17 million dollar seed June 2026 at 140 million dollars; total over 20 million dollars (fo-04) |
| Scale (claimed) | 10 million dollars annual recurring revenue August 2026; 14.2 million euros and about 12,000 customers end September (one source); 7,000 to 12,000 customers depending on source (fo-05, fo-c10) |
| People | about 40 (June), 60 to 80 (August), target 130 to 150 by year end; 88 open postings on the board (fo-06) |
| Pricing | Solo 99, Team 299, Scale from 539 euros a month with included minutes; no free trial (fo-02) |
| Acquisition | fluently (Linz), September 2025 (fo-07) |

## 3. What they are trying to achieve

Stated goal: become the global market leader in AI agents for small businesses, "built out of Vienna" with "US mindset and US intensity" (chief executive quotes, claimed). Targets: 20 to 30 million euros annual recurring revenue by end 2026, net revenue retention 110 percent, 130 to 150 people in ten markets, new offices in New York, Munich, Milan, Paris, London, Warsaw and Barcelona (fo-05, fo-06). Product direction: WhatsApp live, email and chat soon, an own calendar, an AI customer relationship system by end of third quarter, and a full phone system (fo-01; claimed).

## 4. Customers and buying situations

Owner-operated businesses with heavy phone traffic: dental and medical practices, trades, real estate and property management, automotive, retail, hospitality (fo-01; Sacra). Most pay 100 to 300 euros a month (not in the saved evidence files); average about 1,000 dollars a year per customer (Sacra, claimed). Buying path: prospects often call a demo number and talk to the AI, the founder follows up on warm leads, a lead score decides who gets a sales consultation, others buy self-serve with a money-back guarantee (fo-08). Customers shown: MAHLE, YorPower, Holcim, Volkswagen, Magnum logos (not in the saved evidence files) plus small business case studies (claimed, logos only).

## 5. Market and competitors

Full list: `competitors-long-list.yaml`. Groups: developer voice platforms (Vapi, Retell, Bland); enterprise voice (HappyRobot with 150 million dollars raised, Synthflow, Parloa, Sierra, Decagon); European and small business receptionists (Famulor, Ringly, Upfirst, Goodcall); telephony and contact centre incumbents (Aircall, Dialpad, RingCentral, IONOS, Genesys) who can bundle AI; vertical systems of record (Doctolib with Aaron.ai, ServiceTitan) that could lock out or compete; speech infrastructure (ElevenLabs, Deepgram) and model labs. Sacra's risks: commoditised models, vertical lockout, margin pressure, incumbent bundling. Rival authored blogs say fonio is German centred with custom larger pricing; those sources are interested, so weak. The company's own differentiator: its own orchestration layer, European servers, GDPR and EU AI Act compliance (claimed).

## 6. The role and what the employer needs

Own the outbound engine end to end: sending infrastructure to 6 to 7 figures a month, 99 percent or higher deliverability, list building and enrichment, copy, A/B tests, marketing technology and customer relationship stack (observed, `posting-snapshot.md`). Must-haves: deliverability depth (domains, warmup, SPF, DKIM, DMARC), personal experience with dozens or hundreds of mailboxes on Smartlead or Instantly, data fluency, copywriting, analytics, native German. Nice: Clay, Make, n8n, Apollo, HubSpot or Salesforce, Python. Process: four calls including the chief executive and chief technology officer, with a case study discussion. Years of experience: not stated. Evidence need: a working outbound and deliverability build is the likely proof; hypothetical only.

## 7. Ranked problems and gaps

Ranked by size and impact only. Full detail: `problems-and-builds.yaml`, `vertical-research/product-gaps.yaml`.
1. Deliverability at scale after a reported failed attempt (size 5, impact 5). Source: chief executive interview, claimed (fo-08).
2. Sub 100 percent net revenue retention, no trial, large sales hiring wave needing scoring and routing (5, 4). Claimed and inferred.
3. Ten markets, each needing local data, copy and sender reputation; Brazil ads hurt Europe for three weeks (4, 4). Claimed.
4. Tool sprawl (352 tools) with a customer relationship system planned late (3, 3). Claimed.
Also noted: limits on complex requests in reviews (claimed excerpts), margin pressure (Sacra, inferred).

## 8. Conditional build proposals and the evidence decision

All builds are hypothetical, on public or synthetic data, and prove nothing about fonio internals. No outreach is drafted.
1. Deliverability monitoring design with a small working version on synthetic data: placement tests, thresholds, automatic pause rules, cross-check of provider numbers against seed inbox tests.
2. Lead scoring and routing sketch for two markets on public lists.
3. Per-market list and copy template with an A/B log, German first.
4. Stack map and data contract.
Evidence decision: not made. The case study discussion in the hiring process suggests builds 1 and 3 would be the closest match; Rahul decides whether the German and hands-on mailbox gaps make the application worth building for (blockers in section 10).

## 9. Content and channels

Limit: blog index 404, social channels not opened. Observed: the site has blog, webinars, changelog, customer stories and a partner program; press releases in German, English and Italian; the board lists localised content creators in six markets, plus influencer, video, SEO and creative roles. The founder is heavily in earned media (OMR, Startbase, TEDAI, Deutsche Startups) and posts milestones on LinkedIn (claimed, excerpts). Paid social has been used since 2024. Read: a creator led, localised, high volume brand machine; outbound is being added beside it. Details: `content-analysis.yaml`.

## 10. Open questions, reclassified candidates and next actions

Open questions: is the role truly onsite in Vienna and is remote possible for a non-EU candidate; is native German a hard filter; was the earlier domain failure under the current team; real customer count and the 8 week doubling claim; how much outbound is live today. Blockers for Rahul to answer: German level; any hands-on experience with multi-domain sending. Reclassified candidates: the board also lists a Marketing Engineer (Vienna, secondary location Remote) and Forward Deployed Engineer roles (some remote in the European Union); not researched here. Next actions: read the application form, open the company social channels, check Kununu and Glassdoor, decide whether to build item 1.

## 11. Source map and research record

Sources: `vertical-research/sources.yaml` (fourteen entries, with the not-reached list). Claims: `claims.yaml` (fo-c01 to fo-c17). Findings: `findings.yaml`. Competitors: `competitors-long-list.yaml`. Gaps: `product-gaps.yaml`. Adversarial test: `adversarial-test.yaml` (eight tests, three unresolved or needing Rahul). Raw board data: `company-research/fonio-ai/raw/ashby-board.json`. Review status: first pass, no independent review claimed.

### Fact check notes (2026-11-19)

First pass review against saved evidence. Items not fixed in place:

- Quotes built out of Vienna and US mindset and US intensity, new offices in Milan and Paris, and an own calendar by the end of the third quarter are not in the saved evidence.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01 Ashby board interface: https://api.ashbyhq.com/posting-api/job-board/fonio?includeCompensation=true
- s-02 apply page; renders by script: https://jobs.ashbyhq.com/fonio/f1b58a35-d9c9-43bb-958a-c1496329b991
- s-03 home page: https://www.fonio.ai
- s-04 pricing page: https://www.fonio.ai/pricing
- s-05 seed round press release 2026-06-09: https://www.fonio.ai/en/news-cool-stuff/pr-14mio-seed-funding-20vc/
- s-06 10 million dollar release 2026-08-11: https://www.fonio.ai/en/news-cool-stuff/fonio-ai-surpasses-10-million-arr-in-under-12-months-and-grows-to-more-than-80-employees
- s-07 independent press: https://thenextweb.com/news/fonio-ai-10-million-arr-vienna-voice-ai
- s-08 analyst estimates: https://sacra.com/c/fonio-ai/
- s-09 founder interview write-up with growth channels: https://omr.com/de/daily/tech-check-staffel-2-fonio
- s-10 rival authored comparison: https://www.ringly.io/blog/fonio-ai-alternatives
- s-11 rival authored comparison: https://www.famulor.io/blog/the-best-fonioai-alternative-2026-a-detailed-comparison-of-ai-phone-assistants
- s-12 review platforms: https://www.capterra.com/p/10025797/fonio-ai/reviews/ and https://omr.com/de/reviews/product/fonio-ai/all
- s-13 interviews: https://www.startbase.com/mediathek/future-weekly/522-daniel-keinrath-ueber-voice-ai-reko-35f403c014/ and the Jungunternehmer podcast episode
- s-14 angel round: https://www.vestbee.com/insights/articles/fonio-ai-secures-3-m
- from opportunity.yaml: https://jobs.ashbyhq.com/fonio/f1b58a35-d9c9-43bb-958a-c1496329b991/application
