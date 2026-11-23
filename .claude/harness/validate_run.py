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
sys.path.insert(0, str(HERE))
from count_tokens import count  # noqa: E402


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def validate(run_dir):
    errors = []
    session_gates = [g["id"] for g in yaml.safe_load((HERE / "gates.yaml").read_text(encoding="utf-8"))["layer_a"]]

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

    # Gates: every session gate, plus every step gate the contract named.
    missing = [g for g in session_gates if g not in contract["gates"]["session"]]
    if missing:
        errors.append(f"contract leaves out session gates: {', '.join(missing)}")
    expected = session_gates + [s["name"] for s in contract["gates"]["step"]]
    for gid in expected:
        g = output["gates"].get(gid)
        if not g:
            errors.append(f"gate {gid}: not scored")
        elif g["score"] == "PASS" and not g.get("evidence", "").strip():
            errors.append(f"gate {gid}: PASS with no evidence (score it UNKNOWN or cite evidence)")
        elif g["score"] in ("FAIL", "UNKNOWN") and not output["open_items"]:
            errors.append(f"gate {gid}: {g['score']} but open_items is empty")
    all_clear = all(output["gates"].get(g, {}).get("score") in ("PASS", "NA") for g in expected)
    if output["overall_score"] == "PASS" and not all_clear:
        errors.append("overall_score is PASS but a gate is not PASS or NA")

    # Planned against used: each planned name was used, or not_used says why.
    used = output["tools_used"]
    skipped = {n["name"] for n in used.get("not_used", [])}
    for kind in ("agents", "tools", "connected_servers"):
        for item in contract[kind]:
            if item["name"] not in used[kind] and item["name"] not in skipped:
                errors.append(f"{kind}: {item['name']} planned but not used and no reason given")

    # Tokens: recount from the session record; the output must match.
    try:
        real = count(contract["session_id"], contract["created"], output["finished"])
        if real != output["tokens"]:
            errors.append(f"tokens do not match the session record: recorded {output['tokens']}, counted {real}")
    except FileNotFoundError as e:
        errors.append(f"tokens: {e}")

    if output["files_changed"] and not output["handoff_updated"]:
        errors.append("files changed but .machine/HANDOFF.md not updated")

    texts = [output["summary"], output["reason"], json.dumps(contract, ensure_ascii=False)]
    for f in output["files_changed"]:
        p = ROOT / f
        if p.is_file() and p.suffix in (".md", ".yaml", ".yml", ".txt", ".json"):
            texts.append(p.read_text(encoding="utf-8", errors="ignore"))
    if any("—" in t for t in texts):
        errors.append("hard rules: em dash found in summary, reason, contract, or a changed file")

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
