"""Build one repo flow drawing for Obsidian Excalidraw from flow.yaml.

Usage (workspace root):  python Building/repo-diagrams/gtm-signal-scoring/build_repo.py
Reuses the Canvas class from brain/MACHINE/gtm-map/build_map_v2.py.
Grammar: columns are lanes (stage of the flow); a box is a step; solid border = read, dashed border = inferred;
a diamond marker is a human gate; solid arrow = data, dashed arrow = loop; small grey text under a box = tools.
"""
import json, sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "brain" / "MACHINE" / "gtm-map"))
from build_map_v2 import Canvas  # noqa: E402

sys.path.insert(0, str(HERE))
import views  # noqa: E402

FLOW = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "flow.yaml"
COLW, GAPX, BOXW, BOXH, GAPY, TOP = 330, 220, 330, 190, 90, 250
LABW = 90
LANE_FILL = ["#e7f5ff", "#fff3bf", "#ebfbee", "#ffe3e3", "#f3d9fa", "#e3fafc"]


GROUPS = [0]


def group(els):
    """Put the elements in one Excalidraw group so they move together."""
    GROUPS[0] += 1
    for e in els:
        e["groupIds"] = [f"grp{GROUPS[0]}"]


def group_by_containment(els, free):
    """Group every ungrouped text (and gate marker) with the smallest box that contains it."""

    def inside(px, py, r):
        return r["x"] <= px <= r["x"] + r["width"] and r["y"] <= py <= r["y"] + r["height"]

    for e in els:
        if e["groupIds"] or e["id"] in free or e["type"] not in ("text", "diamond"):
            continue
        px, py = (e["x"] + 1, e["y"] + 1) if e["type"] == "text" else (e["x"] + e["width"] / 2, e["y"] + e["height"] / 2)
        hit = [r for r in els if r["type"] == "rectangle" and r is not e and inside(px, py, r)]
        if not hit:
            continue
        r = min(hit, key=lambda r: r["width"] * r["height"])
        if not r["groupIds"]:
            GROUPS[0] += 1
            r["groupIds"] = [f"grp{GROUPS[0]}"]
        e["groupIds"] = list(r["groupIds"])


def bind(arrow, src, dst, pts):
    """Attach the arrow to its two boxes so Obsidian keeps it connected when a box is dragged."""
    for key, box, (px, py) in (("startBinding", src, pts[0]), ("endBinding", dst, pts[-1])):
        fx = min(1, max(0, (px - box["x"]) / box["width"]))
        fy = min(1, max(0, (py - box["y"]) / box["height"]))
        arrow[key] = {"elementId": box["id"], "focus": 0, "gap": 1, "fixedPoint": [round(fx, 3), round(fy, 3)]}
        box["boundElements"].append({"type": "arrow", "id": arrow["id"]})


def box_height(s):
    """Height a step box needs so its text stays inside the border."""
    mark = "read" if s.get("mark") == "read" else "inferred"
    h = 16 + views.est(f"{s['name']}  [{mark}]", BOXW - 20, 17)
    h += views.est(f"When: {s['trigger']}\nIn: {s['in']}\nOut: {s['out']}", BOXW - 20, 13) + 8
    if s.get("why"):
        h += views.est("Why: " + s["why"], BOXW - 20, 12) + 8
    return h + 12


