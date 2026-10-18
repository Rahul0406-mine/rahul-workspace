"""Job search pipeline: find GTM hiring posts and job postings, clean them, save new ones to leads.json.

Order (decision 2026-10-10): opencli first (X search, LinkedIn jobs with filters), Exa only when an
opencli site fails or returns fewer than 5 relevant items, JobSpy alongside with no account.
Every opencli call goes through gates.py. Searches the daily limit leaves undone wait in the queue
inside leads.json and run first next time.

Usage (run with .venv-jobtools\\Scripts\\python.exe -I):
  leads.py                 full run
  leads.py --no-browser    JobSpy only (no account touched), plus Exa if asked
  leads.py --from DIR      dry run: read test_twitter.json, test_linkedin.json, test_jobspy.json from DIR
  leads.py --no-details    skip LinkedIn job-detail calls
Then: view.py builds leads.html.
"""
import argparse, datetime as dt, hashlib, json, random, re, sys, urllib.request
from pathlib import Path
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))  # -I drops the script dir
from gates import GateClosed, RadarLock, record_run, run_opencli, start_site, use_exa

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
LEADS = HERE / "leads.json"

TITLES = ["GTM Engineer", "Founding GTM Engineer", "Head of GTM"]
LI_LOCATIONS = ["United States", "European Union", "United Kingdom", "Canada", "Worldwide"]
JOBSPY_LOCATIONS = [("United States", "usa"), ("United Kingdom", "uk"), ("Canada", "canada")]
X_QUERIES = [  # GTM Engineer phrasing first, Founding GTM last (lower tier)
    '("GTM engineer" OR "go-to-market engineer") (hiring OR "we\'re hiring" OR "now hiring" OR "join us")',
    '"founding GTM engineer"',
    '("looking for a GTM engineer" OR "looking for a GTM" OR "need a GTM engineer")',
    '("founding GTM" OR "head of GTM") (hiring OR "we\'re hiring" OR "now hiring")',
    '"GTM engineer" (url:ashbyhq.com OR url:greenhouse.io OR url:lever.co)',  # posts that link a hiring page
    '"GTM engineer" ("DM me" OR "DMs open" OR "send me" OR "comment") -filter:replies',
    '("first GTM hire" OR "first GTM engineer" OR "founding GTM engineer") lang:en -filter:replies',
]
LI_POST_QUERIES = [  # Exa, every run: LinkedIn hiring posts, which opencli cannot search
    "We're hiring a GTM Engineer, DM me or apply in comments",
    "Hiring a founding GTM engineer, first GTM hire",
    "GTM Daily hiring GTM Engineer",
]
MIN_RELEVANT = 5  # fewer relevant items than this from an opencli site triggers the Exa fallback

GTM = re.compile(r"\bgtm\b|go[- ]to[- ]market", re.I)
ROLE = re.compile(r"(forward[- ]deployed gtm engineer|founding gtm engineer|founding gtm|head of gtm|"
                  r"lead gtm engineer|senior gtm engineer|gtm engineer(ing)?|go[- ]to[- ]market engineer|gtm lead)", re.I)
# First-person hiring language only; commentary like "founders are hiring GTM engineers" must not match.
HIRING = re.compile(r"we'?re hiring|we are hiring|now hiring|i'?m hiring|is hiring|#hiring|hiring:|"
                    r"\bhiring (our|for)\b|priority hire|first hire|join (us|our team)|open role|"
                    r"looking for (a|an|our)\b|apply (here|now|via|at)|who'?s hiring", re.I)
WARM = re.compile(r"advice|recommend|anyone know|who('?s| is) (good|the best)|need help with", re.I)
REMOTE = re.compile(r"\bremote\b|work from anywhere|\bwfh\b", re.I)
ONSITE = re.compile(r"hybrid|on[- ]?site|in[- ]office|office days|days a week in (the )?office", re.I)
PAY = re.compile(r"([$£€]\s?\d[\d,.]*\s?[kK]?(\s?[-–to]+\s?[$£€]?\s?\d[\d,.]*\s?[kK]?)?(\s?(OTE|base|/yr|a year|per year))?)|"
                 r"(\d[\d,.]*\s?[kK]?\s?[-–]\s?\d[\d,.]*\s?[kK]?\s?(£|€|USD|GBP|EUR))")
INDIA = re.compile(r"\bindia\b|bengaluru|bangalore|mumbai|hyderabad|chennai|pune|gurugram|gurgaon|noida|"
                   r"delhi|kolkata", re.I)
