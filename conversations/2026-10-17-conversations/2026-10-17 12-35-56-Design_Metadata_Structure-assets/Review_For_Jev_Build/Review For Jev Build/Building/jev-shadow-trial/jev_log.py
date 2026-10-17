"""Shared log for the Jev shadow trial (DEC-120).

One JSON line per Jev call in ~/.foreman/jev-calls.jsonl. Python half; jevlog.mjs is the Node half
and must write the same format under the same lock.

Commands:
  python jev_log.py verdict <id> <agree|disagree> "<decision>" "<reason>"
  python jev_log.py off | on | status
  python jev_log.py report [days]
"""

from __future__ import annotations

import json
import os
import re
import secrets
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

BASE = Path(os.environ.get("JEV_SHADOW_BASE") or Path.home() / ".foreman")
LOG = BASE / "jev-calls.jsonl"
LOCK = BASE / "jev-calls.lock"
DATA = BASE / "shadow-data"
OFF = DATA / "OFF"
FIELD_CAP = 4000
ROTATE_BYTES = 50 * 1024 * 1024
LOCK_STALE_SECONDS = 10
LOCK_WAIT_SECONDS = 15
ACTING = {"inject", "block", "steer", "halt", "deny_skill", "pick_skill", "pick_subagent", "pick_tier"}

_PATTERNS = [
    re.compile(r"apik[A-Za-z0-9_\-]{20,}"),
    re.compile(r"sk-[A-Za-z0-9_\-]{16,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"(?i)bearer\s+[A-Za-z0-9._\-]{12,}"),
    re.compile(r"(?i)((?:api[_-]?key|access[_-]?token|secret|password|passwd|token)[\"']?\s*[:=]\s*[\"']?)[^\s\"',}]{8,}"),
]


def _secret_values() -> list[str]:
    values = []
    for name, value in os.environ.items():
        if value and len(value) >= 12 and re.search(r"KEY|TOKEN|SECRET|PASSWORD", name, re.I):
            values.append(value)
    return sorted(set(values), key=len, reverse=True)


def redact_text(text: str) -> str:
    for value in _secret_values():
        text = text.replace(value, "[redacted]")
    for pattern in _PATTERNS:
        if pattern.groups:
            text = pattern.sub(lambda m: m.group(1) + "[redacted]", text)
        else:
            text = pattern.sub("[redacted]", text)
    return text


def clean(value, cap: int = FIELD_CAP):
    """Redact secrets and cap every string, recursively."""
    if isinstance(value, str):
        value = redact_text(value)
        if len(value) > cap:
            value = value[:cap] + f" [cut {len(value) - cap} chars]"
        return value
    if isinstance(value, dict):
        return {str(k): clean(v, cap) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean(v, cap) for v in value]
    if value is None or isinstance(value, (bool, int, float)):
        return value
    return clean(str(value), cap)


def new_id() -> str:
    return "j" + datetime.now().strftime("%Y%m%d%H%M%S") + secrets.token_hex(3)


class Lock:
    """Exclusive lock file, shared with jevlog.mjs. Stale after LOCK_STALE_SECONDS."""

    def __init__(self, path: Path = LOCK):
        self.path = path

    def __enter__(self):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        deadline = time.monotonic() + LOCK_WAIT_SECONDS
        while True:
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, f"{os.getpid()} {time.time()}".encode())
                os.close(fd)
                return self
            except FileExistsError:
                try:
                    if time.time() - self.path.stat().st_mtime > LOCK_STALE_SECONDS:
                        self.path.unlink(missing_ok=True)
                        continue
                except OSError:
                    pass
                if time.monotonic() > deadline:
                    raise TimeoutError(f"lock busy: {self.path}")
                time.sleep(0.02)

    def __exit__(self, *exc):
        try:
            self.path.unlink(missing_ok=True)
        except OSError:
            pass


def _rotate() -> None:
    try:
        if LOG.stat().st_size > ROTATE_BYTES:
            LOG.rename(LOG.with_name(f"jev-calls-{datetime.now():%Y%m%d-%H%M%S}.jsonl"))
    except OSError:
        pass


