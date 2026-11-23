"""Extra views drawn under the work tree of a repo drawing: branches, actors, steps by actor, stack, pipelines, knowledge.

Each view reads an optional key of flow.yaml and draws nothing when the key is missing.
Reuses the Canvas class of brain/MACHINE/gtm-map/build_map_v2.py. Called by build_repo.py.
"""
import textwrap

FILL = {"ok": "#d3f9d8", "no": "#fff3bf", "problem": "#ffe3e3"}
EDGE = {"ok": "#2b8a3e", "no": "#e67700", "problem": "#c92a2a"}
TAG = {"ok": "Continues", "no": "Other path", "problem": "Blocked or problem"}
BLUE = "#1864ab"
GREY = "#868e96"
MARK = {"read": "", "inferred": "  [inferred]"}


def est(txt, w, size):
    """Height of wrapped text, same wrapping rule as Canvas.text."""
    cpl = max(4, int(w / (size * 0.52)))
    lines = 0
    for para in str(txt).split("\n"):
        lines += len(textwrap.wrap(para, cpl) or [""])
    return lines * size * 1.25


def names(d):
    return {s["id"]: s["name"] for s in d["stages"]}


def short(ids, nm, limit=5):
    out = [nm.get(i, i) for i in ids[:limit]]
    if len(ids) > limit:
        out.append(f"and {len(ids) - limit} more")
    return ", ".join(out) if out else "no step in the tree"


def band(cv, y, title, sub):
    cv.text(40, y, 2400, title, 30, color=BLUE)
    cv.text(40, y + 42, 2400, sub, 14, color=GREY)
    cv.line(40, y + 70, 2360, 0, sw=2, color=BLUE)
    return y + 100


def table(cv, x, y, headers, rows, widths, size=13, fills=("#f8f9fa", "#ffffff")):
    """Draw a grid table. Returns the y below it."""
    pad = 8
    hh = max(est(h, w - 2 * pad, size + 1) for h, w in zip(headers, widths)) + 2 * pad
    cx = x
    for h, w in zip(headers, widths):
        cv.rect(cx, y, w, hh, "#dee2e6", "#868e96")
        cv.text(cx + pad, y + pad, w - 2 * pad, h, size + 1)
        cx += w
    y += hh
    for ri, row in enumerate(rows):
        rh = max(est(c, w - 2 * pad, size) for c, w in zip(row, widths)) + 2 * pad
        cx = x
        for c, w in zip(row, widths):
            cv.rect(cx, y, w, rh, fills[ri % 2], "#ced4da")
            cv.text(cx + pad, y + pad, w - 2 * pad, c, size)
            cx += w
        y += rh
    return y + 40


def view_branches(cv, d, y):
    if not d.get("branches"):
        return y
    nm = names(d)
    y = band(cv, y, "View 1. Decisions and what happens when something goes wrong",
             "Left: the step and the question it answers. Right: every way out. Green continues, yellow is the other choice, red is a blocked or problem path. A red dashed arrow on the work tree above marks the paths that send work back to an earlier step.")
    colx = [40, 1260]
    coly = [y, y]
    dw, ow, gap = 360, 700, 12
    for b in d["branches"]:
        boxes = []
        for o in b["outcomes"]:
            dest = f"Goes to: {nm.get(o['to'], o['to'])}" + ("  (loops back)" if o.get("loop") else "") if o.get("to") else f"Ends: {o['end']}"
            body = f"{TAG[o['kind']]}: {o['label']}\n{o['text']}\n{dest}"
            boxes.append((o, body, est(body, ow - 20, 13) + 20))
        total = sum(h for _, _, h in boxes) + gap * (len(boxes) - 1)
        ci = 0 if coly[0] <= coly[1] else 1
        x, y0 = colx[ci], coly[ci]
        dq = f"At step: {nm.get(b['at'], b['at'])}\n\n{b['question']}"
        dh = max(est(dq, dw - 44, 15) + 24, 90)
        dy = y0 + (total - dh) / 2 if total > dh else y0
        cv.rect(x, dy, dw, dh, "#e7f5ff", "#1e1e1e", sw=2)
        cv.text(x + 12, dy + 12, dw - 44, dq, 15)
        cv.rect(x + dw - 16, dy + dh / 2 - 14, 28, 28, "#ffe8cc", "#e67700", kind="diamond")
        by = y0
        for o, body, h in boxes:
            cv.rect(x + dw + 100, by, ow, h, FILL[o["kind"]], EDGE[o["kind"]], "dashed" if o.get("end") else "solid", sw=2)
            cv.text(x + dw + 110, by + 10, ow - 20, body, 13)
            cv.line(x + dw + 12, dy + dh / 2, 88, by + h / 2 - (dy + dh / 2), arrow=True, color=EDGE[o["kind"]], sw=2)
            by += h + gap
        coly[ci] = y0 + max(total, dh) + 36
    return max(coly) + 40


