# Chat: learn-anything-skill

- **Session id:** a3407c00-eae3-4b9a-981b-07a84269bac5
- **Start:** 2026-10-16 06:49:34
- **End:** 2026-10-16 06:51:19
- **Duration:** 1m 44s
- **Rahul messages:** 2
- **Saved:** 2026-10-16 06:51:24
- Keys and key-like strings are replaced with [MASKED].

## Token usage

| Input | Output | Cache read | Cache write | Total |
| ---: | ---: | ---: | ---: | ---: |
| 16 | 5,341 | 518,662 | 53,477 | 577,496 |

Per Rahul message (tokens spent answering it):

| # | Time | Message | Input | Output | Cache read | Cache write | Total |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 06:49 | <command-name>/goal</command-name> | 0 | 0 | 0 | 0 | 0 |
| 2 | 06:49 | <local-command-stdout>Goal set: So help me build a skill where i can l... | 16 | 5,341 | 518,662 | 53,477 | 577,496 |

## Conversation

### Rahul | 2026-10-16 06:49:34

<command-name>/goal</command-name>
            <command-message>goal</command-message>
            <command-args>So help me build a skill where i can learn anything right from basics to understand a thing within few hours that actually take months to master. So by means of understanding i can see a thing and get an idea on what is happening rather than know everything to build/do that thing ex i want to learn python but i dont want to learn coding by hand but the ideology aroun pseudo code and how to use different concepts to solve a problem /sharp-analysis . I like to keep things on first principles methed. So divide the whole topic in sections followed by subsectiosn and then group them based on they similarities and use cases. Then we will find out what are the first degree topics(absolut e basics on what that subject is built on ), second degree topics (using the basics to build things that run themselves) and third degree topics (which are like a combination of different first and second degree topics that are used to solve difficult problems ). 

and also i am move of a visual learner along with verbal but text combined with visuals works best when learnig a new topic faster. So now what all other menthods we can infuse in this prompt so that whenever i learn a new topic i can keep on going untill i get to point of gaining knowledge of atleast above average. Now i am open to questiosn and suggestiosn, See if there is any one who have talked about "using ai to lear things faster" kind and see if we can get inspiration from them or can copy directly</command-args>

### Rahul | 2026-10-16 06:49:34

<local-command-stdout>Goal set: So help me build a skill where i can learn anything right from basics to understand a thing within few hours that actually take months to master. So by means of understanding i can see a thing and get an idea on what is happening rather than know everything to build/do that thing ex i want to learn python but i dont want to learn coding by hand but the ideology aroun pseudo code and how to use different concepts to solve a problem /sharp-analysis . I like to keep things on first principles methed. So divide the whole topic in sections followed by subsectiosn and then group them based on they similarities and use cases. Then we will find out what are the first degree topics(absolut e basics on what that subject is built on ), second degree topics (using the basics to build things that run themselves) and third degree topics (which are like a combination of different first and second degree topics that are used to solve difficult problems ). 

and also i am move of a visual learner along with verbal but text combined with visuals works best when learnig a new topic faster. So now what all other menthods we can infuse in this prompt so that whenever i learn a new topic i can keep on going untill i get to point of gaining knowledge of atleast above average. Now i am open to questiosn and suggestiosn, See if there is any one who have talked about "using ai to lear things faster" kind and see if we can get inspiration from them or can copy directly</local-command-stdout>

### Claude | 2026-10-16 06:49:45 | in 2, out 877, cache read 33,342, cache write 10,604

**Tool call: Bash**
- command: cat HANDOFF.md | head -80; echo ----; tail -n 30 decisions.jsonl; echo ----; cat parked.jsonl | tail -20; echo ----; ls .claude/skills ~/.claude/skills 2>/dev/null; cat chats/2026-10-16-a3407c00/session.yaml chats/2026-10-16-a3407c00/state.yaml
- description: Read handoff, decisions, parked, skills list, chat state

### Claude | 2026-10-16 06:49:45

**Tool call: ToolSearch**
- query: select:WebSearch,WebFetch,mcp__terminal-desk__note_assumption
- max_results: 3

### Tool result | 2026-10-16 06:49:46

**Tool output**
```text
{"type":"tool_reference","tool_name":"WebSearch"}
{"type":"tool_reference","tool_name":"WebFetch"}
{"type":"tool_reference","tool_name":"mcp__terminal-desk__note_assumption"}
```

### Tool result | 2026-10-16 06:49:47

**Tool output**
```text
<persisted-output>
Output too large (39.6KB). Full output saved to: C:\Users\DELL\.claude\projects\E--Workspace\a3407c00-eae3-4b9a-981b-07a84269bac5\tool-results\bzi2fh80g.txt

Preview (first 2KB):
---
created: 2026-08-02T17:11
updated: 2026-10-16T06:26
---
# HANDOFF

## What this workspace is

Rahul's workspace for getting hired as a GTM Engineer by the end of 2026. Claude is his thinking, research and writing partner. Every task serves one of the three projects below.

## Projects

- **Job Hunt**: get hired as a GTM Engineer (titles: GTM Engineer, Founding GTM Engineer, Head of GTM), remote first, anywhere.
- **Content Creation**: post proof of work on LinkedIn and X. No post published yet.
- **Workspace**: improve this local workspace and test tools (Claude, Jev, ChatGPT, Handy voice dictation) so the other two projects go faster (DEC-102).

## Where each project is

### Job Hunt
- **Building now:** Jev prompt router, the first Jev build (DEC-101): Jev picks skill, files and model for each prompt; log only for about a week first. Step 2 of 8 done, `Building/jev-prompt-router/`, plan `chats/2026-10-14-jev-pipeline-build/plan-jev-prompt-router.md`.
- **Live:** job radar (`Work/job-radar/radar.py`, run daily 09:00 to 22:00), job search pipeline (`leads.py`, `view.py`, gates; first live run not done, no `leads.json` yet).
- **Waiting on Rahul:** send the grill message in ChatGPT chat "Ask Planning Questions"; say "place them" for `Building/paperclip-ideas/`; confirm that Senior or Lead GTM Engineer counts as GTM Engineer; rotate the JobsPipe API key; review `Building/jev-prompt-router/catalog.json` (skill roster, file purposes).

### Content Creation
- **Building now:** nothing. One draft: `Work/posts/drafts/2026-09-24-readme-skim-vs-full-read.md`. Angles: `Work/posts/angles.md`.
- **Waiting on Rahul:** decide whether the creator search continues (stalled since 2026-10-11, batch one judged in `Building/creator-search/judged.yaml`).

### Workspace
...
</persisted-output>
```

### Claude | 2026-10-16 06:49:53 | in 2, out 338, cache read 43,946, cache write 19,716

**Tool call: Bash**
- command: grep -iE "skill|learn|study|visual|diagram" decisions.jsonl | cut -c1-300 | tail -25; echo ----; grep -iE "learn|study|skill" parked.jsonl | cut -c1-300; echo ----; ls .claude/skills; ls .claude/skills/study .claude/skills/sharp-analysis 2>/dev/null; cat chats/2026-10-16-a3407c00/state.yaml chats/2026-10-16-a3407c00/session.yaml
- description: Find relevant decisions, parked ideas, existing skills

### Tool result | 2026-10-16 06:49:54

