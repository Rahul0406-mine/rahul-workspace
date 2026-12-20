#!/usr/bin/env python3
"""guard-pre.py: the one PreToolUse hook, matcher "*", timeout 60.

Order, stopping at the first reason: the worker checks first (route, worker, launch, then the context watch for a
call from a worker; a block becomes the reason, an allow keeps its pending estimate), then the records check, then
the protected chat files check (permissions.json, plan-approved, plan-pending, pending-warnings.json), then the rule
engine that reads .claude/harness/guardrails.json.
A call to ExitPlanMode deletes the chat's plan-approved and plan-pending files and is allowed, so each plan is
approved on its own. It is handled before the library check, so it works with a library missing.
Fail closed: when the input does not parse (with no readable tool name, or a protected one), a guard library is
missing or does not load, or guardrails.json is missing, broken or has no rules, the protected actions (writes,
shell, browser click, type, form and upload, Agent, Task, any call from a worker) are blocked with a plain reason;
every read passes.
A reason prints one deny and adds a row to hook-events.jsonl in the chat folder (the context watch writes its own block row).
Short path: a call from the main session exits before any library loads when no check can apply. A read needs the
engine only when its input names Obsidian, .claude, archive or repos; a write or shell call always goes to the engine.
Any other error inside this hook never blocks. A stall longer than the timeout still fails open; the backstop in
log-io.py covers that.
"""
import json
import os
import re
import shlex
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)


