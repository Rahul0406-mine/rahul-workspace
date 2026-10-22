"""Read-only check: find path references in instruction and registry files
and test whether each path exists. Writes references-check.yaml next to this script.
Always exits with code 0 (it is a report, not a gate)."""

import argparse
import os
import re
import sys
from datetime import datetime

KNOWN_EXTENSIONS = (".md", ".yaml", ".yml", ".json", ".jsonl", ".py", ".ps1",
                    ".mjs", ".js", ".html", ".txt", ".csv", ".ahk")
YAML_KEYS = ("path", "file", "live_path", "location")
CLOSED_PARTS = ("archive", "repos", "conversations")
DIAGRAM_DIR = ".claude/skills/diagram-design/"
DIAGRAM_KEEP = ".claude/skills/diagram-design/SKILL.md"

BACKTICK_RE = re.compile(r"(?<!`)`([^`\n]+)`(?!`)")
LINK_RE = re.compile(r"\[[^\]\n]*\]\(([^)\n]+)\)")
YAML_KEY_RE = re.compile(r"^(\s*)(?:-\s+)?(" + "|".join(YAML_KEYS) + r")\s*:\s*(.*)$")
YAML_ITEM_RE = re.compile(r"^(\s*)-\s+(.*)$")
DRIVE_RE = re.compile(r"^[A-Za-z]:[\\/]")
SLASH_COMMAND_RE = re.compile(r"^/[a-z][a-z0-9-]*(:[a-z0-9-]+)?(\s.*)?$")


def is_closed(rel):
    """True for paths the scan must never enter."""
    low = rel.replace("\\", "/").lower()
    if "obsidian" in low:
        return True
    return any(part in CLOSED_PARTS for part in low.split("/"))


def is_slash_command(text):
    """True for a command such as /wrap-up or /orchestrate on, which is not a path."""
    return bool(SLASH_COMMAND_RE.match(text))


def collect_files(root):
    files = []
    for name in ("CLAUDE.md", "HANDOFF.md", "workspace.yaml"):
        if os.path.isfile(os.path.join(root, name)):
            files.append(name)
    claude_dir = os.path.join(root, ".claude")
    for folder, dirs, names in os.walk(claude_dir):
        rel_folder = os.path.relpath(folder, root).replace("\\", "/")
        dirs[:] = [d for d in dirs if not is_closed(rel_folder + "/" + d)]
        for name in names:
            if not name.lower().endswith((".md", ".yaml", ".yml", ".json")):
                continue
            rel = rel_folder + "/" + name
            if is_closed(rel):
                continue
            if rel.startswith(DIAGRAM_DIR) and rel != DIAGRAM_KEEP:
                continue
            files.append(rel)
    return sorted(files)


def clean(text):
    """Strip quotes, trailing punctuation and a trailing line number."""
    text = text.strip().strip("\"'").strip()
    text = text.rstrip(".,;:").strip()
    text = re.sub(r":\d+$", "", text)
    text = text.strip("\"'").strip()
    return text


def looks_like_path(text):
    if not text:
        return False
    if text.lower().startswith("http"):
        return False
    if re.search(r"\s-", text):
        return False
    if re.search(r"[*<>{}$]", text):
        return False
    if "/" in text or "\\" in text:
        return True
    return text.lower().endswith(KNOWN_EXTENSIONS)