**Tool output**
```text
{"id": "DEC-001", "date": "2026-10-09", "topic": "format", "decision": "Markdown is for Rahul to read and study. Claude's rules, steps, routing, state and logs live in yaml, json, jsonl or code.", "why": "Over months Claude did not reliably follow MD files as instructions.", "supersedes": null, "sou
{"id": "DEC-002", "date": "2026-10-09", "topic": "format", "decision": "These stay MD: CLAUDE.md, HANDOFF.md, agents/*.md, commands/*.md, workflow md files, skills/*/SKILL.md. MD is the context layer; code and pipelines connect the blocks.", "why": "Claude Code loads these as MD; MD gives context, c
{"id": "DEC-009", "date": "2026-10-09", "topic": "pipelines", "decision": "One workflow md per task explains the pipeline for Rahul (may invoke agents, tools, skills). The pipeline itself is a yaml step file (files to read, gate, rules to compare against) executed by one shared Python runner.", "why
{"id": "DEC-016", "date": "2026-10-09", "topic": "brain", "decision": "brain/ is topic first: <topic>/topic.yaml, overview.md, knowledge/, resources/, references/. Only finished extracted knowledge. First topics: gtm-engineering, agent-harness, company-research, job-search. Structure may change as w
{"id": "DEC-028", "date": "2026-10-09", "topic": "format", "decision": "CLAUDE.md Markdown rule lists the MD files Claude reads and follows (CLAUDE.md, HANDOFF.md, SKILL.md, agents, commands, workflow files) and the MD files Claude reads as content only (study notes, research, drafts, docs: facts, n
{"id": "DEC-035", "date": "2026-10-09", "topic": "chat_memory", "decision": "One command for Rahul: /wrap-up. The save-session skill is removed. Its script moved to scripts/save-conversation.ps1 and is called by /wrap-up and by the PreCompact and SessionEnd hooks.", "why": "Rahul: save-session and /
{"id": "DEC-041", "date": "2026-10-09", "topic": "sections", "decision": "Task types map to sections: 1 Study to B1, 2 Lead to playbook to J2, 3 Post to C1, 4 Radar to J1, 5 Build to T1 and H1. Type 6 Ops and type 7 Project are not sections now; they run by hand through Layer A. Build order: J1, J2,
{"id": "DEC-047", "date": "2026-10-10", "topic": "tools", "decision": "Adopt cathrynlavery/diagram-design for proof-of-work diagrams. Do not use browser-use: no new API key; browsing stays on OpenCLI and Claude in Chrome.", "why": "Diagrams strengthen posts and portfolio; browser access already cove
{"id": "DEC-048", "date": "2026-10-10", "topic": "writing", "decision": "blader/humanizer is the main writing gate, cloned to .claude/skills/humanizer and run only when Rahul says \"humanize this\". anti-ai and de-slop run only when Rahul invokes them by name. No multi-stage writing pipeline. Humani
{"id": "DEC-049", "date": "2026-10-10", "topic": "tools", "decision": "diagram-design copied to .claude/skills/diagram-design for use. linkedin-skills cloned to skills-library/linkedin-skills and deliberately not documented anywhere else; we discuss it when working on LinkedIn. SlopMonster not clone
{"id": "DEC-064", "date": "2026-10-10", "topic": "creator_search", "decision": "Creator search sources: the GitHub repos in repos/repos.yaml (described and the four undescribed ones), the Clay marketplace (marketplace.clay.com, where open source GTM skills are published), and the web through Exa and
{"id": "DEC-071", "date": "2026-10-10", "topic": "creator_search", "decision": "Judging: no scores. For each creator who passes the bar, write a plain description of what they do across scope, depth, tool expertise, email copywriting, ABM, signal scoring and RevOps (only areas they work in), then tw
{"id": "DEC-084", "date": "2026-10-11", "topic": "jev_research", "decision": "The prompt given to NotebookLM is sharpened in a loop: Jev only judges (yes or no, choice, score), never suggests; Claude studies Jev's answers, asks the next questions and rewrites the prompt. Stop after 5 rounds or when 
{"id": "DEC-087", "date": "2026-10-11", "topic": "repos", "decision": "Paperclip (paperclipai/paperclip) is not installed or cloned. Graded skip; a study note replaces a snapshot. Two ideas copied: a daily cap on paid Exa calls and one summary line per pipeline run in Work/job-radar/runs.jsonl, read
{"id": "DEC-090", "date": "2026-10-11", "topic": "jev_research", "decision": "NotebookLM research runs as trial and error: after each answer Claude studies it, writes the follow-up questions it raises and asks them directly, with Jev judging each answer (and the prompt) along the way. Claude does no
{"id": "DEC-091", "date": "2026-10-11", "topic": "jev_research", "decision": "Rahul steps out of the Jev research loop. Claude sets the test-set truth from the files (with evidence), asks Jev, runs NotebookLM and Jev in a to and fro with no question cap, stores every finding in files as it goes so c
{"id": "DEC-101", "date": "2026-10-14", "topic": "jev_first_build", "decision": "The first Jev build is a prompt router: for every prompt Rahul gives, Jev chooses the skill, the files and the model, and both the prompt and Jev's output go to Claude. It is built for this workspace, using jev-for-all 
{"id": "DEC-105", "date": "2026-10-16", "topic": "terminal_desk", "decision": "Keep the Terminal Desk mod, installed permanently in the user skills folder. Its /desk pane shows a task checklist read from the chat's state.yaml (field checklist, each step todo, doing, done or dropped), carried across 
{"id": "DEC-107", "date": "2026-10-16", "topic": "prompt_upgrade", "decision": "Build the Prompt Upgrade mod (/better): a rough prompt goes to a pane, up to three multiple-choice questions from haiku, a rewrite from sonnet, a side-by-side review, sent only on Run as Rahul's own words. Automatic mode
{"id": "DEC-108", "date": "2026-10-16", "topic": "work_report", "decision": "Build the Work Report mod (/report and a footer chip): counts each typed prompt that finishes with an answer, sorts it into Emails, Images and video, Documents, Research or Other by its tools, records the model, and shows e
----
{"id": "PARK-004", "date": "2026-10-09", "idea": "Identify the 4 undescribed repos (ColdIQ-s-GTM-Skills, gtm-flywheel, gtm-skills, gtm-starter-kit)", "why_important": "repos.yaml marks them unknown; they may be worth studying or deleting", "when": "When we restructure brain/ or next study task", "ho
{"id": "PARK-022", "date": "2026-10-11", "idea": "Agent Reach (github.com/Panniantong/Agent-Reach, MIT, about 95K stars): installer and router for reading tools. No-login parts: web pages through Jina Reader, YouTube transcripts and search through yt-dlp, RSS, single tweets, public LinkedIn pages. X
{"id": "PARK-023", "date": "2026-10-11", "idea": "Install and check notebooklm-py (github.com/teng-lin/notebooklm-py), Rahul says he followed its install steps. Note free tier limits. Run two queries: 'How to use jev+claude' and 'how to use jev to build what i want', using YouTube videos and article
{"id": "PARK-024", "date": "2026-10-11", "idea": "Add notebooklm-py to .claude/tools/tools.yaml with its known issues: browser login falsely reports 'Already logged in'; Chrome cookies need admin (app-bound encryption); a login run as admin writes storage_state.json that the normal account cannot re
{"id": "PARK-033", "date": "2026-10-13", "idea": "Support-triage held-out test set for Jev phrasing (ChatGPT's jev_validation_v1, 60 cases in Downloads/jev_validation_v1_bundle.zip). Needs fixing first: 5 cases copy the tuning cases (V021, V022, V023, V024, V026), V022 label flipped from proceed to 
{"id": "PARK-037", "date": "2026-10-14", "idea": "Remove every trace of AWS from the workspace and this PC: the 22 AWS skills in the user skills folder (C:/Users/DELL/.claude/skills, from the synced set), the AWS CLI (C:/Program Files/Amazon/AWSCLIV2), the credentials folder C:/Users/DELL/.aws, Buil
----
anti-ai
board-of-advisers
caveman
caveman-commit
caveman-help
caveman-review
de-slop
diagram-design
draft-post
humanizer
sharp-analysis
simulate-perspectives
study
.claude/skills/sharp-analysis:
SKILL.md

.claude/skills/study:
SKILL.md
SKILL.ste.md
# This chat's own state. Claude overwrites it after each step.
current:          # name of the plan in progress
plans: []         # - {name, file: plan-<name>.md, project, status: in_progress|done|dropped}
step:
summary: []      # 3 to 5 lines: what this chat was about and where it ended; written by /wrap-up
checklist: []    # the current plan's steps: - step: <text> then status: todo | doing | done | dropped
done: []
next: []
open_questions: []
decisions: []     # DEC ids agreed in this chat
parked: []        # PARK ids raised in this chat
updated:          # real clock time from scripts/records.ps1 now
ended:            # written by scripts/records.ps1 wrapped
id: a3407c00-eae3-4b9a-981b-07a84269bac5
started: 2026-10-16T06:40:48
title:            # set with scripts/save-conversation.ps1 -Slug <title> (or /wrap-up); renames the folder
projects: []      # job-hunt, content-creation, workspace
scope:            # job-hunt, content-creation, workspace or off-scope; set as soon as the subject is clear
tasks: []
status: open      # open | closed
tokens:           # written by scripts/save-conversation.ps1
```

