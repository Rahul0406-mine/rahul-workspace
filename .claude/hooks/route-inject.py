#!/usr/bin/env python3
"""route-inject.py: UserPromptSubmit hook for the model role router.

When this chat's route.yaml says "route: on", adds the rules from .claude/routing.yaml to the prompt.
Warns instead when the rules file is missing, and when the main session is not on Opus.
"""
import os
import re
import sys
from pathlib import Path

from chat_lib import (WORKSPACE, get_chat_dir, get_yaml_value, is_headless, out_json, read_hook_input, read_text)

try:
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    d = get_chat_dir(inp.get('session_id'))
    if not d:
        sys.exit(0)
    if get_yaml_value(read_text(Path(d) / 'route.yaml'), 'route') != 'on':
        sys.exit(0)

    rules = read_text(WORKSPACE / '.claude' / 'routing.yaml')
    if rules:
        # Comment lines are for Rahul; leave them out of the prompt.
        rules = '\n'.join(l for l in re.split(r'\r?\n', rules) if not re.match(r'^\s*#', l) and l.strip())
        ctx = 'Model role router is on for this chat. Follow these rules:\n' + rules
    else:
        ctx = 'Model role router is on, but .claude/routing.yaml is missing. Tell Rahul in one line and work on the main model.'

    # The thinker role assumes Opus. If the main session runs another model, Rahul should know.
    tp = inp.get('transcript_path')
    if tp and os.path.isfile(tp):
        tail = '\n'.join(read_text(tp).split('\n')[-400:])
        found = re.findall(r'"model":"(claude-[^"]+)"', tail)
        if found:
            main = found[-1]
            if not re.search('opus', main):
                ctx += ('\nThe main session runs %s, not Opus. Say so to Rahul in one line at the top of the reply; planning and '
                        'review then run on %s, or he restarts with claude --model opus.' % (main, main))
    out_json({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': ctx}})
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
