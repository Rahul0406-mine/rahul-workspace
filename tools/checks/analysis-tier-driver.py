#!/usr/bin/env python3
"""Drives the fixed analysis jobs tier by tier for one company run folder.

Commands (all take --run-dir):
  init     create the run folder from a claims file and research log (diagnostic mode)
  advance  register every run whose inputs are finished; close finished jobs in coverage
  render   render prompt packets for registered runs without an outcome (starts ledger attempts)
  record   validate and import every response file that exists for a pending packet
  status   print tier counts, accepted outcomes, pending packets and blocks

The driver never calls a model. Workers read a packet and write one response file.
"""
import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import yaml
from analysis_runtime import (load, dump, contracts, expected_domain, scope_compatible,
                              run_key, local_path)

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "tools/checks"


def paths(run_dir):
    d = Path(run_dir).resolve()
    return {"dir": d, "claims": d / "claims.yaml", "outcomes": d / "outcomes.yaml",
            "pending": d / "pending.yaml", "ledger": d / "ledger", "packets": d / "packets",
            "responses": ROOT / ".machine/Building/secfix-agent-run/responses", "blocks": d / "blocks.yaml"}


def expand(name, jobs, assemblies):
    if name in jobs:
        return {name}
    out = set()
    for part in assemblies.get(name, {}).get("made_of", []):
        out |= expand(part, jobs, assemblies)
    return out


def cmd_init(a):
    p = paths(a.run_dir)
    p["dir"].mkdir(parents=True, exist_ok=True)
    src = Path(a.from_dir)
    shutil.copy(src / "claims.yaml", p["claims"])
    shutil.copy(src / "research-links.yaml", p["dir"] / "research-links.yaml")
    if (src / "sources").exists() and not (p["dir"] / "sources").exists():
        shutil.copytree(src / "sources", p["dir"] / "sources")
    claims = load(p["claims"])
    pilot = load(src / "outcomes.yaml")
    claims["research_log"] = str((p["dir"] / "research-links.yaml").relative_to(ROOT))
    dump(p["claims"], claims)
    dump(p["outcomes"], {
        "company": claims["company"], "study_version": claims["study_version"], "scope": claims["scope"],
        "mode": "diagnostic", "runs": [], "outcomes": [], "coverage": {},
        "personal_evidence": pilot.get("personal_evidence", {}),
        "execution": {"operator": "Claude main session with sub-agent workers",
                      "kind": "real sub-agent prompt execution; diagnostic, research library incomplete",
                      "research_library_complete": False},
        "execution_log": str(p["ledger"].relative_to(ROOT))})
    p["ledger"].mkdir(exist_ok=True)
    p["packets"].mkdir(exist_ok=True)
    p["responses"].mkdir(exist_ok=True)
    dump(p["pending"], {"pending": []})
    dump(p["blocks"], {"blocks": []})
    print("initialised", p["dir"])


def cmd_advance(a):
    p = paths(a.run_dir)
    data, library, runtime = contracts()
    jobs = {j["id"]: j for j in data["jobs"]}
    assemblies = {x["id"]: x for x in data["assemblies"]}
    bundle = load(p["outcomes"])
    registered = []
    changed = True
    while changed:
        changed = False
        by_run = {run_key(o): o for o in bundle["outcomes"]}
        done_runs = {run_key(o) for o in bundle["outcomes"]}
        # close jobs whose runs all have outcomes
        for name in jobs:
            if name in bundle["coverage"]:
                continue
            mine = [r for r in bundle["runs"] if r["job"] == name]
            if mine and all(run_key(r) in done_runs for r in mine):
                job = jobs[name]
                bundle["coverage"][name] = {"runs": [r["run_item_key"] for r in mine],
                                            "source_job": runtime["repeat_sources"].get(job.get("repeat_for")),
                                            "reason": "Applicable runs executed by sub-agent workers on the bounded evidence packet."}
                changed = True
        for name, job in jobs.items():
            if name in bundle["coverage"] or any(r["job"] == name for r in bundle["runs"]):
                continue
            required = set()
            for n in job["needs"]:
                required |= expand(n, jobs, assemblies)
            source = runtime["repeat_sources"].get(job.get("repeat_for"))
            if source:
                required.add(source)
            if not all(r in bundle["coverage"] for r in required):
                continue
            domain = expected_domain(job, bundle, runtime)
            if not domain:
                bundle["coverage"][name] = {"runs": [], "source_job": source,
                                            "reason": f"Empty domain: {source} produced no items to repeat for."}
                changed = True
                continue
            for key, scope in domain.items():
                deps = []
                for o in bundle["outcomes"]:
                    if o["job"] in required and scope_compatible(scope, o["scope"]):
                        deps.append({"job": o["job"], "run_item_key": o["run_item_key"],
                                     "result_item_key": None, "study_version": bundle["study_version"]})
                bundle["runs"].append({"job": name, "run_item_key": key, "scope": scope, "dependencies": deps})
                registered.append((name, key))
            changed = True
    dump(p["outcomes"], bundle)
    print(f"registered {len(registered)} runs; coverage {len(bundle['coverage'])}/{len(jobs)} jobs closed")
    for n, k in registered:
        print(f"  {n} | {k}")


