"""Checks a ChatGPT overlap file. Usage: check-overlaps.py POINTS.md RESULT.md [KEY.json]"""
import json, re, sys, itertools
pts = {}
for l in open(sys.argv[1]):
    m = re.match(r'(P\d{3}) \| (.*?) \| (.*?) \| (.*)', l)
    if m: pts[m[1]] = m[4]
txt = open(sys.argv[2]).read()
groups, dis, links, alone, sec = [], [], [], [], ''
for l in txt.splitlines():
    if l.startswith('## '):
        sec = l[3:].strip()
        if sec.startswith('Group'): groups.append((sec, []))
        continue
    c = [x.strip() for x in l.strip().strip('|').split('|')]
    ids = re.findall(r'P\d{3}', c[0]) if c else []
    if sec.startswith('Group') and ids: groups[-1][1].append((ids[0], c[1].strip('`') if len(c) > 1 else '', c[2] if len(c) > 2 else ''))
    elif sec == 'Disagreements' and ids: dis.append((ids[0], *re.findall(r'P\d{3}', c[1])[:1], *c[2:]))
    elif sec == 'Links' and ids: links.append((ids[0], *re.findall(r'P\d{3}', c[1])[:1]))
    elif sec == 'Alone': alone += re.findall(r'P\d{3}', l)
seen = [i for _, g in groups for i, _, _ in g] + alone
print(len(pts), 'points |', len(groups), 'groups |', len(alone), 'alone |', len(dis), 'disagreements |', len(links), 'links')
print('MISSING', sorted(set(pts) - set(seen)))
print('TWICE', sorted({i for i in seen if seen.count(i) > 1}), 'UNKNOWN', sorted(set(seen) - set(pts)))
roles = {}
FIG = r'\d[\d,.:%+]*'
for name, g in groups:
    leads = [i for i, r, _ in g if r == 'lead']
    if len(leads) != 1 or len(g) < 2: print('FORM', name, 'leads', leads, 'size', len(g))
    if len(g) > 8: print('BIG', name, len(g))
    for i, r, only in g:
        roles[i] = (r, name)
        if r not in ('lead', 'same', 'adds', 'disagrees'): print('ROLE', i, r)
        if not leads or i not in pts or leads[0] not in pts or i == leads[0]: continue
        extra = set(re.findall(FIG, pts[i])) - set(re.findall(FIG, pts[leads[0]]))
        if r == 'same': print('SAME', i, '->', leads[0], '| figures not in lead:', sorted(extra), '\n   ', pts[i], '\n   ', pts[leads[0]])
        elif extra - set(re.findall(FIG, only)): print('FIGURE NOT NAMED', i, sorted(extra - set(re.findall(FIG, only))))
if len(sys.argv) > 3:
    K = json.load(open(sys.argv[3]))
    gid = {i: n for n, g in groups for i, _, _ in g}
    pair = {frozenset(x[:2]) for x in dis + links if len(x) > 1}
    tog = lambda a, b: (a in gid and gid[a] == gid.get(b)) or frozenset((a, b)) in pair
    dp = {frozenset(x[:2]) for x in dis if len(x) > 1}
    d = lambda a, b: frozenset((a, b)) in dp or (gid.get(a) and gid.get(a) == gid.get(b) and 'disagrees' in (roles[a][0], roles[b][0]))
    P = lambda n: f'P{n:03}'
    for name, f in (('overlap', tog), ('disagree', d)):
        miss = [(P(a), P(b)) for a, b in K[name] if not f(P(a), P(b))]
        print(name, len(K[name]) - len(miss), 'of', len(K[name]), 'found; missed', miss)
    for a, b in K['apart']:
        if gid.get(P(a)) and gid.get(P(a)) == gid.get(P(b)) and 'same' in (roles[P(a)][0], roles[P(b)][0]): print('WRONG SAME', P(a), P(b))
