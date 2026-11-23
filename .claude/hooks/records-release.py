#!/usr/bin/env python3
"""records-release.py: Stop hook. Frees the records lock when this chat holds it, so the lock never outlives one reply.

The headless idle run is skipped: idle-wait.py holds and frees its own lock.
"""
import sys

from chat_lib import exit_records_lock, get_hook_session_id, is_headless, read_hook_input

try:
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    sid = get_hook_session_id(inp)
    if sid:
        exit_records_lock(sid)
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
