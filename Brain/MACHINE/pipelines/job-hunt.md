---
type: pipeline-map
project: job-hunt
generated: true
---
# job-hunt pipelines

Generated from `.claude/pipelines/job-hunt/*.yaml` by `.machine/scripts/pipeline-map.py`. Edit the YAML, not this file.

Run order: company-research-recommended-final > positioning > radar > company-analysis-recommended-final > qualify-lead > company-presentation-recommended-final > company-research > company-analysis > company-playbook > application > company-presentation

## company-research-recommended-final

**Purpose:** Find the right company information, inspect sources and retry decision-changing evidence gaps.

**Trigger:** Initial research: Rahul requests study of a named company in a fresh run. Research return: analysis supplies exact active manifest and research-requests paths in the SAME run.

**Upstream:** none

**Reads (inputs):**
- `.claude/checklists/research-queries.yaml` (required, from Rahul and Claude): Research query library
- `.claude/checklists/company-study-recommended-final.yaml` (required, from recommended final study): Study contract
- `Work/job-hunt/company-research/<company>/opportunity.yaml` (required, from recommended final study): Company opportunity
- `Work/job-hunt/company-research/<company>/research.md` (optional, from recommended final study): Existing research
- `Work/job-hunt/company-research/<company>/recommended-final/<run>/research-requests.yaml` (optional, from recommended final study): Analysis return

**Skills:**
- none

**Tools:**
- .machine/scripts/check-company-study-recommended.py
- .machine/scripts/check-research-queries.py

**Templates:**
- .claude/templates/company-study-recommended-final.template.yaml

**Steps:**
1. **Initialize a new study or resume its exact manifest** (main session)
   - does: For first research only, create a fresh run directory, manifest and progress record after reading constraints. For an analysis return, load the supplied existing manifest and research-requests path in the SAME run; skip initialization. Historical or current scope and original restrictions remain explicit. Return exact manifest revision path after every changed artifact.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/run-manifest.yaml`, `Work/job-hunt/company-research/<company>/recommended-final/<run>/progress.yaml`
   - check: Initial run created only once; research returns reuse the explicit run without overwriting files or resetting evidence.
2. **Run the fixed query library** (main session)
   - does: Run every slot of the library for this company, layer 1 first, then layer 2. Fill only the placeholders; no invented questions or queries. Main queries, then backups by slot type in order, then at most two custom queries, then a stop reason. Log every link in research-links.yaml.
   - reads: `.claude/checklists/research-queries.yaml`
   - writes: `Work/job-hunt/company-research/<company>/research-links.yaml`
   - check: python3 .machine/scripts/check-research-queries.py <company> passes.
3. **Read company, founder and product evidence** (main session)
   - does: Inspect owning sources and dated founder statements, pricing, docs, public product experience, leadership and entity relationships. Separate offer from use and funding from business performance.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/claims.yaml`
   - check: Claim ledger records excerpts, dates, entity, retrieval status, source type and limitations.
4. **Read buyer and current commercial evidence** (main session)
   - does: Read full relevant customer accounts where available; trace users, purchasers, triggers, value, approval, payment and retention evidence. Inspect forms and public workflows. Record tools as used, requested or unconfirmed.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: nothing
   - check: Buyer roles, claimed results and operating facts remain distinct; customer and company levels separate.
5. **Discover competitors and examine alternatives** (main session)
   - does: Follow contract competitor protocol: discover by buyer job, validate relevant direct and indirect alternatives, inspect their own offers, pricing, proof and acquisition routes, include manual work and status quo.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/competitors.yaml`
   - check: Comparison includes relevance, buyer criteria, source for every cell, interested comparisons and explicit unavailable evidence.
6. **Audit gaps and retry targeted research** (main session)
   - does: Reconcile conflicting dates and claims. Prioritize unknowns that could change business understanding or problem selection. The library backups and at most two custom queries per slot are the retries; log exact attempts and new learning, then re-run the query gate. Stop unavailable routes with explicit decision consequences.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: nothing
   - check: No absence inference from search counts; every important question answered, bounded or explicitly unresolved.
7. **Produce sourced dossier and stage audit** (main session)
   - does: Write coverage summaries, source-backed buyer and workflow evidence, open questions and competitor comparison. Audit every original research gate item with stage applicability and status; do not inherit old reports or certify later build tasks.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`, `.claude/checklists/company-research-gate.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/research.yaml`, `Work/job-hunt/company-research/<company>/recommended-final/<run>/gate-audit.yaml`
   - check: Research verdict distinguishes ready, bounded research case, blocked or defer; unresolved critical facts cannot become firm conclusions.
8. **Record handoff or respond to analysis questions** (main session)
   - does: Publish a new manifest revision naming exact current artifacts. If this is an analysis return, answer each research request, state what changed and return control to analysis without rewriting prior findings.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: nothing
   - check: No unrecorded artifact substitution; no tracker or shared-record rewrite. Research completeness is not proof of a business problem.

**Output:** [{"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/run-manifest.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/questions.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/claims.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/competitors.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/research.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/gate-audit.yaml", "format": "yaml", "versioned": true}]

**Approval:** Internal study only. No external write, build, application or contact follows automatically. Per-company presentation format and access must be authorized at execution.

**Done when:** Dossier, claim ledger, competitor evidence and gap decisions exist; applicable stage audit has no fail. Material unknowns constrain downstream verdict.

## positioning

**Purpose:** Write the Positioning section of the Job Hunt document from Rahul's own words, so every playbook and application says the same true thing about him.

**Trigger:** Rahul asks for positioning in the chat, or a later pipeline finds the Positioning section missing.

**Upstream:** none

**Reads (inputs):**
- `the chat` (required, from Rahul): Rahul's answers
- `.claude/docs/job-hunt.md` (required, from Rahul): Job Hunt document

**Skills:**
- simulate-perspectives

**Tools:**
- none

**Templates:**
- none

