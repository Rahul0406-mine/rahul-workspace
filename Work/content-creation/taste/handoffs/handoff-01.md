# Handoff 01: taste folder and the write skills (Rahul's voice for scripts)

## 1. Header

- Task: audit `Work/content-creation/taste/` and the three draft writing skills built on it (`write-like-rahul`, `write-short`, `write-long`).
- Round: 1.
- Date: 2026-12-20.
- Written by: ChatGPT GPT-6, round 1 auditor.
- Sources used: handoff-00 and attachments A-D supplied in this conversation. Attachment A contains the work under review; B contains Rahul's raw voice sources; C contains the cited references, including the personal-brand analysis; D contains handoff template v3.
- Could not see: the private repository, branch, commit objects, live Claude skills, Claude Duet main chat, build-session notes, the creator videos, or Rahul reading a script aloud. No repository edits or live skill runs were possible.
- Previous handoff: `handoff-00.md`.
- Version under review: the snapshots described in handoff-00, branch `audit/handoffs-2026-12-20`, based on commit 422da30. The attached text is the only version directly audited here.
- Audit type: full context from the five supplied files.

- Applied after the audit (Dec 20, by a Claude Duet session on Rahul's "Apply the fixes"): every patch in `handoff-01-proposed-patches.md`, commit bb51351 on branch `content/taste-voice-2026-12-20` (pull request 2, not merged). Differences from the patches: B02's three lines were struck through, not deleted; B10's level line in write-like-rahul also carries the B11 wording; the README skills line now says the check pass is for scripts. Sections 2 and 3 were restored word for word (B13). The next auditor reviews commit bb51351.

## 2. FIXED: audit protocol

1. First fix every bug with status open in section 13, including bugs the worker logged in round 0, and show proof for each fix. For each bug marked disputed, weigh both sides and either confirm the fix or reopen the bug, with the reason; if it turns on something only the owner can decide, mark it awaiting owner and add it to section 16.
2. Check section 14 to make sure no rule in section 3 and no decision agreed in earlier rounds was dropped.
3. Then audit the current version for new bugs.
4. Try to fix every new bug you find.
5. Write the next handoff using this template. Copy sections 2 and 3 unchanged, except for changes the owner stated during this round, recorded as section 3 describes.

Don’t report bugs already in section 13, whatever their status; add new evidence to the existing entry instead. If you think an earlier fix is wrong, mark it disputed, give the reason, and don’t quietly undo it. If you think a fixed rule causes a problem, raise it in section 16 and keep following the rule.

Approved by the owner on Dec 20.

If you cannot write or edit files: give each fix as exact before text and after text (quoted from the attached files, with the file name), and put the full next handoff (handoff-02, all 16 sections) in your reply. The session that ran the audit applies the fixes and saves the file.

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

- Purpose: scripts and copy should sound like Rahul speaking, cleaned for scripts, not like a script, AI or another creator; every result or number must come from his real work. The work serves his goal of being known in GTM for work he has done.
- Done, T1: every voice rule is traceable to Rahul's speech or a named creator-analysis source; creator formats remain distinct from his voice; unresolved clashes go to Rahul.
- Done, T2: a fresh Claude session using only the skill and loaded files writes a script that passes the checklist, contains no invented results, and is confirmed by Rahul reading it aloud as sounding like him. This last condition remains untested.
- Stopping rule: stop auditing when a round finds no new critical or major bugs and move to real testing. Real testing means Rahul reads a script aloud or records the same idea unscripted and the transcript is compared with the script.

## 5. Work items and live state

| ID | Name | Round | Version | Status | Running | Blocked by | Waits on owner | Own handoff |
|---|---|---|---|---|---|---|---|---|
| T1 | Taste folder: README, voice-profile, writing-rules, examples, short-form, long-form, check-pass, two test files | 1 | attached snapshot of commit 422da30 | in progress, proposed patches prepared | apply patches to repo and validate | no repo access in this audit | Q1-Q8; B04 real test | this file |
| T2 | Skills: write-like-rahul, write-short, write-long | 1 | attached snapshot of commit 422da30 | in progress, proposed patches prepared | apply patches and run fresh-session tests | no repo access; B01 real GTM story still unavailable | Q1, Q3, Q7, B04 | this file |

## 6. Background and terms

Rahul is a final-year MTech student in India building a professional identity in go-to-market (GTM). He uses Handy dictation extensively. Scripts should be based on the spoken register, cleaned of transcription slips while retaining his vocabulary and rhythm. The audience is GTM practitioners and startup founders who experiment and want to copy something he has done.

- Taste folder: `Work/content-creation/taste/`, voice and format rules.
- Handy: speech-to-text app; the supplied transcript file contains 65 entries, 62 with text.
- Registers: spoken dictation versus short typed chat; scripts use spoken register.
- Levels: raw, cleaned and tight. This round recommends clarifying that scripts always use Cleaned; Tight must not be presented as a competing script level unless Rahul changes TR11.
- Creator analysis: 63 creator scripts plus 11 personal-brand course videos. Scores are AI-judge scores, not viewer retention data.
- GTM pipeline: Rahul's v2.1 two-phase method. Only pipeline-produced GTM results may be presented as his GTM results.
- Anti-ai: reader-facing tell audit or detector mode; scripts use reader mode.
- De-slop: scorecard that grades but does not edit.
- Clash: a conflict between a check/format rule and Rahul's demonstrated voice; it must be surfaced rather than silently resolved.

## 7. How the work was done

1. Read the handoff protocol and fixed rules.
2. Read the attached work snapshot, focusing on the writing rules, check pass, skills and tests.
3. Read the personal-brand analysis in attachment C, including its opening patterns, retention patterns and comparison against the 27-video creator-long set.
4. Compared those findings against the existing long-form and short-form rules.
5. Checked every round-0 open or awaiting-owner bug. No changes were actually applied to the repository because the repository is not available in this session. The changes below are exact proposed patches, not claims of completed repository edits.
6. Checked all TR1-TR21 against the attached text and identified new inconsistencies.

## 8. Where the work lives

The private repository and branch are described in handoff-00: `Rahul0406-mine/rahul-workspace`, branch `audit/handoffs-2026-12-20`, based on commit 422da30. This auditor cannot access that repository, branch or commit. The five uploaded Markdown files are the complete accessible audit package. They are mounted conversation attachments, not editable working-tree copies of the private repository.

No external files, settings, branches or repository content were changed. The patches in the audit reply must be applied by the session with repository access. After applying them, that session should record the resulting commit hash and run the verification steps in section 12.

## 9. The work under review

The 13-file manifest is unchanged from handoff-00 section 9. All 13 files are present in attachment A. Attachment C contains the cited references. No file was changed by this auditor.

Key files reviewed:
- `taste/writing-rules.md`: levels, 15 do rules, 8 don't rules and checklist.
- `taste/short-form.md`: 11 short-form rules and frame.
- `taste/long-form.md`: 12 long-form rules and output.
- `taste/check-pass.md`: anti-ai and de-slop order and clashes.
- `tests/2026-12-20-skill-test.md`: the known source-attribution and AI-sounding failures.
- `.claude/skills/write-like-rahul/SKILL.md`, `write-short/SKILL.md`, `write-long/SKILL.md`.
- Attachment C: `personal-brand/README.md`, `openings.md`, `retention-patterns.md`, `personal-brand-vs-creator-long.md`.

Personal-brand findings relevant to T1:
- The 11-video personal-brand set has 12,093 tagged lines and averages 1,099.4 lines per video; the 27-video creator-long set averages 339.5.
- The two long-form sets have similar overall retention-device rates (0.56 versus 0.59 per line), but different functional mixes: personal-brand videos have more claims (13.9% versus 6.9%), teaching (17.0% versus 14.8%) and payoff (5.1% versus 3.4%), and less solution (4.3% versus 12.4%).
- Frequent personal-brand runs include Teach → Proof → Proof (132 occurrences in 11 videos), Claim → Proof → Proof (94 in 11), and Proof → Proof → Claim (85 in 11).
- Personal-brand opening labels include curiosity gap (10), outcome promise (8), story drop-in (6), number promise (5), bold claim (4), contrarian (4), call-out (3), cold open (3), question (2), result first (2), pattern interrupt (1). These are counts, not quality scores.
- Direct-you is similar in the two long-form sets (15.2% and 15.5%); this does not override Rahul's own preference for I/we and his colleague-like questions.
- The personal-brand set is long-form, not short-form. It cannot validate or invalidate short-form rules.

## 10. Changes this round

No repository changes were applied. The following exact proposed patches are supplied for the repository session:

- B02: remove three unsupported sentences from the test script and add an explicit sentence-level source/provenance check.
- B03: add a sentence-length distribution check, without forcing padding or copying dictation errors.
- B05: incorporate the personal-brand long-form evidence as additional structure options; state that it does not support short-form claims.
- B06: make cross-branch citations include branch and commit and state the merge dependency.
- B07: replace stale status claims with a precise review status.
- B09: scope the check pass to script skills; preserve `draft-post`'s own policy for posts unless Rahul explicitly asks for those checks.
- B01 and B08 remain awaiting owner.
- B04 remains open because the real voice test cannot be performed by the auditor.

New proposed fixes:
- B10: add TR18 to the shared `write-like-rahul` skill, where it is currently absent.
- B11: resolve the contradiction between "Cleaned always for scripts" and the "Tight" level being described as shorts under 60 seconds.
- B12: narrow short-form rule 5 so that TR18 is applied to GTM results, not unrelated non-GTM numbers.

## 11. Decisions and assumptions

| Choice | Reason | Rejected option | Who; owner confirmation |
|---|---|---|---|
| Keep the personal-brand data as a long-form comparison, not a replacement for the 63-script creator set | The sets cover different content and have different sizes and creator mixes | Merge the two datasets into one average | Auditor recommendation; not owner-confirmed |
| Add Teach → Proof → Proof and Claim → Proof → Proof as optional long-form sequences | These are frequent in the personal-brand analysis and do not conflict with Rahul's voice if written in his words | Make either a mandatory template | Auditor recommendation; not owner-confirmed |
| Do not change short-form format from the personal-brand long-form findings | The personal-brand set contains 11 long videos, not shorts | Infer short-form rules from long videos | Evidence boundary |
| Keep the short skill at Cleaned level | TR11 says scripts need a cleaned version; the skill already says Cleaned | Use Tight as a separate script level | Proposed consistency fix; Rahul can change TR11 only |
| For posts, preserve `draft-post`'s no-check default unless Rahul names the checks | Avoid silently changing the existing post workflow while satisfying TR17 for the script skills | Run anti-ai/de-slop automatically on every post | Proposed interpretation; owner decision still requested in Q7 |
| Do not invent a numeric sentence-length threshold | The current evidence supports a median around 21 words, but not a hard universal cutoff | Force every script to hit a target distribution | Audit recommendation |

## 12. Verification and known limits

Not run:
- No repo patch application, diff, commit or rollback.
- No fresh Claude session using only the skills.
- No anti-ai or de-slop run.
- No independent grader run.
- No Rahul read-aloud or unscripted comparison.

Verification after patches:
1. Compare each before/after patch against the working tree and confirm no FIXED section changed.
2. Search all three skills for TR18 and verify the shared voice skill carries it.
3. Confirm every script skill says Cleaned and the writing-rules level table no longer classifies scripts under Tight.
4. Confirm the post workflow does not automatically inherit script-only checks.
5. Confirm every creator-analysis citation includes the correct branch and commit and clearly states its merge dependency.
6. Run write-short and write-long in a fresh session with a real, pipeline-derived GTM work record; verify every factual sentence and number has a source.
7. Run the checklist and check pass, then have Rahul read the result aloud.

Known limits: creator-analysis scores are AI-judge scores, not audience metrics. The personal-brand dataset has 11 long videos. Listener backchannels inflate agreement in two interviews. The source package does not include the tagged videos themselves. No spoken script has yet been approved by Rahul.

Rollback: revert only the patch commit created by the repository session. Preserve the original branch and all owner-fixed sections.

## 13. Bug log

Round-0 bugs are not re-reported as new bugs. Their statuses are carried forward and updated below.

| ID | Item | What is wrong | Kind | Severity | Found | Status | Proof / next action; checker |
|---|---|---|---|---|---|---|---|
| B01 | T2 | The short test has no real story and cannot yet test a real GTM result. | environment | major | R0 worker | awaiting owner | No new evidence; needs a real pipeline run or Rahul's real story. |
| B02 | T1,T2 | Three test-script lines have no source in Rahul's speech or a real work record. | work defect | major | R0 worker | fixed unverified (applied) | Remove the unsupported payoff, NetworkChuck-style contract and broad generalisation; add a provenance gate. Applied by Claude in commit bb51351 on branch content/taste-voice-2026-12-20 (pull request 2), Dec 20, on Rahul's "Apply the fixes"; not independently checked. The three lines were struck through in the test file, not deleted, so the record of what failed stays. |
| B03 | T1,T2 | Test scripts are shorter and more uniformly shaped than Rahul's spoken sample; no check measures this. | work defect | minor | R0 worker | fixed unverified (applied) | Add a median/distribution comparison against the roughly 21-word spoken median, with no padding requirement. Applied by Claude in commit bb51351 on branch content/taste-voice-2026-12-20 (pull request 2), Dec 20, on Rahul's "Apply the fixes"; not independently checked. |
| B04 | T1 | No real voice test has been performed by Rahul. | process defect | major | R0 worker | open | Requires Rahul read-aloud or same-topic unscripted recording comparison. |
| B05 | T1 | Personal-brand analysis was omitted from the format audit. | work defect | major | R0 handoff writer | fixed unverified (applied) | Long-form evidence reviewed and optional sequence patterns proposed; short-form is explicitly marked out of scope for this long-video dataset. Applied by Claude in commit bb51351 on branch content/taste-voice-2026-12-20 (pull request 2), Dec 20, on Rahul's "Apply the fixes"; not independently checked. |
| B06 | T1 | Citations point to files on unmerged branches without commit/merge qualification. | work defect | minor | R0 handoff writer | fixed unverified (applied) | Add branch + commit 588e573 for emotion analysis and a92091f for shorts library; say they are valid only when those commits/files are available in the target branch. Applied by Claude in commit bb51351 on branch content/taste-voice-2026-12-20 (pull request 2), Dec 20, on Rahul's "Apply the fixes"; not independently checked. |
| B07 | T1 | Status statements imply no Rahul review despite his five answers and subsequent requirements being incorporated. | work defect | minor | R0 handoff writer | fixed unverified (applied) | Replace with accurate partial-review wording; do not imply the taste or scripts are approved. Applied by Claude in commit bb51351 on branch content/taste-voice-2026-12-20 (pull request 2), Dec 20, on Rahul's "Apply the fixes"; not independently checked. |
| B08 | T1,T2 | Two voice models can conflict and no precedence rule exists. | work defect | minor | R0 worker | awaiting owner | Keep unresolved until Rahul chooses new profile, July model or per-case flagging. |
| B09 | T1,T2 | `draft-post` and the taste/shared skill disagree about checks on posts. | work defect | minor | R0 worker | fixed unverified (applied) | Shared skill says script check pass applies to write-short/write-long; post workflow follows draft-post unless Rahul asks. Applied by Claude in commit bb51351 on branch content/taste-voice-2026-12-20 (pull request 2), Dec 20, on Rahul's "Apply the fixes"; not independently checked. |
| B10 | T2 | The shared `write-like-rahul` skill omits TR18, even though TR18 applies to all work and this skill can be used for copy/posts as well as scripts. | work defect | major | R1 auditor | fixed unverified (applied) | Add a GTM-results guard to shared skill: any claimed GTM result must come from pipeline v2.1; otherwise stop and ask. Applied by Claude in commit bb51351 on branch content/taste-voice-2026-12-20 (pull request 2), Dec 20, on Rahul's "Apply the fixes"; not independently checked. |
| B11 | T1,T2 | The level definitions conflict: Cleaned is "always for scripts", but Tight is defined for shorts under 60 seconds; write-short says Cleaned. | work defect | minor | R1 auditor | fixed unverified (applied) | Define Tight as a compression/editing treatment, not a competing script level; scripts remain Cleaned. Applied by Claude in commit bb51351 on branch content/taste-voice-2026-12-20 (pull request 2), Dec 20, on Rahul's "Apply the fixes"; not independently checked. |
| B12 | T1 | Short-form rule 5 says "One number, only from GTM pipeline work", which overextends TR18 beyond GTM results. | work defect | minor | R1 auditor | fixed unverified (applied) | Change to: GTM-result numbers come only from pipeline work; other factual numbers need their own real source. Applied by Claude in commit bb51351 on branch content/taste-voice-2026-12-20 (pull request 2), Dec 20, on Rahul's "Apply the fixes"; not independently checked. |
| B13 | process | Round 1 auditor's handoff-01 shortened the fixed sections: section 2 lost the paragraph for auditors that cannot edit files, and section 3's intro lost "as he wrote them". | process defect | minor | R1 applying session | fixed unverified | Sections 2 and 3 restored word for word from handoff-00 when the fixes were applied (Dec 20). |
| B14 | process | Section 3's intro says "TR18 to TR20 are standing workspace rules"; the standing rules are TR19 to TR21 (TR18 is Rahul's own words). Writer's slip in handoff-00. | process defect | minor | R1 applying session | awaiting owner | Section 3 is fixed, so the slip is left in place for Rahul to correct. |

