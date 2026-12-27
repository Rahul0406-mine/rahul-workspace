# CdHBkAhQHNc

## Reading
| Field | Value |
|---|---|
| Title | Claude Code just built me an clay alternative (COPY ME) |
| First line | 1, 00:00:00, Remo says Clay's pricing has upset users and asks how to build a lower-cost alternative. |
| Middle line | 87, 00:07:26, Remo says he is fixing three problems in the campaign setup. |
| Last line | 173, 00:16:20, Remo says the system is ready for the rest of the year. |
| Seen before | no |

## Interests
| Name | Kind | Lines |
|---|---|---|
| Deal Flow Demand | own-offer | 22, 41, 52, 65, 172 |

## Points
| No | Type | Kind | Speaker | Topic | Interest | Point | Times | Lines | Backing | Backing note | Applies when |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | claim | product | Remo Duzkale | GTM tool spend | none shown | Remo says Clay costs around $500 a month when users bring their own HTTP APIs, while the alternative he demonstrates can do much of the work for about $100 a month. He presents the price change as a deliberate way to push third-party API users out, but that motive is his claim. He frames the alternative for people who want cost efficiency but are not running a GTM agency or working as engineers. | 00:00:00, 00:00:28 | 1-3, 5-6 | none | He compares the stated monthly prices and gives his interpretation of Clay's motive. | using your own HTTP APIs in Clay (line 5); seeking a lower-cost setup without running an agency or working as an engineer (line 3) |
| 2 | claim | advice | Remo Duzkale | Outbound system architecture | none shown | His proposed lower-cost setup combines Claude Code with Supabase: use Claude Code to build the campaign system and Supabase to store its tables and records. | 00:00:28, 00:00:53 | 7-9 | shown | He names the two services and describes their intended roles. | when building the alternative campaign system (lines 8-9) |
| 3 | claim | method | Remo Duzkale | Managing AI agents | Claude Code | Remo starts by opening a terminal, launching Claude Code and asking it to plan a campaign. He says a graphical IDE can make the terminal-based work easier to follow in real time. | 00:00:53, 00:01:06, 00:01:55 | 10-13, 25-29, 37-40 | shown | He shows the terminal, the IDE view and the planning interaction. | when the terminal interface is difficult to follow (lines 25-29) |
| 4 | claim | method | Remo Duzkale | Company context for agents | Claude Code | Remo says his project environment contains project-management and marketing folders, rules, skills, commands, and context about his identity, team and brand assets; Claude Code can use that context while building. | 00:01:55 | 30-36 | shown | He describes the project folders and context files visible in the IDE. | when the agent is working inside his prepared project environment (lines 30-35) |
| 5 | claim | method | Remo Duzkale | Ideal customer profile | Deal Flow Demand | The campaign brief targets oil and gas energy leads and asks the agent to find company information, relevant regions, LinkedIn profiles, domains and chief executives. Remo initially wants to exclude the Middle East and says the campaign is for commodity buyers through his Deal Flow Demand work. | 00:01:06, 00:01:34 | 14, 16-24 | shown | He states the target, geography preference, data fields and campaign purpose. | the initial oil and gas energy campaign (lines 16-24) |
| 6 | example | - | Remo Duzkale | List building | none shown | The plan names the US, Canada, Norway, the UK, Brazil and Australia as target energy hubs. It proposes non-API research sources including Open Corporate, “SCC Edgar” (name not checked), LinkedIn Sales Navigator and Google Search, with a CSV as the output. Remo questions why Wikipedia appears in the source list. | 00:02:24, 00:02:47, 00:02:55 | 41-47 | shown | He reads the proposed regions, sources and output format from the generated plan. | when looking for company data without relying on APIs (line 42) |
| 7 | claim | method | Remo Duzkale | Offer creation | Deal Flow Demand | Remo frames the opportunity around market disruption in energy and manufacturing: position the service in response to what is moving the market, think creatively about what triggers action, and create demand rather than sell generic SEO to random companies. | 00:02:55, 00:03:23, 00:04:44 | 50-52, 65-66 | reason | He explains the market framing and contrasts it with selling SEO to random companies. | when market disruption in energy and manufacturing creates an opportunity (line 51) |
| 8 | claim | method | Remo Duzkale | Offer creation | Deal Flow Demand | The proposed service has two sides: energy providers with capacity and buyers who need supply. The plan is meant to cover the introduction, lead sourcing, outreach copy and a fee structure, but Remo says he will decide the fee structure himself. When the first plan covers only sellers, he asks Claude Code to rebuild it from the ground up to include the buying side, the sources and the skills needed for both sides. | 00:03:23, 00:03:48, 00:04:16 | 53-64 | shown | He describes the two-sided plan, revises the brief and says the fee structure remains his decision. | when building both buyer and seller sides of the offer (lines 53-64) |
| 9 | example | - | Remo Duzkale | Outbound system architecture | none shown | The build includes Python scripts for scraping energy demand and supply and running separate demand and supply campaigns, plus ICP and ICP-scoring files for finding contacts. | 00:05:08 | 67-68 | shown | He lists the scripts and scoring files shown in the build. | when collecting and operating both campaign sides (lines 67-68) |
| 10 | example | - | Remo Duzkale | Data enrichment | none shown | Remo lists a waterfall of enrichment and contact sources: “original”, Clearbit, Exit, RapidAPI, LinkUp, his own email finders and verifiers, and another unnamed API. Some names are unclear in the transcript. | 00:05:33 | 69 | shown | He reads the source list used in the build. | when the first contact source does not provide enough data (line 69) |
| 11 | claim | method | Remo Duzkale | Workflow automation | Trigger.dev | Remo uses Trigger.dev to automate searching for supply and demand, checking fit, creating copy, researching prospect pain points and preparing campaign intelligence. He describes the trigger as scheduled, while also referring to a manual run. | 00:05:33, 00:05:54 | 70-72 | shown | He describes the Trigger.dev setup and the tasks it runs. | when the demand and supply research process is ready to be automated (lines 70-72) |
| 12 | example | - | Remo Duzkale | Data enrichment | Supabase | Supabase tables are created for both demand and supply. The described records include manufacturers, company domains, contact enrichment, email copy, pain points, competitors and supply information. | 00:06:18, 00:06:28 | 73-75 | shown | He describes the created tables and their fields. | when storing separate demand and supply records (lines 73-74) |
| 13 | claim | method | Remo Duzkale | Workflow automation | Trigger.dev | The described daily flow starts at 7 a.m., checks energy demand across four sources, deduplicates records, finds company domains and details, finds and verifies contacts, creates copy, stores the records in Supabase and routes them to Instantly. | 00:06:28 | 76-77 | shown | He walks through the scheduled flow and its destination. | daily at 7 a.m.; four sources (line 76) |
| 14 | claim | advice | Remo Duzkale | Email verification | none shown | If the workflow has already found and verified an email, Remo says not to send it through a second email-verification phase. | 00:06:57 | 78-79 | reason | He identifies duplicate verification as one of the setup issues. | the contact email has already been found and verified (line 78) |
| 15 | claim | advice | Remo Duzkale | Buying signals | none shown | Remo questions using LinkedIn job postings as a company-discovery signal and suggests looking at signals from the plant instead. He gives companies discussing energy procurement rules as a possible sign of active supply-chain pain. He says job postings are job data rather than company discovery, may show lower intent, and should remain only if they have a useful use case. | 00:07:26, 00:07:55 | 87-91 | reason | He contrasts job-post data with a company-level procurement signal and explains when job data may still be useful. | when identifying companies with possible energy supply-chain pain (line 89); retain job data only when it has a useful purpose (line 90) |
| 16 | example | - | Remo Duzkale | Cold email copy | none shown | The demand-side message targets manufacturers facing energy-cost pressure during disruption and offers to connect them with providers in stable regions that want long-term clients. It closes by asking whether the recipient is reviewing energy sourcing and would consider a call. A later version repeats the offer with vetted providers in stable regions. | 00:08:15, 00:09:54 | 92, 99 | shown | He reads the demand-side message. | manufacturers reconsidering energy sourcing (line 92) |
| 17 | claim | method | Remo Duzkale | Contact data quality | none shown | The first pipeline review shows many false or missing statuses and too few useful records. Remo says to keep fixing the pipeline and add more fallback sources; he specifically identifies difficulty finding decision-makers, verified emails and enough supply-side leads. | 00:08:44 | 93-95 | shown | He inspects the pipeline and names the data and coverage problems. | during the early pipeline run (lines 93-95) |
| 18 | claim | result | Remo Duzkale | Contact data quality | Instantly | In a later view, Remo reports that contact finding succeeded for 10 out of 10 records and that the emails were verified, while saying enrichment remained low because of the Instantly API. He connects the limitation to processing European industrial companies, though the explanation is garbled. | 00:08:44, 00:09:11 | 96-97 | shown | He reports the displayed 10-of-10 result and his explanation for low enrichment. | the displayed records, including European industrial companies (lines 96-97) |
| 19 | claim | method | Remo Duzkale | Data enrichment | none shown | Remo says he added more fallback sources to increase the number of leads on the demand side. | 00:09:41 | 98 | shown | He describes adding further sources. | demand-side lead coverage is insufficient (line 98) |
| 20 | claim | advice | Remo Duzkale | Email verification | none shown | The workflow generates email copy only when the email is verified. Remo checks the verification statuses before showing the generated messages. | 00:09:54, 00:10:24 | 99, 101-103 | shown | He checks the statuses and states the copy-generation rule. | the email status is verified (line 103) |
| 21 | example | - | Remo Duzkale | Cold email copy | none shown | The supply-side message says Remo works with manufacturers in the EU and US that have lost their primary energy supplier and need partners. It asks providers with capacity and an interest in new clients whether he can make a direct introduction. | 00:10:24 | 104-107 | shown | He reads the proposed supply-side email. | provider has capacity and is open to new clients (line 106) |
| 22 | claim | advice | Remo Duzkale | Cold email copy | none shown | Remo says the supply-side copy is too crowded and should use clear spacing instead. He considers manually fixing records or copy that still has the problem. | 00:10:48, 00:11:13 | 108-121 | shown | He compares the crowded copy with the desired spacing and considers manual correction. | the supply-side copy is crowded or inconsistent (lines 112-121) |
| 23 | claim | advice | Remo Duzkale | Managing AI agents | Claude Code | Remo says users should check the work Claude and other AI systems produce rather than assume it is correct. | 00:11:13 | 122 | none | He states the need to inspect AI output. | when an AI system has produced work (line 122) |
| 24 | claim | method | Remo Duzkale | Campaign monitoring | Instantly | Remo deliberately runs the workflow without sending the campaign to Instantly so he can inspect the generated copy first. He says sending has not yet been enabled and then reviews the output. | 00:11:13 | 123-126 | shown | He explains that the system has only been run, not sent, and opens the copy for review. | before campaign sending is enabled (lines 123-125) |
| 25 | claim | product | Remo Duzkale | Personalization | none shown | During the copy review, Remo finds that the message is using a placeholder rather than AI-generated content based on the prospect's region. | 00:11:13 | 127-130 | shown | He inspects a preview and identifies placeholder output. | when the generated copy is expected to use the prospect's region (line 130) |
| 26 | claim | result | Remo Duzkale | Cold email results | none shown | After a long run, Remo reports 55 qualified leads for the energy-supply outreach. The script does not explain the qualification rule or show the underlying records. | 00:11:43 | 131 | measured | He reports a lead count. | energy-supply outreach (line 131) |
| 27 | claim | method | Remo Duzkale | Personalization | Instantly | The first preview lacks personalization because Remo had not filled in the personalization field; after he adds it, the greeting and message render with prospect-specific text. | 00:11:43 | 132 | shown | He identifies the missing field and shows the updated preview. | the personalization field is populated (line 132) |
| 28 | example | - | Remo Duzkale | Cold email copy | Instantly | The email preview combines the recipient's first name, the message, the sender name, the company name and a sign-off. Remo checks the rendered version and says the spacing is consistent. | 00:12:07, 00:12:37, 00:14:05 | 133-145, 158-160 | shown | He walks through the rendered email fields and checks another preview. | when preparing and reviewing the campaign email (lines 133-145, 158-160) |
| 29 | claim | method | Remo Duzkale | Email sequencers | Instantly | Remo sets the campaign's sending window to 9 a.m. through 6:30 p.m. | 00:12:37 | 146-147 | shown | He states the schedule setting. | campaign sending schedule (lines 146-147) |
| 30 | claim | method | Remo Duzkale | Sending infrastructure | none shown | Remo selects sending options he names as Scale Mail for Google and Microsoft, Zapmail and “Meet Mill” (names not checked). He mentions $1,500 while saving the setup, but the transcript does not make clear what the amount represents. | 00:12:37 | 148 | shown | He shows provider choices and says to enter the amount. | during this sending setup (line 148) |
| 31 | claim | method | Remo Duzkale | Email sequencers | Instantly | Remo sets the email to plain text, disables open tracking, says to prioritize “Mac leads” (wording not checked), and selects reply rate as the winning metric. | 00:13:37 | 149-154 | shown | He lists the campaign settings and metric. | when configuring the campaign (lines 149-154) |
| 32 | claim | method | Remo Duzkale | Sending infrastructure | Instantly | Remo configures routing between Google and Microsoft accounts, including Google-to-Google and Google-to-Microsoft routes, and says this helps keep his sending domains intact. | 00:13:37 | 155-157 | shown | He shows the routing rules and gives their purpose. | when routing sends across Google and Microsoft accounts (lines 155-157) |
| 33 | claim | method | Remo Duzkale | Sending infrastructure | none shown | Remo configures an additional sending setup using names transcribed as “Puzzle”, “scaled mail” and “Mail-in-One” (names not checked), selects 500 (unit not stated), disables tracking and sets routing across Google and Microsoft accounts. | 00:14:36, 00:15:05 | 161-164 | shown | He shows the provider choices, quantity, tracking setting and routing rules. | during the additional campaign setup (lines 161-164) |
| 34 | claim | result | Remo Duzkale | Workflow automation | Deal Flow Demand | Remo says he has run a complete campaign using Claude Code instead of Clay. He describes the broader system as automating B2B outbound from choosing sources through creating APIs and endpoints, and says the end-to-end build took about four hours. | 00:15:05, 00:16:02 | 165, 172 | none | He summarizes the campaign, system scope and build time. | his B2B outbound system (line 172) |
| 35 | claim | explanation | Remo Duzkale | Campaign monitoring | Trigger.dev | While inspecting the backend's production run view, Remo says the runs are not appearing and guesses that deployment may be responsible. The script does not show the cause being confirmed or fixed. | 00:15:33, 00:16:02 | 166-171 | shown | He opens the backend and production runs view, then offers a possible explanation. | when checking the production run view after the build (lines 167-170) |
| 36 | claim | result | Remo Duzkale | Workflow automation | none shown | Remo closes by saying the system is ready for the rest of the year. | 00:16:20 | 173 | none | He gives his closing assessment. | not stated |
## Workflow: Build and run a two-sided energy outbound campaign
| Field | Value |
|---|---|
| Speaker | Remo Duzkale |
| Status | built in the video |
| Trigger | Remo identifies disruption in energy markets and an opportunity to connect buyers needing supply with providers that have capacity. |
| Inputs | An oil and gas energy target, geography, buyer and supplier criteria, company and contact sources, ICP and scoring files, enrichment and verification sources, campaign copy, Supabase tables, Trigger.dev and Instantly settings. |
| Output | Separate demand and supply records, enriched and verified contacts, campaign copy, and campaign setups routed through Instantly. |
| Measured by | Contact-finding and verification status, the reported 55 qualified energy-supply leads, and reply rate as the selected campaign metric. |
| Lines | 14, 16-24, 40-47, 50-77, 78-84, 87-99, 101, 103-107, 108, 112-132, 133-165, 166-172 |

