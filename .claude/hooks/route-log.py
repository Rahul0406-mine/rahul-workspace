#!/usr/bin/env python3
"""route-log.py: PostToolUse hook (matcher Agent) for the model role router.

Appends one line per agent run to models.jsonl in this chat's folder: time, agent, model, where the model came
from, the job, the tokens used and whether it runs in the background. Logs whether routing is on or off, so every
agent run is reported. The finish line with tokens and transcript comes from worker-registry.py.
Also the backstop report: unreported worker breaches (see log-io.py) are printed to the main session once.
"""
import re
import sys
from datetime import datetime
from pathlib import Path

from chat_lib import (WORKSPACE, add_json_line, get_chat_dir, is_headless, out_json, read_hook_input, read_text, text_of)

try:
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    d = get_chat_dir(inp.get('session_id'), create=True)
    if not d:
        sys.exit(0)

    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    resp = inp.get('tool_response') if isinstance(inp.get('tool_response'), dict) else {}
    agent = ti.get('subagent_type') or 'general-purpose'

    # Model: the model Claude Code reports it ran, then the call's own setting, then the agent file.
    model = resp.get('resolvedModel')
    source = 'reported'
    if not model:
        model = ti.get('model')
        source = 'call'
    if not model:
        source = 'agent file'
        for f in (WORKSPACE / '.claude' / 'agents' / (agent + '.md'), Path.home() / '.claude' / 'agents' / (agent + '.md')):
            if not f.is_file():
                continue
            m = re.search(r'^model:\s*(\S+)', read_text(f), re.M)
            if m:
                model = m.group(1)
                break
    if not model or model == 'inherit':
        model = 'main'
        source = 'inherits main'

    row = {'time': datetime.now().strftime('%Y-%m-%dT%H:%M:%S'), 'event': 'launched', 'agent': agent, 'model': model,
           'source': source, 'job': text_of(ti.get('description'))}
    if resp.get('agentId'):
        row['agent_id'] = text_of(resp['agentId'])
    if resp.get('totalTokens'):
        row['tokens'] = int(resp['totalTokens'])
    if resp.get('status') == 'async_launched' or ti.get('run_in_background'):
        row['background'] = True
    add_json_line(Path(d) / 'models.jsonl', row)

    # Backstop: tell the main session once about breaches the guard missed (log-io.py does the same on any main session call).
    events = Path(d) / 'hook-events.jsonl'
    if events.exists() and '"event":"breach"' in read_text(events):
        import guard_lib as gl
        rows = gl.get_unreported_breaches(d, mark_reported=True)
        if rows:
            out_json({'hookSpecificOutput': {'hookEventName': 'PostToolUse', 'additionalContext': gl.format_breach_message(rows)}})
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