REQ = re.compile(r"(requirements|qualifications|what you('ll)? bring|you (have|bring)|must[- ]haves?|"
                 r"what we('re)? look(ing)? for)\s*:?", re.I)
NM = "not mentioned"
# Notes that report counts, not problems. LIMIT_NOTE: a daily cap did its job. Every other note is an error in runs.jsonl.
INFO_NOTE = re.compile(r"^(exa linkedin posts: \d+ in date|exa fallback for \w+: \d+ results|hiring page check: \d+ leads checked)$")
LIMIT_NOTE = re.compile(r"daily (run |call )?cap \d+ reached|would pass the daily cap")
EXA = {"calls": 0, "cost": 0.0}  # paid Exa use this run


def log(msg):
    print(f"[{dt.datetime.now():%H:%M:%S}] {msg}", flush=True)


# ---------- find ----------

def find_x(since, notes):
    rows = []
    try:
        start_site("twitter")
    except GateClosed as e:
        notes.append(str(e)); return rows, False
    for q in X_QUERIES:
        try:
            got = run_opencli("twitter", "search", [f"{q} since:{since}", "--product", "live", "--exclude", "retweets"], 30) or []
        except GateClosed as e:
            notes.append(str(e)); return rows, False
        rows += [x_row(t, "opencli x") for t in got]
    return rows, True


def x_row(t, src):
    card = t.get("card") or {}
    text = (t.get("text") or "") + ("\n" + card.get("title", "") + "\n" + card.get("description", "") if card else "")
    return dict(src=src, kind="tweet", url=t.get("url", ""), date=str(t.get("created_at", "")),
                poster="@" + str(t.get("author", "")), text=text, title="", company="", location="",
                card_title=card.get("title", ""))


def find_linkedin(queue, notes):
    rows, done = [], []
    try:
        start_site("linkedin")
    except GateClosed as e:
        notes.append(str(e)); return rows, done, False
    for title, loc in queue:
        try:
            got = run_opencli("linkedin", "search", [title, "--location", loc, "--date-posted", "week",
                                                     "--remote", "remote,hybrid,on-site"], 50) or []
        except GateClosed as e:
            notes.append(str(e)); break
        done.append([title, loc])
        rows += [li_row(j, f"opencli linkedin ({loc})") for j in got]
    return rows, done, bool(done)


def li_row(j, src):
    return dict(src=src, kind="job", url=str(j.get("url", "")).split("?")[0], date=str(j.get("listed", "")),
                poster="", text="", title=j.get("title", ""), company=j.get("company", ""),
                location=j.get("location", ""), pay=j.get("salary", ""))


def find_jobspy(notes):
    rows = []
    try:
        from jobspy import scrape_jobs
    except Exception as e:
        notes.append(f"jobspy not importable: {e}"); return rows
    for title in TITLES:
        for loc, country in JOBSPY_LOCATIONS:
            try:
                df = scrape_jobs(site_name=["linkedin", "indeed"], search_term=f'"{title}"', location=loc,
                                 results_wanted=20, hours_old=168, country_indeed=country,
                                 linkedin_fetch_description=True, verbose=0)
                rows += [js_row(r) for r in json.loads(df.to_json(orient="records"))]
            except Exception as e:
                notes.append(f"jobspy {title} / {loc}: {repr(e)[:150]}")
    return rows


def js_row(r):
    pay = ""
    if r.get("min_amount"):
        pay = f"{r.get('currency') or ''} {int(r['min_amount']):,} to {int(r.get('max_amount') or r['min_amount']):,} {r.get('interval') or ''}".strip()
    date = r.get("date_posted")
    if isinstance(date, (int, float)):
        date = dt.datetime.utcfromtimestamp(date / 1000).strftime("%Y-%m-%d")
    return dict(src=f"jobspy {r.get('site')}", kind="job", url=r.get("job_url", ""), date=str(date or ""),
                poster="", text=r.get("description") or "", title=r.get("title", ""), company=r.get("company", ""),
                location=r.get("location") or "", pay=pay, remote_flag=r.get("is_remote"))


