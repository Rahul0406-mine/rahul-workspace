import re, os, json, html as H, collections

NOPRICE = ('Pricing not listed', 'No pricing info', 'not listed')


def flat(s):
    s = re.sub(r'<svg[\s\S]*?</svg>', ' ', s)
    s = re.sub(r'<!-- -->', '', s)
    s = re.sub(r'<[^>]+>', '\x01', s)
    s = H.unescape(s)
    return [p.strip() for p in s.split('\x01') if p.strip()]


def clean_price(v):
    if not v:
        return None
    if any(n in v for n in NOPRICE):
        return None
    return v.replace('Starting at ', '').strip()


def clean_trial(v):
    if not v:
        return None
    if any(n in v for n in NOPRICE):
        return None
    if "isn't available" in v or 'not available' in v:
        return 'No'
    return v.strip().rstrip('.')


def parse(path, url):
    h = open(path, encoding='utf-8', errors='ignore').read()
    o = {'url': url, 'slug': url.rstrip('/').split('/')[-1]}
    o['kind'] = 'company' if '/companies/' in url else 'person'

    m = re.search(r'<h1[^>]*>(.*?)</h1>', h)
    o['name'] = H.unescape(re.sub(r'<[^>]+>', '', m.group(1))).strip() if m else o['slug']

    m = re.search(r'uses (\d+) tools', re.sub(r'<!-- -->', '', h))
    o['tool_count'] = int(m.group(1)) if m else None

    # header block: name, role, "<name> uses N tools in their stack.", bio
    i = h.find('<h1')
    hdr = flat(h[i:i + 4000]) if i >= 0 else []
    o['role'] = hdr[1] if len(hdr) > 1 else None
    bio = None
    for j, p in enumerate(hdr):
        if 'tools in their stack' in p or 'tools in their stack.' in p:
            if j + 1 < len(hdr) and len(hdr[j + 1]) > 60:
                bio = hdr[j + 1]
            break
    if not bio:
        for p in hdr[2:]:
            if len(p) > 80:
                bio = p
                break
    o['bio'] = bio

    # sidebar: "About <first>" -> name, "<role> at <company>", "At <company>", company, company, desc
    o['company'] = o['company_desc'] = o['title_line'] = None
    k = h.find('About <!-- -->')
    if k > 0:
        sb = flat(h[k:k + 5000])
        for j, p in enumerate(sb):
            if ' at ' in p and j < 10 and len(p) < 90 and 'uses' not in p:
                o['title_line'] = p
                o['company'] = p.rsplit(' at ', 1)[1].strip()
                break
        for p in sb:
            if len(p) > 90 and '<' not in p:
                o['company_desc'] = p
                break

    # site's own "Top Categories"
    k = h.find('Top Categories')
    o['top_categories'] = []
    if k > 0:
        tc = flat(h[k:k + 2500])
        o['top_categories'] = [p for p in tc[1:12] if p != 'Top Categories' and len(p) < 60 and '<' not in p]

    # socials — ONLY from the profile's own Social block (class "inline-flex h-11").
    # The site footer links ColdIQ's founder socials on every page; a global href
    # scrape would stamp Michel Lieben's LinkedIn onto all 133 files.
    soc = collections.defaultdict(set)
    for u in re.findall(r'<a href="(https?://[^"]+)"[^>]*class="inline-flex h-11[^"]*"', h):
        low = u.lower()
        key = ('linkedin' if 'linkedin.com' in low else 'x' if ('//x.com' in low or 'twitter.com' in low)
               else 'youtube' if 'youtube.com' in low else 'instagram' if 'instagram.com' in low
               else 'tiktok' if 'tiktok.com' in low else None)
        if key:
            soc[key].add(u)

    def best(k):
        v = soc.get(k)
        if not v:
            return None
        return sorted(v, key=lambda u: (u.rstrip('/').count('/'), u.endswith('/'), len(u)))[0].rstrip('/')
    o['linkedin'] = best('linkedin')
    o['x'] = best('x')
    o['youtube'] = best('youtube')

    # tool cards
    anc = list(re.finditer(r'<a class="block w-full h-full" href="/tools/([a-z0-9\-]+)"', h))
    tools = []
    for i2, m in enumerate(anc):
        end = anc[i2 + 1].start() if i2 + 1 < len(anc) else m.start() + 9000
        parts = [p for p in flat(h[m.start():end]) if p != 'View']
        if not parts:
            continue
        d = {'slug': m.group(1), 'name': parts[0]}
        body, pricing, trial, cats, desc = parts[1:], None, None, [], []
        j = 0
        seen_meta = False
        while j < len(body):
            p = body[j]
            if p == 'Pricing:':
                pricing = body[j + 1] if j + 1 < len(body) else None
                seen_meta = True
                j += 2
                continue
            if p == 'Trial:':
                trial = body[j + 1] if j + 1 < len(body) else None
                seen_meta = True
                j += 2
                continue
            (cats if seen_meta else desc).append(p)
            j += 1
        d['description'] = ' '.join(desc).replace('\n', ' ').strip()
        d['pricing'] = clean_price(pricing)
        d['trial'] = clean_trial(trial)
        d['categories'] = [c for c in cats if 2 < len(c) < 60]
        tools.append(d)
    o['tools'] = tools
    return o


