"""Read-only validation of an explicit immutable company-study manifest and its active artifacts."""
import argparse
import hashlib
from pathlib import Path
import sys
import yaml

TAG = 'recommended final pipeline and workaround'
REQUIRED = {'company', 'run', 'tags', 'purpose', 'historical_or_current', 'reference_sources',
            'artifacts', 'stage_verdicts', 'open_decisions', 'supersedes_manifest'}

def resolve(base, raw):
    path = Path(raw)
    return path.resolve() if path.is_absolute() else (base / path).resolve()

def validate(manifest_path, stage, request_path=None):
    manifest_path = Path(manifest_path).resolve()
    data = yaml.safe_load(manifest_path.read_text())
    if not isinstance(data, dict):
        raise ValueError('Manifest must be a mapping')
    missing = REQUIRED - data.keys()
    if missing:
        raise ValueError('Missing manifest fields: ' + ', '.join(sorted(missing)))
    if TAG not in data['tags']:
        raise ValueError('Exact requested tag missing from manifest')
    base = manifest_path.parent
    # Explicit lineage rejects stale manifests without guessing a replacement by modification time.
    saved_manifests = []
    for path in base.glob('*.yaml'):
        other = yaml.safe_load(path.read_text())
        if isinstance(other, dict) and isinstance(other.get('artifacts'), list):
            saved_manifests.append(other)
        predecessor = other.get('supersedes_manifest') if isinstance(other, dict) else None
        if predecessor and resolve(base, predecessor) == manifest_path:
            raise ValueError('Superseded manifest; caller must explicitly supply successor: ' + str(path))
    active = {}
    for artifact in data['artifacts']:
        kind = artifact['kind']
        if kind in active:
            raise ValueError('Duplicate active artifact kind: ' + kind)
        path = resolve(base, artifact['path'])
        if not path.is_relative_to(base):
            raise ValueError('Artifact outside this study run: ' + str(path))
        if not path.is_file():
            raise ValueError('Missing artifact: ' + str(path))
        actual = hashlib.sha256(path.read_bytes()).hexdigest()
        if actual != artifact['sha256']:
            raise ValueError('Changed artifact content: ' + str(path))
        # Dependency provenance is immutable too: metadata cannot re-bless an old review.
        for previous_manifest in saved_manifests:
            for previous in previous_manifest['artifacts']:
                if resolve(base, previous['path']) == path:
                    current_provenance = (kind, artifact.get('revision'), artifact['sha256'],
                        {k: str(resolve(base, v)) for k, v in artifact.get('depends_on', {}).items()})
                    previous_provenance = (previous['kind'], previous.get('revision'), previous['sha256'],
                        {k: str(resolve(base, v)) for k, v in previous.get('depends_on', {}).items()})
                    if current_provenance != previous_provenance:
                        raise ValueError('Artifact provenance changed without new revision: ' + str(path))
        active[kind] = (path, artifact)
    dependency_rules = {
        'research': {'claims', 'questions', 'competitors'},
        'gate-audit': {'research'},
        'commercial-system': {'research'},
        'problem-inventory': {'research', 'commercial-system'},
        'solutions': {'problem-inventory', 'commercial-system'},
        'analysis': {'research', 'commercial-system', 'problem-inventory'},
        'analysis-review': {'analysis'},
        'research-requests': {'analysis-checkpoint'},
    }
    for kind, dependencies in dependency_rules.items():
        if kind in active and dependencies - active[kind][1].get('depends_on', {}).keys():
            raise ValueError('Required dependencies not declared for ' + kind)
    for kind, (_, artifact) in active.items():
        for dependency, expected_path in artifact.get('depends_on', {}).items():
            if dependency not in active or active[dependency][0] != resolve(base, expected_path):
                raise ValueError('Stale dependency for ' + kind + ': ' + dependency)
    if 'analysis' in active:
        analysis_data = yaml.safe_load(active['analysis'][0].read_text())
        if analysis_data.get('selected_problem_ids'):
            if 'solutions' not in active or 'solutions' not in active['analysis'][1].get('depends_on', {}):
                raise ValueError('Selected analysis must depend on exact active solutions revision')
    needed = {
        'analysis': {'research', 'claims', 'questions', 'competitors', 'gate-audit'},
        'research-return': {'research-requests', 'analysis-checkpoint'},
        'presentation': {'analysis', 'analysis-review', 'commercial-system', 'problem-inventory', 'gate-audit'},
    }[stage]
    if needed - active.keys():
        raise ValueError('Required stage artifacts missing: ' + ', '.join(sorted(needed - active.keys())))
    verdict_stage = 'analysis' if stage == 'presentation' else 'research'
    if stage != 'research-return' and data['stage_verdicts'].get(verdict_stage) not in {'ready for next stage', 'bounded research case'}:
        raise ValueError('Stage not ready: ' + verdict_stage)
    if stage == 'presentation':
        review = yaml.safe_load(active['analysis-review'][0].read_text())
        if review.get('verdict') != 'pass' or review.get('unresolved_material_findings'):
            raise ValueError('Analysis review has not passed')
        analysis = yaml.safe_load(active['analysis'][0].read_text())
        if analysis.get('selected_problem_ids') and not {'solutions'} <= active.keys():
            raise ValueError('Selected problems require solutions artifact')
    if stage == 'research-return':
        if request_path is None or resolve(base, request_path) != active['research-requests'][0]:
            raise ValueError('Explicit research request must match active manifest')
    return {'manifest': str(manifest_path), 'stage': stage, 'active_artifacts_checked': len(active), 'status': 'pass'}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', required=True)
    parser.add_argument('--stage', required=True, choices=['analysis', 'research-return', 'presentation'])
    parser.add_argument('--request')
    args = parser.parse_args()
    try:
        print(yaml.safe_dump(validate(args.manifest, args.stage, args.request), sort_keys=False).strip())
    except (ValueError, KeyError, TypeError, OSError, yaml.YAMLError) as error:
        print('fail: ' + str(error))
        return 1
    return 0

if __name__ == '__main__':
    sys.exit(main())