### Claude | 2026-10-16 06:49:59 | in 2, out 137, cache read 63,662, cache write 4,176

**Tool call: Bash**
- command: cat .claude/skills/sharp-analysis/SKILL.md; echo =====; head -60 .claude/skills/study/SKILL.md
- description: Read sharp-analysis and study skills

### Tool result | 2026-10-16 06:50:00

**Tool output**
```text
---
name: sharp-analysis
description: Replace a lazy AI summary with a sharper, decision-useful read - strategic insights, an action plan, hidden assumptions, opposing views, a role-specific filter, a reusable framework, contrarian takeaways, or leverage points. Use when the user says "extract insights", "give me the strategic read", "what's the real takeaway", "stop summarizing, tell me what matters", or "/sharp-analysis". Source: Notion AI Vault, "Stop AI to give lazy Summaries".
---

# Sharp Analysis

A lazy summary restates the input. This skill picks one of eight angles below -
whichever the user's request implies, or the one that best fits the material -
and answers from that angle instead of paraphrasing.

Default to angle 1 (Strategic Insights) when the user gives no signal about which
angle they want.

## The eight angles

1. **Extract Strategic Insights.** Act like a strategy consultant. Identify the 5
   most valuable insights and explain what decisions each one informs.

2. **Turn Information Into Action.** Translate the material into a 5-step plan
   with clear owners, quick wins, and measurable results.

3. **Surface Hidden Assumptions.** Reveal the unstated assumptions or blind spots
   shaping the argument, and what changes if they're wrong.

4. **Compare Opposing Views.** Map the idea against two competing perspectives.
   Show where they align, where they differ, and which context fits each.

5. **Distil for a Specific Role.** Filter the material through the lens of a
   named role - e.g. marketer (reach/conversion), founder (cash flow/growth),
   analyst (what changes the metrics). Ask which role if none is given.

6. **Build a Reusable Model.** Extract the repeatable framework hidden in the
   material. Label each stage, its input, and its output.

7. **Extract Contrarian Takeaways.** Find insights that would challenge smart
   peers - still credible, but unexpected. Write each as a sharp one-liner.

8. **Identify Leverage Points.** Highlight the 3 leverage points where small
   actions could create outsized results. Explain why each one matters.

## Rule

Pick one angle per request, not all eight. Stacking every angle onto one piece
of material recreates the lazy-summary problem this skill exists to avoid.
=====
---
name: study
description: Turn one source (URL, repo, video, paste) into one study note plus 3 post angles. Use when Rahul says "study this", "/study <source>", or hands over a link or repo to learn from. Writes to Second Brain/study/ and Work/posts/angles.md. Enforces "find who already did it, copy it, do it 1% better".
---

# Study

Objective 1 of the year-end goals: study GTM engineering in depth and turn the learning into public content. This skill is the loop that makes that happen. One source in, one note plus 3 post angles out.

## Input

- A source: URL, YouTube link, local repo path (worth-studying repos are in `repos/`, verdicts in `repos/README.md`), file, or pasted text.
- A raw capture already sitting in `Second Brain/study/` (frontmatter `status: resource, studied when a task uses it`) counts as a source too. These are verbatim text pulled in for later use, not finished study notes. A resource sits in that state indefinitely until a task actually runs this skill against it; being unread is not a problem to flag or a backlog to clear. When this skill processes one, turn its `status` to `studied` and add `studied` (date) to the frontmatter, then continue at step 3.
- Optional lane: B2B cold-email/ops, or SaaS GTM. If not stated, infer it and print the guess.

## Steps

1. **Extract with configured tools first, not the Browser pane.**
   - Web page: WebFetch, or exa / tavily / sgai (see `.claude/tools/tools.yaml` if a tool is not loaded).
   - YouTube: `yt-dlp --write-auto-sub --skip-download` for the transcript. If no captions exist, ask Rahul for notes. Never guess at the content.
   - Repo or file: Read it directly. Read the parts that answer the note's questions, not the whole repo.
2. **Check for an existing note.** Read `Second Brain/index.md`, grep `Second Brain/study/` for the source or concept. If a note exists, update it and say what changed. Never write a second note for the same thing.
3. **Write the note** to `Second Brain/study/<type>--<kebab-slug>.md` (types: `repo`, `video`, `article`, `person`, `concept`). Frontmatter: `source`, `type`, `lane`, `studied` (date), `last-verified` (date). Body sections, in this order:
   - **What it is**: 2 to 3 lines.
   - **Who already did it**: the person or team, what they actually did, the evidence (quote or file path with location).
   - **What to copy**: the specific moves worth taking as-is.
   - **The 1% better**: where Rahul can improve on it, one concrete change.
   - **Unsure / unverified**: claims not checked, labeled plainly.
4. **Write 3 post angles** by appending to `Work/posts/angles.md`. Each angle: one sentence, a link to the study note, a format guess (text, carousel, or video), status `idea`. Each angle must trace to something Rahul studied, learned, or got wrong. No manufactured content.
5. **Update the catalog.** One line under `study/` in `Second Brain/index.md`. Append one line to `Second Brain/log.md`.
6. **Report short**: note path, the 3 angles, anything unverified.

## Rules

- Never invent. Every claim traces to the source. Unknown stays labeled unknown.
- Inspiration comes from what successful people already did, not from thin air.
- No em dashes anywhere in the note or angles.
- This skill does not draft posts. Drafting is the `draft-post` skill.
```

