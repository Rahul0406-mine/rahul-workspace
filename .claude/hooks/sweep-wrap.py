#!/usr/bin/env python3
"""sweep-wrap.py: wraps the chats that did work, never wrapped up and have been idle 50 minutes or more.

Started in the background by chat-start.py (new chat) and by /lets-continue. One runner at a time (.machine/chats/.sweep-wrap.lock).
It runs idle-wait.py --now for each chat, one after another, because every wrap holds the records lock.
A chat that is open and active (changed in the last 50 minutes), has running workers, is already being wrapped, or whose
last wrap failed and has had no new activity is skipped. Nothing is asked and nothing is printed.

Usage: python3 sweep-wrap.py [--session-id <this chat, never wrapped>] [--minutes 50] [--list]
--list prints the chats it would wrap and exits.
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

from chat_lib import (CHATS_DIR, HOOKS_DIR, _create_exclusive, claude_projects_dir, get_all_chats, get_auto_wrap_chats,
                      is_headless, now_iso, process_alive, read_json_file, to_json)

ap = argparse.ArgumentParser()
ap.add_argument('--session-id', default='')
ap.add_argument('--minutes', type=int, default=50)
ap.add_argument('--list', action='store_true')
args = ap.parse_args()

if is_headless():
    sys.exit(0)

chats = get_all_chats(claude_projects_dir())
todo = get_auto_wrap_chats(chats, args.session_id or None, args.minutes)
if args.list:
    for c in todo:
        print(c.name, c.id)
    sys.exit(0)
if not todo:
    sys.exit(0)

lock = CHATS_DIR / '.sweep-wrap.lock'
try:
    _create_exclusive(lock, to_json({'pid': os.getpid(), 'time': now_iso()}).encode('utf-8'))
except FileExistsError:
    held = read_json_file(lock) or {}
    if process_alive(int(held.get('pid') or 0)):
        sys.exit(0)  # another runner is working
    try:
        lock.unlink()
        _create_exclusive(lock, to_json({'pid': os.getpid(), 'time': now_iso()}).encode('utf-8'))
    except Exception:
        sys.exit(0)
try:
    for c in todo:
        if not c.id:
            continue
        subprocess.run([sys.executable, str(HOOKS_DIR / 'idle-wait.py'), '--session-id', c.id, '--now'],
                       stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
finally:
    try:
        lock.unlink()
    except Exception:
        pass
