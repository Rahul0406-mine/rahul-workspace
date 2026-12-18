#!/usr/bin/env python3
"""close-check.py: Stop hook.

Ends this reply's permission (deletes .machine/chats/<chat>/permissions.json) and checks that the record rules were kept:
HANDOFF layout and size, state.yaml kept current, no em dash or one-letter code label in the reply, scope recorded,
plan files present, new files named in .machine/workspace.yaml, replaced decisions archived.
Each failed check adds one plain sentence to .machine/chats/<chat>/pending-warnings.json (permission-words.py hands them over
at the next prompt, once) and one row in changes.jsonl. A hook at Stop can never block, so this only warns.
It prints nothing, skips worker calls and idle wrap-up runs, never creates a chat folder and always exits 0.
"This reply" means everything at or after the time of the latest prompt from Rahul in the transcript
(the last ten minutes when that time cannot be found).
"""
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

from chat_lib import (WORKSPACE, add_json_line, add_pending_warnings, get_chat_dir, get_hook_session_id, get_yaml_block,
                      get_yaml_value, now_text, parse_time, read_hook_input, read_text, remove_permissions, text_of)

EM_DASH = '—'


def get_user_text(entry):
    """The text of a real prompt from Rahul, or None for a tool result, a meta line or an empty line."""
    if entry.get('isMeta'):
        return None
    msg = entry.get('message')
    c = msg.get('content') if isinstance(msg, dict) else None
    if isinstance(c, str):
        return c if c.strip() else None
    parts = c if isinstance(c, list) else []
    if any(isinstance(p, dict) and p.get('type') == 'tool_result' for p in parts):
        return None
    texts = [text_of(p.get('text')) for p in parts if isinstance(p, dict) and p.get('type') == 'text']
    if not texts:
        return None
    return '\n'.join(texts)


def read_transcript_tail(path, max_lines=3000, max_bytes=8388608):
    """The last lines of a file as a list; empty when the file is missing or cannot be read."""
    try:
        with open(path, 'rb') as f:
            f.seek(0, os.SEEK_END)
            length = f.tell()
            start = max(0, length - max_bytes)
            f.seek(start)
            buf = f.read()
        if start > 0:
            # Drop the first partial line: begin after the first line feed.
            nl = buf.find(b'\n')
            if nl < 0:
                return []
            buf = buf[nl + 1:]
        lines = [l for l in buf.decode('utf-8', 'replace').splitlines() if l != '']
        return lines[-max_lines:]
    except Exception:
        return []


def get_reply_from_transcript(path):
    """Time of the latest prompt and the assistant text after it, from the last 3000 lines of the transcript."""
    result = {'prompt_time': None, 'text': ''}
    if not path or not os.path.isfile(path):
        return result
    lines = read_transcript_tail(path)
    idx = -1
    for i in range(len(lines) - 1, -1, -1):
        l = lines[i]
        if not re.search(r'"type":\s*"user"', l) or re.search(r'"type":\s*"tool_result"', l):
            continue
        try:
            e = json.loads(l)
        except Exception:
            continue
        if get_user_text(e) is None:
            continue
        t = parse_time(e.get('timestamp'))
        if t:
            result['prompt_time'] = t
            idx = i
            break
    if idx < 0:
        return result
    chunks = []
    for i in range(idx + 1, len(lines)):
        if not re.search(r'"type":\s*"assistant"', lines[i]):
            continue
        try:
            e = json.loads(lines[i])
        except Exception:
            continue
        content = (e.get('message') or {}).get('content') if isinstance(e.get('message'), dict) else None
        for part in (content if isinstance(content, list) else []):
            if isinstance(part, dict) and part.get('type') == 'text' and part.get('text'):
                chunks.append(str(part['text']))
    result['text'] = '\n'.join(chunks)
    return result


def get_rows(path):
    """Parsed rows of a JSONL file; lines that do not parse are skipped."""
    rows = []
    p = Path(path)
    if not p.exists():
        return rows
    for l in p.read_text(encoding='utf-8', errors='replace').splitlines():
        if not l.strip():
            continue
        try:
            rows.append(json.loads(l))
        except Exception:
            pass
    return rows


def to_slash(path):
    return str(path).replace('\\', '/').rstrip('/')


def get_relative_path(path):
    """Path relative to the workspace root with forward slashes, or None when outside the workspace."""
    root = to_slash(WORKSPACE)
    p = to_slash(path)
    if p.lower().startswith(root.lower() + '/'):
        return p[len(root) + 1:]
    return None


def modified_since(path, since):
    p = Path(path)
    if not p.exists():
        return False
    return dt.datetime.fromtimestamp(p.stat().st_mtime) >= since


