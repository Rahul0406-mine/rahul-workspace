import json, sys
for f in sys.argv[1:]:
    for x in json.load(open(f)).get('data') or []:
        print(' | '.join(str(x.get(k) or '-')[:90] for k in ('username','name','job_title','company_name','country','company_size','followers_count','headline')))
