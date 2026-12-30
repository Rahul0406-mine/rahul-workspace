#!/usr/bin/env python3
"""Put the condensed and the full script inside each video's Notion page, as real formatted text.

  python3 fill-script-pages.py DATABASE_ID CSV [CSV ...] --dry        reads Notion, writes nothing, says what it would do
  python3 fill-script-pages.py DATABASE_ID CSV [CSV ...] --only ID    one video first (its Video ID)
  python3 fill-script-pages.py DATABASE_ID CSV [CSV ...]              all videos
  python3 fill-script-pages.py DATABASE_ID CSV [CSV ...] --check      reads only: did every row and every page arrive whole

Uses the login of Notion's own `ntn` tool. DATABASE_ID may be the database or its data source.
Each row is found by its "Video ID". The condensed script comes first; when it is empty that part is left out.
Safe to run again and to stop halfway: it reads each page first, skips a page that is complete, goes on where a
half-written page stopped, and never touches a page that holds anything else (it lists those at the end).
It changes page bodies only. It never edits a column and never deletes anything.
"""
import csv, json, pathlib, re, shutil, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor

csv.field_size_limit(10**9)
A = sys.argv[1:]
only = A[A.index('--only') + 1] if '--only' in A else None
if only: k = A.index('--only'); del A[k:k + 2]
dry, check = '--dry' in A, '--check' in A
A = [a for a in A if a not in ('--dry', '--check')]
if len(A) < 2: sys.exit(__doc__)
home = pathlib.Path.home() / '.local/bin/ntn'
NTN = str(home) if home.exists() else shutil.which('ntn') or sys.exit('ntn, the Notion command line tool, was not found')
lock, nxt = threading.Lock(), [0.0]


class Refused(Exception): pass


def call(path, body=None, method=None, query=()):
    """One request, at most 3 a second. A read is repeated on any hiccup; a write only when Notion says it did nothing."""
    cmd = [NTN, 'api', path, *query, *(['-X', method] if method else []), *(['--data', '@-'] if body is not None else [])]
    write = method == 'PATCH'
    for n in range(7):
        with lock: wait = max(0, nxt[0] - time.time()); nxt[0] = max(nxt[0], time.time()) + 0.36
        time.sleep(wait)
        try: r = subprocess.run(cmd, capture_output=True, text=True, timeout=120, **({'input': json.dumps(body)} if body is not None else {'stdin': subprocess.DEVNULL}))
        except subprocess.TimeoutExpired: e = 'timeout'; r = None
        if r is not None:
            try:
                d = json.loads(r.stdout)
                if d.get('object') != 'error': return d
            except ValueError: pass
            e = (r.stdout + r.stderr)[-400:]
        busy = re.search(r'\b429\b|rate.?limit', e, re.I)
        soft = busy or re.search(r'timeout|\b50[0234]\b|\b409\b|conflict|connection', e, re.I)
        if not soft or (write and not busy): break
        time.sleep(min(60, 2 * 2**n))
    raise Refused(e)


def pages(path, body=None):
    out, c = [], None
    while 1:
        if body is not None: d = call(path, {**body, 'page_size': 100, **({'start_cursor': c} if c else {})})
        else: d = call(path, query=['page_size==100', *([f'start_cursor=={c}'] if c else [])])
        out += d['results']; c = d.get('next_cursor')
        if not c: return out


# ---------- our markdown to Notion blocks
def rich(s):
    out = []
    for m in re.finditer(r'\*\*(.+?)\*\*|`([^`]+)`|(?<![\w*])\*([^*\s](?:[^*]*[^*\s])?)\*(?![\w*])|((?:(?!\*\*.+?\*\*|`[^`]+`|(?<![\w*])\*[^*\s](?:[^*]*[^*\s])?\*(?![\w*])).)+)', s, re.S):
        t = next(x for x in m.groups() if x is not None)
        a = {'bold': True} if m[1] else {'code': True} if m[2] else {'italic': True} if m[3] else {}
        while t:
            k = 1900 if len(t) <= 1900 else (t.rfind(' ', 0, 1900) + 1 or 1900)
            out.append({'type': 'text', 'text': {'content': t[:k]}, **({'annotations': a} if a else {})}); t = t[k:]
    return out