def cmd_render(a):
    p = paths(a.run_dir)
    bundle = load(p["outcomes"])
    pend = load(p["pending"])["pending"]
    have = {run_key(o) for o in bundle["outcomes"]}
    waiting = {(x["job"], x["item"]) for x in pend if x["status"] == "rendered"}
    todo = []
    for r in bundle["runs"]:
        k = run_key(r)
        if k in have or k in waiting:
            continue
        old = [x for x in pend if (x["job"], x["item"]) == k and x["status"] == "rejected"]
        if old and old[-1]["tries"] >= 3:
            old[-1]["status"] = "gave-up"
            log_block(p, k[0], k[1], "gave-up-after-two-retries", "; ".join(old[-1].get("errors", [])))
            continue
        todo.append((r, old[-1] if old else None))
    shown = 0
    for r, old in todo[: a.limit]:
        safe = f"{r['job']}__{r['run_item_key']}".replace("/", "_").replace(" ", "_").replace("|", "+")[:120]
        out = p["packets"] / f"{safe}.yaml"
        if out.exists():
            out.unlink()
        slim_old = p["packets"] / f"{safe}.slim.yaml"
        if slim_old.exists():
            slim_old.unlink()
        cmd = [sys.executable, str(SCRIPTS / "render-analysis-job.py"), "--claims", str(p["claims"]),
               "--outcomes", str(p["outcomes"]), "--job", r["job"], "--item", r["run_item_key"],
               "--output", str(out), "--ledger-root", str(p["ledger"]), "--executor", a.executor]
        if old:
            cmd += ["--retry-of", Path(old["attempt"]).name]
        res = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
        text = res.stdout + res.stderr
        if res.returncode != 0:
            log_block(p, r["job"], r["run_item_key"], "render-failed", text.strip()[-400:])
            print("RENDER FAIL", r["job"], r["run_item_key"], text.strip()[-200:])
            continue
        attempt = [l for l in text.splitlines() if "attempt started" in l][0].split(":", 1)[1].strip()
        full = load(out)
        shared = p["dir"] / "shared-contract.yaml"
        if not shared.exists():
            dump(shared, full["shared_contract"])
        dump(p["packets"] / f"{safe}.slim.yaml", {k: v for k, v in full.items() if k != "shared_contract"})
        resp = p["responses"] / f"{safe}.yaml"
        if resp.exists():
            resp.rename(resp.with_name(resp.name + f".rejected-{Path(old['attempt']).name}" if old else resp.name + ".old"))
        if old:
            old["status"] = "rejected-retried"
        pend.append({"job": r["job"], "item": r["run_item_key"], "packet": str(p["packets"] / f"{safe}.slim.yaml"),
                     "attempt": attempt, "response": str(resp), "status": "rendered",
                     "tries": (old["tries"] + 1) if old else 1})
        shown += 1
    dump(p["pending"], {"pending": pend})
    print(f"rendered {shown} packets; {len([x for x in pend if x['status']=='rendered'])} awaiting responses")


def log_block(p, job, item, kind, reason):
    b = load(p["blocks"])
    b["blocks"].append({"job": job, "item": item, "type": kind, "reason": reason})
    dump(p["blocks"], b)


