# PubNub: master document

Review update, November 15: bounded competitor-table and changed-passage checks passed. Earlier first-pass review labels describe historical scope; full company-study gates and complete source coverage remain incomplete.

Review status: saved-evidence consistency and reading-document corrections passed independent review. External source coverage and full company-study gates remain incomplete. Company claims, hypotheses and unresolved questions retain their labels.

Written November 14, 2026 in the same eleven sections as the other company documents. Facts come from one research session. The role record was read in full from the public Greenhouse board interface; the pricing page, homepage, blog index and Blocks.ai launch post were fetched through a summarizing reader; funding, headcount, reviews and rivals are search excerpts or one rival-authored article. Source evidence is retained in [the supporting records](../company-research/pubnub/). Evidence labels: **observed** (read), **claimed** (company, rival or third party), **inferred** (our reasoning), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Limits, stated first: first pass. First-pass research was unreviewed. The apply page and the board interface disagree about whether the role is open (section 6). G2, Reddit, Hacker News, X, LinkedIn, rival sites, documentation and the application form were not read (section 11).

## 1. Verdict and top three problems

PubNub (pubnub.com) sells real-time messaging and data infrastructure for developers: publish and subscribe messaging, presence, storage, serverless functions, software development kits, and since July 8, 2026 Blocks.ai, a network that makes artificial intelligence agents reachable and callable. It claims over 2,000 customers and a 99.999 percent service level agreement (company claims). The role is Senior go to market Engineer in the Growth department, remote Poland, business to business contract, Polish zloty 12,000 to 22,000 net plus value added tax a month, first published November 4, 2026.

**Verdict: research case only; this contract posting is outside the current employment target.** The title and responsibilities match the target, but full-time business-to-business contracting is still contract work; the duties include agents, automation, enrichment, integrations and production software. These align with the target responsibilities; no comparative applicant priority is established. Pay is shown. Open items: India eligibility for a Poland contract is unknown, senior engineering proficiency remains unverified for Rahul, who reports basic assisted coding, and the role's openness needs a browser check. Location alone never rejects (decision 207). Applications stay deferred (decision 221).

**Largest problems** (ranked by size and impact, evidence types in section 7):
1. **Blocks.ai needs adoption on both sides** of a new network, with named customers and pricing not found in the inspected launch material; sampled launch attention does not measure adoption (observed, inferred impact).
2. **Self serve activation and pricing predictability**: per user pricing with allowances that rivals and reviewers call opaque (claimed).
3. **Technical evaluations against rivals**: a rival claims stronger ordering and latency (rival claim, untested).

## 2. Company at a glance

| Item | Fact | Evidence |
| --- | --- | --- |
| Product | Real-time infrastructure: publish and subscribe, presence, storage, Functions, Illuminate, DataSync (2026-09-07), Model Context Protocol server, Blocks.ai | observed |
| Founded, base | 2012; San Francisco; offices London and Katowice | claimed |
| Funding | about 134 million dollars; Series E 65 million led by Raine, November 2021; no 2026 round found | claimed |
| People | 119 to 147 depending on source; unknown which is current | conflict |
| Revenue | not published; estimates 3.4 to 46.2 million dollars | conflict |
| Customers | over 2,000; DAZN, Swiggy, Ticketmaster, Autodesk, Logitech, Yelp, Scopely, GCash | claimed |
| Pricing | Free 200 users; Starter 98 dollars a month for 1,000 users; Pro custom | observed |
| Open jobs | five on 2026-11-14, all Poland remote | observed |

Customer results are company claims: DAZN 212 million requests per minute at the International Federation of Association Football Club World Cup 2025, Swiggy up to 70 percent of tickets automated.

## 3. What they are trying to achieve

Observed: the homepage positions PubNub as the network under interactive apps; the newest bet is Blocks.ai, described as the control plane and networking layer for artificial intelligence agents, built on the same backbone, with open source software development kits. The chief executive is quoted saying the network lets people connect, call and share without rebuilding. The blog is about half artificial intelligence and agent topics, and the product lists an Model Context Protocol server and agent skills.