| Step | What happens | Tool | Lines |
|---|---|---|---|
| 1 | Define an oil and gas energy campaign, including the desired regions and company, LinkedIn, domain and chief-executive information. | Claude Code | 14, 16-24 |
| 2 | Generate and review a plan with target regions and non-API research sources, including the proposed CSV output and build files. | Claude Code | 40-47 |
| 3 | Revise the brief to include both buyers and sellers, describe the offer and lead-sourcing approach, and leave the fee structure for Remo to decide. | Claude Code | 50-64 |
| 4 | Build scripts to scrape energy demand and supply, operate both campaign sides, and use ICP and ICP-scoring files to find contacts. | Python scripts | 67-68 |
| 5 | Add the listed enrichment and email-finding sources, including the speaker's own finders and verifiers and an unnamed API. | Enrichment sources | 69 |
| 6 | Configure the Trigger.dev process to search both sides, check fit, research pain points and create campaign copy. | Trigger.dev | 70-72 |
| 7 | Create separate Supabase tables for demand and supply and include the company, contact, enrichment, copy, pain-point, competitor and supply information described. | Supabase | 73-75 |
| 8 | Run the scheduled flow: check demand at 7 a.m., scrape four sources, deduplicate, find company and contact details, verify emails, create copy, store records and route them to Instantly. | Trigger.dev, Supabase, Instantly | 76-77 |
| 9 | Review the first campaign setup, remove the unnecessary second verification phase, question LinkedIn job data, use the supplied copy instead of the connector link and inspect the requested two-step email. | Instantly, Claude Code | 78-84, 87-91 |
| 10 | Inspect the demand and supply records, identify missing statuses, decision-maker and email gaps, and add more fallback sources. | Campaign system and enrichment sources | 92-98 |
| 11 | Generate copy only for verified emails and review the demand-side and supply-side messages. | Campaign system | 99, 101, 103-107 |
| 12 | Correct the supply-side message formatting, inspect the generated copy and check that the workflow has not sent it before review. | Claude Code, Instantly | 108, 112-130 |
| 13 | Review the reported qualified supply leads, populate the missing personalization field and inspect the rendered email with sender and company details. | Instantly | 131-145 |
| 14 | Set the sending window, choose the named sending providers and configure plain text, tracking, lead priority and the reply-rate metric. | Instantly and sending providers | 146-154 |
| 15 | Configure sender routing between Google and Microsoft accounts and review the next campaign preview and spacing. | Instantly | 155-160 |
| 16 | Configure the additional sending setup, choose the quantity and tracking setting, add sender-routing rules and publish. | Instantly and sending providers | 161-165 |
| 17 | Inspect the backend production run view after publishing and note that the expected runs are not appearing. | Trigger.dev / production backend | 166-171 |
| 18 | Summarize the completed outbound system and the reported four-hour build. | Claude Code | 172 |

