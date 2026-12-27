"""context_watch_lib.py: the worker context watch logic (orchestrator kit), Linux port of context-watch-lib.ps1.

Shared by the PreToolUse guard and the PostToolUse context watch. Reads no input and prints nothing.
get_call_estimate gives the tokens one tool call is expected to add to the context.
get_response_cost gives the tokens a finished call added: the text the model sees, never the full tool_response.
invoke_context_watch keeps a worker inside its context limit. It tracks a projected size: the last known size
from the worker transcript (base) plus what the tool calls of the current reply are expected to add (pending).
From worker_warning_tokens (default 120K) a PostToolUse call warns. When the projected size reaches
worker_block_tokens (default 135K in an orchestrated chat, 150K in any other chat) a PreToolUse call blocks every
tool except writing a progress file; read-only workers have every tool blocked.
State per worker: <chat folder>/agent-context/<agent_id>.json as {base, pending, calls}.
Every warning and block adds a row to hook-events.jsonl in the chat folder.
"""
import json
import os
import re
import tempfile
from pathlib import Path

from chat_lib import (add_hook_event, agents_mutex, get_chat_dir, get_context_tokens, get_orchestrate_config,
                      get_worker_transcript_path, read_json_file, text_of, to_json, write_text)

IMAGE_EXTS = {'png', 'jpg', 'jpeg', 'gif', 'webp', 'bmp'}
READ_ONLY_TYPES = ('reader', 'reviewer', 'Explore', 'Plan')


def get_call_estimate(call):
    """Expected tokens one tool call adds to the context."""
    tool = call.get('tool_name')
    inp = call.get('tool_input')
    if not isinstance(inp, dict):
        inp = {}
    if tool == 'Read':
        path = text_of(inp.get('file_path'))
        if not path or not os.path.isfile(path):
            return 1500
        ext = os.path.splitext(path)[1].lstrip('.').lower()
        if ext in IMAGE_EXTS:
            return 2000
        if ext == 'pdf':
            pages = 0
            for part in text_of(inp.get('pages')).split(','):
                m = re.match(r'^(\d+)(?:\s*-\s*(\d+))?$', part.strip())
                if not m:
                    continue
                if m.group(2):
                    pages += max(1, int(m.group(2)) - int(m.group(1)) + 1)
                else:
                    pages += 1
            return pages * 3000 if pages > 0 else 20000
        # Text: only the lines the Read tool would return (offset and limit, else the first 2000), each counted
        # up to 2000 characters plus its line break, read through a stream that stops early.
        skip = 0
        take = 2000
        try:
            if inp.get('offset') and int(inp['offset']) > 1:
                skip = int(inp['offset']) - 1
            if inp.get('limit') and int(inp['limit']) > 0:
                take = int(inp['limit'])
        except Exception:
            pass
        chars = 0
        try:
            with open(path, 'r', encoding='utf-8', errors='replace') as f:
                while skip > 0 and f.readline():
                    skip -= 1
                n = 0
                while n < take:
                    line = f.readline()
                    if not line:
                        break
                    chars += min(len(line.rstrip('\r\n')), 2000) + 1
                    n += 1
        except Exception:
            return 1500
        return int(chars / 4)
    if tool in ('Grep', 'Glob'):
        return 1500
    if tool in ('Bash', 'PowerShell'):
        return 2000
    if tool in ('WebFetch', 'WebSearch'):
        return 6000
    if tool in ('Write', 'Edit', 'MultiEdit'):
        length = 0
        if inp.get('content'):
            length += len(text_of(inp['content']))
        if inp.get('new_string'):
            length += len(text_of(inp['new_string']))
        for e in (inp.get('edits') or []):
            if isinstance(e, dict) and e.get('new_string'):
                length += len(text_of(e['new_string']))
        return int(length / 4)
    return 1000


def get_response_cost(call):
    """Tokens a finished tool call adds to the worker's context: only the text the model sees."""
    r = call.get('tool_response')
    if r is None:
        return 0
    full = int(len(to_json(r)) / 4)
    tool = text_of(call.get('tool_name'))
    if tool == 'Read' and str((call.get('tool_input') or {}).get('file_path', '')).lower().endswith(('.jpg', '.jpeg', '.png')):
        return 6000
    if tool in ('Write', 'Edit', 'MultiEdit', 'NotebookEdit'):
        return min(full, 100)
    text = None
    if isinstance(r, str):
        text = r
    elif tool == 'Read' and isinstance(r, dict) and isinstance(r.get('file'), dict) and r['file'].get('content') is not None:
        text = text_of(r['file']['content'])
    elif tool in ('Bash', 'PowerShell') and isinstance(r, dict) and ('stdout' in r or 'stderr' in r):
        text = text_of(r.get('stdout')) + text_of(r.get('stderr'))
    elif tool == 'Grep' and isinstance(r, dict) and 'content' in r:
        text = text_of(r.get('content')) + ' ' + ' '.join(text_of(x) for x in (r.get('filenames') or []))
    elif tool in ('Grep', 'Glob') and isinstance(r, dict) and 'filenames' in r:
        text = ' '.join(text_of(x) for x in (r.get('filenames') or []))
    if text is None:
        return full
    return min(full, int(len(text) / 4) + 50)


