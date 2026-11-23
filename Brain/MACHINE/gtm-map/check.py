"""Check one repo drawing against its flow.yaml. Usage: python check.py <repo folder>"""
import json
import re
import sys
from pathlib import Path

import yaml

d = Path(sys.argv[1])
y = yaml.safe_load((d / "flow.yaml").read_text(encoding="utf-8"))
t = (d / f"{y['repo']}.excalidraw.md").read_text(encoding="utf-8")
j = json.loads(re.search(r"```json\n(.*?)\n```", t, re.S).group(1))
ids = {s["id"] for s in y["stages"]}
bad = []
for f in y["flows"]:
    if f["from"] not in ids or f["to"] not in ids:
        bad.append(("flow", f["from"], f["to"]))
for b in y.get("branches", []):
    if b["at"] not in ids:
        bad.append(("branch at", b["id"]))
    for o in b["outcomes"]:
        if o["kind"] not in ("ok", "no", "problem") or not isinstance(o["label"], str):
            bad.append(("outcome kind or label", b["id"], o["kind"], o["label"]))
        if not (o.get("to") or o.get("end")):
            bad.append(("outcome without destination", b["id"]))
        if o.get("to") and o["to"] not in ids:
            bad.append(("outcome to", b["id"], o["to"]))
for p in y.get("pipelines", []):
    bad += [("pipeline step", p["name"], s) for s in p["steps"] if s not in ids]
for g in y.get("stack", []):
    for i in g["items"]:
        bad += [("stack used_in", i["name"], u) for u in i["used_in"] if u not in ids]
no_mark = [s["id"] for s in y["stages"] if "mark" not in s]
no_actor = [s["id"] for s in y["stages"] if not (s.get("agent") or y.get("stage_actor", {}).get(s["id"]))]
print(y["repo"], "| elements", len(j["elements"]), "| branches", len(y.get("branches", [])),
      "| pipelines", len(y.get("pipelines", [])), "| stack groups", len(y.get("stack", [])),
      "| knowledge", len(y.get("knowledge", [])), "| actors", len(y.get("actors", [])))
print("no mark", no_mark, "| no actor", no_actor, "| em dash", chr(8212) in t or chr(8212) in (d / "flow.yaml").read_text(encoding="utf-8"),
      "| bad references", bad or "none")
