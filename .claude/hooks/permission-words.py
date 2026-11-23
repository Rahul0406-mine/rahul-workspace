#!/usr/bin/env python3
"""permission-words.py: UserPromptSubmit hook.

Reads Rahul's prompt and, when it holds a permission word (for example "place them", "delete it", "commit",
"push", "open the archive", "use the browser", or the slash fallback on its own line), writes
.machine/chats/<chat>/permissions.json for this one reply and logs one row in changes.jsonl. The words and their
sound-alike spellings come from .claude/harness/guardrails.json. A word with a negation earlier in the same
sentence ("do not commit") counts for nothing. Text in code blocks, quoted lines and double quotes is ignored.
A permission file left from an earlier reply is removed first.
If the word list is missing or does not parse, nothing is written and permissions stay closed.
Safeguards: (1) worker reports and system notices grant nothing; (2) a permission word used as a noun
("the last commit") grants nothing; (3) "plan approved" is Rahul's typed approval: it turns this chat's
plan-pending into plan-approved and removes plan-pending; with no plan waiting it only logs a row.
It also hands over, once, any warnings the close check left in pending-warnings.json, as additional context.
It never blocks and always exits 0. Claude cannot create the permission, because it comes only from the text
of Rahul's own prompt.
"""
import os
import re
import sys
from pathlib import Path

from chat_lib import (add_json_line, get_chat_dir, get_hook_session_id, get_last_approved_plan_from_transcript,
                      get_plan_approved, get_plan_pending, guardrails_path, now_text, out_json, parse_time,
                      pending_warnings_path, read_hook_input, read_json_file, read_text, remove_permissions,
                      remove_plan_pending, sha256_text, text_of, write_permissions, write_plan_approved)


def to_word_text(text):
    """Lower case, curly quotes straight, apostrophes dropped, punctuation to spaces except a slash at a word start."""
    t = text.lower()
    t = re.sub('[‘’ʼ]', "'", t)
    t = t.replace("'", '')
    t = re.sub(r'[^\w\s/]|_', ' ', t)
    t = re.sub(r'(?<=\S)/', ' ', t)
    t = re.sub(r'\s+', ' ', t)
    # A contraction whose apostrophe was lost or replaced ("don t") is joined back ("dont").
    t = re.sub(r'\b(don|doesn|didn|won|can|isn|aren|wasn|shouldn|mustn)\s+t\b', r'\1t', t)
    return t.strip()


def words_of(text):
    return [w for w in to_word_text(text).split(' ') if w]


def find_phrase_hits(tokens, phrase):
    """Token positions where the phrase starts, as whole words."""
    p = words_of(phrase)
    hits = []
    if not p:
        return hits
    for i in range(0, len(tokens) - len(p) + 1):
        if tokens[i:i + len(p)] == p:
            hits.append(i)
    return hits


def remove_quoted_text(text):
    """Drops fenced code blocks (an unclosed fence runs to the end), lines that start with '>', and text in double quotes."""
    kept = []
    in_fence = False
    for line in re.split(r'\r?\n', text):
        if line.lstrip().startswith('```'):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.lstrip().startswith('>'):
            continue
        # Double quotes are handled per line, so a stray quote cannot pair with a quote on a later line.
        marks = [m.start() for m in re.finditer('["“”]', line)]
        if len(marks) >= 2:
            first, last = marks[0], marks[-1]
            end = len(line) if len(marks) % 2 == 1 else last + 1
            line = line[:first] + ' ' + line[end:]
        elif len(marks) == 1:
            line = line[:marks[0]]
        kept.append(line)
    return '\n'.join(kept)


def remove_notices(text):
    """Worker reports and system notices are not Rahul's words: a prompt holding one of those tags scans as empty."""
    if re.search(r'(?i)<(agent-message|task-notification|system-reminder)\b|^\s*Another Claude session sent a message'
                 r'|^\s*Background \(from the session that started this one\):', text):
        return ''
    return text


def split_sentences(text):
    """Sentences end at . ? ! ; followed by a space or the end, a line break or the whole word 'but'."""
    marked = re.sub(r'[.?!;]+(?=\s|$)|[\r\n]+|\bbut\b', '\n', text, flags=re.I)
    return [s for s in marked.split('\n') if s.strip()]


def is_negated(tokens, start, negations):
    """True when a negation word appears anywhere earlier in the same sentence."""
    if start <= 0:
        return False
    before = ' ' + ' '.join(tokens[:start]) + ' '
    return any((' %s ' % n) in before for n in negations)


