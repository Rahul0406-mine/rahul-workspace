"""Overlap and group test for a built drawing. Usage: python overlap_test.py <file.excalidraw.md>"""
import json, re, sys
t = open(sys.argv[1], encoding="utf-8").read()
els = json.loads(re.search(r"```json\n(.*?)\n```", t, re.S).group(1))["elements"]
texts = [e for e in els if e["type"] == "text"]
rects = [e for e in els if e["type"] in ("rectangle", "diamond")]


def ov(a, b):
    return (min(a["x"] + a["width"], b["x"] + b["width"]) - max(a["x"], b["x"]),
            min(a["y"] + a["height"], b["y"] + b["height"]) - max(a["y"], b["y"]))


tt = [(a["text"][:30], b["text"][:30]) for i, a in enumerate(texts) for b in texts[i + 1:] if min(ov(a, b)) > 2]
tb = []
for tx in texts:
    own = [r for r in rects if r["x"] <= tx["x"] + 1 <= r["x"] + r["width"] and r["y"] <= tx["y"] + 1 <= r["y"] + r["height"]]
    own = min(own, key=lambda r: r["width"] * r["height"]) if own else None
    for r in rects:
        if r is not own and min(ov(tx, r)) > 2:
            tb.append(tx["text"][:30])
    if own and tx["y"] + tx["height"] > own["y"] + own["height"] + 1:
        tb.append("overflow: " + tx["text"][:30])
at = ab = 0
for a in els:
    if a["type"] != "arrow":
        continue
    pts = [(a["x"] + p[0], a["y"] + p[1]) for p in a["points"]]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        seg = {"x": min(x1, x2) - 1, "y": min(y1, y2) - 1, "width": abs(x2 - x1) + 2, "height": abs(y2 - y1) + 2}
        for tx in texts:
            if min(ov(seg, tx)) > 2:
                at += 1
                if at <= 6: print("  AT", tx["text"][:30].replace(chr(10), " "))
        for r in rects:
            if r["type"] == "rectangle" and min(ov(seg, r)) > 4 and not (seg["x"] < r["x"] + 3 or seg["x"] + seg["width"] > r["x"] + r["width"] - 3) and not (seg["y"] + seg["height"] < r["y"] + 3):
                ab += 1
                if ab <= 6: print("  AB", int(r["x"]), int(r["y"]), int(r["width"]), int(r["height"]))
ungrouped = sum(1 for e in texts if not e["groupIds"])
print(f"text-text {len(tt)} | text over foreign box or overflow {len(tb)} | arrow through text {at} | arrow through box {ab} | ungrouped texts {ungrouped}")
for x in tt[:6]: print("  TT", x)
for x in tb[:6]: print("  TB", x)
