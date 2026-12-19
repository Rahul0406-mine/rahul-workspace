#!/usr/bin/env python3
"""Regression cases for current study gate coverage and stage transitions.

Fixtures are synthetic. They test structural checks, not evidence truth.
"""
import copy
import importlib.util
import tempfile
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('company_checker', HERE / 'check-company-study.py')
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)
contract = checker.load(checker.GATE_INVENTORY)


def fixture(sections=('research',)):
    return {'gate_version': contract['version'], 'items': [
        {'section': section, 'item': item, 'status': 'pass', 'evidence': 'Synthetic checked fixture'}
        for section in sections for item in contract['gate'][section + '_items']]}


def variant(change, sections=('research',)):
    result = fixture(sections)
    change(result)
    return result


cases = [
    ('empty gate', {'gate_version': 3, 'items': []}, 'analysis', False),
    ('one research item missing', variant(lambda g: g['items'].pop(0)), 'analysis', False),
    ('duplicate item', variant(lambda g: g['items'].append(dict(g['items'][0]))), 'analysis', False),
    ('unsupported status', variant(lambda g: g['items'][0].update(status='done')), 'analysis', False),
    ('untouched item', variant(lambda g: g['items'][0].update(status='unknown', evidence='not yet checked')), 'analysis', False),
    ('old gate version', variant(lambda g: g.update(gate_version=2)), 'analysis', False),
    ('missing version', variant(lambda g: g.pop('gate_version')), 'analysis', False),
    ('pass without evidence', variant(lambda g: g['items'][0].pop('evidence')), 'analysis', False),
    ('unknown without reason', variant(lambda g: g['items'][0].update(status='unknown', evidence=None)), 'analysis', False),
    ('boolean evidence is not a checked reason', variant(lambda g: g['items'][0].update(evidence=False)), 'analysis', False),
    ('mapping evidence is not a checked reason', variant(lambda g: g['items'][0].update(evidence={})), 'analysis', False),
    ('list evidence is not a checked reason', variant(lambda g: g['items'][0].update(evidence=[])), 'analysis', False),
    ('failed evidence item', variant(lambda g: g['items'][0].update(status='fail')), 'analysis', False),
    ('bounded substantive unknown', variant(lambda g: g['items'][0].update(status='unknown', evidence='Employer page unreachable; active role unconfirmed; no application decision')), 'analysis', True),
    ('research control uses current twenty items', fixture(), 'analysis', True),
    ('unreviewed research cannot advance', variant(lambda g: g['items'][-1].update(status='unknown', evidence='Reviewer not run')), 'analysis', False),
    ('review cannot be inapplicable', variant(lambda g: g['items'][-1].update(status='not applicable')), 'analysis', False),
    ('research-only gate cannot authorize presentation', fixture(), 'presentation', False),
    ('research and analysis allow presentation to start', fixture(('research', 'analysis')), 'presentation', True),
    ('missing analysis coverage', variant(lambda g: g['items'].pop(), ('research', 'analysis')), 'presentation', False),
    ('same review wording in distinct sections is valid', fixture(('research', 'analysis')), 'presentation', True),
    ('future analysis entries may remain unchecked before analysis starts',
     variant(lambda g: [item.update(status='unknown', evidence='not yet checked')
                        for item in g['items'] if item['section'] == 'analysis'],
             ('research', 'analysis')), 'analysis', True),
    ('future stages may be untouched before analysis starts',
     variant(lambda g: [item.update(status='untouched', evidence='not yet checked')
                        for item in g['items'] if item['section'] != 'research'],
             ('research', 'analysis', 'presentation')), 'analysis', True),
    ('gate is scalar', 'not a gate', 'analysis', False),
    ('item list has scalar', {'gate_version': 3, 'items': ['not an item']}, 'analysis', False),
    ('item container has scalar', {'gate_version': 3, 'items': 42}, 'analysis', False),
    ('item mapping has scalar value', {'gate_version': 3, 'items': {'one': 'pass'}}, 'analysis', False),
    ('unknown item', variant(lambda g: g['items'][0].update(item='Invented item')), 'analysis', False),
]
failures = 0
for name, gate, stage, expected in cases:
    errors = checker.gate_checks(gate, stage)
    actual = not errors
    passed = actual == expected
    failures += not passed
    print('%s | %s | expected %s | got %s' % (
        'ok' if passed else 'FAIL', name, 'accept' if expected else 'reject', 'accept' if actual else 'reject'))

# Exercise file loading and the manifest entry point, not only gate_checks.
with tempfile.TemporaryDirectory(prefix='study-gate-tests-') as directory:
    root = Path(directory)
    artifacts = {key: key + '.yaml' for key in checker.NEED['analysis']}
    for key, filename in artifacts.items():
        content = {'claims': []} if key == 'claims' else {'verdict': 'pass', 'unresolved_material_findings': []} if key == 'review-research' else {}
        (root / filename).write_text(yaml.safe_dump(content))
    manifest = {'company': 'Synthetic fixture', 'study': 'Gate coverage', 'tags': [checker.TAG],
                'stage_verdicts': {'research': 'ready for next stage'}, 'artifacts': artifacts}
    manifest_path = root / 'manifest.yaml'
    manifest_path.write_text(yaml.safe_dump(manifest))
    gate_path = root / artifacts['gate']
    for name, content, expected in [
        ('full manifest rejects empty gate', {}, False),
        ('full manifest accepts checked research gate', fixture(), True),
    ]:
        gate_path.write_text(yaml.safe_dump(content))
        actual = not checker.check(manifest_path, 'analysis')
        passed = actual == expected
        failures += not passed
        print('%s | %s' % ('ok' if passed else 'FAIL', name))
    gate_path.write_text('gate_version: 3\nitems:\n  duplicate: {status: pass}\n  duplicate: {status: pass}\n')
    try:
        checker.check(manifest_path, 'analysis')
        passed = False
    except yaml.YAMLError:
        passed = True
    failures += not passed
    print('%s | duplicate YAML keys rejected before overwriting' % ('ok' if passed else 'FAIL'))

print('%d cases, %d failures' % (len(cases) + 3, failures))
raise SystemExit(bool(failures))