def blk(kind, s, **x): return {'object': 'block', 'type': kind, kind: {'rich_text': rich(s), **x}}


def blocks(md, numbered=True):
    out, stack, L, i = [], [], md.split('\n'), 0
    while i < len(L):
        l = L[i]
        if not l.strip(): i += 1; continue
        m = re.match(r'(#{1,4}) (.*)$', l)
        if m: out.append(blk('heading_2' if len(m[1]) < 3 else 'heading_3', m[2].strip())); stack = []; i += 1; continue
        if l.lstrip().startswith('|') and i + 1 < len(L) and re.match(r'\s*\|[\s:|-]+\|\s*$', L[i + 1]):
            rows = []
            while i < len(L) and L[i].lstrip().startswith('|'):
                rows.append([c.strip().replace('\\|', '|') for c in re.split(r'(?<!\\)\|', L[i].strip())[1:-1]]); i += 1
            rows.pop(1); w = max(map(len, rows))
            for k in range(1, max(2, len(rows)), 99):
                part = [rows[0]] + rows[k:k + 99]
                out.append({'object': 'block', 'type': 'table', 'table': {'table_width': w, 'has_column_header': True, 'has_row_header': False, 'children': [
                    {'object': 'block', 'type': 'table_row', 'table_row': {'cells': [rich(c) for c in r + [''] * (w - len(r))]}} for r in part]}})
            stack = []; continue
        m = re.match(r'( *)(?:([-*])|(\d+)\.) +(.*)$', l)
        if m and (numbered or m[2]):
            b = blk('bulleted_list_item' if m[2] else 'numbered_list_item', m[4].strip()); ind = len(m[1])
            while stack and stack[-1][0] >= ind: stack.pop()
            if ind and stack:
                p = stack[min(len(stack), 2) - 1][1]          # Notion takes two levels in one request; deeper points join the second
                p[p['type']].setdefault('children', []).append(b)
            else: out.append(b); stack = []
            stack.append((ind, b)); i += 1; continue
        if l.startswith(' ') and stack: b = stack[-1][1]; b[b['type']]['rich_text'] += rich(' ' + l.strip()); i += 1; continue
        out.append({'object': 'block', 'type': 'divider', 'divider': {}} if re.fullmatch(r'-{3,}', l.strip()) else blk('paragraph', l.strip())); stack = []; i += 1
    return out


def page(r):
    out = []
    if r['Condensed script'].strip(): out += [blk('heading_1', 'Condensed script'), *blocks(r['Condensed script']), {'object': 'block', 'type': 'divider', 'divider': {}}]
    return out + [blk('heading_1', 'Full script'), *blocks(r['Full script'], numbered=False)]   # a spoken "21." is not a list


squash = lambda s: re.sub(r'\s+', ' ', s).strip()
def shape(b, deep=True):
    """Type and text of a block and what is under it, the same for what we send and for what Notion gives back."""
    k = b['type']; v = b.get(k) or {}
    t = ' | '.join(squash(''.join(x.get('plain_text', x.get('text', {}).get('content', '')) for x in c)) for c in v['cells']) if k == 'table_row' else squash(''.join(x.get('plain_text', x.get('text', {}).get('content', '')) for x in v.get('rich_text', [])))
    return (k, t, *([tuple(shape(c) for c in v.get('children', []))] if deep else []))


count = lambda b: 1 + sum(count(c) for c in b[b['type']].get('children', []))
def batches(B):
    cur, n, s = [], 0, 0
    for b in B:
        c, z = count(b), len(json.dumps(b))
        if cur and (len(cur) == 100 or n + c > 900 or s + z > 400_000): yield cur; cur, n, s = [], 0, 0
        cur.append(b); n += c; s += z
    if cur: yield cur


def under(b):
    """Fill in the children of a block that Notion gave back."""
    if b.get('has_children') and b['type'] not in ('child_page', 'child_database'): b[b['type']]['children'] = [under(c) for c in pages(f"v1/blocks/{b['id']}/children")]
    return b


def state(pid, want):
    """How many of our top blocks are already there, or None when the page holds something else."""
    have = [b for b in pages(f'v1/blocks/{pid}/children')]
    while have and shape(have[-1], False) == ('paragraph', ''): have.pop()
    if len(have) > len(want) or any(shape(h, False) != shape(w, False) for h, w in zip(have, want)): return None, have
    return len(have), have