**Steps:**
1. **Ask the positioning questions** (main session)
   - does: Ask Rahul the positioning questions one at a time, in plain words (who he helps, what he has built, what proof he can show, what he wants next), and keep his exact words.
   - reads: `.claude/docs/job-hunt.md`
   - writes: nothing
   - check: Every question has an answer in Rahul's own words, or Rahul said to skip it.
2. **Draft the section** (main session)
   - does: Draft the Positioning section using only Rahul's own words and facts already in the Job Hunt document; invent nothing. Optionally test the draft with the simulate-perspectives skill.
   - reads: `Rahul's answers`, `.claude/docs/job-hunt.md`
   - writes: `Building draft of the Positioning section, shown in the chat`
   - check: Every line in the draft traces to something Rahul said or to a fact in the Job Hunt document.
3. **Rahul confirms line by line** (Rahul)
   - does: Rahul reads the draft and confirms, edits or removes each line.
   - reads: `Building draft of the Positioning section`
   - writes: nothing
   - check: Every remaining line is marked confirmed by Rahul in the chat.
4. **Save the section** (main session)
   - does: Write the confirmed lines into the Positioning section of the Job Hunt document and nothing else in that file.
   - reads: `Rahul's confirmed lines`
   - writes: `.claude/docs/job-hunt.md`
   - check: The Positioning section in the file matches the confirmed lines exactly.

**Output:** [{"path": ".claude/docs/job-hunt.md", "format": "markdown section", "versioned": false}]

**Approval:** Rahul confirms every line before it is saved.

**Done when:** The Positioning section holds only lines Rahul confirmed.

## radar

**Purpose:** Collect fresh GTM Engineer roles and funded startups into a daily digest and a leads file, then let Rahul pick one lead to qualify.

**Trigger:** A run requires Rahul to explicitly unblock the radar and authorize the sources and budget. The existing blocker controls execution.

**Upstream:** none

**Reads (inputs):**
- `.machine/scripts/job-radar/` (required, from Rahul): Radar settings and watchlist
- `.machine/scripts/job-radar/README.md` (required, from Rahul): Radar runbook

**Skills:**
- none

**Tools:**
- .machine/scripts/job-radar/radar.py
- .machine/scripts/job-radar/leads.py
- .machine/scripts/job-radar/view.py
- .machine/scripts/job-radar/gates.py

**Templates:**
- none

**Steps:**
1. **Check the gates** (script:.machine/scripts/job-radar/gates.py)
   - does: From the workspace root run "python3 -I .machine/scripts/job-radar/gates.py" to show today's caps and lockouts before any browser call.
   - reads: `Work/job-hunt/job-radar/ledger.json`
   - writes: nothing
   - check: The command prints today's caps and lockouts and no site needed is locked out.
2. **Run the daily digest** (script:.machine/scripts/job-radar/radar.py)
   - does: After explicit authorization, run "python3 -I .machine/scripts/job-radar/radar.py" for the full run, or "python3 -I .machine/scripts/job-radar/radar.py --no-browser" when no browser should be touched. Run only between 09:00 and 22:00 local time.
   - reads: `.machine/scripts/job-radar/gates.py`, `Work/job-hunt/job-radar/watchlist.json`
   - writes: `Work/job-hunt/job-radar/digests/<date>.md`
   - check: The file Work/job-hunt/job-radar/digests/<date>.md exists for today and has the digest sections.
3. **Collect leads** (script:.machine/scripts/job-radar/leads.py)
   - does: After explicit authorization, run "python3 -I .machine/scripts/job-radar/leads.py" from the workspace root. The blocker remains controlling.
   - reads: `Work/job-hunt/job-radar/leads.json`
   - writes: `Work/job-hunt/job-radar/leads.json`
   - check: Work/job-hunt/job-radar/leads.json was updated today and holds leads with company, role, link and found date.
4. **Build the leads view** (script:.machine/scripts/job-radar/view.py)
   - does: From the workspace root run "python3 -I .machine/scripts/job-radar/view.py" to rebuild the local leads view.
   - reads: `Work/job-hunt/job-radar/leads.json`
   - writes: `Work/job-hunt/job-radar/leads.html`
   - check: Work/job-hunt/job-radar/leads.html has a modified time later than leads.json.
5. **Rahul picks one lead** (Rahul)
   - does: Rahul reads the digest in the README order (watchlist, hot, verified, leads, funded) and names one lead to qualify.
   - reads: `Work/job-hunt/job-radar/digests/<date>.md`, `Work/job-hunt/job-radar/leads.html`
   - writes: nothing
   - check: Rahul has named exactly one lead, by company and link, for the qualify-lead pipeline.

**Output:** [{"path": "Work/job-hunt/job-radar/digests/<date>.md", "format": "markdown", "versioned": false}, {"path": "Work/job-hunt/job-radar/leads.json", "format": "json", "versioned": false}]

**Approval:** Blocked by Rahul. No collection, paid call or account access is authorized by this file or the relocation.

**Done when:** Today's digest exists, leads.json is updated, and Rahul has picked one lead to qualify.

## company-analysis-recommended-final

**Purpose:** Explain the business, compare consequential company-specific problems and design conditional solutions or defer.

**Trigger:** Rahul requests analysis using an explicit completed research manifest path. Continue in that SAME run; do not initialize a new one.

**Upstream:** company-research-recommended-final

**Reads (inputs):**
- `.claude/checklists/company-study-recommended-final.yaml` (required, from recommended final study): Study contract
- `Work/job-hunt/company-research/<company>/recommended-final/<run>/run-manifest.yaml` (required, from recommended final study): Run manifest
- `Work/job-hunt/company-research/<company>/recommended-final/<run>/research.yaml` (required, from recommended final study): Research dossier

**Skills:**
- none

**Tools:**
- .machine/scripts/check-company-study-recommended.py

**Templates:**
- .claude/templates/company-study-recommended-final.template.yaml

