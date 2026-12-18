"""chat_lib.py: shared helpers for the per-chat folder hooks (Linux port of chat-lib.ps1).

Import it from a hook with: from chat_lib import *
Everything here uses only the Python standard library. Paths are found from this file's own
location, so the workspace can live anywhere. Set WORKSPACE_ROOT to point the hooks at another
copy of the workspace (used by tests).
"""
import contextlib
import datetime as dt
import fcntl
import hashlib
import json
import os
import random
import re
import shutil
import signal
import sys
import tempfile
import time
import uuid
from pathlib import Path
from types import SimpleNamespace

HOOKS_DIR = Path(__file__).resolve().parent
WORKSPACE = Path(os.environ.get('WORKSPACE_ROOT') or HOOKS_DIR.parent.parent).resolve()
CHATS_DIR = WORKSPACE / '.machine' / 'chats'

# Wrap-up's own last commands are logged just after it marks the chat wrapped; changes later than
# this count as new work.
WRAP_GRACE_MINUTES = 3
RECORDS_LOCK_STALE_MINUTES = 20
# Chats whose last change is before this time predate the wrapped field and are never listed as
# unwrapped. Set when the records lock went live.
SWEEP_SINCE = dt.datetime(2026, 10, 16, 6, 24, 56)


# --- Basic input and output ---

def read_hook_input():
    """The hook event Claude Code passes as JSON on stdin, or None."""
    try:
        raw = sys.stdin.buffer.read().decode('utf-8', 'replace').lstrip('﻿')
        if raw.strip():
            data = json.loads(raw)
            if isinstance(data, dict):
                return data
    except Exception:
        pass
    return None


def out(text):
    """Writes text to stdout as UTF-8 and flushes."""
    sys.stdout.buffer.write(str(text).encode('utf-8'))
    sys.stdout.flush()


def out_json(obj):
    out(json.dumps(obj, separators=(',', ':'), ensure_ascii=False))


def to_json(obj):
    return json.dumps(obj, separators=(',', ':'), ensure_ascii=False)


def write_text(path, text):
    Path(path).write_text(text, encoding='utf-8', newline='')


def read_text(path):
    try:
        return Path(path).read_text(encoding='utf-8', errors='replace')
    except Exception:
        return ''


def add_json_line(path, obj):
    line = to_json(obj) + '\n'
    with open(path, 'ab') as f:
        f.write(line.encode('utf-8'))


def read_json_file(path):
    try:
        return json.loads(Path(path).read_text(encoding='utf-8-sig'))
    except Exception:
        return None


def now_text():
    return dt.datetime.now().strftime('%Y-%m-%dT%H:%M:%S')


def now_iso():
    return dt.datetime.now().astimezone().isoformat()


