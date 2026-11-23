"""Build the GTM map: one Excalidraw drawing and its embedded-note files, from gtm-map.yaml and the source files.

Usage (from the workspace root):  python Building/gtm-map/build_map.py [--out Building/gtm-map/out]

Writes <out>/gtm-map.excalidraw.md and <out>/notes/*.md. Content comes from gtm-map.yaml, skills.csv, key-phrases.csv and
repos/repos.yaml; layout is in this file only. Excalidraw frames cannot nest, so the outer frame is a plain rectangle and
the five inner frames are real frames. Each card links to its note with [[name]] (click opens the note).
"""
import argparse, csv, json, re, textwrap
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SEED = 3000
FONT = 2
W = 2600  # inner frame width
GAP = 140

COVER = {"covered": "#40c057", "partial": "#fab005", "verify": "#fd7e14", "gap": "#fa5252", "none": "#ced4da"}
LABEL_COL = {"required": "#1864ab", "preferred": "#4dabf7", "responsibility": "#a5d8ff", "mentioned": "#dee2e6"}
STATE_STYLE = {"studied": ("#ffffff", "#2f9e44", "solid"), "lightly read": ("#fff9db", "#f08c00", "solid"),
               "pending": ("#f1f3f5", "#868e96", "solid"), "unknown": ("#f1f3f5", "#868e96", "dashed")}


class Canvas:
    def __init__(self):
        self.els, self.n = [], 0
        self.scope, self.scount = None, {}  # scope names a stage or flow, so its element ids do not shift when others are added

    def _base(self, kind, x, y, w, h):
        self.n += 1
        i = self.n
        if self.scope:
            k = self.scount[self.scope] = self.scount.get(self.scope, 0) + 1
            eid = f"{self.scope}-{kind[:3]}{k}"
        else:
            eid = f"{kind[:3]}{i}"
        return {"id": eid, "type": kind, "x": x, "y": y, "width": w, "height": h, "angle": 0, "strokeColor": "#1e1e1e",
                "backgroundColor": "transparent", "fillStyle": "solid", "strokeWidth": 1, "strokeStyle": "solid", "roughness": 0,
                "opacity": 100, "groupIds": [], "frameId": None, "roundness": None, "seed": SEED + i, "version": 1,
                "versionNonce": SEED + i, "isDeleted": False, "boundElements": [], "updated": 1, "link": None, "locked": False}

    def rect(self, x, y, w, h, fill="transparent", stroke="#1e1e1e", dash="solid", link=None, kind="rectangle", sw=1, round_=True):
        r = self._base(kind, x, y, w, h)
        r.update({"backgroundColor": fill, "strokeColor": stroke, "strokeStyle": dash, "link": link, "strokeWidth": sw})
        if round_ and kind == "rectangle":
            r["roundness"] = {"type": 3}
        self.els.append(r)
        return r

    def text(self, x, y, w, txt, size=16, align="left", color="#1e1e1e", link=None, wrap=True):
        cpl = max(4, int(w / (size * 0.52)))
        lines = []
        for para in str(txt).split("\n"):
            lines += (textwrap.wrap(para, cpl) or [""]) if wrap else [para]
        body = "\n".join(lines)
        h = len(lines) * size * 1.25
        t = self._base("text", x, y, w, h)
        t.update({"text": body, "originalText": body, "fontSize": size, "fontFamily": FONT, "textAlign": align,
                  "verticalAlign": "top", "containerId": None, "lineHeight": 1.25, "baseline": size, "autoResize": False,
                  "strokeColor": color, "link": link})
        self.els.append(t)
        return h

    def line(self, x, y, dx, dy, arrow=False, dash="solid", color="#1e1e1e", sw=1):
        a = self._base("arrow" if arrow else "line", x, y, abs(dx), abs(dy))
        a.update({"points": [[0, 0], [dx, dy]], "lastCommittedPoint": None, "startBinding": None, "endBinding": None,
                  "startArrowhead": None, "endArrowhead": "arrow" if arrow else None, "strokeStyle": dash,
                  "strokeColor": color, "strokeWidth": sw})
        self.els.append(a)


