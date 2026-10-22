"""Company sourcing: pull accelerator and venture firm lists, pull the companies they back, merge into one list.

Usage (from this folder):
  python -I sourcing.py failory          accelerators from Failory country pages -> raw/failory.json
  python -I sourcing.py sources          build sources.json from raw/failory.json and raw/manual-sources.json
  python -I sourcing.py probe            check each source's website and look for its portfolio page
  python -I sourcing.py yc               Y Combinator companies from the yc-oss API -> raw/yc.json
  python -I sourcing.py merge            join raw/companies-*.json and raw/yc.json into companies.json
  python -I sourcing.py describe-sources    homepage description for every source -> sources.json
  python -I sourcing.py find-portfolio [N]  Tavily search inside each source's site for sources with no portfolio page
  python -I sourcing.py find-site [N]       Tavily search for sources whose website failed the site check
  python -I sourcing.py pull                companies from each portfolio page -> raw/companies-<source>.json
  python -I sourcing.py describe-companies  homepage description for companies with no one-liner -> raw/descriptions.json
The commands above need .venv-jobtools (BeautifulSoup, Selenium) and can be stopped and rerun; they skip done rows.

Rules (DEC-149): regions are the United States, Canada, Latin America and Europe; China, Japan, India,
Australia, New Zealand, Israel, Middle East and Africa are out. A field with no source stays empty.
"""
import datetime as dt, json, re, sys, time, urllib.error, urllib.request
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
RAW = HERE / "raw"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130 Safari/537.36"}
TODAY = dt.date.today().isoformat()

# Failory country page slug -> country name. Only countries inside the agreed regions.
FAILORY_COUNTRIES = {
    "united-states": "United States", "canada": "Canada", "puerto-rico": "Puerto Rico",
    "mexico": "Mexico", "brazil": "Brazil", "argentina": "Argentina", "chile": "Chile", "colombia": "Colombia",
    "united-kingdom": "United Kingdom", "ireland": "Ireland", "germany": "Germany", "france": "France",
    "the-netherlands": "Netherlands", "belgium": "Belgium", "luxembourg": "Luxembourg", "switzerland": "Switzerland",
    "austria": "Austria", "spain": "Spain", "portugal": "Portugal", "italy": "Italy", "denmark": "Denmark",
    "sweden": "Sweden", "norway": "Norway", "finland": "Finland", "estonia": "Estonia", "latvia": "Latvia",
    "lithuania": "Lithuania", "poland": "Poland", "czech-republic": "Czech Republic", "hungary": "Hungary",
    "bulgaria": "Bulgaria", "slovenia": "Slovenia", "cyprus": "Cyprus", "ukraine": "Ukraine",
}
# Failory city and state pages inside the regions, grouped by country. They list programs the capped
# country pages leave out. Sector pages are skipped: they carry no country.
FAILORY_PLACES = {
    "United States": "arizona arkansas atlanta austin baltimore berkeley boston boulder brooklyn california "
                     "charlotte chattanooga chicago cincinnati cleveland colorado connecticut dallas denver des-moines "
                     "detroit district-of-columbia durham florida hawaii houston illinois indiana indianapolis iowa "
                     "kansas-city kentucky little-rock los-angeles louisiana maine maryland massachusetts memphis "
                     "menlo-park miami michigan minneapolis minnesota missouri mountain-view nashville nevada "
                     "new-jersey new-orleans new-york north-carolina oakland ohio oregon orlando palo-alto "
                     "pennsylvania philadelphia pittsburgh portland princeton redwood-city rhode-island san-diego "
                     "san-francisco san-jose santa-monica seattle stanford st-louis sunnyvale tampa tennessee texas "
                     "utah virginia washington wisconsin",
    "Canada": "alberta british-columbia calgary montreal ontario ottawa quebec toronto vancouver",
    "United Kingdom": "london cambridge birmingham", "Ireland": "dublin",
    "Germany": "bayern berlin cologne frankfurt hamburg hessen munich nordrhein-westfalen",
    "France": "lyon marseille paris", "Netherlands": "amsterdam eindhoven noord-holland utrecht zuid-holland",
    "Belgium": "brussels gent", "Switzerland": "geneva zug zurich", "Austria": "vienna",
    "Spain": "barcelona madrid valencia", "Portugal": "lisbon", "Italy": "milan rome", "Denmark": "copenhagen",
    "Sweden": "stockholm", "Norway": "oslo", "Finland": "helsinki", "Estonia": "tallinn", "Lithuania": "vilnius",
    "Poland": "warsaw", "Czech Republic": "prague", "Hungary": "budapest", "Bulgaria": "sofia",
    "Slovenia": "ljubljana", "Mexico": "mexico-city", "Brazil": "sao-paulo", "Argentina": "buenos-aires",
    "Chile": "santiago", "Colombia": "bogota",
}
FAILORY_ROW = re.compile(
    r'<a href="([^"]+)"[^>]*class="startup-name">([^<]+)</a></td><td class="year">([^<]*)</td>'
    r'<td class="amount">([^<]*)</td><td class="amount">([^<]*)</td>')
