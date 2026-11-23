#!/usr/bin/env python3
"""
<script-name>: <one line, what this script does>.

Script template, v1, 2026-10-09 (S0). Source: old global E:/.claude/scripts/_template.py,
paths cleaned for this workspace. Copy, rename, replace every <...>, delete this paragraph.

Usage:
    .venv-jobtools/Scripts/python.exe -I <path>/<script>.py --input VALUE
    .venv-jobtools/Scripts/python.exe -I <path>/<script>.py --input VALUE --dry-run

Exit codes: 0 pass, 1 error, 2 gate blocked (reasons printed). Pipeline gates rely on these.
"""

import argparse
import json
import sys
from pathlib import Path

# --- Constants --------------------------------------------------------------
# All paths and config at the top. Paths are relative to the workspace root.
# Never point at .machine/archive/, repos/ content or E:/Obsidian. Keys come from .env, never logged.

ROOT = Path(__file__).resolve().parents[<n>]  # <n> = folders up to the workspace root
REQUIRED_PATHS = [
    # ROOT / "Work" / "<area>",
]


# --- Environment check ------------------------------------------------------

def validate_environment():
    """Fail fast with a clear message before doing any work."""
    for path in REQUIRED_PATHS:
        if not path.exists():
            print(f"ERROR: required path not found: {path}", file=sys.stderr)
            sys.exit(1)


# --- Core logic -------------------------------------------------------------

def run(args):
    """Main logic. Always returns a result dict; main() prints it."""
    result = {
        "success": True,
        "message": "Done",
        "written": [],   # paths written
        "skipped": [],   # items skipped, with reason
        "blocked": [],   # gate failures, with reason
    }
    return result


# --- Output -----------------------------------------------------------------

def print_summary(result):
    """Short summary: status, what was written, what was skipped or blocked."""
    status = "BLOCKED" if result["blocked"] else ("OK" if result["success"] else "FAILED")
    print(f"Status:  {status}")
    print(f"Message: {result['message']}")
    for key in ("written", "skipped", "blocked"):
        for item in result[key]:
            print(f"{key}: {item}")


# --- CLI --------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--input", required=True, help="<what it is>")
    parser.add_argument("--dry-run", action="store_true", help="show what would happen, change nothing")
    parser.add_argument("--json", action="store_true", dest="output_json", help="print the result as JSON")
    return parser.parse_args()


def main():
    args = parse_args()
    validate_environment()
    if args.dry_run:
        print("[DRY RUN] No changes will be made.")
    try:
        result = run(args)
    except KeyboardInterrupt:
        print("Interrupted.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    if args.output_json:
        print(json.dumps(result, indent=2))
    else:
        print_summary(result)

    if result["blocked"]:
        sys.exit(2)
    sys.exit(0 if result["success"] else 1)


if __name__ == "__main__":
    main()