## 14. Dropped-rules check

| Rule | Where it appears / proposed correction | Result |
|---|---|---|
| TR1 | writing-rules one test; purpose of all skills | present |
| TR2 | taste README purpose | present |
| TR3-TR5 | voice-profile sources and README source policy | present |
| TR6 | writing-rules post level | present |
| TR7 | writing-rules do 12 | present |
| TR8 | writing-rules do 8 and 14; skills' source requirement | present |
| TR9 | check-pass clash policy and skill line table | present |
| TR10 | writing-rules don't 6 and skill don't lists | present |
| TR11 | Cleaned level and script skills; clarify B11 so all scripts stay Cleaned | present, but wording conflict fixed by proposal |
| TR12 | writing-rules do 6 and short-form rule 9 | present; numeric cap remains an unconfirmed assumption |
| TR13 | writing-rules do 3; check-pass and skills | present |
| TR14 | writing-rules X-post line | present |
| TR15 | writing-rules don't 5 | present |
| TR16 | short-form, long-form and skills | present |
| TR17 | check-pass and both script skills | present; B09 scopes post behavior |
| TR18 | writing-rules do 14 and write-short/write-long; absent in shared write-like skill, add via B10 | incomplete until B10 applied |
| TR19 | fixed sections in docs and skills | present; must not be edited |
| TR20 | this handoff process | present |
| TR21 | writing-rules don't 8 and check-pass | present |