**Steps:**
1. **Read the manifest and assess evidence sufficiency** (main session)
   - does: Resolve exact dossier, claims, competitor and gap ledger paths from the active manifest. Recheck current consequential facts if fresh claims are needed. Preserve research-case limits.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: nothing
   - check: All inputs exist and their scope and uncertainty support only the verdict being considered.
2. **Reconstruct company and buyer systems** (main session)
   - does: Build distinct commercial sequences for each relevant entity and product. For every connection record actor, input, action, owner, rule, tool, output and evidence or unknown. Describe founder strategy as stated context, not assumed execution.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/commercial-system.yaml`
   - check: Arrival through retention and expansion addressed; channel assets are not called operating motions or loops without evidence.
3. **Build the complete problem inventory** (main session)
   - does: Identify supported frictions and explicitly hypothesized stage-based risks. Keep all relevant problems, including those not selected. Compare at least three plausible problems where evidence permits; state why fewer if not.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/problem-inventory.yaml`
   - check: Each has affected actor, company-specific facts, consequences, competing explanations and disconfirming evidence.
4. **Challenge assumptions and return for evidence** (main session)
   - does: Test rival explanations and seek evidence against favorite problem. Write targeted research requests when missing facts can change selection. Return to new research pipeline; consume returned manifest revision and rerun affected analysis. Before return, save an analysis checkpoint with pending selection and a manifest revision naming it. Resume the checkpoint using the returned explicit manifest; do not reset the study.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/research-requests.yaml`, `new analysis-checkpoint revision`, `new manifest revision with research request and checkpoint paths`
   - check: A circular return has a concrete unanswered question and termination condition; private evidence gaps lead to bounded or defer verdict.
5. **Select consequential problems and justify exclusions** (main session)
   - does: Choose one to three problems or none using evidence, consequence, timing, operator relevance and available access. Do not force a demonstration or favor an existing build. Retain reasons for every deferred candidate. Write the revised inventory with selection and exclusion reasons and a new manifest revision immediately.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `new problem-inventory revision in existing run`, `new manifest revision with exact inventory path`
   - check: Priority reasoning grounded in this company; unsupported stage patterns never promoted to confirmed need.
6. **Design conditional solutions and test specificity** (main session)
   - does: For each selected candidate compare no change, manual remedy and alternatives before proposing the smallest useful intervention. Apply company substitution test and record company facts that change priority, workflow, policy and integration design.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/solutions.yaml`
   - check: Problem and intervention cannot survive unchanged by swapping company name; reusable components allowed but never sufficient justification.
7. **Separate commercial, policy and technical validation** (main session)
   - does: For each proposed intervention define three distinct tests, evidence access, expected observations, failure or stopping criteria and what passing cannot establish. A technical synthetic pass cannot settle need or policy value. Persist all three test protocols into a new solutions revision, then issue its new manifest revision.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `new solutions revision in existing run`, `new manifest revision with exact solutions path`
   - check: Unexecuted tests remain proposals. No metric baseline, operator agreement or commercial improvement invented.
