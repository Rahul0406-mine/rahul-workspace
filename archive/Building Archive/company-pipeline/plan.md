# Plan: Company pipeline after the job postings are pulled

This plan is for a pipeline that starts from one verified GTM Engineer lead and ends in two possible outputs: case one, a company playbook sent to the company people (you send it); case two, a public case study that tags the company and its founders (you post it).

Status: proposal. Nothing is built, nothing is sent. Approve it, change it, or cut it.

## 1. The problem

- Job postings tell us who is hiring. They do not tell us who runs the company, what they have done before, or what the company is weak at.
- Outreach without that research reads as spam, and research without a finished piece of work gives the reader nothing to react to.
- So the pipeline has two jobs: learn enough about one company to build something useful for it, then put that work in front of the right people, in a form they can judge quickly.
- Every claim we make about a company or a person must trace to a source we can open. Any claim we cannot trace is dropped, not softened.

## 2. What already exists and gets reused

| Existing piece | Where | Used for |
|---|---|---|
| Lead list with posted date, verified board link, status | `Work/job-radar/leads.json`, `digests/` | Stage 0, the starting lead |
| Dream 100 pipeline: pick, research, angle, copy, post | `Second Brain/dream100-research/dream100-pipeline.md` | The overall order of stages |
| Pick gates and weighted score (0 to 100) | `dream100-scoring-framework.md` | Gate A (company must pass) |
| Tension method (find 2 to 5 verified signals) | `reference/jordan-crowford.md` | Research and angle stages |
| Dream 100 research checklist and list rigor | `coldoutboundskills` (repo snapshot) | Research checklist |
| Warm intro evidence integrity | `gtm-eng-skills` examples | Rule for claims about people |
| Cold email rubric, 0 to 100 with ship gate | `gtm-agents` cold-email-personalization | Copy gate |
| Draft post in two passes, never publishes | `draft-post` skill | Case two writing |
| Writing gates | `humanizer` (only on "humanize this"), `anti-ai` and `de-slop` (only when named) | Writing gates |
| StaffSpy, one company at a time, stop on block signal | `.claude/tools/tools.yaml` | Team lookup |
| Exa, Tavily, Jina reader, Sgai, OpenCLI (gated) | `.claude/tools/tools.yaml` | Research |

## 3. The pipeline

Each stage writes one record file (JSON) per company. The record is what the next stage reads. Markdown is written only for you to read, from the record.

### Stage 0. Lead intake (no agent, a script)
- Input: one lead from `leads.json` with status "verified board" or "hot".
- Output: `companies/<company-slug>/intake.json`.
- Gate G0: role is GTM Engineer only, remote tag is remote or not mentioned, lead is not closed on the board.

### Stage 1. Company research agent
- Tools: Exa (find pages), Tavily (second search), Jina reader (read the page as text), public job board feed (open roles), funding feed (free RSS), changelog and launch pages.
- Reviews: read by hand, a handful per company, never bulk scraped.
- Output: `company.json`. Each fact has `value`, `source_url`, `date_seen`, `tier`.
- Signals to collect: product and price, buyer type, funding round and date, open GTM roles, stack from job posts, pain words on careers and changelog pages, public complaints.
- Gate G1 (company gate, from the Dream 100 Pick gates): live B2B product, public trail beyond one page, signal in the last 12 months, not already written about by an agency, not in layoffs or a public crisis. Fail any one, the company stops here.
- Gate G2 (tension gate): at least 2 verified signals that point to a real internal tension. One signal is a note, not a finding.

### Stage 2. Team and founder research agent
- Team lookup: StaffSpy, one company at a time, spaced out, never unattended. Stop at the first sign of a block. Output: `people.json` with names, titles, public profile links.
- Founder background: Exa and Tavily for prior companies, roles, exits, public talks. Read-only OpenCLI profile lookup only through `gates.py`.
- Every claim about a person gets an evidence tier from `.claude/docs/human-truth.md`. Claims without a source are dropped, not kept as "unverified".
- Output: `founders/<name>.json`.
- Gate G3 (people gate): you approve which people the next stages may research and name. Nothing is named in a draft until you approve.

### Stage 3. Scorecard agent (needs the rubric source)
- Scores the company on categories you name (finance, churn and others). The rubric source is not yet confirmed. Options: take it from one of the repo snapshots (`gtm-agents` scoring rubric or Dream 100 Layer 2 weights), or you name the file.
- Output: `scorecard.json`, each category with score, reason, source.
- Gate G4 (score gate): total at or above the threshold you set. Below it, the company is parked, not dropped.

