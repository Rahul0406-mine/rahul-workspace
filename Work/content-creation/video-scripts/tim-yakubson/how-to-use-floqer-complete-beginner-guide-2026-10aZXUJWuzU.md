# How to use Floqer (Complete beginner guide 2026)

- Category: content creation
- Creator: Tim Yakubson
- Video: https://www.youtube.com/watch?v=10aZXUJWuzU
- Published: 2026-11-17
- Source: speech recognition or YouTube captions held in references/long-form/media. Condensed in our own words, not the full script.

## FIXED (only Rahul changes this section)

- "make sure you never remove important information, even if overlaping" (Rahul, Dec 25, 2026)

## Main point
Floqer is a Clay alternative that takes in company, people, job or signal data, enriches and qualifies it, and sends the result to tools such as Slack or a CRM (customer relationship management system). The speaker shows how to connect it to Claude, Claude Code and Slack, then builds one workflow by hand and one from a single prompt. His advice is to learn the manual way first, so you can spot a broken step or an overpriced enrichment later.

## Hook and structure
- Opens on viewer demand (people ask him about Floqer every week), then lists everything the video covers.
- Wins trust with a joke at the category's expense: most Clay alternatives come from "dudes that vibe coded a random Google Sheets". Then he says why this one deserves a look.
- Gives a simple model (input, processing, output) before any clicking, and returns to it later.
- Built as a follow-along checklist, ticked off on screen. The slow manual build comes first, then the one-prompt version as a reward, "to put you out of misery".
- Holds the price question back until near the end, then closes by asking which tool to review next.

## Condensed script
### 0:00 Intro - The Clay Alternative Everyone Asks About
- Part of a series on Clay alternatives. People keep asking if he has tried Floqer, or have signed up and do not know how to use it.
- He covers how go-to-market (GTM) teams should use it: in the platform, through its MCP (the connection that lets an AI assistant use a tool), in Codex or Claude Code, through the Chrome extension and inside Slack.

### 0:56 What Floqer Does and How to Think About It
- He says most Clay alternatives are quick Google Sheets clones with some enrichment plugins, sold as Clay but a bit cheaper.
- Why Floqer stood out in his research, by his account:
  - Big enterprise clients such as Wise, AngelList and Lexity (?).
  - Over 2 million raised in funding (he names no currency).
  - Rumour has it that it is Clay's biggest competitor right now.
- **How to think about it: input, processing, output.** He says this applies to Clay and any Clay alternative.
  1. **Input:** find company, people or job data inside Floqer, or bring data in through CSV files, webhooks, APIs, MCPs or the Slack connection.
  2. **What Floqer does with it:** enrich the data, qualify companies or people against your ideal client profile, personalise outreach messages, automate manual work, use its many integrations, or find signals and triggers across target accounts and contacts.
  3. **Output:** the result you need it to produce.
- Before you open any such tool, answer three questions: what input do we need to source, what should the tool do with it, and what does success look like?

### 3:25 Setup - Connect Floqer to Claude, Claude Code and Your Stack
- **Get an API key first:** click your name at the top right, open settings, go to API access and generate a new key. Floqer's guide then gives instructions for each platform.
- **Connect to Claude:**
  1. In Claude, open the sidebar, click your name at the bottom left, then settings, then connectors.
  2. Click add at the top right and choose to add a custom connector.
  3. Name it Floqer, paste the connector URL (linked in his description) and continue.
  4. Select the "sign in now" option and click add. It checks the connection.
  5. Click connect, type your email, paste the code it emails you and authorise.
  6. Back in the connectors settings, open Floqer. You can switch all permissions to always allow, if you are happy to approve that.
- You can now run actions from Claude instead of clicking button by button, "as if you're stuck in 2015".
- **Example prompt:** find US companies that raised funding and are hiring GTM engineers in the US, with "using Flocker MCP" in brackets. Check under the plus button that it is on.
  - Claude asked some clarifying questions. Within about 30 seconds it listed five companies with the amount raised, their open GTM engineer roles and when those were posted.