def one(r):
    v = r['Video ID']; want = page(r); pid = where[v]
    try:
        n, have = state(pid, want)
        if n is None: return v, 'other', 'the page already holds something else, left alone'
        if dry: return v, 'done' if n == len(want) else 'todo', f'{len(want) - n} of {len(want)} blocks to write'
        if check:
            if n < len(want): return v, 'short', f'{n} of {len(want)} blocks are there'
        fresh = n < len(want); tries = 0
        while n < len(want):
            try:
                for b in batches(want[n:]): call(f'v1/blocks/{pid}/children', {'children': b}, 'PATCH')
            except Refused as e:                               # it may have gone through: look before going on
                tries += 1
                if tries > 4: raise
                time.sleep(5 * tries)
            m, have = state(pid, want)
            if m is None: return v, 'failed', 'the page does not match what was sent'
            n = m
        if fresh or check:
            got = [shape(under(b)) for b in have[:len(want)]]; bad = [k for k, (g, w) in enumerate(zip(got, want)) if g != shape(w)]
            if bad or len(got) != len(want): return v, 'failed', f'{len(bad)} blocks read back differently, the first is number {bad[0] + 1 if bad else len(got)}'
        return v, 'wrote' if fresh else 'done', ''
    except Refused as e: return v, 'failed', str(e)


rows = [r for p in A[1:] for r in csv.DictReader(open(p, encoding='utf-8', newline=''))]
by = {r['Video ID']: r for r in rows}
if len(by) != len(rows): sys.exit('a Video ID is twice in the CSV files')
ds = A[0]
try: ds = call(f'v1/databases/{ds}')['data_sources'][0]['id']
except (Refused, KeyError, IndexError): pass
Q = pages(f'v1/data_sources/{ds}/query', {})
plain = lambda p: ''.join(x['plain_text'] for x in p.get(p.get('type'), []) or []) if p.get('type') in ('rich_text', 'title') else (p.get('url') or '') if p.get('type') == 'url' else ((p.get('select') or {}).get('name') or '') if p.get('type') == 'select' else ((p.get('date') or {}).get('start') or '') if p.get('type') == 'date' else ', '.join(x['name'] for x in p.get('multi_select', []))
where, twice = {}, []
for q in Q:
    v = plain(q['properties'].get('Video ID', {})).strip()
    if v in where: twice.append(v)
    elif v: where[v] = q['id']
print(len(rows), 'videos in the CSV files,', len(Q), 'rows in Notion')
gone = [v for v in by if v not in where]
if twice: print('TWICE in Notion, skipped:', *sorted(set(twice)))
if gone and not only: print('NOT in Notion:', len(gone), *gone[:40])
if check:
    bad = []
    for q in Q:
        v = plain(q['properties'].get('Video ID', {})).strip()
        if v not in by or (only and v != only): continue
        for c in by[v]:
            p = q['properties'].get(c)
            if p is None: bad.append((v, c, 'no such column')); continue
            a, b = squash(plain(p)), squash(by[v][c])
            if a != b and p['type'] in ('rich_text', 'title'):    # a long text comes shortened in a list: read it whole
                a = squash(''.join(x[p['type']]['plain_text'] for x in pages(f"v1/pages/{q['id']}/properties/{p['id']}")))
            if a != b: bad.append((v, c, f'{len(a)} characters in Notion, {len(b)} in the CSV'))
    print('columns that differ from the CSV:', len(bad)); [print('  ', *x) for x in bad[:60]]
todo = [by[v] for v in by if v in where and v not in twice and (not only or v == only)]
if only and not todo: sys.exit(f'{only} is not in both places')
tally, notes = {}, []
with ThreadPoolExecutor(3) as ex:
    for k, (v, s, w) in enumerate(ex.map(one, todo), 1):
        tally[s] = tally.get(s, 0) + 1
        if s in ('other', 'failed', 'short'): notes.append((v, s, w))
        if k % 25 == 0: print(k, 'of', len(todo), tally, flush=True)
print('pages:', tally)
for x in notes: print('  ', *x)
sys.exit(1 if notes or gone or twice else 0)