def invoke_context_watch(inp):
    final = {'action': 'allow', 'message': None, 'output': None}
    if not inp or not inp.get('agent_id'):
        return final

    # Orchestrated chats use their configured limits; every other chat uses 120K and 150K.
    warn = 120000
    block = 150000
    chat_dir = get_chat_dir(inp.get('session_id'))
    if chat_dir:
        cfg = get_orchestrate_config(chat_dir)
        if cfg['on']:
            warn = cfg['worker_warning_tokens']
            block = cfg['worker_block_tokens']
        state_dir = Path(chat_dir) / 'agent-context'
    else:
        state_dir = Path(tempfile.gettempdir()) / 'agent-context'
    state_dir.mkdir(parents=True, exist_ok=True)
    state_name = re.sub(r'[^\w.-]', '_', text_of(inp.get('agent_id')))
    state_file = state_dir / (state_name + '.json')
    event = text_of(inp.get('hook_event_name'))
    tool_id = text_of(inp.get('tool_use_id'))
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}

    # Types that cannot write files get the answer-only message and have every tool blocked.
    agent_type = text_of(inp.get('agent_type'))
    read_only = agent_type in READ_ONLY_TYPES or 'Explore' in agent_type

    result = {'action': 'allow', 'message': None, 'event': None}
    with agents_mutex(text_of(inp.get('session_id'))):
        base = 0
        pending = 0
        calls = {}
        saved = read_json_file(state_file)
        if isinstance(saved, dict):
            base = int(saved.get('base') or 0)
            pending = int(saved.get('pending') or 0)
            if isinstance(saved.get('calls'), dict):
                for k, v in saved['calls'].items():
                    calls[k] = int(v)

        actual = get_context_tokens(get_worker_transcript_path(inp))
        if actual > base:
            base = actual
            pending = 0
            calls = {}

        if event == 'PostToolUse':
            cost = get_response_cost(inp)
            if tool_id and tool_id in calls:
                pending += cost - calls.pop(tool_id)
            else:
                pending += cost
            if pending < 0:
                pending = 0
            size = base + pending
            if warn <= size < block:
                k = int(size / 1000)
                b = int(block / 1000)
                result['action'] = 'warn'
                if read_only:
                    result['message'] = ('WORKSPACE CONTEXT WATCH: this worker is at %dK of its %dK limit. Finish the part you are on and '
                                         'return your answer soon, ending it with your progress (done so far, next, open doubts). '
                                         'At %dK every tool is blocked.' % (k, b, b))
                else:
                    result['message'] = ('WORKSPACE CONTEXT WATCH: this worker is at %dK of its %dK limit. Finish the part you are on, '
                                         'write your progress file now, and return soon. At %dK every tool except the progress file '
                                         'write is blocked.' % (k, b, b))
                if chat_dir:
                    result['event'] = {'hook': 'subagent-context-watch', 'agent_id': text_of(inp.get('agent_id')),
                                       'agent_type': text_of(inp.get('agent_type')), 'event': 'warning', 'size': size, 'limit': warn}
        elif event == 'PreToolUse':
            est = get_call_estimate(inp)
            projected = base + pending + est
            is_progress = False
            if inp.get('tool_name') in ('Write', 'Edit') and ti.get('file_path'):
                p = text_of(ti['file_path']).replace('\\', '/')
                if ('/progress/' in p and p.endswith('.yaml')) or p.endswith('progress.yaml'):
                    is_progress = True
            if (projected >= block or actual >= block) and (not is_progress or read_only):
                k = int(projected / 1000)
                b = int(block / 1000)
                e = round(est / 1000, 1)
                result['action'] = 'block'
                if read_only:
                    result['message'] = ('WORKSPACE CONTEXT WATCH: this worker is over its context limit (%dK of %dK). Stop now and return '
                                         'your final answer; end it with your progress (done so far, next, open doubts) because you '
                                         'cannot write files.' % (k, b))
                else:
                    result['message'] = ('WORKSPACE CONTEXT WATCH: this worker is over its context limit (%dK of %dK). This call would add '
                                         'about %sK. Every tool is now blocked except writing your progress file. Write it now (done so '
                                         'far, files written, next, open doubts), then return your final answer saying the step is '
                                         'incomplete.' % (k, b, e))
                if chat_dir:
                    result['event'] = {'hook': 'subagent-context-watch', 'agent_id': text_of(inp.get('agent_id')),
                                       'agent_type': text_of(inp.get('agent_type')), 'event': 'block', 'size': projected, 'limit': block}
            else:
                pending += est
                if tool_id:
                    calls[tool_id] = est

        try:
            write_text(state_file, to_json({'base': base, 'pending': pending, 'calls': calls}))
        except Exception:
            pass

    if result['event']:
        add_hook_event(chat_dir, result['event'])
    final['action'] = result['action']
    final['message'] = result['message']
    if result['action'] == 'warn':
        final['output'] = {'hookEventName': 'PostToolUse', 'additionalContext': result['message']}
    return final
