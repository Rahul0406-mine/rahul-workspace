"""guard_lib.py: the PreToolUse rule checks as functions (Linux port of guard-lib.ps1).

Used by guard-pre.py and by the backstop in log-io.py. Reads no input and prints nothing.
Every check takes the parsed hook input (a dict) and returns a reason string, or None when the call passes:
  get_records_guard_reason   a shared record that is the written target of the call, without the records lock;
  get_route_guard_reason     the reader, executor and reviewer limits (calls from those agents only), data in route_limits;
  get_worker_guard_reason    the worker limits of an orchestrated chat (calls with an agent id);
  get_launch_guard_reason    the launch limits of the main session in an orchestrated chat, data in launch_limits;
  get_worker_breach_reason   the backstop: the worker and route checks on a call that already ran;
  get_unreported_breaches / format_breach_message   the backstop text for the main session.
The engine section reads .claude/harness/guardrails.json. The rule checks section holds the named checks that
rules call through their "check" field (the names are kept from the Windows version, so guardrails.json is unchanged).

The shell parser reads bash command lines. It finds the paths a command writes, deletes, moves or copies into.
Limits: a script that writes files itself, a variable or a path built at runtime is not seen.
"""
import datetime as dt
import json
import os
import posixpath
import re
import tempfile
import time
import uuid
from collections import namedtuple
from pathlib import Path
from types import SimpleNamespace

import chat_lib as cl
from chat_lib import (CHATS_DIR, WORKSPACE, add_hook_event, agents_mutex, get_active_agents, get_chat_dir,
                      get_hook_session_id, get_orchestrate_config, get_permissions, get_records_lock_holder,
                      get_yaml_value, get_yaml_block, guardrails_path, parse_time, read_json_file, read_text,
                      set_active_agents, test_records_lock_held, text_of, write_text)

GUARD_RECORDS = ['.machine/HANDOFF.md', '.machine/decisions.jsonl', '.machine/parked.jsonl', '.machine/workspace.yaml']
WORKER_WRITE_REASON = 'Workers never write records or chat files. Return the content in your answer and the orchestrator writes it.'
SHELL_WRITE_PATTERN = re.compile(
    r">|\bsed\s+-i|\bperl\s+-p?i|\btee\b|\bmv\b|\bcp\b|\brm\b|\btruncate\b|\bdd\s|\bln\b|\binstall\b"
    r"|Set-Content|Add-Content|Out-File|Move-Item|Copy-Item|Remove-Item|WriteAll|AppendAll|\.write\(|\.write_text\(|open\([^)]*['\"][wa]",
    re.I)
NULL_DEVICES = re.compile(r'^/dev/(null|stdout|stderr|tty|zero|fd/\d+)$')
SHELLS = ('bash', 'sh', 'zsh', 'dash', 'ksh', 'fish')
WRAPPERS = ('sudo', 'doas', 'env', 'command', 'time', 'nohup', 'exec', 'builtin', 'nice', 'stdbuf', 'xargs')
EXTRA_VALUE_FLAGS = {
    'sed': ('e', 'f'), 'perl': ('e',), 'truncate': ('s', 'size', 'reference'),
    'mv': ('t', 'target-directory'), 'cp': ('t', 'target-directory'), 'mkdir': ('m', 'mode'),
}

Word = namedtuple('Word', 'text quoted op')

_state = {'engine_rule_id': None, 'live_not_live': [], 'write_targets_for': None, 'write_targets': None,
          'guard_file': None, 'guard_file_loaded': False}
_guard_chat_cache = {}


def _re_search(pattern, text, flags=re.I):
    return re.search(pattern, text, flags)


# --- Section reader ---

def get_guard_section(name):
    """One top-level section of guardrails.json, read once per process; None when the file or the section is missing."""
    if not _state['guard_file_loaded']:
        _state['guard_file_loaded'] = True
        try:
            data = read_json_file(guardrails_path())
            _state['guard_file'] = data if isinstance(data, dict) else None
        except Exception:
            _state['guard_file'] = None
    data = _state['guard_file']
    if not data:
        return None
    return data.get(name)


# --- Paths ---

def get_guard_chat_dir(inp):
    """The chat folder whose session.yaml holds this session's id line, newest folder first. Cached."""
    sid = get_hook_session_id(inp)
    if not sid:
        return None
    if sid in _guard_chat_cache:
        return _guard_chat_cache[sid]
    found = None
    if CHATS_DIR.is_dir():
        for d in sorted((p for p in CHATS_DIR.iterdir() if p.is_dir()), reverse=True):
            sf = d / 'session.yaml'
            try:
                if sf.is_file() and ('id: ' + sid) in sf.read_text(encoding='utf-8', errors='replace'):
                    found = str(d)
                    break
            except Exception:
                continue
    _guard_chat_cache[sid] = found
    return found


def get_workspace_relative(path):
    """An absolute path as a path relative to the workspace, or None when it lies outside."""
    if not path:
        return None
    root = str(WORKSPACE).rstrip('/')
    p = str(path).replace('\\', '/')
    if len(p) < len(root) or p[:len(root)] != root:
        return None
    if len(p) > len(root) and p[len(root)] != '/':
        return None
    return p[len(root):].strip('/')


def test_live_path(path):
    rel = get_workspace_relative(path)
    if rel is None:
        return False
    for pattern in _state['live_not_live']:
        if pattern and re.search(pattern, rel, re.I):
            return False
    return True


def test_record_path(relative):
    return any(relative.lower() == r.lower() for r in GUARD_RECORDS)


def convert_to_guard_path(inp, path):
    """A tool path as an absolute path with forward slashes and no dot segments; a relative path is taken from the call's folder."""
    if not path:
        return None
    p = str(path).replace('\\', '/')
    if p == '~' or p.startswith('~/'):
        p = str(Path.home()) + p[1:]
    if not p.startswith('/'):
        base = text_of(inp.get('cwd')) or str(WORKSPACE)
        p = base.rstrip('/') + '/' + p
    return posixpath.normpath(p)


def resolve_shell_path(text, cwd):
    """A word as an absolute path with forward slashes and no dot segments, or None when it cannot be known."""
    if not text:
        return None
    p = text.strip()
    if not p or NULL_DEVICES.match(p):
        return None
    if re.search(r'[$%`]', p):
        return None
    if p == '~' or p.startswith('~/'):
        p = str(Path.home()) + p[1:]
    elif p.startswith('~'):
        return None
    p = p.replace('\\', '/')
    if not p.startswith('/'):
        base = cwd if cwd else str(WORKSPACE)
        p = base.rstrip('/') + '/' + p
    return posixpath.normpath(p)


# --- Shell command parsing ---