try:
    if os.environ.get('IDLE_WRAPUP_SESSION'):
        sys.exit(0)
    inp = read_hook_input()
    if not inp:
        sys.exit(0)
    session_id = get_hook_session_id(inp)
    if not session_id:
        sys.exit(0)
    d = get_chat_dir(session_id)
    if not d:
        sys.exit(0)

    # A permission lasts one reply: a new prompt starts closed.
    remove_permissions(d)

    prompt = text_of(inp.get('prompt'))
    rules = read_json_file(guardrails_path())
    section = rules.get('permission_words') if isinstance(rules, dict) else None

    if prompt.strip() and isinstance(section, dict) and section.get('words'):
        negations = [w for w in (to_word_text(text_of(x)) for x in (section.get('negation_words') or [])) if w]
        noun = [w for w in (to_word_text(text_of(x)) for x in (section.get('noun_markers') or [])) if w]
        scan = remove_notices(prompt)
        cleaned = remove_quoted_text(scan)
        sentences = []
        for s in split_sentences(cleaned):
            st = words_of(s)
            if st:
                sentences.append(st)
        first_tokens = []
        for line in re.split(r'\r?\n', cleaned):
            lt = words_of(line)
            if lt:
                first_tokens.append(lt[0])

        ids = []
        plan_typed = False
        for w in section['words']:
            matched = False
            for phrase in list(w.get('phrases') or []) + list(w.get('voice_spellings') or []):
                if not phrase:
                    continue
                for tokens in sentences:
                    for start in find_phrase_hits(tokens, text_of(phrase)):
                        # A permission word used as a noun ("the last commit") grants nothing. The plan word is exempt.
                        if text_of(w.get('id')) != 'plan' and start > 0 and tokens[start - 1] in noun:
                            continue
                        if not is_negated(tokens, start, negations):
                            matched = True
                            break
                    if matched:
                        break
                if matched:
                    break
            if not matched and w.get('slash') and text_of(w['slash']).lower() in first_tokens:
                matched = True
            if matched and text_of(w.get('id')) == 'plan':
                plan_typed = True
            elif matched:
                ids.append(text_of(w.get('id')))
        digest = sha256_text(prompt)
        now = now_text()
        changes = Path(d) / 'changes.jsonl'
        if plan_typed:
            # Plan approval lasts until the next plan submit, so it is not a permission word and is not written to permissions.json.
            waiting = get_plan_pending(d)
            if waiting:
                write_plan_approved(d, {
                    'time': now, 'session_id': text_of(waiting.get('session_id')), 'plan_file': text_of(waiting.get('plan_file')),
                    'plan_sha256': text_of(waiting.get('plan_sha256')), 'approved_by': 'Rahul typed plan approved',
                    'prompt_sha256': digest, 'source': 'permission-words.py'})
                remove_plan_pending(d)
                add_json_line(changes, {'time': now, 'tool': 'UserPromptSubmit', 'description': 'plan approved by typed words, plan-approved written'})
            else:
                # No plan waiting: the plan-approval hook may have been cancelled. Take the plan from the transcript when the
                # last ExitPlanMode came back approved after the current plan-approved, if any. The typed words still approve.
                found = get_last_approved_plan_from_transcript(text_of(inp.get('transcript_path')))
                current = get_plan_approved(d)
                current_time = parse_time(current.get('time')) if isinstance(current, dict) else None
                newer = bool(found and found.get('time')
                             and (not current_time or found['time'] > current_time)
                             and (not isinstance(current, dict) or text_of(current.get('plan_sha256')) != found['plan_sha256']))
                if newer:
                    write_plan_approved(d, {
                        'time': now, 'session_id': session_id, 'plan_file': found['plan_file'], 'plan_sha256': found['plan_sha256'],
                        'approved_by': 'Rahul typed plan approved', 'prompt_sha256': digest,
                        'source': 'permission-words.py, plan read from the transcript because plan-pending was missing'})
                    add_json_line(changes, {'time': now, 'tool': 'UserPromptSubmit',
                                            'description': 'plan approved by typed words, plan read from the transcript because plan-pending was missing, plan-approved written'})
                else:
                    add_json_line(changes, {'time': now, 'tool': 'UserPromptSubmit', 'description': 'plan approved typed, but no plan is waiting'})
        if ids:
            write_permissions(d, {'time': now, 'session_id': session_id, 'prompt_sha256': digest, 'words': ids, 'source': 'UserPromptSubmit'})
            add_json_line(changes, {'time': now, 'tool': 'UserPromptSubmit', 'description': 'permission words: ' + ', '.join(ids)})

    # Hand over the close check warnings once.
    pending = pending_warnings_path(d)
    if pending.exists():
        lst = read_json_file(pending)
        ok = lst is not None or read_text(pending).strip() == '[]'
        if ok:
            lines = [x for x in (lst if isinstance(lst, list) else []) if isinstance(x, str) and x.strip()]
            try:
                pending.unlink()
            except Exception:
                pass
            if lines:
                ctx = 'WORKSPACE CLOSE CHECK: ' + ' '.join(lines)
                out_json({'hookSpecificOutput': {'hookEventName': 'UserPromptSubmit', 'additionalContext': ctx}})
except SystemExit:
    raise
except Exception:
    pass
sys.exit(0)
