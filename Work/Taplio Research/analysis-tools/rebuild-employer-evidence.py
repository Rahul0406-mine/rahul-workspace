"""Rebuild a source-checked classification of retained core-role proof requirements.

No network requests. Manual classifications point to exact retained source lines.
The main cohort is the canonical core-role cohort, not all accepted title families.
"""
import hashlib
import json
from collections import Counter
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[3]
OUTPUT = WORKSPACE / 'Work/Taplio Research/planning-and-analysis/evidence/employer-proof'
SOURCE = WORKSPACE / 'Work/job-hunt/job-postings/current-postings.jsonl'
records = [json.loads(line) for line in SOURCE.open(encoding='utf-8-sig') if line.strip()]
core = [record for record in records if record['role_tier'] == 'core']
assert len(core) == 137, 'Source cohort changed; review classifications before rebuilding.'

# These are manual selections from retained role text, not keyword verdicts.
# Each tuple is (one-based source position, category, supporting literal substring,
#               required/preferred/encouraged/unspecified, interpretation).
selections = []
def select(position, category, text, strength='required', note=''):
    selections.append((position, category, text, strength, note))

for position, text in {
10:'One system you built, with enough detail that we can tell it was yours',
14:'Send your CV and a short note describing a HubSpot automation or LinkedIn campaign you built',
18:'Please provide your resume and a campaign case study',
34:'Send us your resume, links to things you have built and kept running',
47:'Send your CV and a short note on a CRM or integration project you are proud of',
91:'Send your CV and the role-specific examples listed here.',
107:'send us your CV with a short note on one system you built and how you knew it was working.',
118:"Send us your CV or LinkedIn profile and, most importantly, examples of something you've built",
121:"Alongside your CV, include a short note about one data or automation problem you've solved for a sales team and how you did it.",
131:'As part of your application, share your Clay tables:'
}.items():
    select(position,'application work material',text,note='Application wording requests material; this does not independently verify form fields or active hiring.')

for position, text in {
6:'you can show campaigns that booked meetings or drove signups, and explain why they worked',
20:"You've built and shipped real automations: scripts, agents, n8n/Make/Power Automate workflows. Show us",
22:'you can show us examples',
30:'You’ve built and shipped real things (an automation, scraper, data pipeline or internal tool) and can show them.',
34:'with something we can look at',
37:'demonstrate an automation or AI agent you built that is still running in production.',
54:'You have vibe coded something interesting. Show us what you’ve made!',
58:'you can show us examples',
62:"a walkthrough of a workflow or agent you've built",
65:"You've run outbound or growth experiments and can show what moved the number",
70:'can explain the commercial problem, what you built, and the results achieved.',
71:'You’ve vibe-coded something interesting. Show us what you’ve made!',
79:'with numbers to show it.',
81:'with examples of systems you’ve shipped.',
94:'If you have built something real, show us.',
109:'Show us; a GitHub link or demo beats a certification.',
110:'you can walk us through the code and why you built rather than bought',
111:'Evidence that your work created pipeline or revenue: show the baseline, timeframe, result, and your personal contribution.',
112:"You've shipped automations you can walk us through.",
120:'You should be comfortable demonstrating actual workflows, integrations and AI agents you have built',
125:'you can show what you built and what it changed.',
137:"You've architected and shipped a real system end to end, whether product, internal tooling, or infrastructure, and can explain the design choices behind it."
}.items():
    select(position,'show or explain prior work',text,note='Qualification or interview expectation; not automatically a required application attachment.')

for position, text in {
9:'candidates are encouraged to share a repo, portfolio, or short demo.',
17:"If you've built cool things with Claude, or other AI tools, we'd love to see them.",
121:"Links to anything you've built (repos, Clay tables, dashboards, write-ups) are welcome.",
123:'Feel free to include a campaign or workflow you’re proud of.'
}.items():
    select(position,'encouraged work material',text,'encouraged','Invitation, not a compulsory attachment.')

