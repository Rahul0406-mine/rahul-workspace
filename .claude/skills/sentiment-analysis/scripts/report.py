#!/usr/bin/env python3
"""Counts, emotion curve, hooks, draft checks and cross-script patterns from tagged TSVs.

Input rows (tab separated, no header), 11 columns, as AGENT_BRIEF.md defines:
  n, ts, line, move, function, devices, stance, feeling, intensity, key_words, note
A script split into parts (<id>.part1.tsv, <id>.part2.tsv) is joined in part order.

  python3 report.py script FILE_OR_ID_PREFIX [--draft] [--kind short|long] [--json]
  python3 report.py corpus DIR [--creators MAP.tsv] [--out DIR]

`script` prints the per-script outputs of tag-system section 3; with --draft it also
lists weak-hook and flat-stretch findings. `corpus` writes hooks.md, patterns.md and
counts.tsv across every script in DIR (tag-system section 4).
The flat and hook thresholds below are defaults chosen by Claude, not Rahul's rules.
"""
import argparse, collections, glob, json, os, re, sys

COLS = ["n", "ts", "line", "move", "function", "devices", "stance", "feeling", "intensity", "key_words", "note"]
FLAT_RUN = {"short": 4, "long": 8}       # lines in a row at intensity 1 with no device and no feeling change
REHOOK_GAP_S = 120                        # long form: seconds with no re-hook, open loop or tease
STOP = set("a an the of to in on at for and or but is are was be it this that these those i you we he she they "
           "my your our its with as so do does did just going gonna can will would have has had there here what "
           "how not no yes if then than from by about up out".split())


def main_tag(v):
    return v.split(":")[0].strip()


def secs(ts):
    try:
        parts = [float(p) for p in ts.split(":")]
    except ValueError:
        return 0.0
    s = 0.0
    for p in parts:
        s = s * 60 + p
    return s


def load(path_or_prefix):
    if os.path.isfile(path_or_prefix):
        files = [path_or_prefix]
    else:
        files = sorted(glob.glob(path_or_prefix + ".part*.tsv"), key=lambda p: int(re.search(r"part(\d+)", p)[1]))
        files = files or sorted(glob.glob(path_or_prefix + ".tsv"))
    if not files:
        sys.exit(f"no TSV for {path_or_prefix}")
    rows, bad = [], 0
    for f in files:
        for ln in open(f, encoding="utf-8"):
            ln = ln.rstrip("\n")
            if not ln.strip():
                continue
            cells = ln.split("\t")
            if len(cells) != len(COLS):
                bad += 1
                continue
            r = dict(zip(COLS, cells))
            r["devices_list"] = [d.strip() for d in r["devices"].split(";") if d.strip() not in ("", "-")]
            try:
                r["intensity"] = int(r["intensity"])
            except ValueError:
                r["intensity"] = 1
            rows.append(r)
    return rows, bad, files


def guess_kind(rows):
    return "long" if rows and secs(rows[-1]["ts"]) >= 180 else "short"


def script_report(rows, kind, draft):
    mv = collections.Counter(main_tag(r["move"]) for r in rows)
    fn = collections.Counter(main_tag(r["function"]) for r in rows)
    shifts = sum(1 for a, b in zip(rows, rows[1:]) if a["stance"] != b["stance"] or a["feeling"] != b["feeling"])
    if kind == "short":
        hook = [r for r in rows[:3] if main_tag(r["function"]) == "Hook"]
    else:
        hook = [r for r in rows if secs(r["ts"]) < 60 and main_tag(r["function"]) == "Hook"]
    rep = {
        "kind": kind,
        "lines": len(rows),
        "agree": mv["Agree"], "disagree": mv["Disagree"], "doubt": mv["Doubt"], "reverse": mv["Reverse"],
        "contradictions": mv["Disagree"] + mv["Doubt"] + mv["Reverse"] + fn["Contrast"],
        "agreements": mv["Agree"],
        "statements": fn["Claim"] + fn["Proof"] + fn["Payoff"],
        "distinct_stances": len({r["stance"] for r in rows}),
        "distinct_feelings": len({r["feeling"] for r in rows}),
        "emotion_shifts": shifts,
        "move_counts": dict(mv.most_common()),
        "function_counts": dict(fn.most_common()),
        "hook": [{"n": r["n"], "ts": r["ts"], "line": r["line"], "function": r["function"], "devices": r["devices"]} for r in hook],
        "curve": [[r["n"], r["ts"], r["feeling"], r["intensity"]] for r in rows],
        "other_notes": [f'{r["n"]}: {r["note"]}' for r in rows if "other" in (r["move"], r["function"], r["stance"], r["feeling"]) or "other" in r["devices_list"]],
    }
    if draft:
        rep["draft_findings"] = draft_checks(rows, kind, hook)
    return rep


