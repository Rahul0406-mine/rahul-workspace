import json,re,collections,statistics,os
W='/home/claude/work'; O=W+'/final_brand'
D=json.load(open(W+'/all2_brand.json')); L1=[d for d in json.load(open(W+'/all2.json')) if d['kind']=='long']
FIXED=open('/mnt/project-files/creator-studio/emotion-analysis/tag-system-v1.md').read()
FIXED=FIXED[FIXED.index('## FIXED'):FIXED.index('## 1. What counts')].strip()
esc=lambda s:s.replace('|','\\|')
def secs(ts):
    p=[int(x) for x in ts.split(':')]; return p[-1]+60*p[-2]+(3600*p[-3] if len(p)>2 else 0)
def seqs(rows,n,key):
    for i in range(len(rows)-n+1):
        t=tuple(key(r) for r in rows[i:i+n])
        if len(set(t))>1: yield t,i
def prof(G):
    R=[r for d in G for r in d['rows']]; n=len(R)
    per=lambda c:{k:round(100*v/n,1) for k,v in c.most_common()}
    sh=sum(sum(1 for a,b in zip(d['rows'],d['rows'][1:]) if a['st']!=b['st'] or a['fe']!=b['fe']) for d in G)
    mt=collections.Counter(r['mt'] for r in R); ft=collections.Counter(r['ft'] for r in R)
    return dict(scripts=len(G),lines=n,lines_per_script=round(n/len(G),1),mean_int=round(statistics.mean(r['it'] for r in R),2),
        int3=round(100*sum(r['it']==3 for r in R)/n,1),shifts_per100=round(100*sh/n,1),
        contra_per100=round(100*(mt['Disagree']+mt['Doubt']+mt['Reverse']+ft['Contrast'])/n,1),agree_per100=round(100*mt['Agree']/n,1),
        statements_per100=round(100*(ft['Claim']+ft['Proof']+ft['Payoff'])/n,1),
        move=per(mt),func=per(ft),stance=per(collections.Counter(r['st'] for r in R)),feel=per(collections.Counter(r['fe'] for r in R)),
        dev=per(collections.Counter(x for r in R for x in r['dev'])),devs_per_line=round(sum(len(r['dev']) for r in R)/n,2))
PB,PL=prof(D),prof(L1)
# openings
md=['# Personal-brand set: openings (lines tagged Hook in the first 60 seconds)','',FIXED,'']
lh=collections.Counter(); opens=[]
for d in D:
    hs=[r for r in d['rows'] if r['ft']=='Hook' and secs(r['ts'])<60]
    for r in hs: lh[r['fs']]+=1
    opens.append((d,hs))
    md.append(f"## {d['creator']}: {d['title']} (`{d['id']}`)"); md.append('')
    md+= [f"- \"{r['line']}\" [{r['fs']}; devices: {', '.join(r['dev']) or 'none'}; viewer likely {r['fe']}]" for r in hs] or ['- No line tagged Hook in the first 60 seconds. First line: "'+d['rows'][0]['line']+'"']
    md.append('')
md.append('Hook types across all opening lines: '+', '.join(f'{a} {b}' for a,b in lh.most_common()))
open(O+'/openings.md','w').write('\n'.join(md)+'\n')
# patterns
pat=collections.defaultdict(lambda:{'count':0,'scripts':set(),'creators':collections.Counter(),'ex':None})
for d in D:
    for n in (3,4):
        for t,i in seqs(d['rows'],n,lambda r:r['ft']):
            p=pat[t]; p['count']+=1; p['scripts'].add(d['id']); p['creators'][d['creator']]+=1
            if p['ex'] is None: p['ex']=(d['creator'],d['id'],[r['line'] for r in d['rows'][i:i+n]])
fp=sorted([(k,v) for k,v in pat.items() if len(v['scripts'])>=4],key=lambda x:(-len(x[1]['scripts']),-x[1]['count']))
TURN={'Disagree','Doubt','Reverse','Pivot','Escalate','Answer','Callback'}
tp=collections.defaultdict(lambda:[0,set()])
for d in D:
    for r in d['rows']:
        if r['mt'] in TURN or r['ft'] in ('Re-hook','Contrast','Payoff'):
            w=re.findall(r"[a-z']+",r['line'].lower())
            for k in (2,3,4):
                if len(w)>=k: x=tp[' '.join(w[:k])]; x[0]+=1; x[1].add(d['creator'])
STOP={'and','so','i','the','it','this','you','a','we','but','now','and the','so i','and i','it s','this is','i m','and then','so you','and it','that s','you can','so we','if you'}
tps=sorted([(k,v) for k,v in tp.items() if v[0]>=15 and len(v[1])>=4 and k not in STOP],key=lambda x:-x[1][0])
keep=[(k,v) for k,v in tps if not any(k2.startswith(k+' ') and v2[0]>=0.8*v[0] for k2,v2 in tps)]
md=['# Personal-brand set: retention patterns','',FIXED,'',f"{PB['lines']} tagged lines in {PB['scripts']} videos from 8 creators.",'','## Function runs (3 and 4 lines, in 4+ videos)','','| Pattern | Times | Videos | Creators | Example |','|---|---|---|---|---|']
top=[]
for k,v in fp[:30]:
    top.append((' → '.join(k),v['count'],len(v['scripts'])))
    md.append(f"| {' → '.join(k)} | {v['count']} | {len(v['scripts'])} | {', '.join(f'{a} {b}' for a,b in v['creators'].most_common(4))} | {v['ex'][0]} `{v['ex'][1]}`: {esc(' / '.join(x[:60] for x in v['ex'][2]))} |")