def split_shell_words(text):
    """Returns the commands of the text; each command is a list of Word(text, quoted, op).

    Commands end at ; | & ( ) { } a backtick and a line break outside quotes. A redirect mark (> >> <) is a word
    with op set; the file descriptor in front of it (2>) and a stream merge (2>&1) are dropped. Quotes are removed.
    The body of a heredoc (<<EOF up to the line EOF) is skipped: it is input for the program, not commands,
    unless the program is a shell.
    """
    commands = []
    tokens = []
    buf = []
    here_docs = []
    flags = {'has': False, 'quoted': False}

    def flush():
        if flags['has']:
            tokens.append(Word(''.join(buf), flags['quoted'], False))
        buf.clear()
        flags['has'] = False
        flags['quoted'] = False

    def end_command():
        flush()
        if tokens:
            commands.append(list(tokens))
            tokens.clear()

    n = len(text)
    i = 0
    while i < n:
        c = text[i]
        if c == "'":
            j = text.find("'", i + 1)
            if j < 0:
                j = n
            buf.append(text[i + 1:j])
            flags['has'] = True
            flags['quoted'] = True
            i = j + 1
            continue
        if c == '"':
            j = i + 1
            while j < n:
                d = text[j]
                if d == '\\' and j + 1 < n and text[j + 1] in '\\"$`\n':
                    if text[j + 1] != '\n':
                        buf.append(text[j + 1])
                    j += 2
                    continue
                if d == '"':
                    break
                buf.append(d)
                j += 1
            flags['has'] = True
            flags['quoted'] = True
            i = j + 1
            continue
        if c == '\\' and i + 1 < n:
            nxt = text[i + 1]
            if nxt == '\n':
                i += 2
                continue
            if nxt == '\r' and text[i + 2:i + 3] == '\n':
                i += 3
                continue
            buf.append(nxt)
            flags['has'] = True
            i += 2
            continue
        if c == '$' and text[i + 1:i + 2] == '{':
            j = text.find('}', i)
            if j < 0:
                j = n - 1
            buf.append(text[i:j + 1])
            flags['has'] = True
            i = j + 1
            continue
        if c in ' \t':
            flush()
            i += 1
            continue
        if here_docs and c in '\r\n':
            # The body of each heredoc on the line goes to the program as input and is not read as commands.
            end_command()
            nl = text.find('\n', i)
            i = n if nl < 0 else nl + 1
            for doc in here_docs:
                while i < n:
                    e = text.find('\n', i)
                    if e < 0:
                        e = n
                    line = text[i:e].rstrip('\r')
                    line = line.lstrip('\t') if doc['dash'] else line.strip(' \t')
                    i = min(e + 1, n)
                    if line == doc['word']:
                        break
            here_docs.clear()
            continue
        if c == '&' and text[i + 1:i + 2] == '>':
            flush()
            i += 1
            continue
        if c in '\r\n;|&(){}`':
            end_command()
            i += 1
            continue
        if c == '>':
            if flags['has'] and not flags['quoted'] and ''.join(buf).isdigit():
                buf.clear()
                flags['has'] = False
            else:
                flush()
            mark = '>'
            i += 1
            if text[i:i + 1] == '>':
                mark = '>>'
                i += 1
            elif text[i:i + 1] == '|':
                i += 1
            if text[i:i + 1] == '&':
                if re.match(r'[\d-]', text[i + 1:i + 2] or 'x'):
                    i += 2
                    continue
                i += 1
            tokens.append(Word(mark, False, True))
            continue
        if c == '<':
            flush()
            run_start = i
            while i < n and text[i] == '<':
                i += 1
            tokens.append(Word('<', False, True))
            # A heredoc (<< or <<- and an end word) is noted here; its body is skipped at the next line break.
            # A here-string (<<<) is not a heredoc.
            if i - run_start == 2:
                hm = re.match(r"^(-?)[ \t]*(?:'([^']*)'|\"([^\"]*)\"|\\?([^\s;|&()<>'\"]+))", text[i:])
                if hm:
                    word = (hm.group(2) or '') + (hm.group(3) or '') + (hm.group(4) or '')
                    prog = os.path.basename(tokens[0].text.replace('\\', '/')) if tokens else ''
                    to_shell = bool(re.match(r'(?i)^(bash|sh|zsh|dash|ksh|fish)$', prog))
                    if word and not to_shell:
                        here_docs.append({'word': word, 'dash': hm.group(1) == '-'})
            continue
        if c == '#' and not flags['has']:
            while i < n and text[i] != '\n':
                i += 1
            continue
        buf.append(c)
        flags['has'] = True
        i += 1
    end_command()
    return commands


def command_start(tokens):
    """Index of the real command word: leading redirects, VAR=value assignments and wrappers such as sudo or env are skipped."""
    i = 0
    n = len(tokens)
    while i < n:
        t = tokens[i]
        if t.op:
            i += 2
            continue
        if not t.quoted and re.match(r'^[A-Za-z_][A-Za-z0-9_]*=', t.text):
            i += 1
            continue
        name = command_name(t.text)
        if name in WRAPPERS and not t.quoted:
            i += 1
            while i < n and not tokens[i].op and not tokens[i].quoted and tokens[i].text.startswith('-'):
                i += 1
            continue
        return i
    return n


def command_name(text):
    """The program of a command word: lower case, without its folder or .exe."""
    leaf = text.replace('\\', '/').split('/')[-1].lower()
    return re.sub(r'\.exe$', '', leaf)


def read_shell_args(tokens, start, extra_value_flags=()):
    """Reads the words of one command from index start.

    A word with a leading dash is a switch, or a named parameter when it is in the value list (then the next
    word, or the text after = or :, is its value).
    """
    positional = []
    named = {}
    flags = []
    redirects = []
    value_flags = tuple(extra_value_flags)
    i = start
    n = len(tokens)
    while i < n:
        t = tokens[i]
        if t.op:
            if i + 1 < n:
                if t.text in ('>', '>>'):
                    redirects.append(tokens[i + 1].text)
                i += 2
            else:
                i += 1
            continue
        text = t.text
        m = None if t.quoted else re.match(r'^--?([A-Za-z][\w.-]*)(?:[=:](.*))?$', text)
        if m:
            name = m.group(1).lower()
            inline = m.group(2)
            if name in value_flags:
                if inline:
                    named.setdefault(name, inline)
                    i += 1
                elif i + 1 < n and not tokens[i + 1].op:
                    named.setdefault(name, tokens[i + 1].text)
                    i += 2
                else:
                    flags.append(name)
                    i += 1
            else:
                flags.append(name)
                i += 1
            continue
        if not t.quoted and text == '--':
            i += 1
            continue
        positional.append(text)
        i += 1
    return SimpleNamespace(positional=positional, named=named, flags=flags, redirects=redirects)


