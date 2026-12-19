import json,re,collections,statistics,os
W='/home/claude/work'; O=W+'/final'
D=json.load(open(W+'/all2.json'))
FIXED=open('/mnt/project-files/creator-studio/emotion-analysis/tag-system-v1.md').read()
FIXED=FIXED[FIXED.index('## FIXED'):FIXED.index('## 1. What counts')].strip()
esc=lambda s:s.replace('|','\\|')
S=[d for d in D if d['kind']=='short']; L=[d for d in D if d['kind']=='long']
def secs(ts):
    p=[int(x) for x in ts.split(':')]; return p[-1]+60*p[-2]+(3600*p[-3] if len(p)>2 else 0)
# ---------- hooks
hk=collections.defaultdict(list)
for d in S:
    rows=d['rows']; h=[r for r in rows[:3] if r['ft']=='Hook']
    first=h[0] if h else rows[0]
    key=first['fs'] if first['ft']=='Hook' else f"no hook tag ({first['ft']}:{first['fs']})"
    hk[key].append((d,h or [rows[0]]))
md=['# Short-form hooks, grouped by hook type','',FIXED,'',f"Every one of the {len(S)} shorts. The group is the hook sub-tag of the first hook line; all hook lines (up to the first 3 lines) are quoted. Viewer feeling is a hypothesis.",'']
for key,items in sorted(hk.items(),key=lambda x:-len(x[1])):
    md+= [f"## {key} ({len(items)})",'']
    for d,hs in items:
        q=' / '.join(f"\"{r['line']}\"" for r in hs)
        last=hs[-1]
        md.append(f"- **{d['creator']}** `{d['id']}`: {q} — devices: {', '.join(sorted({x for r in hs for x in r['dev']})) or 'none'}; viewer likely {', '.join(dict.fromkeys(r['fe'] for r in hs))}")
    md.append('')
md+=['## Long-form openings (lines tagged Hook in the first 60 seconds)','']
lh=collections.Counter()
for d in L:
    hs=[r for r in d['rows'] if r['ft']=='Hook' and secs(r['ts'])<60]
    for r in hs: lh[r['fs']]+=1
    if hs: md.append(f"- **{d['creator']}** `{d['id']}` ({d['title']}): "+' / '.join(f"\"{r['line']}\" [{r['fs']}]" for r in hs[:4])+(f" (+{len(hs)-4} more)" if len(hs)>4 else ''))
md+=['','Long-form hook types, all hook lines: '+', '.join(f"{a} {b}" for a,b in lh.most_common())]
open(O+'/hooks.md','w').write('\n'.join(md)+'\n')
hook_summary=[(k,len(v)) for k,v in sorted(hk.items(),key=lambda x:-len(x[1]))]
# ---------- retention patterns
def seqs(rows,n,key):
    out=[]
    for i in range(len(rows)-n+1):
        w=rows[i:i+n]; t=tuple(key(r) for r in w)
        if len(set(t))==1: continue
        out.append((t,i))
    return out
pat=collections.defaultdict(lambda:{'count':0,'scripts':set(),'creators':collections.Counter(),'ex':None,'kinds':collections.Counter()})
for d in D:
    rows=d['rows']
    for n in (3,4):
        for t,i in seqs(rows,n,lambda r:r['ft']):
            p=pat[('F',)+t]; p['count']+=1; p['scripts'].add(d['id']); p['creators'][d['creator']]+=1; p['kinds'][d['kind']]+=1
            if p['ex'] is None or (d['kind']=='short' and p['ex'][0]=='long'): p['ex']=(d['kind'],d['creator'],d['id'],[r['line'] for r in rows[i:i+n]])
        for t,i in seqs(rows,n,lambda r:f"{r['mt']}+{r['ft']}"):
            if n==4: continue
            p=pat[('MF',)+t]; p['count']+=1; p['scripts'].add(d['id']); p['creators'][d['creator']]+=1; p['kinds'][d['kind']]+=1
            if p['ex'] is None or (d['kind']=='short' and p['ex'][0]=='long'): p['ex']=(d['kind'],d['creator'],d['id'],[r['line'] for r in rows[i:i+n]])
