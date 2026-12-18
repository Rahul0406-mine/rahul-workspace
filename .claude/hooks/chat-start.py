#!/usr/bin/env python3
"""chat-start.py: SessionStart hook.

startup: create this chat's folder, session.yaml and state.yaml.
compact / resume: print this chat's state.yaml and plan so they are injected into context.
startup / clear: also print the recent wrapped chats and any chat that did work and never wrapped up (idle 50 minutes
or more: wrapped in the background by sweep-wrap.py, no yes needed),
and move blank chat folders older than one day to .machine/archive/chats-empty/.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

from chat_lib import (HOOKS_DIR, format_chat_lines, get_all_chats, get_auto_wrap_chats, get_chat_dir, get_recent_chats, get_unwrapped_chats,
                      is_headless, move_empty_chats, claude_projects_dir, now_text, out, read_hook_input,
                      read_text, write_text)

SESSION_TEMPLATE = """id: {sid}
started: {now}
title:            # set with .machine/scripts/save-conversation.py --slug <title> (or /wrap-up); renames the folder
projects: []      # job-hunt, content-creation, workspace
scope:            # job-hunt, content-creation, workspace or off-scope; set as soon as the subject is clear
tasks: []
status: open      # open | closed
tokens:           # written by .machine/scripts/save-conversation.py

"""

STATE_TEMPLATE = """# This chat's own state. Claude overwrites it after each step.
current:          # name of the plan in progress
plans: []         # - {name, file: plan-<name>.md, project, status: in_progress|done|dropped}
step:
summary: []      # 3 to 5 lines: what this chat was about and where it ended; written by /wrap-up
checklist: []    # the current plan's steps: - step: <text> then status: todo | doing | done | dropped
done: []
next: []
open_questions: []
decisions: []     # DEC ids agreed in this chat
parked: []        # PARK ids raised in this chat
updated:          # real clock time from .machine/scripts/records.py now
ended:            # written by .machine/scripts/records.py wrapped

"""

try:
    # The automatic idle wrap-up runs on a fork with its own session id; do nothing there.
    if is_headless():
        sys.exit(0)
    if os.environ.get('QUICK_CHAT'):
        out('QUICK CHAT: no chat folder, no records, no recent chats. Answer from the question alone; read nothing unless asked.')
        sys.exit(0)
    inp = read_hook_input() or {}
    sid = inp.get('session_id') or os.environ.get('CLAUDE_CODE_SESSION_ID')
    source = inp.get('source') or 'startup'
    d = get_chat_dir(sid, create=True)
    if not d:
        sys.exit(0)
    name = os.path.basename(d)
    rel = '.machine/chats/%s/' % name
    session_file = Path(d) / 'session.yaml'
    state_file = Path(d) / 'state.yaml'

    if not session_file.exists():
        write_text(session_file, SESSION_TEMPLATE.format(sid=sid, now=now_text()))
    if not state_file.exists():
        write_text(state_file, STATE_TEMPLATE)

    if source in ('compact', 'resume'):
        state = read_text(state_file)
        text = ('CHAT STATE RESTORED (%s). Chat folder: %s\nContinue from this state. Do not re-read the workspace.\n\n'
                '--- state.yaml ---\n%s' % (source, rel, state))
        m = re.search(r'^current:\s*([^\s#]+)', state, re.M)
        if m:
            plan_file = Path(d) / ('plan-' + m.group(1) + '.md')
            if plan_file.exists():
                text += '\n--- plan-%s.md ---\n%s' % (m.group(1), read_text(plan_file))
        out(text)
    else:
        text = ("Chat folder: %s (session.yaml, state.yaml). Once the chat's subject is clear, set its title with "
                ".machine/scripts/save-conversation.py --slug <title> (or /wrap-up). Save each approved plan as plan-<name>.md and "
                "update state.yaml after each step. On the first message run python3 .machine/scripts/records-index.py start (map, decisions and "
                "parked digests); read full records only through its relevant and ws commands." % rel)
        try:
            chats = get_all_chats(claude_projects_dir())
            recent = get_recent_chats(chats, sid)
            if recent:
                text += '\n\nRecent chats (newest first; HANDOFF holds project state, these hold what each chat did):'
                for c in recent:
                    text += '\n' + '\n'.join(format_chat_lines(c, compact=True))
            unwrapped = get_unwrapped_chats(chats, sid)
            if unwrapped:
                auto = {c.name for c in get_auto_wrap_chats(chats, sid)}
                if auto:
                    subprocess.Popen([sys.executable, str(HOOKS_DIR / 'sweep-wrap.py'), '--session-id', sid],
                                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                                     start_new_session=True, close_fds=True)
                text += ("\n\n[unwrapped] These chats did work and never wrapped up and were idle 50 minutes or more. Rahul's rule: "
                         "they are wrapped automatically. Chats marked 'wrapping started' are being wrapped now by a background "
                         "run (no yes needed, do not wrap them yourself): say so in one line in your first reply, and read "
                         "idle-wrap-up.done or idle-wrap-up.failed in each folder later. Chats marked 'not retried' failed "
                         "before and have had no new activity: name them and the reason in idle-wrap-up.failed to Rahul.")
                for c in unwrapped:
                    mark = 'wrapping started' if c.name in auto else 'not auto wrapped (running workers, wrap in progress or failed before: not retried)'
                    text += '\n[' + mark + '] ' + '\n'.join(format_chat_lines(c, compact=True))
            moved = move_empty_chats(chats, sid)
            if moved:
                text += '\n\nMoved %d empty chat folders to .machine/archive/chats-empty/.' % len(moved)
        except Exception:
            pass
        out(text)
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
