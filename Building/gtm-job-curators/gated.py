"""Run Google and X calls for this research through Work/job-radar/gates.py (read only, caps, random waits).

Usage:
  python -I gated.py google search "<query>" ["<query>" ...]
  python -I gated.py twitter profile <handle> [<handle> ...]
  python -I gated.py twitter search "<query>" ...
  python -I gated.py twitter thread <tweet id> ...
Every call is appended to raw/gated-results.jsonl.
"""
import json, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "Work" / "job-radar"))
import gates  # noqa: E402

LIMIT = {"google": 20, "twitter": 20}


def main():
    site, command, items = sys.argv[1], sys.argv[2], sys.argv[3:]
    gates.start_site(site)
    out = open(HERE / "raw" / "gated-results.jsonl", "a", encoding="utf-8")
    for item in items:
        # gates.py runs opencli through the Windows shell, which splits an argument at inner double quotes
        item = item.replace('"', "")
        try:
            data, err = gates.run_opencli(site, command, [item], LIMIT[site]), None
        except gates.GateClosed as e:
            data, err = None, str(e)
        out.write(json.dumps({"site": site, "command": command, "arg": item, "error": err, "data": data},
                             ensure_ascii=False) + "\n")
        out.flush()
        n = len(data) if isinstance(data, list) else (1 if data else 0)
        print(f"{site} {command} {item[:60]}: {n} items{' ERROR ' + err[:120] if err else ''}", flush=True)
        if err and ("locked out" in err or "cap" in err):
            break


if __name__ == "__main__":
    main()
