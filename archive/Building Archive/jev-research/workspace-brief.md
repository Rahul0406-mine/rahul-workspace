# Workspace brief

A one-person AI workspace run from Claude Code (Anthropic's coding agent) on Windows. Its owner is preparing for GTM Engineer roles and publishing proof of work. Two projects: a job hunt and content creation.

## What runs today

- **Job radar** (Python): pulls funding news and job posts each day, filters job titles with a regex, writes a digest.
- **Lead pipeline** (Python): collects job leads from job boards, LinkedIn posts and X searches, merges duplicates, writes a leads table.
- **Gates** (Python): daily caps and lockouts for LinkedIn, X and the paid Exa search API, kept in a ledger file. After a rate-limit error a source is locked for a fixed time. A damaged ledger closes every gate.
- **Writing checks**: a de-slop scorecard that flags AI-sounding phrases, false facts and off-voice writing row by row; a humanizer that rewrites. Both run only when the owner asks.
- **Rules for Claude** (a CLAUDE.md file): every session reads the handoff, decisions and parked ideas; every task is planned, approved, built in a staging folder, graded, then recorded. No em dashes, no abbreviations, drafts only (nothing is sent to a real person by the agent), git only when asked.
- **Hooks**: scripts that save each chat's state, warn when context is large, and run a wrap-up after 55 minutes idle (with a 2 dollar cap).
- **Records**: decisions and parked ideas in JSONL, state and file maps in YAML.

## Where Jev stands

- Nothing in the workspace calls Jev yet.
- Measured so far: on 14 job titles Jev judged 13 right against the regex's 7, for 0.0003 dollars. On 16 yes or no questions about workspace files Jev matched the checked truth on 14; when its probability was at or below 0.2 or at or above 0.8 it was right 9 of 9.
- Known so far: Jev judges only the text it is given; a fact outside that text changes its answer.

## Known weak points of the workspace

- Many rules exist only as written text; nothing enforces them automatically.
- No measure of tokens or cost per task.
- Several chats can run at once and can collide on shared record files.