- **Other AI tools:** Floqer's guide gives the exact commands to paste for Claude Code, Cursor, ChatGPT, Visual Studio Code or Windsurf.
- **Connect to Claude Code:**
  1. Paste the command into your terminal and press enter. You get a success message.
  2. Open a new chat in Visual Studio Code and type `/mcp`. Floqer shows as needing authentication.
  3. Open the URL, enter your email, paste the code from your inbox, give the permissions and authorise.
- **Then connect your daily tools** under connections, at the bottom left of Floqer:
  - **Fireflies** (meeting notes), a big game changer for him. In Fireflies settings open MCP and API, scroll to developer settings, copy the API key and paste it into Floqer.
  - **Your CRM.** His is Attio. Enable it, connect and confirm, and Floqer can reach all your CRM contacts, companies and deals.
  - **Slack**, the most important one for him because he spends half his life there. Enable it for the organisation, choose the workspace and allow.

### 8:19 Sources - Company, People and Signal Data
- Sources are the inputs, found in the left sidebar. There are three types:
  1. **Third-party data** from tools you already use: Typeform, your CRM, a leads database, scrappy CSVs in Slack or Gmail, Fireflies notes, or Stripe if you run a big software company with a lot of data there.
  2. **Static data:** lead databases you can filter, including AI Arc (?), plus other methods such as finding local business leads.
  3. **Signals:** website visitors, companies hiring for certain roles, and other typical signals.
- **What an enrichment is:** any step you would otherwise do by hand.
  - **Example:** "enrich person" pulls the data from someone's LinkedIn page.
  - **Example:** the "find tech stack" enrichment replaces looking a company up on BuiltWith yourself.
- To get from input to output, choose the right enrichments: the most cost-efficient ones that use the fewest credits.
- **Example search with find companies:**
  - Country: US.
  - Age: over 20 years. He likes these because they have probably not adapted to the new wave of GTM and AI, which his agency can fix.
  - Technology used: HubSpot.
  - Website keyword: recruitment, because his agency has done well with recruitment clients recently.
  - Then click preview.
- Technical people who already know how to go from a company list to a people list can paste one whole prompt instead.
- **Warning:** do not automate everything by prompt straight away. If something breaks, or an enrichment costs more credits than it should, it will be because you skipped the basics. His order is to learn the interface, turn sources into workflows, turn workflows into shortcuts, and only then connect Slack.

### 11:54 Build Your First Workflow Step by Step
1. **Choose how many companies to push in.** He starts with about 100, names the campaign and creates a new workflow. Floqer clearly shows the inputs: company name, website URL, logo URL and country.
2. **Skip the suggested enrichments.** He wants to see the data before deciding. He also closes the chat. The interface resembles Zapier, and the input shows 75 companies. You can switch between the visual flow and the data table, which he finds less overwhelming.
3. **Research each company with the web agent.** It is similar to Clay's agent. He picks the model Flokkenova (?) and asks what year the company was founded and whether there is recent news relevant to a business-to-business sales or GTM provider.
   - Click generate, and Floqer writes a better prompt than a quick typed one and maps the variables for you. Accept and save.
4. **Find a person.** Add an enrichment, type "find people" and use Apollo's find employees option. An API key is optional. Set the job title (founder in his case), set the company domain to the website URL and save. The credit cost is shown.
5. **Send a Slack message.** Add the Slack "send a message" step and map the data with the backslash, for example as a research battle card with the founding year and the founder. You can enrich the person further.
6. **Find the work email.** Between those steps, type "email" to get the email waterfall, like Clay's. Map the company website, the founder's full name and the LinkedIn URL, then save. Mobile numbers work the same way.
7. **Test it.** Choose the first 10 rows and press play. In the Clay-like data view you can run chosen rows or all of them.
8. **Rename the columns** so the order reads logically: research the founding year, find the founder, find their email, then trigger actions and send the Slack message.
- **Result in Slack:** research on a company founded in 2012, its founder, the founding date and year, domain, location, contact, job title, headline, LinkedIn profile and email address.