8. **Review the analysis and record verdict** (main session)
   - does: Run an independent reviewer on evidence, counterarguments, company-specificity and this approach. Fix material findings in new revisions and re-review. Save analysis report with selected or deferred verdict and active manifest revision.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/analysis.yaml`, `Work/job-hunt/company-research/<company>/recommended-final/<run>/analysis-review.yaml`
   - check: No material findings unresolved; bounded cases and no-build decisions remain visible.

**Output:** [{"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/commercial-system.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/problem-inventory.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/research-requests.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/solutions.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/analysis.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/analysis-review.yaml", "format": "yaml", "versioned": true}]

**Approval:** Internal study only. No external write, build, application or contact follows automatically. Per-company presentation format and access must be authorized at execution.

**Done when:** All selected problems and interventions pass specificity and evidence checks, or selection is explicitly deferred. Independent review has no unresolved material findings.

## qualify-lead

**Purpose:** Check one lead against the target (title, location, remote fit) and record a go or no-go verdict with sources.

**Trigger:** Rahul names a lead from the radar, gives a digest line, or gives a link to a posting.

**Upstream:** radar

**Reads (inputs):**
- `Work/job-hunt/job-radar/leads.json or a digest line or a link Rahul gives (one of them)` (required, from radar): Lead source
- `.claude/docs/job-hunt.md` (required, from Rahul): Job Hunt document

**Skills:**
- none

**Tools:**
- none

**Templates:**
- .claude/templates/qualified-lead.template.yaml

**Steps:**
1. **Open the posting** (main session)
   - does: Open the real posting from the lead link and read the title, location, remote type, pay and requirements as the company states them. Keep the complete description and distinguish employer publication date from curator issue date. Record whether the text was actually reviewed. Record the location shown on the live listing header and mark any conflict with the lead source. If no employer board or careers page exists (check the company site and its sister sites), record that, mark the copy unconfirmed and cap application priority at low.
   - reads: `Work/job-hunt/job-radar/leads.json`
   - writes: nothing
   - check: The posting was opened and its title, location and remote type are noted with the link.
2. **Check the title** (main session)
   - does: Accept only GTM Engineer or Founding GTM Engineer titles (decision 122), in the forms leads.py title_ok accepts (GTM Engineer, GTM Engineering, Go-to-Market Engineer, with Founding in front, plus a location or remote note). A senior, lead, staff, head, manager or other prefixed title fails the check.
   - reads: `.claude/docs/job-hunt.md`
   - writes: nothing
   - check: The title is one of the accepted forms, or the lead is marked fail with the reason.
3. **Check location and remote fit** (main session)
   - does: Record workplace and country eligibility with source quotes. Remote is preferred; onsite roles remain in scope under decision 207. Keep sponsorship, authorization and remote exceptions verified or unknown. Location alone never produces no-go.
   - reads: `.claude/docs/job-hunt.md`
   - writes: nothing
   - check: Company appeal, India remote eligibility, candidate readiness and priority are recorded separately; no location-only rejection.
4. **Check candidate readiness and application instructions** (main session)
   - does: Map degree, experience, coding and shipped-work requirements to confirmed evidence, gap or unknown. Inspect required application materials, channel and restrictions. Do not infer personal competence from agent-generated work.
   - reads: `.claude/docs/job-hunt.md`, `Work/job-hunt/positioning/08-evidence-log.md`
   - writes: nothing
   - check: Every claimed qualification has evidence; missing facts remain unknown; application route and uninspected fields are explicit.
5. **Fill the qualified lead file** (main session)
   - does: Fill the template with current source evidence, separate eligibility and readiness fields, and go, needs clarification or no-go. Hard exclusions need a stated rule; location alone cannot reject. Preserve unknowns.
   - reads: `.claude/templates/qualified-lead.template.yaml`
   - writes: `Work/job-hunt/company-research/<company>/opportunity.yaml`
   - check: Every template field is filled, every claim has a source link, and the verdict has a reason.
6. **Add the tracker row** (main session)
   - does: Add the tracker row as qualified, needs clarification or dropped according to the supported verdict. A proposed next stage is not completed work.
   - reads: `Work/job-hunt/company-research/<company>/opportunity.yaml`, `.claude/templates/application-tracker.template.yaml`
   - writes: `Work/job-hunt/tracker.yaml`
   - check: The tracker has one row for this company whose id matches tracker_row in the lead file.

**Output:** [{"path": "Work/job-hunt/company-research/<company>/opportunity.yaml", "format": "yaml", "versioned": false}, {"path": "Work/job-hunt/tracker.yaml", "format": "yaml", "versioned": false}]

**Approval:** none, because nothing leaves the workspace.

**Done when:** The opportunity and tracker agree, uncertainties are explicit, and no location-only exclusion occurred.

## company-presentation-recommended-final

**Purpose:** Prepare a reference-depth company board or page only from sufficiently qualified research and analysis.

**Trigger:** Rahul requests a presentation using an explicit completed analysis manifest path. Continue in that SAME run; rendering remains separately authorized.

**Upstream:** company-analysis-recommended-final

**Reads (inputs):**
- `.claude/checklists/company-study-recommended-final.yaml` (required, from recommended final study): Study contract
- `Work/job-hunt/company-research/<company>/recommended-final/<run>/run-manifest.yaml` (required, from recommended final study): Run manifest
- `Work/job-hunt/company-research/<company>/recommended-final/<run>/analysis.yaml` (required, from recommended final study): Analysis

**Skills:**
- none

**Tools:**
- .machine/scripts/check-company-study-recommended.py

**Templates:**
- .claude/templates/company-study-recommended-final.template.yaml

**Steps:**
1. **Verify depth and presentation authorization** (main session)
   - does: Use current manifest, dossier, analysis, original gate audit and presentation contract. Confirm Excalidraw or Notion for this company. Do not create a remote page without explicit authorization.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: nothing
   - check: Missing format or access yields a local presentation brief, not a claimed published board.
2. **Map evidence into reference-depth sections** (main session)
   - does: Prepare company and founder context, segments, buyer roles, competitor criteria, commercial journey, system map, all problems and selected priorities, conditional solution, assumptions and tests. Map each section to exact claims.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/presentation-brief.yaml`
   - check: Every contract reference-depth section covered or explicitly not applicable. Missing evidence remains visible.
3. **Check current and proposed views separately** (main session)
   - does: Plan connected views with source index, dated evidence and clear observed, claimed, inferred or proposed labels. Preserve portfolio and studio levels; do not depict unknown internal systems as existing.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: nothing
   - check: A reader can distinguish facts, uncertainties, chosen problems and proposed interventions without narration.
4. **Render only the authorized format** (main session)
   - does: When company presentation is explicitly requested, load current Excalidraw skill and its dependencies for a vault drawing, or use an authorized Notion capability. Preserve old versions. If unavailable, save a local outline and exact workaround.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: nothing
   - check: Actual destination, authorization, format, file or page link and unfinished limits recorded. No remote creation is implied by a local outline.
5. **Review readability and evidence then record delivery** (main session)
   - does: Inspect actual board or page, if created, for legibility, navigable sources, grounded arrows, missing steps and false certainty. If outline only, review outline and mark actual rendering deferred. Save independent review and new manifest revision.
   - reads: `.claude/checklists/company-study-recommended-final.yaml`
   - writes: `Work/job-hunt/company-research/<company>/recommended-final/<run>/presentation-review.yaml`
   - check: Ready rendered artifact requires visual review; outline delivery cannot claim completed board.

**Output:** [{"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/presentation-brief.yaml", "format": "yaml", "versioned": true}, {"path": "Work/job-hunt/company-research/<company>/recommended-final/<run>/presentation-review.yaml", "format": "yaml", "versioned": true}]

**Approval:** Internal study only. No external write, build, application or contact follows automatically. Per-company presentation format and access must be authorized at execution.

**Done when:** Local presentation brief and review exist. Actual board or page is completed only when explicitly authorized, rendered and inspected; otherwise rendering is explicitly deferred.

## company-research

**Purpose:** Find the right information about a company, its founders, product, buyers, systems and competitors; find the gaps and retry them.

**Trigger:** Rahul names a company to study. Also runs again, in the same study folder, when analysis sends research requests.

**Upstream:** qualify-lead

**Reads (inputs):**
- `.claude/checklists/company-study.yaml` (required, from Rahul and Claude): Study contract
- `Work/job-hunt/company-research/<company>/opportunity.yaml` (required, from qualify-lead): Qualified lead
- `.claude/checklists/research-queries.yaml` (required, from Rahul and Claude): Research query library
- `.claude/checklists/execution-economy.yaml` (required, from Rahul and Claude): Execution economy rules
- `.claude/docs/human-truth.md` (required, from Rahul): Evidence tiers

