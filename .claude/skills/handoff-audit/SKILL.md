---
name: handoff-audit
description: Audit any piece of work through handoff files. Write a handoff from the template, give it to a fresh auditor (ChatGPT or a new agent) with one simple prompt, apply the fixes it returns, and save the next handoff. Includes the blind-audit variant. Use when Rahul asks to audit, review or second-check work with ChatGPT or another agent, or to write a handoff.
---

# Handoff audit

## FIXED (only Rahul changes this section)
- Audits use a HANDOFF doc. Each auditor gets a handoff with the full context: what was attempted and how, and the mistakes already found. The auditor first fixes the old bugs, then re-audits, finds new bugs, attempts fixes, and writes the next handoff (what it fixed plus new bugs found). It must not re-find old bugs. (Rahul, Dec 19)
- The template is sections plus a description of each, with no rules on content. Only the template is stored as an artifact. (Rahul, Dec 19)
- Handoff docs are never artifacts, and are given to ChatGPT or a new agent with one simple prompt like "audit this"; the doc alone must carry complete context. (Rahul, Dec 19) The part saying they live only in the local workspace is replaced by the next line.
- GitHub is the source of truth. One pull request is one meaningful work cycle and its handoff is committed in that same pull request; small tasks need no pull request or handoff. Preserve history, promote only reusable knowledge. Never commit secrets or sensitive information. (Rahul, Dec 20)
- Every document has a fixed section that is never changed unless Rahul asks; only he decides or changes it. (Rahul, Dec 19)
- Artifacts are not a knowledge base: only reusable templates, reference consulted again and again, or visuals. (Rahul, Dec 19)
- Where an auditor cannot edit files (ChatGPT), "fix" in the protocol means returning each fix as exact before and after text; the session that ran the audit applies it, and only Claude writes to the repo. The Claude and ChatGPT loop in the section below is approved. (Rahul, Dec 22)

## Files
- `template.md`: the handoff template, version 3 (Dec 20), 16 sections. Section 2 is the fixed audit protocol, approved by Rahul on Dec 20. Section 3 holds Rahul's rules for the task. This file in GitHub is the authoritative copy. The artifact "Handoff template for audits" (https://claude.ai/artifact/XL56pRSwxRohYFNn8ARNZc) is a reference only and never overrides it; if they differ, this file wins.

## Where handoffs live
`Work/<area>/runs/<task>/handoffs/handoff-NN.md`, NN = round number (00 = the original work). Auditor replies that are not a full handoff go beside them as `reply-NN.md`. Example: `Work/gtm/runs/pipeline/handoffs/`. The handoff is committed in the pull request for that work cycle and linked from the pull request description.

## Bug statuses (section 13)
open, suspected, fixed unverified, fixed verified, won't fix, disputed, awaiting owner. A bug ID never changes and is never reused. Each bug keeps its status history across rounds, for example "r1 fixed (auditor 1); r2 disputed (auditor 2: reason); r3 fixed verified (auditor 3)".

## Steps

### 1. Write the handoff (round 0, or the next round)
1. Copy `template.md` to the handoffs folder as `handoff-NN.md`. Keep every section, in order. Where one does not apply, write "none" and why.
2. Section 2: copy it word for word. Section 3: copy Rahul's rules for the task in his words, with ID, reason (or "reason not given"), source, where recorded, date and which items it applies to. Inferred rules go in section 11 as assumptions, never in section 3.
3. Section 4 must state a stopping rule. If Rahul has not given one, write the default from template v1 and mark it as a default: "Stop auditing when a round finds no new critical or major bugs, and move on to real testing." (Template v3 dropped this default; it is open bug B12 in `handoff-00.md` of the template test.)
4. Log every bug already known in section 13, including ones the worker found in its own work, so the auditor fixes them first and does not re-find them.
5. Section 8: list every file an auditor without machine access needs as attachments, and say what could not be attached and what must not leave the machine (keys, private data, unreleased company or client information). Never attach `.env` or secrets.
6. Section 9: paste the work if it is one short document; otherwise give a manifest and the key excerpts.

### 2. Give it to the auditor with one prompt
The handoff must stand alone. The prompt is only:

> Read this handoff and do what it says.

- ChatGPT: paste or attach `handoff-NN.md` and the attachments from section 8. ChatGPT cannot edit files, so the protocol has it return each fix as exact before and after text plus the full next handoff in its reply.
- A fresh Claude agent: start a new session or a subagent with no other context and give it the file path and that one line. For a subagent pass `model: "opus"`. At most 4 subagents at a time.
- Never give the auditor extra hints in the prompt. If something is missing, fix the handoff instead; that gap is itself a process bug for section 13.

### 3. Apply the auditor's reply
1. Save the reply as `reply-NN.md` (or the handoff it wrote as `handoff-(NN+1).md` if it wrote one).
2. Apply each before and after fix exactly. If a "before" text is not found in the current version, do not guess: log it as a bug with status suspected and say why.
3. In the next handoff's section 13, set each applied fix to "fixed unverified" with a pointer to the change. Only a later independent checker may set "fixed verified".
4. If the reply changed sections 2 or 3 without Rahul saying so, undo that part and log it as a process bug.
5. Check that no rule in section 3 was dropped (section 14). A dropped rule is a bug.
6. Save `handoff-(NN+1).md`. It is committed in the same pull request as the work it covers (Dec 20 rule). Git steps still run only when Rahul asks.

