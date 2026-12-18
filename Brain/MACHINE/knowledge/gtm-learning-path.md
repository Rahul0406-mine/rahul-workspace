# Your path: from the GTM task map to published posts

Written 2026-12-14 for Rahul. A draft for your review; nothing here is a decision. It orders what you already have in the workspace into one route, and says plainly what is not built or tested yet.

## How to use this document

- Go in order. Each step has the same five parts: **Goal**, **Read** (files that already exist), **Learn**, **Do by hand**, **Done when**.
- Learning runs in your ChatGPT learning project, not here (your decision of 2026-10-16). Paste the "Learn" lines into it as the scope for that step. This document is the map; it does not teach every concept.
- "Do by hand" means you do it, not me. The point is that you can explain and defend the work in an interview or a comment thread.
- No time limits are set (your rule). Move on when "Done when" is true, not when a day has passed.
- Everything built so far runs on a hypothetical test cohort of public companies for Secfix. Every post about it must say that (see Part 4, step 17).

## Go deeper: files and pipelines

Every step ends with a "Go deeper" line listing the files, chats, decisions and pipelines behind its conclusion. Three ways to trace any conclusion back:

- **Pipelines:** `Brain/MACHINE/pipelines/job-hunt.md` and `content-creation.md` list each pipeline in run order with its inputs, skills and checks. The content chain is discover, research, plan-content, draft, review (`.claude/pipelines/content-creation/`). The company chain is company-research, company-analysis, company-playbook, company-presentation (`.claude/pipelines/job-hunt/`).
- **Decisions:** `.machine/decisions.jsonl`, one agreement per line with its reason. Search by topic, for example `grep gtm-os-full-run .machine/decisions.jsonl`.
- **Chats:** every chat's folder in `.machine/chats/` holds its plan and what it did; read one raw with `python3 .machine/scripts/read-chat.py show <session id>`.

## The route in one table

| Part | What you can do at the end | Steps |
| --- | --- | --- |
| One: the task map | Explain how 238 GTM tasks group into workflows, and why account research comes before scoring | 1 to 5 |
| Two: post ideas | Turn a piece of your own work into a written angle with a source and a claim limit | 6 to 9 |
| Three: the company checklist | Run and defend each workflow slice on a company, and say what is built and what is not | 10 to 15 |
| Four: write and publish | Take one angle to a LinkedIn post, an X post and, when ready, an article, and send it yourself | 16 to 23 |
| Five: the rhythm | Repeat build, share, review without losing the honesty rules | 24 to 25 |

---

## Part one: understand the GTM task classification

### Step 1: Learn the words