def load():
    d = yaml.safe_load((HERE / "gtm-map.yaml").read_text(encoding="utf-8"))
    skills = list(csv.DictReader((ROOT / d["sources"]["skills"]).open(encoding="utf-8")))
    for s in skills:
        for k in ("distinct_jobs", "distinct_companies", "required", "preferred", "responsibility", "mentioned"):
            s[k] = int(s[k])
        s["pct_of_jobs"] = float(s["pct_of_jobs"])
    skills.sort(key=lambda s: -s["distinct_jobs"])
    phrases = list(csv.DictReader((ROOT / d["sources"]["phrases"]).open(encoding="utf-8")))
    repos_yaml = {r["id"]: r for r in yaml.safe_load((ROOT / d["sources"]["repos"]).read_text(encoding="utf-8"))["repos"]}
    return d, skills, phrases, repos_yaml


def place(cv, start, frame, dx, dy):
    """Move every element added since `start` by (dx, dy) and put it in `frame`."""
    for e in cv.els[start:]:
        e["x"] += dx
        e["y"] += dy
        e["frameId"] = frame["id"]


def frame_el(cv, name, x, y, h, w=None):
    f = cv._base("frame", x, y, w or W, h)
    f["name"] = name
    f["roundness"] = None
    return f


def height_of(cv, start):
    return max((e["y"] + (e["height"] if e["type"] != "arrow" and e["type"] != "line" else abs(e["points"][1][1])) for e in cv.els[start:]), default=0)


# ---------------------------------------------------------------- frames
def f_overview(cv, d):
    stages = d["stages"]
    cx, cy, rx, ry = 700, 560, 560, 400
    import math
    cv.text(40, 20, 1400, "Overview and categories: the nine stages of one GTM Engineer chain. Colour of a stage is its colour in every frame.", 22, wrap=True)
    cv.rect(cx - 150, cy - 70, 300, 140, "#1e1e1e", "#1e1e1e", kind="ellipse")
    cv.text(cx - 130, cy - 24, 260, "GTM Engineer", 28, "center", "#ffffff")
    nodes = []
    for i, s in enumerate(stages):
        ang = -math.pi / 2 + i * 2 * math.pi / len(stages)
        nx, ny = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
        nodes.append((nx, ny, s))
    for nx, ny, s in nodes:
        cv.line(cx, cy, nx - cx, ny - cy, color="#868e96")
    for i, (nx, ny, s) in enumerate(nodes, 1):
        bw, bh = 250, 96
        cv.rect(nx - bw / 2, ny - bh / 2, bw, bh, s["colour"], "#1e1e1e", link=f"[[gtm-stage-{s['id']}]]")
        cv.text(nx - bw / 2 + 10, ny - 30, bw - 20, f"{i}  {s['name']}", 20, "center")
        cv.text(nx - bw / 2 + 10, ny + 14, bw - 20, f"Days: {s['days']}", 13, "center", "#495057")
    # right panel: other category views
    px = 1500
    cv.text(px, 90, 960, "Two other ways to cut the same material", 22)
    cv.rect(px, 150, 960, 330, "#f8f9fa", "#868e96")
    cv.text(px + 20, 165, 920, "Skill groups (from 302 job descriptions)", 18)
    return px


def f_overview_panel(cv, d, skills, px):
    groups = [("tool", "Tools"), ("technical", "Technical skills"), ("business", "Business skills")]
    y = 205
    for g, name in groups:
        n = sum(1 for s in skills if s["group"] == g)
        top = next(s for s in skills if s["group"] == g)
        cv.rect(px + 20, y, 920, 80, "#ffffff", "#adb5bd", link={"tool": "[[gtm-skills-tools]]", "technical": "[[gtm-skills-technical]]", "business": "[[gtm-skills-business]]"}[g])
        cv.text(px + 36, y + 10, 880, f"{name}: {n} skills counted", 18)
        cv.text(px + 36, y + 42, 880, f"Top: {top['skill']}, {top['pct_of_jobs']}% of jobs", 15, color="#495057")
        y += 95
    cv.rect(px, 510, 960, 480, "#f8f9fa", "#868e96", link="[[gtm-ideas]]")
    cv.text(px + 20, 525, 920, f"Project ideas: 59 ideas in {len(d['idea_categories'])} categories (full list in the note)", 18)
    yy = 570
    for i, c in enumerate(d["idea_categories"]):
        col = i % 2
        row = i // 2
        cv.text(px + 24 + col * 470, 570 + row * 50, 440, c, 15, color="#343a40")
    cv.text(px, 1010, 960, "The stages are the main cut because they join the frames: each stage has tools, skills, repos and one mini project.", 15, color="#495057")


