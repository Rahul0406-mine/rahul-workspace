# 3 key systems GTM engineers build (condensed)

Source: David Walker-Dobson, David Walker-Dobson - GTM Engineer, YouTube, 2026-01-26, 11:46. https://www.youtube.com/watch?v=orVVn-APQMI (slides: https://growandautomate.kit.com/771d36f028)
What it is: a high-level overview of go-to-market engineering architecture, covering CRM enrichment, inbound and outbound systems.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- The architecture has three layers: system of record, intelligence and enrichment, then automation and governance. [00:24, 00:53, 02:55]
- The CRM should be a source of truth but need not hold the whole total addressable market (his opinion). [01:21]
- CRM enrichment is arguably one of the most valuable systems in go-to-market engineering. [05:27, 05:58]
- Data quality makes a night-and-day difference to go-to-market impact. [05:58]
- Some version of the CRM enrichment process appears in every system built. [07:23, 07:56]
- Enrichment can turn a single email or name into a data-backed research document on a prospect or account. [07:56]

## Next steps
- His next video covers Clay table architecture. [10:58]
- It will explain why table designs differ by circumstance. [11:34]

## Three-layer architecture

| Layer | Role | Example tools | Time |
|---|---|---|---|
| 1. System of record | Owns contacts, companies and deals | HubSpot | [00:53] |
| 2. Intelligence and enrichment | Enriches, validates, scores and researches leads | Clay | [01:52, 02:25] |
| 3. Automation and governance | Controls what runs, when and what gets written back | n8n, Make, native workflows, custom code | [02:55] |

### Layer 1: system of record
- The system of record is typically the final authority on truth. [00:53]
- It feeds marketing and sales. [00:53]
- Alternatives to HubSpot: Google Sheets, Airtable, Attio, Close.io, Supabase. [00:53]
- The full market can sit in a separate database, such as Supabase. [01:21]
- Use the CRM for contacts engaged day to day. [01:21, 01:52]
- Use the CRM for contacts who have shown some interest. [01:52]
- Use the CRM for working deals. [01:52]

### Layer 2: intelligence and enrichment
- Clay is his choice among many tools because it meets all his needs. [01:52]
- Clay is a temporary working layer that pulls records from HubSpot or the database. [02:25]
- Clay can run some automations. [02:25]
- Clay can do some data cleaning. [02:25]
- Clay also decides what data gets sent back and where, typically with formulas. [02:25]

### Layer 3: automation and governance
- This layer controls when enrichment runs. [02:55]
- It controls how often data refreshes. [02:55]
- It controls what gets blocked. [02:55]
- It also automates go-to-market tasks that Clay is not well built for. [02:55, 03:23]
- Example: they built a custom social signal scraper in n8n. [03:23]
Reason at the time: Clay did not offer this data then, though it does now. [03:23]
Clay also does not allow the same kind of customisation as n8n. [03:23]

## Enrichment design: four layers

| Layer | Level | What it covers | Time |
|---|---|---|---|
| A. Firmographics | Account | Company size, industry, revenue range, location | [03:55] |
| B. Technographics | Account | CRM, marketing tools, data tools, website stack | [03:55] |
| C. Role and persona mapping | Contact | Seniority, department, decision-maker status | [04:25] |
| D. Signals and research | Contact and account | Events and changes at the person or company | [04:56, 05:27] |

- Technographic data is very hard to find, but obtainable if you know where to look. [03:55]
- Check seniority with a true or false prompt in GPT or Claude. [04:25]
- Check decision-maker status with a true or false prompt too. [04:25]
- Do some data cleaning at the contact layer. [04:25]
- Personalisation can also be done at the contact layer. [04:56]
- Signals: hiring activity. [04:56]
- Signals: funding activity. [04:56]
- Signals: website changes. [04:56]
- Signals: recent posts from the contact. [04:56]
- Signals: the contact being new in their role. [04:56]
- Signals: the contact recently leaving the company. [05:27]
- Signals: layoffs. [05:27]
- These signals are very valuable if used properly. [05:27]
- Most of this research layer (market intelligence) can be done inside Clay. [05:27]

