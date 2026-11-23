#!/usr/bin/env python3
"""log-io.py: PostToolUse hook.

Appends every file read to reads.jsonl and every file write to changes.jsonl in this chat's folder.
Shell commands are logged by their description only, never the full command (it can carry secrets).
A worker's lines also carry agent_id and agent_type; lines from the main session are unchanged.
It is also the backstop for the guard (guard-pre.py), which can stall past its timeout and let a call through.
After a worker write or shell call it runs the same worker and route checks; on a breach it adds a breach row to
hook-events.jsonl and tells the worker. On the next main session call it tells the main session once about every
breach not yet reported. With no breach row the main path never loads guard_lib.py.
"""
import re
import sys
from pathlib import Path

from chat_lib import (add_hook_event, add_json_line, get_chat_dir, is_headless, out_json, read_hook_input, text_of)

try:
    # The automatic idle wrap-up runs on a fork with its own session id; do nothing there.
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    d = get_chat_dir(inp.get('session_id'), create=True)
    if not d:
        sys.exit(0)

    tool = text_of(inp.get('tool_name'))
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    from datetime import datetime
    stamp = datetime.now().strftime('%Y-%m-%dT%H:%M:%S')

    def worker_fields(entry):
        if inp.get('agent_id'):
            entry['agent_id'] = text_of(inp['agent_id'])
            entry['agent_type'] = text_of(inp.get('agent_type'))
        return entry

    def backstop(message):
        out_json({'hookSpecificOutput': {'hookEventName': 'PostToolUse', 'additionalContext': message}})

    if re.match(r'^(Read|Grep|Glob)$', tool):
        target = text_of(ti.get('file_path')) or text_of(ti.get('path'))
        if ti.get('pattern'):
            target = '%s pattern=%s' % (target, ti['pattern'])
        add_json_line(Path(d) / 'reads.jsonl', worker_fields({'time': stamp, 'tool': tool, 'path': target.strip()}))
    elif re.match(r'^(Write|Edit|MultiEdit|NotebookEdit)$', tool):
        target = ti.get('file_path') or ti.get('notebook_path')
        add_json_line(Path(d) / 'changes.jsonl', worker_fields({'time': stamp, 'tool': tool, 'path': target}))
    elif re.match(r'^(Bash|PowerShell)$', tool):
        desc = ti.get('description') or 'command (no description)'
        add_json_line(Path(d) / 'changes.jsonl', worker_fields({'time': stamp, 'tool': tool, 'description': desc}))

    if inp.get('agent_id'):
        # Worker call: the backstop check, for the tools that can change something.
        if re.match(r'^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell)$', tool):
            import guard_lib as gl
            reason = gl.get_worker_breach_reason(inp)
            if reason:
                row = {'hook': 'log-io', 'event': 'breach', 'agent_id': text_of(inp['agent_id']),
                       'agent_type': text_of(inp.get('agent_type')), 'tool': tool}
                if re.match(r'^(Bash|PowerShell)$', tool):
                    row['description'] = text_of(ti.get('description') or 'command (no description)')
                else:
                    row['path'] = text_of(ti.get('file_path') or ti.get('notebook_path'))
                row['reason'] = reason
                add_hook_event(d, row)
                backstop('WORKSPACE BACKSTOP: this call broke a workspace rule and the guard did not stop it in time. %s Do not repeat '
                         'it or try another way. Name this path in your final answer so the orchestrator can undo it.' % reason)
    else:
        # Main session call: tell it once about breaches not yet reported. Cheap exit when there is no breach row.
        events = Path(d) / 'hook-events.jsonl'
        if events.exists() and '"event":"breach"' in events.read_text(encoding='utf-8', errors='replace'):
            import guard_lib as gl
            rows = gl.get_unreported_breaches(d, mark_reported=True)
            if rows:
                backstop(gl.format_breach_message(rows))
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
