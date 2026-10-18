"""Score saved Jev runs against the labels in a case file. Labels can change; runs never need repeating.

Router: right, too cheap, too strong, from Jev's own pick. --fallback 0.7 also scores
"below this confidence, use Sonnet" (the confidence routing pattern).
Docs: cases fully right, docs missed, extra docs. --cutoff 0.5 re-applies a cut-off to the saved
probabilities, so cut-off variants need no new Jev calls.

Usage: python -I score.py <cases.json> <result.json> [<result.json> ...] [--fallback X] [--cutoff X]
"""
import argparse
import json

RANK = {"haiku": 0, "sonnet": 1, "opus": 2}


def router(cases, rows, fallback=None):
    n = {"right": 0, "too_cheap": 0, "too_strong": 0, "no_answer": 0}
    wrong = []
    for r in rows:
        c = cases.get(r["id"])
        if not c:
            continue
        pick = r["pick"]
        if pick and fallback is not None and (r["confidence"] or 0) < fallback:
            pick = "sonnet"
        if not pick:
            n["no_answer"] += 1
            continue
        d = RANK[pick] - RANK[c["tier"]]
        key = "right" if d == 0 else "too_strong" if d > 0 else "too_cheap"
        n[key] += 1
        if d:
            wrong.append(f'{r["id"]} want {c["tier"]} got {pick} ({r["confidence"]:.2f})')
    n["of"] = sum(1 for r in rows if r["id"] in cases)
    return n, wrong


def docs(cases, rows, cutoff=None):
    n = {"fully_right": 0, "missed": 0, "extra": 0, "needed": 0}
    wrong = []
    for r in rows:
        c = cases.get(r["id"])
        if not c:
            continue
        picked = [k for k, p in r["p"].items() if p >= cutoff] if cutoff is not None and r.get("p") else r["picked"]
        missed = [d for d in c["docs"] if d not in picked]
        extra = [d for d in picked if d not in c["docs"] and d not in c["ok"]]
        n["needed"] += len(c["docs"])
        n["missed"] += len(missed)
        n["extra"] += len(extra)
        if not missed and not extra:
            n["fully_right"] += 1
        else:
            wrong.append(f'{r["id"]} missed {missed} extra {extra} p={ {k: r["p"].get(k) for k in missed + extra} }')
    n["of"] = sum(1 for r in rows if r["id"] in cases)
    return n, wrong


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cases")
    ap.add_argument("results", nargs="+")
    ap.add_argument("--fallback", type=float)
    ap.add_argument("--cutoff", type=float)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    cases = {c["id"]: c for c in json.load(open(a.cases, encoding="utf8"))["cases"]}
    for path in a.results:
        res = json.load(open(path, encoding="utf8"))
        if res["tool"] == "router":
            n, wrong = router(cases, res["rows"], a.fallback)
            extra = f" fallback<{a.fallback}" if a.fallback is not None else ""
        else:
            n, wrong = docs(cases, res["rows"], a.cutoff)
            extra = f" cutoff {a.cutoff if a.cutoff is not None else res['threshold']}"
        print(f"{res['tool']} {res['variant']}{extra} [{path}]: {json.dumps(n)}")
        if not a.quiet:
            for w in wrong:
                print("   ", w)


if __name__ == "__main__":
    main()
