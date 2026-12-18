#!/usr/bin/env python3
"""caveman-activate.py: SessionStart hook. Prints the caveman ruleset (SKILL.md minus frontmatter) as session context."""
import os
import re
import sys

from chat_lib import WORKSPACE, out, read_text

try:
    if os.environ.get('QUICK_CHAT'):
        sys.exit(0)
    body = ''
    skill = WORKSPACE / '.claude' / 'skills' / 'caveman' / 'SKILL.md'
    if skill.is_file():
        raw = read_text(skill)
        body = re.sub(r'^---[\s\S]*?---\s*', '', raw)
        body = re.sub(r'<!--[\s\S]*?-->\s*', '', body)
    if not body:
        body = 'Respond terse like smart caveman. All technical substance stay. Only fluff die. Off only: "stop caveman" / "normal mode".'
    out('CAVEMAN MODE ACTIVE, level: full\n\n' + body)
except Exception:
    pass
sys.exit(0)