def draft_checks(rows, kind, hook):
    out = []
    if not hook:
        where = "first 3 lines" if kind == "short" else "first 60 seconds"
        out.append(f"Weak hook: no line tagged Hook in the {where}.")
    else:
        if max(r["intensity"] for r in hook) < 3:
            out.append(f"Weak hook: the hook peaks at intensity {max(r['intensity'] for r in hook)}; strong openings in the study reach 3.")
        if not any(r["devices_list"] for r in hook):
            out.append("Weak hook: no retention device (open loop, specific number, direct you, and so on) in the hook lines.")
        if all(r["feeling"] == "informed" for r in hook):
            out.append("Weak hook: the viewer feeling on every hook line is only 'informed'.")
    run = []
    def flush():
        if len(run) >= FLAT_RUN[kind]:
            out.append(f"Flat stretch: lines {run[0]['n']} to {run[-1]['n']} ({run[0]['ts']} to {run[-1]['ts']}): "
                       f"{len(run)} lines at intensity 1, no retention device, feeling stays '{run[0]['feeling']}'.")
    for r in rows:
        if r["intensity"] == 1 and not r["devices_list"] and (not run or r["feeling"] == run[-1]["feeling"]):
            run.append(r)
        else:
            flush()
            run = [r] if (r["intensity"] == 1 and not r["devices_list"]) else []
    flush()
    if kind == "long":
        pulls = [secs(r["ts"]) for r in rows if main_tag(r["function"]) == "Re-hook"
                 or {"open loop", "tease of what's coming", "cliffhanger before cut", "topper"} & set(r["devices_list"])]
        marks = [0.0] + pulls + [secs(rows[-1]["ts"])]
        for a, b in zip(marks, marks[1:]):
            if b - a > REHOOK_GAP_S:
                out.append(f"No pull forward for {int(b - a)} s ({int(a)//60:02d}:{int(a)%60:02d} to {int(b)//60:02d}:{int(b)%60:02d}): no Re-hook, open loop, tease, topper or cliffhanger.")
    if not any(main_tag(r["function"]) == "CTA" for r in rows):
        out.append("No CTA line anywhere in the script.")
    return out or ["No weak hook or flat stretch found by the automatic checks. Read the curve anyway."]


def print_script(rep):
    keys = ["kind", "lines", "agree", "disagree", "doubt", "reverse", "contradictions", "agreements",
            "statements", "distinct_stances", "distinct_feelings", "emotion_shifts"]
    print("| Count | Value |\n|---|---|")
    for k in keys:
        print(f"| {k.replace('_', ' ')} | {rep[k]} |")
    print("\nHook:")
    for h in rep["hook"] or [{"n": "-", "ts": "-", "line": "(no Hook line in the hook window)", "function": "", "devices": ""}]:
        print(f"  [{h['ts']}] {h['line']}  ({h['function']}; {h['devices']})")
    print("\nEmotion curve (line, time, viewer feeling, intensity):")
    for n, ts, f, i in rep["curve"]:
        print(f"  {n:>4} {ts:>6}  {'#' * i:<3} {f}")
    if rep["other_notes"]:
        print("\n'other' notes for Rahul to review:")
        for o in rep["other_notes"]:
            print("  " + o)
    if "draft_findings" in rep:
        print("\nDraft findings:")
        for f in rep["draft_findings"]:
            print("  - " + f)