**Skills:**
- none

**Tools:**
- .machine/scripts/check-company-study.py
- .machine/scripts/check-research-queries.py
- .machine/scripts/prepare-analysis-claims.py
- .machine/scripts/analysis-execution-log.py
- .machine/scripts/excerpt-source.py

**Templates:**
- .claude/templates/company-study.template.yaml

**Steps:**
1. **Start the study or resume it** (main session)
   - does: First run: create the study folder from the template and write manifest.yaml. Research return: read the manifest and research-requests file; do not create a new folder.
   - reads: `.claude/checklists/company-study.yaml`, `Work/job-hunt/company-research/<company>/opportunity.yaml`
   - writes: `Work/job-hunt/company-research/<company>/study/manifest.yaml`
   - check: One study folder per company; a return reuses it and overwrites nothing.
2. **Run the fixed query library** (main session)
   - does: Run every slot of the library for this company, layer 1 first, then layer 2. Fill only the placeholders; no invented questions or queries. Main queries, then backups by slot type in order, then at most two custom queries, then a stop reason. Log every link in research-links.yaml. Cost and logging rules from execution-economy.yaml, applying these. Split the slots across at most four fresh workers given a written brief, never forks of this chat; every search or fetch goes through analysis-execution-log.py start and finish, result cap 8,000 characters, raw response saved to disk and read back only with excerpt-source.py; workers return at most thirty lines and stop at 120,000 tokens of context. The main session merges the part files.
   - reads: `.claude/checklists/research-queries.yaml`
   - writes: `Work/job-hunt/company-research/<company>/research-links.yaml`
   - check: python3 .machine/scripts/check-research-queries.py <company> passes.
3. **Read the owning sources** (main session)
   - does: Employer board and application page, product pages, pricing, docs, founder posts, customer stories, funding news, team pages. Save the posting snapshot. Log each claim with source, date and evidence type.
   - reads: `.claude/checklists/company-study.yaml`
   - writes: `Work/job-hunt/company-research/<company>/analysis/claim-candidates.yaml`, `Work/job-hunt/company-research/<company>/study/posting-snapshot.md`
   - check: Every claim has source, date, evidence type and retrieval state. Claims are written only as numbered candidates; the old study claims file is generated, never hand written.
4. **Check public filings** (main session)
   - does: First establish the legal entity, country and status: listed, private or subsidiary of a group. Then follow the filings protocol in the study contract: listed companies, pull the annual report, interim report, offering document and earnings material for the country; private companies, check the country register and any exempt offering filings. Log each figure as a dated, sourced claim with entity, metric, definition, period end, filing date, currency and whether it is consolidated with a parent. Scripted countries are fetched by script; manual countries are listed for Rahul to download by hand.
   - reads: `.claude/checklists/company-study.yaml`, `Brain/MACHINE/knowledge/public-filings-study-guide.md`
   - writes: `Work/job-hunt/company-research/<company>/study/filings.yaml`, `Work/job-hunt/company-research/<company>/analysis/claim-candidates.yaml`
   - check: Entity and status recorded. Every figure has source, filing date and period. If nothing usable exists, the line reads "not publicly available from the sources checked", never "no financials".
5. **Discover and read competitors** (main session)
   - does: Follow the competitor protocol: find by buyer job, open each competitor own pages, compare offer, buyer, pricing, proof and channel. Maintain the broad long list and product-gap inventory using the contract discovery routes. Separate product similarity from unconfirmed company-stage parity; record customer, vendor and rival interests.
   - reads: `.claude/checklists/company-study.yaml`
   - writes: `Work/job-hunt/company-research/<company>/study/competitors.yaml`, `Work/job-hunt/company-research/<company>/vertical-research/sources.yaml`, `Work/job-hunt/company-research/<company>/analysis/claim-candidates.yaml`, `Work/job-hunt/company-research/<company>/vertical-research/findings.yaml`, `Work/job-hunt/company-research/<company>/vertical-research/competitors-long-list.yaml`, `Work/job-hunt/company-research/<company>/vertical-research/product-gaps.yaml`
   - check: Every cell has a source and a retrieval state; unopened competitors are marked snippet only.
6. **Audit gaps and retry** (main session)
   - does: Rank unknowns by the decision they could change. The library backups and two custom queries per slot are the retries; write stop reasons. Re-run the query gate.
   - reads: `.claude/checklists/company-study.yaml`
   - writes: nothing
   - check: No absence claim without the slot main query and every backup logged; check-research-queries.py passes.
7. **Prepare the numbered analysis claim log** (main session)
   - does: Extract atomic candidate claims from saved opened source passages into analysis/claim-candidates.yaml with exact quotations, checked and publication dates, entity scope and source paths. Preserve historical hand written study claim files; the script refuses to overwrite one, so a company with an old hand written file keeps it, the legacy view goes to study/claims-numbered-view.yaml and the manifest claims entry is changed to that path. Run python3 .machine/scripts/prepare-analysis-claims.py --candidates Work/job-hunt/company-research/<company>/analysis/claim-candidates.yaml --research-log Work/job-hunt/company-research/<company>/research-links.yaml --output Work/job-hunt/company-research/<company>/claims.yaml --mode production --legacy-view Work/job-hunt/company-research/<company>/study/claims.yaml (a new study), or study/claims-numbered-view.yaml when an old hand written claims file exists. The numbered claims file is the only evidence system; the legacy view exists so the older study checker keeps working. A failed fixed research gate blocks production preparation.
   - reads: `.claude/checklists/analysis-runtime.yaml`, `Work/job-hunt/company-research/<company>/research-links.yaml`
   - writes: `Work/job-hunt/company-research/<company>/analysis/claim-candidates.yaml`, `Work/job-hunt/company-research/<company>/claims.yaml`, `Work/job-hunt/company-research/<company>/study/claims.yaml`, `Work/job-hunt/company-research/<company>/study/claims-numbered-view.yaml`
   - check: Every numbered claim matches its saved quotation and source hash; claim numbers remain stable; fixed research gate passes.