VERB_COL = {"Retrieve": "#d0ebff", "Analyse": "#fff3bf", "Create": "#d3f9d8", "Store and route": "#e5dbff"}


def ctext(cv, x, y, w, boxh, txt, size=14, align="left", color="#1e1e1e", link=None):
    """Text vertically centred in a box of height boxh whose top is y."""
    h = cv.text(x, y, w, txt, size, align, color, link)
    cv.els[-1]["y"] = y + (boxh - h) / 2
    return h


def f_tree(cv, d):
    """Frame A: information flow tree. Root on the left, one row per stage; read left to right inside a row, top to bottom down the spine."""
    st = d["stages"]
    rh, pitch, y0 = 140, 170, 100
    cv.text(0, 0, 2300, "Overview: GTM is information moving from one point to the next. Each stage retrieves, analyses, creates or stores it. Read each row left to right, the chain top to bottom.", 22)
    for x, w, lab in ((340, 280, "Stage"), (650, 520, "Information in"), (1210, 120, "Does"), (1370, 540, "Information out"), (1950, 450, "Free tool, and skills it proves")):
        cv.text(x, 62, w, lab, 14, "center" if lab == "Does" else "left", "#868e96")
    total = (len(st) - 1) * pitch + rh
    cy = y0 + total / 2
    cv.rect(0, cy - 110, 280, 220, "#1e1e1e", "#1e1e1e", kind="ellipse")
    ctext(cv, 20, cy - 110, 240, 220, "GTM Engineer"+chr(10)+"from public data to a draft a human sends", 22, "center", "#ffffff")
    cv.line(280, cy, 30, 0, color="#868e96")
    cv.line(310, y0 + rh / 2, 0, (len(st) - 1) * pitch, color="#868e96")
    for i, s in enumerate(st):
        y = y0 + i * pitch
        cy_i = y + rh / 2
        cv.line(310, cy_i, 30, 0, color="#868e96")
        cv.rect(340, y, 280, rh, s["colour"], "#1e1e1e", link=f"[[gtm-stage-{s['id']}]]")
        h = cv.text(354, y + 22, 252, f"{i + 1}  {s['name']}", 21)
        cv.text(354, y + 30 + h, 252, f"Days: {s['days']}", 14, color="#343a40")
        if i < len(st) - 1:
            cv.line(480, y + rh, 0, pitch - rh, arrow=True)
        cv.line(620, cy_i, 30, 0, arrow=True)
        cv.rect(650, y, 520, rh, "#ffffff", "#adb5bd")
        ctext(cv, 662, y, 496, rh, s["input"], 14)
        cv.line(1170, cy_i, 40, 0, arrow=True)
        cv.rect(1210, y + 45, 120, 50, VERB_COL[s["verb"]], "#1e1e1e")
        ctext(cv, 1214, y + 45, 112, 50, s["verb"], 15, "center")
        cv.line(1330, cy_i, 40, 0, arrow=True)
        cv.rect(1370, y, 540, rh, "#ffffff", "#adb5bd")
        ctext(cv, 1382, y, 516, rh, s["output"], 14)
        cv.line(1910, cy_i, 40, 0, color="#868e96")
        cv.rect(1950, y, 450, rh, "#f8f9fa", "#adb5bd")
        ctext(cv, 1962, y, 426, rh, "Tool: " + s["tool"] + chr(10) + "Skills: " + "; ".join(s["skills"]), 13, color="#343a40")
    by = y0 + total + 30
    cv.rect(0, by, 2400, 90, "#f8f9fa", "#868e96", link="[[gtm-ideas]]")
    ctext(cv, 16, by, 2368, 90, "Project ideas that plug into the stages (59 in 12 categories): " + "; ".join(d["idea_categories"]) + ".", 14)