### 4. Decide whether to run another round
Use the stopping rule in section 4. Put anything only Rahul can decide in section 16 and tell him; do not decide it for him.

## Blind audit (when Rahul asks for one)
- The blind auditor gets only what section 1 names, usually only the final output (section 9 and its attachments). No rules, no history, no bug log.
- Prompt: "Audit this work. List every defect you find with its severity (critical, major, minor), where it is, and a proposed fix as exact before and after text." Add the work's goal in one sentence only if the output cannot be judged without it.
- Afterwards the session that ran it compares the findings with section 13: mark each as new, already logged (add the evidence to the existing entry), or deliberate (a decision in section 11). Log the new ones and write the next handoff. Example: "GTM pipeline: blind audit, Dec 19" found 16 serious issues, of which 3 were new, 11 were lost in condensing and 2 were deliberate.

## Claude and ChatGPT working loop (v2, Dec 22; from the PR 8 audit session)
This section is not part of the FIXED section. It is Claude's working method and Rahul may change it.

### Roles
- Claude builds, fixes and is the only writer to the repo and the only one who pushes. One writer means no merge conflicts.
- ChatGPT audits and reports findings as exact before and after text. It never edits the repo.
- Claude checks every finding against the file it cites, never pastes the suggested text unchecked, then sets the status: fixed unverified, disputed or won't fix (accepted limit, with the reason).
- Rahul decides anything in section 16.

### What "fix" means for ChatGPT
Template section 2 and the FIXED section say the auditor fixes bugs. ChatGPT cannot and must not edit, so for ChatGPT it means exact before and after text, and Claude applies it. (ChatGPT flagged this wording conflict on Dec 22; the FIXED text is Rahul's and is unchanged.)

### Order of work
Fix, run `scripts/pre-audit-check.sh`, independent reviewer agent over every fixed-unverified bug, write the handoff, sources sync, audit, apply and check findings, one dispute round, stop under the stopping rule, merge.

### Rules
1. **Pre-audit check.** Run `bash scripts/pre-audit-check.sh <handoff file>` before every audit and paste its output into section 12 of the handoff. ChatGPT cannot run it, so it reads the output. The check fails on a changed document with no FIXED section, a banned stale string, a duplicate or invalid bug row, or a section 3 rule with no row in section 14.
2. **Sources sync.** Before every audit, compare the ChatGPT project Sources with the repo. Replace or remove any stale copy. Prefer the connected repo over uploaded copies. Record the sync in section 8 of the handoff.
3. **Commit manifest.** Section 8 of every handoff names the repository, branch, exact commit, changed files, files unavailable to the auditor, and where each piece of test evidence came from. The new files must be pushed before the audit, or the auditor cannot read them.
3a. **Protocol in the handoff.** The handoff states the roles above in section 1 and links this skill and `Work/meta/chatgpt/auditor-guide.md`. The prompt stays the one line.
4. **Dispute round.** One exchange per disputed finding, in the same ChatGPT chat. Claude gives the exact current file, source evidence and test evidence. A changed file must be inspected, an explanation is not proof. ChatGPT confirms or holds with reasons. Unresolved goes to Rahul in section 16. No second exchange.
5. **Stopping rule.** Stop after one audit finds no critical or major defects. Fix the minor findings and get one independent, targeted recheck of those fixes, their acceptance tests and directly affected behavior. If it passes, stop auditing and return to the work. If it finds a critical or major defect, reopen the audit for that defect only. Rahul may override. This is the default for section 4.
6. **Dropped-rules table.** Every dated owner rule in the FIXED sections of `CLAUDE.md` and of the files in the pull request gets a row in section 14.
7. **Old bugs.** An auditor never makes a duplicate finding or new ID for a logged bug. If a fixed bug has returned, it adds evidence to the existing entry and reports a failed fix as a process fault. Claude records it.
8. **Verification.** A changed file is not a verified fix. Mark fixed verified only after an independent checker inspected the implementation and its evidence. The bug log keeps original defect, exact correction, location, verification method, result and status history. Pre-audit check output is supporting evidence, not an audit certificate.
9. **Mechanics.** How to drive the ChatGPT browser tab: `Work/meta/chatgpt/talk-to-chatgpt.md`. The expected Sources list: `Work/meta/chatgpt/sources-expected.md`. The live Instructions text: `Work/meta/chatgpt/project-instructions.md`. Every audit reply must open with repository, branch and commit SHA.
10. **Logs.** Log every ChatGPT conversation in `Work/meta/chatgpt/logs/` with `scripts/save-chatgpt-chat.sh`, in the same pull request. Handoff section 8 links the log.

## Lessons from the template test (Dec 20, 11 real handoffs)
- A coordinator chat that spans many items gives a thin handoff once items have their own files. Keep it as an index of items and cross-item rules.
- Upload limits for ChatGPT are not solved by the template; list what was attached and what was only summarized.
- Exchanges inside one round have no field; record them in "who found it".
- Section 16 mixes questions, challenges to fixed rules, and actions waiting on Rahul in one place on purpose, so he scans one section.
- Source: `stress-test.md` and `handoff-00.md` in the template-test folder (in Duet project files `handoffs/template-test-2026-12-20/`, to move to `Work/meta/handoffs/` on vicky).