PRICE_RE = re.compile(r'\$([\d,]+(?:\.\d+)?)')


def monthly(t):
    if not t.get('pricing'):
        return None
    m = PRICE_RE.search(t['pricing'])
    return float(m.group(1).replace(',', '')) if m else None


def to_md(o, pulled):
    L = []
    who = o['name']
    L.append(f"# {who} — Tech Stack")
    L.append("")
    if o['kind'] == 'person':
        L.append(f"**Role:** {o.get('title_line') or o.get('role') or '-'}  ")
    else:
        L.append(f"**Company stack**  ")
    L.append(f"**Tools in stack:** {o['tool_count'] or len(o['tools'])}  ")
    L.append(f"**LinkedIn:** {o['linkedin'] or '-'}  ")
    L.append(f"**X:** {o['x'] or '-'}  ")
    if o.get('youtube'):
        L.append(f"**YouTube:** {o['youtube']}  ")
    L.append(f"**Source:** {o['url']}  ")
    L.append(f"**Pulled:** {pulled}")
    L.append("")
    if o.get('bio') or o.get('company_desc'):
        L.append("## Who")
        L.append("")
        if o.get('bio'):
            L.append(o['bio'])
            L.append("")
        if o.get('company') and o.get('company_desc'):
            L.append(f"**{o['company']}:** {o['company_desc']}")
            L.append("")

    cc = collections.Counter()
    for t in o['tools']:
        for c in t['categories']:
            cc[c] += 1
    if cc:
        L.append("## What this stack is weighted toward")
        L.append("")
        for c, n in cc.most_common(12):
            L.append(f"- {c} ({n})")
        L.append("")

    prices = [p for p in (monthly(t) for t in o['tools']) if p]
    if prices:
        L.append(f"**Visible entry-price total:** ${sum(prices):,.0f}/mo across {len(prices)} of {len(o['tools'])} tools (rest unpriced or enterprise).")
        L.append("")

    L.append("## Full stack")
    L.append("")
    L.append("| # | Tool | Pricing | Trial | Categories |")
    L.append("|---|---|---|---|---|")
    for i, t in enumerate(o['tools'], 1):
        cats = ", ".join(t['categories'][:4]) or "-"
        L.append(f"| {i} | [{t['name']}](https://coldiq.com/tools/{t['slug']}) | {t['pricing'] or '-'} | {t['trial'] or '-'} | {cats} |")
    L.append("")
    L.append("## Tool notes")
    L.append("")
    for t in o['tools']:
        L.append(f"**{t['name']}** — {t['description']}")
        L.append("")
    return "\n".join(L)
