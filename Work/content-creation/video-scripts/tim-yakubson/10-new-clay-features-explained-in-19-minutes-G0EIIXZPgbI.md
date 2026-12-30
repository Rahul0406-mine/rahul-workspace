# 10 New Clay Features Explained in 19 Minutes

- Category: content creation
- Creator: Tim Yakubson
- Video: https://www.youtube.com/watch?v=G0EIIXZPgbI
- Published: 2026-10-13
- Source: speech recognition or YouTube captions held in references/long-form/media. Condensed in our own words, not the full script.

## FIXED (only Rahul changes this section)

- "make sure you never remove important information, even if overlaping" (Rahul, Dec 25, 2026)

## Main point
Clay released 10 new features in the last couple of months, and the speaker tested them all over a week. Together they let you build workflows and lead lists by prompting, from inside Clay or from Claude, ChatGPT, Claude Code and Codex, and keep your data in one place. The one he rates highest for his audience is not a tool but a $1 million fund for scholarships in go-to-market (GTM) engineering.

## Hook and structure
- Opens with a number and effort: 10 new features, all put to the test over the last week "especially for you".
- Plants an open loop at once: feature number nine is "the biggest game changer". He even invites impatient viewers to skip to it.
- A numbered list with one chapter per feature. Most follow the same pattern: where to click, one example, why it matters.
- Keeps pace by sending depth to other videos. Small insider tips, such as asking support for beta access, reward people who keep watching.
- Uses self-aware humour about his own plugs, then closes by leading straight to his free course.

## Condensed script
### 0:00 Intro
- He tested all 10 over the last week and says number nine matters most for his audience.

### 0:32 Workflows
- **Feature 1.** It changes how you build in Clay. Before, you opened a table and added one enrichment at a time. Now you can describe a visual flow, such as inbound lead routing, and Clay builds it.
- **How to use it:**
  1. Open workflows in the left sidebar and click new.
  2. Describe what you want, or start from the template library at the bottom. Examples are routing and enriching MQLs (marketing qualified leads) or scoring and routing PQLs (product qualified leads).
  3. Use the chat on the left to build the flow. The result looks like an n8n canvas or a Make scenario.
  4. Click test, enter some test data and play around with it.

### 1:52 AI lead list building
- **Feature 2.** Go to find, then people, and open the chat at the top right, which is easy to miss.
- Describe the list in words. **Example:** chief financial officers (CFOs) of law firms with three or more finance employees, or law firms hiring for CFOs.
- Sculptor, Clay's AI assistant, sets the filters instantly. It combines job, company and people filters, so you can segment your ideal customer profile better without mastering the filters.
- **Pro tip:** Clay's search skill also works outside Clay. He does not know how long it will stay available.
  1. In the filters area, click the toggle with the code sign.
  2. Click agent skill to download the Clay search query skill as a zip file.
  3. Drop the zip into Claude and save it as a skill. ChatGPT works too.
  4. Ask Claude for a lead list. It can now write advanced searches that combine criteria, including for platforms like Prospeo.
  5. Ask it how you can use the skill, and it will list the use cases.

### 3:54 Clay in Claude & ChatGPT
- **Feature 3**, fairly recent: a native Clay integration in both.
- **Connect it to Claude:**
  1. Click your name at the bottom left, then settings, then connectors.
  2. Click discover, search for Clay and connect.
  3. Choose your Clay workspace and authorise.
- **Example:** he asks Claude to research Matt Williams from Wonder Talent using the Clay MCP (the connection that lets Claude use Clay). This is a client for whom his agency got about 30 leads in the last 30 days.
  - First click the plus and check that the Clay connector is switched on.
  - Clay finds the person and shows contact details, work history, LinkedIn profile and email address. You can click run to get the email, mobile number, a summary of past jobs or research on their thought leadership. It also shows company-level details.
- You can then ask it to enrich, qualify, research, personalise outreach copy or write a brief before a face-to-face meeting.

### 6:32 Clay CLI & agent plugin
- **Feature 4.** Clay's CLI (command line interface) and agent plugin let you build Clay tables and workflows from Claude Code, Codex or Cursor.
- **How to use it:**
  1. Setup takes a couple of minutes. In your existing Claude Code, Codex or Cursor account, ask it to connect the Clay CLI and paste the CLI link.
  2. Authorise access to your workspace.
  3. Open a new session, ask for a workflow built with the Clay CLI, and specify the trigger and the action.
- He shows a real client workflow made this way. A sophisticated flow is possible if you prompt it correctly. You can then ask for changes in the chat inside Clay, which joins this feature with workflows.
- **Warning:** do not use this until you have spent 20, maybe 30 hours building Clay tables by hand. Only then do you know which enrichments come first and second, which cost the most and how to save credits.

