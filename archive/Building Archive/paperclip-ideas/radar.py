"""GTM Engineer job radar. One run = one dated digest in digests/.

Two feeds:
  1. Jobs: Exa queries per source (templates tested 2026-10-06, see README.md),
     then every ATS link (Ashby/Greenhouse/Lever) is checked against the ATS's own
     public API for the real publish date, because Exa has no date for most ATS pages.
  2. Funded startups: Exa news search for fresh rounds, then each company's ATS
     board is probed for open GTM roles. Funded + GTM role open = top of digest.

Usage:  python -I radar.py [--hours 24]
Cost:   about $0.05 of Exa credit per run (5 calls). Browser sweep is free but gated, see gates.py.
Usage:  python -I radar.py --no-browser   (Exa + ATS only)
"""
import argparse, datetime as dt, json, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))  # -I drops the script dir
from gates import GateClosed, RadarLock, record_run, use_exa
from sweep import sweep
from newsfeed import funding_news, company_from_headline
import watchlist
import gtmpulse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
KEY = json.load(open(ROOT / ".mcp.json"))["mcpServers"]["exa"]["headers"]["x-api-key"]
GTM = re.compile(r"\bgtm\b|go[- ]to[- ]market", re.I)
ATS = ["job-boards.greenhouse.io", "boards.greenhouse.io", "jobs.lever.co", "jobs.ashbyhq.com", "apply.workable.com"]
NICHE = ["gtm-engineer-jobs.com", "gtmjobs.xyz", "gtme.jobs", "jobs.gtmfund.com", "nrev.ai",
         "wellfound.com", "ycombinator.com", "revopscareers.com", "revopsroles.com"]

# name: (exa body, needs date filter). Order = rough ranking from the 2026-10-06 test.
# Trimmed 2026-10-06: open-web, careers-page, LinkedIn-jobs and niche-board queries dropped
# (mostly aggregator copies, or covered free by sweep.py). Exa now only does what free tools can't.
JOB_QUERIES = {
    "linkedin posts":   {"query": "We're hiring a GTM Engineer to join our team", "includeDomains": ["linkedin.com/posts"]},
    "clay community":   {"query": "GTM Engineer job", "includeDomains": ["community.clay.com"]},
    # ATS pages carry no date in Exa, so a date filter drops them. Pull undated, let the ATS API date them.
    "ATS direct":       {"query": "GTM Engineer job", "includeDomains": ATS, "_nodate": True},
    "ATS founding":     {"query": "Founding GTM Engineer", "includeDomains": ATS, "_nodate": True},
}
FUNDING_QUERIES = {
    "series A news":    {"query": "startup raises Series A funding round", "category": "news"},
}