def corpus(dirpath, creators_path, out):
    creators = {}
    if creators_path:
        for ln in open(creators_path, encoding="utf-8"):
            if "\t" in ln:
                k, v = ln.rstrip("\n").split("\t", 1)
                creators[k] = v
    ids = sorted({re.sub(r"(\.part\d+)?\.tsv$", "", os.path.basename(p)) for p in glob.glob(os.path.join(dirpath, "*.tsv"))})
    hooks = collections.defaultdict(list)
    grams = collections.defaultdict(lambda: [0, set()])
    turn_words = collections.Counter()
    by_kind = collections.defaultdict(list)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "counts.tsv"), "w", encoding="utf-8") as ct:
        ct.write("id\tcreator\tkind\tlines\tcontradictions\tagreements\tstatements\tdistinct_stances\tdistinct_feelings\temotion_shifts\n")
        for i in ids:
            rows, _, _ = load(os.path.join(dirpath, i))
            if not rows:
                continue
            kind = guess_kind(rows)
            rep = script_report(rows, kind, False)
            who = creators.get(i, "unknown")
            by_kind[kind].append(rep)
            ct.write(f"{i}\t{who}\t{kind}\t{rep['lines']}\t{rep['contradictions']}\t{rep['agreements']}\t{rep['statements']}\t"
                     f"{rep['distinct_stances']}\t{rep['distinct_feelings']}\t{rep['emotion_shifts']}\n")
            if kind == "short":
                for h in rep["hook"][:1]:
                    sub = h["function"].split(":", 1)[-1] if ":" in h["function"] else "-"
                    hooks[sub].append((who, i, h["line"]))
            # Collapse runs that only continue the same function, so "Continue>Teach" x5 counts once.
            seq = []
            for r in rows:
                m, f = main_tag(r["move"]), main_tag(r["function"])
                if seq and m == "Continue" and seq[-1].endswith(">" + f):
                    continue
                seq.append(f"{m}>{f}")
            for n in (3, 4, 5):
                for k in range(len(seq) - n + 1):
                    g = " | ".join(seq[k:k + n])
                    grams[g][0] += 1
                    grams[g][1].add(who)
            for r in rows:
                if main_tag(r["move"]) in ("Disagree", "Doubt", "Reverse", "Pivot") or {"open loop", "topper", "tease of what's coming"} & set(r["devices_list"]):
                    w = re.findall(r"[a-z']+", r["key_words"].lower())
                    for n in (2, 3, 4):
                        for k in range(len(w) - n + 1):
                            g = w[k:k + n]
                            if not all(x in STOP for x in g):
                                turn_words[" ".join(g)] += 1
    with open(os.path.join(out, "hooks.md"), "w", encoding="utf-8") as f:
        f.write("# Short-form hooks by hook sub-tag\n\n")
        for sub, items in sorted(hooks.items(), key=lambda x: -len(x[1])):
            f.write(f"## {sub} ({len(items)})\n")
            for who, i, line in items:
                f.write(f"- {who} ({i}): {line}\n")
            f.write("\n")
    with open(os.path.join(out, "patterns.md"), "w", encoding="utf-8") as f:
        f.write("# Recurring Move>Function sequences (3 to 5 steps), seen in 3 or more places\n\nRuns of Continue lines with the same function count as one step. Only sequences with at least one turn are listed.\n\n| Sequence | Times | Creators |\n|---|---|---|\n")
        # Keep sequences with at least one turn (a move other than Continue) in them.
        top = [(g, c, w) for g, (c, w) in grams.items() if c >= 3 and any(not p.startswith("Continue>") for p in g.split(" | "))]
        for g, c, w in sorted(top, key=lambda x: (-x[1], x[0]))[:60]:
            f.write(f"| {g} | {c} | {', '.join(sorted(w))} |\n")
        f.write("\n# Words at turns and loops (2 to 4 words, 3 or more times)\n\n")
        for p, c in turn_words.most_common(60):
            if c >= 3:
                f.write(f"- {p} ({c})\n")
        f.write("\n# Short vs long form (averages per script)\n\n| Measure | Short | Long |\n|---|---|---|\n")
        for k in ("lines", "contradictions", "agreements", "statements", "distinct_feelings", "emotion_shifts"):
            vals = []
            for kind in ("short", "long"):
                rs = by_kind[kind]
                vals.append(f"{sum(r[k] for r in rs) / len(rs):.1f}" if rs else "-")
            f.write(f"| {k.replace('_', ' ')} | {vals[0]} | {vals[1]} |\n")
        f.write(f"\nScripts: {len(by_kind['short'])} short, {len(by_kind['long'])} long. Long means the last line starts at 03:00 or later.\n")
    print(f"wrote {out}/counts.tsv, hooks.md, patterns.md for {len(ids)} scripts")


def cli():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("script"); s.add_argument("path"); s.add_argument("--draft", action="store_true")
    s.add_argument("--kind", choices=["short", "long"]); s.add_argument("--json", action="store_true")
    c = sub.add_parser("corpus"); c.add_argument("dir"); c.add_argument("--creators"); c.add_argument("--out", default=".")
    a = ap.parse_args()
    if a.cmd == "script":
        rows, bad, files = load(a.path)
        if bad:
            print(f"WARNING: {bad} rows without 11 columns were skipped in {files}", file=sys.stderr)
        rep = script_report(rows, a.kind or guess_kind(rows), a.draft)
        print(json.dumps(rep, indent=1) if a.json else "", end="")
        if not a.json:
            print_script(rep)
    else:
        corpus(a.dir, a.creators, a.out)


if __name__ == "__main__":
    cli()
