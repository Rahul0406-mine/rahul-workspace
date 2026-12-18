import json,glob,re
seen={}
for f in glob.glob('/home/rahulk/Work/Workspace/Work/job-hunt/hiring-demand/raw/taplio-author-*.json')+glob.glob('raw/v1-inspirations-*.json'):
    for p in json.load(open(f)).get('data') or []: seen[p['url']]=p
got={json.loads(l)['params'][0][1] for l in open('calls.jsonl') if 'comments' in l}
for u,p in sorted(seen.items(),key=lambda x:-(x[1]['metrics'].get('comments') or 0)):
    c=p['content'] or ''
    if u not in got and (p['metrics'].get('comments') or 0)>=5 and re.search(r'broken|mess|problem|fail|CRM|data quality|enrich|attribution|routing|GTM Engineer',c,re.I):
        print(p['metrics']['comments'],p['author']['name'][:12],u.split('activity:')[-1].strip('/'),c.replace('\n',' ')[:90])
