"""GTM Pulse (gtm-engineer-jobs.com): niche GTM job board with an open data feed.
Built on Base44; the public entity endpoint below answered 200 with no key on 2026-10-06.
Lag: newest posted_at was about 3 days old when checked, so it is a backstop, not a 24h source.

Gives two things:
  - recent active GTM-titled roles (for the digest)
  - companies that post GTM roles on an ATS we can poll (to seed the watchlist)
"""
import datetime as dt, json, urllib.request

URL = "https://app.base44.com/api/apps/6897c4c573648b22a9c18cdc/entities/Job?limit=500&sort=-posted_at"


def fetch():
    try:
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 job-radar"})
        return json.load(urllib.request.urlopen(req, timeout=40)), None
    except Exception as e:
        return [], f"GTM Pulse failed: {e}"


def recent_roles(rows, gtm, days=3):
    cutoff = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    return [r for r in rows if r.get("status") == "active" and gtm.search(r.get("title") or "")
            and (r.get("posted_at") or "") >= cutoff]


def ats_companies(rows, gtm, ats_board):
    """{(ats, slug): example role title} for active GTM roles hosted on Ashby/Greenhouse/Lever."""
    out = {}
    for r in rows:
        if r.get("status") != "active" or not gtm.search(r.get("title") or ""): continue
        b = ats_board(r.get("application_url") or "")
        if b: out.setdefault(b[:2], r.get("title"))
    return out