def view_actors(cv, d, y):
    if not d.get("actors"):
        return y
    y = band(cv, y, "View 2. Who or what does the work", d.get("agents_note", ""))
    rows = [[a["name"] + MARK.get(a["mark"], ""), a["kind"], str(a["model"]), a["does"], str(a["cost"])] for a in d["actors"]]
    y = table(cv, 40, y, ["Actor", "Kind", "Model", "What it does", "Cost"], rows, [400, 220, 240, 1100, 400])
    nm_actor = d.get("stage_actor", {})
    rows = []
    for s in d["stages"]:
        rows.append([s["name"], s.get("agent") or nm_actor.get(s["id"], "not stated"),
                     ", ".join(s.get("tools", [])) or "none named", s.get("cost", "none stated")])
    cv.text(40, y - 20, 2400, "Step by step: who acts and which tools it uses", 20, color=BLUE)
    return table(cv, 40, y + 20, ["Step", "Who acts", "Tools and services", "Cost"], rows, [520, 640, 900, 300])


def view_stack(cv, d, y):
    if not d.get("stack"):
        return y
    nm = names(d)
    y = band(cv, y, "View 3. Tech stack", "Everything the repo depends on, grouped by kind, with the steps that use each item.")
    colx, w = [40, 840, 1640], 760
    coly = [y, y, y]
    for g in d["stack"]:
        parts = []
        for it in g["items"]:
            parts.append(f"{it['name']}{MARK.get(it['mark'], '')}\n{it['role']}\nUsed in: {short(it['used_in'], nm, 4)}")
        body = "\n\n".join(parts)
        h = est(g["group"], w - 24, 18) + est(body, w - 24, 13) + 40
        ci = coly.index(min(coly))
        x, y0 = colx[ci], coly[ci]
        cv.rect(x, y0, w, h, "#f3f0ff", "#7048e8", sw=2)
        hh = cv.text(x + 12, y0 + 10, w - 24, g["group"], 18, color="#5f3dc4")
        cv.text(x + 12, y0 + 18 + hh, w - 24, body, 13)
        coly[ci] = y0 + h + 24
    return max(coly) + 40


def view_pipelines(cv, d, y):
    if not d.get("pipelines"):
        return y
    nm = names(d)
    y = band(cv, y, "View 4. Pipelines", "Each named pipeline: what starts it, the steps in order, and what it produces. Hand-offs between pipelines are listed at the bottom.")
    bw, bh, gx, per = 270, 84, 56, 7
    for p in d["pipelines"]:
        cv.text(40, y, 2300, f"{p['name']}", 20, color="#1e1e1e")
        cv.text(40, y + 28, 2300, f"Starts when: {p['trigger']}", 14, color=GREY)
        y += 62
        for i, sid in enumerate(p["steps"]):
            r, c = divmod(i, per)
            x, yy = 40 + c * (bw + gx), y + r * (bh + 36)
            cv.rect(x, yy, bw, bh, "#e7f5ff", "#1e1e1e", sw=2)
            cv.text(x + 8, yy + 8, bw - 16, nm.get(sid, sid), 13)
            if c < per - 1 and i < len(p["steps"]) - 1:
                cv.line(x + bw, yy + bh / 2, gx, 0, arrow=True, sw=2)
        rows = (len(p["steps"]) + per - 1) // per
        y += rows * (bh + 36)
        cv.text(40, y - 6, 2300, f"Produces: {p['output']}", 14, color="#2b8a3e")
        y += 50
    if d.get("handoffs"):
        cv.text(40, y, 2300, "Hand-offs between pipelines", 20, color=BLUE)
        y += 34
        for hline in d["handoffs"]:
            y += cv.text(60, y, 2300, "- " + hline, 14) + 6
        y += 30
    return y + 20


def view_knowledge(cv, d, y):
    if not d.get("knowledge"):
        return y
    y = band(cv, y, "View 5. Knowledge and configuration the repo ships", "Files that carry rules, prompts, rubrics and reference material. This is what you learn from by reading, apart from the code.")
    rows = [[k["path"], k["teaches"], k["mark"]] for k in d["knowledge"]]
    return table(cv, 40, y, ["Where", "What it teaches", "Seen"], rows, [820, 1380, 160])


def render(cv, d, y):
    for fn in (view_branches, view_actors, view_stack, view_pipelines, view_knowledge):
        y = fn(cv, d, y)
    return y
