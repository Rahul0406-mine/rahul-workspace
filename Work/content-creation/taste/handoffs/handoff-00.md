# Handoff 00: taste folder and the write skills (Rahul's voice for scripts)

## 1. Header

- Task: audit the taste folder (`Work/content-creation/taste/`) and the three draft writing skills built on it (`write-like-rahul`, `write-short`, `write-long`). Together they make Claude write video scripts and copy that sound like Rahul speaking, using his own transcripts as the voice and the creator analysis as format.
- Round: 0 (the original work, before any audit). The next auditor writes handoff-01.
- Date: 2026-12-20.
- Written by: a Claude agent (Opus 5.5, Claude Duet thread session) acting as a third party. It did not build the taste folder. It wrote this from the files on branch `content/taste-voice-2026-12-20`, the build session's working notes and Rahul's messages relayed by the main chat.
- Sources used: every file in section 9; the creator analysis files in attachment C; the build session's working notes (Duet project files, `.task-notes/`, not reachable by the auditor).
- Could not see: Rahul reading any script out loud (never done); the Duet main chat transcript itself (135 of his messages were used to build the voice profile, but only the counts and quotes in `voice-profile.md` are available here); the videos behind the creator analysis.
- Previous handoff: none.
- Version under review: branch `content/taste-voice-2026-12-20`, commit 422da30 (pull request 2 into main, not merged). The same files, merged with main for this audit, are on branch `audit/handoffs-2026-12-20`.
- Audit type: full context.

## 2. FIXED: audit protocol

1. First fix every bug with status open in section 13, including bugs the worker logged in round 0, and show proof for each fix. For each bug marked disputed, weigh both sides and either confirm the fix or reopen the bug, with the reason; if it turns on something only the owner can decide, mark it awaiting owner and add it to section 16.
2. Check section 14 to make sure no rule in section 3 and no decision agreed in earlier rounds was dropped.
3. Then audit the current version for new bugs.
4. Try to fix every new bug you find.
5. Write the next handoff using this template. Copy sections 2 and 3 unchanged, except for changes the owner stated during this round, recorded as section 3 describes.

Don’t report bugs already in section 13, whatever their status; add new evidence to the existing entry instead. If you think an earlier fix is wrong, mark it disputed, give the reason, and don’t quietly undo it. If you think a fixed rule causes a problem, raise it in section 16 and keep following the rule.

Approved by the owner on Dec 20.

If you cannot write or edit files: give each fix as exact before text and after text (quoted from the attached files, with the file name), and put the full next handoff (handoff-01, all 16 sections) in your reply. The session that ran the audit applies the fixes and saves the file.

## 3. FIXED: owner rules for this task

Rahul's rules, copied word for word from the FIXED section that every taste file carries (typos kept, as he wrote them). Source of each is given; "main chat" means his own message in the Claude Duet main chat. TR18 to TR20 are standing workspace rules recorded elsewhere, not copied from the taste FIXED section. Items: T1 = taste folder, T2 = the three skills (see section 5).