# short-specific skeletons: function sequence of whole short compressed
def compress(seq):
    out=[]
    for x in seq:
        if not out or out[-1]!=x: out.append(x)
    return out
skel=collections.Counter(); skel_ex={}
for d in S:
    MAIN=['Hook','Problem','Solution','Teach','Proof','Contrast','Payoff','CTA']
    c=[]
    for r in d['rows']:
        if r['ft'] in MAIN and r['ft'] not in c: c.append(r['ft'])
    k=' → '.join(c); skel[k]+=1; skel_ex.setdefault(k,[]).append(f"{d['creator']} {d['id']}")
# ends
ends=collections.Counter(compress([r['ft'] for r in d['rows']])[-1] for d in S)
cta=collections.Counter(r['fs'] for d in S for r in d['rows'] if r['ft']=='CTA')
# turn phrases
TURN={'Disagree','Doubt','Reverse','Pivot','Escalate','Answer','Callback'}
tp=collections.defaultdict(lambda:[0,set(),collections.Counter()])
def opener(line,k):
    w=re.findall(r"[a-z']+",line.lower())
    return ' '.join(w[:k]) if len(w)>=k else None
for d in D:
    for r in d['rows']:
        if r['mt'] in TURN or r['ft'] in ('Re-hook','Contrast','Payoff'):
            for k in (2,3,4):
                o=opener(r['line'],k)
                if o: x=tp[o]; x[0]+=1; x[1].add(d['creator']); x[2][r['mt'] if r['mt'] in TURN else r['ft']]+=1
STOP={'and','so','i','the','it','this','you','a','we','but','now','and the','so i','and i','it s','this is','i m','and then','so you','and it','that s','you can','so we','if you'}
tps=[(k,v) for k,v in tp.items() if v[0]>=8 and k not in STOP and len(v[1])>=3]
# drop phrases that are prefixes of a longer phrase with nearly the same count
tps=sorted(tps,key=lambda x:-x[1][0])
keep=[]
for k,v in tps:
    if any(k2.startswith(k+' ') and v2[0]>=0.8*v[0] for k2,v2 in tps): continue
    keep.append((k,v))
dev=collections.Counter(x for d in D for r in d['rows'] for x in r['dev'])
devc=collections.defaultdict(collections.Counter)
for d in D:
    for r in d['rows']:
        for x in r['dev']: devc[d['creator']][x]+=1
md=['# Retention patterns across all scripts','',FIXED,'',f"Built from {sum(len(d['rows']) for d in D)} tagged lines in {len(S)} shorts and {len(L)} long videos. A pattern is a run of consecutive lines; runs where every line has the same tag are left out.",'',
    '## Function sequences (3 and 4 lines)','','| Pattern | Times | Scripts | Shorts / long | Creators | Example |','|---|---|---|---|---|---|']
fp=[(k,v) for k,v in pat.items() if k[0]=='F' and len(v['scripts'])>=4]
fp.sort(key=lambda x:(-len(x[1]['scripts']),-x[1]['count']))
top_patterns=[]
for k,v in fp[:30]:
    ex=v['ex']; top_patterns.append((' → '.join(k[1:]),v['count'],len(v['scripts']),dict(v['kinds'])))
    md.append(f"| {' → '.join(k[1:])} | {v['count']} | {len(v['scripts'])} | {v['kinds']['short']} / {v['kinds']['long']} | {', '.join(f'{a} {b}' for a,b in v['creators'].most_common(4))} | {ex[1]} `{ex[2]}`: {esc(' / '.join(x[:70] for x in ex[3]))} |")
