"""Hard gates for every opencli call made by the job radar. Nothing touches a logged-in
site except through run_opencli() below. Limits set 2026-10-06, deliberately far under
public guidance (sources in README.md). Limits and waits raised 2026-10-10 (human pace, runs
every few days at random times). Change a number here only with Rahul's say-so.

Enforced in code, not by convention:
  - read-only whitelist of commands; anything else raises before opencli is called
  - per-site daily caps on runs and calls, tracked in ledger.json
  - random wait between calls, per site
  - one process at a time (lock file), one call at a time, tab released after every call
  - active hours only (local time)
  - a real block signal (captcha, auth wall, 429, restricted) locks that site for 24h, no retry
  - a setup error (not logged in, navigation rejected) stops that site for the run, no lockout
  - a daily cap on paid Exa calls across radar.py and leads.py (use_exa), tracked in ledger.json
  - a damaged ledger.json closes every gate until repaired by hand, never silently reset

Every run of radar.py or leads.py appends one summary line to runs.jsonl (record_run).
"""
import datetime as dt, json, os, random, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEDGER = HERE / "ledger.json"
LOCK = HERE / ".radar.lock"
RUNS = HERE / "runs.jsonl"

EXA_CALLS_PER_DAY = 30  # paid; radar uses about 5 a run, leads 3 to 5

ACTIVE_HOURS = (9, 22)  # local time, start inclusive, end exclusive
LOCKOUT_HOURS = 24

# site: allowed read-only commands, max runs/day, max calls/day, wait range (s) between calls
GATES = {
    "linkedin": dict(commands={"search", "job-detail"}, runs=100, calls=18, wait=(45, 180),
                     per_command={"search": 8, "job-detail": 10}),
    "twitter":  dict(commands={"search", "thread", "profile"}, runs=100, calls=25, wait=(45, 180),
                     per_command={"search": 10, "thread": 10, "profile": 5}),
    "google":   dict(commands={"search", "news"}, runs=2, calls=5, wait=(60, 120)),
    "reddit":   dict(commands={"search"}, runs=1, calls=2, wait=(20, 40)),
}
# Public news / directory pages read through the browser (sites that 403 plain requests).
# No logged-in account at stake, so a softer gate: one visit per page per day, short waits.
WEB_GATE = dict(runs=1, calls=6, wait=(10, 20))
WEB_PAGES = {  # the only URLs run_browser_page() will open
    "eu-startups": "https://www.eu-startups.com/category/fundin/",
    "finsmes":     "https://www.finsmes.com/",
    "yc-launches": "https://www.ycombinator.com/launches",
}
GATES["web"] = dict(commands={"open-extract"}, **WEB_GATE)

MAX_LIMIT = {"linkedin": 50, "twitter": 30, "google": 20, "reddit": 25}  # items per call

BLOCK_SIGNS = re.compile(r"captcha|unusual traffic|too many requests|\b429\b|rate.?limit|"
                         r"restricted|suspended|verify (it'?s|you are) (you|human)|security.?(check|block)|"
                         r"checkpoint|authwall", re.I)
# Setup problems on our side, not the site pushing back: report and stop the site for this run.
SETUP_SIGNS = re.compile(r"AUTH_REQUIRED|navigation rejected|not logged in|log ?in required|"
                         r"extension (is )?not connected|daemon", re.I)


class GateClosed(Exception):
    pass


def _today():
    return dt.date.today().isoformat()


def _load():
    """Read the ledger. A missing ledger starts empty; a damaged one stops everything, so caps never reset silently."""
    if not LEDGER.exists():
        d = {}
    else:
        try:
            d = json.load(open(LEDGER))
            if not isinstance(d, dict): raise ValueError("ledger is not an object")
        except Exception as e:
            # Left in place on purpose: moving it would let the next run start from an empty ledger.
            raise GateClosed(f"ledger.json could not be read ({e}). Every gate stays closed until Rahul repairs it by hand.")
    d.setdefault("days", {}); d.setdefault("lockouts", {}); d.setdefault("events", [])
    return d


def _save(d):
    tmp = LEDGER.with_suffix(".tmp")
    json.dump(d, open(tmp, "w"), indent=1)
    os.replace(tmp, LEDGER)