| ID | Rule | Reason | Source and where recorded | Date | Applies to |
|---|---|---|---|---|---|
| TR1 | "my copy writing with my voice (how i speak and when i write a script it should not feel like a script but like how naturally i speak)" | reason not given beyond the wording | owner's own words, main chat; every taste FIXED section | 2026-12-20 | all |
| TR2 | "first we will work on the taste for writing skills that actually sound like me, and then we will move forward to next part" | reason not given | owner's own words, main chat | 2026-12-20 | all |
| TR3 | Sources of his voice: his Handy transcripts, the raw questionnaire doc, and "every prompt i gave you in this window also can be used for that cause they are transcripts of how i speak" | they are transcripts of how he speaks | owner's own words, main chat (first part summarised by the build session) | 2026-12-20 | T1 |
| TR4 | "this very huge note is the example of the voice cause i am dictating the whole thing, so you can observe the mistakes i do, the words and sentences i repeat all the time, the imperfect grammer but that is my real thoughts and my voice" | it is his real thoughts and voice | owner's own words, questionnaire Part II answer 21 | about 2026-11-06 | T1 |
| TR5 | "this document can be very unstructured and can be very raw ... that would actually serve as a stepping stone for you to understand the way I talk, the way I use the word, like my vocabulary, my habits of repeating the words, my habits of using particular set of words" | as stated | owner's own words, Handy transcript | 2026-11-06 | T1 |
| TR6 | Rule for posts: "keep the rhythm and the words, smooth the speech slips. Posts must sound interesting to read, with the same words." | posts must sound interesting to read | recorded in `voice-and-audience.md`; not verified as his verbatim | 2026-11-11 | all |
| TR7 | "it should give a vibe where the reader thinks me as an equal expert, and share thoughts, questions" | reason not given | owner's own words, questionnaire Part II answer 8 | about 2026-11-06 | all |
| TR8 | "dont confuse expertise with experience i mean we have to share what we did rather than focusin on what i know" | reason not given | owner's own words, questionnaire Part II answer 6 | about 2026-11-06 | all |
| TR9 | "the review process should check if my own involvment is present or not, like my own thoughts are there ... it is not about right or wrong but whether it is mine" | "it is not about right or wrong but whether it is mine" | owner's own words, questionnaire Part II answer 41 | about 2026-11-06 | all, including this audit |
| TR10 | "i only want to show people what they have to see while sharing my personal thoughts but they does not need to be my entire personal life" | reason not given | owner's own words, questionnaire Part III answer 1 | about 2026-11-06 | all |
| TR11 | Exact words or cleaned up: "i need a cleaned up version when we are writing a script" | reason not given | owner's own words, main chat (answer to a question) | 2026-12-20 | all |
| TR12 | How many "okay", "right?" and "actually" in a written script: "keep them low" | reason not given | owner's own words, main chat | 2026-12-20 | all |
| TR13 | The short "It's not X. It's Y." line: "ban it" | reason not given | owner's own words, main chat | 2026-12-20 | all |
| TR14 | How X posts look (lowercase and casual, but spelled right): "mix" | reason not given | owner's own words, main chat (the question's wording is Claude's) | 2026-12-20 | all |
| TR15 | Strong words in public scripts: "only when i add them myself" | reason not given | owner's own words, main chat | 2026-12-20 | all |
| TR16 | "we will now write a new taste doc so that you can use that particular taste doc for writing long and short form content" | reason not given | owner's own words, main chat | 2026-12-20 | all |
| TR17 | "i have in my vicky few skills like anti-ai, de-slop which would be helpful for us in avoiding some sentences that sound like ai, so include them also in this" | to avoid sentences that sound like AI | owner's own words, main chat | 2026-12-20 | T1 `check-pass.md`, T2 |
| TR18 | "no cause all those 120 compay docs didnt follow the new gtm pipeline we built, so first we have to work using the gtm pipeline only then we will write the script" | the old research did not follow the GTM pipeline | owner's own words, main chat, on using the company research as a script example | 2026-12-20 | all |
| TR19 | Every document Claude writes gets a fixed section, which only Rahul changes; it is never changed unless he asks. | only he decides or changes it | owner's own words, main chat (recorded in his memory) | 2026-12-19 | all |
| TR20 | Audits use a handoff doc with full context; the auditor fixes the known bugs first, then finds new ones, and must not re-find old bugs. | so each auditor builds on the last | owner's own words, main chat (recorded in the handoff-audit skill FIXED section) | 2026-12-19 | this audit |
| TR21 | No em dashes. | reason not given | standing workspace rule (`CLAUDE.md`), cited by `writing-rules.md`; not his verbatim here | before 2026-12-20 | all |

## 4. Goal, done, and stopping rule

- Purpose: when Rahul asks Claude for a short, a long-form video script or copy, the result sounds like him talking (cleaned up, per TR11), not like a script, an AI or another creator, and every result or number in it comes from his real work (TR8, TR18). It serves his goal of being known in the GTM space for work he has done.
- Done (T1, taste folder): every rule in `writing-rules.md`, `short-form.md`, `long-form.md` and `check-pass.md` traces to evidence in his own speech or to a named creator-analysis file; nothing contradicts section 3; the open clashes are put to Rahul as questions, not decided by Claude.
- Done (T2, skills): a fresh Claude session using only the skill and the files it loads writes a script that (a) passes the checklist in `writing-rules.md`, (b) uses no invented results, and (c) Rahul, reading it out loud, says sounds like him. Part (c) has not happened yet.
- Stopping rule (default from template v1, not stated by Rahul): stop auditing when a round finds no new critical or major bugs, and move on to real testing. Real testing here means Rahul reads a script out loud, or records the same idea unscripted and the transcript is compared with the script (the next test proposed in `tests/2026-12-20-script-test.md`).