8. **Write the dossier and run the gate** (main session)
   - does: Write dossier.md as a supporting section and research.yaml. Consolidate the findings into Work/job-hunt/master_docs/<company>.md with sources, gaps and current review status. Fill the research gate items in gate.yaml.
   - reads: `.claude/checklists/company-study.yaml`
   - writes: `Work/job-hunt/company-research/<company>/study/dossier.md`, `Work/job-hunt/master_docs/<company>.md`, `Work/job-hunt/company-research/<company>/study/research.yaml`, `Work/job-hunt/company-research/<company>/study/gate.yaml`
   - check: No fail and no untouched item in the research gate.
9. **Independent review and handoff** (main session)
   - does: A fresh reviewer agent checks the dossier against the contract. Fix findings in new files, re-review. Set the research verdict in the manifest, update the master document review status and run the checker.
   - reads: `.claude/checklists/company-study.yaml`
   - writes: `Work/job-hunt/company-research/<company>/study/review-research.yaml`, `Work/job-hunt/company-research/<company>/study/manifest.yaml`
   - check: python3 .machine/scripts/check-company-study.py <manifest> --stage analysis passes.

**Output:** [{"path": "Work/job-hunt/master_docs/<company>.md", "format": "md"}, {"path": "Work/job-hunt/company-research/<company>/study/filings.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/manifest.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/claims.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/claims-numbered-view.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/competitors.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/dossier.md", "format": "md"}, {"path": "Work/job-hunt/company-research/<company>/study/research.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/gate.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/vertical-research/sources.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/vertical-research/findings.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/vertical-research/competitors-long-list.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/vertical-research/product-gaps.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/claims.yaml", "format": "yaml"}]

**Approval:** Internal study only. Nothing is sent, posted, applied or contacted; Rahul sends anything that reaches a person.

**Done when:** Dossier, claims, competitors and gate exist, the reviewer passed, and the research verdict is ready for next stage or bounded research case. The numbered analysis claims file is prepared and source-checked in production mode.

## company-analysis

**Purpose:** Explain how the business works, list every problem, pick the few that matter, and design company-specific solutions or decide none.

**Trigger:** Research verdict is ready or bounded in the manifest and Rahul asks for the analysis.

**Upstream:** company-research

**Reads (inputs):**
- `.claude/checklists/company-study.yaml` (required, from Rahul and Claude): Study contract
- `Work/job-hunt/company-research/<company>/study/manifest.yaml` (required, from company-research): Manifest
- `Work/job-hunt/company-research/<company>/study/research.yaml` (required, from company-research): Dossier
- `.claude/checklists/execution-economy.yaml` (required, from Rahul and Claude): Execution economy rules
- `.claude/checklists/analysis-jobs.yaml` (required, from Rahul and Codex): Fixed analysis jobs
- `.claude/checklists/analysis-prompts.yaml` (required, from prompt builder): Reviewed prompts
- `Work/job-hunt/company-research/<company>/claims.yaml` (required, from company-research): Numbered source-checked claims

**Skills:**
- none

**Tools:**
- .machine/scripts/check-company-study.py
- .machine/scripts/prepare-analysis-claims.py
- .machine/scripts/render-analysis-job.py
- .machine/scripts/check-analysis-outcomes.py
- .machine/scripts/render-company-story.py
- .machine/scripts/analysis-execution-log.py
- .machine/scripts/excerpt-source.py

**Templates:**
- .claude/templates/company-study.template.yaml
- .claude/checklists/analysis-runtime.yaml
- .claude/checklists/company-story.yaml

**Steps:**
1. **Check upstream research and initialize scoped runs** (main session)
   - does: Run the existing research query and manifest gates. Check source-verified numbered claims. Initialize analysis/outcomes.yaml with company, study version, scope, production mode, personal evidence, run registry and coverage. Derive repeated domains from runtime repeat_sources as source outcomes finish. A diagnostic pilot uses a separate analysis/pilot/ folder, diagnostic mode and explicit research failures; it cannot publish.
   - reads: `.claude/checklists/analysis-runtime.yaml`, `.claude/checklists/analysis-jobs.yaml`
   - writes: `Work/job-hunt/company-research/<company>/analysis/outcomes.yaml`
   - check: Production admission requires research and manifest gates; no silent fallback to diagnostic.
2. **Execute fixed jobs in dependency order** (main session)
   - does: For each ready run render exact prompt and inputs with render-analysis-job.py --claims <claims file> --outcomes <outcomes file> --job <job name> --item <item key> --output <packet file>. Execute that prompt in the current tier's clean context (a fresh worker given only the tier packets, or the main session when it is itself fresh), write its typed outcome, run self-checks, and validate with check-analysis-outcomes.py --claims <claims file> --outcomes <outcomes file> --partial. Cost and logging rules from execution-economy.yaml, applying these. Run by dependency tier, one clean context per tier that holds only that tier's packets and the outcomes they depend on; never read analysis-prompts.yaml whole; wrap every prompt run in analysis-execution-log.py start and finish so each outcome has an attempt record with its exact prompt, inputs, response and retry link. A scripted replay of prewritten answers is a diagnostic fixture, not a prompt run. Material missing evidence returns a concrete research request; never fill from memory.
   - reads: `.claude/checklists/analysis-prompts.yaml`, `.claude/checklists/analysis-framework-definitions.yaml`
   - writes: `Work/job-hunt/company-research/<company>/analysis/outcomes.yaml`
   - check: Every outcome has scoped source references, declared inputs, one result, honest status and a matching attempt record in the ledger; repeated child domains are enumerated.
