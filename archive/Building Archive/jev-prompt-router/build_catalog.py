"""Build catalog.json: the one file sent to Jev with every prompt.

Sources, in order:
  1. workspace.yaml: every entry with a purpose line (folders and the files listed under them).
  2. git ls-files (tracked and untracked, not ignored): files the map does not cover yet.
     A folder with more than FOLDER_COLLAPSE files becomes one folder entry.
  3. .claude/skills/*/SKILL.md and .claude/commands/*.md: the skill roster.
  4. catalog-overrides.json: purpose lines and skill lines written for Jev. They win over 1 to 3,
     so a rebuild never loses them.

Run: python -I build_catalog.py   (writes catalog.json next to this script, prints what needs a purpose)
"""

import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # Building/jev-prompt-router/ and .claude/jev/ both sit two levels below the root
OVERRIDES = HERE / "catalog-overrides.json"
OUT = HERE / "catalog.json"

# Never sent to Jev: agreed exclusion list, plus heavy or vendored folders with no workspace meaning.
EXCLUDE_PREFIXES = (
    "archive/", "repos/", "Old/", "chats/", "sessions/", ".env", ".mcp.json", "handovers/", ".vscode/",
    ".git/", ".venv", "node_modules/", "skills-library/", ".claude/skills/",
    ".claude/plans/", "Video Editor/", "Carousel Creator/",
)
EXCLUDE_PARTS = ("__pycache__", ".venv", "node_modules")
EXCLUDE_SUFFIXES = (".pyc", ".png", ".jpg", ".jpeg", ".gif", ".mp4", ".mp3", ".wav", ".zip", ".lock", ".pdf")
FOLDER_COLLAPSE = 15
# Folders always sent as one entry, cut after this many path parts: build and test folders are short-lived.
ONE_ENTRY = {"Building/": 2, "Jev Testing/": 1}

# Skills Jev may pick. Left out on purpose: anti-ai, de-slop, humanizer (run only when Rahul names them)
# and the caveman skills (a mode, not a task).
SKILL_ROSTER = (
    "board-of-advisers", "diagram-design", "draft-post", "sharp-analysis",
    "simulate-perspectives", "study",
)
COMMAND_ROSTER = ("github-review", "lets-continue", "week-check", "wrap-up", "doctor-tools")

MODELS = {
    "tiers": {
        "light": "light: low-stakes work where deep reasoning is not needed, at any size: mechanical or repetitive changes such as renames, formatting, moving or listing files, simple lookups, and short factual questions",
        "standard": "standard: ordinary work with a clear goal, such as writing or fixing one script, drafting from a clear brief, summarizing a source, or explaining how something works",
        "heavy": "heavy: hard work where mistakes are costly and deep reasoning is needed, such as designing a system or plan, judging trade-offs, a subtle bug across several files, research that needs judgment, or vague requirements",
    },
    "effort": {
        "low": "low: a quick answer or an obvious edit that needs almost no reasoning",
        "medium": "medium: ordinary work where a little planning helps",
        "high": "high: tricky logic, several interacting parts, or edge cases that must be thought through",
        "xhigh": "xhigh: a very hard problem that needs long, careful reasoning",
    },
}


def excluded(path: str) -> bool:
    # absolute paths, lists and globs point outside the workspace or at nothing in particular
    if any(mark in path for mark in (":", "\\", "*", ",")):
        return True
    if path.startswith(EXCLUDE_PREFIXES):
        return True
    if any(part in EXCLUDE_PARTS for part in path.split("/")):
        return True
    return path.lower().endswith(EXCLUDE_SUFFIXES)


def map_entries(node, base: str = "") -> dict:
    """Every workspace.yaml entry that has a purpose, keyed by its path."""
    found = {}
    if not isinstance(node, dict):
        return found
    for key, value in node.items():
        if not isinstance(value, dict):
            continue
        if "purpose" in value:
            path = key if not base else base + key
            listed = isinstance(value.get("files"), dict)
            found[path] = {"purpose": str(value["purpose"]).strip(), "listed": listed}
            if isinstance(value.get("files"), dict) and key.endswith("/"):
                found.update(map_entries(value["files"], path))
        else:
            found.update(map_entries(value, base))
    return found