## 5. Work items and live state

| ID | Name | Round | Version | Status | Running | Blocked by | Waits on owner | Own handoff |
|---|---|---|---|---|---|---|---|---|
| T1 | Taste folder: README, voice-profile, writing-rules, examples, short-form, long-form, check-pass, two test files | 0 | commit 422da30 | done (draft v1) | nothing | nothing | section 16 Q1 to Q8 | this file |
| T2 | Skills: write-like-rahul (shared voice layer), write-short, write-long | 0 | commit 422da30 | done (draft) | nothing | no GTM pipeline work exists yet to write a real GTM script from (B01) | section 16 | this file |

Related work, not under review: the creator analysis (emotion tagging of 63 creator scripts and of 11 personal-brand course videos; Creator studio). It is an input to T1. Its own open tag questions are Rahul's and out of scope here.

## 6. Background and terms

Rahul is a final-year MTech student in India who wants to be known in the go-to-market (GTM) space for work he has done, and to earn through a GTM job and a few freelance clients. He plans short and long videos and posts about his GTM work. He works with Claude (Claude Code on his Linux computer "vicky", and Claude Duet in the cloud), ChatGPT and Grok, with no extra spending.

He dictates most of his long messages with Handy (speech to text), so his transcripts are a large sample of how he really talks. He wants scripts written for him to sound like that, cleaned of slips (TR11).

| Term | Meaning |
|---|---|
| Taste folder | `Work/content-creation/taste/`: the voice and format rules Claude writes from |
| Handy | the speech-to-text app he dictates with; `sources/handy/handy-transcripts.md` holds 65 entries, Nov 5 to Dec 19, 2026 |
| Questionnaire | his raw answers to a content questionnaire, Part I dictated, Parts II and III typed |
| Registers | spoken (Handy, dictated chat) vs typed (short chat messages); scripts come from the spoken one |
| Levels | raw (every word kept), cleaned (slips removed, his words and rhythm kept; always for scripts), tight (cleaned, one idea per section; shorts) |
| Trait | a numbered habit of his speech in `voice-profile.md` (1 to 15), each with quoted lines |
| Clash | a place where the format rules or the AI checks pull against how he really talks; the skill flags it for Rahul instead of deciding |
| Creator analysis | line-by-line emotion and structure tagging of other creators' scripts: 36 shorts (Greg Isenberg, Nate Herk, Nick Saraev, Harry Long) and 27 long videos (AI LABS, NetworkChuck, Andres Vidoza, Jordan Pulmano, Tim Yakubson); plus 11 personal-brand course videos (8 creators), finished Dec 20 after the taste folder was built |
| Playbook, copywriting learnings | summaries of what worked in those creators' scripts, scored by AI judges (not viewers) |
| anti-ai | Rahul's skill that lists AI writing tells; reader mode audits, detector mode roughens text to fool detectors |
| de-slop | Rahul's skill that grades a text on fixed checks (AI tells, factual accuracy, consistency, artifacts, readability, voice) and never edits |
| draft-post | his skill for LinkedIn and X posts built from his rough draft |
| GTM pipeline | his two-phase method for running GTM for one company (v2.1, Dec 20); TR18 says GTM results in scripts must come from work done through it |
| Beat card | the long-form middle as 6 to 8 beats (point, proof on screen, one anchor line, turn), instead of a word-for-word script |

## 7. How the work was done

