# Attachment B to pipeline handoff-03: the handoff template

Verbatim copies of the files named below, made by script on 2026-12-20. Each file starts with a line `===== FILE: <path> (<branch or commit>) =====`. Nothing inside a file was changed unless a note says so.

===== FILE: .claude/skills/handoff-audit/template.md (branch audit/handoffs-2026-12-20) =====

# Handoff template for audits

Dec 20, 2026 · @Rahul

Version 3, Dec 20, after testing on 11 real handoffs. Protocol changes approved Dec 20.

## How to use this template

- What it is: one handoff file per round. It carries everything an auditor (ChatGPT or a fresh agent) needs. The auditor gets this file, any attachments listed in section 8, and one prompt: “Read this handoff and do what it says.”
- Where it is stored: in the task’s folder in the local workspace, never as an artifact. Path: `Work/<area>/runs/<task>/handoffs/handoff-NN.md`, where NN is the round number.
- Rounds: round 0 is the original work, before any audit. Rounds 1, 2, 3 and so on are audit cycles; each auditor reads handoff-NN and writes handoff-(NN+1). A round always means one handoff cycle, never one message exchange inside a conversation. If audits ran before any handoff existed, count them as rounds and say so in section 1; the first file is then numbered after them.
- Who writes it: round 0 is written by the agent that did the work, or by a third party from the transcript (section 1 says which). Each later round is written by that round’s auditor.
- Auditors that cannot write or edit files (for example ChatGPT): they give each fix as exact before and after text and the full next handoff in their reply. The session that ran the audit applies the fixes, marks them in section 13, and saves the next file.
- Auditors with no access to the machine: attach every file listed in section 8 under attachments. Anything not attached and not pasted is out of the auditor’s reach, and the handoff says so.
- Blind audits: when the owner asks for one, the blind auditor gets only what section 1 names (usually section 9 and its attachments). The session that ran it logs the findings in section 13 and writes the next handoff.
- Sections: keep all sections, in this order. Where a section does not apply, write “none” and why in a few words. Sections 2 and 3 are fixed; every other section is edited by each round’s writer.

Each section below has a description of what goes in it. There are no rules on how to write it.

## 1. Header

Task name, round number (per item in section 5 if items are at different rounds), date, who wrote this handoff (agent or model; worker, third party or auditor), the sources the writer used and what it could not see, the previous handoff’s file name (or none), the version of the work under review (version, commit, file date or artifact version; per item in section 5 if several), and the audit type: full context, or blind with the sections the auditor may see.

## 2. FIXED: audit protocol

Identical in every handoff. No agent changes it; only the owner does.

1. First fix every bug with status open in section 13, including bugs the worker logged in round 0, and show proof for each fix. For each bug marked disputed, weigh both sides and either confirm the fix or reopen the bug, with the reason; if it turns on something only the owner can decide, mark it awaiting owner and add it to section 16.
2. Check section 14 to make sure no rule in section 3 and no decision agreed in earlier rounds was dropped.
3. Then audit the current version for new bugs.
4. Try to fix every new bug you find.
5. Write the next handoff using this template. Copy sections 2 and 3 unchanged, except for changes the owner stated during this round, recorded as section 3 describes.

Don’t report bugs already in section 13, whatever their status; add new evidence to the existing entry instead. If you think an earlier fix is wrong, mark it disputed, give the reason, and don’t quietly undo it. If you think a fixed rule causes a problem, raise it in section 16 and keep following the rule.

Approved by the owner on Dec 20.

## 3. FIXED: owner rules for this task

The owner’s rules and decisions for this task. Changes come only from the owner: either he edits this section, or the writer records a change he stated, quoting his words and the date. The round 0 writer copies the rules in from the sources. For each rule: an ID, the rule (his words where possible), the reason (or “reason not given”), the source (owner’s own words, relayed brief, standing workspace rule, or owner-approved decision) and where it was recorded, saying if the wording is not his verbatim, the date, and which work items it applies to (or all). A replaced rule stays in place, struck through, with the date and the ID of the rule that replaced it. Inferred rules do not belong here; they go in section 11 as assumptions.

## 4. Goal, done, and stopping rule

What the work is for and who it serves, how anyone can tell it is finished and correct, and when to stop auditing and move to real testing. With several work items, give done and the stopping rule per item.

## 5. Work items and live state

One row per piece of work (one row if there is only one): ID, name, round, version, status (done, in progress, blocked), what is still running, what blocks it, what waits on the owner (pointing to section 16), and its own handoff file if it has one. Every bug, decision and question elsewhere names its item ID. An item with its own handoff keeps its rules, bugs and decisions there; here it gets only its row.

## 6. Background and terms

What an auditor with no history needs: the situation, constraints, inputs, the people and tools involved, and a definition of every term the work uses.

## 7. How the work was done

The approach: steps, sources, tools, and the reasoning behind the main choices, in the order they happened.

## 8. Where the work lives

The machine, paths, repo, branch, commit and whether it is pushed, artifact links and versions, and temporary locations that may vanish. What the auditor can and cannot reach, and what may or may not be sent to an outside auditor. The attachments list: every file an auditor without machine access must receive, and anything that could not be attached. Side effects outside the task’s scope (files written elsewhere, settings changed, others’ uncommitted changes left alone), and related sessions or parallel work touching the same files.

## 9. The work under review

The full current text if it is one short document. Otherwise a manifest (each file or part, what it is, whether it changed this round, and whether it is attached, pasted or only summarized here) plus the key excerpts an auditor must read. If the work produced no usable output, the null result itself: what was looked for and why nothing qualified. Everything here is open to audit except what restates section 3.

## 10. Changes this round

What was added, removed or changed since the previous handoff, and why, with the bug IDs each change closes. Round 0: “none, original work”.

## 11. Decisions and assumptions

Choices made on purpose: the reason, the options rejected, who made it (owner, worker, or agreed between agents) and whether the owner confirmed it, so the next auditor does not report a deliberate trade-off as a mistake. Also assumptions and inferred rules, marked as such. A decision the owner approves moves to section 3 as an owner-approved rule; leave a pointer here.

## 12. Verification and known limits

How to check or reproduce the work, tests or checks run and their results, what could not be verified and why, and how to roll back. Known limits of the evidence that are neither bugs nor decisions (for example sampled reading, no audience data, auto captions).

## 13. Bug log

Every bug found so far, across all rounds. For each: an ID that never changes or gets reused, the work item, what is wrong, kind (work defect, process defect, environment, or out of scope: found here but not caused by this work, and not for the auditor to fix), severity (critical, major, minor), round found and who found it (worker, handoff writer, auditor, owner), status (open, suspected, fixed unverified, fixed verified, won’t fix, disputed, awaiting owner) with its history across rounds, the fix as short proof (before and after, or a pointer to the file, commit or test), and who checked it and whether that checker was independent of the fixer.

## 14. Dropped-rules check

Every current rule in section 3 and every decision agreed in earlier rounds, and where it appears in the current work. Any rule that can’t be found is a bug, and so is work that still follows a replaced rule.

## 15. Round result and next step

Per work item: what this round fixed, what it found that is new, and whether another audit round is worth running under the stopping rule in section 4. The exact next step for the next auditor, and the next step for anyone continuing the work instead of auditing it.

## 16. For the owner

Read by the owner, not acted on by the auditor. Open questions only the owner can decide, each with the options and what each would change; challenges to fixed rules (the rule, the problem, a suggested change); actions waiting on the owner; and the owner’s answer on each once given, with the date.

