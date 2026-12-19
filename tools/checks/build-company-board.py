"""Build one company board as an Excalidraw drawing for the Obsidian vault.

Usage (from the workspace root):
  python3 tools/checks/build-company-board.py <board.yaml> [--out Brain/MACHINE/company-boards/<company>/<company>.excalidraw.md]

board.yaml (one per company, kept in the run folder):
  company, title, review_label (plain words shown at the top), checked (date), source_note
  frames: list of {id, name, flow (true draws arrows between cards in a row), empty_reason (when there is no evidence),
                   cards: list of {text, kind (observed | claimed | inferred | proposed | unknown), ref (claim ids or source words)}}

Look comes from .claude/checklists/company-study.yaml (board section) and the excalidraw-drawing rules: text 16 pixels
or more, observed solid green edge, claimed solid amber edge, inferred dashed purple, proposed dashed blue fill, unknown
dashed grey fill; arrows carry bindings; element ids are stable (frame id plus card number). Frames cannot nest in
Excalidraw, so the board is a row of two frame columns on one canvas. Never hand edit the output; change board.yaml and rebuild.
"""
import argparse, json, sys, textwrap
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
FONT = 2
CW, GAP, PAD, COLS = 520, 60, 60, 3
FRAME_W = COLS * CW + (COLS - 1) * GAP + 2 * PAD
FRAME_GAP = 140
SIZE = 16
LINE = 1.25
STYLE = {  # fill, stroke, dash, label
    "observed": ("#ffffff", "#2f9e44", "solid", "Observed: seen on a public page"),
    "claimed": ("#fff9db", "#f08c00", "solid", "Claimed: the company says so"),
    "inferred": ("#f3f0ff", "#7048e8", "dashed", "Inferred: my reading, not stated"),
    "proposed": ("#e7f5ff", "#1864ab", "dashed", "Proposed: a change, not built"),
    "unknown": ("#f1f3f5", "#868e96", "dashed", "Unknown: no evidence found"),
}


class Canvas:
    def __init__(self):
        self.els = []
        self.n = 0
        self.scope, self.counts = "", {}

    def _base(self, kind, x, y, w, h):
        self.n += 1
        k = self.counts[(self.scope, kind)] = self.counts.get((self.scope, kind), 0) + 1
        eid = f"{self.scope}-{kind[:3]}{k}" if self.scope else f"{kind[:3]}{self.n}"
        return {"id": eid, "type": kind, "x": x, "y": y, "width": w, "height": h, "angle": 0, "strokeColor": "#1e1e1e",
                "backgroundColor": "transparent", "fillStyle": "solid", "strokeWidth": 1, "strokeStyle": "solid",
                "roughness": 0, "opacity": 100, "groupIds": [], "frameId": None, "roundness": None, "seed": 5000 + self.n,
                "version": 1, "versionNonce": 5000 + self.n, "isDeleted": False, "boundElements": [], "updated": 1,
                "link": None, "locked": False}

    def rect(self, x, y, w, h, fill, stroke, dash="solid", sw=2):
        r = self._base("rectangle", x, y, w, h)
        r.update({"backgroundColor": fill, "strokeColor": stroke, "strokeStyle": dash, "strokeWidth": sw,
                  "roundness": {"type": 3}})
        self.els.append(r)
        return r

    def text(self, x, y, w, txt, size=SIZE, color="#1e1e1e", bold=False):
        cpl = max(8, int(w / (size * 0.52)))
        lines = []
        for para in str(txt).split("\n"):
            lines += textwrap.wrap(para, cpl) or [""]
        body = "\n".join(lines)
        h = len(lines) * size * LINE
        t = self._base("text", x, y, w, h)
        t.update({"text": body, "originalText": body, "fontSize": size, "fontFamily": FONT, "textAlign": "left",
                  "verticalAlign": "top", "containerId": None, "lineHeight": LINE, "baseline": size, "autoResize": False,
                  "strokeColor": color})
        self.els.append(t)
        return t, h

    def arrow(self, a, b):
        """Arrow from the right edge of a to the left edge of b, with bindings."""
        x1, y = a["x"] + a["width"], a["y"] + a["height"] / 2
        x2 = b["x"]
        ar = self._base("arrow", x1, y, x2 - x1, 0)
        ar.update({"points": [[0, 0], [x2 - x1, 0]], "lastCommittedPoint": None, "startArrowhead": None,
                   "endArrowhead": "arrow", "strokeWidth": 2,
                   "startBinding": {"elementId": a["id"], "focus": 0, "gap": 1},
                   "endBinding": {"elementId": b["id"], "focus": 0, "gap": 1}})
        a["boundElements"].append({"id": ar["id"], "type": "arrow"})
        b["boundElements"].append({"id": ar["id"], "type": "arrow"})
        self.els.append(ar)
        return ar


def card(cv, x, y, c, number, frame_id, group):
    """Draw one card at (x, y). Returns the rectangle and its height."""
    kind = c.get("kind", "unknown")
    fill, stroke, dash, _ = STYLE[kind]
    ref = c.get("ref") or ("no claim id" if kind != "observed" else "source missing")
    body = f"{number}. {c['text']}" if number else c["text"]
    # measure first
    probe = Canvas()
    _, h1 = probe.text(0, 0, CW - 32, body)
    _, h2 = probe.text(0, 0, CW - 32, "Source: " + ref, color="#495057")
    h = 16 + h1 + 10 + h2 + 16
    r = cv.rect(x, y, CW, h, fill, stroke, dash)
    t1, _ = cv.text(x + 16, y + 16, CW - 32, body)
    t2, _ = cv.text(x + 16, y + 16 + h1 + 10, CW - 32, "Source: " + ref, color="#495057")
    for e in (r, t1, t2):
        e["groupIds"] = [group]
        e["frameId"] = frame_id
    return r, h


