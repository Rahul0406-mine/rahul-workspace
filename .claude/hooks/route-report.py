#!/usr/bin/env python3
"""route-report.py: Stop hook for the model role router.

If agents ran since the last reply, shows one line under the reply naming each model and its job, plus the main
model. Keeps a count of reported lines in models.reported so each run shows once. Finished rows (written by
worker-registry.py) carry no model and repeat the launch row, so they are not listed; a background worker with a
finished row anywhere in the log is no longer counted as still running.
"""
import json
import os
import re
import sys
from pathlib import Path

from chat_lib import (get_chat_dir, is_headless, out_json, read_hook_input, read_text, write_text)


def model_name(model_id):
    """claude-opus-5-5 becomes Opus 5.5. A bare alias (haiku, sonnet, opus) has no version to show."""
    m = re.match(r'^claude-([a-z]+)-(\d+)-(\d+)', model_id)
    if m:
        return '%s %s.%s' % (m.group(1).title(), m.group(2), m.group(3))
    if model_id in ('haiku', 'sonnet', 'opus', 'fable'):
        return model_id.title()
    return model_id


try:
    if is_headless():
        sys.exit(0)
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    d = get_chat_dir(inp.get('session_id'))
    if not d:
        sys.exit(0)
    log = Path(d) / 'models.jsonl'
    if not log.exists():
        sys.exit(0)
    lines = [l for l in read_text(log).split('\n') if l.strip()]
    seen_file = Path(d) / 'models.reported'
    seen = 0
    if seen_file.exists():
        try:
            seen = int(read_text(seen_file).strip())
        except ValueError:
            seen = 0
    # The log was cleared or cut by hand: start counting again.
    if seen > len(lines):
        seen = 0
    if len(lines) <= seen:
        sys.exit(0)

    # Main model: the last model id written in this chat's transcript.
    main = 'main model'
    tp = inp.get('transcript_path')
    if tp and os.path.isfile(tp):
        tail = '\n'.join(read_text(tp).split('\n')[-400:])
        found = re.findall(r'"model":"(claude-[^"]+)"', tail)
        if found:
            main = model_name(found[-1])

    # Workers that already finished, from every row of the log.
    finished = set()
    rows = []
    for l in lines:
        try:
            rows.append(json.loads(l))
        except Exception:
            rows.append(None)
    for f in rows:
        if f and f.get('event') == 'finished' and f.get('agent_id'):
            finished.add(str(f['agent_id']))

    # One part per model, so six parallel readers make one short part, not six.
    groups = {}
    for r in rows[seen:]:
        if not r or r.get('event') == 'finished':
            continue
        name = ('%s (inherited)' % main) if r.get('model') == 'main' else model_name(str(r.get('model')))
        g = groups.setdefault(name, {'jobs': [], 'tokens': 0, 'background': 0})
        g['jobs'].append(r.get('job') or r.get('agent'))
        if r.get('tokens'):
            g['tokens'] += int(r['tokens'])
        if r.get('background') and not (r.get('agent_id') and str(r['agent_id']) in finished):
            g['background'] += 1
    # Only finished rows were new: nothing to show.
    if not groups:
        write_text(seen_file, str(len(lines)))
        sys.exit(0)
    parts = []
    for name, g in groups.items():
        jobs = '; '.join(str(j) for j in g['jobs'][:3])
        if len(g['jobs']) > 3:
            jobs += '; and %d more' % (len(g['jobs']) - 3)
        head = '%s, %d runs: %s' % (name, len(g['jobs']), jobs) if len(g['jobs']) > 1 else '%s, %s' % (name, jobs)
        extra = []
        if g['tokens']:
            extra.append('%dK tokens' % round(g['tokens'] / 1000))
        if g['background']:
            extra.append('%d in background, still running' % g['background'])
        parts.append('%s (%s)' % (head, ', '.join(extra)) if extra else head)
    write_text(seen_file, str(len(lines)))
    msg = 'Models this turn: ' + ' | '.join(parts + ['%s (main), planning and review' % main])
    out_json({'systemMessage': msg})
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
