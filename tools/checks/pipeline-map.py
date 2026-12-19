"""Pipeline map: write one readable map and one Excalidraw flow per project from the pipeline YAML files.

Reads .claude/pipelines/<project>/*.yaml and writes, into Brain/MACHINE/pipelines/:
  <project>.md                 each pipeline in run order: trigger, upstream, inputs, skills, tools, templates, steps, output
  <project>.excalidraw.md      the flow drawing (open it in Obsidian with the Excalidraw plugin)
The YAML stays the source; never edit the generated files by hand, run this script again.

Usage (run from the workspace root):
  python tools/checks/pipeline-map.py [--root <folder>] [--check]
--check writes nothing and exits 1 when a generated file is missing or differs from what the YAML would give.
Exit codes: 0 done (or --check clean); 1 a file is out of date or a pipeline file is unreadable.
"""
import argparse, json, os, sys
from pathlib import Path

import yaml

ROOT = Path(os.environ.get("GTM_ROOT") or Path(__file__).resolve().parent.parent.parent)
BOX_W, BOX_H, GAP_X, GAP_Y = 230, 90, 70, 40
SEED = 1000


def load_all(root):
    projects = {}
    for f in sorted((root / ".claude" / "pipelines").glob("*/*.yaml")):
        d = yaml.safe_load(f.read_text(encoding="utf-8"))
        projects.setdefault(f.parent.name, {})[d["name"]] = d
    return projects


def run_order(pipes):
    """Pipelines sorted so every upstream pipeline comes first (stable by name); returns (order, level by name)."""
    level, order = {}, []

    def depth(n, seen=()):
        if n in level:
            return level[n]
        ups = [u for u in pipes[n].get("upstream_pipelines") or [] if u in pipes and u not in seen]
        level[n] = 1 + max([depth(u, seen + (n,)) for u in ups], default=-1)
        return level[n]

    for n in sorted(pipes):
        depth(n)
    order = sorted(pipes, key=lambda n: (level[n], n))
    return order, level


def bullets(items, fmt=str):
    items = [fmt(i) for i in items or []]
    return "\n".join(f"- {i}" for i in items) if items else "- none"


def input_line(i):
    if isinstance(i, dict):
        need = "required" if i.get("required") else "optional"
        return f"`{i.get('path', '')}` ({need}, from {i.get('made_by', '?')}): {i.get('name', '')}"
    return str(i)


def step_line(n, s):
    who = s.get("done_by", "?")
    reads = ", ".join(f"`{r}`" for r in s.get("reads") or []) or "nothing"
    writes = ", ".join(f"`{w}`" for w in s.get("writes") or []) or "nothing"
    return (f"{n}. **{s['name']}** ({who})\n   - does: {s['does'].strip()}\n   - reads: {reads}\n"
            f"   - writes: {writes}\n   - check: {s['check'].strip()}")


def map_md(project, pipes):
    order, _ = run_order(pipes)
    out = ["---", "type: pipeline-map", f"project: {project}", "generated: true", "---",
           f"# {project} pipelines", "",
           "Generated from `.claude/pipelines/" + project + "/*.yaml` by `tools/checks/pipeline-map.py`. Edit the YAML, not this file.", "",
           "Run order: " + " > ".join(order), ""]
    for n in order:
        p = pipes[n]
        out += [f"## {n}", "", f"**Purpose:** {p['purpose'].strip()}", "", f"**Trigger:** {str(p['trigger']).strip()}",
                "", "**Upstream:** " + (", ".join(p.get("upstream_pipelines") or []) or "none"), "",
                "**Reads (inputs):**", bullets(p.get("inputs"), input_line), "",
                "**Skills:**", bullets(p.get("skills")), "", "**Tools:**", bullets(p.get("tools")), "",
                "**Templates:**", bullets(p.get("templates")), "", "**Steps:**"]
        out += [step_line(i, s) for i, s in enumerate(p["steps"], 1)]
        out += ["", f"**Output:** {json.dumps(p.get('output'), ensure_ascii=False) if not isinstance(p.get('output'), str) else p['output'].strip()}",
                "", f"**Approval:** {str(p.get('approval', '')).strip()}", "", f"**Done when:** {str(p.get('done_when', '')).strip()}", ""]
    return "\n".join(out)