for position,text,strength in [
(6,'You already share your work publicly and have an audience that follows it','required'),
(19,'A public track record: a newsletter, a built-in-public account, or a growth project you can show us.','preferred'),
(63,'The best way to stand out is to write about something you’ve built with Roboflow or contribute to one of our open source projects','encouraged'),
(94,'Side projects, open-source tools, public write-ups or a GitHub that shows you build for fun.','preferred'),
(98,'A side project, newsletter, or LinkedIn presence that shows you can create demand','preferred')]:
    select(position,'public work or publishing',text,strength,'Public work is one route or option in this wording; optional alternatives do not mean posting is compulsory.')

for position,text in {
2:"You've built GTM systems from scratch and operated them against real pipeline or revenue targets",
9:'Hands-on experience shipping LLM-based applications or automations to production users.',
10:'You have built GTM systems that run in production',
12:'Proven experience building and scaling production systems',
22:'You have built automations and AI agents that a sales team used every day',
50:'AI workflows or automations you built that people still use',
51:'Hands-on experience building with LLMs and AI agents in production',
58:'You have built automations or AI agents that a sales team used every day',
59:'Experience running AI workflows or agents in production',
65:"You've shipped internal tools people rely on every day, not just demos.",
68:"You've built systems that sales teams actually use.",
70:"You've shipped systems that improved",
77:'we care that you’ve built for real people and improved what you built from their feedback.',
79:'Hands-on experience building production workflows',
80:'Hands-on Clay experience in a production environment',
83:"You've built LLM-powered applications or agents that real users rely on.",
91:'production workflows you have personally built and maintained.',
94:'You have shipped AI systems GTM teams use daily.',
95:'shipped quickly and improved them with real users.',
96:"You've shipped integrations, automations or agents that real users depend on",
101:'Hands-on experience building and running AI-powered workflows or agents in production',
106:'a track record of builds that are still active and relied upon today.',
107:'at least one system you designed, built, kept running after launch and improved based on what the data showed.',
108:'production systems that real teams use daily.',
110:'that ran unattended and replaced manual work',
120:'Strong hands on experience building and deploying GTM automation systems in production.',
124:'4 to 6 years delivering production software with measurable commercial impact',
126:'you have shipped real automations, agents and internal apps that a sales or marketing team actually used',
127:'1+ years of hands-on experience building and operating production LLM-powered agents',
129:"You've shipped internal AI tools that a team actually adopted"
}.items():
    select(position,'deployed or used prior work',text,note='Operational experience or real-user qualification. Does not imply a portfolio submission requirement.')
# Curly apostrophe/capitalization variants are matched below without changing stored quote.
for position,text in {
30:'Technical take-home challenge (~8–10h, 7 days to submit)',
63:'Technical Assessment',
68:'A short take-home based on real work',
98:'a 3-hour work sample you do on your own time',
107:'The practical assignment with a review call',
115:'45 min case study discussion',
118:'Practical task (up to 4 hours)',
131:"For shortlisted candidates, we'll do a paid build challenge"
}.items():
    select(position,'hiring exercise',text,note='Hiring-stage assessment or case discussion, not automatically a prior-work submission. Whether new work is assigned and assistance permissions remain unverified.')

# Known explicit exclusions from the accepted employment scope. Mixed options stay visible.
employment_exclusions = {57:'Explicit freelance role and three-month freelance agreement.',75:'Retained text identifies full-time contractor, not accepted full-time employment.',131:'Explicit fixed-term contract; retain as context, not a target.'}
by_position = {}
for position,category,literal,strength,note in selections:
    text = core[position-1].get('description','')
    start = text.lower().find(literal.lower())
    if start < 0:
        # Match typographic apostrophes while preserving exact source text and offsets.
        start = text.replace('’',"'").lower().find(literal.replace('’',"'").lower())
    assert start >= 0,(position,core[position-1]['company'],literal)
    end = start + len(literal)
    # Retain the full source line for context, plus the precise matched span.
    line_start = text.rfind('\n',0,start)+1
    line_end = text.find('\n',end)
    if line_end < 0: line_end = len(text)
    quote = text[line_start:line_end].strip()
    quote_start = text.find(quote,line_start)
    by_position.setdefault(position,[]).append({'category':category,'strength':strength,'quote':quote,'start':quote_start,'end':quote_start+len(quote),'matched_span':text[start:end],'interpretation':note,'evidence_level':'observed in retained posting; employer wording; not live-verified'})