# The top entries on each page are cards: a title link, then an info table with founded, investments, exits.
FAILORY_CARD = re.compile(r'class="failory-card-title"[^>]*>\s*\d+\.\s*<a href="([^"]+)"[^>]*>([^<]+)</a>(.*?)(?=failory-card-title|$)', re.S)


def card_value(block, label):
    m = re.search(r'<td class="label">[^<]*' + label + r'</td><td class="value">([^<]*)</td>', block)
    return m.group(1) if m else ""

IN_REGION = set(FAILORY_COUNTRIES.values()) | {
    "USA", "America", "Canada", "Peru", "Uruguay", "Ecuador", "Venezuela", "Bolivia", "Paraguay", "Costa Rica",
    "Panama", "Guatemala", "Dominican Republic", "Greece", "Croatia", "Romania", "Serbia", "Slovakia", "Iceland",
    "Malta", "Monaco", "Liechtenstein", "Andorra", "Bosnia and Herzegovina", "Albania", "North Macedonia",
    "Montenegro", "Moldova", "Belarus", "UK", "England", "Scotland", "Wales", "Northern Ireland"}
OUT_REGION = {"China", "Japan", "India", "Australia", "New Zealand", "Israel", "United Arab Emirates", "Saudi Arabia",
              "Qatar", "Egypt", "Nigeria", "Kenya", "South Africa", "Singapore", "Hong Kong", "South Korea", "Taiwan",
              "Indonesia", "Vietnam", "Philippines", "Malaysia", "Pakistan", "Turkey", "Russia", "Thailand",
              "Bangladesh", "Sri Lanka", "Jordan", "Lebanon", "Morocco", "Ghana", "Rwanda", "Uganda", "Oman"}


def fetch(url, timeout=40, hops=3):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read().decode("utf-8", errors="ignore")
    except urllib.error.HTTPError as e:  # Python 3.10 urllib does not follow 308
        if e.code == 308 and hops and e.headers.get("Location"):
            from urllib.parse import urljoin
            return fetch(urljoin(url, e.headers["Location"]), timeout, hops - 1)
        raise


def domain(url):
    if not url:
        return ""
    if "://" not in url:
        url = "http://" + url
    host = urlparse(url).netloc.lower().split(":")[0]
    return host[4:] if host.startswith("www.") else host


def clean_url(url):
    return re.sub(r"[?&]ref=failory$", "", url or "").strip()


def num(text):
    text = (text or "").strip().replace(",", "")
    return int(text) if text.isdigit() else None


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")


