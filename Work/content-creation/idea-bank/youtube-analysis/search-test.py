"""Tests how many of the 37 known matches in repeat-test.csv a limited search finds. Reads local files only.

FIXED (only Rahul changes this section): none yet.

run(noise, words, topic, linked, topics): the closest groups by words in the whole bank, under the same topic,
and under each of the nearest linked topics. noise=1 mixes in notes on other subjects. The plan uses 15, 15, 5, 3.
"""
import csv,re,math,collections,json,pathlib
W=str(pathlib.Path(__file__).resolve().parents[3])+'/'
R=list(csv.DictReader(open(W+'content-creation/idea-bank/youtube-analysis/repeat-test.csv')))
d=json.load(open(W+'content-creation/idea-bank/topic-map.json'))['topics'];nm={v['name']:k for k,v in d.items()}
stop=set('the a an of to and in is it for he his with that by or on as at be are was one so do not no but this from per them they you your who which what when if then into about says claim rule step example method tool'.split())
tok=lambda s:[re.sub(r'(ing|es|s|ed)$','',w) for w in re.findall(r'[a-z0-9]+',re.sub(r'\[[^\]]*\]','',s.lower())) if w not in stop]
extra=[l[2:] for l in open(W+'condensed/linkedin-x-gtm-roadmap.md') if l.startswith('- ')]
def run(noise,a,b,c,L,cap=None,show=False):
    P=[dict(t=nm.get(r['topic'],r['topic']),v=r['video'],g=r['reader_1_group'],x=r['text']) for r in R]
    if noise: P+=[dict(t=None,v='N',g=f'n{i}',x=x) for i,x in enumerate(extra)]
    T=[tok(p['x']) for p in P];N=len(T);df=collections.Counter(w for t in T for w in set(t))
    V=[]
    for t in T:
        q=collections.Counter(t);v={w:q[w]*(math.log(N/df[w])+.1) for w in q};n=math.sqrt(sum(x*x for x in v.values()))or 1;V.append({w:x/n for w,x in v.items()})
    hit=0;tot=0;read=[];share=[];miss=[]
    for i,r in enumerate(R):
        m=r['reader_1_match']
        if not m or R[int(m)-1]['video']==r['video']: continue
        tot+=1;pool=collections.defaultdict(list)
        for k,p in enumerate(P):
            if p['v']!=r['video']: pool[p['g']].append(k)
        sim={g:max(sum(V[i].get(w,0)*x for w,x in V[k].items()) for k in ks) for g,ks in pool.items()}
        order=sorted(pool,key=lambda g:-sim[g]);tp=P[i]['t']
        intop=lambda g,t:any(P[k]['t']==t for k in pool[g])
        C=set(order[:a])|set([g for g in order if intop(g,tp)][:b])
        rel=sorted(d[tp]['related'],key=lambda t:-max([sim[g] for g in order if intop(g,t)] or [0]))[:L]
        for t in rel: C|=set([g for g in order if intop(g,t)][:c])
        read.append(len(C));share.append(len(C)/len(pool))
        if R[int(m)-1]['reader_1_group'] in C: hit+=1
        else: miss.append((i+1,int(m)))
    print(f'noise={noise} words{a} topic{b} linked{c}x{L}: {hit}/{tot} avg read {sum(read)/tot:.0f} max {max(read)} share {sum(share)/tot:.0%} max {max(share):.0%} miss {miss}')
for n in (0,1):
    for x in ((15,0,0,0),(0,15,15,5),(15,15,5,3)): run(n,*x)
