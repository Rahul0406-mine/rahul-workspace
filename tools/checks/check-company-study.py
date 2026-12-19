"""Check a company study manifest before a stage starts: files exist, verdicts allow the stage, reviews passed.
Usage: check-company-study.py <manifest.yaml> --stage analysis|presentation|research-return
Checks structure only, not whether claims are true."""
import argparse, re, sys
from pathlib import Path
import yaml

class UniqueKeyLoader(yaml.SafeLoader):
    """Reject duplicate keys before a mapping can hide a gate entry."""

def unique_mapping(loader, node, deep=False):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node, deep=deep)
        if key in result:
            raise yaml.constructor.ConstructorError(
                'while reading a mapping', node.start_mark,
                'duplicate key: %s' % key, key_node.start_mark)
        result[key] = loader.construct_object(value_node, deep=deep)
    return result

UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)

TAG = 'recommended final pipeline and workaround'
OK = {'ready for next stage', 'bounded research case'}
NEED = {
    'analysis': ['claims', 'questions', 'competitors', 'research', 'dossier', 'gate', 'review-research'],
    'presentation': ['claims', 'competitors', 'research', 'commercial-system', 'problem-inventory', 'analysis',
                     'rahul-use', 'gate', 'review-research', 'review-analysis'],
    'research-return': ['research-requests', 'claims'],
}

def load(path):
    return yaml.load(Path(path).read_text(), Loader=UniqueKeyLoader)

TOPICS = {
    'open roles': r'open role|other role|opening|open position',
    'founding date': r'founded|founder since|co-founder since',
    'headcount': r'headcount|employees|people on the team|team size',
    'headquarters': r'headquarter|\bhq\b|based in',
    'revenue': r'revenue|annual recurring',
}

def content_checks(base, art):
    """Recount claims, flag dossier lines with no claim id, flag same-topic claim pairs with no conflict row."""
    errors = []
    cf = base / art.get('claims', '')
    if not cf.is_file():
        return errors
    claims = (load(cf) or {}).get('claims') or []
    n = len(claims)
    for kind in ('gate', 'research', 'dossier'):
        f = base / art.get(kind, '')
        if not f.is_file():
            continue
        for m in re.finditer(r'(\d+)\s+(?:claim\s+)?rows', f.read_text()):
            if int(m.group(1)) != n:
                errors.append('%s says %s rows, claims file has %d' % (art[kind], m.group(1), n))
    d = base / art.get('dossier', '')
    if d.is_file():
        skip = False
        for i, line in enumerate(d.read_text().splitlines(), 1):
            if line.startswith('#'):
                skip = any(w in line.lower() for w in ('open and unknown', 'verdict'))
            if skip:
                continue
            if len(line) > 80 and not line.startswith('#') and 'laim' not in line:
                errors.append('dossier line %d has no claim id: %s' % (i, line[:50]))
    ids = {c['id'] for c in claims}
    conflicts = [c for c in claims if str(c['id']).endswith('conflict')]
    for topic, rx in TOPICS.items():
        group = [c for c in claims if re.search(rx, c.get('claim', ''), re.I) and not str(c['id']).endswith('conflict')]
        if len(group) < 2:
            continue
        gids = {c['id'] for c in group}
        def names(row):
            return any(re.search(r'(?<![A-Za-z0-9])' + re.escape(str(g)) + r'(?![A-Za-z0-9])', row.get('claim', '')) for g in gids)
        related = [c for c in conflicts if names(c)]
        if not related:
            errors.append('claims on %s have no conflict row: %s' % (topic, ', '.join(sorted(gids)[:6])))
        for c in related:
            if 'not yet reviewed' in c.get('claim', '').lower():
                errors.append('conflict row %s for %s says not yet reviewed; record a resolution' % (c['id'], topic))
    return errors

GATE_INVENTORY = Path(__file__).resolve().parent.parent.parent / '.claude/checklists/company-study.yaml'
STATUSES = {'pass', 'fail', 'unknown', 'not applicable'}

def _norm(text):
    return ' '.join(str(text).split())