md+=['','## Function sequences in shorts only (3 lines, in 3+ shorts)','','| Pattern | Times | Shorts | Creators | Example |','|---|---|---|---|---|']
spat=collections.defaultdict(lambda:[0,set(),collections.Counter(),None])
for d in S:
    for t,i in seqs(d['rows'],3,lambda r:r['ft']):
        x=spat[t]; x[0]+=1; x[1].add(d['id']); x[2][d['creator']]+=1
        if x[3] is None: x[3]=(d['creator'],d['id'],[r['line'] for r in d['rows'][i:i+3]])
short_patterns=[]
for t,x in sorted(spat.items(),key=lambda kv:(-len(kv[1][1]),-kv[1][0])):
    if len(x[1])<3: continue
    short_patterns.append((' → '.join(t),x[0],len(x[1])))
    md.append(f"| {' → '.join(t)} | {x[0]} | {len(x[1])} | {', '.join(f'{a} {b}' for a,b in x[2].most_common(4))} | {x[3][0]} `{x[3][1]}`: {esc(' / '.join(y[:70] for y in x[3][2]))} |")
md+=['','## Move + function sequences (3 lines)','','| Pattern | Times | Scripts | Creators | Example |','|---|---|---|---|---|']
mp=[(k,v) for k,v in pat.items() if k[0]=='MF' and len(v['scripts'])>=4 and not all(x.startswith('Continue+') for x in k[1:])]
mp.sort(key=lambda x:(-len(x[1]['scripts']),-x[1]['count']))
for k,v in mp[:25]:
    ex=v['ex']; md.append(f"| {' → '.join(k[1:])} | {v['count']} | {len(v['scripts'])} | {', '.join(f'{a} {b}' for a,b in v['creators'].most_common(3))} | {ex[1]} `{ex[2]}`: {esc(' / '.join(x[:60] for x in ex[3]))} |")
md+=['','## Whole-short skeletons (order in which the main functions first appear: Hook, Problem, Solution, Teach, Proof, Contrast, Payoff, CTA)','','| Skeleton | Shorts | Which |','|---|---|---|']
for k,v in skel.most_common():
    md.append(f"| {k} | {v} | {', '.join(skel_ex[k][:6])} |")
md+=['',f"How shorts end (last function): "+', '.join(f'{a} {b}' for a,b in ends.most_common()),f"CTA types in shorts: "+', '.join(f'{a} {b}' for a,b in cta.most_common()),
    '','## Words that recur at turns, re-hooks and payoffs','','Opening words of lines whose move is a turn (Disagree, Doubt, Reverse, Pivot, Escalate, Answer, Callback) or whose function is Re-hook, Contrast or Payoff. Shown when used 8+ times by 3+ creators.','','| Phrase | Times | Creators | Mostly at |','|---|---|---|---|']
turn_top=[]
for k,v in keep[:40]:
    turn_top.append((k,v[0],len(v[1])))
    md.append(f"| \"{k}\" | {v[0]} | {len(v[1])} ({', '.join(sorted(v[1]))}) | {', '.join(f'{a} {b}' for a,b in v[2].most_common(3))} |")
md+=['','## Retention devices','','All lines: '+', '.join(f'{a} {b}' for a,b in dev.most_common()),'','| Creator | Top devices |','|---|---|']
for cr,c in sorted(devc.items()): md.append(f"| {cr} | {', '.join(f'{a} {b}' for a,b in c.most_common(6))} |")
open(O+'/retention-patterns.md','w').write('\n'.join(md)+'\n')
# ---------- short vs long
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
PS,PL=prof(S),prof(L)
md=['# Short form vs long form','',FIXED,'',f"{PS['scripts']} shorts ({PS['lines']} lines) vs {PL['scripts']} long videos ({PL['lines']} lines). Shares are % of lines.",'',
    '| Measure | Shorts | Long form |','|---|---|---|']