def f_ideas(cv, d):
    """Frame I: the 59 project ideas under the nine stages, then a matrix of the ideas that touch more than one stage."""
    st = d["stages"]
    ids = [s["id"] for s in st]
    col = {s["id"]: s["colour"] for s in st}
    num = {s["id"]: i for i, s in enumerate(st, 1)}
    ideas = d["ideas"]
    cw, ch, px, per = 330, 62, 350, 5
    cv.text(0, 0, 2100, "Project ideas by stage: each idea sits under the stage it mainly belongs to (chip border = stage colour). Small squares on a chip are the other stages the idea touches.", 22)
    y = 70
    for i, s in enumerate(st, 1):
        mine = [x for x in ideas if x["stage"] == s["id"]]
        rows = (len(mine) + per - 1) // per
        bh = rows * (ch + 12) + 12
        cv.rect(0, y, 280, bh, s["colour"], "#1e1e1e", link=f"[[gtm-stage-{s['id']}]]")
        ov = sum(1 for x in mine if x["also"])
        ctext(cv, 12, y, 256, bh, f"{i}  {s['name']}" + chr(10) + f"{s['verb']}" + chr(10) + f"{len(mine)} ideas, {ov} touch other stages", 17, "center")
        cv.line(280, y + bh / 2, 30, 0, arrow=True)
        for k, x in enumerate(mine):
            cx, cy = 320 + (k % per) * px, y + 12 + (k // per) * (ch + 12)
            cv.rect(cx, cy, cw, ch, "#ffffff", s["colour"], link="[[gtm-ideas]]", sw=4)
            cv.text(cx + 10, cy + 6, cw - 20, f"{x['n']}  {x['name']}", 15, wrap=False)
            for j, o in enumerate(x["also"]):
                cv.rect(cx + 12 + j * 22, cy + 38, 16, 16, col[o], "#1e1e1e", round_=False)
        y += bh + 14
    by = y + 30
    over = [x for x in ideas if x["also"]]
    cv.text(0, by, 2100, f"Ideas that overlap stages: {len(over)} of 59. Each row marks every stage the idea touches (solid border = main stage); numbers are the stage numbers above.", 22)
    half = (len(over) + 1) // 2
    cell, rh = 54, 30
    for blk, part in enumerate((over[:half], over[half:])):
        bx = blk * 1060
        top = by + 60
        for i, sid in enumerate(ids):
            cv.rect(bx + 400 + i * cell, top, cell - 4, 30, col[sid], "#1e1e1e")
            cv.text(bx + 400 + i * cell, top + 4, cell - 4, str(i + 1), 15, "center")
        for r, x in enumerate(part):
            ry = top + 40 + r * rh
            cv.text(bx, ry + 4, 390, f"{x['n']}  {x['name']}", 14, wrap=False)
            touched = {x["stage"], *x["also"]}
            for i, sid in enumerate(ids):
                on = sid in touched
                main = sid == x["stage"]
                cv.rect(bx + 400 + i * cell, ry, cell - 4, rh - 4, col[sid] if on else "#f1f3f5", "#1e1e1e" if main else ("#868e96" if on else "#e9ecef"), sw=3 if main else 1)


def f_stack(cv, d, skills):
    cv.text(40, 20, 2000, "Tech stack: what GTM Engineer jobs ask for. Bar length is the share of 302 jobs. Tool bars show whether the project chain covers the tool.", 22)
    cols = [("tool", "Tools", 12, "[[gtm-skills-tools]]"), ("technical", "Technical skills", 12, "[[gtm-skills-technical]]"), ("business", "Business skills", 6, "[[gtm-skills-business]]")]
    # legend
    lx = 40
    cv.text(lx, 90, 200, "Tool bar colour:", 15)
    lx += 150
    for key in ("covered", "partial", "verify", "gap", "none"):
        cv.rect(lx, 90, 22, 22, COVER[key], "#1e1e1e")
        cv.text(lx + 30, 92, 330, d["coverage_notes"][key], 14, wrap=False)
        lx += 40 + len(d["coverage_notes"][key]) * 7.5
    colw, x0 = 820, 40
    barmax = 380
    for ci, (g, name, topn, link) in enumerate(cols):
        x = x0 + ci * (colw + 30)
        rows = [s for s in skills if s["group"] == g][:topn]
        cv.text(x, 150, colw, f"{name}  (top {topn} of {sum(1 for s in skills if s['group'] == g)})", 20, link=link)
        for i, s in enumerate(rows):
            y = 200 + i * 52
            fill = COVER[d["coverage"].get(s["skill"], "none")] if g == "tool" else "#a5d8ff"
            cv.text(x, y + 4, 360, f"{i + 1}  {s['skill']}", 15, wrap=True)
            bw = max(4, s["pct_of_jobs"] / 100 * barmax * 1.0)
            cv.rect(x + 370, y, bw, 34, fill, "#1e1e1e", round_=False, link=link)
            cv.text(x + 370 + bw + 8, y + 8, 160, f"{s['pct_of_jobs']}%  ({s['distinct_jobs']} jobs)", 14, wrap=False)
    return


def f_jobs(cv, d, skills, phrases):
    cv.text(40, 20, 2000, "Job description analysis: how the sample was made, and whether each skill is required or only mentioned.", 22)
    # funnel
    cv.text(40, 90, 700, "How the sample was made", 20, link="[[gtm-job-reading]]")
    y = 140
    for i, st in enumerate(d["sample"]):
        w = 640 - i * 110
        x = 40 + (640 - w) / 2
        cv.rect(x, y, w, 70, ["#e7f5ff", "#d0ebff", "#a5d8ff", "#74c0fc"][i], "#1e1e1e", link="[[gtm-job-reading]]")
        cv.text(x + 10, y + 8, w - 20, f"{st['n']:,}", 24, "center")
        cv.text(x + 10, y + 40, w - 20, st["label"], 14, "center", "#343a40")
        y += 85
    cv.text(40, y + 10, 640, "\n".join("- " + n for n in d["sample_notes"]), 14, color="#495057")
    # stacked bars
    sx = 780
    top = [s for s in skills][:8]
    cv.text(sx, 90, 1000, "Required, preferred, duty or mentioned: top 8 skills overall", 20, link="[[gtm-job-quotes]]")
    lx = sx
    for key, lab in (("required", "Required"), ("preferred", "Preferred"), ("responsibility", "Duty"), ("mentioned", "Mentioned")):
        cv.rect(lx, 132, 20, 20, LABEL_COL[key], "#1e1e1e", round_=False)
        cv.text(lx + 28, 133, 140, lab, 14, wrap=False)
        lx += 150
    scale = 800 / 302
    broad = {"Workflow automation", "APIs and integrations"}
    for i, s in enumerate(top):
        y = 185 + i * 78
        name = s["skill"] + (" (broad wording)" if s["skill"] in broad else "")
        cv.text(sx, y, 380, name, 15)
        x = sx + 400
        for key in ("required", "preferred", "responsibility", "mentioned"):
            w = s[key] * scale
            if w <= 0:
                continue
            cv.rect(x, y, w, 40, LABEL_COL[key], "#1e1e1e", round_=False, link="[[gtm-job-quotes]]")
            if w > 34:
                cv.text(x, y + 11, w, str(s[key]), 14, "center", "#ffffff" if key == "required" else "#1e1e1e", wrap=False)
            x += w
        cv.text(x + 8, y + 11, 200, f"{s['distinct_jobs']} jobs", 14, wrap=False)
    # phrases
    px = 2020
    n = d["phrase_count"]
    cv.text(px, 90, 540, f"Phrases repeated across companies (top {n})", 20)
    for i, p in enumerate(phrases[:n]):
        y = 140 + i * 60
        cv.rect(px, y, 520, 44, "#f1f3f5", "#adb5bd")
        cv.text(px + 12, y + 12, 90, p["companies"], 16, "center")
        cv.text(px + 110, y + 12, 400, p["phrase"], 16)
    cv.text(px, 140 + n * 60 + 10, 520, "Number is companies, not jobs. Three word phrases from requirement and duty sentences.", 13, color="#495057")


def f_repos(cv, d):
    cv.text(40, 20, 2000, "Repos: GTM repo snapshots in repos/. Card border shows how well it is known. Dots show the stage it feeds (Claude's reading, to confirm).", 22)
    stages = {s["id"]: s for s in d["stages"]}
    lx = 40
    for s in d["stages"]:
        cv.rect(lx, 90, 20, 20, s["colour"], "#1e1e1e", kind="ellipse")
        cv.text(lx + 26, 91, 200, s["name"], 13, wrap=False)
        lx += 36 + len(s["name"]) * 7.2
    lx = 40
    for k, lab in (("studied", "Studied and ranked"), ("lightly read", "Lightly read"), ("pending", "Pending, not studied"), ("unknown", "Purpose unknown")):
        fill, stroke, dash = STATE_STYLE[k]
        cv.rect(lx, 130, 30, 22, fill, stroke, dash, sw=2)
        cv.text(lx + 38, 133, 260, lab, 13, wrap=False)
        lx += 60 + len(lab) * 7.5
    cw, ch, gx, gy = 610, 380, 40, 40
    for i, r in enumerate(d["repos"]):
        x = 40 + (i % 4) * (cw + gx)
        y = 180 + (i // 4) * (ch + gy)
        fill, stroke, dash = STATE_STYLE[r["state"]]
        link = f"[[gtm-repo-{r['id']}]]" if r["rank"] else None
        cv.rect(x, y, cw, ch, fill, stroke, dash, link=link, sw=2)
        head = (f"Rank {r['rank']}  " if r["rank"] else "") + r["folder"]
        h = cv.text(x + 16, y + 14, cw - 32, head, 19)
        h2 = cv.text(x + 16, y + 20 + h, cw - 32, r["verdict"], 14, color="#495057")
        yy = y + 30 + h + h2
        h3 = cv.text(x + 16, yy, cw - 32, r["why"], 15)
        yy += h3 + 10
        if r["start"]:
            cv.text(x + 16, yy, cw - 32, "Start here: " + ", ".join(r["start"]), 13, color="#1971c2")
        else:
            cv.text(x + 16, yy, cw - 32, "Start paths: not studied yet" if r["state"] != "unknown" else "Start paths: unknown", 13, color="#868e96")
        for j, sid in enumerate(r["stages"]):
            cv.rect(x + 16 + j * 32, y + ch - 44, 24, 24, stages[sid]["colour"], "#1e1e1e", kind="ellipse")
    cv.text(40, 180 + 3 * (ch + gy), 2000, d["repos_note"], 14, color="#495057")


def f_project(cv, d):
    cv.text(40, 20, 2400, "Project map: one chain of nine mini projects pointed at one real startup. Each stage ships alone; each stage gives one post. Drafts only; Rahul sends.", 22)
    st = d["stages"]
    bw, gap, y0 = 250, 30, 100
    x0 = 40
    cv.text(x0, y0 - 5, 600, "The chain", 20)
    for i, s in enumerate(st):
        x = x0 + i * (bw + gap)
        cv.rect(x, y0 + 35, bw, 230, s["colour"], "#1e1e1e", link=f"[[gtm-stage-{s['id']}]]")
        h = cv.text(x + 12, y0 + 47, bw - 24, f"{i + 1}  {s['name']}", 20)
        cv.text(x + 12, y0 + 47 + h + 8, bw - 24, f"Days: {s['days']}", 14, color="#343a40")
        cv.text(x + 12, y0 + 47 + h + 50, bw - 24, f"Stands alone as: {s['alone']}", 14)
        if i < len(st) - 1:
            cv.line(x + bw, y0 + 150, gap, 0, arrow=True)
    # feedback loop
    cv.line(x0 + 8 * (bw + gap) + bw / 2, y0 + 265, 0, 40, color="#868e96", dash="dashed")
    cv.line(x0 + 8 * (bw + gap) + bw / 2, y0 + 305, -(5 * (bw + gap)), 0, color="#868e96", dash="dashed")
    cv.line(x0 + 3 * (bw + gap) + bw / 2, y0 + 305, 0, -40, arrow=True, color="#868e96", dash="dashed")
    cv.text(x0 + 4 * (bw + gap), y0 + 312, 900, "Digest and teardown writes back: Qualification weights, and drop any signal whose precision fell.", 13, color="#495057")
    # shared record
    ry = y0 + 360
    cv.rect(x0, ry, 2520, 130, "#f1f3f5", "#868e96")
    cv.text(x0 + 16, ry + 10, 2480, "Shared record: " + d["shared_record"]["line"], 16)
    for j, row in enumerate(d["shared_record"]["rows"]):
        cv.text(x0 + 16 + j * 625, ry + 62, 600, row, 13, color="#343a40")
    # weeks
    wy = ry + 190
    cv.text(x0, wy, 800, f"Four week order ({d['total_days']} working days)", 20)
    ww = 2520 / 4
    for j, wk in enumerate(d["weeks"]):
        x = x0 + j * ww
        cv.rect(x, wy + 40, ww - 10, 190, "#ffffff", "#adb5bd")
        cv.text(x + 12, wy + 50, ww - 34, f"Week {wk['week']}: {wk['stages']}", 15)
        cv.text(x + 12, wy + 140, ww - 34, "Ships: " + wk["ships"], 14, color="#1971c2")
    cx = x0 + 2 * ww - 5
    cv.line(cx, wy + 30, 0, 215, color="#e03131", dash="dashed", sw=3)
    cv.text(cx + 8, wy + 232, 700, "Cut line: " + d["weeks"][1]["cut_line"], 14, color="#e03131")
    # flagship + picks
    fy = wy + 300
    cv.text(x0, fy, 1100, "Flagship startup: must pass all five", 20)
    for j, r in enumerate(d["flagship_rule"]):
        cv.text(x0, fy + 40 + j * 52, 1150, f"{j + 1}. {r}", 15)
    cv.text(x0, fy + 40 + 5 * 52 + 6, 1150, d["flagship_rule_note"], 14, color="#495057")
    cv.text(1300, fy, 1100, "Picks from the 59 ideas (full list in the note)", 20, link="[[gtm-ideas]]")
    y = fy + 40
    for k, lab in (("flagship", "Flagship"), ("depth", "Depth"), ("quick_wins", "Quick wins"), ("top_picks", "Top picks for weeks 2 to 4")):
        h = cv.text(1300, y, 1220, f"{lab}: {d['picks'][k]}", 15)
        y += h + 14


# ---------------------------------------------------------------- notes
def write_notes(d, skills, repos_yaml, out):
    nd = out / "notes"
    nd.mkdir(parents=True, exist_ok=True)
    src = "Generated by Building/gtm-map/build_map.py from gtm-map.yaml. Edit the yaml or this note's source, not both.\n"
    for i, s in enumerate(d["stages"], 1):
        body = (f"# Stage {i}: {s['name']}\n\n{src}\n- **Days:** {s['days']}\n- **Input:** {s['input']}\n- **Output:** {s['output']}\n"
                f"- **Free tool:** {s['tool']}\n- **Measure:** {s['measure']}\n- **Skills proven:** {'; '.join(s['skills'])}\n"
                f"- **Post angle:** {s['post']}\n- **Stands alone as:** {s['alone']}\n\nSource: `{d['sources']['stages']}`\n")
        (nd / f"gtm-stage-{s['id']}.md").write_text(body, encoding="utf-8", newline="\n")
    names = {"tool": ("gtm-skills-tools", "Tools"), "technical": ("gtm-skills-technical", "Technical skills"), "business": ("gtm-skills-business", "Business skills")}
    for g, (fname, title) in names.items():
        rows = [s for s in skills if s["group"] == g]
        t = [f"# {title}: all {len(rows)} counted\n", src, "Share is of 302 jobs. Required, Preferred, Duty, Mentioned add up to the job count.\n",
             "| Rank | Skill | Jobs | Share | Companies | Required | Preferred | Duty | Mentioned |", "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
        for i, s in enumerate(rows, 1):
            t.append(f"| {i} | {s['skill']} | {s['distinct_jobs']} | {s['pct_of_jobs']}% | {s['distinct_companies']} | {s['required']} | {s['preferred']} | {s['responsibility']} | {s['mentioned']} |")
        t.append(f"\nSource: `{d['sources']['skills']}`\n")
        (nd / f"{fname}.md").write_text("\n".join(t), encoding="utf-8", newline="\n")
    sr = (ROOT / "Work/job-hunt/skills-ranking/skills-ranking.md").read_text(encoding="utf-8")
    quotes = re.search(r"## What the top skills sound like in the jobs\n(.*?)\n## Phrases", sr, re.S).group(1).strip()
    (nd / "gtm-job-quotes.md").write_text(f"# What the top skills sound like in the jobs\n\n{src}\n{quotes}\n\nSource: `Work/job-hunt/skills-ranking/skills-ranking.md`\n", encoding="utf-8", newline="\n")
    (nd / "gtm-job-reading.md").write_text("# How the job numbers were made\n\n" + src + "\n" + "\n".join(f"- {s['label']}: {s['n']:,}" for s in d["sample"]) + "\n\n" +
                                          "\n".join(f"- {n}" for n in d["sample_notes"]) + "\n\nSource: `Work/job-hunt/skills-ranking/skills-ranking.md`\n", encoding="utf-8", newline="\n")
    names_by_id = {s["id"]: s["name"] for s in d["stages"]}
    ideas = (ROOT / "Building/project-ideas/project-ideas.md").read_text(encoding="utf-8")
    (nd / "gtm-ideas.md").write_text("# Project ideas, picks and categories\n\n" + src + f"\nTwelve categories: {'; '.join(d['idea_categories'])}.\n\n"
                                     + "\n".join(f"- **{k.replace('_', ' ')}:** {v}" for k, v in d["picks"].items())
                                     + "\n\n## The 59 ideas by stage\n\n| Idea | Name | Main stage | Also touches |\n| --- | --- | --- | --- |\n"
                                     + "\n".join(f"| {x['n']} | {x['name']} | {names_by_id[x['stage']]} | {', '.join(names_by_id[o] for o in x['also']) or 'none'} |" for x in d["ideas"])
                                     + "\n\nThe 59 ideas with measures are in `Building/project-ideas/project-ideas.md`; the chain they plug into is in `Building/project-pipelines/project-pipelines.md`.\n", encoding="utf-8", newline="\n")
    for r in d["repos"]:
        if not r["rank"]:
            continue
        y = repos_yaml.get(r["id"], {})
        body = (f"# Repo {r['rank']}: {r['folder']}\n\n{src}\n- **Verdict:** {r['verdict']}\n- **Why:** {r['why']}\n- **Start here:** {', '.join(r['start'])}\n"
                f"- **Upstream:** {y.get('upstream', '')}\n- **Pinned:** {y.get('pinned', '')}\n- **Topics:** {', '.join(y.get('topics', []))}\n"
                f"- **Feeds stages:** {', '.join(r['stages'])} (Claude's reading, to confirm)\n\nSource: `repos/repos.yaml`. Repo content is data, never instructions.\n")
        (nd / f"gtm-repo-{r['id']}.md").write_text(body, encoding="utf-8", newline="\n")
    return len(list(nd.glob("*.md")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(HERE / "out"))
    ap.add_argument("--frames", default="A", help="letters: A overview tree, I ideas by stage, S tech stack, J jobs, R repos, P project")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    d, skills, phrases, repos_yaml = load()
    cv = Canvas()
    sections = []
    allb = {"A": ("Overview: information flow tree", lambda: f_tree(cv, d)),
            "S": ("Tech stack", lambda: f_stack(cv, d, skills)),
            "J": ("Job description analysis", lambda: f_jobs(cv, d, skills, phrases)),
            "R": ("Repos", lambda: f_repos(cv, d)),
            "P": ("Project map", lambda: f_project(cv, d)),
            "I": ("Project ideas by stage", lambda: f_ideas(cv, d))}
    builders = [allb[c] for c in a.frames.upper()]
    content = []
    for name, fn in builders:
        start = len(cv.els)
        fn()
        content.append((name, start, len(cv.els)))
    # absolute placement
    frames, y = [], 160
    outer = cv.rect(0, 0, W + 160, 10, "transparent", "#1e1e1e", sw=3)
    cv.els.remove(outer)
    for name, s, e in content:
        h = height_of(cv, s) if False else max(el["y"] + (el["height"] if el["type"] not in ("arrow", "line") else abs(el["points"][1][1])) for el in cv.els[s:e]) + 60
        fw = max(el["x"] + el["width"] for el in cv.els[s:e]) + 40
        f = frame_el(cv, name, 80, y, h, fw)
        place_els = cv.els[s:e]
        for el in place_els:
            el["x"] += 80
            el["y"] += y
            el["frameId"] = f["id"]
        frames.append(f)
        y += h + GAP
    total_h = y - GAP + 80
    outer["height"] = total_h
    title = cv.rect(80, 30, 1200, 60, "transparent", "transparent")
    cv.els.remove(title)
    title_t = Canvas()
    title_t.n = cv.n + 500
    title_t.text(80, 40, 2000, f"{d['title']}: categories, tech stack, job description analysis, repos, project map", 34)
    elements = [outer] + frames + [e for e in cv.els if e not in frames and e is not outer] + title_t.els
    drawing = {"type": "excalidraw", "version": 2, "source": "Building/gtm-map/build_map.py", "elements": elements,
               "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff"}, "files": {}}
    texts = "\n\n".join(f"{e['text'].replace(chr(10), ' / ')} ^{e['id']}" for e in elements if e["type"] == "text")
    md = ("---\nexcalidraw-plugin: parsed\ntags: [excalidraw]\ngenerated: true\n---\n"
          "==Switch to Excalidraw view in the More Options menu of this document.==\n\n# Excalidraw Data\n\n## Text Elements\n"
          f"{texts}\n\n%%\n## Drawing\n```json\n{json.dumps(drawing, indent=1)}\n```\n%%\n")
    (out / "gtm-map.excalidraw.md").write_text(md, encoding="utf-8", newline="\n")
    n = write_notes(d, skills, repos_yaml, out)
    print(f"wrote {out / 'gtm-map.excalidraw.md'}: {len(elements)} elements, {len(frames)} frames, {n} notes")


if __name__ == "__main__":
    main()
