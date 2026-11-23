#!/usr/bin/env python3
"""idle-arm.py: Stop hook. After each reply, sets this chat's idle deadline (default 50 minutes, set
IDLE_WRAPUP_MINUTES to change). If the chat is still idle at the deadline, idle-wait.py runs /wrap-up.
One waiting process per chat: a live waiter only gets its deadline moved.
idle-cancel.py ends the waiter when Rahul sends a prompt or the session ends.
Why: the prompt cache lasts one hour; wrapping up before it expires is cheap.
No idle wrap-up while workers run; the next reply after they finish arms it again.
"""
import datetime as dt
import os
import subprocess
import sys
from pathlib import Path

from chat_lib import (HOOKS_DIR, get_active_agents, get_chat_dir, get_idle_waiter, is_headless, read_hook_input,
                      read_json_file, stop_idle_waiter, to_json, write_text)

try:
    # The headless wrap-up run fires this hook too; never arm from it.
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    if not inp or not inp.get('session_id'):
        sys.exit(0)
    sid = str(inp['session_id'])
    d = get_chat_dir(sid)
    if not d:
        sys.exit(0)

    if get_active_agents(d):
        stop_idle_waiter(d)
        sys.exit(0)

    minutes = float(os.environ.get('IDLE_WRAPUP_MINUTES') or 50)
    deadline = (dt.datetime.now().astimezone() + dt.timedelta(minutes=minutes)).isoformat()
    timer = Path(d) / 'idle-timer.json'

    t = read_json_file(timer)
    if isinstance(t, dict) and t.get('session_id') == sid and get_idle_waiter(t.get('waiter_pid')):
        write_text(timer, to_json({'session_id': sid, 'deadline': deadline, 'waiter_pid': int(t['waiter_pid'])}))
        sys.exit(0)

    wait = HOOKS_DIR / 'idle-wait.py'
    p = subprocess.Popen([sys.executable, str(wait), '--session-id', sid], stdin=subprocess.DEVNULL,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True, close_fds=True)
    write_text(timer, to_json({'session_id': sid, 'deadline': deadline, 'waiter_pid': p.pid}))
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
