#!/usr/bin/env python3
"""Join emotion tags to script lines, on this computer only. Output holds script text: never commit it.
Usage: join.py OUTDIR   (SCRIPTS_LOCAL = the private scripts-local folder; MEDIA = extra transcript folder)"""
import os, sys, re, ast, glob, pathlib
REPO = pathlib.Path(__file__).resolve().parents[4]
CC = REPO / "Work/content-creation"
LOC = pathlib.Path(os.environ["SCRIPTS_LOCAL"])
MEDIA = pathlib.Path(os.environ.get("MEDIA", CC / "references/long-form/media"))
SKIP = {"-dwof7n7ELE", "DoPx2vGYkoA", "NjNHNa1R_OM"}   # scripts came from dubbed audio

# reuse the line splitter of the queue script, so line numbers match the tags
src = (REPO / "scripts/idea-bank-queue.py").read_text()
keep = {"words", "flat", "split_long", "lines_of"}
mod = ast.Module(body=[n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in keep
                       or isinstance(n, ast.Assign) and any(getattr(t, "id", "") in ("TS", "ID", "SUB", "CUT") for t in n.targets)], type_ignores=[])
ns = {"re": re, "pathlib": pathlib}
exec(compile(mod, "queue", "exec"), ns)

def text_lines(v):
    parts = sorted(glob.glob(str(LOC / "_work/an/raw" / f"{v}.part*.tsv")), key=lambda p: int(re.search(r"part(\d+)", p)[1]))
    if parts:
        rows = {}
        for p in parts:
            for l in open(p, encoding="utf-8"):
                c = l.rstrip("\n").split("\t")
                if c[0].isdigit(): rows[c[0]] = (c[1], c[2])
        return rows
    for base in (LOC / "_queue", MEDIA):
        if (base / v / "transcript.txt").exists():
            ns["LOCAL"] = base
            return {r[0]: (r[1], r[2]) for r in ns["lines_of"](v)}
    return None

out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
for f in sorted((CC / "emotion-analysis/tags").glob("*.tsv")):
    v = f.stem
    if v in SKIP: continue
    lines = text_lines(v)
    tags = [l.split("\t") for l in f.read_text(encoding="utf-8").splitlines()[1:]]
    if lines is None: print(v, "NO TEXT"); continue
    bad = sum(1 for t in tags if t[0] not in lines or lines[t[0]][0][-5:] != t[1][-5:])
    if bad > len(tags) // 10:   # hand-split lines: place each tag by its time stamp instead
        import subprocess, collections
        seg = out / f"{v}.seg"
        subprocess.run([sys.executable, "-I", str(REPO / ".claude/skills/sentiment-analysis/scripts/segment.py"), str(MEDIA / v / "transcript.txt"), "long", str(seg)], check=True)
        by = collections.defaultdict(list)
        for l in seg.read_text(encoding="utf-8").splitlines():
            c = l.split("\t"); by[c[1][-5:]].append(c[2])
        lines = {}
        for t in tags:
            q = by.get(t[1][-5:]); lines[t[0]] = (t[1], q.pop(0) if q else "")
        print(v, "placed by time, empty=%d" % sum(not x[1] for x in lines.values()), end=" ")
    with open(out / f"{v}.tsv", "w", encoding="utf-8") as w:
        for t in tags:
            w.write("\t".join([t[0], t[1], t[2], t[3], t[4], t[7], lines.get(t[0], ("", ""))[1]]) + "\n")
    print(v, len(tags), len(lines), "mismatch=%d" % bad)
