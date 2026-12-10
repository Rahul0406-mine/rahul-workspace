# Foundation and pipeline plan: value proposition map, evidence cache, analysis and GTM market research

Written by Claude on 2026-12-06 (evening) for Rahul. Rahul will give this document to Codex for a brutal review, so it states its facts, assumptions, defaults and weak spots openly. No Taplio call was made for this document. No new web research was run for it either: every fact below comes from files already in this workspace, and the plan says how the market research will be done.

Status: a plan, not a result. Nothing in it proves Rahul can get hired or build authority. The first section of facts is the only part that claims something is true.

## 1. What this document is for

Rahul has three goals that share one spine:

1. Get hired in a GTM Engineer role (deadline 2026-12-31, which is 25 days after today).
2. Create content that gets him hired, on LinkedIn and X.
3. Build LinkedIn authority on what he does.

The spine: show, with evidence, that he can find a revenue problem, build a tested response and explain it honestly. The foundation of the field is go-to-market and revenue generation.

Rahul wants the foundation and the pipeline laid first (what to collect, how to cache it, how to analyze it, how to map it into the value proposition design method, how to research the market) and only then a decision on how Taplio fits. He also wants the jobs to be done theory and a SWOT analysis inside the map.

This document answers: what do we build, in what order, with what evidence rules, and where could it fail.

## 2. How this document was produced (the loop)

Rahul asked for two rounds only: plan, review, plan again, review, stop.

| Round | What happened | Where in this document |
| --- | --- | --- |
| Plan one | A first full plan from the request and the workspace evidence | Section 6 |
| Review one | A brutal review of plan one | Section 7 |
| Plan two | A rewrite that fixes what review one found | Section 8 (the plan to follow) |
| Review two | A brutal review of plan two. The loop stops here. | Section 9 |

Limit that matters: Claude reviewed Claude. The same model has the same blind spots, so a review by a different reader (Codex, then Rahul) is the real test. The prompt for that is in section 13.

## 3. Facts we start from