def add_shell_target(lst, kind, raw, cwd):
    p = resolve_shell_path(raw, cwd)
    if p:
        lst.append({'kind': kind, 'path': p})


def get_source_and_destination(a):
    """The sources and the destination of a move or copy: -t/--target-directory, else the last positional word."""
    pos = list(a.positional)
    target = a.named.get('t') or a.named.get('target-directory')
    if target:
        return pos, target
    if len(pos) >= 2:
        return pos[:-1], pos[-1]
    if len(pos) == 1:
        return pos, None
    return [], None


def _script_after_flag(tokens, ni):
    """The command string given to a shell with -c (or eval), or None."""
    for j in range(ni + 1, len(tokens)):
        t = tokens[j]
        if t.op or t.quoted or not re.match(r'(?i)^(-[a-z]*c|-command|/c|/k)$', t.text):
            continue
        parts = []
        k = j + 1
        while k < len(tokens):
            if tokens[k].op:
                k += 2
                continue
            parts.append(tokens[k])
            k += 1
        return _join_parts(parts)
    return None


def _join_parts(parts):
    if len(parts) == 1:
        return parts[0].text
    return ' '.join('"%s"' % p.text if (p.quoted or re.search(r'\s', p.text)) else p.text for p in parts)


def get_shell_targets_from_text(text, cwd, depth):
    out = []
    for tokens in split_shell_words(text):
        ni = command_start(tokens)
        # A redirect in front of the command word still writes.
        k = 0
        while k < min(ni, len(tokens)):
            if tokens[k].op and tokens[k].text in ('>', '>>') and k + 1 < len(tokens):
                add_shell_target(out, 'write', tokens[k + 1].text, cwd)
            k += 2 if tokens[k].op else 1
        if ni >= len(tokens):
            continue
        name = command_name(tokens[ni].text)
        a = read_shell_args(tokens, ni + 1, EXTRA_VALUE_FLAGS.get(name, ()))
        pos = a.positional

        for r in a.redirects:
            add_shell_target(out, 'write', r, cwd)

        if name in ('cd', 'chdir', 'pushd'):
            resolved = resolve_shell_path(pos[0], cwd) if pos else None
            if resolved:
                cwd = resolved
        elif name in ('touch', 'mkdir', 'tee', 'truncate'):
            for raw in pos:
                add_shell_target(out, 'write', raw, cwd)
        elif name == 'dd':
            for t in tokens[ni + 1:]:
                if not t.op and t.text.startswith('of='):
                    add_shell_target(out, 'write', t.text[3:], cwd)
        elif name == 'ln':
            if pos:
                add_shell_target(out, 'write', pos[-1], cwd)
        elif name == 'sed' and any(re.match(r'^(i|in-place|[nsre]+i)', f) for f in a.flags):
            files = pos if ('e' in a.named or 'f' in a.named) else pos[1:]
            for raw in files:
                add_shell_target(out, 'write', raw, cwd)
        elif name == 'perl' and any(re.match(r'^[pnla]*i', f) for f in a.flags):
            for raw in pos:
                add_shell_target(out, 'write', raw, cwd)
        elif name in ('rm', 'rmdir', 'unlink', 'shred'):
            for raw in pos:
                add_shell_target(out, 'delete', raw, cwd)
        elif name == 'find' and 'delete' in a.flags:
            if pos:
                add_shell_target(out, 'delete', pos[0], cwd)
        elif name == 'mv':
            sources, dest = get_source_and_destination(a)
            for raw in sources:
                add_shell_target(out, 'move_from', raw, cwd)
            if dest:
                add_shell_target(out, 'move_to', dest, cwd)
        elif name in ('cp', 'rsync'):
            sources, dest = get_source_and_destination(a)
            for raw in sources:
                add_shell_target(out, 'copy_from', raw, cwd)
            if dest:
                add_shell_target(out, 'copy_to', dest, cwd)
        elif depth < 2 and name in SHELLS:
            script = _script_after_flag(tokens, ni)
            if script is not None:
                out.extend(get_shell_targets_from_text(script, cwd, depth + 1))
        elif depth < 2 and name == 'eval':
            parts = []
            k = ni + 1
            while k < len(tokens):
                if tokens[k].op:
                    k += 2
                    continue
                parts.append(tokens[k])
                k += 1
            if parts:
                out.extend(get_shell_targets_from_text(_join_parts(parts), cwd, depth + 1))
    return out


_WRITERS = re.compile(
    r"""(?:WriteAll(?:Text|Bytes|Lines)|AppendAll(?:Text|Lines))\(\s*['"]([^'"]+)['"]"""
    r"""|\bopen\(\s*['"]([^'"]+)['"]\s*,\s*['"][wa]"""
    r"""|Path\(\s*['"]([^'"]+)['"]\s*\)\s*\.\s*(?:write_text|write_bytes)\(""")
_DELETERS = re.compile(
    r"""(?:os\.(?:remove|unlink|rmdir)|shutil\.rmtree|\[(?:System\.)?IO\.(?:File|Directory)\]::Delete)\(\s*['"]([^'"]+)['"]""")


def get_shell_targets(inp):
    """The write, delete, move and copy targets of a shell call. Calls that write from inside a program are found by their text."""
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    text = text_of(ti.get('command'))
    cwd = resolve_shell_path(text_of(inp.get('cwd')), str(WORKSPACE)) or str(WORKSPACE)
    lst = list(get_shell_targets_from_text(text, cwd, 0))
    for m in _WRITERS.finditer(text):
        raw = m.group(1) or m.group(2) or m.group(3)
        add_shell_target(lst, 'write', raw, cwd)
    for m in _DELETERS.finditer(text):
        add_shell_target(lst, 'delete', m.group(1), cwd)
    return lst


def get_call_targets(inp):
    """paths: the target paths of the call; text: the shell command, or the new file text of a write."""
    tool = text_of(inp.get('tool_name'))
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    paths = []
    text = ''
    if tool in ('Bash', 'PowerShell'):
        text = text_of(ti.get('command'))
    else:
        for field in ('file_path', 'notebook_path', 'path'):
            v = convert_to_guard_path(inp, text_of(ti.get(field)))
            if v:
                paths.append(v)
        if tool == 'Glob':
            v = convert_to_guard_path(inp, text_of(ti.get('pattern')))
            if v:
                paths.append(v)
        parts = [text_of(ti.get('content')), text_of(ti.get('new_string')), text_of(ti.get('new_source'))]
        for e in (ti.get('edits') or []):
            if isinstance(e, dict):
                parts.append(text_of(e.get('new_string')))
        text = '\n'.join(p for p in parts if p)
    return SimpleNamespace(paths=paths, text=text)