Inferred: the company is trying to move from messaging for chat and live events to being infrastructure for agent traffic, and four of five open roles support that push. Whether the core business is growing is unknown.

## 4. Customers and buying situations

Claimed buyers: media and sports streaming (DAZN), food delivery and customer service (Swiggy), ticketing, design software, payments (GCash), gaming (Scopely, Pocket Gems), healthcare (ManaDr, 250,000 patients reached). Use case pages listed include chat, live audience engagement, collaboration, device control, geolocation and dispatch, real-time workflows.

Buying situations (inferred from pricing and product): a developer signs up free and builds a prototype; a team outgrows 200 users and takes Starter; a larger buyer asks for security, uptime and support tiers on Pro. A fourth, new buyer is the agent builder using Blocks.ai, where a buying path or price was not established in the inspected material. Enterprise buyers run a security review (Service Organization Control 2, Health Insurance Portability and Accountability Act, General Data Protection Regulation claimed). Customer outcomes carry no independent verification.

## 5. Market and competitors

Full table: `competitors-long-list.yaml`. Honest caveat: only Ably, Pusher and Firebase were described in a page read, and that page was written by the Ably co-founder, who discloses the conflict.

Claims about PubNub from the rival article: Hypertext Transfer Protocol based transport, no guaranteed ordering, unpredictable cost, uneven software development kit quality. It also gives different figures from the homepage (99.95 percent service level agreement, 70 plus software development kits); the conflict is unresolved. Blocks.ai rivals (agent registries and gateways) were not searched.

The offer column includes pricing when that is what the source recorded; price is not funding. Funding, pricing and company claims below retain their saved evidence limits. A source link proves what was recorded or published, not current accuracy, product performance or a full stage match. Product overlap and buyer fit are analytical inferences.