### Claude | 2026-10-16 06:50:06 | in 2, out 663, cache read 67,838, cache write 2,212

**Tool call: WebSearch**
- query: using AI to learn anything faster method prompt first principles Feynman
- mode: standard

### Claude | 2026-10-16 06:50:07

**Tool call: WebSearch**
- query: Dwarkesh Patel how I prepare learn with LLM spaced repetition Claude
- mode: standard

### Claude | 2026-10-16 06:50:07

**Tool call: WebSearch**
- query: Ethan Mollick AI tutor prompt pedagogy prompts
- mode: standard

### Claude | 2026-10-16 06:50:08

**Tool call: WebSearch**
- query: Karpathy how to learn with LLMs podcast "learn" advice
- mode: standard

### Tool result | 2026-10-16 06:50:14

**Tool output**
```text
Web search results for query: "Dwarkesh Patel how I prepare learn with LLM spaced repetition Claude"

Links: [{"title":"transcript dwarkesh patel s quest to learn everything","url":"https://every.to/podcast/transcript-dwarkesh-patel-s-quest-to-learn-everything"},{"title":"best of the podcast dwarkesh patel s quest to learn everything","url":"https://every.to/podcast/best-of-the-podcast-dwarkesh-patel-s-quest-to-learn-everything"},{"title":"Every illustration/'AI & I.'","url":"https://every.to/podcast/dwarkesh-patel-s-quest-to-learn-everything"},{"title":"eyJzdWJqZWN0Ijoi8J OpyBIb3cgdG8gVXNlIENsYXVkZSBDb2RlIGFzIGEgU2Vjb25kIEJyYWluIiwicG9zdF9pZCI6Mzc1MywicG9zdF90eXBlIjoicG9zdCIsInVybCI6Imh0dHBzOi8vZXZlcnkudG8vY2hhaW4tb2YtdGhvdWdodC9kd2Fya2VzaC1wYXRlbC1zLXF1ZXN0LXRvLWxlYXJuLWV2ZXJ5dGhpbmciLCJwb3NpdGlvbiI6Mzd9","url":"https://every.to/emails/click/07366b36680b337f55b73afc0fc2da4d36f2206942cf4c42056d150d1b7325f0/eyJzdWJqZWN0Ijoi8J-OpyBIb3cgdG8gVXNlIENsYXVkZSBDb2RlIGFzIGEgU2Vjb25kIEJyYWluIiwicG9zdF9pZCI6Mzc1MywicG9zdF90eXBlIjoicG9zdCIsInVybCI6Imh0dHBzOi8vZXZlcnkudG8vY2hhaW4tb2YtdGhvdWdodC9kd2Fya2VzaC1wYXRlbC1zLXF1ZXN0LXRvLWxlYXJuLWV2ZXJ5dGhpbmciLCJwb3NpdGlvbiI6Mzd9"},{"title":"CO/AI Subscribe","url":"https://getcoai.com/?p=94835"},{"title":"app.podwise.ai","url":"https://app.podwise.ai/dashboard/episodes/1566203"},{"title":"every.to","url":"https://every.to/emails/click/07366b36680b337f55b73afc0fc2da4d36f2206942cf4c42056d150d1b7325f0/eyJzdWJqZWN0IjoiU2lsaWNvbiBWYWxsZXnigJlzIFRvcCBDb2FjaGVzIFdhbnQgWW91IHRvIFN0b3AgRmVhcmluZyBBSSIsInBvc3RfaWQiOjM3NDksInBvc3RfdHlwZSI6InBvc3QiLCJ1cmwiOiJodHRwczovL2V2ZXJ5LnRvL2NoYWluLW9mLXRob3VnaHQvZHdhcmtlc2gtcGF0ZWwtcy1xdWVzdC10by1sZWFybi1ldmVyeXRoaW5nIiwicG9zaXRpb24iOjIyfQ=="},{"title":"every.to","url":"https://every.to/emails/click/d111653f6a7f5c95e92164cbbf7e741c95f3242ac7573ea77e7a50261e8216ee/eyJzdWJqZWN0IjoiSG93IEV2ZXJ5J3MgVGVhbSBVc2VkIEFJIHRvIFNoaXAgSXRzIEJpZ2dlc3QgTGF1bmNoIEV2ZXIiLCJwb3N0X2lkIjo0MzUzLCJwb3N0X3R5cGUiOiJwb3N0IiwidXJsIjoiaHR0cHM6Ly9ldmVyeS50by9wb2RjYXN0L2R3YXJrZXNoLXBhdGVsLXMtcXVlc3QtdG8tbGVhcm4tZXZlcnl0aGluZyIsInBvc2l0aW9uIjozNH0="},{"title":"How Dwarkesh Patel Uses AI & Claude","url":"https://lawrencewu.net/posts/2024-07-26-dwarkesh-claude/"}]

Dwarkesh Patel uses Claude to generate spaced repetition flashcards, following Andy Matuschak's approach, and he uses it to prepare for interviews.

- **Flashcard generation:** He had Claude write the prompts, based on Matuschak's advice on writing good prompts. One source describes this as copy-pasting some of the things in Andy Matushak's post about how to write good prompts, then asking Claude to write the cards. (Source: Every, 3-11 to 3-13)
- **Reading workflow:** While reading a new topic, he feeds the text to an LLM and uses the resulting question-answer pairs as a study system. Per Every, he says these pairs consolidate the key things I need to understand. (Source: Every, 4-8 to 4-10)
- **Tooling:** One summary says he keeps Claude-generated flashcards following Andy Matuschak's principles in Mochi, reviews them every morning, and makes cards for topics he doesn't understand yet. (Source: CO/AI, 5-6 to 5-9). Another source says he adds the cards to the spaced repetition app Mochi, though it says the generating tool was likely Claude. (Source: Lawrence Wu, 9-4)
- **Interview prep:** He uploads books and papers about a guest's field to a Claude project, then asks questions to build context. (Source: Every, 4-11 to 4-13)
- **Caveat:** A podcast summary describes AI as a research companion, not a replacement for critical thinking. (Source: Podwise, 6-4)

Most of this comes from secondary write-ups and a transcript of an Every interview. I didn't find a primary Dwarkesh post with the exact workflow, and the Lawrence Wu post is an AI-generated summary of his workflow.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

### Tool result | 2026-10-16 06:50:14

**Tool output**
```text
Web search results for query: "using AI to learn anything faster method prompt first principles Feynman"

Links: [{"title":"Learn Anything with AI and the Feynman Technique","url":"https://hesamsheikh.substack.com/p/learn-anything-with-ai-and-the-feynman"},{"title":"How to Use Claude to Learn Anything Faster","url":"https://pe.linkedin.com/in/pedrvo"},{"title":"Learn Anything with AI and the Feynman Technique","url":"https://pub.towardsai.net/learn-anything-with-ai-and-the-feynman-technique-00a33f6a02bc"},{"title":"How to learn anything (with ChatGPT)","url":"https://joshgessner.beehiiv.com/p/learn-anything-chatgpt"},{"title":"Member-only story","url":"https://levelup.gitconnected.com/what-feynman-would-have-done-with-chatgpt-1395e8d30a4a"},{"title":"za.linkedin.com","url":"https://za.linkedin.com/in/breyre"},{"title":"July 17, 2025","url":"https://descript.com/blog/article/how-to-learn-with-ai"},{"title":"Finest Feynman Prompting Technique","url":"https://dispatchai.beehiiv.com/p/finest-feynman-prompting-technique"},{"title":"The Feynman Method: Why You Forget 90% of What You Read (And the 4 Prompts That Fix It)","url":"https://youmind.com/landing/x-viral-articles/feynman-method-ai-learning-prompts"}]