def get_write_targets(inp):
    """Every path the call writes, deletes, moves or copies into, as {kind, path}, worked out once per call."""
    if _state['write_targets_for'] is inp and _state['write_targets'] is not None:
        return _state['write_targets']
    if text_of(inp.get('tool_name')) in ('Bash', 'PowerShell'):
        lst = list(get_shell_targets(inp))
    else:
        lst = [{'kind': 'write', 'path': p} for p in get_call_targets(inp).paths]
    _state['write_targets_for'] = inp
    _state['write_targets'] = lst
    return lst


# --- Calls from agents and the main session ---

def get_records_guard_reason(inp):
    """Shared records need the records lock: blocks only when a shared record is the written target of the call."""
    tool = text_of(inp.get('tool_name'))
    if tool not in ('Edit', 'Write', 'NotebookEdit', 'MultiEdit', 'Bash', 'PowerShell'):
        return None
    hit = None
    for t in get_write_targets(inp):
        # The source of a copy is only read; the source of a move is taken away, so it counts.
        if t['kind'] == 'copy_from':
            continue
        rel = get_workspace_relative(t['path'])
        if rel is not None and test_record_path(rel):
            hit = rel
            break
    if not hit:
        return None
    sid = get_hook_session_id(inp)
    if test_records_lock_held(sid):
        return None
    h = get_records_lock_holder()
    if h:
        since = parse_time(h.get('time'))
        who = 'It is held by chat %s since %s; wait and retry.' % (h.get('chat'), since.strftime('%H:%M:%S') if since else '?')
    else:
        who = 'It is free.'
    return ('WORKSPACE GUARD: shared records need the records lock. Blocked: %s is a shared record and this chat does not hold '
            'the records lock. %s Take it with: python3 .machine/scripts/records.py lock ; then re-read %s before editing (another chat may '
            'have changed it). New decision or parked ids come only from records.py add-decision or add-parked. The lock is freed '
            'when this reply ends.' % (hit, who, hit))


def get_route_guard_reason(inp):
    """The rule executor writes only in Building: the reader, executor and reviewer limits (route_limits in guardrails.json)."""
    if not inp.get('agent_id'):
        return None
    agent = text_of(inp.get('agent_type'))
    limits = get_guard_section('route_limits')
    if not limits:
        if agent in ('reader', 'executor', 'reviewer'):
            return 'WORKSPACE GUARD: the guardrails file lacks the route_limits section, so the %s agent is blocked until Rahul fixes the file.' % agent
        return None
    tool = text_of(inp.get('tool_name'))
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    reason = None

    if agent in (limits.get('read_only_agents') or []):
        if tool in (limits.get('read_only_tools') or []):
            reason = 'WORKSPACE GUARD: the %s agent is read only.' % agent
    elif agent in (limits.get('writing_agents') or []):
        folder = text_of(limits.get('writes_only_in'))
        if tool in (limits.get('write_tools') or []):
            target = text_of(ti.get('file_path')) or text_of(ti.get('notebook_path'))
            if target:
                full = posixpath.normpath(target if target.startswith('/') else posixpath.join(text_of(inp.get('cwd')) or str(WORKSPACE), target))
                allowed = posixpath.normpath(posixpath.join(str(WORKSPACE), folder)) + '/'
                in_temp = False
                tmp = tempfile.gettempdir().rstrip('/')
                for sub in (limits.get('also_writes_in_temp') or []):
                    # Claude Code's scratch folder is /tmp/claude-<user id> here (the Windows version used %TEMP%\claude).
                    for name in (str(sub), '%s-%d' % (sub, os.getuid())):
                        if full.startswith(tmp + '/' + name + '/'):
                            in_temp = True
                if not in_temp and not full.startswith(allowed):
                    reason = 'WORKSPACE GUARD: the %s writes only inside %s/. Blocked: %s' % (agent, folder, full)
        if tool in (limits.get('shell_tools') or []):
            for c in (limits.get('blocked_commands') or []):
                cmd = text_of(c.get('command'))
                pat = r'''(^|[\s;&|('"/\\])''' + re.escape(cmd) + r'''(\.exe)?['"]?\s'''
                if re.search(pat, text_of(ti.get('command')), re.I):
                    reason = 'WORKSPACE GUARD: the %s never runs %s; %s.' % (agent, cmd, c.get('why'))
    return reason


def get_worker_folder(inp):
    """The folder a worker writes in, relative to the workspace: .machine/Building/<task> of an orchestrated chat, else Building."""
    d = get_guard_chat_dir(inp)
    if d:
        cfg = get_orchestrate_config(d)
        task = text_of(cfg.get('task'))
        if cfg['on']:
            if re.match(r'^\w[\w. -]*$', task):
                return '.machine/Building/' + task
            return None
    return '.machine/Building'


def test_worker_path_breach(inp):
    """Reason when a write, delete or move lands inside .machine/chats/ or on a shared record, or outside the worker's folder."""
    tool = text_of(inp.get('tool_name'))
    if tool not in ('Write', 'Edit', 'MultiEdit', 'NotebookEdit', 'Bash', 'PowerShell'):
        return None
    folder = get_worker_folder(inp)
    outside = None
    for t in get_write_targets(inp):
        if t['kind'] == 'copy_from':
            continue
        rel = get_workspace_relative(t['path'])
        if rel is None:
            continue
        if re.match(r'(?i)^\.machine/chats(/|$)', rel) or test_record_path(rel):
            return '%s Blocked: %s' % (WORKER_WRITE_REASON, t['path'])
        if not folder:
            if not outside:
                outside = t['path']
            continue
        if not outside and rel.lower() != folder.lower() and not rel.lower().startswith(folder.lower() + '/'):
            outside = t['path']
    if outside and not folder:
        return ("Workers write only inside .machine/Building/<task>/, and this chat's orchestrate.yaml names no task; the orchestrator "
                "sets the task first. Blocked path: %s" % outside)
    if outside:
        return 'Workers write only inside %s/. Blocked path: %s' % (folder, outside)
    return None


