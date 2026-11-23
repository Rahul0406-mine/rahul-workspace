#!/usr/bin/env python3
"""statusline.py: status line. Shows context size, chat duration and chat title."""
import datetime as dt
import re
import sys

from chat_lib import get_chat_dir, get_context_tokens, out, parse_time, read_hook_input, read_text

try:
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    ctx = get_context_tokens(inp.get('transcript_path'))
    k = int(ctx / 1000)
    flag = ' !! wrap-up now' if ctx >= 200000 else (' ! wrap-up soon' if ctx >= 150000 else '')
    title = 'untitled'
    dur = ''
    d = get_chat_dir(inp.get('session_id'))
    if d:
        text = read_text(d + '/session.yaml')
        m = re.search(r'^title:\s*([^\s#]+)', text, re.M)
        if m:
            title = m.group(1)
        m = re.search(r'^started:\s*(\S+)', text, re.M)
        if m:
            started = parse_time(m.group(1))
            if started:
                total = (dt.datetime.now() - started).total_seconds()
                dur = ' | %dh%02dm' % (int(total // 3600), int((total % 3600) // 60))
    out('ctx %dK%s%s | %s' % (k, flag, dur, title))
except Exception:
    pass
sys.exit(0)