def post(url, body):
    req = urllib.request.Request(url, json.dumps(body).encode(), {"x-api-key": KEY, "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=90))


def get(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 job-radar"})  # Ashby 403s the default Python UA
        return json.load(urllib.request.urlopen(req, timeout=20))
    except Exception:
        return None


ERRORS = []  # problems this run, for runs.jsonl
LIMITS = []  # daily caps that did their job this run
RUN = {"exa_calls": 0, "cost": 0.0}  # paid Exa use so far, for the line a stopped run leaves


def exa(body, since):
    b = dict(body, numResults=25, type="auto")
    if not b.pop("_nodate", False): b["startPublishedDate"] = since
    try:
        r = post("https://api.exa.ai/search", b)
        return r.get("results", []), r.get("costDollars", {}).get("total", 0)
    except Exception as e:
        print("exa error:", e, file=sys.stderr)
        ERRORS.append(f"exa error: {e}")
        return [], 0


def ats_board(url):
    """(ats, slug, job_id) from an ATS job URL, else None."""
    m = re.search(r"jobs\.ashbyhq\.com/([^/?#]+)/([0-9a-f-]{36})", url, re.I)
    if m: return "ashby", m.group(1), m.group(2)
    m = re.search(r"greenhouse\.io/([^/?#]+)/jobs/(\d+)", url)
    if m: return "greenhouse", m.group(1), m.group(2)
    m = re.search(r"jobs\.lever\.co/([^/?#]+)/([0-9a-f-]{36})", url, re.I)
    if m: return "lever", m.group(1), m.group(2)
    return None


def board_jobs(ats, slug):
    """All open jobs on a board as dicts: id, title, published (YYYY-MM-DD), url, remote, location."""
    out = []
    if ats == "ashby":
        d = get(f"https://api.ashbyhq.com/posting-api/job-board/{slug}") or {}
        for j in d.get("jobs", []):
            out.append(dict(id=j.get("id"), title=j.get("title", ""), published=(j.get("publishedAt") or "")[:10],
                            url=j.get("jobUrl"), remote=(j.get("workplaceType") or "").lower() or j.get("isRemote"),  # isRemote is True for hybrid roles (Vocca)
                            location=j.get("location")))
    elif ats == "greenhouse":
        d = get(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs") or {}
        for j in d.get("jobs", []):
            out.append(dict(id=str(j.get("id")), title=j.get("title", ""), published=(j.get("first_published") or j.get("updated_at") or "")[:10],
                            url=j.get("absolute_url"), remote="remote" if "remote" in ((j.get("location") or {}).get("name") or "").lower() else "?",
                            location=(j.get("location") or {}).get("name")))
    elif ats == "lever":
        d = get(f"https://api.lever.co/v0/postings/{slug}?mode=json") or []
        for j in d if isinstance(d, list) else []:
            ts = j.get("createdAt")
            out.append(dict(id=j.get("id"), title=j.get("text", ""), published=dt.datetime.utcfromtimestamp(ts / 1000).strftime("%Y-%m-%d") if ts else "",
                            url=j.get("hostedUrl"), remote=(j.get("workplaceType") or "?").lower(), location=(j.get("categories") or {}).get("location")))
    return out


def probe_company(name):
    """Try ashby/greenhouse/lever slugs for a company name; return (ats, slug, gtm_jobs, total_jobs)."""
    base = re.sub(r"[^a-z0-9 ]", "", name.lower())
    for slug in dict.fromkeys([base.replace(" ", ""), base.replace(" ", "-")]):
        for ats in ("ashby", "greenhouse", "lever"):
            jobs = board_jobs(ats, slug)
            if jobs:
                return ats, slug, [j for j in jobs if GTM.search(j["title"])], len(jobs)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=int, default=24)
    ap.add_argument("--no-browser", action="store_true", help="skip the opencli sweep (LinkedIn, X, Google, Reddit)")
    a = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc)
    since = (now - dt.timedelta(hours=a.hours)).strftime("%Y-%m-%dT%H:%M:%S.000Z")
    cutoff = (now - dt.timedelta(hours=a.hours)).strftime("%Y-%m-%d")
    seen_f = HERE / "seen.json"
    seen = set(json.load(open(seen_f))) if seen_f.exists() else set()
    seen_before = len(seen)
    cost = 0

    # Paid Exa calls are counted once here, in the main thread, before the pool runs them.
    exa_calls = len(JOB_QUERIES) + len(FUNDING_QUERIES)
    try:
        use_exa(exa_calls, "radar")
        RUN["exa_calls"] = exa_calls
        with ThreadPoolExecutor(8) as ex:
            job_res = dict(zip(JOB_QUERIES, ex.map(lambda b: exa(b, since), JOB_QUERIES.values())))
            fund_res = dict(zip(FUNDING_QUERIES, ex.map(lambda b: exa(b, since), FUNDING_QUERIES.values())))
    except GateClosed as e:
        (LIMITS if "daily cap" in str(e) else ERRORS).append(str(e)); print(e, file=sys.stderr)
        exa_calls, job_res, fund_res = 0, {}, {}

    # Jobs feed
    jobs, boards = {}, set()
    for src, (res, c) in job_res.items():
        cost += c; RUN["cost"] = cost
        for r in res:
            if not GTM.search((r.get("title") or "") + " " + r["url"]): continue
            b = ats_board(r["url"])
            if b: boards.add(b[:2])
            jobs.setdefault(r["url"].split("?")[0], dict(src=src, title=r.get("title") or "", date=(r.get("publishedDate") or "")[:10], ats=b))

    # Browser sweep, gated. Runs after Exa so the two never overlap.
    browser_rows, browser_notes = ([], ["browser sweep skipped (--no-browser)"]) if a.no_browser else sweep()
    for r in browser_rows:
        b = ats_board(r["url"])
        if b: boards.add(b[:2])

    # Ground truth: ATS API publish dates for every board seen
    with ThreadPoolExecutor(8) as ex:
        board_data = dict(zip(boards, ex.map(lambda b: board_jobs(*b), boards)))
    verified = []
    for (ats, slug), bj in board_data.items():
        for j in bj:
            if GTM.search(j["title"]) and j["published"] >= cutoff:
                verified.append(dict(j, company=slug, ats=ats))

    # Funding feed + ATS probe
    rounds = {}
    for src, (res, c) in fund_res.items():
        cost += c; RUN["cost"] = cost
        for r in res:
            name = company_from_headline(r.get("title"))
            if name and name.lower() not in rounds:
                rounds[name.lower()] = dict(name=name, headline=r.get("title"), url=r["url"], date=(r.get("publishedDate") or "")[:10])
    news, news_notes = funding_news(a.hours, browser=not a.no_browser)  # free RSS + gated browser pages
    for r in news:
        rounds.setdefault(r["name"].lower(), r)
    print("funded companies parsed:", ", ".join(r["name"] for r in rounds.values()))
    with ThreadPoolExecutor(8) as ex:
        probes = dict(zip(rounds, ex.map(lambda n: probe_company(rounds[n]["name"]), rounds)))

    # Watchlist: poll everything already watched, then add today's funded companies that have a board
    wl = watchlist.load()
    wl_new = watchlist.poll(wl, board_jobs, GTM)
    added = [rounds[k]["name"] for k, p in probes.items()
             if p and watchlist.add(wl, rounds[k]["name"], p[0], p[1], rounds[k]["headline"], rounds[k]["url"], board_jobs(p[0], p[1]))]
    # GTM Pulse: recent roles for the digest, and every company posting GTM roles on a pollable ATS joins the watchlist
    gp_rows, gp_err = gtmpulse.fetch()
    gp_recent = gtmpulse.recent_roles(gp_rows, GTM)
    gp_added = 0
    for (ats, slug), title in gtmpulse.ats_companies(gp_rows, GTM, ats_board).items():
        if f"{ats}/{slug}" not in wl:
            jobs_now = board_jobs(ats, slug)
            if jobs_now and watchlist.add(wl, slug, ats, slug, f"GTM Pulse: had '{title}' open", "", jobs_now):
                gp_added += 1
    watchlist.save(wl)

    # Digest
    day = now.strftime("%Y-%m-%d")
    L = [f"# Job radar {day}", "", f"Window: last {a.hours}h (since {since}). Exa cost this run: ${cost:.3f}. `new` = not in any earlier digest.", ""]
    if not exa_calls:
        L += ["Exa skipped: " + "; ".join(LIMITS + [e for e in ERRORS if "ledger" in e]), ""]
    hot = [(rounds[k], p) for k, p in probes.items() if p and p[2]]
    L += ["## 0. Watchlist: new GTM roles at companies we were already watching", ""]
    if wl_new:
        L += ["| Company | Role | Published | Remote | Location | Why watched |", "|---|---|---|---|---|---|"]
        for j in wl_new:
            L.append(f"| {j['company']} | [{j['title']}]({j['url']}) | {j['published']} | {j['remote']} | {j['location']} | {j['reason'][:70]} (since {j['watched_since']}) |")
    else:
        L.append(f"None this run. Watching {len(wl)} companies; {len(added)} added today.")
    L += [""]
    L += ["## 1. Hot: just raised AND has a GTM role open", ""]
    if hot:
        L += ["| Company | Round | GTM roles open (ATS publish date) |", "|---|---|---|"]
        for r, (ats, slug, g, n) in hot:
            roles = "; ".join(f"[{j['title']}]({j['url']}) ({j['published'] or '?'}, remote={j['remote']}, {j['location']})" for j in g)
            L.append(f"| {r['name']} | [{r['headline'][:80]}]({r['url']}) | {roles} |")
    else:
        L.append("None this run.")
    L += ["", "## 2. GTM roles published inside the window (verified on the ATS itself)", ""]
    if verified:
        L += ["| Published | Company | Role | Remote | Location | |", "|---|---|---|---|---|---|"]
        for j in sorted(verified, key=lambda j: j["published"], reverse=True):
            new = "new" if j["url"] not in seen else ""
            L.append(f"| {j['published']} | {j['company']} | [{j['title']}]({j['url']}) | {j['remote']} | {j['location']} | {new} |")
            seen.add(j["url"])
    else:
        L.append("None this run.")
    L += ["", "## 3. Other GTM postings Exa dated inside the window (not ATS-verified, check before acting)", "",
          "| Exa date | Source | Title | |", "|---|---|---|---|"]
    for url, j in sorted(jobs.items(), key=lambda kv: kv[1]["date"], reverse=True):
        if j["ats"]: continue
        new = "new" if url not in seen else ""
        L.append(f"| {j['date'] or 'no date'} | {j['src']} | [{j['title'][:90]}]({url}) | {new} |")
        seen.add(url)
    L += ["", "## 3b. Browser sweep (opencli, gated)", "", "Gate report: " + "; ".join(browser_notes), "",
          "| Date | Source | Post / role | Remote | Location | |", "|---|---|---|---|---|---|"]
    for r in browser_rows:
        if ats_board(r["url"]) or not r["url"]: continue
        new = "new" if r["url"] not in seen else ""
        L.append(f"| {r['date'] or '?'} | {r['src']} | [{r['title'][:110].replace('|', '/')}]({r['url']}) | {r['remote']} | {r['location']} | {new} |")
        seen.add(r["url"])
    L += ["", "## 3c. GTM Pulse (niche board, about 3 days behind)", "", gp_err or f"{len(gp_recent)} active GTM roles posted in the last 3 days; {gp_added} new companies added to the watchlist.", ""]
    if gp_recent:
        L += ["| Posted | Company | Role | Remote | Location | |", "|---|---|---|---|---|---|"]
        for r in gp_recent:
            u = r.get("application_url") or ""
            new = "new" if u not in seen else ""
            L.append(f"| {r.get('posted_at')} | {r.get('company') or r.get('company_slug')} | [{r.get('title')}]({u}) | {r.get('remote_type') or '?'} | {r.get('location') or ''} | {new} |")
            seen.add(u)
    L += ["", "Funding sources: " + "; ".join(news_notes)]
    L += ["", "## 4. Freshly funded, ATS board found, no GTM role yet (early targets)", ""]
    quiet = [(rounds[k], p) for k, p in probes.items() if p and not p[2]]
    for r, (ats, slug, g, n) in quiet:
        L.append(f"- **{r['name']}**: [{r['headline'][:90]}]({r['url']}). {n} open roles on {ats}/{slug}, none GTM.")
    if not quiet: L.append("None this run.")
    L += ["", "## 5. Freshly funded, no public ATS board found (research by hand)", ""]
    for k, p in probes.items():
        if not p:
            L.append(f"- {rounds[k]['name']}: [{rounds[k]['headline'][:90]}]({rounds[k]['url']})")

    (HERE / "digests").mkdir(exist_ok=True)
    out = HERE / "digests" / f"{day}.md"
    out.write_text("\n".join(L) + "\n", encoding="utf-8")
    json.dump(sorted(seen), open(seen_f, "w"), indent=0)
    if gp_err: ERRORS.append(f"gtm pulse: {gp_err}")
    found = len(jobs) + len(browser_rows) + len(rounds) + len(gp_recent)
    st = record_run("radar", found, len(wl_new) + len(hot) + len(verified), len(seen) - seen_before,
                    exa_calls, round(cost, 4), ERRORS, LIMITS)
    print(f"run record: {st}")
    print(f"wrote {out}  watchlist_new={len(wl_new)} watching={len(wl)} hot={len(hot)} verified={len(verified)} exa_only={sum(1 for j in jobs.values() if not j['ats'])} cost=${cost:.3f}")


if __name__ == "__main__":
    try:
        with RadarLock():  # one radar process at a time (gates.py), released even on a crash
            main()
    except (Exception, KeyboardInterrupt) as e:  # a stopped run still leaves its line in runs.jsonl
        record_run("radar", 0, 0, 0, RUN["exa_calls"], round(RUN["cost"], 4), [f"run stopped: {type(e).__name__}: {e}"])
        raise
