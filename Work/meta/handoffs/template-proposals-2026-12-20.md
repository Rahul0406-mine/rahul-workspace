# Handoff template: proposed changes from the Dec 20 ChatGPT audits

Status: proposals only. Nothing here is applied to the template ("Handoff template for audits", version 3) or to the handoff-audit skill. Rahul decides each one.

## FIXED: Rahul's rules (only Rahul changes this section)

- Audits use a HANDOFF doc. Each auditor gets a handoff with the full context: what was attempted and how, and the mistakes already found. The auditor first fixes the old bugs, then re-audits, finds new bugs, attempts fixes, and writes the next handoff. It must not re-find old bugs. (Dec 19)
- The template is sections plus a description of each, with no rules on content. Only the template is stored as an artifact. (Dec 19)
- Handoff docs live in the local workspace and must carry complete context, so one simple prompt like "audit this" is enough. (Dec 19)
- Every document has a fixed section that is never changed unless Rahul asks. (Dec 19)

## Where these come from

Two ChatGPT audits on Dec 20, each asked in the handoff's section 15 whether the handoff did its job and what it would change:
- Taste: `Work/content-creation/taste/handoffs/handoff-01.md`, part "About the handoff itself" (ChatGPT's "Mostly yes").
- GTM pipeline: `Work/gtm/runs/pipeline/handoffs/reply-03.md`, part "About the handoff itself" (ChatGPT's "Yes, with qualifications").
Both are on branch `audit/handoffs-2026-12-20`. P1 to P9 are theirs, merged where both said the same thing. P10 and P11 come from what went wrong while applying their fixes.

## Template changes

| ID | Section | Proposed change | From | What it would fix |
|---|---|---|---|---|
| P1 | 1 | Add a source-of-truth order: which version wins when two copies of the work differ (for example "the doc wins over the skill"). | pipeline | Conflicting copies treated as equal |
| P2 | 8 | Before: "The attachments list: every file an auditor without machine access must receive, and anything that could not be attached." After: "The attachments list: every file an auditor without machine access must receive, with canonical repo path, branch, commit, snapshot date and whether the copy is verbatim or edited. List unavailable dependencies separately." | taste | Unclear which branch version a source came from |
| P3 | 9 | Before: "The full current text if it is one short document." After: "The full current operative text, with every owner-approved decision written into the steps. Supplementary decision records must not override contradictory operative instructions. If the operative text cannot be supplied, list the exact differences and mark the work not ready for execution." | pipeline | Decisions kept beside the steps instead of in them (bug D2) |
| P4 | 9 | Manifest gives canonical path, branch, commit, file hash if available, line count, change status and attachment reference, plus line-numbered excerpts for every open bug and every decision the auditor must check. | taste | Auditor re-searching files for evidence |
| P5 | 12 | Say whether attachments and fixes were checked by someone other than their writer. | pipeline | Writer checks passed off as independent |
| P6 | 13 | Add the status "proposed fix" for a fix given only as text by an auditor without write access; keep "fixed unverified" for fixes actually applied. For every fix record whether it was applied, committed and independently checked, with the commit or test reference. Add a field for the owner decision a bug depends on, and a short "current action" (patch, test or ask the owner). | taste, pipeline | Text recommendations looking like real fixes |
| P7 | 14 | Add a check that the master method and any implementation of it (for example the doc and the skill) still match. | pipeline | Doc and skill drifting apart |
| P8 | 15 | Split the round result into: changes applied, fixes proposed but not applied, new bugs, bugs waiting on the owner, tests not run. End with an explicit verdict: ready for real use or not. | taste, pipeline | Overstated completion; unclear stop decision |
| P9 | 4 | Stopping rule: real testing is not "done" while a major bug is open or waiting on the owner; once the owner authorises real use, desk audits stop. | taste, pipeline | Stopping on "no new major bug" while old ones stay open |
| P10 | "How to use" and 2 | An auditor that cannot edit files may return a fix specification instead of the full next handoff; the applying session then writes the next handoff. (Today it is asked for both; the pipeline auditor wrote no handoff-04.) | this round, bug D8 | Huge replies, skipped handoffs |
| P11 | "How to use" | Auditors never re-type sections 2 and 3; the applying session copies them from the previous handoff. (The taste auditor shortened both.) | this round, taste bug B13 | Fixed sections changed by an auditor |

## Approach changes

| ID | Proposed change | From |
|---|---|---|
| A1 | Fixes travel as patches: bug ID, file, location, exact before and after, and the check that proves it. | both |
| A2 | Two-stage cycle when the auditor cannot write: audit and propose patches; the repo session applies them and commits; the next audit starts from that commit, never from a snapshot that may have changed. | both |
| A3 | The worker writes the handoff and a different agent audits it. | pipeline (already the practice) |
| A4 | Attach only the files the round needs, but keep the full manifest; large raw sources can stay as searchable attachments if each bug's evidence is in the handoff itself. | taste |
| A5 | Keep one stable bug ID across rounds (already the rule). | taste |
| A6 | After the owner authorises a pilot or a real test, the next evidence comes from that, not from another desk round. For the taste work: Rahul reads a script aloud before more rule polishing. | both |

## Claude's view

P3, P6, P10 and A2 address what actually went wrong on Dec 20 (decisions outside the steps, "fixed" meaning "text proposed", a missing handoff-04). P1, P5 and A3 are mostly already how the work runs. P4's line-numbered excerpts would make handoffs much longer; the commit pin in P2 gets most of the benefit.