def _day(d, site):
    return d["days"].setdefault(_today(), {}).setdefault(site, {"runs": 0, "calls": 0, "per_command": {}, "last_call": 0})


def _event(d, site, msg):
    d["events"].append({"at": dt.datetime.now().isoformat(timespec="seconds"), "site": site, "msg": msg})
    d["events"] = d["events"][-200:]


class RadarLock:
    """One radar process at a time. A lock older than 3h is treated as stale."""
    def __enter__(self):
        if LOCK.exists() and time.time() - LOCK.stat().st_mtime < 3 * 3600:
            raise GateClosed(f"another radar run holds {LOCK.name}; refusing to run in parallel")
        LOCK.write_text(str(os.getpid()))
        return self

    def __exit__(self, *a):
        LOCK.unlink(missing_ok=True)


def check_site(site):
    """Raise GateClosed if this site may not run now. Call once per site per run."""
    if site not in GATES:
        raise GateClosed(f"{site}: not a gated site, opencli use not allowed")
    h = dt.datetime.now().hour
    if not ACTIVE_HOURS[0] <= h < ACTIVE_HOURS[1]:
        raise GateClosed(f"{site}: outside active hours {ACTIVE_HOURS}")
    d = _load()
    until = d["lockouts"].get(site)
    if until and dt.datetime.fromisoformat(until) > dt.datetime.now():
        raise GateClosed(f"{site}: locked out until {until} after a block signal")
    if _day(d, site)["runs"] >= GATES[site]["runs"]:
        raise GateClosed(f"{site}: daily run cap {GATES[site]['runs']} reached")


def start_site(site):
    check_site(site)
    d = _load(); _day(d, site)["runs"] += 1; _event(d, site, "run started"); _save(d)


def _lockout(site, reason):
    d = _load()
    until = (dt.datetime.now() + dt.timedelta(hours=LOCKOUT_HOURS)).isoformat(timespec="seconds")
    d["lockouts"][site] = until
    _event(d, site, f"LOCKOUT until {until}: {reason[:200]}")
    _save(d)
    raise GateClosed(f"{site}: block signal seen, locked out until {until}. Check the account by hand. Reason: {reason[:200]}")


def run_opencli(site, command, args, limit):
    """The only way the radar calls opencli. Returns parsed JSON (list or dict)."""
    g = GATES.get(site)
    if not g or command not in g["commands"]:
        raise GateClosed(f"{site} {command}: not on the read-only whitelist")
    if limit > MAX_LIMIT[site]:
        raise GateClosed(f"{site}: limit {limit} over cap {MAX_LIMIT[site]}")
    check_site_calls(site, command)

    # random wait since this site's previous call, before every call (first one too)
    d = _load(); day = _day(d, site)
    wait = random.uniform(*g["wait"])
    elapsed = time.time() - day["last_call"]
    if elapsed < wait:
        time.sleep(wait - elapsed)

    day["calls"] += 1
    day["per_command"][command] = day["per_command"].get(command, 0) + 1
    day["last_call"] = time.time()
    _save(d)

    cmd = ["opencli", site, command, *args, "--limit", str(limit), "-f", "json", "--keep-tab", "false"]
    if command in ("job-detail", "profile"):
        cmd.remove("--limit"); cmd.remove(str(limit))
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", timeout=180, shell=(os.name == "nt"))
    except subprocess.TimeoutExpired:
        _lockout(site, "command timed out (possible challenge page)")
    out, err = p.stdout or "", p.stderr or ""
    try:
        i = min([k for k in (out.find("["), out.find("{")) if k >= 0], default=-1)
        data = json.JSONDecoder().raw_decode(out[i:])[0] if i >= 0 else None  # ignore trailing update notices
    except Exception:
        data = None
    if p.returncode != 0 or data is None:
        if SETUP_SIGNS.search(out + err):
            d = _load(); _event(d, site, f"setup error, no lockout: {(err or out).strip()[:200]}"); _save(d)
            raise GateClosed(f"{site} {command}: setup error, fix and rerun (no lockout). {(err or out).strip()[:200]}")
        if BLOCK_SIGNS.search(out + err):
            _lockout(site, (err or out).strip())
        d = _load(); _event(d, site, f"call failed rc={p.returncode}: {(err or out).strip()[:200]}"); _save(d)
        raise GateClosed(f"{site} {command}: failed without a clear block signal, stopping this site for today. {(err or out).strip()[:200]}")
    if not data:
        d = _load(); _event(d, site, f"{command} returned 0 items"); _save(d)
    return data