def load(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def cmd_failory():
    out, log = [], []
    pages = dict(FAILORY_COUNTRIES)
    for country, slugs in FAILORY_PLACES.items():
        pages.update({s: country for s in slugs.split()})
    for slug, country in pages.items():
        url = f"https://www.failory.com/startups/{slug}-accelerators-incubators"
        try:
            page = fetch(url)
        except Exception as e:
            log.append({"page": url, "error": str(e)})
            print(f"fail {slug}: {e}")
            continue
        rows = FAILORY_ROW.findall(page)
        for link, name, block in FAILORY_CARD.findall(page):
            rows.append((link, name, card_value(block, "Year Founded"), card_value(block, "of Investments"),
                         card_value(block, "of Exits")))
        for link, name, year, inv, exits in rows:
            out.append({"name": name.strip(), "website": clean_url(link), "country": country,
                        "founded": num(year), "investments": num(inv), "exits": num(exits), "source_page": url})
        log.append({"page": url, "rows": len(rows)})
        print(f"{slug}: {len(rows)}")
        time.sleep(3)
    save(RAW / "failory.json", {"checked": TODAY, "log": log, "rows": out})
    print(f"total rows {len(out)}")


def cmd_sources():
    """One record per source, matched by website domain. Failory rows plus hand added rows."""
    by_key = {}
    feeds = [(r, "failory") for r in load(RAW / "failory.json", {"rows": []})["rows"]]
    feeds += [(r, r.get("found_in", "manual")) for r in load(RAW / "manual-sources.json", [])]
    for r, origin in feeds:
        key = domain(r.get("website")) or r["name"].lower()
        rec = by_key.get(key)
        if not rec:
            rec = by_key[key] = {
                "name": r["name"], "type": r.get("type", "accelerator or incubator"), "website": r.get("website", ""),
                "portfolio_url": r.get("portfolio_url", ""), "countries": [], "founded": r.get("founded"),
                "investments": r.get("investments"), "exits": r.get("exits"),
                "recent_deals": r.get("recent_deals"), "found_in": [], "site_ok": None,
                "fetch_method": "", "company_count": None, "checked": TODAY, "notes": r.get("notes", "")}
        if r.get("country") and r["country"] not in rec["countries"]:
            rec["countries"].append(r["country"])
        src = r.get("source_page") or origin
        if src not in rec["found_in"]:
            rec["found_in"].append(src)
        # Programs that share a domain (Techstars Toronto, techstars.com) keep the name of the biggest row.
        if (r.get("investments") or 0) > (rec["investments"] or 0):
            rec["name"], rec["website"] = r["name"], r.get("website", rec["website"])
        for k in ("investments", "exits", "founded"):
            if r.get(k) is not None and (rec[k] is None or (k != "founded" and r[k] > rec[k])):
                rec[k] = r[k]
        for k in ("type", "portfolio_url", "notes", "recent_deals"):
            if r.get(k) and origin != "failory":
                rec[k] = r[k]
    old = {domain(s["website"]) or s["name"].lower(): s for s in load(HERE / "sources.json", [])}
    for key, rec in by_key.items():  # keep work done on earlier runs
        prev = old.get(key)
        if prev:
            for k in ("portfolio_url", "fetch_method", "company_count", "notes", "site_ok"):
                rec[k] = rec[k] if rec[k] not in (None, "") else prev.get(k)
    rows = sorted(by_key.values(), key=lambda s: (-(s["recent_deals"] or 0), -(s["investments"] or 0)))
    save(HERE / "sources.json", rows)
    print(f"sources {len(rows)}")


PORTFOLIO_PATHS = ["portfolio", "companies", "startups", "our-portfolio", "portfolio-companies", "investments",
                   "our-companies", "portfolio/companies"]


def probe_one(src):
    """Is the website up, and which common path holds the portfolio? Free plain requests, no search."""
    site = src["website"].rstrip("/")
    try:
        fetch(site, timeout=15)
        src["site_ok"] = True
    except Exception as e:
        src["site_ok"] = False
        src["notes"] = (src["notes"] + "; " if src["notes"] else "") + f"site check failed: {str(e)[:80]}"
        return src
    if src["portfolio_url"]:
        return src
    root = f"{urlparse(site).scheme}://{urlparse(site).netloc}"
    for p in PORTFOLIO_PATHS:
        url = f"{root}/{p}"
        try:
            page = fetch(url, timeout=15)
        except Exception:
            continue
        if len(page) > 3000 and re.search(r"portfolio|companies|startups", page[:200000], re.I):
            src["portfolio_url"] = url
            break
    return src


def cmd_probe():
    from concurrent.futures import ThreadPoolExecutor
    rows = load(HERE / "sources.json", [])
    todo = [s for s in rows if s["site_ok"] is None]
    with ThreadPoolExecutor(max_workers=8) as pool:
        for i, _ in enumerate(pool.map(probe_one, todo), 1):
            if i % 100 == 0:
                print(f"probed {i} of {len(todo)}", flush=True)
                save(HERE / "sources.json", rows)
    save(HERE / "sources.json", rows)
    print(f"site ok {sum(1 for s in rows if s['site_ok'])}, portfolio page found "
          f"{sum(1 for s in rows if s['portfolio_url'])}, of {len(rows)}")


def region_of(countries):
    if not countries:
        return "unknown"
    if any(c in IN_REGION for c in countries):
        return "in"
    if any(c in OUT_REGION for c in countries):
        return "out"
    return "unknown"


YC_STATUS = {"Active": "active", "Inactive": "shut down", "Acquired": "acquired", "Public": "public"}


def cmd_yc():
    meta = json.loads(fetch("https://yc-oss.github.io/api/meta.json"))
    data = json.loads(fetch("https://yc-oss.github.io/api/companies/all.json", timeout=120))
    rows = []
    for c in data:
        locs = [l.strip() for l in (c.get("all_locations") or "").split(";") if l.strip()]
        countries = sorted({l.split(",")[-1].strip() for l in locs})
        launched = c.get("launched_at")
        rows.append({
            "name": c.get("name"), "website": c.get("website") if domain(c.get("website")) else "", "one_liner": c.get("one_liner") or "",
            "location": "; ".join(locs), "countries": countries, "founded": None,
            "status": YC_STATUS.get(c.get("status"), "unknown"), "team_size": c.get("team_size"),
            "hiring": c.get("isHiring"), "stage": c.get("stage") or "", "industry": c.get("industry") or "",
            "subindustry": (c.get("subindustry") or "").split("->")[-1].strip(), "tags": c.get("tags") or [],
            "remote": next((r for r in ("Fully Remote", "Partly Remote") if r in (c.get("regions") or [])), ""),
            "backers": [{"source": "Y Combinator", "batch_or_round": c.get("batch") or "", "link": c.get("url") or ""}],
            "first_seen": dt.date.fromtimestamp(launched).isoformat() if launched else None})
    save(RAW / "yc.json", {"checked": TODAY, "yc_oss_updated": meta.get("last_updated"),
                           "expected": meta["companies"]["all"]["count"], "rows": rows})
    print(f"yc {len(rows)} of {meta['companies']['all']['count']}")


def cmd_merge():
    feeds = [RAW / "yc.json"] + sorted(RAW.glob("companies-*.json"))
    by_key, order = {}, []
    for f in feeds:
        if not f.exists():
            continue
        for r in load(f, {"rows": []})["rows"]:
            key = domain(r.get("website")) or ("name:" + (r.get("name") or "").lower())
            rec = by_key.get(key)
            if not rec:
                rec = by_key[key] = {k: r.get(k) for k in (
                    "name", "website", "one_liner", "location", "countries", "founded", "status", "team_size",
                    "hiring", "stage", "industry", "subindustry", "tags", "remote")}
                rec["backers"], rec["checked"] = [], TODAY
                order.append(key)
            else:
                for k, v in r.items():
                    if k != "backers" and v not in (None, "", []) and rec.get(k) in (None, "", [], "unknown"):
                        rec[k] = v
            for b in r.get("backers", []):
                if b not in rec["backers"]:
                    rec["backers"].append(b)
    rows = [by_key[k] for k in order]
    for rec in rows:
        rec["countries"] = rec.get("countries") or []
        rec["status"] = rec.get("status") or "unknown"
        rec["region"] = region_of(rec["countries"])
    descs = load(RAW / "descriptions.json", {})
    for rec in rows:
        d = descs.get(domain(rec.get("website")))
        if d and not rec.get("one_liner"):
            rec["description"], rec["description_from"] = d["description"], d["from"]
    save(HERE / "companies.json", rows)
    print(f"companies {len(rows)}")


# ---- Descriptions: the site's own meta description, Open Graph or Twitter description, else the page title.

DESC_TAGS = [("name", "description"), ("property", "og:description"), ("name", "twitter:description")]


def page_description(page):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(page[:500000], "html.parser")
    for attr, val in DESC_TAGS:
        tag = soup.find("meta", attrs={attr: re.compile(f"^{re.escape(val)}$", re.I)})
        text = " ".join((tag.get("content") or "").split()) if tag else ""
        if text:
            return text[:400], val
    title = " ".join(soup.title.get_text().split()) if soup.title else ""
    return (title[:200], "title") if title else ("", "")


def describe_url(url):
    try:
        page = fetch(url, timeout=20)
    except Exception as e:
        return f"not found: {str(e)[:80]}", ""
    text, kind = page_description(page)
    return (text, kind) if text else ("not found: no description on homepage", "")


def run_pool(todo, work, apply, checkpoint, label, workers=8, every=100):
    """Run work(item) in threads; apply(item, result) and checkpoint() run in the main thread only."""
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, (item, res) in enumerate(zip(todo, pool.map(work, todo)), 1):
            apply(item, res)
            if i % every == 0:
                print(f"{label} {i} of {len(todo)}", flush=True)
                checkpoint()
    checkpoint()


def cmd_describe_sources():
    rows = load(HERE / "sources.json", [])

    def work(s):
        if s.get("site_ok") is False:
            return "not found: site down", ""
        return describe_url(s["website"])

    def apply(s, res):
        s["description"], s["description_from"] = res

    todo = [s for s in rows if not s.get("description")]
    run_pool(todo, work, apply, lambda: save(HERE / "sources.json", rows), "described")
    found = sum(1 for s in rows if not s["description"].startswith("not found"))
    print(f"sources with a description {found} of {len(rows)}")


def cmd_describe_companies():
    """Homepage description for every company in companies.json without a one-liner -> raw/descriptions.json."""
    rows = load(HERE / "companies.json", [])
    descs = load(RAW / "descriptions.json", {})
    todo = sorted({domain(c["website"]) for c in rows if not c.get("one_liner") and domain(c.get("website"))} - set(descs))

    def apply(d, res):
        descs[d] = {"description": res[0], "from": res[1]}

    run_pool(todo, lambda d: describe_url(f"https://{d}"), apply, lambda: save(RAW / "descriptions.json", descs),
             "described", workers=12, every=250)
    found = sum(1 for v in descs.values() if not v["description"].startswith("not found"))
    print(f"company descriptions found {found} of {len(descs)}")


# ---- Tavily search (paid, DEC-153): five calls at a time, key read from the workspace .mcp.json at run time,
# every result logged to raw/tavily-results.jsonl, stop after 10 errors in a row or at the credit ceiling.

PORTFOLIO_WORDS = re.compile(r"portfolio|compan|startup|investment|alumni|founders|cohort|ventures", re.I)
TAVILY_CEILING = 990
LIMIT = None  # optional third argument: run only the first N rows (hand check)


def tavily_key():
    mcp = json.loads((HERE.parents[1] / ".mcp.json").read_text(encoding="utf-8-sig"))
    return mcp["mcpServers"]["tavily"]["headers"]["Authorization"]


def tavily_used(key):
    req = urllib.request.Request("https://api.tavily.com/usage", headers={"Authorization": key, **UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())["account"]["plan_usage"]


def tavily_search(key, query, domains=None):
    body = {"query": query, "search_depth": "basic", "max_results": 5}
    if domains:
        body["include_domains"] = domains
    req = urllib.request.Request("https://api.tavily.com/search", data=json.dumps(body).encode(),
                                 headers={"Authorization": key, "Content-Type": "application/json", **UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read()).get("results", [])
    except Exception as e:
        return e


def tavily_run(todo, query_of, apply, rows, label):
    """query_of(row) -> (query, domains or None); apply(row, results or exception) runs in the main thread."""
    from concurrent.futures import ThreadPoolExecutor
    key = tavily_key()
    used = tavily_used(key)
    room = max(0, TAVILY_CEILING - used)
    print(f"credits used before {used}; {len(todo)} to search, room for {room}", flush=True)
    todo = todo[:min(LIMIT or len(todo), room)]
    errors = 0
    with open(RAW / "tavily-results.jsonl", "a", encoding="utf-8") as log:
        for start in range(0, len(todo), 5):
            batch = todo[start:start + 5]
            queries = [query_of(s) for s in batch]
            with ThreadPoolExecutor(max_workers=5) as pool:
                results = list(pool.map(lambda q: tavily_search(key, *q), queries))
            for s, q, res in zip(batch, queries, results):
                bad = isinstance(res, Exception)
                log.write(json.dumps({"run": label, "name": s["name"], "query": q[0], "domains": q[1],
                                      "error": str(res)[:120] if bad else "",
                                      "results": [] if bad else [{"url": r.get("url"), "title": r.get("title"),
                                                                  "content": (r.get("content") or "")[:300]}
                                                                 for r in res]}, ensure_ascii=False) + "\n")
                apply(s, res)
                errors = errors + 1 if bad else 0
            done = start + len(batch)
            if done % 25 == 0 or done == len(todo):
                print(f"{label} {done} of {len(todo)}", flush=True)
                save(HERE / "sources.json", rows)
                log.flush()
            if errors >= 10:
                print(f"stopped: 10 errors in a row, last: {res}", flush=True)
                break
            if done % 100 == 0 and tavily_used(key) >= TAVILY_CEILING:
                print("stopped: credit ceiling reached", flush=True)
                break
    save(HERE / "sources.json", rows)
    print(f"credits used after {tavily_used(key)}", flush=True)


# ---- Missing portfolio pages: one Tavily search per source inside its own domain; a hit must be on that domain
# and its path must carry a portfolio word. Earlier runs used free Brave and DuckDuckGo search (DEC-151).

LISTING_NAMES = set(PORTFOLIO_PATHS) | {"alumni", "cohort", "cohorts", "founders", "portfolio-company"}


ARTICLE_PARTS = {"blog", "blogs", "news", "post", "posts", "resources", "insights", "media", "press", "article",
                 "articles", "case-study", "stories", "events", "podcast", "tag", "category"}


def pick_portfolio(urls, own):
    """A listing page (last path part is a portfolio word, such as /portfolio) beats a single company detail page.
    Blog and news articles are dropped: the last path part must be short (three words at most) and carry the word."""
    def last_part(u):
        return urlparse(u).path.rstrip("/").split("/")[-1].split(".")[0].lower()

    def listing_like(u):
        parts = [p.lower() for p in urlparse(u).path.split("/") if p]
        return (parts and not ARTICLE_PARTS & set(parts) and len(last_part(u).split("-")) <= 3
                and PORTFOLIO_WORDS.search(last_part(u)))
    hits = [u for u in urls if (domain(u) == own or domain(u).endswith("." + own)) and listing_like(u)]
    hits.sort(key=lambda u: (last_part(u) not in LISTING_NAMES, len(urlparse(u).path)))
    return hits[0] if hits else ""


def cmd_find_portfolio():
    rows = load(HERE / "sources.json", [])
    todo = [s for s in rows if s.get("site_ok") and not s.get("portfolio_url") and not s.get("portfolio_search")]

    def apply(s, res):
        if isinstance(res, Exception):
            s["portfolio_search"] = f"search failed: {str(res)[:60]}"
            return
        s["portfolio_search"] = f"tavily {TODAY}"
        hit = pick_portfolio([r["url"] for r in res], domain(s["website"]))
        if hit:
            s["portfolio_url"] = hit

    tavily_run(todo, lambda s: (f"{s['name']} portfolio companies", [domain(s["website"])]), apply, rows, "searched")
    print(f"portfolio page found {sum(1 for s in rows if s.get('portfolio_url'))} of {len(rows)}")


# ---- Dead websites: one Tavily search per source whose site check failed. A result is the current website when
# its domain carries a word of the source's name and is not a directory site; else shut down when a result says so.

NAME_STOP = set("""the and for accelerator accelerators incubator incubators program programme ventures venture capital
fund funds partners startup startups labs lab hub innovation center centre group technology technologies foundation
network institute university college school business""".split())
SHUT_WORDS = re.compile(r"shut(?:ting)? down|closed (?:its|their) doors|ceased operations|wound down|winding down|"
                        r"no longer (?:operat|accept|active)|has closed|was closed|discontinued", re.I)


def cmd_find_site():
    rows = load(HERE / "sources.json", [])
    todo = [s for s in rows if s.get("site_ok") is False and not s.get("site_search")]

    def query_of(s):
        kind = "venture capital" if s.get("type") == "venture firm" else "accelerator"
        return f"{s['name']} {kind}", None

    def apply(s, res):
        if isinstance(res, Exception):
            s["site_search"] = f"search failed: {str(res)[:60]}"
            return
        words = {w for w in re.findall(r"[a-z0-9]+", s["name"].lower()) if len(w) >= 3 and w not in NAME_STOP}
        old = domain(s["website"])
        site = next((r["url"] for r in res if not skip_domain(domain(r["url"]))
                     and any(w in domain(r["url"]).replace("-", "") for w in words)), "")
        shut = next((r["url"] for r in res if SHUT_WORDS.search(f"{r.get('title')} {r.get('content')}")), "")
        if site:
            root = f"{urlparse(site).scheme}://{urlparse(site).netloc}"
            s["site_search"] = f"{'same site' if domain(root) == old else 'new site'} {root}"
            if domain(root) != old:
                s["website_old"], s["website"] = s["website"], root
            probe_one(s)  # free site check and common portfolio paths
            if s["site_ok"]:
                s["description"], s["description_from"] = describe_url(s["website"])
        elif shut:
            s["site_search"] = f"shut down {shut}"
        else:
            s["site_search"] = "not found"

    tavily_run(todo, query_of, apply, rows, "searched")
    found = sum(1 for s in rows if str(s.get("site_search", "")).startswith(("new site", "same site")) and s["site_ok"])
    print(f"dead sites now working {found} of {len(todo)}")


# ---- Pull companies from portfolio pages: outbound links to company homepages.
# Fetch order: plain request (with detail pages followed), then headless Chrome, then the Jina reader.

SKIP_ROOTS = set("""linkedin.com twitter.com x.com facebook.com instagram.com youtube.com youtu.be tiktok.com
medium.com substack.com github.com google.com apple.com microsoft.com crunchbase.com pitchbook.com angel.co
wellfound.com techcrunch.com forbes.com bloomberg.com wsj.com nytimes.com reuters.com wikipedia.org wix.com
squarespace.com webflow.com webflow.io wordpress.com wordpress.org hubspot.com mailchimp.com typeform.com
calendly.com zoom.us vimeo.com spotify.com soundcloud.com eventbrite.com meetup.com notion.so notion.site
airtable.com getro.com getro.org cloudflare.com gstatic.com googleapis.com jquery.com w3.org schema.org bit.ly
goo.gl t.co lnkd.in slack.com discord.gg discord.com whatsapp.com wa.me t.me amazon.com netlify.app vercel.app
framer.com framer.website linktr.ee glassdoor.com indeed.com lever.co greenhouse.io ashbyhq.com workable.com
pinterest.com reddit.com threads.net bsky.app gravatar.com cookiebot.com onetrust.com intercom.io hsforms.com
dropbox.com issuu.com flickr.com termly.io iubenda.com eepurl.com list-manage.com forms.gle shopify.com
prnewswire.com businesswire.com globenewswire.com venturebeat.com wired.com theverge.com cnbc.com ft.com
sifted.eu axios.com fortune.com inc.com entrepreneur.com fastcompany.com businessinsider.com tracxn.com
dealroom.co cbinsights.com f6s.com gust.com startupblink.com failory.com ycombinator.com""".split())
GENERIC_NAMES = re.compile(r"^(visit|website|learn more|read more|view|more|link|open|go to|see more|details|www)\b", re.I)
PULL_FIELDS = ("pull_pass", "fetch_method", "company_count", "pull_note")


def skip_domain(d):
    return (any(d == r or d.endswith("." + r) for r in SKIP_ROOTS)
            or d.endswith((".gov", ".edu", ".mil")) or "." not in d)


def links_to_companies(links, base, own):
    """links: (text, href, img_alt). Keep one record per outbound company homepage domain."""
    from urllib.parse import urljoin
    found, internal = {}, set()
    for text, href, alt in links:
        href = urljoin(base, (href or "").strip())
        if not href.startswith("http"):
            continue
        d = domain(href)
        if not d:
            continue
        if d == own or d.endswith("." + own):
            internal.add(href.split("#")[0].split("?")[0].rstrip("/"))
            continue
        path = urlparse(href).path.strip("/")
        if skip_domain(d) or d in found or path.count("/") > 0:
            continue  # deeper paths are news, posts or profiles, not company homepages
        name = " ".join((text or "").split())
        if not name or len(name) > 60 or GENERIC_NAMES.match(name):
            name = " ".join((alt or "").split())
            name = "" if len(name) > 60 or re.search(r"\blogo\b", name, re.I) and len(name) > 40 else name
        name = re.sub(r"\s*\blogo\b\s*", " ", name, flags=re.I).strip()
        found[d] = {"name": name or d, "website": f"https://{d}"}
    return list(found.values()), internal


def html_links(page):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(page, "html.parser")
    out = []
    for a in soup.find_all("a", href=True):
        img = a.find("img")
        out.append((a.get_text(" "), a["href"], img.get("alt") if img else ""))
    return out


def detail_companies(internal, portfolio_url, own):
    """Portfolios that link each company to its own page on the source site: read up to 400 of those pages."""
    base = urlparse(portfolio_url).path.rstrip("/")
    pages = sorted(u for u in internal if base and urlparse(u).path.startswith(base + "/")
                   and urlparse(u).path.count("/") == base.count("/") + 1)[:400]
    if len(pages) < 5:
        return []

    def one(u):
        try:
            page = fetch(u, timeout=20)
        except Exception:
            return None
        recs, _ = links_to_companies(html_links(page), u, own)
        if not recs:
            return None
        from bs4 import BeautifulSoup
        h1 = BeautifulSoup(page, "html.parser").find("h1")
        name = " ".join(h1.get_text(" ").split()) if h1 else ""
        rec = recs[0]
        if name and len(name) <= 60:
            rec["name"] = name
        return rec

    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=6) as pool:
        recs = [r for r in pool.map(one, pages) if r]
    seen, out = set(), []
    for r in recs:  # the same footer link on every detail page is not a company
        if r["website"] not in seen:
            seen.add(r["website"])
            out.append(r)
    common = {r["website"] for r in recs if sum(x["website"] == r["website"] for x in recs) > max(3, len(recs) // 4)}
    return [r for r in out if r["website"] not in common]


def pull_plain(s):
    own = domain(s["website"])
    try:
        page = fetch(s["portfolio_url"], timeout=30)
    except Exception as e:
        return [], f"plain fetch failed: {str(e)[:60]}"
    recs, internal = links_to_companies(html_links(page), s["portfolio_url"], own)
    if len(recs) < 5:
        more = detail_companies(internal, s["portfolio_url"], own)
        if len(more) > len(recs):
            return more, "plain+detail pages"
    return recs, "plain"


def write_pull(s, recs, method, note=""):
    slug = re.sub(r"[^a-z0-9]+", "-", domain(s["website"]) or s["name"].lower()).strip("-")
    rows = [{"name": r["name"], "website": r["website"], "one_liner": "", "status": "unknown",
             "backers": [{"source": s["name"], "batch_or_round": "", "link": s["portfolio_url"]}]} for r in recs]
    if rows:
        save(RAW / f"companies-{slug}.json", {"checked": TODAY, "source": s["name"], "rows": rows})
    s["company_count"], s["fetch_method"], s["pull_note"] = len(rows), method if rows else "", note


def cmd_pull():
    """Pass 1 plain for every portfolio page; pass 2 headless Chrome and pass 3 Jina reader for pages under 5 companies."""
    rows = load(HERE / "sources.json", [])
    path = HERE / "sources.json"
    rows.sort(key=lambda s: (-(s.get("investments") or 0), -(s.get("recent_deals") or 0)))
    for s in rows:  # sources with nothing to pull get their reason now
        if not s.get("portfolio_url") and s.get("company_count") is None:
            reason = "site down" if s.get("site_ok") is False else "no portfolio page found"
            s.update(company_count=0, fetch_method="", pull_note=reason, pull_pass=3)
    if any(domain(s["website"]) == "ycombinator.com" for s in rows):
        for s in rows:
            if domain(s["website"]) == "ycombinator.com":
                s.update(company_count=None, fetch_method="yc-oss API", pull_note="see raw/yc.json", pull_pass=3)

    todo = [s for s in rows if s.get("portfolio_url") and not s.get("pull_pass")]
    print(f"pass 1 plain: {len(todo)} pages", flush=True)

    def apply(s, res):
        recs, method = res
        write_pull(s, recs, method, "" if recs else method)
        s["pull_pass"] = 1

    run_pool(todo, pull_plain, apply, lambda: save(path, rows), "pulled", workers=8, every=25)

    weak = [s for s in rows if s.get("pull_pass") == 1 and (s.get("company_count") or 0) < 5]
    print(f"pass 2 headless Chrome: {len(weak)} pages", flush=True)
    if weak:
        from selenium import webdriver
        opts = webdriver.ChromeOptions()
        opts.add_argument("--headless=new")
        opts.add_argument("--user-agent=" + UA["User-Agent"])
        driver = webdriver.Chrome(options=opts)
        driver.set_page_load_timeout(40)
        for i, s in enumerate(weak, 1):
            try:
                driver.get(s["portfolio_url"])
                time.sleep(4)
                for _ in range(4):  # scroll so lazy lists load
                    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
                    time.sleep(1.5)
                recs, _ = links_to_companies(html_links(driver.page_source), s["portfolio_url"], domain(s["website"]))
                if len(recs) > (s.get("company_count") or 0):
                    write_pull(s, recs, "headless")
                elif not s.get("company_count"):
                    s["pull_note"] = "headless: no company links"
            except Exception as e:
                if not s.get("company_count"):
                    s["pull_note"] = f"headless failed: {str(e).splitlines()[0][:60]}"
            s["pull_pass"] = 2
            if i % 10 == 0:
                print(f"headless {i} of {len(weak)}", flush=True)
                save(path, rows)
        driver.quit()
        save(path, rows)

    weak = [s for s in rows if s.get("pull_pass") == 2 and (s.get("company_count") or 0) < 5]
    print(f"pass 3 Jina reader: {len(weak)} pages", flush=True)
    md_link = re.compile(r"\[([^\]]*)\]\((https?://[^)\s]+)")
    for i, s in enumerate(weak, 1):
        try:
            text = fetch("https://r.jina.ai/" + s["portfolio_url"], timeout=60)
            links = [(re.sub(r"!\[[^\]]*\]", "", t), h, "") for t, h in md_link.findall(text)]
            recs, _ = links_to_companies(links, s["portfolio_url"], domain(s["website"]))
            if len(recs) > (s.get("company_count") or 0):
                write_pull(s, recs, "jina reader")
            elif not s.get("company_count"):
                s["pull_note"] = "no company links found (plain, headless, jina)"
        except Exception as e:
            if not s.get("company_count"):
                s["pull_note"] = f"jina failed: {str(e)[:60]}"
        s["pull_pass"] = 3
        if i % 10 == 0:
            print(f"jina {i} of {len(weak)}", flush=True)
            save(path, rows)
        time.sleep(3)
    for s in rows:
        s["pull_pass"] = s.get("pull_pass") or 3
    save(path, rows)
    got = [s for s in rows if s.get("company_count")]
    print(f"sources with companies {len(got)}, companies pulled {sum(s['company_count'] for s in got)}")


if __name__ == "__main__":
    cmds = {"failory": cmd_failory, "sources": cmd_sources, "probe": cmd_probe, "yc": cmd_yc, "merge": cmd_merge,
            "describe-sources": cmd_describe_sources, "find-portfolio": cmd_find_portfolio, "pull": cmd_pull,
            "describe-companies": cmd_describe_companies, "find-site": cmd_find_site}
    if len(sys.argv) not in (2, 3) or sys.argv[1] not in cmds:
        sys.exit(__doc__)
    LIMIT = int(sys.argv[2]) if len(sys.argv) == 3 else None
    cmds[sys.argv[1]]()