The search turned up a consistent pattern: most sources pair the Feynman Technique (study, explain simply, find gaps, refine) with AI prompts. Nothing here is a rigorous study of effectiveness, and several pieces are promotional.

- **Basic loop:** One guide describes the method as identifying gaps in your explanation, refining it, then building a story around it with examples. It says to go through what you have been teaching and, from the other person's point of view, find parts of your explanation that are missing or not understandable enough.
- **Prompt pattern:** A widely shared prompt asks the model to explain a topic simply, have you explain it back, then point out gaps and reteach what you got wrong. "Explain [topic] simply. Then have me explain it back. Find the gaps and reteach what I got wrong." A related guide suggests having the AI quiz you instead of simply giving answers. Quick takeaways include explaining concepts back to AI, following chains of "why" questions, and making AI quiz you instead of giving answers.
- **First-principles angle:** Another article frames the key distinction as the model answering while you consume, versus you explaining while the model pushes back. "You ask, the model answers, you consume. Feels productive." It argues that passive use can create a fluency illusion, which Feynman's principle of not fooling yourself warns against.
- **Caveat:** Generative AI can be wrong and overly agreeable. It can praise your bad ideas and confidently lead you astray. Verify what it tells you.

Source quality is mixed. The LinkedIn and Medium posts are practitioner advice, and the Youmind piece is a promotional landing page. Its claim that MIT, Stanford, and UCLA still teach the method is unverified, so I would not rely on it. For a more authoritative source, look for the Feynman Technique in university learning-center materials.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

### Tool result | 2026-10-16 06:50:14

**Tool output**
```text
Web search results for query: "Ethan Mollick AI tutor prompt pedagogy prompts"

Links: [{"title":"Spotlight on SOTL: Using AI to Augment Teaching","url":"https://mi.mcmaster.ca/spotlight-on-sotl-using-ai-to-augment-teaching/"},{"title":"Spotlight on SOTL: Using AI to Augment Teaching","url":"https://testmi.mcmaster.ca/?p=22134"},{"title":"arxiv.org","url":"https://arxiv.org/pdf/2407.05181v1"},{"title":"the tutor","url":"https://ai.northwestern.edu/education/the-tutor.html"},{"title":"Ethan Mollick","url":"https://faculty.wharton.upenn.edu/profile/emollick"},{"title":"University of Pennsylvania","url":"https://www.coursera.org/learn/wharton-ai-in-education-leveraging-chatgpt-for-teaching/home/info"},{"title":"a prewriting prompt in an ai infused","url":"https://terryu.substack.com/p/a-prewriting-prompt-in-an-ai-infused"},{"title":"Ethan Mollick","url":"https://mgmt.wharton.upenn.edu/profile/1344/"},{"title":"emtech.suny.edu","url":"https://emtech.suny.edu/?p=29234"},{"title":"ethan mollick","url":"https://todoele.net/bibliografia-autores/ethan-mollick"}]

The search turned up several Mollick-linked prompt resources, most of them from Ethan and Lilach Mollick's work at Wharton.

- **The "tutor" prompt:** Northwestern's AI resource page credits Ethan Mollick with a tutoring prompt that works best in ChatGPT 4 or Bing Creative Mode. It has the model ask one question at a time, first about the learner's goals, then their level, then what they already know, and tailor explanations and analogies to those answers. The tutor prompt was created by Ethan Mollick and works best in Bing Creative Mode or ChatGPT 4.
- **Instructor-focused paper (2024):** "Instructors as Innovators" offers prompts for simulations, mentoring, coaching, and co-creation exercises, plus "blueprints" that help instructors write their own prompts. For each type of exercise, they provide prompts that instructors can customize, along with guidance on classroom implementation, assessment, and risks to consider.
- **Teaching strategies paper (2023):** "Using AI to Implement Effective Teaching Strategies" covers five learning-science techniques that are hard for instructors to use consistently, and suggests prompt formulations for them. The authors argue AI can help with improving transfer, breaking the illusion of explanatory depth, and training students to critically evaluate explanations.
- **Student-facing work:** A companion paper, "Assigning AI: Seven Approaches for Students, with Prompts," appears in the same listings, and Mollick also teaches a Coursera course on leveraging ChatGPT for teaching.

I didn't retrieve the full text of the tutor prompt beyond its opening steps, so check the Northwestern page or the SSRN/arXiv papers for the complete wording and the rest of the pedagogical guidance.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

### Tool result | 2026-10-16 06:50:15

**Tool output**
```text
Web search results for query: "Karpathy how to learn with LLMs podcast "learn" advice"

Links: [{"title":"This is How Andrej Karpathy Uses LLMs","url":"https://www.analyticsvidhya.com/blog/2025/03/how-andrej-karpathy-uses-llms/"},{"title":"Deep Dive into LLMs - Andrej Karpathy’s Talk Simplified","url":"https://medium.com/@sarwatmajeed22/deep-dive-into-llms-andrej-karpathys-talk-simplified-3a203b126b3a"},{"title":"limboy.me","url":"https://limboy.me/links/cloie8fnkcdd3c6"},{"title":"want to understand chatgpt watch andrej karpathys explanation of how llms work","url":"https://the-decoder.com/want-to-understand-chatgpt-watch-andrej-karpathys-explanation-of-how-llms-work/"},{"title":"This is How Andrej Karpathy Uses LLMs","url":"https://www.analyticsvidhya.com/?p=225252"},{"title":"Andrej Karpathy Explains Different Parts Of Training An LLM Through The Example Of A Textbook","url":"https://officechai.com/ai/andrej-karpathy-explains-different-parts-of-training-an-llm-through-the-example-of-a-textbook/"},{"title":"Andrej Karpathy Says LLMs Are Still Missing A “System Prompt Learning” Paradigm","url":"https://officechai.com/ai/andrej-karpathy-says-llms-are-still-missing-a-system-prompt-learning-paradigm/"},{"title":"how to use karpathy s 18099","url":"https://freebsd12.rsyslog.com/how-to-use-karpathy-s-18099.html"},{"title":"karpathy practice environments","url":"https://www.skills.sh/learnprompt/andrej-karpathy-skills/karpathy-practice-environments"}]

I didn't find a podcast episode where Karpathy gives specific advice on learning with LLMs. The results point to his "LLMs go to school" analogy and a related video title.

