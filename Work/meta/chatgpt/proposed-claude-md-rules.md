# CLAUDE.md wording for the audit loop. Approved by Rahul Dec 22 and applied to CLAUDE.md. Kept as history.

Add under "FIXED: Rahul's rules" (his section, so only he approves):

- Claude and ChatGPT loop: Claude builds, fixes and is the only one who writes to the repo and pushes. ChatGPT audits and reports exact before and after fixes and never edits. Claude checks each finding against its source before applying it. One dispute exchange per finding, then Rahul decides. One audit with no critical or major defects ends the loop; minor findings get one independent recheck. Before each audit Claude runs `scripts/pre-audit-check.sh`, syncs the ChatGPT project Sources with the repo, and gives the handoff with the one-line prompt. The full method lives in the `handoff-audit` skill and `Work/meta/chatgpt/auditor-guide.md`. (Proposed by Claude, Dec 22)

Add under "Scripts and skills for this":

- `scripts/pre-audit-check.sh`: before an audit, checks FIXED sections, banned stale strings, bug log rows and the dropped-rules table. Output goes in handoff section 12.