### 9:13 Audiences
- **Feature 5.** Clay calls it an organised data layer. He describes it as Clay's version of a CRM (customer relationship management system).
- **What goes in:** click add data, then add source. You can bring in people and company data from your CRM, CSV files, Clay tables, the marketing team's paid ads lists, lead lists from other databases, or Snowflake and Databricks if you are a bigger company.
- **What you can do with it:**
  - Enrich everything in one click with emails, mobile numbers and LinkedIn profiles.
  - Use export action to send it to workflows or your outreach sequences.
  - Track it for signals. **Example:** he takes a segment of directors who follow his competitors, clicks add signal and picks job changes. It runs on a recurring schedule and notifies him.
- **How to think about it:** each data source becomes a segment. Instead of juggling CSV files, SharePoint, Google Sheets and a CRM, connect them all as sources in Clay. Everything is then one click from being enriched, scanned, sent on and kept up to date.
- He says Clay is making a very big bet on sales teams adopting this.

### 11:13 Intent topics & signals
- **Feature 6.** Inside audiences, go to people, then signals, then add signal. Clay has added person topic intent, which is in beta and therefore very cheap.
- **Tip on betas:** follow the new feature announcements in Clay's Slack community. Most features come out in beta first and are free to try, he says. You can also message support through the help button at the top right and ask for beta features your plan does not include. He did this himself on cheaper plans.
- The feature scans for job changes, funding, technology installs, website visits and competitor mentions. He says the data comes directly from Bombora and Intentsify, and rumour has it that this data is very good. He calls this the biggest difference.
- **Set up a person topic intent signal:**
  1. Click add signal and choose which audience segments to track.
  2. Switch on the data provider waterfall. If one provider finds no intent, it tries the next.
  3. Choose to be notified, for example, at a medium or high level of intent on a topic or category.
  4. Click add topic or category. **Example:** he types "new funding", and AI generates related topics such as business funding, capital raised, funding and loans, and infrastructure funds.
  5. Click save and run to scan a segment or your whole audience.

### 13:43 Company lookalikes
- **Feature 7**, kept very brief. You can finally build lookalike lists in Clay.
- **How to use it:** go to find leads, click company lookalikes and add some company URLs. He types nike.com as an example. It can take up to a minute.
- It works at company level. You can import the similar accounts into a new Clay table and reach out to them.
- It is especially useful if you have a set list of current clients to use as social proof, or ideal prospects in your pipeline, and want more companies like them.

### 14:29 Ads integration
- **Feature 8**, under ads in the left sidebar. It connects Clay to Meta, LinkedIn, Google and Reddit, and also Vibe and Bing, which appeared recently.
- **Why use it if you run paid ads:**
  - He says it raises match rates through Clay's unique hashing algorithm.
  - You avoid juggling CSV files. Keep the data in audiences and send custom audiences to each ad platform in one click.
  - The aim is a better return on ad spend.

### 15:25 Clay scholarship program
- **Feature 9**, the one he teased. Clay has committed $1 million to subsidise GTM engineering scholarships for aspiring students.
- **How it works:** find the Clay scholarship program and enter your details. You can be matched with a learning program: Clay cohorts, Clay University or one of their partners.
- **Example:** his own community is in talks with Clay about a six-week cohort for 20 students. It would have three hours of group calls a week plus one-on-one calls, and teach tools like Clay, Claude Code and n8n.
- If you win a scholarship, he says, joining a cohort program is completely free, so it is worth trying your luck. New programs for people with some budget will also be announced in the coming weeks, if they have not been already.

### 17:17 Sculptor
- **Feature 10.** He calls it very underrated, because almost no one talks about it, and an "absolute game changer" for total beginners.
- **How to use it:** click Sculptor at the top right and ask a question, such as how to import a lead list. Choose analyze for answers, or build to have it make things for you.
- In his example it gives the same answer he would: add source, select import from CSV, then drag and drop the file.
- Six months ago he recorded a half-hour video of trying to build a table with it, and it was clearly rough. It is still marked beta, but it is "getting dangerously good".

### 18:32 Free Clay course
- Outro only: he points viewers to his free six-hour Clay course.

## Doubtful words
- 1:10 and 15:58: "NA10" is read as n8n.
- 11:40 and 13:13: "Intensify" is read as Intentsify, an intent data provider, because it is named next to Bombora.
- 10:46: "static and now data data" is garbled. It is read only as keeping your data up to date.
- 15:58: the community name is spoken as "unlocked GTME community" here and "unlock GTM engineering community" at 8:17.
