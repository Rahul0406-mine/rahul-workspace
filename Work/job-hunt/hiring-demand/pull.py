"""Pull each hiring person's posts from Taplio. Never repeats a saved call; logs every call."""
import json, os, time, datetime, urllib.request, urllib.parse, urllib.error, pathlib
D = pathlib.Path(__file__).parent; RAW = D/'raw'
spec_max = int(os.environ.get('LIMIT', '50'))
HANDLES = ['alex-lewis-salesforce','szymonkubicki','gannonchristopher','lauren-rose-recruiter','shea-jaenicke-29a72178','brendanherjavec','noemiejacquemin','georgia-miloni','levibom','josephinevogelaar','eoinmcguinnessgtm','neilmullane','bmazza621','stefan-conic','zaina-tahir-956948176',
 'vaanand','joerhew','natashaodeyemi','louis-young-ac','1davidweidner','christinakoch09','jai-toor','itsalexvacca','reyansh-juneja','sarah-ho-3420ab153']
for h in HANDLES:
    out = RAW/f'taplio-author-{h}-365d.json'
    if out.exists(): continue
    params = {'author': h, 'limit': spec_max, 'max_days_old': 365}
    req = urllib.request.Request('https://api.taplio.com/v1/inspirations?'+urllib.parse.urlencode(params),
        headers={'Authorization': 'Bearer '+os.environ['TAPLIO_API_KEY'], 'User-Agent': 'research-client'})
    try:
        with urllib.request.urlopen(req, timeout=60) as r: status, body = r.status, r.read().decode()
    except urllib.error.HTTPError as e: status, body = e.code, e.read().decode()
    j = json.loads(body); n = len(j.get('data') or [])
    if status == 200: out.write_text(body)
    with open(D/'calls.jsonl','a') as f:
        f.write(json.dumps({'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'params': params, 'status': status, 'results': n, 'has_more': (j.get('meta') or {}).get('has_more'), **({'error': j.get('error')} if status != 200 else {})})+'\n')
    print(h, status, n, (j.get('meta') or {}).get('has_more'), j.get('error') if status != 200 else '')
    if status != 200: break
    time.sleep(3)
