import json, glob, re, collections, pathlib
D = pathlib.Path(__file__).resolve().parent
EM, EN = chr(8212), chr(8211)
nd = lambda s: s.replace(EM, ', ').replace(EN, '-')
cl = lambda s: nd(str(s or 'unknown')).replace('|', '/').replace('\n', ' ').strip()
leads, posts, com = {}, {}, {}
for f in sorted(glob.glob(str(D/'raw/v1-leads-*.json'))):
    for x in json.load(open(f))['data']: leads.setdefault(x['username'], x)
for f in glob.glob(str(D.parents[2]/'Work/job-hunt/hiring-demand/raw/taplio-author-*.json')) + glob.glob(str(D/'raw/v1-inspirations-*.json')):
    for p in json.load(open(f)).get('data') or []: posts[p['url'].split('activity:')[-1].strip('/')] = p
for f in glob.glob(str(D/'raw/v1-engagement-*.json')):
    for c in json.load(open(f)).get('data') or []: com[c['comment_urn']] = c
calls = [json.loads(l) for l in open(D/'calls.jsonl')]
sel = lambda e: [r for r in calls if r['endpoint'] == e]
L, I, C = sel('/v1/leads'), sel('/v1/inspirations'), sel('/v1/engagement/comments')
drop = {'kalpanagutha','rafaelribfreitas','sukiehanna','antoine-blitz-5581b7373','rakeshkumarsenthilnathan','rodrigo-rovaron-97a97741','michaelpeeler','jinkangroche','jamison-clouthier-49235511','sean-chighizola'}
R, F, E, H = 'Recruiters', 'Founders of small firms and fractional operators', 'People with GTM Engineering in their title', 'Heads of GTM, Revenue Operations and related'
why = {R: 'Recruits for GTM roles', F: 'Small firm or practice found by a GTM search; may hire help', E: 'Title shows GTM Engineering lead or manager work', H: 'Leads a function that can take on GTM Engineers'}
def group(x):
    t = (x.get('job_title') or '').lower()
    if 'recruiter' in t: return R
    if re.search(r'founder|ceo|fraction', t) and (x.get('company_size') or 0) <= 50: return F
    return E if 'engineer' in t else H
def link(i):
    return posts[i]['url'] if i in posts else f'https://www.linkedin.com/feed/update/urn:li:activity:{i}/'
hiring = {'skhanna3': f"yes, [post]({link('7416912383111049216')})", 'nicolasdruelle': f"yes, [post]({link('7444488673208913920')})", 'shrchauhan': 'unknown (headline says hiring, no post seen)'}
o = []
a = o.append
shown = {u: x for u, x in leads.items() if u not in drop}
a(f"""# Taplio final pull, 11 December 2026

## Main points

- Posts that show hiring: Vanta (new GTM Engineering team), The Revenue Architects (EU citizen required), The Workflow Company (part time first), Clay (company hiring posts) and the recruiter Noëmie Jacquemin (several roles).
- Asked of candidates: explain your work simply, show real shipped work with the problem and the result, keep application videos short, be able to build with code as well as tools. One recruiter says certificates are not what clients ask for.
- Pay figures in posts are the poster's own claims, not a market measurement.

## What was pulled

| Source | Calls | Returned | Failed calls |
| --- | --- | --- | --- |""")
for name, r in (('People search', L), ('Posts by author', I), ('Comments on posts', C)):
    a(f"| {name} | {len(r)} | {sum(x['results'] for x in r)} | {sum(x['status'] != 200 for x in r)} |")
a(f"""
- {len(leads)} different people returned; {len(shown)} listed below. The rest were off target (another meaning of GTM, general engineering or sales).
- Comments: {len(com)} different comments from {len({c['commenter']['linkedin_url'] for c in com.values()})} commenters on {len({c['post_urn'] for c in com.values()})} posts.
- Files: raw/ (every response), calls.jsonl, progress.json, and the scripts call.py, posts.py, comments.py, readme.py.

## People

Hiring authority is unknown unless the last column says a post shows it. Title and company come from Taplio and may be out of date.""")
head = '| Name | Title | Company | Country | LinkedIn | Why relevant | Hiring shown |\n| --- | --- | --- | --- | --- | --- | --- |'
for g in (E, H, F, R):
    a(f'\n### {g}\n\n{head}')
    for u, x in shown.items():
        if group(x) == g:
            a('| ' + ' | '.join([cl(x.get('name')), cl(x.get('job_title')), cl(x.get('company_name')), cl(x.get('country')), f"[profile]({x.get('profile_url')})", why[g], hiring.get(u, 'unknown')]) + ' |')