def append(records: list[dict]) -> None:
    """Append records as JSON lines. Never raises: a failed write must not break anything."""
    if not records:
        return
    try:
        lines = "".join(json.dumps(clean(r), ensure_ascii=False) + "\n" for r in records)
        with Lock():
            _rotate()
            with open(LOG, "a", encoding="utf-8") as handle:
                handle.write(lines)
    except Exception as error:  # noqa: BLE001
        _note_error(f"append failed: {error}")


def _note_error(message: str) -> None:
    try:
        DATA.mkdir(parents=True, exist_ok=True)
        with open(DATA / "errors.log", "a", encoding="utf-8") as handle:
            handle.write(f"{datetime.now().isoformat(timespec='seconds')} {message}\n")
    except Exception:  # noqa: BLE001
        pass


def read_all(path: Path = LOG) -> list[dict]:
    rows = []
    try:
        with open(path, encoding="utf-8") as handle:
            for line in handle:
                line = line.strip()
                if line:
                    try:
                        rows.append(json.loads(line))
                    except json.JSONDecodeError:
                        rows.append({"_broken": line[:200]})
    except FileNotFoundError:
        pass
    return rows


def set_verdict(record_id: str, verdict: str, decision: str, reason: str) -> bool:
    if verdict not in {"agree", "disagree"}:
        raise ValueError("verdict must be agree or disagree")
    with Lock():
        with open(LOG, encoding="utf-8") as handle:
            lines = handle.readlines()
        found = False
        for index, line in enumerate(lines):
            if record_id not in line:
                continue
            row = json.loads(line)
            if row.get("id") != record_id:
                continue
            row["claude_verdict"] = verdict
            row["claude_decision"] = clean(decision)
            row["claude_reason"] = clean(reason)
            row["verdict_time"] = datetime.now().isoformat(timespec="seconds")
            lines[index] = json.dumps(row, ensure_ascii=False) + "\n"
            found = True
            break
        if not found:
            return False
        temp = LOG.with_suffix(".tmp")
        with open(temp, "w", encoding="utf-8") as handle:
            handle.writelines(lines)
        for _ in range(50):
            try:
                os.replace(temp, LOG)
                return True
            except PermissionError:
                time.sleep(0.05)
        raise PermissionError("could not replace the log, it is held open")


def report(days: int = 7) -> str:
    since = datetime.now() - timedelta(days=days)
    counts: dict[tuple[str, str], dict[str, int]] = {}
    for row in read_all():
        if "_broken" in row:
            key = ("broken", "-")
        else:
            try:
                when = datetime.fromisoformat(row.get("time", ""))
            except ValueError:
                continue
            if when < since:
                continue
            key = (when.strftime("%Y-%m-%d"), row.get("tool", "?"))
        bucket = counts.setdefault(key, {"calls": 0, "errors": 0, "acting": 0, "judged": 0, "disagree": 0})
        bucket["calls"] += 1
        bucket["errors"] += 1 if row.get("error") else 0
        acting = row.get("would_do") in ACTING
        bucket["acting"] += 1 if acting else 0
        bucket["judged"] += 1 if row.get("claude_verdict") else 0
        bucket["disagree"] += 1 if row.get("claude_verdict") == "disagree" else 0
    out = [f"shadow trial: {'OFF' if OFF.exists() else 'on'}; log {LOG}"]
    out.append("day         tool          calls errors acting judged disagree")
    for (day, tool), b in sorted(counts.items()):
        out.append(f"{day:<11} {tool:<13} {b['calls']:>5} {b['errors']:>6} {b['acting']:>6} {b['judged']:>6} {b['disagree']:>8}")
    if len(out) == 2:
        out.append("no lines in this window")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    command = argv[0]
    if command == "verdict" and len(argv) == 5:
        ok = set_verdict(argv[1], argv[2], argv[3], argv[4])
        print("verdict saved" if ok else f"no line with id {argv[1]}")
        return 0 if ok else 1
    if command == "off":
        DATA.mkdir(parents=True, exist_ok=True)
        OFF.write_text(datetime.now().isoformat(timespec="seconds"), encoding="utf-8")
        print("shadow trial switched off")
        return 0
    if command == "on":
        OFF.unlink(missing_ok=True)
        print("shadow trial switched on")
        return 0
    if command == "status":
        print("off" if OFF.exists() else "on")
        return 0
    if command == "report":
        print(report(int(argv[1]) if len(argv) > 1 else 7))
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