def get_worker_guard_reason(inp):
    """Worker guard, calls from a worker."""
    if not inp.get('agent_id'):
        return None
    tool = text_of(inp.get('tool_name'))
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    reason = None
    if re.match(r'^(Write|Edit|MultiEdit|NotebookEdit)$', tool):
        reason = test_worker_path_breach(inp)
    elif re.match(r'^(Bash|PowerShell)$', tool):
        cmd = text_of(ti.get('command'))
        clean = re.sub(r'\d?>&\d|\d?>\s*(/dev/null|\$null|NUL)\b|2>', ' ', cmd)
        if SHELL_WRITE_PATTERN.search(clean):
            atype = text_of(inp.get('agent_type'))
            if atype in ('reader', 'reviewer', 'Explore', 'Plan') or 'Explore' in atype:
                reason = 'Workers of type %s are read only and never write through the shell. Return the content in your answer instead.' % atype
        # The path check runs on every worker shell call, so a command the write pattern does not name is still held
        # to the worker's folder. A .machine/chats/ or record write replaces the read only message.
        breach = test_worker_path_breach(inp)
        if breach and (breach.startswith(WORKER_WRITE_REASON) or not reason):
            reason = breach
    elif tool == 'Skill':
        skill = text_of(ti.get('skill')).strip().lstrip('/')
        skill = re.sub(r'^[^:]*:', '', skill).lstrip('/')
        if skill in ('wrap-up', 'lets-continue', 'route', 'orchestrate'):
            reason = 'Only the orchestrator runs /%s. Report back to the orchestrator instead.' % skill
    if reason:
        return 'WORKSPACE WORKER GUARD: ' + reason
    return None


def get_worker_breach_reason(inp):
    """The backstop check on a finished worker call: the same worker and route checks, no launch check, no state."""
    if not inp.get('agent_id'):
        return None
    return get_worker_guard_reason(inp) or get_route_guard_reason(inp)


def get_unreported_breaches(chat_dir, mark_reported=False):
    """The breach rows of <chat_dir>/hook-events.jsonl not yet reported. breaches.reported holds how many were reported."""
    events = Path(chat_dir) / 'hook-events.jsonl' if chat_dir else None
    if not chat_dir or not events.exists():
        return []
    marker = Path(chat_dir) / 'breaches.reported'
    with agents_mutex('breaches-' + os.path.basename(str(chat_dir))):
        breaches = []
        for line in read_text(events).split('\n'):
            if not re.search(r'"event"\s*:\s*"breach"', line):
                continue
            try:
                row = json.loads(line)
            except Exception:
                continue
            if isinstance(row, dict) and row.get('event') == 'breach':
                breaches.append(row)
        done = 0
        if marker.exists():
            try:
                done = int(read_text(marker).strip())
            except ValueError:
                done = 0
        fresh = breaches[done:] if len(breaches) > done else []
        if mark_reported and fresh:
            write_text(marker, '%d\n' % len(breaches))
        return fresh


def format_breach_message(rows):
    lines = []
    for r in rows:
        target = ('path ' + text_of(r.get('path'))) if r.get('path') else ('command described as: ' + text_of(r.get('description')))
        lines.append('- %s %s used %s, %s. %s' % (r.get('agent_type'), r.get('agent_id'), r.get('tool'), target, r.get('reason')))
    return 'WORKSPACE BACKSTOP: a worker broke a workspace rule and the guard did not stop it in time. Check and undo:\n' + '\n'.join(lines)


