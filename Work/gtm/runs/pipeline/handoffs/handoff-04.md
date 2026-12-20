# Handoff 04: GTM pipeline v2.1 with Rahul's answers written into the steps, and the gtm-pipeline skill

## 1. Header

- Task: audit the two-phase go-to-market (GTM) pipeline framework and the gtm-pipeline skill, after the round 4 fixes.
- Round: 4. Item W1 (framework) is at round 4; item W2 (skill) is at round 1. The next auditor, if Rahul asks for one, writes handoff-05.
- Date: 2026-12-20.
- Written by: a Claude agent (Opus 5.5, Claude Duet thread session), the session that ran the round 4 audit and applied its fixes. The round 4 audit was done by ChatGPT in a fresh temporary chat on Rahul's computer (vicky), with only the prompt "Read this handoff and do what it says." on handoff-03. ChatGPT returned the audit and fix text (`reply-03.md`) but did not write handoff-04 (bug D8), so the applying session wrote it, as the template says for auditors that cannot edit files.
- Sources used: handoff-03.md, reply-03.md, the Claude Doc "GTM pipeline v2.1 (Dec 20)" at revision 56 (after the fixes), the skill at commit 7196aa4.
- Could not see: any run of the pipeline (none yet under v2.1).
- Previous handoff: handoff-03.md (same folder).
- Version under review: W1, the Claude Doc at revision 56, full text in section 9; W2, `.claude/skills/gtm-pipeline/` at commit 7196aa4 on branch `gtm/audit-fixes-2026-12-20` (not merged into main), attachment A.
- Audit type: full context.
- Numbering: round 0 v1 build and first ChatGPT audit; round 1 blind audit; round 2 ChatGPT audit of handoff-01 (v2.1); round 3 the owner's answers (handoff-03); round 4 ChatGPT audit of handoff-03 and its fixes (this file).

## 2. FIXED: audit protocol

1. First fix every bug with status open in section 13, including bugs the worker logged in round 0, and show proof for each fix. For each bug marked disputed, weigh both sides and either confirm the fix or reopen the bug, with the reason; if it turns on something only the owner can decide, mark it awaiting owner and add it to section 16.
2. Check section 14 to make sure no rule in section 3 and no decision agreed in earlier rounds was dropped.
3. Then audit the current version for new bugs.
4. Try to fix every new bug you find.
5. Write the next handoff using this template. Copy sections 2 and 3 unchanged, except for changes the owner stated during this round, recorded as section 3 describes.

Don’t report bugs already in section 13, whatever their status; add new evidence to the existing entry instead. If you think an earlier fix is wrong, mark it disputed, give the reason, and don’t quietly undo it. If you think a fixed rule causes a problem, raise it in section 16 and keep following the rule.

Approved by the owner on Dec 20.

If you cannot write or edit files: give each fix as exact before text and after text (quoted from section 9, or from attachment A with the file name), and put the full next handoff (handoff-05, all 16 sections) in your reply. The session that ran the audit applies the fixes and saves the file.

## 3. FIXED: owner rules for this task

### 3a. Owner rules OR1 to OR11 (unchanged from handoff-02)

Items W1 and W2. Date is that of the source document; "relayed" means recorded by an auditor, not verbatim unless in quotes.

| ID | Rule | Reason | Source | Recorded in | Date |
|---|---|---|---|---|---|
| OR1 | Analyse, don’t list. Every output is a judgement backed by evidence, not a collection of findings. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR2 | Keep it small. At most 5 to 6 categories or segments per run. Each holds only its top jobs, pains and gains. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR3 | One method per run. Either category-wise or segment-wise. Never both, never cross-linked. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR4 | Mutually exclusive groups. No pain, gain, job or audience appears in two groups. If something seems to belong to two, the grouping is wrong, or the audience becomes its own segment. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR5 | Tag every claim as evidence (with its source) or assumption. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR6 | Gate between steps. A step’s check must pass before the next step starts. Rahul approves each phase gate. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR7 | Important outputs live in artifacts, not loose files. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR8 | An audience that fits more than one group is removed from both and becomes its own segment; never assign it arbitrarily | reason not given | relayed: "explicitly stated rule" (auditor wording) | round 0 audit | 2026-12-19 |
| OR9 | Categorisation is about identifying the most important items, "not about relating"; category 1 is the most important | reason not given | relayed, partial quote | round 0 audit, departures table | 2026-12-19 |
| OR10 | The lead magnet gives the complete solution the buyer needs | so the buyer could do it themselves; the company sells the doing (base pipeline) | relayed; base pipeline step 8 | round 0 audit; pipeline doc | 2026-12-19 |
| OR11 | Magnets can be for different stages of information | reason not given | relayed | round 0 audit, departures table | 2026-12-19 |

### 3b. Owner-approved decisions recorded this round (Dec 20)

Rahul answered each question in handoff-02 section 16, and bugs N2 and N3 put to him as questions, on 2026-12-20 between 10:57 and 11:09 UTC, by picking one of the numbered options offered to him in the Claude Duet task "Answer the GTM pipeline segment questions". The wording below is the decision text written into the v2.1 doc after his pick, not his own words. They are owner-approved rules for W1 and W2. None changes OR1 to OR11; where one reads against an OR rule, section 16 says so.

| ID | Answers | Decision (as recorded in the doc) | Applies to |
|---|---|---|---|
| OD-Q1 | Q1, R11 | Lead unit plus support. A category is one lead unit (one actor, one situation, one job, its top pain, its top gain) plus up to 2 supporting units with the same actor and situation. Only the lead unit sets the microservice (step 9) and the lead magnet (step 10). Supporting units add pains and gains to the value map only (step 8). | steps 6 to 10 |
| OD-Q2 | Q2, R14 | Action first. Step 7 compares pairs by action motivation, then impact, then recurrence. What counts as evidence for each criterion is unchanged. | step 7 |
| OD-Q3 | Q3, R15 | Bar plus fallback. Unchanged from v2.1: Category 1 is the highest-ranked unit with E3 or E4 on job, pain, gain and the relationship; if none qualifies, rank 1 goes forward as "Provisional Category 1: evidence insufficient". Per segment in segment mode. | step 7 |
| OD-Q4 | Q4, C2 | Split by situation. An audience is a role plus a situation. In category mode the same role may appear in two categories only when each category is a different situation. OR4 stays as written. In phase 2 a record joins the category whose situation it shows, or the higher-ranked one if it shows two. | steps 5, 8, phase 2 step 2 |
| OD-Q5 | Q5, m3 | Research if buying signs. An overlap audience that cannot support a unit gets one focused research pass only if it already shows action evidence (spend or a workaround). Otherwise it is parked with a review date. A segment rescued this way counts toward the group limit. | step 5 |
| OD-Q6 | Q6 | One magnet now, more after a test. Step 10: one magnet per group, at one awareness stage, with the complete method for one narrow outcome. A group gets a magnet for a second stage only after its first magnet passes its step 11 test. | step 10 |
| OD-Q7 | Q7, H1 | Ceiling of 6, at most 3 in the pilot. OR2 reads as a ceiling: at most 6 groups, fewer are fine, never padded. The first real run builds at most 3 groups; the rest are deferred with their reason. Step 8 applies the same limit to segments. | steps 5, 8 |
| OD-Q8 | Q8 | Pilot now. Desk audits of the framework stop. The manual pilot starts on one company now. Audit only what the pilot breaks, with the handoff-audit skill. | process |
| OD-Q9 | Q9, N1 | E2 floor. A unit is selectable only if its job, pain, gain and relationship are each E2 or better. A part with conflicting sources takes the lower grade and is flagged "conflicted". Anything below E2 goes to the assumption register until a second source arrives. Selected units below E3 carry "provisional". | steps 6, 7 |
| OD-Q10 | Q10 | Easiest to reach. Segment mode: the lead segment for the first test is the one where Rahul can line up 15 qualified people fastest (own network, open communities). Ties go to stronger action evidence in its Category 1. Recorded on the gate sheet. | gate, step 11 |
| OD-Q11 | Q11, H2 | Named exceptions go on. Only three failed checks continue, marked provisional and shown on the gate sheet: an unresolved alpha (step 2), a partly supported unit (step 6) and a Category 1 below the evidence bar (step 7). Every other failed check stops the run. No mid-run approval. | all steps; reads against OR6 (section 16) |
| OD-N3 | N3 | Confirmed or inferred. Phase 2 step 2: a record is "confirmed" for a category with a dated, sourced, still-current signal of its situation, and "inferred" when it matches the role and company profile only (labelled). If a record shows two situations, confirmed beats inferred, then the higher-ranked category wins. Step 11 test lists use confirmed records only. | phase 2 step 2, step 11 |
| OD-N2 | N2 | Locked list. Step 11: the 15 prospects per tested group are set in a fixed order before outreach. Every contact, reply, follow-up and swap is logged. Only people on the list count toward the three conversations. | step 11 |
| OD-S1 | building the skill | Rahul said yes on Dec 20 to building the research and offer parts of the skill now (and later the segment and lists-and-scoring parts, merged on his ask). The skill is the written procedure for the manual pilot, not an automation. | W2; reads against the doc's "Skills: build none until the manual pilot" |

### 3c. Standing workspace rules that touch this task (his words, recorded in his workspace rules and memory)

