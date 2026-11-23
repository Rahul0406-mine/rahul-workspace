#!/usr/bin/env python3
"""worker-registry.py: SubagentStart and SubagentStop hook for the orchestrator kit.

Keeps active-agents.json in this chat's folder true: a worker is added when it starts and removed when it stops.
On stop it appends one finished line to models.jsonl with the worker's tokens and transcript.
guard-pre.py (launch check in guard_lib.py) writes a pending entry before an executor launches; the real start replaces it.
"""
import datetime as dt
import sys
from pathlib import Path

from chat_lib import (add_json_line, agents_mutex, get_active_agents, get_chat_dir, get_context_tokens,
                      get_peak_context_tokens, get_worker_transcript_path, is_headless, now_iso, now_text,
                      parse_time, read_hook_input, set_active_agents, text_of)

try:
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    d = get_chat_dir(inp.get('session_id'))
    if not d:
        sys.exit(0)
    event = text_of(inp.get('hook_event_name'))
    agent_id = text_of(inp.get('agent_id'))
    agent_type = text_of(inp.get('agent_type'))
    if not agent_id:
        sys.exit(0)

    if event == 'SubagentStart':
        with agents_mutex(text_of(inp.get('session_id'))):
            kept = list(get_active_agents(d))
            if agent_type == 'executor':
                oldest = None
                for a in kept:
                    if text_of(a.get('agent_id')).startswith('pending-') and text_of(a.get('agent_type')) == 'executor':
                        if oldest is None or text_of(a.get('started')) < text_of(oldest.get('started')):
                            oldest = a
                if oldest is not None:
                    kept = [a for a in kept if a is not oldest]
            kept.append({'agent_id': agent_id, 'agent_type': agent_type, 'started': now_iso(),
                         'transcript': get_worker_transcript_path(inp)})
            set_active_agents(d, kept)
    elif event == 'SubagentStop':
        started_at = None
        with agents_mutex(text_of(inp.get('session_id'))):
            kept = []
            for a in get_active_agents(d):
                if text_of(a.get('agent_id')) == agent_id:
                    started_at = parse_time(a.get('started'))
                else:
                    kept.append(a)
            set_active_agents(d, kept)
        transcript = get_worker_transcript_path(inp)
        row = {'time': now_text(), 'event': 'finished', 'agent_id': agent_id, 'agent': agent_type, 'transcript': transcript,
               'peak_context': get_peak_context_tokens(transcript), 'last_context': get_context_tokens(transcript)}
        if started_at:
            row['seconds'] = int((dt.datetime.now() - started_at).total_seconds())
        add_json_line(Path(d) / 'models.jsonl', row)
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
