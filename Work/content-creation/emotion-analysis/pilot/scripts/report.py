import json,re,collections,os,statistics
W='/home/claude/work'; O=W+'/final'
D=json.load(open(W+'/all.json'))
def slug(s): return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def esc(s): return s.replace('|','\\|')
CONTRA={'Disagree','Doubt','Reverse'}
def counts(rows):
    mt=collections.Counter(r['mt'] for r in rows); ft=collections.Counter(r['ft'] for r in rows)
    shifts=sum(1 for a,b in zip(rows,rows[1:]) if a['st']!=b['st'] or a['fe']!=b['fe'])
    return dict(lines=len(rows),agree=mt['Agree'],disagree=mt['Disagree'],doubt=mt['Doubt'],reverse=mt['Reverse'],
        contrast=ft['Contrast'],contradictions=mt['Disagree']+mt['Doubt']+mt['Reverse']+ft['Contrast'],
        statements=ft['Claim']+ft['Proof']+ft['Payoff'],stances=len({r['st'] for r in rows}),feelings=len({r['fe'] for r in rows}),
        shifts=shifts,mean_int=round(statistics.mean(r['it'] for r in rows),2),
        stance_list=collections.Counter(r['st'] for r in rows).most_common(),feeling_list=collections.Counter(r['fe'] for r in rows).most_common(),
        move_list=mt.most_common(),func_list=ft.most_common())
def tagstr(t,s): return f"{t}:{s}" if s else t
def hook_rows(d):
    rows=d['rows']
    if d['kind']=='short':
        h=[r for r in rows[:3] if r['ft']=='Hook']
        return h or rows[:1]
    def sec(ts):
        p=[int(x) for x in ts.split(':')]; return p[-1]+60*p[-2]+(3600*p[-3] if len(p)>2 else 0)
    h=[r for r in rows if r['ft']=='Hook' and sec(r['ts'])<60]
    return h or rows[:1]
def why(r): 
    bits=[f"{tagstr(r['ft'],r['fs'])}"]
    if r['dev']: bits.append('devices: '+', '.join(r['dev']))
    bits.append(f"creator {r['st']}, viewer likely {r['fe']} (intensity {r['it']})")
    return '; '.join(bits)
FIXED=open('/mnt/project-files/creator-studio/emotion-analysis/tag-system-v1.md').read()
FIXED=FIXED[FIXED.index('## FIXED'):FIXED.index('## 1. What counts')].strip()
def curve(rows,kind):
    if kind=='short': return ' → '.join(f"{r['fe']} {r['it']}" for r in rows)
    k=10; n=len(rows); out=[]
    for i in range(k):
        seg=rows[i*n//k:(i+1)*n//k]
        if not seg: continue
        fe=collections.Counter(r['fe'] for r in seg).most_common(2)
        out.append(f"| {i*10}-{i*10+10}% | {seg[0]['ts']} | {', '.join(f'{a} ({b})' for a,b in fe)} | {statistics.mean(r['it'] for r in seg):.2f} |")
    return '\n'.join(['| Part of video | Starts | Main viewer feelings (lines) | Mean intensity |','|---|---|---|---|']+out)
summary=[]
for d in D:
    rows=d['rows']; c=counts(rows); d['counts']=c
    url=f"https://www.instagram.com/reel/{d['id']}/" if d['platform']=='instagram' else f"https://www.youtube.com/watch?v={d['id']}"
    hr=hook_rows(d)
    md=[f"# {d['title'] or d['id']}","",f"{d['creator']} · {'short' if d['kind']=='short' else 'long form'} · `{d['id']}` · [link]({url})","",FIXED,"",
        "## Counts","",f"| Lines | Agree | Disagree | Doubt | Reverse | Contrast lines | Contradictions | Statements | Creator stances | Viewer feelings | Emotion shifts | Mean intensity |","|"+"---|"*12,
        f"| {c['lines']} | {c['agree']} | {c['disagree']} | {c['doubt']} | {c['reverse']} | {c['contrast']} | {c['contradictions']} | {c['statements']} | {c['stances']} | {c['feelings']} | {c['shifts']} | {c['mean_int']} |","",
        "Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.","",
        "- Creator stances: "+', '.join(f"{a} {b}" for a,b in c['stance_list']),
        "- Viewer feelings (hypothesis): "+', '.join(f"{a} {b}" for a,b in c['feeling_list']),
        "- Moves: "+', '.join(f"{a} {b}" for a,b in c['move_list']),
        "- Functions: "+', '.join(f"{a} {b}" for a,b in c['func_list']),"",
        "## Hook","",*[f"- \"{esc(r['line'])}\" ({r['ts']}): {why(r)}" for r in hr],"",
        "## Emotion curve (viewer feeling and intensity)","",curve(rows,d['kind']),"",
        "## Line table","","| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |","|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['n']} | {r['ts']} | {esc(r['line'])} | {tagstr(r['mt'],r['ms'])} | {tagstr(r['ft'],r['fs'])} | {', '.join(r['dev']) or '-'} | {r['st']} | {r['fe']} | {r['it']} | {esc(r['kw'])} | {esc(r['note']) if r['note']!='-' else ''} |")
    p=f"{O}/scripts/{'shorts' if d['kind']=='short' else 'long-form'}/{slug(d['creator'])}-{d['id']}.md"
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w').write('\n'.join(md)+'\n')
    d['path']=os.path.relpath(p,O)
    summary.append({k:d[k] for k in ('kind','id','creator','title','path')}|{'counts':{k:v for k,v in c.items() if not k.endswith('_list')}})
json.dump(summary,open(O+'/summary.json','w'),indent=1)
json.dump(D,open(W+'/all2.json','w'))
print('scripts written',len(D))
