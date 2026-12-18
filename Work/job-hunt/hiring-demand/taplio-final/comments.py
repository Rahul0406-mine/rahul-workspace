import sys, glob, json, call as c
posts = {}
for f in glob.glob('/home/rahulk/Work/Workspace/Work/job-hunt/hiring-demand/raw/taplio-author-*.json') + glob.glob('raw/v1-inspirations-*.json'):
    for p in json.load(open(f)).get('data') or []:
        posts[p['url']] = p
for aid in sys.argv[1:]:
    url = next(u for u in posts if aid in u)
    cur, page, tot = None, 0, 0
    while True:
        params = [('url', url)] + ([('cursor', cur)] if cur else [])
        st, b, fn = c.call('/v1/engagement/comments', params)
        d = b.get('data') or []
        m = b.get('meta') or {}
        if st != 200:
            print(aid, st, json.dumps(b)[:300])
            if st == 429 or 'plan' in json.dumps(b).lower(): sys.exit(1)
            break
        tot += len(d); page += 1
        cur = m.get('next_cursor')
        if not m.get('has_more') or not cur: break
    print(aid, 'comments', tot, 'pages', page, fn)