| ID | Rule | Date |
|---|---|---|
| SR1 | Every document has a fixed section that is never changed unless Rahul asks; only he decides or changes it. | 2026-12-19 |
| SR2 | Artifacts are not a knowledge base: only reusable templates, reference consulted again and again, or things he needs to see visually. Everything else, including task handoff docs, stays in the local workspace. (Reads against OR7; see section 16.) | 2026-12-19 |
| SR3 | Audits use a handoff doc with full context; the auditor fixes the known bugs first, then audits for new ones, and must not re-find old bugs. | 2026-12-19 |
| SR4 | Scripts and content about GTM results use only work done through the GTM pipeline. | 2026-12-20 |

## 4. Goal, done, and stopping rule

- Purpose: a base pipeline for running GTM for one company (first run: Secfix), followed by every run. Rahul builds it as GTM Engineer proof work, run by one person with AI help.
- Done (W1): the framework text says, in its steps, what the owner decided (no "where the step text differs, the decisions hold" overlay), with no open critical or major defect, and can be run by hand on the pilot.
- Done (W2): every part of the skill matches the framework step for step; any rule the skill adds is either in the framework or marked as Claude's note; a fresh agent can run a part from the skill alone.
- Stopping rule: OD-Q8 says desk audits stop and the manual pilot starts now, auditing only what the pilot breaks. Rahul then asked, on 2026-12-20 at 11:15 UTC, for this handoff to be audited by ChatGPT. Round 4 was that desk round. ChatGPT also recommends no further desk audit. The next step is the manual pilot, auditing only what the pilot breaks, unless Rahul says otherwise (section 16 P1).

## 5. Work items and live state

| ID | Name | Round | Version | Status | Running | Blocked by | Waits on owner | Own handoff |
|---|---|---|---|---|---|---|---|---|
| W1 | GTM pipeline framework, phase 1 and 2 (Claude Doc "GTM pipeline v2.1 (Dec 20)") | 4 | doc revision 56 | done for the pilot: owner decisions written into the steps | nothing | nothing | section 16 P1 to P5 | this file |
| W2 | gtm-pipeline skill: SKILL.md, research.md, segment.md, offer.md, lists-and-scoring.md | 1 | branch gtm/audit-fixes-2026-12-20, commit 7196aa4 (main has 135a7fb1) | done; fixes not merged into main | nothing | Rahul's merge | section 16 P6 | this file |

## 6. Background and terms

Situation: one person (Rahul, "the owner") builds and will run this by hand, with AI help, for one client company at a time. Method base: value proposition design and jobs to be done, from his playbook notes (not available here). No step has yet been run end to end under v2.1. An earlier light test on Secfix customer stories exists (bug R19). Phase 3 (reporting) is parked.

| Term | Meaning |
|---|---|
| GTM | go to market: how a company finds, reaches and wins customers |
| ICP | ideal customer profile: company type, size, region, buyer role, situation |
| Alpha | the most influential, successful company in the client's space (like Clay in GTM tools) |
| Job, pain, gain | what the customer is trying to do, what hurts, what they want to get |
| Ledger | table with one row per observed piece of evidence |
| Unit | one actor, one situation, one job, its top pain and top gain |
| Lead unit, supporting unit | OD-Q1: the unit that sets a group's service and magnet; up to 2 more units with the same actor and situation that only add to the value map |
| Group | a category (category mode, ranked units) or a customer segment (segment mode, separate audiences) |
| Audience | OD-Q4: a role plus a situation |
| Category 1 | highest-ranked unit that meets the evidence bar |
| Value map | pain relievers and gain creators against the current alternative |
| Microservice | the narrow service that solves a group's lead unit |
| Lead magnet | free resource giving the full do-it-yourself solution for one narrow outcome |
| E0 to E4 | evidence grades, defined in section 9 |
| Confirmed, inferred | OD-N3: how sure a phase 2 record's situation is |
| Gate | the owner's approval point; phase 1 gate pack up to two pages; phase 2 has a closing gate |
| Provisional | label carried by anything built on evidence below the bar; never a validated priority |
| Pilot | the first real manual run (Secfix); at most 3 groups (OD-Q7) |
| Secfix | the pilot client company; TISAX is an automotive security assessment its buyers may need |
| gtm-pipeline skill | the step-by-step procedure for Claude sessions running the pipeline, in the repo at `.claude/skills/gtm-pipeline/` |

## 7. How the work was done