## 15. Round result and next step

- T1: the personal-brand long-form evidence has now been compared with the existing long-form rules. The short-form dataset is not covered by that comparison because the personal-brand sample is long-form only. B02, B03, B05, B06, B07 and B09 have proposed exact fixes; B04 remains open. B11 and B12 are new consistency/scope fixes. Because the patches are not applied or independently verified, no bug is marked fixed verified.
- T2: B02, B03, B09 and B10 have proposed exact fixes. B01 and B08 remain awaiting owner. B04 remains open. B11 also affects the shared script-level instructions. No live skill test was possible.
- Another audit round is worthwhile only after the repository session applies the patches and runs a fresh-session test. The next substantive test should use a real GTM pipeline record and be read aloud by Rahul.
- Next step for the repository session: apply the exact patches supplied with this handoff, preserve all FIXED sections, run the verification list in section 12, commit the changes, and update statuses with the commit/test evidence.
- Next step for Rahul: answer Q1-Q8 below and complete the read-aloud or unscripted comparison.

## 16. For the owner

| Q | Question | Options and what changes | Answer |
|---|---|---|---|
| Q1 | The short test has no real story yet (B01). Where should the first real GTM script come from? | Wait for the first pipeline run; give one real thing done with the pipeline so far; or test the short skill on a non-GTM topic. | pending |
| Q2 | Is "at most one 'okay', 'right?' or 'actually' per 100 spoken words" what you meant by "keep them low" (A1)? | Yes; or give your number. | pending |
| Q3 | Which voice model wins when de-slop's July `voice.md` and the new `voice-profile.md` disagree (B08)? | New profile wins; July model wins; flag each case. | pending |
| Q4 | The 9 clashes in `check-pass.md` (for example "when it comes to", recap lines, saying a point twice, rule of three): keep each as you say it, or let the checks remove it? | Keep all; remove all; decide per clash. | pending |
| Q5 | Opening: your frame word glued to the point ("So I built a handoff doc because...") or the bare creator opening? | Frame plus point (current default); bare point. | pending |
| Q6 | Ending: payoff or a real question (current default), or a comment-keyword ask? | Current default; comment keyword sometimes. | pending |
| Q7 | Should posts written with the taste folder also go through anti-ai and de-slop, though draft-post says not to run them on their own (B09)? | Yes for posts too; scripts only. | pending |
| Q8 | Real test (B04): read the long opening out loud, or record the same idea unscripted for a transcript comparison? | Read aloud; record unscripted; both. | pending |