def _base(kind, i, x, y, w, h):
    return {"id": f"{kind}{i}", "type": kind, "x": x, "y": y, "width": w, "height": h, "angle": 0, "strokeColor": "#1e1e1e",
            "backgroundColor": "transparent", "fillStyle": "solid", "strokeWidth": 1, "strokeStyle": "solid", "roughness": 0,
            "opacity": 100, "groupIds": [], "frameId": None, "roundness": None, "seed": SEED + i, "version": 1, "versionNonce": SEED + i,
            "isDeleted": False, "boundElements": [], "updated": 1, "link": None, "locked": False}


def flow_md(project, pipes):
    order, level = run_order(pipes)
    cols = {}
    for n in order:
        cols.setdefault(level[n], []).append(n)
    els, pos, k = [], {}, 0
    for lv in sorted(cols):
        for row, n in enumerate(cols[lv]):
            x, y = lv * (BOX_W + GAP_X), row * (BOX_H + GAP_Y)
            p = pipes[n]
            label = f"{n}\n" + ("skills: " + ", ".join(p.get("skills") or []) if p.get("skills") else "no skill")
            r = _base("rectangle", k, x, y, BOX_W, BOX_H)
            r["backgroundColor"] = "#e7f5ff"
            r["roundness"] = {"type": 3}
            t = _base("text", k, x + 10, y + 10, BOX_W - 20, BOX_H - 20)
            t.update({"text": label, "originalText": label, "fontSize": 16, "fontFamily": 1, "textAlign": "center",
                      "verticalAlign": "middle", "containerId": r["id"], "lineHeight": 1.25, "baseline": 16, "autoResize": True})
            r["boundElements"].append({"type": "text", "id": t["id"]})
            els += [r, t]
            pos[n] = (x, y, r)
            k += 1
    for n in order:
        for u in pipes[n].get("upstream_pipelines") or []:
            if u not in pos:
                continue
            ux, uy, ur = pos[u]
            nx, ny, nr = pos[n]
            a = _base("arrow", k, ux + BOX_W, uy + BOX_H / 2, nx - (ux + BOX_W), (ny + BOX_H / 2) - (uy + BOX_H / 2))
            a.update({"points": [[0, 0], [nx - (ux + BOX_W), (ny + BOX_H / 2) - (uy + BOX_H / 2)]], "lastCommittedPoint": None,
                      "startBinding": {"elementId": ur["id"], "focus": 0, "gap": 1}, "endBinding": {"elementId": nr["id"], "focus": 0, "gap": 1},
                      "startArrowhead": None, "endArrowhead": "arrow"})
            ur["boundElements"].append({"type": "arrow", "id": a["id"]})
            nr["boundElements"].append({"type": "arrow", "id": a["id"]})
            els.append(a)
            k += 1
    drawing = {"type": "excalidraw", "version": 2, "source": "tools/checks/pipeline-map.py", "elements": els,
               "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff"}, "files": {}}
    texts = "\n\n".join(f"{e['text'].replace(chr(10), ' / ')} ^{e['id']}" for e in els if e["type"] == "text")
    return ("---\nexcalidraw-plugin: parsed\ntags: [excalidraw]\ngenerated: true\n---\n"
            "==Switch to Excalidraw view in the More Options menu of this document.==\n\n# Excalidraw Data\n\n## Text Elements\n"
            f"{texts}\n\n%%\n## Drawing\n```json\n{json.dumps(drawing, indent=1)}\n```\n%%\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=None)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    root = Path(a.root) if a.root else ROOT
    out_dir = root / "Brain" / "MACHINE" / "pipelines"
    stale = 0
    try:
        projects = load_all(root)
    except Exception as e:
        print(f"fail: cannot read the pipeline files: {e}")
        sys.exit(1)
    for project, pipes in projects.items():
        for name, text in ((f"{project}.md", map_md(project, pipes)), (f"{project}.excalidraw.md", flow_md(project, pipes))):
            path = out_dir / name
            if a.check:
                if not path.exists() or path.read_text(encoding="utf-8") != text:
                    print(f"stale: {path.relative_to(root).as_posix()}")
                    stale += 1
            else:
                out_dir.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8", newline="\n")
                print(f"wrote {path.relative_to(root).as_posix()} ({len(pipes)} pipelines)")
    sys.exit(1 if stale else 0)


if __name__ == "__main__":
    main()