1. Rounds 0 to 2 (Dec 19 to 20): see handoff-02 section 7. Result: Framework v2.1, with 48 logged bugs and 11 owner questions.
2. Dec 20: v2.1 written into the Claude Doc "GTM pipeline v2.1 (Dec 20)". Step 3 used the recency text from reply-01 fix 7, because handoff-02 had the phase 2 qualification text pasted into step 3 by mistake (bug D1).
3. Dec 20: the gtm-pipeline skill was built on Rahul's yes (pull request 1, merged): SKILL.md, research.md (steps 1 to 4), offer.md (steps 8 to 10); segment held.
4. Dec 20, 10:57 to 11:09 UTC: Rahul answered the seven questions that held the segment part (Q1, Q2, Q3, Q4, Q5, Q7, Q9), then Q6, Q8, Q10, Q11, then N3 and N2, one at a time, each by picking an offered option.
5. Each answer went into the doc as a new dated section ("Segment decisions (Dec 20)", "Gate, test and list decisions (Dec 20)"). The existing step text and the FIXED section were left untouched on purpose, with the line "where the step text differs, these decisions hold". A proposed rewording of OR6 was written for Rahul to accept or reject; OR6 is unchanged.
6. segment.md and lists-and-scoring.md were written and the other skill files updated to match (pull request 3, merged on Rahul's ask as commit 135a7fb1). The doc's skill table and status lines were updated (revisions 13 and 21).
7. This handoff: built from the doc at revision 21 and the skill at 135a7fb1. Section 9's v2.1 text was copied by script from handoff-02 section 9 and checked line by line against the doc: the only difference is step 3 (D1). The later doc sections were copied from the doc.
8. Round 4 (Dec 20, 11:28 to 11:39 UTC): ChatGPT audited handoff-03 in a fresh temporary chat run through Orca on vicky. Its reply (`reply-03.md`) gave before and after text for D2 (A to K), D3, R06 criteria, D4, D5 and D6, and found W2-F1 to W2-F3 (folded into D5, D4 and D6). It wrote no handoff-04.
9. Dec 20, 11:47 UTC: Rahul said "Apply the fixes". The applying session wrote them into the doc (revisions 52 to 56, direct edits, FIXED section untouched) and the skill (commit 7196aa4 on a new branch), then wrote this handoff.

## 8. Where the work lives

- W1: Claude Doc "GTM pipeline v2.1 (Dec 20)", https://claude.ai/artifact/EyLP6qXtHQWYVeki6dKNXu, revision 56. The auditor cannot reach it; its full text is in section 9.
- W2: private GitHub repo `Rahul0406-mine/rahul-workspace` (the same as `/home/rahulk/Work/Workspace` on Rahul's computer vicky), branch `gtm/audit-fixes-2026-12-20`, commit 7196aa4 (main still has 135a7fb1), folder `.claude/skills/gtm-pipeline/`. Full text in attachment A.
- This handoff: `Work/gtm/runs/pipeline/handoffs/handoff-04.md` on branch `audit/handoffs-2026-12-20` (not merged into main), beside handoff-01 to handoff-03, reply-01 and reply-03.
- May be sent to an outside auditor: this file and attachments A and B. They hold the framework and procedure only; no client data, keys or private information. Secfix is named as the pilot company; nothing confidential about it is included.
- Attachments: A. `attachments-04-A-skill.md`: verbatim copies of the five skill files at commit 7196aa4, made by script. B. `attachments-03-B-template.md`: the handoff template itself (version 3, from the handoff-audit skill), for the template questions in section 15. Nothing else is needed.
- Not attached: handoff-01, handoff-02 and reply-01 (their content is carried in sections 3, 9, 10 and 13); the older docs "GTM pipeline: phase 1 and phase 2 foundation" and the blind audit doc; Rahul's playbook notes.
- Side effects outside scope: none.
- Parallel work: none touching the doc or the skill.

## 9. The work under review

W1, the full text of the Claude Doc at revision 56, in the doc's order: the v2.1 framework with the round 4 fixes (made by applying the same text replacements to handoff-03's section 9 as were applied to the doc), then the doc's later sections (open bugs, decisions waiting, the two decision sections, the skill section). The doc's own FIXED section is section 3a above and is not repeated. Table rows are lines that start and end with a bar. Quote from this block for before and after fixes. W2 is in attachment A. Everything here is open to audit except what restates section 3.

<<<BEGIN DOC TEXT>>>

<<<BEGIN V2 TEXT>>>

Framework v2.1 (Dec 20, round 2 fixes on v2)

Changed from v2: fixes for R06, M1, M3, M8, m2, m4, m5, m6, H1, H2 (phase 2 gate only), H3, C4 and M7; see section 10. All other text is unchanged. Later on Dec 20, after the ChatGPT audit of handoff-03, Rahul's answers to Q1 to Q11, N2 and N3 were written into the steps, step 9 got criteria for the offer type (R06) and step 6's pass was reworded (D5); see reply-03.md and handoff-04.md.

Version v2 superseded the framework in “GTM pipeline audit: Claude and ChatGPT”, section A. It applies the fix list from the blind audit; everything else is kept word for word from v1.

What changed from v1

1. Category mode: the top 5 or 6 ranked units become groups, the rest go to a backlog; audience exclusivity and the overlap rule apply to segment mode only; phase 2 assigns each record to its highest-ranked matching category.
2. Mode is chosen right after synthesis (new step 5); segment mode writes membership rules before units and ranks inside each segment; cap is 10 per run (category) or 10 per segment (segment); Category 1 is the highest-ranked unit meeting the evidence bar, else rank 1 goes forward as provisional.
3. Vendor loophole closed: E4 needs a customer source the vendor did not pick or edit; anything vendor-published or curated caps at E1.
4. Restored round 4 rules: order-invariant sort with cycles and run disagreements as ties and tiers; evidence examples for impact, action and recurrence; reason codes for kept and dropped units on the gate sheet; AI walkthrough pass bar; gate record fields and tracked conditions; provisional is never a validated priority and is stamped downstream; free-resource audit needs a named meaningful difference, a query log, and narrowing that fits the membership rule.
5. Tests get a home: new step 11 between the gate and phase 2 (hand-built list of 15+ per group, category 1 first, one manual channel, run by the owner); ledger gains trigger or event and date columns that phase 2 steps 1 and 6 inherit; alpha feeds the current alternative; time or risk may stand in for cost in the pilot.
6. Test thresholds: exactly 1 of 2 or 3 showing action is signal only; “qualified” means matching the refined ICP attributes; labels carry n.
7. Skills table: a Steps column maps each skill to v2 steps; mode and boundary work sits in skill 3 before ranking; grading is sub-step 6b; the gatekeeper gets the comparison ledger, grades and drop list.

A. Framework

Rules that hold everywhere

- Analyse, do not list. Keep evidence apart from interpretation. Never invent a company fact.
- One grouping method per run: category or segment. Groups are exclusive: no unit sits in two groups. Each job, pain and gain statement names its actor and situation, so a shared broad theme is not a shared item.
- Category mode: an audience is a role plus a situation. The same role may appear in two categories only when each category is a different situation; groups stay mutually exclusive under OR4. Each category is one lead unit plus up to 2 supporting units with the same actor and situation. In phase 2 each record joins the category whose situation it shows (phase 2 step 2).
- Segment mode: groups and audiences are exclusive. An audience that fits two groups is removed from both and becomes its own segment. If that segment cannot support a unit, it gets one focused research pass only if it already shows action evidence (spend or a workaround); otherwise, or if the pass still cannot support a unit, it is parked with a review date. A segment rescued this way counts toward the group limit.
- A run may contain at most 6 groups; fewer are fine, and groups are never padded or made by merging unrelated items. The first real run (the pilot) builds at most 3 groups. In category mode, the group limit applies to categories. In segment mode, it applies to segments. If more defensible groups emerge than the limit allows, record the excess as deferred with its reason and obtain owner approval of which go into this run.
- Evidence grades: E0 unsupported (excluded); E1 one indirect or vendor source; E2 several sources with limited independence; E3 at least two independent source origins; E4 direct customer evidence of a specific situation and actual behaviour, from a customer source the vendor did not pick or edit (own interview, unsolicited review, public forum).
- Vendor cap: anything the vendor published or curated (case studies, customer stories, testimonials, quotes it chose) caps at E1, whatever its content and however many pages repeat it.
- Independence: copies, quotes or summaries of one observation count as one source. Unknown independence does not count.
- Provisional is never a validated priority. A provisional unit, group or Category 1 carries the word “provisional” on every artifact built from it: value map, service, magnet, test cards, gate sheet and phase 2 lists.
- Named exceptions: only three failed checks let the run continue, marked provisional and shown on the gate sheet: an unresolved alpha (step 2), a partly supported unit (step 6) and a Category 1 below the evidence bar (step 7). Every other failed check stops the run. There is no mid-run approval. OR6 itself is unchanged.
- Important outputs live in named, versioned artifacts, not loose files. Maintain an artifact register recording artifact name, purpose, version, location, owner, date and upstream inputs. Every gate references the exact versions reviewed. Working notes may remain temporary, but decisions, evidence, specifications, tests and approvals must be preserved in their designated artifacts.

Phase 1: research, analysis, lead magnet

| Step | Input | Processing rule | Output | Pass | On fail |
| 1. Market and ICP hypothesis | Company, offer, market sources | Define the market, then a first ideal customer profile. Separate facts from assumptions. | Market boundary, ICP hypothesis, exclusions, unknowns | Scope is explicit and researchable | Reassess the market hypothesis. Depending on the evidence, narrow or broaden the market, revise the ICP, change the research sources or method, or stop the run. Record the failed assumption, evidence gap, decision and reason. Do not proceed until the market boundary is researchable and the owner approves the revised scope. |
| 2. Alpha and ICP refinement | Step 1, competitor evidence | Name the most influential, successful player and why. Then refine the ICP. | Alpha profile (feeds the current alternative in step 8), refined ICP with its attributes, buyer and user roles | Alpha defensible, or recorded as none; ICP attributes sourced or labelled | Leave alpha unresolved; do not block |
| 3. Evidence ledger | Sources | One row per observation: source, source origin, derivation, actor, situation, type, trigger or event, observation date, publication date where available, event date where different, recency assessment, contradiction. Distinguish when an observation occurred from when it was published or collected. Record unknown dates as unknown. Assess whether evidence remains relevant to the current market and situation; do not treat old evidence as current merely because it remains accessible. Record the reason for retaining or excluding potentially stale evidence. | Ledger with stable IDs | Every record traceable | Repair or remove |
| 4. Customer synthesis | Ledger, ICP | Merge equivalent statements, split symptoms from causes, extract jobs, pains, gains, workarounds | Atomic statements with evidence IDs | Specific, distinct, traceable | Back to step 3 or mark unresolved |
| 5. Choose grouping mode and boundaries | ICP, step 4 statements | Category: same role and buying context, several opportunities; an audience is a role plus a situation, and two categories may share a role only when their situations differ. Segment: audiences differ in company, situation, roles or buying context, and it changes what matters, delivery or reach. Segment mode: write exclusive membership rules now, before any unit is built, and apply the overlap rule, including the research pass for an overlap audience that shows action evidence. Apply the group limit (at most 6, at most 3 in the pilot). | Mode and reason; segment mode: segments with inclusion and exclusion rules, overlap test, parked audiences | One mode, with reasons; segment mode: every statement’s actor fits one segment, or is parked | More research; never pick at random |
| 6. Build and grade units | Step 4 statements, step 5 boundaries | 6a build: one unit = one actor, one situation, one job, its top pain, its top gain. The relationship needs its own evidence. Segment mode: build units inside each segment. 6b grade: assign E0 to E4 to each part and to the relationship, with the vendor cap applied. Where sources conflict on a part, give that part the lower grade, flag it “conflicted” and list both sides. | Candidate units with a grade per part and for the relationship | Every part and the relationship has a traceable grade (E1 or better) citing its evidence; eligibility for selection is decided in step 7 | Split or mark provisional |
| 7. Select and rank | Graded units | Deduplicate; drop out-of-scope, vague, compound and unsupported (unsupported go to an assumption register). E2 floor: a unit is selectable only if its job, pain, gain and relationship are each E2 or better; anything below E2 goes to the assumption register until a second source arrives. A selected unit with any part below E3 carries “provisional”. Cap: at most 10 units per run in category mode, at most 10 per segment in segment mode. Choose by distinct situation and fit with the ICP, never by mention count. Give each kept and each dropped or deferred unit a written reason code. Compare in pairs: action motivation, then impact, then recurrence. Run two independent comparisons using the same candidate set, evidence and written criteria. The second run must be conducted in a fresh AI session, without access to the first run's ranking or conclusions, and with candidate presentation order changed. Preserve both comparison ledgers. Treat disagreements as ties; do not average or majority-vote the results. The owner checks evidence citations and records unresolved comparisons. Segment mode: rank inside each segment only. | Ranked units or tiers, comparison ledger, reason codes, ties, unknowns, run disagreements | Every comparison cites evidence; order does not depend on input order; the E2 floor held | Keep ties; back to step 4 or 6 |
| 8. Groups and value map | Ranked units, alpha profile | Category mode: walk the ranked units from the top, Category 1 first. A unit whose actor and situation no category has yet opens a new category as its lead unit; a unit with the same actor and situation as an existing category becomes one of its supporting units, up to 2. Stop opening categories at the group limit (at most 6, at most 3 in the pilot); the rest go to a backlog with their reason. Segment mode: each segment from step 5 is a group, led by its top-ranked unit, with up to 2 supporting units of the same actor and situation; the same group limit applies. In both modes only the lead unit sets the microservice and the lead magnet; supporting units add pains and gains to the value map only. Then current alternative (from the alpha profile and the evidence) with its cost, time or risk, pain relievers, gain creators. | Group definitions, backlog, one value map each | Exclusive; each claim beats the current alternative | Back to step 7 or research the alternative |
| 9. Microservice | Value map | Choose from the lead unit only (supporting units never set the service). Company offer: when the client's existing offer already delivers the lead unit's outcome to that actor and situation without material scope changes. Industry offer: when a repeatable industry-specific delivery method already meets the lead unit's needs, with evidence. New slice: when neither does and a distinct, feasible service can be defined. For the option chosen, document the evidence of outcome fit, delivery capability, dependencies, economics, operational constraints and differentiation; reject an option that cannot meet the outcome or cannot be delivered reliably. State outcome, inputs, work, deliverable and exclusions. Test feasibility against required capabilities, dependencies, delivery effort, economics and operational constraints. Test distinctness against existing offers and alternatives: identify what is materially different and why the group needs a separate service. Record assumptions and unresolved feasibility questions. Do not present an unverified service as deliverable. | One microservice per group | Solves that group’s unit with a clear boundary | Redesign or reject |
| 10. Lead magnet and test cards | Service, group | Full what and how for one narrow outcome at one awareness stage, for the group's lead unit; company sells the doing. One magnet per group for now; a magnet for a second awareness stage only after the first passes its step 11 test. Run the free-resource audit and the AI walkthrough. Write test cards and kill criteria. | One lead magnet per group, audit log, walkthrough log, test cards, status | All checks pass | Narrow, apply to a specific audience, or park the group |
| Gate | Gate pack of up to two pages, with links to the supporting artifacts. The summary must show the decision, evidence grades, source counts, kept and dropped units, reasons, rankings, groups, value maps, services, magnets, audit results, tests, conditions and unresolved decisions. The underlying artifacts remain the authoritative detailed records. | The approver sees: market and ICP, evidence grades and source count, kept and dropped units with reason codes, ranking and reasons, groups, value maps, services, magnets and audit results, test cards, open decisions | Approve, approve with conditions, or reject named steps; gate record | Approval recorded | No phase 2 |
| 11. First tests | Approved groups, test cards, refined ICP | The owner hand-builds a locked test list: 15 qualified prospects per group being tested, category 1 first, confirmed records only (phase 2 step 2 definition), set in a fixed order before outreach. Every contact, reply, follow-up and swap is logged; only people on the list count toward the three conversations. One manual channel; a second only for the no-reply rule. The owner runs the conversations after gate approval, before phase 2 step 2. Record each result, and every trigger or event, date and channel seen, in the ledger. Map each result to its affected hypothesis and upstream framework step. Where a result contradicts an earlier assumption or invalidates a decision, reopen the relevant named step, revise its output and repeat the affected checks. Record the revision and obtain approval at the relevant gate before relying on the revised output downstream. | Test list, conversation notes, new ledger rows, updated status labels with n | Each tested group has a status label with n | Apply the test thresholds: kill, redefine, signal only or inaccessible |

In category mode, test Category 1 first. In segment mode, test the lead segment's Category 1 first. Select the lead segment before testing: the segment where Rahul can line up 15 qualified people fastest (own network, open communities); ties go to stronger action evidence in its Category 1. Category 1 rankings are never compared across segments. Each segment retains its own Category 1. Record the selection and reason on the gate sheet. Phase 2 starts only after step 11 records the lead Category 1 test result, whatever the result. Tests of other groups may run alongside phase 2. A provisional Category 1 remains provisional and cannot be described as validated.

Fixed checks inside phase 1

Category 1. Category 1 is the highest-ranked unit that meets the evidence bar: E3 or E4 on job, pain, gain and the relationship. In segment mode this holds per segment. If none qualifies, rank 1 goes forward labelled “Provisional Category 1: evidence insufficient”, keeps its component grades and missing evidence, and the run continues. It cannot be presented as a validated priority or used to support a confident demand claim. Never manufacture one.

Reason codes at selection. For the final selection, document why each retained unit represents a materially distinct situation and why each excluded unit was deferred. Each gets a short written reason code. The codes show on the gate sheet.

Comparison reason. Criterion, evidence IDs, what A shows against B, actor and situation, confidence. “This seems more severe” fails. Missing evidence is “unknown”, not low. Never break a tie by input order, source count or AI preference.

Comparison evidence. Move to the next criterion only when the evidence does not distinguish the two units on the one before.

| Criterion | Counts as evidence |
| Action motivation | Existing spending, a workaround, hiring, a tool purchase, an external consultant or a documented attempt to solve the problem |
| Impact | Cost, time or risk to the named actor: documented lost opportunity, operational interruption, material risk, cost or substantial effort |
| Recurrence | How often the situation occurs for the actor: repeated instances within a defined period, repeated occurrences across independent customer accounts, or a recurring operational process. Never the number of mentions in the corpus |

Sort and ties. Use a deterministic comparison sort. Its output must be invariant to the order in which candidates were supplied. Cycles (A over B, B over C, C over A) and disagreements between the two runs are treated as ties. Never average the two runs or resolve them by majority vote. Unresolved ties remain in the same rank tier; if ties remain, report the result as tiers. If a tier crosses the group-limit cut, the gate decides which units go forward.

Free-resource audit. Write “A [audience] can [task] in [situation] using this”. Search: task + step-by-step guide or playbook; task + free template or checklist; outcome + implementation guide. Two search engines, first 10 non-ad results each, up to 15 resources in detail, plus official, professional and vendor libraries. Log every query, engine, date and resource reviewed. Pass only if nothing free gives substantially the same complete method to the same audience and situation, and the magnet has a named, meaningful difference, not merely a different title, format or branding. If narrowed or applied to a specific audience, the revised magnet must still fit the group's membership rule or category boundary, solve the group's top-ranked job and address its top pain. Narrowing must not evade the free-resource comparison by changing the audience, situation or promised outcome without recording the resulting change in the group definition and obtaining gate approval.

AI walkthrough. A fresh AI session gets only the magnet and its assets, attempts the task and logs every point where it must guess, infer or use knowledge the magnet did not supply. Pass: it executes the promised task with no blocking gaps or hidden instructions; every non-blocking guess is fixed or listed as a limitation. Label: “AI walkthrough passed, not user-tested”.

Awareness stage. Unaware, problem-aware, solution-aware, product-aware or most-aware. No evidence: “problem-aware, assumed, unverified”.

Gate record. Approver, date, decision, conditions, rejected steps, reason. Each condition is tracked with an owner, a check and the step it is due by. One line per group: grade, status label, open conditions.

Tests after phase 1 (category 1 first, run in step 11). Three qualified conversations about past behaviour. Qualified means the person matches the refined ICP attributes from step 2 (role, company profile, situation), checked before the conversation. 0 recognise the problem: kill or redefine. 1: inconclusive. 2 to 3 with no real action taken: signal only. 2 to 3 recognise it and exactly 1 shows action (workaround or spend): signal only, not problem-tested. 2 to 3 recognise it and at least 2 show workarounds or spend: problem-tested; go to a solution test. Nobody replies after 15 prospects, two channels, two follow-ups, 10 business days: “inaccessible, untested”, not invalid. Record the attempted channels, follow-ups, dates and number of prospects. Revisit the audience definition, prospect source and access channel. The owner must choose and record whether to retry with a revised access method, revise the audience hypothesis or defer the test. Assign a review date. Do not silently treat inaccessibility as evidence that the problem does not exist.

Status labels. Research-backed, problem-tested, solution-tested, lead-magnet-tested. Every tested label carries its n, for example “problem-tested (n=3)”. Test results update the labels. Claims never exceed the label.

Phase 2: infrastructure and delivery

| Step | Processing rule | Output | Pass | On fail |
| 1. Triggers and data sources | Observable events that signal timing, kept apart from fixed ICP traits. Start from the trigger or event and date columns of the ledger, including step 11 observations | Trigger and source spec per group | Each signal has definition, source, purpose | Drop or find a source |
| 2. Lists | Companies and people matching each group, with provenance. Each record goes to one group only. Category mode: a record joins the category whose situation it shows. It is “confirmed” with a dated, sourced, still-current signal of that situation, and “inferred” (labelled) when it matches the role and company profile only. If it shows two situations, confirmed beats inferred, then the higher-ranked category wins; record the reason. Segment mode: by the membership rules, with the same confirmed or inferred label. Only confirmed records go on step 11 test lists | Company and contact lists | Every record sourced and assigned to one group | Repair or exclude |
| 3. Qualification | Define fit and timing criteria, evidence requirements, scoring bands and missing-data treatment before scoring any record. Score fit and timing separately. Each score must cite its supporting evidence. Unknown information remains unknown, not a zero or negative. Records with insufficient information receive an explicit incomplete status and are not silently ranked equal to fully qualified records. Record the qualification rules and version used so another operator can reproduce the result. | Prioritised lists | Reproducible | Revise rules or enrich |
| 4. Infrastructure | Collect, store, process, deliver | Working stack | End-to-end test | Fix and retest |
| 5. Deliverables | Lead magnet, service assets, copy | Finished assets | Deliver the promise; owner approves | Revise |
| 6. Channels | One primary channel per group, starting from the step 11 channel observations; simulated and real delivery kept apart | Channel and delivery plan | Test delivery reaches the audience | Rethink channel |

Phase 2 has a closing gate after step 6. The owner reviews the outputs and pass conditions for steps 1 to 6 and records approve, approve with conditions or reject. Conditions have an owner, check and due step.

Phase 3, reporting, stays parked.

First Secfix pilot: minimum and deferred

| Keep in the pilot | Can wait |
| Market and ICP hypothesis; evidence ledger with source origin, trigger or event and date; jobs, pains, gains; grouping mode and boundaries before units; units and grades with the vendor cap; reason codes at selection; comparison record; one service and magnet per group; free-resource audit with log; AI walkthrough; test cards, kill criteria, gate and gate record; step 11 test list and first tests | Full stakeholder taxonomy; wide alpha comparison; deep root-cause work; cost quantification; automation mapping; infrastructure and list design (phase 2); dashboards |

For the pilot, time or risk evidence may stand in for cost, in the current alternative and in impact comparisons.

Three ways this can still give a confident wrong magnet

| Failure | Check |
| Vendor stories repeat one narrow problem and look corroborated | Source-origin audit; vendor-published or curated evidence caps at E1; keep vendor-picked evidence apart from independent |
| Job, pain and gain are each plausible but not the same actor’s | Relationship evidence names the same actor and situation, else split or provisional |
| Magnet is complete but nobody cares, or wrong awareness stage | Compare the promise with observed behaviour; category 1 problem test in step 11 |

B. Skills

Rahul approved building the gtm-pipeline skill on Dec 20 (see the skill section at the end); it is the written procedure for the manual pilot, not an automation. No skill overwrites its input; each writes a new version.

| Skill | Steps | Input | Output | Style | Format | Pass or fail |
| 1. Market, ICP and evidence ledger | 1 to 3 | Company identity, market sources, stories, reviews, job posts, interviews | Market boundary, ICP hypothesis, refined ICP attributes, alpha and reason, roles, source register, evidence records with trigger or event and date, gaps | Evidence-first, sceptical | Markdown and tables with stable IDs | Every factual claim traces to a source |
| 2. Customer synthesis | 4 | ICP, ledger | Actor, situation, job, pain, gain, obstacle, desired outcome, workaround, evidence IDs, interpretation, confidence, contradictions, open questions | Precise; observation apart from interpretation | One row per insight | No duplicates, generic claims or unsupported causes |
| 3. Mode, unit builder and prioritiser | 5 to 7 | ICP, statements, ledger | Mode and reason; segment mode: membership rules, overlap test, parked audiences; units; grade per part and relationship with vendor cap (grade sub-step 6b); eligibility; reason code per kept and dropped unit; comparison records; rank or tiers; ties; run disagreements; assumption register; Category 1 status | Comparative, explicit on doubt | Mode record, unit table, comparison ledger, ranked list | Mode chosen before units; cull applied; at most 10 per run (category) or per segment (segment); order-invariant; category 1 rule held |
| 4. Group and value architect | 8 | Ranked units, reason codes, alpha profile, segment rules | Group boundary (categories or segments, at most 6 and at most 3 in the pilot, each a lead unit with up to 2 supporting units), backlog, top job, pain, gain, current alternative with cost, time or risk, relievers, creators, assumptions, provisional stamps | Strategic, never forced | Group spec and value map per group | Groups exclusive, claims evidenced, provisional carried |
| 5. Service and lead magnet architect | 9 to 10 | Group, value map, membership rule | Service outcome, scope, exclusions, inputs, work, outputs; magnet promise, awareness stage, steps, decision rules, assets, execution boundary; free-resource audit log and named difference; walkthrough log and result | Practical, no generic content | Service spec and standalone magnet | Audit and walkthrough pass bars met; buyer can do it alone; execution still worth buying |
| 6. Validation and gatekeeper | Gate and 11 | Specs, magnet, ledger, comparison ledger, grades, drop list with reason codes, audit and walkthrough results, test results | Hypothesis, test type, participants, procedure, success, failure and kill criteria, gate sheet, gate record with tracked conditions, test list, observations, ledger rows, status labels with n, claim limits | Adversarial, conservative | One test card per hypothesis, gate report, test log | Compliments never count; no claim beyond evidence |
| 7. Phase 2 builder | Phase 2, 1 to 6 | Approved groups and specs, ledger trigger, date and channel observations, status labels | Triggers, sources, lists, fit and timing rules, stack, workflow, assets, channel, test result | Operational, reproducible | Source plans, lists, checklists | Traceable records, each assigned to one group; test delivery works |

<<<END V2 TEXT>>>

Note in the doc under step 10: Step 3 uses the recency text from ChatGPT’s round 2 reply (reply-01, fix 7). handoff-02 has the phase 2 qualification text pasted there by mistake; see open bug D1.

Bug status

Status after the ChatGPT audit of handoff-03 (Dec 20): N1, N2 and N3 are closed by Rahul's answers, now written into the steps; D1 is fixed in this doc; R19 stays outside the framework text. The full log is in handoff-04.md (Work/gtm/runs/pipeline/handoffs/).

| ID | What is wrong | Severity | Note |
| N1 | No rule for how conflicting or incomplete component grades affect eligibility of units other than Category 1 | major | Closed: Rahul's Q9 answer (E2 floor), now in steps 6 and 7. r4: decision now in the step text (D2). |
| N3 | No evidence or tie rule for deciding whether a phase 2 record matches a category | major | Closed: Rahul's Q4 and N3 answers, now in phase 2 step 2. r4: decision now in the step text (D2). |
| R19 | Secfix gate 1 desk test passed too generously (27 of 37 vendor-picked stories) | major | Outside the framework text: relabel as preliminary signal. The vendor cap now limits such evidence to E1. |
| N2 | Nothing links the three test conversations to the list of 15 qualified prospects or records substitutions | minor | Closed: Rahul's N2 answer (locked list), now in step 11. r4: decision now in the step text (D2). |
| D1 | handoff-02 step 3 (evidence ledger) carries the phase 2 qualification text instead of ChatGPT’s recency text | minor | Build script paste error. This doc uses the reply-01 fix 7 text; handoff-02 still has the error. |

Both fixes that needed a check are done: step 9 now has criteria for the offer type (R06), and step 8 applies the group limit to segments (H1).

Owner questions (all answered Dec 20)

Rahul answered all eleven questions from handoff-02 section 16 on Dec 20. His answers are in the two decision sections below and in the steps. OR2 and OR4 keep their wording; the proposed OR6 rewording is his to accept.

[The doc then lists Q1 to Q11 with their options, the same as handoff-02 section 16; not repeated here. All eleven are answered in the two sections below.]

Segment decisions (Dec 20)

Rahul answered the seven questions that held the segment part (steps 5 to 7) on 2026-12-20. They apply from the next run. These decisions are now written into the step text above. The owner rules and their FIXED section are unchanged.

[Table: Q1, Q2, Q3, Q4, Q5, Q7, Q9 with the decision and what changes. The text is identical to OD-Q1, OD-Q2, OD-Q3, OD-Q4, OD-Q5, OD-Q7 and OD-Q9 in section 3b.]

Effect on open items: bug N1 is closed by Q9, the H1 check by Q7, and bug N3 by Q4 together with the N3 answer below. None of these decisions has been tried in a run yet.

The gtm-pipeline skill’s segment.md now carries these decisions (pull request 3, merged into main Dec 20 as commit 135a7fb1).

Gate, test and list decisions (Dec 20)

Rahul answered the last four owner questions and the two remaining framework bugs on 2026-12-20. With these, every question in “Owner questions” and bugs N1, N2 and N3 have an answer. Where the step text above differs, these decisions hold. The owner rules and their FIXED section are unchanged.

[Table: Q6, Q8, Q10, Q11, N3, N2 with the decision and what changes. The text is identical to OD-Q6, OD-Q8, OD-Q10, OD-Q11, OD-N3 and OD-N2 in section 3b.]

Proposed OR6 wording, for Rahul to accept, change or reject (OR6 itself is unchanged): “Gate between steps. A step’s check must pass before the next step starts. Named exceptions (alpha unresolved, a partly supported unit, a Category 1 below the evidence bar) go on marked provisional and show on the gate sheet. Rahul approves each phase gate.”

Still open after these: bug R19 (relabel the Secfix desk test as a preliminary signal), which is outside the framework text. D1 is fixed in this doc and R06 now has criteria in step 9. None of these decisions has been tried in a run yet.

The gtm-pipeline skill now has lists-and-scoring.md built and the other parts updated to match, in the same pull request (pull request 3, merged into main Dec 20 as commit 135a7fb1).

The gtm-pipeline skill and other tools in the repo (Dec 20)

FIXED: owner rules for this section. Fixed: only Rahul changes this section.
- Every doc gets a fixed section only Rahul changes. (Rahul, Dec 19)

The gtm-pipeline skill writes this doc’s phase 1 as a step-by-step procedure for Claude sessions: the research, segment, offer and lists-and-scoring parts are built. It lives in the repo Rahul0406-mine/rahul-workspace at .claude/skills/gtm-pipeline/, on branch main (pull request 1, merged Dec 20; the segment and lists-and-scoring parts came in pull request 3, merged Dec 20 as commit 135a7fb1). Its FIXED section copies OR1 to OR11 from this doc word for word. Where the skill and this doc differ, this doc wins.

| File | Covers | Status | What holds it |
| SKILL.md | Fixed rules OR1 to OR11, how to run a part, rules that hold everywhere, status of each part | Built | Nothing |
| research.md | Phase 1 steps 1 to 4: market and ICP, alpha and ICP refinement, evidence ledger, customer synthesis | Built | Nothing (which research sources to use is still open; the skill’s list is marked as a suggestion) |
| segment.md | Phase 1 steps 5 to 7: grouping mode, units and grades, select and rank | Built (merged into main Dec 20, commit 135a7fb1) | Nothing (Q1, Q2, Q3, Q4, Q5, Q7, Q9 answered; see “Segment decisions (Dec 20)”) |
| offer.md | Phase 1 steps 8 to 10: groups and value map, microservice, lead magnet, test cards, gate pack | Built | Its groups come from the segment part; Q6 answered; fix R06 still to check |
| lists-and-scoring.md | Phase 2 steps 2 and 3: lists and qualification | Built (merged into main Dec 20, commit 135a7fb1) | Nothing (Q4, N3 and N2 answered; see “Gate, test and list decisions (Dec 20)”) |

Not in the skill yet, run by hand from this doc: the phase 1 gate and step 11 first tests (Q8, Q10, Q11 and bug N2 answered Dec 20; see “Gate, test and list decisions (Dec 20)”), phase 2 steps 1 and 4 to 6, and the phase 2 closing gate. Runs write to Work/gtm/runs/<company>/01-understand/, each output a named, versioned file listed in the run’s register.md.

Two points for Rahul:
- The Skills section above records that this skill was built on his Dec 20 yes to building the research and offer parts now. It is the written procedure for running the manual pilot, not an automation; each part still stops at its check.
- OR7 says important outputs live in artifacts. His later rule (Dec 19) says artifacts are not a knowledge base. The skill reads “artifact” here as a named, versioned file in the run folder, listed in the register. He can confirm or change that reading.

| Tool | What it does | Path in the repo |
| handoff-audit skill | Writes a handoff from the 16-section template, gives it to ChatGPT or a fresh agent with one prompt, applies the before and after fixes, writes the next handoff; includes the blind audit | .claude/skills/handoff-audit/ |
| simulation-judge skill | Runs 3 agents on opposite strategies, then a judge who sees only the rules, goal and outputs, picks the best and checks how alike they are | .claude/skills/simulation-judge/ |
| push script | Curates, zips, splits into 45 MB parts and pushes any folder, then confirms the push; plain bash, works when plan usage is out | scripts/push-to-git.sh |
| restore script | Checks, rejoins and unzips a backup made by the push script | scripts/restore-from-git.sh |

<<<END DOC TEXT>>>

## 10. Changes this round

Round 4: ChatGPT's fixes from `reply-03.md`, applied by the session that ran the audit. Wording is ChatGPT's except where noted.

| Change | Where | Closes |
|---|---|---|
| Rules list: audience = role plus situation; lead and supporting units; phase 2 joins by situation | W1 rules | D2 A (OD-Q4, OD-Q1) |
| Segment mode: research pass for an overlap audience with buying signs, else parked with a review date; "Open for owner" line removed | W1 rules, step 5 | D2 B (OD-Q5) |
| Group limit: at most 6, at most 3 in the pilot, deferred with reason | W1 rules, steps 5 and 8 | D2 C (OD-Q7), H1 |
| Named exceptions bullet (three failed checks continue, provisional; no mid-run approval) | W1 rules | D2 K (OD-Q11) |
| Step 6: conflicted parts take the lower grade; pass reworded (grading is not selection) | W1 step 6; W2 segment.md | D2 D (OD-Q9), D5, W2-F1 |
| Step 7: action, then impact, then recurrence, in the text and the comparison table; E2 floor; pass adds "the E2 floor held" | W1 step 7 and comparison table | D2 E (OD-Q2, OD-Q9) |
| Step 8: lead and supporting units, Category 1 first, group limit in both modes; only the lead sets service and magnet | W1 step 8 (wording follows segment.md's hand-over, not ChatGPT's) | D2 F (OD-Q1, OD-Q7) |
| Step 9: criteria for company offer, industry offer or new slice, from the lead unit | W1 step 9; W2 offer.md | R06 |
| Step 10: one magnet per group for the lead unit; second stage only after a passed test | W1 step 10 | D2 G (OD-Q6) |
| Step 11: locked list of 15 confirmed records, logged, only listed people count | W1 step 11 | D2 H (OD-N2, OD-N3) |
| Lead segment: easiest to reach, ties by action evidence | W1 text after the step 11 table | D2 I (OD-Q10) |
| Phase 2 step 2: confirmed or inferred, assignment by situation, ties | W1 phase 2 step 2 | D2 J (OD-Q4, OD-N3) |
| Skills line records Rahul's approval to build the skill | W1 Skills section and skill section | D2 (OD-S1) |
| Skills table (skill 4 group boundary) and "Sort and ties" cut updated to the group limit (found while applying) | W1 | D2 |
| Status sections updated: "Bug status", "Owner questions (all answered Dec 20)", decision intros, "What changed" | W1 | D3 |
| Three added rules marked "Claude's note"; scoring vs test-list eligibility made explicit | W2 lists-and-scoring.md | D4, W2-F2 |
| Step 11 checklist that points to every rule step 11 needs | W2 SKILL.md | D6, W2-F3 |

Not applied: none of ChatGPT's recommendations on P1 to P5 (they are Rahul's).

