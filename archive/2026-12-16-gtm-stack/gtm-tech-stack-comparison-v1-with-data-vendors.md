# GTM tech stack: map and comparison

Written 2026-12-16. No sign-ups, no purchases, nothing sent. Prices in USD per month unless stated.
Source tags: **L** = local Workspace file (date given), **W** = web page read today (vendor page = vendor's own claim; roundup = third party, often an affiliate). **?** = not verified.

## 1. What was already in the Workspace (searched first)

| Finding | File | Date |
|---|---|---|
| Tool demand across 302 job postings: Clay 166 (55%), n8n 107, Zapier 87, Apollo 56, ZoomInfo 39, Instantly 14, Smartlead 13, Lemlist 12, Make 4 | Brain/MACHINE/knowledge/gtm-demand-map.md and gtm-map/notes/gtm-skills-tools.md | Oct to Nov 2026 |
| Clay full study incl. pricing (Free 0, Launch from 54 annual, Growth from 185 annual; site FAQ conflicts) | Work/job-hunt/master_docs/clay.md | 2026-11-14 |
| Waterfall enrichers: BetterContact (Starter 15 for 200 credits), FullEnrich (Pro 55 for 1,000), LeadMagic (Essential 99 for 5,000), Clay waterfall | master_docs/bettercontact.md | Nov 2026 |
| Lemlist (Email 55/mo yearly) and one-line mentions of Instantly (about 30, one vendor table) and Smartlead | master_docs/lemlist.md | 2026-11-14 |
| Treg = tool catalog gateway (treg.to), set up Oct 2026, 1.00 promotional credit; Deepline, ColdIQ, Nowoslawski (Clay, Smartlead, Prospeo, Zapmail) as people and repos to follow | archive .machine/chats/2026-10-19-treg-setup, Building/x-substack-tool-order/tools.yaml, gtm-reading-and-follow-list-2026-11-18.md | Oct to Nov 2026 |
| Twenty (open source CRM) and self-hosted n8n as zero-cost practice tools; "data layer" as a skill area | master-foundation.md, gtm-demand-map.md | Oct to Nov 2026 |
| **Not found locally:** Unify, Loopster, Email Bison, nRev, mailbox providers, any side-by-side comparison, any current Instantly or Smartlead pricing | | |

Gap research: 9 searches plus official-page fetches. Local prices older than a month were replaced by web where the vendor page was readable.

## 2. Name check (voice call spellings)

| Said | Matched to | Confidence |
|---|---|---|
| Treg | treg.to, tool catalog gateway for agents ("OpenRouter for agent tools") | High: already installed once per local notes |
| Deepline | deepline.com, Aero AI Labs (not deepline.dev or .ai, which the page says are other companies) | High |
| Loopster | Loopster, table-style enrichment workspace from the HeyReach team | Medium: only a competitor's review page found |
| Cold IQ | ColdIQ (coldiq.com), outbound agency now selling a Unified API and data subscription | High |
| Email Bison | EmailBison (emailbison.com) | High |
| Unify | Unify GTM (unifygtm.com) | High |
| nRev | nRev AI (G2 lists it as Nurturev); not the same as Revenue.io | Medium |

## 3. Bigger picture: the stack in layers

```
1 DATA        who and what to target: contact and company data, signals, enrichment
   Apollo, ZoomInfo, Clay (data credits), BetterContact, FullEnrich, LeadMagic, Prospeo, Deepline, Treg, ColdIQ API
2 ORCHESTRATION   logic that moves rows between steps: tables, workflows, agents
   Clay, n8n, Zapier, Make, Deepline plays, Claude Code + skills, Loopster
3 AI WRITING AND RESEARCH   personalization, scoring, summaries
   Clay (Claygent), Unify, nRev, Loopster agents, Claude itself
4 SENDING + DELIVERABILITY   sequencer, warmup, rotation, reply handling
   Instantly, Smartlead, EmailBison, Lemlist
5 INFRASTRUCTURE   domains and mailboxes
   Zapmail, Mailforge, Inframail, Infraforge (Smartlead and Instantly also resell mailboxes)
6 SYSTEM OF RECORD   CRM
   HubSpot, Salesforce, Twenty (open source)
ALL-IN-ONES cut across 1 to 4: Unify, nRev, Apollo, Lemlist
AGENCY-TURNED-SAAS: ColdIQ, Growth Engine X (skills library); sell the know-how as a product
```

Practical reading for Rahul: the market splits into **bundles** (Unify, Apollo, nRev: one login, less control) and **parts you wire together** (Deepline or Clay for data, n8n or Claude Code for logic, Instantly or EmailBison for sending, Zapmail for mailboxes). Job postings ask for the second kind far more often (L: Clay 55%, n8n 35%, Instantly or Smartlead about 4% each, Unify and Loopster 0%).

## 4. Comparison table

| Tool | Category | Biggest strength | Covers data | Orchestration | AI writing or research | Sending with deliverability | Pricing model, entry price | API or MCP for Claude | Why it wins its niche, and who it does not serve | Volume fit |
|---|---|---|---|---|---|---|---|---|---|---|
| **Clay** | Data + orchestrator | Spreadsheet-style table over 75 to 200+ providers (counts differ) (L) | Yes, resold providers | Yes, core product | Yes (Claygent) (L) | Sequencer exists; not its strength (L, ?) | Credits, two meters. Free 0; Launch from 54 annual (L; site FAQ says 185, conflict); Growth from 185 annual (L) | ? Not checked this round | Wins on breadth and the template ecosystem; most asked for in jobs (55%). Serves agencies and ops builders; poor for small teams who burn credits, steep learning curve (L) | Thousands to low hundreds of thousands of rows |
| **Apollo** | Data + all-in-one | Large contact database with sequencing in one seat | Yes | Light | Some (AI features on Professional) (W vendor) | Basic email sequencing (W vendor); deliverability ? | Per seat plus pooled credits that do not roll over. Free plan exists; **paid prices not shown on page, unverified** (W vendor) | API only on Custom plan; an Apollo MCP exists, plan not stated (W vendor) | Wins for low-cost seller prospecting. Not for heavy multi-mailbox cold sending or custom pipelines | Individual reps to mid-size teams |
| **ZoomInfo** | Data | Enterprise data, intent, org charts | Yes | Via platform | Some ? | No | Annual contract, quote only ? | ? | Wins in large sales orgs with budget; does not serve solo builders or low-budget teams. **Not researched this round** (only demand count 39 jobs, L) | Enterprise |
| **BetterContact** | Data (waterfall) | Pay only for valid results across 20+ providers (L) | Yes | No | No | No | Credits. Starter 15 for 200; Pro from 49 for 1,000; Enterprise from 799 (L, Nov 2026, ? current) | Has API and a Clay column (L) | Wins on simple pay-per-valid-email waterfall. Not for full workflows | Small to mid lists |
| **FullEnrich / LeadMagic** | Data (waterfall) | Same waterfall idea; LeadMagic API-first (L) | Yes | No | No | Email validation | FullEnrich Pro 55 for 1,000 credits; LeadMagic Essential 99 for 5,000 (L, Nov 2026, ?) | LeadMagic API-first (L) | Same niche as BetterContact | Small to mid |
| **Deepline** | Data layer + agent-callable plays | Built for Claude Code and similar agents: CLI, MCP, OpenAPI; 33 named integrations (W vendor) | Yes, via your own keys (BYOK) or managed credits | Yes, "plays" run from CLI | Agent does the AI part | **No.** Pushes to Instantly, Lemlist, HeyReach, Smartlead (W vendor) | BYOK, or managed credits priced per operation; **no dollar figures published on the page read** (W vendor) | **Yes: CLI (npm), remote MCP, OpenAPI** (W vendor) | Wins as the Clay alternative for people who live in Claude Code. Does not serve non-technical users who want a table UI | Any; cost control via monthly caps |
| **Treg** | Data gateway (pay per call to many vendors) | One token reaches vendors incl. Apollo, Hunter, LeadMagic, PDL, Coresignal; no subscription, no seats (W vendor + third-party mirror) | Yes, **resold from vendors**, not its own database | No (no tables, no workflow) | No | No | Prepaid balance, per call. Examples (Treg-published): work email about 0.005 to 0.025; verification 0.006 to 0.012; Apollo-backed enrichment 0.026; 1.00 free credit once (W vendor, ? current) | **Yes: CLI, HTTP, MCP** (W vendor; L: set up Oct 2026) | Wins for ad hoc, low-volume data pulls with no accounts. Does not give you a table, scheduling, or sending; phone, job-change and funding coverage are weak by its own notes | Low to medium; spend caps default 1 per call |
| **Unify GTM** | All-in-one (signals + data + agents + sequencing) | Signal-triggered plays with built-in data (1.1B+ people, 40+ sources) (W vendor) | Yes | Yes (plays, Business plan) | Yes (AI copy, AI research) | 1 mailbox per seat; managed mailboxes 25 each on Business only (W vendor) | Per seat plus credits. Free; Base 20/seat; Pro 60/seat; Business custom (W vendor) | **Open API with webhooks only on Business**; MCP not mentioned (W vendor) | Wins for a sales team that wants signals to trigger outreach in one tool. Not for builders who want to own the stack or send at agency volume | Small to mid sales teams |
| **Loopster** | All-in-one table workspace (Clay-like) | Free own-database contact data on every plan; MCP table control (W, competitor's review page) | Yes: own database plus waterfall of 50+ paid vendors | Yes (Functions, saved workflows) | Yes (Loopgents) | **No sending** (W, same page) | Launch 179; Scale 449; Unlimited 1,299 (W, competitor page; **verify on loopster site**) | **MCP table management, including Claude Code** (W, competitor page) | Wins on price vs Clay and agency client workspaces (Unlimited). Very new, 2 G2 reviews, "verified" method unstated (W) | Up to 50k to 200k rows per table |
| **nRev** | All-in-one (AI revenue agents) | Playbooks for lead finding, scoring, routing, outreach for RevOps (W roundup) | Partly: own database not stated | Yes | Yes | Sending infrastructure not named (W roundup) | Credits. Nudge 149; Growth 399; Scale 999; Done-for-you 2,499 (W roundup, affiliate page, **verify**) | API and MCP not stated | Wins for RevOps teams wanting managed playbooks. Evidence is thin; no local or job-market presence | Small to mid |
| **n8n** | Orchestrator | Self-hostable, code-friendly workflow engine; 35% of jobs (L) | No | Yes, core | Via AI nodes | No | Self-host free; cloud pricing ? (L: used as zero-cost practice tool) | Has API; MCP ? | Wins for custom logic at no tool cost. Not for non-technical teams | Any |
| **Instantly** | Sending + deliverability | Unlimited mailboxes, warmup, volume plans (W official) | Add-on credits plan only (lead credits) | Basic | Basic | Yes: warmup, reputation protection, bounce detection; deliverability agent from Hypergrowth; dedicated IP rotation from Light Speed (W official) | Outreach: Growth 47 (5,000 emails, 1,000 contacts); Hypergrowth 107 (125,000 emails, 25,000 contacts); Light Speed 358 (500,000 emails). Credits plans separate (W official) | **API on all plans**; MCP not mentioned on page (W official) | Wins on price per sent email for agencies and solo operators. Not for people who need data enrichment inside it | 5k to 500k emails a month |
| **Smartlead** | Sending + deliverability | Unlimited mailboxes, mailbox purchase add-on, private servers (W official) | Verification add-on only | Basic | Basic | Yes: warmup pools, SmartServers (39 per server add-on), buy mailboxes from 4.50 each (W official) | Base 39 (32 annual; 2,000 contacts, 6,000 sends, **no API**); Pro 94; Unlimited Smart 174; Unlimited Prime 379 (500,000 sends) (W official) | **API from Pro**; MCP not mentioned on page (W official) | Wins for agencies managing many clients and mailboxes. Cheapest plan has no API, which blocks Claude control | 6k to 500k sends |
| **EmailBison** | Sending + deliverability | Dedicated IPs and isolated infrastructure, unlimited leads and teammates (W official) | No | Basic (sequences, A/B tests) | No | Yes: dedicated IPs, warmup, bounce protection, EmailGuard (W vendor; no measured results published) | One plan: 599 for 500,000 emails; extra volume in buckets, price not shown (W official) | **Full API**; MCP not mentioned (W official) | Wins for agencies sending at volume who want to avoid shared-IP reputation. Poor value under about 100k emails a month | 100k to 500k+ emails |
| **Lemlist** | Sending, multichannel | Email plus LinkedIn and calls in one sequence (L) | Small built-in database | Sequences | Some | Yes, warmup | Email 55/mo yearly; Multichannel 87 per user yearly (L, 2026-11-14) | Has API (L) | Wins for small teams who want multichannel. Not for pure volume at low price | Small |
| **Zapmail** | Mailbox + domain provider | Google Workspace mailboxes provisioned with SPF, DKIM, DMARC set up (W roundup from rival vendor) | No | No | No | Provides the mailboxes; deliverability figures are the founder's own (W roundup) | Starter 39 for 10 mailboxes; Growth 99 for 30; Pro 299 for 100; domains 15 a year (W roundup, **verify**) | API or MCP not stated | Wins for 10 to 50 Google mailboxes with Instantly, Smartlead or Lemlist. Not for Microsoft 365 or 100+ inboxes (W roundup) | 10 to 100 mailboxes |
| **Other mailbox providers** | Mailbox + domain | Mailforge, Inframail, Infraforge, InboxKit and others sell the same service | No | No | No | Same | **Not priced here**: only listed by name; compare when buying | ? | Pick on mailbox price and renewal terms; do not trust rival-written comparisons | |
| **ColdIQ** | Agency turned SaaS | Cold email know-how packaged: free GTM Skills repo, data subscription (50+ providers), Unified API in beta (W vendor) | Yes, via one subscription | Via Claude Code skills and SOPs | Yes | Not its own sender | Unified API: no price published. Free tools; up to 1,450 free credits on new accounts (W vendor) | **MCP server and a Claude Code approach** (W vendor) | Wins on playbooks and community plus data in one place. Claims (275+ clients, 7M ARR) are self-reported. Agency still serves clients with done-for-you; the product is unproven | Not stated |

## 5. Read this before quoting numbers

- Vendor pages were read as stored copies dated 2026-12-15 to 12-16; prices change. Re-check before any buying decision.
- Apollo and ZoomInfo paid prices are **not** in this table on purpose: no clean first-party number was read.
- Instantly local note (about 30) is older and lower than the official Growth price (47). Web wins.
- "MCP not mentioned on page" does not mean no MCP exists; it means this page did not say so.
- Loopster, nRev, Zapmail came from competitor or affiliate pages. Treat as leads, not facts.

## 6. Suggested next step

For Rahul's pitch (one person running what a team does) the stack to show is: **Claude Code + Deepline or Treg for data + n8n for logic + Instantly or Smartlead for sending + Zapmail for mailboxes + Twenty as CRM.** Everything in that chain has an API or MCP Claude can drive, and it matches the 55% Clay / 35% n8n job demand. Next small research if useful: first-party Apollo, ZoomInfo and n8n pricing, and Loopster's own pricing page.

## 7. Treg follow-up (2026-12-16): can it replace the data layer?

**What Treg is (treg.to, own docs, read today).** A gateway: one token, pay per call, to 4,300 to 4,400 tools from 150+ providers (its own pages disagree on the count). Not its own people database. People tools (`treg.people.email.find`, `.phone.find`, `.email.verify`, `.search`) route to the cheapest vendor, fall back on a miss, and bill the answer. A third-party mirror of its catalog lists Hunter, Apollo, LeadMagic, Coresignal, PDL, Lusha, Diffbot and The Companies API behind it. So **Apollo and Clay's providers are inside Treg, billed per call, with no seat fee.**

**Access and limits.** CLI, HTTP and MCP; per-call price ceiling (default 1 per routed call); daily member spend cap; a free 1.00 credit once; a 429 can pause its people tools for up to an hour. Your own provider keys are used first and cost nothing extra.

**What it covers well.** Work email finding and verification, company enrichment, people search by title and place, post engagers, lookalikes. Treg's own cost bench: email 0.0056 per correct email vs Clay 0.0395 and Deepline 0.0924 (**self-published, one 292-person test, unverified**).

**Gaps, from Treg's own notes and a competitor review.**
- Found emails and phones are "best match, not confirmed"; verify before sending.
- Phone: no provider named. Job changes: five databases missed the new employer for 68% of records. Funding: no round newer than May 2025 in one test. Tech filters: 4 of 10 companies not on platform.
- Crunchbase and Semrush only run on your own key; capacity ran out on some finders; accuracy numbers are Treg's own traffic.
- It does not replace what Clay is for: tables, waterfall setup, scheduling, CRM sync. A reviewer says Clay "still does more of this for you out of the box."

**Answer to the question.** Your hearing is half right: Treg removes the **subscription** for data, not the data layer. The layer still exists; Treg is now the cheapest way to buy it per call. So:
- Keep "Data" in the stack map (layer 1), but mark **Treg as the default source** and Apollo, ZoomInfo, BetterContact, FullEnrich, LeadMagic as vendors reachable through it or directly.
- In the table, individual data-vendor rows are low value for you. Suggested trim: keep Clay (orchestration), Deepline and Treg (agent-callable data), drop or fold Apollo, ZoomInfo, BetterContact, FullEnrich and LeadMagic into one line "data vendors, reachable via Treg". I left the full rows above until you say yes.
- Open risk: coverage for phone numbers, job changes and funding. Test Treg on 20 real names before relying on it. Needs your OK to spend any of the free 1.00 credit.

Sources: treg.to llms.txt, skill.md, gtm-engineering.md, compare (read 2026-12-15/16, stored copies); eesel review (competitor to Treg's niche, repeats Treg figures); treg.industrialinfo.com mirror (third party, unconfirmed). Local: treg setup notes (Oct 2026).
