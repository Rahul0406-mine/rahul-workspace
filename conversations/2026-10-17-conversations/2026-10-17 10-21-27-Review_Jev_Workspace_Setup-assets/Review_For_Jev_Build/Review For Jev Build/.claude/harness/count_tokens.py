"""Count tokens for one contract from the Claude Code session record.

Usage:
  python -I .claude/harness/count_tokens.py <session-id> <from-iso> <to-iso>

Prints JSON in the shape of output.schema.json "tokens". Each assistant message is
counted once (one message can span several lines in the record).
"""
import json
import pathlib
import sys
from datetime import datetime

PROJECTS = pathlib.Path.home() / ".claude" / "projects"


def parse(ts):
    return datetime.fromisoformat(ts.replace("Z", "+00:00"))


def session_file(session_id):
    hits = list(PROJECTS.glob(f"*/{session_id}.jsonl"))
    if not hits:
        raise FileNotFoundError(f"no session record for {session_id} under {PROJECTS}")
    return hits[0]


def count(session_id, start, end):
    start, end = parse(start), parse(end)
    seen = set()
    t = {"input": 0, "output": 0, "cache_write": 0, "cache_read": 0, "messages": 0}
    for line in session_file(session_id).read_text(encoding="utf-8").splitlines():
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        msg = row.get("message") or {}
        usage, mid, ts = msg.get("usage"), msg.get("id"), row.get("timestamp")
        if not usage or not ts or mid in seen or not (start <= parse(ts) <= end):
            continue
        seen.add(mid)
        t["input"] += usage.get("input_tokens", 0)
        t["output"] += usage.get("output_tokens", 0)
        t["cache_write"] += usage.get("cache_creation_input_tokens", 0)
        t["cache_read"] += usage.get("cache_read_input_tokens", 0)
        t["messages"] += 1
    t["total"] = t["input"] + t["output"] + t["cache_write"] + t["cache_read"]
    return t


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    print(json.dumps(count(*sys.argv[1:]), indent=2))