## 11. Decisions and assumptions

All choices from handoff-02 section 11 stand, except those the owner has now decided; they moved to section 3b:

| handoff-02 choice | Now |
|---|---|
| Unit as the ranked thing (Q1) | OD-Q1, lead unit plus support |
| Impact, then action, then recurrence (Q2) | replaced by OD-Q2, action first |
| E3/E4 for Category 1 with provisional fallback (Q3) | confirmed, OD-Q3 |
| One magnet per group at one stage (Q6) | confirmed for now, OD-Q6 |
| At most 6 groups (Q7) | confirmed, plus at most 3 in the pilot, OD-Q7 |
| Lead segment by a documented operational priority (Q10) | OD-Q10, easiest to reach |
| Skills not built until after the pilot | changed by the owner, OD-S1 |

Still standing, not confirmed by the owner: evidence grades are gates, never scores; cap of 10 units per run or per segment; phase 1 ends at "research-backed" with interviews in step 11; test cards, kill criteria and the gate as framework additions; gate approves test cards, not results; owner approves his own gate; missing data is not a negative; phase 3 stays parked, not tied to phase 2 approval.

Decisions made in round 3 by the session writing the answers in, not by the owner:
- Record the answers as new doc sections and leave the step text untouched, so nothing the owner had not seen changed in place. Cost: the doc now says one thing in the steps and another in the decisions (D2).
- Propose, not apply, an OR6 rewording, because OR6 is in the FIXED section.
- In the skill, read "artifact" (OR7) as a named, versioned file in the run folder listed in a register, because of SR2 (section 16 P3).