### Stage 4. Angle and build agent (the work we give the company)
- Chooses one angle from the strongest signal (depth, not breadth, per Dream 100 Stage 3).
- Builds one artifact: a short playbook, a teardown, or a demo. Format is decided for this company now, not in advance.
- Tools: Claude for the build, `dataviz` for any chart, `diagram-design` for any diagram, artifact publishing for an interactive page when useful.
- Output: `build/` folder, plus `placement.yaml` (what it is, where it goes, status).
- Gate G5 (substance gate): the "so what" test. Would a real founder read it and learn something they did not already know, even if they never buy? Fail means back to Stage 4.
- Gate G6 (craft gate): run the Dream 100 copy rubric and `de-slop`. `anti-ai` runs only when you name it.

### Stage 5a (case one). Outreach drafts
- Writes three drafts per person you approved at G3: a direct message, an email, and a short note to the marketing lead.
- Each draft names one thing from the build, cites nothing it cannot back, and stays under the length the cold email rubric allows.
- Output: `outreach/drafts/` files, status "draft".
- Gate G7 (send gate): no send by any tool. You send each one yourself. Gmail stays unconnected for this pipeline.
- Video: no recording tool is registered yet. Open question, see section 6.

### Stage 5b (case two). Case study and tagged post
- Writes a case study from the record files only. Each paragraph carries source ids that point back to `company.json`, `people.json` or `build/`.
- Turns the case study into a LinkedIn and X post pair with `draft-post` (two passes, you add your own lines).
- Tags: the company handle and founder handles, each checked against the public profile link in `people.json`. A handle we cannot confirm is not tagged; it is written as a plain name.
- Gate G8 (fabrication gate): every number, date and claim in the post maps to a source id. Any line with no source is removed, not rewritten.
- Gate G9 (tone gate): appreciation framing, never a roast. Checked against the Dream 100 Post rule.
- Writing gates run as in G6.
- Output: `post/drafts/` files, status "draft". You publish. Nothing is posted by any tool.

## 4. Gates in one table

| Gate | Where | Who decides | What stops it |
|---|---|---|---|
| G0 lead | intake | script | wrong role, closed role |
| G1 company | research | script with rules | fails any Pick rule |
| G2 tension | research | agent, your review of the list | one signal only |
| G3 people | team | you | any person not approved |
| G4 score | scorecard | script with threshold | total below threshold, parks it |
| G5 substance | build | you | no "so what" |
| G6 craft | build | rubric and named writing gates | craft fails twice, stop and show both tries |
| G7 send | outreach | you | always stops here, you send |
| G8 fabrication | case study | script plus agent | any line without a source id |
| G9 tone | post | agent with your review | roast or unfair framing |

Retry rule (from the workspace): two tries, then stop and show you both attempts.

## 5. Agents and their tools

| Agent | Tools | Writes |
|---|---|---|
| Intake (script) | none beyond local files | `intake.json` |
| Company research | Exa, Tavily, Jina reader, job board feed, funding feed, OpenCLI read-only (gated) | `company.json` |
| Team and founder | StaffSpy (one company at a time), Exa, Tavily, OpenCLI profile read (gated) | `people.json`, `founders/*.json` |
| Scorecard | local rubric file, company record | `scorecard.json` |
| Angle and build | Claude, dataviz, diagram-design, artifact publishing | `build/`, `placement.yaml` |
| Outreach drafts | Claude, cold email rubric | `outreach/drafts/` |
| Case study and post | Claude, draft-post, handle check against `people.json` | `post/drafts/` |

Nothing in this table sends, posts, connects, or follows. LinkedIn and X reads go through `gates.py` only.

## 6. What is open

1. **Rubric source for the scorecard.** You said a rubric with finance and churn exists in the GTM repos. I have not located it in the snapshots and will not guess. Name the file or source, or approve one from the repos.
2. **Video.** No recording tool is registered. Options: screen recording by you, or we register one.
3. **Your third case.** Your message was cut off before the third case. Tell me what it is.
4. **StaffSpy.** The tool registry lists StaffSpy as active, one company at a time, with your LinkedIn session. My earlier concern about its terms was too strong. The gate rules still apply.

## 7. Next steps once approved

1. Register the scorecard rubric and confirm the source (open question 1).
2. Write the gate rules for each stage as one file per stage, in `.yaml`.
3. Build Stage 0 to Stage 2 first and test on one company you choose.
4. Test Stage 4 onwards only after one company passes Stage 2 with your approval.