def gate_checks(g, stage='analysis'):
    """Check completed upstream stages against the current study contract.

    Entering analysis needs research; entering presentation needs research and
    analysis. Presentation checks belong after the board is built, not before.
    """
    inv = load(GATE_INVENTORY)
    sections = ['research'] + (['analysis'] if stage == 'presentation' else [])
    required = [(section, _norm(item)) for section in sections
                for item in inv['gate'][section + '_items']]
    if not isinstance(g, dict):
        return ['gate must be a mapping']
    raw = g.get('items')
    errors = []
    if type(g.get('gate_version')) is not int or g['gate_version'] != inv['version']:
        errors.append('gate version must match study contract version %s' % inv['version'])
    if isinstance(raw, dict):
        if any(not isinstance(value, dict) for value in raw.values()):
            return errors + ['gate item values must be mappings']
        raw = [dict(value, item=value.get('item', key)) for key, value in raw.items()]
    if raw is not None and not isinstance(raw, list):
        return errors + ['gate items must be a list or mapping']
    if not raw:
        return errors + ['gate has zero items; the gate requires %d' % len(required)]
    seen = {}
    for it in raw:
        if not isinstance(it, dict):
            errors.append('each gate item must be a mapping')
            continue
        key = _norm(it.get('item', ''))
        section = _norm(it.get('section', ''))
        if not section:
            candidates = [s for s, text in required if text == key]
            if len(candidates) == 1:
                section = candidates[0]
            else:
                errors.append('gate item needs an explicit section: ' + key[:70])
        seen.setdefault((section, key), []).append(it)
    missing = [r for r in required if r not in seen]
    # Extra completed-stage items are allowed only if they exist in this contract.
    known = {(section, _norm(item)) for section in ('research', 'analysis', 'presentation')
             for item in inv['gate'][section + '_items']}
    unknown_items = [k for k in seen if k not in known]
    dupes = [k for k, v in seen.items() if len(v) > 1]
    if missing:
        errors.append('gate missing %d required items, first: %s' % (len(missing), str(missing[0])[:90]))
    if dupes:
        errors.append('gate has %d duplicated items, first: %s' % (len(dupes), str(dupes[0])[:90]))
    if unknown_items:
        errors.append('gate has %d items not in the study contract, first: %s' % (len(unknown_items), str(unknown_items[0])[:90]))
    bad_status = [str(k)[:90] for k, v in seen.items() if k in required
                  for it in v if str(it.get('status')) not in STATUSES]
    if bad_status:
        errors.append('gate items with an unsupported status: ' + ', '.join(bad_status[:5]))
    failing = [str(k)[:90] for k, v in seen.items() if k in required
               for it in v if str(it.get('status')) in ('fail', 'untouched')]
    if failing:
        errors.append('gate items failing or untouched: ' + ', '.join(failing[:5]))
    untouched = [str(k)[:90] for k, v in seen.items() if k in required for it in v
                 if not isinstance(it.get('evidence'), str) or not it['evidence'].strip()
                 or it['evidence'].strip().lower() == 'not yet checked']
    if untouched:
        errors.append('gate items without checked evidence or a bounded reason: ' + ', '.join(untouched[:5]))
    for key in required:
        if key[1] == 'Independent review passed with no open material finding.':
            if any(it.get('status') != 'pass' for it in seen.get(key, [])):
                errors.append('%s independent review must pass before this transition' % key[0])
    return errors

def check(manifest, stage):
    manifest = Path(manifest).resolve()
    m = load(manifest)
    base = manifest.parent
    errors = []
    for key in ('company', 'study', 'tags', 'stage_verdicts', 'artifacts'):
        if key not in m:
            errors.append('manifest missing ' + key)
    if errors:
        return errors
    if TAG not in m['tags']:
        errors.append('tag missing')
    art = m['artifacts']
    for kind in NEED[stage]:
        name = art.get(kind)
        if not name:
            errors.append('manifest lists no ' + kind)
        elif not (base / name).is_file():
            errors.append('missing file for %s: %s' % (kind, name))
    if stage == 'research-return':
        if not m.get('pending_research_requests'):
            errors.append('no pending_research_requests in manifest')
        return errors
    if stage in ('analysis', 'presentation') and m['stage_verdicts'].get('research') not in OK:
        errors.append('research verdict is not ready: %s' % m['stage_verdicts'].get('research'))
    if m.get('pending_research_requests'):
        errors.append('research requests still pending: ' + str(m['pending_research_requests']))
    if stage == 'presentation':
        if m['stage_verdicts'].get('analysis') not in OK:
            errors.append('analysis verdict is not ready: %s' % m['stage_verdicts'].get('analysis'))
    reviews = ['review-research'] + (['review-analysis'] if stage == 'presentation' else [])
    for kind in reviews:
        f = base / art.get(kind, '')
        if f.is_file():
            r = load(f)
            if r.get('verdict') != 'pass' or r.get('unresolved_material_findings'):
                errors.append(kind + ' has not passed')
    errors += content_checks(base, art)
    gate_file = base / art.get('gate', '')
    if gate_file.is_file():
        errors += gate_checks(load(gate_file) or {}, stage)
    return errors

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('manifest')
    p.add_argument('--stage', required=True, choices=list(NEED))
    a = p.parse_args()
    try:
        errs = check(a.manifest, a.stage)
    except (OSError, yaml.YAMLError, AttributeError) as e:
        errs = ['cannot read: %s' % e]
    print('pass' if not errs else 'fail:\n- ' + '\n- '.join(errs))
    sys.exit(1 if errs else 0)
