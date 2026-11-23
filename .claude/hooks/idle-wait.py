#!/usr/bin/env python3
"""idle-wait.py: started by idle-arm.py in the background, one per chat.

Sleeps until the deadline in the chat's idle-timer.json (re-read every few minutes, since each reply moves it), then
runs /wrap-up headless on a fork of the chat, so the chat's own history is not touched.
Limits: 2 dollar cap, 15 minute timeout. "done" is written only when the run succeeds.
Skipped when the chat was already wrapped after its last change. The run holds the records lock (chat_lib.py) from
start to end, so it never writes HANDOFF or the records at the same time as another chat.

Usage: python3 idle-wait.py --session-id <id> [--now]
--now: no waiting (used by sweep-wrap.py for a chat that is already idle). An armed timer is stopped first. When the
chat has no session log (a Codex chat), the run is a fresh headless /wrap-up from the folder files.
"""
import argparse
import datetime as dt
import json
import math
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

from chat_lib import (WORKSPACE, claude_projects_dir, stop_idle_waiter, add_json_line, enter_idle_lock, enter_records_lock, exit_records_lock, get_chat_dir,
                      get_chat_info, get_records_lock_holder, parse_time, read_json_file, test_chat_wrapped, to_json,
                      write_text)

ap = argparse.ArgumentParser()
ap.add_argument('--session-id', default='')
ap.add_argument('--now', action='store_true')
args = ap.parse_args()
session_id = args.session_id
if not session_id:
    sys.exit(0)

BUDGET_USD = '2'
timeout_sec = int(os.environ.get('IDLE_WRAPUP_TIMEOUT_SECONDS') or 900)
claude_exe = os.environ.get('IDLE_WRAPUP_CLAUDE') or 'claude'

# Give idle-arm.py time to record this process id in the timer.
if not args.now:
    time.sleep(3)

timer = None
d = None
if args.now:
    d = get_chat_dir(session_id)
    if not d:
        sys.exit(0)
    stop_idle_waiter(d)
    timer = Path(d) / 'idle-timer.json'
while not args.now:
    # Found by session id every time, so a renamed folder is still found.
    d = get_chat_dir(session_id)
    if not d:
        sys.exit(0)
    timer = Path(d) / 'idle-timer.json'
    t = read_json_file(timer)
    if not isinstance(t, dict) or int(t.get('waiter_pid') or 0) != os.getpid():
        sys.exit(0)
    deadline = parse_time(t.get('deadline'))
    left = (deadline - dt.datetime.now()).total_seconds() if deadline else 0
    if left <= 0:
        break
    time.sleep(math.ceil(min(left, 300)))

info = get_chat_info(d, None)
if test_chat_wrapped(info):
    try:
        timer.unlink()
    except Exception:
        pass
    sys.exit(0)

if not enter_idle_lock(d):
    sys.exit(0)
try:
    timer.unlink()
except Exception:
    pass

rel = '.machine/chats/%s/' % os.path.basename(d)
log = Path(d) / 'idle-wrap-up.log'
entry = {'started': dt.datetime.now(dt.timezone.utc).isoformat(), 'finished': None, 'ok': False, 'reason': None,
         'result': None, 'cost_usd': None, 'folder': rel}

try:
    until = time.time() + 300
    while not enter_records_lock(session_id):
        if time.time() >= until:
            holder = get_records_lock_holder() or {}
            raise RuntimeError('records lock busy for 5 minutes (%s)' % holder.get('chat'))
        time.sleep(10)
    env = dict(os.environ, IDLE_WRAPUP_RUNNING='1', IDLE_WRAPUP_SESSION=session_id)
    has_log = (claude_projects_dir() / (session_id + '.jsonl')).exists()
    base = [claude_exe, '-p', '--resume', session_id, '/wrap-up idle ' + rel, '--fork-session'] if has_log \
        else [claude_exe, '-p', '/wrap-up idle ' + rel]
    cmd = base + ['--no-session-persistence', '--max-budget-usd', BUDGET_USD, '--output-format', 'json', '--permission-mode', 'acceptEdits',
           '--allowedTools', 'Read', 'Edit', 'Write', 'Glob', 'Grep', 'Bash(python3 .machine/scripts/records.py:*)']
    proc = subprocess.Popen(cmd, cwd=str(WORKSPACE), env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, start_new_session=True, text=True, encoding='utf-8', errors='replace')
    try:
        stdout, stderr = proc.communicate(timeout=timeout_sec)
    except subprocess.TimeoutExpired:
        try:
            os.killpg(proc.pid, signal.SIGKILL)
        except Exception:
            proc.kill()
        proc.communicate()
        entry['reason'] = 'timeout after %d seconds' % timeout_sec
    else:
        r = None
        try:
            r = json.loads(stdout)
        except Exception:
            r = None
        if isinstance(r, dict):
            entry['result'] = r.get('result')
            entry['cost_usd'] = r.get('total_cost_usd')
        if proc.returncode != 0:
            entry['reason'] = 'exit code %d' % proc.returncode + (', %s' % r['subtype'] if isinstance(r, dict) and r.get('subtype') else '')
        elif not isinstance(r, dict):
            entry['reason'] = 'output was not JSON'
            entry['result'] = ((stdout or '') + ' ' + (stderr or '')).strip()
        elif r.get('is_error') or r.get('subtype') != 'success':
            entry['reason'] = 'run reported an error (%s)' % r.get('subtype')
        else:
            entry['ok'] = True
except Exception as e:
    entry['reason'] = str(e)
finally:
    entry['finished'] = dt.datetime.now(dt.timezone.utc).isoformat()
    add_json_line(log, entry)
    try:
        (Path(d) / 'idle-wrap-up.lock').unlink()  # before the transcript save, which may rename the folder
    except Exception:
        pass
    if entry['ok']:
        write_text(Path(d) / 'idle-wrap-up.done', to_json({'time': entry['finished']}))
        save = WORKSPACE / '.machine' / 'scripts' / 'save-conversation.py'
        if save.exists():
            subprocess.run([sys.executable, str(save), '--session-id', session_id, '--quiet'], stdout=subprocess.DEVNULL,
                           stderr=subprocess.DEVNULL, check=False)
    else:
        write_text(Path(d) / 'idle-wrap-up.failed', to_json({'time': entry['finished'], 'reason': entry['reason']}))
    exit_records_lock(session_id)
    try:
        (Path(d) / 'idle-wrap-up.lock').unlink()
    except Exception:
        pass