def run_browser_page(key):
    """Open one whitelisted public page in a single tab, read it as markdown, release the tab."""
    if key not in WEB_PAGES:
        raise GateClosed(f"web {key}: page not on the whitelist")
    check_site_calls("web", "open-extract")
    g = GATES["web"]; d = _load(); day = _day(d, "web")
    wait = random.uniform(*g["wait"]); elapsed = time.time() - day["last_call"]
    if elapsed < wait:
        time.sleep(wait - elapsed)
    day["calls"] += 1; day["per_command"]["open-extract"] = day["per_command"].get("open-extract", 0) + 1
    day["last_call"] = time.time(); _save(d)

    sh = os.name == "nt"
    def oc(*a):
        return subprocess.run(["opencli", "browser", "radar", *a], capture_output=True, text=True, encoding="utf-8", timeout=120, shell=sh)
    try:
        oc("open", WEB_PAGES[key])
        time.sleep(random.uniform(6, 12))  # let the page render, like a person reading
        text, start = "", 0
        for _ in range(4):  # at most 4 chunks, about 60k chars
            p = oc("extract", "--chunk-size", "15000", "--start", str(start))
            j = json.JSONDecoder().raw_decode(p.stdout[p.stdout.find("{"):])[0]  # ignore trailing update notices
            text += j.get("content", "")
            start = j.get("next_start_char")
            if not start: break
    except Exception as e:
        _lockout("web", f"{key}: {e}")
    finally:
        try: oc("close")
        except Exception: pass
    if BLOCK_SIGNS.search(text[:3000]) and len(text) < 3000:
        _lockout("web", f"{key}: block page: {text[:200]}")
    return text


def check_site_calls(site, command):
    g = GATES[site]; d = _load(); day = _day(d, site)
    if day["calls"] >= g["calls"]:
        raise GateClosed(f"{site}: daily call cap {g['calls']} reached")
    cap = g.get("per_command", {}).get(command)
    if cap is not None and day["per_command"].get(command, 0) >= cap:
        raise GateClosed(f"{site} {command}: daily cap {cap} reached")


def use_exa(n, label):
    """Count n paid Exa calls before making them. Raise GateClosed if they would pass today's cap."""
    d = _load(); day = _day(d, "exa")
    if day["calls"] + n > EXA_CALLS_PER_DAY:
        _event(d, "exa", f"{label}: refused {n} calls, {day['calls']}/{EXA_CALLS_PER_DAY} used today"); _save(d)
        raise GateClosed(f"exa {label}: {n} calls would pass the daily cap ({day['calls']}/{EXA_CALLS_PER_DAY} used today)")
    day["calls"] += n
    day["per_command"][label] = day["per_command"].get(label, 0) + n
    day["last_call"] = time.time()
    _save(d)


def record_run(pipeline, found, kept, new, exa_calls, cost, errors, limits=()):
    """Append one summary line per run to runs.jsonl. FAIL when nothing was found, PARTIAL on any error.
    limits: caps that did their job (daily cap reached); listed, but they do not change the status."""
    status = "FAIL" if not found else "PARTIAL" if errors else "PASS"
    row = dict(at=dt.datetime.now().astimezone().isoformat(timespec="seconds"), pipeline=pipeline, found=found,
               kept=kept, new=new, exa_calls=exa_calls, cost_dollars=cost, errors=[e[:200] for e in errors],
               limits=[e[:200] for e in limits], status=status)
    with open(RUNS, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    return status


def status():
    d = _load(); today = d["days"].get(_today(), {})
    for site, g in GATES.items():
        u = today.get(site, {"runs": 0, "calls": 0})
        lock = d["lockouts"].get(site, "")
        print(f"{site:9} runs {u['runs']}/{g['runs']}  calls {u['calls']}/{g['calls']}  {'LOCKED until ' + lock if lock and dt.datetime.fromisoformat(lock) > dt.datetime.now() else ''}")
    print(f"{'exa':9} calls {today.get('exa', {'calls': 0})['calls']}/{EXA_CALLS_PER_DAY}")


if __name__ == "__main__":
    status()