| Alternative | Offer and funding as read | Serves | Edge or limit | Label |
| --- | --- | --- | --- | --- |
| Ably | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | direct; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown; [source](https://websocket.org/comparisons/managed-services/) [saved entry: Ably](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Pusher Channels | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | direct; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown; [source](https://websocket.org/comparisons/managed-services/) [saved entry: Pusher Channels](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Firebase Realtime Database and Firestore | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | adjacent; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown; [source](https://websocket.org/comparisons/managed-services/) [saved entry: Firebase Realtime Database and Firestore](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Stream | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | direct (chat and feeds); product peer only, stage match unconfirmed | excerpt;  [saved entry: Stream](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Sendbird | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | direct (chat); product peer only, stage match unconfirmed | excerpt;  [saved entry: Sendbird](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Twilio | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | adjacent; product peer only, stage match unconfirmed | excerpt;  [saved entry: Twilio](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| TalkJS | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | direct (chat); product peer only, stage match unconfirmed | excerpt;  [saved entry: TalkJS](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Velt | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | adjacent; product peer only, stage match unconfirmed | excerpt;  [saved entry: Velt](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Liveblocks | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | adjacent; product peer only, stage match unconfirmed | excerpt;  [saved entry: Liveblocks](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Scaledrone | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | direct; product peer only, stage match unconfirmed | excerpt;  [saved entry: Scaledrone](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Google Cloud Pub/Sub | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | adjacent; product peer only, stage match unconfirmed | excerpt;  [saved entry: Google Cloud Pub/Sub](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Agora | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | adjacent; product peer only, stage match unconfirmed; recalled lead, verify before relying on it | recalled;  [saved entry: Agora](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Supabase Realtime | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | adjacent; product peer only, stage match unconfirmed; recalled lead, verify before relying on it | recalled;  [saved entry: Supabase Realtime](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Cloudflare Durable Objects and Workers | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | adjacent; product peer only, stage match unconfirmed; recalled lead, verify before relying on it | recalled;  [saved entry: Cloudflare Durable Objects and Workers](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Socket.IO and Centrifugo (self hosted open source) | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | substitute; recalled lead, verify before relying on it | recalled; [source](https://www.pubnub.com/) [saved entry: Socket.IO and Centrifugo (self hosted open source)](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Amazon AppSync, Amazon Internet of Things Core and Azure Web PubSub | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | adjacent; product peer only, stage match unconfirmed; recalled lead, verify before relying on it | recalled;  [saved entry: AWS AppSync](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |
| Agent networking layers (agent to agent protocols, MCP gateways, agent registries) | Offer not established in saved entry; funding not established | Buyer segment not established in saved entry | Blocks.ai competitors; product peer only, stage match unconfirmed; recalled lead, verify before relying on it | recalled;  [saved entry: Agent networking layers (agent to agent protocols, MCP gateways, agent registries)](../company-research/pubnub/vertical-research/competitors-long-list.yaml) |

Wider list and retrieval limits: [competitor evidence](../company-research/pubnub/vertical-research/competitors-long-list.yaml) and [source record](../company-research/pubnub/vertical-research/sources.yaml). This table reorganizes saved evidence; no new rival-page check is implied.

## 6. The role and what the employer needs

Role: Senior go to market Engineer, Growth department, requisition 532, remote Poland, full time business to business, Polish zloty 12,000 to 22,000 net plus value added tax a month (observed). Reporting line, team and interview process are not stated. No application questions were returned.

Needs (observed): artificial intelligence agents and workflow automations for go-to-market; internal apps and integrations for prospecting, account research, lead enrichment, campaign execution and customer intelligence; customer relationship management system and marketing automation integrations; web apps and website infrastructure for Marketing and Growth; large language model application programming interfaces and artificial intelligence coding assistants; production quality; adoption measurement. Requires strong professional engineering, JavaScript or TypeScript, React or Next.js, application programming interfaces, large language model applications and prototype to production. No years stated. Nice to have: Salesforce, Claude Code or Cursor, agent skills.

**Is it open now?** Conflict. The apply page, read through a summarizer, said "no current openings". The Greenhouse board interface lists the job and four others, last updated November 9, 2026. Likely script rendering on the careers page; not proven. Check in a browser.

Fit notes: matches the target work closely. Capabilities unverified: senior production engineering, reliability and customer-system depth; independent execution evidence was not inspected. Unknown: India eligibility and contractor setup; conversion of the pay band to a yearly dollar figure (not checked, so the sixty thousand floor is untested).

## 7. Ranked problems and gaps

Ranked by size and impact only. Full text in `problems-and-builds.yaml` and `product-gaps.yaml`.

1. **Blocks.ai adoption** (observed absence plus inferred impact): generally available July 8, 2026; 39 Product Hunt upvotes; no customers or pricing named in inspected launch material; the public example is a playful one.
2. **Self serve activation and pricing predictability** (claimed): per user pricing, allowance overages, an activation manager being hired.
3. **Losing technical evaluations** (rival claim, untested): ordering, transport and latency.
4. **Content disconnected from measured pipeline** (inferred): steady weekly posting, more content hiring.
5. **Requested data quality and prospecting automation** (observed duties; present process quality unknown).
6. **Thin social proof** (observed absence): 17 to 24 G2 reviews, no named Blocks customers found in the inspected sample.

## 8. Conditional build proposals and the evidence decision

Select the three highest-ranked conditional problems because of their potential company impact. The unrestricted inventory remains in section seven and the supporting records. None is a verified unmet need or an authorized build.

1. **Blocks network adoption signal system.** Join publisher and caller activation to account signals and reviewed routing. Needs product telemetry and agreement on activation; public launch attention cannot validate demand.

2. **Activation and cost signal system.** Join measured usage to published rate units and test bill forecasts against known invoices. Needs account usage; a simulation cannot establish conversion impact.

3. **Reproducible technical comparison.** Test defined ordering, failure and latency cases against relevant alternatives. Vendor claims are the starting hypotheses, not measured losses.

Rahul has no employment or internship history and reports basic coding with substantial assistant help. Specific tool proficiency, independent execution and commercial results remain unverified unless inspected. Access and test difficulty do not reduce the problem rank. Secfix remains the active demonstration; applications and interview preparation remain deferred.

## 9. Content and channels

Observed: about one blog post a week (nine posts September 1 to October 25, 2026), four on artificial intelligence, two on Blocks.ai; 1,248 posts in the archive; Model Context Protocol server, skills, llms.txt and prompt templates act as content. A Developer Content Marketing Manager and a Developer Advocate for Blocks.ai are being hired. Not reached: social accounts, video, engagement numbers. Detail: `content-analysis.yaml`.

Angle for Rahul (draft only): publish an agent on Blocks Network, or a post about automating account research for a developer infrastructure vendor.

## 10. Open questions, reclassified candidates and next actions

Questions (unknown, not rejections): Is the role open in a browser? Are candidates outside Poland considered, and can a contractor from India invoice? Years of experience expected? Pay in dollars per year? Reporting line and team? Is the core business growing? Is the Blocks.ai team separate from Growth?

Reclassification: exclude this contract posting from employment application targets; retain the company research. Location is a separate constraint, not the reason for exclusion.

Next actions (for Rahul): open the careers page in a browser and confirm; read the documentation and Blocks.ai site; retain the conditional Blocks proposal for later study; no new build starts; check the pay conversion. No outreach has been made.

Current action: continue public-source verification of the decision-changing gaps above. No cold location question, application, interview exercise or new build starts from this document. Any later company question follows relevant work, sharing by Rahul and a response. Contract and freelance postings remain excluded from employment targets.

## 11. Source map and research record

| Source | State |
| --- | --- |
| Greenhouse board list and role record | read in full |
| pricing, homepage, apply page, blog index, Blocks.ai post | fetched, summarized by reader |
| search excerpts: launch coverage, funding, rival comparisons, reviews | excerpts |
| rival comparison article by Ably co-founder | summary, biased |
| four sibling roles | read in part |

Files: `opportunity.yaml`, `company.yaml`, `posting-snapshot.md`, `raw/`, `vertical-research/` (sources, claims, findings, competitors-long-list, product-gaps, adversarial-test). Adversarial test result: verdict unchanged; main surviving risks are the senior engineering bar, openness and eligibility.

Not reached: G2, Capterra, Reddit, Hacker News, X, LinkedIn, rival sites, documentation, status page, Blocks.ai site, application form, any financial filings. The original research was unreviewed when written.

### Direct source links and retained evidence

- [Greenhouse board list, five jobs](https://boards-api.greenhouse.io/v1/boards/pubnub/jobs): read in full.
- [Role record and posting text](https://boards-api.greenhouse.io/v1/boards/pubnub/jobs/8349130): read in full.
- [Pricing page](https://www.pubnub.com/pricing/): fetched.
- [Homepage](https://www.pubnub.com/): fetched.
- [Apply page](https://www.pubnub.com/company/careers?gh_jid=8349130): fetched.
- [Blog index, first page of nine posts](https://www.pubnub.com/blog/): fetched.
- [Blocks.ai launch post](https://www.pubnub.com/blog/introducing-blocks-ai-control-plane-network-layer): fetched.
- [Managed real-time services comparison written by the co-founder of Ably (disclosed conflict)](https://websocket.org/comparisons/managed-services/): fetched.

Retained checks: [posting snapshot](../company-research/pubnub/posting-snapshot.md), [source ledger](../company-research/pubnub/vertical-research/sources.yaml), [claim ledger](../company-research/pubnub/vertical-research/claims.yaml), [problem inventory](../company-research/pubnub/problems-and-builds.yaml), [content findings](../company-research/pubnub/content-analysis.yaml).

Evidence interpretation: a listing proves public presence, not active screening. A requested duty does not establish an absent system. A missing item in an inspected page sample does not establish company-wide absence. Company-published customer quotations remain company claims. Opinions about buyer or hiring-manager motivations are inference, not observed human evidence.