def build(board):
    cv = Canvas()
    company = board["company"]
    cv.scope = "head"
    top = 40
    title, h = cv.text(80, top, 3400, f"{company}: company study board", 34)
    lab, h2 = cv.text(80, top + h + 10, 3400, board["review_label"], 20, "#c92a2a")
    note, h3 = cv.text(80, top + h + h2 + 24, 3400,
                       f"Checked {board.get('checked', '')}. {board.get('source_note', '')} Every card names its source or says no claim id. "
                       "Empty frames stay on the board marked not enough evidence.", 16, "#495057")
    y = top + h + h2 + h3 + 50
    lx = 80
    for kind, (fill, stroke, dash, label) in STYLE.items():
        r = cv.rect(lx, y, 640, 56, fill, stroke, dash)
        t, _ = cv.text(lx + 14, y + 16, 612, label, 16)
        r["groupIds"] = t["groupIds"] = [f"legend-{kind}"]
        lx += 700
    y += 56 + 80
    frames_out, col_y = [], [y, y]
    frame_els = []
    rows = [board["frames"][i:i + 2] for i in range(0, len(board["frames"]), 2)]
    for row in rows:
        row_top = max(col_y)
        heights = []
        built = []
        for ci, fr in enumerate(row):
            fx = 80 + ci * (FRAME_W + FRAME_GAP)
            cv.scope = fr["id"]
            fel = cv._base("frame", fx, row_top, FRAME_W, 100)
            fel["name"] = fr["name"]
            cards = fr.get("cards") or [{"text": "Not enough evidence. " + fr.get("empty_reason", ""), "kind": "unknown",
                                         "ref": "none read"}]
            cy = row_top + 60
            placed = []
            for r0 in range(0, len(cards), COLS):
                chunk = cards[r0:r0 + COLS]
                probe_h = []
                hs = []
                for i, c in enumerate(chunk):
                    pr = Canvas()
                    _, a = pr.text(0, 0, CW - 32, (f"{r0 + i + 1}. " if fr.get("flow") else "") + c["text"])
                    _, b = pr.text(0, 0, CW - 32, "Source: " + (c.get("ref") or "no claim id"))
                    hs.append(16 + a + 10 + b + 16)
                rowh = max(hs)
                rects = []
                for i, c in enumerate(chunk):
                    cx = fx + PAD + i * (CW + GAP)
                    r, h = card(cv, cx, cy, c, (r0 + i + 1) if fr.get("flow") else 0, fel["id"], f"{fr['id']}-card{r0 + i + 1}")
                    r["height"] = rowh  # equal heights in a row
                    rects.append(r)
                if fr.get("flow"):
                    for a_, b_ in zip(rects, rects[1:]):
                        ar = cv.arrow(a_, b_)
                        ar["frameId"] = fel["id"]
                cy += rowh + 30
            fel["height"] = cy - row_top + 10
            heights.append(fel["height"])
            frame_els.append(fel)
        for ci, hh in enumerate(heights):
            col_y[ci] = row_top + hh + FRAME_GAP
        # keep both columns on the same row start
        col_y = [max(col_y)] * 2 if len(heights) == 2 else [max(col_y), col_y[1]]
        if len(heights) == 1:
            col_y = [max(col_y)] * 2
    elements = frame_els + cv.els
    return elements


def to_md(elements):
    drawing = {"type": "excalidraw", "version": 2, "source": "tools/checks/build-company-board.py", "elements": elements,
               "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff"}, "files": {}}
    texts = "\n\n".join(f"{e['text'].replace(chr(10), ' / ')} ^{e['id']}" for e in elements if e["type"] == "text")
    return ("---\nexcalidraw-plugin: parsed\ntags: [excalidraw]\ngenerated: true\n---\n"
            "==Switch to Excalidraw view in the More Options menu of this document.==\n\n# Excalidraw Data\n\n## Text Elements\n"
            f"{texts}\n\n%%\n## Drawing\n```json\n{json.dumps(drawing, indent=1)}\n```\n%%\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("board")
    ap.add_argument("--out")
    a = ap.parse_args()
    board = yaml.safe_load(Path(a.board).read_text(encoding="utf-8"))
    out = Path(a.out) if a.out else ROOT / "Brain/MACHINE/company-boards" / board["company"].lower().replace(" ", "-") / (
        board["company"].lower().replace(" ", "-") + ".excalidraw.md")
    if "HUMAN" in out.parts:
        sys.exit("refusing to write into Brain/HUMAN")
    for fr in board["frames"]:
        for c in fr.get("cards") or []:
            if c.get("kind", "unknown") not in STYLE:
                sys.exit(f"frame {fr['id']}: unknown kind {c.get('kind')}")
            if c.get("kind") in ("observed", "claimed") and not c.get("ref"):
                sys.exit(f"frame {fr['id']}: observed or claimed card without a source: {c['text'][:40]}")
    els = build(board)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(to_md(els), encoding="utf-8", newline="\n")
    print(f"wrote {out}: {len(els)} elements, {len(board['frames'])} frames")


if __name__ == "__main__":
    main()