def main():
    global BOXH
    d = yaml.safe_load(FLOW.read_text(encoding="utf-8"))
    BOXH = max(BOXH, int(max(box_height(s) for s in d["stages"])) + 1)
    cv = Canvas()
    cv.text(40, 30, 2400, d["title"], 32)
    cv.text(40, 80, 2400, "Why: " + d["why"], 18)
    cv.text(40, 120, 2400, "Solid border = read in the repo. Dashed border = inferred. Diamond = human gate. Dashed arrow = loop. Grey text = tools. Five more views sit below the tree.", 14, color="#868e96")
    pos, rows, toolsh, boxes = {}, {}, {}, {}
    grid = bool(d.get("grid"))
    for li, lane in enumerate(d.get("lanes", [])):
        x = 40 + li * (COLW + GAPX)
        cv.rect(x - 15, TOP - 102, COLW + 30, 62, LANE_FILL[li], "#868e96")
        cv.text(x, TOP - 96, COLW, f"{lane['label']}  ({lane['stage']})", 16, "center")
    for sec in d.get("sections", []):
        cv.text(40, TOP + sec["row"] * (BOXH + GAPY) - 102, 2400, sec["label"], 22, color="#1864ab")
    for s in d["stages"]:
        if grid:
            li, r = s["col"], s["row"]
        else:
            li = next(i for i, l in enumerate(d["lanes"]) if l["id"] == s["lane"])
            r = rows.get(li, 0)
            rows[li] = r + 1
        x, y = 40 + li * (COLW + GAPX), TOP + r * (BOXH + GAPY)
        pos[s["id"]] = (x, y)
        cv.scope = f"box-{s['id']}"
        first = len(cv.els)
        dash = "solid" if s.get("mark") == "read" else "dashed"
        boxes[s["id"]] = cv.rect(x, y, BOXW, BOXH, LANE_FILL[li], "#1e1e1e", dash, sw=2)
        mark = "read" if s.get("mark") == "read" else "inferred"
        nameh = cv.text(x + 10, y + 8, BOXW - 20, f"{s['name']}  [{mark}]", 17)
        bodyh = cv.text(x + 10, y + 16 + nameh, BOXW - 20, f"When: {s['trigger']}\nIn: {s['in']}\nOut: {s['out']}", 13)
        if s.get("why"):
            cv.text(x + 10, y + 24 + nameh + bodyh, BOXW - 20, "Why: " + s["why"], 12, color="#1864ab")
        toolsh[s["id"]] = 0
        if s.get("tools"):
            toolsh[s["id"]] = cv.text(x + 10, y + BOXH + 4, BOXW - 20, "Tools: " + ", ".join(s["tools"]), 12, color="#868e96")
        actor = str(s.get("agent") or d.get("stage_actor", {}).get(s["id"], ""))
        if s["id"] == "gate" or actor.startswith("Human"):
            cv.rect(x + BOXW - 34, y - 30, 28, 28, "#ffc9c9", "#c92a2a", kind="diamond")
        group(cv.els[first:])
    cv.scope = None
    free, placed = set(), []
    flows = list(d["flows"])
    seen = {(f["from"], f["to"]) for f in flows}
    for b in d.get("branches", []):  # paths that send work back to an earlier step
        for o in b["outcomes"]:
            pair = (b["at"], o.get("to"))
            if o.get("loop") and o.get("to") and o["to"] != b["at"] and pair not in seen:
                seen.add(pair)
                flows.append({"from": b["at"], "to": o["to"], "label": "retry: " + o["label"][:26], "kind": "loop"})
    for n, f in enumerate(flows):
        (x1, y1), (x2, y2) = pos[f["from"]], pos[f["to"]]
        loop = f.get("kind") == "loop"
        c1, c2 = x1 + BOXW / 2, x2 + BOXW / 2
        ty = y2 - 22 - (n % 3) * 7  # run through the gap above the target row; small offset keeps parallel runs apart
        if x1 == x2 and abs(y2 - y1) > BOXH + GAPY + 1:  # same lane, rows apart: out of the side, down the lane gap, back in at the side
            right = y2 > y1
            sx = x1 + BOXW if right else x1
            gx = sx + (GAPX / 2 if right else -GAPX / 2) + ((n % 3) - 1) * 12
            sy, ey = y1 + BOXH / 2, y2 + BOXH / 2
            pts = [(sx, sy), (gx, sy), (gx, ey), (sx, ey)]
            lab = (gx + 4 + LABW / 2, (sy + ey) / 2 + ((n % 4) - 2) * 18)
        elif x1 == x2 and y1 != y2:  # same lane: vertical
            if y2 > y1:
                pts = [(c1, y1 + BOXH + (toolsh[f['from']] + 12 if toolsh[f['from']] else 0)), (c2, y2)]
            else:
                pts = [(c1, y1), (c2, y2 + BOXH)]
            lab = (c1 + 6 + 60, (pts[0][1] + pts[-1][1]) / 2 - 7, 120)
        elif not grid:  # lanes: out of the side, down the lane gap, along below the boxes, up the gap beside the target, in at its side
            fwd = x2 > x1
            sx, ex = (x1 + BOXW, x2) if fwd else (x1, x2 + BOXW)
            sy, ey = y1 + BOXH / 2, y2 + BOXH / 2
            off = ((n % 3) - 1) * 8
            gx = sx + (GAPX / 2 if fwd else -GAPX / 2) + off
            gx2 = ex + (-GAPX / 2 if fwd else GAPX / 2) + off
            if abs(x2 - x1) == COLW + GAPX:  # next lane: one gap serves both ends
                pts = [(sx, sy), (ex, ey)] if y1 == y2 else [(sx, sy), (gx, sy), (gx, ey), (ex, ey)]
                lab = ((sx + ex) / 2, (sy + ey) / 2 - 14) if y1 == y2 else (gx + 4 + LABW / 2, (sy + ey) / 2 + ((n % 5) - 2) * 18)
            else:
                yr = max(y1, y2) + BOXH + 78 + (n % 3) * 3
                pts = [(sx, sy), (gx, sy), (gx, yr), (gx2, yr), (gx2, ey), (ex, ey)]
                lab = ((gx + gx2) / 2, yr - 15, 170)
        elif y1 == y2:  # same row: straight across
            pts = [(x1 + BOXW, y1 + BOXH / 2), (x2, y2 + BOXH / 2)] if x2 > x1 else [(x1, y1 + BOXH / 2), (x2 + BOXW, y2 + BOXH / 2)]
            lab = ((pts[0][0] + pts[-1][0]) / 2, y1 + BOXH / 2 - 14)
        elif grid:  # different row and column: down or up the source column, across the gap, into the target
            if y2 > y1:
                pts = [(c1, y1 + BOXH), (c1, ty), (c2, ty), (c2, y2)]
            else:
                pts = [(c1, y1), (c1, y1 - 22 - (n % 3) * 7), (c2, y1 - 22 - (n % 3) * 7), (c2, y2 + BOXH)]
            lab = ((c1 + c2) / 2, pts[1][1] - 14)
        x0, y0 = pts[0]
        cv.scope = f"flow-{f['from']}-{f['to']}"
        cv.line(x0, y0, pts[-1][0] - x0, pts[-1][1] - y0, arrow=True, dash="dashed" if loop else "solid", color="#e03131" if loop else "#1e1e1e", sw=2)
        a = cv.els[-1]
        bind(a, boxes[f["from"]], boxes[f["to"]], pts)
        a["points"] = [[px - x0, py - y0] for px, py in pts]
        a["width"] = max(p[0] for p in pts) - min(p[0] for p in pts)
        a["height"] = max(p[1] for p in pts) - min(p[1] for p in pts)
        before = len(cv.els)
        lw = lab[2] if len(lab) > 2 else LABW
        lh = views.est(f["label"], lw, 11)
        lx, ly = lab[0] - lw / 2, lab[1]
        clash = lambda: any(lx < ox + ow + 3 and ox < lx + lw + 3 and ly < oy + oh + 3 and oy < ly + lh + 3 for ox, oy, ow, oh in placed)
        for _ in range(8):  # keep labels apart: slide along a bottom run, move down in a lane gap
            if not clash():
                break
            if len(lab) > 2:
                lx += lw + 6
            else:
                ly += lh + 4
        placed.append((lx, ly, lw, lh))
        cv.text(lx, ly, lw, f["label"], 11, "center", color="#c92a2a" if loop else "#495057")
        free.update(e["id"] for e in cv.els[before:])
    cv.scope = None
    maxy = max(e["y"] + e.get("height", 0) for e in cv.els if e["type"] != "arrow") + 40
    maxy = views.render(cv, d, maxy + 80)
    if d.get("gaps"):
        cv.text(40, maxy, 2400, "Not read: " + " ".join(d["gaps"]), 14, color="#c92a2a")
    group_by_containment(cv.els, free)
    drawing = {"type": "excalidraw", "version": 2, "source": "Building/repo-diagrams/build_repo.py", "elements": cv.els,
               "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff"}, "files": {}}
    texts = "\n\n".join(f"{e['text'].replace(chr(10), ' / ')} ^{e['id']}" for e in cv.els if e["type"] == "text")
    md = ("---\nexcalidraw-plugin: parsed\ntags: [excalidraw]\ngenerated: true\n---\n"
          "==Switch to Excalidraw view in the More Options menu of this document.==\n\n# Excalidraw Data\n\n## Text Elements\n"
          f"{texts}\n\n%%\n## Drawing\n```json\n{json.dumps(drawing, indent=1)}\n```\n%%\n")
    out = FLOW.with_name(f"{d['repo']}.excalidraw.md")
    out.write_text(md, encoding="utf-8", newline="\n")
    print(f"wrote {out}: {len(cv.els)} elements, {len(d['stages'])} stages, {len(d['flows'])} arrows")


if __name__ == "__main__":
    main()