def write_deny(reason):
    out = {'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'deny', 'permissionDecisionReason': reason}}
    sys.stdout.buffer.write(json.dumps(out, separators=(',', ':'), ensure_ascii=False).encode('utf-8'))
    sys.stdout.flush()


CTX_RUN = re.compile(r'^mcp__.*context-mode.*__ctx_(execute|execute_file|batch|batch_execute|index)$')


def as_builtin_calls(inp):
    """context-mode runs code and reads files under its own tool names. Each such call is checked as the Bash or Read
    call that does the same thing, so every rule for those tools holds for it too. Any other call is returned as is."""
    if not CTX_RUN.match(str(inp.get('tool_name'))):
        return [inp]
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    calls = []
    for key in ('file', 'path'):
        if ti.get(key):
            calls.append(dict(inp, tool_name='Read', tool_input={'file_path': str(ti[key])}))
    commands = []
    if ti.get('code'):
        lang = str(ti.get('language') or 'shell').lower()
        code = str(ti['code'])
        if lang not in ('shell', 'bash', 'sh', 'powershell'):
            code = '%s -c %s' % ({'python': 'python3', 'javascript': 'node', 'typescript': 'node'}.get(lang, lang), shlex.quote(code))
        commands.append(code)
    for c in (ti.get('commands') or []):
        commands.append(str(c.get('command') or '') if isinstance(c, dict) else str(c))
    calls += [dict(inp, tool_name='Bash', tool_input={'command': c}) for c in commands]
    return calls or [inp]


def protected_raw(tool, from_worker):
    """Same list as test_protected_tool in guard_lib.py, written out here so it works when that library is missing."""
    if from_worker:
        return True
    return bool(CTX_RUN.match(tool) or re.match(r'^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell|Agent|Task)$', tool)
                or re.match(r'(?i)^mcp__.*(click|type|form|upload|fill)', tool))


def main():
    raw = sys.stdin.buffer.read().decode('utf-8', 'replace').lstrip('﻿')
    # The transcript path and the folder of the call hold ".claude" on every call, so they are left out of the name scan.
    scan = re.sub(r'"(transcript_path|cwd)"\s*:\s*"(?:\\.|[^"\\])*"', '', raw)
    m = re.search(r'"tool_name"\s*:\s*"([^"]*)"', scan)
    raw_tool = m.group(1) if m else ''
    from_worker = bool(re.search(r'"agent_id"\s*:\s*"[^"]', scan))
    trimmed = raw.strip()
    well_formed = trimmed.startswith('{') and trimmed.endswith('}')

    if not from_worker and well_formed:
        # Input with no tool name takes the full path, where it is denied as unreadable.
        needed = (not raw_tool) or bool(CTX_RUN.match(raw_tool) or re.match(r'^(Agent|Task|Skill|ExitPlanMode)$', raw_tool))
        is_read = bool(re.match(r'^(Read|Grep|Glob)$', raw_tool))
        is_write = bool(re.match(r'^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell)$', raw_tool))
        if not needed and (is_read or is_write):
            if is_write:
                needed = True
            low = scan.lower()
            for name in ('obsidian', '.claude', 'archive', 'repos'):
                if name in low:
                    needed = True
                    break
        if not needed and (is_write or re.match(r'(?i)^mcp__.*(click|type|form|upload|fill)', raw_tool)):
            # A protected action also needs the full path when the rule file is missing, is not valid JSON or has no rules.
            rules_file = os.path.join(HERE, '..', 'harness', 'guardrails.json')
            if not os.path.exists(rules_file):
                needed = True
            else:
                try:
                    with open(rules_file, encoding='utf-8-sig') as f:
                        parsed = json.load(f)
                    if not parsed or not parsed.get('rules'):
                        needed = True
                except Exception:
                    needed = True
        if not needed:
            return

    libs_ok = True
    try:
        import chat_lib as cl
        import guard_lib as gl
        import context_watch_lib as cw
    except Exception:
        libs_ok = False

    # ExitPlanMode is handled before the library check, so a missing library never leaves an old approval standing. It is never blocked.
    if raw_tool == 'ExitPlanMode':
        plan_dir = None
        sm = re.search(r'"session_id"\s*:\s*"([^"]*)"', scan)
        sid = sm.group(1) if sm else ''
        if not sid:
            sid = os.environ.get('CLAUDE_CODE_SESSION_ID', '')
        if libs_ok:
            hook_in = None
            try:
                hook_in = json.loads(raw)
            except Exception:
                pass
            plan_dir = cl.get_chat_dir(cl.get_hook_session_id(hook_in if isinstance(hook_in, dict) else None) or sid)
        elif sid:
            chats = os.path.join(HERE, '..', '..', '.machine', 'chats')
            if os.path.isdir(chats):
                for name in sorted(os.listdir(chats)):
                    sf = os.path.join(chats, name, 'session.yaml')
                    try:
                        with open(sf, encoding='utf-8', errors='replace') as f:
                            if ('id: ' + sid) in f.read():
                                plan_dir = os.path.join(chats, name)
                                break
                    except Exception:
                        continue
        if plan_dir:
            for fname in ('plan-approved', 'plan-pending'):
                try:
                    os.remove(os.path.join(plan_dir, fname))
                except Exception:
                    pass
        return

    # A library that is missing or does not load would drop every block without a word, so the protected actions are blocked instead.
    if not libs_ok:
        if from_worker or protected_raw(raw_tool, False):
            write_deny('WORKSPACE GUARD: a guard library in .claude/hooks is missing or broken, so protected actions are blocked '
                       'until Rahul fixes it. Reads still pass.')
        return

    inp = None
    try:
        inp = json.loads(raw)
    except Exception:
        pass
    # JSON that is not an object with a tool name ("hello", 42) is unreadable too.
    if inp is not None and (not isinstance(inp, dict) or not str(inp.get('tool_name') or '')):
        inp = None
    if inp is None:
        # Malformed input: no check can run, so the protected actions are blocked, and so is input with no readable tool name.
        if not raw_tool or CTX_RUN.match(raw_tool) or gl.test_protected_tool(raw_tool, from_worker):
            write_deny('WORKSPACE GUARD: the hook input could not be read, so protected actions are blocked until it can. Reads still pass.')
        return
    inp['hook_event_name'] = 'PreToolUse'

    original = inp
    for inp in as_builtin_calls(original):
        reason = None
        hook = None
        row = None
        logged = False
        checks = (('route-guard', gl.get_route_guard_reason),
                  ('worker-guard', gl.get_worker_guard_reason),
                  ('worker-guard', gl.get_launch_guard_reason))
        for name, fn in checks:
            try:
                found = fn(inp)
            except Exception:
                found = None
            if found:
                reason, hook = str(found), name
                break

        if not reason and inp.get('agent_id'):
            try:
                watch = cw.invoke_context_watch(inp)
            except Exception:
                watch = None
            if watch and watch['action'] == 'block':
                reason, hook, logged = str(watch['message']), 'subagent-context-watch', True

        if not reason:
            try:
                found = gl.get_protected_chat_file_reason(inp)
            except Exception:
                found = None
            if found:
                reason, hook, row = str(found), 'guardrails', gl.engine_rule_id()

        if not reason:
            try:
                guardrails = gl.get_guardrails()
                if guardrails.broken:
                    if gl.test_protected_tool(str(inp.get('tool_name')), bool(inp.get('agent_id'))):
                        reason, hook, row = str(guardrails.broken), 'guardrails', 'guardrails-file'
                else:
                    found = gl.get_engine_reason(inp, guardrails.rules)
                    if found:
                        reason, hook, row = str(found), 'guardrails', gl.engine_rule_id()
            except Exception:
                pass
        if reason:
            break
    inp = original

    if reason:
        write_deny(reason)
        if not logged:
            log_dir = cl.get_chat_dir(cl.get_hook_session_id(inp))
            if log_dir:
                event = {'hook': hook, 'agent_id': str(inp.get('agent_id') or ''), 'agent_type': str(inp.get('agent_type') or ''),
                         'tool': str(inp.get('tool_name') or ''), 'reason': reason}
                if row:
                    event['row'] = row
                cl.add_hook_event(log_dir, event)


try:
    main()
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