a(f"""
### People found through posts, not through the people search

| Name | Role as shown in posts | Post | Hiring shown |
| --- | --- | --- | --- |
| Noëmie Jacquemin | Recruiter for GTM roles | [post]({link('7437465403058196480')}) | yes |
| Joe Rhew | Hiring for The Workflow Company | [post]({link('7435671146634682368')}) | yes |
| Varun Anand | Co-founder of Clay | [post]({link('7452354947792433152')}) | yes, company wide |

## What the posts ask of candidates

| Ask | Who and when | Post |
| --- | --- | --- |""")
for t, w, i in [
 ('Ex-founder or artificial intelligence engineer keen on marketing and sales; code and no-code tools such as n8n and Clay; works with sales leaders across revenue operations, business systems and data engineering', 'Shashank Khanna, Vanta, 13 January 2026', '7416912383111049216'),
 ('Likes programming interfaces, automation and artificial intelligence; small team, high ownership, very technical; EU citizen', 'Nico Druelle, 30 March 2026', '7444488673208913920'),
 ('Business judgement and production grade technical skill (the post names three overlapping areas; the third was not reviewed)', 'Joe Rhew, 6 March 2026', '7435671146634682368'),
 ('Design outbound systems, own enrichment and automation, connect tools, write strong copy; real delivery rather than certificates', 'Noëmie Jacquemin, 18 February 2026', '7429871783924715522'),
 ('Explain problems and decisions simply', 'Noëmie Jacquemin, 21 April 2026', '7452328397143224320'),
 ('Application video of 2 to 4 minutes, with one or two real projects', 'Noëmie Jacquemin, 24 February 2026', '7432052067835219968'),
 ('Follow the video instructions; walk through one case: problem, what was built, why, what changed', 'Noëmie Jacquemin, 8 January 2026', '7415020199336112128'),
 ('What did you build, what revenue did it affect, can you own a system end to end', 'Noëmie Jacquemin, 27 February 2026', '7433135588184338432'),
 ('Predictable pipeline, systems that do not break, trusted data, understanding of the whole sales cycle', 'Noëmie Jacquemin, 6 January 2026', '7414289673591771136'),
 ('Agency role (client campaigns) and software company role (internal data and customer systems) differ', 'Noëmie Jacquemin, 25 March 2026', '7442556998606446592')]:
    a(f'| {t} | {w} | [post]({link(i)}) |')
a('\n## What commenters say\n\nEach quote is one or more whole sentences as written (long ones cut with "..."). Commenters are not checked; some sell services.')
for title, keys in [
 ('Hiring and applying', ['As a hiring manager for dev teams', 'we had applications with Looms', 'real gap isn', 'technical-to-business translation gap', 'never had anyone care about certs', 'job description recently that required HubSpot', 'need both to be stellar', 'failure mode is hiring a unicorn', 'Building in public while learning', 'folks are going to quit', 'Same title, totally different day', 'a lot of the confusion comes down']),
 ('GTM system problems', ['debug the entire pipeline', 'need clean metal', 'contradictory lifecycle definitions', 'keeps running like nothing', 'data scattered across dozens of tools', 'clean data becomes someone else', 'learning to say no', 'Phase 1 is always context mapping'])]:
    a(f'\n### {title}\n')
    for k in keys:
        hit = next((c for c in com.values() if k.lower() in c['text'].lower()), None)
        if not hit: print('no quote', k); continue
        parts = re.split(r'(?<=[.!?])\s+|\n+', hit['text'])
        s = next((s for s in parts if k.lower() in s.lower()), None) or ' '.join(parts)
        if len(s) > 260: s = s[:260].rsplit(' ', 1)[0] + ' ...'
        a(f'- "{nd(s)}" {cl(hit["commenter"]["name"])} ([post]({link(hit["post_urn"].split(":")[-1])}))')
a('\n## What failed and limits\n')
for r in calls:
    if r['status'] != 200: a(f"- One comments call returned {r['status']} (server time limit) for {r['params'][0][1]}; not retried.")
a("""- The requested folder Work/job-hunt/hiring-demand/taplio-final/ was blocked by the workspace worker guard, so everything is in .machine/Building/taplio-final/ and needs moving.
- Most people searched returned no posts. Taplio holds only some posts, and post text can be cut short.
- Comments are top level only; replies were not returned. No daily limit or plan error appeared on comments.
- The people search with free text sometimes matched the wrong meaning of GTM.
- Quotes and post asks were chosen by keyword search and reading parts of the text, not by reading every comment.

## What remains after 05:30 India time on 12 December, the day the trial ends

- People: today's 100 returned leads are used; 100 more after the reset. Next: further pages of the GTM recruiter, GTM Engineering Manager and Head of GTM Engineering searches.
- Posts: 48 of 50 calls used today; a fresh 50 after the reset. Not yet searched: the listed people without a post call, mainly recruiters and agency founders.
- Comments: more posts can be pulled; no limit seen.""")
text = nd('\n'.join(o)) + '\n'
(D/'README.md').write_text(text)
use = collections.defaultdict(lambda: collections.defaultdict(lambda: {'calls': 0, 'returned': 0, 'failed': 0}))
for r in calls:
    u = use[r['utc'][:10]][r['endpoint']]; u['calls'] += 1; u['returned'] += r['results']; u['failed'] += r['status'] != 200
(D/'progress.json').write_text(json.dumps({'done': ['leads', 'posts', 'comments', 'README'], 'remaining': ['next day leads and posts after 00:00 UTC', 'move folder to Work/job-hunt/hiring-demand/taplio-final/'], 'allowance_used': use, 'next_action': 'after 00:00 UTC: python3 -I call.py /v1/leads ... and posts.py <handles>'}, indent=1))
for r in (L, I, C): print(len(r), sum(x['results'] for x in r), sum(x['status'] != 200 for x in r))
print(len(com), len(shown), {g: sum(group(x) == g for x in shown.values()) for g in (E, H, F, R)}, text.count('\n- "'))
