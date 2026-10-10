import os, re, glob, json, collections
from stacks import parse, to_md, monthly

BASE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(BASE, 'raw')
OUT = r'E:\Rahul Workspace\Intelligence\Tech-Stacks'
PULLED = '2026-08-11'

os.makedirs(os.path.join(OUT, 'people'), exist_ok=True)
os.makedirs(os.path.join(OUT, 'companies'), exist_ok=True)

recs = []
for f in sorted(glob.glob(os.path.join(RAW, '*.html'))):
    base = os.path.basename(f)[:-5]
    kind, slug = base.split('__', 1)
    url = f"https://coldiq.com/tech-stacks/{'people' if kind == 'person' else 'companies'}/{slug}"
    try:
        o = parse(f, url)
    except Exception as e:
        print('PARSE FAIL', slug, e)
        continue
    if not o['tools']:
        print('NO TOOLS', slug)
        continue
    sub = 'people' if kind == 'person' else 'companies'
    open(os.path.join(OUT, sub, slug + '.md'), 'w', encoding='utf-8').write(to_md(o, PULLED))
    recs.append(o)

# ---- index ----
people = [r for r in recs if r['kind'] == 'person']
comps = [r for r in recs if r['kind'] == 'company']
people.sort(key=lambda r: -len(r['tools']))
comps.sort(key=lambda r: -len(r['tools']))

L = ["# ColdIQ Tech Stacks — Index", "",
     f"Scraped from https://coldiq.com/tech-stacks on {PULLED}. "
     f"{len(people)} people, {len(comps)} companies, "
     f"{sum(len(r['tools']) for r in recs)} tool entries total.", "",
     "Sorted by stack size. One file per profile.", "",
     "**Data caveats:**", "",
     "- Tool counts here = tools ColdIQ actually renders on the page. For ~10 profiles ColdIQ's own "
     "headline count is 1-4 higher than the cards it shows; ours matches what is visible, not their claim.",
     "- Socials are taken only from each profile's own Social block. ColdIQ's site footer links its founder's "
     "socials on every page, so a naive scrape would stamp Michel Lieben's LinkedIn onto all 133 files.",
     "- A few X handles are company accounts, not personal (e.g. Charles Tenot -> @lemlist). That is ColdIQ's data as-is.",
     "- Company pages carry no social links at all on ColdIQ.",
     "- Pricing is the vendor's advertised entry price, not what these people pay.", "",
     "## People", "",
     "| Person | Role | Tools | LinkedIn | X | File |",
     "|---|---|---|---|---|---|"]
for r in people:
    li = f"[in]({r['linkedin']})" if r['linkedin'] else "-"
    x = f"[X]({r['x']})" if r['x'] else "-"
    L.append(f"| {r['name']} | {r.get('title_line') or r.get('role') or '-'} | {len(r['tools'])} | {li} | {x} | [md](people/{r['slug']}.md) |")
L += ["", "## Companies", "", "| Company | Tools | File |", "|---|---|---|"]
for r in comps:
    L.append(f"| {r['name']} | {len(r['tools'])} | [md](companies/{r['slug']}.md) |")
open(os.path.join(OUT, '_INDEX.md'), 'w', encoding='utf-8').write("\n".join(L))

# ---- tool frequency ----
freq = collections.Counter()
users = collections.defaultdict(list)
meta = {}
for r in recs:
    for t in r['tools']:
        freq[t['slug']] += 1
        users[t['slug']].append(r['name'])
        meta.setdefault(t['slug'], t)

F = ["# Tool Frequency — who actually uses what", "",
     f"Across {len(recs)} stacks ({len(people)} people + {len(comps)} companies), {len(freq)} distinct tools.",
     f"Pulled {PULLED}.", "",
     "| Rank | Tool | Used by | Pricing | Primary categories |",
     "|---|---|---|---|---|"]
for i, (slug, n) in enumerate(freq.most_common(), 1):
    t = meta[slug]
    F.append(f"| {i} | [{t['name']}](https://coldiq.com/tools/{slug}) | {n} | {t['pricing'] or '-'} | {', '.join(t['categories'][:3]) or '-'} |")
F += ["", "## Who uses the top 30", ""]
for slug, n in freq.most_common(30):
    F.append(f"**{meta[slug]['name']}** ({n}) — {', '.join(sorted(users[slug]))}")
    F.append("")
open(os.path.join(OUT, 'tool-frequency.md'), 'w', encoding='utf-8').write("\n".join(F))

json.dump(recs, open(os.path.join(OUT, 'stacks.json'), 'w', encoding='utf-8'), indent=1)

print(f'people={len(people)} companies={len(comps)} distinct_tools={len(freq)}')
print('missing linkedin:', sum(1 for r in people if not r['linkedin']))
print('missing x:', sum(1 for r in people if not r['x']))
print('count mismatch:', [(r['slug'], len(r['tools']), r['tool_count']) for r in recs if r['tool_count'] and len(r['tools']) != r['tool_count']][:15])
