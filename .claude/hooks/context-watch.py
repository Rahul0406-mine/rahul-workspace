#!/usr/bin/env python3
"""context-watch.py: Stop and UserPromptSubmit hook.

Measures this chat's context size. From 150K: warns Rahul (Stop) and tells Claude (UserPromptSubmit)
to hand heavy work to subagents and continue, not to stop. Warns again every 25K above the threshold, and at 200K.
With orchestrate on in this chat's folder, the threshold is orchestrator_tokens and the 200K step is dropped.
"""
import math
import sys
from pathlib import Path

from chat_lib import (get_chat_dir, get_context_tokens, get_orchestrate_config, out, out_json, read_hook_input,
                      read_text, write_text)

WARN = 150000
HARD = 200000
STEP = 25000

try:
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    chat_dir = get_chat_dir(inp.get('session_id'))
    cfg = get_orchestrate_config(chat_dir) if chat_dir else None
    orchestrating = bool(cfg and cfg['on'])
    warn = int(cfg['orchestrator_tokens']) if orchestrating else WARN
    ctx = get_context_tokens(inp.get('transcript_path'))
    if ctx < warn:
        sys.exit(0)
    k = int(ctx / 1000)
    if orchestrating:
        cap = int(warn / 1000)
        msg = ('Context %dK (orchestrator cap %dK). Finish the current step, run /wrap-up, then start the successor orchestrator '
               'session (successor in .claude/orchestration.yaml).' % (k, cap))
    elif ctx >= HARD:
        msg = ('Context %dK (over 200K). Every reply now re-sends %dK tokens. Do not stop: hand heavy reading and writing to '
               'subagents and continue the task.' % (k, k))
    else:
        msg = 'Context %dK (over 150K). Do not stop: hand heavy parts to subagents and continue the task.' % k

    if inp.get('hook_event_name') == 'Stop':
        # Show Rahul once per 25K band, so it does not repeat after every reply.
        band = int(math.floor((ctx - (warn if orchestrating else 0)) / STEP))
        # Orchestrated chats keep their own level, so a level saved before orchestration does not hide the orchestrator warning.
        mark_name = 'context-warned-orchestrator.txt' if orchestrating else 'context-warned.txt'
        mark = Path(chat_dir) / mark_name if chat_dir else None
        last = -1
        if mark and mark.exists():
            try:
                last = int(read_text(mark).strip())
            except ValueError:
                last = -1
        if band > last:
            if mark:
                write_text(mark, str(band))
            out_json({'systemMessage': msg})
    else:
        # UserPromptSubmit: plain text is added to Claude's context.
        out('[context-watch] %s' % (msg + ' Tell Rahul before starting new work.' if orchestrating else msg))
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
