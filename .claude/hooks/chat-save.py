#!/usr/bin/env python3
"""chat-save.py: PreCompact and SessionEnd hook.

Saves the full transcript into this chat's folder. On SessionEnd also marks the chat closed.
"""
import re
import subprocess
import sys
from pathlib import Path

from chat_lib import WORKSPACE, get_chat_dir, is_headless, read_hook_input, read_text, write_text

try:
    # The automatic idle wrap-up runs on a fork with its own session id; do nothing there.
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    sid = inp.get('session_id') if inp else None
    if not sid:
        sys.exit(0)

    script = WORKSPACE / '.machine' / 'scripts' / 'save-conversation.py'
    cmd = [sys.executable, str(script), '--session-id', str(sid), '--quiet']
    if inp.get('transcript_path'):
        cmd += ['--transcript-path', str(inp['transcript_path'])]
    if script.exists():
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)

    if inp.get('hook_event_name') == 'SessionEnd':
        d = get_chat_dir(sid)
        if d:
            f = Path(d) / 'session.yaml'
            if f.exists():
                write_text(f, re.sub(r'^status:.*$', 'status: closed', read_text(f), flags=re.M))
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
