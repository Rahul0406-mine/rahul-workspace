#!/usr/bin/env python3
"""Check the form of one ChatGPT result against its script. It judges no meaning, and it prints line numbers but never script text.

  check.py SCRIPT RESULT [--json OUT]

SCRIPT is VIDEOID.txt (header, then number, tab, time, tab, words), RESULT is VIDEOID.md in the form of HANDOFF.md.
"Fault" breaks the form or the rules. "Look" may be fine: a figure or name that is not in the named lines as written.
--json writes the points and workflows for the comparison. Exit code 1 when there is a fault.
"""
import argparse, json, pathlib, re, sys

HEAD = {"Reading": ["Field", "Value"], "Interests": ["Name", "Kind", "Lines"], "Unused lines": ["Lines", "Why"], "Unsure": ["Lines", "What"],
        "Points": ["No", "Type", "Kind", "Speaker", "Topic", "Interest", "Point", "Times", "Lines", "Backing", "Backing note", "Applies when"]}
FLOW = [["Field", "Value"], ["Step", "What happens", "Tool", "Lines"], ["Part", "What the speaker says", "Lines"]]
FIELDS = ["Speaker", "Status", "Trigger", "Inputs", "Output", "Measured by", "Lines"]
KIND = "result advice method explanation product prediction opinion unknown".split(); BACKING = "measured shown case cited reason none unknown".split()
STATUS = ["he runs it", "built in the video", "he recommends it", "unknown"]; PARTS = ["Decision", "When it fails", "Condition", "Gap"]
ONES = dict(zip("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(), range(20))); TENS = dict(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(), range(20, 100, 10)))
BIG = {"hundred": 100, "thousand": 1000, "k": 1000, "million": 10 ** 6, "m": 10 ** 6, "billion": 10 ** 9}
words = lambda t: re.findall(r"[a-z0-9']+", t.lower()); secs = lambda t: sum(int(x) * 60 ** k for k, x in enumerate(reversed(t.split(":"))))


def script(path):
    L = {}
    for l in path.read_text(encoding="utf-8").splitlines():
        m = re.fullmatch(r"\s*(\d+)\t\[?([\d:]+)[\d.,]*\]?\t(.*)", l)
        if m: L[int(m[1])] = (secs(m[2]), m[3])
    return L


def tables(text):
    """Every heading with its tables, each as (header, rows)."""
    out, rows = [], None
    for l in text.splitlines() + [""]:
        if l.startswith("#"): out.append((l.lstrip("# ").strip(), [])); rows = None
        elif l.strip().startswith("|") and out:
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", x) for x in c): continue
            if rows is None: rows = []; out[-1][1].append((c, rows))
            else: rows.append(c)
        else: rows = None
    return out


def span(t):
    """'31, 34-35' as line numbers. None when it is not of that form."""
    if t in ("-", "not stated", "none", "unknown", ""): return []
    if not re.fullmatch(r"\d+(?:\s*[-\u2013]\s*\d+)?(?:\s*,\s*\d+(?:\s*[-\u2013]\s*\d+)?)*", t): return None
    P = [[int(x) for x in re.split(r"\s*[-\u2013]\s*", p)] for p in re.split(r"\s*,\s*", t)]; return [n for p in P for n in range(p[0], p[-1] + 1)]


def values(t):
    """Figures as numbers: '10k', '10,000' and 'ten thousand' are the same."""
    W = re.findall(r"\d+(?:\.\d+)?|[a-z]+", re.sub(r"(?<=\d),(?=\d{3})", "", t.lower())); out, k = set(), 0
    while k < len(W):
        w = W[k]; v = float(w) if w[0].isdigit() else ONES.get(w, TENS.get(w)); k += 1
        if v is None: continue
        if w in TENS and k < len(W) and 0 < ONES.get(W[k], 0) < 10: v += ONES[W[k]]; k += 1
        while k < len(W) and W[k] in BIG: v *= BIG[W[k]]; k += 1
        out.add(round(v, 4))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script", type=pathlib.Path); ap.add_argument("result", type=pathlib.Path); ap.add_argument("--json", type=pathlib.Path); a = ap.parse_args()
    S = script(a.script); text = a.result.read_text(encoding="utf-8"); T = tables(text); bad, look = [], []; used = set(); points, flows = [], []
    if not S: sys.exit("no numbered lines found in the script")
    topics = {x.strip() for x in pathlib.Path(__file__).with_name("HANDOFF.md").read_text(encoding="utf-8").strip().splitlines()[-1].split(";")}

    def lines(t, where, need=True):
        n = span(t)
        if n is None: bad.append(f"{where}: lines not readable: {t[:40]}"); return []
        if need and not n: bad.append(f"{where}: no lines")
        if (x := [k for k in n if k not in S]): bad.append(f"{where}: lines that are not in the script: {x[:5]}")
        n = [k for k in n if k in S]; used.update(n); return n

    def check_text(t, n, where):
        said = " ".join(S[k][1] for k in range(min(n) - 1, max(n) + 2) if k in S and any(abs(k - x) <= 1 for x in n)) if n else ""
        if (x := values(t) - values(said) - {1}): look.append(f"{where}: figures not in its lines as written: {sorted(x)}")
        if (x := [w for w in dict.fromkeys(re.findall(r"(?<!^)(?<![.!?] )\b[A-Z][A-Za-z0-9.]+\b", t)) if w.lower().strip(".") not in said.lower()]): look.append(f"{where}: names not in its lines as written: {', '.join(x[:6])}")
    names = [h for h, _ in T]; want = [a.script.stem, "Reading", "Interests", "Points"]
    if names[:4] != want or names[-2:] != ["Unused lines", "Unsure"] or not names[4:-2] or any(not h.startswith("Workflow:") for h in names[4:-2]): bad.append(f"headings are not as asked: {names}")
    sellers = set()
    for h, X in T[1:]:
        if h.startswith("Workflow:"):
            if h == "Workflow: none": continue
            f = dict(name=h[9:].strip()); flows.append(f)
            if [c for c, _ in X] != FLOW: bad.append(f"{h}: tables or columns are not as asked"); continue
            f["fields"] = {r[0]: r[1] for r in X[0][1] if len(r) == 2}; f["steps"], f["parts"] = X[1][1], X[2][1]
            if list(f["fields"]) != FIELDS: bad.append(f"{h}: fields are not as asked")
            if f["fields"].get("Status") not in STATUS: bad.append(f"{h}: status {f['fields'].get('Status')}")
            if len(f["steps"]) < 3: bad.append(f"{h}: fewer than 3 steps")
            for r in f["steps"]:
                if len(r) != 4: bad.append(f"{h}: a step with {len(r)} cells"); continue
                check_text(f"{r[1]} {r[2]}".replace("not stated", ""), lines(r[3], f"{h}, step {r[0]}"), f"{h}, step {r[0]}")
            for r in f["parts"]:
                if len(r) != 3 or r[0] not in PARTS: bad.append(f"{h}: a row that is no {', '.join(PARTS)}"); continue
                lines(r[2], f"{h}, {r[0]}", need=r[0] != "Gap" and r[1] != "not stated")
            continue
        if h not in HEAD: continue
        if len(X) != 1 or X[0][0] != HEAD[h]: bad.append(f"{h}: table or columns are not as asked"); continue
        for k, r in enumerate(X[0][1], 1):
            if r[0] == "none": continue
            w = f"{h}, row {k}"
            if len(r) != len(HEAD[h]): bad.append(f"{w}: {len(r)} cells, need {len(HEAD[h])}"); continue
            if h == "Interests":
                sellers.add(r[0]); lines(r[2], w)
                if r[1] not in ("own-offer", "partner"): bad.append(f"{w}: kind {r[1]}")
            if h == "Reading" and r[0] in ("First line", "Middle line", "Last line"):
                m = re.match(r"\D*(\d+)", r[1]); n = int(m[1]) if m else 0
                if n not in S or (r[0] == "First line" and n != min(S)) or (r[0] == "Last line" and n != max(S)): bad.append(f"{w}: {r[0].lower()} is {n}, the script runs from {min(S)} to {max(S)}")
            if h == "Unused lines": lines(r[0], w)
            if h == "Unsure" and span(r[0]) is None: bad.append(f"{w}: lines not readable")
            if h == "Points":
                p = dict(zip(HEAD[h], r)); points.append(p); w = f"point {p['No']}"; n = lines(p["Lines"], w); check_text(p["Point"], n, w)
                for x, ok in ((("Type"), p["Type"] in ("claim", "example", "tool")), ("Kind", p["Kind"] in KIND if p["Type"] == "claim" else p["Kind"] == "-"), ("Backing", p["Backing"] in BACKING),
                              ("Topic", p["Topic"] in topics or p["Topic"].startswith("NEW: ")), ("Interest", p["Interest"] in sellers | {"none shown"}), ("Point", bool(p["Point"])), ("Applies when", bool(p["Applies when"]))):
                    if not ok: bad.append(f"{w}: {x} is '{p[x][:40]}'")
                t = [x.strip() for x in p["Times"].split(",")]
                if not all(re.fullmatch(r"(?:\d+:)?\d?\d:\d\d", x) for x in t): bad.append(f"{w}: times not readable"); continue
                if (x := [y for y in t if n and min(abs(secs(y) - S[k][0]) for k in n) > 5]): bad.append(f"{w}: times that are not at its lines: {x}")
    gap = sorted(set(S) - used)
    if gap: bad.append(f"{len(gap)} script lines are in no point, workflow or unused stretch: {gap[:12]}")
    G = {}; W = words(" \n ".join(S[k][1] for k in sorted(S)))
    for k in range(len(W) - 7): G.setdefault(tuple(W[k:k + 8]), k)
    for h, X in T:
        for _, R in X:
            for k, r in enumerate(R, 1):
                if any(tuple(w[j:j + 8]) in G for c in r for w in [words(c)] for j in range(len(w) - 7)): bad.append(f"{h}, row {k}: more than 7 words in a row from the script")
    print(f"{a.script.stem}: {len(S)} script lines, {len(points)} points, {len(flows)} workflows, {len(bad)} faults, {len(look)} to look at"); [print("Fault:", x) for x in bad]; [print("Look:", x) for x in look]
    if a.json: a.json.write_text(json.dumps(dict(video=a.script.stem, points=points, workflows=flows), indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    sys.exit(bool(bad))


if __name__ == "__main__": main()