Each fact names its source file. Evidence level words follow the workspace's human truth rules: verbatim (a real person's own words with source), observed (what someone did, clicked or posted), secondhand (someone else's claim) and inference (mine). A fact about a file or a count is marked "from the file" and was not re-run unless stated.

| Fact | Source | Level |
| --- | --- | --- |
| Deadline is 2026-12-31. Today is 2026-12-06, so 25 days remain. | `.claude/docs/job-hunt.md`, today's date | From the file |
| Rahul has no employment or internship, basic coding with mostly artificial intelligence assistance. Degree unknown. Applications and interview preparation are deferred. | decision 221, `job-hunt.md` | Rahul's own confirmed answer |
| Current sequence: identify a supported problem for Secfix, build and test a bounded solution, prepare shareable evidence and content, then return to applications. | decision 221 | From the file |
| Secfix demonstration exists: Codex wrote the implementation, nine fixture and recovery tests passed, six synthetic accounts, local database, no paid calls. Rahul's own explanation and modification are pending. No company adoption, no commercial result. | `Work/content-creation/proof-of-work.md` | From the file |
| Nothing has been published. The `shipped` folder is empty. Two drafts exist. Seven post angles exist, none shipped. | folder listing, `angles.md`, HANDOFF | Observed today |
| A map of 302 GTM Engineer family jobs at 245 companies (collected 2026-10-25) found six territories of demand. About 66 jobs asked for all four central ones. Matching was about 92 percent precise on skills. Exact counts move with how territories are defined. | `Brain/MACHINE/knowledge/gtm-demand-map.md` | From the file, dated October |
| Current postings: 235 unique records (137 core, 54 related, 44 other). The older 164 (82, 38, 44) plus 71 added on 2026-11-19 (55 core, 16 related). `proof-of-work.md` still shows the old 164 and is stale. | `current-postings.jsonl`, `reconciliation.yaml`, Codex recount | Resolved by the Codex review |
| 121 company research folders and 122 files in the company reading folder (one is the methodology). | folder listing | Observed today |
| The live job database file `Work/job-hunt/gtm.db` is empty (0 bytes). An archived copy holds 3,639 jobs and 7,740 companies, plus 69 curators, 111 documents and 2,282 newsletter links. Its 15 checks were not rerun. | file size, `gtm-reading-and-follow-list-2026-11-18.md`, `proof-of-work.md` | From the file |
| 143 scraped files sit in the archive information folder (54 articles and guides, 52 job drop issues). | reading list note | From the file |
| Earlier creator search used a four-test bar (decisions 070 to 072) and a rule: search first, then analyze and eliminate (decision 065); test query kinds before the full run (decision 068). | decisions file | From the file |
| Taplio post search: English posts only. Filters the chat reported: topic, age up to 365 days (default 30), minimum likes (default 50), comments, author by profile link or handle, maximum followers (default 100,000), minimum length (default 500 characters), up to 25 posts a page. | `taplio-research/chats/2026-12-06-round0-capability-probe.md` | Secondhand (the chat described itself) |
| Six earlier test searches suggested the index holds only posts above about 40 likes, matches by meaning, treats a comma as "or", and returns duplicates and job ads. | chat record of 2026-12-06 (taplio api key test) | Observed in six calls |
| Trial caps seen earlier: 50 post searches and 100 lead lookups a day. | same chat record | Observed |
| Rahul reports that support confirmed the artificial intelligence credits in the chat are unlimited. I have not seen it in writing. The trial end or charge date was not given to me. | Rahul's message today | Secondhand, unverified |
| In the round zero clip, 4 of 5 returned posts came from one company (Arrel.ai) and were hiring or product pitches. The clip lost links, author names, follower counts and dates, though the chat screen showed them. | the clip, Rahul's screenshot | Observed |
| One of those posts lists what Arrel.ai says it looks for in a GTM Engineer: ownership, data judgment, debugging, discovery, measurement, proof of work, "show us what you built, not your CV". | the clip | Company claim (secondhand), one company |
| The value proposition design pages Rahul supplied are only the cover, copyright page, contents and introduction. They contain no canvas instructions. The contents name four parts: Canvas, Design, Test, Evolve. | the 12 images | Observed today |
| The profile text agreed for Taplio: title Aspiring GTM Engineer, no company, three audiences (GTM builders, heads of GTM and B2B founders, people entering GTM engineering). Pains are working guesses until evidence exists. | decision 253 | Rahul's decision |
| Rules that bind this work: no invented company facts, no claim of access to a company's systems, drafts only (Rahul sends), zero spend, never open with a favour or eligibility question to a company (decision 223), pains and gains are hypotheses until tested. | `CLAUDE.md`, `job-hunt.md`, decisions 223 and 253 | From the files |

Two facts that change the plan's shape: the deadline is 25 days away, and Rahul's one inspected demonstration is the Secfix fixture written mostly by Codex that he has not yet explained himself. Other artifacts exist (the postings correction, the historical demand analysis, company studies); his own contribution to each needs inspection before it counts.

## 3b. What Taplio is and what we can use it for

Added after Rahul asked whether the first version carried the full Taplio context. It did not: section 3 held only a few Taplio facts. Sources: the earlier Taplio chat of 2026-12-06 (`.machine/chats/2026-12-06-taplio-api-key-test/`, where the key was tested and the programming interface specification read), the round zero clip, and Rahul's messages. The specification and Taplio's help articles were read in that earlier chat, not re-read for this document. Evidence level for the capability list: observed where a call returned data, secondhand where it comes from Taplio's own articles.

**What it is.** A LinkedIn tool with two faces: the Taplio app (writing help, scheduling, a library of other creators' posts, analytics, a leads database, a chat called Ask Taplio) and a programming interface with 36 endpoints, authenticated by a key already stored in the workspace environment file.

**What the programming interface can do.**

| Area | What it does | Tested | Use in this plan |
| --- | --- | --- | --- |
| Inspirations | Searches other creators' high-performing posts. Filters: keyword, minimum likes and comments, author, age, language, maximum followers | Yes, six queries plus later checks | Raw, cacheable post data for questions 4 to 6 in section 8.3 |
| Leads | Searches a LinkedIn people database by title, seniority, department, industry, company size, country | Read call worked | Find GTM, RevOps and growth people at target companies, and look up creator handles. Slow, tight allowance |
| Engagement feeds and comments | Curated feeds, and posts and comments worth replying to | Read calls worked | Source of verbatim comments for the customer profile |
| Own analytics, own comments, posts, drafts, connections | Reads Rahul's own account data | Read calls worked, mostly empty because no posts yet | The authority baseline in stage zero |
| Writes | Create and schedule post drafts, comment drafts, likes, connection requests, publish | Not called | Not used. Rahul publishes. No account automation |

The programming interface does not generate text with Taplio's artificial intelligence. Writing help exists only in the app.

**What the app and chat can do.** Search other creators' posts with the filters listed in section 3 (up to 25 a page, English only), read Rahul's own posts and performance, suggest posts to comment on, write and rewrite posts and hooks, and answer questions through Ask Taplio. Rahul confirmed the export of a chat is good. Exports through the Obsidian web clipper lost the links, authors, follower counts and dates that the screen showed, so prompts must ask for a plain-text list.

**Known limits.**
- Trial caps: 50 post searches a day (each extra page counts) and 100 leads a day. Both reset at midnight universal time, which is 5:30 in the morning for Rahul. Two lead searches at once return an error and need a one-second retry.
- Posts under roughly 40 likes are missing from the library, so failures cannot be studied from it.
- Chat results are generated text. Numbers in them are unverified until checked against the post or the search endpoint.
- Leads and the comments endpoint need the Pro tier or a trial. After the trial on a lower plan they return a plan error. Searches fall to 50 a day on the lowest plan and 150 on the middle one.
- The Taplio writing model is trained on LinkedIn posts. Earlier advice recorded: good at format, weak at "posts only you can write". Content ideas and the story stay Rahul's.

**Trial and charge timing (Rahul is handling it).** Taplio's own trial article (read in the earlier chat) says the paid plan starts when the small artificial intelligence allowance is used up or after 7 days, whichever comes first, and the card is charged. Rahul reports that support confirmed unlimited credits. Those two statements conflict, and I have not seen the support answer in writing. Rahul's answer on 2026-12-06: it is day one of the trial and the subscription is not a concern now; he will handle it. The plan therefore treats it as a known date to record in the inventory, not a blocker. The trial length still sets how long the cached capture window is, so capture the high-value chats early.

**What we can use Taplio for, ranked by value to the three goals.**
1. Comments and posts from GTM practitioners (verbatim only after the original wording, speaker and date are checked; a quote repeated by the Taplio chat is secondhand until then) and hiring-side people (customer profile evidence).
2. Post format and proof-type patterns for small accounts (post design for goal two).
3. Finding people and companies that hire (goal one), through leads, with the tight daily allowance.
4. Baseline and later measurement of Rahul's own authority (goal three).
5. Hooks and rewriting help for drafts Rahul publishes himself.

What not to use it for: automation of Rahul's account, publishing without Rahul, treating chat output as data, or claiming results he does not have.

## 4. Defaults I chose (Rahul said to assume them)

Change any of these and the plan adapts. "Why" is the reason I picked it.

| Question | Default | Why |
| --- | --- | --- |
| Which customer gets the first canvas? | Employers who hire GTM Engineers (Series A and Series B companies, remote United States or United Kingdom preferred, other places still in scope) | Goal one is a job. A hiring path matters more than an audience. |
| Customer order after that | 2: GTM builders (peers, the authority audience). 3: heads of GTM and B2B founders (they also hire and buy work). 4: people entering GTM engineering (audience for authority only, because they compete for the same jobs and cannot hire) | Matches decision 253 but ranks by hiring value. Brutal note: audience 4 can inflate follower numbers without helping the job goal. |
| What is the "product" in the value map? | Rahul's proof of work: tested builds, write-ups, researched analyses, and the posts that explain them | He has no service to sell and no results to claim. |
| Whose SWOT? | Rahul as a candidate with this offer, written after the fit check | A SWOT before fit has nothing to compare against. |
| One canvas or many? | One canvas per customer, never blended | Blended canvases hide which pain belongs to whom. |
| Where do files live? | `Work/Taplio Research/planning-and-analysis/` for the document, codebook, hypotheses, maps and evidence. Job postings and company research stay where they are and are pointed to by path, never copied. | One live copy per fact; the workspace forbids a second live master. |
| Source of truth for data | Plain files (raw, normalized, coded). A SQLite database is built from them and can be deleted and rebuilt. | Files are readable by Rahul, Claude and Codex and survive tool changes. |
| Post research window | Last 90 days, English, minimum 20 likes, follower caps 5,000, 20,000 and 50,000 | Taplio allows 365 days; 90 keeps it current. 20 likes is below the index floor on purpose, to test whether weaker posts exist. |
| Evidence words | Verbatim, observed, secondhand, inference, in plain words in every record | The workspace rule that a claim about a person carries its level. |
| Agreement check | A blind second pass by Codex (or Rahul) on a small varied sample chosen to expose ambiguity, with first labels hidden; report disagreement per category and check claims that matter most directly. No single percentage certifies the codebook | A reasonable guess, not a measured standard. |
| When to stop collecting | When a new batch of 25 or more items changes none of the top five pains and top five jobs for a customer, or when the timebox ends, whichever is first | Prevents endless research. |
| Taplio use | No Taplio search of any kind (chat or programming interface) until storage and codebook exist (stage three). Rahul handles the subscription himself (section 3b); the trial end date is recorded in the inventory. No exception for a trial ending: decision 256 holds, and trial pressure does not move the sequence. | Rahul's instruction, plus the risk that clips without a schema need rework. |
| Market research tools | Search order from `tools.yaml`: Exa, Tavily and the scraper first; the Orca browser only for pages that need rendering; read only; no posting; zero spend | Decision 243 and the zero-spend rule. |
| Who codes the data | Claude codes. Codex or Rahul checks a blind sample. | Fast, with a check. |
| Backup | Rahul decides when to commit; I never run git unasked | Git is Rahul's. |
| What "LinkedIn authority" means | Relevant people (hiring managers, practitioners, founders) repeatedly comment, save, reply or message about Rahul's builds. Follower count alone is not authority. | Authority without a definition cannot be measured. |
| Rahul's weekly effort | Up to 90 minutes a day for the tasks only he can do | Unknown, so a low guess. |
| Review loops | Two, then stop | Rahul's instruction. |

## 5. Assumptions (each with its risk and its test)

| Assumption | If wrong | How to test |
| --- | --- | --- |
| Hiring managers for this role value public proof of work over a resume | The content strategy works on the wrong audience | Count postings that ask for a portfolio, repository or "show a build"; read how real hiring posts phrase it |
| Content leads to interviews | Time spent posting does not help the job goal | Track inbound from relevant people per post; compare with the same weeks of direct applications |
| Posts show what customers feel | Pains are the authors' stories, not buyers' pains | Use comments (verbatim) and hiring behavior (observed) as stronger evidence than post text |
| Taplio chat numbers are accurate | Engagement analysis is built on wrong counts | Check a sample against the live posts, and one query against the search endpoint |
| Taplio's library is a fair sample of LinkedIn | Findings describe Taplio's index, not the platform | State the floor and selection effects in every finding |
| The October map of 302 jobs still describes demand in December | Skills ranking is stale | Re-count on the current postings file; compare territory shares |
| The trial stays available long enough | Access disappears mid-research | Rahul reads the end date; cache early |
| A language model can code text reliably enough with a validation sample | Categories drift | Blind second pass and agreement score |
| Rahul can supply about 90 minutes a day | Rahul-only tasks starve | Track them in the weekly check |
| Storing Taplio output locally is allowed | A terms violation | Read the terms before storing more than the round zero clip (not done yet) |

## 6. Plan one (the first draft, kept for the record)

I wrote this first and then attacked it in section 7.

1. Inventory existing evidence.
2. Define the research questions.
3. Collect: Taplio chat and search for posts, job postings, company pages, web research.
4. Cache everything locally as files plus a database.
5. Define a category scheme and code every item.
6. Analyze counts and patterns, normalizing engagement by follower count.
7. Map into the value proposition canvas (customer profile, value map, fit), then fill an empathy map, jobs to be done and a SWOT.
8. Run market research on what is happening in GTM.
9. Synthesize findings into content angles and application positioning.
10. Decide how to use Taplio going forward.

Estimated length: not stated.

## 7. Review one: what is wrong with plan one

Ranked by how badly each could hurt. Severity words: fatal (the plan fails), serious (large waste or wrong conclusions), moderate.

1. **Fatal: no timebox against a 25-day deadline.** A foundation first plan is exactly how research becomes avoidance. It never says when to stop, what the smallest useful version is, or what ships first.
2. **Fatal: it ignores the active plan.** Decision 221 puts the Secfix build and its content first, and decision 223 delays other companies. Plan one treats the value proposition work as the main road. It must feed Secfix and the first posts, not compete with them.
3. **Serious: it rebuilds what exists.** The workspace already holds a 302-job territory map, reconciled postings, 121 company research folders, 143 scraped files and an archived job database. A plan that starts by collecting repeats weeks of work. The inventory must come first and decide what is missing.
4. **Serious: post text is treated as customer evidence.** An author's post is a secondhand claim, often promotional. In the only Taplio sample so far, 4 of 5 posts came from one company's pitch. Pains and jobs need comments, hiring behavior and real conversations.
5. **Serious: the category scheme is invented from air.** It must start from the existing six territories and the method's own parts (jobs, pains, gains with their types), be tested on a small pilot, then frozen with a version number.
6. **Serious: no validation of the labels.** Earlier work measured about 92 percent precision for skill matching. This plan measures nothing, so errors would flow into the map unseen.
7. **Serious: "think before analyzing" is not defined.** Without written hypotheses and what would disprove them before looking, every pattern found will seem to confirm what Rahul already believes.
8. **Serious: caching is vague.** No record schema, no rule that raw data is never overwritten, no query log, no duplicate handling, no snapshot of each source's limits. Without these, "so we never run the query again" is not true.
9. **Serious: survivorship bias and the index floor are ignored.** Posts under about 40 likes are missing. "What does not work" cannot be read from this data.
10. **Serious: engagement normalization is naive.** Likes divided by followers is a rough guess. Reach is not proportional to followers and impressions are unknown.
11. **Serious: the frameworks are decoration.** Empathy map, jobs to be done, SWOT and the canvas are listed but never assigned a question each answers or an input they need. They also overlap and could be filled with guesses.
12. **Serious: no scoring rule for ranking pains and gains.** "Rank by importance" with no definition lets taste decide.
13. **Moderate: "research what is happening in GTM" is not a question.** It needs specific questions, each tied to a decision it informs and a source quality rule.
14. **Moderate: no source quality rules.** Vendor reports, influencer posts and postings carry different bias.
15. **Moderate: dependency on Rahul is hidden.** The plan does not list what only he can do or what happens if he does not.
16. **Moderate: the audience list mixes goals.** People entering GTM engineering cannot hire Rahul. The plan treats all three audiences as equal for the job goal.
17. **Moderate: Taplio terms and trial risk are not handled.** The trial may end, and storing output may be restricted.
18. **Moderate: honesty rules are not wired in.** No step stops an invented claim reaching a post, and nothing stops a simulated reader being mistaken for a real one.
19. **Moderate: no definition of done.** Nothing says what makes a canvas "finished enough".

## 8. Plan two (the plan to follow)

This replaces plan one. Changes from plan one are marked "changed" or "new".

### 8.1 Principles

1. **Feed the road already chosen.** The map exists to make the Secfix build and its posts sharper and to choose the next company, not to replace them (changed: finding 2).
2. **Reuse before collecting.** An inventory stage decides what is missing (changed: finding 3).
3. **Timebox everything.** Each stage has a limit and an exit test. A smallest useful version exists and ships by day 6 (changed: finding 1).
4. **Write the question, hypotheses and what would disprove them before opening data** (changed: finding 7).
5. **Raw data is never edited.** Every claim traces to item identifiers (changed: finding 8).
6. **Every claim about a person carries an evidence level.** A simulated reader is inference, always.
7. **A map box is a hypothesis until tested.** The method's own Test and Evolve parts say this. Rahul's decision 253 says it for pains already.
8. **Report what does not fit.** Every analysis reports its count of items that fit no category, so the framework cannot hide the mess.
9. **Nothing reaches a person without Rahul.** All posts and messages are drafts.

### 8.2 What we are building: the map

One value proposition design per customer. Each has a right side (the customer) and a left side (what Rahul offers), checked against each other.

| Part | Plain meaning | Question it answers | Evidence it needs |
| --- | --- | --- | --- |
| Empathy map | What the customer sees, hears, thinks and feels, says and does, plus their pains and gains | What is their world like day to day? | Verbatim quotes and observed behavior. Intake sheet, not a conclusion. |
| Customer jobs | What they are trying to get done: functional, social, personal or emotional, and supporting jobs (buyer, user, co-creator in the method's wording) | What job would they "hire" something for? | Posting responsibilities (observed), comments, hiring posts |
| Pains | Bad outcomes, obstacles and risks around those jobs | What goes wrong for them? | Counted quotes with source and date |
| Gains | Outcomes they require, expect, would like or would not expect | What does success look like for them? | Counted quotes, what they ask candidates to show |
| Products and services (the offer) | What Rahul actually has or can have by a dated step | What can I put in front of them? | Evidence inventory: built, tested, explained |
| Pain relievers | How an offer item reduces a named pain | Which pains does the offer reduce, and how? | Link each reliever to a pain and an artifact |
| Gain creators | How an offer item creates a named gain | Which gains does it create? | Same |
| Fit | The match between the two sides | Where is the offer strong, where empty? | A table of ranked pains and gains against offer items |
| Jobs to be done interview guide | Questions for real people later | What must we ask that data cannot say? | Built from the open gaps |
| SWOT | Strengths and weaknesses (inside), opportunities and threats (outside) | What should Rahul do first, avoid and fix? | Strengths from the evidence inventory, opportunities and threats from market research, weaknesses from the fit gaps |

Status labels on offer items: "exists and inspected", "can build by a named date", "wish". Only the first two may appear in any application or post. Rahul's own execution is recorded separately from assistant or Codex implementation (a standing rule).

Honest note: the method's parts above are described from Rahul's notes and general knowledge of the method. The pages he supplied do not contain the canvas chapters.

### 8.3 Research questions

Each question names the decision it informs and where its evidence comes from. Evidence quality is ranked: filings and official pages and live postings, then practitioner comments, then practitioner posts, then vendor reports and newsletters.

| # | Question | Decision it informs | Main sources |
| --- | --- | --- | --- |
| 1 | What responsibilities and tools do employers ask a GTM Engineer for now, and what changed since October? | What Rahul builds and learns; offer items | Current postings file, refreshed counts versus the October map |
| 2 | Which employers hire, by stage, sector, size and region, and where is remote from India workable? | Target company list | Reconciled postings, company research folders |
| 3 | What proof do employers say they want, and how do they phrase it? | Whether proof of work substitutes for a resume | Postings text, hiring posts, comments under them |
| 4 | What do working GTM builders struggle with, in their own words? | Customer profile for builders; post topics | Comments and posts |
| 5 | What do heads of GTM and founders say about hiring, outbound results and tools? | Customer profile for the buying side | Posts, comments, public interviews |
| 6 | Which post formats and proof types earn comments per follower for small accounts, among the selected posts returned? (Selected popular posts cannot show which formats fail.) | Post design | Post data with coded format and proof type |
| 7 | Who are the credible voices, what do they cover, and what is thin? | Positioning gap, who to read and follow | Archived creator search, reading list, new posts |
| 8 | How is the role changing (agents replacing junior work, new titles, new stacks)? | Skills to learn first; threats in the SWOT | Posting language across dates, dated company claims |
| 9 | Is there observed evidence of people being hired through public proof of work, and how? | Strategy credibility | Public posts by people who describe their path (secondhand, dated) |
| 10 | What does an honest, no-results profile look like when it works? | Profile and post style | Cases from question 9 |

### 8.4 Information acquisition

Order of work. Stage names are in plain words.

**Stage 0: inventory and lock (target: 2026-12-07).** List what exists, by path, size, date and use. Use 235 identities (137 core, 54 related, 44 other); the 164 difference is explained. Confirm the defaults. Record a baseline of Rahul's own profile (followers, post count, views) so authority has a starting point (new: review two finding 6, applied here because it costs ten minutes). Rahul reads the Taplio trial end date. Output: an inventory file and a confirmed defaults file.

**Stage 1: questions, hypotheses, codebook (target: 2026-12-08).** Write the hypotheses file (section 8.6) and codebook version one (section 8.7) before any new data. Pilot the codebook on 20 items from existing material.

**Stage 2: existing evidence pass (target: 2026-12-08 to 2026-12-10).** No new queries. Re-code from what exists: the current postings file, the October territory map, company master documents (only their stated roles and problems), the reading list, the scraped articles. Output: a first draft of the employer customer profile and the first offer inventory. This stage alone should produce the smallest useful version.

**Stage 3: new collection (2026-12-10 onward, after Stage 2 shows what is missing).**
- Taplio chat prompts written as a matrix of customer, pain, tier and the round three question (Taplio use begins here and not earlier). Rahul runs them and clips each chat. Every prompt ends with the plain-text list instruction (link, author, followers, date, likes, comments, reposts).
- Taplio search endpoint only for what chat cannot give: raw, repeatable, filtered data, and the check of chat numbers. Daily cap stays 45 of 50.
- Public web research for the questions in 8.3 using the tool order in the defaults table.
- Rahul's tasks: run and clip chats, check ten percent of sampled links against the live posts, answer a short list of questions about his own experience, and later hold real conversations.

**Stage 4: code and analyze (continuous).** Section 8.8.

**Stage 5: map (2026-12-11 onward).** Section 8.9.

**Stage 6: first outputs and gate (target: 2026-12-14).** First post drafts for Rahul and a decision on what the evidence changes for Secfix and the next company. A gate: is the foundation good enough to stop collecting? Use the stop rule in the defaults table.

**Stage 7: test and evolve (ongoing).** Posts are experiments; weekly review updates the maps.

### 8.5 Local storage and cache

Goal: a query or export is run once. Everything after reads local files.

```
Work/Taplio Research/planning-and-analysis/
  foundation-and-pipeline-plan.md        this document
  defaults.yaml                           confirmed defaults and their date
  inventory.yaml                          what exists, paths, dates, use
  hypotheses/hypotheses-<date>.yaml       written before analysis, never edited
  codebook/codebook-v<number>.yaml        frozen versions
  evidence/
    sources.yaml                          each source: tool, limits, terms note, date checked
    ledger.jsonl                          one line per query or export: exact text, filters,
                                          tool, time, result count, status, cache key
    raw/<source>/<date>/<item>.json|md    exactly as received, never edited
    normalized/records.jsonl              one line per item in a fixed shape
    coded/<codebook version>/codes.jsonl  labels by item, coder, date
    removed.jsonl                         items dropped, with the reason
    samples/                              blind check samples and results
  maps/<customer>/                        canvas files and a reading page
  research/<question number>/             findings per research question
  derived/evidence.sqlite                 rebuilt from the files; safe to delete
```

Record shape (normalized): item identifier (hash of canonical link or of the text), source, tool, query identifier, fetched time, published time, author handle, author followers at fetch time, full text, links, metric counts at fetch time (likes, comments, reposts), language, raw file path, content hash, duplicate group, evidence level, notes.

Rules:
1. Check the ledger by cache key before any query or export. A hit means read the file.
2. Raw files are never edited. A correction is a new record that points to the old one.
3. Every finding cites item identifiers. A finding without identifiers is deleted.
4. Counts at fetch time are stored with the fetch time. Engagement changes, so never compare across fetch dates without saying so.
5. Chat clips are raw files. A parsing step reads the plain-text list lines into normalized records. Any chat claim not present in a record is marked unverified.
6. Public personal data is limited to what the author published (name, handle, profile link, post text). No contact details, no private data, no scraped profiles beyond what the research needs.
7. Terms and limits for each source are noted in `sources.yaml` before heavy use, including whether storing and quoting is allowed.
8. Backups: Rahul commits raw exports when he chooses; I only tell him which new files exist.
9. Existing workspace files are referenced by path with a hash of the version used. No copies.
10. Workspace records (map of files, handoff) are updated when new folders appear.

### 8.6 How I think before analyzing

Written to a hypotheses file, timestamped, before the data for that question is opened. A new round gets a new file.

1. The decision this analysis feeds, in one sentence.
2. The question and the population (which posts, which postings, which time window) and the source's known bias.
3. Two to four hypotheses, each with what result would disprove it and what Rahul would do differently if it were true or false.
4. My expected result before looking, so surprise can be seen.
5. Competing explanations for each expected result.
6. The minimum evidence needed to claim a finding: for example at least three independent authors or companies, at least two time windows, and at least one counter-search for disconfirming items.
7. The codebook version to use.

Starting hypotheses (all guesses, to be tested, none are findings):

- H1: Posts that show something a reader can copy (a workflow, file or setup) earn more comments per follower than opinion posts, in this niche.
- H2: Accounts under 5,000 followers rarely win on raw likes but can win on comments per follower.
- H3: Employers who ask for proof of work phrase it as "show a build", a repository, a loom or a case, not as a resume line.
- H4: Builders' pains center on data quality, workflow breakage and proving value, not on choosing tools.
- H5: Heads of GTM and founders say they want pipeline impact, not tool skills.
- H6: Most high-engagement GTM engineer posts come from companies promoting themselves, so "what works" is inflated by promotion.
- H7: Many candidates entering the field show tool badges, few show tested builds with limits.

### 8.7 Categorization scheme (codebook, version one)

Categories are tested on a 20-item pilot and then frozen. Anything that fits no category is coded "other" with a note, and the share of "other" is reported.

**For posts**
- Author type: practitioner, vendor or company page, agency, recruiter, educator or newsletter, founder, other.
- Audience addressed: builders, heads of GTM or founders, people entering the field, hiring, none clear.
- Topic territory: the six from the October map (customer relationship system, revenue operations and reporting; automation and integration plumbing; outbound and prospecting; artificial intelligence agents and software engineering; data stack; growth and web), plus career entry, market commentary and other.
- Format: text, carousel, image, video, link, poll, unknown (search results do not carry format; unknown is separate from other).
- Observable writing features (separate from results): tidy lists, repeated sentence shapes, stock phrases, plain or personal voice. Records features only, never authorship or cause of engagement.
- Hook type: claim, question, list, story, contrarian, number, other.
- Proof type: screenshot, numbers, workflow diagram, code or repository, story only, none.
- Copyable asset: yes or no.
- Call to action: comment for a file, link, question, none.
- Flags: promotion, hiring ad, engagement bait, duplicate.
- Engagement: likes, comments, reposts, followers at fetch, age in days, comments per thousand followers (rough only).

**For comments**
- Speaker type, intent (question, pain statement, praise, objection, request, sales pitch), and a verbatim quote if it states a pain or a job.

**For job postings**
- Territories asked, responsibilities, tools, years required, proof asks (portfolio, repository, "show a build"), location and remote terms, pay if stated, company stage, source and date checked.

**For jobs, pains and gains** (the map's own language)
- Job statement in the form: when [situation], I want to [motivation], so that I can [outcome]. Type: functional, social, personal or emotional, supporting.
- Pain: undesired outcome, obstacle or risk, with proposed cause (the speaker's attribution, marked inference unless supported), mechanism, consequence, competing explanation, an observable test, a mention count, an intensity code (mild, strong, severe judged from the wording) and the quote.
- Gain: required, expected, desired or unexpected, same counts.

### 8.8 Analysis method

1. Deduplicate. Record every removal with a reason in the removed file.
2. Filter for relevance, language and window. The removed list stays.
3. Pilot-code 20 items, revise the codebook once, freeze the version.
4. Code the rest.
5. Blind check: a small varied sample coded again with first labels hidden, by Codex or Rahul. Show disagreement per category and the reason, and check provenance failures first. Revise and recode only the affected categories. No universal passing percentage.
6. Count by cell (customer, pain, tier, source). Report counts and ranges, not adjectives.
7. Look for pattern candidates, then deliberately search for counterexamples before keeping any.
8. Separate three questions that must not merge into one score: how often (frequency), how strongly (intensity) and how many independent sources (spread). Show all three beside each pain and gain. Sort by frequency and intensity but never publish one combined number.
9. Write each finding as one sentence plus its evidence level, counts, item identifiers, competing explanation and what would change my mind.
10. Report what does not fit (the "other" share and unmapped items).

### 8.9 Mapping rules

1. Fill the empathy map from quotes and observed behavior only, with the source beside each line.
2. Build the customer profile from the coded pains, gains and jobs. Rank jobs and pains by independent-company spread, stated severity, commercial consequence and evidence confidence, shown separately. Repeated advertisements and prolific authors count once. Company problem ranking stays size and impact (decisions 237 and 252).
3. Build the offer inventory from what exists and is inspected, plus dated plans. Rahul's own execution is marked separately.
4. Map each pain reliever and gain creator to a named pain or gain and an artifact.
5. Run the fit check as a table. Columns: customer evidence, proposed match, local test, Rahul's own contribution, real employer confirmation, missing evidence. Never write "strong fit" without employer confirmation. Three outputs: proposed coverage (a named artifact maps to a ranked pain, not yet confirmed), gap (a ranked pain with no artifact), and noise (an offer item that relieves nothing ranked).
6. SWOT: strengths come only from the inspected inventory, weaknesses from fit gaps and known limits (no employment, basic coding, assistant-written build), opportunities and threats from research questions 1, 2, 8 and 9.
7. Turn the largest gaps into experiments: a post, a small build, a question to ask once a company has replied to work. Never a cold favour (decision 223).
8. Revise after each experiment. The version and date go on every map.

### 8.10 GTM market research

Method for the ten questions in 8.3:

1. One research note per question, written to the question's folder, with the hypotheses file written first.
2. Source ranking: official pages, filings, live postings and observed behavior first; practitioner comments and posts second; vendor reports and newsletters last, and always labelled as having an interest.
3. Claims about market size or trends from posts are secondhand until a primary source is found. The Arrel.ai statement that interest in the title "hit an all-time high" in 2026 is an example of a claim not to repeat as fact.
4. Re-count, do not recite: where the October map gives a number, re-run the count on current data before citing it.
5. Dates on everything. A claim without a date is not used.
6. A note ends with what the finding does not prove and the cheapest test that would check it.
7. Tools: Exa, Tavily and the scraper first, the Orca browser only for pages that need rendering, read only, no logging in as Rahul beyond what he already does himself, zero spend.

### 8.11 Where Taplio fits (after stage three starts)

- Chat is the first tool: idea generation, why posts work, rewriting, and search with the filters it listed. Rahul runs it and clips it.
- The search endpoint is for raw cached data and for verifying chat numbers: one cell checked per audience.
- Round three of Taplio prompts (fit for Rahul's honest profile) is written only after the fit check shows gaps.
- Nothing is posted or scheduled through Taplio by me. Rahul publishes. No automation of his account.
- Open items: trial end date; whether chat search spends the same allowance as the endpoint; whether storing output is permitted.

### 8.12 Roles

| Who | Does |
| --- | --- |
| Claude | Inventory, hypotheses, codebook, parsing, coding, counts, drafting maps, drafting post and message drafts, keeping records |
| Rahul | Confirm defaults, read the trial end date, run and clip Taplio chats, check sampled links against live posts, supply what only he knows (his skills, limits, goals), real conversations later, publish |
| Codex | Review this document brutally, run the blind second pass on coded samples, review later outputs |

### 8.13 Timeline and minimum version

All dates are estimates with no past velocity data behind them.

| Date | Stage | Exit test |
| --- | --- | --- |
| 2026-12-07 | 0 inventory and lock | Inventory file exists; defaults confirmed; baseline recorded; trial date known |
| 2026-12-08 | 1 questions, hypotheses, codebook | Hypotheses file written before data; pilot of 20 coded |
| 2026-12-08 to 12-10 | 2 existing evidence pass | Employer customer profile draft; offer inventory |
| 2026-12-10 to 12-13 | 3 new collection and 4 analysis | Target of about 150 coded posts (a provisional cap, not a pass mark) and the second customer's profile draft |
| 2026-12-14 | 6 first outputs and gate | Sourced fact spines and briefs for two posts; full drafts only when Rahul has chosen the angle and supplied rough wording (existing draft gates); a decision about Secfix and the next company; stop rule checked |

Smallest useful version (ships even if everything else slips): the employer canvas from existing evidence, the offer inventory, one fit table and two sourced post briefs, by 2026-12-11. Dates are provisional targets; dependency order comes first. If that is not done by 2026-12-11, collection stops and the scope is cut, not stretched.

### 8.14 Fit with active decisions

Decision 221 and 223 (Secfix first, no favour openers): the map feeds Secfix content and next-company choice, and no outreach is planned before work is shared. Decision 237 (rank problems by size and impact): not changed. Decision 253 (pains are guesses): enforced by the evidence levels. Decision 255 (Taplio chat first): kept, postponed until stage three. Human truth rules: enforced by the evidence words and the simulated-reader rule. Zero spend: enforced. Drafts only: enforced.

### 8.15 Risks

Listed with the section that treats each: deadline pressure (8.13), proof of work resting on assistant-written code (8.2 offer labels), biased samples (8.5, 8.8), stale October counts (8.10), trial ending (8.11), terms of use (8.5), Rahul's time (8.12).

## 9. Review two: what is still wrong with plan two

The loop stops after this review. Problems below are not fixed in this document. Each one says whether it is accepted, owned by someone, or something Codex should attack.

1. **Serious, accepted: the plan is still big for 25 days.** The timebox and the smallest useful version limit the damage but the dates are guesses. If Secfix content takes longer than expected the map work will be cut first, which may be right or wrong. Nobody has measured how long coding 150 posts takes.
2. **Serious, not fixable here: the employer customer profile will rest mostly on observed postings and secondhand posts.** Verbatim hiring manager evidence needs real conversations. Decision 223 blocks cold favours, and Rahul has no work to show yet except one assistant-written local demonstration. So the most important canvas has the weakest evidence for weeks. The plan says so but does not solve it.
3. **Serious, partly mitigated: Claude writes the codebook and codes the data.** Errors are correlated. A second model (Codex) is still not a human. The blind sample and agreement threshold help, and the 80 percent line is a guess.
4. **Serious, open: terms of use for storing Taplio output were not read.** This is a real gap, not a footnote. Stage three should not start before it is checked.
5. **Moderate: framework overfit.** Forcing every finding into jobs, pains and gains can create structure that is not in the data. The "other" share and the unmapped list are the only guard.
6. **Moderate: the authority baseline was added late.** It is placed in stage zero in this document, but the plan has no monthly authority measure beyond "relevant people comment, save, reply or message". Whether that can be counted without too much manual work is unknown.
7. **Moderate: engagement per follower is crude.** Impressions are not available, reach is not proportional to followers, and Taplio counts are at one fetch time. Findings from it should be read as hints.
8. **Moderate: Taplio's library may not represent LinkedIn.** Its selection method is unknown. The index floor hides weak posts, so "what does not work" stays unanswerable from this source.
9. **Moderate: vendor and newsletter sources remain biased even when labelled.** Labelling does not remove the bias from conclusions.
10. **Moderate: the entrant audience conflict is flagged but unresolved.** Decision 253 lists three audiences equally, and this plan ranks one last. Rahul may disagree.
11. **Resolved: the 164 versus 235 difference** is explained (164 plus 71 added on 2026-11-19). Use 235.
12. **Moderate: the document is long.** A reviewer may skim it. The sections are separate on purpose so a reviewer can attack one at a time.
13. **Process limit: this is self-review.** Claude cannot see its own blind spots; the Codex review is the real second round.

Where I suspect I am weakest (Codex should check these but not stop at them): the timeline realism, the claim that existing assets are enough to start, the codebook categories, the SWOT usefulness for a person with no employment history, whether the entrant audience should be dropped, and whether two rounds of self review proved anything.

## 10. Open questions for Rahul (defaults already applied)

1. Is employers-first the right order, or do you want builders first?
2. What is the Taplio trial end or charge date?
3. Do you want the entrant audience kept as authority only, or dropped from the maps?
4. How many minutes a day can you give to the tasks only you can do?
5. Do you want me to read the Taplio terms of use in stage zero?

## 11. Done looks like

- The inventory, defaults, hypotheses and codebook files exist and are dated.
- The employer canvas, offer inventory and fit table exist with evidence levels beside each line.
- The postings file and the collected posts are coded (about 150 posts is a target, not a pass mark), with per-category disagreement recorded.
- Two sourced post briefs (drafts when Rahul supplies wording) and a Secfix and next company recommendation sit with Rahul.
- Every finding cites item identifiers and lists what it does not prove.

## 12. What this plan does not prove

It does not show that content gets a job, that Taplio's data represents LinkedIn, that employers read proof of work, or that Rahul's current demonstration meets any employer's bar. It makes those testable.

## 13. Prompt for Codex

Copy everything inside the box below into Codex. It is written to stand alone.

```text
You are reviewing a plan written by Claude (Anthropic) for Rahul. Be brutal and unbiased. Do not be polite to the author, do not soften findings, and do not assume Claude was right because it sounded confident. Judge the output as if you had to defend it to a skeptical hiring manager and to Rahul's future self.

THE ORIGINAL TASK GIVEN TO CLAUDE (treat this as the task you were also given)
Rahul wanted a plan based on the whole value proposition design method (value map, customer profile, jobs to be done, empathy map, SWOT) and all the context he gave. His three goals: (1) get a job as a GTM Engineer, (2) create content to get a job, (3) build LinkedIn authority on what he does. The foundation is GTM and revenue generation. Claude had to loop with itself: write a whole plan from start to end covering how information is gathered, what is cached and stored locally so it is never queried twice, how posts and information are analyzed, how they are categorized, how Claude thinks before analyzing, how things are mapped, and how real research on what is happening in the GTM space is done. Then review, find mistakes, gaps, slop and unsupported assumptions, and rework. The loop runs exactly twice (plan, review, plan again, review, stop). Then write one detailed document with everything thought of: facts, assumptions, and the defaults chosen with the reasons. No Taplio programming interface calls yet: foundation first, then pipeline, then decide how Taplio fits. The document goes to you for review.

WHAT TO READ
1. /home/rahulk/Work/Workspace/Work/Taplio Research/planning-and-analysis/foundation-and-pipeline-plan.md (the document under review).
2. Verify its claims against the workspace instead of trusting it. Start with: CLAUDE.md, .claude/docs/job-hunt.md, .claude/docs/content-creation.md, .claude/docs/human-truth.md, .machine/decisions.jsonl (decisions 065, 068, 070 to 072, 102, 160, 210, 221 to 223, 230, 237, 238, 243, 252, 253, 255), Work/content-creation/proof-of-work.md, Work/Taplio Research/results/ (including chats/), Brain/MACHINE/knowledge/gtm-demand-map.md, Work/job-hunt/job-postings/, Work/job-hunt/positioning/.
3. Do not call the Taplio programming interface. Do not edit any file except the new one you create. Do not run git.

WHAT TO DO (two rounds, then stop)
Round one:
 a. Write down how YOU would have planned this same task from scratch, before judging Claude's version. Keep it short and concrete.
 b. Then attack Claude's document: list every factual claim you could check and whether it is true (open the file, count the lines, run the count). List every contradiction with a recorded decision. List every unsupported assumption, hidden assumption, slop sentence, vague step, missing step, wrong order, fake precision (invented thresholds, dates, percentages with no basis), framework decoration, and any place the plan quietly rebuilds work the workspace already has. Say where Claude did bad work, what mistakes it made, and what it would be embarrassing for Rahul to hand to an employer or reader.
 c. Check the review loop itself: did Claude's two reviews find real problems, or did it grade itself generously? Name any finding it should have made and did not.
Round two:
 a. Rewrite your own plan using what round one taught you.
 b. Review your rewritten plan as brutally as you reviewed Claude's. Then stop. No third round.

OUTPUT
Create exactly one new file: /home/rahulk/Work/Workspace/Work/Taplio Research/planning-and-analysis/codex-review-and-alternative-plan.md
Structure:
 1. Verdict in five lines: is Claude's plan usable, usable after fixes, or not usable, and the single biggest reason.
 2. Fact check table: claim, source checked, true or false or unverifiable, evidence.
 3. Where Claude did badly: a ranked list with severity (fatal, serious, moderate), the exact quote or section, why it is wrong, and the fix.
 4. Contradictions with recorded decisions and workspace rules.
 5. Assumptions and slop found, including any Claude did not list.
 6. Review of Claude's two-round loop: what it missed, whether it graded itself fairly.
 7. How you would do it differently: your plan one, your review one, your plan two, your review two (clearly separated).
 8. What Rahul should do in the next 24 hours, in priority order, given the 2026-12-31 deadline.
 9. What you could not check and why.

RULES FOR YOUR FILE
No em dashes. No abbreviations or short codes: name everything in plain words (the job title GTM Engineer is fine). Never invent company facts, quotes, results or numbers; if you did not verify something, write "unverified". Label every claim about a person as verbatim, observed, secondhand or inference. Drafts only: nothing in your file is to be sent to a real person. Rahul's own words and decisions in the workspace outrank both plans. Be specific enough that Rahul can act on each point without asking you what you meant.
```

## 14. Corrections after the Codex review (2026-12-06)

Applied in place above, Rahul's order kept (foundation, storage and codebook first; database and cache stay). Review: `codex-review-and-alternative-plan.md`. Before copy: `.machine/Building/value-proposition-review-fixes/`.

- Posting count corrected to 235 (137 core, 54 related, 44 other); stage zero no longer investigates it.
- Generated chat text is secondhand until original wording, speaker and date are checked; no automatic verbatim label.
- "Strong fit" replaced by proposed coverage until an employer confirms; fit table gains columns for own contribution and missing evidence.
- No early Taplio capture if the trial ends (decision 256).
- Fixed pass marks (30 items, 80 percent) dropped; 150 posts and the dates are provisional targets, not completion tests.
- Ranking uses independent-company spread, severity, consequence and confidence, not raw frequency.
- Codebook gains cause, mechanism, competing explanation and test fields, an unknown value, and observable writing features.
- Post drafts depend on Rahul's chosen angle and rough wording; fact spines and briefs come first.
- Not adopted: Codex's cut of the database, cache and market research to a queue. That stays Rahul's call.
- Still open from the review: nested follower bands should be analysed as disjoint bands; the existing script does not return cached results before a request; mutable source paths need a version pointer; Taplio terms of use unread.
