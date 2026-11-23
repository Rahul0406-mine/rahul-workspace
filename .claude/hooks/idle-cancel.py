#!/usr/bin/env python3
"""idle-cancel.py: UserPromptSubmit and SessionEnd hook.

Ends this chat's idle waiter and deletes its timer, so no wrap-up runs on a chat Rahul is using, has closed or has
cleared. On a prompt it also tells Claude what the idle wrap-up did while Rahul was away.
"""
import sys
from pathlib import Path

from chat_lib import (get_chat_dir, is_headless, out, read_hook_input, read_json_file, stop_idle_waiter,
                      test_idle_lock_stale, text_of)

try:
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    if not inp or not inp.get('session_id'):
        sys.exit(0)
    d = get_chat_dir(inp['session_id'])
    if not d:
        sys.exit(0)

    stop_idle_waiter(d)
    if inp.get('hook_event_name') != 'UserPromptSubmit':
        sys.exit(0)

    lock = Path(d) / 'idle-wrap-up.lock'
    done = Path(d) / 'idle-wrap-up.done'
    failed = Path(d) / 'idle-wrap-up.failed'
    if lock.exists() and not test_idle_lock_stale(lock):
        out('[idle-wrap-up] This chat was idle and is being wrapped up right now. Tell Rahul to wait a minute before going on.')
    elif failed.exists():
        f = read_json_file(failed)
        failed.unlink()
        reason = text_of(f.get('reason')) if isinstance(f, dict) else ''
        out('[idle-wrap-up] The automatic wrap-up FAILED while Rahul was away (%s). Nothing is confirmed saved. Tell Rahul, and run '
            '/wrap-up before /clear.' % reason)
    elif done.exists():
        done.unlink()
        out('[idle-wrap-up] This chat was wrapped up automatically after being idle (see idle-wrap-up.log in the chat folder). Tell '
            'Rahul it is safe to /clear (new task) or /compact (same task); continuing here re-sends the whole chat.')
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
