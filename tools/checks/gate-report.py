#!/usr/bin/env python3
"""Company research gate report helper (PARK-158, suggestion 4).

  gate-report.py init  <company>   write gate-report.yaml with every item unknown (never overwrites)
  gate-report.py fill  <company>   mark the mechanical items pass from the company files; the rest stay as they are
  gate-report.py check <company>   count statuses, list untouched items, fail if any item is fail or untouched

Judgment items are never marked pass here: only the assistant writes those, with evidence.
"""
import re
import sys
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent.parent
GATE = ROOT / ".claude/checklists/company-research-gate.yaml"
import os
BASE = Path(os.environ.get("GATE_BASE") or ROOT / "Work/job-hunt/company-research")
DASH = (chr(8212), chr(8211))


def load_gate():
    g = yaml.safe_load(GATE.read_text())
    items = [(s["name"], i) for s in g["sections"] for i in s["items"]]
    return g, items


def report_path(company):
    return BASE / company / "gate-report.yaml"


def read(company):
    p = report_path(company)
    return yaml.safe_load(p.read_text()) if p.exists() else None


def write(company, rep):
    report_path(company).write_text(yaml.safe_dump(rep, sort_keys=False, allow_unicode=True, width=140))


def counts(rep):
    c = {"pass": 0, "unknown": 0, "not applicable": 0, "fail": 0}
    for it in rep["items"]:
        c[it["status"]] = c.get(it["status"], 0) + 1
    return c


def init(company):
    if report_path(company).exists():
        sys.exit("exists, not overwritten: " + str(report_path(company)))
    g, items = load_gate()
    rep = {
        "company": company,
        "gate_version": g["version"],
        "date": date.today().isoformat(),
        "counts": {},
        "exceptions": [],
        "open_questions": [],
        "items": [
            {"section": s, "item": i, "status": "unknown", "evidence": "not yet checked", "checked": None}
            for s, i in items
        ],
    }
    rep["counts"] = counts(rep)
    rep["total"] = len(items)
    write(company, rep)
    print(f"wrote {report_path(company)}: {len(items)} items, all unknown")


def mechanical(company):
    """item text start -> (ok, evidence). Only checks a script can prove."""
    d = BASE / company
    rs = d / "research.md"
    text = rs.read_text() if rs.exists() else ""
    found = {}
    comp = yaml.safe_load((d / "company.yaml").read_text()) if (d / "company.yaml").exists() else {}
    opp = (d / "opportunity.yaml").exists()
    found["The company folder has company.yaml"] = (
        bool(comp.get("picked")) and bool(comp.get("picked_date")) and opp,
        f"{d.name}/company.yaml picked and picked_date set, opportunity.yaml exists",
    )
    found["The research file has a Research models section"] = (
        all(k in text.lower() for k in ("market problem map", "decision making unit", "competitor positioning",
                                         "go-to-market motion map", "assumption map")),
        f"{d.name}/research.md has the five model headings",
    )
    found["No em dashes and no abbreviations"] = (
        not any(ch in f.read_text() for f in d.glob("*") if f.suffix in (".md", ".yaml") for ch in DASH),
        "no em or en dash in any md or yaml in the company folder (abbreviations not checked here)",
    )
    found["gate-report.yaml exists and lists every item"] = (
        report_path(company).exists() and len(read(company)["items"]) == len(load_gate()[1]),
        "gate-report.yaml has one line per gate item",
    )
    found["Every link in the sources list was opened"] = (False, "needs the assistant")  # judgment, kept unknown
    return found


def fill(company):
    rep = read(company)
    if not rep:
        sys.exit("no gate-report.yaml; run init first")
    today = date.today().isoformat()
    marked = 0
    for key, (ok, ev) in mechanical(company).items():
        if key.startswith("Every link"):
            continue
        for it in rep["items"]:
            if it["item"].startswith(key) and it["status"] == "unknown":
                if ok:
                    it.update(status="pass", evidence=ev + " (script)", checked=today)
                    marked += 1
                else:
                    it.update(status="fail", evidence="script check failed: " + ev, checked=today)
    rep["counts"] = counts(rep)
    write(company, rep)
    print(f"marked {marked} mechanical items; counts {rep['counts']}")


def check(company):
    rep = read(company)
    if not rep:
        sys.exit("fail: no gate-report.yaml")
    _, items = load_gate()
    bad = []
    if rep["gate_version"] != yaml.safe_load(GATE.read_text())["version"]:
        bad.append(f"gate version {rep['gate_version']} differs from current")
    if len(rep["items"]) != len(items):
        bad.append(f"{len(rep['items'])} lines, gate has {len(items)} items")
    for it in rep["items"]:
        if it["status"] == "fail":
            bad.append("fail: " + it["item"][:70])
        if it["status"] == "unknown" and it["evidence"] == "not yet checked":
            bad.append("untouched: " + it["item"][:70])
        if it["status"] in ("pass", "fail") and not it.get("checked"):
            bad.append("no date: " + it["item"][:70])
        if it["status"] == "pass" and not it.get("evidence"):
            bad.append("no evidence: " + it["item"][:70])
    rep["counts"] = counts(rep)
    print(f"{company}: {rep['counts']} of {len(rep['items'])}")
    for b in bad:
        print("  " + b)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("init", "fill", "check"):
        sys.exit(__doc__)
    {"init": init, "fill": fill, "check": check}[sys.argv[1]](sys.argv[2])