3. **Complete assemblies and runtime coverage** (main session)
   - does: Join finished outcomes into named assemblies without new judgments. Sort complete problem inventory by size and impact, preserving rejected and unscored problems. Write legacy supporting commercial-system, problem-inventory, solutions and rahul-use records from the same outcomes. Run check-analysis-outcomes.py without --partial and save analysis/gate.yaml.
   - reads: `.claude/checklists/analysis-jobs.yaml`
   - writes: `Work/job-hunt/company-research/<company>/analysis/gate.yaml`, `Work/job-hunt/company-research/<company>/study/commercial-system.yaml`, `Work/job-hunt/company-research/<company>/study/problem-inventory.yaml`, `Work/job-hunt/company-research/<company>/study/solutions.yaml`, `Work/job-hunt/company-research/<company>/study/rahul-use.yaml`
   - check: All fixed jobs have complete derived coverage or explicit empty domains; no structural error.
4. **Write the structured company story and private decisions** (main session)
   - does: Write analysis/story.yaml following every fixed section in order. Synthesize only completed outcomes; cite factual paragraphs and preserve assertions, inferences and unknowns. Render a diagnostic or review draft to analysis/story-draft.md using render-company-story.py. Never create another live master.
   - reads: `.claude/checklists/company-story.yaml`
   - writes: `Work/job-hunt/company-research/<company>/analysis/story.yaml`, `Work/job-hunt/company-research/<company>/analysis/story-draft.md`
   - check: Every fixed section present; unsupported sections state missing evidence rather than generic prose.
5. **Independent semantic review and publication decision** (main session)
   - does: A fresh reviewer agent checks source relevance, segmentation, company claims, rival explanations, all three personal chains and story clarity. Record study version, independent true, verdict and unresolved material findings in analysis/review.yaml. Fix findings and rerun gates. Publish only if research, runtime, story and independent review pass, using render-company-story.py --publish at the existing canonical master path; preserve its before copy. A diagnostic result stays a draft. Update old study manifest and gate only to verdicts actually achieved; run existing check-company-study.py before presentation.
   - reads: `.claude/checklists/company-story.yaml`, `.claude/checklists/company-study.yaml`
   - writes: `Work/job-hunt/company-research/<company>/analysis/review.yaml`, `Work/job-hunt/master_docs/<company>.md`, `Work/job-hunt/company-research/<company>/study/review-analysis.yaml`, `Work/job-hunt/company-research/<company>/study/manifest.yaml`
   - check: No unresolved material finding. A production research failure or diagnostic mode forbids publication. Old presentation-stage gate remains independently required.

**Output:** [{"path": "Work/job-hunt/master_docs/<company>.md", "format": "md"}, {"path": "Work/job-hunt/company-research/<company>/study/commercial-system.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/problem-inventory.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/solutions.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/rahul-use.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/study/analysis.md", "format": "md"}, {"path": "Work/job-hunt/company-research/<company>/study/analysis.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/analysis/outcomes.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/analysis/story.yaml", "format": "yaml"}, {"path": "Work/job-hunt/company-research/<company>/analysis/gate.yaml", "format": "yaml"}]

**Approval:** Internal study only. Nothing is sent, posted, applied or contacted; Rahul sends anything that reaches a person.

**Done when:** Source-checked claims, complete applicable runtime outcomes, structured story and independent semantic review are recorded. A diagnostic pilot may finish as a diagnostic with explicit missing research, but never certifies production readiness or replaces the current master.

## company-playbook

**Purpose:** Build a playbook for one company from the research, the qualified lead and Rahul's positioning, showing what Rahul would build for them.

**Trigger:** The research file for a company exists and Rahul asks for its playbook.

**Upstream:** company-research, positioning

**Reads (inputs):**
- `Work/job-hunt/company-research/<company>/research.md` (required, from company-research): Research
- `Work/job-hunt/company-research/<company>/gate-report.yaml` (required, from company-research): Gate report
- `Work/job-hunt/company-research/<company>/opportunity.yaml` (required, from qualify-lead): Qualified lead
- `.claude/docs/job-hunt.md` (required, from positioning): Positioning section
- `Work/job-hunt/positioning/08-evidence-log.md` (required, from inspected work): Live evidence log

**Skills:**
- none

**Tools:**
- none

**Templates:**
- .claude/templates/company-playbook.template.md

**Steps:**
1. **Read the inputs** (main session)
   - does: Read current constraints, live positioning reference, opportunity and evidence log. Separate what the employer states from hypotheses; do not claim target capabilities are current qualifications.
   - reads: `Work/job-hunt/company-research/<company>/research.md`, `Work/job-hunt/company-research/<company>/opportunity.yaml`, `.claude/docs/job-hunt.md`
   - writes: nothing
   - check: Current constraints and inspected evidence exist; each proposed gap is sourced or explicitly a hypothesis with a competing explanation.
2. **Draft the playbook** (main session)
   - does: Write a conditional proposal and one smallest useful demonstration, with access, baseline, failure cases, acceptance tests and limits. Longer-term plays are optional, not a mandatory project count. Link only inspected evidence and label assistant contribution. Preserve versions.
   - reads: `.claude/templates/company-playbook.template.md`
   - writes: `Work/job-hunt/company-research/<company>/playbook.md`
   - check: Claims are sourced or labeled hypotheses; demonstration has explicit tests and zero-spend feasibility; no unsupported adoption or causal claims; the solution package passes the company name substitution test or says plainly that two companies need the same thing; a hypothetical demonstration carries the disclosure conditions in .claude/docs/job-hunt.md and marks demonstrated versus proposed.
3. **Rahul reviews the playbook** (Rahul)
   - does: Rahul reads the playbook and approves it or asks for changes. A changed playbook is saved as a new version, never over the old one.
   - reads: `Work/job-hunt/company-research/<company>/playbook.md`
   - writes: nothing
   - check: Rahul has approved the latest version in the chat.