## About the handoff itself

### 1. Did handoff-00 do its job?

Mostly yes. It provided the protocol, owner rules, work manifest, bug log, key excerpts, references and explicit owner questions. The attachments were enough to audit the content without a second prompt. The main limitation was not missing prose but the absence of an editable repository and the inability to run the skills or confirm the patches.

What I had to infer:
- The intended treatment of posts under TR17 versus `draft-post`'s existing no-check policy. I proposed preserving `draft-post` unless Rahul explicitly asks for the checks, but Q7 remains owner-only.
- The personal-brand set is long-form only. Its findings cannot be used to validate the short-form rules.
- A sentence-length check should be diagnostic rather than a rigid numerical target, because the available sample does not justify a hard cutoff.

What was missing or got in the way:
- No actual editable worktree or patch-application channel was supplied. The handoff does say external auditors may not have machine access, but the exact-before/after fallback is expensive for a 13-file audit.
- The section 9 manifest lists files and line counts but does not give stable line-numbered excerpts for all known bugs.
- The "do not report old bugs again" rule is useful, but round-0 bug descriptions sometimes refer to build-session notes that are not attached. The evidence should be self-contained in the bug row.
- The attachment C manifest has a few repeated/ambiguous path labels; a canonical path plus branch and commit per source would be easier to use.

