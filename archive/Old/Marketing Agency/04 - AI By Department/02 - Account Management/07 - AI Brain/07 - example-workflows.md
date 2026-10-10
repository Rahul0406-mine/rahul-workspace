**Overview**

This lesson is the "what does the Brain actually do" answer for your dept. It walks through seven concrete workflows an Account Management Brain enables - each one with the question the user asks, the data sources the Brain retrieves from, and the output. Some of these workflows are impossible without a Brain (no Co-Pilot can answer "which of my 12 accounts are showing leading churn signals this quarter" because it requires cross-account pattern recognition across structured and unstructured data); others are simply 10x faster than the manual version. Use this lesson to communicate the Brain's value to the dept, and to scope the queries the build needs to handle on day one.

---

**Workflow 1: Churn-Signal Detection Across The Book**

- **Question pattern.** "Across my 14 accounts, which show leading churn signals in the last 90 days - meeting-cadence drift, sentiment shift in client emails or transcripts, NPS/CSAT slip, exec moves on the client side, payment-timing drift, scope-creep without change orders, competitive-agency mentions in transcripts? Rank by severity and surface the specific signal."
- **Data sources retrieved.** CRM activity, calendar (meeting cadence), client meeting transcripts, NPS/CSAT pulses, finance and billing events, internet research (exec moves, client news), Slack/Teams account channels, email archive (where consented and scoped).
- **Output.** A ranked at-risk list with the specific signals for each account - "Account 7421: meeting cadence dropped from weekly to bi-weekly six weeks ago, sentiment in last QBR shifted from collaborative to transactional, CMO LinkedIn shows recruiting activity, payment timing slipped from net-30 to net-45 on last two invoices." The AD reviews and prioritises retention moves. Saves 4 - 6 hours of senior AD time per portfolio per week on a process most agencies don't currently do systematically at all.
- **Why this works on a Brain and not a Co-Pilot.** Cross-account, cross-data-type signal synthesis at this depth requires querying the full account corpus, not just one account's surface data.

---

**Workflow 2: Renewal Benchmarking And Strategy**

- **Question pattern.** "We're going into renewal with \[client] in 90 days. Pull every renewal we've negotiated in 24 months for similar accounts (category, tenure, revenue band, contract type) - opening ask, close, what was traded, retention moves used. Surface the closest 3 - 4 analogues and suggest opening positions."
- **Data sources retrieved.** Contract corpus (past MSAs, addenda, renewal terms), renewal-conversation transcripts, internal account-review transcripts, CRM opportunity history, finance margin data (leadership-scoped), per-client account profiles.
- **Output.** A 4 - 6 page renewal brief with analogue summary, opening-position recommendations, anticipated push-back patterns, retention moves that worked in analogue accounts. The AD and GAD refine; the Brain has done the historical pattern-matching. Saves 10 - 15 hours of senior AD prep on a process that previously involved memory and texting alumni.
- **Compounding value.** Every renewal cycle through this workflow makes the next one sharper - the Brain learns which retention moves work for which client profiles in this agency's portfolio.

---

**Workflow 3: QBR Prep**

- **Question pattern.** "Prepare the QBR for \[client] next month. Pull the last QBR, this quarter's delivery against the SOW, the client's commercial pacing, the wins and pain points from status calls this quarter, comparable wins from other accounts in the category for inspiration sections, and any exec-move or company-news signals from the client side."
- **Data sources retrieved.** Past QBR decks, current SOW and delivery data from agency management, finance pacing data, status-call transcripts, internet research (client news, exec moves), comparable QBR content from analogue accounts (anonymised).
- **Output.** A QBR deck first draft tailored to this client - delivery section, pacing section, win highlights, pain-point acknowledgement, forward-looking ideas. The AD reviews and refines; the Brain has done the gathering and the first 80%. Saves 6 - 10 hours of senior AD time per QBR on what is one of the highest-leverage account moments.
- **Why this is high-value.** QBR quality is one of the strongest predictors of renewal. An AD who walks into a QBR with a Brain-prepped deck is more prepared than they would be on a manual two-day prep sprint, and they get to spend that time refining narrative instead of gathering data.

---

**Workflow 4: Scope Creep Detection And Change-Order Triggering**

- **Question pattern.** "Which active accounts are showing scope creep beyond the SOW envelope - delivered hours vs sold hours, requests in client emails or transcripts that fall outside the contracted scope, retainer consumption pacing? Flag the ones where a change order conversation is overdue."
- **Data sources retrieved.** Agency management system (delivered hours, retainer consumption), client emails and meeting transcripts (request signal), SOWs and change orders (scope envelope), historical scope-creep patterns for this client.
- **Output.** A ranked scope-creep list with the specific overage and the request signals - "Account 4892: 38% over delivered hours vs sold for Q2, three requests in the last six weeks fall outside Section 4 scope, this client has historically approved change orders inside 10 working days when raised with this language." The AM or AD raises the change order. Saves 2 - 4 hours per account per quarter and recovers $50K - $300K per year in unbilled scope across a typical 30-account book.
- **Why this is Brain-only.** Cross-referencing delivered hours against SOW envelope against client-request signal across the whole book is not a query any single dashboard answers.

---

**Workflow 5: Exec-Sponsor Briefing Pack**

