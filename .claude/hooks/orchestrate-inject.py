#!/usr/bin/env python3
"""orchestrate-inject.py: UserPromptSubmit hook for orchestration.

When this chat's orchestrate.yaml says "orchestrate: on", adds a short reminder of the orchestrator rules to the
prompt. Full rules: .claude/orchestration.yaml.
"""
import sys

from chat_lib import (get_active_agents, get_chat_dir, get_orchestrate_config, is_headless, out_json, read_hook_input, text_of)

try:
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    d = get_chat_dir(inp.get('session_id'))
    if not d:
        sys.exit(0)
    cfg = get_orchestrate_config(d)
    if not cfg['on']:
        sys.exit(0)

    agents = get_active_agents(d)
    types = [text_of(a.get('agent_type')) for a in agents if a.get('agent_type')]
    type_text = ', '.join(types) if types else 'none'
    task = cfg['task'] or 'no task set'
    plan = cfg['plan'] or 'none'
    warn = int(cfg['worker_warning_tokens'] / 1000)
    block = int(cfg['worker_block_tokens'] / 1000)
    cap = int(cfg['orchestrator_tokens'] / 1000)

    ctx = ('Orchestration is on for %s (plan %s). Rules: .claude/orchestration.yaml. Running workers: %d (%s). '
           'Per step: brief from .claude/templates/worker-brief.template.yaml into .machine/Building/%s/briefs/, one executor at a time, '
           'readers may run in parallel, review gate before ticking, state.yaml after each step. '
           'Caps: worker %dK warning and %dK block, orchestrator %dK.' % (task, plan, len(agents), type_text, task, warn, block, cap))
    out_json({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': ctx}})
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