def check():
    if os.environ.get('IDLE_WRAPUP_SESSION'):
        return
    inp = read_hook_input()
    if not inp:
        return
    if inp.get('agent_id'):
        return
    session_id = get_hook_session_id(inp)
    if not session_id:
        return
    d = get_chat_dir(session_id)
    if not d:
        return

    # A permission lasts one reply: it ends here.
    remove_permissions(d)

    warnings = []
    changes_path = Path(d) / 'changes.jsonl'
    state_path = Path(d) / 'state.yaml'
    reply = None
    since = None
    reply_rows = []
    all_rows = []
    dir_slash = to_slash(d)

    try:
        reply = get_reply_from_transcript(text_of(inp.get('transcript_path')))
        since = reply['prompt_time']
    except Exception:
        pass
    if not since:
        since = dt.datetime.now() - dt.timedelta(minutes=10)

    try:
        all_rows = [r for r in get_rows(changes_path) if isinstance(r, dict)]
        for r in all_rows:
            t = parse_time(r.get('time'))
            if t and t >= since:
                reply_rows.append(r)
    except Exception:
        pass

    # Rows that name a file (Write, Edit and similar tools), as opposed to commands and hook notes.
    file_rows = [r for r in reply_rows if r.get('path')]
    state_text = read_text(state_path)

    # HANDOFF layout and size.
    try:
        handoff = WORKSPACE / '.machine/HANDOFF.md'
        named = any('.machine/HANDOFF.md' in (text_of(r.get('path')) + ' ' + text_of(r.get('description'))) for r in reply_rows)
        if handoff.exists() and (named or modified_since(handoff, since)):
            template = WORKSPACE / '.claude' / 'templates' / 'handoff.template.md'
            want = [l for l in re.split(r'\r?\n', read_text(template)) if l.startswith('## ')]
            lines = handoff.read_text(encoding='utf-8', errors='replace').splitlines()
            have = [l for l in lines if l.startswith('## ')]
            if '|'.join(want) != '|'.join(have):
                warnings.append('.machine/HANDOFF.md does not have the same section headings, in the same order, as the handoff template; restore the template layout.')
            if len(lines) > 80:
                warnings.append('.machine/HANDOFF.md has %d lines; the limit is 80, so shorten it.' % len(lines))
    except Exception:
        pass

    # state.yaml kept current.
    try:
        other = [r for r in file_rows if not to_slash(r['path']).lower().startswith(dir_slash.lower() + '/')]
        if other and not modified_since(state_path, since):
            warnings.append('Files changed in this reply but state.yaml was not updated; overwrite the chat state.yaml now.')
    except Exception:
        pass

    # state.yaml schema and the wrap-up fact audit (only when this reply wrote state.yaml).
    try:
        if state_text and modified_since(state_path, since):
            keys = re.findall(r'^([A-Za-z_]+):', state_text, re.M)
            dup = sorted({k for k in keys if keys.count(k) > 1})
            if dup:
                warnings.append('state.yaml repeats top-level keys (' + ', '.join(dup) + '); keep each key once.')
            alias = [k for k in ('decision_ids', 'parked_ids') if k in keys]
            if alias:
                warnings.append('state.yaml uses ' + ', '.join(alias) + '; rename to decisions and parked.')
            wrapped = get_yaml_value(state_text, 'ended')
            audit = get_yaml_value(state_text, 'fact_audit') or ''
            if wrapped and not audit.startswith('complete') and not audit.startswith('incomplete'):
                warnings.append('This chat was wrapped but state.yaml has no fact_audit line; re-read Rahul\'s messages against facts and HANDOFF, then write fact_audit: complete or incomplete with the reason.')
            elif wrapped and audit.startswith('complete') and 'facts:' not in state_text:
                warnings.append('fact_audit says complete but state.yaml has no facts list; add the facts Rahul stated, or write fact_audit: incomplete.')
    except Exception:
        pass

    # Em dashes and codes in the reply.
    try:
        if reply and reply['text']:
            plain = re.sub(r'(?s)```.*?```', ' ', reply['text'])
            plain = re.sub(r'`[^`\r\n]*`', ' ', plain)
            if EM_DASH in plain:
                warnings.append('The last reply contained an em dash; rewrite with a comma, colon or full stop.')
            if re.search(r'\b[A-Z][0-9]{1,2}\b', plain):
                warnings.append('The last reply contained a short code label such as A1; name the thing in plain words.')
    except Exception:
        pass

    # Scope recorded and off-scope noted.
    try:
        scope = get_yaml_value(read_text(Path(d) / 'session.yaml'), 'scope')
        real_rows = [r for r in all_rows if r.get('tool') not in ('Stop', 'UserPromptSubmit')]
        if scope:
            if scope not in ('job-hunt', 'content-creation', 'workspace', 'off-scope'):
                warnings.append("The chat scope in session.yaml is '%s'; it must be job-hunt, content-creation, workspace or off-scope." % scope)
            elif scope == 'off-scope' and not re.search(r'(?i)off scope', state_text):
                warnings.append('The chat scope is off-scope but state.yaml has no "off scope" line saying what changed.')
        elif real_rows:
            warnings.append('The chat has changed files but the scope in session.yaml is empty; set it to job-hunt, content-creation, workspace or off-scope.')
    except Exception:
        pass

    # Plan files named in state.yaml exist.
    try:
        missing = []
        for item in get_yaml_block(state_text, 'plans'):
            m = re.search(r'file:\s*"?([^,}\s"]+)', item)
            if not m:
                continue
            f = m.group(1)
            if not (WORKSPACE / f).exists() and not (Path(d) / f).exists():
                missing.append(f)
        if missing:
            warnings.append('state.yaml names a plan file that does not exist: ' + ', '.join(missing) + '; save the plan file or remove the entry.')
    except Exception:
        pass

    # Workspace map: new files written this reply are named in .machine/workspace.yaml.
    try:
        map_text = read_text(WORKSPACE / '.machine/workspace.yaml')
        map_lines = re.split(r'\r?\n', map_text)
        unnamed = []
        for row in [r for r in reply_rows if r.get('tool') == 'Write' and r.get('path')]:
            rel = get_relative_path(text_of(row['path']))
            if not rel:
                continue
            if re.match(r'(?i)^(\.machine/(Building|chats|archive)|conversations|repos)/', rel):
                continue
            # The whole path counts only as a whole path, not as the start or end of a longer name or path.
            if re.search(r'(?<![\w./-])' + re.escape(rel) + r'(?![\w/-]|\.\w)', map_text, re.I):
                continue
            # The map is nested: a folder key (relative folder path, a slash and a colon) with the file name and a colon
            # on a line inside that folder's block (the lines indented deeper than the folder key line).
            slash = rel.rfind('/')
            if slash > 0:
                folder_key = (rel[:slash + 1] + ':').lower()
                file_key = (rel[slash + 1:] + ':').lower()
                found = False
                for i, line in enumerate(map_lines):
                    if found:
                        break
                    if not line.lstrip().lower().startswith(folder_key):
                        continue
                    indent = len(line) - len(line.lstrip())
                    for j in range(i + 1, len(map_lines)):
                        if not map_lines[j].strip():
                            continue
                        inner = len(map_lines[j]) - len(map_lines[j].lstrip())
                        if inner <= indent:
                            break
                        if map_lines[j].lstrip().lower().startswith(file_key):
                            found = True
                            break
                if found:
                    continue
            if rel not in unnamed:
                unnamed.append(rel)
        if unnamed:
            warnings.append('Files written this reply are not named in .machine/workspace.yaml: ' + ', '.join(unnamed) + '; add them to the map if they are new.')
    except Exception:
        pass

    # Replaced decisions have a line in the decisions archive.
    try:
        decisions = WORKSPACE / '.machine/decisions.jsonl'
        named = any(re.search(r'decisions\.jsonl$', text_of(r.get('path'))) for r in reply_rows)
        if decisions.exists() and (named or modified_since(decisions, since)):
            archive_text = read_text(WORKSPACE / '.machine' / 'archive' / 'records' / 'decisions-archive.jsonl')
            not_archived = []
            for dec in get_rows(decisions):
                if not isinstance(dec, dict):
                    continue
                # Only decision ids count: older lines hold free text that names no archived line. A partial replacement
                # ("DEC-100 (Last conversation part only)") keeps the old line live, so that id alone is not checked.
                sup = dec.get('supersedes')
                for old in (sup if isinstance(sup, list) else [sup]):
                    if old is None:
                        continue
                    old = str(old)
                    for m in re.finditer(r'\bDEC-\d+\b', old):
                        after = old[m.end():]
                        if re.match(r'^\s*\([^)]*\bpart only\b[^)]*\)', after):
                            continue
                        if not re.search(r'"id"\s*:\s*"' + re.escape(m.group(0)) + '"', archive_text) and m.group(0) not in not_archived:
                            not_archived.append(m.group(0))
            if not_archived:
                warnings.append('Decisions replaced in .machine/decisions.jsonl are not yet in the decisions archive: ' + ', '.join(not_archived) + '; move each replaced line there.')
    except Exception:
        pass

    if warnings:
        add_pending_warnings(d, warnings)
        now = now_text()
        for w in warnings:
            add_json_line(changes_path, {'time': now, 'tool': 'Stop', 'description': 'close check: ' + w})


try:
    check()
except Exception:
    pass
sys.exit(0)
