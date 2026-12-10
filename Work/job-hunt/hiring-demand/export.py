"""Turn the saved Taplio responses into one reading file. No network calls."""
import json, glob, re, pathlib, collections
D = pathlib.Path(__file__).parent
people = collections.defaultdict(dict)
handles = set()
for f in sorted(glob.glob(str(D/'raw'/'taplio-author-*.json'))):
    h = re.sub(r'(-365d)?(-page\d+)?$', '', pathlib.Path(f).stem.replace('taplio-author-', ''))
    handles.add(h)
    for p in json.loads(pathlib.Path(f).read_text()).get('data') or []:
        people[h][p['url']] = p
order = sorted(people, key=lambda h: -len(people[h]))
none = sorted(handles - set(people))
out = ['# Posts by hiring people and recruiters (Taplio, pulled 2026-12-10)', '',
       'Source: Taplio search by author, last 365 days. Taplio holds only some posts, so a missing post does not mean it was not written. Post text may be cut by Taplio.', '',
       '| Person | Posts | Newest | Oldest |', '| --- | --- | --- | --- |']
date = lambda p: str(p['published_at'])[:10]
for h in order:
    d = [date(p) for p in people[h].values()]
    out.append(f'| [{h}](#{h}) | {len(d)} | {max(d)} | {min(d)} |')
out += ['', 'Searched, nothing returned: ' + ', '.join(none) + '.', '']
for h in order:
    out += [f'## {h}', '']
    for p in sorted(people[h].values(), key=date, reverse=True):
        m = ', '.join(f'{k} {v}' for k, v in (p.get('metrics') or {}).items())
        out += [f'### {date(p)}', '', f"{p['url']}  ", m, '', '\n'.join('> ' + l for l in (p['content'] or '').splitlines()), '']
(D/'hiring-people-posts.md').write_text('\n'.join(out))
print(len(order), len(none), sum(map(len, people.values())))
print('\n'.join(out[4:4+len(order)+4]))