### 2. Proposed changes to template v3

**Section 8, before:** "The attachments list: every file an auditor without machine access must receive, and anything that could not be attached."

**After:** "The attachments list: every file an auditor without machine access must receive, with canonical repo path, branch, commit, snapshot date and whether the copy is verbatim or edited. List unavailable dependencies separately."

**Why:** prevents ambiguity about which branch version a cited source came from.

**Section 9, before:** "Otherwise a manifest (each file or part, what it is, whether it changed this round, and whether it is attached, pasted or only summarized here) plus the key excerpts an auditor must read."

**After:** "Otherwise a manifest (canonical path, branch, commit, file hash if available, line count, change status and attachment reference) plus line-numbered excerpts for every open bug and every decision the auditor must check."

**Why:** makes evidence reproducible and reduces repeated file searching.

**Section 13, before:** "Status (open, suspected, fixed unverified, fixed verified, won’t fix, disputed, awaiting owner) with its history across rounds."

**After:** "Status (open, suspected, proposed fix, fixed unverified, fixed verified, won’t fix, disputed, awaiting owner) with its history across rounds. A fix proposed by an auditor without write access must be marked proposed fix, not fixed unverified."

**Why:** this round could not change the repo. The current status vocabulary risks implying a patch exists when only replacement text has been supplied.

