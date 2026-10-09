"""Validate one task run against the harness.

Usage:
  python -I .claude/harness/validate_run.py <run-id>      # checks .claude/harness/runs/<run-id>/
  python -I .claude/harness/validate_run.py --latest

Exit 0 = pass. Exit 2 = blocked, reasons printed (a Stop hook uses this to block finishing).
"""
import json
import pathlib
import sys

import jsonschema
import yaml

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RUNS = HERE / "runs"


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def validate(run_dir):
    errors = []
    gates = yaml.safe_load((HERE / "gates.yaml").read_text(encoding="utf-8"))["gates"]
    gate_ids = [g["id"] for g in gates]

    for name in ("contract", "output"):
        f = run_dir / f"{name}.json"
        if not f.exists():
            errors.append(f"{name}.json missing")
            continue
        try:
            jsonschema.validate(load(f), load(HERE / f"{name}.schema.json"))
        except jsonschema.ValidationError as e:
            errors.append(f"{name}.json: {e.message} (at {'/'.join(map(str, e.path)) or 'root'})")
    if errors:
        return errors

    contract, output = load(run_dir / "contract.json"), load(run_dir / "output.json")
    if contract["id"] != output["id"]:
        errors.append("contract and output ids differ")

    for gid in gate_ids:
        g = output["gates"].get(gid)
        if not g:
            errors.append(f"{gid}: not scored")
        elif g["score"] == "PASS" and not g.get("evidence", "").strip():
            errors.append(f"{gid}: PASS with no evidence (score it UNKNOWN or cite evidence)")
        elif g["score"] in ("FAIL", "UNKNOWN") and not output["open_items"]:
            errors.append(f"{gid}: {g['score']} but open_items is empty")

    if output["files_changed"] and not output["handoff_updated"]:
        errors.append("files changed but HANDOFF.md not updated")

    texts = [output["summary"], *contract.values()]
    for f in output["files_changed"]:
        p = ROOT / f
        if p.is_file() and p.suffix in (".md", ".yaml", ".yml", ".txt", ".json"):
            texts.append(p.read_text(encoding="utf-8", errors="ignore"))
    if any("—" in str(t) for t in texts):
        errors.append("G4: em dash found in summary, contract, or a changed file")

    return errors


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--latest":
        dirs = sorted((d for d in RUNS.glob("*") if d.is_dir()), key=lambda d: d.stat().st_mtime)
        if not dirs:
            sys.exit("no runs yet")
        run_dir = dirs[-1]
    else:
        run_dir = RUNS / sys.argv[1]
    errors = validate(run_dir)
    if errors:
        print(f"BLOCKED: {run_dir.name}")
        for e in errors:
            print(f"  - {e}")
        sys.exit(2)
    print(f"PASS: {run_dir.name}")


if __name__ == "__main__":
    main()
