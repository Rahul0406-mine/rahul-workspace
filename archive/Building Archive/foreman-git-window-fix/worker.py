"""Queue worker for the Jev shadow trial (DEC-120).

Started by enqueue.mjs. Only one runs at a time (worker.pid). Takes queued hook events in order,
hands each to Foreman (foreman_logged.py) and each non-slash prompt to jev-for-all (jfa-shadow.cjs).
Writes nothing back to Claude Code. Exits after IDLE_SECONDS with an empty queue.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

# This worker runs under pythonw.exe, which has no console. Any console program it starts (Foreman runs
# git status and git diff every few seconds) would get a new console, and Windows 11 shows each one as a
# Windows Terminal window that flashes open and shut on Rahul's screen. Every child process started through
# subprocess, including those inside Foreman, gets CREATE_NO_WINDOW so it runs hidden.
if os.name == "nt":
    _NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0x08000000)
    _popen_init = subprocess.Popen.__init__

    def _popen_init_no_window(self, *args, **kwargs):
        kwargs["creationflags"] = (kwargs.get("creationflags") or 0) | _NO_WINDOW
        _popen_init(self, *args, **kwargs)

    subprocess.Popen.__init__ = _popen_init_no_window

import jev_log  # noqa: E402

DATA = jev_log.DATA
QUEUE = DATA / "queue.jsonl"
QUEUE_LOCK = DATA / "queue.lock"
WORKER_PID = DATA / "worker.pid"
IDLE_SECONDS = float(os.environ.get("JEV_SHADOW_IDLE", "120"))
STALE_SECONDS = 60
NODE = os.environ.get("JEV_SHADOW_NODE", "node")
JFA = HERE / "jfa-shadow.cjs"


def take_worker_lock() -> bool:
    DATA.mkdir(parents=True, exist_ok=True)
    for _ in range(2):
        try:
            fd = os.open(WORKER_PID, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.write(fd, str(os.getpid()).encode())
            os.close(fd)
            return True
        except FileExistsError:
            try:
                if time.time() - WORKER_PID.stat().st_mtime > STALE_SECONDS:
                    WORKER_PID.unlink(missing_ok=True)
                    continue
            except OSError:
                pass
            return False
    return False


def heartbeat() -> None:
    try:
        os.utime(WORKER_PID, None)
    except OSError:
        pass


def take_batch() -> list[Path]:
    """Leftover batches from a crashed worker first, then the current queue."""
    batches = sorted(DATA.glob("queue.processing-*.jsonl"))
    if QUEUE.exists() and QUEUE.stat().st_size > 0:
        target = DATA / f"queue.processing-{time.time_ns()}.jsonl"
        with jev_log.Lock(QUEUE_LOCK):
            try:
                QUEUE.rename(target)
                batches.append(target)
            except OSError as error:
                jev_log._note_error(f"queue take failed: {error}")
    return batches


def run_jfa(item: dict) -> None:
    if not JFA.exists():
        return
    try:
        subprocess.run(
            [NODE, str(JFA)],
            input=json.dumps(item),
            text=True,
            encoding="utf-8",
            capture_output=True,
            timeout=90,
            cwd=str(DATA),
            env={**os.environ, "JEV_SHADOW_CHILD": "1"},
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
    except Exception as error:  # noqa: BLE001
        jev_log._note_error(f"jev-for-all run failed: {error}")


def handle(item: dict, foreman) -> list[threading.Thread]:
    payload = item.get("payload") or {}
    threads = []
    event = payload.get("hook_event_name")
    prompt = (payload.get("prompt") or "").strip()
    if event == "UserPromptSubmit" and prompt and not prompt.startswith("/"):
        thread = threading.Thread(target=run_jfa, args=(item,), daemon=True)
        thread.start()
        threads.append(thread)
    if foreman is not None:
        try:
            foreman.handle(item)
        except Exception as error:  # noqa: BLE001
            jev_log._note_error(f"foreman handle failed: {type(error).__name__}: {error}")
    return threads


def main() -> int:
    if os.environ.get("JEV_SHADOW_CHILD") != "1" and "--test" not in sys.argv:
        return 0
    if not take_worker_lock():
        return 0
    try:
        try:
            import foreman_logged
        except Exception as error:  # noqa: BLE001
            jev_log._note_error(f"foreman import failed: {error}")
            foreman_logged = None
        idle_since = time.monotonic()
        pending: list[threading.Thread] = []
        while True:
            heartbeat()
            if jev_log.OFF.exists():
                break
            batches = take_batch()
            if not batches:
                if time.monotonic() - idle_since > IDLE_SECONDS:
                    break
                time.sleep(0.5)
                continue
            for batch in batches:
                with open(batch, encoding="utf-8") as handle_file:
                    for line in handle_file:
                        heartbeat()
                        try:
                            item = json.loads(line)
                        except json.JSONDecodeError:
                            continue
                        pending.extend(handle(item, foreman_logged))
                        pending = [t for t in pending if t.is_alive()]
                batch.unlink(missing_ok=True)
            idle_since = time.monotonic()
        for thread in pending:
            thread.join(timeout=90)
    finally:
        WORKER_PID.unlink(missing_ok=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