Assumptions: A2, the base pipeline's rules are the owner's standing rules. A3, severities for R01 to R20 were assigned by the round 2 writer. A4 (new), the decision text in 3b matches what Rahul meant by each pick; he picked from option text written by Claude and did not reword it.

## 12. Verification and known limits

- Check: compare each rule in section 3 and each bug in section 13 with section 9 and attachment A. Walk one imagined unit through steps 1 to 11 in both modes, applying the 3b decisions, and note where the step text and the decisions disagree or where an input is missing. Label imagined examples as hypothetical.
- Done so far: document review only. Nothing has been executed. "fixed unverified" means the text is present, not that it works in use.
- This round: section 9's v2.1 text was compared line by line with the doc by script; only step 3 differs. The 3b text was copied from the doc. The skill was compared with the doc by its writer only; no independent check.
- Limits: thresholds (10 units, 3 conversations, 15 prospects, 15 resources, 3 groups in the pilot) are pilot choices, not benchmarks. Awareness labels are the common five-stage copywriting scale. No stopping rule for research depth. None of the 3b decisions has been tried in a run.
- Roll back: v2.1 without decisions is handoff-02 section 9 (with the D1 error in step 3); v2 is in handoff-01 section 9.

## 13. Bug log

Totals: 56 bugs. Open: 1. Awaiting owner: 2. Fixed unverified: 51. Won't fix: 2.

