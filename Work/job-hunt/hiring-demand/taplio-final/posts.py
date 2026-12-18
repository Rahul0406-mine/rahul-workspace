import sys, call as c, json
for h in sys.argv[1:]:
    st, b, fn = c.call('/v1/inspirations', [('author', h), ('max_days_old', 365), ('limit', 20)])
    d = b.get('data') or []
    m = b.get('meta') or {}
    print(h, st, len(d), m.get('has_more'), fn if d else '', '' if st == 200 else json.dumps(b)[:300])
    for p in d:
        print('   ', str(p.get('published_at'))[:10], p['metrics'].get('comments'), (p.get('content') or '').replace('\n', ' ')[:110])
    if st != 200: break