### 16:29 Build a Full Workflow With One Prompt
- The same prompt works in Claude, Claude Code, Codex, a code editor such as Windsurf or Visual Studio Code, or Floqer itself.
- **What his prompt asks for:**
  1. Set up a hiring signal for US companies with 50 to 200 staff that are hiring recruiters or talent acquisition roles.
  2. Create a new workflow that enriches those companies with their tech stack.
  3. Source contacts in vendor management or procurement, with emails.
  4. If the company uses an ATS (applicant tracking system, software for managing job applicants), generate personalised emails and send them to Lemlist.
  5. If not, add phone numbers and send the contacts to his Slack.
- It took a bit longer than about 5 minutes. The finished workflow checks roles and headcount, detects the applicant tracking system, finds the contacts, and can push them to Slack and other channels.
- After building a workflow, open it and click publish shortcuts at the top right.

### 18:05 Shortcuts, Slack Agent and Chrome Extension
- **Shortcuts:** a head of sales in his community turns their best internal workflows into shortcuts, so anyone on the team can find and run them.
  - **Example:** his person enrichment shortcut. Someone drags in a CSV file, and it finds emails and mobile numbers and sends them to Slack, ready for calls or LinkedIn prospecting.
- **Slack agent:** in any channel, tag "flow" (?) and ask for an action. It can use the integrations available in Floqer.
  - It only works if you have connected Slack under connections and clicked add to Slack.
  - **Example prompt:** pull all contacts created in the past two weeks, find where details are missing, enrich them with emails and phone numbers, and push them back.
  - It summarises which contacts are not yet enriched, then can enrich them in a dedicated Slack channel. You never need to log in to Floqer.
- **Chrome extension:** search Google for it and pin it. While browsing LinkedIn, click a contact and add them to a workflow, for example to get their mobile and email and send personalised outreach.

### 20:25 Floqer Pricing vs Clay
- **Self-serve plan** starts at $49 per month. It includes unlimited seats, CRM integrations, 500k (500 thousand) rows per table and the Chrome extension. You can bring your own API keys through HTTP APIs or other third-party connections.
- **Credits:** about $99 for 5,000 or $199 for about 10,000.
- **Differences he points out:**
  - There is no split between data credits and action credits, unlike Clay.
  - He says there should be no row limits on tables or workflows.
  - The free find people and find company searches are uncapped.
  - Credits stretch further: roughly 10.8 per phone number and 1.8 per email address.
- If price matters, use the pricing page to compare the exact same data points across providers. From his own observation, Floqer is about 10 to 15% cheaper than Clay on average, if not more.
- **One more use case, CRM and revenue operations:** pull contacts from your CRM, check that they still work at the company, verify emails, see if they moved to new roles, and run signal monitoring workflows.
- Floqer has ready-made templates, which it calls apps. He shares some favourites in his free guide.

## Doubtful words
- Throughout: the script says "Flocker", "Flokar", "Floka", "Flokke" and similar. The title gives Floqer.
- 1:23: "Lexity" as a client name. It may be another company name misheard.
- 8:58: "AI Arc", a lead database. The spelling is uncertain.
- 12:44: "flock view" for the visual flow view. It may be "flow view".
- 12:44: "Flokkenova", the web agent model. The exact name is uncertain.
- 18:42: "tag flow" in Slack. The exact name of the Slack agent is uncertain.
- 9:59, 17:02 and 21:38: "text stack" or "their stack" is read as "tech stack". At 9:59, "build with" is read as BuiltWith.
- Numbers that disagree: at 10:26 he filters for companies over 20 years old, but at 11:54 he names the campaign for 10 to 20 year old companies, and the example result was founded in 2012.
- Numbers that disagree: at 11:54 he picks 100 companies "or so", but at 12:21 the input shows 75.
- Numbers that disagree: at 20:26 the plan has 500k rows per table, but at 20:59 he says there should be no row limits.
