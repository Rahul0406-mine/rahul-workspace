# Job hunt

Confirmed facts only. Anything not listed here is genuinely undecided, don't invent it.

## Target

- Role: judged by responsibilities, tech stack and tools, not title. In: GTM Engineer and Founding GTM Engineer (DEC-210, replaces the 2026-11-06 list), plus intern titles and GTM Systems Engineer (DEC-222). Head of GTM stays out.
- Location: anywhere in the world, remote or on site, with more focus on remote. No role is dropped for location alone. Record onsite location, sponsorship, work authorization and any remote exception as verified or unknown.
- Employment: full-time.
- No deadline. Priority: build the GTM system and proof work first; applications come after.
- Pay: a legitimate role paying about 60k to 150k a year is accepted; a role under 60k is tagged, not rejected (decided 2026-11-06).
- Rahul's availability: full-time on this, no other job right now.
- Rahul's background: from India, just graduated, no prior job, no resume in this field. Presented as someone with decent GTM knowledge who builds in public, not a beginner. Proof of work substitutes for a resume.

## The application

Each application is a custom GTM playbook built for that specific company, used instead of (or alongside) a traditional resume.

- Format: undecided. Could be a write-up, a deck, a video, a Notion page. Decided per playbook, when building it, not in advance (correction logged 2026-09-29: do not pre-build a template for a deliverable we haven't built once yet).
- Whether the target company must have an open posting right now, or can be picked aspirationally: decided per company, not a blanket rule.
- Submission: Rahul submits every application and message; the assistant drafts only.

## Technical vs non-technical

Both, not one or the other. Whether a specific tool (Clay, a CRM, scripting) gets learned is decided by what real postings actually ask for, not assumed in advance.

## Job search

Runbook, sources and hard gates for logged-in accounts: `.machine/scripts/job-radar/README.md`.
- Lead search: `leads.py` every few days at a random time; leads in `Work/job-hunt/job-radar/leads.json`, table view in `leads.html`.
- Funding radar: `radar.py` once a day.

## Company reading documents

Rahul's company reading documents live in `Work/job-hunt/master_docs/<company>.md`, one per researched company. Each brings together company and role facts, research, problem analysis, content and channels, uncertainties, evidence limits and the next step. Update the same document when a section changes. Do not create separate current master copies in company folders.

`Work/job-hunt/company-research/<company>/` retains the source evidence, structured records, individual sections, gates, manifests and historical files. These support verification and gap tracking; Rahul is not expected to read them all. Their evidence still controls factual claims. A centralized reading copy does not imply the underlying study passed review.

## Authoritative inputs and evidence

Current constraints are this file and the latest applicable decisions. The live reference is `Work/job-hunt/positioning/`; `final-reading-copy/` and staged review additions are historical or proposed copies, not authorities. Personal qualifications come only from Rahul’s confirmed answers and inspected evidence. A target narrative is not a resume fact.

Before shortlisting, read the actual role description and record its source and checked date. Keep company appeal, India remote eligibility, candidate readiness and application priority separate. Onsite or country restrictions may reduce priority but do not authorize dropping a role for location alone. Unknown eligibility is not rejection or acceptance. Contract, freelance and small gigs remain excluded. Low pay is tagged, not rejected; a disclosed salary earns no automatic advantage.

Posting presence, a live application page and verified hiring intent are different claims. Never certify genuine active hiring from page presence alone. Preserve final verification categories and evidence; derive all views from the same current records. Use canonical posting identity, assert join counts, retain deliberate omissions with reasons, and keep source issue dates separate from employer publication dates. Reconcile summaries before presenting them. Description retrieval is not a full human review. Keep complete source text; label incomplete or noisy extraction. Candidate requirements need exact supporting sentences, not company-history numbers or incidental tool words.

For company research, distinguish observations, company claims, unknowns and hypotheses. Each proposed gap states its evidence, competing explanation and next test. A requested improvement does not prove a capability is absent. Read relevant customer evidence as well as founder statements. Do not infer go-to-market working arrangements from another department. The role-specific posting and application instructions control availability, required materials and contact channels.

Before claiming applicant fit, map requirements to evidence, gap or unknown, including degree, experience, coding and interview demands. A generated artifact is not proof Rahul can explain or modify it. Local demonstrations count at their actual evidence level and do not establish adoption or commercial impact. Public posting is optional evidence distribution, not a prerequisite for competence.

Rank company problems only by problem size and impact on the company (DEC-237); difficulty and Rahul's experience never lower a rank or shrink the build. Aim the first build at the hardest credible solution to the highest-impact problem, with its access needs and a test stated. Broad market frequency is supporting context, not a cutoff that removes a role-critical capability. Use one demonstration at a time rather than a compulsory set of three to five speculative projects. Respect the zero-spend budget; tool names and subscriptions do not establish free automated access.

Track draft, review and approval separately. A playbook draft does not mark the approval stage complete. Inspect actual application fields before treating proof as a substitute for a resume. Never assume take-home reuse or permitted assistance before reading its instructions. Rahul sends through the requested channel.

## Quick application (for later use)

Used only once applications start, for a role with a master document but no playbook. A custom playbook remains the stronger path. Before a draft is shown to Rahul, check and note in the draft:

1. The posting is live: source and checked date recorded, role description read in full.
2. Onsite location, sponsorship, work authorization and remote exception are each verified or unknown.
3. Every company fact traces to the master document or its evidence.
4. Every claim about Rahul is confirmed by him; hypothetical work is labelled.
5. The real form fields were inspected, or listed as not inspected.
6. Missing items (CV, work samples) are listed.

Rahul approves and sends. Tracker updated after.

## Current execution scope

Rahul confirms no employment or internship experience and basic coding with mostly artificial intelligence assistance. Degree and graduation year remain unknown. Current priority (2026-12-19, replaces decision 221): build the GTM system with the 4-phase method (Understand; Segment, score and map to lead magnets; Infrastructure, copy and channels; Deliver and report), with Secfix as run 1: problem research, bounded tested solution and shareable content. Applications and interview preparation come after. The drafts in `Work/job-hunt/application-drafts/` stay unsent. Record assistant implementation separately from Rahul’s own explanation, execution and changes.

## Company study to proof of work

The flow: read a company master document, think about it in a raw notebook, learn the concepts the study needs, name the problems, plan a company-specific solution package, build one demonstration at a time, then turn finished work into drafts. It is iterative. Learning can reveal new problems and building can invalidate assumptions, so go back without ceremony. Rahul picks which company to study; there is no mandatory priority order.

**Reading and research.** Read the master document first and use existing research. Start new research only when something important is missing or stale, and say so. Master documents, company evidence and the research methodology are not edited by this flow.

**Raw thinking.** Rahul's notes live in `Work/job-hunt/company-thinking/<company>.md` (template `.claude/templates/company-thinking.template.md`), linked to the master document, with no copied research. They are Rahul's own thinking. Claude may analyze them, point out misunderstandings and suggest corrections, but never rewrites or appends to Rahul's text on its own. A correction is added only when Rahul asks. Tags such as observation, question, hypothesis, idea or evidence-backed are optional. When a misunderstanding is corrected, the original wording stays. Keep these categories apart: researched company problems (master document section 7), Rahul's raw hypotheses (thinking document), and the problems chosen for a solution package (playbook).

**Concepts.** Learn a GTM concept only when a company problem needs it. Write a note at `Brain/MACHINE/knowledge/concepts/<slug>.md` (template `.claude/templates/gtm-concept.template.md`), one home per concept, listed in the knowledge index and log. Company notes link to the concept and record only that company's use of it, marking what is known versus assumed. Never prepopulate and never invent company examples. These notes do not follow the study skill's source and post-angle rules. Business-to-business is a customer relationship, software as a service is a delivery and commercial model, and a go-to-market motion is how customers are reached and won; a company can use several motions at once.

**Problem levels.** Label each problem industry level (broad), vertical level (segment, regulation, product category, purchasing process) or company level (evidence specific to the company). Evidence labels stay as they are. Never present an inferred problem as confirmed, and never claim access to internal systems or data. Importance, evidence strength, relevance to the company, relevance to the job and suitability for a demonstration are separate judgments; do not merge them into one score. Decision 237 ranking is unchanged.

**Company-specific solution packages.** A package lives in the company playbook. It is justified by that company's product, model, customers, buyers, motion, market, triggers, constraints, evidence, role and data. Reusable technical components are encouraged; the business diagnosis, decision logic, configuration and justification must be company-specific. Substitution test: could the same diagnosis, workflow and justification go to another company by changing only the name? If yes, find the company evidence that should change the design, or admit the two companies need the same thing. Never invent differences. A package may hold several connected components when one business objective and the evidence justify them. The one-to-three proposal limit (decision 238) applies to the research stage and master document section 8 only. One demonstration is active at a time.

**Timing (decision 223 clarified).** Studying, analyzing and planning packages for other companies is allowed now. Secfix is the first active demonstration. Building a demonstration for another company waits for the Secfix milestone unless Rahul explicitly approves a change. Applications come after the Secfix run.

**Hypothetical demonstrations** are allowed when the problem cannot be verified from outside. Each one must: ground itself in real company or vertical research; state the business hypothesis; cite supporting evidence; list assumptions; say what cannot be verified; use synthetic or permitted public data; never present a simulation as company infrastructure or a hypothetical result as a measured outcome; say what real validation inside the company needs; and mark what is demonstrated versus proposed. Never claim a broken system, hours lost, a conversion gain, an integration or real customer records without evidence. Record these in `company-research/<company>/demonstration/` as the Secfix precedent does.
