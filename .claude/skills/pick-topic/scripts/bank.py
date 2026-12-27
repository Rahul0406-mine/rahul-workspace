"""Look things up in the GTM idea bank without loading it. FIXED (only Rahul changes this line): none yet.

  bank.py topics [N]          biggest topics: ideas, voices, and how much checked advice shows or measures something
  bank.py search "words" [N]  ideas that hold most of the words, with the words found
  bank.py show ID [ID ...]    ideas by id
  bank.py disagree "topic"    pairs marked as disagreeing, both texts (not all are real)

The bank is on a branch until it is merged, so it is read from the working tree first, then from the branch.
"""
import json
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

QUEUE = "Work/content-creation/idea-bank/queue/"
REFS = ["origin/content/idea-bank-queue-140", "content/idea-bank-queue-140"]
# Their scripts came from dubbed audio. Not to be trusted until they are redone.
BROKEN = {"-dwof7n7ELE", "DoPx2vGYkoA", "NjNHNa1R_OM"}
ROOT = Path(__file__).resolve().parents[4]


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, encoding="utf-8")


def load(name):
    here = ROOT / QUEUE / name
    if here.exists():
        return json.loads(here.read_text(encoding="utf-8")), "this checkout"
    for attempt in range(2):
        for ref in REFS:
            r = git("show", f"{ref}:{QUEUE}{name}")
            if r.returncode == 0:
                return json.loads(r.stdout), ref
        if attempt == 0:
            branch = REFS[1]
            git("fetch", "--depth", "1", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}") \
                if git("rev-parse", "--is-shallow-repository").stdout.strip() == "true" \
                else git("fetch", "origin", f"+refs/heads/{branch}:refs/remotes/origin/{branch}")
    sys.exit(f"MISSING: {name} is not in this checkout or on {REFS[1]}. Tell Rahul; do not guess what the bank says.")


def show(p):
    backing = "no proof given" if p.get("backing") == "none" else p.get("backing")
    tags = [t for t in (backing, "sells it" if p.get("sells") else "") if t]
    return f"{p['id']} | {p['voice']} | {p['topic']} | {p['text']}" + (f" [{', '.join(tags)}]" if tags else "")


def main(a):
    if not a or a[0] not in ("topics", "search", "show", "disagree") or (a[0] != "topics" and len(a) < 2):
        sys.exit(__doc__)
    bank, where = load("points-bank.json")
    points = [p for p in bank if p["video"] not in BROKEN]
    print(f"# {len(points)} ideas from {where}; {len(bank) - len(points)} left out (broken scripts). Claims, not facts.")
    if a[0] == "topics":
        by = defaultdict(list)
        for p in points:
            by[p["topic"]].append(p)
        for t, ps in sorted(by.items(), key=lambda x: -len(x[1]))[:int(a[1]) if len(a) > 1 else 40]:
            advice = [p for p in ps if p.get("backing") and p.get("use") and p.get("job") not in ("", "none", None)]
            backed = sum(p["backing"] in ("shown", "measured") for p in advice)
            print(f"{t}: {len(ps)} ideas, {len({p['voice'] for p in ps})} voices; advice checked {len(advice)}, of which {backed} show or measure something")
        print("# The checks are one AI pass on 15 videos. Read a sample before you count with them.")
    elif a[0] == "search":
        words = {w for w in re.findall(r"\w+", a[1].lower()) if len(w) > 2}
        need = len(words) if len(words) < 3 else -(-len(words) * 3 // 5)  # all of 1 or 2 words, most of more
        hits = []
        for p in points:
            text = f"{p['topic']} {p['text']}".lower()
            found = sorted(w for w in words if re.search(rf"\b{re.escape(w)}(s|es|ed|ing)?\b", text))
            if len(found) >= need:
                hits.append((found, p))
        hits.sort(key=lambda h: -len(h[0]))
        limit = int(a[2]) if len(a) > 2 else 15
        print(f"# {len(hits)} hits, {len({p['voice'] for _, p in hits})} voices, first {min(limit, len(hits))} shown")
        for found, p in hits[:limit]:
            print(f"({', '.join(found)}) {show(p)}")
    elif a[0] == "show":
        ids = {p["id"]: p for p in points}
        for i in a[1:]:
            print(show(ids[i]) if i in ids else f"{i}: not in the bank, or left out")
    else:
        pairs = load("overlaps.json")[0]["disagreements"]
        ids = {p["id"]: p for p in points}
        n = 0
        for d in pairs:
            ps = [ids.get(i) for i in d["points"]]
            if all(ps) and any(a[1].lower() in p["topic"].lower() for p in ps):
                n += 1
                print(f"\nMarked: {d['differs']}")
                for p in ps:
                    print("  " + show(p))
        print(f"\n# {n} pairs. Read both before using one.")


if __name__ == "__main__":
    main(sys.argv[1:])