md+=['','## Words at the start of turning lines (15+ times, 4+ creators)','','| Phrase | Times | Creators |','|---|---|---|']
turns=[]
for k,v in keep[:30]:
    turns.append((k,v[0],len(v[1]))); md.append(f"| \"{k}\" | {v[0]} | {len(v[1])} |")
md+=['','## Retention devices (% of lines)','',', '.join(f'{a} {b}' for a,b in PB['dev'].items())]
open(O+'/retention-patterns.md','w').write('\n'.join(md)+'\n')
# comparison
md=['# Personal-brand set against the creator long-form set','',FIXED,'',f"Personal-brand: {PB['scripts']} videos, {PB['lines']} lines. Creator long form (first run): {PL['scripts']} videos, {PL['lines']} lines. Shares are % of lines.",'','| Measure | Personal brand | Creator long form |','|---|---|---|']
for k,lab in [('lines_per_script','Lines per video'),('mean_int','Mean intensity (1-3)'),('int3','% lines at intensity 3'),('shifts_per100','Emotion shifts per 100 lines'),('contra_per100','Contradictions per 100 lines'),('agree_per100','Agree lines per 100 lines'),('statements_per100','Statements per 100 lines'),('devs_per_line','Retention devices per line')]:
    md.append(f"| {lab} | {PB[k]} | {PL[k]} |")
for k,lab in [('func','Function'),('move','Move'),('stance','Creator stance'),('feel','Viewer feeling'),('dev','Retention device')]:
    keys=list(dict.fromkeys(list(PB[k])+list(PL[k])))
    md+=['',f'## {lab}','','| Value | Personal brand % | Creator long % | Difference |','|---|---|---|---|']
    for x in sorted(keys,key=lambda x:-(PB[k].get(x,0)+PL[k].get(x,0))): md.append(f"| {x} | {PB[k].get(x,0)} | {PL[k].get(x,0)} | {PB[k].get(x,0)-PL[k].get(x,0):+.1f} |")
open(O+'/personal-brand-vs-creator-long.md','w').write('\n'.join(md)+'\n')
# other notes
oth=[(d,r) for d in D for r in d['rows'] if 'other' in (r['mt'],r['ft'],r['st'],r['fe'])]
md=['# Personal-brand set: other notes and flagged lines','',FIXED,'',f'## Lines tagged `other` ({len(oth)})','']+[f"- {d['creator']} `{d['id']}` line {r['n']}: \"{r['line']}\" — {r['note']}" for d,r in oth]
md+=['','## Tag gaps the taggers flagged (for Rahul to decide; not added as tags)','',
 '- **Interview format, host asks the guest a question:** no Function sub-tag. Tagged `other` in Matt Gray part 1 (15 lines); other chunks forced these into Setup or Viewer voice.',
 '- **Listener backchannels** ("Mhm", "Yeah", "Right"): no Function sub-tag. Tagged `other` in Chris Do part 3 (26 lines); elsewhere `Agree:confirm` + `Aside:demo reaction`. This inflates Agree counts in the two interviews.',
 '- **Like, hype button, Super Thanks CTAs:** still no sub-tag (same gap as the first run).',
 '- **Two-option comparison** (full-time vs contractor, Caleb Ralston): forced into `Contrast:them vs us`.',
 '- **"Stick with me" re-hook:** closest fit `Re-hook:tease ahead`.',
 '- **Playback of the creator\'s own reels or AI-made videos inside a course** (Albert Olgaard): tagged `Proof:demo` with the in-reel function in the note.',
 '- **Non-speech lines** ("[clears throat]") and filler ("Okay?", "Right?", very common in Caleb Ralston): kept because every line had to be tagged; filler-only lines are mostly `Aside:self-talk or meta`.',
 '- One row had a Hook sub-tag ("story drop-in") in the device column (Diandra Escobar `vXNrzWe5cNI` line 31); removed in the merge.',
 '','## All tagger notes, by video','']
for d in D:
    ns=[(r['n'],r['note']) for r in d['rows'] if r['note'] not in ('-','')]
    if ns: md+= [f"### {d['creator']} `{d['id']}` ({len(ns)})",'']+[f"- {n}: {t}" for n,t in ns]+['']
open(O+'/other-notes.md','w').write('\n'.join(md)+'\n')
json.dump(dict(patterns=top,turns=turns,pb=PB,pl=PL,lh=lh.most_common(),other=len(oth)),open(W+'/agg_brand.json','w'),indent=1)
print('other',len(oth)); print(top[:8]); print(turns[:12])
for k in ['mean_int','int3','shifts_per100','contra_per100','agree_per100','statements_per100','devs_per_line']: print(k,PB[k],PL[k])
print('func',list(PB['func'].items())[:10]); print('feel',list(PB['feel'].items())[:8]); print('stance',list(PB['stance'].items())[:8]); print(lh.most_common())