- **Question pattern.** "I'm doing the quarterly exec-sponsor check-in with \[client's CMO]. Pull a 2-page briefing: the relationship history, recent wins, current pain points, what the CMO has historically cared about across past calls (themes, language patterns), what the agency wants to surface, and what's likely on the CMO's mind based on recent company news and exec moves."
- **Data sources retrieved.** Per-client account profile, exec-sponsor call transcripts (historical), client meeting transcripts where the CMO is present, internet research (client news, exec moves, public filings), CMO LinkedIn activity.
- **Output.** A 2-page briefing pack with relationship history, "what this CMO cares about" themes, talking points, and Q\&A prep. The exec sponsor reviews 30 minutes before the call. Saves 2 - 3 hours of GAD or exec-sponsor prep, and noticeably lifts call quality because the prep is more thorough than any human is going to do manually for a 45-minute call.
- **Pattern.** Makes exec-sponsor coverage consistently high-quality across the book instead of inversely correlated with how busy the exec sponsor is that week.

---

**Workflow 6: Account-Team Staffing Decisions**

- **Question pattern.** "We need to swap an AD off \[client] due to capacity. Who is the best fit replacement based on category strength, client-type fit (this client is founder-led, procurement-heavy, sentimental about agency tenure), the client's historical AD preferences from past transitions, and current allocation?"
- **Data sources retrieved.** Account team profiles, per-client account profile (stakeholder preferences, past AD transitions), CRM opportunity allocation, transcript history (client mentions of AD style), historical retention patterns by AD-client fit.
- **Output.** Ranked AD recommendation with fit factors - "Priya: 6 years on similar founder-led DTC accounts, this client's CMO has worked with her style before in a previous role, current allocation is 65%, expected handover friction is low based on this client's transition history." The Head of Account Management and GAD use this in the staffing conversation.
- **Honesty notes.** The Brain ranks on fit and availability, not who's "next in line" or other internal politics. Those stay human calls. The Brain gives leadership a defensible starting point and shifts the conversation from gut to evidence.

---

**Workflow 7: Post-Mortem And Playbook Update**

- **Question pattern.** "\[Account] just churned (or just renewed at -20% scope). Run the post-mortem. Cross-reference the account's full timeline against patterns in our historical work for similar accounts - what signals preceded the outcome, where were the inflection points, what could we have done differently? Surface playbook implications."
- **Data sources retrieved.** Full account timeline (CRM, meeting transcripts, status reports, QBRs, change orders, finance data), comparable historical accounts (churned and retained), the agency's account management playbook, exec-sponsor calls.
- **Output.** A structured post-mortem - what happened, the signals that were missed or correctly read, what would update the playbook or the per-client account-profile template. The Head of Account Management reviews monthly and the playbook gets updated quarterly. Lessons feed into the static-data corpus for future analogue queries.
- **Value over time.** Every account that goes through this workflow makes the next analogue account sharper. Compounding institutional retention knowledge that does not walk out the door when senior ADs leave - critical given 20 - 30% annual account-management attrition is industry-typical.

---

**Choosing The Right Seven For Your Build**

These seven workflows are illustrative, not prescriptive. The Brain build should be scoped around the 5 - 10 highest-value workflows for your agency specifically. To pick:

- Run a structured interview with the Managing Director, the Head of Account Management, and the senior GADs: "what are the five strategic questions you wish you could answer in minutes instead of hours?"
- Cross-reference against the data sources you actually have. Some workflows require client meeting transcripts the agency doesn't capture yet - decide whether to invest in that capture or defer the workflow.
- Pick a mix: 2 - 3 "easy wins" the Brain delivers in week 1 (workflows 3, 4, 5 above), 2 - 3 "compound value" workflows that get more useful over months (workflows 2, 7), and 1 - 2 "strategic" workflows that justify the project to agency leadership (workflows 1, 6).

The build team trains the Brain on these specific workflows first - the retrieval, the prompt scaffolding, the answer format. New workflows are added in the second wave once the first set is stable.

---

**What This Means For You**

- **For the Managing Director / Head of Client Service**: workflows 1 (churn detection), 2 (renewal benchmarking), and 7 (post-mortem) are the ones that pay back at the leadership level. Workflow 1 is the one most agencies don't currently do systematically and the one with the biggest revenue lift attached - a 1 - 2 point retention improvement on a $30M book is worth $300K - $600K of revenue per year. Greenlight the build with these in mind.
- **For Account Directors and Group Account Directors**: workflows 3, 4, and 5 are the ones you and your teams will use weekly. Your feedback on output quality is what shapes how the Brain scales to the rest of the dept.
- **For the Head of Account Management / Account Operations**: the workflows in this lesson are also the retrieval test bed. Every workflow on the list should be validated for retrieval quality, cross-account access control, and role-based access control before the Brain goes wide.
- **For the Account Management Team**: the Brain is not autonomous. Every output goes through your review before it touches a client deck, a renewal proposal, or an exec-sponsor briefing. The relationship and the judgement on when to make a call stay human; the retrieval and synthesis layer is what speeds up. As Phase 2+ Sub Agents come online for narrower autonomous slices (automated QBR-prep first draft, automated scope-creep flagging, automated exec-briefing assembly), the same review principle holds: the human still signs.

---

**Apply It**

Run the structured interview with the Managing Director, Head of Account Management, and senior GADs this week: which 5 - 10 strategic questions would the Brain answering save the most time on, or unlock retention lift you can't currently quantify. Compare against the seven examples above. The output is the workflow shortlist that scopes the Brain's initial build. Pay special attention to workflow 1 - if churn detection is on the list (it should be), make sure the data sources required (CRM, transcripts, finance, exec-move monitoring) are all in the Phase 1 capture set before the Brain build kicks off.