| Part | What the speaker says | Lines |
|---|---|---|
| Decision | Include buyers as well as sellers; the first plan covered only the seller side. | 60-64 |
| Decision | Leave the fee structure for Remo to decide himself. | 54, 58 |
| Decision | Use plant-level and company procurement signals as possible indicators of supply-chain pain; keep LinkedIn job data only if it has a useful use case. | 87-90 |
| Decision | Do not send an already verified email through a second verification phase. | 78-79 |
| Decision | Generate copy only for verified emails. | 101-103 |
| Decision | Do not send the campaign to Instantly until the copy has been inspected. | 123-126 |
| Decision | Use reply rate as the winning campaign metric. | 149-154 |
| When it fails | The first records have missing or false statuses and weak coverage; Remo says to keep fixing the pipeline and add fallback sources. | 92-95 |
| When it fails | The system struggles to find decision-makers, verified emails and enough supply-side leads. | 95-96 |
| When it fails | Remo reports low enrichment for European industrial companies and attributes it to the Instantly API; the transcript is unclear about the full explanation. | 96-97 |
| When it fails | The supply-side message is too crowded, so Remo adjusts the spacing and considers manual correction. | 108-121 |
| When it fails | The generated copy uses a placeholder instead of the expected region-based personalization. | 127-130 |
| When it fails | The email preview lacks personalization because the personalization field was not filled in; Remo adds it and checks again. | 131-132 |
| When it fails | The production view does not show the expected runs; Remo guesses deployment may be responsible, but no fix is shown. | 166-171 |
| Condition | The campaign is for oil and gas energy leads, with the Middle East excluded from the initial target brief. | 16-20 |
| Condition | The initial plan names the US, Canada, Norway, the UK, Brazil and Australia as target hubs. | 41 |
| Condition | The daily flow is described as starting at 7 a.m. and checking four sources. | 76 |
| Condition | Copy is generated only when the email is verified. | 101-103 |
| Condition | The sending window is 9 a.m. to 6:30 p.m. | 146-147 |
| Gap | The exact rules for qualifying a lead are not stated. | not stated |
| Gap | The matching and deduplication rules are not stated. | not stated |
| Gap | The fields and thresholds used for ICP scoring are not stated. | not stated |
| Gap | The exact fallback-source order and the unnamed API are not identified. | not stated |
| Gap | The method for identifying decision-makers is not explained. | not stated |
| Gap | The complete personalization method and the data used to derive each prospect's region are not explained. | not stated |
| Gap | The two-step email sequence is requested, but the second email is not shown in the script. | not stated |
| Gap | The meaning of the 500 quantity in the second sending setup is not stated. | not stated |
| Gap | The exact launch and sending-volume limits are not fully specified. | not stated |
| Gap | The production run-view issue is not resolved in the script. | not stated |