- Open: R19 (out of scope).
- Awaiting owner: H2 (OR6 wording only), D7.
- Won't fix: R05, M2.

R = round 0 (ChatGPT audit), C/M/m = round 1 (blind audit), H = round 1 (handoff writer), N = round 2 (ChatGPT audit of handoff-01), D = found while writing the doc and the handoffs. Do not report these again; add evidence to the entry.

| ID | Item | What is wrong | Kind | Severity | Round, found by | Status | Proof or remainder; checker |
|---|---|---|---|---|---|---|---|
| R01 | W1 | No method for turning research into judgements | work defect | critical | 0, round 0 auditor | fixed unverified | Steps 3, 4, 6. Checked against v2 text by handoff writer (not the fixer). |
| R02 | W1 | Ranking method undefined; proposed 1 to 5 sum was false precision | work defect | critical | 0, round 0 auditor | fixed unverified | Step 7 pairwise; sum withdrawn. Order now OD-Q2. |
| R03 | W1 | No rule for choosing category or segment | work defect | critical | 0, round 0 auditor | fixed unverified | Step 5. |
| R04 | W1 | No real customer-profile analysis method | work defect | major | 0, round 0 auditor | fixed unverified | Steps 4 and 6. |
| R05 | W1 | Mutual exclusivity too rigid for real evidence | work defect | major | 0, round 0 auditor | won't fix | Rejected by design: owner rule is strict groups; a shared broad theme is allowed when actor and situation differ. OD-Q4 adds: audience = role plus situation. |
| R06 | W1, W2 | Microservice design has no decision framework | work defect | major | 0, round 0 auditor | fixed unverified | r2 fixed unverified: step 9 feasibility and distinctness tests added. r3: remainder reopened by this writer: the choice of company offer, industry offer or new slice rests on "documented evidence of fit" with no criteria. offer.md step 9 asks the operator to write down which evidence and why. Fix: criteria for the choice. r4: ChatGPT proposed criteria for the offer-type choice; written into step 9 and offer.md. r4: fix applied (doc revisions 52 to 56; skill commit 7196aa4) by the session that ran the audit, from reply-03; not independently checked. |
| R07 | W1 | Lead magnet design underspecified | work defect | major | 0, round 0 auditor | fixed unverified | Step 10, audit, walkthrough, test cards. |
| R08 | W1 | Value map and current-alternative analysis missing | work defect | major | 0, round 0 auditor | fixed unverified | Step 8. |
| R09 | W1 | Alpha research can bias strategy; no handling when no alpha; roles mixed up | work defect | major | 0, round 0 auditor | fixed unverified | Step 2. |
| R10 | W1 | No validation of the final output | work defect | major | 0, round 0 auditor | fixed unverified | Step 11, test thresholds, status labels. |
| R11 | W1 | A category made of separately ranked top items cannot get one microservice | work defect | critical | 0, round 0 auditor | fixed unverified | r2 awaiting owner (Q1). r3: owner decided OD-Q1 (lead unit plus support). Text is in the decision section and segment.md, not yet in steps 6 to 10 (D2). r4: decision now in the step text (D2). |
| R12 | W1 | No single term for the output per category or segment | work defect | minor | 0, round 0 auditor | fixed unverified | "Group" used for both. |
| R13 | W1 | Order of ranking and grouping unclear | work defect | major | 0, round 0 auditor | fixed unverified | Steps 5 to 8; segment.md "Handing over to the offer part". |
| R14 | W1 | Comparison order is not the owner's | work defect | minor | 0, round 0 auditor | fixed unverified | r2 awaiting owner (Q2). r3: owner decided OD-Q2 (action first). Step 7 and the comparison evidence table in section 9 still show impact first (D2); segment.md has action first. r4: decision now in the step text (D2). |
| R15 | W1 | Category 1 evidence bar stricter than asked | work defect | major | 0, round 0 auditor | fixed unverified | r2 awaiting owner (Q3). r3: owner confirmed the bar with fallback, OD-Q3. No text change needed. |
| R16 | W1 | Phase 2 inputs incomplete | work defect | major | 0, round 0 auditor | fixed unverified | Phase 2 steps 1 to 3, step 5 membership rules, ledger trigger column. |
| R17 | W1 | Evidence or assumption tag too coarse | work defect | major | 0, round 0 auditor | fixed unverified | E0 to E4, vendor cap, independence. |
| R18 | W1 | Proposals designed before the method | process defect | minor | 0, round 0 auditor | fixed unverified | Superseded by the framework. |
| R19 | W1 | Secfix gate 1 test passed too generously (27 of 37 stories; vendor-picked) | out of scope | major | 0, round 0 auditor | open | Outside the framework text: relabel `Work/gtm/runs/secfix/01-understand/check.md` as preliminary signal. Not for the framework auditor to fix. |
| R20 | W1 | Untested numbers presented as method | work defect | minor | 0, round 0 auditor | fixed unverified | Remaining thresholds are pilot choices (section 12). |
| C1 | W1 | Category mode could make up to 10 groups | work defect | critical | 1, blind auditor | fixed unverified | Step 8 cut; now also OD-Q7. |
| C2 | W1 | Category mode clashed with the overlap rule and one group per record | work defect | critical | 1, blind auditor | fixed unverified | r3: OD-Q4 replaces "categories may share one audience" with audience = role plus situation; the rules list in section 9 still says "categories may share one audience" (D2). r4: decision now in the step text (D2). |
| C3 | W1 | Segment mode ranked inside undefined segments | work defect | critical | 1, blind auditor | fixed unverified | Step 5. |
| C4 | W1 | Phase 1 tests had no list, channel or runner | work defect | critical | 1, blind auditor | fixed unverified | Step 11; r2 results reopen named steps. |
| C5 | W1 | Vendor stories could be graded E4 | work defect | critical | 1, blind auditor | fixed unverified | E4 wording and vendor cap. |
| M1 | W1 | Category 1 undefined, absent in segment mode | work defect | major | 1, blind auditor | fixed unverified | r2 lead-segment order added. r3: principle decided, OD-Q10; text after the step 11 table still says "documented operational priority" (D2). r4: decision now in the step text (D2). |
| M2 | W1 | Evidence grade does not move rank | work defect | major | 1, blind auditor | won't fix | Grade is a gate, not a score. OD-Q9 now adds an E2 floor for selection. |
| M3 | W1 | Pairwise ranking: no aggregation, cycles, independent runs | work defect | major | 1, blind auditor | fixed unverified | r2: second run in a fresh AI session with changed order. |
| M4 | W1 | Cut to 10 units ungoverned | work defect | major | 1, blind auditor | fixed unverified | Reason codes. |
| M5 | W1 | Recurrence could become mention count | work defect | major | 1, blind auditor | fixed unverified | Comparison evidence table. |
| M6 | W1 | Category 1 nearly always provisional; provisional blocks nothing | work defect | major | 1, blind auditor | fixed unverified | Provisional stamp downstream; OD-Q9 adds "provisional" below E3. |
| M7 | W1 | Soft gate | work defect | major | 1, blind auditor | fixed unverified | Record fields, tracked conditions, gate pack up to two pages. |
| M8 | W1 | Free-resource audit can be passed by narrowing | work defect | major | 1, blind auditor | fixed unverified | r2: narrowed magnet must still solve top job and pain. r3: category boundary now defined by situation (OD-Q4). |
| M9 | W1 | Alpha unused; no trigger or channel capture | work defect | major | 1, blind auditor | fixed unverified | Steps 2, 8, ledger, step 11. |
| M10 | W1 | AI walkthrough had no pass bar | work defect | major | 1, blind auditor | fixed unverified | Walkthrough check. |
| M11 | W1 | Skills did not match steps | work defect | major | 1, blind auditor | fixed unverified | Skills table. r3: the built skill (W2) has its own part-to-step map. |
| m1 | W1 | Test thresholds gap, "qualified" undefined, no n | work defect | minor | 1, blind auditor | fixed unverified | Tests and status labels. |
| m2 | W1 | "Inaccessible, untested" triggers no action | work defect | minor | 1, blind auditor | fixed unverified | r2 recovery steps. |
| m3 | W1 | Overlap plus park can discard the best buyers | work defect | minor | 1, blind auditor | fixed unverified | r2 awaiting owner (Q5). r3: OD-Q5 research pass if buying signs. The "Open for owner" line under segment mode in section 9 is now stale (D2). r4: decision now in the step text (D2). |
| m4 | W1 | Step 1 fail can only narrow | work defect | minor | 1, blind auditor | fixed unverified | r2 reassess. |
| m5 | W1 | Ledger has no date or recency | work defect | minor | 1, blind auditor | fixed unverified | r2 dates; r3 step 3 recency text now actually in the doc (D1). |
| m6 | W1 | Phase 2 qualification has no scoring rule | work defect | minor | 1, blind auditor | fixed unverified | r2 phase 2 step 3. |
| H1 | W1 | OR2 ceiling not enforced; step 8 has no segment limit | work defect | major | 1, handoff writer | fixed unverified | r3: OD-Q7. Step 8 text still lacks the limit (D2); segment.md and offer.md have it. r4: decision now in the step text (D2). |
| H2 | W1 | OR6: no phase 2 gate; fallbacks that continue | work defect | major | 1, handoff writer | awaiting owner | r2 phase 2 gate added. r3: OD-Q11 decides which failed checks continue. Remaining: whether OR6's wording changes (proposed text in section 9); Rahul's call (section 16 P2). |
| H3 | W1 | OR7 appears nowhere | work defect | minor | 1, handoff writer | fixed unverified | Artifact register. Reading of "artifact" is P3. |
| N1 | W1 | No rule for conflicting or incomplete grades of units other than Category 1 | work defect | major | 2, round 2 auditor | fixed unverified | r3: OD-Q9 (E2 floor, conflicted flag). Not yet in step 6 or 7 text (D2); in segment.md. |
| N2 | W1 | Test conversations not linked to the list of 15 | work defect | minor | 2, round 2 auditor | fixed unverified | r3: OD-N2 locked list. Not yet in step 11 text (D2); in lists-and-scoring.md. |
| N3 | W1 | No evidence or tie rule for matching a phase 2 record to a category | work defect | major | 2, round 2 auditor | fixed unverified | r3: OD-Q4 and OD-N3. Not yet in phase 2 step 2 text (D2); in lists-and-scoring.md. |
| D1 | W1 | handoff-02 step 3 carries the phase 2 qualification text instead of the recency text | process defect | minor | 2, doc builder | fixed unverified | The doc and section 9 here use reply-01 fix 7 text; handoff-02 is left as it was (history). |
| D2 | W1 | The owner's decisions sit in two added sections that override the step text "where it differs"; the step text, the rules list and the fixed checks still say the old things. Places: rules list "Category mode: categories may share one audience" and the "Open for owner" line (OD-Q4, OD-Q5); "Aim for 5 to 6" (OD-Q7); step 5 overlap rule (OD-Q5); step 6 pass (OD-Q9); step 7 order "impact, then action motivation" and the comparison evidence table order (OD-Q2) and no E2 floor (OD-Q9); step 8 "top 5 or 6" and no lead or supporting units (OD-Q1, OD-Q7); step 10 (OD-Q6); the paragraph after the step 11 table (OD-Q10); step 11 (OD-N2, confirmed records only from OD-N3); phase 2 step 2 "highest-ranked matching category" (OD-Q4, OD-N3); the gate and fail columns (OD-Q11); Skills "Build none until the manual pilot" (OD-S1). A reader running from the steps gets the old method. | work defect | major | 3, handoff writer | fixed unverified | Fix: fold each 3b decision into the step text it names, as before and after text, keeping OR1 to OR11 unchanged. r4: ChatGPT gave before and after text A to K; applied, step 8 worded from segment.md's hand-over. r4: fix applied (doc revisions 52 to 56; skill commit 7196aa4) by the session that ran the audit, from reply-03; not independently checked. |
| D3 | W1 | Status sections are stale: "Open bugs" lists N1, N2, N3 as open with no fix and counts R11, R14, R15, m3 as waiting; "Decisions waiting on Rahul" says eleven questions are unanswered; "What changed from v2" does not mention the decisions. | work defect | minor | 3, handoff writer | fixed unverified | Fix: rewrite or remove those sections once D2 is done. r4: status sections rewritten. r4: fix applied (doc revisions 52 to 56; skill commit 7196aa4) by the session that ran the audit, from reply-03; not independently checked. |
| D4 | W2 | The skill adds rules the doc does not have, not all marked as Claude's: segment.md step 6 pass "E1 or better"; lists-and-scoring.md "A record with no signal and no profile match stays unassigned and is not contacted", "Inferred records are scored like any other", and step 11 swaps "only to the next person on the same list"; offer.md's two "Claude's note" lines (search engines, walkthrough subagent) are marked. | work defect | minor | 3, handoff writer | fixed unverified | Fix: put each unmarked rule into the doc, mark it as Claude's note, or remove it. r4: the three lists-and-scoring rules marked as Claude's notes; segment.md step 6 pass reworded (D5). r4: fix applied (doc revisions 52 to 56; skill commit 7196aa4) by the session that ran the audit, from reply-03; not independently checked. |
| D5 | W1 | Step 6 pass ("all parts and the relationship supported") and the E2 floor (OD-Q9) may disagree: a unit can pass step 6 with an E1 part, then be dropped at step 7. Unclear whether that is intended (step 6 builds, step 7 selects) or a gap. | work defect | minor | 3, handoff writer | fixed unverified | Confirm or reject with a reason. r4: ChatGPT confirmed the distinction is intended (step 6 grades, step 7 selects); pass wording changed in the doc and segment.md. r4: fix applied (doc revisions 52 to 56; skill commit 7196aa4) by the session that ran the audit, from reply-03; not independently checked. |
| D6 | W2 | The step 11 rules and the phase 1 gate are spread over offer.md (test cards), lists-and-scoring.md (locked list) and SKILL.md (Q10, Q11), but no part file runs step 11. An operator could miss one. | work defect | minor | 3, handoff writer | fixed unverified | Fix: one place that lists everything step 11 needs, or a pointer list in SKILL.md. r4: step 11 checklist added to SKILL.md. r4: fix applied (doc revisions 52 to 56; skill commit 7196aa4) by the session that ran the audit, from reply-03; not independently checked. |
| D7 | W1, W2 | OR7 ("important outputs live in artifacts") reads against SR2 (artifacts are not a knowledge base). The skill reads "artifact" as a named, versioned file in the run folder listed in a register. | work defect | minor | 3, handoff writer | awaiting owner | Section 16 P3. Keep following OR7 as the skill reads it until Rahul decides. |
| D8 | process | The round 4 auditor (ChatGPT) did not write handoff-04, though protocol step 5 asks for it; it said so and gave the audit as a fix specification. | process defect | minor | 4, applying session | fixed unverified | This handoff was written by the session that applied the fixes. Template proposal: allow "fix specification plus applying session writes the next handoff" for auditors that cannot edit files. |

