import json,random
S='/tmp/claude-1000/s/847367341884/scratchpad'
def build(name,files,seed):
    random.seed(seed);key={};out=[];t=0
    for f in files:
        for top in json.load(open(f'{S}/{f}')):
            t+=1;ks=list(top['versions']);random.shuffle(ks);out.append(f'\n## Topic {t}\n')
            for i,k in enumerate(ks,1):
                key[f'{t}.{i}']=[t,top['creator'],top['source'],k];out.append(f"### {t}.{i}\n{top['versions'][k]}\n")
    open(f'{S}/blind/{name}.md','w').write('\n'.join(out));json.dump(key,open(f'{S}/key/{name}.json','w'))
    print(name,t,len(key),len(' '.join(out).split()))
build('short',['short/greg.json','short/nate.json','short/nickharry.json'],11)
build('long2',['long2/long.json'],12)