## Unused lines
| Lines | Why |
|---|---|
| 4 | screen action |
| 15 | greeting |
| 48-49 | repeat |
| 85-86 | repeat |
| 100 | screen action |
| 102 | repeat |
| 109-111 | screen action |

## Unsure
| Lines | What |
|---|---|
| 1-2 | The claim that Clay changed pricing deliberately to push out third-party API users is Remo's explanation, not independently established by the script. |
| 6-7, 9 | The transcript renders the service as “cloud.ai” and “CloudMax”; the exact product naming is not settled by the header. |
| 11-13, 35, 37-40 | The transcript renders the agent name in several forms such as “Cloud” and “clock”; Claude Code is inferred from the video title and context. |
| 28-29 | The transcript says “IDI”, while line 50 says “IDE”; the intended term is likely IDE, but the earlier wording is inconsistent. |
| 41 | “reman” appears to be a transcription error for Remo, based on the channel and named speaker. |
| 42 | “SCC Edgar” may refer to SEC EDGAR, but the transcript does not settle the exact name. |
| 51 | The sentence about disruption in energy and manufacturing is grammatically broken. |
| 54 | The words around the introduction and fee structure are disfluent; the broad list is clear but some wording is not. |
| 65 | “deal flow intel” may be a mishearing; the exact phrase is not settled. |
| 69 | The source list is noisy. “original”, “Exit” and “LinkUp” may be misheard names; retain them as transcribed rather than silently correcting them. |
| 76 | “the dupe process each” is unclear; deduplication is inferred from the context of the flow. |
| 89 | “energy procurement rules” may be a transcription error; the intended wording is uncertain. |
| 92, 99 | “radis”, “vena” and parts of the demand-side copy are garbled; the message's broad meaning is clearer than its exact wording. |
| 96-97 | The 10-out-of-10 result is reported as heard, but the population and meaning of “contact found” are not defined. The explanation after the Instantly API is broken. |
| 98 | “back points” may mean fallback sources, based on the surrounding discussion. |
| 104-107 | The supply-side message is clear in broad meaning, but the script does not establish whether the manufacturers described are actual prospects or example copy. |
| 112-118 | The wording around “not a thotty” and “get stuffed” is unclear and may be badly transcribed. |
| 127 | “Athlan” may be a recipient name or a transcription error. |
| 130 | The sentence is incomplete; the reference to region-based personalization is clear, but the full explanation is not. |
| 131 | “55 qualified leads” is the speaker's reported figure; the qualification definition and underlying records are not shown. |
| 132-135 | The personalization example and sender/company fields contain garbled names and phrases. |
| 148 | “Scale Mail”, “Zapmail” and “Meet Mill” are retained as heard. The $1,500 amount is mentioned, but what it represents is unclear. |
| 152 | “Mac leads” may be a transcription error; retained as heard. |
| 161-164 | “Puzzle”, “scaled mail” and “Mail-in-One” may be transcription errors; exact provider names are uncertain. The unit for 500 is not stated. |
| 165 | The spoken alternative name is garbled as “claw” / “clawed”; Claude Code is inferred from the title and surrounding context. |
| 168 | Deployment is Remo's guess for the missing production runs, not a confirmed cause. |
| 172 | Remo says the build took about four hours, but the script does not show a start-to-finish timer or independent measurement. |
