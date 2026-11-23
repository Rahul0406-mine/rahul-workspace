#!/usr/bin/env python3
"""subagent-context-watch.py: PostToolUse hook, matcher "*" (orchestrator kit).

Keeps a worker inside its context limit. The logic lives in context_watch_lib.py (invoke_context_watch); this script
only reads the hook input, calls it and prints the result. It is registered on PostToolUse only: the PreToolUse half
runs inside guard-pre.py. It still works on PreToolUse too: a block prints the message to stderr and exits 2.
From worker_warning_tokens (default 120K) a PostToolUse call tells the worker to finish and write its progress file.
Every warning and block adds a row to hook-events.jsonl in the chat folder.
Calls from the main session (no agent_id) exit at once.
"""
import json
import re
import sys

try:
    raw = sys.stdin.buffer.read().decode('utf-8', 'replace').lstrip('﻿')
    # Short path first: look for an agent id before loading anything else.
    if not re.search(r'"agent_id"\s*:\s*"[^"]', raw):
        sys.exit(0)
    from context_watch_lib import invoke_context_watch
    inp = json.loads(raw)
    if not isinstance(inp, dict) or not inp.get('agent_id'):
        sys.exit(0)
    result = invoke_context_watch(inp)
    if result['action'] == 'warn':
        sys.stdout.write(json.dumps({'hookSpecificOutput': result['output']}, separators=(',', ':'), ensure_ascii=False))
        sys.stdout.flush()
    elif result['action'] == 'block':
        sys.stderr.write(result['message'])
        sys.stderr.flush()
        sys.exit(2)
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
