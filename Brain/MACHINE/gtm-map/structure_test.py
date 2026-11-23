"""Structure test for built drawings. Usage: python structure_test.py <file.excalidraw.md> [more files]

Checks what overlap_test.py does not: duplicate identifiers, arrows too short, shapes with no size,
arrow ends away from any box edge, bindings and container ids that point at nothing, small text.
"""
import json
import re
import sys
from collections import Counter

EDGE_TOLERANCE = 15
TEXT_FLOOR = 14


B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="


def lz_decompress_base64(data):
    """LZString decompressFromBase64 (Obsidian Excalidraw stores re-saved drawings this way)."""
    data = re.sub(r"\s", "", data)
    vals = [B64.index(c) for c in data]
    n = len(vals)
    st = {"val": vals[0], "pos": 32, "idx": 1}

    def bits(count):
        out, power = 0, 1
        for _ in range(count):
            resb = st["val"] & st["pos"]
            st["pos"] >>= 1
            if st["pos"] == 0:
                st["pos"] = 32
                st["val"] = vals[st["idx"]] if st["idx"] < n else 0
                st["idx"] += 1
            out |= (1 if resb > 0 else 0) * power
            power <<= 1
        return out

    d = {0: 0, 1: 1, 2: 2}
    size, enlarge, nb = 4, 4, 3
    first = bits(2)
    if first == 2:
        return ""
    c = chr(bits(8 if first == 0 else 16))
    d[3] = c
    w = c
    result = [c]
    while True:
        if st["idx"] > n:
            return ""
        c = bits(nb)
        if c in (0, 1):
            d[size] = chr(bits(8 if c == 0 else 16))
            c = size
            size += 1
            enlarge -= 1
        elif c == 2:
            return "".join(result)
        if enlarge == 0:
            enlarge = 2 ** nb
            nb += 1
        if c in d:
            entry = d[c]
        elif c == size:
            entry = w + w[0]
        else:
            return None
        result.append(entry)
        d[size] = w + entry[0]
        size += 1
        enlarge -= 1
        w = entry
        if enlarge == 0:
            enlarge = 2 ** nb
            nb += 1


def load(path):
    t = open(path, encoding="utf-8").read()
    m = re.search(r"```json\n(.*?)\n```", t, re.S)
    if m:
        return json.loads(m.group(1))["elements"]
    m = re.search(r"```compressed-json\n(.*?)\n```", t, re.S)
    return json.loads(lz_decompress_base64(m.group(1)))["elements"]


def near_edge(px, py, boxes):
    """True when the point lies within tolerance of any box border."""
    for b in boxes:
        x0, y0, x1, y1 = b["x"], b["y"], b["x"] + b["width"], b["y"] + b["height"]
        inside_x = x0 - EDGE_TOLERANCE <= px <= x1 + EDGE_TOLERANCE
        inside_y = y0 - EDGE_TOLERANCE <= py <= y1 + EDGE_TOLERANCE
        if inside_x and inside_y and (min(abs(px - x0), abs(px - x1)) <= EDGE_TOLERANCE or min(abs(py - y0), abs(py - y1)) <= EDGE_TOLERANCE):
            return True
    return False


def run(path):
    els = load(path)
    ids = [e["id"] for e in els]
    by_id = {e["id"]: e for e in els}
    boxes = [e for e in els if e["type"] in ("rectangle", "diamond", "ellipse")]
    arrows = [e for e in els if e["type"] == "arrow"]
    res = {}
    res["duplicate ids"] = [i for i, n in Counter(ids).items() if n > 1]
    res["arrow too short"] = [a["id"] for a in arrows if len(a["points"]) < 2 or all(p == [0, 0] for p in a["points"])]
    res["shape without size"] = [e["id"] for e in boxes if e["width"] <= 0 or e["height"] <= 0]
    off = []
    for a in arrows:
        pts = [(a["x"] + p[0], a["y"] + p[1]) for p in a["points"]]
        for end in (pts[0], pts[-1]):
            if not near_edge(end[0], end[1], boxes):
                off.append(a["id"])
                break
    res["arrow end away from any box edge"] = off
    bad_bind = []
    for e in els:
        for b in e.get("boundElements") or []:
            if b["id"] not in by_id:
                bad_bind.append((e["id"], b["id"]))
        if e["type"] == "text" and e.get("containerId") and e["containerId"] not in by_id:
            bad_bind.append((e["id"], e["containerId"]))
        if e["type"] == "arrow":
            for k in ("startBinding", "endBinding"):
                if e.get(k) and e[k]["elementId"] not in by_id:
                    bad_bind.append((e["id"], e[k]["elementId"]))
    res["binding to nothing"] = bad_bind
    texts = [e for e in els if e["type"] == "text"]
    res[f"text under {TEXT_FLOOR} pixels"] = [e["id"] for e in texts if e["fontSize"] < TEXT_FLOOR]
    sizes = Counter(e["fontSize"] for e in texts)
    bound = sum(1 for a in arrows if a.get("startBinding") and a.get("endBinding"))
    print(f"{path}")
    print(f"  elements {len(els)} | arrows {len(arrows)} | arrows bound both ends {bound} | texts {len(texts)}")
    print("  text sizes " + ", ".join(f"{s}px x{n}" for s, n in sorted(sizes.items())))
    for k, v in res.items():
        print(f"  {k}: {len(v)}" + (f"  e.g. {v[:3]}" if v else ""))
    return res


if __name__ == "__main__":
    for p in sys.argv[1:]:
        run(p)
