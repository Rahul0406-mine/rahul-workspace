#!/usr/bin/env python3
"""plan-approval.py: PostToolUse hook for ExitPlanMode.

Records a submitted plan as waiting: it writes .machine/chats/<chat>/plan-pending and logs one row in changes.jsonl.
It never writes plan-approved, because Claude Code returns the same approved result whether Rahul clicked the card
or the plan approved itself in auto or bypass mode. permission-words.py turns plan-pending into plan-approved
when Rahul types "plan approved". It never blocks: it prints nothing and always exits 0.
"""
import os
import sys
from pathlib import Path

from chat_lib import (add_hook_event, add_json_line, get_chat_dir, get_hook_session_id, now_text, read_hook_input,
                      sha256_text, text_of, write_plan_pending)

plan_dir = None
try:
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    if text_of(inp.get('hook_event_name')) != 'PostToolUse':
        sys.exit(0)
    if text_of(inp.get('tool_name')) != 'ExitPlanMode':
        sys.exit(0)
    # Only the main session uses plan mode; a call from a worker, or from the headless idle wrap-up, writes nothing.
    if inp.get('agent_id'):
        sys.exit(0)
    if os.environ.get('IDLE_WRAPUP_SESSION'):
        sys.exit(0)
    session_id = get_hook_session_id(inp)
    if not session_id:
        sys.exit(0)
    d = get_chat_dir(session_id)
    if not d:
        sys.exit(0)
    # From here every exit leaves one row in hook-events.jsonl, so a run that did nothing can be told from a run that never started.
    plan_dir = d

    def log(outcome, event='plan-approval ran', **extra):
        row = {'time': now_text(), 'hook': 'plan-approval', 'event': event}
        if outcome is not None:
            row['outcome'] = outcome
        row.update(extra)
        add_hook_event(d, row)

    # A string result or a result marked as an error is a rejection, never an approval.
    result = inp.get('tool_response')
    plan = None
    plan_file = ''
    if result and not isinstance(result, str):
        if result.get('is_error') or result.get('error'):
            log('result is error')
            sys.exit(0)
        if result.get('isAgent') is True:
            log('result is worker report')
            sys.exit(0)
        plan = result.get('plan')
        if result.get('filePath'):
            plan_file = str(result['filePath'])
    if plan is None and inp.get('plan'):
        plan = inp['plan']

    if not isinstance(plan, str) or not plan.strip():
        # An approved call that carried no readable plan: record the shape of the result so the live check can see why.
        if result is None:
            shape = 'none'
        elif isinstance(result, str):
            shape = 'text'
        else:
            shape = 'object with ' + ', '.join(result.keys())
        log(None, event='no plan in result', tool_response=shape)
        sys.exit(0)

    now = now_text()
    write_plan_pending(d, {'time': now, 'session_id': session_id, 'plan_file': plan_file, 'plan_sha256': sha256_text(plan),
                           'source': 'ExitPlanMode PostToolUse, waiting for Rahul to type plan approved'})
    add_json_line(Path(d) / 'changes.jsonl', {'time': now, 'tool': 'ExitPlanMode',
                                              'description': 'plan submitted, plan-pending written, waiting for Rahul to type plan approved'})
    add_hook_event(d, {'time': now, 'hook': 'plan-approval', 'event': 'plan-approval ran', 'outcome': 'plan-pending written'})
except SystemExit:
    raise
except Exception as e:
    if plan_dir:
        try:
            add_hook_event(plan_dir, {'time': now_text(), 'hook': 'plan-approval', 'event': 'plan-approval ran', 'outcome': 'error: %s' % e})
        except Exception:
            pass
sys.exit(0)