## 14. Dropped-rules check

| Rule or agreed decision | Where in the current work | Result |
|---|---|---|
| OR1 analyse, evidence-backed judgement | rules that hold everywhere; SKILL.md | present |
| OR2 at most 5 to 6 groups | rules; OD-Q7; segment.md group limit | present as ceiling 6, pilot 3, in the rules and steps 5 and 8 |
| OR3 one method per run | rules; step 5 | present |
| OR4 mutually exclusive | rules; OD-Q4 | present; audience = role plus situation in the rules and step 5 |
| OR5 claims tagged evidence or assumption | steps 1, 2; grades; assumption register | present |
| OR6 gates, owner approves each phase gate | pass and fail columns; phase 1 and 2 gates; OD-Q11 | present; three named exceptions continue (OD-Q11); wording change is P2 |
| OR7 outputs in artifacts | artifact register; SKILL.md register.md | present, read as versioned files (D7, P3) |
| OR8 overlap audience becomes own segment | segment mode rules; OD-Q5 | present |
| OR9 category 1 is the most important | fixed checks; OD-Q3 | present |
| OR10 complete solution | step 10; OD-Q6 | present for one narrow outcome |
| OR11 magnets for different stages | OD-Q6 (second stage after a test) | present, staged |
| OD-Q1 to OD-N2, OD-S1 | decision sections; skill files | present in the step text, the decision sections and the skill |
| SR1 fixed section | doc FIXED sections; every skill file | present |
| SR4 GTM content only from pipeline work | outside this work (taste skills) | not applicable here |
| Grade is a gate; unknown is not low; no tie-break by order, count or AI preference | fixed checks; segment.md | present |
| Independence rule; vendor cap | rules; research.md | present |
| Phase 1 ends research-backed; claims never exceed label | tests, status labels | present |
| Fit and timing apart | phase 2 step 3; lists-and-scoring.md | present |

