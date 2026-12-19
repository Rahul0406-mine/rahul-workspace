"""Pipeline loader: check one pipeline file (or all of them) and print the checklist for its steps.

Reads .claude/pipelines/<project>/<name>.yaml, checks the fields, the steps, the upstream pipelines and the
input files, and on a pass prints the checklist that /run-workflow writes into the chat's state.yaml.
It never writes any file.

Usage (run from the workspace root):
  python tools/checks/check-pipeline.py <name> [--company <slug>] [--root <folder>]
  python tools/checks/check-pipeline.py --all [--root <folder>]
<name> may also be <project>/<name>. --root is the folder that holds .claude/pipelines/ and the input paths;
the default is the workspace root (the folder that holds tools/). --all checks structure only (fields,
names, steps, upstream files) and skips the input paths.

Exit codes: 0 all checks pass; 1 at least one check failed (the reasons print as "fail: ..." lines).
"""
import argparse, json, re, sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = HERE.parent.parent

REQUIRED_FIELDS = ["name", "project", "version", "updated", "purpose", "trigger", "upstream_pipelines",
                   "inputs", "responsible", "skills", "tools", "templates", "steps", "output", "approval",
                   "failure_and_retry", "done_when", "evidence"]
STEP_FIELDS = ["name", "done_by", "does", "check"]
PLACEHOLDER = re.compile(r"<[^<>]+>")


def pipeline_files(root):
    return sorted((root / ".claude" / "pipelines").glob("*/*.yaml"))


def label(path):
    return f"{path.parent.name}/{path.stem}"


def find_file(root, name):
    """Return (path, None) or (None, reason)."""
    files = pipeline_files(root)
    if "/" in name:
        project, bare = name.split("/", 1)
        hits = [f for f in files if f.parent.name == project and f.stem == bare]
    else:
        hits = [f for f in files if f.stem == name]
    if len(hits) == 1:
        return hits[0], None
    if len(hits) > 1:
        return None, f"name '{name}' matches more than one project: " + ", ".join(label(f) for f in hits)
    available = ", ".join(label(f) for f in files) or "none"
    return None, f"no pipeline named '{name}'. Available: {available}"


def load(path):
    """Return (data, None) or (None, reason)."""
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as err:
        mark = getattr(err, "problem_mark", None)
        line = f" line {mark.line + 1}" if mark else ""
        return None, f"cannot parse {path.name}{line}: {getattr(err, 'problem', err)}"
    if not isinstance(data, dict):
        return None, f"{path.name} is not a mapping of fields"
    return data, None


def check_structure(path, data, root):
    problems = []
    missing = [f for f in REQUIRED_FIELDS if f not in data]
    if missing:
        problems.append("missing fields: " + ", ".join(missing))
    if "name" in data and data["name"] != path.stem:
        problems.append(f"name '{data['name']}' differs from the file name '{path.stem}'")
    if "project" in data and data["project"] != path.parent.name:
        problems.append(f"project '{data['project']}' differs from its folder '{path.parent.name}'")
    if "steps" in data:
        steps = data["steps"]
        if not isinstance(steps, list) or not steps:
            problems.append("steps is empty")
        else:
            for number, step in enumerate(steps, 1):
                if not isinstance(step, dict):
                    problems.append(f"step {number} is not a mapping")
                    continue
                lacking = [f for f in STEP_FIELDS if not step.get(f)]
                if lacking:
                    title = step.get("name") or f"step {number}"
                    problems.append(f"step '{title}' lacks: " + ", ".join(lacking))
    known = {f.stem for f in pipeline_files(root)}
    for upstream in data.get("upstream_pipelines") or []:
        if upstream not in known:
            problems.append(f"upstream pipeline '{upstream}' has no pipeline file")
    return problems


def looks_like_path(text):
    text = text.strip()
    return bool(text) and " " not in text and ("/" in text or re.search(r"\.\w+$", text) is not None)


def check_inputs(data, root, company):
    """Return (problems, checked, not_checked)."""
    problems, checked, skipped = [], 0, 0
    for item in data.get("inputs") or []:
        if not isinstance(item, dict) or item.get("required") is not True:
            continue
        raw = str(item.get("path", "")).strip()
        made_by = item.get("made_by", "unknown")
        label_text = item.get("name", raw)
        options = [o.strip() for o in re.split(r"\s+or\s+", re.sub(r"\(one of[^)]*\)", "", raw)) if o.strip()]
        path_options = [o for o in options if looks_like_path(o)]
        other_options = [o for o in options if not looks_like_path(o)]
        if not path_options:
            skipped += 1
            continue
        resolved, unchecked = [], False
        for option in path_options:
            if "<company>" in option:
                if not company:
                    problems.append(f"input '{label_text}' ({option}) needs --company")
                    unchecked = True
                    continue
                option = option.replace("<company>", company)
            if PLACEHOLDER.search(option):
                unchecked = True
                continue
            resolved.append(option)
        if unchecked and not resolved:
            if not any("needs --company" in p and label_text in p for p in problems):
                skipped += 1
            continue
        if any((root / p).exists() for p in resolved):
            checked += 1
        elif other_options:
            skipped += 1  # a choice that also allows something Rahul gives in the chat
        else:
            checked += 1
            problems.append(f"input '{label_text}' not found: {' or '.join(resolved)} (made by {made_by})")
    return problems, checked, skipped


def first_sentence(text):
    text = " ".join(str(text).split())
    match = re.match(r"(.+?[.!?])(\s|$)", text)
    return (match.group(1) if match else text).rstrip(".")


def run_single(args, root):
    path, reason = find_file(root, args.name)
    if reason:
        print(f"fail: {reason}")
        return 1
    data, reason = load(path)
    if reason:
        print(f"fail: {reason}")
        return 1
    problems = check_structure(path, data, root)
    input_problems, checked, skipped = check_inputs(data, root, args.company)
    problems += input_problems
    if problems:
        for problem in problems:
            print(f"fail: {problem}")
        return 1
    print(f"pipeline: {data['project']}/{data['name']} version {data['version']}")
    print(f"inputs: {checked} checked, {skipped} not checked")
    print("checklist:")
    for step in data["steps"]:
        print(f"  - step: {json.dumps(step['name'] + ': ' + first_sentence(step['does']))}")
        print("    status: todo")
    return 0


def run_all(root):
    files = pipeline_files(root)
    failed = 0
    for path in files:
        data, reason = load(path)
        problems = [reason] if reason else check_structure(path, data, root)
        if problems:
            failed += 1
            print(f"fail {label(path)}: " + "; ".join(problems))
        else:
            print(f"ok {label(path)}")
    print(f"total: {len(files)} files, {len(files) - failed} ok, {failed} failed")
    return 1 if failed or not files else 0


def main():
    parser = argparse.ArgumentParser(description="Check a pipeline file and print its checklist.")
    parser.add_argument("name", nargs="?", help="pipeline name or <project>/<name>")
    parser.add_argument("--company", help="company slug for paths holding <company>")
    parser.add_argument("--all", action="store_true", help="structure checks on every pipeline file")
    parser.add_argument("--root", default=str(DEFAULT_ROOT), help="folder holding .claude/pipelines/")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    if args.all:
        return run_all(root)
    if not args.name:
        print("fail: give a pipeline name or --all")
        return 1
    return run_single(args, root)


if __name__ == "__main__":
    sys.exit(main())