## System 1: CRM enrichment
1. Start from a trigger or schedule, such as an inbound lead. [05:58]
2. A person can also be the trigger by running the process manually. [06:28]
3. Pull the data from the database, here HubSpot. [06:28]
4. Run a pre-enrichment check on whether the record needs enriching at all. [06:28]
5. Run the enrichment layers. [06:56]
6. Normalise the data with Clay formulas, possibly with some AI. [06:56]
7. Define write-back rules: what gets updated, in what format and whether it should be. [06:56, 07:23]
8. Send the updates back to HubSpot. [07:23]
9. Route or activate the cleaned record, typically to an SDR or key stakeholder. [07:23]

- Do not re-enrich a record that was enriched yesterday. [06:28]
- The pre-check avoids wasted resources, duplicate enrichment and CRM pollution. [06:28, 06:56]
- Write-back rules can live in Clay, n8n or custom code. [06:56]

## System 2: inbound
- Inbound is very similar to CRM enrichment, with a marketing initiative as the trigger. [07:56, 08:29]

| Inbound trigger example | Time |
|---|---|
| Organic content, for example the team's content monitored with Trigify (name not checked) | [08:29] |
| Webinar | [08:29] |
| Opt-in form | [08:29] |
| Website visitor identification | [08:29] |

1. Pull the records from HubSpot. [08:29]
2. Run the same enrichment process. [08:57]
3. Sync the results back to HubSpot. [08:57]
4. Route the lead onward. [08:57]

- Route very high-value accounts to an SDR. [08:57]
- Other leads can go straight into automated cold email or LinkedIn campaigns. [08:57]

## System 3: outbound
- Outbound systems are either static or signal-based (dynamic). [08:57]

| List source | Examples | Time |
|---|---|---|
| Custom scraping | | [09:30] |
| Market signals (dynamic list building) | | [09:30] |
| Social signals | Trigify | [09:30] |
| Public databases | Clutch, G2 | [09:30] |
| Data providers, paid or scraped | Apollo, ZoomInfo, Crunchbase | [09:30] |

- The data's source or format decides the order of enrichment. [09:30, 10:02]
- Social scraper lists: clean and validate the contact first, then enrich and score the account. [10:02]
- Reason: confirm the contact is in the ideal customer profile before spending resources on company fit. [10:02]
- Apollo or ZoomInfo lists: typically research the account first, then the contact. [10:02, 10:29]
- Reason: confirm the account fits before moving to the contact. [10:29]

1. Run the pre-enrichment check. [10:29]
2. Run the enrichment layer. [10:29]
3. Normalise the data. [10:29]
4. Apply write-back rules. [10:29]
5. Sync back to HubSpot. [10:29]
6. Route the leads. [10:29]

- After enriching a large scraped database, use the score to route leads to an SDR, cold email or LinkedIn automation. [10:29, 10:58]

## Side topics
- The speaker founded a go-to-market engineering agency, heard as "10 Go-To-Market Engineering Agency" (name not checked), so he gains from selling these systems. [00:24]
- The description offers a booked call for the agency's growth systems and promotes his newsletter. [00:24]
- He says the agency has built systems in many B2B niches, including cybersecurity and marketing agencies. [00:24]
- He says that work spans the UK, US and Europe. [00:24]

## Left out
- Greetings, the video intro, the sign-off and filler: no information.
- Repeated mentions of the same process steps within one system: merged.
- His remark that signals and research should perhaps have been two layers: covered by the "Contact and account" level in the table.
- Offers to discuss CRM design and personalisation later: no content given.
- On-screen process maps: the captions do not describe them beyond what is listed.
- Captions say "atio", written Attio.
- Captions say "closed io", written Close.io.
- Captions say "super base" and "super based", written Supabase.
- Captions say "total total adjustable market", written total addressable market.
- Captions say "NAN", "nann" and "NAM", written n8n.
- Captions say "MIG", written Make.
- Captions say "thermographics", written firmographics.
- Captions say "CRUD", written Claude.
- Captions say "Sierra enrichment process", written CRM enrichment.
- Captions say "Triggerify" and "Triggerfire", written Trigify.
- Captions say "ClutchBase", written Crunchbase.
- Captions say "gene info", written ZoomInfo.
- Captions say "str", written SDR.
- Captions say "working mail", written working layer.
- Captions say "enrichment layout", written enrichment layers.
- Captions say "our spot", written HubSpot.