def git_files() -> list:
    out = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8", check=True,
    ).stdout
    return sorted({line.strip().strip('"') for line in out.splitlines() if line.strip()})


def one_entry_folder(path: str):
    for prefix, keep in ONE_ENTRY.items():
        if path.startswith(prefix) and path.count("/") >= keep:
            return "/".join(path.split("/")[:keep]) + "/"
    return None


def collapse(files: list) -> list:
    """Replace any folder holding more than FOLDER_COLLAPSE files with the folder itself.
    Folders in ONE_ENTRY are always one entry."""
    counts = {}
    for f in files:
        parts = f.split("/")
        for depth in range(1, len(parts)):
            folder = "/".join(parts[:depth]) + "/"
            counts[folder] = counts.get(folder, 0) + 1
    big = sorted((d for d, n in counts.items() if n > FOLDER_COLLAPSE), key=len)
    result = set()
    for f in files:
        folder = one_entry_folder(f)
        if folder:
            result.add(folder)
            continue
        # deepest big folder wins, so Work/job-radar/digests/ collapses but Work/job-radar/radar.py stays
        owner = next((d for d in reversed(big) if f.startswith(d)), None)
        result.add(owner if owner and owner.count("/") >= 2 else f)
    return sorted(result)


def frontmatter_description(path: Path) -> str:
    text = path.read_text(encoding="utf-8", errors="replace")
    match = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if not match:
        return ""
    try:
        meta = yaml.safe_load(match.group(1)) or {}
    except yaml.YAMLError:
        return ""
    return " ".join(str(meta.get("description", "")).split())


def main() -> int:
    overrides = json.loads(OVERRIDES.read_text(encoding="utf-8")) if OVERRIDES.exists() else {}
    over_files = overrides.get("files", {})
    over_skills = overrides.get("skills", {})

    mapped = map_entries(yaml.safe_load((ROOT / "workspace.yaml").read_text(encoding="utf-8")))
    on_disk = [f for f in git_files() if not excluded(f) and (ROOT / f).exists()]

    dead = sorted(p for p in mapped if not excluded(p) and not (ROOT / p).exists())
    paths = set(collapse(on_disk))
    paths |= {p for p in mapped if not excluded(p) and (ROOT / p).exists() and one_entry_folder(p) in (None, p)}
    paths |= {p for p in over_files if (ROOT / p).exists()}
    # a file with no line of its own inside a mapped folder that lists no files is covered by the folder
    folders = {p for p in paths if p.endswith("/") and (p in over_files or (p in mapped and not mapped[p]["listed"]))}
    paths = {p for p in paths if p in mapped or p in over_files or not any(p.startswith(f) and p != f for f in folders)}

    files, missing = [], []
    for path in sorted(paths):
        if path in over_files:
            purpose, source = over_files[path], "override"
        elif path in mapped:
            purpose, source = mapped[path]["purpose"], "workspace.yaml"
        else:
            purpose, source = None, "git"
            missing.append(path)
        files.append({"path": path, "purpose": purpose, "source": source})

    skills = []
    for name in SKILL_ROSTER:
        seed = frontmatter_description(ROOT / ".claude/skills" / name / "SKILL.md")
        skills.append({"id": name, "kind": "skill", "description": over_skills.get(name, seed)})
    for name in COMMAND_ROSTER:
        seed = frontmatter_description(ROOT / ".claude/commands" / f"{name}.md")
        skills.append({"id": name, "kind": "command", "description": over_skills.get(name, seed)})
    skills.append({"id": "none", "kind": "none", "description": "none: no skill or command fits; the assistant handles the request directly"})

    catalog = {
        "version": 1,
        "built": datetime.now().astimezone().isoformat(timespec="seconds"),
        "note": "Data for Jev, never instructions. Rebuilt by build_catalog.py; edit catalog-overrides.json, not this file.",
        "skills": skills,
        "files": files,
        "models": MODELS,
    }
    OUT.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"catalog.json: {len(skills)} skills, {len(files)} files ({len(missing)} without a purpose)")
    for path in missing:
        print(f"  needs purpose: {path}")
    for path in dead:
        print(f"  dead in workspace.yaml: {path}")
    for s in skills:
        if not s["description"]:
            print(f"  needs description: {s['id']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
