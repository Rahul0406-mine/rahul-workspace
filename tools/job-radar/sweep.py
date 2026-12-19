"""Browser sweep via opencli: LinkedIn jobs, X, Google, Reddit. Every call goes through gates.py.
Sites run one after another, never in parallel. A closed gate skips that site and is reported.
Returns (rows, notes): rows = dicts with src, title, url, date, remote, location, extra.
"""
import datetime as dt
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))  # -I drops the script dir
from gates import GateClosed, run_opencli, start_site

ATS_SITES = "(site:jobs.ashbyhq.com OR site:boards.greenhouse.io OR site:job-boards.greenhouse.io OR site:jobs.lever.co OR site:apply.workable.com)"


def _linkedin():
    rows = []
    for q in ["GTM Engineer", "Go-to-Market Engineer"]:
        for j in run_opencli("linkedin", "search", [q, "--date-posted", "24h", "--remote", "remote", "--job-type", "full-time"], 50) or []:
            rows.append(dict(src="linkedin jobs", title=f"{j.get('title', '')} at {j.get('company', '')}", url=j.get("url", ""),
                             date=str(j.get("listed") or j.get("posted") or ""), remote="remote (LinkedIn filter)", location=j.get("location", "")))
    return rows


def _twitter(since):
    rows = []
    q = f'("GTM engineer" OR "GTM engineering" OR "go-to-market engineer") (hiring OR "we\'re hiring" OR "looking for" OR "join us") since:{since}'
    for t in run_opencli("twitter", "search", [q, "--product", "live", "--exclude", "retweets"], 30) or []:
        rows.append(dict(src="x", title=f"@{t.get('author', '')}: {(t.get('text') or '')[:140]}", url=t.get("url", ""),
                         date=str(t.get("created_at", ""))[:16], remote="?", location=""))
    return rows


def _google(since):
    rows = []
    for q in [f'"GTM Engineer" {ATS_SITES} after:{since}', f'"GTM Engineer" ("we are hiring" OR careers) remote after:{since}']:
        for r in run_opencli("google", "search", [q], 20) or []:
            if r.get("type") not in (None, "result", "organic"): continue
            rows.append(dict(src="google", title=r.get("title", ""), url=r.get("url", ""), date="", remote="?", location="", extra=r.get("snippet", "")))
    return rows


def _reddit():
    return [dict(src="reddit", title=f"r/{p.get('subreddit', '')}: {p.get('title', '')}", url=p.get("url", ""),
                 date=dt.datetime.fromtimestamp(float(p["created_utc"])).strftime("%Y-%m-%d %H:%M") if p.get("created_utc") else "",
                 remote="?", location="")
            for p in run_opencli("reddit", "search", ['"GTM engineer" hiring', "--sort", "new", "--time", "day"], 25) or []]


def sweep():
    since = (dt.date.today() - dt.timedelta(days=1)).isoformat()
    rows, notes = [], []
    # LinkedIn left out on purpose (2026-10-06): Rahul searches LinkedIn by hand. _linkedin() kept for reference.
    for site, fn in [("twitter", lambda: _twitter(since)), ("google", lambda: _google(since)), ("reddit", _reddit)]:
        try:
            start_site(site)
            got = fn()
            rows += got
            notes.append(f"{site}: {len(got)} items")
        except GateClosed as e:
            notes.append(f"{site}: SKIPPED. {e}")
    return rows, notes


if __name__ == "__main__":
    r, n = sweep()
    print("\n".join(n))
    for x in r: print(x["src"], "|", x["title"][:100], "|", x["url"])