def extract(rel, text):
    """Return a list of (line number, cleaned reference) for one file."""
    found = set()
    lines = text.splitlines()
    is_yaml = rel.lower().endswith((".yaml", ".yml"))

    for number, line in enumerate(lines, 1):
        for match in BACKTICK_RE.finditer(line):
            ref = clean(match.group(1))
            if looks_like_path(ref):
                found.add((number, ref))
        for match in LINK_RE.finditer(line):
            target = match.group(1).strip().split()[0] if match.group(1).strip() else ""
            if not target or target.startswith("#") or target.lower().startswith(("http", "mailto:")):
                continue
            target = target.split("#")[0]
            ref = clean(target)
            if ref:
                found.add((number, ref))

    if is_yaml:
        index = 0
        while index < len(lines):
            key_match = YAML_KEY_RE.match(lines[index])
            if not key_match:
                index += 1
                continue
            indent = len(key_match.group(1))
            value = key_match.group(3).split(" #")[0].strip()
            if value:
                ref = clean(value)
                if looks_like_path(ref):
                    found.add((index + 1, ref))
            else:
                follow = index + 1
                while follow < len(lines):
                    item = YAML_ITEM_RE.match(lines[follow])
                    if lines[follow].strip() == "":
                        follow += 1
                        continue
                    if not item or len(item.group(1)) < indent:
                        break
                    if len(item.group(1)) == indent and YAML_KEY_RE.match(lines[follow]):
                        break
                    ref = clean(item.group(2).split(" #")[0])
                    if looks_like_path(ref):
                        found.add((follow + 1, ref))
                    follow += 1
            index += 1
    return sorted(found)


def exists(ref, root, file_rel):
    """Test the reference against the allowed bases, in order."""
    home = os.path.expanduser("~")
    if ref.startswith("~"):
        tries = [os.path.join(home, ref[1:].lstrip("/\\"))]
    elif DRIVE_RE.match(ref):
        tries = [ref]
    else:
        bare = ref.lstrip("/\\")
        file_folder = os.path.dirname(os.path.join(root, file_rel))
        tries = [os.path.join(root, bare),
                 os.path.join(file_folder, bare),
                 os.path.join(root, ".claude", bare)]
    for candidate in tries:
        try:
            if os.path.exists(candidate):
                return True
        except (OSError, ValueError):
            continue
    return False


def quote(text):
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    script_folder = os.path.dirname(os.path.abspath(__file__))
    default_root = os.path.dirname(os.path.dirname(script_folder))
    parser = argparse.ArgumentParser(description="Check path references in workspace files.")
    parser.add_argument("--root", default=default_root, help="workspace root folder")
    args = parser.parse_args()
    root = os.path.abspath(args.root)

    files = collect_files(root)
    references_found = 0
    unique = set()
    missing = {}
    slash_commands = {}
    found_by_file = {}

    for rel in files:
        try:
            with open(os.path.join(root, rel), "r", encoding="utf-8", errors="replace") as handle:
                text = handle.read()
        except OSError:
            continue
        found_by_file[rel] = 0
        for number, ref in extract(rel, text):
            references_found += 1
            unique.add(ref)
            if is_slash_command(ref):
                slash_commands.setdefault(ref, []).append(rel + ":" + str(number))
            elif exists(ref, root, rel):
                found_by_file[rel] += 1
            else:
                missing.setdefault(ref, []).append(rel + ":" + str(number))

    scan_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    out = []
    out.append("# Path reference check for the workspace restructure plan. Scanned " + scan_time + ".")
    out.append("summary:")
    out.append("  files_scanned: " + str(len(files)))
    out.append("  references_found: " + str(references_found))
    out.append("  unique_references: " + str(len(unique)))
    out.append("  missing_count: " + str(len(missing)))
    out.append("  slash_commands_skipped: " + str(len(slash_commands)))
    for key, group in (("missing", missing), ("slash_commands", slash_commands)):
        out.append(key + ":")
        if not group:
            out[-1] = key + ": []"
        for ref in sorted(group):
            out.append("  - reference: " + quote(ref))
            out.append("    found_in:")
            for place in group[ref]:
                out.append("      - " + quote(place))
    out.append("found_count_by_file:")
    for rel in sorted(found_by_file):
        out.append("  " + quote(rel) + ": " + str(found_by_file[rel]))

    out_path = os.path.join(script_folder, "references-check.yaml")
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(out) + "\n")

    print("files_scanned: " + str(len(files)))
    print("references_found: " + str(references_found))
    print("unique_references: " + str(len(unique)))
    print("missing_count: " + str(len(missing)))
    print("output: " + out_path)
    return 0


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("check-references failed: " + str(error))
    sys.exit(0)
