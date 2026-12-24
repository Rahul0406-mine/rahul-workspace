import json,sys
D=sys.argv[1]
files=[('youtube.json','named'),('youtube-search.json','search'),('youtube-tools.json','tools-search'),('youtube-outbound.json','outbound-search')]
rows={}
def score_fill(r): return sum(1 for v in r.values() if v not in (None,'',[],{}))
for f,tag in files:
  for r in json.load(open(f"{D}/{f}")):
    h=(r.get('handle') or '').lower().strip() or ('nohandle:'+r['name'].lower())
    r.setdefault('found_by',[])
    if h in rows:
      old=rows[h]; fb=sorted(set(old['found_by']+[tag]))
      if score_fill(r)>score_fill(old): r['alt_reading']={k:old.get(k) for k in ('followers','posts_last_30d','typical_views','gtm_relevant_count_est')}; rows[h]=r
      else: old.setdefault('alt_reading',{k:r.get(k) for k in ('followers','posts_last_30d','typical_views','gtm_relevant_count_est')})
      rows[h]['found_by']=fb
    else:
      r['found_by']=[tag]; rows[h]=r
json.dump(list(rows.values()),open('merged.json','w'),indent=1)
print(len(rows))
