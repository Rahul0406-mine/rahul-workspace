import re,sys
t=open(sys.argv[1]).read().split('\n')
names=[(i,m.group(1)) for i,l in enumerate(t) for m in [re.match(r'\s+- button "([^"]+)" \[ref=e\d+\]$',l)] if m]
seen=set()
for i,l in enumerate(t):
    if 'StaticText "' in l:
        s=l.split('StaticText "',1)[1].rstrip('"')
        if len(s)>120 and re.search(r'our client|on behalf|recruit|placed|talent partner|headhunt|open role|we.re hiring|i.m hiring|hiring for',s,re.I):
            prev=[n for j,n in names if j<i][-12:]
            a=next((prev[k] for k in range(len(prev)-1) if prev[k]==prev[k+1]),'?')
            key=(a,s[:60])
            if key in seen: continue
            seen.add(key); print('-',a,'|',s.replace('\\n',' ')[:210])