def cmd_record(a):
    p = paths(a.run_dir)
    pend = load(p["pending"])["pending"]
    current = load(p["outcomes"])
    live_bytes = p["outcomes"].read_bytes()
    accepted_outcomes = []
    acc = rej = missing = 0
    for x in pend:
        if x["status"] != "rendered":
            continue
        if not Path(x["response"]).exists():
            missing += 1
            continue
        # every response is checked against the exact outcomes snapshot captured when its packet was rendered
        req = json.loads((Path(x["attempt"]) / "request.json").read_text())
        snap = next(i for i in req["inputs"] if i["original_path"].endswith("outcomes.yaml"))
        p["outcomes"].write_bytes((Path(x["attempt"]) / snap["snapshot"]).read_bytes())
        cmd = [sys.executable, str(SCRIPTS / "record-analysis-response.py"), "--claims", str(p["claims"]),
               "--outcomes", str(p["outcomes"]), "--response", x["response"], "--attempt", x["attempt"],
               "--invocation", a.invocation]
        res = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
        text = (res.stdout + res.stderr).strip()
        if res.returncode != 0 and not (Path(x["attempt"]) / "result.json").exists():
            # the recorder crashed (for example the response is not valid YAML); close the attempt as rejected
            checks = Path(x["attempt"]) / "validation.original.json"
            if not checks.exists():
                checks.write_text(json.dumps({"verdict": "fail", "errors": ["Response could not be read: " + text[-300:]]}, indent=2) + "\n")
            subprocess.run([sys.executable, str(SCRIPTS / "analysis-execution-log.py"), "finish", "--attempt", x["attempt"],
                            "--response", x["response"], "--checks", str(checks), "--status", "rejected",
                            "--invocation", a.invocation], capture_output=True, text=True, cwd=ROOT)
        if res.returncode == 0:
            x["status"] = "accepted"
            accepted_outcomes.append(load(p["outcomes"])["outcomes"][-1])
            acc += 1
        else:
            x["status"] = "rejected"
            x["errors"] = [l for l in text.splitlines() if l.startswith("FAIL")][:6] or ["response unreadable: " + text.splitlines()[-1][-200:]]
            log_block(p, x["job"], x["item"], "rejected-response", "; ".join(x["errors"]))
            rej += 1
            print("REJECTED", x["job"], x["item"], x["errors"][0][:150])
    p["outcomes"].write_bytes(live_bytes)
    if accepted_outcomes:
        current["outcomes"].extend(accepted_outcomes)
        dump(p["outcomes"], current)
    dump(p["pending"], {"pending": pend})
    print(f"accepted {acc}, rejected {rej}, still waiting {missing}")


def cmd_assign(a):
    p = paths(a.run_dir)
    rows = [x for x in load(p["pending"])["pending"] if x["status"] == "rendered" and not Path(x["response"]).exists()]
    base = [str(p["dir"] / "worker-brief.yaml"), str(p["dir"] / "shared-contract.yaml")]
    groups = [rows[i:i + a.per] for i in range(0, len(rows), a.per)]
    for n, g in enumerate(groups, 1):
        if not g:
            continue
        lines = [f"Worker {n} packets ({len(g)}). Read these first: {base[0]} and {base[1]}."]
        for k, x in enumerate(g, 1):
            lines.append(f"{k}. packet: {x['packet']}\n   attempt name (use as execution_attempt): {Path(x['attempt']).name}\n   response path: {x['response']}")
        out = p["dir"] / f"worker-{n}-assignment.txt"
        out.write_text("\n".join(lines) + "\n")
        print(f"worker {n}: {len(g)} packets -> {out}")


def cmd_status(a):
    p = paths(a.run_dir)
    bundle = load(p["outcomes"])
    pend = load(p["pending"])["pending"]
    c = {}
    for x in pend:
        c[x["status"]] = c.get(x["status"], 0) + 1
    print(f"runs {len(bundle['runs'])}, outcomes {len(bundle['outcomes'])}, jobs closed {len(bundle['coverage'])}/166, pending {c}")
    print("blocks:", len(load(p["blocks"])["blocks"]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for n in ("init", "advance", "render", "record", "status", "assign"):
        s = sub.add_parser(n)
        s.add_argument("--run-dir", required=True)
        if n == "init":
            s.add_argument("--from-dir", required=True)
        if n == "render":
            s.add_argument("--limit", type=int, default=12)
            s.add_argument("--executor", default="Claude Sonnet 5.5 sub-agent worker")
        if n == "assign":
            s.add_argument("--per", type=int, default=4)
        if n == "record":
            s.add_argument("--invocation", default="Claude Code sub-agent (Sonnet 5.5) executed the rendered packet and wrote the response file")
    a = ap.parse_args()
    {"init": cmd_init, "advance": cmd_advance, "render": cmd_render, "record": cmd_record, "status": cmd_status, "assign": cmd_assign}[a.cmd](a)