**Section 13, add after the status definition:** "For every fix, record whether it was applied to the working tree, committed, and independently verified; include the commit/test reference."

**Why:** distinguishes a textual recommendation from an actual fix and a tested fix.

**Section 15, before:** "Per work item: what this round fixed, what it found that is new..."

**After:** "Per work item: separate changes actually applied, fixes proposed but not applied, bugs found new this round, bugs awaiting owner, and tests not run."

**Why:** avoids overstating completion when the auditor cannot write.

### 3. Proposed changes to how handoffs are written and used

- **Worker creates a machine-readable patch set alongside the handoff.** Include unified diffs or exact replacement blocks with canonical paths. This is more reliable than asking the next auditor to reconstruct context from prose.
- **The repository session applies patches and records the commit before the next audit begins.** The auditor should audit a fixed commit, not a snapshot that may or may not have been changed.
- **Use a two-stage cycle when the auditor lacks repository access:** first audit and propose patches; then the repository owner applies them and returns the new snapshot plus commit hash; only then mark fixes verified and audit for regressions.
- **Attach only the source files needed for the current round, but keep a complete manifest.** Large raw sources can be supplied as searchable attachments or indexed references, provided each bug's supporting evidence is included in the handoff.
- **Keep one stable bug ID across rounds.** Already required and should remain. Add a short "current action" field so the next auditor knows whether to patch, test or ask the owner.
- **Do not stop solely because there are no new critical/major bugs if any major bug remains open or awaiting owner.** The existing stopping rule says "no new critical or major bugs"; clarify that real testing is not considered complete while B01 or B04 remains unresolved.
- **Run real voice testing before polishing format further.** The goal is Rahul's voice. A read-aloud and same-topic unscripted comparison will provide stronger evidence than more AI judges or another round of stylistic heuristics.