OUTPUT.mkdir(parents=True,exist_ok=True)
classified=[]
for position,record in enumerate(core,1):
    text=record.get('description','')
    entries=by_position.get(position,[])
    employer=record.get('company_key') or record['company'].casefold()
    grouped='imago' if employer=='imagostockpeople' else employer
    classified.append({'id':record['posting_id'],'company':record['company'],'title':record['title'],'employer_key':employer,'provisional_employer_group':grouped,'employer_group_note':'IMAGO and imago stock & people grouped provisionally using shared IMAGO role wording; role identities remain separate.' if grouped=='imago' else '', 'source':{'path':str(SOURCE.relative_to(WORKSPACE)),'apply_url':record.get('apply_url'),'description_source':record.get('description_source'),'checked_date_basis':record.get('research_correction_checked') or record.get('description_review'),'first_seen':record.get('first_seen'),'completeness':record.get('description_completeness'),'description_sha256':hashlib.sha256(text.encode()).hexdigest() if text else None},'text_status':'retained text available' if text.strip() else 'missing retained description','employment_scope':'excluded contract or freelance' if position in employment_exclusions else 'not excluded by this bounded employment screen; full eligibility unverified','employment_scope_reason':employment_exclusions.get(position,''),'classification_status':'source-backed category present' if entries else 'no category identified in screened retained text' if text.strip() else 'unknown; no retained text','evidence':entries,'review_method':'Whole retained text searched with broad proof/experience/application patterns; matching source passages and relevant context manually adjudicated by Codex. No independent full second coding pass.'})

main_categories=['application work material','show or explain prior work','encouraged work material','public work or publishing','deployed or used prior work','hiring exercise']
proof_categories=set(main_categories[:4])
def summarize(cohort):
    available=[record for record in cohort if record['text_status']=='retained text available']
    result={'roles':len(cohort),'roles_with_text':len(available),'employer_keys_with_text':len({r['employer_key'] for r in available}),'provisional_employer_groups_with_text':len({r['provisional_employer_group'] for r in available}),'missing_descriptions':len(cohort)-len(available),'categories':{}}
    for category in main_categories:
        positive=[r for r in available if any(e['category']==category for e in r['evidence'])]
        result['categories'][category]={'roles':len(positive),'employer_keys':len({r['employer_key'] for r in positive}),'provisional_employer_groups':len({r['provisional_employer_group'] for r in positive})}
    positive=[r for r in available if any(e['category'] in proof_categories for e in r['evidence'])]
    result['any_show_share_or_public_work']={'roles':len(positive),'employer_keys':len({r['employer_key'] for r in positive}),'provisional_employer_groups':len({r['provisional_employer_group'] for r in positive})}
    return result
summary={'source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),'main_cohort':'Canonical core-role labels, including known excluded employment retained as context. Not all accepted title families.','all_core':summarize(classified),'excluding_known_contract_or_freelance':summarize([r for r in classified if not r['employment_scope'].startswith('excluded')]),'limits':['Historical retained extracts; source completeness and live hiring unverified.','No-ask coding is not evidence that the employer does not value proof.','Provisional employer alias grouping shown separately from retained employer keys.','Accepted related title families have no canonical description text in the current source; not silently counted as negative.','Categories overlap; do not add category totals.','Manual source-passage adjudication; no full independent second pass.']}
with (OUTPUT/'role-evidence.jsonl').open('w') as handle:
    for record in classified:handle.write(json.dumps(record,ensure_ascii=False)+'\n')
(OUTPUT/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False,indent=2))