## 15. Round result and next step

- W1, round 4: ChatGPT found no new defect beyond those logged; it gave fix text for D2, D3 and R06 and confirmed D5 as intended. All were applied (doc revision 56). Open: R19 only (outside the framework text). Awaiting Rahul: H2 (OR6 wording), D7 (OR7 reading).
- W2, round 1: D4, D5 wording and D6 applied (commit 7196aa4, branch not merged). ChatGPT's W2-F1 to W2-F3 are folded into those.
- New this round: D8 (process, the auditor wrote no next handoff).
- Stopping rule: met. No new critical or major defect was found, none is open, and Rahul's Q8 says the pilot comes next. ChatGPT recommends the same.
- Next step for an auditor, only if Rahul asks for another desk round: follow section 2; check the round 4 fixes in section 9 and attachment A against the owner decisions in section 3b (they are fixed unverified), then audit for new defects and write handoff-05.
- Next step for anyone continuing the work: Rahul merges `gtm/audit-fixes-2026-12-20` (or asks for a pull request), answers P1 to P5, then the manual Secfix pilot starts with at most 3 groups; audit only what the pilot breaks.

## 16. For the owner

| P | Question or action | Options and what changes | Answer |
|---|---|---|---|
| P1 | You decided "pilot now, desk audits stop" (Q8), then asked for this ChatGPT audit. Is this the last desk round before the pilot? | Yes, pilot next; or keep auditing until a round finds no new major bug. ChatGPT (round 4) recommends: yes, pilot next | pending |
| P2 | OR6 rewording (H2). Proposed: "Gate between steps. A step’s check must pass before the next step starts. Named exceptions (alpha unresolved, a partly supported unit, a Category 1 below the evidence bar) go on marked provisional and show on the gate sheet. Rahul approves each phase gate." | Accept; change; or keep OR6 as is and let OD-Q11 sit beside it. ChatGPT recommends accepting it, subject to your approval | pending |
| P3 | OR7 says outputs live in artifacts; your Dec 19 rule says artifacts are not a knowledge base (D7). The skill treats "artifact" as a named, versioned file in the run folder. | Confirm that reading; or reword OR7. ChatGPT recommends confirming | pending |
| P4 | R19: relabel the Secfix gate 1 desk test as a preliminary signal? | Yes (edit `runs/secfix/01-understand/check.md`); or leave it, since the pilot reruns Secfix under v2.1. ChatGPT recommends yes | pending |
| P5 | Which research sources the research part should use (step 3) is still open; the skill's list is marked as a suggestion. | Accept the suggested list for the pilot; or name sources. ChatGPT recommends accepting it, subject to your approval | pending |
| P6 | Merge the skill fixes (branch `gtm/audit-fixes-2026-12-20`, commit 7196aa4) into main? | Merge (or ask for a pull request first); or hold until the pilot | pending |