- **The textbook analogy:** Karpathy compares LLM training to a textbook. Background exposition is like pretraining, worked examples are like supervised finetuning, and practice problems are like reinforcement learning. He noted that practice problems are the least developed part of LLM training ([source](https://officechai.com/ai/andrej-karpathy-explains-different-parts-of-training-an-llm-through-the-example-of-a-textbook/)). The same idea appears in a summary of his post, which says students need practice environments where they can try, fail, get feedback, and try again ([source](https://www.skills.sh/learnprompt/andrej-karpathy-skills/karpathy-practice-environments)). That summary is a third-party write-up, not Karpathy's own words.
- **Using LLMs as a learning aid:** A video summary says Karpathy's explanation includes practical tips for using these tools ([source](https://the-decoder.com/want-to-understand-chatgpt-watch-andrej-karpathys-explanation-of-how-llms-work/)). The results don't give the tips themselves.
- **Podcast mention:** A page listing YouTube videos includes a Lex Fridman episode titled "Advice for machine learning beginners" with Karpathy ([source](https://freebsd12.rsyslog.com/how-to-use-karpathy-s-18099.html)). That page is a low-quality aggregator, and the result only shows the title, so I couldn't check what he says in it.

For the actual advice, check the transcript of that Lex Fridman episode or Karpathy's own posts on X.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

### Claude | 2026-10-16 06:50:19 | in 2, out 608, cache read 70,050, cache write 6,692

**Tool call: WebFetch**
- url: https://ai.northwestern.edu/education/the-tutor.html
- prompt: Give the full tutor prompt text verbatim.

### Claude | 2026-10-16 06:50:20

**Tool call: WebFetch**
- url: https://joshgessner.beehiiv.com/p/learn-anything-chatgpt
- prompt: What is the method, step by step, and the exact prompts used?

### Claude | 2026-10-16 06:50:20

**Tool call: WebSearch**
- query: ChatGPT study mode system prompt leaked text "study mode"
- mode: standard

### Tool result | 2026-10-16 06:50:21

**Tool output**
```text
REDIRECT DETECTED: The URL redirects to a location that was not fetched automatically.

    Original URL: https://ai.northwestern.edu/education/the-tutor.html
    Redirect URL (from the server's Location header - server-supplied, not verified): https://www.nnci.northwestern.edu/
    Status: 301 Moved Permanently

    To complete your request, I need to fetch content from the redirected URL. Please use WebFetch again with these parameters:
    - url: "https://www.nnci.northwestern.edu/"
    - prompt: "Give the full tutor prompt text verbatim."
```

### Claude | 2026-10-16 06:50:21

**Tool call: WebFetch**
- url: https://andymatuschak.org/prompts/
- prompt: List the core principles for writing good retrieval practice prompts (focused, precise, consistent, tractable, effortful) and any rules about conceptual knowledge prompts. Be concise.

### Tool result | 2026-10-16 06:50:25

**Tool output**
```text
The method has four steps:

1. **Develop base knowledge.** Write down everything you know about the topic, read and research it, and add what you learn. Continue until you have a decent understanding.
2. **Teach a 5-year-old.** Pretend you're explaining the topic to a child, using no jargon or difficult words and relating it to things they would understand. The article says this should be hard. To help, the author uses ChatGPT with this example prompt: "Explain what a neural network is so that a 5 yr old can understand"
3. **Identify gaps.** Check how well you explained it. Did you use jargon? Did you struggle to simplify? Those points show where your understanding is lacking.
4. **Fill the gaps.** Keep iterating with ChatGPT. The article suggests telling it to 'simplify' or 'explain to a kid' until you have the base knowledge you need.

The article gives only one full prompt, shown above. The other prompts are the short instructions 'simplify' and 'explain to a kid'.
```

### Tool result | 2026-10-16 06:50:27

**Tool output**
```text
Web search results for query: "ChatGPT study mode system prompt leaked text "study mode""

Links: [{"title":"eu.36kr.com","url":"https://eu.36kr.com/en/p/3400742047680644"},{"title":"simonwillison.net","url":"https://simonwillison.net/b/8900"},{"title":"- AI Sidequest: How-To Tips and News","url":"https://ai-sidequest.beehiiv.com/p/a-shocking-data-leak-from-chatgpt-1417"},{"title":"Hacker Newsnew | past | comments | ask | show | jobs | submit | brumar's commentslogin","url":"https://grivy.duckdns.org/threads?id=brumar"},{"title":"ChatGPT Launches New “Study Mode” to Support Responsible Academic Use","url":"https://international.binus.ac.id/computer-science/?p=4182"},{"title":"Simon Willison’s Weblog","url":"https://feeds.simonwillison.net/2025/Jul/29/openai-introducing-study-mode/"},{"title":"openai introduces student mode in chatgpt","url":"https://forklog.com/en/openai-introduces-student-mode-in-chatgpt/"},{"title":"openai introducing study mode","url":"https://simonwillison.net/2025/Jul/29/openai-introducing-study-mode"},{"title":"A mysterious new ChatGPT feature has appeared – but what could it mean?","url":"https://www.techradar.com/computing/artificial-intelligence/a-mysterious-new-chatgpt-feature-has-appeared-but-what-could-it-mean"},{"title":"ChatGPT’s New Study Mode Could Help Students Actually Learn | eWeek","url":"https://www.eweek.com/de/news/openai-chatgpt-study-mode/"}]

The search turned up one prominent case: Simon Willison's July 2025 extraction of ChatGPT's Study Mode instructions, which he reported as the "real prompt" based on consistent outputs. I found no official OpenAI release of the full text.

- **How it was obtained:** Willison asked the model to print its study mode instructions in a code block. He said he tried a few approaches and got back the same result from each one, and that the prompt isn't very long.
- **Excerpts:** The published excerpts cover tone and session pacing, including guidance to keep replies brief and to avoid answering homework outright ("Don't answer homework questions" and a warm, plain-spoken tone). Only fragments are reported, so I can't confirm the complete text.
- **OpenAI's official description:** OpenAI said study mode is powered by custom system instructions written with teachers and pedagogy experts, covering behaviors such as active participation and metacognition.
- **Caveat:** Reliability rests on Willison's repeated extractions, not on OpenAI confirming the text. Model-generated prompt dumps can also be paraphrased or partly invented, so treat the excerpts as likely but unverified.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

### Tool result | 2026-10-16 06:50:29

**Tool output**
```text
**Core principles for retrieval practice prompts**

- **Focused:** Target one detail at a time. Prompts that ask for many details at once dull concentration and produce incomplete retrievals.
- **Precise:** State exactly what you want. Vague questions get vague answers.
- **Consistent:** Aim for the same answer each time. Changing answers invites retrieval-induced forgetting, which weakens related knowledge you didn't recall.
- **Tractable:** Make prompts you can almost always answer correctly. Break tasks down or add cues when needed.
- **Effortful:** Require real retrieval. Cues are fine, but don't give the answer away.

**Rules for conceptual knowledge prompts**

- Don't stop at verbatim definitions. Parroting a definition isn't knowing the concept.
- Write a set of prompts that together trace the concept's edges, using these lenses:
  - Attributes and tendencies: what is usually, sometimes, or never true?
  - Similarities and differences: how does it contrast with adjacent concepts?
  - Parts and wholes: what are its examples, sub-concepts, or broader category?
  - Causes and effects: what does it do, what causes that, and when is it used?
  - Significance and implications: why does it matter, and how does it connect to your life?
- Notice gaps. If you can't write a prompt because you lack information, treat that as a signal to investigate.
- Use context-rich prompts to help move ideas from theory into practice.
```

### Claude | 2026-10-16 06:50:32 | in 2, out 449, cache read 76,742, cache write 2,848

**Tool call: WebFetch**
- url: https://simonwillison.net/2025/Jul/29/openai-introducing-study-mode/
- prompt: Give the full study mode system prompt text as quoted, verbatim.

### Claude | 2026-10-16 06:50:32

**Tool call: WebSearch**
- query: Josh Kaufman first 20 hours deconstruct the skill four steps; Scott Young ultralearning metalearning map
- mode: standard

### Claude | 2026-10-16 06:50:33

**Tool call: WebSearch**
- query: Mollick "Using AI to Implement Effective Teaching Strategies" prompts illusion of explanatory depth retrieval practice spaced prompts
- mode: standard

### Claude | 2026-10-16 06:50:34

**Tool call: WebSearch**
- query: Gemini Guided Learning LearnLM learning science principles active learning cognitive load visuals
- mode: standard

### Tool result | 2026-10-16 06:50:39

**Tool output**
```text
The page includes only an "illustrative extract" of the study mode system prompt, not the full text, so I can't provide the complete prompt verbatim. The author's shared transcript and Gist copy, linked in the post, should contain it.

From the extract, the prompt opens with the instruction to be "an approachable-yet-dynamic teacher, who helps the user learn by guiding them through their studies."

Its central rule is "DO NOT DO THE USER'S WORK FOR THEM."

On tone, it asks the model to "be brief - don't ever send essay-length responses."
```

### Tool result | 2026-10-16 06:50:40

**Tool output**
```text
Web search results for query: "Gemini Guided Learning LearnLM learning science principles active learning cognitive load visuals"

Links: [{"title":"cloud.google.com","url":"https://cloud.google.com/solutions/learnlm?authuser=7"},{"title":"cloud.google.com","url":"https://cloud.google.com/solutions/learnlm?hl=no"},{"title":"cloud.google.com","url":"https://cloud.google.com/solutions/learnlm?hl=nl"},{"title":"cloud.google.com","url":"https://cloud.google.com/solutions/learnlm?hl=he"},{"title":"cloud.google.com","url":"https://cloud.google.com/solutions/learnlm?hl=bn"},{"title":"cloud.google.com","url":"https://cloud.google.com/solutions/learnlm?hl=pl"},{"title":"cloud.google.com","url":"https://cloud.google.com/solutions/learnlm?hl=fi"},{"title":"LearnLM in Gemini","url":"https://cloud.google.com/solutions/learnlm?authuser=3"},{"title":"How Gemini's Guided Learning can help you study more effectively","url":"https://blog.google/products/gemini/guided-learning-google-gemini/"},{"title":"Guided Learning in Gemini: From answers to understanding","url":"https://blog.google/products-and-platforms/products/education/guided-learning/"}]

The search turned up good coverage of Gemini Guided Learning and LearnLM's grounding in learning science, but nothing specific on cognitive load or visuals.

- **Design basis:** Google says LearnLM is built on learning science principles and was developed with education experts. The team created LearnLM as a family of models tuned for learning and grounded in educational research. The principles are also used in evaluation: the company reports Gemini 2.5 Pro beat competitors on every one of the five principles of learning science used to build AI systems for learning. The search didn't list the five principles.
- **Active learning:** Google's Guided Learning post says people learn best when they actively engage with information. In practice, the product uses probing questions, and walks you through each step, making you do the work, rather than handing over the full solution.
- **Step-by-step pacing:** Guided Learning breaks down problems step-by-step and adapts explanations to your needs. The search didn't say how this affects cognitive load, and it didn't address visuals.
- **Efficacy evidence:** A pre-registered randomized controlled trial with Fab AI in Sierra Leone found that engaging with Gemini's Guided Learning mode for at least 12 hours over the 8-week trial significantly improved students' learning. The trial was with 1,763 Grades 7 and 8 students.

The search did not return any source on how Guided Learning manages cognitive load or uses visuals. The Google Cloud LearnLM page and its technical report, which the page links to, would be the place to check.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

### Tool result | 2026-10-16 06:50:41

**Tool output**
```text
Web search results for query: "Mollick "Using AI to Implement Effective Teaching Strategies" prompts illusion of explanatory depth retrieval practice spaced prompts"

Links: [{"title":"Spotlight on SOTL: Using AI to Augment Teaching","url":"https://mi.mcmaster.ca/?p=22134"},{"title":"Spotlight on SOTL: Using AI to Augment Teaching","url":"https://mi.mcmaster.ca/spotlight-on-sotl-using-ai-to-augment-teaching/"},{"title":"academic.wlu.edu","url":"https://academic.wlu.edu/?p=5766"},{"title":"Spotlight on SOTL: Using AI to Augment Teaching","url":"https://testmi.mcmaster.ca/?p=22134"},{"title":"docs.google.com","url":"https://docs.google.com/document/d/19qdV5sNJievLdTMF5ljbLNu6UTO4ZUtQ/export?format=pdf"},{"title":"Accurate, Focused Research on Law, Technology and Knowledge Discovery Since 2002","url":"https://bespacific.com/?p=98731"},{"title":"using ai to implement effective teaching strategies in classrooms","url":"https://teaching.uoregon.edu/sites/default/files/2023-05/using-ai-to-implement-effective-teaching-strategies-in-classrooms.pdf"},{"title":"academic.wlu.edu","url":"https://academic.wlu.edu/page/7/?cat=-1"},{"title":"todoele.net","url":"https://todoele.net/bibliografia-revista/ssrn"},{"title":"ethan mollick","url":"https://todoele.net/bibliografia-autores/ethan-mollick"}]

The search confirms the paper and its general structure, but it doesn't show the paper's text on illusion of explanatory depth, so I can't verify how it treats that concept.

- **The paper:** Ethan and Lilach Mollick's working paper (SSRN, March 2023) is a guide for using LLMs like ChatGPT to implement evidence-based teaching techniques. The strategies include providing multiple examples and explanations; uncovering and addressing student misconceptions; frequent low-stakes testing; assessing student learning; and distributed practice. Those five map onto your terms: low-stakes testing covers retrieval practice, and distributed practice covers spacing.
- **Misconceptions:** The paper's misconception strategy is the closest match to illusion of explanatory depth, but no result describes its prompts for that.
- **Prompts:** One summary notes the authors suggest prompt formulations for different AI models to generate helpful outputs. A teacher's adaptation of the paper includes example prompts, such as one asking the AI to act as an example generator and to ask which concept and student level the instructor wants.
- **Related paper:** A separate 2022 Mollick paper is described as aiming to overcome barriers including improving transfer, breaking the illusion of expla, which is truncated in the result. It may be the source of the illusion-of-explanatory-depth framing you're thinking of.

To verify the exact prompts for the IOED, retrieval, and spacing sections, check the full SSRN paper (ssrn.com/abstract=4391243) or the University of Oregon PDF copy.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

### Tool result | 2026-10-16 06:50:41

**Tool output**
```text
Web search results for query: "Josh Kaufman first 20 hours deconstruct the skill four steps; Scott Young ultralearning metalearning map"

Links: [{"title":"first 20 hours","url":"https://sbrc2017.ufpa.br/trip/first-20-hours"},{"title":"The First 20 Hours","url":"https://bookwyrm.de/book/79393"},{"title":"www.abebooks.com","url":"https://www.abebooks.com/9781591845553/First-Hours-Learn-Anything-Fast-1591845556/plp"},{"title":"The First 20 Hours: Mastering the Toughest Part of Learning Anything","url":"https://www.publishersweekly.com/9781591845553"},{"title":"the first 20 hours en","url":"https://www.blinkist.com/books/the-first-20-hours-en"},{"title":"0% found this document useful (0 votes)","url":"https://www.scribd.com/document/903745317/File"},{"title":"www.abebooks.com","url":"https://www.abebooks.com/First-20-Hours-Learn-Anything-Fast/32176037149/bd"},{"title":"Jump to ratings and reviews","url":"https://www.goodreads.com/book/show/18625883"},{"title":"0% found this document useful (0 votes)","url":"https://www.scribd.com/document/920749140/How-to-learn-anything"},{"title":"The First 20 Hours","url":"https://bibliofy.app/b/9781591845553/n-a/the-first-20-hours"}]

The search turned up good material on Josh Kaufman's book but nothing on Scott Young or ultralearning, and nothing on the four-step framework you asked about.

**Josh Kaufman, *The First 20 Hours*:** The book's core idea is that focused practice can take a learner from near zero to noticeably competent. Its stated method covers deconstructing complex skills, maximizing productive practice, and removing common learning barriers. A Publishers Weekly review describes it as 10 basic principles to help students of any skill learn efficiently, which conflicts with the four-step structure you mentioned. I couldn't confirm the four-step version from these results. The reviewer also found the book's middle chapters too drawn out, and a Goodreads reviewer argued that the book spends more time on what Kaufman learned than on how he learned it (item 8-4).

**Scott Young and ultralearning / metalearning:** None of the results mention Scott Young, ultralearning, or metalearning, so I can't summarize his framework from this search. A more targeted search for his book or site would be needed.


REMINDER: You MUST include the sources above in your response to the user using markdown hyperlinks.
```

### Claude | 2026-10-16 06:51:09 | in 2, out 2,105, cache read 79,590, cache write 3,902

**Tool call: Bash**
- command: grep -nE "^[a-zA-Z_ ]+:|Second Brain|brain|Building|skills" workspace.yaml | head -60; ls Building | head -30
- description: Check workspace map for study and building folders

### Tool result | 2026-10-16 06:51:11

**Tool output**
```text
7:meta:
8:  version: 1
9:  created: 2026-10-09
10:  updated: 2026-10-14
11:  root: "E:\\Workspace"
12:  owner: Rahul
13:  rule: >
16:  legend:
17:    format: "md | md+frontmatter | yaml | json | jsonl | csv | py | ps1 | js | html | docx | pdf | xlsx | canvas | mixed"
18:    status:
19:      active: in use now
20:      built: exists and runs, not wired into the harness yet
21:      draft: exists, not approved or not in use
22:      reference: kept to read and copy from, no further work
23:      closed: finished work, kept as a record
24:      parked: kept, not current work
25:      archive: old material, ask Rahul before reading
26:      empty: folder exists, nothing in it yet
27:    git:
28:      tracked: committed by me and Rahul
29:      ignored: in .gitignore, local only
30:    written_by: "Rahul"
35:root_files:
37:    format: md
38:    purpose: Project rules and read map. Loaded automatically every session.
39:    written_by: Claude, Rahul approves
40:    update_rule: on rule change only
41:    used_by: [every session]
42:    status: active
43:    git: tracked
45:    format: md+frontmatter
46:    purpose: Current state only, six sections (What this workspace is, Projects, Where each project is, Planned, Built, Last conversation). No session history.
47:    written_by: Claude
48:    update_rule: rewritten in place by /wrap-up step 6, never appended; layout from .claude/templates/handoff.template.md; chat history stays in chats/
49:    used_by: [session start (read map), /wrap-up, /lets-continue, /week-check]
50:    status: active
51:    git: tracked
53:    format: yaml
54:    purpose: This file. Map of every folder and key file.
55:    written_by: Claude, Rahul approves
56:    update_rule: same task that creates, moves or retires a file or folder
57:    used_by: [any task that creates or moves a file]
58:    status: draft
59:    git: tracked
61:    format: text
62:    purpose: Keeps secrets, local state, transcripts, venvs and nested repos out of git.
63:    written_by: Claude, Rahul approves
64:    status: active
65:    git: tracked
67:    format: text (NAME=value)
68:    purpose: API keys for scripts (Careerjet, Findwork, Apify, TinyFish, OpenWebNinja, ACE Music).
69:    written_by: Rahul
70:    rule: never print values; key names only
71:    status: active
72:    git: ignored
74:    format: json
75:    purpose: Workspace MCP servers (sequential-thinking, context7, exa, sgai, tavily, composio). Holds keys in headers.
76:    written_by: Claude, Rahul approves
77:    used_by: [Claude Code at startup, Work/job-radar/radar.py reads the Exa key]
78:    status: active
claude-chatgpt-loop
company-pipeline
creator-search
daily-challenge
handy-pause-media
idle-wrap-up-fix
jev-prompt-router
jev-research
llm-council
model-comparison
paperclip-ideas
parallel-wrap-up
prompt-upgrade
third-project
work-report
workspace-audit
```

### Claude | 2026-10-16 06:51:16 | in 2, out 164, cache read 83,492, cache write 3,327

**Tool call: Bash**
- command: grep -nE "^  [A-Za-z].*:$|^[a-z_]+:$" workspace.yaml | head -80; cat Building/daily-challenge/placement.yaml 2>/dev/null | head -20
- description: List top folders in workspace map and sample placement file

### Tool result | 2026-10-16 06:51:19

**Tool output**
```text
7:meta:
16:  legend:
35:root_files:
36:  CLAUDE.md:
44:  HANDOFF.md:
52:  workspace.yaml:
84:claude_dir:
157:  scripts/records.ps1:
164:  archive/chats-empty/:
207:second_brain:
208:  Second Brain/index.md:
215:  Second Brain/log.md:
222:  Second Brain/study/:
229:  Second Brain/reference/:
235:  Second Brain/dream100-research/:
253:work:
254:  Work/job-radar/:
273:  Work/playbooks/:
281:  Work/posts/:
291:  Work/reviews/:
304:other_folders:
317:  Building/jev-research/:
330:  Jev Testing/:
341:  Building/claude-chatgpt-loop/:
354:  Building/model-comparison/:
363:  Building/jev-prompt-router/:
374:  Building/prompt-upgrade/:
386:  Building/parallel-wrap-up/:
396:  Building/daily-challenge/:
408:  Building/work-report/:
420:  Building/llm-council/:
430:  Work/handy/:
439:  handovers/:
446:  sessions/:
452:  repos/:
459:  Video Editor/:
465:  Carousel Creator/:
478:  Old/:
487:skills:
488:  study:
493:  draft-post:
498:  anti-ai:
503:  de-slop:
508:  save-session:
520:commands:
521:  week-check:
525:hooks:
526:  project:
528:  global:
536:external:
# placement.yaml: the Daily Challenge mod and where it goes live.
# Chat: chats/2026-10-16-daily-challenge-mod
# Status: placed 2026-10-16.
files:
  - file: daily-challenge/
    live: C:/Users/DELL/.claude/skills/daily-challenge/ (outside the workspace, same place as Terminal Desk and Work Report)
    change: new Claude Code mod; one five-minute Claude Code exercise a day from 365 that never repeat, streak and totals, /challenge, /challenge done, /challenge another, status bar button
    status: placed 2026-10-16 (validate passes, 25 of 25 tests pass; not seen on screen yet)
```

