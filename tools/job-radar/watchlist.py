"""Watchlist: every funded company whose ATS board was found gets polled on each run.
A GTM role that appears after a company was added is caught the day it goes live.
Public ATS APIs only (Ashby, Greenhouse, Lever): no account, no Exa cost.

  python -I watchlist.py          poll now, print new GTM roles (safe to run every 2h)
  python -I watchlist.py --list   show what is watched
"""
import datetime as dt, json, sys, time
from pathlib import Path
import sys as _sys, pathlib as _pl
_sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))  # -I drops the script dir

CODE_DIR = Path(__file__).resolve().parent
ROOT = CODE_DIR.parent.parent
HERE = ROOT / "Work" / "job-hunt" / "job-radar"
WATCH = HERE / "watchlist.json"
DROP_AFTER_DAYS = 120  # stop watching a company this long after it was added
IGNORE = HERE / "watch-ignore.json"  # "ats/slug" keys confirmed as the wrong company; never re-added


def load():
    try:
        return json.load(open(WATCH))
    except Exception:
        return {}


def save(w):
    tmp = WATCH.with_suffix(".tmp")
    json.dump(w, open(tmp, "w"), indent=1)
    tmp.replace(WATCH)


def add(w, name, ats, slug, reason, url, jobs):
    key = f"{ats}/{slug}"
    try:
        ignore = set(json.load(open(IGNORE)))
    except Exception:
        ignore = set()
    if key in w or key in ignore: return False
    w[key] = dict(name=name, ats=ats, slug=slug, reason=reason, source_url=url,
                  added=dt.date.today().isoformat(), last_checked="",
                  known_ids=[j["id"] for j in jobs])  # roles open at add time are not "new"
    return True


def poll(w, board_jobs, gtm):
    """Return list of new GTM roles across the watchlist; updates known ids in place."""
    new, today = [], dt.date.today()
    for key in list(w):
        c = w[key]
        if (today - dt.date.fromisoformat(c["added"])).days > DROP_AFTER_DAYS:
            del w[key]; continue
        jobs = board_jobs(c["ats"], c["slug"])
        time.sleep(1)  # polite to the ATS APIs
        if not jobs:
            continue  # board empty or unreachable this time; keep watching
        known = set(c["known_ids"])
        for j in jobs:
            if j["id"] not in known and gtm.search(j["title"]):
                new.append(dict(j, company=c["name"], reason=c["reason"], watched_since=c["added"]))
        c["known_ids"] = sorted(known | {j["id"] for j in jobs})
        c["last_checked"] = dt.datetime.now().isoformat(timespec="minutes")
    return new


if __name__ == "__main__":
    from radar import board_jobs, GTM
    w = load()
    if "--list" in sys.argv:
        for k, c in sorted(w.items(), key=lambda kv: kv[1]["added"]):
            print(f"{c['added']}  {k:40} {c['name']}  ({c['reason'][:60]})")
        sys.exit()
    found = poll(w, board_jobs, GTM)
    save(w)
    print(f"watching {len(w)} companies; new GTM roles: {len(found)}")
    for j in found:
        print(f"  {j['company']}: {j['title']} ({j['published']}, remote={j['remote']}, {j['location']}) {j['url']}")
