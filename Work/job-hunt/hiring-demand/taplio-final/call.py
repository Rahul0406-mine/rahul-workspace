"""GET-only Taplio client. Usage: python3 -I call.py <path> key=value ... (repeat a key for repeatable params).
Saves every response under raw/, logs to calls.jsonl, never repeats an identical successful call."""
import sys, json, time, hashlib, datetime, pathlib, urllib.request, urllib.parse, urllib.error
D = pathlib.Path(__file__).resolve().parent
ROOT = D.parents[3]
LOG = D/'calls.jsonl'

def key():
    for line in open(ROOT/'.env'):
        if line.startswith('TAPLIO_API_KEY='):
            return line.split('=', 1)[1].strip().strip('"').strip("'")
    sys.exit('key missing')

def logs():
    return [json.loads(l) for l in open(LOG)] if LOG.exists() else []

def call(path, params):
    params = [[k, str(v)] for k, v in params]
    for r in logs():
        if r['endpoint'] == path and r['status'] == 200 and r['params'] == params:
            return 200, json.loads((D/r['file']).read_text()), r['file']
    time.sleep(1.1)
    req = urllib.request.Request('https://api.taplio.com' + path + '?' + urllib.parse.urlencode([tuple(p) for p in params]), method='GET',
        headers={'Authorization': 'Bearer ' + key(), 'User-Agent': 'curl/8.5.0', 'Accept': 'application/json'})
    now = datetime.datetime.now(datetime.timezone.utc)
    hdr = {}
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            status, text, hdr = r.status, r.read().decode(), dict(r.headers)
    except urllib.error.HTTPError as e:
        status, text, hdr = e.code, e.read().decode(), dict(e.headers)
    except Exception as e:
        status, text = 0, json.dumps({'error': repr(e)[:500]})
    try:
        body = json.loads(text)
    except ValueError:
        body = {'error': text[:2000]}
    h = hashlib.sha1(json.dumps(params).encode()).hexdigest()[:6]
    fn = f"raw/{path.strip('/').replace('/', '-')}-{now.strftime('%Y%m%dT%H%M%S')}-{h}.json"
    (D/fn).write_text(json.dumps(body, indent=1))
    data = body.get('data') if isinstance(body, dict) else None
    rec = {'utc': now.isoformat(), 'endpoint': path, 'params': params, 'status': status,
           'results': len(data) if isinstance(data, list) else 0, 'file': fn}
    rl = {k: v for k, v in hdr.items() if any(s in k.lower() for s in ('limit', 'remaining', 'retry', 'reset', 'quota'))}
    if rl: rec['limit_headers'] = rl
    if status != 200: rec['error'] = json.dumps(body)[:400]
    with open(LOG, 'a') as f:
        f.write(json.dumps(rec) + '\n')
    return status, body, fn

if __name__ == '__main__':
    st, body, fn = call(sys.argv[1], [a.split('=', 1) for a in sys.argv[2:]])
    print(st, fn)
    if st != 200:
        print(json.dumps(body)[:800])
    else:
        print({k: v for k, v in body.items() if k != 'data'})
        for x in (body.get('data') or []):
            print(json.dumps(x)[:700])