def exa_search(body, notes, label):
    try:
        use_exa(1, f"leads {label}")
    except GateClosed as e:
        notes.append(str(e)); return []
    EXA["calls"] += 1
    try:
        key = json.load(open(ROOT / ".mcp.json"))["mcpServers"]["exa"]["headers"]["x-api-key"]
        req = urllib.request.Request("https://api.exa.ai/search", json.dumps(body).encode(),
                                     {"x-api-key": key, "Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req, timeout=90))
        EXA["cost"] += (r.get("costDollars") or {}).get("total", 0)
        return r.get("results", [])
    except Exception as e:
        notes.append(f"exa {label}: {repr(e)[:150]}"); return []


def find_linkedin_posts(since, notes):
    """Exa, every run: LinkedIn hiring posts. Exa dates are loose, so anything older than since is dropped."""
    rows = []
    for q in LI_POST_QUERIES:
        res = exa_search({"query": q, "includeDomains": ["linkedin.com/posts", "linkedin.com/feed"], "numResults": 25,
                          "startPublishedDate": f"{since}T00:00:00.000Z", "contents": {"text": {"maxCharacters": 3000}}},
                         notes, "linkedin posts")
        for r in res:
            date = str(r.get("publishedDate", ""))[:10]
            if not date or date < since: continue
            src = "exa gtm daily" if "/gtmdaily_" in r.get("url", "") else "exa linkedin posts"
            rows.append(dict(src=src, kind="post", url=r.get("url", ""), date=date, poster=r.get("author") or "",
                             text=(r.get("title") or "") + "\n" + (r.get("text") or ""), title=r.get("title") or "",
                             company="", location=""))
    notes.append(f"exa linkedin posts: {len(rows)} in date")
    return rows


def exa_fallback(which, since, notes):
    """One Exa call for the site that failed or came back thin."""
    if which == "x":
        body = {"query": "we're hiring a GTM Engineer", "category": "tweet"}
    else:
        body = {"query": "We're hiring a GTM Engineer to join our team", "includeDomains": ["linkedin.com/posts"]}
    body.update(numResults=25, startPublishedDate=f"{since}T00:00:00.000Z", contents={"text": {"maxCharacters": 3000}})
    res = exa_search(body, notes, which)
    notes.append(f"exa fallback for {which}: {len(res)} results")
    return [dict(src=f"exa {which}", kind="tweet" if which == "x" else "post", url=r.get("url", ""),
                 date=str(r.get("publishedDate", ""))[:10], poster=r.get("author") or "", text=r.get("text") or "",
                 title=r.get("title") or "", company="", location="") for r in res]


# ---------- clean ----------

def remote_tag(row):
    loc, text = row.get("location", ""), row.get("text", "")
    if "(Remote)" in loc: return "remote"
    if "(Hybrid)" in loc or "(On-site)" in loc: return "on site/hybrid"
    if row.get("remote_flag") and not re.search(r"hybrid", text, re.I): return "remote"
    if ONSITE.search(text) and not re.search(r"fully remote|100% remote", text, re.I): return "on site/hybrid"
    if REMOTE.search(text) or REMOTE.search(loc): return "remote"
    return NM


def find_pay(text):
    """First amount that looks like a salary: has k, or is 20,000 or more, and is not millions or billions."""
    for m in PAY.finditer(text or ""):
        if text[m.end():m.end() + 2].strip()[:1].upper() in ("M", "B"):
            continue
        amt = m.group(0)
        nums = [float(n.replace(",", "")) for n in re.findall(r"\d[\d,]*(?:\.\d+)?", amt)]
        if re.search(r"\d\s?[kK]\b", amt) or (nums and max(nums) >= 20000):
            return amt.strip()
    return NM


def company_from(row):
    """Company for a post: from the link card title ("Founding GTM at Acme | ...") when there is one."""
    m = re.search(r"\bat ([A-Z][\w.&' -]{1,40}?)\s*(\||$|\n|,| - )", row.get("card_title", ""))
    return m.group(1).strip() if m else ""


def requirements(text):
    m = REQ.search(text or "")
    if not m: return NM
    chunk = re.sub(r"\s+", " ", text[m.end():m.end() + 600]).strip()
    return chunk[:400] + ("..." if len(chunk) > 400 else "") if chunk else NM


def classify(row):
    """Return a lead dict, or None to drop."""
    text = row.get("text", "").replace("’", "'").replace("‘", "'")  # curly apostrophes break "we're hiring"
    if row["kind"] == "job":
        if not GTM.search(row.get("title", "")): return None
        lead_type, role = "job posting", row["title"]
    else:
        if not GTM.search(text): return None
        m = ROLE.search(text)
        if text.lstrip().startswith("@"):
            return None  # a reply in someone else's thread, not a post
        if HIRING.search(text) and m:
            lead_type = "hiring post"
        elif WARM.search(text):
            lead_type = "warm signal (not hiring)"
        else:
            return None  # opinion or commentary about GTM, no role
        role = m.group(0) if m else NM
    tag = remote_tag(row)
    loc = row.get("location") or NM
    india = bool(INDIA.search(loc)) or (row["kind"] != "job" and bool(INDIA.search(text)) and tag != "remote")
    if india and tag != "remote":
        return None  # India on site or hybrid: dropped (decision 2026-10-10)
    pay = row.get("pay") or find_pay(text)
    company = row.get("company") or company_from(row) or NM
    return dict(found=dt.date.today().isoformat(), posted=row.get("date") or NM, sources=[row["src"]],
                link=row.get("url") or NM, lead_type=lead_type, company=company, role=role,
                poster=row.get("poster") or NM, remote=tag, pay=pay, location=loc,
                india_based="yes" if india else "no", requirements=requirements(text),
                text=re.sub(r"\s+", " ", text)[:1500], poster_notes="", company_notes="", status="new")


def key_of(lead):
    url = re.sub(r"[?#].*$", "", lead["link"]).rstrip("/").lower()
    return url


def company_role(lead):
    if lead["company"] == NM and lead["poster"] != NM:  # a post with no company: same poster and role is one lead
        return ("poster", lead["poster"].lower(), re.sub(r"\W+", "", lead["role"].lower()))
    if lead["company"] == NM: return None
    return (re.sub(r"\W+", "", lead["company"].lower()), re.sub(r"\W+", "", lead["role"].lower()))


def merge(existing, fresh):
    by_url = {key_of(l): l for l in existing}
    by_cr = {company_role(l): l for l in existing if company_role(l)}
    by_text = {l["text"][:200]: l for l in existing if l["text"]}
    new = []
    for l in fresh:
        hit = by_url.get(key_of(l)) or (company_role(l) and by_cr.get(company_role(l))) or \
              (l["text"] and by_text.get(l["text"][:200]))
        if hit:
            for s in l["sources"]:
                if s not in hit["sources"]: hit["sources"].append(s)
            continue
        l["id"] = hashlib.sha1(key_of(l).encode()).hexdigest()[:10]
        by_url[key_of(l)] = l
        if company_role(l): by_cr[company_role(l)] = l
        if l["text"]: by_text[l["text"][:200]] = l
        new.append(l)
    return new


# ---------- details ----------

def add_details(leads, notes, cap=10):
    """LinkedIn job-detail for new opencli LinkedIn leads: description, remote type, requirements."""
    todo = [l for l in leads if l["link"].startswith("https://www.linkedin.com/jobs/view/") and not l["text"]]
    todo.sort(key=lambda l: (l["remote"] != "remote", l["india_based"] == "yes"))
    for l in todo[:cap]:
        try:
            d = run_opencli("linkedin", "job-detail", [l["link"]], 1)
        except GateClosed as e:
            notes.append(str(e)); break
        d = d[0] if isinstance(d, list) and d else d if isinstance(d, dict) else {}
        desc = d.get("description") or ""
        l["text"] = re.sub(r"\s+", " ", desc)[:1500]
        wt = str(d.get("workplace_type") or d.get("workplaceType") or "")
        if wt:
            l["remote"] = "remote" if "remote" in wt.lower() else "on site/hybrid"
        if l["pay"] == NM:
            l["pay"] = find_pay(desc)
        l["requirements"] = requirements(desc)
        if d.get("apply_url"): l["apply_link"] = d["apply_url"]


# ---------- hiring page check ----------

ATS_URL = re.compile(r"https?://(jobs\.ashbyhq\.com|(job-)?boards\.greenhouse\.io|jobs\.lever\.co)/[^\s)\]\"'<>]+", re.I)


def verify_ats(leads, notes):
    """Leads that link an Ashby, Greenhouse or Lever job: real posted date, remote type, location from the public board."""
    _sys.path.insert(0, str(ROOT / "Work" / "job-radar"))
    try:
        from radar import ats_board, board_jobs
    except Exception as e:
        notes.append(f"hiring page check off, radar.py not importable: {e}"); return
    boards, checked = {}, 0
    for l in leads:
        m = ATS_URL.search(l["link"]) or ATS_URL.search(l.get("text", ""))
        hit = ats_board(m.group(0).rstrip(".,")) if m else None
        if not hit: continue
        ats, slug, job_id = hit
        if (ats, slug) not in boards:
            boards[(ats, slug)] = board_jobs(ats, slug)
        job = next((j for j in boards[(ats, slug)] if str(j["id"]) == job_id), None)
        l["hiring_page"] = m.group(0); checked += 1
        if not job:
            l["verified"] = "no, not on the board"; l["status"] = "closed"; continue
        l["verified"] = "yes"
        l["posted"] = job["published"] or l["posted"]
        if l["company"] == NM: l["company"] = slug
        if l["role"] == NM: l["role"] = job["title"]
        if job["location"]: l["location"] = str(job["location"])
        r = str(job["remote"]).lower()
        if r in ("remote", "true"): l["remote"] = "remote"
        elif r in ("hybrid", "onsite", "on-site", "false"): l["remote"] = "on site/hybrid"
    notes.append(f"hiring page check: {checked} leads checked")


# ---------- main ----------

def load():
    if LEADS.exists():
        return json.load(open(LEADS, encoding="utf-8"))
    return {"queue": [], "leads": []}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="src_dir")
    ap.add_argument("--no-browser", action="store_true")
    ap.add_argument("--no-details", action="store_true")
    ap.add_argument("--days", type=int, default=7)
    ap.add_argument("--out", default=str(LEADS))
    a = ap.parse_args()
    since = (dt.date.today() - dt.timedelta(days=a.days)).isoformat()
    out = Path(a.out)
    db = json.load(open(out, encoding="utf-8")) if out.exists() else {"queue": [], "leads": []}
    notes, raw = [], []

    if a.src_dir:  # dry run on saved test files, no account touched
        d = Path(a.src_dir)
        raw += [x_row(t, "opencli x") for t in json.load(open(d / "test_twitter.json", encoding="utf-8"))["x"]]
        for q, rows in json.load(open(d / "test_linkedin.json", encoding="utf-8")).items():
            raw += [li_row(j, "opencli linkedin (no location)") for j in rows]
        for q, rows in json.load(open(d / "test_jobspy.json", encoding="utf-8")).items():
            if isinstance(rows, list): raw += [js_row(r) for r in rows]
    else:
        with RadarLock():
            if not a.no_browser:
                # X
                rows, ok = find_x(since, notes)
                relevant = [r for r in rows if classify(r)]
                log(f"opencli x: {len(rows)} tweets, {len(relevant)} relevant")
                raw += rows
                if not ok or len(relevant) < MIN_RELEVANT:
                    raw += exa_fallback("x", since, notes)
                # LinkedIn: queue first, then a fresh random order of every title and location
                combos = [[t, l] for t in TITLES for l in LI_LOCATIONS]
                random.shuffle(combos)
                queue = db.get("queue", []) + [c for c in combos if c not in db.get("queue", [])]
                rows, done, ok = find_linkedin(queue, notes)
                db["queue"] = [c for c in queue if c not in done]
                relevant = [r for r in rows if classify(r)]
                log(f"opencli linkedin: {len(done)} searches, {len(rows)} jobs, {len(relevant)} relevant, {len(db['queue'])} searches queued")
                raw += rows
                if not ok or len(relevant) < MIN_RELEVANT:
                    raw += exa_fallback("linkedin", since, notes)
            raw += find_linkedin_posts(since, notes)
            js = find_jobspy(notes)
            log(f"jobspy: {len(js)} jobs")
            raw += js

    fresh = [l for l in (classify(r) for r in raw) if l]
    new = merge(db["leads"], fresh)
    if not a.src_dir and not a.no_browser and not a.no_details:
        add_details(new, notes)
    if not a.src_dir:
        verify_ats(new, notes)
    db["leads"] += new
    db["last_run"] = dt.datetime.now().isoformat(timespec="seconds")
    db["last_notes"] = notes
    json.dump(db, open(out, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    log(f"raw {len(raw)}, kept {len(fresh)}, new {len(new)}, total {len(db['leads'])} -> {out}")
    for n in notes: log("note: " + n)
    if not a.src_dir:
        st = record_run("leads", len(raw), len(fresh), len(new), EXA["calls"], round(EXA["cost"], 4),
                        [n for n in notes if not INFO_NOTE.match(n) and not LIMIT_NOTE.search(n)],
                        [n for n in notes if LIMIT_NOTE.search(n)])
        log(f"run record: {st}")


if __name__ == "__main__":
    try:
        main()
    except (Exception, KeyboardInterrupt) as e:  # a stopped run still leaves its line; dry runs leave none
        if "--from" not in sys.argv:
            record_run("leads", 0, 0, 0, EXA["calls"], round(EXA["cost"], 4), [f"run stopped: {type(e).__name__}: {e}"])
        raise
