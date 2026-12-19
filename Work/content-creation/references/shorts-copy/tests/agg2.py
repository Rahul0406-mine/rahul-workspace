import json,os,collections
L=lambda p:json.load(open(p))
def run(name,files,dims,order):
    k=L(f'key/{name}.json');J=[L('blind/'+f) for f in files if os.path.exists('blind/'+f)]
    d=collections.defaultdict(lambda:collections.defaultdict(list));who={};dim=collections.defaultdict(lambda:collections.defaultdict(list))
    for i,(t,c,s,v) in k.items():
        who[t]=c
        for j in J:
            d[t][v].append(sum(j[i][a] for a in dims))
            for a in dims: dim[v][a].append(j[i][a])
    m=lambda x:sum(x)/len(x)
    print(name,'judges',len(J))
    for v in order:
        wins=sum(1 for t in d for n in range(len(J)) if d[t][v][n]==max(d[t][x][n] for x in d[t]))
        beatsO=sum(1 for t in d for n in range(len(J)) if d[t][v][n]>d[t]['O'][n])
        print(v,'mean',round(m([m(d[t][v]) for t in d]),1),'by judge',[round(m([d[t][v][n] for t in d]),1) for n in range(len(J))],'first',wins,'beatsO',beatsO,{a:round(m(dim[v][a]),1) for a in dims})
    cr=sorted(set(who.values()))
    for c in cr: print(c,{v:round(m([m(d[t][v]) for t in d if who[t]==c])) for v in order})
run('short',['short1.json','short2.json'],['hook','hold','voice','rhythm','words','ask'],['O','M','F','S','V','I'])
run('long2',['long2a.json','long2b.json'],['pull','clarity','voice','rhythm','words'],['O','A','VC','VA','D','L'])