- **Goal:** read the classification without stopping on a term.
- **Read:** `Brain/MACHINE/knowledge/gtm-238-task-classification.md`, the sections "What this is", "How each workflow was judged" and "Buckets and the assignment rule".
- **Learn:** task, workflow, bucket; the six tests (hiring relevance, free-tool feasibility, evidence value, complexity, validation, mode); the four modes (automate, AI-assisted, hybrid, human-led); what "untested judgment" means.
- **Do by hand:** write each test and each bucket in one line of your own words, in your own file. Check the lines against the document and fix the ones you got wrong.
- **Done when:** you can say, without looking, why the document calls the 238 tasks "an inventory, not a study checklist".
- **Go deeper (files and pipelines behind this step):** `Brain/MACHINE/knowledge/gtm-238-task-classification.md` itself (the sentence under the title says it was written under three recorded decisions and corrected after ChatGPT's review); `grep direction-one-person-gtm .machine/decisions.jsonl` for why the work is framed as one person doing a GTM team's work.

### Step 2: See where the 238 tasks come from

- **Goal:** know the source so you can say the numbers are not invented.
- **Read:** `Work/condensed/linkedin-x-gtm-roadmap.md` (the roadmap, from your 2026-12-10 ChatGPT conversation), then `Brain/MACHINE/knowledge/gtm-repos-vs-roadmap.md` for how existing open-source repos cover it.
- **Learn:** how a task number works (function dot task: 5.3 is task 3 of function 5); who wrote the roadmap and what it does not prove.
- **Do by hand:** pick task numbers until you have one from every function, and say in a sentence what a person doing that task actually produces.
- **Done when:** you can find any task by its number in the table "Every task and where it sits".
- **Go deeper (files and pipelines behind this step):** `Brain/MACHINE/knowledge/gtm-repos-vs-roadmap.md` and its chat `.machine/chats/2026-12-11-gtm-repos-vs-roadmap/` (what open-source repos already cover); the snapshot of your ChatGPT conversation in `Work/content-creation/chatgpt-pack/` (start with `00-read-first.md`).

### Step 3: Learn why hiring decides the order

- **Goal:** understand that the order of building follows what jobs ask for, not what looks interesting.
- **Read:** `Brain/MACHINE/knowledge/gtm-demand-map.md`; in the classification, the row "Hiring relevance" and the section "Shortlist: proposed build order".
- **Learn:** the territories from the 302 job postings (customer relationship system and revenue operations, automation, outbound, agents and engineering, data stack, growth); why "High hiring relevance" is alignment with a territory, not a probability of being hired (the document says this itself).
- **Do by hand:** for each workflow in the shortlist, name the territory that gives it its rating, then open the demand map and check you named the right one.
- **Done when:** you can explain the shortlist order as a flow where each workflow feeds the next.
- **Go deeper (files and pipelines behind this step):** `Work/job-hunt/positioning/00-north-star.md` and `09-commercial-and-lifecycle-capabilities.md` (what the job wants); `Brain/MACHINE/knowledge/gtm-roles-company-vs-job-analysis.md` and `analysis-jobs.md` (the job analysis the demand map rests on); `Work/job-hunt/positioning/13-sources-and-coverage.md` (what the job sample covers).

### Step 4: Classify tasks yourself, then compare

- **Goal:** build the judgment, not only the memory.
- **Read:** the table "Every task and where it sits" and the table "All workflows" in the classification. Do not open them until you have written your own answers.
- **Learn:** the assignment rule: one bucket per workflow, the one that best describes its current implementation and learning priority.
- **Do by hand:** choose tasks until every one of the six buckets has at least one of your picks. For each, write the workflow and the bucket you would give it and why. Then compare. Mark every disagreement; the disagreements are the useful part.
- **Done when:** each disagreement is either a fix you propose to the classification (write it down for me) or a reason you now accept the document's answer.
- **Go deeper (files and pipelines behind this step):** `Brain/MACHINE/knowledge/gtm-engineer-interview-practice-sheet.md` and `gtm-engineer-interview-coverage-and-source-checks.md` (what interviewers ask, and the source checks behind it); `Brain/MACHINE/knowledge/index.md` (map of the knowledge notes).

### Step 5: Know what is held back, and what is untested

- **Goal:** never overclaim the map.
- **Read:** the classification sections "Pass on relevance and feasibility but not placed in the first build", "Held back on purpose", "Needs your decision first".
- **Learn:** why contact finding, real sending and anything needing money or real people are held back (zero spend, drafts only, no personal data); that every rating is currently an untested judgment and a stress test is planned after the Secfix run.
- **Do by hand:** write the limits you will repeat in every post about this work.
- **Done when:** you can answer "is this tested?" with what was tested and what was not.
- **Go deeper (files and pipelines behind this step):** `.machine/decisions.jsonl` (search `gtm-os-full-run`, which fixes zero spend, hypothetical cohort and the plan to stress test after the run); `Work/job-hunt/company-research/secfix/gtm-os/chatgpt-review-of-plan.md` and `chatgpt-review-of-plan-second-pass.md` (how reviewer findings changed the plan).

---

## Part two: get ideas for what to post

### Step 6: Fix who you write for and why

- **Goal:** make every idea pass the same filter.
- **Read:** `Work/content-creation/voice-and-audience.md` (who, takeaway, topics, words), `.claude/docs/content-creation.md` (honesty rules), `Work/content-creation/proof-of-work.md`.
- **Learn:** your audience (GTM nerds first, then founders who experiment); your goal for posts (hiring managers message you, not follower growth); your topics (GTM, AI, your own mistakes with the fix); your rule (no post without a thing you built or tried yourself).
- **Do by hand:** correct the Claude-written parts of `voice-and-audience.md` that do not sound like you (the file asks for it).
- **Done when:** you can reject an idea in one sentence using these rules.
- **Go deeper (files and pipelines behind this step):** Pipelines that make posts: `.claude/pipelines/content-creation/plan-content.yaml` (fix what a post says and to whom) and `Brain/MACHINE/pipelines/content-creation.md` (the generated map in run order); decisions to search in `.machine/decisions.jsonl`: `content`, `founder-job-statement`, `brand-research-sources`; `Work/content-creation/chatgpt-pack/` for the audience conversation.

### Step 7: Collect ideas from your own work, not from the feed

- **Goal:** a steady supply of ideas that are true and yours.
- **Read:** the failure logs and run reports from the slices (`Work/job-hunt/company-research/secfix/gtm-os/*/failure-log.md` and `run-report-slice-*.md`), `Work/job-hunt/hiring-demand/taplio-review-complete.md` (a review that corrected its own claims), `Work/job-hunt/company-research/secfix/gtm-os/run-report.md` (the cost finding: nearly all token cost was the context carried, not the writing).
- **Learn:** where a good idea sits: something you got wrong and fixed, a number you measured, a method someone can copy, a belief the data overturned.
- **Do by hand:** after each piece of work, write down what broke, what surprised you and what a reader could copy. Use the idea check from the draft video checklist (`Work/content-creation/video-checklist-draft.md`, section "Pick the idea") as the filter. Keep every idea that passes; do not stop at a fixed number.
- **Done when:** each idea names the file or result it comes from.
- **Go deeper (files and pipelines behind this step):** Pipeline: `.claude/pipelines/content-creation/discover.yaml` (turns what you did into angles, with the angles file as output). Sources: `.machine/chats/2026-12-10-hiring-manager-content/` (why posts aim at hiring managers), `.machine/chats/2026-12-12-taplio-cross-verify/` (a worked example of a self-corrected review); `Work/content-creation/proof-of-work.md`.

### Step 8: Study how others post, one source at a time

- **Goal:** copy methods that worked for others, then do it a little better (your rule: find who already did it).
- **Read:** `Brain/MACHINE/knowledge/creator-list-2026-12-09.md`, `Brain/MACHINE/knowledge/research/brand-videos-what-they-say-2026-12-09.md` (strategies and "The order to follow"), `Brain/MACHINE/knowledge/research/x-substack-linkedin-comparison-2026-12-09.md`, `Brain/MACHINE/knowledge/research/x-substack-article-analysis-2026-12-09.md`.
- **Learn:** the one gap those sources state: none of them shows a person with no clients and no reach building a brand toward a job. So treat every tactic as untested for you.
- **Do by hand:** run the `study` skill on one source at a time (`/study <source>`); read the note it writes and the angles it proposes. Keep only the angles that pass step 6.
- **Done when:** each studied source has a note (the skill writes it to `Brain/MACHINE/knowledge/study/`, a folder that does not exist yet) and its kept angles are in `angles.md`.
- **Go deeper (files and pipelines behind this step):** Pipeline: `.claude/pipelines/content-creation/research.yaml` (study one source so facts come from a note). Chats: `.machine/chats/2026-12-09-linkedin-library-and-brand-research/`, `2026-12-09-x-substack-library/`, `2026-12-10-brand-video-transcripts/`. Raw material: `Work/content-creation/brand-library/clean/` (the video notes) and `Work/content-creation/x-substack-library/` (X Article and Substack data); `Work/job-hunt/hiring-demand/hiring-people-posts.md` (what hiring people post).

### Step 9: Write each idea as an angle with a claim limit

- **Goal:** an idea that cannot overclaim.
- **Read:** `Work/content-creation/angles.md`, especially the entry "Account evidence before a score" as the model: source record, build evidence, format, status, spine file, claim limit.
- **Learn:** the status flow: idea, drafting, drafted, shipped. The claim limit line says what the post must not say (example in that entry: assistant-written local code, synthetic data, no employer adoption).
- **Do by hand:** turn your ideas from step 7 into angle entries in the same shape.
- **Done when:** every angle has a source file you can open and a claim limit.
- **Go deeper (files and pipelines behind this step):** `Work/content-creation/drafts/2026-11-11-account-evidence-before-scoring.md` (a finished spine, the model); `Work/job-hunt/company-research/secfix/demonstration/README.md` and `test-results.txt` (the build that angle rests on); `Work/content-creation/lead-magnets/` is context only, since your rule is no comment-for-a-file posts.

---

## Part three: complete the GTM checklist on a company

The "checklist" here is the One-Person GTM Operating System: twelve workflow slices run in order on Secfix, with a hypothetical cohort of about ten public companies. The plan is `Work/job-hunt/company-research/secfix/gtm-os/plan-remaining-workflows-v2.md`.

### Status as of 2026-12-14 (from the folders, check again before relying on it)

| Slice | Workflow | State |
| --- | --- | --- |
| 1 | Ideal customer profile | Built: `01-ideal-customer-profile.md` |
| 2 | Customer relationship system design | Built: `02-customer-relationship-system-design.md` |
| 3 | Account research records | Built, reviewed by ChatGPT, fixes applied |
| 4 | Account fit assessment | Built, fixes applied |
| 5 | Public timing indicators | Built, fixes applied |
| 6 | Account prioritization | Built, overfit check written, blind classification not run |
| 7 | Outreach drafting from research | Not built |
| 8 | Inbound intake and reply handling | Not built |
| 9 | Meeting preparation and handoff | Not built |
| 10 | Customer relationship updates | Not built |
| 11 | Routing and workflow automation | Not built |
| 12 | Funnel dashboard and reporting | Not built |

For slices 7 to 12 this document gives only the pattern. When each is built, its folder will hold the procedure, and you repeat step 11 on it.

### Step 10: Learn the rules every slice follows

- **Goal:** know what makes a slice acceptable before you read one.
- **Read:** plan section "Fixed rules for every slice".
- **Learn:** zero spend; drafts only, nothing sent; no personal contact data; the cohort is hypothetical, never Secfix customers; every record carries source, dates, data origin, evidence status, confidence and review status; one unchanging company identifier; freshness per signal type is a labelled guess; each slice ends with tests (known cases plus one deliberate failure), a failure log, a procedure, an interface test and a run report.
- **Do by hand:** write the record fields and their allowed values from memory, then check.
- **Done when:** you can explain why a missing public certificate is never written as "uncertified".
- **Go deeper (files and pipelines behind this step):** `Work/job-hunt/company-research/secfix/gtm-os/plan-remaining-workflows.md` (version one) against `plan-remaining-workflows-v2.md` (version two) shows what changed and why; `chatgpt-review-of-plan.md` gives the reasons for each change; `.machine/chats/2026-12-12-secfix-plan-v2/`.

### Step 11: The way to study any one slice

Use these five moves on every slice. Steps 12 to 15 apply them.

1. Read the slice's `procedure.md` and say what goes in and what comes out.
2. Read its rules file (for example `fit-rules.md`, `timing-rules.md`, `prioritization-rules.md`).
3. Run its tests (`python3 test_<name>.py` from the slice folder) and read `test-results.txt`. Note the deliberate failure case.
4. Read `failure-log.md` and the run report: what broke, what is weak, what it cost.
5. Pick a company, then one with different evidence, and trace each from the source page to the final row. Every number must trace to a record. If one does not, that is a finding.

**Done when** (for any slice): you can defend one company's row end to end and name one thing the slice does not prove.
- **Go deeper (files and pipelines behind this step):** Pipeline view: `.claude/pipelines/job-hunt/company-research.yaml` then `company-analysis.yaml` (the older one-company method the slices reuse; the `-recommended-final` versions are the corrected companions), and the map `Brain/MACHINE/pipelines/job-hunt.md`. Method note: `Work/job-hunt/company-research/secfix/gtm-os/03-account-research-records/method-note.md`. One-company reading document: `Work/job-hunt/master_docs/secfix.md`.

### Step 12: Foundations (slices 1 and 2)

- **Goal:** understand why everything else reads the ideal customer profile and the schema.
- **Read:** `01-ideal-customer-profile.md`, `02-customer-relationship-system-design.md`, `run-report.md` (what is belief, not evidence: no source for size limits, buyer title or win rates).
- **Learn:** target criteria and disqualifiers; objects, fields and lifecycle stages; why the Person object stays empty in the first build (no personal data).
- **Do by hand:** change one criterion in the profile and predict, before running anything, which later slice outputs would change.
- **Done when:** you can say which parts of the profile are evidence and which are a guess.
- **Go deeper (files and pipelines behind this step):** `Work/job-hunt/company-research/secfix/` (research, analysis, playbook versions one to three and `research-corrections.md`: the Secfix study the profile was drawn from); `problem-brief.md` and `problem-diagnosis.yaml`; chat `.machine/chats/2026-12-12-secfix-gtm-os-first-run/` (the first run, including the cost finding).

### Step 13: Research and fit (slices 3 and 4)

- **Goal:** know how a sourced record becomes a fit judgment without inventing facts.
- **Read:** `03-account-research-records/procedure.md`, `method-note.md`, `cohort.md`; `04-account-fit/procedure.md`, `fit-rules.md`, `fit-table.md`; ChatGPT's reviews `chatgpt-review-of-slice-3.md` and `chatgpt-review-of-slices-4-to-6.md` with `fixes-applied-slices-4-to-6.md`.
- **Learn:** why unknown is kept apart from negative; why fit never edits a research record; how a reviewer's finding becomes a fix.
- **Do by hand:** apply the five moves in step 11. Then try to break fit: find a company where public evidence is missing and check the output says "unknown", not "no".
- **Done when:** you can show one reviewer finding, the fix, and how the test now catches it.
- **Go deeper (files and pipelines behind this step):** Chats: `.machine/chats/2026-12-12-secfix-slice-3-account-records/` and `2026-12-12-secfix-slice-3-review-and-slice-5/`; the slice 3 files `failure-log.md`, `interface-test.md` and `run-report-slice-3.md`; `fixes-applied-slices-4-to-6.md` (how reviewer findings were applied); the demonstration `Work/job-hunt/company-research/secfix/demonstration/` for the reliability pattern slice 3 reuses.

### Step 14: Timing and prioritization (slices 5 and 6)

- **Goal:** understand why timing and fit stay separate until ranking.
- **Read:** `05-timing-indicators/procedure.md`, `timing-rules.md`, `synthetic-fixtures.jsonl`; `06-account-prioritization/procedure.md`, `prioritization-rules.md`, `priority-table.md`, `overfit-check.md`.
- **Learn:** signal age and per-type freshness (a guess until tested); what overfitting means when you design rules after seeing the data; why the ranking shows reasons and gaps, not only a position.
- **Do by hand:** change one ranking rule, rerun in a scratch copy as the procedure describes, and describe how the order moved. Never save the scratch run as the real ranking.
- **Done when:** you can say what the blind classification would test and why it has not been run yet.
- **Go deeper (files and pipelines behind this step):** `gtm-os/05-timing-indicators/run-report-slice-5.md` and `gtm-os/06-account-prioritization/run-report-slice-6.md` (token cost, what is weak); `build_signals.py` and `build_priority.py` (read the code once to see where each rule lives); `test-results.txt` in each folder.

### Step 15: The slices not built yet, and what comes after

- **Goal:** know what is left so you never describe the system as finished.
- **Read:** plan sections "Slices" (rows 7 to 12) and "After the slices".
- **Learn:** the order after the build: diagnose the 238 task map against what was really needed, stress test (forced failures, bad inputs, a changed profile, a second company), freeze the pipeline, then you learn the map and write up the run for content, with the hypothetical label kept.
- **Do by hand:** when a slice lands, repeat step 11 on it. After the stress test, redo step 4 and note which of your classification fixes the run confirmed.
- **Done when:** every claim you make about the system names the slice that backs it.
- **Go deeper (files and pipelines behind this step):** `.machine/decisions.jsonl` (search `gtm-os-full-run`); `Brain/MACHINE/knowledge/gtm-238-task-classification.md` (what the diagnosis will compare against); `.machine/HANDOFF.md` (the current open work and next slice); `.claude/docs/job-hunt.md` (the evidence and classification checks any company work must follow).

---

## Part four: write and publish on LinkedIn and X

**Read this first.** Your two platform guides (`Work/content-creation/linkedin-guide.md`, `x-guide.md`) are empty templates. Nothing has been posted, and you decided that writing and video skills come after your first video and two posts, built from the parts that worked. So this part is a first-run route built on the draft checklist. Mark each step used, skipped or changed after you post, and we turn what worked into the guides.

### Step 16: Choose the one angle to ship first

- **Goal:** one piece of real work, not a plan to post.
- **Read:** `Work/content-creation/angles.md`, `Work/content-creation/drafts/2026-11-11-account-evidence-before-scoring.md`.
- **Learn:** why this one is a good first angle: its facts are saved, its claim limit is written.
- **Do by hand:** pick the angle, or one from step 9, and open its source file.
- **Done when:** the angle status is `drafting` and the source opens.
- **Go deeper (files and pipelines behind this step):** Pipeline: `.claude/pipelines/content-creation/plan-content.yaml` then `draft.yaml` and the map `Brain/MACHINE/pipelines/content-creation.md`; the full chain is discover, research, plan-content, draft, review.

### Step 17: Fix the claim limits before writing

- **Goal:** the post cannot overstate.
- **Read:** `.claude/docs/content-creation.md` (honesty rules), the angle's claim limit line.
- **Learn:** say what is assistant built, what is synthetic or hypothetical data, and what the work does not prove. Do not invent clients, employment, results or production use. Do not imply it ran in a company's own systems.
- **Do by hand:** write the limits as two plain sentences you will place in the post.
- **Done when:** a stranger reading only the post could not mistake this for a customer result.
- **Go deeper (files and pipelines behind this step):** `.claude/docs/job-hunt.md` (section on turning a company study into proof of work, labelled hypothetical); `Work/content-creation/proof-of-work.md`; the claim limit lines in `angles.md`; decision to search: `positioning` and `direction-one-person-gtm`.

### Step 18: Make the video first, if the angle fits one

- **Goal:** follow your own decision: first video, then its two posts.
- **Read:** `Work/content-creation/video-checklist-draft.md` in full.
- **Learn:** title first, then the video; script the whole opening; claim against the usual view or a sharp question; opening, problem with real stakes, what you did including what failed, lesson, one next step; deliver the title's promise early. These come from creators' own claims in `brand-library/clean/`, not tested by us.
- **Do by hand:** record. Tick the checklist after, marking what you used, skipped and changed.
- **Done when:** the file is ticked and you have the video or a written script.
- **Go deeper (files and pipelines behind this step):** `Work/content-creation/brand-library/clean/` (each creator's notes, one file per video, so you can see where a checklist line came from); `Brain/MACHINE/knowledge/research/brand-videos-what-they-say-2026-12-09.md` (all strategies, which you follow, the order); chat `.machine/chats/2026-12-10-content-writing-skills/`.

### Step 19: Draft the LinkedIn post with the two-pass method

- **Goal:** a post that sounds like you, built from facts.
- **Read:** `.claude/skills/draft-post/SKILL.md`, the voice file from step 6.
- **Learn:** pass one: I write the fact spine from the source and you write a rough draft in your own words (about two minutes, ugly is fine). Pass two: I add sentences only between yours, never two of mine in a row, under about 40 percent of the words. Your opening sentence stays.
- **Do by hand:** run `/draft-post` on the angle, write the rough draft, read the interleaved result and cut any sentence that is not yours in spirit.
- **Done when:** the draft is saved in `Work/content-creation/drafts/` with every fact traceable to the source.
- **Go deeper (files and pipelines behind this step):** Pipeline: `.claude/pipelines/content-creation/draft.yaml`; skill: `.claude/skills/draft-post/SKILL.md`; voice checks it loads: `.claude/skills/de-slop/references/checks/voice.md` and `.claude/skills/de-slop/references/contexts/marketing.md`; background chat: `.machine/chats/2026-10-22-content-skeleton/`.

### Step 20: Make the X post its own text

- **Goal:** not a cut of the LinkedIn post.
- **Read:** the checklist line "X: its own opening, not a cut of the LinkedIn text"; `Brain/MACHINE/knowledge/research/x-and-substack-algorithm-and-reading-2026-12-09.md` sections 2 and 7 (what the ranking code and the X Article examples show; labelled official, reported or guess, read the labels).
- **Learn:** the two platforms differ in what they reward; the research marks which claims are official and which are guesses.
- **Do by hand:** write a separate opening and body from the same spine. Decide single post or thread by what the material needs.
- **Done when:** the X text works without the LinkedIn post beside it.
- **Go deeper (files and pipelines behind this step):** `Brain/MACHINE/knowledge/research/x-and-substack-algorithm-and-reading-2026-12-09.md` (labels: official, reported, guess); `x-substack-segment-map-2026-12-09.md` (X and Substack ideas mapped to founder pains); `Work/content-creation/x-substack-library/` (the data).

### Step 21: Check it before you publish

- **Goal:** catch overclaims and slip words.
- **Read:** your word lists in `voice-and-audience.md`.
- **Learn:** the checks run only when you name them: say "humanize this" for the humanizer skill, or name `anti-ai` or `de-slop`. I never run them on my own.
- **Do by hand:** read the draft aloud; compare each claim to the source; remove em dashes and the words you avoid; ask whether the first lines earn the "see more" click on LinkedIn.
- **Done when:** every sentence is either yours or a traced fact.
- **Go deeper (files and pipelines behind this step):** Pipeline: `.claude/pipelines/content-creation/review.yaml` (true facts, kept sentences, platform fit); skills `.claude/skills/humanizer/SKILL.md`, `anti-ai`, `de-slop` (run only when you name them).

### Step 22: Publish, by hand

- **Goal:** the posts go out in your name, from you.
- **Do by hand:** I only draft. You paste and post on LinkedIn and X, attach the diagram or image if the draft calls for one, and check links and image display after posting. Move the angle to `shipped` and save the final text in `Work/content-creation/shipped/`.
- **Done when:** both posts are live and the final text is saved.
- **Go deeper (files and pipelines behind this step):** `Work/content-creation/shipped/` (empty now; your published texts go here); `.claude/pipelines/content-creation/review.yaml` for the sign-off checks before you press post.

### Step 23: Articles, when you have a second or third post worth expanding

- **Goal:** a longer piece only when one post cannot carry the work.
- **Read:** `Brain/MACHINE/knowledge/research/x-substack-article-analysis-2026-12-09.md` and `x-substack-linkedin-comparison-2026-12-09.md` (what X Articles and Substack examples look like, small samples, reported not proven).
- **Learn:** an article is the same fact spine with more room: problem, what you built, what failed, how to copy it, limits. The platform details (how LinkedIn articles and X Articles are formatted and distributed) are not verified in the workspace; check the platform's own help page when you get there.
- **Do by hand:** write the outline first, then run the same two-pass draft method on it.
- **Done when:** the article stands on its own for someone who saw none of your posts.
- **Go deeper (files and pipelines behind this step):** `Brain/MACHINE/knowledge/research/x-substack-article-analysis-2026-12-09.md`, `x-substack-linkedin-comparison-2026-12-09.md`; `Work/content-creation/x-substack-library/articles/` (the article examples themselves).

---

## Part five: the rhythm

### Step 24: After each post, review

- **Read:** the checklist section "After posting".
- **Do by hand:** note where viewers dropped off and any message or comment from a hiring person. Your measure is hiring managers who message you, not follower counts.
- **Done when:** the notes are saved and one change for the next post is written.
- **Go deeper (files and pipelines behind this step):** `Work/content-creation/video-checklist-draft.md` section "After posting"; `Brain/MACHINE/knowledge/taplio-post-analysis.md` (how LinkedIn post performance was analysed); `.machine/chats/2026-12-09-taplio-post-analysis/`.

### Step 25: Repeat the cycle: build, create, share, review

- **Do by hand:** each finished slice, test or correction gives you at least one candidate angle. Move it through step 9, then 16 to 22. After the first video and two posts, ask me to turn what worked into the LinkedIn guide, the X guide and the writing skill (your decision of 2026-12-10).
- **Open items to revisit:** the posting cadence is undecided (parked); the audience question of whether hiring managers respond to this kind of post is untested; the Secfix run is unfinished, so slices 7 to 12 will add material.

## What this document does not cover

- Applications and outreach to companies (follow `.claude/docs/job-hunt.md`).
- Contact finding, sending, anything that needs money or real people.
- Tool setup for ChatGPT learning; the prompt is in the archive under learn-skill.
- **Go deeper (files and pipelines behind this step):** `Brain/MACHINE/pipelines/content-creation.md` (the whole loop in run order); `.machine/parked.jsonl` (search `cadence` for the open posting-rate question); `.machine/chats/2026-12-10-content-writing-skills/` (why skills wait for the first post).