def get_launch_guard_reason(inp):
    """Worker launch from the main session of an orchestrated chat (launch_limits in guardrails.json)."""
    if inp.get('agent_id'):
        return None
    if not re.match(r'^(Agent|Task)$', text_of(inp.get('tool_name'))):
        return None
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    reason = None
    sid = get_hook_session_id(inp)
    d = get_chat_dir(sid)
    if d and get_orchestrate_config(d)['on']:
        limits = get_guard_section('launch_limits')
        if not limits:
            return 'WORKSPACE WORKER GUARD: the guardrails file lacks the launch_limits section, so worker launches are blocked until Rahul fixes the file.'
        single = [x for x in (limits.get('one_at_a_time_types') or []) if x]
        allowed = [x for x in (limits.get('parallel_types') or []) if x] + single
        wtype = text_of(ti.get('subagent_type'))
        if not wtype.strip():
            wtype = text_of(limits.get('default_type'))
        if wtype not in allowed:
            names = (', '.join(allowed[:-1]) + ' and ' + allowed[-1]) if len(allowed) > 1 else ''.join(allowed)
            reason = ('In an orchestrated chat only %s run, because the other worker types can write anywhere. Blocked type: %s. '
                      'Launch one of those instead.' % (names, wtype))
        elif wtype in single:
            tool_use_id = text_of(inp.get('tool_use_id')) or uuid.uuid4().hex
            drop_seconds = int(limits.get('pending_drop_seconds') or 20)
            verdict = None
            with agents_mutex(sid):
                agents = get_active_agents(d)
                # A pending row is replaced by the real row when the worker starts, so one still there after the drop age
                # belongs to a launch that never started; it is dropped before counting.
                kept = []
                for a in agents:
                    if text_of(a.get('agent_id')).startswith('pending-'):
                        t = parse_time(a.get('started'))
                        if not t or (dt.datetime.now() - t).total_seconds() > drop_seconds:
                            continue
                    kept.append(a)
                busy = None
                for a in kept:
                    if text_of(a.get('agent_type')) != wtype:
                        continue
                    if busy is None or text_of(busy.get('agent_id')).startswith('pending-'):
                        busy = a
                if busy is not None:
                    set_active_agents(d, kept)
                    if text_of(busy.get('agent_id')).startswith('pending-'):
                        pt = parse_time(busy.get('started'))
                        left = max(1, int(-(-(drop_seconds - (dt.datetime.now() - pt).total_seconds()) // 1)))
                        verdict = 'pending|a launch at %s has not started yet; if it was refused, retry after %d seconds' % (pt.strftime('%H:%M:%S'), left)
                    else:
                        verdict = 'busy'
                else:
                    kept.append({'agent_id': 'pending-' + tool_use_id, 'agent_type': wtype, 'started': cl.now_iso()})
                    set_active_agents(d, kept)
                    verdict = 'ok'
            if verdict.startswith('pending|'):
                reason = verdict[8:]
            elif verdict == 'busy':
                reason = 'One %s runs at a time in an orchestrated chat. Wait for the running %s to finish, then launch the next one.' % (wtype, wtype)
    if reason:
        return 'WORKSPACE WORKER GUARD: ' + reason
    return None


# --- Engine: the rules in .claude/harness/guardrails.json ---

RULE_FIELDS = ('id', 'name', 'tools', 'action', 'reason', 'path_patterns', 'text_patterns', 'exceptions', 'permission_word', 'applies_to', 'check')
RULE_REQUIRED = ('id', 'name', 'tools', 'action', 'reason')


def get_guardrails():
    """Returns SimpleNamespace(rules, broken). broken is None when the file is good, else a plain reason that names the file."""
    path = guardrails_path()

    def fail(why):
        return SimpleNamespace(rules=[], broken='WORKSPACE GUARD: the guardrails file %s is missing or broken (%s). Protected actions stay blocked until Rahul fixes the file.' % (path, why))

    if not path.exists():
        return fail('the file does not exist')
    try:
        cfg = json.loads(path.read_text(encoding='utf-8-sig'))
    except Exception:
        return fail('it is not valid JSON')
    if not isinstance(cfg, dict) or 'rules' not in cfg:
        return fail('it has no rules list')
    if not [r for r in (cfg.get('rules') or []) if r]:
        return fail('its rules list is empty')
    for section in ('route_limits', 'launch_limits'):
        if not cfg.get(section):
            return fail('it has no %s section' % section)

    word_ids = []
    pw = cfg.get('permission_words')
    if isinstance(pw, dict) and pw.get('words'):
        word_ids = [text_of(w.get('id')) for w in pw['words']]
    rules = []
    for r in cfg['rules']:
        label = 'rule %s' % r.get('id') if isinstance(r, dict) and r.get('id') else 'a rule without an id'
        if not isinstance(r, dict) or not r:
            return fail('a rule is empty')
        for n in r:
            if n not in RULE_FIELDS:
                return fail('%s has the unknown field %s' % (label, n))
        for n in RULE_REQUIRED:
            if n not in r:
                return fail('%s lacks the field %s' % (label, n))
        if text_of(r.get('action')) != 'block':
            return fail('%s has an action other than block' % label)
        if not [t for t in (r.get('tools') or []) if t]:
            return fail('%s names no tools' % label)
        if r.get('applies_to') and text_of(r['applies_to']) not in ('main', 'worker', 'all'):
            return fail('%s has an unknown applies_to' % label)
        if r.get('permission_word') and text_of(r['permission_word']) not in word_ids:
            return fail('%s names an unknown permission word' % label)
        if r.get('check') and text_of(r['check']) not in CHECKS:
            return fail('%s names a check that does not exist' % label)
        if not r.get('check') and not [p for p in (r.get('path_patterns') or []) if p] and not [p for p in (r.get('text_patterns') or []) if p]:
            return fail('%s has no patterns' % label)
        for field in ('path_patterns', 'text_patterns', 'exceptions'):
            for p in [p for p in (r.get(field) or []) if p]:
                try:
                    re.compile(text_of(p))
                except re.error:
                    return fail('%s has a pattern in %s that does not compile' % (label, field))
        rules.append(r)
    not_live = []
    lp = cfg.get('live_paths')
    if isinstance(lp, dict):
        for p in [p for p in (lp.get('not_live') or []) if p]:
            try:
                re.compile(text_of(p))
            except re.error:
                return fail('live_paths has a pattern that does not compile')
            not_live.append(text_of(p))
    _state['live_not_live'] = not_live
    return SimpleNamespace(rules=rules, broken=None)


def test_permission_granted(inp, word_id):
    """True only when this chat's permissions.json belongs to this session and holds the word."""
    sid = get_hook_session_id(inp)
    if not sid:
        return False
    d = get_guard_chat_dir(inp)
    if not d:
        return False
    p = get_permissions(d)
    if not isinstance(p, dict):
        return False
    if text_of(p.get('session_id')) != sid:
        return False
    return word_id in (p.get('words') or [])


def get_engine_reason(inp, rules):
    """The reason of the first rule that blocks the call, or None. Sets the engine rule id to that rule's id."""
    _state['engine_rule_id'] = None
    _state['write_targets_for'] = None
    _state['write_targets'] = None
    tool = text_of(inp.get('tool_name'))
    is_worker = bool(inp.get('agent_id'))
    targets = get_call_targets(inp)
    root = str(WORKSPACE).rstrip('/')
    # Each path is tested as it is and relative to the workspace, so a rule can say .machine/archive/ and mean the workspace's own folder.
    forms = []
    for p in targets.paths:
        forms.append(p)
        if p[:len(root)].lower() == root.lower() and (len(p) == len(root) or p[len(root)] == '/'):
            forms.append(p[len(root):].lstrip('/'))
    text = text_of(targets.text).replace('\\', '/')

    for rule in rules:
        if tool not in (rule.get('tools') or []):
            continue
        scope = text_of(rule.get('applies_to')) or 'all'
        if scope == 'main' and is_worker:
            continue
        if scope == 'worker' and not is_worker:
            continue
        exceptions = [e for e in (rule.get('exceptions') or []) if e]
        path_patterns = [p for p in (rule.get('path_patterns') or []) if p]
        text_patterns = [p for p in (rule.get('text_patterns') or []) if p]
        # A rule with no patterns (only a check) is hit by every call to its tools.
        hit = not (path_patterns or text_patterns)
        for f in forms:
            for pat in path_patterns:
                if re.search(pat, f, re.I):
                    if not any(re.search(ex, f, re.I) for ex in exceptions):
                        hit = True
        if not hit and text:
            for pat in text_patterns:
                for m in re.finditer(pat, text):
                    if not any(re.search(ex, m.group(0), re.I) for ex in exceptions):
                        hit = True
        if not hit:
            continue
        reason = text_of(rule.get('reason'))
        if rule.get('check'):
            # A check that fails on its own never blocks; only a reason it returns does.
            try:
                found = CHECKS[text_of(rule['check'])](inp, rule)
            except Exception:
                found = None
            if not found:
                continue
            reason = text_of(found)
        if rule.get('permission_word') and test_permission_granted(inp, text_of(rule['permission_word'])):
            continue
        _state['engine_rule_id'] = text_of(rule.get('id'))
        return reason
    return None


def engine_rule_id():
    return _state['engine_rule_id']


def get_protected_chat_file_reason(inp):
    """Permissions.json, plan-approved, plan-pending and pending-warnings.json in a chat folder come only from Rahul's prompt and the hooks."""
    tool = text_of(inp.get('tool_name'))
    reason = "WORKSPACE GUARD: permissions and plan approvals come only from Rahul's prompt and his plan approval; Claude cannot write them."
    file_pattern = re.compile(r'''(?i)(^|[^\w-])\.machine/chats/[^/\s'"]+/(permissions\.json|plan-approved(?![\w-])|plan-pending(?![\w-])|pending-warnings\.json)''')
    hit = False
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    if tool in ('Write', 'Edit', 'MultiEdit', 'NotebookEdit'):
        for p in get_call_targets(inp).paths:
            if file_pattern.search(p):
                hit = True
    elif tool in ('Bash', 'PowerShell'):
        cmd = text_of(ti.get('command')).replace('\\', '/')
        clean = re.sub(r'\d?>&\d|\d?>\s*(/dev/null|\$null|NUL)\b|2>', ' ', cmd)
        if SHELL_WRITE_PATTERN.search(clean) and file_pattern.search(cmd):
            hit = True
        # Every write target the shell parser finds is tested as well.
        for t in get_write_targets(inp):
            if t['kind'] == 'copy_from':
                continue
            rel = get_workspace_relative(t['path'])
            if rel is not None and file_pattern.search(rel.replace('\\', '/')):
                hit = True
        scripts = r'(?:plan-approval|permission-words)\.(?:py|ps1)'
        pipe_into = r'''\|\s*(?:(?:python3?|powershell|pwsh)(?:\.exe)?\b[^|;&\r\n]*?)?['"]?[^\s|;&]*?''' + scripts
        redirect_into = scripts + r'[^|;&\r\n]*<'
        if re.search(pipe_into, cmd) or re.search('(?i)' + redirect_into, cmd):
            hit = True
    if not hit:
        return None
    _state['engine_rule_id'] = 'GUARD-32, GUARD-33'
    return reason


def test_protected_tool(tool, from_worker):
    """The protected actions of the fail closed rule: writes, shell, browser actions, worker launches and any worker call."""
    if from_worker:
        return True
    return bool(re.match(r'^(Write|Edit|MultiEdit|NotebookEdit|Bash|PowerShell|Agent|Task)$', tool)
                or re.match(r'(?i)^mcp__.*(click|type|form|upload|fill)', tool))


# --- Rule checks: the named checks that rules call through their "check" field ---

def test_em_dash_write(inp, rule):
    """No em dashes in written files: the new text of a write, or a shell command that writes, holds an em dash."""
    dash = '\u2014'
    is_shell = text_of(inp.get('tool_name')) in ('Bash', 'PowerShell')
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    text = text_of(ti.get('command')) if is_shell else text_of(get_call_targets(inp).text)
    if not text or dash not in text:
        return None
    for t in get_write_targets(inp):
        if t['kind'] != 'write':
            continue
        rel = get_workspace_relative(t['path'])
        if rel is not None and re.match(r'(?i)^(conversations|repos|\.machine/archive)(/|$)', rel):
            continue
        shown = rel if rel is not None else t['path']
        return ('WORKSPACE GUARD: no em dashes in files. The new text for %s holds an em dash; write a comma, a colon or a full stop '
                'instead. Nothing lifts this rule.' % shown)
    return None


def find_git_write(text, depth=0):
    """The first git or GitHub command in the text that writes, as {command, words}, or None. words: the permission words that lift it."""
    git_writes = ('add', 'commit', 'rm', 'mv', 'reset', 'clean', 'restore', 'merge', 'rebase', 'cherry-pick', 'revert', 'pull')
    gh_write_words = ('create', 'merge', 'close', 'edit', 'comment', 'review', 'delete', 'fork', 'reopen', 'ready', 'transfer', 'rename',
                      'archive', 'upload', 'sync', 'cancel', 'rerun', 'lock', 'unlock')
    for tokens in split_shell_words(text):
        ni = command_start(tokens)
        if ni >= len(tokens):
            continue
        name = command_name(tokens[ni].text)
        if name == 'git':
            j = ni + 1
            while j < len(tokens):
                w = tokens[j].text
                if tokens[j].op:
                    j += 2
                    continue
                if w in ('-C', '-c', '--git-dir', '--work-tree', '--namespace'):
                    j += 2
                    continue
                if w.startswith('-'):
                    j += 1
                    continue
                break
            if j >= len(tokens):
                continue
            sub = tokens[j].text.lower()
            rest = [tokens[k].text for k in range(j + 1, len(tokens)) if not tokens[k].op]
            if sub == 'push':
                return {'command': 'git push', 'words': ['push']}
            if sub == 'clone':
                return {'command': 'git clone', 'words': ['commit', 'push']}
            if sub in git_writes:
                return {'command': 'git ' + sub, 'words': ['commit']}
            if sub == 'stash' and (not rest or rest[0] not in ('list', 'show')):
                return {'command': 'git stash', 'words': ['commit']}
            if sub == 'checkout':
                of_file = any(r == '--' or re.search(r'[/\\.]', r) or r in ('-f', '--force') for r in rest)
                if of_file:
                    return {'command': 'git checkout of a file', 'words': ['commit']}
        elif name == 'gh':
            a = read_shell_args(tokens, ni + 1, ('x', 'method', 'f', 'field', 'raw-field', 'h', 'header', 'input', 'q', 'jq', 't',
                                                'template', 'repo', 'r', 'title', 'body', 'b'))
            pos = a.positional
            if len(pos) >= 2 and (pos[1] in gh_write_words or pos[1] == 'clone'):
                return {'command': 'gh %s %s' % (pos[0], pos[1]), 'words': ['commit', 'push']}
            if len(pos) >= 1 and pos[0] == 'api':
                method = a.named.get('x') or a.named.get('method') or 'GET'
                if method != 'GET' or any(k in a.named for k in ('f', 'field', 'raw-field', 'input')):
                    return {'command': 'gh api write', 'words': ['commit', 'push']}
        elif depth < 2 and name in SHELLS:
            script = _script_after_flag(tokens, ni)
            if script is not None:
                found = find_git_write(script, depth + 1)
                if found:
                    return found
        elif depth < 2 and name == 'eval':
            parts = [t for t in tokens[ni + 1:] if not t.op]
            if parts:
                found = find_git_write(_join_parts(parts), depth + 1)
                if found:
                    return found
    return None


def test_git_write(inp, rule):
    """Git is Rahul's: git writes, git clone and GitHub writes. A push needs the push word; the rest need the commit word."""
    ti = inp.get('tool_input') if isinstance(inp.get('tool_input'), dict) else {}
    found = find_git_write(text_of(ti.get('command')), 0)
    if not found:
        return None
    for w in found['words']:
        if test_permission_granted(inp, w):
            return None
    lift = ' or '.join('"%s"' % w for w in found['words'])
    return "WORKSPACE GUARD: git is Rahul's. Blocked: %s. Rahul lifts this for one reply with the word %s." % (found['command'], lift)


def test_live_write(inp, rule):
    """Build in Building first: a write, a move into or a copy into a live path. The shared records follow the records lock instead."""
    for t in get_write_targets(inp):
        if t['kind'] not in ('write', 'move_to', 'copy_to'):
            continue
        rel = get_workspace_relative(t['path'])
        if rel is None or test_record_path(rel):
            continue
        if not test_live_path(t['path']):
            continue
        return ('WORKSPACE GUARD: build in Building first. %s is a live path. Build the file in .machine/Building/<task>/ and wait until '
                'Rahul says "place them" (or /place).' % rel)
    return None


def test_live_delete(inp, rule):
    """Deleting a live file needs the delete word. Moves and overwrites need no word (the place word was removed 2026-11-06)."""
    for t in get_write_targets(inp):
        if not test_live_path(t['path']):
            continue
        rel = get_workspace_relative(t['path'])
        if t['kind'] == 'delete':
            if test_permission_granted(inp, 'delete'):
                continue
            return ('WORKSPACE GUARD: deleting a live file needs Rahul\'s word. %s is a live path. Rahul lifts this with "delete it" '
                    '(or /delete).' % rel)
    return None


def test_human_write(inp, rule):
    """brain/HUMAN is Rahul's: any write, delete, move or copy-into that touches it. Nothing lifts it."""
    for t in get_write_targets(inp):
        if t['kind'] not in ('write', 'delete', 'move_from', 'move_to', 'copy_to'):
            continue
        rel = get_workspace_relative(t['path'])
        if rel is None or not re.match(r'(?i)^brain/HUMAN(/|$)', rel):
            continue
        return ("WORKSPACE GUARD: brain/HUMAN is Rahul's. %s is inside it. Claude reads and copies out of HUMAN, never writes, edits, "
                "deletes or moves anything there. Work in brain/MACHINE instead. Nothing lifts this rule." % rel)
    return None


def get_session_tasks(chat_dir):
    """The tasks line of a chat's session.yaml as a list of lower case names."""
    sf = Path(chat_dir) / 'session.yaml'
    if not sf.is_file():
        return []
    names = []
    try:
        for item in get_yaml_block(sf.read_text(encoding='utf-8', errors='replace'), 'tasks'):
            for n in text_of(item).split(','):
                n = n.strip().strip('"\'')
                if n:
                    names.append(n.lower())
    except Exception:
        pass
    return names


def test_typed_approval(d):
    """True when the chat folder holds a plan-approved file whose approved_by is exactly the value permission-words writes."""
    rec = cl.get_plan_approved(d)
    return isinstance(rec, dict) and text_of(rec.get('approved_by')) == 'Rahul typed plan approved'


def test_plan_approved(inp, rule):
    """Plan approved before building: a write into .machine/Building/<task>/ needs the chat's plan-approved file."""
    hit = None
    for t in get_write_targets(inp):
        if t['kind'] not in ('write', 'move_to', 'copy_to'):
            continue
        rel = get_workspace_relative(t['path'])
        if rel is not None and re.match(r'(?i)^\.machine/Building/.+', rel):
            hit = rel
            break
    if not hit:
        return None
    d = get_guard_chat_dir(inp)
    if d and test_typed_approval(d):
        return None
    # A chat that continues an approved task: the task of the target is named in this chat's session.yaml tasks list and
    # another chat naming the same task holds a plan-approved file that Rahul typed.
    m = re.match(r'(?i)^\.machine/Building/([^/]+)', hit)
    if d and m:
        task = m.group(1).lower()
        if task in get_session_tasks(d):
            for other in CHATS_DIR.iterdir():
                if not other.is_dir() or str(other).lower() == d.lower():
                    continue
                if test_typed_approval(other) and task in get_session_tasks(other):
                    return None
    return ('WORKSPACE GUARD: plan first. %s is inside Building and this chat has no approved plan. Show Rahul the plan in plan mode; '
            'it counts as approved only when Rahul types "plan approved". A chat that continues an approved task names its Building '
            'folder in the tasks list of its session.yaml.' % hit)


def get_staged_files(placement_path):
    """The files that placement.yaml lists with a status starting with staged, as written in the file."""
    staged = []
    last = ''
    for line in Path(placement_path).read_text(encoding='utf-8', errors='replace').splitlines():
        if re.match(r'^\s*#', line):
            continue
        m = re.search(r'(?i)\bfile:\s*([^,}]+)', line)
        if m:
            last = m.group(1).strip()
        if re.search(r'(?i)\bstatus:\s*staged\b', line):
            staged.append(last)
    return staged


def test_staged_folder_move(inp, rule):
    """A move or copy of a .machine/Building/<task>/ folder out of Building is blocked while its placement.yaml lists a staged file."""
    tasks = []
    leaves = False
    for t in get_write_targets(inp):
        rel = get_workspace_relative(t['path'])
        # A destination that is a live path is a placement; only a destination that is not live and not inside Building
        # (the archive or outside the workspace) is a folder leaving Building.
        if t['kind'] in ('move_to', 'copy_to') and (rel is None or not re.match(r'(?i)^\.machine/Building(/|$)', rel)) and not test_live_path(t['path']):
            leaves = True
        if t['kind'] in ('move_from', 'copy_from') and rel is not None:
            m = re.match(r'(?i)^\.machine/Building/([^/]+)', rel)
            if m:
                tasks.append(m.group(1))
    if not leaves:
        return None
    for task in dict.fromkeys(tasks):
        placement = WORKSPACE / '.machine' / 'Building' / task / 'placement.yaml'
        if not placement.is_file():
            continue
        staged = get_staged_files(placement)
        if staged:
            return ('WORKSPACE GUARD: a folder with a staged file stays in Building. .machine/Building/%s still has staged files in '
                    'placement.yaml: %s. Place them first; nothing lifts this rule.' % (task, ', '.join(staged)))
    return None


def test_handoff_scope(inp, rule):
    """HANDOFF is written only by scoped chats: session.yaml scope is job-hunt, content-creation or workspace."""
    hit = False
    for t in get_write_targets(inp):
        if t['kind'] not in ('write', 'move_to', 'copy_to'):
            continue
        rel = get_workspace_relative(t['path'])
        if rel is not None and rel.lower() == 'handoff.md':
            hit = True
            break
    if not hit:
        return None
    scope = None
    d = get_guard_chat_dir(inp)
    if d:
        sf = Path(d) / 'session.yaml'
        if sf.is_file():
            scope = get_yaml_value(sf.read_text(encoding='utf-8', errors='replace'), 'scope')
    if scope in ('job-hunt', 'content-creation', 'workspace'):
        return None
    shown = scope if scope else 'not set'
    return ("WORKSPACE GUARD: .machine/HANDOFF.md is written only by scoped chats. This chat's scope is %s. Set scope in session.yaml to "
            "job-hunt, content-creation or workspace when the chat changes project state." % shown)


CHECKS = {
    'Test-EmDashWrite': test_em_dash_write,
    'Test-GitWrite': test_git_write,
    'Test-LiveWrite': test_live_write,
    'Test-LiveDelete': test_live_delete,
    'Test-HumanWrite': test_human_write,
    'Test-PlanApproved': test_plan_approved,
    'Test-StagedFolderMove': test_staged_folder_move,
    'Test-HandoffScope': test_handoff_scope,
}