def sha256_text(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def sget(obj, *keys):
    """Safe nested get: returns None when any step is missing or not a dict."""
    cur = obj
    for k in keys:
        if isinstance(cur, dict):
            cur = cur.get(k)
        else:
            return None
    return cur


def text_of(value):
    return '' if value is None else str(value)


# --- Time ---

_TIME_RE = re.compile(r'(\d{4})-(\d{2})-(\d{2})(?:[T ](\d{2}):(\d{2})(?::(\d{2})(?:\.(\d+))?)?)?\s*(Z|[+-]\d{2}:\d{2})?')


def parse_time(value):
    """First date and time inside a value, as a naive local datetime; None when there is none."""
    if not value:
        return None
    if isinstance(value, dt.datetime):
        return value
    m = _TIME_RE.search(str(value))
    if not m:
        return None
    try:
        y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
        hh = int(m.group(4) or 0)
        mi = int(m.group(5) or 0)
        ss = int(m.group(6) or 0)
        micro = int((m.group(7) or '0')[:6].ljust(6, '0'))
        stamp = dt.datetime(y, mo, d, hh, mi, ss, micro)
        tz = m.group(8)
        if tz:
            if tz == 'Z':
                aware = stamp.replace(tzinfo=dt.timezone.utc)
            else:
                sign = 1 if tz[0] == '+' else -1
                offset = dt.timedelta(hours=int(tz[1:3]), minutes=int(tz[4:6]))
                aware = stamp.replace(tzinfo=dt.timezone(sign * offset))
            return aware.astimezone().replace(tzinfo=None)
        return stamp
    except Exception:
        return None


def minutes_since(stamp):
    return (dt.datetime.now() - stamp).total_seconds() / 60.0


def file_mtime(path):
    return dt.datetime.fromtimestamp(os.stat(path).st_mtime)


# --- Chat folders ---

def get_chat_dir(session_id, create=False):
    """Finds the chat folder by the id line in its session.yaml, so the folder can be renamed freely."""
    if not session_id:
        return None
    needle = 'id: ' + session_id
    if CHATS_DIR.is_dir():
        for d in sorted(p for p in CHATS_DIR.iterdir() if p.is_dir()):
            sf = d / 'session.yaml'
            try:
                if sf.is_file() and needle in sf.read_text(encoding='utf-8', errors='replace'):
                    return str(d)
            except Exception:
                continue
    if not create:
        return None
    short = session_id[:8]
    d = CHATS_DIR / (dt.datetime.now().strftime('%Y-%m-%d') + '-' + short)
    d.mkdir(parents=True, exist_ok=True)
    return str(d)


def rename_chat_dir(dir_path, title):
    """Renames .machine/chats/<date>-<anything> to .machine/chats/<date>-<title>. Returns the new path."""
    leaf = os.path.basename(str(dir_path))
    date = leaf[:10]
    target = CHATS_DIR / (date + '-' + title)
    if str(dir_path) == str(target):
        return str(dir_path)
    if target.exists():
        target = Path(str(target) + '-' + str(random.randint(0, 998)))
    os.rename(str(dir_path), str(target))
    return str(target)


def _tail_bytes(path, limit):
    with open(path, 'rb') as f:
        f.seek(0, os.SEEK_END)
        size = f.tell()
        take = min(size, limit)
        f.seek(size - take)
        return f.read(take)


def usage_total(entry):
    u = sget(entry, 'message', 'usage')
    if not isinstance(u, dict):
        return None
    return (int(u.get('input_tokens') or 0) + int(u.get('cache_read_input_tokens') or 0)
            + int(u.get('cache_creation_input_tokens') or 0))


def get_context_tokens(transcript_path):
    """Current context size = input + cache read + cache write of the last assistant reply."""
    if not transcript_path or not os.path.isfile(transcript_path):
        return 0
    try:
        data = _tail_bytes(transcript_path, 400000).decode('utf-8', 'replace')
    except Exception:
        return 0
    for line in reversed(data.split('\n')):
        if '"type":"assistant"' not in line or '"usage"' not in line:
            continue
        try:
            e = json.loads(line)
        except Exception:
            continue
        total = usage_total(e)
        if total is not None:
            return total
    return 0


def get_peak_context_tokens(transcript_path):
    """Largest context size over all assistant replies in a transcript; 0 if none."""
    if not transcript_path or not os.path.isfile(transcript_path):
        return 0
    peak = 0
    try:
        with open(transcript_path, 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                if '"type":"assistant"' not in line or '"usage"' not in line:
                    continue
                try:
                    e = json.loads(line)
                except Exception:
                    continue
                n = usage_total(e)
                if n is not None and n > peak:
                    peak = n
    except Exception:
        return 0
    return peak


# --- Idle wrap-up helpers (idle-arm, idle-wait, idle-cancel) ---

def is_headless():
    """True inside the automatic idle wrap-up run. Chat hooks do nothing there."""
    return bool(os.environ.get('IDLE_WRAPUP_RUNNING'))


def process_alive(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    except Exception:
        return False


def get_idle_waiter(pid):
    """Returns the pid only if it is a live idle-wait.py, so a reused process id is never matched."""
    try:
        pid = int(pid)
    except Exception:
        return None
    try:
        cmd = Path('/proc/%d/cmdline' % pid).read_bytes().decode('utf-8', 'replace')
    except Exception:
        return None
    return pid if 'idle-wait.py' in cmd else None


def stop_idle_waiter(dir_path):
    """Ends this chat's waiting process and deletes its timer."""
    timer = Path(dir_path) / 'idle-timer.json'
    t = read_json_file(timer)
    if isinstance(t, dict) and get_idle_waiter(t.get('waiter_pid')):
        try:
            os.kill(int(t['waiter_pid']), signal.SIGKILL)
        except Exception:
            pass
    try:
        timer.unlink()
    except FileNotFoundError:
        pass
    except Exception:
        pass


def test_idle_lock_stale(lock, stale_minutes=30):
    """A lock is stale when unreadable, older than stale_minutes, or its process is gone."""
    lock = Path(lock)
    if not lock.exists():
        return False
    l = read_json_file(lock)
    if not isinstance(l, dict) or not l.get('pid') or not l.get('time'):
        return True
    stamp = parse_time(l['time'])
    if stamp is None or minutes_since(stamp) > stale_minutes:
        return True
    return not process_alive(l['pid'])


def _create_exclusive(path, body_bytes):
    fd = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o644)
    try:
        os.write(fd, body_bytes)
    finally:
        os.close(fd)


def enter_idle_lock(dir_path, stale_minutes=30):
    """Takes the wrap-up lock atomically. A stale lock is taken over once. True when this process holds it."""
    lock = Path(dir_path) / 'idle-wrap-up.lock'
    for _ in range(2):
        try:
            _create_exclusive(lock, to_json({'pid': os.getpid(), 'time': now_iso()}).encode('utf-8'))
            return True
        except FileExistsError:
            if not test_idle_lock_stale(lock, stale_minutes):
                return False
            try:
                lock.unlink()
            except Exception:
                pass
        except Exception:
            return False
    return False


# --- Records lock ---

def get_records_lock_path():
    return CHATS_DIR / '.records.lock'


def get_hook_session_id(hook_input):
    """The headless idle run has its own fork id; it acts for the chat that idle-wait.py names."""
    if os.environ.get('IDLE_WRAPUP_SESSION'):
        return os.environ['IDLE_WRAPUP_SESSION']
    if hook_input and hook_input.get('session_id'):
        return str(hook_input['session_id'])
    return os.environ.get('CLAUDE_CODE_SESSION_ID')


def get_records_lock_holder():
    """The live holder {session_id, chat, time}, or None when free or stale."""
    lock = get_records_lock_path()
    if not lock.exists():
        return None
    l = read_json_file(lock)
    if not isinstance(l, dict) or not l.get('session_id') or not l.get('time'):
        return None
    stamp = parse_time(l['time'])
    if stamp is None or minutes_since(stamp) > RECORDS_LOCK_STALE_MINUTES:
        return None
    return l


def test_records_lock_stale():
    lock = get_records_lock_path()
    if not lock.exists():
        return False
    l = read_json_file(lock)
    stamp = parse_time(l.get('time')) if isinstance(l, dict) else None
    if stamp is None:
        try:
            stamp = file_mtime(lock)
        except Exception:
            return False
    return minutes_since(stamp) > RECORDS_LOCK_STALE_MINUTES


def enter_records_lock(session_id):
    """Takes the lock, or refreshes it when this session already holds it. True when held."""
    if not session_id:
        return False
    lock = get_records_lock_path()
    d = get_chat_dir(session_id)
    chat = os.path.basename(d) if d else ''
    body = to_json({'session_id': session_id, 'chat': chat, 'time': now_iso()}).encode('utf-8')
    for _ in range(2):
        h = get_records_lock_holder()
        if h and h.get('session_id') == session_id:
            lock.write_bytes(body)
            return True
        try:
            CHATS_DIR.mkdir(parents=True, exist_ok=True)
            _create_exclusive(lock, body)
            return True
        except FileExistsError:
            if not test_records_lock_stale():
                return False
            try:
                lock.unlink()
            except Exception:
                pass
        except Exception:
            return False
    return False


def exit_records_lock(session_id):
    """Frees the lock only when this session holds it. True when it was freed."""
    lock = get_records_lock_path()
    if not lock.exists():
        return False
    l = read_json_file(lock)
    if isinstance(l, dict) and l.get('session_id') == session_id:
        try:
            lock.unlink()
            return True
        except Exception:
            return False
    return False


def test_records_lock_held(session_id):
    h = get_records_lock_holder()
    return bool(h and session_id and h.get('session_id') == session_id)


# --- YAML-ish helpers ---

def get_yaml_value(text, key):
    """Value of a top-level 'key: value' line, without a trailing comment; None when absent or empty."""
    m = re.search(r'^' + re.escape(key) + r':[ \t]*(.*?)[ \t]*(#.*)?\r?$', text or '', re.M)
    if not m:
        return None
    v = m.group(1).strip().strip('"\'')
    if v == '' or v == '[]':
        return None
    return v


def get_yaml_block(text, key):
    """Items of a top-level key: its inline value, or the indented lines under it, without '- '."""
    lines = re.split(r'\r?\n', text or '')
    items = []
    for i, line in enumerate(lines):
        m = re.match(r'^' + re.escape(key) + r':(.*)$', line)
        if not m:
            continue
        inline = re.sub(r'\s+#.*$', '', m.group(1)).strip()
        if inline and inline not in ('[]', '|', '>'):
            items.append(inline.lstrip('[').rstrip(']').strip())
            return items
        for j in range(i + 1, len(lines)):
            if re.match(r'^\S', lines[j]):
                break
            t = lines[j].strip()
            if t:
                items.append(re.sub(r'^-\s+', '', t).strip('"'))
        return items
    return items


# --- Chat info, sweep and recent list ---

def get_last_change_time(dir_path):
    """Time of the last write this chat logged in changes.jsonl, or None."""
    f = Path(dir_path) / 'changes.jsonl'
    if not f.is_file():
        return None
    last = None
    for line in f.read_text(encoding='utf-8', errors='replace').splitlines():
        if line.strip():
            last = line
    if last is None:
        return None
    try:
        return parse_time(json.loads(last).get('time'))
    except Exception:
        return file_mtime(f)


def get_chat_info(dir_path, log_dir=None):
    d = Path(dir_path)
    session = read_text(d / 'session.yaml')
    state = read_text(d / 'state.yaml')
    cid = get_yaml_value(session, 'id')
    last_change = get_last_change_time(d)
    wrapped = get_yaml_value(session, 'wrapped')
    ended = get_yaml_value(state, 'ended')
    activity = last_change
    if cid and log_dir:
        log = Path(log_dir) / (cid + '.jsonl')
        if log.exists():
            t = file_mtime(log)
            if activity is None or t > activity:
                activity = t
    started = parse_time(get_yaml_value(session, 'started'))
    if started is None:
        st = os.stat(d)
        started = dt.datetime.fromtimestamp(getattr(st, 'st_birthtime', None) or min(st.st_ctime, st.st_mtime))
    others = [p for p in d.iterdir() if p.is_file() and p.name not in ('session.yaml', 'state.yaml', 'reads.jsonl')]
    return SimpleNamespace(
        dir=str(d), name=d.name, id=cid, scope=get_yaml_value(session, 'scope'),
        started=started, last_change=last_change, activity=activity,
        wrapped=parse_time(wrapped), ended=parse_time(ended),
        summary=get_yaml_block(state, 'summary'), next=get_yaml_block(state, 'next'),
        open_questions=get_yaml_block(state, 'open_questions'),
        empty=(len(others) == 0 and not get_yaml_value(state, 'step') and not get_yaml_value(session, 'title')),
    )


def get_all_chats(log_dir=None):
    if not CHATS_DIR.is_dir():
        return []
    out_list = []
    for d in sorted(CHATS_DIR.iterdir()):
        if d.is_dir() and re.match(r'^\d{4}-\d{2}-\d{2}-', d.name):
            try:
                out_list.append(get_chat_info(d, log_dir))
            except Exception:
                continue
    return out_list


def test_chat_wrapped(c):
    """True when the chat was wrapped up after its last logged change."""
    return bool(c.wrapped and (c.last_change is None
                               or c.wrapped + dt.timedelta(minutes=WRAP_GRACE_MINUTES) >= c.last_change))


def get_unwrapped_chats(chats, exclude_session=None, idle_minutes=50):
    cut = dt.datetime.now() - dt.timedelta(minutes=idle_minutes)
    found = [c for c in chats
             if c.id != exclude_session and c.last_change and c.last_change >= SWEEP_SINCE
             and not test_chat_wrapped(c) and c.activity and c.activity < cut]
    return sorted(found, key=lambda c: c.activity)


def get_auto_wrap_chats(chats, exclude_session=None, idle_minutes=50):
    """Unwrapped chats the start hook may wrap on its own: idle idle_minutes or more, no running workers, no wrap in
    progress, and no failed wrap since the chat's last activity (a failed chat waits for new activity or Rahul)."""
    found = []
    for c in get_unwrapped_chats(chats, exclude_session, idle_minutes):
        d = Path(c.dir)
        if get_active_agents(d):
            continue
        lock = d / 'idle-wrap-up.lock'
        if lock.exists() and not test_idle_lock_stale(lock):
            continue
        failed = file_mtime(d / 'idle-wrap-up.failed') if (d / 'idle-wrap-up.failed').exists() else None
        if failed and c.activity and failed >= c.activity:
            continue
        found.append(c)
    return found


def get_recent_chats(chats, exclude_session=None, days=2, maximum=6):
    cut = dt.datetime.now() - dt.timedelta(days=days)
    found = [c for c in chats if c.id != exclude_session and c.ended and c.ended >= cut]
    return sorted(found, key=lambda c: c.ended, reverse=True)[:maximum]


def move_empty_chats(chats, exclude_session=None, days=1):
    """Blank folders older than days move to .machine/archive/chats-empty/. Nothing is deleted. Returns the names."""
    cut = dt.datetime.now() - dt.timedelta(days=days)
    target = WORKSPACE / '.machine' / 'archive' / 'chats-empty'
    moved = []
    for c in chats:
        if not (c.empty and c.id != exclude_session and c.started < cut):
            continue
        target.mkdir(parents=True, exist_ok=True)
        dest = target / c.name
        if dest.exists():
            dest = Path(str(dest) + '-' + str(random.randint(0, 9998)))
        try:
            shutil.move(c.dir, str(dest))
            moved.append(c.name)
        except Exception:
            pass
    return moved


def format_chat_lines(c, compact=False):
    """A few plain lines about one chat, for the start hook and /lets-continue. compact: header, first summary line, next steps cut short."""
    if c.ended:
        when = c.ended.strftime('%Y-%m-%d %H:%M')
    elif c.activity:
        when = 'last active ' + c.activity.strftime('%Y-%m-%d %H:%M')
    else:
        when = ''
    scope = c.scope or 'scope not set'
    lines = ['- .machine/chats/%s/ (%s, %s)' % (c.name, scope, when)]
    if compact:
        if c.summary:
            lines.append('    ' + c.summary[0][:230])
        if c.next:
            lines.append('    next: ' + '; '.join(c.next)[:200])
        return lines
    for s in c.summary:
        lines.append('    ' + s)
    if c.next:
        lines.append('    next: ' + '; '.join(c.next))
    if c.open_questions:
        lines.append('    open questions: ' + '; '.join(c.open_questions))
    return lines


# --- Orchestrator kit helpers ---

def get_orchestrate_config(dir_path):
    """Settings from <dir>/orchestrate.yaml; 'on' is true only for the line 'orchestrate: on'."""
    cfg = {'on': False, 'task': None, 'plan': None, 'worker_warning_tokens': 120000,
           'worker_block_tokens': 135000, 'orchestrator_tokens': 400000}
    text = read_text(Path(dir_path) / 'orchestrate.yaml')
    if not text:
        return cfg
    cfg['on'] = bool(re.search(r'^orchestrate:[ \t]*on[ \t]*(#.*)?\r?$', text, re.M))
    cfg['task'] = get_yaml_value(text, 'task')
    cfg['plan'] = get_yaml_value(text, 'plan')
    for k in ('worker_warning_tokens', 'worker_block_tokens', 'orchestrator_tokens'):
        v = get_yaml_value(text, k)
        try:
            if v:
                cfg[k] = int(v)
        except ValueError:
            pass
    return cfg


@contextlib.contextmanager
def agents_mutex(name):
    """Holds a lock for this session's agent list (waits 5 seconds, then runs anyway)."""
    safe = re.sub(r'[^\w.-]', '_', str(name))
    path = os.path.join(tempfile.gettempdir(), 'workspace-agents-%s.lock' % safe)
    fd = None
    held = False
    try:
        fd = os.open(path, os.O_CREAT | os.O_RDWR, 0o666)
        deadline = time.time() + 5
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                held = True
                break
            except OSError:
                if time.time() >= deadline:
                    break
                time.sleep(0.05)
    except Exception:
        pass
    try:
        yield
    finally:
        if fd is not None:
            if held:
                try:
                    fcntl.flock(fd, fcntl.LOCK_UN)
                except Exception:
                    pass
            os.close(fd)


def test_transcript_finished(path, quiet_seconds=30):
    """True when a worker's transcript shows the worker finished although no stop event was recorded.

    The file was last written more than quiet_seconds ago and its last non-empty line is an assistant
    message that ended its turn: stop_reason end_turn, or (no stop reason) a text block, no tool_use,
    not thinking only, with the file quiet for 5 minutes. Reads only the last 64 kilobytes. False on any doubt.
    """
    try:
        age = time.time() - os.stat(path).st_mtime
        if age <= quiet_seconds:
            return False
        data = _tail_bytes(path, 65536).decode('utf-8', 'replace')
        last = None
        for line in data.split('\n'):
            if line.strip():
                last = line.strip()
        if not last:
            return False
        row = json.loads(last)
        msg = row.get('message') if isinstance(row, dict) else None
        if not isinstance(msg, dict):
            return False
        if text_of(row.get('type')) != 'assistant' and text_of(msg.get('role')) != 'assistant':
            return False
        stop = text_of(msg.get('stop_reason'))
        if stop == 'end_turn':
            return True
        if stop == 'tool_use':
            return False
        if age <= 300:
            return False
        content = msg.get('content')
        if not isinstance(content, list) or not content:
            return False
        has_text = False
        for c in content:
            ctype = text_of(c.get('type')) if isinstance(c, dict) else ''
            if ctype == 'tool_use':
                return False
            if ctype == 'text':
                has_text = True
        return has_text
    except Exception:
        return False


def get_active_agents(dir_path):
    """Running workers from <dir>/active-agents.json, leaving out stale entries (the file is not rewritten)."""
    f = Path(dir_path) / 'active-agents.json'
    data = read_json_file(f)
    if data is None and f.exists() and read_text(f).strip() not in ('', '[]'):
        time.sleep(0.05)
        data = read_json_file(f)
    if data is None:
        return []
    if isinstance(data, dict):
        data = [data]
    kept = []
    now = dt.datetime.now()
    for a in data:
        if not isinstance(a, dict) or not a.get('agent_id'):
            continue
        t = parse_time(a.get('started'))
        if t and (now - t).total_seconds() / 3600 > 6:
            continue
        agent_id = str(a['agent_id'])
        if agent_id.startswith('pending-'):
            if not t or (now - t).total_seconds() / 60 > 2:
                continue
        elif a.get('transcript'):
            tpath = str(a['transcript'])
            if os.path.exists(tpath):
                if (time.time() - os.stat(tpath).st_mtime) / 60 > 20:
                    continue
                if test_transcript_finished(tpath):
                    continue
            elif t and (now - t).total_seconds() / 60 > 5:
                continue
        kept.append(a)
    return kept


def set_active_agents(dir_path, agents):
    """Writes the worker list back as a JSON array. A temp file replaces the target, so a reader never sees half a file."""
    items = list(agents or [])
    text = to_json(items) if items else '[]'
    target = Path(dir_path) / 'active-agents.json'
    temp = Path(dir_path) / ('active-agents.' + uuid.uuid4().hex[:8] + '.tmp')
    try:
        write_text(temp, text)
        os.replace(str(temp), str(target))
    except Exception:
        try:
            temp.unlink()
        except Exception:
            pass
        write_text(target, text)


def add_hook_event(dir_path, row):
    """Appends one JSON line to <dir>/hook-events.jsonl, the shared log of hook denials, warnings and blocks."""
    if not dir_path:
        return
    r = {}
    if 'time' not in row:
        r['time'] = now_text()
    r.update(row)
    try:
        add_json_line(Path(dir_path) / 'hook-events.jsonl', r)
    except Exception:
        pass


def get_worker_transcript_path(hook_input):
    """The worker's own transcript: the stop event gives it, otherwise it is built from the parent transcript folder."""
    if not hook_input:
        return None
    if hook_input.get('agent_transcript_path'):
        return str(hook_input['agent_transcript_path'])
    if not (hook_input.get('agent_id') and hook_input.get('transcript_path') and hook_input.get('session_id')):
        return None
    folder = os.path.dirname(str(hook_input['transcript_path']))
    return os.path.join(folder, str(hook_input['session_id']), 'subagents', 'agent-%s.jsonl' % hook_input['agent_id'])


# --- Plan approval, plan pending, permissions ---

def plan_approved_path(d):
    return Path(d) / 'plan-approved'


def get_plan_approved(d):
    return read_json_file(plan_approved_path(d))


def write_plan_approved(d, info):
    write_text(plan_approved_path(d), to_json(info) + '\n')


def remove_plan_approved(d):
    try:
        plan_approved_path(d).unlink()
    except Exception:
        pass


def plan_pending_path(d):
    return Path(d) / 'plan-pending'


def get_plan_pending(d):
    return read_json_file(plan_pending_path(d))


def write_plan_pending(d, info):
    write_text(plan_pending_path(d), to_json(info) + '\n')


def remove_plan_pending(d):
    try:
        plan_pending_path(d).unlink()
    except Exception:
        pass


def get_last_approved_plan_from_transcript(transcript_path):
    """The plan of the LAST ExitPlanMode call in the transcript when that call came back approved with plan text, else None.

    Used when Rahul types plan approved but plan-pending is missing, because Claude Code cancelled the
    PostToolUse hooks. The typed words still approve; the transcript only names the plan.
    """
    if not transcript_path or not os.path.isfile(transcript_path):
        return None
    try:
        lines = Path(transcript_path).read_text(encoding='utf-8', errors='replace').splitlines()
    except Exception:
        return None
    use_id = None
    use_line = -1
    for i in range(len(lines) - 1, -1, -1):
        if '"name":"ExitPlanMode"' not in lines[i]:
            continue
        try:
            o = json.loads(lines[i])
        except Exception:
            return None
        content = sget(o, 'message', 'content')
        for c in (content if isinstance(content, list) else []):
            if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('name') == 'ExitPlanMode':
                use_id = str(c.get('id'))
        if use_id:
            use_line = i
            break
    if not use_id:
        return None
    for i in range(use_line + 1, len(lines)):
        if not (use_id in lines[i] and '"tool_result"' in lines[i]):
            continue
        try:
            o = json.loads(lines[i])
        except Exception:
            return None
        content = sget(o, 'message', 'content')
        results = [c for c in (content if isinstance(content, list) else []) if isinstance(c, dict) and c.get('type') == 'tool_result']
        if not results or results[0].get('is_error'):
            return None
        tur = o.get('toolUseResult')
        if not isinstance(tur, dict) or tur.get('isAgent') is True:
            return None
        plan = tur.get('plan')
        if not isinstance(plan, str) or not plan.strip():
            return None
        when = None
        try:
            when = parse_time(o.get('timestamp'))
        except Exception:
            pass
        return {'time': when, 'plan': plan, 'plan_file': text_of(tur.get('filePath')), 'plan_sha256': sha256_text(plan)}
    return None


def permissions_path(d):
    return Path(d) / 'permissions.json'


def get_permissions(d):
    return read_json_file(permissions_path(d))


def write_permissions(d, info):
    write_text(permissions_path(d), to_json(info) + '\n')


def remove_permissions(d):
    try:
        permissions_path(d).unlink()
    except Exception:
        pass


def pending_warnings_path(d):
    return Path(d) / 'pending-warnings.json'


def guardrails_path():
    return WORKSPACE / '.claude' / 'harness' / 'guardrails.json'


def add_pending_warnings(d, lines):
    """Adds plain sentences to pending-warnings.json without losing earlier ones; the same sentence is kept once."""
    allw = []
    old = read_json_file(pending_warnings_path(d))
    for o in (old if isinstance(old, list) else []):
        if isinstance(o, str) and o.strip() and o not in allw:
            allw.append(o)
    for l in lines:
        if l and l.strip() and l not in allw:
            allw.append(l)
    write_text(pending_warnings_path(d), to_json(allw) + '\n')


# --- Claude Code project log folder ---

def claude_projects_dir():
    """Where Claude Code keeps this workspace's session logs: ~/.claude/projects/<path with non-letters as dashes>."""
    mangled = re.sub(r'[^A-Za-z0-9]', '-', str(WORKSPACE))
    return Path.home() / '.claude' / 'projects' / mangled
