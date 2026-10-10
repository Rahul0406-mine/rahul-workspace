import re, os, time, json, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, 'raw')
os.makedirs(RAW, exist_ok=True)

s = open(os.path.join(BASE, 'sm.xml'), encoding='utf-8').read()
urls = re.findall(r'<loc>(.*?)</loc>', s)
people = sorted(set(u for u in urls if '/tech-stacks/people/' in u))
comps = sorted(set(u for u in urls if '/tech-stacks/companies/' in u))
targets = [('person', u) for u in people] + [('company', u) for u in comps]

log = open(os.path.join(BASE, 'fetch.log'), 'w', encoding='utf-8')
ok = fail = skip = 0
for i, (kind, u) in enumerate(targets, 1):
    slug = u.rstrip('/').split('/')[-1]
    fn = os.path.join(RAW, f'{kind}__{slug}.html')
    if os.path.exists(fn) and os.path.getsize(fn) > 50000:
        skip += 1
        continue
    try:
        req = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (research; contact raaragency@gmail.com)'})
        with urllib.request.urlopen(req, timeout=45) as r:
            data = r.read()
        open(fn, 'wb').write(data)
        ok += 1
        log.write(f'{i}/{len(targets)} OK {slug} {len(data)}\n')
    except Exception as e:
        fail += 1
        log.write(f'{i}/{len(targets)} FAIL {slug} {e}\n')
    log.flush()
    time.sleep(2)

log.write(f'DONE ok={ok} fail={fail} skip={skip} total={len(targets)}\n')
log.close()
print(f'DONE ok={ok} fail={fail} skip={skip} total={len(targets)}')