4. **Update the tracker row** (main session)
   - does: Set status playbook only after Rahul approves the latest version. Before approval retain researched, record approval_status pending, and link the latest draft.
   - reads: `Work/job-hunt/tracker.yaml`
   - writes: `Work/job-hunt/tracker.yaml`
   - check: The tracker row for this company shows status playbook and the playbook path.

**Output:** [{"path": "Work/job-hunt/company-research/<company>/playbook.md", "format": "markdown", "versioned": true}]

**Approval:** Rahul reviews the playbook before it is used in an application.

**Done when:** Rahul has approved the latest version of the playbook and the tracker row shows status playbook.

## application

**Purpose:** Draft the application for one company from its playbook and Rahul's positioning, and keep the tracker row current until Rahul sends it.

**Trigger:** Rahul approves a company playbook and asks for the application.

**Upstream:** company-playbook, positioning

**Reads (inputs):**
- `Latest playbook path in Work/job-hunt/tracker.yaml` (required, from company-playbook): Playbook
- `Work/job-hunt/company-research/<company>/opportunity.yaml` (required, from qualify-lead): Qualified lead
- `.claude/docs/job-hunt.md` (required, from positioning): Positioning section

**Skills:**
- none

**Tools:**
- none

**Templates:**
- none

**Steps:**
1. **Draft the application** (main session)
   - does: Write the application message in Rahul's positioning, pointing to the playbook, with no claim that the playbook or the research does not support. Save each revision as a new version. Read the latest version from tracker rather than assuming playbook.md. Inspect actual application requirements and restrictions. Include mandatory resume or answers; mark missing personal facts as unknown. Honor form-only instructions. A local demo does not replace experience requirements or establish independent coding ability.
   - reads: `Latest playbook path in Work/job-hunt/tracker.yaml`, `Work/job-hunt/company-research/<company>/opportunity.yaml`, `.claude/docs/job-hunt.md`
   - writes: `Work/job-hunt/company-research/<company>/application.md`
   - check: Every claim in the draft appears in the playbook or the Positioning section, and the draft names the role and the company correctly.
2. **Move the tracker row to drafted** (main session)
   - does: Set the tracker row for this company to status drafted with the drafted date and the draft path.
   - reads: `Work/job-hunt/tracker.yaml`
   - writes: `Work/job-hunt/tracker.yaml`
   - check: The tracker row shows status drafted, the drafted date and the draft path.
3. **Rahul sends** (Rahul)
   - does: Rahul reads the draft, edits it if needed and sends it himself. Claude never sends.
   - reads: `Work/job-hunt/company-research/<company>/application.md`
   - writes: nothing
   - check: Rahul has said in the chat that he sent it.
4. **Move the tracker row to sent** (main session)
   - does: After Rahul says he sent it, set the tracker row to status sent with the sent date and the next action.
   - reads: `Work/job-hunt/tracker.yaml`
   - writes: `Work/job-hunt/tracker.yaml`
   - check: The tracker row shows status sent, the sent date as Rahul gave it, and a next action with a date.

**Output:** [{"path": "Work/job-hunt/company-research/<company>/application.md", "format": "markdown", "versioned": true}, {"path": "Work/job-hunt/tracker.yaml", "format": "yaml", "versioned": false}]

**Approval:** Rahul sends the application himself; Claude never sends anything to a person.

**Done when:** The draft exists, Rahul has sent it, and the tracker row shows status sent with the date.

## company-presentation

**Purpose:** Turn the study into an Excalidraw company board in the layout of the Miro board, only with the frames research or analysis can fill.

**Trigger:** Analysis verdict is ready or bounded in the manifest and Rahul asks for the board.

**Upstream:** company-analysis

**Reads (inputs):**
- `.claude/checklists/company-study.yaml` (required, from Rahul and Claude): Study contract
- `Work/job-hunt/company-research/<company>/study/manifest.yaml` (required, from company-analysis): Manifest
- `Work/job-hunt/company-research/<company>/study/analysis.yaml` (required, from company-analysis): Analysis

**Skills:**
- none

**Tools:**
- .machine/scripts/check-company-study.py

**Templates:**
- .claude/templates/company-study.template.yaml

**Steps:**
1. **Check the manifest** (main session)
   - does: Run the checker for the presentation stage.
   - reads: `.claude/checklists/company-study.yaml`, `Work/job-hunt/company-research/<company>/study/manifest.yaml`
   - writes: nothing
   - check: Checker passes.
2. **Fill the board file** (main session)
   - does: Write board.yaml: one block per kept frame with cards that name a claim id or say unknown or inference. Empty frames are marked not enough evidence.
   - reads: `.claude/checklists/company-study.yaml`
   - writes: `Work/job-hunt/company-research/<company>/study/board.yaml`
   - check: Every kept frame is present; every card has a source mark.
3. **Build the board** (main session)
   - does: Run .machine/scripts/build-company-board.py to write Brain/MACHINE/company-boards/<company>/<company>.excalidraw.md. Never edit by hand and never write into Brain/HUMAN.
   - reads: `.claude/skills/excalidraw-drawing/rules.yaml`
   - writes: `Brain/MACHINE/company-boards/<company>/<company>.excalidraw.md`
   - check: Builder structure and overlap checks report nothing.
4. **Look at it and review** (main session)
   - does: Render the board, look at it for legibility, overlaps, arrows and false certainty; two to four rounds. Independent reviewer checks the board against the analysis. Fill the presentation gate items.
   - reads: `.claude/checklists/company-study.yaml`
   - writes: `Work/job-hunt/company-research/<company>/study/review-presentation.yaml`
   - check: No fail in the presentation gate.

**Output:** [{"path": "Work/job-hunt/company-research/<company>/study/board.yaml", "format": "yaml"}]

**Approval:** Internal study only. Nothing is sent, posted, applied or contacted; Rahul sends anything that reaches a person.

**Done when:** Board built, rendered, reviewed and the gate has no fail.
