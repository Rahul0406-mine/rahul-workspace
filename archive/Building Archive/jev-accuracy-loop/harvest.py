"""Collect Rahul's typed prompts as candidate test cases for the Jev accuracy loop.

Sources: Claude Code transcripts for this workspace, ~/.jev-rules.log and ~/.jev-claude.log.
Prompts already in cases/tuning.json, cases/held-out.json or cases/rejected.json are skipped.
Writes cases/candidates.json (newest first) for Claude to label and Rahul to check.

Usage: python -I harvest.py [--since 2026-10-01] [--min-chars 12]
"""
import argparse
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = HERE / "cases"
HOME = Path.home()
TRANSCRIPTS = HOME / ".claude" / "projects" / "E--Workspace"
LOGS = [HOME / ".jev-rules.log", HOME / ".jev-claude.log"]

SKIP_START = ("<", "[Request interrupted", "Caveat:", "A session-scoped", "This session is being continued")
ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
LOG_PROMPT = re.compile(r'^(\S+) .*?prompt="(.*)"\s*$')


def norm(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def text_of(content):
    if isinstance(content, str):
        return content
    parts = [c.get("text", "") for c in content if isinstance(c, dict) and c.get("type") == "text"]
    return "\n".join(parts) if parts else None


def from_transcripts(since):
    for path in sorted(TRANSCRIPTS.glob("*.jsonl")):
        for line in path.open(encoding="utf8", errors="replace"):
            try:
                row = json.loads(line)
            except json.JSONDecodeError:
                continue
            if row.get("type") != "user" or row.get("isMeta") or row.get("isCompactSummary"):
                continue
            text = text_of(row.get("message", {}).get("content", ""))
            if not text:
                continue
            when = row.get("timestamp", "")
            if since and when[:10] < since:
                continue
            args = ARGS.search(text)
            if args:  # a slash command: its typed arguments are a prompt
                text = args.group(1)
            elif text.lstrip().startswith(SKIP_START):
                continue
            yield {"prompt": text.strip(), "when": when, "source": f"transcript {path.stem[:8]}"}


def from_logs(since):
    for path in LOGS:
        if not path.exists():
            continue
        for line in path.open(encoding="utf8", errors="replace"):
            m = LOG_PROMPT.match(line)
            if m and (not since or m.group(1)[:10] >= since):
                yield {"prompt": m.group(2).replace('\\"', '"'), "when": m.group(1), "source": path.name}


def known():
    seen = set()
    for name in ("tuning.json", "held-out.json", "rejected.json"):
        p = CASES / name
        if p.exists():
            seen |= {norm(c["prompt"]) for c in json.loads(p.read_text(encoding="utf8"))["cases"]}
    return seen


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since", default="")
    ap.add_argument("--min-chars", type=int, default=12)
    a = ap.parse_args()
    seen, out = known(), {}
    for item in [*from_transcripts(a.since), *from_logs(a.since)]:
        key = norm(item["prompt"])
        if len(key) < a.min_chars or key in seen or key in out:
            continue
        out[key] = item
    rows = sorted(out.values(), key=lambda r: r["when"], reverse=True)
    CASES.mkdir(exist_ok=True)
    (CASES / "candidates.json").write_text(json.dumps({"count": len(rows), "candidates": rows}, indent=1, ensure_ascii=False), encoding="utf8")
    print(f"{len(rows)} new candidate prompts -> {CASES / 'candidates.json'}")


if __name__ == "__main__":
    main()
