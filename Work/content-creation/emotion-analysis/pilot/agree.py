import sys,glob,os,re,collections
d=sys.argv[1]
def norm(s): return re.sub(r'\s*\(.*?\)','',s.strip().lower()).replace('"','')
cols={'move':3,'function':4,'stance':6,'feeling':7,'intensity':8}
tot=collections.Counter();agree_tag=collections.Counter();agree_sub=collections.Counter();dev_j=[]
dis=collections.defaultdict(collections.Counter)
for a in sorted(glob.glob(d+'/A.*.tsv')):
    b=a.replace('/A.','/B.')
    A=[l.rstrip('\n').split('\t') for l in open(a)];B=[l.rstrip('\n').split('\t') for l in open(b)]
    assert len(A)==len(B),(a,len(A),len(B))
    for x,y in zip(A,B):
        for k,i in cols.items():
            tot[k]+=1
            xa,ya=norm(x[i]),norm(y[i])
            if xa==ya: agree_sub[k]+=1
            if xa.split(':')[0]==ya.split(':')[0]: agree_tag[k]+=1
            else: dis[k][(xa.split(':')[0],ya.split(':')[0])]+=1
        sa={norm(t) for t in x[5].split(';') if norm(t) not in ('-','')};sb={norm(t) for t in y[5].split(';') if norm(t) not in ('-','')}
        dev_j.append(1.0 if not sa and not sb else len(sa&sb)/len(sa|sb))
for k in cols:
    print(f"{k:10s} tag-level {agree_tag[k]/tot[k]:.0%}  exact {agree_sub[k]/tot[k]:.0%}  top disagreements {dis[k].most_common(6)}")
print(f"devices mean overlap {sum(dev_j)/len(dev_j):.0%} over {len(dev_j)} lines")