1. Dec 20, morning: Rahul pushed his voice sources from vicky (commit 60d50743): Handy transcripts and the questionnaire.
2. A Claude Duet thread read them, plus his 135 main-chat messages (19 dictated, 116 typed) and 3 more from other sessions. It counted words and phrases per 1,000 words, split the spoken and typed registers, and wrote 15 traits with quoted lines (`voice-profile.md`). One Handy entry (about someone else's exam) and personal details in the questionnaire beyond his content boundary were left out.
3. It wrote `writing-rules.md` (one test, three levels, 15 do rules, 8 don't rules, what to borrow from creators, a checklist), `examples.md` (5 before and after pairs) and a first test (`tests/2026-12-20-script-test.md`: a short and a long intro checked line by line against his real speech). Commit 3933520.
4. It asked Rahul five questions. His answers (TR11 to TR15) went into every FIXED section and the "Settled" table. He also asked to include anti-ai and de-slop (TR17).
5. It wrote `short-form.md` (11 rules) and `long-form.md` (12 rules plus the script and beat card output) from the creator analysis, flagging each clash with his voice; `check-pass.md` (anti-ai in reader mode, then de-slop, with 9 clashes listed); and the skills `write-short` and `write-long`, with `write-like-rahul` as the shared voice layer. It tested each skill on one script with the full check pass (`tests/2026-12-20-skill-test.md`). Commit 5f09f7f.
6. Rahul said the old 120-company research did not follow the GTM pipeline (TR18). The 120, 59 and 238 example numbers were removed, a "GTM results rule" was added to both skills (only pipeline work; otherwise stop and ask), and the long test was redone on the handoff doc instead. Commit 422da30.
7. Choices: reader mode, not detector mode, for anti-ai (TR11 wants cleaned scripts, and no detector scores a spoken script); build from his own sentences before writing fresh ones (the first test showed fresh lines sounded scripted); clashes go to Rahul rather than being settled by Claude (TR9).

## 8. Where the work lives

- Machine and repo: private GitHub repo `Rahul0406-mine/rahul-workspace`, the same as `/home/rahulk/Work/Workspace` on vicky.
- Branch under review: `content/taste-voice-2026-12-20`, commit 422da30, pull request 2, not merged. For this audit it is merged with main (no conflicts) on branch `audit/handoffs-2026-12-20`; this handoff and its attachments are there under `Work/content-creation/taste/handoffs/`.
- Inputs on other unmerged branches: `content/emotion-analysis-2026-12-20` (emotion tagging, including the personal-brand set at commit 588e573) and `content/shorts-library-2026-12-20` (playbooks and copywriting learnings, commit a92091f).
- Creator studio (a claude.ai page with the component libraries and analysis tabs): not reachable by the auditor, not needed.
- What may be sent to an outside auditor: this file and the four attachments below. They hold Rahul's own words. Left out before sending: Handy entry 21 (about someone else's exam plans) and the personal details in questionnaire Part III answer 1 beyond the first sentence (TR10). No keys, client data or company information are in them.
- Attachments (each a verbatim copy of the repo files named inside it, made by script from branch `audit/handoffs-2026-12-20`, except the two cuts above):
  - A. `attachments-00-A-work.md`: the work under review, all 13 files: the taste folder (README, voice-profile, writing-rules, examples, short-form, long-form, check-pass, both tests), the three skills, and `de-slop-log.md`.
  - B. `attachments-00-B-voice-sources.md`: his raw voice: Handy transcripts and questionnaire answers.
  - C. `attachments-00-C-references.md`: what the rules cite: `voice-and-audience.md`; the anti-ai tells and word bank; de-slop's SKILL.md and its voice check; draft-post's SKILL.md; from the creator analysis: `short-vs-long.md`, `hooks.md`, `retention-patterns.md`, the personal-brand README, `openings.md`, `retention-patterns.md` and `personal-brand-vs-creator-long.md`, the shorts and long-form playbooks and `copywriting-learnings.md`.
  - D. `attachments-00-D-template.md`: the handoff template itself (version 3, from the handoff-audit skill), for the template questions in section 15.
- Not attached (too large, not needed to audit the rules): the 63 tagged creator scripts and the 11 tagged personal-brand videos line by line, `other-notes.md` files, the long-form creator notes, his 135 main-chat messages (only the counts and quotes in `voice-profile.md` are available).
- Side effects outside scope: `Work/content-creation/de-slop-log.md` got three entries from the skill tests. Nothing else outside the taste folder and the three skills was changed.
- Parallel work: the emotion-analysis and shorts-library branches are separate tasks; neither edits the taste folder.

## 9. The work under review

Everything is in attachment A, verbatim. Manifest:

| File | What it is | Lines | Changed this round |
|---|---|---|---|
| `taste/README.md` | what the folder is, FIXED rules, file list, how it fits other content files | 60 | round 0 |
| `taste/voice-profile.md` | sources and sizes, two registers, 15 traits with quoted lines, word bank, words he does not use, taste references, how he differs from the analysed creators | 196 | round 0 |
| `taste/writing-rules.md` | the one test, three levels, 15 do and 8 don't rules with evidence, borrow table, checklist, settled answers | 123 | round 0 |
| `taste/examples.md` | 5 before and after pairs | 68 | round 0 |
| `taste/short-form.md` | 11 format rules for shorts from the 36-short analysis, with clashes; frame | 91 | round 0 |
| `taste/long-form.md` | 12 format rules for long videos from the 27-video analysis, with clashes; script and beat card output | 89 | round 0 |
| `taste/check-pass.md` | order of the anti-ai and de-slop pass, why reader mode, 9 clashes, where they agree, where the skill decides | 75 | round 0 |
| `taste/tests/2026-12-20-script-test.md` | first test: a short and a long intro checked against his real speech | 103 | round 0 |
| `taste/tests/2026-12-20-skill-test.md` | one script per skill, with anti-ai tally and de-slop scorecards; what still reads as AI | 146 | round 0 |
| `.claude/skills/write-like-rahul/SKILL.md` | shared voice layer: files to load, steps, don'ts | 53 | round 0 |
| `.claude/skills/write-short/SKILL.md` | short script skill | 62 | round 0 |
| `.claude/skills/write-long/SKILL.md` | long script skill: opening, beat card, ending | 66 | round 0 |
| `Work/content-creation/de-slop-log.md` | log of the de-slop runs | 5 | round 0 |

Key excerpts an auditor must read first: `writing-rules.md` "The one test", "Do" and "Checklist"; `check-pass.md` "Where the checks clash with his voice"; `tests/2026-12-20-skill-test.md` "What still reads as AI".

Open to audit: everything except the FIXED sections (they restate section 3).

## 10. Changes this round

None: original work.

## 11. Decisions and assumptions

| Choice | Reason | Rejected option | Who; confirmed by owner? |
|---|---|---|---|
| Scripts always at the cleaned level | TR11 | raw (his exact words) | owner (TR11) |
| Filler cap: at most one "okay", "right?" or "actually" per 100 spoken words; one per short | turns "keep them low" into a checkable number | no number | build session; the number is not confirmed (assumption A1) |
| anti-ai in reader mode for scripts; detector mode only for a text post if he names it | TR11; no detector scores a spoken script | detector mode (adds slips back) | build session; not confirmed |
| Clashes flagged, never auto-fixed | TR9 (the review checks whether it is his) | let the checks rewrite | build session; not confirmed |
| Build from his own sentences first, then trim | first test: fresh lines read as scripted | write fresh and "add his flavour" | build session, from the test |
| Default opener: his frame word glued to the point in one sentence | his trait 1 vs the shorts' point-first opening | bare creator opening | build session; open clash for Rahul |
| End on the payoff or a real question, not a comment keyword | his open-door close vs 12 of 36 shorts' keyword ask | comment keyword | build session; open clash for Rahul |
| "I" for what he did, name the AI for what it did | on camera "we" is unclear; his own "AI will be the executor" framing | his private "we" | build session; not confirmed |
| Long form middle as a beat card, not word for word | a read script sounds scripted (TR1) | full script | build session; Rahul can ask for the full middle |
| The creator analysis is contrast and format only, never his voice | TR1 | copy creator phrasing | build session |
| Short test kept as a format test only | no real pipeline work exists for its topic (TR18) | keep the made-up middle | build session |

Assumptions: A1, the filler cap number. A2, the spoken register (Handy) is the right base for scripts; the typed register for short X replies. A3, counts per 1,000 words are rough, because Handy adds its own punctuation and some dictations appear twice (in Handy and in chat). A4, the stopping rule in section 4 is the template default.

## 12. Verification and known limits

- How to check: for any rule, find the trait or source it cites in `voice-profile.md` and the quoted lines in attachment B. For format rules, find the number in the cited creator-analysis file in attachment C. For the skills, run one with a fresh agent and only the files it loads.
- Done: two script tests (four scripts in all); anti-ai tallies before and after; three de-slop scorecards graded by subagents (logged); the 120-company examples removed after TR18.
- Not verified: no script has been read out loud by Rahul; no script was compared with an unscripted recording of the same idea; the first script test was not blind (the same session wrote and checked it); the de-slop graders were subagents of the same session.
- Known limits: all creator scores are AI judges, not viewers. Sentence lengths are rough (Handy punctuates on its own). The chat sample is 6 days. No Hindi or Telugu words were found, so code-switching is untested.
- Roll back: the branch is unmerged; main has none of these files except the sources (commit 60d50743).

## 13. Bug log

Totals: 9 bugs. Open: 7. Awaiting owner: 2. All found in round 0 by the worker (the build session's own tests) or by this handoff writer. Do not report these again; add evidence to the entry.

| ID | Item | What is wrong | Kind | Severity | Round, found by | Status | Proof or remainder; checker |
|---|---|---|---|---|---|---|---|
| B01 | T2 | The write-short test script has no real story: its middle (lines 4 to 7) is a Claude example. Only de-slop's voice check caught it. The skills now stop and ask when no GTM pipeline work exists, but no pipeline run exists yet, so no GTM script can be tested on real content. | environment | major | 0, worker | awaiting owner | `tests/2026-12-20-skill-test.md` "What still reads as AI" item 1. Needs Rahul's real story or a pipeline run (section 16 Q1). |
| B02 | T2 | Lines with no source in his speech survived the checks: the payoff line "So they use it, and they remember who gave it to them."; the contract line "By the end, you'll have the handoff doc I use now, section by section." (a NetworkChuck move); the generalisation "I think anyone who uses AI to review their own work runs into this sooner or later." AI-tell checks passed all three. | work defect | major | 0, worker | open | Same file, items 2 to 4. Fix: rewrite or cut each from his own lines, and add a rule or checklist line that catches unsourced lines (the line table in the skills is meant to). |
| B03 | T1, T2 | Test scripts are tidier than his speech: about 18 words a line (long opening) and 14 (short) against his median of about 21. Rule 7 says 8 to 25 words, mostly medium, but nothing checks it. | work defect | minor | 0, worker | open | Same file, item 5. |
| B04 | T1 | No real test of the voice yet: every check is an AI reading AI text. The proposed test (Rahul reads aloud, or records the same idea unscripted and the transcripts are compared) has not run. | process defect | major | 0, worker | open | `tests/2026-12-20-script-test.md` "Next test". Not fixable by the auditor; keep open, and judge whether the proposed test would show what section 4 needs. |
| B05 | T1 | The personal-brand creator analysis (11 course videos, 8 creators, 12,093 tagged lines, finished Dec 20 after the taste folder) is not used. `short-form.md` and `long-form.md` cite only the 63-script creator set. Its openings, retention patterns and the "personal brand vs creator long" comparison may change the long-form rules, and its 5 open tag gaps (host question, listener replies like "Mhm", comparing two options, a "stick with me" re-hook, like or Super Thanks asks) are not reflected. | work defect | major | 0, handoff writer | open | Files in attachment C. Fix: compare each long-form and short-form rule with them; add, change or mark rules, citing the file. |
| B06 | T1 | The taste files cite creator-analysis files on two other unmerged branches by branch name. If pull request 2 merges first, the citations point to files main does not have. | work defect | minor | 0, handoff writer | open | `short-form.md` and `long-form.md` "Sources"; `voice-profile.md` lines 182 and 186. Fix: cite by branch and commit, or note that the citation is valid once those branches merge. |
| B07 | T1 | Status lines are stale: README says "Nothing here has been reviewed by Rahul yet" and `examples.md` says "nothing here has been checked by Rahul yet", but his five answers, the anti-ai ask and TR18 are already in the files. | work defect | minor | 0, handoff writer | open | The "Status:" line near the top of `README.md` and of `examples.md`. |
| B08 | T1, T2 | Two voice models with no rule for which wins: de-slop's `voice.md` (July 2026, built from an interview and his first LinkedIn draft) and `voice-profile.md` (Dec 20, about 26,000 words of his speech). `check-pass.md` only says "flag it". | work defect | minor | 0, worker | awaiting owner | `check-pass.md` clash table, last row. Section 16 Q3. |
| B09 | T1 | `draft-post` says never to run anti-ai or de-slop on its own; TR17 asks for them in this work, and only `write-short` and `write-long` were changed. For a post written with the taste folder, the two skills disagree on whether the check pass runs. | work defect | minor | 0, worker | open | Build session's notes; `check-pass.md` intro; draft-post SKILL.md (attachment C). Fix: state which rule applies to posts, or put it to Rahul. |

## 14. Dropped-rules check

| Rule | Where it appears in the current work | Result |
|---|---|---|
| TR1 not a script, how he speaks | `writing-rules.md` "The one test"; every skill's purpose | present |
| TR2 taste first | README purpose | present |
| TR3 to TR5 his sources | `voice-profile.md` Sources; README "Adding a source" | present (main chat used through counts and quotes only) |
| TR6 posts keep rhythm and words | `writing-rules.md` levels (raw for his own draft in a post) | present |
| TR7 equal expert | `writing-rules.md` do 12 | present |
| TR8 share what we did | do 8 and 14; skills step 1 (facts from a real source) | present |
| TR9 review checks it is his | `check-pass.md` (clashes flagged, never auto-fixed); skills' line table | present |
| TR10 no personal life | don't 6; skills' don't lists | present |
| TR11 cleaned for scripts | levels table; check-pass reader mode | present |
| TR12 fillers low | do 6, short-form rule 9 | present, as a number he did not give (A1) |
| TR13 ban "It's not X. It's Y." | do 3; check-pass agree list; skills | present |
| TR14 X posts "mix" | `writing-rules.md` X posts line | present |
| TR15 strong words only when he adds them | don't 5 | present |
| TR16 taste doc for long and short | `short-form.md`, `long-form.md`, skills | present |
| TR17 anti-ai and de-slop | `check-pass.md`; both skills' step 6 or 8 | present; posts unclear (B09) |
| TR18 only GTM pipeline work | do 14, short-form rule 5, both skills' GTM results rule | present |
| TR19 fixed section | every taste file and skill | present |
| TR20 handoff audits | this file | present |
| TR21 no em dashes | don't 8; check-pass agree list | present |

## 15. Round result and next step

- T1 and T2, round 0: original work. 9 known bugs, 5 of them major (B01, B02, B04, B05 open or awaiting owner). Another audit round is worth running under the section 4 default.
- Next step for the auditor: follow section 2. Fix the open bugs B02, B03, B05, B06, B07, B09 with before and after text; keep B04 open with your view; leave B01 and B08 with Rahul. Then check section 14, audit everything in attachment A for new bugs, try to fix them, and write handoff-01.
- Next step if continuing without an audit: Rahul reads the long-form test opening out loud (B04), and the first GTM pipeline run gives the short a real story (B01).


Rahul's extra asks for this round (his message of 2026-12-20, 11:15 UTC, asked for this audit and for these questions). After you write handoff-01, add a part at the end of your reply titled "About the handoff itself", with:
1. Does this handoff do the job it was created for? Could you audit the work from this file and its attachments alone, with no other prompt than "Read this handoff and do what it says."? List anything you had to guess, anything missing, and anything that was there but got in the way.
2. Would you propose changes to the handoff template (attachment D, version 3, 16 sections)? For each: the section, the change as before and after text, and why.
3. Would you propose changes to the approach of writing handoffs (who writes them, when, how attachments and fixes travel, rounds, stopping)? For each: the change and why.
Keep these apart from the audit itself; they do not change sections 2 and 3, which only Rahul changes.

## 16. For the owner

| Q | Question | Options and what changes | Answer |
|---|---|---|---|
| Q1 | The short test has no real story yet (B01). Where should the first real GTM script come from? | Wait for the first pipeline run; or give one real thing you did with the pipeline so far; or test the short skill on a non-GTM topic | pending |
| Q2 | Is "at most one 'okay', 'right?' or 'actually' per 100 spoken words" what you meant by "keep them low" (A1)? | Yes; or give your number | pending |
| Q3 | Which voice model wins when de-slop's July `voice.md` and the new `voice-profile.md` disagree (B08)? | New profile wins; July model wins; flag each case | pending |
| Q4 | The 9 clashes in `check-pass.md` (for example "when it comes to", recap lines, saying a point twice, rule of three): keep each as you say it, or let the checks remove it? | Keep all; remove all; decide per clash | pending |
| Q5 | Opening: your frame word glued to the point ("So I built a handoff doc because...") or the bare creator opening? | Frame plus point (current default); bare point | pending |
| Q6 | Ending: payoff or a real question (current default), or a comment-keyword ask? | Current default; comment keyword sometimes | pending |
| Q7 | Should posts written with the taste folder also go through anti-ai and de-slop, though draft-post says not to run them on their own (B09)? | Yes for posts too; scripts only | pending |
| Q8 | Real test (B04): read the long opening out loud, or record the same idea unscripted for a transcript comparison? | Read aloud; record unscripted; both | pending |