for k,lab in [('lines_per_script','Lines per script'),('mean_int','Mean intensity (1-3)'),('int3','% lines at intensity 3'),('shifts_per100','Emotion shifts per 100 lines'),('contra_per100','Contradictions per 100 lines'),('agree_per100','Agree moves per 100 lines'),('statements_per100','Statements per 100 lines'),('devs_per_line','Retention devices per line')]:
    md.append(f"| {lab} | {PS[k]} | {PL[k]} |")
for k,lab in [('func','Function'),('move','Move'),('stance','Creator stance'),('feel','Viewer feeling'),('dev','Retention device (% of lines using it)')]:
    keys=list(dict.fromkeys(list(PS[k])+list(PL[k])))
    md+=['',f'## {lab}','','| Value | Shorts % | Long % | Difference |','|---|---|---|---|']
    for x in sorted(keys,key=lambda x:-(PS[k].get(x,0)+PL[k].get(x,0))):
        a,b=PS[k].get(x,0),PL[k].get(x,0); md.append(f"| {x} | {a} | {b} | {a-b:+.1f} |")
open(O+'/short-vs-long.md','w').write('\n'.join(md)+'\n')
# ---------- other notes
md=['# Other notes and flagged lines','',FIXED,'','## Lines tagged `other`','']
for d in D:
    for r in d['rows']:
        if 'other' in (r['mt'],r['ft'],r['st'],r['fe']): md.append(f"- {d['creator']} `{d['id']}` line {r['n']}: \"{r['line']}\" — {r['note']}")
md+=['','## Gaps the taggers flagged (for Rahul to decide; not added as tags)','',
 '- **CTA: like, hype button, notification bell, Super Thanks.** No sub-tag; taggers used CTA:subscribe or CTA:soft CTA (AI Labs, Andres Vidoza, Jordan Pulmano, Tim Yakubson).',
 '- **Transition lines** ("let\'s jump straight into", "let\'s get into it"): taggers used Aside:self-talk or meta, or Re-hook:tease ahead (Tim Yakubson, Jordan Pulmano).',
 '- **Tease of a future video** (not a later part of this one): tagged Re-hook:tease ahead or CTA:watch next video (Jordan Pulmano, Tim Yakubson, NetworkChuck).',
 '- **Signature ritual** (NetworkChuck coffee sip and coffee break, Vlogmas chocolate): split between Aside:tangent, Connect:care or values and Connect:sign-off. A Connect "ritual" sub-tag would make it consistent.',
 '- **Title drop opener** in shorts cut from a longer video (Greg Isenberg WMysexc35qg, MOhOTv1oG6o): no Hook sub-tag; tagged Solution:reveal.',
 '- **Closing verdict** ("So I love this idea" as the last line): the short-praise rule sent it to Aside; Payoff:conclusion may fit better.',
 '- **Guest and demo speakers** (interview clips, device or agent dialogue, crew members): tagged Proof:demo with the speaker in the note; there is no speaker column.',
 '- **Filler-only lines** ("Yeah.", "Okay.", "Um"): section 1 says they are not lines, but they were already split out, so they were tagged (mostly Aside:self-talk or meta; one as other). They slightly lower mean intensity in long form.',
 '- **"But" that adds a drawback to a solution:** some taggers used Disagree:correct, others Continue:add. This affects contradiction counts in long form a little.',
 '','## All tagger notes, by script','','Every non-empty note column entry (caption errors, two-things-in-one-line choices, speakers).','']
for d in D:
    ns=[(r['n'],r['note']) for r in d['rows'] if r['note'] not in ('-','')]
    if ns: md+= [f"### {d['creator']} `{d['id']}` ({len(ns)})",'']+[f"- {n}: {t}" for n,t in ns]+['']
open(O+'/other-notes.md','w').write('\n'.join(md)+'\n')
json.dump(dict(short_patterns=short_patterns,hooks=hook_summary,patterns=top_patterns,turns=turn_top,short=PS,long=PL,skeletons=skel.most_common(8),ends=ends.most_common(),cta=cta.most_common()),open(W+'/agg.json','w'),indent=1)
print('ok')
